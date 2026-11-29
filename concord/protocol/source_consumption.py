"""Success-only compiler/source locations consumed as extra candidates.

Never mutates legacy values/UF, deletes a CFG edge, or supplies a lifetime,
mode, path-feasibility or alias guarantee. Unknown locations add no candidate.
"""
from collections import Counter, defaultdict, deque
from hashlib import sha256
from .provenance import ObjectIdentity, Location, Reference, Address, Value, LocationAlternatives
from .typed_activation import TypedActivation, walk


def known(term):
    return isinstance(term, tuple) and bool(term) and term[0] not in ('unknown', 'none', 'local_storage') and all(
        not isinstance(x, tuple) or known(x) for x in term[1:])


class SourceConsumption:
    def __init__(self, program):
        self.p = program
        self.adapters = {}
        self.inputs = defaultdict(dict)
        self.return_sources = defaultdict(dict)
        self.signatures = {}
        self.stats = Counter()
        self.reasons = Counter()
        self._emitted = set()
        self._nodes_by_activation = defaultdict(list)
        self._call_children = defaultdict(list)
        self._field_maps = {}
        self._units = {}
        self._actual_events = {}
        self._descriptors = {}
        self._scalar_parameters={}

    def _descriptor(self, activation):
        if activation in self._descriptors:
            return self._descriptors[activation]
        info = self.p.activations[activation]
        unit = info['env'].get('_translation_unit')
        fid=info['function_id'];variants=getattr(self.p,'function_variants',{}).get(fid,{})
        if unit is None or (variants and unit not in variants):
            # Program instantiated this exact primary representative object;
            # find its original TU by identity, not by choosing an equal body.
            # A caller TU is not a callee TU: instantiate falls back to the
            # selected representative when the inherited unit has no variant.
            # This changes source proof lookup only, never primary selection.
            chosen = self.p.functions[fid]
            matches = [u for u,f in variants.items() if f is chosen and (fid,u)not in getattr(self.p,'ambiguous_function_units',set())]
            if len(matches) == 1:
                unit = matches[0]
        self._units[activation] = unit
        result = self.p.native_layers.proof_function_for(info['function_id'], unit)
        self._descriptors[activation] = result
        return result

    def _environment(self, activation, function):
        info = self.p.activations[activation]
        original = info['env']
        explicit_entry = info.get('entry_origin') == 'explicit_library_contract'
        # Only actual entry identities are admitted; no binding.resolve/value.
        if id(function) not in self._field_maps:
            fields = {}
            scalars=set()
            all_fields = getattr(self.p, 'field_names', {})
            for raw in walk(function.get('blocks', [])):
                if raw.get('kind')=='param'and raw.get('scalar_value')is True:scalars.add(raw.get('id'))
                if raw.get('kind') == 'field' and raw.get('id'):
                    name = raw.get('name', all_fields.get(raw['id']))
                    if isinstance(name, str):
                        fields[raw['id']] = name
            self._field_maps[id(function)] = fields
            self._scalar_parameters[id(function)]=scalars
        env = {'args': [v if explicit_entry and isinstance(v, tuple) and v[:1] == ('external_object',) else ('unknown',)
                        for v in original.get('args', [])],
               '_provenance_bindings': getattr(self.p, 'global_locations', {}),
               '_provenance_fields': self._field_maps[id(function)],
               '_source_consumption_complete_cfg': True,
               '_provenance_returns': dict(self.return_sources[activation])}
        if explicit_entry:
            scalar_inputs={}
            for index,(formal,value)in enumerate(zip(function.get('parameters',[]),original.get('args',[]))):
                if (formal.get('id')in self._scalar_parameters[id(function)]and formal.get('canonical_type')and formal.get('pointer_like')is False and formal.get('reference_kind')=='none' and isinstance(value,tuple)and value[:1]==('external_object',)):
                    scalar_inputs[index]={'value':Value(('source_scalar',value,formal.get('canonical_type'))),'canonical_type':formal.get('canonical_type')}
                elif (formal.get('pointer_like')is False and formal.get('reference_kind')=='none'and formal.get('canonical_type')and isinstance(value,tuple)and len(value)==2 and value[0]=='literal'and str(value[1]).lstrip('-').isdigit()):
                    scalar_inputs[index]={'value':Value(('literal',int(value[1]))),'canonical_type':formal['canonical_type']}
                elif (formal.get('pointer_like')is False and formal.get('reference_kind')=='none' and
                      formal.get('canonical_type')in('bool','_Bool') and isinstance(value,tuple)and len(value)==2 and
                      value[0]=='literal'and value[1]in('true','false')):
                    scalar_inputs[index]={'value':Value(('literal',int(value[1]=='true'))),'canonical_type':formal['canonical_type'],'source_extension':True}
            env['_source_scalar_argument_values']=scalar_inputs
        receiver = original.get('this')
        if explicit_entry and isinstance(receiver, tuple) and receiver[:1] == ('external_object',):
            env['_provenance_this_identity'] = ObjectIdentity(receiver)
        env.update(self.inputs[activation])
        return env

    def _adapter(self, activation):
        descriptor = self._descriptor(activation)
        if not descriptor or descriptor.get('event_coverage_complete') is not True:
            self.reasons['complete_metadata_cfg_missing'] += 1
            return None
        function = descriptor['raw_function']
        env = self._environment(activation, function)
        signature = repr((env['args'], env.get('_provenance_this_identity'),env.get('_source_scalar_argument_values'),
                          self.return_sources[activation], self.inputs[activation]))
        if self.signatures.get(activation) != signature:
            self.adapters[activation] = TypedActivation(function, activation, env)
            self.signatures[activation] = signature
        return self.adapters[activation]

    def _term(self, adapter, value):
        if isinstance(value, Reference):
            value = value.location
        if isinstance(value, Address):
            value = value.location
        if isinstance(value, Location):
            term = adapter._location_term(value)
            return term if known(term) else None
        if isinstance(value, Value) and value.pointer:
            if isinstance(value.target, ObjectIdentity) and known(value.target.key):
                return value.target.key
            if isinstance(value.target, Location):
                term = adapter._location_term(value.target)
                return term if known(term) else None
        return None

    @staticmethod
    def _address_lineage(adapter, value):
        return (isinstance(value, Value) and value.pointer and any(
            descriptor.get('kind') == 'object_address' and descriptor.get('address_source') and
            descriptor.get('value') is value
            for descriptor in adapter.env.get('_provenance_argument_values', {}).values()))

    @staticmethod
    def _immutable_pointer_input(adapter,value):
        # Identity of an independently proved, immutable input value. A loaded
        # shared pointer, equal-looking Value or UF representative is excluded.
        for _ in range(64):
            if not isinstance(value,Value) or not value.pointer or not isinstance(value.target,(ObjectIdentity,Location)):
                return False
            if value is getattr(adapter,'source_this_value',None) or any(value is v for v in adapter.initial.values()):
                return True
            if value.source_view_of is None:return False
            value=value.source_view_of
        return False

    @staticmethod
    def dynamic_origin(key):
        for _ in range(64):
            if not isinstance(key,tuple)or not key or key[0]!='source_pointer_view':return key
            key=key[1]
        return None

    def _actual_target(self,adapter,event,call,child):
        target=self.p.activations[child]['function_id'];declared=event.get('callee')
        if not event.get('virtual_call'):return bool(declared and target==declared)
        value=adapter.environment_for(event)['_provenance_evaluator'].evaluate(event.get('receiver',{})).term
        if not isinstance(value,Value) or not value.pointer or not isinstance(value.target,ObjectIdentity):return False
        key=self.dynamic_origin(value.target.key)
        records=getattr(self.p,'source_entry_dynamic_types',{}).get(key,frozenset())
        # No type-only/sole-override guess, and no legacy alias supplies this
        # receiver identity. A later observed different type invalidates it.
        if len(records)!=1 or self.p.runtime_types.get(key,set())!=set(records):return False
        record=next(iter(records));lineage=self.p.class_lineage.get(record,{record})
        overrides=set();todo=list(self.p.overrides.get(declared,()))
        while todo:
            current=todo.pop()
            if current in overrides:continue
            overrides.add(current);todo.extend(self.p.overrides.get(current,()))
        viable={i for i in overrides if i in self.p.functions and self.p.functions[i].get('record')in lineage}
        selected={i for i in viable if not any(self.p.functions[i].get('record')in self.p.class_lineage.get(self.p.functions[j].get('record'),set()) and self.p.functions[i].get('record')!=self.p.functions[j].get('record')for j in viable)}
        if not selected and declared in self.p.functions and self.p.functions[declared].get('record')in lineage:selected={declared}
        return selected=={target}

    def _attach(self, node, key, term, origin):
        if term is None or not known(term):
            return False
        values = node.data.setdefault(key, [])
        if term in values:
            return False
        values.append(term)
        node.data.setdefault('source_consumption_evidence', []).append({
            'candidate_field': key, 'location': term, 'origin': origin,
            'basis': 'actual compiler location, no UF union or lifetime guarantee'})
        self.stats[key] += 1
        return True

    def _mapped(self, activation, adapter):
        """Use explicit NativeLayers correspondence, never source proximity."""
        result = defaultdict(list)
        actual = {e.get('id'): e for b in adapter.function.get('blocks', []) for e in b.get('events', [])}
        for node in self._nodes_by_activation[activation]:
            if node.activation != activation or node.kind in ('entry', 'exit', 'block', 'post') or node.data.get('source_read'):
                continue
            descriptor = self.p.node_supplement.get(node.id)
            if descriptor is None and hasattr(self.p.native_layers, 'metadata_for'):
                descriptor = self.p.native_layers.metadata_for(
                    self.p.activations[activation]['function_id'], node.data.get('id'), self._units.get(activation))
            raw = descriptor.get('raw_event') if descriptor else None
            if raw and raw.get('id') in actual:
                result[raw['id']].append(node)
                self._actual_events[node.id] = actual[raw['id']]
            elif node.data.get('id') in actual:
                # Added definitions use unchanged source event IDs in their
                # legacy projection. This is exact identity, not line matching.
                result[node.data['id']].append(node)
                self._actual_events[node.id] = actual[node.data['id']]
        return {k: v[0] for k, v in result.items() if len(v) == 1}

    def _children(self, call):
        return self._call_children[call.id]

    def _caller(self, activation):
        entry = self.p.activations[activation]['entry']
        calls = {e[0] for e in self.p.predecessors.get(entry, []) if e[2] == 'call'}
        return self.p.nodes[next(iter(calls))] if len(calls) == 1 else None

    def _transfer_inputs(self, adapter, event, call):
        children = self._children(call)
        if len(children) != 1 or not event.get('callee'):
            return []
        child = children[0]
        if self._caller(child) is not call:
            return []
        if not self._actual_target(adapter,event,call,child):
            return []
        descriptor = self._descriptor(child)
        if not descriptor or descriptor.get('event_coverage_complete') is not True:
            return []
        if len(descriptor['raw_function'].get('parameters',[]))!=len(event.get('args',[])):return []
        evaluator = adapter.environment_for(event)['_provenance_evaluator']
        supplied = dict(self.inputs[child])
        receiver = event.get('receiver')
        if receiver:
            term = self._term(adapter, evaluator.evaluate(receiver).term)
            # Selecting the real override does not prove its ABI this thunk.
            # Keep independently proved actual arguments, but do not place a
            # Derived field relative to a nonzero Base subobject receiver.
            needs_adjustment=(event.get('virtual_call')and event.get('callee')!=self.p.activations[child]['function_id']and self.dynamic_origin(term)!=term)
            if needs_adjustment:
                supplied.pop('_provenance_this_identity',None)
            elif term is not None:
                supplied['_provenance_this_identity'] = ObjectIdentity(term)
        refs = dict(supplied.get('_provenance_parameter_locations', {}))
        hints = dict(supplied.get('_provenance_argument_values', {}))
        scalar_hints=dict(supplied.get('_source_scalar_argument_values',{}))
        for index, (formal, argument) in enumerate(zip(descriptor['raw_function'].get('parameters', []), event.get('args', []))):
            value = evaluator.evaluate(argument).term
            if (formal.get('reference_kind')=='none'and formal.get('pointer_like')is False and formal.get('canonical_type')==argument.get('canonical_type')and isinstance(value,Value)and not value.pointer and value.target is None and isinstance(value.identity,tuple)and value.identity[0]in('source_scalar','source_integral_cast','literal')):
                scalar_hints[index]={'value':value,'canonical_type':formal['canonical_type']}
            if formal.get('reference_kind') in ('lvalue', 'rvalue'):
                if isinstance(value, Reference):value = value.location
                if isinstance(value, Location) and self._term(adapter, value) is not None:
                    refs[formal.get('id', formal.get('name'))] = value
            elif (formal.get('reference_kind') == 'none' and formal.get('pointer_like') is True and
                  formal.get('canonical_type') and formal.get('canonical_type') == argument.get('canonical_type')):
                term = self._term(adapter, value)
                if term is not None and isinstance(value, (Address, Value)):
                    is_address = isinstance(value, Address) or self._address_lineage(adapter,value)
                    hints[index] = {'value':Value(('source-argument',call.id,index),ObjectIdentity(term),True,
                                                value if isinstance(value,Value) else None),
                                    'canonical_type':formal['canonical_type'],
                                    'kind':'object_address' if is_address else 'known_pointer_value',
                                    'address_source':event['id'] if is_address else None}
        if refs:
            supplied['_provenance_parameter_locations'] = refs
        if hints:
            supplied['_provenance_argument_values'] = hints
        if scalar_hints:supplied['_source_scalar_argument_values']=scalar_hints
        if repr(supplied) != repr(self.inputs[child]):
            self.inputs[child] = supplied
            self.stats['actual_callee_input_transfers'] += 1
            return [child]
        return []

    def _transfer_return(self, activation, adapter):
        reference_return = adapter.function.get('returns_reference') is True
        caller = self._caller(activation)
        if caller is None or len(self._children(caller)) != 1:
            return []
        parent = caller.activation
        parent_adapter = self.adapters.get(parent)
        descriptor = self.p.node_supplement.get(caller.id, {})
        event = self._actual_events.get(caller.id, descriptor.get('raw_event', caller.data))
        if parent_adapter is None or not self._actual_target(parent_adapter,event,caller,activation):
            return []
        result = event.get('result', {})
        if result.get('kind') != 'call_result' or not result.get('key'):
            return []
        if reference_return != (result.get('returns_reference') is True):
            return []
        if not reference_return and result.get('pointer_like') is not True:
            return []
        returns = [e for b in adapter.function.get('blocks', []) for e in b.get('events', []) if e.get('kind') == 'return']
        if not returns:
            return []
        locations = [];pointer_inputs=[]
        for raw in returns:
            term = adapter.environment_for(raw)['_provenance_evaluator'].evaluate(raw.get('value', {})).term
            if reference_return:
                if isinstance(term, Reference):term = term.location
            else:
                # A by-value accessor transports only an actual &Location,
                # never a loaded mutable pointer or arbitrary Value target.
                if isinstance(term, Address):term = term.location
                elif self._address_lineage(adapter,term):
                    target = self._term(adapter,term)
                    if target is None:return []
                    term = Location(ObjectIdentity(target))
                elif self._immutable_pointer_input(adapter,term):
                    pointer_inputs.append(term);continue
                else:return []
            if not isinstance(term, Location) or self._term(adapter, term) is None:
                return []
            locations.append(term)
        if pointer_inputs:
            if locations or any(v is not pointer_inputs[0]for v in pointer_inputs):return []
            value=pointer_inputs[0]
            if self.return_sources[parent].get(result['key'])!=value:
                self.return_sources[parent][result['key']]=value
                self.stats['actual_immutable_pointer_return_transfers']+=1
                return [parent]
            return []
        if any(loc != locations[0] for loc in locations):
            self.reasons['multiple_reference_return_locations'] += 1
            return []
        # The proved addressed storage is an explicit identity, not its loaded
        # pointee. Canonicalizing its path here avoids copying a callee's field
        # dictionary into every ancestor activation.
        location = Location(ObjectIdentity(self._term(adapter, locations[0])))
        value = Reference(location) if reference_return else Address(location)
        if self.return_sources[parent].get(result['key']) != value:
            self.return_sources[parent][result['key']] = value
            self.stats['actual_reference_return_transfers' if reference_return else 'actual_address_return_transfers'] += 1
            return [parent]
        return []

    @staticmethod
    def _is_read(event):
        return (event.get('kind') == 'access' and event.get('mode') == 'read'
                and event.get('implicit') == 'compiler_lvalue_to_rvalue'
                and event.get('cast_kind') == 'LValueToRValue' and bool(event.get('expr_id')))

    def _insert_read(self, activation, adapter, block, index, event, mapped, location):
        identity = activation + '/source-read/' + sha256(event['id'].encode()).hexdigest()[:20]
        if identity in self.p.nodes:
            return False
        if len(self.p.incremental_nodes) >= self.p.max_incremental_nodes:
            self.reasons['incremental_source_read_budget'] += 1
            return False
        # Every event between actual neighbors must be a pure location exposure
        # or actual read. An unmatched call/write/control event blocks insertion.
        events = block['events']
        # Preserve any old cast/address statement paired with this actual L2R;
        # add its read after that exact point, never relabel the primary node.
        before = index if event.get('id') in mapped else next(
            (j for j in range(index - 1, -1, -1) if events[j].get('id') in mapped), None)
        after = next((j for j in range(index + 1, len(events)) if events[j].get('id') in mapped), None)
        if before is None or after is None:
            self.reasons['read_has_no_two_exact_same_block_neighbors'] += 1
            return False
        if any(e.get('kind') not in ('stmt', 'access') or (e.get('kind') == 'access' and not self._is_read(e))
               for e in events[before + 1:after] if e is not event):
            self.reasons['unmatched_intervening_source_effect'] += 1
            return False
        first, last = mapped[events[before]['id']], mapped[events[after]['id']]
        start = first.post if first.kind == 'call' else first.id
        end = last.id
        if not any(e[1] == end and e[2] == 'cfg' for e in self.p.successors.get(start, [])):
            self.reasons['exact_neighbors_have_no_direct_cfg_edge'] += 1
            return False
        from .graph import Node
        info = self.p.activations[activation]
        data = dict(event)
        data.update(source_read=True, source_consumption=True, source_metadata_event=event['id'],
                    source_placement={'previous': start, 'next': end, 'supplement_block': block['id'], 'supplement_index': index},
                    source_storage_locations=[location], function_id=info['function_id'])
        node = Node(identity, 'access', self.p.nodes[info['entry']].context, activation,
                    self.p.functions[info['function_id']]['name'], data, resource=location)
        self.p.add_node(node)
        self.p.incremental_nodes.add(identity)
        self.p.edge(start, identity, 'cfg')
        self.p.edge(identity, end, 'cfg')
        self.stats['source_read_nodes'] += 1
        return True

    def refresh(self,proof_only=False):
        if not self.p.analysis_options.get('local_pointer'):
            return False
        changed = False;before_stats=dict(self.stats)
        self._nodes_by_activation = defaultdict(list)
        self._call_children = defaultdict(list)
        for node in self.p.nodes.values():
            self._nodes_by_activation[node.activation].append(node)
        for activation, info in self.p.activations.items():
            for edge in self.p.predecessors.get(info['entry'], []):
                if edge[2] == 'call':
                    self._call_children[edge[0]].append(activation)
        queue = deque(self.p.activations)
        pending = set(queue)
        visits = Counter()
        # Actual call activation graph is finite; no cross-thread SSA/UF chase.
        while queue:
            activation = queue.popleft(); pending.discard(activation)
            visits[activation] += 1
            if visits[activation] > len(self.p.activations) + 2:
                self.reasons['local_source_transport_limit'] += 1
                continue
            adapter = self._adapter(activation)
            if adapter is None:
                continue
            mapped = self._mapped(activation, adapter)
            next_activations = []
            for block in adapter.function.get('blocks', []):
                for index, event in enumerate(block.get('events', [])):
                    node = mapped.get(event.get('id'))
                    evaluator = adapter.environment_for(event)['_provenance_evaluator']
                    if node and event.get('kind') == 'call' and node.kind == 'call':
                        receiver=evaluator.evaluate(event.get('receiver', {})).term
                        term = self._term(adapter, receiver)
                        changed |= self._attach(node, 'source_receiver_locations', term, event['id'])
                        if node.post in self.p.nodes:
                            changed |= self._attach(self.p.nodes[node.post], 'source_receiver_locations', term, event['id'])
                        if isinstance(receiver,LocationAlternatives):
                            candidates=[]
                            for alternative in receiver.alternatives:
                                location=adapter._location_term(alternative.location)
                                if not known(location):continue
                                candidates.append({'term':location,'conditions':alternative.conditions,
                                  'evidence':{'basis':'exact conditional source lvalue reference','source_event':event['id']},
                                  'unknown_residual':False})
                            if len(candidates)==len(receiver.alternatives) and len(candidates)<=4:
                                for target in (node,self.p.nodes.get(node.post)):
                                    if target is None:continue
                                    bucket=target.data.setdefault('source_guarded_receivers',[])
                                    for candidate in candidates:
                                        if candidate not in bucket:
                                            bucket.append(candidate);changed=True
                                            self.stats['source_guarded_receiver_candidates']+=1
                        next_activations += self._transfer_inputs(adapter, event, node)
                        for argument_index, argument in enumerate(event.get('args', [])):
                            value = evaluator.evaluate(argument).term
                            field='source_argument_locations'
                            if isinstance(value,Value)and value.pointer and isinstance(value.target,(ObjectIdentity,Location)):
                                field='source_pointer_argument_values'
                            elif not isinstance(value, (Address,Reference)):
                                continue
                            location = self._term(adapter,value)
                            if location is not None:
                                candidates = node.data.setdefault(field,{}).setdefault(argument_index,[])
                                if location not in candidates:
                                    candidates.append(location);changed=True
                                    self.stats[field] += 1
                                if node.post in self.p.nodes:
                                    post_candidates = self.p.nodes[node.post].data.setdefault(field,{}).setdefault(argument_index,[])
                                    if location not in post_candidates:post_candidates.append(location)
                    if proof_only:continue
                    resource = event.get('resource')
                    if self._is_read(event):
                        location = adapter.location(resource, event)
                        if known(location):
                            if node and node.kind == 'access' and node.data.get('mode') == 'read':
                                changed |= self._attach(node, 'source_storage_locations', location, event['id'])
                            else:
                                changed |= self._insert_read(activation, adapter, block, index, event, mapped, location)
                    elif node and ((event.get('kind') == 'access' and event.get('mode') in ('write','readwrite','read_write')) or event.get('kind') == 'assign'):
                        if node.kind == 'assign' or (node.kind == 'access' and node.data.get('mode') in ('write','readwrite','read_write')):
                            location = adapter.location(event.get('target', resource), event)
                            changed |= self._attach(node, 'source_storage_locations', location, event['id'])
            next_activations += self._transfer_return(activation, adapter)
            for target in next_activations:
                if target not in pending:
                    queue.append(target);pending.add(target)
        return changed or dict(self.stats)!=before_stats

    def serialize(self):
        return {'status': 'success_only_additive_source_candidates', 'statistics': dict(self.stats),
                'local_unsupported': dict(self.reasons), 'legacy_uf_mutated': False,
                'lifetime_or_safety_guarantee': False,
                'limits': ['No conditional-reference alternatives, array accessor guessing, cross-thread SSA or selected lookup result.',
                           'Read insertion requires two exact same-source-block neighbors with a direct existing CFG edge. Original edge retained.',
                           'Only unique actual callee with source-proved identity is transported; virtual transfer additionally requires explicit input dynamic type and exact override identity.',
                           'Pointer returns preserve only independently proved immutable input values, actual references or actual addresses; never shared loaded pointers.',
                           'Fixed-array symbolic elements keep immutable source input and conversion identity; no chosen integer, pointee alias or bounds guarantee.',
                           'Cross-block/loop proof is restricted to unique nonescaping explicit addressed storage with source CFG dominance; not loaded mutable values or lifetime generations.']}
