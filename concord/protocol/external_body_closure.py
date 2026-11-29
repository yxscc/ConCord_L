"""Actual compiled external bodies, offered without replacing legacy inputs.

A new definition TU has no old primary compiler run. Its transport is expressly
empty/source-only: this module never claims v1/v2 pairing or synthesizes a
callback, return alias, entry, dynamic receiver, schedule, or ownership fact.
"""
from copy import deepcopy
from collections import deque
import hashlib
import json

SCHEMA = 'concord-source-only-body-closure-v1'
_REFERENCE_METADATA=frozenset(('function_declarations','declaration','callee_declaration',
    'parameters','callee_parameters','signature','return_type','callee_return_type'))


class FunctionReferenceSeeds:
    """Bounded actual expression references, never declaration/name inference.

    The caller supplies only verified CFG events or compiler aggregate slot
    values. A known reference permits a definition to be visible as a may
    body; it does not say a slot is current, initialized, unique or invoked.
    """
    def __init__(self,max_values=100000,max_ids=256):
        self.max_values=max_values;self.max_ids=max_ids
        self.values=0;self.evidence={};self.unknown_residual=False

    def add(self,value,source):
        pending=[value]
        while pending:
            if self.values>=self.max_values:
                self.unknown_residual=True;return
            current=pending.pop();self.values+=1
            if isinstance(current,dict):
                identity=current.get('id')
                if current.get('kind')=='function'and isinstance(identity,str)and identity:
                    if identity in self.evidence or len(self.evidence)<self.max_ids:
                        rows=self.evidence.setdefault(identity,[])
                        if source not in rows and len(rows)<4:rows.append(deepcopy(source))
                    else:self.unknown_residual=True
                # Declaration/signature metadata can accompany a real event;
                # it is not an expression occurrence or callback registration.
                pending.extend(reversed([v for k,v in current.items()if k not in _REFERENCE_METADATA]))
            elif isinstance(current,list):pending.extend(reversed(current))

    @property
    def ids(self):return set(self.evidence)

    def audit(self):
        return {'kind':'source_function_reference_seeds','values_examined':self.values,
            'max_values':self.max_values,'max_ids':self.max_ids,
            'references':deepcopy(self.evidence),'unknown_residual':self.unknown_residual,
            'semantics':'known may definition only; no invocation/current slot/root/alias/Pin'}


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()


def call_ids(value):
    if isinstance(value,dict):
        if value.get('kind') == 'call' and value.get('callee'):
            yield value['callee']
        for child in value.values():
            yield from call_ids(child)
    elif isinstance(value,list):
        for child in value:yield from call_ids(child)


def usable(function):
    blocks=function.get('blocks')
    return (isinstance(function.get('id'),str) and isinstance(blocks,list) and
            len({b.get('id') for b in blocks}) == len(blocks) and
            function.get('entry') in {b.get('id') for b in blocks} and
            all(isinstance(b.get('events'),list) and isinstance(b.get('successors'),list) for b in blocks))


class ExternalBodyClosure:
    """Validate static provenance, then expose exact-ID dependency closure.

expected_context is independent retained build evidence, not a callback target
assertion. A mismatch omits this supplement locally; existing Program/body/entry
data is outside this pure object and remains available to the caller.
"""
    def __init__(self, report, receipt):
        self.report=deepcopy(report)
        self.receipt=deepcopy(receipt)

    def offer(self, unresolved_ids, existing_ids, expected_context):
        diagnostics=[]
        def gap(code,**extra):diagnostics.append(dict(code=code,**extra))
        r=self.report;receipt=self.receipt
        for key in ('repository_revision','source_sha256','configuration_sha256','native_binary_sha256'):
            if not expected_context.get(key) or receipt.get(key)!=expected_context[key]:
                gap('source_only_identity_gap',field=key)
        # A definition may live in a header distinct from the main TU. An
        # independently verified fixed-source header digest must not be
        # replaced by merely rechecking the (unchanged) main source digest.
        if 'definition_sources' in expected_context:
            dependencies=expected_context['definition_sources']
            if (not isinstance(dependencies,dict) or not dependencies or
                    receipt.get('definition_sources')!=dependencies):
                gap('definition_source_identity_gap')
        if receipt.get('source_only') is not True or receipt.get('legacy_primary_compiled') is not False:
            gap('source_only_transport_contract_missing')
        if (receipt.get('static_compile_exit') != 0 or receipt.get('extraction_exit') != 0 or
                receipt.get('report_sha256') != digest(r)):
            gap('static_compiler_receipt_gap')
        if (r.get('valid') is not True or r.get('extraction_complete') is not True or
                r.get('facts_version') != 2 or not isinstance(r.get('functions'),list)):
            gap('actual_v2_compiler_facts_required')
        if diagnostics:
            return self._result([],[],diagnostics)
        by_id={};conflicts=set()
        for function in r['functions']:
            identity=function.get('id')
            if not usable(function):
                gap('unusable_source_definition',function=identity);continue
            if identity in by_id and digest(by_id[identity])!=digest(function):
                conflicts.add(identity);gap('conflicting_source_definition',function=identity)
            else:by_id[identity]=function
        for identity in conflicts:by_id.pop(identity,None)
        existing=set(existing_ids)
        seeds=sorted(set(unresolved_ids) & set(by_id) - existing)
        # IDs are actual compiler IDs. A similar function name, another
        # template specialization, or a TU-local name is not a replacement.
        todo=deque(seeds);seen=set();definitions=[]
        while todo:
            identity=todo.popleft()
            if identity in seen or identity in existing:continue
            seen.add(identity)
            function=by_id.get(identity)
            if function is None:continue
            definitions.append({'function_id':identity,'raw_function':deepcopy(function),
                'origin':'source_only_compiler_definition','incremental':True,
                'proof':'exact unresolved compiler ID and verified static source/configuration; no old body replaced'})
            todo.extend(sorted(set(call_ids(function.get('blocks',[])))))
        return self._result(seeds,definitions,diagnostics)

    def _result(self,seeds,definitions,diagnostics):
        return {'schema':SCHEMA,'source_only':True,'legacy_primary_compiled':False,
            'empty_primary_transport':{'schema':'concord-native-cfg-v1','facts_version':1,
                'source':self.report.get('source'),'source_root':self.report.get('source_root'),
                'valid':True,'functions':[],
                'transport_only':True,'not_an_old_primary_extraction':True},
            'source_context':deepcopy(self.receipt),'seed_ids':seeds,'definitions':definitions,
            'function_declarations':deepcopy(self.report.get('function_declarations',[])),
            'diagnostics':diagnostics,'existing_bodies_replaced':False,
            'source_cfg_preserved':True,'no_target_or_object_alias_invented':True,
            'root_activation_added':False}


def source_only_body_closure(report,receipt,unresolved_ids,existing_ids,expected_context):
    return ExternalBodyClosure(report,receipt).offer(unresolved_ids,existing_ids,expected_context)
