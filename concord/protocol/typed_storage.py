"""Static FieldDecl filters for reusable bounded storage families.

Filtering does not assert dynamic type, alias, sharing, lifetime, path feasibility
or atomicity. Only already verified source event metadata is considered. A
pointer member and the storage reached through that pointer remain distinct.
"""
import fnmatch,json,re

_CASTS=frozenset(('NoOp','Qualification','LValueToRValue','ArrayToPointerDecay'))

def array_declaration(typ):
    """Simple constant inline-array shape; not a pointer-to-array guess."""
    if not isinstance(typ,str):return None
    match=re.search(r'((?:\[[1-9][0-9]*\])+)$',typ.strip())
    if not match:return None
    base=typ.strip()[:match.start()].strip()
    check=re.sub(r'\b_Atomic\([^()]*\)','',base)
    if any(c in check for c in '[]()&'):return None
    return base,len(re.findall(r'\[[1-9][0-9]*\]',match.group(1)))


def selected_field(expression):
    """Closest real FieldDecl of this storage, including fixed-array elements."""
    current=expression;array=False;index_depth=0;steps=0
    while isinstance(current,dict)and steps<32:
        steps+=1;kind=current.get('kind')
        if kind=='cast'and current.get('cast_kind')in _CASTS:
            # While following an element's base, loading a pointer-valued
            # element crosses from array-cell storage to its pointee. A true
            # multidimensional array instead uses ArrayToPointerDecay.
            if array and current.get('cast_kind')=='LValueToRValue':return None
            current=current.get('operand');continue
        if kind=='index':array=True;index_depth+=1;current=current.get('base');continue
        if kind=='deref':
            base=current.get('base',{})
            while isinstance(base,dict)and base.get('kind')=='cast'and base.get('cast_kind')in _CASTS:
                steps+=1
                if steps>=32:return None
                base=base.get('operand',{})
            if not isinstance(base,dict)or base.get('kind')!='address':return None
            current=base.get('base');continue
        if kind!='field':return None
        name=current.get('name');identity=current.get('canonical_id');qualified=current.get('qualified_name')
        if not all(isinstance(x,str)and x for x in(name,identity,qualified)):return None
        if not qualified.endswith('::'+name)or not identity.endswith('@FI@'+name):return None
        if current.get('id')not in(None,identity)and not current['id'].startswith(identity+'@translation-unit:'):return None
        if array:
            shape=array_declaration(current.get('canonical_type',''))
            # A legacy Expr may already carry an array-decay pointer flag.
            # A known inline declaration/layout is stronger evidence; the
            # index rank still cannot cross an element pointer into pointee.
            if shape is None or index_depth>shape[1]:return None
            if current.get('pointer_like')is True and current.get('storage_layout',{}).get('pointer_like')is not False:return None
        return dict(record=qualified[:-len(name)-2],member=name,canonical_id=identity,
                    field=current,array_element=array,index_depth=index_depth)
    return None

def primary_event(program,node):
    """Recover the exact compiler event used to instantiate this graph node.

    Program retains original primary expressions independently of optional
    supplement coverage. A normalized resource, UF neighbour, function name
    or source line is never a metadata authority.
    """
    info=program.activations.get(node.activation)
    if not info:return None
    fid=info.get('function_id');unit=info.get('env',{}).get('_translation_unit')
    variants=program.function_variants.get(fid,{})
    if (fid,unit)in program.ambiguous_function_units:return None
    if unit in variants:function=variants[unit]
    else:
        if fid in program.deferred_body_conflicts or fid in program.ambiguous_metadata:return None
        function=program.functions.get(fid)
    if not isinstance(function,dict)or function.get('id')!=fid:return None
    cache=getattr(program,'_typed_primary_event_indices',None)
    if cache is None:cache={};program._typed_primary_event_indices=cache
    key=(fid,unit,id(function))
    if key not in cache:
        index={}
        for block in function.get('blocks',[]):
            for event in block.get('events',[]):
                identity=event.get('id')
                if isinstance(identity,str):index.setdefault(identity,[]).append(event)
        cache[key]=index
    identity=node.data.get('id');matches=cache[key].get(identity,[])
    if len(matches)!=1:return None
    raw=matches[0];kind=raw.get('kind')
    if kind not in ('access','assign')or node.kind!=kind or node.data.get('kind')!=kind:return None
    if node.id!=node.activation+'/b'+identity.split(':b')[-1]:return None
    if raw.get('mode')!=node.data.get('mode'):return None
    role='target'if kind=='assign'else'resource'
    if raw.get(role)!=node.data.get(role):return None
    return raw


