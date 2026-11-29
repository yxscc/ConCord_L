"""Bounded, source-contracted entry worlds, independent of legacy entry seeds.

No report/case/query/old-entry input is accepted.  Public visibility is not
inferred from names, missing callers, record spelling, or identity_scope.
Each result is a conditional input world, not a discovered dynamic execution.
"""
from collections import defaultdict, deque
from copy import deepcopy
from fnmatch import fnmatchcase
import hashlib
import json

SCHEMA = 'concord-source-entry-worlds-v1'
LIMITS = dict(max_functions=4096, max_events=100000, max_worlds=16,
              max_candidates=64, max_reverse_depth=4, max_reverse_edges=4096)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
        separators=(',', ':')).encode()).hexdigest()


def walk(value):
    todo = [value]
    while todo:
        item = todo.pop()
        if isinstance(item, dict):
            yield item
            todo.extend(item.values())
        elif isinstance(item, list):
            todo.extend(item)


def address_decl(value):
    """An actual &file-scope-declaration, never a UF/local/loaded alias."""
    if not isinstance(value, dict):
        return None
    while value.get('kind') == 'cast' and value.get('cast_kind') in ('NoOp', 'Qualification'):
        value = value.get('operand', {})
    if value.get('kind') != 'address':
        return None
    value = value.get('base', {})
    return value.get('id') if value.get('kind') == 'decl' else None


