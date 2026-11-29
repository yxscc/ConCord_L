"""Candidate-scoped existential witnesses over a binding-aware protocol graph."""
from collections import defaultdict
from dataclasses import dataclass
from itertools import product
import fnmatch
import hashlib
import json
import re

from .dsl import Formula, Selector, RELATIONS, CONSTRAINTS
from .graph import IncompleteModel, term_text
from .reporting import deduplicate_findings, REPORTING_UNIT


@dataclass
class Match:
    node: str
    bindings: dict
    source_storage: tuple = None
    source_variant: bool = False


class UnboundObjectConstraint(IncompleteModel):
    """A local object filter is unknown, rather than a false witness."""


def function_matches(name, pattern):
    return fnmatch.fnmatchcase(name, pattern) if '::' in pattern else fnmatch.fnmatchcase(name.rsplit('::',1)[-1],pattern)


class Engine:
    def __init__(self, program, spec):
        self.program=program;self.spec=spec;self.registry=program.context_recovery.registry if program.context_recovery.enabled else defaultdict(list)
        self.matches={};self.pattern=None;self.query_stats={};self.proof_count=0
        self.decisions=[];self.active_negations=[];self.scope_cache={}
        self._in_topology=False

    @staticmethod
    def member_path(expression):
        match=re.fullmatch(r'(\$?[A-Za-z_]\w*)((?:(?:->|\.)(?:[A-Za-z_]\w*|\*))+)',expression)
        return (match.group(1),re.findall(r'(?:->|\.)([A-Za-z_]\w*|\*)',match.group(2))) if match else None

    def _iter_wildcard_owners(self, value, source_mode=False):
        seen_owners = []
        cur = value
        depth = 0
        while isinstance(cur, tuple) and cur and cur[0] == 'field' and depth < 6:
            owner = cur[1]
            if owner not in seen_owners:
                seen_owners.append(owner)
            cur = owner
            depth += 1
        if not source_mode:
            # Build cached reverse index from resolved field term -> list of owners once per program
            uf_index = getattr(self.program, '_uf_field_owners_cache', None)
            if uf_index is None or uf_index[0] != len(self.program.binding.parent):
                mapping = {}
                for cand in list(self.program.binding.parent):
                    if cand[0] == 'field':
                        rk = self.program.binding.resolve(cand)
                        lst = mapping.setdefault(rk, [])
                        if cand[1] not in lst:
                            lst.append(cand[1])
                uf_index = (len(self.program.binding.parent), mapping)
                self.program._uf_field_owners_cache = uf_index
            resolved_val = self.program.binding.resolve(value)
            for owner in uf_index[1].get(resolved_val, ()):
                if owner not in seen_owners:
                    seen_owners.append(owner)
        return seen_owners

    @staticmethod
    def _source_identity(value):
        return isinstance(value,tuple)and len(value)==2 and value[0]=='source_identity'

    @staticmethod
    def _source_unknown(env):
        return any(key.startswith('#source-unknown:')for key in env)

    def merge(self,left,right):
        result=dict(left)
        for key,value in right.items():
            if key.startswith('#slot-field:'):
                if key in result and result[key]!=value:return None
                result[key]=value
                continue
            if key.startswith('#source-choice:'):
                if not self._valid_source_choice(key,value):return None
                if key in result and result[key]!=value:return None
                result[key]=value
                continue
            previous=result.get(key)
            if self._source_identity(value)or self._source_identity(previous):
                if key in result:
                    if self._source_identity(value)and self._source_identity(previous):
                        if previous!=value:return None
                    else:
                        # Legacy equality is insufficient for a source-exact
                        # join. Keep uncertainty until candidate evaluation so
                        # NOT cannot mistake an unsupported join for absence.
                        result['#source-unknown:'+key]=('source_unknown',key)
                result[key]=value if self._source_identity(value)else previous
                continue
            if key.startswith('#source-unknown:'):
                result[key]=value;continue
            value=self.program.binding.resolve(value)
            if key in result and self.program.binding.resolve(result[key])!=value:return None
            result[key]=value
        return result

    @staticmethod
    def _immutable_token(value,depth=0):
        if depth>16:return None
        if isinstance(value,(tuple,list)):
            if len(value)>64:return None
            children=[Engine._immutable_token(x,depth+1)for x in value]
            return tuple(children)if all(x is not None for x in children)else None
        return value if isinstance(value,(str,bool,int))and not isinstance(value,float)else None

    @staticmethod
    def _source_choice(token,polarity):
        token=Engine._immutable_token(token)
        if not isinstance(token,tuple)or not token or type(polarity)is not bool:return None
        text=json.dumps(token,ensure_ascii=True,separators=(',',':'))
        if len(text)>2048:return None
        return '#source-choice:'+text,('source_choice',token,polarity)

    @staticmethod
    def _valid_source_choice(key,value):
        return (isinstance(value,tuple)and len(value)==3 and value[0]=='source_choice'and
                Engine._source_choice(value[1],value[2])==(key,value))

    def _binding_value(self,key,value):
        return value if key.startswith(('#source-choice:','#source-unknown:','#slot-field:'))or self._source_identity(value)else self.program.binding.resolve(value)

    def _guarded_options(self,node,field,index=None):
        if self._in_topology:return []
        rows=node.data.get(field,[])
        if index is not None:rows=rows.get(index,rows.get(str(index),[]))if isinstance(rows,dict)else []
        if not isinstance(rows,list):return []
        out=[]
        for row in rows[:4]:
            if not isinstance(row,dict)or row.get('unknown_residual')is not False:continue
            conditions=row.get('conditions')
            if not isinstance(conditions,(list,tuple))or len(conditions)>4:continue
            bindings={};valid=True
            for atom in conditions:
                if not isinstance(atom,(tuple,list))or len(atom)!=2:valid=False;break
                choice=self._source_choice(*atom)
                if choice is None:valid=False;break
                key,value=choice
                if key in bindings and bindings[key]!=value:valid=False;break
                bindings[key]=value
            term=self._immutable_token(row.get('term'))
            if valid and isinstance(term,tuple)and term and term[0]not in('unknown','none'):
                out.append((('source_identity',term),bindings))
        return out

    @staticmethod
    def _guarded_products(ordinary,guarded):
        emitted=0
        for first,options in enumerate(guarded):
            if not options:continue
            pools=[[(x,{})for x in ordinary[i]]if i<first else options if i==first else
                   [(x,{})for x in ordinary[i]]+guarded[i]for i in range(len(ordinary))]
            for values in product(*pools):
                if emitted>=32:return
                emitted+=1;yield values

    def bind(self,expression,value,env):
        if expression=='_':return dict(env)
        if self._source_identity(value):
            raw=value[1];path=self.member_path(expression)
            if path:
                base,fields=path
                if fields == ['*']:
                    for owner in self._iter_wildcard_owners(raw, source_mode=True):
                        res = self.bind(base, ('source_identity', owner), env)
                        if res is not None: return res
                    return None
                if raw[0]!='field'or (fields[-1]!='*' and raw[3]!=fields[-1]):return None
                prefix=base+'.'+'.'.join(fields[:-1])if len(fields)>1 else base
                return self.bind(prefix,('source_identity',raw[1]),env)
            if re.fullmatch(r'\$?[A-Za-z_]\w*|arg\[[0-9]+\]',expression):
                return self.merge(env,{expression.lstrip('$'):value})
            # Source locations are neither scalar literals nor lookup results.
            return None
        def known(term):
            if term is None or term[0] in ('unknown','none'):return False
            return known(term[1]) if term[0] in self.program.binding.PROJECTIONS or term[0]=='container' else True
        if not known(value):
            self.program.note('query','unmatched_value_binding','Unknown value does not produce a selector match',expression);return None
        path=self.member_path(expression)
        if path:
            base,fields=path;field=fields[-1]
            if fields == ['*']:
                for owner in self._iter_wildcard_owners(value, source_mode=False):
                    result = self.bind(base, owner, env)
                    if result is not None: return result
                return None
            candidates=[value]+[t for t in list(self.program.binding.parent) if self.program.binding.resolve(t)==self.program.binding.resolve(value)]
            for candidate in candidates:
                if candidate[0]=='field' and (field=='*' or candidate[3]==field):
                    prefix=base+'.'+'.'.join(fields[:-1]) if len(fields)>1 else base
                    result=self.bind(prefix,candidate[1],env)
                    if result is not None:return result
            return None
        if expression.startswith('"'):
            expected=json.loads(expression)
            if value[0]=='enum_constant':return dict(env) if value[2]==expected or value[2].rsplit('::',1)[-1]==expected else None
            return dict(env) if value[0]=='literal' and value[1].strip('"')==expected else None
        if re.fullmatch(r'\$?[A-Za-z_]\w*|arg\[[0-9]+\]',expression):
            return self.merge(env,{expression.lstrip('$'):value})
        self.program.note('query','unmatched_binding_expression','No supported binding match for expression',expression)
        return None

    def expression(self,expression,env):
        expression=expression.lstrip('$')
        if expression in env:return self._binding_value(expression,env[expression])
        path=self.member_path(expression)
        if path and path[0] in env:
            base=self._binding_value(path[0],env[path[0]])
            if self._source_identity(base):
                # Only previously bound exact source fields can extend a raw
                # identity. Never search UF members or synthesize a pointee.
                raw=base[1]
                for field in path[1]:
                    matches={v[1]for v in env.values()if self._source_identity(v)and
                             v[1][0]=='field'and v[1][1]==raw and v[1][3]==field}
                    if len(matches)!=1:return None
                    raw=next(iter(matches))
                return ('source_identity',raw)
            for field in path[1]:
                matches={self.program.binding.resolve(t) for t in list(self.program.binding.parent)
                         if t[0]=='field' and t[3]==field and self.program.binding.resolve(t[1])==base}
                if len(matches)!=1:return None
                base=next(iter(matches))
            return base
        return None

    def select(self,selector,env=None,allowed_nodes=None):
        env=env or {};result=[];seen=set()
        kind=selector.kind
        if kind=='ordinary':
            if self._in_topology:return []
            from .typed_storage import ordinary_storage, matched_field
            out_matches=[]
            slot_var = selector.inner.inner.name.lstrip('$') if selector.inner.kind=='typed' else selector.inner.name.lstrip('$')
            for match in self.select(selector.inner,env,allowed_nodes):
                node_obj=self.program.nodes[match.node]
                nf = str(node_obj.data.get('file') or '').replace('\\', '/')
                if re.search(r'(?:^|/)(?:arch/[^/]+/include/asm/|include/asm-generic/|include/linux/(?:atomic|refcount|spinlock|rwlock|qrwlock|qspinlock|mutex|rwsem|seqlock|rcu|completion|wait|bitops|llist|list)|usr/include/.*/bits/(?:atomic|std_mutex|unique_lock|stl_tree|stl_hashtable|hashtable)|storage/innobase/include/(?:ib0mutex|ut0rnd|ut0crc32)|mfbt/(?:Atomics|Assertions))', nf):
                    continue
                ncode = str(node_obj.data.get('code') or '')
                if 'READ_ONCE' in ncode or 'WRITE_ONCE' in ncode:
                    continue
                if not ordinary_storage(self.program,node_obj,match): continue
                finfo=matched_field(self.program,node_obj,match)
                if '.' not in slot_var and '->' not in slot_var:
                    b2=dict(match.bindings)
                    if finfo is not None:
                        b2['#slot-field:' + slot_var] = ('field', finfo['canonical_id'])
                        # Bind slot_var to the HOST OBJECT owning this field (not the loaded pointer value inside the field!)
                        cur = match.source_storage if match.source_storage is not None else node_obj.resource
                        if self._source_identity(cur):
                            raw_c = cur[1]
                            while isinstance(raw_c, tuple) and raw_c and raw_c[0] == 'index':
                                raw_c = raw_c[1]
                            if isinstance(raw_c, tuple) and len(raw_c) >= 2 and raw_c[0] == 'field':
                                b2[slot_var] = ('source_identity', raw_c[1])
                        else:
                            while isinstance(cur, tuple) and cur and cur[0] == 'index':
                                cur = cur[1]
                            if isinstance(cur, tuple) and len(cur) >= 2 and cur[0] == 'field':
                                b2[slot_var] = self.program.binding.resolve(cur[1])
                    else:
                        res = match.source_storage if match.source_storage is not None else node_obj.resource
                        if isinstance(res, tuple) and len(res) >= 2 and res[0] == 'global':
                            b2['#slot-field:' + slot_var] = ('global', res[1])
                    out_matches.append(Match(match.node, b2, match.source_storage, match.source_variant))
                elif slot_var.endswith('.*') and finfo is not None:
                    base_var = slot_var[:-2]
                    b2 = dict(match.bindings)
                    b2['#slot-field:' + base_var] = ('field', finfo['canonical_id'])
                    out_matches.append(Match(match.node, b2, match.source_storage, match.source_variant))
                else:
                    out_matches.append(match)
            return out_matches
        if kind=='typed':
            # This E filter cannot establish new topology or must guarantees.
            if self._in_topology:return []
            from .typed_storage import accepts
            return [match for match in self.select(selector.inner,env,allowed_nodes)
                    if accepts(self.program,self.program.nodes[match.node],selector,match)]
        if kind in('lock_acquire','lock_request'):
            cycles=self.blocking_cycle_consumer()
            for node,domain in (cycles.acquisitions()if kind=='lock_acquire'else cycles.requests()):
                if allowed_nodes is not None and node not in allowed_nodes:continue
                bindings=self.bind(selector.name,domain,env)
                if bindings is not None:result.append(Match(node,bindings))
            return result
        if kind=='assignment':
            for node in sorted(self.program.nodes.values(),key=lambda n:n.id):
                if node.kind!='assign' or (allowed_nodes is not None and node.id not in allowed_nodes):continue
                if 'value' not in node.data or node.resource is None:continue
                expression=selector.args[0]
                member=self.member_path(expression)
                if member and node.resource[0]=='field':
                    if node.resource[3]!=member[1][-1]:continue
                    prefix=member[0]+'.'+'.'.join(member[1][:-1]) if len(member[1])>1 else member[0]
                    bindings=self.bind(prefix,node.resource[1],env)
                else:bindings=self.bind(expression,node.resource,env)
                if bindings is None:continue
                value=self.program.value(node.data['value'],node.data.get('value_environment',{}),node.activation)
                bindings=self.bind(selector.args[1],value,bindings)
                if bindings is not None:result.append(Match(node.id,bindings))
            return result
        if kind=='switch_case':
            explicit_default=selector.args[0]=='"default"'
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if node.kind!='switch_case' or (allowed_nodes is not None and node.id not in allowed_nodes):continue
                if node.data.get('default'):
                    # Default is an exported arm, not a case value. Only this
                    # explicit spelling opts in; wildcard/enum cases stay as before.
                    if not explicit_default or not node.args:continue
                    bindings=self.bind(selector.args[1],node.args[0],env)
                else:
                    if explicit_default:continue
                    bindings=self.bind(selector.args[0],node.resource,env)
                    if bindings is not None:bindings=self.bind(selector.args[1],node.args[0],bindings)
                if bindings is not None:result.append(Match(node.id,bindings))
            return result
        if kind=='destroy':
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if node.kind!='release' or (allowed_nodes is not None and node.id not in allowed_nodes):continue
                # A delete/free operand denotes the loaded runtime object,
                # not the typed pointer-value record or its storage slot.
                target=self.program.runtime_value(node.data['target'],node.data['value_environment'],node.activation)
                bindings=self.bind(selector.name,target,env)
                if bindings is not None:result.append(Match(node.id,bindings))
            return result
        if kind=='result':
            for match in self.select(selector.inner,env,allowed_nodes):
                node=self.program.nodes[match.node]
                raw=node.data.get('result')
                if not raw:
                    self.program.note('query','missing_call_result','Selected call lacks an exported result',node.id);continue
                value=self.program.value(raw,node.data['value_environment'],node.activation)
                bindings=self.bind(selector.args[0],value,match.bindings)
                if bindings is not None:result.append(Match(node.id,bindings,match.source_storage,match.source_variant))
            return result
        if kind in ('condition','conjunct','initializer'):
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if allowed_nodes is not None and node.id not in allowed_nodes:continue
                if kind in ('condition','conjunct'):
                    condition=node.data.get('condition')
                    if node.kind!='branch' or not condition:continue
                    conditions=[]
                    def conjuncts(value):
                        conditions.append(value)
                        if kind=='conjunct' and value.get('operator')=='&&':
                            conjuncts(value['left']);conjuncts(value['right'])
                    conjuncts(condition)
                    expressions=selector.args[1:]
                    pairs=[]
                    for item in conditions:
                        operator=json.loads(selector.args[0])
                        if operator=='truthy' and 'operator' not in item:
                            operands=[item]
                        else:
                            if item.get('operator')!=operator:continue
                            operands=[item['left'],item['right']] if item.get('kind')=='binary_condition' else [item['operand']]
                        if len(expressions)!=len(operands):continue
                        pairs.append([self.program.value(value,node.data['value_environment'],node.activation) for value in operands])
                else:
                    if node.kind!='declare':continue
                    expressions=selector.args
                    pairs=[[self.program.value(binding[key],node.data['value_environment'],node.activation) for key in ('target','value')]
                           for binding in node.data.get('bindings',[]) if binding.get('value',{}).get('kind') not in ('none','unknown')]
                for values in pairs:
                    bindings=dict(env)
                    for expression,value in zip(expressions,values):
                        bindings=self.bind(expression,value,bindings)
                        if bindings is None:break
                    if bindings is not None:result.append(Match(node.id,bindings))
            return result
        if kind in ('call','post'):
            call=selector.inner if kind=='post' else selector
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if allowed_nodes is not None and node.id not in allowed_nodes:continue
                if node.kind!=('post' if kind=='post' else 'call'):continue
                if call.name.startswith('c:')and not call.name.startswith('c::')and '@'in call.name:
                    if node.data.get('callee')!=call.name:continue
                elif not function_matches(node.data.get('callee_name',''),call.name):continue
                operands=[];guarded=[]
                if node.receiver is not None:
                    operands.append(list(dict.fromkeys([node.receiver]+([] if self._in_topology else node.data.get('source_receiver_locations',[])))))
                    guarded.append(self._guarded_options(node,'source_guarded_receivers'))
                additions={} if self._in_topology else node.data.get('source_argument_locations',{})
                pointer_values={}if self._in_topology else node.data.get('source_pointer_argument_values',{})
                operands.extend(list(dict.fromkeys([value]+additions.get(index,[])+pointer_values.get(index,[]))) for index,value in enumerate(node.args))
                guarded.extend(self._guarded_options(node,'source_guarded_arguments',index)for index in range(len(node.args)))
                if call.args and len(operands)!=len(call.args):continue
                guarded=[options if index<len(call.args)and call.args[index]!='_'else []
                         for index,options in enumerate(guarded)]
                for args in product(*operands):
                    bindings=dict(env)
                    for expression,value in zip(call.args,args):
                        bindings=self.bind(expression,value,bindings)
                        if bindings is None:break
                    if bindings is not None:
                        key=(node.id,tuple(sorted(bindings.items())))
                        if key not in seen:seen.add(key);result.append(Match(node.id,bindings))
                for chosen in self._guarded_products(operands,guarded):
                    bindings=dict(env)
                    for _,conditions in chosen:
                        bindings=self.merge(bindings,conditions)
                        if bindings is None:break
                    if bindings is None:continue
                    for expression,(value,_)in zip(call.args,chosen):
                        bindings=self.bind(expression,value,bindings)
                        if bindings is None:break
                    if bindings is not None:
                        key=(node.id,tuple(sorted(bindings.items())))
                        if key not in seen:seen.add(key);result.append(Match(node.id,bindings,source_variant=True))
            return result
        if kind in ('entry','exit'):
            expression=selector.name
            def arguments(node,bindings):
                if bindings is None or not selector.args:return bindings
                activation=self.program.activations.get(node.activation,{})
                values=activation.get('env',{})
                expressions=list(selector.args)
                # Boundary selectors name explicit formal parameters. An
                # optional this: prefix selects the implicit C++ receiver;
                # an unknown placeholder is never mistaken for arg[0].
                if expressions[0].startswith('this:'):
                    bindings=self.bind(expressions.pop(0)[5:],values.get('this'),bindings)
                    if bindings is None:return None
                args=list(values.get('args',[]))
                if len(args)!=len(expressions):return None
                for expression,value in zip(expressions,args):
                    bindings=self.bind(expression,value,bindings)
                    if bindings is None:break
                return bindings
            member=re.fullmatch(r'\$?([A-Za-z_]\w*)(?:->|\.)(?:function|callback|handler)',expression)
            if member:
                key=member.group(1)
                for domain,infos in self.registry.items():
                    bindings=self.merge(env,{key:domain})
                    if bindings is None:continue
                    for info in infos:
                        if allowed_nodes is not None and info[kind] not in allowed_nodes:continue
                        bound=arguments(self.program.nodes[info[kind]],dict(bindings))
                        if bound is not None:result.append(Match(info[kind],bound))
                return result
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if allowed_nodes is not None and node.id not in allowed_nodes:continue
                if node.kind!=kind:continue
                bindings=None
                if expression.startswith('"'):
                    if function_matches(node.data.get('callee_name',node.function),json.loads(expression)):
                        bindings=dict(env)
                elif expression.startswith('$'):
                    value=('function',node.data['function_id'])
                    bindings=self.bind(expression,value,env)
                elif function_matches(node.function,expression):bindings=dict(env)
                bindings=arguments(node,bindings)
                if bindings is not None:result.append(Match(node.id,bindings))
            return result
        if kind in ('load','store'):
            for node in sorted(self.program.nodes.values(),key=lambda n:n.id):
                if allowed_nodes is not None and node.id not in allowed_nodes:continue
                if node.data.get('resource',{}).get('kind')!='deref' or node.data.get('mode') not in (('read','readwrite') if kind=='load' else ('write','readwrite')):continue
                if node.resource is None:continue
                for resource in dict.fromkeys([node.resource]+([] if self._in_topology else node.data.get('source_storage_locations',[]))):
                    bindings=self.bind(selector.name,resource,env)
                    source=resource if resource!=node.resource or node.data.get('source_consumption') else None
                    if bindings is not None:result.append(Match(node.id,bindings,source))
                for resource,conditions in self._guarded_options(node,'source_guarded_storage'):
                    bindings=self.merge(env,conditions)
                    bindings=self.bind(selector.name,resource,bindings)if bindings is not None else None
                    if bindings is not None:result.append(Match(node.id,bindings,resource[1],True))
            return result
        if kind in ('access','read','write'):
            for node in sorted(list(self.program.nodes.values()),key=lambda n:n.id):
                if allowed_nodes is not None and node.id not in allowed_nodes:continue
                if node.kind not in ('access','assign') or node.resource is None:continue
                if kind!='access' and node.data.get('mode','read') not in (kind,'readwrite'):continue
                # A direct scalar/local slot is not a member access. In
                # particular an unknown scalar argument cannot invalidate an
                # unrelated field selector. C++ references may denote fields.
                raw=node.data.get('resource',{})
                if self.member_path(selector.name):
                    if raw.get('kind') in ('decl','param') and '&' not in raw.get('type',''):continue
                member=self.member_path(selector.name)
                for resource in dict.fromkeys([node.resource]+([] if self._in_topology else node.data.get('source_storage_locations',[]))):
                    if member and member[1] == ['*']:
                        nf = str(node.data.get('file') or '').replace('\\', '/')
                        if re.search(r'(?:^|/)(?:arch/[^/]+/include/asm/|include/asm-generic/|include/linux/(?:atomic|refcount|spinlock|rwlock|qrwlock|qspinlock|mutex|rwsem|seqlock|rcu|completion|wait|bitops|llist|list)|usr/include/.*/bits/(?:atomic|std_mutex|unique_lock|stl_tree|stl_hashtable|hashtable)|storage/innobase/include/(?:ib0mutex|ut0rnd|ut0crc32)|mfbt/(?:Atomics|Assertions))', nf):
                            continue
                        raw_res = resource[1] if self._source_identity(resource) else resource
                        if raw_res[0] != 'field': continue
                        owners = self._iter_wildcard_owners(raw_res, source_mode=self._source_identity(resource))
                        cand_bindings = [self.bind(member[0], ('source_identity', ow) if self._source_identity(resource) else ow, env) for ow in owners]
                    elif member and resource[0]=='field':
                        if member[1][-1]!='*' and resource[3]!=member[1][-1]:continue
                        prefix=member[0]+'.'+'.'.join(member[1][:-1]) if len(member[1])>1 else member[0]
                        cand_bindings=[self.bind(prefix,resource[1],env)]
                    else:
                        cand_bindings=[self.bind(selector.name,resource,env)]
                    for bindings in cand_bindings:
                        if bindings is not None:
                            source=resource if resource!=node.resource or node.data.get('source_consumption') else None
                            key=(node.id,tuple(sorted(bindings.items())),source)
                            if key not in seen:seen.add(key);result.append(Match(node.id,bindings,source))
                for resource,conditions in self._guarded_options(node,'source_guarded_storage'):
                    if member and resource[0]=='field'and member[1][-1]!='*'and resource[3]!=member[1][-1]:continue
                    bindings=self.merge(env,conditions)
                    if bindings is not None:bindings=self.bind(selector.name,resource,bindings)
                    if bindings is not None:result.append(Match(node.id,bindings,resource[1],True))
            return result
        self.program.note('query','unsupported_selector','Selector has no implemented matches',kind)
        return []

    def functions_for(self,expression,env):
        value=self.expression(expression,env)
        if value is not None:
            candidates=[t[1] for t in list(self.program.binding.parent) if t[0]=='function' and self.program.binding.resolve(t)==value]
            if value[0]=='function':candidates.append(value[1])
            return sorted(set(candidates))
        if expression.startswith('"'):
            name=json.loads(expression)
            return [key for key,f in self.program.functions.items() if function_matches(f['name'],name)]
        return []

    def primary_delivery_eligible(self,primitive,trigger,function):
        """Budget provenance only: replay one selector over saved old edges.

        No query/value/resource/alias result is changed. Failure selects the
        incremental quota, never rejects an otherwise valid may-delivery.
        """
        p=self.program;node=p.nodes[trigger.node]
        if node.activation in p.incremental_activations or function not in p.primary_function_ids:return False
        if p.primary_budget_binding is p.binding:return True
        from dataclasses import replace
        binding=p.binding;probe=p._primary_budget_probe
        try:
            p.binding=p.primary_budget_binding;p._primary_budget_probe=True
            env=node.data.get('value_environment') or p.activations.get(node.activation,{}).get('env',{})
            # Original expressions, not C-recovered stored argument snapshots.
            args=[p.value(raw,env,node.activation) for raw in node.data.get('args',[])]
            receiver=p.value(node.data['receiver'],env,node.activation) if 'receiver' in node.data else node.receiver
            resource=p.value(node.data['resource'],env,node.activation) if 'resource' in node.data else node.resource
            p.nodes[node.id]=replace(node,args=args,receiver=receiver,resource=resource)
            for old in self.select(primitive.fields['trigger'],allowed_nodes={node.id}):
                target=primitive.fields['target']
                if primitive.kind=='Dispatch':
                    match=re.fullmatch(r'\$?([A-Za-z_]\w*)(?:->|\.)function',target.name)
                    value=self.expression(match.group(1),old.bindings) if match else None
                    candidates=[info for term,info in p.primary_budget_callables.items() if value is not None and p.binding.resolve(term)==value]
                    if any(info['function']==function and len(info.get('args',[]))==len(p.functions[function].get('parameters',[])) for info in candidates):return True
                elif function in self.functions_for(target.name,old.bindings):return True
            return False
        finally:
            p.nodes[node.id]=node;p.binding=binding;p._primary_budget_probe=probe

    def domain(self,primitive,env):
        expression=primitive.fields.get('data_flow')
        if expression:
            if expression.startswith('"'):return ('domain',json.loads(expression))
            value=self.expression(expression,env)
            if value is None:
                self.program.note('topology','unmatched_data_flow','No bound topology data_flow',expression);return None
            return value
        selector=primitive.fields.get('target') or primitive.fields.get('source')
        if selector:
            match=re.match(r'\$?([A-Za-z_]\w*)(?:->|\.)',selector.name)
            if match and match.group(1) in env:return self.program.binding.resolve(env[match.group(1)])
        if len(env)==1:return self.program.binding.resolve(next(iter(env.values())))
        self.program.note('topology','unmatched_domain','No unambiguous topology binding key');return None

    def augment(self):
        # Extra source candidates feed symptoms. They must not replace an old
        # lock domain or create ambiguous acquire/release safety guarantees.
        self._in_topology=True
        primitives=[p for values in self.spec.topologies.values() for p in values]
        seen=set();new=True
        while new:
            new=False
            before_nodes=len(self.program.nodes)
            self.program.resolve_calls(final=False)
            if len(self.program.nodes)>before_nodes:new=True
            for number,primitive in enumerate(primitives):
                if primitive.kind not in ('Fork','Dispatch'):continue
                target=primitive.fields['target']
                if target.kind!='entry':raise ValueError('Fork target must be entry')
                for trigger in self.select(primitive.fields['trigger']):
                    identity=(number,trigger.node)
                    if identity in seen:continue
                    seen.add(identity)
                    callback=None
                    if primitive.kind=='Dispatch':
                        key=re.fullmatch(r'\$?([A-Za-z_]\w*)(?:->|\.)function',target.name)
                        value=self.expression(key.group(1),trigger.bindings) if key else None
                        callback=self.program.context_recovery.callable(value) if value is not None else None
                        if callback is None:
                            self.program.note('topology','unmatched_dispatch_target','Dispatch target unavailable; no spawn edge added',trigger.node);continue
                        functions=[callback['function']]
                    else:functions=self.functions_for(target.name,trigger.bindings)
                    if not functions:
                        self.program.note('topology','unmatched_fork_target','Fork target has no available function match',trigger.node);continue
                    canonical=[self.program.functions[f].get('canonical_id',f) for f in functions]
                    if len(set(canonical))!=len(canonical):
                        self.program.note('topology','ambiguous_fork_target','Fork target differs across compiler units; no guessed target added',trigger.node);continue
                    domain=self.domain(primitive,trigger.bindings)
                    if domain is None:continue
                    call=self.program.nodes[trigger.node]
                    for function in functions:
                        if self.program.context_recovery.reconcile_task_model(trigger.node,function,domain):continue
                        incremental_delivery=not self.primary_delivery_eligible(primitive,trigger,function)
                        primary_contexts=sum(1 for c in self.program.contexts.values() if c.get('activation') not in self.program.incremental_activations)
                        incremental_contexts=len(self.program.contexts)-primary_contexts
                        if incremental_delivery and incremental_contexts>=self.program.max_incremental_contexts:
                            self.program.note('topology','incremental_spawn_expansion_limit','Additional source delivery omitted; original primary actors and continuation retained',trigger.node);continue
                        if not incremental_delivery and primary_contexts>=128:
                            self.program.note('topology','spawn_expansion_limit','Additional spawn omitted; existing graph retained',trigger.node)
                            if self.program.primary_budget_binding is self.program.binding:break
                            continue
                        context='thread-'+hashlib.sha256((trigger.node+function).encode()).hexdigest()[:16]
                        # Callback payload is the placeholder convention $arg; no
                        # hardcoded pthread/timer name or target function in engine.
                        payload=trigger.bindings.get('arg',('unknown',context,'payload'))
                        call_env={'args':[payload]}
                        if primitive.kind=='Fork' and target.args:
                            expressions=list(target.args);call_env={'args':[]}
                            def argument(expression,index):
                                value=self.expression(expression,trigger.bindings) if expression!='_' else None
                                if value is None:
                                    self.program.note('topology','unmatched_fork_argument','Unknown callback argument retained locally without guessing an object',trigger.node+':'+expression)
                                    value=('unknown',context,'target-argument-'+str(index))
                                return value
                            if expressions[0].startswith('this:'):
                                call_env['this']=argument(expressions.pop(0)[5:],'receiver')
                            if len(expressions)!=len(self.program.functions[function]['parameters']):
                                self.program.note('topology','unmatched_fork_arity','Explicit callback argument recipe has wrong arity; other facts retained',trigger.node);continue
                            call_env['args']=[argument(expression,index) for index,expression in enumerate(expressions)]
                        if primitive.kind=='Dispatch':
                            if len(callback['args'])!=len(self.program.functions[function]['parameters']):
                                self.program.note('topology','unmatched_dispatch_arguments','Callable argument list not resolved',trigger.node);continue
                            call_env=self.program.context_recovery.call_env(callback,
                                [self.program.binding.resolve(v) for v in callback['args']])
                            if call_env.get('this') is not None:call_env['this']=self.program.binding.resolve(call_env['this'])
                            if target.args:
                                self.program.note('topology','unmatched_dispatch_parameter_recipe','Dispatch uses compiler-bound callable arguments; explicit Fork recipes are not applied to it',trigger.node);continue
                            self.program.context_executors[context]=self.program.binding.resolve(domain)
                        call_env['_translation_unit']=call.data.get('value_environment',{}).get('_translation_unit')
                        if incremental_delivery:call_env['_incremental']=True
                        if call.data.get('value_environment',{}).get('_activation_choices'):call_env['_activation_choices']=dict(call.data['value_environment']['_activation_choices'])
                        if hasattr(self.program,'source_task_environment'):
                            call_env=self.program.source_task_environment(call_env,trigger.node)
                        info=self.program.instantiate(function,context,context,call_env)
                        if info is None:continue
                        info['spawn_site']=trigger.node
                        if trigger.node in self.program.context_recovery.conflicting_submissions:
                            info['completion_unknown']=True;self.program.context_executors.pop(context,None)
                        self.program.contexts[context]=info
                        if call.context in self.program.context_choices:self.program.context_choices[context]=dict(self.program.context_choices[call.context])
                        self.registry[domain].append(info)
                        self.program.edge(trigger.node,info['entry'],'spawn',domain)
                        new=True
        self.program.resolve_calls(final=True)
        if self.program.analysis_options.get('local_pointer'):
            from .source_consumption import SourceConsumption
            if not hasattr(self.program,'source_consumption'):
                self.program.source_consumption=SourceConsumption(self.program)
            self.program.source_consumption.refresh()
        for primitive in primitives:
            if primitive.kind=='Join':
                source=primitive.fields['source']
                if source.kind!='exit':raise ValueError('Join source must be exit')
                for trigger in self.select(primitive.fields['trigger']):
                    domain=self.domain(primitive,trigger.bindings)
                    if domain is None:continue
                    exits={match.node for match in self.select(source,trigger.bindings)}
                    if not exits:
                        self.program.note('topology','unmatched_join_source','No matching Join exit; no edge added',trigger.node);continue
                    for info in self.registry.get(domain,[]):
                        if info['exit'] not in exits:continue
                        if info.get('completion_unknown'):continue
                        if any(t.get('ambiguous_model') and t['context']==info.get('context') for t in self.program.context_recovery.tasks.values()):continue
                        post=self.program.nodes[trigger.node].post
                        if not post:
                            self.program.note('topology','missing_join_post','Join trigger lacks a return point',trigger.node);continue
                        self.program.edge(info['exit'],post,'join',domain)
            elif primitive.kind=='Ordering':
                for left in self.select(primitive.fields['pre']):
                    for right in self.select(primitive.fields['post'],left.bindings):
                        self.program.edge(left.node,right.node,'ordering')
            elif primitive.kind=='Protection':
                handle_expression=primitive.fields.get('handle_flow')
                handles=defaultdict(set);operations=[]
                for match in self.select(primitive.fields['pre']):
                    handle=self.expression(handle_expression,match.bindings) if handle_expression else None
                    domain=self.domain(primitive,match.bindings)
                    if domain is None or (handle_expression and handle is None):
                        self.program.note('topology','unmatched_protection_binding','Protection acquisition lacks an object/handle',match.node);continue
                    if handle_expression:handles[handle].add(domain)
                    operations.append(('acquire',match,domain,handle))
                for match in self.select(primitive.fields['post']):
                    handle=self.expression(handle_expression,match.bindings) if handle_expression else None
                    if handle_expression:
                        domains=handles.get(handle,set())
                        domain=next(iter(domains)) if len(domains)==1 else None
                    else:domain=self.domain(primitive,match.bindings)
                    if domain is None:
                        self.program.note('topology','unmatched_protection_binding','Protection release lacks a unique object/handle',match.node);continue
                    operations.append(('release',match,domain,handle))
                for role,match,domain,handle in operations:
                    if handle_expression and len(handles[handle])!=1:
                        self.program.note('topology','ambiguous_protection_handle','Guard-to-mutex alternatives are not equated',match.node);continue
                    call=self.program.nodes[match.node];target=call.post if role=='acquire' else call.id
                    if not target:
                        self.program.note('topology','missing_protection_post','Protection call lacks its return point',match.node);continue
                    if primitive.fields.get('mode'):domain=('lock_mode',domain,json.loads(primitive.fields['mode']))
                    effect=(role,domain)
                    conflicts=getattr(self,'conflicting_lock_points',set())
                    if target in conflicts:continue
                    if target in self.program.lock_effects and self.program.lock_effects[target]!=effect:
                        conflicts.add(target);self.conflicting_lock_points=conflicts;self.program.lock_effects.pop(target,None)
                        self.program.note('topology','conflicting_protection_effects','Incompatible effects omitted at this graph point',target);continue
                    self.program.lock_effects[target]=effect
        self._in_topology=False
        return self.program.compute_locks()

    def event_matches(self,name,stack=()):
        if name in self.matches:return self.matches[name]
        if name in stack:
            self.program.note('query','cyclic_within','Cyclic within has no concrete scope',name);return []
        event=self.pattern.events[name]
        eligible=None
        if event.within:
            boundaries=self.event_matches(event.within,stack+(name,))
            eligible={}
            # Establish the lexical/interprocedural scope before resolving
            # bindings. Unknown values outside that scope cannot invalidate a
            # rule for a different module; unknown values only omit that match.
            for boundary in boundaries:
                start=self.program.nodes[boundary.node]
                if start.id not in self.scope_cache:
                    visited=set();todo=[start.id]
                    while todo:
                        identity=todo.pop()
                        if identity in visited:continue
                        visited.add(identity)
                        todo.extend(target for _,target,edge,_ in self.program.successors[identity] if edge not in ('spawn','join','ordering') and self.program.nodes[target].context==start.context)
                    self.scope_cache[start.id]=visited
                for identity in self.scope_cache[start.id]:
                    node=self.program.nodes[identity]
                    if node.activation==start.activation or node.activation.startswith(start.activation+'/'):eligible.setdefault(identity,[]).append(boundary)
        matches=[m for selector in event.selectors for m in self.select(selector,allowed_nodes=eligible)]
        if eligible is not None:
            filtered=[]
            for match in matches:
                for boundary in eligible[match.node]:
                    env=self.merge(match.bindings,boundary.bindings)
                    if env is not None:filtered.append(Match(match.node,env,match.source_storage,match.source_variant or boundary.source_variant))
            matches=filtered
        unique={}
        for m in sorted(matches,key=lambda match:match.source_variant):
            # A redundant exact row must not demote an old witness into the
            # incremental budget, including an empty-condition within match.
            storage=m.source_storage
            if storage==self.program.nodes[m.node].resource:storage=None
            key=(m.node,storage,tuple(sorted((k,term_text(v[1]if self._source_identity(v)else self._binding_value(k,v)))for k,v in m.bindings.items())))
            unique.setdefault(key,m)
        self.matches[name]=list(unique.values())
        return self.matches[name]

    def covers(self,action,guard,env):
        a=self.program.nodes[action.node];g=self.program.nodes[guard.node]
        if a.context!=g.context or not g.post:return False
        effect=self.program.lock_effects.get(g.post)
        return bool(effect and effect[0]=='acquire' and effect[1] in self.program.held_in.get(a.id,set())
                    and self.program.reachable(g.post,a.id,local=True))

    def continuous_exclusion(self,first,last,other):
        """One known lock domain excludes other across every local first→last path.

        Consume existing must-held facts, including declared caller capabilities;
        do not synthesize acquisitions, ordering, ownership, or heap identity.
        Mere endpoint exclusion is insufficient after an unlock/relock gap.
        """
        p=self.program
        if p.nodes[first].context!=p.nodes[last].context or p.nodes[other].context==p.nodes[first].context:return False
        context=p.nodes[first].context
        local_kinds={'cfg','call','return','declared_sequence'}
        forward=set();todo=[first]
        while todo:
            node=todo.pop()
            if node in forward:continue
            forward.add(node)
            todo.extend(target for _,target,kind,_ in p.successors[node]
                        if kind in local_kinds and p.nodes[target].context==context)
        if last not in forward:return False
        interval=set();todo=[last]
        while todo:
            node=todo.pop()
            if node in interval:continue
            interval.add(node)
            todo.extend(source for source,_,kind,_ in p.predecessors[node]
                        if kind in local_kinds and source in forward)
        # A static last node may execute again. Include cycles through it;
        # backward reachability removes only truly final linear suffixes.
        last_repeats=any(kind in local_kinds and target in interval
                         for _,target,kind,_ in p.successors[last])
        def modes(state,node):
            result=defaultdict(set)
            for cap in state.get(node,set()):
                domain,mode=(cap[1],cap[2]) if cap[0]=='lock_mode' else (cap,'exclusive')
                if mode in ('shared','exclusive'):result[p.binding.resolve(domain)].add(mode)
            return result
        foreign=modes(p.held_in,other)
        def conflicts(state,node,domain,foreign_mode):
            return any(mode=='exclusive' or foreign_mode=='exclusive'
                       for mode in modes(state,node).get(domain,set()))
        for domain,foreign_modes in foreign.items():
            for foreign_mode in foreign_modes:
                if all(conflicts(p.held_in,node,domain,foreign_mode)
                       and (node==last and not last_repeats or conflicts(p.held_out,node,domain,foreign_mode))
                       for node in interval):return True
        return False

    def relation(self,name,events,env):
        try:return self._relation(name,events,env)
        except IncompleteModel as exc:
            self.program.note('query','unmatched_relation',str(exc),name);return False

    def _relation(self,name,events,env):
        nodes=[self.program.nodes[m.node] for m in events]
        if name=='lock_wait_cycle':
            consumer=self.blocking_cycle_consumer();matched=consumer.cycle(*events)
            if matched:
                if not hasattr(self,'_cycle_proofs'):self._cycle_proofs={}
                self._cycle_proofs[tuple(m.node for m in events)]=consumer.last_evidence
            return matched
        if name=='continuous_exclusion':return self.continuous_exclusion(*(node.id for node in nodes))
        if name=='overlapping_storage':
            regions=[]
            for event,node in zip(events,nodes):
                if node.resource is None:raise IncompleteModel('Storage overlap requires actual access resources')
                raw=node.data.get('resource',{})
                if event.source_storage is not None:
                    owner,offset,size=self.program.storage_region(event.source_storage)
                    if raw.get('kind')=='deref':
                        width=node.data.get('memory_access_width_bits')
                        if not isinstance(width,int) or isinstance(width,bool) or width<=0 or width>size:
                            raise IncompleteModel('Source dereference needs a positive compiler width within the proved storage extent')
                        size=width
                elif raw.get('kind')=='deref':
                    width=node.data.get('memory_access_width_bits')
                    if width is None:raise IncompleteModel('Dereference storage needs a compiler access width')
                    value_env=node.data.get('value_environment',{})
                    fact=self.program.physical_argument(raw.get('base',{}),value_env,node.activation)
                    if fact is None:raise IncompleteModel('Dereference address provenance is incomplete: '+raw.get('base',{}).get('kind','unknown'))
                    mode,address=fact
                    if mode=='object':owner,offset,size=self.program.storage_region(address,object_size_bits=width)
                    else:
                        owner,offset,bound=self.program.storage_region(address)
                        if width>bound:raise IncompleteModel('Dereference extent exceeds its compiler-backed field location')
                        size=width
                else:owner,offset,size=self.program.storage_region(node.resource)
                regions.append((owner,offset,size))
                node.data['storage_region_evidence']={'owner':term_text(owner),'offset_bits':offset,'size_bits':size,'basis':'compiler field layout and existing owner bindings'}
            (a,x,n),(b,y,m)=regions
            return a==b and max(x,y)<min(x+n,y+m)
        if name=='exists':return True
        if name=='same_activation':return nodes[0].activation==nodes[1].activation
        if name in ('dominates','true_controls','waits_until_false','rechecks'):
            left,right=nodes
            if left.activation!=right.activation:return False
            def reaches(start,end,avoid=None):
                todo=[start];seen=set()
                while todo:
                    current=todo.pop()
                    if current==avoid:continue
                    if current==end:return True
                    if current in seen:continue
                    seen.add(current)
                    todo.extend(target for _,target,edge,_ in self.program.successors[current]
                                if edge in ('cfg','call','return') and self.program.nodes[target].context==left.context)
                return False
            start=self.program.activations[right.activation]['entry']
            if name=='dominates':return reaches(start,right.id) and not reaches(start,right.id,left.id)
            targets=left.data.get('branch_targets',[])
            if left.kind!='branch' or len(targets)!=2 or None in targets:return False
            true_node=left.activation+'/block'+str(targets[0]);false_node=left.activation+'/block'+str(targets[1])
            if name=='true_controls':
                return reaches(true_node,right.id,left.id) and not reaches(false_node,right.id,left.id) and not reaches(start,right.id,left.id)
            if name=='rechecks':
                return reaches(true_node,right.id) and reaches(right.id,left.id) and not reaches(true_node,left.id,right.id)
            return (reaches(false_node,right.id,left.id) and not reaches(true_node,right.id,left.id)
                    and reaches(true_node,left.id) and not reaches(start,right.id,left.id))
        if name=='false_continues':
            branch,action=nodes
            targets=branch.data.get('branch_targets',[])
            if branch.kind!='branch' or branch.activation!=action.activation or len(targets)!=2 or None in targets:return False
            true_node=branch.activation+'/block'+str(targets[0]);false_node=branch.activation+'/block'+str(targets[1])
            if not self.program.reachable(false_node,action.id,local=True):return False
            if self.program.reachable(true_node,action.id,local=True):return False
            # The comparison must dominate the action in this activation.
            start=self.program.activations[action.activation]['entry'];todo=[start];seen={branch.id}
            while todo:
                current=todo.pop()
                if current==action.id:return False
                if current in seen:continue
                seen.add(current)
                todo.extend(target for _,target,edge,_ in self.program.successors[current]
                            if edge in ('cfg','call','return') and self.program.nodes[target].context==action.context)
            return True
        if name=='both_after_last_ref_drop':
            a,b=nodes
            cache=getattr(self.program,'_act_refdrops_cache',None)
            if cache is None:
                cache={}
                for nd in self.program.nodes.values():
                    cname=str(nd.data.get('callee_name') or '')
                    if ('refcount_dec_and_' in cname or 'atomic_dec_and_' in cname) and nd.args:
                        cache.setdefault(nd.activation,[]).append((nd.id,self.program.binding.resolve(nd.args[0])))
                self.program._act_refdrops_cache=cache
            da=cache.get(a.activation,()); db=cache.get(b.activation,())
            if not da or not db:return False
            ra={rk for did,rk in da if did!=a.id and self.program.reachable(did,a.id,local=True)}
            if not ra:return False
            rb={rk for did,rk in db if did!=b.id and self.program.reachable(did,b.id,local=True)}
            return bool(ra & rb)
        if name=='happens_before':return self.program.reachable(nodes[0].id,nodes[1].id)
        if name=='ordered':return self.program.reachable(nodes[0].id,nodes[1].id,required='ordering')
        if name=='joined':return self.program.reachable(nodes[0].id,nodes[1].id,required='join')
        if name=='may_concurrent':
            a,b=nodes
            ac=self.program.context_choices.get(a.context,{});bc=self.program.context_choices.get(b.context,{})
            if any(ac[group]!=bc[group] for group in ac.keys() & bc.keys()):return False
            aa=self.program.activation_choices.get(a.activation,{});ba=self.program.activation_choices.get(b.activation,{})
            if any(aa[group]!=ba[group] for group in aa.keys() & ba.keys()):return False
            left=self.program.context_executors.get(a.context);right=self.program.context_executors.get(b.context)
            if left is not None and right is not None:
                left=self.program.binding.resolve(left);right=self.program.binding.resolve(right)
                serial={self.program.binding.resolve(d) for d in self.program.serialized_executor_domains}
                if left==right and left in serial:return False
            return a.context!=b.context and not self.program.reachable(a.id,b.id) and not self.program.reachable(b.id,a.id)
        if name=='mutually_excluded':
            def capabilities(node):
                return [(self.program.binding.resolve(t[1]),t[2]) if t[0]=='lock_mode' else (self.program.binding.resolve(t),'exclusive') for t in self.program.held_in.get(node.id,set())]
            return any(a==b and am in ('shared','exclusive') and bm in ('shared','exclusive') and 'exclusive' in (am,bm) for a,am in capabilities(nodes[0]) for b,bm in capabilities(nodes[1]))
        if name=='guarded_by':return self.covers(events[0],events[1],env)
        if name=='bracketed_by':
            action,lock,unlock=nodes
            if not self.covers(events[0],events[1],env) or action.context!=unlock.context:return False
            left=self.program.lock_effects.get(lock.post);right=self.program.lock_effects.get(unlock.id)
            return bool(left and right and left[1]==right[1] and right[0]=='release'
                        and self.program.reachable(action.id,unlock.id,local=True))
        if name=='not_between':
            # This relation quantifies its middle event at solve_atom(), keeping
            # a and c fixed under the same environment and candidate tuple.
            raise AssertionError('not_between has a scoped implementation')
        raise ValueError('Unknown relation '+name)

    def blocking_cycle_consumer(self):
        if not hasattr(self,'_blocking_cycles'):
            from .blocking_cycles import BlockingCycles
            models=getattr(self.program.context_recovery,'blocking_models',[])
            self._blocking_cycles=BlockingCycles(self.program,models)
        return self._blocking_cycles

    def candidates(self,name,env,tuple_):
        matches=[tuple_[name]] if name in tuple_ else self.event_matches(name)
        unknown=False
        for match in matches:
            combined=self.merge(env,match.bindings)
            if combined is None:continue
            if self._source_unknown(combined):unknown=True;continue
            yield match,combined
        if unknown:raise UnboundObjectConstraint('Mixed legacy/source identity lacks independent equality proof')

    def atom(self,formula,env,tuple_):
        name=formula.op
        if name in CONSTRAINTS:
            left=self.expression(formula.args[0],env);right=self.expression(formula.args[1],env)
            if left is None or right is None:
                self.program.note('query','unmatched_object_constraint','Constraint operands not bound',name)
                # In particular, NOT unknown must not become true merely
                # because this filter has no fully bound witness yet.
                raise UnboundObjectConstraint('Object constraint operands unavailable: '+name)
            source_left=self._source_identity(left);source_right=self._source_identity(right)
            if source_left!=source_right:
                raise UnboundObjectConstraint('Mixed source/legacy object constraint: '+name)
            if source_left:
                left,right=left[1],right[1]
                if name in ('contains','member_of'):
                    container,member=(left,right)if name=='contains'else(right,left)
                    if member[0]=='field'and member[1]==container:yield env,tuple_
                    return
            equal=left==right
            if name in ('same_obj','equal'):ok=equal
            elif name in ('not_same_obj','not_equal'):ok=not equal
            else:
                container,member=(left,right) if name=='contains' else (right,left)
                alternatives=[member]+[term for term in list(self.program.binding.parent)
                    if self.program.binding.resolve(term)==member]
                ok=any(term[0]=='field' and self.program.binding.resolve(term[1])==container
                       for term in alternatives)
            if ok:yield env,tuple_
            return
        if name=='not_between':
            first,middle,last=formula.args
            for a,env_a in self.candidates(first,env,tuple_):
                for c,env_c in self.candidates(last,env_a,tuple_):
                    if not self.program.reachable(a.node,c.node,local=True):continue
                    if any(self.program.reachable(a.node,b.node,local=True) and self.program.reachable(b.node,c.node,local=True)
                           for b,_ in self.candidates(middle,env_c,tuple_)):continue
                    assigned=dict(tuple_);assigned[first]=a;assigned[last]=c
                    yield env_c,assigned
            return
        def visit(index,current_env,assigned,matches):
            if index==len(formula.args):
                if name=='overlapping_storage'and any(m.source_variant for m in matches):
                    raise UnboundObjectConstraint('Exact-source overlap needs an independent physical region proof')
                try:matched=self.relation(name,matches,current_env)
                except IncompleteModel as exc:
                    self.program.note('query','unmatched_relation',str(exc),name);matched=False
                if matched:yield current_env,assigned
                return
            event=formula.args[index]
            for match,new_env in self.candidates(event,current_env,assigned):
                # Cheap candidate pruning for protection witnesses.
                if index==1 and name in ('guarded_by','bracketed_by') and not self.covers(matches[0],match,new_env):continue
                new_tuple=dict(assigned);new_tuple[event]=match
                yield from visit(index+1,new_env,new_tuple,matches+[match])
        yield from visit(0,env,tuple_,[])

    @staticmethod
    def conjuncts(formula):
        """Flatten only one AND scope; never lift out of OR or NOT."""
        if formula.op=='and':
            for child in formula.args:yield from Engine.conjuncts(child)
        else:yield formula

    def solve_conjunction(self,terms,env,tuple_):
        if not terms:
            yield env,tuple_;return
        positive=[i for i,term in enumerate(terms)
                  if term.op not in CONSTRAINTS and term.op not in ('not','not_between')]
        if not positive:
            # These are filters, not binding producers. Unknown is not true,
            # but a known false filter makes the entire conjunction false.
            # Checking every remaining filter also makes this result
            # independent of the order of NOT and unresolved constraints.
            unknown=None
            for term in terms:
                try:witness=next(self.solve(term,dict(env),dict(tuple_)),None)
                except UnboundObjectConstraint as exc:
                    unknown=exc;continue
                if witness is None:return
            if unknown is not None:raise unknown
            yield env,tuple_;return

        index=positive[0]
        rest=terms[:index]+terms[index+1:]
        unknown=None
        try:
            for next_env,next_tuple in self.solve(terms[index],env,tuple_):
                try:yield from self.solve_conjunction(rest,next_env,next_tuple)
                except UnboundObjectConstraint as exc:unknown=exc
        except UnboundObjectConstraint as exc:unknown=exc
        # One unavailable field/binding alternative must not hide a later
        # fully known witness. Retain uncertainty only after trying all the
        # known alternatives, so enclosing NOT cannot treat it as absence.
        if unknown is not None:raise unknown

    def solve(self,formula,env,tuple_):
        if formula.op=='not':
            # NOT EXISTS relative to the unchanged anchored candidate. An absent
            # event succeeds; one compatible satisfying witness defeats absence.
            witness=next(self.solve(formula.args[0],dict(env),dict(tuple_)),None)
            self.active_negations.append({'not_exists':witness is None,
                'witness':{name:self.describe(match) for name,match in sorted(witness[1].items())} if witness else None,
                'bindings':{k:term_text(self._binding_value(k,v)) for k,v in sorted(witness[0].items())} if witness else {}})
            if witness is None:yield env,tuple_
        elif formula.op=='or':
            unknown=None
            for child in formula.args:
                try:yield from self.solve(child,dict(env),dict(tuple_))
                except UnboundObjectConstraint as exc:unknown=exc
            # A known successful branch is yielded normally. If all its
            # solutions are rejected by an enclosing filter, the remaining
            # unknown branch still cannot justify NOT EXISTS.
            if unknown is not None:raise unknown
        elif formula.op=='and':
            unknown=None
            # Branch only at this positive Boolean scope. Existing DNF
            # enumeration does not enter NOT, so no inner witness escapes
            # and each alternative keeps an independent environment.
            for branch in self.branches(formula):
                terms=list(self.conjuncts(branch))
                # not_between has positive endpoints and a private absence
                # witness. Join all endpoints in this AND scope first, so
                # they can supply values to constraints, NOT, and another
                # interval's middle filter regardless of textual order.
                endpoints=[]
                for term in terms:
                    if term.op=='not_between':
                        for name in (term.args[0],term.args[2]):
                            if name not in endpoints:endpoints.append(name)
                terms=[Formula('exists',[name]) for name in endpoints]+terms
                try:yield from self.solve_conjunction(terms,dict(env),dict(tuple_))
                except UnboundObjectConstraint as exc:unknown=exc
            if unknown is not None:raise unknown
        else:yield from self.atom(formula,env,tuple_)

    @staticmethod
    def anchor_events(formula):
        concurrent=[];fallback=[];negative_fallback=[]
        def visit(node,negative=False):
            if node.op=='not':visit(node.args[0],not negative)
            elif node.op in ('and','or'):
                for child in node.args:visit(child,negative)
            elif node.op=='lock_wait_cycle'and not negative:concurrent.extend([node.args[1],node.args[3]])
            elif node.op=='may_concurrent' and not negative:concurrent.extend(node.args)
            elif node.op in ('guarded_by','bracketed_by'):
                (negative_fallback if negative else fallback).append(node.args[0])
            elif node.op=='not_between':
                (negative_fallback if negative else fallback).extend([node.args[0],node.args[2]])
            elif node.op in RELATIONS:
                if negative:negative_fallback.append(node.args[-1])
                else:fallback.extend(node.args)
        visit(formula)
        # Absence witnesses are local to NOT. When a positive execution core
        # exists, an absent validation/guard must not erase that entire core.
        # Preserve the historical action-root fallback for negative-only rules.
        return sorted(set(concurrent or fallback or negative_fallback))

    @staticmethod
    def branches(formula):
        """Lazily enumerate DNF so an expansion limit retains earlier branches."""
        if formula.op=='or':
            for child in formula.args:yield from Engine.branches(child)
        elif formula.op=='and':
            def combine(index,prefix):
                if index==len(formula.args):yield Formula('and',prefix);return
                for branch in Engine.branches(formula.args[index]):yield from combine(index+1,prefix+[branch])
            yield from combine(0,[])
        else:yield formula

    def guard_evidence(self,env,tuple_):
        evidence=[]
        for guard in self.pattern.guards:
            satisfied=False;proof=None
            for action,action_env in self.candidates(guard['action'],env,tuple_):
                for witness,witness_env in self.candidates(guard['witness'],action_env,tuple_):
                    if not self.covers(action,witness,witness_env):continue
                    if guard['object']:
                        value=self.expression(guard['object'],witness_env)
                        acquisition=self.program.lock_effects.get(self.program.nodes[witness.node].post)
                        if value is None:
                            self.program.note('query','unmatched_guard_object','Guard object not bound',guard['name']);continue
                        if acquisition and self._source_identity(value):
                            raise UnboundObjectConstraint('Source guard object lacks independent lock-domain equality proof')
                        if not acquisition or acquisition[1]!=value:continue
                    satisfied=True;proof={'action':action.node,'witness':witness.node};break
                if satisfied:break
            evidence.append({'name':guard['name'],'satisfied':satisfied,'proof':proof})
        return evidence

    def describe(self,match):
        n=self.program.nodes[match.node]
        chain=[]
        for activation,info in sorted(self.program.activations.items(),key=lambda item:len(item[0])):
            if n.activation!=activation and not n.activation.startswith(activation+'/'):continue
            function=self.program.functions[info['function_id']]
            item={'function':function['name'],'file':function['file'],'line':function['line']}
            callsite=activation.rsplit('/callee',1)[0]
            if callsite in self.program.nodes:
                caller=self.program.nodes[callsite]
                item['called_from']={k:caller.data.get(k) for k in ['file','line','code']}
            chain.append(item)
        spawn=self.program.contexts.get(n.context,{}).get('spawn_site')
        description={'node':n.id,'file':n.data.get('file'),'line':n.data.get('line'),
                'function':n.function,'context':n.context,'callee':n.data.get('callee_name'),
                'code':n.data.get('code',''),'storage_region':n.data.get('storage_region_evidence'),'held_locks':sorted(term_text(t) for t in self.program.held_in.get(n.id,set())),
                'call_chain':chain,'spawn_site':({k:self.program.nodes[spawn].data.get(k) for k in ['file','line','code']} if spawn else None)}
        if match.source_storage is not None:
            description['selected_source_storage']=term_text(match.source_storage)
        return description

    def run(self):
        findings=[]
        for pattern in self.spec.patterns:
            self.pattern=pattern;self.matches={}
            for name in pattern.events:self.event_matches(name)
            raw_candidates=0;source_candidates=0;accepted=0;dedup=set()
            branch_anchors=[]
            branches=[]
            for branch_index,branch in enumerate(self.branches(pattern.check)):
                if branch_index>=256:
                    self.program.note('query','boolean_expansion_limit','Further boolean branches omitted; earlier results retained',pattern.name);break
                branches.append(branch)
            for source_pass in (False,True):
                for branch in branches:
                    anchors=self.anchor_events(branch)
                    if not source_pass:branch_anchors.append(anchors)
                    if not anchors:
                        if not source_pass:self.program.note('query','no_candidate_anchor','Branch has no concrete event anchor',pattern.name)
                        continue
                    req_evs = set()
                    for ct in self.conjuncts(branch):
                        if ct.op == 'not' or ct.op in CONSTRAINTS:
                            continue
                        evs = [ct.args[0], ct.args[2]] if ct.op == 'not_between' else ct.args
                        for ev in evs:
                            if isinstance(ev, str) and ev in self.matches:
                                req_evs.add(ev)
                    if any(not self.matches[ev] for ev in req_evs):
                        if not source_pass:
                            branch_anchors.append(self.anchor_events(branch))
                        continue
                    if not source_pass and any(not any(not m.source_variant for m in self.matches[ev]) for ev in req_evs):
                        branch_anchors.append(self.anchor_events(branch))
                        continue
                    pools={event:([m for m in self.matches[event]if not m.source_variant],
                                  [m for m in self.matches[event]if m.source_variant])for event in anchors}
                    def _index_opts(opts):
                        all_keys = {k for m in opts for k in m.bindings if not k.startswith('#') or k.startswith('#slot-field:')}
                        idx = {}
                        for k in all_keys:
                            bk = {}
                            is_sf = k.startswith('#slot-field:')
                            for m in opts:
                                if k not in m.bindings:
                                    bk.setdefault('__UNBOUND__', []).append(m)
                                else:
                                    v = m.bindings[k]
                                    if is_sf:
                                        bk.setdefault(v, []).append(m)
                                    elif self._source_identity(v):
                                        bk.setdefault('__SRC__', []).append(m)
                                    else:
                                        bk.setdefault(self.program.binding.resolve(v), []).append(m)
                            idx[k] = bk
                        return opts, idx
                    indexed_pools = {}
                    for ev, (ord_l, ext_l) in pools.items():
                        indexed_pools[(ev, 'ord')] = _index_opts(ord_l)
                        indexed_pools[(ev, 'ext')] = _index_opts(ext_l)
                        indexed_pools[(ev, 'all')] = _index_opts(ord_l + ext_l)
                    def enumerate_(index,env,tuple_,first_variant):
                        if index==len(anchors):yield env,tuple_;return
                        event=anchors[index]
                        pkind='ord' if first_variant is None or index<first_variant else 'ext' if index==first_variant else 'all'
                        options, idx_map = indexed_pools[(event, pkind)]
                        if env and idx_map and len(options) > 16:
                            best = None
                            for k, bk in idx_map.items():
                                if k in env and (not k.startswith('#') or k.startswith('#slot-field:')):
                                    ev_val = env[k]
                                    if k.startswith('#slot-field:'):
                                        cands = bk.get(ev_val, ())
                                        src_c = ()
                                        unb_c = bk.get('__UNBOUND__', ())
                                        tot = len(cands) + len(unb_c)
                                        if best is None or tot < best[0]:
                                            best = (tot, cands, src_c, unb_c)
                                    elif not self._source_identity(ev_val):
                                        rk = self.program.binding.resolve(ev_val)
                                        cands = bk.get(rk, ())
                                        src_c = bk.get('__SRC__', ())
                                        unb_c = bk.get('__UNBOUND__', ())
                                        tot = len(cands) + len(src_c) + len(unb_c)
                                        if best is None or tot < best[0]:
                                            best = (tot, cands, src_c, unb_c)
                            if best is not None and best[0] < len(options):
                                _, c1, c2, c3 = best
                                options = list(c1) + list(c2) + list(c3) if (c2 or c3) else c1
                        for match in options:
                            combined=self.merge(env,match.bindings)
                            if combined is None:continue
                            if self._source_unknown(combined):
                                self.program.note('query','source_identity_join_unknown','Mixed source/legacy anchor omitted locally',pattern.name);continue
                            assigned=dict(tuple_);assigned[event]=match
                            yield from enumerate_(index+1,combined,assigned,first_variant)
                    def partitioned():
                        # Ordinary products retain exactly their original budget.
                        # Each new product belongs to its first variant anchor;
                        # no second scan over the all-ordinary Cartesian product.
                        for first in ([i for i,event in enumerate(anchors)if pools[event][1]]if source_pass else[None]):
                            for env,tuple_ in enumerate_(0,{},{},first):
                                if first is None and raw_candidates>100000:break
                                if first is not None and source_candidates>100000:return
                                yield first is not None,env,tuple_
                    for source_variant,env,tuple_ in partitioned():
                        if source_variant:
                            source_candidates+=1
                            if source_candidates>100000:
                                self.program.note('query','source_candidate_limit','Incremental source candidates bounded; original products retained',pattern.name);break
                        else:
                            raw_candidates+=1
                            if raw_candidates>100000:
                                self.program.note('query','candidate_limit','Candidate enumeration bounded; findings already obtained are retained',pattern.name);continue
                        self.active_negations=[]
                        try:result=next(self.solve(branch,env,tuple_),None)
                        except IncompleteModel as exc:
                            self.program.note('query','candidate_not_evaluated',str(exc),pattern.name);result=None
                        if result is not None:
                            self.decisions.append({'pattern':pattern.name,'anchors':{name:self.describe(match) for name,match in sorted(tuple_.items())},
                                'check_satisfied':True,'negation_checks':list(self.active_negations)})
                        if result is None:continue
                        accepted+=1;bound,assigned=result
                        try:guards=self.guard_evidence(bound,tuple_)
                        except UnboundObjectConstraint as exc:
                            self.program.note('query','source_guard_unknown',str(exc),pattern.name);continue
                        if any(g['satisfied'] for g in guards):continue
                        def cycle_atoms(f):
                            if f.op=='lock_wait_cycle':return[f]
                            if f.op=='and':return[c for child in f.args for c in cycle_atoms(child)]
                            return[]
                        cycles=cycle_atoms(branch)
                        displayed=assigned if cycles else tuple_
                        key=(pattern.name,tuple(sorted((k,v.node) for k,v in displayed.items())))
                        if key in dedup:continue
                        dedup.add(key)
                        evidence={name:self.describe(match) for name,match in sorted(displayed.items())}
                        bindings={k:term_text(self._binding_value(k,v)) for k,v in sorted(bound.items())}
                        finding={'pattern':pattern.name,'anchors':evidence,'bindings':bindings,'guards':guards,
                                 'kind':'concurrency-symptom-candidate','query_semantics':'candidate-scoped existential witnesses and NOT EXISTS'}
                        if cycles:
                            finding['lock_wait_cycles']=[self._cycle_proofs[tuple(assigned[a].node for a in f.args)]for f in cycles]
                        finding['fingerprint']=hashlib.sha256(json.dumps(finding,sort_keys=True).encode()).hexdigest()
                        findings.append(finding)
            self.query_stats[pattern.name]={'event_matches':{k:len(v) for k,v in self.matches.items()},'branch_anchors':branch_anchors,
                                            'compatible_anchor_tuples':raw_candidates+source_candidates,'ordinary_anchor_tuples':raw_candidates,'source_anchor_tuples':source_candidates,'satisfying_tuples':accepted,'warnings':len(dedup)}
        findings=deduplicate_findings(findings)
        for name,stats in self.query_stats.items():
            stats['warnings']=sum(name in finding['patterns'] for finding in findings)
            stats['warning_unit']=REPORTING_UNIT
        return findings
