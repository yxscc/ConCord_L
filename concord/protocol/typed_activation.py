"""Conservative, on-demand v2 activation adapter; not a graph/SSA solver.

Only same-basic-block, strict-before, unique nonescaping definitions propagate.
Reference locations can remain exact even while shared loaded pointees do not.
"""
from collections import defaultdict
from collections.abc import Mapping
from .provenance import (Address, Definition, Evaluator, LocalState, Location,
                         ObjectIdentity, Reference, Unknown, Value, as_term,
                         canonical_object_pointer, LocationAlternatives, GuardedLocation)


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def external_identity(term):
    # Never turn arbitrary legacy local/result/field/UF representatives into a
    # runtime pointee. Only source-backed entry object identities are admitted.
    if isinstance(term, ObjectIdentity):
        return term
    if isinstance(term, tuple) and len(term) == 2 and term[0] == "external_object":
        return ObjectIdentity(term)
    return None


def address_pointer_metadata(expression):
    """Pointer spelling gate used only with an existing actual data address.

    This is not an object-type/name oracle. Bare canonical typedef spellings
    need a proved Address(Location) origin and exact type-preserving chain.
    """
    if not isinstance(expression, dict) or expression.get('pointer_like') is not True:
        return False
    canonical = expression.get('canonical_type')
    return (isinstance(canonical, str) and canonical.strip().endswith('*') and
            not any(token in canonical for token in ('(', ')', '[', ']', '^', '&', '::*', '__attribute__')))


class _Bindings(Mapping):
    def __init__(self, adapter, point):
        self.adapter, self.point = adapter, point

    def __iter__(self):
        return iter(self.adapter.symbols)

    def __len__(self):
        return len(self.adapter.symbols) + 1

    def __getitem__(self, key):
        return self.adapter._binding(key, self.point)

    def get(self, key, default=None):
        result = self.adapter._binding(key, self.point)
        return default if result is None else result


class _Cells(Mapping):
    def __init__(self, adapter, point):
        self.adapter, self.point = adapter, point

    def __iter__(self):
        return iter((*self.adapter.local_locations.values(), *self.adapter.capture_locations))

    def __len__(self):
        return len(self.adapter.local_locations) + len(self.adapter.capture_locations)

    def __getitem__(self, location):
        value = self.adapter._definition(location, self.point)
        if value is None:
            raise KeyError(location)
        return value

    def get(self, location, default=None):
        value = self.adapter._definition(location, self.point)
        return default if value is None else value


