"""Small, conservative typed provenance and owner-token facts.

This module does not solve points-to, invent allocation generations, or merge
mutable storage with values.  v1 expressions are deliberately not upgraded by
guessing an implicit cast.  A graph adapter must bypass legacy UF assignment
union for every expression for which ``value`` returns a non-None result.
"""
from dataclasses import dataclass, field
from typing import Hashable, Mapping
import re


def canonical_object_pointer(expression):
    """Conservative compiler canonical-type gate, not a C++ type parser.

    Complex/unsupported pointer spellings stay unknown. In particular generic
    pointer_like alone also covers function pointers and reference expressions.
    """
    if not isinstance(expression, dict) or expression.get("pointer_like") is not True:
        return False
    canonical = expression.get("canonical_type")
    if not isinstance(canonical, str) or not canonical.strip():
        return False
    if any(token in canonical for token in ("(", ")", "[", "]", "^", "::*", "__attribute__")):
        return False
    spelling = re.sub(r"\b(?:const|volatile|restrict|__restrict|__restrict__)\b", "", canonical).strip()
    if not spelling.endswith("*"):
        return False
    while spelling.endswith("*"):
        spelling = spelling[:-1].rstrip()
    if "*" in spelling:
        return False
    spelling = " ".join(spelling.split())
    primitives = {"void", "bool", "_Bool", "char", "signed char", "unsigned char", "short", "short int",
                  "unsigned short", "unsigned short int", "int", "unsigned int", "long", "long int",
                  "unsigned long", "unsigned long int", "long long", "long long int", "unsigned long long",
                  "unsigned long long int", "float", "double", "long double", "wchar_t", "char8_t", "char16_t", "char32_t"}
    if spelling in primitives:
        return True
    return bool(re.fullmatch(r"(?:struct|class|union|enum)\s+[\w:][\w:\s<>,]*", spelling) and
                spelling.count("<") == spelling.count(">"))


def canonical_record_pointer(expression):
    """Only a single compiler-spelled C++ record pointer has base subobjects."""
    if not canonical_object_pointer(expression):return False
    spelling=re.sub(r"\b(?:const|volatile|restrict|__restrict|__restrict__)\b", "", expression['canonical_type']).strip()
    return spelling.count('*')==1 and bool(re.fullmatch(r"(?:struct|class)\s+[\w:][\w:\s<>,]*\s*\*",spelling))


@dataclass(frozen=True)
class Unknown:
    reason: str
    origin: Hashable = ""


@dataclass(frozen=True)
class ObjectIdentity:
    """An identity supplied by actual source/entry evidence, not an allocsite."""
    key: Hashable


@dataclass(frozen=True)
class Location:
    owner: Hashable
    path: tuple = ()

    def member(self, identity):
        return Location(self.owner, self.path + (identity,))


@dataclass(frozen=True)
class Reference:
    location: Location


@dataclass(frozen=True)
class GuardedLocation:
    location: Location
    conditions: tuple = ()


@dataclass(frozen=True)
class LocationAlternatives:
    """Finite exact source lvalue choices, never a pointee/UF union."""
    alternatives: tuple


def merge_source_conditions(left, right):
    values = {}
    for token, polarity in (*left, *right):
        if type(polarity) is not bool or token in values and values[token] != polarity:
            return None
        values[token] = polarity
    return tuple(sorted(values.items(), key=lambda item: repr(item[0]))) if len(values) <= 4 else None


def location_alternatives(values):
    unique = tuple(dict.fromkeys(values))
    if not unique or len(unique) > 4 or any(not isinstance(v.location, Location) for v in unique):
        return Unknown('source_location_alternative_limit_or_kind')
    if len(unique) == 1 and not unique[0].conditions:
        return unique[0].location
    return LocationAlternatives(unique)


@dataclass(frozen=True)
class Address:
    location: Location


@dataclass(frozen=True)
class Value:
    identity: Hashable
    target: ObjectIdentity | Location | Unknown | None = None
    pointer: bool = False
    source_view_of: object = None


@dataclass(frozen=True)
class Read:
    expression: Hashable
    location: Location


@dataclass(frozen=True)
class Evaluation:
    term: object
    reads: tuple = ()