def raw_storage_event(program,node):
    """Exact accepted primary/source correspondence, never a name/line guess."""
    descriptor=program.node_supplement.get(node.id,{})
    raw=descriptor.get('raw_event')
    if not raw and node.data.get('source_read'):
        # Source read insertion retains its exact verified compiler event ID.
        consumer=getattr(program,'source_consumption',None)
        proof=consumer._descriptor(node.activation)if consumer is not None else None
        if proof and proof.get('event_coverage_complete')is True:
            wanted=node.data.get('source_metadata_event')
            matches=[e for b in proof['raw_function'].get('blocks',[])for e in b.get('events',[])if e.get('id')==wanted]
            if len(matches)==1:raw=matches[0]
    if isinstance(raw,dict)and raw.get('kind')=='stmt'and raw.get('location_only')is True:
        # A member-address expression alone is not a load. Only an exact
        # immediate actual compiler L2R may supply metadata for the original
        # primary read; no operation/owner/binding guarantee is synthesized.
        primary=primary_event(program,node)
        if primary is not None:
            from .primary_load_bridge import PrimaryLoadBridge
            bridge=getattr(program,'_typed_primary_load_bridge',None)
            if bridge is None:bridge=PrimaryLoadBridge(program);program._typed_primary_load_bridge=bridge
            result=bridge.resolve(node,primary)
            if result.get('status')=='proven_metadata_only':return result['storage']
    if not raw:raw=primary_event(program,node)
    if not isinstance(raw,dict):return None
    if raw.get('kind')=='assign':return raw.get('target')
    if raw.get('kind')=='access':return raw.get('resource')
    return None

def matched_field(program,node,match=None):
    """Static metadata for THIS existing match, never any node alternative."""
    direct=selected_field(raw_storage_event(program,node))
    if match is None or match.source_storage is None:return direct
    from .source_field_match import terminal_field,matched_source_field
    terminal=terminal_field(match.source_storage)
    if terminal is None:return None
    identity,name,depth=terminal
    if direct is not None:
        meta=direct['field']
        if (name==direct['member']and identity in (meta.get('canonical_id'),meta.get('id'))
                and depth==direct['index_depth']):return direct
    meta=matched_source_field(program,match)
    if meta is None:return None
    info=selected_field(meta)
    if info is None:return None
    depth=meta.get('_source_storage_index_depth')
    if type(depth)is not int or depth<0:return None
    if depth:
        shape=array_declaration(meta.get('canonical_type'))
        if shape is None or depth>shape[1]:return None
        if meta.get('pointer_like')is True and meta.get('storage_layout',{}).get('pointer_like')is not False:return None
    info.update(array_element=bool(depth),index_depth=depth)
    return info


def accepts(program,node,selector,match=None):
    pats=[p.strip() for p in selector.name.split('|') if p.strip()]
    if '__global__' in pats:
        res=match.source_storage if (match and match.source_storage is not None) else node.resource
        if matched_field(program,node,match) is None and isinstance(res,tuple) and len(res)>=2 and res[0]=='global':
            return True
        pats=[p for p in pats if p!='__global__']
        if not pats:return False
    field=matched_field(program,node,match)
    if field is None:return False
    if not any(fnmatch.fnmatchcase(field['record'],pat) for pat in pats):return False
    if selector.args and not fnmatch.fnmatchcase(field['member'],json.loads(selector.args[0])):return False
    # Named-member syntax must denote this actual selected member, not a UF
    # neighbour whose loaded value happens to alias another storage slot.
    expression=selector.inner.name
    terminal=re.search(r'(?:\.|->)([A-Za-z_]\w*)$',expression)
    if terminal and terminal.group(1)!=field['member']:return False
    return True

def ordinary_storage(program,node,match=None):
    """Known language scalar/pointer storage, not an atomic/aggregate guess.

    This is a narrow source-effect role for P01, not a memory-model analysis.
    Atomic wrapper records, missing types and identifiable references are local
    unsupported. Expr metadata cannot distinguish every pointer-reference
    member; admitted field-family contracts must also establish non-reference
    declarations. This filter alone is not a C++ storage-identity proof.
    Volatile does not imply synchronization.
    """
    info=matched_field(program,node,match)
    if info is None:
        res=match.source_storage if (match and match.source_storage is not None) else node.resource
        if isinstance(res,tuple) and len(res)>=2 and res[0]=='global':
            raw_t=str(node.data.get('resource',{}).get('type',''))
            if '_Atomic' in raw_t or 'atomic<' in raw_t: return False
            return True
        return False
    field=info['field'];typ=field.get('canonical_type')
    if not isinstance(typ,str)or not typ:return False
    if re.search(r'\b_Atomic\s*\(',typ)or field.get('is_atomic')is True:return False
    typ=re.sub(r'\b(const|volatile|restrict|__restrict|__restrict__)\b','',typ).strip()
    if re.search(r'&\s*$',typ):return False
    # An expression of scalar type backed by reference/pointer-sized member
    # storage is not independently proved to be that member's own value slot.
    if field.get('storage_layout',{}).get('pointer_like')is True and field.get('pointer_like')is False:return False
    shape=array_declaration(typ)
    if shape is not None:
        if not info['array_element']or info['index_depth']!=shape[1]:return False
        typ=shape[0]
        if typ.endswith('*'):return True
    elif '['in typ or ']'in typ:return False
    elif field.get('pointer_like')is True:return True
    if re.match(r'^(class|struct|union)\b',typ):return False
    if field.get('scalar_value')is True:return True
    if typ.startswith('enum '):return True
    return re.fullmatch(r'(?:signed\s+|unsigned\s+)?(?:char|short(?:\s+int)?|int|long(?:\s+long)?(?:\s+int)?|float|double|long\s+double|bool|_Bool|__int128|wchar_t|char8_t|char16_t|char32_t)',typ)is not None
