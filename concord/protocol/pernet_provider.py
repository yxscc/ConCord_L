from pathlib import Path
from copy import deepcopy
try:
 from .graph import Program,IncompleteModel
 from .engine import Engine
 from .native_layers import legacy_value
 from .pernet_scenes import *
 from .source_forward import SourceFrame
except ImportError:
 from concord.protocol.graph import Program,IncompleteModel
 from concord.protocol.engine import Engine
 from concord.protocol.native_layers import legacy_value
 from pernet_scenes import *
 from source_forward import SourceFrame

class PerNetProgram(Program):
    """Explicit pernet API model in a new world, leaving old Program untouched.

    Only this framework's real net_generic declaration is summarized. No
    nametbl/TIPC field or caller getter return appears in this model.
    """
    def __init__(self,reports,recipe,options,world):
        self.scene_recipe=recipe;self.scene_world=world;self.scene_facts=[]
        self.source_frames={};self.payload_snapshots={};self.work_sources={};self.work_source_sites={};self.pending_sources=None;self.worker_recipe=None
        self.pending_success=None;self.source_success_slices=[];self.scene_id_invalidations=[]
        self.scene_namespace=('external_object','scene-namespace')
        # Exactly one source framework allocation in this bounded scenario.
        # This is not inferred uniqueness of all executions of ops_init.
        self.scene_private=('allocation','source-scene:'+world,'ops_init:kzalloc(size)')
        super().__init__(reports,analysis_options=options)

    def actual_function(self,fid,unit=None):
        variants=self.function_variants.get(fid,{})
        if len(variants)==1:unit=next(iter(variants))
        elif unit not in variants:
            units=[u for u,f in variants.items()if f is self.functions.get(fid)]
            if len(units)==1:unit=units[0]
        d=self.native_layers.proof_function_for(fid,unit)
        if d and d.get('event_coverage_complete')is True:return d['raw_function']
        if fid not in self.primary_function_ids:
            fs=[f for r in self.native_layers.supplementary_reports for f in r.get('functions',[])if f['id']==fid]
            if len(fs)==1:return fs[0]
        return None

    def actual_event(self,activation,raw):
        frame=self.source_frames.get(activation)
        if not frame:return None
        xs=[e for _,e in events(frame.f)if e.get('kind')==raw.get('kind')and e.get('file')==raw.get('file')and e.get('offset')==raw.get('offset')]
        return xs[0]if len(xs)==1 else None

    def instantiate(self,fid,context,activation,env=None,stack=()):
        env=env or{};formals={}
        if self.pending_sources and fid in self.pending_sources[0]:formals=dict(self.pending_sources[1])
        elif context=='framework-host'and'/sequence-'in activation:
            formals={i:v for i,v in enumerate(env.get('args',[]))if v==self.scene_namespace}
        elif env.get('_source_scene_task_target')==fid:
            # Only the actual pre-instantiation spawn-site proof may supply
            # capture sources. Legacy/normalized callback arguments never do.
            formals=dict(env.get('_source_scene_task_args',{}))
        actual=self.actual_function(fid,env.get('_translation_unit'))
        if actual:
            # The registered id storage is a framework lifetime token only
            # while actual activated source has not rewritten/exposed it.
            # Unknown callees without that address are not a global gate.
            try:from .source_forward import known_storage_invalidation
            except ImportError:from source_forward import known_storage_invalidation
            if known_storage_invalidation(actual,self.scene_recipe.id_storage):
                self.scene_id_invalidations.append({'function':fid,'activation':activation,'id_storage':self.scene_recipe.id_storage,
                    'reason':'actual registered-id write/readwrite/ASM output or address escape invalidates extra scene token'})
        if actual:self.source_frames[activation]=SourceFrame(actual,activation,formals,self.payload_snapshots)
        require_success=(activation=='framework-host/sequence-0'and fid==self.scene_recipe.init)or(
            activation.startswith('framework-host/sequence-0/')and self.pending_success==fid)
        saved=None
        if require_success:
            body=success_slice(self.functions[fid])
            if body is not None:
                saved=(self.functions[fid],dict(self.function_variants.get(fid,{})))
                self.functions[fid]=body
                for unit,v in saved[1].items():
                    sliced=success_slice(v)
                    if sliced is not None:self.function_variants[fid][unit]=sliced
                self.source_success_slices.append({'activation':activation,'function':fid,'required_zero_function':self.pending_success,
                    'basis':'activation-local whole-setup success; original function/variants restored after instantiation'})
        try:info=super().instantiate(fid,context,activation,env,stack)
        finally:
            if saved:
                self.functions[fid]=saved[0];self.function_variants[fid]=saved[1]
        if info and self.worker_recipe and fid==self.worker_recipe['producer']and actual:
            frame=self.source_frames[activation];snap=frame.snapshot(self.worker_recipe)
            if snap:
                legacy=self.value(legacy_value(self.worker_recipe['work_expression']),env,activation)
                self.work_sources[legacy]=snap['work'];self.scene_facts.append({'kind':'source_work_capture_snapshot',**snap})
                raw=next(e for _,e in events(actual)if e['id']==self.worker_recipe['enqueue'])
                enqueue=source_node(self,activation,raw)
                if enqueue:self.work_source_sites[snap['work']]={'enqueue':enqueue.id,'producer_activation':activation,
                    'target':self.supplementary_function_id(self.worker_recipe['target'],info['env'].get('_translation_unit'))}
        return info

    def source_task_environment(self,call_env,trigger):
        node=self.nodes.get(trigger)
        if node is None or node.kind!='call'or node.data.get('callee_name')!='queue_work':return call_env
        frame=self.source_frames.get(node.activation);raw=self.actual_event(node.activation,self.node_supplement.get(node.id,{}).get('raw_event',node.data))
        if frame is None or raw is None or not raw.get('args'):return call_env
        work=frame.evaluate(raw['args'][-1],raw);site=self.work_source_sites.get(work)
        if site is None or node.context!='framework-host':return call_env
        if node.id!=site['enqueue']and not node.activation.startswith(site['enqueue']+'/callee'):return call_env
        result=dict(call_env);result['_source_scene_task_args']={0:work};result['_source_scene_task_target']=site['target']
        result['_source_scene_task_trigger']=trigger
        self.scene_facts.append({'kind':'actual_source_task_argument','trigger':trigger,'actual_source_event':raw['id'],
            'source_work':work,'enqueue':site['enqueue'],'target':site['target'],'legacy_UF_not_used':True})
        return result

    def link_call(self,node,targets,env,activation,stack):
        if node.data.get('callee_name')=='net_generic' and len(node.args)==2:
            target=node.data.get('callee');f=self.functions.get(target,{})
            actual=f.get('file','').replace('\\','/')
            if actual.endswith('include/net/netns/generic.h') or actual.endswith('net/netns/generic.h'):
                frame=self.source_frames.get(activation)
                raw=self.node_supplement.get(node.id,{}).get('raw_event',node.data)
                actual=self.actual_event(activation,raw)
                values=[frame.evaluate(a,actual)for a in actual.get('args',[])]if frame and actual else[]
                net=values[0]if values else None
                idraw=strip(actual.get('args',[{},{}])[1])if actual and len(actual.get('args',[]))==2 else{}
                ident=('global',idraw.get('id'))if idraw.get('kind')=='decl'else None
                if not self.scene_id_invalidations and net==self.scene_namespace and ident==('global',self.scene_recipe.id_storage) and node.data.get('result'):
                    result=self.value(node.data['result'],env,activation)
                    self.binding.union(result,self.scene_private,{'source_framework_lookup':self.scene_world,
                        'descriptor':self.scene_recipe.descriptor,'id_storage':self.scene_recipe.id_storage,
                        'actual_call':node.id,'source':'ops_init/net_assign_generic + net_generic private storage lifetime contract'})
                    self.edge(node.id,node.post)
                    self.scene_facts.append({'kind':'registered_private_lookup','call':node.id,'net':net,'id':ident,'private':self.scene_private})
                    return
        frame=self.source_frames.get(activation);raw=self.actual_event(activation,self.node_supplement.get(node.id,{}).get('raw_event',node.data))
        values={i:frame.evaluate(a,raw)for i,a in enumerate(raw.get('args',[]))}if frame and raw else{}
        previous=self.pending_sources;previous_success=self.pending_success;self.pending_sources=(set(targets),values);self.pending_success=None
        if activation.startswith('framework-host/sequence-0')and frame and raw:
            checked=[x for x in checked_success_calls(frame.f)if x['call']==raw['id']]
            if len(checked)==1:self.pending_success=checked[0]['callee']
        try:return super().link_call(node,targets,env,activation,stack)
        finally:self.pending_sources=previous;self.pending_success=previous_success