@dataclass(frozen=True)
class Definition:
    value: object
    origin: Hashable


@dataclass(frozen=True)
class LocalState:
    """Single-definition, nonescaping local cells only; no memory SSA.

    A second store invalidates the cell even when a more powerful analysis
    could prove its value.  Previously loaded immutable snapshots are untouched.
    """
    activation: Hashable
    cells: Mapping = field(default_factory=dict)
    eligible: frozenset = frozenset()

    def local(self, location):
        return LocalState(self.activation, dict(self.cells), self.eligible | {location})

    def store(self, location, value, origin):
        cells = dict(self.cells)
        if location not in self.eligible:
            cells[location] = Definition(Unknown("shared_or_escaping_slot", origin), origin)
        elif location in cells:
            cells[location] = Definition(Unknown("multiple_definitions", origin), origin)
        else:
            cells[location] = Definition(value, origin)
        return LocalState(self.activation, cells, self.eligible)

    def invalidate(self, locations=None, reason="unknown_call", origin=""):
        cells = dict(self.cells)
        affected = set(self.eligible) if locations is None else set(locations)
        for location in affected:
            cells[location] = Definition(Unknown(reason, origin), origin)
        return LocalState(self.activation, cells, self.eligible)

    def load(self, location, origin, pointer=False):
        if location not in self.eligible:
            return Value((self.activation, origin), Unknown("shared_or_escaping_load", origin), pointer)
        definition = self.cells.get(location)
        if definition is None:
            return Value((self.activation, origin), Unknown("missing_definition", origin), pointer)
        if isinstance(definition.value, Unknown):
            return Value((self.activation, origin), definition.value, pointer)
        return definition.value

    def join(self, other, origin="join"):
        if self.activation != other.activation:
            raise ValueError("Local states cannot cross activation")
        cells = {}
        for location in set(self.cells) | set(other.cells):
            left, right = self.cells.get(location), other.cells.get(location)
            cells[location] = left if left is not None and left == right else Definition(Unknown("branch_definitions", origin), origin)
        return LocalState(self.activation, cells, self.eligible & other.eligible)


