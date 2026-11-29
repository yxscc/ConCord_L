"""Additive, success-only local pointer evidence; never a primary graph adapter.

The caller supplies independently source-proved inputs, never legacy UF representatives.
Unsupported evidence is a local NoFact. No mutation of primary events, bindings or topology.
"""
from collections import Counter
from dataclasses import dataclass
from concord.protocol.provenance import (ObjectIdentity, Location, Reference, Address,
                                        Value, Unknown, as_term)
from concord.protocol.typed_activation import TypedActivation

SOURCE_KINDS = frozenset(("entry_object", "actual_this", "actual_address", "immutable_copy",
                          "actual_reference_argument", "actual_return", "compiler_global"))


def source_descriptor(value, kind, origin, **metadata):
    """Explicit evidence envelope, not an assertion of arbitrary pointee equality."""
    return {"value": value, "source": {"kind": kind, "origin": origin}, **metadata}


def known_term(term):
    if isinstance(term, tuple):
        return bool(term) and term[0] not in ("unknown", "none") and all(known_term(x) for x in term[1:])
    return term is not None


def proved(descriptor, kinds=SOURCE_KINDS):
    if not isinstance(descriptor, dict):
        return False
    source = descriptor.get("source", {})
    return source.get("kind") in kinds and bool(source.get("origin"))


@dataclass(frozen=True)
class LocalPointerFact:
    kind: str
    activation: str
    metadata_event: str
    primary_event: str | None
    location: tuple | None
    value: tuple | None
    proof: dict

    def serialize(self):
        return {"kind": self.kind, "activation": self.activation,
                "metadata_event": self.metadata_event, "primary_event": self.primary_event,
                "location": self.location, "value": self.value, "proof": dict(self.proof)}


@dataclass(frozen=True)
class SidecarResult:
    facts: tuple = ()
    reason: str | None = None

    @property
    def status(self):
        return "success" if self.facts else "unsupported"

    def serialize(self):
        return {"status": self.status, "facts": [f.serialize() for f in self.facts],
                "reason": self.reason}


