"""Narrow immutable source forwarding, independent of the legacy UF.

No shared field future value, external allocator singleton or current epoch is
inferred. Payload snapshots are explicit pre-publication constructor effects
in one independent model world, not observations of an arbitrary old root.
"""
try:from .pernet_scenes import strip,events,dominates,expression_key,integer,reachable
except ImportError:from pernet_scenes import strip,events,dominates,expression_key,integer,reachable


def walk(x):
    if isinstance(x,dict):
        yield x
        for v in x.values():yield from walk(v)
    elif isinstance(x,list):
        for v in x:yield from walk(v)


def immutable(f,identifier):
    for x in walk(f.get('blocks',[])):
        t=x.get('target',{})if x.get('kind')=='assign'else x.get('resource',{})if x.get('mode')in('write','readwrite')else{}
        if strip(t).get('id')==identifier:return False
        if x.get('kind')=='address'and strip(x.get('base')).get('id')==identifier:return False
        if x.get('kind')=='asm'and asm_may_write(x,identifier):return False
    return True


def written_location(event):
    return strip(event.get('target',{}))if event.get('kind')=='assign'else strip(event.get('resource',{}))if event.get('mode')in('write','readwrite')else{}


def known_storage_invalidation(f,identifier):
    """Actual global token writes/escape, not a whole-kernel effect claim."""
    for x in walk(f.get('blocks',[])):
        if written_location(x).get('id')==identifier:return True
        if x.get('kind')=='address'and strip(x.get('base')).get('id')==identifier:return True
        if x.get('kind')=='asm'and any(strip(o.get('expression')).get('id')==identifier for o in x.get('assembly',{}).get('outputs',[])):return True
    return False


def asm_may_write(event,identifier):
    a=event.get('assembly',{})
    complete=(a.get('dialect')=='gnu'and isinstance(a.get('outputs'),list)and isinstance(a.get('inputs'),list)
        and isinstance(a.get('clobbers'),list)and all(isinstance(o,dict)and isinstance(o.get('constraint'),str)
        and o['constraint'].startswith(('=','+'))and isinstance(o.get('expression'),dict)for o in a.get('outputs',[])))
    if not complete:return True
    # An unescaped source formal/local cannot be changed by a memory-clobber
    # only. Actual output lvalues do kill that variable; no asm is called pure.
    return any(strip(o['expression']).get('id')==identifier for o in a['outputs'])


def may_precede(f,event,use):
    positions={e['id']:(b,i)for b in f['blocks']for i,e in enumerate(b['events'])}
    a=positions.get(event['id']);z=positions.get(use['id'])
    if not a or not z:return True
    if a[0]['id']!=z[0]['id']:return z[0]['id']in reachable(f,a[0]['id'])
    if a[1]<z[1]:return True
    return any(z[0]['id']in reachable(f,s)for s in a[0].get('successors',[]))