class TypedActivation:
    HANDLED_KINDS = frozenset(("cast", "address", "deref", "field", "decl", "param", "this", "call_result", "capture"))

    def __init__(self, function, activation, env, legacy_value=None):
        self.function, self.activation, self.env = function, activation, env
        self.return_locations = env.get("_provenance_returns", {})
        self.legacy_value = legacy_value  # Deliberately unused as provenance fallback.
        self.symbols = set(("this",))
        self.positions, self.definitions = {}, defaultdict(list)
        self.local_locations, self.location_symbols = {}, {}
        self.targets, self.fields = {}, dict(env.get("_provenance_fields", {}))
        self.escaped, self.barriers = set(), defaultdict(list)
        self.capture_writes, self.capture_escaped = set(), set()
        self.capture_cells, self.capture_locations = {}, {}
        self.parameters, self.initial = {}, {}
        self._frames, self._definition_cache, self._resolving = {}, {}, set()
        self.stats = {"events_indexed": 0, "frames_built": 0, "definitions_evaluated": 0}
        blocks = function.get("blocks", [])
        block_ids = {b["id"] for b in blocks}
        indegree = {b: 0 for b in block_ids}
        successors = {}
        for block in blocks:
            successors[block["id"]] = [s for s in block.get("successors", []) if s in block_ids]
            for target in successors[block["id"]]:
                indegree[target] += 1
        ready = [b for b in block_ids if not indegree[b]]
        removed = 0
        while ready:
            block = ready.pop()
            removed += 1
            for target in successors[block]:
                indegree[target] -= 1
                if not indegree[target]:
                    ready.append(target)
        self.has_loop = removed != len(block_ids)
        for block in blocks:
            for index, event in enumerate(block.get("events", [])):
                point = (block["id"], index)
                self.stats["events_indexed"] += 1
                self.positions[id(event)] = point
                if event.get("id"):
                    self.positions[event["id"]] = point
                if event.get("kind") == "call":
                    self.barriers[block["id"]].append(index)
                    for argument in event.get("args", []):
                        while argument.get("kind") == "cast" and argument.get("cast_kind") in ("NoOp", "Qualification"):
                            argument = argument.get("operand", {})
                        if (argument.get("value_category") in ("lvalue", "xvalue") and
                                argument.get("kind") in ("decl", "param") and argument.get("id")):
                            # Potential reference formal; no '&' AST is needed.
                            self.escaped.add(argument["id"])
                        if argument.get("kind") == "capture" and argument.get("value_category") in ("lvalue", "xvalue"):
                            self.capture_escaped.add(argument.get("capture_id", argument.get("id")))
                bindings = event.get("bindings", []) if event.get("kind") == "declare" else []
                if event.get("kind") == "assign":
                    bindings = [{"target": event.get("target"), "value": event.get("value")}]
                for binding in bindings:
                    target = binding.get("target") or {}
                    if target.get("kind") in ("decl", "param") and target.get("id"):
                        symbol = target["id"]
                        self.symbols.add(symbol)
                        self.targets[symbol] = target
                        self.definitions[symbol].append((point, binding.get("value")))
                    if target.get("kind") == "capture":
                        self.capture_writes.add(target.get("capture_id", target.get("id")))
                for raw in walk(event):
                    if raw.get("kind") == "field" and raw.get("id"):
                        self.fields[raw["id"]] = raw.get("name")
                    if raw.get("kind") == "address":
                        base = raw.get("base", {})
                        while base.get("kind") == "cast" and base.get("cast_kind") in ("NoOp", "Qualification"):
                            base = base.get("operand", {})
                        if base.get("kind") in ("decl", "param") and base.get("id"):
                            self.escaped.add(base["id"])
                        if base.get("kind") == "capture":
                            self.capture_escaped.add(base.get("capture_id", base.get("id")))
                    if raw.get("kind") == "lambda":
                        for capture in raw.get("captures", []):
                            if capture.get("mode") == "by_reference" and capture.get("decl"):
                                self.escaped.add(capture["decl"])
                    if raw.get("mode") in ("write", "readwrite"):
                        target = raw.get("resource") or {}
                        if target.get("kind") in ("decl", "param") and target.get("id"):
                            # Unmodeled writes such as ++ are a second/unknown def.
                            symbol = target["id"]
                            if event.get("kind") != "assign":
                                self.definitions[symbol].append((point, None))
                        if target.get("kind") == "capture":
                            self.capture_writes.add(target.get("capture_id", target.get("id")))
        args = env.get("args", [])
        for index, parameter in enumerate(function.get("parameters", [])):
            symbol = parameter.get("id")
            if not symbol:
                continue
            self.symbols.update((symbol, index))
            self.parameters[index] = symbol
            self.targets[symbol] = parameter
            target = external_identity(args[index]) if index < len(args) else None
            reference = parameter.get("reference_kind") in ("lvalue", "rvalue") or parameter.get("type", "").rstrip().endswith("&")
            if (not reference and symbol not in self.definitions and symbol not in self.escaped and
                    (not env.get('_source_consumption_complete_cfg') or self._source_address_no_escape(symbol))):
                scalar=env.get('_source_scalar_argument_values',{}).get(index,{})
                if (env.get('_source_consumption_complete_cfg')is True and parameter.get('pointer_like')is False and parameter.get('reference_kind')=='none' and
                    (env.get('_source_reference_extensions',True)or not scalar.get('source_extension'))and scalar.get('canonical_type')==parameter.get('canonical_type')and isinstance(scalar.get('value'),Value)and not scalar['value'].pointer and scalar['value'].target is None):
                    self.initial[symbol]=scalar['value'];continue
                descriptor = env.get('_provenance_argument_values', {}).get(index)
                proof = descriptor.get('value') if isinstance(descriptor, dict) else None
                exact_type = (isinstance(descriptor, dict) and parameter.get('canonical_type') and
                              parameter.get('canonical_type') == descriptor.get('canonical_type'))
                typed_proof = (isinstance(descriptor, dict) and
                               ((descriptor.get('kind') == 'object_address' and descriptor.get('address_source') and address_pointer_metadata(parameter)) or
                                (descriptor.get('kind') == 'known_pointer_value' and canonical_object_pointer(parameter))))
                if (parameter.get('reference_kind') == 'none' and exact_type and typed_proof and isinstance(proof, Value) and proof.pointer and
                        isinstance(proof.target, (ObjectIdentity, Location))):
                    # The formal has its own local slot. Only this actual
                    # immutable pointer copy retains the proved address.
                    self.initial[symbol] = proof
                    continue
                if target is None:
                    continue
                canonical = parameter.get("canonical_type", parameter.get("type", "")).rstrip()
                pointer = parameter.get("pointer_like") is True if "pointer_like" in parameter else canonical.endswith("*")
                self.initial[symbol] = Value((activation, "parameter", symbol), target if pointer else None, pointer)
        supplied_this = env.get("_provenance_this_identity")
        self.this_identity = supplied_this if isinstance(supplied_this, ObjectIdentity) else external_identity(env.get("this"))
        for symbol in set(self.targets) | set(self.definitions):
            # A compiler/source-backed external slot stays that location.
            # Seeing an assignment does not turn a global into a local cell
            # whose latest value may be propagated as an immutable definition.
            if isinstance(env.get("_provenance_bindings", {}).get(symbol), Location):
                continue
            location = Location(("local_storage", activation, symbol))
            self.local_locations[symbol] = location
            self.location_symbols[location] = symbol
        for identity, descriptor in env.get("_provenance_capture_cells", {}).items():
            if not isinstance(descriptor, dict) or not isinstance(descriptor.get("location"), Location):
                continue
            self.capture_cells[identity] = descriptor
            self.capture_locations[descriptor["location"]] = identity
            field = descriptor.get("field")
            if isinstance(field, dict) and field.get("id") and "name" in field:
                self.fields[field["id"]] = field["name"]
        if env.get('_source_consumption_complete_cfg') is True:
            self._source_address_no_escape(None)  # index actual source escapes once
            self.escaped.update(self._source_address_escape_set)
            # The frozen frontend retains asm AST kind but omits its outputs.
            # Full CFG coverage is not proof that mutable pointer cells survive.
            # Direct this/global storage locations are deliberately retained.
            for event in (e for b in self.function.get('blocks',[])for e in b.get('events',[])if e.get('ast_kind')in('GCCAsmStmt','MSAsmStmt')or e.get('kind')=='asm'):
                assembly=event.get('assembly',{})
                full=(assembly.get('dialect')=='gnu'and isinstance(assembly.get('outputs'),list)and isinstance(assembly.get('inputs'),list)and isinstance(assembly.get('clobbers'),list)and all(isinstance(o,dict)and isinstance(o.get('constraint'),str)and o['constraint'].startswith(('=','+'))and isinstance(o.get('expression'),dict)for o in assembly.get('outputs',[])))
                if not full:
                    self.escaped.update(set(self.targets)|set(self.definitions));continue
                # Explicit register outputs invalidate those locals. A memory
                # clobber also invalidates escaped/address-exposed cells (the
                # source escape analysis below), but cannot modify an
                # unaddressed, non-output scalar held by the compiler.
                for output in assembly['outputs']:
                    expression=output['expression']
                    if expression.get('kind')in('param','decl')and expression.get('id'):self.escaped.add(expression['id'])
                    for raw in walk(expression):
                        if raw.get('kind')=='address':
                            for target in walk(raw.get('base',{})):
                                if target.get('kind')in('param','decl')and target.get('id'):self.escaped.add(target['id'])
            for symbol in self._source_address_escape_set:self.initial.pop(symbol, None)
            for symbol in self.escaped:self.initial.pop(symbol, None)
        self.eligible = frozenset(self.local_locations.values()) | frozenset(self.capture_locations)
        self.source_this_value=(Value((self.activation,'this'),self.this_identity,True)
            if self.env.get('_source_consumption_complete_cfg') is True and self.this_identity else None)

    def _frame(self, point):
        if point not in self._frames:
            state = LocalState(self.activation, _Cells(self, point), self.eligible)
            self._frames[point] = Evaluator(state, _Bindings(self, point), self.return_locations,source_locations=self.env.get('_source_consumption_complete_cfg')is True)
            self._frames[point].source_reference_extensions=(self.env.get("_source_consumption_complete_cfg")is True and self.env.get("_source_reference_extensions",True))
            self.stats["frames_built"] += 1
        return self._frames[point]

    def _binding(self, key, point):
        if key in self.capture_cells:
            return self.capture_cells[key]["location"]
        captures = self.env.get("_provenance_captures", {})
        if key in captures:
            captured = captures[key]
            return captured if isinstance(captured, (Value, Reference, Location, Unknown)) else Unknown("capture_provenance_unproven", key)
        if key == "this":
            if self.source_this_value is not None:return self.source_this_value
            return Value((self.activation, "this"), self.this_identity, True) if self.this_identity else Unknown("this_identity_unproven")
        if isinstance(key, int):
            key = self.parameters.get(key)
        source_binding = self.env.get("_provenance_bindings", {}).get(key)
        if isinstance(source_binding, Location):
            return source_binding
        location = self.local_locations.get(key)
        if location is None:
            return Unknown("binding_not_source_proven", key or "")
        target = self.targets.get(key, {})
        reference = target.get("reference_kind") in ("lvalue", "rvalue") or target.get("type", "").rstrip().endswith("&")
        if reference:
            parameter_locations = self.env.get("_provenance_parameter_locations", {})
            parameter_location = parameter_locations.get(key)
            if isinstance(parameter_location, Location):
                return Reference(parameter_location)
            definition = self._definition(location, point)
            term = definition.value if definition else None
            return Reference(term) if isinstance(term, Location) else term if isinstance(term, (Reference,LocationAlternatives)) else Unknown("reference_location_unproven", key)
        return location

    def _definition(self, location, point):
        if location in self.capture_locations:
            identity = self.capture_locations[location]
            descriptor = self.capture_cells[identity]
            if identity in self.capture_writes or identity in self.capture_escaped or descriptor.get("immutable") is False:
                return Definition(Unknown("capture_written_or_escaped", identity), descriptor.get("origin", identity))
            snapshot = descriptor.get("value")
            if not isinstance(snapshot, (Value, Unknown)) or descriptor.get("origin") is None:
                snapshot = Unknown("capture_snapshot_unproven", identity)
            return Definition(snapshot, descriptor.get("origin", identity))
        symbol = self.location_symbols.get(location)
        if symbol is None:
            return None
        if (self.env.get('_source_consumption_complete_cfg') is True and
                not self._source_address_no_escape(symbol)):
            # Do not fall through to the old same-block definition after a
            # consumer proof was invalidated by a reference to this cell.
            return Definition(Unknown('source_local_cell_escaped', symbol), symbol)
        if symbol in self.initial:
            return Definition(self.initial[symbol], "entry")
        definitions = self.definitions.get(symbol, [])
        target=self.targets.get(symbol,{})
        reference=(target.get('reference_kind')in('lvalue','rvalue')or target.get('type','').rstrip().endswith('&'))
        if (self.env.get('_source_reference_extensions',True) and self.env.get('_source_consumption_complete_cfg')is True and reference and not self.has_loop and
            symbol not in self.escaped and len(definitions)==1):
            source,raw=definitions[0]
            if isinstance(raw,dict)and self._source_address_dominates(source,point,symbol)and symbol not in self._resolving:
                self._resolving.add(symbol)
                try:
                    term=self._frame(source).evaluate(raw).term
                finally:self._resolving.remove(symbol)
                locations=(v.location for v in term.alternatives)if isinstance(term,LocationAlternatives)else (term.location,)if isinstance(term,Reference)else (term,)if isinstance(term,Location)else ()
                locations=tuple(locations)
                def source_storage(location):
                    value=self._location_term(location)
                    def known(t):return isinstance(t,tuple)and bool(t)and t[0]not in('unknown','none','local_storage')and all(not isinstance(v,tuple)or known(v)for v in t[1:])
                    return known(value)
                if locations and all(source_storage(location)for location in locations):
                    # Existing R1 reference proofs retain their ordinary path and
                    # budget. Only the newly established location uses the
                    # exact-source namespace, even when its condition is known.
                    if not isinstance(term,LocationAlternatives):
                        if not hasattr(self,'_reference_baseline'):
                            baseline_env=dict(self.env,_source_reference_extensions=False)
                            self._reference_baseline=TypedActivation(self.function,self.activation,baseline_env)
                        baseline=self._reference_baseline._definition(location,point)
                        if baseline is not None and baseline.value==term:
                            return Definition(term,source)
                        loc=term.location if isinstance(term,Reference)else term
                        return Definition(LocationAlternatives((GuardedLocation(loc),)),source)
                    return Definition(term,source)
        # Consumer-only proof of an immutable addressed storage, never a loaded
        # pointer target. The ordinary typed/local-pointer path is unchanged.
        if (self.env.get('_source_consumption_complete_cfg') is True and
                symbol not in self.escaped and len(definitions) == 1):
            source, raw = definitions[0]
            if isinstance(raw, dict) and raw.get('kind') == 'address' and self._source_address_dominates(source, point, symbol):
                result = self._frame(source).evaluate(raw).term
                if isinstance(result, Address):
                    storage = self._location_term(result.location)
                    def known_storage(term):
                        return (isinstance(term, tuple) and bool(term) and
                                term[0] not in ('unknown', 'none', 'local_storage') and
                                all(not isinstance(x, tuple) or known_storage(x) for x in term[1:]))
                    if known_storage(storage):
                        return Definition(result, source)
        if self.has_loop or symbol in self.escaped or len(definitions) != 1:
            return Definition(Unknown("loop_escape_or_multiple_definitions", symbol), symbol)
        source, raw = definitions[0]
        if source[0] != point[0] or source[1] >= point[1]:
            return Definition(Unknown("definition_not_strictly_before_in_same_block", symbol), symbol)
        if any(source[1] < index < point[1] for index in self.barriers[point[0]]):
            return Definition(Unknown("unknown_call_after_definition", symbol), symbol)
        if symbol in self._resolving:
            return Definition(Unknown("recursive_definition", symbol), symbol)
        if symbol not in self._definition_cache:
            self._resolving.add(symbol)
            try:
                self.stats["definitions_evaluated"] += 1
                result = self._frame(source).evaluate(raw).term
                self._definition_cache[symbol] = Definition(result, source)
            finally:
                self._resolving.remove(symbol)
        return self._definition_cache[symbol]

    def _source_address_dominates(self, source, point, symbol):
        if source[0] == point[0]:
            return source[1] < point[1] and self._source_address_no_escape(symbol)
        if not hasattr(self, '_source_dominators'):
            blocks = self.function.get('blocks', [])
            ids = {b['id'] for b in blocks}
            entry = self.function.get('entry')
            successors = {b['id']: set(b.get('successors', [])) & ids for b in blocks}
            # Finite local proof budget; exceeding it adds no extra fact.
            if entry not in ids or len(ids) > 1024 or sum(map(len, successors.values())) > 8192:
                self._source_dominators = {}
            else:
                reached = set(); todo = [entry]
                while todo:
                    b = todo.pop()
                    if b not in reached:
                        reached.add(b);todo.extend(successors[b])
                preds = {b:set() for b in reached}
                for b in reached:
                    for target in successors[b] & reached:preds[target].add(b)
                dom = {b:({b} if b == entry else set(reached)) for b in reached}
                changed = True
                while changed:
                    changed = False
                    for b in reached - {entry}:
                        value = {b} | (set.intersection(*(dom[p] for p in preds[b])) if preds[b] else set())
                        if value != dom[b]:dom[b] = value;changed = True
                self._source_dominators = dom
        return source[0] in self._source_dominators.get(point[0], set()) and self._source_address_no_escape(symbol)

    def _source_address_no_escape(self, symbol):
        if not hasattr(self, '_source_address_escape_set'):
            def unconsumed(raw, loaded=False):
                if isinstance(raw, list):
                    return set().union(*(unconsumed(x, loaded) for x in raw)) if raw else set()
                if not isinstance(raw, dict):return set()
                if raw.get('kind') == 'cast' and raw.get('cast_kind') == 'LValueToRValue':
                    return unconsumed(raw.get('operand'), True)
                if self.env.get('_source_reference_extensions',True) and raw.get('kind')=='conditional':
                    condition=raw.get('condition',{})
                    scalar_condition=(condition.get('kind')in('decl','param')and condition.get('scalar_value')is True and
                                      condition.get('pointer_like')is False and condition.get('integer_boolean')is True)
                    return (unconsumed(condition,loaded or scalar_condition)|unconsumed(raw.get('true_value'),loaded)|
                            unconsumed(raw.get('false_value'),loaded))
                if raw.get('kind') in ('decl','param'):
                    return {raw['id']} if not loaded and raw.get('id') else set()
                return set().union(*(unconsumed(v, loaded) for v in raw.values())) if raw else set()
            escapes = set()
            for b in self.function.get('blocks', []):
                for event in b.get('events', []):
                    if event.get('kind') == 'call':
                        escapes.update(unconsumed(event.get('args', [])))
                    if event.get('kind') == 'assign':
                        escapes.update(unconsumed(event.get('target')))
                    if event.get('kind') == 'access' and event.get('mode') in ('write','readwrite','read_write'):
                        escapes.update(unconsumed(event.get('resource')))
                    if event.get('kind') == 'declare':
                        # A source glvalue used without L2R can bind a local
                        # reference to this pointer's own cell. A write via
                        # that reference need not mention this symbol again.
                        # Ordinary by-value copies contain actual L2R and do
                        # not trigger this conservative escape.
                        for binding in event.get('bindings', []):escapes.update(unconsumed(binding.get('value')))
                    for raw in walk(event):
                        if raw.get('kind') == 'lambda':
                            for cap in raw.get('captures', []):
                                if cap.get('by_reference') or cap.get('mode') == 'by_reference':
                                    escapes.update(unconsumed(cap))
            self._source_address_escape_set = escapes
        return symbol not in self._source_address_escape_set

    def environment_for(self, raw_event):
        point = self.positions.get(id(raw_event), self.positions.get(raw_event.get("id")))
        # An event absent from this actual activation is never resolved using a
        # convenient later block. It gets an empty, explicitly unknown frame.
        if point is None:
            evaluator = Evaluator(LocalState(self.activation))
        else:
            evaluator = self._frame(point)
        result = dict(self.env)  # fixed-size caller env, not all local bindings.
        result["_facts_version"] = 2
        result["_provenance_evaluator"] = evaluator
        return result

    def handled_assignment(self, raw):
        return raw.get("kind") in ("assign", "declare")

    def handles_value(self, raw):
        return isinstance(raw, dict) and raw.get("kind") in self.HANDLED_KINDS

    def _location_term(self, location):
        if isinstance(location.owner, ObjectIdentity):
            term = location.owner.key
        else:
            term = location.owner
        if not isinstance(term, tuple):
            return ("unknown", "location-owner-not-graph-term")
        for identity in location.path:
            if isinstance(identity,tuple)and identity[:1]==('fixed_array_element',):
                term=('array_element',term,*identity[1:]);continue
            name = self.fields.get(identity)
            if name is None:
                return ("unknown", "field-identity-or-name-missing", identity)
            term = ("field", term, identity, name)
        return term

    def location(self, raw_event_resource, raw_event=None):
        if raw_event is None:
            # Field locations rooted at actual this/immutable input do not need
            # a source position. Local definitions do, so remain unknown here.
            evaluator = self._frame(("<no-event>", -1))
        else:
            evaluator = self.environment_for(raw_event)["_provenance_evaluator"]
        result = evaluator.evaluate(raw_event_resource).term
        if isinstance(result, Reference):
            result = result.location
        if isinstance(result, Location):
            return self._location_term(result)
        if isinstance(result, Unknown):
            return as_term(result)
        return ("unknown", "resource-is-value-not-location")
