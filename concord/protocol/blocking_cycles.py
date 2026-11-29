"""Source-contracted two-actor blocking lock cycle candidate verifier.

API names/resources belong in source models and existing Protection effects.
This module adds no edges, aliases, locks, targets, or scheduling facts.
"""
from collections import Counter,defaultdict
import fnmatch
import json

LOCAL_EDGES=frozenset(('cfg','call','return','declared_sequence'))
LOCK_MODES=frozenset(('shared','exclusive'))

class BlockingCycles:
    def __init__(self,program,models):
        self.p=program;self.models=list(models)
        self.stats=Counter();self.rejected=Counter();self.last_evidence=None
        self._acquisitions=None

    def _domain_mode(self,cap):
        if isinstance(cap,tuple) and cap[:1]==('lock_mode',) and len(cap)==3:
            return self.p.binding.resolve(cap[1]),cap[2]
        return self.p.binding.resolve(cap),'exclusive'

    def capabilities(self,node,output=False):
        state=self.p.held_out if output else self.p.held_in
        return {self._domain_mode(cap) for cap in state.get(node,set())
                if self._domain_mode(cap)[1] in LOCK_MODES}

    def _parameter_guard(self,node,expected):
        if not isinstance(expected,list) or any(not isinstance(t,str) or not t for t in expected):
            return 'parameter_contract_invalid'
        info=self.p.activations.get(node.activation,{})
        function=info.get('function_id');event=node.data.get('id');unit=info.get('env',{}).get('_translation_unit')
        layers=getattr(self.p,'native_layers',None)
        if not function or not event or not layers or not hasattr(layers,'metadata_for'):
            return 'actual_parameter_metadata_missing'
        descriptor=layers.metadata_for(function,event,unit)
        if not isinstance(descriptor,dict):return 'actual_parameter_metadata_missing'
        raw=descriptor.get('raw_event',{});decl=descriptor.get('declaration')
        if (not isinstance(decl,dict) or raw.get('kind')!='call' or not raw.get('callee') or
            raw.get('callee')!=node.data.get('callee') or decl.get('id')!=raw.get('callee')):
            return 'actual_callee_declaration_identity_missing'
        parameters=decl.get('parameters');arguments=raw.get('args')
        if (not isinstance(parameters,list) or not isinstance(arguments,list) or
            decl.get('arity')!=len(expected) or len(parameters)!=len(expected) or len(arguments)!=len(expected)):
            return 'actual_callee_arity_mismatch'
        if [p.get('canonical_type') for p in parameters]!=expected:return 'actual_callee_parameter_types_mismatch'
        return None

    def contract(self,node):
        if node.kind!='call' or not node.post:return None,'not_acquisition_call'
        name=node.data.get('callee_name','')
        matches=[m for m in self.models if isinstance(m,dict) and isinstance(m.get('function'),str)
                 and fnmatch.fnmatchcase(name,m['function'])]
        if not matches:return None,'blocking_contract_missing'
        # Equivalent declarations can be repeated by a system union. Distinct
        # contracts are local uncertainty, never a global analysis failure.
        matches={json.dumps(m,sort_keys=True,separators=(',',':')):m for m in matches}
        if len(matches)!=1:return None,'blocking_contract_ambiguous'
        model=next(iter(matches.values()))
        if (model.get('blocking') is not True or model.get('acquire_on_normal_return') is not True or
            model.get('request_mode') not in LOCK_MODES or
            not (type(model.get('recursive'))is bool or model.get('recursive')=='unknown') or not model.get('source')):
            return None,'blocking_contract_insufficient'
        if 'parameter_types' in model:
            why=self._parameter_guard(node,model['parameter_types'])
            if why:return None,why
        effect=self.p.lock_effects.get(node.post)
        if not effect or effect[0]!='acquire':return None,'successful_acquire_effect_missing'
        domain,mode=self._domain_mode(effect[1])
        if mode not in LOCK_MODES or mode!=model['request_mode']:return None,'request_mode_effect_mismatch'
        def unknown(term):
            return isinstance(term,tuple) and (not term or term[0] in ('unknown','none') or any(unknown(x) for x in term[1:]))
        if domain is None or unknown(domain):return None,'lock_domain_unknown'
        return dict(node=node.id,post=node.post,domain=domain,mode=mode,
                    function=name,source=model['source'],recursive=model['recursive']),None

    def acquisitions(self):
        if self._acquisitions is None:
            rows=[]
            for node in self.p.nodes.values():
                if not node.post or self.p.lock_effects.get(node.post,('none',))[0]!='acquire':continue
                fact,why=self.contract(node)
                if fact:rows.append((node.id,fact['domain']))
                elif why:self.rejected['selector:'+why]+=1
            self._acquisitions=rows
        return list(self._acquisitions)

    def requests(self):
        # Both selectors identify source call-pre locations. A Hold succeeds
        # only at its post; a Request may stop before that successful return.
        return self.acquisitions()

    def _may_coexist(self,left,right):
        p=self.p;a=p.nodes[left];b=p.nodes[right]
        ac=p.context_choices.get(a.context,{});bc=p.context_choices.get(b.context,{})
        if any(ac[g]!=bc[g] for g in ac.keys()&bc.keys()):return False
        aa=p.activation_choices.get(a.activation,{});ba=p.activation_choices.get(b.activation,{})
        if any(aa[g]!=ba[g] for g in aa.keys()&ba.keys()):return False
        ae=p.context_executors.get(a.context);be=p.context_executors.get(b.context)
        if ae is not None and be is not None:
            ae=p.binding.resolve(ae);be=p.binding.resolve(be)
            if ae==be and ae in {p.binding.resolve(d) for d in p.serialized_executor_domains}:return False
        return a.context!=b.context and not p.reachable(left,right) and not p.reachable(right,left)

    def _outer_exclusion(self,left,right):
        return any(a==b and self.incompatible(am,bm)
                   for a,am in self.capabilities(left) for b,bm in self.capabilities(right))

    def continuous_hold(self,hold,request):
        """One unchanged must-held capability across all local prefix paths.

        Hold's own post applies acquisition on held_out, not held_in. Any
        intermediate release, mode change, branch gap or release/reacquire loop
        loses this witness; another actual acquisition can be a separate Hold.
        """
        start,last=hold['post'],request['node'];p=self.p
        context=p.nodes[last].context
        if p.nodes[start].context!=context:return None,'hold_request_different_actor'
        cap=(hold['domain'],hold['mode'])
        if cap not in self.capabilities(start,True):return None,'hold_not_acquired'
        forward=set();todo=[start]
        while todo:
            n=todo.pop()
            if n in forward:continue
            forward.add(n)
            todo.extend(t for _,t,k,_ in p.successors.get(n,()) if k in LOCAL_EDGES and p.nodes[t].context==context)
        if last not in forward:return None,'request_not_after_hold'
        interval=set();todo=[last]
        while todo:
            n=todo.pop()
            if n in interval:continue
            interval.add(n)
            todo.extend(s for s,_,k,_ in p.predecessors.get(n,()) if k in LOCAL_EDGES and s in forward)
        for n in interval:
            if (n!=start and cap not in self.capabilities(n)) or (n!=last and cap not in self.capabilities(n,True)):
                return None,'hold_interval_has_gap'
        return dict(acquire=hold['node'],acquire_post=start,request=last,
                    domain=hold['domain'],mode=hold['mode'],local_interval_nodes=len(interval)),None

    @staticmethod
    def incompatible(request,held):return request in LOCK_MODES and held in LOCK_MODES and 'exclusive' in (request,held)

    def verify(self,hold_a,request_b,hold_b,request_a):
        """Actual node IDs or Engine Matches, in API-neutral role order."""
        self.stats['candidates']+=1
        evidence={'roles':{},'status':'rejected'}
        def reject(reason):
            self.rejected[reason]+=1;evidence['reason']=reason;self.last_evidence=evidence;return evidence
        role_matches={'HoldA':hold_a,'RequestB':request_b,'HoldB':hold_b,'RequestA':request_a}
        for role,match in role_matches.items():
            node=self.p.nodes[getattr(match,'node',match)];fact,why=self.contract(node)
            if why:return reject(role+':'+why)
            evidence['roles'][role]=fact
        a,b,c,d=(evidence['roles'][r] for r in ('HoldA','RequestB','HoldB','RequestA'))
        if a['domain']!=d['domain'] or b['domain']!=c['domain']:return reject('crossed_lock_instances_do_not_match')
        if a['domain']==b['domain']:return reject('same_lock_not_two_lock_cycle')
        if not self.incompatible(b['mode'],c['mode']) or not self.incompatible(d['mode'],a['mode']):
            return reject('requested_and_foreign_held_modes_compatible')
        contexts=[self.p.nodes[f['node']].context for f in (a,b,c,d)]
        if contexts[0]!=contexts[1] or contexts[2]!=contexts[3] or contexts[0]==contexts[2]:return reject('not_two_independent_holding_actors')
        # Recursive ownership or an upgrade is not this two-actor capacity
        # relation. Nonrecursive self-deadlock is a distinct symptom too.
        for req in (b,d):
            if any(domain==req['domain'] for domain,mode in self.capabilities(req['node'])):
                return reject('requester_already_owns_target_lock')
        left,why=self.continuous_hold(a,b)
        if why:return reject('left:'+why)
        right,why=self.continuous_hold(c,d)
        if why:return reject('right:'+why)
        if not self._may_coexist(b['node'],d['node']):return reject('requests_cannot_coexist')
        if self._outer_exclusion(b['node'],d['node']):return reject('common_outer_exclusion_blocks_prefixes')
        evidence.update(status='candidate',reason='complete_source_contracted_crossed_blocking_requests',
                        continuous_holds=[left,right],actor_contexts=[contexts[0],contexts[2]],
                        guarantee='potential two-actor blocking lock cycle; no scheduler/path-value feasibility theorem')
        self.stats['accepted']+=1;self.last_evidence=evidence;return evidence

    def cycle(self,hold_a,request_b,hold_b,request_a):
        return self.verify(hold_a,request_b,hold_b,request_a)['status']=='candidate'

    def serialize(self):
        return dict(statistics=dict(self.stats),why_rejected=dict(self.rejected),
                    last_evidence=self.last_evidence,legacy_UF_mutated=False,graph_edges_added=False,
                    limits=['Source blocking/success/mode contracts required; trylocks and unknown contracts are not requests.',
                            'Two actual acquisition events and continuous local must-held intervals required; no fake caller acquire.',
                            'Self-deadlock, lock upgrades, executor completion cycles and capacity>1 protocols are separate variants.',
                            'This consumes source/model facts for a potential cycle, not arbitrary path-value or scheduling feasibility.'])
