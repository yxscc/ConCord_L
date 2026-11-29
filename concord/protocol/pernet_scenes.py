"""Source-backed bounded pernet scene recipes; no runtime target is invented.

The framework API names/descriptor layout are system contracts.  Function,
field, descriptor, registration and worker targets below come from compiler
facts.  Discovery is deliberately query-, case- and phase-independent.
"""
from copy import deepcopy
from dataclasses import dataclass, asdict
from hashlib import sha256
import json


def strip(x):
    while isinstance(x, dict) and x.get('kind') == 'cast' and x.get('cast_kind') in (
        'NoOp', 'Qualification', 'BitCast', 'LValueToRValue', 'FunctionToPointerDecay'):
        x = x.get('operand', {})
    return x if isinstance(x, dict) else {}


def events(f):
    return [(b, e) for b in f.get('blocks', []) for e in b.get('events', [])]


def integer(x):
    x = strip(x)
    if x.get('kind') not in ('literal', 'constant_expression'): return None
    v = x.get('constant_integer')
    return int(v) if isinstance(v, (str, int)) and str(v).lstrip('-').isdigit() else None


def reachable(f, start=None, omit=None):
    blocks = {b['id']: b for b in f['blocks']}; seen = set(); todo = [f['entry'] if start is None else start]
    while todo:
        i = todo.pop()
        if i in seen or i == omit: continue
        seen.add(i); todo.extend(blocks.get(i, {}).get('successors', []))
    return seen


def dominates(f, before, after):
    """Source CFG domination, never event list order across blocks."""
    a = next(((b, i) for b in f['blocks'] for i, e in enumerate(b['events']) if e['id'] == before), None)
    z = next(((b, i) for b in f['blocks'] for i, e in enumerate(b['events']) if e['id'] == after), None)
    if not a or not z: return False
    if a[0]['id'] == z[0]['id']: return a[1] < z[1]
    return z[0]['id'] in reachable(f) and z[0]['id'] not in reachable(f, omit=a[0]['id'])


def dominates_exit(f,event):
    b=next((b for b,e in events(f)if e['id']==event),None)
    return b is not None and f['exit'] in reachable(f) and f['exit']not in reachable(f,omit=b['id'])


def success_slice(f):
    """Blocks on paths to a *compiler literal zero* ReturnStmt.

    This is an explicit successful-initialization scenario assumption, not a
    proof that an arbitrary caller/unknown return succeeds.  A variable return
    is not promoted to zero.  The body and API signature are retained.
    """
    good = {b['id'] for b, e in events(f) if e.get('kind') == 'return' and integer(e.get('value')) == 0}
    if not good: return None
    previous = {b['id']: set() for b in f['blocks']}
    for b in f['blocks']:
        for s in b.get('successors', []): previous.setdefault(s, set()).add(b['id'])
    keep = set(); todo = list(good)
    while todo:
        x = todo.pop()
        if x in keep: continue
        keep.add(x); todo.extend(previous[x])
    if f['entry'] not in keep: return None
    out = deepcopy(f)
    # Exit itself is retained, but must not turn an error return into success.
    out['blocks'] = [b for b in out['blocks'] if b['id'] in keep or b['id'] == f['exit']]
    for b in out['blocks']:
        b['successors'] = [s for s in b.get('successors', []) if s in keep or (b['id'] in good and s == f['exit'])]
    return out


@dataclass(frozen=True)
class PerNetRecipe:
    descriptor: str
    unit: str
    id_storage: str
    size_bytes: int
    init: str
    exit: str
    register_sites: tuple
    init_zero_returns: tuple
    source: dict

    def serial(self): return asdict(self)


