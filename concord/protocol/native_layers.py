"""Additive native facts over an immutable legacy CFG, never a v2 fallback.

No Program, UF or source-case execution is performed here. Compact bundles are
prepared once; variants select views without parsing the original v2 TU again.
"""
from collections import defaultdict
from copy import deepcopy
from pathlib import PurePosixPath
import hashlib
import json
import re

SCHEMA = 'concord-native-layers-v1'
FLAGS = ('definition_closure','callbacks','async','ownership','lifecycle','entry_recovery','local_pointer')
_CALL = re.compile(r'^(.*?):(\d+):call:\d+:(.*)$')

def canonical_hash(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()

def unit_of(report):
    source=report.get('source','').replace('\\','/')
    root=report.get('source_root','').replace('\\','/').rstrip('/')
    return source[len(root)+1:] if root and source.startswith(root+'/') else source

def _function_key(f,root=''):
    def relocate(value):return value.replace(root,'<verified-source-root>') if root and isinstance(value,str) else value
    return (relocate(f.get('canonical_id',f.get('id'))),f.get('file'),f.get('offset'),relocate(f.get('signature')))

def _event_key(e):
    # Source location alone is insufficient: macro-generated ASTs can share it.
    return (e.get('file'),e.get('offset'),e.get('ast_kind'),e.get('implicit'),
            e.get('callee') if e.get('kind')=='call' else None)

def _events(function):
    for block in function.get('blocks',[]):
        for index,event in enumerate(block.get('events',[])):
            yield block['id'],index,event

def _rewrite_keys(value,key_map):
    if isinstance(value,dict):
        return {k:(key_map.get(v,v) if k=='key' and isinstance(v,str) else _rewrite_keys(v,key_map)) for k,v in value.items()}
    if isinstance(value,list):return [_rewrite_keys(x,key_map) for x in value]
    return value

def legacy_value(raw):
    """Project only newly admitted bodies according to v24 valueImpl rules.

    Existing primary expressions never pass through this projection. A raw
    source counterpart is retained outside the primary graph for local proof.
    """
    if isinstance(raw,list):return [legacy_value(x) for x in raw]
    if not isinstance(raw,dict):return raw
    kind=raw.get('kind')
    if kind=='cast':
        cast=raw.get('cast_kind','').removeprefix('CK_')
        if cast=='Dynamic':
            return {'kind':'unknown','text':'runtime-dependent class pointer adjustment','type':raw.get('type','')}
        if cast in ('DerivedToBase','UncheckedDerivedToBase','BaseToDerived'):
            adjustment=raw.get('pointer_adjustment',{})
            if adjustment.get('known') is not True:
                return {'kind':'unknown','text':'virtual or incomplete class pointer adjustment','type':raw.get('type','')}
            offset=adjustment.get('offset_bits')
            if not isinstance(offset,int) or isinstance(offset,bool):
                return {'kind':'unknown','text':'unknown class pointer adjustment','type':raw.get('type','')}
            if offset:return {'kind':'static_subobject','base':legacy_value(raw.get('operand')),'offset_bits':offset,'type':raw.get('type','')}
        result=legacy_value(raw.get('operand'))
        if isinstance(result,dict):
            # v24 value() decorates the erased expression with outer category.
            for key in ('pointer_like','scalar_value','canonical_id'):
                if key in raw:result[key]=deepcopy(raw[key])
        return result
    if kind=='capture':
        return {'kind':'unsupported_capture','text':'lexical capture requires additive source environment',
                'type':raw.get('type',''),'id':raw.get('capture_id',raw.get('id',''))}
    result={k:legacy_value(v) for k,v in raw.items() if k not in ('expr_id','value_category','cast_kind','returns_reference','reference_kind')}
    return result

def legacy_function(raw):
    result=deepcopy(raw)
    for block in result.get('blocks',[]):
        for event in block.get('events',[]):
            # New bodies have no legacy body to preserve. Keep the compiler's
            # actual L2R effects, while adapting its value expressions only.
            if event.get('ast_kind','').endswith('CastExpr'):
                if event.get('cast_kind')!='LValueToRValue':
                    event['kind']='stmt'
                    for key in ('resource','mode','implicit','memory_access_width_bits'):
                        event.pop(key,None)
            elif event.get('kind')=='callable_construct':
                event['kind']='stmt';event.pop('callable',None)
            # location_only leaves remain addresses/statements. Promoting
            # these would invent reads for address-taking and unused refs.
            for key in ('resource','args','receiver','result','value','target','bindings','condition','callee_expression'):
                if key in event:event[key]=legacy_value(event[key])
            for key in ('location_only','pointer_step','callable','expr_id','operand','cast_kind','value_category'):
                event.pop(key,None)
    result.pop('export_basis',None)
    return result

def _identity(primary,supplement,receipt):
    if not unit_of(primary) or unit_of(primary)!=unit_of(supplement):return False,'translation_unit_mismatch'
    if not isinstance(receipt,dict):return False,'missing_source_and_configuration_receipt'
    def same(prefix):
        a=receipt.get('primary_'+prefix);b=receipt.get('supplement_'+prefix)
        return isinstance(a,str) and re.fullmatch(r'[0-9a-fA-F]{64}',a) is not None and a==b
    if not same('source_sha256'):return False,'source_identity_unproved'
    if not same('config_sha256'):return False,'configuration_identity_unproved'
    if receipt.get('translation_unit',unit_of(primary))!=unit_of(primary):return False,'receipt_translation_unit_mismatch'
    roots=(primary.get('source_root'),supplement.get('source_root'))
    if roots[0]!=roots[1] and receipt.get('root_relocation')!={'primary':roots[0],'supplement':roots[1]}:
        return False,'source_root_relocation_unproved'
    for label,report in (('primary',primary),('supplement',supplement)):
        context=report.get('compiler_context')
        if context:
            if context.get('translation_unit')!=report.get('source'):return False,label+'_compiler_translation_unit_mismatch'
            actual=canonical_hash(context.get('arguments',[]))
            expected=receipt.get(label+'_compiler_arguments_sha256')
            if expected is not None and expected!=actual:return False,label+'_compiler_arguments_mismatch'
    return True,None

def build_bundle(primary,supplement,identity_receipt=None):
    """Return a serializable compact overlay. Inputs are not mutated.

    Caller verifies source/config digests from extraction receipts. The legacy
    raw exporter did not record these, so absence must not be guessed as equal.
    """
    bundle=dict(primary)
    accepted,issue=_identity(primary,supplement,identity_receipt)
    facts={'schema':SCHEMA,'primary_native_facts_version':primary.get('facts_version',1),
        'supplement_native_facts_version':supplement.get('facts_version',1),
        'primary_semantic_sha256':canonical_hash(primary),'identity_receipt':deepcopy(identity_receipt),
        'pairing_accepted':accepted,'translation_unit':unit_of(primary),'diagnostics':[],
        'function_metadata':[],'event_sidecars':[],'added_definitions':[],
        'function_declarations':[],'aggregate_initializers':[],'source_only_events':[],
        'unmatched_events':[],'proof_functions':[]}
    bundle['incremental_facts']=facts
    if not accepted:
        facts['diagnostics'].append({'code':issue});facts['auditstats']={'pairing_accepted':False,'primary_functions':len(primary.get('functions',[]))};return bundle
    if primary.get('facts_version',1)!=1 or supplement.get('facts_version')!=2:
        facts['pairing_accepted']=False;facts['diagnostics'].append({'code':'unsupported_layer_facts_version'});return bundle
    unit=unit_of(primary)
    by_id=defaultdict(list);by_source=defaultdict(list)
    for f in primary.get('functions',[]):
        by_id[f.get('id')].append(f);by_source[_function_key(f,primary.get('source_root',''))].append(f)
    function_map={};pairs=[];extra=[]
    for sf in supplement.get('functions',[]):
        candidates=by_id.get(sf.get('id'),[])
        if len(candidates)!=1 or _function_key(candidates[0],primary.get('source_root',''))!=_function_key(sf,supplement.get('source_root','')):
            candidates=by_source.get(_function_key(sf,supplement.get('source_root','')),[])
        if len(candidates)==1:
            pf=candidates[0];function_map[sf['id']]=pf['id'];pairs.append((pf,sf))
        elif not candidates and sf.get('id') not in by_id:
            # No declaration/body is invented; this is an actual visible body.
            extra.append(sf);function_map[sf['id']]=sf['id']
        else:facts['diagnostics'].append({'code':'ambiguous_function_correspondence','function':sf.get('id')})
    key_map={};matched=[]
    for pf,sf in pairs:
        left=defaultdict(list);right=defaultdict(list)
        for b,i,e in _events(pf):left[_event_key(e)].append((b,i,e))
        for b,i,e in _events(sf):right[_event_key(e)].append((b,i,e))
        local=[]
        for key,events in left.items():
            candidates=right.get(key,[])
            if len(events)==len(candidates)==1:
                pb,pi,pe=events[0];b,i,se=candidates[0]
                # Equal source + AST class + direct callee, not matching names.
                if pe.get('kind')=='call' and se.get('kind')!='call':continue
                local.append((pb,pi,pe,b,i,se))
                a=pe.get('result',{});z=se.get('result',{})
                if a.get('kind')==z.get('kind')=='call_result' and a.get('key') and z.get('key'):
                    key_map[z['key']]=a['key']
            elif candidates:
                facts['diagnostics'].append({'code':'ambiguous_event_correspondence','function':pf['id'],'source_key':list(key)})
        matched.append((pf,sf,local))
    facts['function_id_map']=function_map
    facts['call_key_map']=key_map
    # Signatures are stored once per declaration, never replicated per call.
    facts['function_declarations']=_rewrite_keys(deepcopy(supplement.get('function_declarations',[])),key_map)
    facts['aggregate_initializers']=_rewrite_keys(deepcopy(supplement.get('aggregate_initializers',[])),key_map)
    for pf,sf,local in matched:
        cfg_equal=([(b['id'],b.get('successors',[])) for b in pf['blocks']]==[(b['id'],b.get('successors',[])) for b in sf['blocks']])
        facts['function_metadata'].append({'translation_unit':unit,'primary_function':pf['id'],'supplement_function':sf['id'],
            'origin':'primary','canonical_id':sf.get('canonical_id'),'file':sf.get('file'),'offset':sf.get('offset'),
            'signature':sf.get('signature'),'parameters':deepcopy(sf.get('parameters',[])),
            'return_type':sf.get('return_type'),'returns_reference':sf.get('returns_reference'),'cfg_successors_equal':cfg_equal})
        used=set();event_refs={}
        for pb,pi,pe,b,i,se in local:
            raw=_rewrite_keys(deepcopy(se),key_map)
            # Callers resolve these from the deduplicated actual decl table.
            raw.pop('callee_parameters',None)
            row={'translation_unit':unit,'function_id':pf['id'],'primary_event_id':pe['id'],
                'supplement_event_id':se['id'],'source_key':list(_event_key(pe)),
                'primary_block':pb,'primary_index':pi,'supplement_block':b,'supplement_index':i,'raw_event':raw,
                'proof':'unique source/AST/direct-callee correspondence within verified TU/config'}
            event_refs[se['id']]={'sidecar':len(facts['event_sidecars'])}
            facts['event_sidecars'].append(row);used.add(se['id'])
        for b,i,se in _events(sf):
            if se['id'] not in used:
                raw=_rewrite_keys(deepcopy(se),key_map);raw.pop('callee_parameters',None)
                index=len(facts['unmatched_events']);event_refs[se['id']]={'unmatched':index}
                facts['unmatched_events'].append({'translation_unit':unit,'function_id':pf['id'],'block':b,'index':i,'raw_event':raw})
                if se.get('kind')=='callable_construct' or se.get('cast_kind')=='LValueToRValue':
                    facts['source_only_events'].append({'translation_unit':unit,'function_id':pf['id'],'block':b,'index':i,
                        'unmatched_event_index':index,'not_a_primary_execution_node':True})
        # Reuse sidecar/unmatched event pools; retain ALL source events and CFG,
        # not a favourable subset that could omit a write, escape or call.
        metadata={k:deepcopy(v) for k,v in sf.items() if k!='blocks'}
        proof_blocks=[]
        for block in sf.get('blocks',[]):
            proof_blocks.append({**{k:deepcopy(v) for k,v in block.items() if k!='events'},
                                 'event_refs':[event_refs[e['id']] for e in block.get('events',[])]})
        facts['proof_functions'].append({'function_id':pf['id'],'metadata':metadata,'blocks':proof_blocks,'event_coverage_complete':True})
    for sf in extra:
        facts['added_definitions'].append({'translation_unit':unit,'origin':'supplement','export_basis':sf.get('export_basis'),
            'raw_function':_rewrite_keys(deepcopy(sf),key_map),
            'proof':'actual visible compiler definition in verified translation unit/config; no missing body synthesized'})
    facts['auditstats']={'pairing_accepted':True,'primary_functions':len(primary.get('functions',[])),
        'matched_functions':len(pairs),'added_definitions':len(extra),'event_sidecars':len(facts['event_sidecars']),
        'source_only_events':len(facts['source_only_events']),'declarations':len(facts['function_declarations']),
        'aggregates':len(facts['aggregate_initializers']),'correspondence_gaps':len(facts['diagnostics'])}
    return bundle

class NativeLayers:
    def __init__(self,reports,supplementary_reports=None,*,options=None,identity_receipts=None,diagnostic=None):
        self.options=dict(options or {});self.diagnostic=diagnostic
        self.primary_reports=[];self.reports=[];self.supplementary_reports=[]
        self.call_metadata={};self.function_metadata={};self.function_id_map={};self.diagnostics=[]
        self.source_only_events=[];self.function_sidecars={};self.auditstats=[]
        self._proof_descriptors={};self._proof_cache={}
        self._verified_primary_hashes=set()
        reports=list(reports)
        external=[r for r in reports if r.get('schema')=='concord-external-body-input-v1']
        reports=[r for r in reports if r.get('schema')!='concord-external-body-input-v1']
        self.external_body_audit=[]
        from .external_body_closure import FunctionReferenceSeeds
        self._source_function_references=FunctionReferenceSeeds()
        self._verified_bundle_ids=set()
        supplied=list(supplementary_reports or []);receipts=list(identity_receipts or [])
        bundles=[]
        for index,report in enumerate(reports):
            if 'incremental_facts' in report:bundles.append(report)
            elif index<len(supplied):bundles.append(build_bundle(report,supplied[index],receipts[index] if index<len(receipts) else None))
            else:bundles.append(report)
        enabled=any(self.options.get(flag,False) for flag in FLAGS)
        configs=defaultdict(set)
        for bundle in bundles:
            facts=bundle.get('incremental_facts',{})
            if facts.get('pairing_accepted'):
                configs[unit_of(bundle)].add(facts.get('identity_receipt',{}).get('primary_config_sha256'))
        conflicting_units={u for u,values in configs.items() if len(values)>1}
        for bundle in bundles:
            primary={k:v for k,v in bundle.items() if k!='incremental_facts'}
            self.primary_reports.append(primary)
            facts=bundle.get('incremental_facts',{})
            self.auditstats.append(facts.get('auditstats',{}))
            if enabled and unit_of(primary) in conflicting_units:
                self._note('native_layer_configuration_collision',unit_of(primary));self.reports.append(primary);continue
            if not enabled or not facts.get('pairing_accepted') or facts.get('schema')!=SCHEMA:
                self.reports.append(primary)
                if enabled:
                    for row in facts.get('diagnostics',[]):self._note(row.get('code','native_layer_unknown'),unit_of(primary))
                continue
            if canonical_hash(primary)!=facts.get('primary_semantic_sha256'):
                self._note('primary_semantic_hash_mismatch',unit_of(primary));self.reports.append(primary);continue
            self._verified_primary_hashes.add(facts['primary_semantic_sha256'])
            self._verified_bundle_ids.add(id(bundle))
            if self.options.get('definition_closure') and external:
                self._collect_verified_function_references(primary,facts)
            view=dict(primary);view['functions']=list(primary.get('functions',[]))
            if self.options.get('definition_closure'):
                view['functions'] += [legacy_function(row['raw_function']) for row in facts.get('added_definitions',[])]
            self.reports.append(view)
            unit=unit_of(primary)
            for row in facts.get('function_metadata',[]):
                self.function_metadata[(unit,row['primary_function'])]=row
                self.function_sidecars[(unit,row['primary_function'])]={'metadata':row,'events':[]}
            if self.options.get('local_pointer') or self.options.get('async') or self.options.get('callbacks'):
                self.source_only_events.extend([{**row,'raw_event':facts['unmatched_events'][row['unmatched_event_index']]['raw_event']} for row in facts.get('source_only_events',[])])
            if self.options.get('local_pointer'):
                for row in facts.get('proof_functions',[]):
                    self._proof_descriptors[(unit,row['function_id'])]=(facts,row)
            self.function_id_map.update({(unit,k):v for k,v in facts.get('function_id_map',{}).items()})
            declarations={row.get('id'):row for row in facts.get('function_declarations',[])}
            support=dict(primary);support['facts_version']=2
            support['aggregate_initializers']=facts.get('aggregate_initializers',[]) if self.options.get('callbacks') else []
            support['function_declarations']=facts.get('function_declarations',[]) if (self.options.get('ownership') or self.options.get('async')) else []
            # Mixed view is ONLY for supplemental consumers, never Program CFG.
            support_functions=[];by_function=defaultdict(dict)
            for row in facts.get('event_sidecars',[]):
                descriptor=dict(row);descriptor['declaration']=declarations.get(row['raw_event'].get('callee'))
                self.call_metadata[(unit,row['function_id'],row['primary_event_id'])]=descriptor
                self.function_sidecars[(unit,row['function_id'])]['events'].append(descriptor)
                by_function[row['function_id']][row['primary_event_id']]=row['raw_event']
            for function in primary.get('functions',[]):
                sf=dict(function);meta=self.function_metadata.get((unit,function['id']))
                if meta:sf['parameters']=meta['parameters']
                sf['blocks']=[dict(block,events=[by_function[function['id']].get(e['id'],e) for e in block.get('events',[])]) for block in function.get('blocks',[])]
                support_functions.append(sf)
            if self.options.get('definition_closure'):
                for row in facts.get('added_definitions',[]):
                    f=row['raw_function'];support_functions.append(f)
                    self.function_metadata[(unit,f['id'])]={'origin':'supplement','canonical_id':f.get('canonical_id'),'translation_unit':unit,'signature':f.get('signature'),'parameters':f.get('parameters')}
                    if self.options.get('local_pointer'):
                        self._proof_cache[(unit,f['id'])]={'raw_function':f,'event_coverage_complete':True,'translation_unit':unit,'origin':'added_definition'}
                    for b,i,event in _events(f):
                        self.call_metadata[(unit,f['id'],event['id'])]={'translation_unit':unit,'function_id':f['id'],'primary_event_id':event['id'],
                            'supplement_event_id':event['id'],'raw_event':event,'supplement_block':b,'supplement_index':i,'declaration':declarations.get(event.get('callee')),'origin':'added_definition'}
            support['functions']=support_functions
            self.supplementary_reports.append(support)
        # Preparation hashes once. R/all-off must not serialize every primary
        # a second time merely to expose this audit property.
        self.primary_semantic_hashes=[b.get('incremental_facts',{}).get('primary_semantic_sha256') for b in bundles]
        if self.options.get('definition_closure'):
            self._import_external_bodies(external)
        self._index_metadata()
        if self.options.get('local_pointer'):
            from .expression_overlay import install
            for bundle in bundles:
                facts=bundle.get('incremental_facts',{})
                if id(bundle)in self._verified_bundle_ids:
                    install(self,unit_of(bundle),facts)

    def _import_external_bodies(self,envelopes):
        if not envelopes:return
        from .external_body_closure import ExternalBodyClosure,call_ids
        existing={f['id']for r in self.reports for f in r.get('functions',[])}
        calls=set(call_ids([r.get('functions',[])for r in self.reports+self.supplementary_reports]))
        # Validate the whole batch before selecting a new definition. Otherwise
        # the first external TU would make its ID "existing" and silently hide
        # a different definition from a later independently verified TU. Old
        # primary/supplement bodies remain authoritative and are never compared
        # with, replaced by, or removed because of an external offer.
        prepared=[];signatures=defaultdict(set)
        for envelope in envelopes:
            anchors=set(envelope.get('anchor_primary_semantic_sha256',[]))
            if not anchors or not anchors<=self._verified_primary_hashes:
                self._note('external_body_anchor_mismatch',envelope.get('source'));continue
            raw=envelope.get('source_report',{})
            raw_functions=raw.get('functions',[])
            identities={f.get('id')for f in raw_functions if isinstance(f,dict) and isinstance(f.get('id'),str)} if isinstance(raw_functions,list) else set()
            # This preflight only produces candidate records. No new Program
            # root, CFG, call, or metadata is exposed until exact live call IDs
            # select the ordinary per-source dependency closure below.
            validated=ExternalBodyClosure(raw,envelope.get('source_receipt',{})).offer(identities,existing,envelope.get('expected_context',{}))
            prepared.append((raw,validated))
            for definition in validated['definitions']:
                signatures[definition['function_id']].add(canonical_hash(definition['raw_function']))
        conflicts={identity for identity,values in signatures.items() if len(values)>1}
        for identity in sorted(conflicts):self._note('conflicting_external_definition',identity)
        for raw,validated in prepared:
            available={d['function_id']:d for d in validated['definitions'] if d['function_id'] not in conflicts}
            seeds=sorted((calls-existing)&set(available));todo=list(seeds);seen=set();definitions=[];cursor=0
            while cursor<len(todo):
                identity=todo[cursor];cursor+=1
                if identity in seen or identity in existing:continue
                seen.add(identity);definition=available.get(identity)
                if definition is None:continue
                definitions.append(definition)
                todo.extend(sorted(set(call_ids(definition['raw_function'].get('blocks',[])))))
            offer=dict(validated,seed_ids=seeds,definitions=definitions)
            self.external_body_audit.append({'seed_ids':offer['seed_ids'],'definitions':len(offer['definitions']),'diagnostics':offer['diagnostics'],'legacy_primary_compiled':False,'existing_bodies_replaced':False})
            for d in offer['diagnostics']:self._note(d['code'],raw.get('source'))
            functions=[d['raw_function']for d in offer['definitions']]
            if not functions:continue
            unit=unit_of(raw);declarations={d.get('id'):d for d in offer['function_declarations']}
            # New definition bodies are incremental facts, not synthetic old
            # compiler extractions. In particular no global initializer/root
            # or lifecycle action is invented for this imported unit.
            view={k:v for k,v in raw.items()if k not in ('functions','global_initializers')}
            view.update(facts_version=1,functions=[legacy_function(f)for f in functions],global_initializers=[],source_only_import=True)
            self.reports.append(view)
            support=dict(raw,functions=functions,global_initializers=[])
            self.supplementary_reports.append(support)
            for f in functions:
                identity=f['id'];existing.add(identity)
                self.function_metadata[(unit,identity)]={'origin':'source_only_definition','translation_unit':unit,'parameters':f.get('parameters',[])}
                if self.options.get('local_pointer'):
                    self._proof_cache[(unit,identity)]={'raw_function':f,'event_coverage_complete':True,'translation_unit':unit,'origin':'source_only_definition'}
                for b,i,event in _events(f):
                    self.call_metadata[(unit,identity,event['id'])]={'translation_unit':unit,'function_id':identity,'primary_event_id':event['id'],'supplement_event_id':event['id'],'raw_event':event,'supplement_block':b,'supplement_index':i,'declaration':declarations.get(event.get('callee')),'origin':'source_only_definition'}
            calls.update(call_ids(functions))
            # Imported ordinary call bodies were independently verified above.
            # Their actual function-value references may expose more bodies,
            # but must not consume or change the ordinary closure path.
            for f in functions:
                self._source_function_references.add(f.get('blocks',[]),
                    {'kind':'verified_external_call_body','unit':unit,'function':f['id']})
        self._import_function_reference_bodies(prepared,conflicts,existing)

    def _collect_verified_function_references(self,primary,facts):
        """No arbitrary raw report, declaration table or signature is a seed."""
        unit=unit_of(primary);collector=self._source_function_references
        for f in primary.get('functions',[]):
            collector.add(f.get('blocks',[]),{'kind':'verified_primary_cfg','unit':unit,'function':f['id']})
        # Raw source event pools retain unmatched L2R/capture/field stores;
        # metadata declarations beside those expressions are deliberately not
        # traversed. The accepted bundle supplies their source/config receipt.
        for pool in ('event_sidecars','unmatched_events'):
            for row in facts.get(pool,[]):
                collector.add(row.get('raw_event'),{'kind':'verified_source_cfg','unit':unit,
                    'function':row.get('function_id'),'event':row.get('supplement_event_id',row.get('raw_event',{}).get('id'))})
        for row in facts.get('added_definitions',[]):
            f=row['raw_function'];collector.add(f.get('blocks',[]),
                {'kind':'verified_added_source_cfg','unit':unit,'function':f['id']})
        for aggregate in facts.get('aggregate_initializers',[]):
            if not isinstance(aggregate,dict)or not isinstance(aggregate.get('slots'),list):continue
            # Partial/overlapping slots may still name actual functions. Only
            # the may body is offered; no initialization/current-target claim.
            for slot in aggregate.get('slots',[]):
                if not isinstance(slot,dict):continue
                collector.add(slot.get('value'),{'kind':'verified_aggregate_value','unit':unit,
                    'aggregate':aggregate.get('id'),'path':slot.get('path')})

    def _import_function_reference_bodies(self,prepared,conflicts,existing):
        """Independent bounded extension after the unchanged direct-call pass.

        Select across the already validated batch, so TU order cannot turn an
        actual function reference into a name/signature fallback. Existing
        primary/supplement/call-derived definitions always win.
        """
        from collections import deque
        from .external_body_closure import call_ids
        collector=self._source_function_references;available={}
        for raw,validated in prepared:
            for definition in validated['definitions']:
                identity=definition['function_id']
                if identity not in conflicts and identity not in available:
                    available[identity]=(raw,validated,definition)
        initial=sorted(collector.ids-existing);todo=deque(initial);queued=set(initial)
        selected=[];selected_ids=set();max_definitions=128;max_pending=4096;budget_unknown=False
        while todo:
            identity=todo.popleft()
            if identity in existing or identity in selected_ids:continue
            item=available.get(identity)
            if item is None:continue
            if len(selected)>=max_definitions:
                budget_unknown=True;break
            raw,validated,definition=item;f=definition['raw_function']
            selected.append(item);selected_ids.add(identity)
            prior=collector.ids
            collector.add(f.get('blocks',[]),{'kind':'verified_external_reference_body',
                'unit':unit_of(raw),'function':identity})
            dependencies=set(call_ids(f.get('blocks',[])))|(collector.ids-prior)
            for target in sorted(dependencies-existing-selected_ids-queued):
                if len(queued)>=max_pending:
                    budget_unknown=True;break
                queued.add(target);todo.append(target)
        self.external_body_audit.append({**collector.audit(),
            'seed_ids':initial,'definitions':len(selected),'imported_ids':sorted(selected_ids),
            'definition_budget':max_definitions,'pending_budget':max_pending,
            'unknown_residual':collector.unknown_residual or budget_unknown,
            'residual_scope':'definition-discovery budget only; source slot/target residuals retained unchanged',
            'unknown_target_residual_preserved':True,
            'unresolved_ids':sorted(queued-existing-selected_ids),
            'legacy_primary_compiled':False,'existing_bodies_replaced':False,
            'root_activation_added':False,'target_identity_or_synchronization_added':False})
        if budget_unknown or collector.unknown_residual:
            self._note('source_function_reference_budget','known may definitions retained; omitted references unknown')
        grouped={}
        for raw,validated,definition in selected:
            group=grouped.setdefault(id(raw),(raw,validated,[]));group[2].append(definition['raw_function'])
        for raw,validated,functions in grouped.values():
            unit=unit_of(raw);declarations={d.get('id'):d for d in validated['function_declarations']}
            # Retain exact existing source-only transport behavior. Importing
            # a definition does not execute a global initializer or the body.
            view={k:v for k,v in raw.items()if k not in ('functions','global_initializers')}
            view.update(facts_version=1,functions=[legacy_function(f)for f in functions],
                global_initializers=[],source_only_import=True)
            self.reports.append(view)
            self.supplementary_reports.append(dict(raw,functions=functions,global_initializers=[]))
            for f in functions:
                identity=f['id'];existing.add(identity)
                self.function_metadata[(unit,identity)]={'origin':'source_only_definition','translation_unit':unit,'parameters':f.get('parameters',[])}
                if self.options.get('local_pointer'):
                    self._proof_cache[(unit,identity)]={'raw_function':f,'event_coverage_complete':True,
                        'translation_unit':unit,'origin':'source_only_definition'}
                for b,i,event in _events(f):
                    self.call_metadata[(unit,identity,event['id'])]={'translation_unit':unit,
                        'function_id':identity,'primary_event_id':event['id'],'supplement_event_id':event['id'],
                        'raw_event':event,'supplement_block':b,'supplement_index':i,
                        'declaration':declarations.get(event.get('callee')),'origin':'source_only_definition'}

    def _index_metadata(self):
        self._call_index=defaultdict(list);self._proof_index=defaultdict(list)
        for (u,f,e),v in self.call_metadata.items():self._call_index[(f,e)].append((u,v))
        for key in set(self._proof_descriptors)|set(self._proof_cache):self._proof_index[key[1]].append(key)

    def _note(self,code,site):
        self.diagnostics.append({'code':code,'site':site})
        if self.diagnostic:self.diagnostic('graph',code,'Supplement unavailable locally; legacy primary retained',site)

    def metadata_for(self,function_id,event_id,unit=None):
        if not hasattr(self,'_call_index'):self._index_metadata()
        if unit is not None:
            # Graph callers may use the absolute original TU path.
            exact=self.call_metadata.get((unit,function_id,event_id))
            if exact is not None:return exact
            matches=[v for u,v in self._call_index.get((function_id,event_id),[])if unit.replace('\\','/').endswith('/'+u)]
        else:matches=[v for u,v in self._call_index.get((function_id,event_id),[])]
        return matches[0] if len(matches)==1 else None

    @classmethod
    def from_bundles(cls,reports,**kwargs):return cls(reports,**kwargs)

    def proof_function_for(self,function_id,unit=None):
        if not self.options.get('local_pointer'):return None
        if not hasattr(self,'_proof_index'):self._index_metadata()
        keys=self._proof_index.get(function_id,[])
        matches=[key for key in keys if key[1]==function_id and (unit is None or key[0]==unit or unit.replace('\\','/').endswith('/'+key[0]))]
        if len(matches)!=1:return None
        key=matches[0]
        if key in self._proof_cache:
            from .expression_overlay import materialize
            return materialize(self,key,self._proof_cache[key])
        facts,row=self._proof_descriptors[key]
        if row.get('event_coverage_complete') is not True:return None
        function=dict(row['metadata']);blocks=[]
        for block in row['blocks']:
            events=[]
            for ref in block['event_refs']:
                if 'sidecar' in ref:events.append(facts['event_sidecars'][ref['sidecar']]['raw_event'])
                elif 'unmatched' in ref:events.append(facts['unmatched_events'][ref['unmatched']]['raw_event'])
                else:return None
            blocks.append({**{k:v for k,v in block.items() if k!='event_refs'},'events':events})
        function['blocks']=blocks
        value={'raw_function':function,'event_coverage_complete':True,'translation_unit':key[0],'origin':'verified_source_function'}
        self._proof_cache[key]=value
        from .expression_overlay import materialize
        return materialize(self,key,value)