def source_node(p,activation,raw):
    matches=[n for n in p.nodes.values()if n.activation==activation and n.kind==raw['kind']
        and n.data.get('file')==raw.get('file')and n.data.get('offset')==raw.get('offset')]
    if len(matches)!=1:raise IncompleteModel('No unique source-aligned operation: '+raw['id'])
    return matches[0]


def build_scene(native_reports,options,original_model,scene_recipe):
    reports=native_reports;original=original_model;recipe=PerNetRecipe(**scene_recipe['pernet']);worker=scene_recipe['worker']
    world=scene_key(recipe,worker);p=PerNetProgram(reports,recipe,options,world);p.worker_recipe=worker
    if recipe.init not in p.functions or recipe.exit not in p.functions or worker['producer']not in p.functions:
        return {'status':'blocked','reason':'actual_source_function_not_imported_by_current_definition_policy','world':world}
    initial_slice=success_slice(p.functions[recipe.init])
    if initial_slice is None:return {'status':'blocked','reason':'no_visible_literal_whole_init_success','world':world}
    success={'function':recipe.init,'basis':'activation-local success slice installed only while actual setup invocation is instantiated'}
    # In this explicit whole-init-success world, propagate only actual checked
    # zero-success obligations into visible helpers. Missing bodies retain
    # their original opaque effects; no synthetic successful body is supplied.
    helper_slices=[];success_gaps=[];todo=[recipe.init];seen=set()
    while todo and len(seen)<32:
        fid=todo.pop()
        if fid in seen:continue
        seen.add(fid);actual=p.actual_function(fid,recipe.unit if fid==recipe.init else None)
        if actual is None:continue
        hazards=initializer_child_hazards(actual)
        if hazards:return {'status':'blocked','reason':'known_post_store_initializer_child_invalidation','world':world,'hazards':hazards}
        for obligation in checked_success_calls(actual):
            child=obligation['callee']
            if child not in p.functions:
                success_gaps.append({**obligation,'reason':'checked_success_helper_body_missing'});continue
            if success_slice(p.functions[child])is None:
                success_gaps.append({**obligation,'reason':'literal_success_slice_unavailable_no_body_invented'});continue
            helper_slices.append({'function':child,'source_obligation':obligation,'scope':'only that checked setup call activation, never all calls of this function'})
            todo.append(child)
    producer=p.functions[worker['producer']];init=p.functions[recipe.init];end=p.functions[recipe.exit]
    if len(init.get('parameters',[]))!=1 or len(end.get('parameters',[]))!=1 or not(0<=worker['namespace_parameter']<len(producer.get('parameters',[]))):
        return {'status':'blocked','reason':'actual_registered_callback_or_producer_signature_not_supported','world':world}
    arguments=[];objects={'scene-namespace':{'type':init['parameters'][0]['type'],'provenance':'explicit framework initialized namespace instance, distinct scene'}}
    for i,param in enumerate(producer['parameters']):
        if i==worker['namespace_parameter']:arguments.append({'object':'scene-namespace'})
        else:
            name='producer-input-'+str(i);objects[name]={'type':param['type'],'provenance':'unconstrained ordinary producer input; no favorable value chosen'};arguments.append({'object':name})
    # Uses real callbacks and real producer. Does not start an internal worker
    # with a hand-selected receiver or replace the original entry model.
    model=deepcopy(original);model['objects']=objects
    model['entries']=[{'context':'framework-host','sequence_reason':'explicit legal successful setup then source producer then pernet exit callback',
        'sequence':[{'function':init['name'],'arguments':[{'object':'scene-namespace'}],'translation_unit':recipe.unit,'parameter_types':[v['type']for v in init['parameters']]},
                    {'function':producer['name'],'arguments':arguments,'translation_unit':worker['unit'],'parameter_types':[v['type']for v in producer['parameters']]},
                    {'function':end['name'],'arguments':[{'object':'scene-namespace'}],'translation_unit':recipe.unit,'parameter_types':[v['type']for v in end['parameters']]}]}]
    model.pop('object_aliases',None);model['basis']='Additional independent successful pernet setup/producer/exit scene; original model is executed separately.'
    p.start_entries(model)
    if p.scene_id_invalidations:return {'status':'blocked','reason':'registered_id_token_invalidated_by_actual_source','invalidations':p.scene_id_invalidations,'world':world}
    host=p.contexts.get('framework-host')
    if not host or len(host.get('declared_steps',[]))!=3 or[step['function_id']for step in host['declared_steps']]!=[recipe.init,worker['producer'],recipe.exit]:
        return {'status':'blocked','reason':'actual_setup_producer_exit_entry_identity_incomplete','world':world}
    setup,produce,exitstep=host['declared_steps']
    # Set-up completion precedes producer/teardown in the explicit source API
    # scenario. Same-thread sequence is not an atomicity claim.
    producer_info=next(a for a in p.activations.values()if a['entry']==produce['entry'])
    producer_raw=p.actual_function(worker['producer'],producer_info['env'].get('_translation_unit'))
    if producer_raw is None:raise IncompleteModel('Actual producer source CFG unavailable')
    enqueue_raw=next((e for _,e in events(producer_raw)if e['id']==worker['enqueue']),None)
    if enqueue_raw is None:raise IncompleteModel('Actual producer enqueue source operation unavailable')
    enqueue=source_node(p,producer_info['activation'],enqueue_raw)
    work=p.value(legacy_value(worker['work_expression']),producer_info['env'],producer_info['activation'])
    target=p.supplementary_function_id(worker['target'],producer_info['env'].get('_translation_unit'))
    # This is the kernel workqueue API summary: target must come from the
    # actual func store of this exact work object. It is not a profile target.
    field=p.value(legacy_value(worker['target_field']),producer_info['env'],producer_info['activation'])
    target_value=p.binding.resolve(field)
    if target_value!=p.binding.resolve(('function',target)):
        return {'status':'blocked','reason':'actual_callback_store_not_preserved_in_producer_activation','world':world,
            'work':work,'target_field':field,'actual_value':target_value,'expected_target':target,'source_recipe':worker,'private_facts':p.scene_facts}
    receipt={'scene_id':scene_recipe['scene_id'],'recipe':scene_recipe,'scene_entries':model['entries'],'success_slice':success,
        'checked_success_helper_slices':helper_slices,'checked_success_gaps':success_gaps,'old_model_unchanged':True,
        'child_dataflow_strength':'legacy may only; no new must/current-child/Pin claim'}
    def after_augment(engine):
        if p.scene_id_invalidations:return {'status':'blocked','reason':'registered_id_token_invalidated_by_actual_source','invalidations':p.scene_id_invalidations,'world':world}
        proved_work=p.source_frames[producer_info['activation']].evaluate(worker['work_expression'],enqueue_raw)
        tasks=[t for t in p.contexts.values()if t.get('function_id')==target and t.get('spawn_site')
            and p.reachable(enqueue.id,t['spawn_site'])
            and p.nodes[t['spawn_site']].context=='framework-host'
            and p.nodes[t['spawn_site']].activation.startswith(producer_info['activation']+'/')
            and t.get('env',{}).get('_source_scene_task_trigger')==t['spawn_site']
            and p.source_frames.get(t['activation'])is not None
            and p.source_frames[t['activation']].formals.get(0)==proved_work]
        if not tasks:return p._plain_data({'status':'blocked','reason':'existing_full_library_did_not_spawn_actual_work_target_payload','world':world,
            'private_facts':p.scene_facts,'work':work,'target':target,'diagnostics':p.diagnostics})
        # The captured net is resolved by the real worker container_of and actual
        # producer field writes. No net argument is injected into the worker.
        # A flush drains only this already submitted task, never future enqueue.
        drains=[];drain_gaps=[]
        raw_exit=p.actual_function(recipe.exit,recipe.unit)
        for n in list(p.nodes.values()):
            if n.kind=='call'and n.data.get('callee_name')=='flush_scheduled_work'and n.context=='framework-host'and p.reachable(enqueue.id,n.id):
                exact=[e for _,e in events(raw_exit or{})if e.get('kind')=='call'and e.get('callee_name')=='flush_scheduled_work'
                    and e.get('file')==n.data.get('file')and e.get('offset')==n.data.get('offset')]
                if len(exact)!=1 or not dominates_exit(raw_exit,exact[0]['id']):
                    drain_gaps.append({'node':n.id,'reason':'global_flush_not_proven_unconditional_on_registered_exit'});continue
                for task in tasks:p.edge(task['exit'],n.post,'source_global_workqueue_drain')
                drains.append(n.id)
        receipt.update(status='complete_development_scene',framework_private_facts=p.scene_facts,tasks=[{k:t[k]for k in('entry','exit','function_id','spawn_site')}for t in tasks],enqueue=enqueue.id,drains=drains,drain_gaps=drain_gaps)
        receipt['actual_success_slices']=p.source_success_slices
        return p._plain_data(receipt)
    return {'program':p,'receipt':receipt,'after_augment':after_augment}