def discover(reports):
    recipes = []; gaps = []; seen = set()
    for r in reports:
        fs = {f['id']: f for f in r.get('functions', [])}
        for a in r.get('aggregate_initializers', []):
            if a.get('type', a.get('receiver', {}).get('type')) != 'struct pernet_operations': continue
            if not a.get('complete') or a.get('is_volatile'):
                gaps.append({'descriptor': a.get('id'), 'reason': 'incomplete_or_volatile_descriptor'}); continue
            slots = {s['path'][0].get('name'): s for s in a.get('slots', []) if len(s.get('path', [])) == 1}
            init = strip(slots.get('init', {}).get('value')); end = strip(slots.get('exit', {}).get('value'))
            ident = strip(slots.get('id', {}).get('value')); size = integer(slots.get('size', {}).get('value'))
            if init.get('kind') != 'function' or end.get('kind') != 'function' or ident.get('kind') != 'address' or ident.get('base', {}).get('kind') != 'decl' or not size or size <= 0:
                gaps.append({'descriptor': a.get('id'), 'reason': 'no_complete_private_storage_init_exit_recipe'}); continue
            # The real registered object, not a same-type descriptor.
            sites = tuple(e['id'] for f in fs.values() for _, e in events(f)
                if e.get('kind') == 'call' and e.get('callee_name') in ('register_pernet_device', 'register_pernet_subsys')
                and len(e.get('args', [])) == 1 and strip(e['args'][0]).get('kind') == 'address'
                and strip(e['args'][0]).get('base', {}).get('id') == a['id'])
            f = fs.get(init['id']); zeros = tuple(e['id'] for _, e in events(f or {}) if e.get('kind') == 'return' and integer(e.get('value')) == 0)
            if not sites or not f or not zeros:
                gaps.append({'descriptor': a.get('id'), 'reason': 'register_or_visible_literal_success_body_missing'}); continue
            key = (a['id'], a.get('translation_unit'))
            if key in seen: continue
            seen.add(key)
            recipes.append(PerNetRecipe(a['id'], a.get('translation_unit'), ident['base']['id'], size, init['id'], end['id'], sites, zeros,
                {'file': a.get('file'), 'line': a.get('line'), 'receiver': a.get('receiver'),
                 'scope': 'one explicit successful framework setup/one namespace; not static-callsite global uniqueness',
                 'framework': 'ops_init/net_assign_generic/ops_exit_list/ops_free',
                 'descriptor_initialization_is_not_active_setup': True}))
    return recipes, gaps


def worker_recipes(reports, namespace_type):
    """Actual work callback stores and enqueue, not all signature-compatible targets.

    Return recipes only; the runner must instantiate the producer and evaluate
    the exact work location and callback function value in that activation.
    """
    answer = []; seen = set()
    for r in reports:
        for f in r.get('functions', []):
            params = [p for p in f.get('parameters', []) if p.get('canonical_type', p.get('type')) == namespace_type]
            if len(params) != 1: continue
            stores = [(b, e) for b, e in events(f) if e.get('kind') == 'assign' and e.get('target', {}).get('kind') == 'field'
                      and strip(e.get('value')).get('kind') == 'function']
            for b, call in events(f):
                if call.get('kind') != 'call' or call.get('callee_name') not in ('schedule_work', 'queue_work') or not call.get('args'): continue
                if call['callee_name']=='queue_work':
                    queue=strip(call['args'][0])
                    if queue.get('kind')!='decl'or queue.get('name')!='system_wq':continue
                work = strip(call['args'][-1])
                if work.get('kind') != 'address': continue
                location = work['base']
                owner=strip(location.get('base'))if location.get('kind')=='field'else{}
                captures=[]
                for cb,ce in events(f):
                    t=ce.get('target',{});v=strip(ce.get('value'))
                    if ce.get('kind')!='assign'or t.get('kind')!='field'or expression_key(t.get('base'))!=expression_key(owner):continue
                    if v.get('kind')!='param'or v.get('index')!=params[0]['index']or not dominates(f,ce['id'],call['id']):continue
                    writes=[e for _,e in events(f)if e.get('kind')=='assign'and expression_key(e.get('target'))==expression_key(t)]
                    if len(writes)==1:captures.append({'store':ce['id'],'field':t,'parameter_index':v['index']})
                if not captures:continue
                for sb, st in stores:
                    field = st['target']
                    if field.get('canonical_type', '').replace(' ', '') != 'void(*)(structwork_struct*)': continue
                    # Exact syntax identity after ignoring source metadata, not
                    # same type/base UF equality.  Runtime evaluation checks it again.
                    base = strip(field.get('base'))
                    if base.get('kind') == 'address': base = strip(base.get('base'))
                    if expression_key(base) != expression_key(location): continue
                    if not dominates(f, st['id'], call['id']): continue
                    later=[]
                    for _,e in events(f):
                        if e['id']==st['id']:continue
                        target=e.get('target',{})if e.get('kind')=='assign'else e.get('resource',{})if e.get('mode')in('write','readwrite')else{}
                        outputs=[o.get('expression')for o in e.get('assembly',{}).get('outputs',[])]if e.get('kind')=='asm'else[]
                        if any(expression_key(t)==expression_key(field)for t in[target,*outputs]):later.append(e)
                    if later: continue
                    key = (f['id'], call['id'], st['id'])
                    if key in seen: continue
                    seen.add(key)
                    answer.append({'producer': f['id'], 'unit': f.get('translation_unit', r.get('translation_unit', r.get('source'))),
                        'namespace_parameter': params[0]['index'], 'enqueue': call['id'], 'work_expression': work,
                        'target_store': st['id'], 'target': strip(st['value'])['id'], 'target_field': field,
                        'actual_namespace_captures':captures,
                        'queue_contract':'system_wq only; schedule_work or actual system_wq queue_work argument',
                        'source': {'file': call.get('file'), 'line': call.get('line')}, 'recipe_only': True})
    return answer