class SourceFrame:
    def __init__(self,function,activation,formals,payloads=None):
        self.f=function;self.activation=activation;self.formals=formals;self.payloads=payloads if payloads is not None else{}
        self.defs={};self.calls={}
        for _,e in events(function):
            if e.get('kind')=='call':self.calls[e.get('result',{}).get('key')]=e
            pairs=e.get('bindings',[])if e.get('kind')=='declare'else[{'target':e.get('target'),'value':e.get('value')}]if e.get('kind')=='assign'else[]
            for pair in pairs:
                t=pair.get('target')or{};v=strip(pair.get('value'))
                if t.get('kind')=='decl'and v.get('kind')not in(None,'none'):self.defs.setdefault(t['id'],[]).append((e,v))

    def asm_exposes_payload(self,event,payload,seen=()):
        assembly=event.get('assembly',{})
        if 'memory'not in assembly.get('clobbers',[]):return False
        for operand in assembly.get('inputs',[]):
            raw=operand.get('expression',{});value=self.evaluate(raw,event,seen)
            if value==payload or(value and value[0]=='scene-work'and value[1]==payload):return True
            root=strip(raw)
            while root.get('kind')in('field','address'):
                root=strip(root.get('base'))
            if self.evaluate(root,event,seen)==payload:return True
        return False

    def evaluate(self,raw,use,seen=()):
        x=strip(raw);k=x.get('kind')
        if k=='param':
            return self.formals.get(x.get('index'))if immutable(self.f,x.get('id'))else None
        if k=='decl':
            i=x.get('id');ds=self.defs.get(i,[])
            if i in seen or len(ds)!=1 or not dominates(self.f,ds[0][0]['id'],use['id']):return None
            # Initial definition itself is allowed, but any further write,
            # address escape or asm disqualifies this local copy.
            for y in walk(self.f.get('blocks',[])):
                if y.get('kind')=='address'and strip(y.get('base')).get('id')==i:return None
                if y.get('kind')=='asm'and asm_may_write(y,i):return None
                if y.get('kind')!='assign'and written_location(y).get('id')==i:return None
            return self.evaluate(ds[0][1],ds[0][0],seen+(i,))
        if k=='call_result':
            c=self.calls.get(x.get('key'))
            if not c or c.get('callee_name')not in('kzalloc','kcalloc'):return None
            args=c.get('args',[])
            if not args or not(integer(args[0])or 0)>0:return None
            if c['callee_name']=='kcalloc'and(len(args)<2 or not(integer(args[1])or 0)>0):return None
            block=next((b for b,e in events(self.f)if e['id']==c['id']),None)
            if block is None or any(block['id']in reachable(self.f,s)for s in block.get('successors',[])):return None
            return ('scene-payload',self.activation,c['id'])
        if k=='address':
            b=strip(x.get('base'))
            if b.get('kind')=='field':
                owner=self.evaluate(b.get('base'),use,seen)
                if owner and owner[0]=='scene-payload':return ('scene-work',owner,b.get('canonical_id',b.get('id')))
        if k=='container':
            work=self.evaluate(x.get('base'),use,seen)
            if work and work[0]=='scene-work'and work[2]==x.get('member'):return work[1]
        if k=='field':
            owner=self.evaluate(x.get('base'),use,seen)
            if not owner or owner[0]!='scene-payload':return None
            fid=x.get('canonical_id',x.get('id'));values=self.payloads.get(owner,{})
            if fid not in values:return None
            point=('source-field-at',owner,fid,use['id'])
            if point in seen:return None
            seen=seen+(point,)
            # A worker-side overwrite/escape before consumption invalidates
            # this snapshot. Unknown calls after consumption do not.
            for _,e in events(self.f):
                if e['id']==use['id']or not may_precede(self.f,e,use):continue
                t=written_location(e)
                if t.get('kind')=='field'and t.get('canonical_id',t.get('id'))==fid:return None
                if e.get('kind')=='asm':
                    a=e.get('assembly',{})
                    if asm_may_write(e,'__never_a_real_decl__'):return None
                    if self.asm_exposes_payload(e,owner,seen):return None
                    if any(strip(o.get('expression')).get('canonical_id',strip(o.get('expression')).get('id'))==fid for o in a.get('outputs',[])):return None
                if e.get('kind')=='call':
                    for a in e.get('args',[]):
                        if self.evaluate(a,e,seen)==owner:return None
                        address=strip(a)
                        if address.get('kind')=='address':
                            cell=strip(address.get('base'))
                            root=cell
                            while root.get('kind')in('field','address'):
                                root=strip(root.get('base'))
                            if self.evaluate(root,e,seen)==owner:return None
            return values[fid]
        return None

    def snapshot(self,recipe):
        use=next((e for _,e in events(self.f)if e['id']==recipe['enqueue']),None)
        if not use:return None
        work=self.evaluate(recipe['work_expression'],use)
        if not work or work[0]!='scene-work':return None
        payload=work[1];values={};receipts=[]
        owner=strip(strip(recipe['work_expression']).get('base',{}).get('base'))
        if owner.get('kind')!='decl':return None
        use_block=next(b['id']for b,e in events(self.f)if e['id']==use['id'])
        guards=[]
        for b,e in events(self.f):
            if e.get('kind')!='branch':continue
            c=e.get('condition',{});neg=c.get('kind')=='unary_condition'and c.get('operator')=='!'
            target=strip(c.get('operand'))if neg else strip(c)
            if target.get('id')!=owner.get('id')or not dominates(self.f,e['id'],use['id']):continue
            null=e.get('true_successor'if neg else'false_successor');live=e.get('false_successor'if neg else'true_successor')
            if null is not None and live is not None and use_block not in reachable(self.f,null)and use_block in reachable(self.f,live):guards.append(e['id'])
        if not guards:return None
        if any(e.get('kind')=='asm'and may_precede(self.f,e,use)and self.asm_exposes_payload(e,payload)for _,e in events(self.f)):return None
        # Source API summaries for work subobjects affect work metadata, not
        # an enclosing fresh payload. Any other pre-publication escape stops.
        for _,e in events(self.f):
            if e.get('kind')!='call'or e['id']==use['id']or not may_precede(self.f,e,use):continue
            for a in e.get('args',[]):
                v=self.evaluate(a,e)
                if v==payload:return None
                if v and v[0]=='scene-work'and v[1]==payload and(v!=work or e.get('callee_name')not in('__init_work','INIT_LIST_HEAD')):return None
                address=strip(a)
                if address.get('kind')=='address':
                    root=strip(address.get('base'));path=[]
                    while root.get('kind')in('field','address'):
                        if root.get('kind')=='field':path.append(root.get('canonical_id',root.get('id')))
                        root=strip(root.get('base'))
                    if self.evaluate(root,e)==payload and not(e.get('callee_name')in('__init_work','INIT_LIST_HEAD')and work[2]in path):return None
        for capture in recipe.get('actual_namespace_captures',[]):
            e=next((e for _,e in events(self.f)if e['id']==capture['store']),None)
            if not e:continue
            value=self.evaluate(e.get('value'),e)
            if value is None:continue
            field=e['target'];fid=field.get('canonical_id',field.get('id'))
            writes=[z for _,z in events(self.f)if expression_key(written_location(z))==expression_key(field)
                or(z.get('kind')=='asm'and any(expression_key(o.get('expression'))==expression_key(field)for o in z.get('assembly',{}).get('outputs',[])))]
            if len(writes)!=1 or not dominates(self.f,e['id'],use['id']):continue
            values[fid]=value;receipts.append({'store':e['id'],'field':fid,'value':value})
        if not values:return None
        self.payloads[payload]=values
        return {'work':work,'payload':payload,'captures':receipts,
            'basis':'fresh model-world allocator result, actual unique namespace-field stores before source enqueue',
            'nonnull_guards':guards,'api_subobject_contracts':['__init_work','INIT_LIST_HEAD']}
