"""Opt-in, source-contracted callable, task, entry and lifecycle recovery.

No case names, selected return aliases or implicit caller capabilities.  A
profile supplies API semantics; the compiler supplies targets and expressions.
Unknown facts remain local gaps.  Association is never a retention proof.
"""
from collections import defaultdict,deque
from copy import deepcopy
import fnmatch,hashlib,json


def key(value):return json.dumps(value,sort_keys=True,separators=(',',':'))
def digest(value):return hashlib.sha256(key(value).encode()).hexdigest()[:20]

ANALYSIS_FLAGS=('definition_closure','callbacks','async','ownership','lifecycle','entry_recovery','local_pointer')

def normalize_analysis_options(options=None):
    """One machine-readable, global policy; native schema never selects it."""
    options=dict(options or {})
    if set(options)-({'version'}|set(ANALYSIS_FLAGS)):raise ValueError('Unknown analysis option')
    if options.get('version',1)!=1:raise ValueError('analysis_options requires version 1')
    if any(type(options.get(flag,False)) is not bool for flag in ANALYSIS_FLAGS):raise ValueError('Analysis flags must be booleans')
    return {'version':1,**{flag:options.get(flag,False) for flag in ANALYSIS_FLAGS}}


class ContextRecovery:
    EFFECTS={'sync_invoke','async_submit','inline_or_async','thread_start','thread_construct',
             'thread_join','thread_detach','task_move','forward_reference',
             'resource_associate','group_release','borrow_callable'}
    MODEL_FIELDS={'function','effect','callable_arg','invoke_args','executor_arg',
                  'executor_serial','handle','source_arg','source','replace_body',
                  'resource_arg','owner_arg','group_arg','arity','normal_return_requires_empty_destination'}
    PROFILE_FIELDS={'version','source','api_models','ownership_models','entry_recovery','lifecycle','budgets','source_body_models','blocking_models'}

    def __init__(self,program):
        self.p=program;self.enabled=False;self.profile={};self.models=[]
        self.callables={};self.pending={};self.done=set();self.tasks={}
        self.handle_tasks=defaultdict(set);self.detached=set();self.registry=defaultdict(list)
        self.handle_history=defaultdict(list)
        self.constructed_sources={};self.capture_facts=[];self.api_facts=[]
        self.entry_facts=[];self.lifecycle_facts=[];self.budgets={}
        self.resource_facts=[];self.release_requests=[]
        self.entry_choices={}
        self.recovered_contexts=set()
        self.ownership=None;self.forwarded_references={}
        self.callable_transports={}
        self.pending_assignments={};self.direct_bind_calls={}
        self.pending_binds={}
        self.conflicting_submissions=set()
        # Optional independent ownership/provenance adapter. It must return
        # verified token facts; this module never infers ownership from a type.
        self.capture_owner_hook=None

    def configure(self,profile):
        if not profile:return
        if set(profile)-self.PROFILE_FIELDS:raise ValueError('Unknown context profile fields')
        if profile.get('version')!=1 or not profile.get('source'):raise ValueError('Context profile requires version1 and source contract')
        self.profile=deepcopy(profile)
        blocking=profile.get('blocking_models',[])
        if not isinstance(blocking,list):raise ValueError('blocking_models must be an array')
        allowed={'function','blocking','request_mode','recursive','acquire_on_normal_return','source'}
        for model in blocking:
            if (not isinstance(model,dict)or not allowed<=set(model)or set(model)-allowed-{'parameter_types'}or not isinstance(model.get('function'),str)or not model['function']or not isinstance(model.get('source'),str)or not model['source']or type(model.get('blocking'))is not bool or type(model.get('acquire_on_normal_return'))is not bool or model.get('request_mode')not in('shared','exclusive')or not(type(model.get('recursive'))is bool or model.get('recursive')=='unknown')or('parameter_types'in model and(not isinstance(model['parameter_types'],list)or any(not isinstance(t,str)or not t for t in model['parameter_types'])))):
                raise ValueError('Invalid source blocking acquisition contract')
        self.blocking_models=deepcopy(blocking)
        bodies=profile.get('source_body_models',[])
        if not isinstance(bodies,list):raise ValueError('Source body models must be an array')
        for body in bodies:
            if (not isinstance(body,dict) or set(body)!={'function','policy','source'}
                    or not isinstance(body['function'],str) or not body['function']
                    or not isinstance(body['source'],str) or not body['source']
                    or body['policy']!='visible_body_over_opaque_boundary'):
                raise ValueError('Source body model requires function/source and known visible-body policy')
        self.enabled=any(self.p.analysis_options[k] for k in ('callbacks','async','ownership','lifecycle','entry_recovery'))
        transport={'forward_reference','borrow_callable'}
        associations={'resource_associate','group_release'}
        self.models=[m for m in profile.get('api_models',[]) if
            (m.get('effect') in transport and self.p.analysis_options['callbacks']) or
            (m.get('effect') in associations and self.p.analysis_options['ownership']) or
            (m.get('effect') not in transport|associations and self.p.analysis_options['async'])]
        limits={'tasks':64,'callables':512,'caller_depth':4,'entry_candidates':32,'proof_nodes':5000}
        limits.update(profile.get('budgets',{}))
        if set(limits)-{'tasks','callables','caller_depth','entry_candidates','proof_nodes'} or any(not isinstance(v,int) or isinstance(v,bool) or v<=0 for v in limits.values()):raise ValueError('Positive finite context budgets required')
        self.budgets=limits
        if self.p.analysis_options['ownership'] and profile.get('ownership_models'):
            from .source_ownership import SourceOwnership
            self.ownership=SourceOwnership(self.p,profile['ownership_models'])
            self.capture_owner_hook=self.ownership.capture_owner
            self.p.ownership_argument=self.ownership_argument
        for model in self.models:
            if set(model)-self.MODEL_FIELDS or model.get('effect') not in self.EFFECTS or not model.get('function') or not model.get('source'):raise ValueError('API model requires function/effect/source')
            if model.get('executor_serial') and 'executor_arg' not in model:raise ValueError('Serial executor requires source-bound executor argument')
            if 'normal_return_requires_empty_destination' in model:
                if type(model['normal_return_requires_empty_destination']) is not bool or model.get('effect')!='task_move':
                    raise ValueError('Empty destination on normal return is a task-move API contract')

    def gap(self,code,message,site=None):self.p.note('context',code,message,site)

    def value(self,raw,env,activation):
        if not self.p.analysis_options['callbacks']:return None
        kind=raw.get('kind')
        if kind=='call_result':
            identity=(activation,raw.get('key'))
            if identity in self.forwarded_references:return self.forwarded_references[identity]
            if identity in self.callable_transports:return self.callable_transports[identity]
        if kind in ('capture','captured_decl','unsupported_capture'):
            ident=raw.get('capture_id') or ('captured-this' if raw.get('id')=='captured-this' or raw.get('is_this') else raw.get('id'))
            captures=env.get('_captures',{})
            if ident in captures:return captures[ident]
            self.gap('unresolved_lexical_capture','No actual callable capture environment',activation+':'+str(ident))
            return ('unknown',activation,'unresolved-capture:'+str(ident))
        if kind=='constructed' and raw.get('copy_source'):
            term=('constructed_value',activation,raw.get('key',digest(raw)))
            self.constructed_sources[term]=self.p.value(raw['copy_source'],env,activation)
            return term
        if kind!='lambda':return None
        closure=self.p.supplement_value(raw['closure'],env,activation) if isinstance(raw.get('closure'),dict) else ('callable',activation,raw.get('closure_id',raw.get('key',digest(raw))))
        if closure in self.callables:return closure
        if len(self.callables)>=self.budgets.get('callables',512):
            self.gap('callable_expansion_limit','Callable budget reached; target remains local unknown',activation)
            return ('unknown',activation,'callable-budget')
        target=self.p.supplementary_function_id(raw.get('function',raw.get('target')),env.get('_translation_unit'));captures={};typed_captures={};capture_cells={};facts=[]
        for index,capture in enumerate(raw.get('captures',[])):
            source=capture.get('source',capture.get('value'))
            mode=capture.get('mode') or ('this' if capture.get('is_this') else 'by_reference' if capture.get('by_reference') else 'by_value')
            ident=capture.get('capture_id',capture.get('decl','captured-this' if capture.get('is_this') else capture.get('name','capture-'+str(index))))
            original=self.p.supplement_value(source,env,activation) if source else ('unknown',activation,'missing-capture-source')
            # Raw this is a pointer value, not a copy of the parent object and
            # certainly not a lifetime lease. A by-reference variable remains
            # its original location. Copies of mutable local values are not UF
            # equated to that mutable slot.
            if mode in ('this','by_reference'):value=original
            elif source and source.get('kind') in ('literal','function','this','allocation','call_result'):value=original
            elif source and source.get('kind')=='param' and not self._parameter_written(source,env):value=original
            else:value=('capture_value',closure,str(ident))
            captures[ident]=value
            if capture.get('decl'):captures[capture['decl']]=value
            if mode=='this':captures['captured-this']=value
            from .provenance import ObjectIdentity,Location,Reference,Value,Unknown
            evaluator=env.get('_provenance_evaluator')
            source_value=evaluator.evaluate(source).term if evaluator and source else None
            if mode=='this' and original[0]!='unknown':typed_value=Value(('capture',closure,str(ident)),ObjectIdentity(original),True)
            elif mode=='by_reference' and isinstance(source_value,(Location,Reference)):typed_value=Reference(source_value.location if isinstance(source_value,Reference) else source_value)
            elif isinstance(source_value,Value) and source_value.pointer and isinstance(source_value.target,ObjectIdentity):
                typed_value=source_value;value=source_value.target.key;captures[ident]=value
                if capture.get('decl'):captures[capture['decl']]=value
            elif isinstance(source_value,Value) and not isinstance(source_value.target,Unknown):typed_value=source_value
            else:typed_value=Unknown('captured_value_source_unproven',str(ident))
            typed_captures[ident]=typed_value
            if capture.get('decl'):typed_captures[capture['decl']]=typed_value
            if mode=='this':typed_captures['captured-this']=typed_value
            field=capture.get('field');fact={'closure':closure,'target':target,'capture':ident,'field':field,'source':original,'value':value,'mode':mode,'provenance':raw.get('key'),'retention':'not_proven'}
            if isinstance(field,dict) and field.get('id') and mode not in ('by_reference','this'):
                location=Location(ObjectIdentity(closure)).member(field['id'])
                capture_cells[ident]={'location':location,'value':typed_value,'origin':raw.get('key'),'field':field}
                typed_captures[ident]=location
                if capture.get('decl'):typed_captures[capture['decl']]=location;capture_cells[capture['decl']]=capture_cells[ident]
                if mode=='star_this':
                    copied=('field',closure,field['id'],field.get('name',''))
                    typed_captures[ident]=Value(('capture-this-copy',closure),ObjectIdentity(copied),True)
            if self.capture_owner_hook:
                owner=self.capture_owner_hook(fact,capture,env,activation)
                if owner is not None:fact['verified_owner']=owner
            facts.append(fact)
        info={'function':target,'receiver':closure,'args':[],'captures':captures,'typed_captures':typed_captures,'capture_cells':capture_cells,'provenance':raw.get('key'),'kind':'lambda'}
        self.callables[closure]=info;self.capture_facts+=facts
        return closure

    def _parameter_written(self,source,env):
        identity=source.get('owner_function');index=source.get('index')
        function=self.p.functions.get(identity)
        if not function:return True
        def changed(raw):
            if isinstance(raw,dict):
                target=raw.get('target') if raw.get('kind')=='assign' else raw.get('resource') if raw.get('mode') in ('write','readwrite') else None
                if target and target.get('kind')=='param' and target.get('index')==index:return True
                if raw.get('kind')=='address' and raw.get('base',{}).get('kind')=='param' and raw['base'].get('index')==index:return True
                return any(changed(v) for v in raw.values())
            return isinstance(raw,list) and any(changed(v) for v in raw)
        return changed(function.get('blocks',[]))

    def callable(self,term):
        if term is None:return None
        if not self.p.analysis_options['callbacks']:
            return next((info for candidate,info in self.p.bound_callables.items() if self.p.binding.resolve(candidate)==term),None)
        original=term;seen=set();term=self.p.binding.resolve(term)
        while term in self.constructed_sources and term not in seen:
            seen.add(term);term=self.p.binding.resolve(self.constructed_sources[term])
        matches=[]
        for candidate,info in list(self.callables.items())+list(self.p.bound_callables.items()):
            if self.p.binding.resolve(candidate)==term:matches.append(info)
        unique={key(self.p._plain_data(info)):info for info in matches}
        if len(unique)==1:return next(iter(unique.values()))
        if term[0]=='function' and term[1] in self.p.functions:return {'function':term[1],'receiver':None,'args':[],'captures':{},'kind':'function'}
        # Keep every previously resolved path (and its ambiguity) unchanged.
        # A new reference-transport fact only fills a formerly unknown source;
        # it does not override a v27 target, union values, execute a callable,
        # or convert a borrowed reference_wrapper into an owned closure.
        if unique or self.p._primary_budget_probe:return None
        pending=[original,term];visited=set();extra=[]
        limit=self.budgets.get('callables',512)
        while pending:
            value=pending.pop()
            if value in visited:continue
            visited.add(value)
            if len(visited)>limit:
                self.gap('callable_transport_limit','Reference/constructed transport proof exceeded its local budget',str(original));return None
            source=self.constructed_sources.get(value)
            if source is not None:pending.append(source)
            # Stored constructed sources can predate std::forward/std::move
            # resolution. Follow the actual result key lazily rather than
            # replacing that saved expression with a timeless UF equality.
            if value[:1]==('result',) and len(value)==3:
                source=self.forwarded_references.get((value[1],value[2]))
                if source is not None:pending.append(source)
                transported=self.callable_transports.get((value[1],value[2]))
                if transported is not None:pending.append(transported)
            resolved=self.p.binding.resolve(value)
            if resolved!=value:pending.append(resolved)
            for candidate,info in list(self.callables.items())+list(self.p.bound_callables.items()):
                if self.p.binding.resolve(candidate)==resolved:extra.append(info)
            if resolved[:1]==('function',) and resolved[1] in self.p.functions:
                extra.append({'function':resolved[1],'receiver':None,'args':[],'captures':{},'kind':'function'})
        alternatives={key(self.p._plain_data(info)):info for info in extra}
        if len(alternatives)==1:return next(iter(alternatives.values()))
        if alternatives:self.gap('ambiguous_callable_transport','Multiple actual callable environments remain; no incremental environment selected',str(original))
        return None

    def observe_assignment(self,target,source,env,activation):
        if not self.p.analysis_options['callbacks']:return
        if not target or not source:return
        self.pending_assignments[(activation,key(target),key(source))]=(target,source,env,activation)
        info=self.callable(self.p.supplement_value(source,env,activation))
        if info:
            destination=self.p.supplement_value(target,env,activation)
            # A closure copy transports its environment, not object identity or
            # an invented strong-reference increment. Retention needs its own
            # actual construction fact supplied by the ownership component.
            self.callables[destination]=dict(info,receiver=destination)

    def call_env(self,info,args=None):
        if not self.p.analysis_options['callbacks']:
            return {'this':info.get('receiver'),'args':list(info.get('args',[]) if args is None else args)}
        return {'this':info.get('receiver'),'args':list(info.get('args',[]) if args is None else args),'_captures':dict(info.get('captures',{})),'_provenance_captures':dict(info.get('typed_captures',{})),'_provenance_capture_cells':dict(info.get('capture_cells',{}))}

    def on_call(self,node,env,activation,stack):
        node=self.p.supplement_node(node)
        name=node.data.get('callee_name','')
        if self.p.analysis_options['callbacks'] and name.startswith('std::_Bind') and '::operator()' in name:
            self.direct_bind_calls[node.id]=(node,dict(env),activation,stack)
        if not self.enabled:return False
        if self.ownership:
            if self.p.reachable(node.post,node.id,local=True):self.gap('repeated_owner_instance','Loop owner token generation is not proved',node.id)
            else:self.ownership.observe_call(node)
        matched=[m for m in self.models if fnmatch.fnmatchcase(node.data.get('callee_name',''),m['function'])]
        matches=[m for m in matched if 'arity' not in m or (len(node.args)==m['arity'] and node.data.get('callee_arity',m['arity'])==m['arity'])]
        if matched and not matches:self.gap('context_api_signature_mismatch','API overload is outside the declared argument recipe; original body retained',node.id)
        if len(matches)>1:
            self.gap('ambiguous_context_api','Multiple API effects apply; no effect chosen',node.id);return False
        if not matches:return False
        self.pending[node.id]=(node,dict(env),activation,stack,matches[0])
        # Queue an additive effect. Until it has actually resolved, replacing
        # the old body/opaque continuation would discard primary operations.
        # Even successful effects retain that baseline in this additive profile.
        return False

    def _argument(self,recipe,node):
        if recipe=='receiver':return node.receiver
        if recipe=='result':
            raw=node.data.get('result');return self.p.value(raw,node.data.get('value_environment',{}),node.activation) if raw else None
        if isinstance(recipe,int) and not isinstance(recipe,bool):
            raw=node.data.get('args',[])
            if 0<=recipe<len(raw):return self.p.supplement_value(raw[recipe],node.data.get('value_environment',{}),node.activation)
            return node.args[recipe] if 0<=recipe<len(node.args) else None
        if isinstance(recipe,dict) and set(recipe)=={'literal'}:return ('literal',json.dumps(recipe['literal']))
        return None

    def ownership_argument(self,recipe,node):
        if recipe=='result':
            raw=node.data.get('result')
            return ('owner_handle_result',node.activation,raw['key']) if raw and raw.get('key') else None
        return self._argument(recipe,node)

    def _invocation_args(self,model,node,info):
        recipe=model.get('invoke_args',[])
        if recipe=='rest':return list(node.args[model.get('callable_arg',0)+1:])
        if not isinstance(recipe,list):return None
        result=[]
        for r in recipe:
            value=self._argument(r,node)
            result.append(value if value is not None else ('unknown',node.id,'invocation-argument:'+str(r)))
        if info.get('argument_recipe') is not None:
            bound=[]
            for item in info['argument_recipe']:
                index=item.get('index')
                bound.append(item['value'] if item['kind']=='bound' else result[index] if isinstance(index,int) and 0<=index<len(result) else ('unknown',node.id,'unresolved-bind-runtime-argument'))
            return bound
        return list(info.get('args',[]))+result

    def _actual_inline_invocation(self,node,info,args):
        """Find one actual nested call, never equate alternatives by name."""
        def known(value):
            if isinstance(value,tuple):return not value or (value[0]!='unknown' and all(known(v) for v in value[1:]))
            if isinstance(value,list):return all(known(v) for v in value)
            return True
        exact=[];uncertain=False
        for activation,actual in self.p.activations.items():
            if not activation.startswith(node.id+'/callee') or actual['context']!=node.context or actual['function_id']!=info['function']:continue
            if not (self.p.reachable(node.id,actual['entry'],local=True) and self.p.reachable(actual['exit'],node.post,local=True)):continue
            actual_env=actual['env'];actual_receiver=actual_env.get('this');receiver=info.get('receiver');actual_args=actual_env.get('args',[])
            if not all(known(v) for v in (actual_receiver,receiver,actual_args,args)):
                uncertain=True;continue
            if actual_receiver!=receiver or actual_args!=args:
                # Different legacy spellings/UF representatives do not prove
                # distinct deliveries. Do not turn may-alias into either a
                # strong reuse proof or an extra potentially duplicate task.
                uncertain=True;continue
            if self.p.reachable(actual['exit'],actual['entry'],local=True):uncertain=True;continue
            exact.append(actual)
        return exact,uncertain

    def _delivery_choice(self,result,choice,mode):
        # The selected callback and its descendants belong to this delivery;
        # the outer submitting actor remains free to issue another submission.
        prefix=result['activation']
        for activation,actual in self.p.activations.items():
            if activation==prefix or activation.startswith(prefix+'/'):
                choices=dict(actual['env'].get('_activation_choices',{}));choices[choice]=mode
                actual['env']['_activation_choices']=choices;self.p.activation_choices[activation]=choices

    def resolve(self,final=False):
        changed=False
        for node in self.pending_binds.values():
            source=self._argument(0,node);info=self.callable(source)
            rawresult=node.data.get('result')
            if info is None or not rawresult:continue
            result=self.p.value(rawresult,node.data.get('value_environment',{}),node.activation)
            if result in self.callables or result in self.p.bound_callables:continue
            values=[self._argument(i,node) for i in range(1,len(node.args))];rawvalues=list(node.data.get('args',[])[1:])
            receiver=info.get('receiver');target=info.get('function');definition=self.p.functions.get(target,{})
            if info.get('kind')=='function' and definition.get('record') and not definition.get('static_method'):
                if not values:continue
                receiver=values.pop(0);rawvalues.pop(0)
            recipes=[self.p.bind_argument_recipe(raw,value,node.id) for raw,value in zip(rawvalues,values)]
            self.callables[result]=dict(info,receiver=receiver,kind='std_bind',argument_recipe=recipes,args=[r['value'] if r['kind']=='bound' else ('unknown',node.id,'bind-runtime-argument') for r in recipes])
            changed=True
        for target,source,env,activation in self.pending_assignments.values():
            info=self.callable(self.p.supplement_value(source,env,activation))
            if info:
                destination=self.p.supplement_value(target,env,activation)
                if destination not in self.callables:self.callables[destination]=dict(info,receiver=destination) if info.get('kind')=='lambda' else dict(info);changed=True
        for identity,(node,env,activation,stack) in self.direct_bind_calls.items():
            if identity not in self.pending and self.callable(node.receiver):
                self.pending[identity]=(node,env,activation,stack,{'effect':'sync_invoke','callable_arg':'receiver','invoke_args':list(range(len(node.args))),'source':'source std::bind result invocation, placeholder runtime argument recipe'})
        for identity,(node,env,activation,stack,model) in list(self.pending.items()):
            if identity in self.done:continue
            effect=model['effect']
            if effect=='thread_construct':
                constructor=node.data.get('construction_kind') or self.p.function_declarations.get(node.data.get('callee'),{}).get('construction_kind')
                if constructor=='move':
                    if self._handle_operation(node,dict(model,effect='task_move',source_arg=0)):
                        self.done.add(identity);changed=True
                    continue
                if not node.args:
                    handle=self._argument(model.get('handle','receiver'),node)
                    if handle is not None:self.handle_history[self.p.binding.resolve(handle)].append({'origin':node.post,'tasks':[],'operation':'default_construct'})
                    self.done.add(identity);changed=True;continue
                effect='thread_start'
            if effect=='borrow_callable':
                argument=self._argument(model.get('source_arg',0),node);info=self.callable(argument);raw=node.data.get('result')
                if info is None or not raw:continue
                result=('borrowed_callable',node.activation,raw['key'])
                self.callable_transports[(node.activation,raw['key'])]=result
                self.callables[result]=dict(info,transport='borrowed_reference',borrowed_from=argument)
                self.api_facts.append({'node':node.id,'effect':effect,'feature':'callbacks','source':model['source'],'retention_guarantee':False})
                self.done.add(identity);changed=True;continue
            if effect in ('resource_associate','group_release'):
                owner=self._argument(model.get('owner_arg',0),node)
                group=self._argument(model.get('group_arg'),node) if 'group_arg' in model else None
                if owner is None or owner[0]=='unknown':continue
                if effect=='resource_associate':
                    resource=self._argument(model.get('resource_arg','result'),node)
                    if resource is None or resource[0]=='unknown':continue
                    self.resource_facts.append({'resource':resource,'owner':owner,'group':group,'source':model['source'],'origin':node.id,'effect':'association_only_not_Pin_not_free_not_HB'})
                else:
                    compatible=[r['resource'] for r in self.resource_facts if group is not None and r['group'] is not None and self.p.binding.resolve(r['group'])==self.p.binding.resolve(group) and self.p.binding.resolve(r['owner'])==self.p.binding.resolve(owner)]
                    self.release_requests.append({'owner':owner,'group':group,'origin':node.id,'matching_associated_resources':compatible,'physical_retire_proven':False,'source':model['source'],'gap':'Implicit allocation group or release callback may remain unknown; association alone does not synthesize free'})
                self.done.add(identity);changed=True;continue
            if effect=='forward_reference':
                source=self._argument(model.get('source_arg',0),node);dest=self._argument('result',node)
                if source is None or dest is None:continue
                raw=node.data.get('args',[])
                source_index=model.get('source_arg',0);frame=node.data.get('value_environment',{}).get('_provenance_evaluator')
                if frame and isinstance(source_index,int) and source_index<len(raw):
                    from .provenance import Location,Reference,Unknown
                    actual=frame.evaluate(raw[source_index]).term
                    if isinstance(actual,Location):actual=Reference(actual)
                    if not isinstance(actual,Reference):actual=Unknown('forwarded_reference_location_missing',node.id)
                    node.data['value_environment'].setdefault('_provenance_returns',{})[node.data['result']['key']]=actual
                elif source[0]!='unknown':self.forwarded_references[(node.activation,node.data.get('result',{}).get('key'))]=source
                self.api_facts.append({'node':node.id,'effect':effect,'feature':'callbacks','source':model['source'],'retention_guarantee':False})
                self.done.add(identity);changed=True;continue
            if effect in ('thread_join','thread_detach','task_move'):
                if self._handle_operation(node,model):self.done.add(identity);changed=True
                continue
            argument=self._argument(model.get('callable_arg',0),node);info=self.callable(argument)
            if info is None or info.get('function') not in self.p.functions:continue
            args=self._invocation_args(model,node,info)
            definition=self.p.functions[info['function']]
            virtual_residual=False
            if info.get('kind')=='function' and definition.get('record') and not definition.get('static_method') and info.get('receiver') is None:
                # C++ INVOKE of a direct member pointer consumes the first
                # invocation value as this. Bound/lambda receivers are intact.
                if not args:
                    self.gap('unmatched_member_invocation','Direct member pointer has no actual receiver',node.id);self.done.add(identity);continue
                info=dict(info,receiver=args[0]);args=args[1:]
                nonvirtual_proved=definition.get('virtual') is False or definition.get('virtual_method') is False
                virtual_residual=not nonvirtual_proved or bool(definition.get('overrides') or self.p.overrides.get(info['function']))
                if virtual_residual:self.gap('member_virtual_dispatch_residual','Known declaration body retained as may-target; virtual target set/completion not proved',node.id)
            if args is None or len(args)!=len(definition.get('parameters',[])):
                self.gap('unmatched_callable_signature','Callable argument recipe differs from compiler formal signature',node.id);self.done.add(identity);continue
            actual_inline,uncertain_overlap=self._actual_inline_invocation(node,info,args)
            if uncertain_overlap or len(actual_inline)>1 or (actual_inline and effect not in ('sync_invoke','inline_or_async')):
                self.gap('unresolved_body_api_delivery_overlap','Actual nested callback and API effect cannot be matched to one delivery; primary body retained and incremental effect withheld',node.id)
                self.done.add(identity);continue
            modes=['sync'] if effect=='sync_invoke' else ['sync','async'] if effect=='inline_or_async' else ['async']
            for mode in modes:
                if mode=='async' and len(self.tasks)>=self.budgets['tasks']:
                    self.gap('task_expansion_limit','Task budget reached; omitted task is not a completion guarantee',node.id);continue
                taskid='task-'+digest([node.id,info['function'],mode])
                context=node.context if mode=='sync' else taskid
                child=node.id+'/invoke-'+mode
                callenv=self.call_env(info,args);callenv['_translation_unit']=env.get('_translation_unit')
                callenv['_activation_choices']=dict(env.get('_activation_choices',{}))
                repeated=self.p.reachable(node.post,node.id,local=True)
                if effect=='inline_or_async' and not repeated:callenv['_activation_choices']['delivery:'+node.id]=mode
                if repeated:self.gap('repeated_submission_instances','Static submit site is in a source loop; distinct dynamic instances/mode choices are not equated',node.id)
                callenv['_incremental']=True
                reused=mode=='sync' and bool(actual_inline)
                result=actual_inline[0] if reused else self.p.instantiate(info['function'],context,child,callenv,stack if mode=='sync' else ())
                if result is None:continue
                if reused and effect=='inline_or_async' and not repeated:self._delivery_choice(result,'delivery:'+node.id,mode)
                result['spawn_site']=node.id if mode=='async' else None
                if repeated or virtual_residual:result['completion_unknown']=True
                if mode=='sync':
                    if not reused:self.p.edge(node.id,result['entry'],'call');self.p.edge(result['exit'],node.post,'return')
                else:
                    handle=self._argument(model.get('handle','receiver'),node) if effect=='thread_start' else None
                    domain=self.p.binding.resolve(handle) if handle is not None else ('task',taskid)
                    self.p.contexts[context]=result;self.p.edge(node.id,result['entry'],'spawn',domain)
                    if node.context in self.p.context_choices:self.p.context_choices[context]=dict(self.p.context_choices[node.context])
                    self.registry[domain].append(result)
                    if handle is not None:self.handle_tasks[domain].add(taskid)
                    if handle is not None:self.handle_history[domain].append({'origin':node.post,'tasks':[taskid],'operation':'start'})
                    executor=self._argument(model.get('executor_arg'),node) if 'executor_arg' in model else None
                    if executor is not None and executor[0]!='unknown' and not virtual_residual:
                        executor=self.p.binding.resolve(executor);self.p.context_executors[context]=executor
                        if model.get('executor_serial'):self.p.serialized_executor_domains.add(executor)
                    self.tasks[taskid]={'id':taskid,'submit':node.id,'repeatable':repeated,'target_set_unknown':virtual_residual,'callable':argument,'callable_transport':info.get('transport','ownership_not_proven'),'cross_async_retention_guarantee':False,'function':info['function'],'context':context,'entry':result['entry'],'exit':result['exit'],'handle':handle,'domain':domain,'executor':executor,'completion':'not_joined','source':model['source']}
                self.api_facts.append({'node':node.id,'effect':effect,'mode':mode,'target':info['function'],'activation':result['activation'],'reused_actual_body':reused,'source':model['source']})
            self.done.add(identity);changed=True
        if self.ownership:
            if self.ownership.resolve():changed=True
            for fact in self.capture_facts:
                owner=self.ownership.capture_owner(fact,{}, {},'')
                if owner is not None:fact['verified_owner']=owner
        if final:
            for identity in self.pending.keys()-self.done:
                self.gap('unresolved_context_api','Callable/handle source remains unknown; no invented invocation or join',identity)
            for identity,node in self.direct_bind_calls.items():
                if identity not in self.done:self.gap('unresolved_bound_invocation','Bound functor target/environment remains locally unknown',identity)
        return changed

    def _handle_operation(self,node,model):
        handle=self._argument(model.get('handle','receiver'),node)
        if handle is None:return False
        handle=self.p.binding.resolve(handle);effect=model['effect']
        if effect=='task_move':
            source=self._argument(model.get('source_arg',0),node)
            if source is None or source[0]=='unknown':
                source=self._constructed_handle_argument(model.get('source_arg',0),node)
            if source is None:return False
            source=self.p.binding.resolve(source);tasks=self._handle_at(source,node.id)
            destination=self._handle_at(handle,node.id)
            if not tasks:return False
            if destination:
                self.gap('nonempty_thread_move_destination','Move assignment into known joinable worker cannot be treated as normal transfer',node.id);return True
            if destination is None and node.data.get('construction_kind')!='move' and not model.get('normal_return_requires_empty_destination'):
                self.gap('unknown_thread_move_destination','Move assignment destination joinability is not proved empty',node.id);return True
            if destination is None and model.get('normal_return_requires_empty_destination'):
                self.api_facts.append({'node':node.id,'effect':'normal_return_empty_destination_contract','successful_post':node.post,
                    'initial_destination_state_proven':False,'source':model['source']})
            self.handle_tasks[handle].update(tasks);self.handle_tasks[source].clear()
            self.registry[handle].extend(i for i in self.registry.get(source,[]) if i not in self.registry[handle])
            self.handle_history[handle].append({'origin':node.post,'tasks':sorted(tasks),'operation':'move_in'})
            self.handle_history[source].append({'origin':node.post,'tasks':[],'operation':'move_out'})
            for task in tasks:self.tasks[task]['handle']=handle
            return True
        tasks=self._handle_at(handle,node.id)
        if not tasks:return False
        if effect=='thread_detach':
            self.detached.update(tasks)
            for task in tasks:self.tasks[task]['completion']='detached_not_drained'
            self.handle_history[handle].append({'origin':node.post,'tasks':[],'operation':'detach'})
            return True
        if len(tasks)!=1:
            self.gap('ambiguous_task_join','Join requires one actual joinable worker, not a setup event or detached handle',node.id);return True
        task=next(iter(tasks));record=self.tasks[task]
        if record.get('ambiguous_model') or record.get('repeatable') or record.get('target_set_unknown'):return True
        if not self.p.reachable(self.p.nodes[record['submit']].post,node.id,local=True):
            self.gap('unproved_task_join_order','Actual worker construction does not reach this join in the same source actor',node.id);return True
        if self.p.reachable(node.post,record['submit'],local=True):
            self.gap('repeated_task_handle','Loop may overwrite worker handle; universal completion not inferred',node.id);return True
        self.p.edge(record['exit'],node.post,'join',handle);record['completion']='joined';record['join']=node.id
        self.handle_history[handle].append({'origin':node.post,'tasks':[],'operation':'join'})
        return True

    def _constructed_handle_argument(self,index,node):
        """Connect one actual temporary construction to its move operand.

        The old primary constructed expression has no handle identity. Its
        matched compiler sidecar supplies constructor and expression source
        identity. This is a storage reference for a task model, never a UF
        alias, proof of empty destination, or generic runtime pointee fact.
        """
        args=node.data.get('args',[])
        if not isinstance(index,int) or isinstance(index,bool) or not 0<=index<len(args):return None
        raw=args[index]
        while isinstance(raw,dict) and raw.get('kind')=='cast' and raw.get('cast_kind') in ('NoOp','ConstructorConversion'):
            raw=raw.get('operand')
        if not isinstance(raw,dict) or raw.get('kind')!='constructed' or not raw.get('constructor') or not raw.get('expr_id'):return None
        matches=[]
        for candidate,_,activation,_,model in self.pending.values():
            if activation!=node.activation or model.get('effect') not in ('thread_construct','thread_start'):continue
            data=candidate.data
            if data.get('callee')!=raw['constructor'] or not (data.get('callee_is_constructor') or data.get('implicit')=='constructor'):continue
            if not isinstance(data.get('offset'),int) or not data.get('file'):continue
            # Compiler expression IDs include the exact source file+offset;
            # no line/name/nearest-call inference or expression-counter order.
            if not raw['expr_id'].endswith(':'+data['file']+':'+str(data['offset'])):continue
            if not candidate.post or not self._must_before(candidate.post,node.id):continue
            if self.p.reachable(node.post,candidate.id,local=True):continue
            handle=self._argument(model.get('handle','receiver'),candidate)
            if handle is not None and handle[0]!='unknown':matches.append((candidate,handle))
        if len(matches)!=1:return None
        candidate,handle=matches[0]
        evidence={'node':node.id,'effect':'constructed_handle_argument','source_construct':candidate.id,
                  'source_expression':raw['expr_id'],'handle':handle,
                  'source':'Unique actual constructor/source-coordinate correspondence and normal-return-before-move; storage only, no UF'}
        if evidence not in self.api_facts:self.api_facts.append(evidence)
        return handle

    def _must_before(self,origin,target):
        if self.p.nodes[origin].context!=self.p.nodes[target].context:return False
        if not self.p.reachable(origin,target,local=True):return False
        context=self.p.nodes[target].context;root=self.p.contexts.get(context,{}).get('entry')
        if root is None:return False
        todo=[root];seen=set();limit=self.budgets.get('proof_nodes',5000)
        while todo:
            current=todo.pop()
            if current==origin or current in seen:continue
            if current==target:return False
            seen.add(current)
            if len(seen)>limit:
                self.gap('context_order_proof_budget','Local source-order proof exceeded budget; no completion inferred',target);return False
            todo.extend(b for _,b,edge,_ in self.p.successors[current] if edge in ('cfg','call','return','declared_sequence') and self.p.nodes[b].context==context)
        return True

    def _handle_at(self,handle,target):
        candidates=[e for e in self.handle_history.get(handle,[]) if self._must_before(e['origin'],target)]
        latest=[e for e in candidates if not any(e is not other and self._must_before(e['origin'],other['origin']) and self._must_before(other['origin'],target) for other in candidates)]
        if len(latest)!=1:return None
        return set(latest[0]['tasks'])

    def reconcile_task_model(self,trigger,target,domain):
        """Avoid duplicate source API and DSL spawn interpretations.

        Agreement reuses one source task. Disagreement retains operation facts
        but drops its join/executor guarantees instead of guessing a winner.
        """
        existing=[t for t in self.tasks.values() if t['submit']==trigger]
        if not existing:return False
        compatible=[t for t in existing if t['function']==target and self.p.binding.resolve(t['domain'])==self.p.binding.resolve(domain)]
        if len(compatible)==1:return True
        self.gap('conflicting_task_models','API and DSL task identities disagree; no duplicate task or completion guarantee inferred',trigger)
        self.conflicting_submissions.add(trigger)
        for task in existing:
            task['ambiguous_model']=True;task['completion']='unknown_model_overlap'
            self.p.context_executors.pop(task['context'],None)
            for edge in list(self.p.edges):
                if edge[0]==task['exit'] and edge[2]=='join':
                    self.p.edges.remove(edge);self.p.successors[edge[0]].remove(edge);self.p.predecessors[edge[1]].remove(edge)
        self.p.reach_cache.clear();self.p.reach_sets.clear()
        # A distinct known DSL target still has actual may-effects. Do not
        # silently choose the API target and erase the other body.
        return target in {task['function'] for task in existing}

    def recover_entries(self,model):
        if not self.p.analysis_options['entry_recovery']:return model
        """Bounded caller roots from actual direct call sites and API allowlist.

        Recovered public parameters are independent external inputs; an internal
        getter result is never equated to an old chosen receiver. New scenario
        coverage is explicit and is not claimed a superset of the legacy roots.
        """
        settings=self.profile.get('entry_recovery')
        if not settings:return model
        if set(settings)-{'boundary_functions','mode','source'} or not settings.get('source'):raise ValueError('Entry recovery requires boundary allowlist and source contract')
        boundaries=settings.get('boundary_functions',[]);mode=settings.get('mode','report_only')
        if mode not in ('report_only','add_boundaries','replace_recovered'):raise ValueError('Unknown entry recovery mode')
        result=deepcopy(model);new=[];seen=set()
        callers=defaultdict(list)
        for fid,f in self.p.functions.items():
            for block in f['blocks']:
                for event in block['events']:
                    if event.get('kind')=='call' and event.get('callee') in self.p.functions and not event.get('virtual_call'):
                        callers[event['callee']].append((fid,event))
        for root in model.get('entries',[]):
            if root.get('sequence'):
                new.append(deepcopy(root));continue
            targets=self.p.function_names.get(root.get('function'),[]);found=[];unresolved=False
            if mode=='replace_recovered' and targets and all(
                    any(fnmatch.fnmatchcase(self.p.functions[fid]['name'],b) for b in boundaries) for fid in targets):
                # An empty caller path is the very same declared invocation,
                # not a new execution scenario. Keep every input contract and
                # its original actor/budget, including caller-held locks.
                new.append(deepcopy(root))
                self.entry_facts.append({'seed':root['function'],'boundary':root['function'],'call_chain':[],
                    'mode':mode,'effect':'already_declared_boundary_noop','original_context':root['context'],
                    'new_execution_context':False,'input_correspondence':'original entry dictionary unchanged',
                    'caller_locks':'original caller contract unchanged, no inferred capability','source':settings['source']})
                continue
            todo=deque((fid,[]) for fid in targets);visited=set()
            while todo:
                fid,path=todo.popleft()
                if fid in visited:
                    unresolved=True;self.gap('caller_recovery_merged_path','Repeated caller/recursive reverse path not enumerated; original seed retained',self.p.functions[fid]['name']);continue
                visited.add(fid);f=self.p.functions[fid]
                if any(fnmatch.fnmatchcase(f['name'],b) for b in boundaries):found.append((fid,path));continue
                if len(path)>=self.budgets['caller_depth']:
                    unresolved=True;self.gap('caller_recovery_depth','Caller boundary depth exhausted locally',f['name']);continue
                parents=callers.get(fid,[])
                if not parents:
                    unresolved=True;self.gap('caller_recovery_boundary_unknown','No source-backed public boundary for one caller alternative; original seed retained',f['name'])
                for parent,site in parents:todo.append((parent,path+[{'caller':parent,'callee':fid,'callsite':site['id']}]))
            proven=[]
            for fid,path in found:
                transfer=self._forwarded_inputs(root,path)
                if mode=='replace_recovered' and transfer is None:
                    self.gap('unrecoverable_caller_inputs','Caller uses internal field/getter or non-forwarded argument; original independent entry retained',root['function'])
                else:proven.append((fid,path,transfer))
            original_needed=unresolved or not proven or len(proven)!=len(found) or mode!='replace_recovered'
            if original_needed:new.append(deepcopy(root))
            added=0
            for fid,path,transfer in proven:
                self.entry_facts.append({'seed':root['function'],'boundary':self.p.functions[fid]['name'],'call_chain':list(reversed(path)),'mode':mode,'source':settings['source'],'input_correspondence':'actual this/formal forwarding' if transfer is not None else 'independent external public-input scenario, not reverse alias','caller_locks':'only real instantiated CFG effects; no imported held_locks'})
                scenario=(fid,key(transfer),root['context'] if mode=='replace_recovered' else None)
                if mode=='report_only' or (scenario in seen):continue
                if len(seen)>=self.budgets['entry_candidates']:
                    self.gap('entry_recovery_limit','Source boundary root budget reached; omitted roots remain unknown',fid);continue
                seen.add(scenario);f=self.p.functions[fid];identifier='recovered-'+digest(scenario);entry={'context':identifier,'function':f['name'],'parameter_types':[p['type'] for p in f.get('parameters',[])],'arguments':[]}
                for index,p in enumerate(f.get('parameters',[])):
                    if transfer is not None and index in transfer['args']:entry['arguments'].append(transfer['args'][index]);continue
                    obj=identifier+'-arg'+str(index);result.setdefault('objects',{})[obj]={'type':p['type'],'provenance':'symbolic public input at actual recovered compiler boundary; no internal lookup alias'};entry['arguments'].append({'object':obj})
                if f.get('record') and not f.get('static_method'):
                    if transfer is not None and transfer.get('receiver') is not None:entry['receiver']=transfer['receiver']
                    else:
                        receiver=identifier+'-receiver';result['objects'][receiver]={'type':f.get('record'),'provenance':'external receiver of recovered public boundary; no chosen child/getter result'};entry['receiver']=receiver
                new.append(entry)
                self.recovered_contexts.add(identifier)
                added+=1
                if mode=='replace_recovered':self.entry_choices[identifier]={root['context']:identifier}
            if mode=='replace_recovered':
                if added<len(proven) and not original_needed:
                    new.append(deepcopy(root));original_needed=True
                if original_needed:self.entry_choices[root['context']]={root['context']:'unresolved-original'}
        result['entries']=new;return result

    def _forwarded_inputs(self,root,path):
        """Invert only literal-preserving direct this/formal forwarding.

        No field, lookup result, cast, pointer arithmetic or arbitrary caller
        receiver is chosen to satisfy the old seed. Competing callers remain
        separate roots and retain their own synchronization.
        """
        required={'receiver':root.get('receiver'),'args':dict(enumerate(root.get('arguments',[])))}
        for step in path:
            function=self.p.functions[step['caller']]
            raw=next(e for block in function['blocks'] for e in block['events'] if e['id']==step['callsite'])
            outer={'receiver':None,'args':{}}
            def transfer(expression,wanted,is_receiver=False):
                if wanted is None:return True
                if expression.get('kind')=='this':
                    if not is_receiver or not isinstance(wanted,str):return False
                    if outer['receiver'] not in (None,wanted):return False
                    outer['receiver']=wanted;return True
                if expression.get('kind')=='param':
                    index=expression['index'];value={'object':wanted} if is_receiver else wanted
                    if index in outer['args'] and outer['args'][index]!=value:return False
                    outer['args'][index]=value;return True
                if expression.get('kind')=='literal' and isinstance(wanted,dict) and 'literal' in wanted:
                    literal=expression.get('constant_integer',expression.get('text'));return str(wanted['literal'])==str(literal)
                return False
            if required['receiver'] is not None and not transfer(raw.get('receiver',{}),required['receiver'],True):return None
            for index,wanted in required['args'].items():
                if index>=len(raw.get('args',[])) or not transfer(raw['args'][index],wanted):return None
            required=outer
        return required

    def attach_lifecycle(self):
        if not self.p.analysis_options['lifecycle']:return
        settings=self.profile.get('lifecycle')
        if not settings:return
        if set(settings)-{'kind','normal_exit_after_entries','source','units','host_functions'} or settings.get('kind') not in ('process','library') or settings.get('normal_exit_after_entries') is not True or not settings.get('source'):raise ValueError('Lifecycle host requires explicit normal-exit-after-entries contract')
        from .graph import Node
        host='lifecycle-host';start=host+'/startup';finish=host+'/exit'
        self.p.add_node(Node(start,'startup',host,host,'<lifecycle-host>',{'kind':settings['kind'],'source':settings['source']}))
        self.p.add_node(Node(finish,'process_exit' if settings['kind']=='process' else 'library_exit',host,host,'<lifecycle-host>',{'source':settings['source']}))
        self.p.incremental_nodes.update((start,finish))
        declared_roots=list(self.p.contexts.values())
        host_functions=settings.get('host_functions',[])
        roots=[r for r in declared_roots if any(fnmatch.fnmatchcase(self.p.functions.get(step.get('function_id'),{}).get('name',''),pattern) for step in r.get('declared_steps',[r]) for pattern in host_functions)]
        normal_return=bool(roots) and all(self.p.reachable(r['entry'],r['exit'],local=True) for r in roots)
        if roots and not normal_return:self.gap('normal_exit_unreachable','A declared host/public invocation has no reachable normal return; no teardown scenario generated',host)
        if not roots:self.gap('no_host_exit_boundary','Explicit external host scenario has no matched host/public call; worker seeds are not implicitly awaited',host)
        byunit=defaultdict(list)
        for ident,raw in self.p.initializers.items():
            if settings['kind']=='library' and not settings.get('units'):continue
            if ident in self.p.deferred_initializer_conflicts:continue
            if settings.get('units') and raw.get('file') not in settings['units']:continue
            if not all(k in raw for k in ('file','offset','callee','receiver')):
                self.gap('unsupported_lifecycle_metadata','Initializer lacks canonical compiler metadata',ident);continue
            byunit[raw['file']].append(raw)
        for unit,items in sorted(byunit.items()):
            last=start;constructed=[]
            for raw in sorted(items,key=lambda x:x['offset']):
                last,receiver=self._lifetime_call(raw,host,last,'construct',raw)
                constructed.append((raw,receiver))
            for root in declared_roots:self.p.edge(last,root['entry'],'ordering')
            # Each TU contributes a chain; cross-TU destruction order is left
            # partial, never an arbitrary filename order.
            predecessors=[r['exit'] for r in roots] or [last]
            for raw,receiver in reversed(constructed):
                if not raw.get('destructor') or not normal_return:continue
                data=dict(raw);data.update(raw['destructor']);data['implicit']='global_destructor'
                post,_=self._lifetime_call(data,host,predecessors,'destroy',raw)
                end=post+'/lifetime-end';self.p.add_node(Node(end,'lifetime_end',host,host,'<global-destruction>',{'file':raw['file'],'line':raw.get('line'),'effect':'object_lifetime_end_after_destructor_return','not_physical_free':True},resource=receiver))
                self.p.incremental_nodes.add(end)
                self.p.edge(post,end);predecessors=[end]
            if normal_return:
                for pred in predecessors:self.p.edge(pred,finish,'ordering')
        if not byunit:
            for root in declared_roots:self.p.edge(start,root['entry'],'ordering')
            if normal_return:
                for root in roots:self.p.edge(root['exit'],finish,'ordering')
        if len(byunit)>1:self.gap('unknown_cross_unit_lifetime_order','Known per-unit order retained; cross-unit order remains unspecified',host)
        self.p.contexts[host]={'entry':start,'exit':finish,'context':host,'activation':host,'function_id':'<lifecycle-host>','env':{'args':[]}}
        self.lifecycle_facts.append({'kind':settings['kind'],'mode':'explicit_external_host_scenario_not_automatically_recovered_main','canonical_global_instances':len([r for values in byunit.values() for r in values]),'declared_host_functions':host_functions,'awaited_host_entries':[r['entry'] for r in roots],'normal_return_reachable':normal_return,'worker_seeds_and_spawned_tasks_not_implicitly_waited':True,'workers_drained':False,'library_globals_require_explicit_units':True,'source':settings['source']})

    def _lifetime_call(self,data,context,previous,phase,raw):
        from .graph import Node
        identity=context+'/'+phase+'-'+digest([raw['file'],raw['offset'],raw['id']]);post=identity+'/post'
        receiver=self.p.value(raw['receiver'],{},identity);args=[self.p.value(v,{},identity) for v in data.get('args',[])]
        self.p.add_node(Node(identity,'call',context,identity,'<global-'+phase+'>',dict(data),args,receiver,post=post))
        self.p.add_node(Node(post,'post',context,identity,'<global-'+phase+'>',dict(data),args,receiver))
        self.p.incremental_nodes.update((identity,post))
        for pred in previous if isinstance(previous,list) else [previous]:self.p.edge(pred,identity,'ordering' if isinstance(previous,list) else 'cfg')
        target=data.get('callee');info=self.p.instantiate(target,context,identity+'/callee',{'this':receiver,'args':args,'_incremental':True}) if target in self.p.functions else None
        if info:self.p.edge(identity,info['entry'],'call');self.p.edge(info['exit'],post,'return')
        else:self.p.edge(identity,post);self.gap('lifecycle_body_unavailable','Real compiler lifecycle call retained; no physical free inferred',identity)
        self.lifecycle_facts.append({'phase':phase,'call':identity,'receiver':receiver,'callee':data.get('callee_name',target),'source_global':raw['id']})
        return post,receiver

    def serialize(self):
        def safe(value):return json.loads(json.dumps(self.p._plain_data(value)))
        result=safe({'profile_source':self.profile.get('source'),'captures':self.capture_facts,'api_effects':self.api_facts,'tasks':list(self.tasks.values()),'thread_handle_events':[{'handle':h,**e} for h,events in self.handle_history.items() for e in events],'entry_recovery':self.entry_facts,'lifecycle':self.lifecycle_facts,'resources':self.resource_facts,'release_requests':self.release_requests,'ownership':self.ownership.serialize() if self.ownership else None,'budgets':self.budgets})
        basis={'api_contract_verified':True,'resource_identity_basis':'legacy_candidate','runtime_resource_identity_proven':False,
               'retention_guarantee':'unknown','safety_exclusion':False,
               'source_verified_scope':'Owner API contract/handle construction only, not current pointee/generation or complete lifetime.'}
        if result['ownership'] is not None:
            result['ownership']['identity_contract']=dict(basis)
            for record in result['ownership'].get('facts',[])+result['ownership'].get('retentions',[]):
                record['candidate_resource']=record.get('resource');record.update(basis)
        for capture in result['captures']:
            if capture.get('verified_owner'):
                capture['verified_owner'].update(basis)
                capture['verified_owner']['candidate_resource']=capture['verified_owner'].get('resource')
        return result
