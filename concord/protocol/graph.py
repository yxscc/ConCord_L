"""Compiler CFG linking and explicit binding facts, separate from order edges."""
from collections import defaultdict, deque, ChainMap
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
import hashlib
import json
import fnmatch
import re
from .contracts import EntryContracts
from .contexts import ContextRecovery, normalize_analysis_options
from .provenance import (ObjectIdentity,Location,Reference,Address,Value,Unknown,
                         as_term)
from .callback_tables import CallbackTables


class IncompleteModel(RuntimeError):
    """A local unsupported fact; detection boundaries convert this to no match."""
    pass

class GraphInvariantError(RuntimeError):
    """A corrupt internal representation, rather than an unmatched program fact."""
    pass


class _GlobalLocations(Mapping):
    """O(1) source-backed global slot view shared by all activations."""
    def __init__(self,identities):self.identities=frozenset(identities)
    def __iter__(self):return iter(self.identities)
    def __len__(self):return len(self.identities)
    def __getitem__(self,identity):
        if identity not in self.identities:raise KeyError(identity)
        return Location(ObjectIdentity(('global',identity)))


def term_text(term):
    return json.dumps(term, separators=(',', ':'), ensure_ascii=False)


class Bindings:
    PROJECTIONS = frozenset(('field', 'index', 'pointee', 'executor', 'subobject'))
    MAX_BASE_DEPTH = 256

    def __init__(self,diagnostic=None):
        self.diagnostic=diagnostic;self.diagnostics=[]
        self.parent = {}
        self.facts = []
        self.dirty = False
        self.saturating = False
        self.budget_mirror=None;self.budget_origin=None

    def _register(self, term):
        """Register finite existing subterms, never synthesize projected terms."""
        chain = []
        current = term
        while True:
            if not isinstance(current, tuple) or not current or not isinstance(current[0], str):
                raise GraphInvariantError('Malformed binding term')
            chain.append(current)
            if len(chain) > self.MAX_BASE_DEPTH:
                self._resource_gap('Binding term base depth exceeds finite representation bound')
                return False
            if current[0] not in self.PROJECTIONS and current[0] != 'container':
                break
            if len(current) < 2:
                raise GraphInvariantError('Projection lacks a base')
            current = current[1]
        for item in reversed(chain):
            try:
                if item not in self.parent:
                    self.parent[item] = item
                    if item[0] in self.PROJECTIONS or item[0] == 'container':
                        self.dirty = True
            except RecursionError:
                self._resource_gap('Binding term exceeds host representation capacity')
                return False
            except TypeError as error:
                raise GraphInvariantError('Unrepresentable binding term: ' + type(error).__name__) from error
        return True

    def _resource_gap(self, message):
        if self.diagnostic:self.diagnostic('graph','binding_representation_limit',message)
        elif message not in self.diagnostics:self.diagnostics.append(message)

    def _root(self, term):
        """Iterative UF lookup, including explicit detection of a corrupt cycle."""
        path = []
        seen = set()
        current = term
        while True:
            if current in seen:
                raise GraphInvariantError('Cyclic union-find parent relation')
            seen.add(current)
            parent = self.parent.get(current)
            if parent is None:
                raise GraphInvariantError('Unregistered binding dependency')
            if parent == current:
                for item in path:
                    self.parent[item] = current
                return current
            path.append(current)
            current = parent

    def find(self, term):
        if not self._register(term):return ('unknown','binding_representation_limit',str(id(term)))
        return self._root(term)

    @staticmethod
    def rank(term):
        depth = 0
        current = term
        while current[0] in Bindings.PROJECTIONS:
            depth += 1
            if depth > Bindings.MAX_BASE_DEPTH:
                raise GraphInvariantError('Binding rank depth exceeds finite representation bound')
            current = current[1]
        base = 0 if current[0] == 'global' else 1 if current[0] == 'function' else 20
        try:
            return (2 * depth + base, repr(term))
        except RecursionError as error:
            raise GraphInvariantError('Unrepresentable binding rank') from error

    def _union(self, left, right, evidence, prefer_left=False):
        a, b = self._root(left), self._root(right)
        if a == b:
            return False
        if not prefer_left and self.rank(a) > self.rank(b):
            a, b = b, a
        self.parent[b] = a
        self.facts.append({'left': left, 'right': right, 'evidence': evidence})
        self.dirty = True
        return True

    def union(self, left, right, evidence, *, incremental=None):
        if self.budget_mirror is not None:
            origin=self.budget_origin(evidence) if incremental is None and self.budget_origin else bool(incremental)
            if not origin:self.budget_mirror.union(left,right,evidence)
        if (left is None or right is None or
                left[0] in ('unknown', 'literal', 'none') or
                right[0] in ('unknown', 'literal', 'none')):
            return
        if not self._register(left) or not self._register(right):return
        self._union(left, right, evidence)

    def resolve(self, term):
        if term is None:
            return None
        if not self._register(term):return ('unknown','binding_representation_limit',str(id(term)))
        if self.dirty and not self.saturating:
            self.saturate()
        return self._root(term)

    def saturate(self):
        """Congruence over a finite term set, with direct-UF inverse matching.

        Each changed pass strictly merges UF classes. No pass creates a term,
        recursively resolves a candidate, or expands a cyclic access path.
        Multiple different owner classes are retained as explicit incomplete
        information instead of selecting the first candidate or inventing an
        owner equality. A later caller alias can make them unambiguous.
        """
        if self.saturating:
            raise GraphInvariantError('Reentrant binding congruence closure')
        self.saturating = True
        try:
            while True:
                changed = False
                signatures = {}
                for term in list(self.parent):
                    if term[0] not in self.PROJECTIONS:
                        continue
                    signature = (term[0], self._root(term[1])) + term[2:]
                    previous = signatures.get(signature)
                    if previous is not None:
                        # Keep the already-known representative stable when a
                        # query first registers an equivalent spelling. Merely
                        # resolving the right operand must not invalidate the
                        # root just returned for the left operand.
                        changed = self._union(previous, term, 'field-projection-congruence', prefer_left=True) or changed
                    else:
                        signatures[signature] = term
                # Rebuild after projection unions. Match a member's direct UF
                # class, never resolve(field-with-container-base) recursively.
                fields = {}
                for term in list(self.parent):
                    if term[0] == 'field':
                        if len(term) < 4:
                            raise GraphInvariantError('Malformed field projection')
                        key = (term[2], self._root(term))
                        fields.setdefault(key, set()).add(self._root(term[1]))
                ambiguous = []
                for term in list(self.parent):
                    if term[0] != 'container':
                        continue
                    # Program.value also retains a display/member name after
                    # the compiler field id; it is provenance, not identity.
                    if len(term) < 3:
                        raise GraphInvariantError('Malformed container projection')
                    owners = {self._root(owner) for owner in
                              fields.get((term[2], self._root(term[1])), set())}
                    if len(owners) == 1:
                        changed = self._union(next(iter(owners)), term, 'container-field-inversion-congruence', prefer_left=True) or changed
                    elif len(owners) > 1:
                        ambiguous.append(term[2])
                if changed:
                    continue
                if ambiguous:
                    message='Ambiguous container inverse owner classes for field: '+repr(ambiguous[0])
                    if self.diagnostic:self.diagnostic('graph','ambiguous_container_owner',message)
                    elif message not in self.diagnostics:self.diagnostics.append(message)
                self.dirty = False
                return
        finally:
            self.saturating = False


@dataclass
class Node:
    id: str
    kind: str
    context: str
    activation: str
    function: str
    data: dict
    args: list = field(default_factory=list)
    receiver: tuple = None
    resource: tuple = None
    post: str = ''


def compiler_body_signature(function):
    """Ignore TU-local expression labels, preserving their equality and all facts.

    Only native expr_id, closure_id and expression-backed temporary keys are
    labels. Declaration/callee/field IDs, types, source text and CFG are facts.
    The original function is never rewritten, so runtime references stay intact.
    """
    expression_ids={}
    def collect(value):
        if isinstance(value,dict):
            identity=value.get('expr_id')
            if isinstance(identity,str) and identity not in expression_ids:
                expression_ids[identity]=len(expression_ids)
            for name in sorted(value):collect(value[name])
        elif isinstance(value,list):
            for child in value:collect(child)
    collect(function)
    result=hashlib.sha256()
    def emit(value,parent=None,name=None):
        label=(name in ('expr_id','closure_id') or
               (name=='key' and isinstance(parent,dict) and parent.get('kind')=='temporary'))
        if label and isinstance(value,str) and value in expression_ids:
            result.update(('E'+str(expression_ids[value])+';').encode());return
        if isinstance(value,dict):
            result.update(b'D{')
            for name in sorted(value):
                result.update(json.dumps(name,ensure_ascii=False).encode());result.update(b':')
                emit(value[name],value,name)
            result.update(b'}')
        elif isinstance(value,list):
            result.update(b'L[')
            for child in value:emit(child)
            result.update(b']')
        else:
            result.update(b'V');result.update(json.dumps(value,ensure_ascii=False,separators=(',',':')).encode());result.update(b';')
    emit(function)
    return result.hexdigest()