class Evaluator:
    """Evaluate v2 compiler facts using explicit binding and return-location maps.

    ``bindings`` maps decl/param/capture identities to locations, references or
    immutable values.  ``returns`` maps call-result keys to evidenced returned
    locations/values.  It must never contain selected lookup-result aliases.
    """
    def __init__(self, state, bindings=None, returns=None, max_depth=64, source_locations=False):
        self.state = state
        self.bindings = bindings if bindings is not None else {}
        # The graph links actual callees after caller frames are created.
        # Preserve the identity of an initially empty source-backed return map.
        self.returns = returns if returns is not None else {}
        self.evaluations = 0
        self.max_depth = max_depth
        self._depth = 0
        self.source_locations=source_locations is True
        self.source_reference_extensions=False

    def evaluate(self, raw):
        self.evaluations += 1
        if self._depth >= self.max_depth:
            return Evaluation(Unknown("expression_depth_limit"))
        self._depth += 1
        try:
            return self._evaluate(raw)
        finally:
            self._depth -= 1

    def _evaluate(self, raw):
        if not isinstance(raw, dict):
            return Evaluation(Unknown("missing_expression"))
        kind = raw.get("kind")
        origin = raw.get("expr_id", raw.get("key", ""))
        if self.source_locations and kind in ('conditional','statement_expression','constant_expression','binary_value','binary_condition','unary_condition'):
            from .scalar_expressions import evaluate
            return evaluate(self,raw)
        if kind in ("decl", "param", "capture", "this"):
            key = raw.get("capture_id", raw.get("id")) if kind == "capture" else raw.get("id", "this" if kind == "this" else raw.get("index"))
            bound = self.bindings.get(key, Unknown("unbound_expression", origin))
            if kind == "capture" and raw.get("value_category") in ("lvalue", "xvalue") and isinstance(bound, Value):
                return Evaluation(Unknown("capture_lvalue_needs_field_location", origin))
            return Evaluation(bound)
        if kind == "field":
            base = self.evaluate(raw.get("base"))
            term = base.term
            if isinstance(term, LocationAlternatives) and raw.get('id'):
                return Evaluation(location_alternatives(tuple(GuardedLocation(v.location.member(raw['id']), v.conditions)
                                                       for v in term.alternatives)), base.reads)
            if isinstance(term, Reference):
                term = term.location
            if isinstance(term, Address):
                term = term.location
            if isinstance(term, Value) and isinstance(term.target, ObjectIdentity):
                term = Location(term.target)
            if isinstance(term, Location) and raw.get("id"):
                return Evaluation(term.member(raw["id"]), base.reads)
            return Evaluation(Unknown("field_owner_unknown", origin), base.reads)
        if kind == "address":
            base = self.evaluate(raw.get("base"))
            term = base.term.location if isinstance(base.term, Reference) else base.term
            return Evaluation(Address(term) if isinstance(term, Location) else Unknown("address_location_unknown", origin), base.reads)
        if kind == "deref":
            base = self.evaluate(raw.get("base"))
            term = base.term
            if isinstance(term, Address):
                return Evaluation(term.location, base.reads)
            if isinstance(term, Value) and term.pointer:
                target = term.target
                if isinstance(target, ObjectIdentity):
                    return Evaluation(Location(target), base.reads)
                if isinstance(target, Location):
                    return Evaluation(target, base.reads)
            return Evaluation(Unknown("deref_target_unknown", origin), base.reads)
        if kind == 'index' and self.source_locations:
            base=raw.get('base',{})
            while base.get('kind')=='cast' and base.get('cast_kind')=='NoOp':base=base.get('operand',{})
            if base.get('kind')!='cast' or base.get('cast_kind')!='ArrayToPointerDecay':return Evaluation(Unknown('fixed_array_decay_missing',origin))
            array=base.get('operand',{});dims=re.findall(r'\[([0-9]+)\]',array.get('canonical_type',''));layout=array.get('storage_layout',{})
            size=layout.get('size_bits');count=int(dims[0])if len(dims)==1 else 0
            if not (0<count<=256 and isinstance(size,int) and not isinstance(size,bool) and size>0 and size%count==0 and layout.get('pointer_like')is False):return Evaluation(Unknown('fixed_array_layout_missing',origin))
            address=self.evaluate(array);location=address.term.location if isinstance(address.term,Reference)else address.term
            index=self.evaluate(raw.get('index',{}));term=index.term
            if not isinstance(location,Location) or not isinstance(term,Value) or term.pointer or term.target is not None:return Evaluation(Unknown('array_address_or_scalar_index_unknown',origin))
            identity=term.identity
            if isinstance(identity,tuple)and identity[:1]==('literal',):
                try:integer=int(identity[1])
                except (ValueError,TypeError):return Evaluation(Unknown('array_integer_unknown',origin))
                if not 0<=integer<count:return Evaluation(Unknown('array_index_outside_layout',origin))
                token=('constant_index',integer)
            elif isinstance(identity,tuple)and identity[0]in('source_scalar','source_integral_cast'):
                token=('symbolic_index',identity)
            else:return Evaluation(Unknown('array_index_origin_unknown',origin))
            # Same symbolic input denotes the same element, without choosing a
            # numeric value. The result is a conditional valid-element location,
            # not a proof of bounds, a loaded pointee, or a lifetime generation.
            return Evaluation(location.member(('fixed_array_element',token,size//count,count)),address.reads+index.reads)
        if kind == "call_result":
            result = self.returns.get(raw.get("key"))
            if result is None:
                return Evaluation(Unknown("return_provenance_missing", origin))
            if raw.get("returns_reference"):
                if isinstance(result, Location):
                    result = Reference(result)
                if not isinstance(result, Reference):
                    return Evaluation(Unknown("reference_return_location_missing", origin))
            elif isinstance(result, Reference):
                return Evaluation(Unknown("return_category_mismatch", origin))
            return Evaluation(result)
        if kind == "cast":
            base = self.evaluate(raw.get("operand"))
            cast = raw.get("cast_kind", "").removeprefix("CK_")
            term = base.term.location if isinstance(base.term, Reference) else base.term
            if cast == "LValueToRValue":
                if not origin or not isinstance(term, Location):
                    return Evaluation(Unknown("load_location_or_expr_missing", origin), base.reads)
                pointer = raw.get("pointer_like") is True
                loaded = self.state.load(term, origin, pointer)
                return Evaluation(loaded, base.reads + (Read(origin, term),))
            if cast in ("NoOp", "Qualification"):
                return base
            if cast=='IntegralCast' and self.source_locations and isinstance(base.term,Value)and not base.term.pointer and base.term.target is None:
                from .scalar_expressions import integer,converted
                number=integer(base.term)
                if number is not None:
                    result=converted(raw,number)
                    if result is not None:return Evaluation(Value(('literal',result)),base.reads)
                identity=base.term.identity
                if isinstance(identity,tuple)and identity[0]in('source_scalar','source_integral_cast')and raw.get('canonical_type'):
                    return Evaluation(Value(('source_integral_cast',raw['canonical_type'],identity)),base.reads)
            if cast == "BitCast" and canonical_object_pointer(raw) and canonical_object_pointer(raw.get("operand")):
                if isinstance(base.term, Address) or (isinstance(base.term, Value) and base.term.pointer and
                        isinstance(base.term.target, (ObjectIdentity, Location))):
                    # Preserve an already evidenced address only. This says
                    # nothing about target type validity, lifetime or epochs.
                    return base
            if cast == "UserDefinedConversion":
                operand = raw.get("operand", {})
                canonical = raw.get("canonical_type")
                category = raw.get("value_category")
                if (operand.get("kind") == "call_result" and operand.get("returns_reference") is True and
                        isinstance(base.term, Reference) and canonical and canonical == operand.get("canonical_type") and
                        category in ("lvalue", "xvalue") and category == operand.get("value_category")):
                    # The conversion function already ran. This compiler cast
                    # only wraps that proved reference result; it performs no
                    # load, ownership acquisition or identity union.
                    return base
            if cast in ("DerivedToBase", "UncheckedDerivedToBase", "BaseToDerived"):
                adjustment = raw.get("pointer_adjustment", {})
                if adjustment.get("known") is True and adjustment.get("offset_bits") == 0:
                    # Compiler-proven zero-offset physical view only; not an
                    # allocation-generation, dynamic-type or lifetime proof.
                    return base
                if (self.source_locations and canonical_record_pointer(raw)and canonical_record_pointer(raw.get('operand'))and adjustment.get('known')is True and isinstance(adjustment.get('offset_bits'),int)and not isinstance(adjustment.get('offset_bits'),bool)and
                    isinstance(base.term,Value)and base.term.pointer and isinstance(base.term.target,ObjectIdentity)):
                    offset=adjustment['offset_bits'];target=ObjectIdentity(('source_pointer_view',base.term.target.key,offset,raw.get('canonical_type','')))
                    return Evaluation(Value(('source_pointer_view',base.term.identity,offset),target,True,base.term),base.reads)
            return Evaluation(Unknown("unsupported_cast:" + cast, origin), base.reads)
        if kind == "literal":
            return Evaluation(Value(("literal", raw.get("constant_integer", raw.get("text"))), pointer=raw.get("pointer_like") is True))
        return Evaluation(Unknown("unsupported_expression:" + str(kind), origin))


def as_term(value):
    """Hashable tagged terms for a graph adapter; tags are not UF projections."""
    if isinstance(value, Unknown):
        return ("unknown", "typed-provenance", value.reason, value.origin)
    if isinstance(value, ObjectIdentity):
        return ("object_identity", value.key)
    if isinstance(value, Location):
        owner = as_term(value.owner) if isinstance(value.owner, ObjectIdentity) else value.owner
        return ("storage_location", owner, value.path)
    if isinstance(value, Reference):
        return ("reference_location", as_term(value.location))
    if isinstance(value, Address):
        return ("storage_address", as_term(value.location))
    if isinstance(value, Value):
        if value.pointer and (value.target is None or isinstance(value.target, Unknown)):
            # Existing engine unknown checks are top-level. Never disguise an
            # unknown runtime pointee as a known pointer_value object term.
            reason = value.target.reason if isinstance(value.target, Unknown) else "target_not_exported"
            return ("unknown", "typed-pointer-target", value.identity, reason)
        return ("pointer_value" if value.pointer else "scalar_value", value.identity,
                as_term(value.target) if value.target is not None else ("unknown", "target_not_exported"))
    return ("unknown", "unsupported_typed_term")


def pointee_term(value):
    """Explicit event-resource projection; never use equality/UF to do this.

    A Reference is a location alias, not an implicitly loaded pointer. Taking
    an Address identifies addressed storage without inventing a load.
    """
    if isinstance(value, Value) and value.pointer:
        if isinstance(value.target, (ObjectIdentity, Location)):
            return as_term(value.target)
        return as_term(Unknown("runtime_pointee_unknown", value.identity))
    if isinstance(value, Address):
        return as_term(value.location)
    return as_term(Unknown("not_a_pointer_value"))


def typed_expression(raw, facts_version=None):
    """Opt in from graph container facts_version, never infer from spelling."""
    return isinstance(raw, dict) and (facts_version == 2 or raw.get("facts_version") == 2)


def value(raw, env, activation, fallback=None):
    """Opt-in graph hook; None means v1/unhandled, unknown means v2 unresolved.

    ``fallback`` is intentionally never used to recover missing typed facts.
    env['_provenance_evaluator'] must belong to this activation.  The caller
    owns event Read materialization (native already emits v2 read events).
    """
    if not typed_expression(raw, env.get("_facts_version")):
        return None
    evaluator = env.get("_provenance_evaluator")
    if evaluator is None or evaluator.state.activation != activation:
        return as_term(Unknown("typed_environment_missing", raw.get("expr_id", "")))
    return as_term(evaluator.evaluate(raw).term)


@dataclass(frozen=True)
class OwnerFact:
    owner_kind: str
    resource: Hashable
    operation: str
    source_event: Hashable
    source_verified: bool = False
    success: bool | None = None
    control_block: Hashable | None = None


@dataclass(frozen=True)
class Retention:
    token: Hashable
    resource: Hashable
    owner_kind: str
    origin: Hashable
    scope_start: Hashable
    scope_end: Hashable | None
    source_token: Hashable | None = None
    operation: str = "acquire"
    control_block: Hashable | None = None


@dataclass(frozen=True)
class RetirementFact:
    """Actual release mechanism, not an inference from same pointee/type."""
    resource: Hashable
    event: Hashable
    operation: str
    control_block: Hashable | None = None
    owner_kind: str | None = None
    source_verified: bool = False
    retiring_token: Hashable | None = None


@dataclass(frozen=True)
class LifetimeCFG:
    """Caller-validated complete sequential lifetime CFG, not a spawn graph.

    Nodes denote event *pre* states. Cross-context closure/task lifetime must
    use a separate source-backed program.retention_covers oracle instead.
    """
    nodes: frozenset
    edges: tuple
    entries: frozenset
    complete: bool = True
    single_context: bool = True


class RetentionLedger:
    """One token per real owner handle, never a numeric refcount proof."""
    OWNER_KINDS = frozenset(("shared_owner", "intrusive_owner"))

    def __init__(self):
        self.retentions = {}
        self.releases = {}
        self.ownership_edges = []
        self.diagnostics = []
        self._cache = {}

    def acquire(self, token, resource, owner_kind, origin, scope_start,
                scope_end=None, provenance=None):
        fact = provenance
        if not (isinstance(fact, OwnerFact) and fact.source_verified and
                fact.success is True and fact.owner_kind == owner_kind and
                fact.resource == resource and fact.source_event == origin and
                fact.operation == "owner_construct" and owner_kind in self.OWNER_KINDS and
                scope_start == origin and token is not None and self._known_resource(resource)):
            self.diagnostics.append(("unproven_owner_acquire", token, origin))
            return None
        return self._add(Retention(token, resource, owner_kind, origin, scope_start,
                                   scope_end, control_block=fact.control_block))

    @staticmethod
    def _known_resource(resource):
        if resource is None or isinstance(resource, Unknown):
            return False
        if isinstance(resource, ObjectIdentity):
            return RetentionLedger._known_resource(resource.key)
        if isinstance(resource, tuple):
            return bool(resource) and resource[0] not in ("unknown", "literal", "none", "scalar_value") and all(RetentionLedger._known_resource(x) for x in resource)
        return True

    def _add(self, retention):
        if retention.token in self.retentions:
            raise ValueError("An owner token cannot be reused for another handle lifetime")
        self.retentions[retention.token] = retention
        self._cache.clear()
        return retention

    def copy(self, token, new_token, origin, scope_end=None, provenance=None):
        return self._derived(token, new_token, origin, "copy", scope_end, provenance)

    def transfer(self, token, new_token, origin, scope_end=None, provenance=None):
        return self._derived(token, new_token, origin, "move", scope_end, provenance)

    def _derived(self, token, new_token, origin, operation, scope_end, provenance):
        source = self.retentions.get(token)
        fact = provenance
        if not (source and isinstance(fact, OwnerFact) and fact.source_verified and
                fact.success is True and fact.source_event == origin and
                fact.operation == "owner_" + operation and
                fact.owner_kind == source.owner_kind and fact.resource == source.resource and
                fact.control_block == source.control_block and
                new_token is not None):
            self.diagnostics.append(("unproven_owner_" + operation, new_token, origin))
            return None
        result = self._add(Retention(new_token, source.resource, source.owner_kind,
                                     origin, origin, scope_end, token, operation, source.control_block))
        if operation == "move":
            # The source-only query slice must see the move-out too.
            self.release(token, origin)
        return result

    def release(self, token, origin):
        if token not in self.retentions:
            self.diagnostics.append(("unknown_owner_release", token, origin))
            return None
        self.releases.setdefault(token, set()).add(origin)
        self._cache.clear()
        return True

    def capture(self, record, origin, scope_end=None, provenance=None):
        """Capture syntax is not ownership. Only proven actual copy/move counts."""
        if record.get("mode") not in ("by_value", "init"):
            self.diagnostics.append(("non_owning_capture", record.get("mode"), origin))
            return None
        field_identity = record.get("field")
        if isinstance(field_identity, dict):
            field_identity = field_identity.get("id")
        if record.get("closure") is None or field_identity is None:
            self.diagnostics.append(("capture_instance_missing", origin))
            return None
        source = self.retentions.get(record.get("owner_token"))
        if source is None or source.resource != record.get("pointee"):
            self.diagnostics.append(("capture_owner_or_resource_unproven", origin))
            return None
        operation = record.get("owner_operation")
        if operation not in ("copy", "move"):
            self.diagnostics.append(("capture_operation_unproven", origin))
            return None
        destination = ("capture_owner", record.get("closure"), field_identity)
        method = self.copy if operation == "copy" else self.transfer
        return method(source.token, destination, origin, scope_end, provenance)

    def relates_owner_child(self, owner, child, relation, origin):
        """devres/parent ownership is a relation, not identity or child Pin."""
        self.ownership_edges.append((owner, child, relation, origin))

    def _states(self, cfg, selected):
        tokens_set = set(selected)
        pending = list(tokens_set)
        while pending:
            source = self.retentions[pending.pop()].source_token
            if source is not None and source not in tokens_set:
                tokens_set.add(source)
                pending.append(source)
        cache_key = (cfg, frozenset(tokens_set))
        if cache_key in self._cache:
            return self._cache[cache_key]
        if not cfg.complete or not cfg.single_context or not cfg.entries or not cfg.entries <= cfg.nodes:
            return None
        tokens = tuple(t for t in self.retentions if t in tokens_set)
        selected_retentions = {t: self.retentions[t] for t in tokens}
        actions = {}
        for token, retention in selected_retentions.items():
            if retention.scope_start not in cfg.nodes:
                return None
            actions.setdefault(retention.scope_start, []).append((token, retention))
            ends = set(self.releases.get(token, ()))
            if retention.scope_end is not None:
                ends.add(retention.scope_end)
            if not ends <= cfg.nodes:
                return None
        successors = {n: [] for n in cfg.nodes}
        for left, right in cfg.edges:
            if left not in cfg.nodes or right not in cfg.nodes:
                return None
            successors[left].append(right)
        # Repeated static acquire/copy sites are not distinct dynamic tokens.
        # Reject cycles locally instead of pretending an iteration generation.
        indegree = {n: 0 for n in cfg.nodes}
        for targets in successors.values():
            for target in targets:
                indegree[target] += 1
        ready = [n for n in cfg.nodes if not indegree[n]]
        visited = 0
        while ready:
            current = ready.pop()
            visited += 1
            for target in successors[current]:
                indegree[target] -= 1
                if not indegree[target]:
                    ready.append(target)
        if visited != len(cfg.nodes):
            return None
        incoming = {n: {t: frozenset() for t in tokens} for n in cfg.nodes}
        for node in cfg.entries:
            incoming[node] = {t: frozenset((False,)) for t in tokens}
        queue = list(cfg.entries)
        queued = set(queue)
        while queue:
            node = queue.pop()
            queued.remove(node)
            before = incoming[node]
            after = dict(before)
            for token, retention in actions.get(node, ()):
                after[token] = before[retention.source_token] if retention.source_token is not None else frozenset((True,))
                if retention.operation == "move":
                    after[retention.source_token] = frozenset((False,))
            for token, retention in selected_retentions.items():
                if node in self.releases.get(token, ()) or node == retention.scope_end:
                    after[token] = frozenset((False,))
            for successor in successors[node]:
                joined = {t: incoming[successor][t] | after[t] for t in tokens}
                if joined != incoming[successor]:
                    incoming[successor] = joined
                    if successor not in queued:
                        queue.append(successor)
                        queued.add(successor)
        self._cache[cache_key] = incoming
        return incoming

    def holds_at(self, resource, node, program, token=None):
        """True is a live modeled capability; never infer global no-Pin.

        False only means the selected known tokens are inactive. No owner
        facts yields None: caller references/RCU may be outside this ledger.
        """
        candidates = [r for t, r in self.retentions.items() if r.resource == resource and (token is None or t == token)]
        if not candidates:
            return None
        oracle = getattr(program, "retention_covers", None)
        if callable(oracle):
            results = [oracle(r, node, self) for r in candidates]
        else:
            cfg = program if isinstance(program, LifetimeCFG) else getattr(program, "retention_cfg", None)
            if not isinstance(cfg, LifetimeCFG):
                return None
            states = self._states(cfg, [r.token for r in candidates])
            if states is None or node not in states:
                return None
            results = []
            for retention in candidates:
                possibilities = states[node][retention.token]
                results.append(True if possibilities == {True} else False if possibilities == {False} else None)
        if any(result is True for result in results):
            return True
        return False if all(result is False for result in results) else None

    def covers_retirement(self, resource, node, retirement, program):
        """A live handle only protects compatible owner-mediated retirement.

        ``node`` is the use/interval point being protected. Interval continuity
        and Borrow source are still the caller's obligations. True cannot
        protect against an independent control block or explicit raw free.
        """
        if not isinstance(retirement, RetirementFact) or not retirement.source_verified:
            return None
        if retirement.resource != resource:
            return False
        if retirement.operation in ("raw_free", "raw_delete"):
            return False
        if (retirement.operation != "owner_final_release" or
                retirement.owner_kind not in self.OWNER_KINDS or
                not self._known_resource(retirement.control_block)):
            return None
        candidates = [r for r in self.retentions.values() if r.resource == resource]
        if not candidates:
            return None
        compatible = [r for r in candidates if r.control_block == retirement.control_block and
                      r.owner_kind == retirement.owner_kind and self._known_resource(r.control_block)]
        if not compatible:
            return None if any(not self._known_resource(r.control_block) for r in candidates) else False
        retired = self.retentions.get(retirement.retiring_token)
        if (retired is None or retired.resource != resource or
                retired.control_block != retirement.control_block or
                retired.owner_kind != retirement.owner_kind or
                retirement.event not in self.releases.get(retired.token, ())):
            # Never let a release missing from the modeled lifetime leave the
            # very same retiring owner apparently active at a later Use.
            return None
        results = [self.holds_at(resource, node, program, token=r.token) for r in compatible]
        return True if any(x is True for x in results) else False if all(x is False for x in results) else None