def expression_key(x):
    x = strip(x)
    k = x.get('kind')
    if k in ('decl', 'param', 'function'): return (k, x.get('id'), x.get('index'))
    if k == 'field': return (k, expression_key(x.get('base')), x.get('canonical_id', x.get('id')))
    if k in ('address', 'deref'): return (k, expression_key(x.get('base')))
    return (k, x.get('key'))


def scene_key(recipe, worker):
    # A model-world key, never a runtime allocation/epoch term.
    return sha256(json.dumps([recipe.descriptor, recipe.unit, worker['producer'], worker['enqueue']], sort_keys=True).encode()).hexdigest()[:16]


def checked_success_calls(f):
    """Actual `err = helper(...); if (err) goto failure` success obligations.

    Require the call to dominate every literal-zero return and the nonzero
    successor to reach none.  Unknown/ignored/overwritten results do not qualify.
    This records a path condition of the explicit successful scene, rather
    than proving an arbitrary call succeeds.
    """
    zero=[(b,e)for b,e in events(f)if e.get('kind')=='return'and integer(e.get('value'))==0]
    answer=[]
    for b,c in events(f):
        if c.get('kind')!='call'or not c.get('callee')or not c.get('result'):continue
        if not zero or not all(dominates(f,c['id'],e['id'])for _,e in zero):continue
        seq=b['events'];ci=seq.index(c)
        assigns=[e for e in seq[ci+1:]if e.get('kind')=='assign'and strip(e.get('value')).get('kind')=='call_result'
            and strip(e.get('value')).get('key')==c['result'].get('key')and e.get('target',{}).get('kind')=='decl']
        for a in assigns:
            later=seq[seq.index(a)+1:]
            branch=next((e for e in reversed(later)if e.get('kind')=='branch'),None)
            if not branch or strip(branch.get('condition')).get('id')!=a['target']['id']:continue
            if any(e.get('kind')=='assign'and e.get('target',{}).get('id')==a['target']['id']for e in later):continue
            t=branch.get('true_successor');z=branch.get('false_successor')
            if t is None or z is None:continue
            good={b['id']for b,_ in zero}
            if reachable(f,t)&good or not(reachable(f,z)&good):continue
            answer.append({'caller':f['id'],'call':c['id'],'callee':c['callee'],'branch':branch['id'],
                'required_value':0,'basis':'actual nonzero arm cannot reach any literal-success return; call dominates all literal-success returns'})
    return answer