class EntryStrategy:
    """Program is unstarted; its verified NativeLayers is the source authority.

    Policy contracts are system-level input hypotheses.  Their source receipts
    are disclosed, not treated as an automatic feasibility proof.  No contexts,
    bindings, lock effects or queries of an existing started Program are read.
    """
    def __init__(self, program, policy, *, limits=None, interface_catalog=None):
        if program.contexts or program.activations:
            raise ValueError('Entry generation requires an unstarted Program, not a legacy entry world')
        self.p = program
        self.interface_catalog = interface_catalog
        self.policy = deepcopy(policy)
        self.limits = dict(LIMITS)
        for key, value in (limits or {}).items():
            if key not in LIMITS or not isinstance(value, int) or isinstance(value, bool) or value < 1 or value > LIMITS[key]:
                raise ValueError('Invalid finite entry budget: '+key)
            self.limits[key] = value
        self._validate()
        self.proofs = {}
        self.gaps = []
        self.discovery = []
        self.calls = []
        self.stats = defaultdict(int)
        self.candidates = {}

    def _validate(self):
        if set(self.policy)-{'schema', 'system', 'contracts', 'context_profile'}:
            raise ValueError('Unsupported policy field; no entry/alias/result/held-lock overrides are accepted')
        if self.policy.get('schema') != SCHEMA or not isinstance(self.policy.get('contracts'), list):
            raise ValueError('Explicit source entry policy required')
        identifiers = set()
        for rule in self.policy['contracts']:
            allowed = {'id', 'kind', 'source', 'functions', 'files', 'parameter_types',
                       'registration_functions', 'descriptor_type', 'descriptor_argument',
                       'callback_fields', 'delivery', 'invocation_scope', 'same_receiver',
                       'required_caller_state', 'interface_headers', 'registration_parameter_types',
                       'registration_canonical_ids', 'may_share_carrier', 'allow_independent_global_requests'}
            if set(rule)-allowed or not rule.get('id') or rule['id'] in identifiers:
                raise ValueError('Malformed or duplicate system entry contract')
            identifiers.add(rule['id'])
            source = rule.get('source', {})
            if not isinstance(source, dict) or not source.get('description') or not source.get('evidence'):
                raise ValueError('Every interface rule needs explicit source contract evidence')
            if rule.get('kind') not in ('executable_main', 'public_api', 'registered_callback', 'source_declared_interface'):
                raise ValueError('Unsupported entry contract kind')
            if rule.get('kind') == 'public_api' and not rule.get('functions'):
                raise ValueError('Public API requires explicit interface patterns, not all functions')
            if rule.get('kind') == 'source_declared_interface' and not rule.get('interface_headers'):
                raise ValueError('Source interfaces need uniform system header-scope contract')
            if rule.get('invocation_scope', 'single') not in ('single', 'serial_pair', 'concurrent_pair'):
                raise ValueError('Unsupported external invocation scope')
            if rule.get('invocation_scope', 'single') != 'single' and not any(rule.get(k) for k in ('same_receiver','may_share_carrier','allow_independent_global_requests')):
                raise ValueError('Paired calls require explicit same-instance receiver contract')
            for kind in ('same_receiver','may_share_carrier'):
                contract=rule.get(kind)
                if contract is not None and (not isinstance(contract,dict) or not contract.get('description') or not contract.get('evidence')):
                    raise ValueError('Shared input carrier needs a separate explicit environment/source contract')
            if 'allow_independent_global_requests' in rule and type(rule['allow_independent_global_requests'])is not bool:
                raise ValueError('Independent global requests must be an explicit boolean environment choice')
            if rule.get('kind') == 'registered_callback':
                if not all(rule.get(k) for k in ('registration_functions', 'registration_canonical_ids', 'descriptor_type', 'callback_fields')):
                    raise ValueError('Registration rule requires exact framework descriptor/field/API contract')
                if rule.get('delivery') not in ('inline', 'external'):
                    raise ValueError('Registration does not by itself prove asynchronous delivery')
                if rule.get('invocation_scope', 'single') != 'single':
                    raise ValueError('Callback setup/capture correlation is not a paired-root proof')

    def gap(self, code, **details):
        self.stats[code] += 1
        if len(self.gaps) < 128:
            self.gaps.append(dict(code=code, **details))

    def proof(self, fid):
        if fid in self.proofs:
            return self.proofs[fid]
        if len(self.proofs) >= self.limits['max_functions']:
            self.gap('function_budget'); return None
        self.proofs[fid] = None
        selected = self.p.functions.get(fid)
        if not selected:
            self.gap('missing_callback_body', function_id=fid); return None
        if fid in self.p.deferred_body_conflicts or fid in self.p.ambiguous_metadata:
            self.gap('cross_unit_body_conflict_not_chosen', function_id=fid); return None
        # Use exactly the body object Program selected, never pick another TU.
        units = [u for u, f in self.p.function_variants.get(fid, {}).items() if f is selected]
        if len(units) != 1 or (fid, units[0]) in self.p.ambiguous_function_units:
            self.gap('ambiguous_selected_body_unit', function_id=fid); return None
        value = self.p.native_layers.proof_function_for(fid, units[0])
        if not value or value.get('event_coverage_complete') is not True:
            self.gap('unverified_or_incomplete_source', function_id=fid); return None
        raw = value.get('raw_function', {})
        if raw.get('id') != fid or not raw.get('blocks'):
            self.gap('source_body_identity_gap', function_id=fid); return None
        if self.interface_catalog is not None:
            metadata = self.interface_catalog.metadata_for(fid, units[0], raw)
            if metadata is not None:
                raw = dict(raw, **metadata)
        result = dict(value, raw_function=raw, translation_unit=units[0])
        self.proofs[fid] = result
        return result

    def _admit(self, fid, rule, evidence):
        if rule.get('required_caller_state'):
            self.gap('caller_state_not_recovered', function_id=fid, contract=rule['id'])
            return
        proof = self.proof(fid)
        if proof is None:
            return
        raw = proof['raw_function']
        # EntryContracts selects name+signature; ambiguous names are not fixed
        # by choosing a convenient canonical ID behind its back.
        names = self.p.function_names.get(raw.get('name'), [])
        types = [p.get('type') for p in raw.get('parameters', [])]
        matches = [i for i in names if [p.get('type') for p in self.p.functions[i].get('parameters', [])] == types]
        if len(matches) != 1:
            self.gap('ambiguous_entry_signature', function_id=fid); return
        if 'parameter_types' in rule and [p.get('canonical_type', p.get('type')) for p in raw.get('parameters', [])] != rule['parameter_types']:
            return
        key = (fid, rule['id'])
        if key not in self.candidates and len(self.candidates) >= self.limits['max_candidates']:
            self.gap('candidate_budget'); return
        self.candidates[key] = {'function_id':fid, 'rule':rule, 'proof':proof, 'evidence':deepcopy(evidence)}

    def _source_interface(self, f, rule):
        # These are compiler facts, not spellings inferred from a USR.  Missing
        # exporter fields are unsupported, never interpreted as public.
        metadata = f.get('interface_metadata', {})
        if metadata.get('schema') != 'concord-source-interface-metadata-v1':
            return False
        if metadata.get('formal_external_linkage') is not True or metadata.get('externally_visible') is not True or metadata.get('declarations_complete') is not True:
            return False
        if any(metadata.get(k) is not False for k in ('is_constructor', 'is_destructor', 'is_deleted', 'is_implicit')):
            return False
        if f.get('record') and (metadata.get('access') != 'public' or metadata.get('record_formal_external_linkage') is not True or metadata.get('record') != f['record']):
            return False
        declarations = metadata.get('declarations', [])
        return any(isinstance(d, dict) and d.get('system_header') is False and
                   any(fnmatchcase(d.get('file', ''), p) for p in rule['interface_headers'])
                   for d in declarations)

    def _public(self, *, source_interfaces=False):
        # Admit explicit/main roots before optional whole-interface metadata
        # scanning, so that a new enumeration budget cannot erase them.
        ordered = sorted(self.policy['contracts'], key=lambda r: r['kind'] == 'source_declared_interface')
        for rule in ordered:
            for fid, f in sorted(self.p.functions.items()):
                if rule['kind'] not in ('executable_main', 'public_api', 'source_declared_interface'):
                    continue
                if (rule['kind'] == 'source_declared_interface') != source_interfaces:
                    continue
                if rule['kind'] == 'executable_main':
                    match = f.get('name') == 'main' and not f.get('record')
                elif rule['kind'] == 'source_declared_interface':
                    # The verified raw definition (not a raw declaration list)
                    # supplies any new linkage/access fields.
                    proof = self.proof(fid)
                    raw = proof['raw_function'] if proof else {}
                    if not raw.get('interface_metadata'):
                        self.stats['missing_interface_visibility_metadata'] += 1
                        continue
                    match = self._source_interface(raw, rule)
                else:
                    match = any(fnmatchcase(f.get('name', ''), p) for p in rule['functions'])
                if rule.get('files') and not any(fnmatchcase(f.get('file', ''), p) for p in rule['files']):
                    match = False
                if match:
                    self._admit(fid, rule, {'kind':'explicit_system_interface_contract', 'function_id':fid,
                        'visibility_inferred_from_native':False, 'file':f.get('file'), 'line':f.get('line')})

    def _scan_calls(self, descriptor_ids, registration_patterns):
        self.events = []
        self.scan_budget_complete = True
        relevant = []
        # An input-linear coarse index only decides which full verified CFGs
        # to examine; legacy values never establish a target/alias proof.
        for fid, function in sorted(self.p.functions.items()):
            values = walk(function.get('blocks', []))
            if any(x.get('id') in descriptor_ids or
                   (x.get('kind') == 'call' and any(fnmatchcase(x.get('callee_name', ''), p) for p in registration_patterns))
                   for x in values):
                relevant.append(fid)
        self.stats['registration_relevant_functions'] = len(relevant)
        for fid in relevant:
            proof = self.proof(fid)
            if proof is None:
                continue
            for block in proof['raw_function']['blocks']:
                for event in block['events']:
                    if self.stats['events_scanned'] >= self.limits['max_events']:
                        self.gap('event_budget'); self.scan_budget_complete = False; return
                    self.stats['events_scanned'] += 1
                    self.events.append((fid, event, proof['translation_unit']))
                    if event.get('kind') == 'call' and event.get('callee') and not event.get('virtual_call'):
                        self.calls.append((fid, event, proof['translation_unit']))

    def _actual_parameter_types(self, caller, event, unit):
        descriptor = self.p.native_layers.metadata_for(caller, event['id'], unit)
        choices = [descriptor] if descriptor else []
        # Supplemental event numbering can differ from primary numbering.
        # The sidecar itself retains the exact actual source event identity.
        rows = self.p.native_layers.function_sidecars.get((unit, caller), {}).get('events', [])
        choices += [r for r in rows if r.get('raw_event', {}).get('id') == event['id']]
        signatures = set()
        for row in choices:
            actual = row.get('raw_event', {})
            decl = row.get('declaration') or {}
            if actual.get('id') != event['id'] or actual.get('callee') != event.get('callee') or decl.get('id') != event.get('callee'):
                continue
            params = decl.get('parameters')
            if isinstance(params, list) and all(isinstance(p.get('canonical_type'), str) for p in params):
                signatures.add(tuple(p['canonical_type'] for p in params))
        if len(signatures) == 1:
            return list(next(iter(signatures)))
        return None

    def _descriptor_exposed(self, identity, allowed_calls):
        allowed = {(r['caller'], r['event'], r['translation_unit']) for r in allowed_calls}
        for fid, event, unit in self.events:
            operands = []
            if event.get('kind') == 'assign':
                operands.append(event.get('target'))
            if event.get('kind') == 'access' and event.get('mode') in ('write', 'readwrite', 'read_write'):
                operands.append(event.get('resource'))
            if any(x.get('id') == identity for operand in operands for x in walk(operand)):
                return True
            if event.get('kind') == 'call' and (fid, event.get('id'), unit) not in allowed:
                if any(x.get('id') == identity for x in walk([event.get('receiver'), event.get('args', [])])):
                    return True
            if (event.get('kind') == 'asm' or 'AsmStmt' in event.get('ast_kind', '')) and any(x.get('id') == identity for x in walk(event)):
                return True
            # Copying/binding descriptor storage creates an unproved alias.
            if event.get('kind') in ('assign', 'declare') and any(
                x.get('id') == identity for x in walk([event.get('value'), event.get('bindings', [])])):
                return True
        return False

    def _registrations(self):
        rules = [r for r in self.policy['contracts'] if r['kind'] == 'registered_callback']
        if not rules:
            return
        aggregates = [a for report in self.p.native_layers.supplementary_reports
                      for a in report.get('aggregate_initializers', [])
                      if any(a.get('type') == r['descriptor_type'] for r in rules)]
        self._scan_calls({a.get('id') for a in aggregates},
                         [p for r in rules for p in r['registration_functions']])
        # supplementary_reports is supplied by verified NativeLayers; naked
        # aggregate JSON/function declarations are never accepted as roots.
        for report in self.p.native_layers.supplementary_reports:
            for a in report.get('aggregate_initializers', []):
                for rule in rules:
                    if a.get('type') != rule['descriptor_type']:
                        continue
                    if a.get('storage') not in ('static', 'file_scope') or a.get('owner_function') or a.get('complete') is not True or a.get('is_volatile'):
                        self.gap('unsupported_descriptor_storage', descriptor=a.get('id')); continue
                    registrations = []
                    for caller, event, unit in self.calls:
                        index = rule.get('descriptor_argument', 0)
                        args = event.get('args', [])
                        if any(fnmatchcase(event.get('callee_name', ''), p) for p in rule['registration_functions']) and event.get('callee') in rule['registration_canonical_ids'] and isinstance(index, int) and not isinstance(index, bool) and 0 <= index < len(args) and address_decl(args[index]) == a.get('id'):
                            if 'registration_parameter_types' in rule:
                                if self._actual_parameter_types(caller, event, unit) != rule['registration_parameter_types']:
                                    self.gap('registration_signature_not_proved', event=event['id']); continue
                            registrations.append({'caller':caller, 'event':event['id'], 'callee':event['callee'], 'translation_unit':unit})
                    for slot in a.get('slots', []):
                        path = slot.get('path', [])
                        value = slot.get('value', {})
                        while value.get('kind') == 'cast' and value.get('cast_kind') in ('FunctionToPointerDecay', 'NoOp'):
                            value = value.get('operand', {})
                        if len(path) != 1 or path[0].get('name') not in rule['callback_fields'] or value.get('kind') != 'function' or not value.get('id'):
                            continue
                        evidence = {'kind':'registered_source_callback', 'descriptor':a.get('id'),
                            'field_id':path[0].get('id'), 'field':path[0].get('name'), 'function_id':value['id'],
                            'registration_sites':registrations, 'descriptor_initial_value_only':True,
                            'registration_execution_or_success_proved':False}
                        self.discovery.append(evidence)
                        if not registrations:
                            self.gap('descriptor_without_actual_registration', descriptor=a.get('id')); continue
                        if not self.scan_budget_complete or self._descriptor_exposed(a['id'], registrations):
                            self.gap('descriptor_source_write_or_exposure_unknown', descriptor=a['id']); continue
                        if rule['delivery'] == 'inline':
                            self.gap('inline_callback_not_new_actor', function_id=value['id']); continue
                        self._admit(value['id'], rule, evidence)

    def _caller_paths(self):
        """Only already-approved boundaries; never promote no-caller helpers.

        These receipts explain actual source coverage alternatives. Every
        boundary uses its own independent input arguments, not reverse aliases
        to a callback or a selected old receiver.
        """
        if not self.calls:
            return
        parents = defaultdict(list)
        for caller, event, unit in self.calls:
            parents[event['callee']].append((caller, event['id'], unit))
        approved = {c['function_id'] for c in self.candidates.values()
                    if c['rule']['kind'] in ('public_api', 'executable_main', 'source_declared_interface')}
        for candidate in self.candidates.values():
            todo = deque([(candidate['function_id'], [])]); seen = set(); found = []
            while todo:
                fid, path = todo.popleft()
                if fid in seen:
                    continue
                seen.add(fid)
                if path and fid in approved:
                    found.append({'boundary':fid, 'actual_direct_call_path':list(reversed(path)),
                                  'reverse_input_alias_inferred':False})
                    continue
                if len(path) >= self.limits['max_reverse_depth']:
                    continue
                for caller, event, unit in parents.get(fid, []):
                    if self.stats['reverse_edges_visited'] >= self.limits['max_reverse_edges']:
                        self.gap('reverse_caller_budget'); break
                    self.stats['reverse_edges_visited'] += 1
                    todo.append((caller, path+[{'caller':caller, 'callee':fid, 'event':event, 'unit':unit}]))
            candidate['evidence']['approved_actual_caller_boundaries'] = found[:8]

    def _step(self, candidate, world_id, actor, objects, receiver=None, argument_overrides=None):
        f = candidate['proof']['raw_function']
        step = {'function':f['name'], 'parameter_types':[p['type'] for p in f.get('parameters', [])],
                'translation_unit':candidate['proof']['translation_unit'], 'arguments':[]}
        if f.get('record') and not f.get('static_method'):
            token = receiver or f'{world_id}-{actor}-receiver'
            objects.setdefault(token, {'type':f['record'], 'provenance':'independent symbolic external receiver token in this input world; no allocation/generation, fields, prior state, retention or dynamic-type proof'})
            step['receiver'] = token
        for i, p in enumerate(f.get('parameters', [])):
            if argument_overrides and i in argument_overrides:
                step['arguments'].append({'object':argument_overrides[i]});continue
            # Scalar names are symbolic input tokens, never fabricated literals
            # or object identities. Pointer/reference arguments are distinct.
            if p.get('pointer_like') is True or p.get('reference_kind') in ('lvalue', 'rvalue'):
                token = f'{world_id}-{actor}-argument-{i}'
                objects[token] = {'type':p.get('canonical_type', p.get('type', 'unknown')),
                    'provenance':'independent external parameter; no alias, pointee, allocation/generation, nonnull, ownership or caller-lock guarantee'}
                step['arguments'].append({'object':token})
            else:
                step['arguments'].append(f'{world_id}-{actor}-scalar-{i}')
        return step

    def _carrier(self,candidate):
        f=candidate['proof']['raw_function'];metadata=f.get('interface_metadata',{})
        if f.get('record')and not f.get('static_method'):
            return ('receiver',f['record'],None)
        params=f.get('interface_parameters',[])
        actual=f.get('parameters',[])
        if len(params)!=len(actual) or any(p.get('index')!=i or p.get('canonical_type')!=actual[i].get('canonical_type',actual[i].get('type')) for i,p in enumerate(params)):
            return ('unsupported',None,None)
        if not params:return ('none',None,None)
        first=params[0]
        if first.get('index')!=0:return ('unsupported',None,None)
        record=first.get('canonical_record_id');text=first.get('canonical_type','')
        if record:
            if first.get('pointer')is True and first.get('reference')is False and first.get('record_formal_external_linkage')is True and text.count('*')==1 and not any(x in text for x in ('[',']','(',')','&')):
                return ('argument',record,0)
            return ('unsupported',None,None)
        if any(p.get('canonical_record_id')for p in params[1:]):
            # A different parameter position is not silently made the carrier.
            return ('unsupported',None,None)
        if first.get('pointer')is True and text.count('*')>1:
            return ('unsupported',None,None)
        return ('none',None,None)

    def _pair_relation(self,members,rule):
        a,b=[self._carrier(c)for c in members]
        if a[0]=='receiver'and b[0]=='receiver'and a[1]==b[1]and rule.get('same_receiver'):
            return {'kind':'explicit_may_share_receiver','record_id':a[1],'roles':[a,b]}
        if rule.get('may_share_carrier')and a[0]in ('receiver','argument')and b[0]in ('receiver','argument')and a[1]==b[1]:
            return {'kind':'explicit_may_share_typed_carrier','record_id':a[1],'roles':[a,b]}
        if a[0]=='none'and b[0]=='none'and rule.get('allow_independent_global_requests'):
            headers=[]
            for c in members:
                metadata=c['proof']['raw_function'].get('interface_metadata',{})
                headers.append({d.get('file')for d in metadata.get('declarations',[])
                                if d.get('system_header')is False and any(fnmatchcase(d.get('file',''),p)for p in rule.get('interface_headers',[]))})
            common=headers[0]&headers[1]
            if common:return {'kind':'explicit_same_header_requests_independent_inputs','headers':sorted(common),'roles':[a,b]}
        self.gap('paired_receiver_record_not_proven',contract=rule['id'])
        return None

    def _world(self, members, mode='single'):
        rule = members[0]['rule']
        identity = digest({'contract':rule['id'], 'members':[c['function_id'] for c in members], 'mode':mode})
        world_id = 'source-entry-'+identity[:24]
        objects = {}
        relation=None
        if mode != 'single':
            relation=self._pair_relation(members,rule)
            if relation is None:return None
        shared=None
        if relation and relation.get('record_id'):
            shared=world_id+'-environment-carrier'
            objects[shared]={'type':relation['record_id'],'provenance':'Explicit external-client may-share-instance input assumption; not source-inferred alias, allocation, current child or generation.'}
        steps=[]
        for i,c in enumerate(members):
            role=relation['roles'][i]if relation else('none',None,None)
            steps.append(self._step(c,world_id,str(i),objects,
                receiver=shared if role[0]=='receiver'else None,
                argument_overrides={role[2]:shared}if shared and role[0]=='argument'else None))
        if mode == 'serial_pair':
            roots = [{'context':world_id+'-actor', 'sequence':steps,
                      'sequence_reason':'explicit system interface serial-call input scope, not inferred concurrent actors'}]
        else:
            roots = [dict(step, context=world_id+'-actor-'+str(i)) for i, step in enumerate(steps)]
        model = {'kind':'concurrent_library_entries', 'objects':objects, 'entries':roots,
            'basis':'Generated from actual compiler/source and explicit system interface contract; independent of existing input worlds.',
            'preconditions':['Conditional external invocation input scope; not a proof of registration success or complete production call feasibility.',
                             'Unknown heap setup, state, caller lock, generation and retention remain unprovided.']}
        if self.policy.get('context_profile'):
            # Profiles are uniform system API effects. Do not silently recover
            # legacy seeds or attach a synthetic old process host here.
            profile = deepcopy(self.policy['context_profile'])
            if profile.get('entry_recovery') or profile.get('lifecycle'):
                raise ValueError('Input generation policy cannot inherit legacy boundary/host entry assumptions')
            model['context_profile'] = profile
        return {'world_id':world_id, 'entry_model':model, 'receipt':{
            'schema':SCHEMA, 'contract_id':rule['id'], 'contract_source':deepcopy(rule['source']),
            'invocation_scope':mode, 'same_receiver_basis':rule.get('same_receiver') if mode != 'single' else None,
            'input_object_relation':relation,'may_share_carrier_basis':rule.get('may_share_carrier')if mode!='single'else None,
            'object_correlation_is_explicit_environment_assumption':mode!='single',
            'source_evidence':[c['evidence'] for c in members],
            'source_function_hashes':[digest(c['proof']['raw_function']) for c in members],
            'source_units':[c['proof']['translation_unit'] for c in members],
            'new_open_scope_not_original_production_caller':True,
            'policy_sha256':digest(self.policy), 'entry_sha256':digest(model),
            'no_old_entry_input':True, 'independent_program_required':True,
            'same_type_alias_or_caller_capability_inferred':False,
            'registration_success_or_current_slot_or_generation_proved':False,
            'lifetime_or_HB_guarantee_added':False}}

    def generate(self):
        self._public()
        self._registrations()
        self._public(source_interfaces=True)
        self._caller_paths()
        worlds = []
        by_rule = defaultdict(list)
        for key, c in sorted(self.candidates.items()):
            by_rule[c['rule']['id']].append(c)
        priority = {'executable_main':0, 'registered_callback':1, 'public_api':2, 'source_declared_interface':3}
        for rule_id, candidates in sorted(by_rule.items(), key=lambda item:(priority[item[1][0]['rule']['kind']],item[0])):
            mode = candidates[0]['rule'].get('invocation_scope', 'single')
            groups = [(c,) for c in candidates] if mode == 'single' else [(a, b) for i, a in enumerate(candidates) for b in candidates[i:]]
            for members in groups:
                if len(worlds) >= self.limits['max_worlds']:
                    self.gap('world_budget'); break
                value = self._world(members, mode)
                if value is not None:
                    worlds.append(value)
        result = {'schema':SCHEMA, 'status':'complete_bounded_conditional_world_generation',
            'policy_sha256':digest(self.policy), 'worlds':worlds, 'discovery':self.discovery,
            'diagnostics':self.gaps, 'statistics':dict(self.stats, candidates=len(self.candidates), worlds=len(worlds)),
            'limits':dict(self.limits), 'not_thread_complete':True,
            'baseline_read_or_modified':False, 'unknown_residual':bool(self.gaps),
            'no_world_union':'Each world requires separate Program/Engine/UF/budget and separate findings provenance.'}
        if self.interface_catalog is not None:result['interface_catalog']=self.interface_catalog.serialize()
        return result