class LocalPointerSidecar:
    """Read r2 metadata in an isolated proof instance, leaving old analysis intact.

    source_environment fields are evidence envelopes: this, parameters[index],
    references[symbol], bindings[symbol], returns[call-result-key]. A missing or
    unsupported envelope never borrows identity from a primary value or UF.
    primary_event_ids is an explicit unique NativeLayers mapping; missing keys
    create supplemental evidence only, never reinterpret an address-only old node.
    """
    def __init__(self, function, activation, source_environment=None,
                 primary_event_ids=None, facts_version=2, sequence_complete=False):
        self.function, self.activation = function, activation
        self.primary_event_ids = dict(primary_event_ids or {})
        self.facts_version = facts_version
        self.sequence_complete = sequence_complete is True
        self._results, self._facts = {}, []
        self.stats = Counter(attempted_events=0, success_events=0,
                             unsupported_events=0, partial_events=0, facts=0)
        self.reasons = Counter()
        source = source_environment or {}
        parameters = function.get("parameters", [])
        # Never install this adapter in the supplied/primary environment.
        env = {"args": [("unknown", "sidecar-input", i) for i in range(len(parameters))]}
        this = source.get("this")
        if proved(this, ("entry_object", "actual_this", "actual_address")) and isinstance(this.get("value"), ObjectIdentity):
            env["_provenance_this_identity"] = this["value"]
        hints = {}
        for index, descriptor in source.get("parameters", {}).items():
            if not proved(descriptor, ("entry_object", "actual_address", "immutable_copy")):
                continue
            value = descriptor.get("value")
            if (not isinstance(index, int) or index >= len(parameters) or index < 0 or
                    not isinstance(value, Value) or not value.pointer or
                    not isinstance(value.target, (ObjectIdentity, Location))):
                continue
            source_kind = descriptor["source"]["kind"]
            hints[index] = {"value": value, "canonical_type": descriptor.get("canonical_type"),
                            "kind": "object_address" if source_kind == "actual_address" else "known_pointer_value",
                            "address_source": descriptor["source"]["origin"] if source_kind == "actual_address" else None}
        env["_provenance_argument_values"] = hints
        refs = {key: desc["value"] for key, desc in source.get("references", {}).items()
                if proved(desc, ("actual_reference_argument",)) and isinstance(desc.get("value"), Location)}
        env["_provenance_parameter_locations"] = refs
        env["_provenance_bindings"] = {key: desc["value"] for key, desc in source.get("bindings", {}).items()
                                      if proved(desc, ("compiler_global",)) and isinstance(desc.get("value"), Location)}
        env["_provenance_fields"] = {key: name for key, name in source.get("field_names", {}).items()
                                     if isinstance(key, str) and isinstance(name, str)}
        env["_provenance_returns"] = {key: desc["value"] for key, desc in source.get("returns", {}).items()
                                     if proved(desc, ("actual_return",)) and isinstance(desc.get("value"), (Reference, Location, Value))}
        self._adapter = TypedActivation(function, activation, env)
        if not self.sequence_complete:
            # Missing writes/calls/escapes cannot prove a local immutable value.
            # Stable source storage/this/reference locations may still add facts.
            self._adapter.initial.clear()
            self._adapter.escaped.update(self._adapter.local_locations)

    def _fact(self, kind, event, location=None, value=None, **proof):
        event_id = event.get("id", "")
        correspondence = self.primary_event_ids.get(event_id)
        if isinstance(correspondence, dict):
            primary_event = correspondence.get("id") if correspondence.get("same_source_operation") is True else None
            if kind == "actual_read" and correspondence.get("primary_is_actual_read") is not True:
                primary_event = None
        else:
            primary_event = correspondence if kind != "actual_read" else None
        return LocalPointerFact(kind, self.activation, event_id,
                                primary_event, location, value,
                                {"basis": "isolated compiler/source proof", "facts_version": self.facts_version,
                                 "not_a_lifetime_or_alias_guarantee": True,
                                 "complete_metadata_sequence": self.sequence_complete, **proof})

    def facts_for(self, event):
        key = id(event)
        if key in self._results:
            return self._results[key]
        self.stats["attempted_events"] += 1
        facts, reason = [], None
        if self.facts_version != 2:
            reason = "metadata_is_not_v2"
        elif not event.get("id"):
            reason = "metadata_event_identity_missing"
        elif id(event) not in self._adapter.positions:
            reason = "event_not_in_source_activation"
        else:
            evaluator = self._adapter.environment_for(event)["_provenance_evaluator"]
            resource = event.get("resource")
            if resource is not None:
                location = self._adapter.location(resource, event)
                if known_term(location):
                    facts.append(self._fact("storage_location", event, location=location))
                    # L2R alone is read evidence; address/reference/member exposure is not.
                    actual_read = (event.get("kind") == "access" and event.get("mode") == "read" and
                                   event.get("implicit") == "compiler_lvalue_to_rvalue" and
                                   event.get("cast_kind") == "LValueToRValue" and bool(event.get("expr_id")))
                    if actual_read:
                        facts.append(self._fact("actual_read", event, location=location,
                                                value=("loaded_value", self.activation, event["expr_id"]),
                                                expression_id=event["expr_id"]))
                else:
                    reason = "resource_location_unproved"
            value = event.get("value")
            if isinstance(value, dict):
                term = evaluator.evaluate(value).term
                actual_reference_return = event.get("kind") == "return" and self.function.get("returns_reference") is True
                if actual_reference_return and isinstance(term, Location) and known_term(self._adapter._location_term(term)):
                    facts.append(self._fact("reference_return_location", event, location=self._adapter._location_term(term),
                                            function=self.function.get("id"), returns_reference=True))
                elif isinstance(term, Address) and known_term(self._adapter._location_term(term.location)):
                    facts.append(self._fact("known_address", event, location=self._adapter._location_term(term.location)))
                elif isinstance(term, Reference) and known_term(self._adapter._location_term(term.location)):
                    facts.append(self._fact("reference_return_location" if actual_reference_return else "reference_location", event, location=self._adapter._location_term(term.location)))
                elif not actual_reference_return and isinstance(term, Value) and term.pointer and isinstance(term.target, (ObjectIdentity, Location)) and known_term(as_term(term)):
                    facts.append(self._fact("known_pointer_value", event, value=as_term(term),
                                            no_slot_pointee_union=True))
                elif isinstance(term, Unknown) or (isinstance(term, Value) and isinstance(term.target, Unknown)):
                    reason = reason or "value_origin_unproved"
            if not facts:
                reason = reason or "no_supported_additive_fact"
        result = SidecarResult(tuple(facts), reason)
        self._results[key] = result
        self.stats["success_events" if facts else "unsupported_events"] += 1
        self.stats["facts"] += len(facts)
        if reason:
            self.reasons[reason] += 1
            if facts:
                self.stats["partial_events"] += 1
        self._facts.extend(facts)
        return result

    def serialize(self):
        return {"analysis_mode": "legacy_primary", "sidecar": "local_pointer",
                "primary_mutated": False, "automatic_query_consumer": False,
                "complete_metadata_sequence": self.sequence_complete,
                "statistics": dict(self.stats), "local_unproved_reasons": dict(self.reasons),
                "facts": [fact.serialize() for fact in self._facts],
                "limits": ["No primary replacement, UF union, Pin, HB, or UAF safety filter.",
                           "Missing/loop/crossblock/opaque origins remain no extra proof; old analysis is independent.",
                           "Statistics measure proof coverage, not bug detection or whole-program completeness."]}