def verified_source_reports(p):
    reports=[]
    for support in p.native_layers.supplementary_reports:
        fs=[];unit=support.get('translation_unit',support.get('source'))
        for f in support.get('functions',[]):
            actual=p.actual_function(f['id'],unit) if hasattr(p,'actual_function') else verified_function(p,f['id'],unit)
            if actual is not None:fs.append(actual)
        reports.append({**support,'functions':fs})
    return reports


def verified_function(p,fid,unit=None):
    variants=p.function_variants.get(fid,{})
    if len(variants)==1:unit=next(iter(variants))
    d=p.native_layers.proof_function_for(fid,unit)
    if d and d.get('event_coverage_complete')is True:
        return {**d['raw_function'],'translation_unit':d['translation_unit']}if d.get('translation_unit')else d['raw_function']
    if fid not in p.primary_function_ids:
        fs=[f for r in p.native_layers.supplementary_reports for f in r.get('functions',[])if f['id']==fid]
        if len(fs)==1:return fs[0]
    return None


def enumerate_scenes(baseline_program,original_entry_model,max_scenes=4,max_workers=32):
    p=baseline_program;supports=p.native_layers.supplementary_reports
    descriptor_reports=[r for r in supports if any(a.get('type',a.get('receiver',{}).get('type'))=='struct pernet_operations'for a in r.get('aggregate_initializers',[]))]
    if not descriptor_reports:return []
    reports=[];count=0
    for r in descriptor_reports:
        unit=r.get('translation_unit',r.get('source'));ids=set()
        for a in r.get('aggregate_initializers',[]):
            if a.get('type',a.get('receiver',{}).get('type'))!='struct pernet_operations':continue
            count+=1
            for slot in a.get('slots',[]):
                if len(slot.get('path',[]))==1 and slot['path'][0].get('name')in('init','exit'):
                    value=strip(slot.get('value'))
                    if value.get('kind')=='function':ids.add(value['id'])
        ids.update(f['id']for f in r.get('functions',[])if any(e.get('kind')=='call'and e.get('callee_name')in('register_pernet_device','register_pernet_subsys')for _,e in events(f)))
        reports.append({**r,'functions':[f for fid in sorted(ids) if(f:=verified_function(p,fid,unit))is not None]})
    recipes,gaps=discover(reports)
    if not recipes:return []
    producer_reports=[]
    for r in supports:
        unit=r.get('translation_unit',r.get('source'));ids={f['id']for f in r.get('functions',[])if any(e.get('kind')=='call'and e.get('callee_name')in('schedule_work','queue_work')for _,e in events(f))}
        if ids:producer_reports.append({**r,'functions':[f for fid in sorted(ids) if(f:=verified_function(p,fid,unit))is not None]})
    result=[]
    for recipe in recipes:
        init=verified_function(p,recipe.init,recipe.unit)
        if not init or len(init.get('parameters',[]))!=1:continue
        workers=worker_recipes(producer_reports,init['parameters'][0].get('canonical_type',init['parameters'][0]['type']))
        for worker in workers[:max_workers]:
            if len(result)>=max_scenes:break
            result.append({'scene_id':'pernet-'+scene_key(recipe,worker),'pernet':recipe.serial(),'worker':worker,
                'enumeration':{'descriptor_count':count,'supported_descriptors':len(recipes),'worker_candidates':len(workers),'max_scenes':max_scenes,'max_workers':max_workers,'query_filter':False,'gaps':gaps},
                'source_contract':'one explicit successful pernet setup then actual system_wq producer and registered exit in an independent Program'})
    return result
