"""Validated library-input and caller-synchronization contracts.

These describe external initial state and explicit API boundaries. They cannot
name a local slot, a selected lookup result, or a synthetic callee target.
"""
import json

class EntryContracts:
    TOP = {'kind','basis','preconditions','objects','entries','boundaries',
           'return_models','serialized_executor_objects','object_aliases',
           'indirect_api_boundaries','indirect_boundaries','context_profile'}
    FORBIDDEN = {'local_bindings','result_bindings','field_bindings','selected_locals',
                 'selected_results','return_aliases','argument_aliases'}
    ENTRY = {'context','function','parameter_types','receiver','arguments','executor_of',
             'held_locks','held_locks_reason','sequence','sequence_reason','translation_unit'}

    def __init__(self,program,error):
        self.p=program;self.error=error

    def require(self,condition,message):
        if not condition:raise self.error(message)

    def path(self,value,context,allow_mode=False):
        if isinstance(value,str):return ('external_argument',context,value)
        self.require(isinstance(value,dict),'Contract value requires an object path or literal')
        if 'literal' in value:
            self.require(set(value)=={'literal'},'Literal arguments cannot carry ignored properties')
            literal=value['literal']
            self.require(literal is None or isinstance(literal,(str,int,float,bool)),'Invalid literal contract')
            return ('literal','nullptr' if literal is None else json.dumps(literal,ensure_ascii=False))
        allowed={'object','global','fields'} | ({'mode'} if allow_mode else set())
        self.require(not set(value)-allowed,'Unknown object-path properties: '+str(sorted(set(value)-allowed)))
        self.require(('global' in value) != ('object' in value),'Object path requires exactly one external object or compiler global')
        if 'global' in value:
            declarations=self.p.global_declarations.get(value['global'],set())
            if len(declarations)!=1:
                self.p.note('graph','unmatched_global_path','Global declaration absent or ambiguous',str(value['global']));return ('unknown',context,'global:'+str(value['global']))
            term=('global',next(iter(declarations)))
        else:
            self.require(value.get('object') in self.objects,'Contract references an undeclared object')
            term=('external_object',value['object'])
        for field in value.get('fields',[]):
            if isinstance(field,str):
                declarations=self.p.field_declarations.get(field,set())
                if len(declarations)!=1:
                    self.p.note('graph','unmatched_field_path','Compiler field absent or ambiguous',field);return ('unknown',context,'field:'+field)
                identity,name=next(iter(declarations))
            else:
                self.require(isinstance(field,list) and len(field)==2,'Field paths require compiler identity/name pairs')
                identity,name=field
                if (identity,name) not in self.p.field_symbols:
                    candidates=self.p.field_canonical_symbols.get((identity,name),set())
                    if len(candidates)!=1:
                        self.p.note('graph','unmatched_field_path','Compiler field identity absent or ambiguous',str(field));return ('unknown',context,'field:'+str(field))
                    identity=next(iter(candidates))
            term=('field',term,identity,name)
        return term

    def locks(self,step,root,context):
        values=step.get('held_locks',root.get('held_locks',[]))
        reason=step.get('held_locks_reason',root.get('held_locks_reason'))
        # Provenance text is metadata, not a detection precondition.
        result=[]
        for value in values:
            self.require(isinstance(value,dict),'Caller-held locks require object paths')
            mode=value.get('mode','exclusive')
            self.require(mode in ('shared','exclusive'),'Caller-held locks require shared or exclusive mode')
            term=self.path(value,context,allow_mode=True)
            if term[0]!='unknown':result.append(('lock_mode',term,mode))
        return result

    def start(self,model):
        self.require(model.get('kind')=='concurrent_library_entries','Unsupported entry model')
        self.p.context_recovery.configure(model.get('context_profile'))
        if self.p.context_recovery.enabled:model=self.p.context_recovery.recover_entries(model)
        forbidden=sorted(k for k in self.FORBIDDEN if model.get(k))
        self.require(not forbidden,'Internal selected-object overrides are unsupported: '+', '.join(forbidden))
        # Empty legacy overrides are harmless but still explicitly recognized.
        unknown=set(model)-self.TOP-self.FORBIDDEN
        self.require(not unknown,'Unknown entry-model properties: '+str(sorted(unknown)))
        roots=model.get('entries',[]);self.objects=model.get('objects',{})
        self.require(isinstance(roots,list) and isinstance(self.objects,dict),'Entry contracts require roots, objects and provenance')
        p=self.p
        p.boundary_models=model.get('boundaries',[])
        p.return_models=model.get('return_models',[])
        p.indirect_api_boundaries=model.get('indirect_api_boundaries',[])
        p.indirect_boundary_models=model.get('indirect_boundaries',[])
        for boundary in p.boundary_models:
            self.require('function' in boundary and set(boundary)<={'function','reason'},'Opaque functions require API and reason')
        for boundary in p.indirect_api_boundaries:
            self.require('field' in boundary and set(boundary)<={'field','reason'},'Indirect API boundaries require qualified field and reason')
        for boundary in p.indirect_boundary_models:
            self.require({'function','member'}<=set(boundary) and set(boundary)<={'function','member','reason'},'Scoped indirect boundaries require function/member/reason')
        for summary in p.return_models:
            self.require({'function','projection'}<=set(summary) and set(summary)<={'function','projection','reason'} and summary['projection'] in ('executor','pointee'),'Return projections require API/projection/reason')
        for serial in model.get('serialized_executor_objects',[]):
            self.require('object' in serial and set(serial)<={'object','reason'} and serial['object'] in self.objects,'Serialized executors require owner and reason')
            p.serialized_executor_domains.add(('executor',('external_object',serial['object'])))
        for identifier,description in self.objects.items():
            self.require(isinstance(description,dict),'Object descriptions must be mappings')
            unknown=set(description)-{'type','lifetime','meaning','provenance','fields','pointee','dynamic_type'}
            self.require(not unknown,'Unknown object contract properties: '+str(sorted(unknown)))
            if description.get('dynamic_type'):
                records={f['record'] for f in p.functions.values() if f.get('record') and f['name'].rsplit('::',1)[0]==description['dynamic_type']}
                if len(records)!=1:self.p.note('graph','unmatched_dynamic_type','Declared dynamic type not uniquely present',description['dynamic_type']);records=set()
                p.runtime_types[('external_object',identifier)].update(records)
                if records:p.source_entry_dynamic_types[('external_object',identifier)]=frozenset(records)
            self.require(isinstance(description.get('fields',{}),dict),'Owned fields must map compiler names to objects')
            for name,target in description.get('fields',{}).items():
                self.require(target in self.objects,'Owned-field contract target is undeclared')
                field=self.path({'object':identifier,'fields':[name]},'<initial-state>')
                p.binding.union(field,('external_object',target),'declared initial owned field: '+name)
            if 'pointee' in description:
                self.require(description['pointee'] in self.objects,'Pointee contract target is undeclared')
                p.binding.union(('pointee',('external_object',identifier)),('external_object',description['pointee']),'declared initial smart-pointer pointee')
        for alias in model.get('object_aliases',[]):
            self.require({'left','right'}<=set(alias) and set(alias)<={'left','right','reason'},'Initial object equalities require paths and source provenance')
            p.binding.union(self.path(alias['left'],'<initial-state>'),self.path(alias['right'],'<initial-state>'),{'declared_initial_identity':alias})
        for root in roots:
            self.require(isinstance(root,dict),'Library entries must be mappings')
            self.require(not set(root)-self.ENTRY,'Unknown library-entry properties: '+str(sorted(set(root)-self.ENTRY)))
            context=root.get('context')
            self.require(isinstance(context,str) and context not in p.contexts,'Library contexts must be unique names')
            if context in p.context_recovery.entry_choices:p.context_choices[context]=dict(p.context_recovery.entry_choices[context])
            sequence=root.get('sequence')
            if sequence is not None:
                self.require('function' not in root and isinstance(sequence,list),'Entry sequences require source provenance and real API steps')
                self.require(not set(root)-{'context','sequence','sequence_reason','held_locks','held_locks_reason','executor_of'},'Per-step receiver/arguments belong inside each sequence step')
            else:sequence=[root]
            infos=[]
            for index,step in enumerate(sequence):
                self.require(isinstance(step,dict),'Sequence steps must be mappings')
                self.require(not set(step)-self.ENTRY,'Unknown sequence-step properties')
                if root.get('sequence') is not None:
                    self.require(not set(step)-{'function','parameter_types','receiver','arguments','held_locks','held_locks_reason','executor_of','translation_unit'},'Nested sequences or per-step actor contexts are unsupported')
                self.require(bool(step.get('function')),'Library entry requires a function name')
                matches=p.function_names.get(step['function'],[])
                if 'translation_unit' in step:
                    matches=[f for f in matches if (p.functions[f].get('translation_unit')==step['translation_unit'] or step['translation_unit'] in p.function_variants.get(f,{}))]
                if 'parameter_types' in step:
                    matches=[f for f in matches if [v['type'] for v in p.functions[f]['parameters']]==step['parameter_types']]
                if len(matches)!=1:
                    p.note('graph','unmatched_library_entry','Entry absent or ambiguous; other entries retained',step['function']);continue
                function=p.functions[matches[0]];receiver=step.get('receiver')
                if function.get('record') and not function.get('static_method') and receiver is None:
                    p.note('graph','unknown_entry_receiver','Method receiver unspecified; receiver-dependent matches may be empty',step['function'])
                self.require(receiver is None or receiver in self.objects,'Unknown receiver contract')
                arguments=step.get('arguments',[])
                if len(arguments)>len(function['parameters']):
                    p.note('graph','unmatched_entry_signature','Too many arguments for this entry; other entries retained',step['function']);continue
                env={'this':('external_object',receiver) if receiver is not None else ('unknown',context,'receiver'),'args':[self.path(v,context) for v in arguments]}
                if context in p.context_recovery.recovered_contexts:env['_incremental']=True
                if len(arguments)<len(function['parameters']):
                    p.note('graph','unknown_entry_arguments','Unspecified parameters remain unknown',step['function'])
                    env['args'] += [('unknown',context,'arg'+str(i)) for i in range(len(arguments),len(function['parameters']))]
                env['_physical_args']={i:fact for i,(argument,parameter,term) in enumerate(zip(arguments,function['parameters'],env['args'])) for fact in [p.input_physical_argument(argument,parameter,term)] if fact is not None}
                if 'translation_unit' in step:env['_translation_unit']=step['translation_unit']
                activation=context if len(sequence)==1 else context+'/sequence-'+str(index)
                info=p.instantiate(matches[0],context,activation,env)
                if info is None:continue
                p.entry_locks[info['entry']]=self.locks(step,root,context)
                info['entry_origin']='explicit_library_contract';infos.append(info)
                if len(infos)>1:
                    p.edge(infos[-2]['exit'],info['entry'],'declared_sequence')
                owner=step.get('executor_of',root.get('executor_of'))
                if owner:
                    self.require(owner in self.objects,'Entry executor owner must be declared')
                    domain=('executor',('external_object',owner))
                    self.require(context not in p.context_executors or p.context_executors[context]==domain,'One actor sequence cannot change declared executor domain')
                    p.context_executors[context]=domain
            if not infos:continue
            context_info=dict(infos[0]);context_info['exit']=infos[-1]['exit']
            context_info['declared_steps']=[{'entry':i['entry'],'exit':i['exit'],'function_id':i['function_id']} for i in infos]
            context_info['sequence_is_atomic']=False
            p.contexts[context]=context_info
        p.entry_contracts={'initial_object_relationships':'declared input state, not recovered heap facts',
                           'caller_locks':'explicit input facts; explanation text is optional; reset at each declared API entry',
                           'sequences':'same-actor order only; no cross-thread atomicity or exclusion edge'}
        if p.context_recovery.enabled:
            p.entry_contracts['context_profile']='explicit source-contracted enhanced scenario; legacy independent roots unchanged unless selected recovery mode says otherwise'
            p.context_recovery.attach_lifecycle()
        return model