def successful_initializer_closure(functions,init,max_functions=32):
    todo=[init];seen=set();proofs=[];gaps=[]
    while todo:
        fid=todo.pop()
        if fid in seen:continue
        if len(seen)>=max_functions:gaps.append({'function':fid,'reason':'success_closure_budget'});continue
        seen.add(fid);f=functions.get(fid)
        if f is None:gaps.append({'function':fid,'reason':'checked_helper_body_missing'});continue
        for p in checked_success_calls(f):
            proofs.append(p)
            if p['callee']in functions:todo.append(p['callee'])
            else:gaps.append({'function':p['callee'],'reason':'checked_helper_body_missing'})
    return seen,proofs,gaps


def allocation_store_receipts(f):
    """Only actual allocator-result field stores on every successful return.

    No identity term is made here. Dynamic instance/value evaluation belongs
    to the new world activation. No static callsite is a heap singleton.
    """
    seq=[e for _,e in events(f)];calls={e.get('result',{}).get('key'):e for e in seq
        if e.get('kind')=='call'and e.get('callee_name')in('kzalloc','kcalloc')and e.get('callee')}
    definitions={}
    for e in seq:
        pairs=e.get('bindings',[])if e.get('kind')=='declare'else[{'target':e.get('target'),'value':e.get('value')}]if e.get('kind')=='assign'else[]
        for pair in pairs:
            t=pair.get('target')or{};v=strip(pair.get('value'))
            if t.get('kind')=='decl'and v.get('kind')not in(None,'none'):definitions.setdefault(t['id'],[]).append(v)
    zeros=[e for e in seq if e.get('kind')=='return'and integer(e.get('value'))==0];answer=[]
    for e in seq:
        if e.get('kind')!='assign'or e.get('target',{}).get('kind')!='field':continue
        v=strip(e.get('value'))
        if v.get('kind')=='decl':
            ds=definitions.get(v['id'],[])
            if len(ds)!=1:continue
            v=ds[0]
        c=calls.get(v.get('key'))if v.get('kind')=='call_result'else None
        if not c or not zeros or not all(dominates(f,e['id'],z['id'])for z in zeros):continue
        args=c.get('args',[]);n=integer(args[0])if args else None
        element=integer(args[1])if len(args)>1 and c['callee_name']=='kcalloc'else 1
        if not n or n<=0 or not element or element<=0:continue
        answer.append({'function':f['id'],'allocator':c['id'],'store':e['id'],'field':e['target'],
            'stored_value_expression':e.get('value'),
            'extent_bytes':n*element,'success_returns':[z['id']for z in zeros],
            'basis':'actual unique allocator-result definition stored before every literal-success return',
            'recipe_only':True,'dynamic_instance_identity_not_static_callsite':True})
    return answer


def initializer_child_hazards(f):
    """Known direct post-store invalidation; never a closed mod/ref claim.

    Legacy may dataflow is not promoted to a current value by this filter.
    Definite/possible source clear/replace or direct owner/child escape makes
    this *additional* initialized scene unsupported; old analysis is retained.
    """
    try:from .source_forward import may_precede
    except ImportError:from source_forward import may_precede
    answer=[];es=[e for _,e in events(f)]
    for recipe in allocation_store_receipts(f):
        store=next(e for e in es if e['id']==recipe['store']);field=recipe['field']
        protected={expression_key(field),expression_key(field.get('base')),expression_key(recipe.get('stored_value_expression'))}
        returns=[e for e in es if e['id']in recipe['success_returns']]
        for e in es:
            if e['id']==store['id']or not may_precede(f,store,e)or not any(may_precede(f,e,z)for z in returns):continue
            if e.get('kind')=='assign'and expression_key(e.get('target'))==expression_key(field):
                answer.append({'store':store['id'],'event':e['id'],'reason':'post_store_child_clear_or_replace'});continue
            if e.get('kind')=='call':
                for a in e.get('args',[]):
                    a=strip(a);key=expression_key(a.get('base'))if a.get('kind')=='address'else expression_key(a)
                    if key in protected:
                        answer.append({'store':store['id'],'event':e['id'],'reason':'post_store_owner_child_or_slot_escape_no_purity_assumed'});break
    return answer
