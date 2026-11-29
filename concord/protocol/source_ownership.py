"""Source-contracted API-to-owner facts. No UAF safety filter is installed.

Models supply semantics; actual node receiver/arguments/result supply instances.
Same pointee never invents a control block, owner, destructor or child lifetime.
"""
from dataclasses import asdict
import fnmatch
from .provenance import OwnerFact, RetentionLedger


class SourceOwnership:
    EFFECTS = frozenset(("owner_construct", "owner_copy", "owner_move", "owner_release", "shared_from_this"))

    def __init__(self, program, models):
        self.p, self.models = program, list(models)
        self.ledger = RetentionLedger()
        self.pending, self.done = {}, set()
        self.handles, self.facts, self.gaps = {}, [], []
        self._gap_keys = set()
        self.pending_captures, self._capture_ids = [], set()

    def gap(self, reason, node):
        record = {"reason": reason, "node": node.id}
        key = (reason, node.id)
        if key not in self._gap_keys:
            self._gap_keys.add(key)
            self.gaps.append(record)

    def _argument(self, recipe, node, handle=False):
        if recipe == "result" and handle:
            raw = node.data.get("result") or {}
            reference = node.data.get("callee_returns_reference", raw.get("returns_reference"))
            if reference is True:
                return None
            if reference is False and raw.get("key"):
                return ("owner_handle_result", node.activation, raw["key"])
        resolver = getattr(self.p, "ownership_argument", None)
        if callable(resolver):
            resolved = resolver(recipe, node)
            if self._known(resolved):
                return resolved
            if not (handle and recipe == "receiver" and node.data.get("constructor_record")):
                return resolved
            raw = node.data.get("receiver", {})
            if raw.get("kind") == "decl" and raw.get("id"):
                # Actual compiler constructor receiver storage. This is not a
                # pointee or an alias to an internally selected object.
                return ("constructed_decl_handle", node.activation, raw["id"])
            return resolved
        if recipe == "receiver":
            return node.receiver
        if recipe == "result":
            # A runtime pointee cannot be inferred from the returned handle's
            # expression identity. Only a source-backed resolver may supply it.
            return None
        if isinstance(recipe, int) and not isinstance(recipe, bool):
            return node.args[recipe] if 0 <= recipe < len(node.args) else None
        return None

    @staticmethod
    def _known(term):
        return RetentionLedger._known_resource(term)

    def observe_call(self, node, model=None):
        if model is None:
            matches = [m for m in self.models if fnmatch.fnmatchcase(node.data.get("callee_name", ""), m.get("function", ""))]
            known, unresolved = [], []
            for candidate in matches:
                guard = self._metadata_guard(node, candidate)
                if guard is True:
                    known.append(candidate)
                elif guard is None:
                    unresolved.append(candidate)
            if unresolved:
                self.gap("owner_overload_metadata_unknown", node)
                return False
            if len(known) != 1:
                if len(known) > 1:
                    self.gap("ambiguous_owner_api_models", node)
                return False
            model = known[0]
        if (not model.get("source") or model.get("effect") not in self.EFFECTS or
                model.get("owner_kind") not in RetentionLedger.OWNER_KINDS or
                model.get("success") != "normal_return"):
            self.gap("owner_model_contract_incomplete", node)
            return False
        self.pending[node.id] = (node, model)
        return True

    def _metadata_guard(self, node, model):
        identity = node.data.get("callee")
        declarations = getattr(self.p, "function_declarations", {})
        function = declarations.get(identity) if identity in declarations else getattr(self.p, "functions", {}).get(identity)
        parameters = node.data.get("callee_parameters")
        if parameters is None and function is not None:
            parameters = function.get("parameters") if isinstance(function, dict) else None
        if "arity" in model:
            arity = node.data.get("callee_arity", len(parameters) if parameters is not None else None)
            if arity is None:
                return None
            if arity != model["arity"]:
                return False
        if model.get("constructor_only") and not node.data.get("constructor_record"):
            return False
        kinds = model.get("parameter_kinds")
        if kinds is not None:
            if parameters is None or len(parameters) != len(kinds):
                return None
            actual = []
            for parameter in parameters:
                reference = parameter.get("reference_kind")
                value = parameter.get("canonical_type", parameter.get("type", "")).rstrip()
                if reference == "rvalue":
                    actual.append("rvalue_reference")
                elif reference == "lvalue":
                    actual.append("lvalue_reference")
                elif reference not in (None, "none") or not value:
                    return None
                else:
                    actual.append("rvalue_reference" if value.endswith("&&") else "lvalue_reference" if value.endswith("&") else "pointer" if parameter.get("pointer_like") is True or value.endswith("*") else "value")
            if actual != kinds:
                return False
        return True

    def _unique(self, handle):
        tokens = self.handles.get(handle, ()) if self._known(handle) else ()
        return next(iter(tokens)) if len(tokens) == 1 else None

    def _source_at(self, handle, node):
        token = self._unique(handle)
        if token is None:
            return None
        reachable = getattr(self.p, "reachable", None)
        if not callable(reachable):
            self.gap("source_owner_execution_path_unknown", node)
            return None
        source = self.ledger.retentions[token]
        if not reachable(source.scope_start, node.id):
            self.gap("source_owner_not_before_operation", node)
            return None
        return token

    def _record(self, handle, retention, node, model):
        self.handles.setdefault(handle, set()).add(retention.token)
        self.facts.append({"node": node.id, "post": node.post, "effect": model["effect"],
                           "source": model["source"], "handle": handle,
                           "retention": asdict(retention), "guarantee": "source_contract_fact_only_not_UAF_exclusion"})

    def resolve(self):
        changed = False
        for identifier, (node, model) in list(self.pending.items()):
            if identifier in self.done:
                continue
            guard = self._metadata_guard(node, model)
            if guard is not True:
                self.gap("owner_overload_metadata_unknown" if guard is None else "owner_overload_guard_mismatch", node)
                continue
            post = getattr(node, "post", None)
            if not post or post not in getattr(self.p, "nodes", {}):
                self.gap("owner_normal_return_not_exported", node)
                continue
            handle = self._argument(model.get("handle", "receiver"), node, handle=True)
            if not self._known(handle):
                self.gap("owner_handle_unknown", node)
                continue
            effect, kind = model["effect"], model["owner_kind"]
            if effect == "owner_release":
                source = self._source_at(handle, node)
                if source is None:
                    self.gap("released_owner_lifetime_unknown_or_ambiguous", node)
                    continue
                self.ledger.release(source, node.id)
                self.facts.append({"node": node.id, "effect": effect, "source": model["source"], "handle": handle, "token": source})
            elif effect in ("owner_copy", "owner_move"):
                if node.data.get("constructor_record"):
                    expected = "lvalue_reference" if effect == "owner_copy" else "rvalue_reference"
                    if self._metadata_guard(node, {"arity": 1, "parameter_kinds": [expected]}) is not True:
                        self.gap("owner_constructor_variant_not_proved", node)
                        continue
                original = self._argument(model.get("source_handle", 0), node, handle=True)
                source = self._source_at(original, node)
                if source is None:
                    self.gap("source_owner_lifetime_unknown_or_ambiguous", node)
                    continue
                source_fact = self.ledger.retentions[source]
                proof = OwnerFact(kind, source_fact.resource, effect, post, True, True, source_fact.control_block)
                method = self.ledger.copy if effect == "owner_copy" else self.ledger.transfer
                retention = method(source, ("owner_api", node.id), post, provenance=proof)
                if retention is None:
                    self.gap("owner_copy_or_move_not_proven", node)
                    continue
                self._record(handle, retention, node, model)
            else:
                resource = self._argument(model.get("resource", "receiver"), node)
                if not self._known(resource):
                    self.gap("owner_resource_identity_unknown", node)
                    continue
                control = self._argument(model["control_block"], node) if "control_block" in model else None
                if model.get("creates_control_block"):
                    # Only an actual source-contracted raw-pointer constructor
                    # overload can assert a new block; no type/name heuristic.
                    if not (effect == "owner_construct" and model.get("constructor_only") and model.get("parameter_kinds") and "pointer" in model["parameter_kinds"]):
                        self.gap("new_control_block_constructor_contract_missing", node)
                        continue
                    control = ("control_block_construct", node.id)
                control = control if self._known(control) else None
                proof = OwnerFact(kind, resource, "owner_construct", post, True, True, control)
                retention = self.ledger.acquire(("owner_api", node.id), resource, kind, post, post, provenance=proof)
                if retention is None:
                    self.gap("owner_acquisition_not_proven", node)
                    continue
                self._record(handle, retention, node, model)
            self.done.add(identifier)
            changed = True
        for fact, capture, env, activation in self.pending_captures:
            if fact.get("verified_owner") is not None:
                continue
            owner = self._capture_owner(fact, capture, activation)
            if owner is not None:
                fact["verified_owner"] = owner
                fact["retention"] = "actual_owner_constructed"
                changed = True
        return changed

    def capture_owner(self, fact, capture, env, activation):
        owner = self._capture_owner(fact, capture, activation)
        if owner is None and fact.get("mode") in ("by_value", "init") and id(fact) not in self._capture_ids:
            self._capture_ids.add(id(fact))
            self.pending_captures.append((fact, capture, env, activation))
        return owner

    def _capture_owner(self, fact, capture, activation):
        # A capture's actual field constructor must have produced this handle.
        # Merely copying an expression/type into a capture does not suffice.
        if fact.get("mode") not in ("by_value", "init"):
            return None
        field = fact.get("field")
        if not isinstance(field, dict) or not field.get("id"):
            return None
        handle = ("field", fact.get("closure"), field["id"], field.get("name", ""))
        token = self._unique(handle)
        if token is None:
            source = capture.get("source", capture.get("value", {})) or {}
            if not isinstance(source, dict):
                return None
            if source.get("kind") != "constructed" or not source.get("constructor"):
                return None
            copied = source.get("copy_source") or {}
            expression = copied.get("expr_id")
            if not expression or source.get("construction_kind") not in ("copy", "move"):
                return None
            matches = []
            for node, model in self.pending.values():
                arguments = node.data.get("args", [])
                if (node.activation == activation and node.data.get("callee") == source["constructor"] and
                        arguments and arguments[0].get("expr_id") == expression and
                        model["effect"] == "owner_" + source["construction_kind"]):
                    matches.append(node)
            if len(matches) != 1:
                return None
            token = ("owner_api", matches[0].id)
            if token not in self.ledger.retentions:
                return None
            # Compiler capture initializer construction establishes storage
            # membership; keep this relationship out of object-identity UF.
            self.handles.setdefault(handle, set()).add(token)
        if token is None:
            return None
        retention = self.ledger.retentions[token]
        return {"token": token, "resource": retention.resource,
                "control_block": retention.control_block,
                "origin": retention.origin, "status": "actual_owner_field_constructor",
                "safety_exclusion": False}

    def serialize(self):
        return {"facts": self.facts, "gaps": self.gaps,
                "retentions": [asdict(r) for r in self.ledger.retentions.values()],
                "releases": [{"token": token, "events": sorted(events, key=repr)} for token, events in self.ledger.releases.items()],
                "safety_filters_installed": False,
                "limits": ["normal-return contracts, not arbitrary API names", "no pointee-based control-block inference",
                           "no automatic callback-return destruction", "no lifetime guarantee from parent/devres association",
                           "no dynamic generation proof for repeated API sites", "move is a normal-return boundary summary, no intra-call lifetime guarantee"]}