class Program:
    def __init__(self, reports, analysis_options=None, native_layers=None):
        from .native_layers import NativeLayers
        self.analysis_options=normalize_analysis_options(analysis_options)
        self.native_layers=native_layers or NativeLayers(list(reports),options=self.analysis_options)
        if any(r.get('facts_version',1)!=1 for r in self.native_layers.primary_reports):
            raise ValueError('v26 requires legacy primary CFGs; use a verified NativeLayers bundle for r2 supplemental facts')
        reports=list(self.native_layers.reports)
        self.primary_function_ids={f['id'] for r in self.native_layers.primary_reports for f in r.get('functions',[])}
        primary_objects={id(f) for r in self.native_layers.primary_reports for f in r.get('functions',[])}
        # A TU-local supplemental closure is not a competing replacement for
        # a function body already available anywhere in the primary module.
        reports=[dict(r,functions=[f for f in r.get('functions',[]) if id(f) in primary_objects or f.get('id') not in self.primary_function_ids]) for r in reports]
        self.node_supplement={};self.local_pointer_sidecars={};self.local_pointer_sources={};self.incremental_activations=set()
        self.incremental_nodes=set();self.max_incremental_nodes=50000;self._incremental_depth=0
        self.max_incremental_contexts=128;self._primary_budget_probe=False
        self._source_events_observed=set();self._supplement_target_calls=set()
        self._supplement_targets_by_call=defaultdict(set);self._primary_targets_by_call={}
        self._activation_source_nodes=defaultdict(list)
        self._source_only_by_function=defaultdict(list)
        for descriptor in self.native_layers.source_only_events:
            self._source_only_by_function[(descriptor.get('translation_unit'),descriptor.get('function_id'))].append(descriptor)
        self.functions={};self.function_names=defaultdict(list);self.declaration_names={}
        self.nodes={};self.edges=[];self.successors=defaultdict(list);self.predecessors=defaultdict(list)
        self.binding=Bindings(self.note);self.activations={};self.contexts={};self.external_calls=defaultdict(int)
        self.primary_budget_binding=Bindings() if any(self.analysis_options.get(k) for k in ('definition_closure','callbacks','async','ownership','lifecycle','entry_recovery')) else self.binding
        if self.primary_budget_binding is not self.binding:
            self.binding.budget_mirror=self.primary_budget_binding
            self.binding.budget_origin=self._incremental_binding_origin
        self.primary_budget_callables={}
        self.diagnostics=[];self.reach_cache={};self.reach_sets={};self.held_in={};self.held_out={};self.lock_effects={}
        self.pending_calls=[];self.local_ids=set();self.virtual_pending=[];self.trivial_calls=defaultdict(int)
        self.initializers={}
        self.bound_callables={};self.return_models=[];self.api_summary_calls=[];self.field_declarations=defaultdict(set)
        self.context_executors={};self.serialized_executor_domains=set();self.entry_locks={};self.entry_contracts={};self.field_symbols=set();self.field_canonical_symbols=defaultdict(set);self.indirect_boundary_models=[]
        self.context_choices={}
        self.activation_choices={}
        self.boundary_models=[];self.boundary_calls=[];self.indirect_pending=[];self.indirect_api_boundaries=[]
        self.runtime_types=defaultdict(set);self.overrides=defaultdict(set);self.class_lineage={}
        self.source_entry_dynamic_types={}
        self.global_declarations=defaultdict(set)
        self.global_declaration_types=defaultdict(set)
        self.field_storage_layouts=defaultdict(set);self.field_types=defaultdict(set);self.field_canonical_types=defaultdict(set)
        self.fact_versions={};self.typed_activations={}
        self.function_declarations={};self.ambiguous_function_declarations=set()
        # Unreachable inline bodies do not participate in an entry-scoped
        # analysis. Keep disagreement visible and omit ambiguous bodies locally;
        # never silently select a conflicting reachable implementation.
        self.diagnostic_counts=defaultdict(int);self._diagnostic_keys=set();self.diagnostics_overflow=0
        self.ambiguous_function_units=set();self.ambiguous_metadata=set();self.max_call_depth=32;self.max_graph_nodes=100000
        self.deferred_body_conflicts={}
        self.function_variants=defaultdict(dict);self.deferred_initializer_conflicts=set()
        body_signatures={}
        for report in reports:
            if not report.get('valid') or not report.get('extraction_complete',True):
                self.note('graph','partial_translation_unit','Using available compiler CFGs from a partially extracted translation unit',report.get('source'))
            bad_symbols={d.get('function') for d in report.get('diagnostics',[]) if d.get('code')=='symbol_collision' or 'Distinct function declarations share an exported symbol' in d.get('message','')}
            for diagnostic in report.get('diagnostics',[]):
                if diagnostic.get('severity')=='error' or diagnostic.get('code') in ('symbol_collision','function_cfg_skipped'):
                    self.note('graph','compiler_diagnostic',diagnostic.get('message',''),diagnostic.get('function') or diagnostic.get('file'))
            def index_function_values(value):
                if isinstance(value,dict):
                    if value.get('kind')=='function':self.declaration_names[value['id']]=value.get('name',value['id'])
                    if value.get('kind')=='field' and value.get('id') and value.get('type'):self.field_types[value['id']].add(value['type'])
                    if value.get('kind')=='field' and value.get('id') and value.get('canonical_type'):self.field_canonical_types[value['id']].add(value['canonical_type'])
                    if value.get('kind')=='field' and value.get('id') and 'storage_layout' in value:
                        layout=value['storage_layout']
                        self.field_storage_layouts[value['id']].add((layout['offset_bits'],layout['size_bits'],layout['pointer_like']))
                    if value.get('kind')=='field' and value.get('id'):
                        self.field_symbols.add((value['id'],value.get('name','')))
                        if value.get('canonical_id'):self.field_canonical_symbols[(value['canonical_id'],value.get('name',''))].add(value['id'])
                    if value.get('kind')=='field' and value.get('qualified_name'):
                        self.field_declarations[value['qualified_name']].add((value['id'],value.get('name','')))
                    for child in value.values():index_function_values(child)
                elif isinstance(value,list):
                    for child in value:index_function_values(child)
            index_function_values(report)
            declarations=report.get('function_declarations',[])
            if isinstance(declarations,dict):declarations=declarations.values()
            for declaration in declarations:
                identity=declaration.get('id')
                if not identity:continue
                if identity in self.function_declarations and self.function_declarations[identity]!=declaration:
                    self.ambiguous_function_declarations.add(identity);self.function_declarations.pop(identity,None)
                elif identity not in self.ambiguous_function_declarations:self.function_declarations[identity]=declaration
            for declaration in report.get('global_declarations',[]):
                if declaration.get('storage')!='file_scope':
                    self.note('graph','unsupported_global_metadata','Global declaration lacks file-scope metadata',declaration.get('name'));continue
                for key in (declaration['id'],declaration['name']):
                    self.global_declarations[key].add(declaration['id'])
                if declaration.get('type'):self.global_declaration_types[declaration['id']].add(declaration['type'])
            source=report.get('source');root=report.get('source_root')
            unit=source
            if source and root:
                try:unit=Path(source).relative_to(root).as_posix()
                except ValueError:pass
            for identity in bad_symbols:self.ambiguous_function_units.add((identity,unit))
            for function in report.get('functions',[]):
                self.fact_versions[(function.get('id'),unit)]=report.get('facts_version',1)
                if not isinstance(function,dict) or not all(k in function for k in ['id','name','blocks','entry','exit']) or not isinstance(function['blocks'],list) or not any(b.get('id')==function['entry'] for b in function['blocks']):
                    self.note('graph','unusable_function_cfg','Function CFG lacks a valid entry; other functions retained',function.get('name') if isinstance(function,dict) else None);continue
                identity=function['id']
                if identity in bad_symbols:
                    self.note('graph','ambiguous_symbol_skipped','Conflicting compiler function identity is not expanded',identity);continue
                if unit:
                    previous=self.function_variants[identity].get(unit)
                    if previous is not None and compiler_body_signature(previous)!=compiler_body_signature(function):
                        self.ambiguous_function_units.add((identity,unit));self.note('graph','conflicting_unit_body','Compiler definitions disagree within one unit',identity)
                    self.function_variants[identity][unit]=function
                for block in function['blocks']:
                    for node in block['events']:
                        if node['kind']=='declare':
                            self.local_ids.update(b['target']['id'] for b in node.get('bindings',[]))
                if identity in self.functions:
                    if identity not in body_signatures:body_signatures[identity]=compiler_body_signature(self.functions[identity])
                    if compiler_body_signature(function)!=body_signatures[identity]:
                        metadata=lambda f:{k:v for k,v in f.items() if k not in ('blocks','entry','exit')}
                        if compiler_body_signature(metadata(function))!=compiler_body_signature(metadata(self.functions[identity])):
                            self.ambiguous_metadata.add(identity);self.note('graph','conflicting_function_metadata','Function metadata differs across compiler contexts',function['name'])
                        self.deferred_body_conflicts.setdefault(identity,[]).append(function)
                else:
                    self.functions[identity]=function
                    self.function_names[function['name']].append(identity)
                    if function.get('record'):
                        self.class_lineage[function['record']]=set(function.get('record_lineage',[function['record']]))
                    for parent in function.get('overrides',[]):self.overrides[parent].add(identity)
            for initializer in report.get('global_initializers',[]):
                if initializer['id'] in self.initializers and self.initializers[initializer['id']]!=initializer:
                    self.deferred_initializer_conflicts.add(initializer['id'])
                self.initializers[initializer['id']]=initializer
        self.context_recovery=ContextRecovery(self)
        self.field_names=dict(self.field_symbols)
        self.callback_tables=CallbackTables(self.native_layers.supplementary_reports,self.functions,self.note)
        if self.analysis_options['async'] or self.analysis_options['ownership']:
            for report in self.native_layers.supplementary_reports:
                for declaration in report.get('function_declarations',[]):
                    identity=declaration.get('id')
                    if not identity:continue
                    if identity in self.function_declarations and self.function_declarations[identity]!=declaration:
                        self.ambiguous_function_declarations.add(identity);self.function_declarations.pop(identity,None)
                    elif identity not in self.ambiguous_function_declarations:self.function_declarations[identity]=declaration
        for diagnostic in self.native_layers.diagnostics:
            self.note('graph',diagnostic['code'],'Supplement unavailable; primary preserved',diagnostic.get('site'))
        self.global_locations=_GlobalLocations(v for identities in self.global_declarations.values() for v in identities)

    def supplement_value(self,raw,env,activation):
        """Only new consumers see the explicit legacy-compatible projection."""
        from .native_layers import legacy_value
        projected=legacy_value(raw)
        if isinstance(projected,dict) and projected.get('kind')=='function':
            projected=dict(projected,id=self.supplementary_function_id(projected['id'],env.get('_translation_unit')))
        return self.value(projected,env,activation)

    def _incremental_binding_origin(self,evidence):
        if self._incremental_depth:return True
        if isinstance(evidence,str):
            node=self.nodes.get(evidence) or self.nodes.get(evidence.rsplit(':',1)[0])
            return node is not None and node.activation in self.incremental_activations
        return False

    def _primary_bound_callable(self,node,env,activation):
        """Budget-only std::bind snapshot, using original values/edges."""
        if activation in self.incremental_activations or self._incremental_depth:return None
        binding=self.binding;probe=self._primary_budget_probe
        try:
            self.binding=self.primary_budget_binding;self._primary_budget_probe=True
            raw=list(node.data.get('args',[]))
            if not raw:return None
            function=self.binding.resolve(self.value(raw[0],env,activation))
            if function[0]!='function' or function[1] not in self.primary_function_ids:return None
            definition=self.functions[function[1]];values=[self.value(v,env,activation) for v in raw[1:]];receiver=None
            if definition.get('record') and not definition.get('static_method'):
                if not values:return None
                receiver=values.pop(0)
                if 'shared_ptr<' in raw[1].get('type','') or 'unique_ptr<' in raw[1].get('type',''):receiver=('pointee',receiver)
            return {'function':function[1],'receiver':receiver,'args':values,'provenance':node.id}
        finally:self.binding=binding;self._primary_budget_probe=probe

    def supplementary_function_id(self,identity,unit=None):
        mapping=self.native_layers.function_id_map
        if unit is not None:
            if (unit,identity) in mapping:return mapping[(unit,identity)]
            values={v for (u,k),v in mapping.items() if k==identity and str(unit).replace('\\','/').endswith('/'+u)}
        else:values={v for (u,k),v in mapping.items() if k==identity}
        return next(iter(values)) if len(values)==1 else identity

    def attach_supplement(self,node,function_id,event_id,unit):
        descriptor=self.native_layers.metadata_for(function_id,event_id,unit)
        if descriptor is not None:
            self.node_supplement[node.id]=descriptor
            self._activation_source_nodes[node.activation].append(node.id)

    def supplement_node(self,node):
        """API metadata view; it never overwrites a primary operation."""
        descriptor=self.node_supplement.get(node.id)
        if not descriptor:return node
        from dataclasses import replace
        data=dict(node.data)
        for k,v in descriptor.get('raw_event',{}).items():
            if k.startswith('callee_') or k in ('construction_kind','constructor_record','args','receiver','result'):
                data[k]=v
        declaration=descriptor.get('declaration')
        if declaration:
            for key in ('parameters','arity','return_type','returns_reference','variadic','construction_kind'):
                if key in declaration:data.setdefault('callee_'+key,declaration[key])
        return replace(node,data=data)

    def observe_supplementary_callable_sources(self,info,function,env):
        if not self.analysis_options['callbacks']:return
        activation=info['activation'];unit=env.get('_translation_unit')
        # Whole raw source facts are not recursively indexed into primary UF.
        def visit(raw):
            if isinstance(raw,dict):
                if raw.get('kind')=='lambda':self.context_recovery.value(raw,env,activation)
                for child in raw.values():visit(child)
            elif isinstance(raw,list):
                for child in raw:visit(child)
        for identity in self._activation_source_nodes[activation]:
            node=self.nodes[identity]
            descriptor=self.node_supplement[node.id];raw=descriptor.get('raw_event',{})
            visit(raw)
            if raw.get('kind')=='assign':self.context_recovery.observe_assignment(raw.get('target'),raw.get('value'),env,activation)
            if raw.get('kind')=='declare':
                for binding in raw.get('bindings',[]):self.context_recovery.observe_assignment(binding.get('target'),binding.get('value'),env,activation)
        # Some actual callable constructors have no old operation counterpart.
        for descriptor in self._source_only_by_function[(unit,function['id'])]:
            visit(descriptor.get('raw_event',descriptor.get('event',{})))

    def apply_legacy_summary(self,node,env,activation):
        """Admitting a supplementary body cannot remove an old opaque summary."""
        name=node.data.get('callee_name','');raw=node.data.get('result')
        if node.receiver is None or not raw:return False
        destination=self.value(raw,env,activation);applied=False
        if (name.startswith('std::__shared_ptr_access<') or name.startswith('std::shared_ptr<') or name.startswith('std::unique_ptr<')) and name.endswith('::operator->'):
            self.binding.union(destination,('pointee',node.receiver),node.id+':standard-shared-pointer-access');applied=True
        if name.startswith('std::enable_shared_from_this<') and name.endswith('::shared_from_this'):
            self.binding.union(('pointee',destination),node.receiver,node.id+':standard-shared-from-this');applied=True
        for model in self.return_models:
            if fnmatch.fnmatchcase(name,model['function']):
                self.binding.union(destination,(model['projection'],node.receiver),node.id+':declared-return-projection');applied=True
        return applied

    def collect_local_pointer_facts(self):
        if not self.analysis_options['local_pointer']:return
        from .local_pointer import LocalPointerSidecar,source_descriptor
        for activation,info in list(self.activations.items()):
            if activation in self.local_pointer_sidecars:continue
            env=info['env'];getter=getattr(self.native_layers,'proof_function_for',None)
            descriptor=getter(info['function_id'],env.get('_translation_unit')) if getter else None
            if not descriptor or descriptor.get('event_coverage_complete') is not True:
                self.local_pointer_sidecars[activation]={'unavailable':'complete_source_cfg_missing'};continue
            function=descriptor['raw_function'];source={'parameters':{},'bindings':{},'field_names':{}}
            receiver=env.get('this')
            if receiver and receiver[0]=='external_object':source['this']=source_descriptor(ObjectIdentity(receiver),'entry_object',info['entry'])
            for index,value in enumerate(env.get('args',[])):
                if value and value[0]=='external_object':
                    parameter=function.get('parameters',[])[index] if index<len(function.get('parameters',[])) else {}
                    if parameter.get('pointer_like') is True and parameter.get('reference_kind','none')=='none':
                        source['parameters'][index]=source_descriptor(Value(('entry-pointer',activation,index),ObjectIdentity(value),True),'entry_object',info['entry'],canonical_type=parameter.get('canonical_type'))
            used_globals=set()
            used_fields=set()
            def globals_in(raw):
                if isinstance(raw,dict):
                    if raw.get('kind')=='decl' and raw.get('id') in self.global_locations:used_globals.add(raw['id'])
                    if raw.get('kind')=='field' and raw.get('id'):used_fields.add(raw['id'])
                    for child in raw.values():globals_in(child)
                elif isinstance(raw,list):
                    for child in raw:globals_in(child)
            globals_in(function.get('blocks',[]))
            source['field_names']={i:self.field_names[i] for i in used_fields if i in self.field_names}
            for identity in used_globals:source['bindings'][identity]=source_descriptor(self.global_locations[identity],'compiler_global',identity)
            sidecar=LocalPointerSidecar(function,activation,source,sequence_complete=True)
            self.local_pointer_sidecars[activation]=sidecar
            self.local_pointer_sources[activation]={'function_id':info['function_id'],'translation_unit':descriptor.get('translation_unit'),
                'event_coverage_complete':True,'origin':descriptor.get('origin'),'this':source.get('this',{}).get('source'),
                'parameters':{str(i):d['source'] for i,d in source['parameters'].items()},
                'compiler_global_locations':sorted(used_globals),'return_sources':[],
                'limits':'No primary UF representative, selected getter or unknown loaded field is a proof input.'}
            for block in function.get('blocks',[]):
                for event in block.get('events',[]):sidecar.facts_for(event)

    def analysis_metrics(self):
        from collections import Counter
        proofs=[p.serialize() for p in self.local_pointer_sidecars.values() if hasattr(p,'serialize')]
        return {'analysis_options':dict(self.analysis_options),'pointer_analysis':'v24_legacy_primary',
            'primary_nodes':len(self.nodes)-len(self.incremental_nodes),'incremental_nodes':len(self.incremental_nodes),
            'primary_activations':len(self.activations)-len(self.incremental_activations),'incremental_activations':len(self.incremental_activations),
            'tasks':len(self.context_recovery.tasks),'api_effect_counts':dict(Counter(f['effect'] for f in self.context_recovery.api_facts)),
            'transport_effects_feature':'callbacks','resource_associations_feature':'ownership',
            'owner_facts':len(self.context_recovery.ownership.facts) if self.context_recovery.ownership else 0,
            'resource_associations':len(self.context_recovery.resource_facts),'entry_recovery_facts':len(self.context_recovery.entry_facts),
            'actual_recovered_contexts':len(self.context_recovery.recovered_contexts),
            'lifecycle_facts':len(self.context_recovery.lifecycle_facts),'lifetime_calls':sum(1 for n in self.nodes.values() if n.function.startswith('<global-') and n.kind=='call'),
            'source_consumption':self.source_consumption.serialize() if hasattr(self,'source_consumption') else {'status':'not_enabled'},
            'local_pointer':{'activations':len(proofs),'unavailable':len(self.local_pointer_sidecars)-len(proofs),
                'success_events':sum(p['statistics']['success_events'] for p in proofs),'unsupported_events':sum(p['statistics']['unsupported_events'] for p in proofs)}}

    def note(self,stage,code,message,site=None):
        if self._primary_budget_probe:return
        self.diagnostic_counts[code]+=1
        key=(stage,code,str(message),str(site))
        if key in self._diagnostic_keys:return
        self._diagnostic_keys.add(key)
        if len(self.diagnostics)<2000:self.diagnostics.append({'stage':stage,'code':code,'message':str(message),'site':site})
        else:self.diagnostics_overflow+=1

    def opaque_call(self,node,code,message):
        self.edge(node.id,node.post)
        node.data['analysis_gap']=code;node.data['opaque_call']=True
        self.nodes[node.post].data.update(node.data)
        self.note('graph',code,message,node.id)
        self.external_calls[node.data.get('callee_name','<indirect>')]+=1
        self.boundary_calls.append({'node':node.id,'function':node.data.get('callee_name','<indirect>'),'effects':'unresolved body omitted; call and continuation retained','reason':code})

    @classmethod
    def from_directory(cls,path):
        from .input_graphs import load_compiler_graphs
        reports,diagnostics,_=load_compiler_graphs(path);program=cls(reports)
        for item in diagnostics:program.note(**item)
        return program

    def add_node(self,node):
        if node.id in self.nodes:raise GraphInvariantError('Duplicate graph node '+node.id)
        self.nodes[node.id]=node
        if self._incremental_depth:self.incremental_nodes.add(node.id)

    def edge(self,start,end,kind='cfg',binding=None):
        if start not in self.nodes or end not in self.nodes:raise GraphInvariantError('Dangling graph edge')
        record=(start,end,kind,binding)
        if record in self.successors[start]:return
        self.successors[start].append(record);self.predecessors[end].append(record);self.edges.append(record)
        self.reach_cache.clear();self.reach_sets.clear()

    def value(self,value,env,activation):
        if not value:return ('none',)
        recovered=self.context_recovery.value(value,env,activation) if self.analysis_options['callbacks'] and not self._primary_budget_probe else None
        if recovered is not None and recovered[0]!='unknown':return recovered
        kind=value.get('kind','unknown')
        if kind in ('captured_decl','unsupported_capture'):
            return ('unknown',activation,'unsupported lexical capture:'+value.get('id',value.get('text','')))
        if kind=='this':return env.get('this',('unknown',activation,'this'))
        if kind=='param':
            args=env.get('args',[]);index=value['index']
            return args[index] if index<len(args) else ('unknown',activation,'arg'+str(index))
        if kind=='decl':
            symbol=value['id']
            return ('local',activation,symbol) if symbol in self.local_ids else ('global',symbol)
        if kind=='static_subobject':
            offset=value.get('offset_bits')
            if not isinstance(offset,int) or isinstance(offset,bool):
                self.note('graph','unknown_subobject_adjustment','Compiler class-subobject offset unavailable',activation)
                return ('unknown',activation,'subobject-adjustment')
            base=self.value(value['base'],env,activation)
            if base[0]=='subobject':offset+=base[2];base=base[1]
            return ('subobject',base,offset) if offset else base
        if kind=='field':return ('field',self.value(value['base'],env,activation),value['id'],value['name'])
        if kind=='index':return ('index',self.value(value['base'],env,activation),term_text(self.value(value['index'],env,activation)))
        if kind=='container':
            member=self.binding.resolve(self.value(value['base'],env,activation))
            # Use the same ambiguity-aware inversion as every other binding
            # lookup; a first aliased field is not proof of a unique owner.
            return self.binding.resolve(('container',member,value['member'],value['name']))

        if kind in ('address','deref'):return self.value(value['base'],env,activation)
        if kind=='function':return ('function',value['id'])
        if kind=='call_result':return ('result',activation,value['key'])
        if kind=='allocation':return ('allocation',activation,value['key'])
        if kind=='literal':
            if value.get('constant_null'):return ('literal','0')
            if 'constant_integer' in value:return ('literal',str(value['constant_integer']))
            return ('literal',value.get('text',''))
        if kind=='enum_constant':return ('enum_constant',value['id'],value['name'],value['value'])
        if kind=='temporary':return ('temporary',activation,value.get('key',''))
        return ('unknown',activation,value.get('text',value.get('kind','')))

    def runtime_value(self,raw,env,activation):
        return self.value(raw,env,activation)





    @staticmethod
    def _plain_data(value):
        """Internal evaluators are not serialized as source facts."""
        if isinstance(value,dict):return {k:Program._plain_data(v) for k,v in value.items() if not (isinstance(k,str) and (k=='_typed_adapter' or k.startswith('_provenance')))}
        if isinstance(value,(list,tuple)):return [Program._plain_data(v) for v in value]
        if isinstance(value,(ObjectIdentity,Location,Reference,Address,Value,Unknown)):return Program._plain_data(as_term(value))
        return value

    @staticmethod
    def normalized_type(value):
        return re.sub(r'\s+','',re.sub(r'\b(?:class|struct|enum|const|volatile)\b','',value))

    def input_physical_argument(self,argument,parameter,term):
        if isinstance(argument,dict) and 'object' in argument and not argument.get('fields'):
            return ('object',term)
        if isinstance(argument,dict) and 'global' in argument and not argument.get('fields'):
            return None  # Global pointer value versus its slot needs an explicit source address.
        if term[0]=='field':
            canonical=self.field_canonical_types.get(term[2],set())
            use_canonical=bool(canonical and parameter.get('canonical_type'))
            types={self.normalized_type(x) for x in (canonical if use_canonical else self.field_types.get(term[2],set()))}
            formal=self.normalized_type(parameter['canonical_type'] if use_canonical else parameter['type'])
            if len(types)==1:
                field_type=next(iter(types))
                if formal==field_type+'*':return ('location',term)
                if formal==field_type and '*' in formal:return ('object',term)
                array=re.fullmatch(r'(.+)\[[0-9]+\]',field_type)
                if array and formal==array.group(1)+'*':return ('location',term)
        return None

    def physical_argument(self,raw,env,activation):
        if raw.get('kind')=='param':return env.get('_physical_args',{}).get(raw['index'])
        if raw.get('kind')=='this':return ('object',self.value(raw,env,activation))
        if raw.get('kind')=='address' and raw.get('base',{}).get('kind')=='field':
            return ('location',self.value(raw['base'],env,activation))
        if raw.get('kind')=='static_subobject':return ('object',self.value(raw,env,activation))
        return None

    def storage_region(self,term,object_size_bits=None):
        """Compiler-backed locations and addressed object views are distinct.

        A field location denotes its slot; an object view through a pointer
        denotes the pointed-to object. Existing embedded-object equalities may
        recover an owner; pointer member equalities never use the pointer slot.
        """
        def field_layout(identity):
            layouts=self.field_storage_layouts.get(identity,set())
            if len(layouts)!=1:raise IncompleteModel('Storage overlap requires one compiler field layout: '+identity)
            offset,size,pointer=next(iter(layouts))
            if not isinstance(offset,int) or not isinstance(size,int) or offset<0 or size<=0:raise IncompleteModel('Invalid compiler field storage region')
            return offset,size,pointer
        def address(base,seen):
            if base[0]=='array_element':
                _,array,index,stride,count=base
                owner,offset,extent=region(array,seen)
                if (not isinstance(stride,int)or isinstance(stride,bool)or stride<=0 or not isinstance(count,int)or isinstance(count,bool)or not 0<count<=256 or stride*count!=extent):raise IncompleteModel('Array element lacks compiler-backed extent/stride')
                if index[0]=='constant_index' and isinstance(index[1],int)and not isinstance(index[1],bool)and 0<=index[1]<count:return owner,offset+stride*index[1]
                if index[0]=='symbolic_index'and isinstance(index[1],tuple)and index[1][0]in('source_scalar','source_integral_cast'):
                    return ('symbolic_array_storage',owner,offset,index,stride,count),0
                raise IncompleteModel('Array index identity is not source-proved')
            if base[0]=='field' and not field_layout(base[2])[2]:
                owner,offset,_=region(base,seen);return owner,offset
            owner=self.binding.resolve(base);adjustment=0;visited=set()
            while owner[0]=='subobject':
                if owner in visited:raise IncompleteModel('Cyclic class subobject address path')
                visited.add(owner);adjustment+=owner[2];owner=self.binding.resolve(owner[1])
            if owner[0]=='field' and not field_layout(owner[2])[2]:
                root,offset,_=region(owner,seen);return root,offset+adjustment
            embedded=[candidate for candidate in list(self.binding.parent) if candidate[0]=='field' and self.binding.resolve(candidate)==owner and not field_layout(candidate[2])[2]]
            if embedded:
                addresses={(root,offset) for candidate in embedded for root,offset,_ in [region(candidate,seen)]}
                if len(addresses)!=1:raise IncompleteModel('Ambiguous compiler-backed embedded object addresses')
                root,offset=next(iter(addresses));return root,offset+adjustment
            if owner[0] in ('unknown','none','literal'):raise IncompleteModel('Storage overlap requires a known addressed owner')
            return owner,adjustment
        def region(field,seen):
            if field in seen:raise IncompleteModel('Cyclic embedded storage path')
            offset,size,_=field_layout(field[2]);base=field[1]
            if base[0]=='field' and not field_layout(base[2])[2]:
                owner,parent_offset,parent_size=region(base,seen|{field})
                if offset+size>parent_size:raise IncompleteModel('Field extends beyond embedded object region')
                return owner,parent_offset+offset,size
            owner,parent_offset=address(base,seen|{field});return owner,parent_offset+offset,size
        if object_size_bits is not None:
            if not isinstance(object_size_bits,int) or isinstance(object_size_bits,bool) or object_size_bits<=0:raise IncompleteModel('Memory access requires a positive compiler width')
            owner,offset=address(term,set());return owner,offset,object_size_bits
        if term[0]=='array_element':
            owner,offset=address(term,set());return owner,offset,term[3]
        resolved=self.binding.resolve(term)
        candidates=[term] if term[0]=='field' else [t for t in list(self.binding.parent) if t[0]=='field' and self.binding.resolve(t)==resolved]
        regions={region(t,set()) for t in candidates}
        if len(regions)!=1:raise IncompleteModel('Storage overlap requires one resolved compiler-backed region')
        return next(iter(regions))

    @staticmethod
    def aliasable(value):
        if value and value.get('scalar_value'):return False
        return bool(value) and value.get('kind') not in ('literal','none','unknown','constructed') and (
            value.get('kind') in ('address','deref','function','allocation','call_result','container') or value.get('pointer_like') or
            '*' in value.get('type','') or '&' in value.get('type',''))

    @staticmethod
    def constant_cfg(function,env):
        """Only specialize immutable, unescaped literal arguments.

        No UF aliases, heap values, lookup results or mutable locals supply
        constants. Unknown conditions retain every original CFG successor.
        """
        blocked={i for i,p in enumerate(function.get('parameters',[])) if '&' in p.get('type','')}
        def scan(value):
            if isinstance(value,dict):
                target=value.get('target',{}) if value.get('kind')=='assign' else value.get('resource',{}) if value.get('mode') in ('write','readwrite') else {}
                if target.get('kind')=='param':blocked.add(target['index'])
                if value.get('kind')=='address' and value.get('base',{}).get('kind')=='param':blocked.add(value['base']['index'])
                for child in value.values():scan(child)
            elif isinstance(value,list):
                for child in value:scan(child)
        scan(function.get('blocks',[]))
        def literal(text):
            if text in ('false','nullptr','NULL'):return 0
            if text=='true':return 1
            if re.fullmatch(r'[+-]?(?:0[xX][0-9a-fA-F]+|[0-9]+)[uUlL]*',text):
                raw=re.sub('[uUlL]+$','',text)
                try:return int(raw,16 if 'x' in raw.lower() else 8 if len(raw)>1 and raw.startswith('0') else 10)
                except ValueError:return None
            return None
        def evaluate(value):
            kind=value.get('kind')
            if kind=='literal':
                # Raw expression casts can change integer values. Only use
                # compiler-evaluated expression constants here.
                try:return int(value['constant_integer'])
                except (KeyError,TypeError,ValueError):return None
            if kind=='param' and value.get('index') not in blocked:
                args=env.get('args',[]);i=value['index']
                if i<len(args):
                    term=args[i];typ=function['parameters'][i].get('type','')
                    number=literal(term[1]) if term[0]=='literal' else term[3] if term[0]=='enum_constant' and typ in ('bool','_Bool') else None
                    if number is not None and typ in ('bool','_Bool'):return int(bool(number))
                    if number==0 and '*' in typ:return 0
            if kind=='unary_condition' and value.get('operator')=='!':
                x=evaluate(value['operand']);return None if x is None else int(not x)
            if kind=='binary_condition':
                op=value.get('operator');a=evaluate(value['left']);b=evaluate(value['right'])
                if op=='&&' and (a==0 or b==0):return 0
                if op=='||' and ((a is not None and a!=0) or (b is not None and b!=0)):return 1
                if a is None or b is None:return None
                operations={'==':lambda:a==b,'!=':lambda:a!=b,'&&':lambda:bool(a and b),'||':lambda:bool(a or b)}
                return int(operations[op]()) if op in operations else None
            return None
        successors={b['id']:list(b['successors']) for b in function['blocks']}
        for block in function['blocks']:
            branch=next((r for r in reversed(block['events']) if r.get('kind')=='branch' and 'true_successor' in r and 'false_successor' in r and 'switch_cases' not in r),None)
            truth=evaluate(branch.get('condition',{})) if branch else None
            if truth is not None:successors[block['id']]=[branch['true_successor' if truth else 'false_successor']]
        reachable=set();todo=[function['entry']]
        while todo:
            i=todo.pop()
            if i in reachable:continue
            reachable.add(i);todo.extend(successors.get(i,[]))
        return successors,reachable

    def instantiate(self,function_id,context,activation,env=None,stack=()):
        if function_id not in self.functions:
            self.note('graph','missing_function_definition','No available callback or entry CFG',function_id);return None
        env=dict(env or {'args':[]})
        variants=self.function_variants.get(function_id,{})
        unit=env.get('_translation_unit')
        if (function_id,unit) in self.ambiguous_function_units:
            self.note('graph','ambiguous_native_symbol','Compiler symbol collision in this unit; callee body omitted',function_id);return None
        if unit is None and any(identity==function_id for identity,_ in self.ambiguous_function_units):
            self.note('graph','ambiguous_native_symbol','No unit context for a colliding compiler symbol',function_id);return None
        if len(variants)==1:unit=next(iter(variants))
        if (function_id,unit) in self.ambiguous_function_units or ((function_id in self.deferred_body_conflicts or function_id in self.ambiguous_metadata) and unit not in variants):
            self.note('graph','ambiguous_function_context','No unambiguous compiler body context; call body omitted',self.functions[function_id]['name']);return None
        function=variants[unit] if unit in variants else self.functions[function_id]
        env['_translation_unit']=unit
        incremental=bool(env.get('_incremental')) or function_id not in self.primary_function_ids
        node_count=len(self.incremental_nodes) if incremental else len(self.nodes)-len(self.incremental_nodes)
        node_limit=self.max_incremental_nodes if incremental else self.max_graph_nodes
        if len(stack)>self.max_call_depth or function_id in stack or node_count>=node_limit:
            code='recursive_call_not_expanded' if function_id in stack else 'graph_expansion_limit'
            self.note('graph',code,'Call body not expanded; other available CFG paths are retained',self.functions[function_id]['name']);return None
        if activation in self.activations:return self.activations[activation]
        if env.get('_activation_choices'):self.activation_choices[activation]=dict(env['_activation_choices'])
        if incremental:self.incremental_activations.add(activation)
        self._incremental_depth+=int(incremental)
        # Preserve original TU-private symbols; select only a compiler-proven body context.
        entry=activation+'/entry';exit=activation+'/exit'
        base={'file':function['file'],'line':function['line'],'function_id':function_id,'callee_name':function['name']}
        self.add_node(Node(entry,'entry',context,activation,function['name'],dict(base)))
        self.add_node(Node(exit,'exit',context,activation,function['name'],dict(base)))
        info={'entry':entry,'exit':exit,'function_id':function_id,'context':context,'activation':activation,'env':env}
        self.activations[activation]=info
        successors,reachable_blocks=self.constant_cfg(function,env)
        active_blocks=[b for b in function['blocks'] if b['id'] in reachable_blocks]
        blocks={};tails={};call_nodes=[];return_values=[]
        for block in active_blocks:
            head=activation+'/block'+str(block['id'])
            self.add_node(Node(head,'block',context,activation,function['name'],dict(base)))
            blocks[block['id']]=head;last=head
            for raw in block['events']:
                short=raw['id'].split(':b')[-1]
                ident=activation+'/b'+short
                args=[self.value(v,env,activation) for v in raw.get('args',[])]
                receiver=self.value(raw['receiver'],env,activation) if 'receiver' in raw else None
                resource=self.value(raw['resource'],env,activation) if 'resource' in raw else None
                node=Node(ident,raw['kind'],context,activation,function['name'],dict(raw),args,receiver,resource)
                node.data['value_environment']=env
                self.attach_supplement(node,function_id,raw['id'],unit)
                self.add_node(node);self.edge(last,ident);last=ident
                if raw.get('constructor_record') and raw.get('implicit')!='base_constructor' and receiver:
                    self.runtime_types[receiver].add(raw['constructor_record'])
                if raw['kind']=='call':
                    post=ident+'/post';node.post=post
                    self.add_node(Node(post,'post',context,activation,function['name'],dict(raw),args,receiver))
                    call_nodes.append(node);last=post
                if raw['kind']=='assign' and self.aliasable(raw.get('value')):
                    self.binding.union(self.value(raw['target'],env,activation),self.value(raw['value'],env,activation),ident)
                if raw['kind']=='assign' and self.analysis_options['callbacks']:
                    self.context_recovery.observe_assignment(raw.get('target'),raw.get('value'),env,activation)
                if raw['kind']=='declare':
                    for binding in raw.get('bindings',[]):
                        if self.analysis_options['callbacks']:
                            self.context_recovery.observe_assignment(binding.get('target'),binding.get('value'),env,activation)
                        if self.aliasable(binding['value']):
                            self.binding.union(self.value(binding['target'],env,activation),self.value(binding['value'],env,activation),ident)
                if raw['kind']=='return' and (function.get('returns_reference') or self.aliasable(raw.get('value'))):
                    return_values.append(self.value(raw['value'],env,activation))
            tails[block['id']]=last
        self.edge(entry,blocks[function['entry']])
        if function['exit'] in tails:self.edge(tails[function['exit']],exit)
        for block in active_blocks:
            branch=next((raw for raw in block['events'] if 'switch_cases' in raw),None)
            for successor in successors[block['id']]:
                cases=[case for case in branch.get('switch_cases',[]) if case['successor']==successor] if branch else []
                if cases:
                    if len(cases)!=1:
                        self.note('graph','ambiguous_switch_label','Retaining CFG successor without an ambiguous case label',tails[block['id']]);self.edge(tails[block['id']],blocks[successor]);continue
                    case=cases[0];ident=tails[block['id']]+'/case'+str(successor)
                    data=dict(branch);data.update(case);data['value_environment']=env
                    argument=self.value(branch.get('condition'),env,activation)
                    resource=self.value(case.get('value'),env,activation)
                    self.add_node(Node(ident,'switch_case',context,activation,function['name'],data,[argument],resource=resource))
                    self.edge(tails[block['id']],ident);self.edge(ident,blocks[successor])
                else:self.edge(tails[block['id']],blocks[successor])
        self.observe_supplementary_callable_sources(info,function,env)
        for node in call_nodes:
            if not node.data.get('callee') and node.data.get('callee_expression'):
                self.indirect_pending.append((node,env,activation,stack+(function_id,)))
            elif node.data.get('virtual_call') and (not self.boundary_for(node.data.get('callee_name','')) or self.source_body_policy(node.data.get('callee_name',''))):
                self.virtual_pending.append((node,env,activation,stack+(function_id,)))
            else:self.link_call(node,[node.data.get('callee')],env,activation,stack+(function_id,))
        info['return_values']=return_values
        self._incremental_depth-=int(incremental)
        return info

    def link_call(self,node,targets,env,activation,stack):
        self.context_recovery.on_call(node,env,activation,stack)
        targets=sorted(set(targets),key=str)
        for index,target in enumerate(targets):
            boundary=self.boundary_for(node.data.get('callee_name',''))
            body_policy=self.source_body_policy(node.data.get('callee_name',''))
            # An API contract may expose a real compiler body without replacing
            # its previous opaque continuation or projection summary. Dispatch
            # still supplies the actual target; the profile never names one.
            transparent=bool(boundary and body_policy and target in self.functions and
                (not self.functions[target].get('record') or self.functions[target].get('static_method') or
                 (node.receiver is not None and node.receiver[0] not in ('unknown','none'))))
            if transparent:
                boundary=None
                self.edge(node.id,node.post)
                self.apply_legacy_summary(node,env,activation)
                node.data['source_body_policy']=dict(body_policy)
            if target in self.functions and not boundary:
                if target not in self.primary_function_ids:self.apply_legacy_summary(node,env,activation)
                primary_targets=self._primary_targets_by_call.get(node.id)
                if primary_targets is not None:
                    original=sorted(primary_targets,key=str)
                    if target in original:child=node.id+'/callee'+(str(original.index(target)) if len(original)>1 else '')
                    else:child=node.id+'/supplement-callee'+str(index)
                else:child=node.id+'/callee'+(str(index) if len(targets)>1 else '')
                physical={i:fact for i,raw in enumerate(node.data.get('args',[])) for fact in [self.physical_argument(raw,env,activation)] if fact is not None}
                child_env={'this':node.receiver,'args':node.args,'_translation_unit':env.get('_translation_unit'),'_physical_args':physical}
                recovered_receiver=node.data.get('source_dispatch_receivers',{}).get(target)
                if recovered_receiver is not None:
                    from .source_consumption import SourceConsumption
                    unsafe_adjustment=(node.data.get('virtual_call')and node.data.get('callee')!=target and SourceConsumption.dynamic_origin(recovered_receiver)!=recovered_receiver)
                    child_env['this']=('unknown','source_virtual_this_adjustment_unproven')if unsafe_adjustment else recovered_receiver
                    child_env['_incremental']=True
                if transparent:child_env['_incremental']=True
                if env.get('_incremental') or target not in self.primary_function_ids or target in self._supplement_targets_by_call[node.id]:child_env['_incremental']=True
                if env.get('_activation_choices'):child_env['_activation_choices']=dict(env['_activation_choices'])
                callback=self.context_recovery.callable(node.receiver) if self.analysis_options['callbacks'] else None
                if callback and callback.get('function')==target:child_env.update(self.context_recovery.call_env(callback,node.args))
                child_info=self.instantiate(target,node.context,child,child_env,stack)
                if child_info is None:
                    self.opaque_call(node,'call_body_not_expanded','Missing, ambiguous, recursive or bounded callee body');continue
                self.edge(node.id,child_info['entry'],'call')
                self.edge(child_info['exit'],node.post,'return')
                if node.data.get('result'):
                    destination=self.value(node.data['result'],env,activation)
                    values=child_info.get('return_values',[])
                    if transparent or recovered_receiver is not None:
                        if values:self.note('graph','source_body_return_not_equated','Visible body retains original summaries; source proof consumer transports only actual proved reference locations',node.id)
                    elif target in self._supplement_targets_by_call[node.id] or target not in self.primary_function_ids:
                        resolved={self.binding.resolve(v) for v in values}
                        complete=node.data.get('target_set_complete',True) is True
                        if complete and len(targets)==1 and len(resolved)==1 and not self.apply_legacy_summary(node,env,activation):
                            self.binding.union(destination,next(iter(resolved)),node.id,incremental=True)
                        elif values:self.note('graph','supplement_return_not_equated','New alternatives do not merge distinct return objects',node.id)
                    else:
                        for result in values:self.binding.union(destination,result,node.id)
            else:
                if not target:
                    self.opaque_call(node,'unresolved_indirect_call','Indirect target unavailable');continue
                self.edge(node.id,node.post)
                # A standard shared_ptr handle and its pointee are distinct terms.
                # operator-> returns the represented pointee, never the handle itself.
                name=node.data.get('callee_name','')
                if (name.startswith('std::__shared_ptr_access<') or name.startswith('std::shared_ptr<') or name.startswith('std::unique_ptr<')) and name.endswith('::operator->') and node.receiver is not None and node.data.get('result'):
                    destination=self.value(node.data['result'],env,activation)
                    self.binding.union(destination,('pointee',node.receiver),node.id+':standard-shared-pointer-access')
                if name.startswith('std::enable_shared_from_this<') and name.endswith('::shared_from_this') and node.receiver is not None and node.data.get('result'):
                    destination=self.value(node.data['result'],env,activation)
                    self.binding.union(('pointee',destination),node.receiver,node.id+':standard-shared-from-this')
                    self.api_summary_calls.append({'node':node.id,'api':name,'effect':'returned shared_ptr pointee is this'})
                for model in self.return_models:
                    if fnmatch.fnmatchcase(name,model['function']):
                        if node.receiver is None or not node.data.get('result'):
                            self.note('graph','unmatched_return_projection','Return projection lacks receiver/result; no alias inferred',node.id);continue
                        self.binding.union(self.value(node.data['result'],env,activation),(model['projection'],node.receiver),node.id+':declared-return-projection')
                        self.api_summary_calls.append({'node':node.id,'api':name,'model':model})
                if self.analysis_options['callbacks'] and name=='std::bind' and node.args and node.data.get('result'):self.context_recovery.pending_binds[node.id]=node
                if name=='std::bind' and node.args and node.data.get('result'):
                    function=self.binding.resolve(node.args[0])
                    if function[0]=='function' and function[1] in self.functions:
                        definition=self.functions[function[1]];values=list(node.args[1:]);receiver=None
                        if definition.get('record') and not definition.get('static_method'):
                            if not values:
                                self.note('graph','unresolved_bind_receiver','Member std::bind receiver unavailable',node.id);continue
                            receiver=values.pop(0)
                            if 'shared_ptr<' in node.data.get('args',[{},{}])[1].get('type','') or 'unique_ptr<' in node.data.get('args',[{},{}])[1].get('type',''):
                                receiver=('pointee',receiver)
                        destination=self.value(node.data['result'],env,activation)
                        self.bound_callables[destination]={'function':function[1],'receiver':receiver,'args':values,'provenance':node.id}
                        primary=self._primary_bound_callable(node,env,activation)
                        if primary is not None:self.primary_budget_callables[destination]=primary
                        if self.analysis_options['callbacks']:
                            raw_values=list(node.data.get('args',[])[1:])
                            if definition.get('record') and not definition.get('static_method'):raw_values=raw_values[1:]
                            recipe=[self.bind_argument_recipe(raw,value,node.id) for raw,value in zip(raw_values,values)]
                            self.bound_callables[destination].update(kind='std_bind',argument_recipe=recipe,
                                args=[r['value'] if r['kind']=='bound' else ('unknown',node.id,'bind-runtime-argument') for r in recipe])
                        self.api_summary_calls.append({'node':node.id,'api':name,'effect':'compiler-bound member/function and argument list retained'})
                if node.data.get('callee_trivial'):
                    self.trivial_calls[node.data['callee_name']]+=1
                    continue
                self.external_calls[node.data.get('callee_name','<external>')]+=1
                self.pending_calls.append(node.id)
                if boundary:self.boundary_calls.append({'node':node.id,'function':node.data.get('callee_name'),'model':boundary})

    def bind_argument_recipe(self,raw,value,site):
        while raw.get('kind') in ('cast','constructed'):
            if raw.get('kind')=='cast' and raw.get('cast_kind') not in ('NoOp','Qualification','LValueToRValue'):break
            raw=raw.get('operand',raw.get('copy_source',{}))
        symbol=raw.get('id');names=[name for name,identities in self.global_declarations.items() if symbol in identities] if symbol else []
        names += [raw.get('qualified_name','')]
        for name in names:
            match=re.fullmatch(r'std::placeholders::_(\d+)',name)
            if match:return {'kind':'runtime','index':int(match.group(1))-1,'provenance':symbol}
        if symbol and re.fullmatch(r'c:@N@std@N@placeholders@_\d+(?:@translation-unit:.*)?',symbol):
            declared=re.fullmatch(r'_(\d+)',raw.get('name',''))
            canonical=re.search(r'std::_Placeholder<\s*(\d+)\s*>',raw.get('canonical_type',raw.get('type','')))
            if declared and canonical and declared.group(1)==canonical.group(1):return {'kind':'runtime','index':int(declared.group(1))-1,'provenance':symbol}
        # A placeholder without enough namespace provenance is still not a
        # real shared error_code object. Keep it unknown, never fake identity.
        if '_Placeholder<' in raw.get('type','') or (symbol and '@N@std@N@placeholders@' in symbol):
            return {'kind':'runtime','index':None,'provenance':symbol,'unknown':True}
        return {'kind':'bound','value':value}

    def boundary_for(self,name):
        matches=[model for model in self.boundary_models if fnmatch.fnmatchcase(name,model['function'])]
        if len(matches)>1:self.note('graph','overlapping_api_boundaries','Overlapping declarations all describe an opaque API',name)
        return matches[0] if matches else None

    def source_body_policy(self,name):
        if not self.analysis_options['definition_closure']:return None
        models=self.context_recovery.profile.get('source_body_models',[])
        matches=[m for m in models if fnmatch.fnmatchcase(name,m['function'])]
        return matches[0] if matches else None

    def start_entries(self,model):
        """Consume validated external-state/caller contracts, never local overrides."""
        return EntryContracts(self,IncompleteModel).start(model)

    @staticmethod
    def indirect_member(expression):
        while expression.get('kind') in ('deref','address','unary'):
            expression=expression.get('base',{})
        return expression if expression.get('kind') in ('field','param') else {}

    def validate_scoped_boundary(self,boundary):
        identities=set()
        for function in self.functions.values():
            if not fnmatch.fnmatchcase(function['name'],boundary['function']):continue
            for block in function['blocks']:
                for raw in block['events']:
                    member=self.indirect_member(raw.get('callee_expression',{}))
                    if member.get('name')==boundary['member']:
                        identity=member.get('id')
                        if identity:identities.add(identity)
        if len(identities)!=1:
            self.note('graph','unmatched_indirect_boundary','Scoped boundary lacks a unique compiler member',repr(boundary));return False
        return True

    def resolve_indirect_calls(self,strict=True):
        while self.indirect_pending:
            pending=self.indirect_pending;self.indirect_pending=[];progress=False
            for node,env,activation,stack in pending:
                callee=self.binding.resolve(self.value(node.data['callee_expression'],env,activation))
                targets={term[1] for term in list(self.binding.parent) if term[0]=='function' and self.binding.resolve(term)==callee}
                if callee[0]=='function':targets.add(callee[1])
                if self.analysis_options['callbacks']:
                    self._primary_targets_by_call[node.id]=set(targets)
                    descriptor=self.node_supplement.get(node.id,{})
                    raw=descriptor.get('raw_event',node.data)
                    table=self.callback_tables.resolve(raw.get('callee_expression',node.data['callee_expression']),env,activation,
                        function_id=self.activations[activation]['function_id'],callsite=node.id)
                    if table is not None:
                        mapped={self.supplementary_function_id(t,env.get('_translation_unit')) for t in table.targets}
                        added=mapped-targets
                        if added:self._supplement_target_calls.add(node.id)
                        self._supplement_targets_by_call[node.id].update(added)
                        targets.update(mapped)
                        node.data['callback_table_provenance']=table.provenance
                        node.data['target_set_complete']=not table.unknown
                        if table.unknown:self.edge(node.id,node.post)
                if not targets:
                    expression=node.data['callee_expression']
                    contracts=[b for b in self.indirect_api_boundaries
                               if expression.get('kind')=='field' and expression.get('qualified_name')==b['field']]
                    raw_expression=expression
                    while raw_expression.get('kind') in ('deref','address','unary'):
                        raw_expression=raw_expression.get('base',{})
                    member=raw_expression.get('name') if raw_expression.get('kind') in ('field','param') else None
                    scoped=[b for b in self.indirect_boundary_models
                            if fnmatch.fnmatchcase(node.function,b['function']) and member==b['member']]
                    if len(contracts)+len(scoped)>1:
                        self.note('graph','ambiguous_indirect_boundary','No single scoped API declaration; target remains unknown',node.id);contracts=[];scoped=[]
                    if scoped:
                        if not self.validate_scoped_boundary(scoped[0]):
                            self.indirect_pending.append((node,env,activation,stack));continue
                        node.data['callee_name']='<declared-boundary:'+member+'>'
                        node.data['opaque_indirect_api']=True
                        self.nodes[node.post].data.update(node.data)
                        self.edge(node.id,node.post)
                        self.external_calls[node.data['callee_name']]+=1
                        self.pending_calls.append(node.id)
                        self.boundary_calls.append({'node':node.id,'function':node.function,'model':scoped[0],
                                                    'callee_expression':expression,'effects':'opaque; no inferred callback body or safety'})
                        progress=True
                        continue
                    if contracts:
                        # This is an explicitly opaque ABI call, not a guessed concrete callback.
                        # Retain both call and return points and compiler expression provenance.
                        node.data['callee_name']=expression['qualified_name']
                        node.data['opaque_indirect_api']=True
                        self.nodes[node.post].data.update(node.data)
                        self.edge(node.id,node.post)
                        self.external_calls[node.data['callee_name']]+=1
                        self.pending_calls.append(node.id)
                        self.boundary_calls.append({'node':node.id,'function':node.data['callee_name'],'model':contracts[0],
                                                    'callee_expression':expression,'effects':'opaque; no inferred callback body or memory effects'})
                        progress=True
                        continue
                    self.indirect_pending.append((node,env,activation,stack));continue
                # The expression is retained as provenance; resolved names refer
                # to compiler function definitions, never guessed callbacks.
                names=[self.functions[t]['name'] if t in self.functions else self.declaration_names.get(t,t) for t in sorted(targets)]
                node.data['resolved_indirect_targets']=names
                if len(names)==1:
                    node.data['callee_name']=names[0];node.data['callee']=next(iter(targets))
                    self.nodes[node.post].data.update(node.data)
                self.link_call(node,sorted(targets),env,activation,stack);progress=True
            if not progress:
                if strict:
                    for node,_,_,_ in self.indirect_pending:self.opaque_call(node,'unresolved_function_pointer','Function pointer target unavailable; call body omitted')
                    self.indirect_pending=[]
                return

    def resolve_virtual_calls(self,strict=True):
        # Defer virtual dispatch until direct calls across all contexts have
        # contributed their object/return/field bindings. CFG block order is
        # deliberately not treated as source or execution order.
        while self.virtual_pending:
            pending=self.virtual_pending;self.virtual_pending=[];progress=False
            for node,env,activation,stack in pending:
                target=node.data.get('callee')
                records={record for obj,types in list(self.runtime_types.items())
                         if self.binding.resolve(obj)==self.binding.resolve(node.receiver) for record in types}
                source_receiver=None
                if not records and self.analysis_options.get('local_pointer'):
                    from .source_consumption import SourceConsumption
                    candidates=[]
                    for receiver in node.data.get('source_receiver_locations',[]):
                        origin=SourceConsumption.dynamic_origin(receiver)
                        proved=self.source_entry_dynamic_types.get(origin,frozenset())
                        if len(proved)==1 and self.runtime_types.get(origin,set())==set(proved):candidates.append((receiver,proved))
                    if len(candidates)==1:source_receiver,proved=candidates[0];records=set(proved)
                overrides=set();todo=list(self.overrides.get(target,()))
                while todo:
                    current=todo.pop()
                    if current in overrides:continue
                    overrides.add(current);todo+=list(self.overrides.get(current,()))
                targets=[]
                for record in sorted(records):
                    lineage=self.class_lineage.get(record,{record})
                    viable={candidate for candidate in overrides if self.functions[candidate].get('record') in lineage}
                    most_derived={candidate for candidate in viable if not any(
                        self.functions[candidate].get('record') in self.class_lineage.get(self.functions[other].get('record'),set())
                        and self.functions[candidate].get('record')!=self.functions[other].get('record') for other in viable)}
                    if most_derived:targets+=sorted(most_derived)
                    elif target in self.functions:targets.append(target)
                if not targets:self.virtual_pending.append((node,env,activation,stack));continue
                if source_receiver is not None:
                    node.data.setdefault('source_dispatch_receivers',{}).update({t:source_receiver for t in targets})
                    node.data['source_dispatch_proof']='Actual pointer view of explicit dynamic input; no UF union or sole-override guess'
                self.link_call(node,targets,env,activation,stack);progress=True
            if not progress:
                if strict:
                    for node,_,_,_ in self.virtual_pending:self.opaque_call(node,'unresolved_virtual_dispatch','Receiver dynamic type or overriding body unavailable; call body omitted')
                    self.virtual_pending=[]
                return

    def resolve_calls(self,final=False):
        while True:
            before=(len(self.nodes),len(self.binding.facts),len(self.indirect_pending),len(self.virtual_pending))
            self.resolve_indirect_calls(strict=False);self.resolve_virtual_calls(strict=False)
            recovered=self.context_recovery.resolve(final=False)
            self.collect_local_pointer_facts()
            source_changed=False
            if self.virtual_pending and self.analysis_options.get('local_pointer'):
                from .source_consumption import SourceConsumption
                if not hasattr(self,'source_consumption'):self.source_consumption=SourceConsumption(self)
                source_changed=self.source_consumption.refresh(proof_only=True)
            after=(len(self.nodes),len(self.binding.facts),len(self.indirect_pending),len(self.virtual_pending))
            if before==after and not recovered and not source_changed:break
        if final:
            self.resolve_indirect_calls(strict=True);self.resolve_virtual_calls(strict=True)
            self.context_recovery.resolve(final=True)

    def refresh_typed_resources(self):
        # Compatibility hook: v26 never rewrites primary resources.
        self.collect_local_pointer_facts()

    def start(self,name='main'):
        matches=self.function_names.get(name,[])
        if len(matches)!=1:
            self.note('graph','unmatched_entry','Program entry absent or ambiguous; no entry body activated',name);return None
        info=self.instantiate(matches[0],'main','main')
        if info is None:return None
        root_info=dict(info)
        if self.initializers:
            if self.deferred_initializer_conflicts:self.note('graph','ambiguous_global_initializers','Conflicting initializers omitted; remaining entry graph is retained')
            available_initializers=[]
            for identity,value in self.initializers.items():
                if identity in self.deferred_initializer_conflicts:continue
                if not all(k in value for k in ['file','offset','callee','receiver']):
                    self.note('graph','unsupported_initializer_metadata','Initializer lacks compiler details; other entry paths retained',identity);continue
                available_initializers.append(value)
            files={i['file'] for i in available_initializers}
            if len(files)>1:
                self.note('graph','unknown_global_initialization_order','Cross-unit initializer ordering omitted; entry CFG retained')
                self.contexts['main']=root_info;return info
            start='global-initialization'
            self.add_node(Node(start,'startup','main','global-initialization','<global-initialization>',{}))
            last=start
            for index,raw in enumerate(sorted(available_initializers,key=lambda r:(r['file'],r['offset']))):
                activation='global-init-'+str(index)
                receiver=self.value(raw['receiver'],{},activation)
                if raw.get('constructor_record'):self.runtime_types[receiver].add(raw['constructor_record'])
                args=[self.value(v,{},activation) for v in raw.get('args',[])]
                site=activation+'/construct';post=site+'/post'
                self.add_node(Node(site,'call','main',activation,'<global-initialization>',dict(raw),args,receiver,post=post))
                self.add_node(Node(post,'post','main',activation,'<global-initialization>',dict(raw),args,receiver))
                self.edge(last,site)
                child=self.instantiate(raw['callee'],'main',activation+'/callee',{'this':receiver,'args':args})
                if child is None:self.opaque_call(self.nodes[site],'initializer_body_not_expanded','Global initializer body unavailable')
                else:self.edge(site,child['entry'],'call');self.edge(child['exit'],post,'return')
                last=post
            self.edge(last,info['entry']);root_info['entry']=start
            last=info['exit']
            for index,raw in reversed(list(enumerate(sorted(available_initializers,key=lambda r:(r['file'],r['offset']))))):
                if 'destructor' not in raw:continue
                activation='global-destroy-'+str(index);site=activation+'/call';post=site+'/post'
                data=dict(raw);data.update(raw['destructor']);data['implicit']='global_destructor'
                receiver=self.value(raw['receiver'],{},activation)
                self.add_node(Node(site,'call','main',activation,'<global-destruction>',data,[],receiver,post=post))
                self.add_node(Node(post,'post','main',activation,'<global-destruction>',data,[],receiver))
                self.edge(last,site)
                child=self.instantiate(data['callee'],'main',activation+'/callee',{'this':receiver,'args':[]})
                if child is None:self.opaque_call(self.nodes[site],'initializer_body_not_expanded','Global initializer body unavailable')
                else:self.edge(site,child['entry'],'call');self.edge(child['exit'],post,'return')
                last=post
            if last!=info['exit']:
                final='process-exit';self.add_node(Node(final,'process_exit','main','global-destruction','<process-exit>',{}))
                self.edge(last,final);root_info['exit']=final
        self.contexts['main']=root_info
        return info

    def reachable(self,start,end,*,local=False,required=None):
        key=(start,end,local,required)
        if key in self.reach_cache:return self.reach_cache[key]
        if not local and required is None:
            sc = self.nodes[start].context
            ec = self.nodes[end].context
            if sc != ec:
                ck = (id(self.edges), len(self.edges))
                creach = getattr(self, '_ctx_reach_cache', None)
                if creach is None or creach[0] != ck:
                    adj = {}
                    for u, v, _, _ in self.edges:
                        cu, cv = self.nodes[u].context, self.nodes[v].context
                        if cu != cv:
                            adj.setdefault(cu, set()).add(cv)
                    tc = {}
                    for c0 in list(adj):
                        vis = set(); st = list(adj.get(c0, ()))
                        while st:
                            cur = st.pop()
                            if cur in vis: continue
                            vis.add(cur)
                            st.extend(adj.get(cur, ()))
                        tc[c0] = vis
                    creach = (ck, tc)
                    self._ctx_reach_cache = creach
                if ec not in creach[1].get(sc, ()):
                    return False
        source_key=(start,local,required)
        if source_key not in self.reach_sets:
            context=self.nodes[start].context;todo=[(start,False)];seen=set();reachable=set()
            while todo:
                node,marked=todo.pop()
                if (node,marked) in seen:continue
                seen.add((node,marked))
                if required is None or marked:reachable.add(node)
                for _,target,kind,_ in self.successors[node]:
                    if local and (kind in ('spawn','join','ordering') or self.nodes[target].context!=context):continue
                    todo.append((target,marked or kind==required))
            if len(self.reach_sets)>=32:self.reach_sets.pop(next(iter(self.reach_sets)))
            self.reach_sets[source_key]=reachable
        result=end in self.reach_sets[source_key]
        if len(self.reach_cache)>=200000:self.reach_cache.clear()
        self.reach_cache[key]=result;return result

    def compute_locks(self):
        """Must-hold fixed point on ordinary matched-call CFG; spawn does not inherit locks."""
        def normalize(t):
            return ('lock_mode',self.binding.resolve(t[1]),t[2]) if t[0]=='lock_mode' else self.binding.resolve(t)
        self.lock_effects={node:(kind,normalize(domain)) for node,(kind,domain) in self.lock_effects.items()}
        root_locks={node:{normalize(t) for t in values} for node,values in self.entry_locks.items()}
        all_locks={value[1] for value in self.lock_effects.values()} | set().union(*root_locks.values()) if root_locks else {value[1] for value in self.lock_effects.values()}
        reachable=set();roots=[info['entry'] for info in self.contexts.values()]
        todo=list(roots)
        while todo:
            node=todo.pop()
            if node in reachable:continue
            reachable.add(node)
            todo += [target for _,target,kind,_ in self.successors[node] if kind in ('cfg','call','return','declared_sequence')]
        self.held_in={node:set(all_locks) for node in reachable};self.held_out={node:set(all_locks) for node in reachable}
        # Distinguish actual acquire effects from per-call caller capabilities.
        # Only the former survive a declared sequence boundary by themselves.
        track_actual=bool(set(root_locks)-set(roots))
        actual_in={node:set(all_locks)for node in reachable}if track_actual else{}
        actual_out={node:set(all_locks)for node in reachable}if track_actual else{}
        for node in roots:self.held_in[node]=set(root_locks.get(node,()));self.held_out[node]=set(root_locks.get(node,()))
        if track_actual:
            for node in roots:actual_in[node]=set();actual_out[node]=set()
        work=deque(sorted(reachable));queued=set(work);steps=0
        while work:
            node=work.popleft();queued.discard(node);steps+=1
            if steps>max(100000,len(reachable)*100):
                self.note('topology','lock_fixedpoint_limit','Lock iteration stopped; uncertain held-lock facts discarded')
                self.held_in={n:set() for n in reachable};self.held_out={n:set() for n in reachable}
                return {'nodes':len(reachable),'iterations':steps,'lock_domains':len(all_locks),'limited':True}
            predecessors=[start for start,_,kind,_ in self.predecessors[node] if kind in ('cfg','call','return','declared_sequence') and start in reachable]
            acquired=set()if not track_actual or node in roots or not predecessors else set.intersection(*(actual_out[p]for p in predecessors))
            if node in roots:incoming=set(root_locks.get(node,()))
            elif node in root_locks:incoming=set(acquired)|set(root_locks[node])
            else:incoming=set()if not predecessors else set.intersection(*(self.held_out[p]for p in predecessors))
            outgoing=set(incoming)
            acquired_out=set(acquired)
            effect=self.lock_effects.get(node)
            if effect:
                kind,mutex=effect
                if kind=='acquire':
                    outgoing.add(mutex)
                    if track_actual:acquired_out.add(mutex)
                else:
                    outgoing.discard(mutex)
                    if track_actual:acquired_out.discard(mutex)
            if incoming!=self.held_in[node] or outgoing!=self.held_out[node]or(track_actual and(acquired!=actual_in[node]or acquired_out!=actual_out[node])):
                self.held_in[node]=incoming;self.held_out[node]=outgoing
                if track_actual:actual_in[node]=acquired;actual_out[node]=acquired_out
                for _,target,kind,_ in self.successors[node]:
                    if kind in ('cfg','call','return','declared_sequence') and target in reachable and target not in queued:
                        queued.add(target);work.append(target)
        return {'nodes':len(reachable),'iterations':steps,'lock_domains':len(all_locks)}

    def serialize(self):
        result={'nodes':[{'id':n.id,'kind':n.kind,'context':n.context,'function':n.function,
                          'data':self._plain_data(n.data),'arguments':[term_text(self.binding.resolve(t)) for t in n.args],
                          'receiver':term_text(self.binding.resolve(n.receiver)) if n.receiver else None,
                          'held_locks':sorted(term_text(x) for x in self.held_in.get(n.id,set()))}
                         for n in sorted(self.nodes.values(),key=lambda n:n.id)],
                'edges':[{'from':a,'to':b,'kind':kind,'binding':term_text(key) if key else None} for a,b,kind,key in self.edges],
                'binding_facts':self.binding.facts,'external_calls':dict(sorted(self.external_calls.items())),
                'functions':len(self.functions),'contexts':self._plain_data(self.contexts),'compiler_trivial_calls':dict(sorted(self.trivial_calls.items())),
                'analysis_diagnostics':self.diagnostics,'diagnostic_counts':dict(self.diagnostic_counts),'diagnostics_overflow':self.diagnostics_overflow,
                'analysis_boundaries':self.boundary_calls,'api_summaries':self.api_summary_calls,'entry_contracts':self.entry_contracts,
                'entry_locks':{node:[term_text(t) for t in locks] for node,locks in self.entry_locks.items()},
                'context_executors':{k:term_text(self.binding.resolve(v)) for k,v in self.context_executors.items()},
                'serialized_executor_domains':[term_text(self.binding.resolve(v)) for v in sorted(self.serialized_executor_domains,key=repr)]}
        if self.context_recovery.enabled or self.context_recovery.capture_facts:result['recovered_contexts']=self.context_recovery.serialize()
        if self.context_choices:result['context_alternatives']=self.context_choices
        if self.activation_choices:result['activation_alternatives']=self.activation_choices
        if self.analysis_options['local_pointer']:
            result['local_pointer_sidecars']={k:v.serialize() if hasattr(v,'serialize') else v for k,v in self.local_pointer_sidecars.items()}
            result['local_pointer_sources']=self.local_pointer_sources
        return result
