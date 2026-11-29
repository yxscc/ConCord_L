"""Query-only metadata for the CURRENT independently proved storage match.

No pointer solving, field-name search, UF lookup or new graph facts.  A source
read through a proven local slot address may need static FieldDecl metadata
even though the actual compiler expression is a dereference of that local.
"""
from copy import deepcopy
import json
import re

MAX_EVENTS=8192
MAX_VALUES=200000


def frozen(value):
    if isinstance(value,(tuple,list)):return tuple(frozen(x)for x in value)
    if isinstance(value,dict):return ('dict',tuple((k,frozen(v))for k,v in sorted(value.items())))
    return value


def terminal_field(term):
    term=frozen(term);depth=0
    while isinstance(term,tuple)and len(term)==3 and term[0]=='index':
        depth+=1
        if depth>8:return None
        term=term[1]
    # In particular, do not cross pointee/deref to label a pointer slot.
    if not isinstance(term,tuple)or len(term)!=4 or term[0]!='field':return None
    identity,name=term[2],term[3]
    if not isinstance(identity,str)or not isinstance(name,str)or not name:return None
    canonical=identity.split('@translation-unit:',1)[0]
    if not canonical.endswith('@FI@'+name):return None
    return identity,name,depth


def field_metadata(value):
    if not isinstance(value,dict)or value.get('kind')!='field':return None
    name=value.get('name');identity=value.get('canonical_id');qualified=value.get('qualified_name')
    if not all(isinstance(x,str)and x for x in (name,identity,qualified)):return None
    if not identity.endswith('@FI@'+name)or not qualified.endswith('::'+name):return None
    actual=value.get('id')
    if actual not in(None,identity)and not(str(actual).startswith(identity+'@translation-unit:')):return None
    if not isinstance(value.get('canonical_type'),str)or not value['canonical_type']:return None
    layout=value.get('storage_layout')
    if not isinstance(layout,dict)or type(layout.get('size_bits'))is not int or layout['size_bits']<=0 or type(layout.get('offset_bits'))is not int:return None
    # Keep qualifiers/type/layout/atomic/reference/integer flags. Only the
    # expression's base and temporary expression label are irrelevant here.
    return {k:deepcopy(v)for k,v in value.items()if k not in ('base','expr_id')}


def matching(meta,identity,name):
    return meta.get('name')==name and identity in (meta.get('canonical_id'),meta.get('id'))


def _index(program,descriptor):
    raw=descriptor.get('raw_function')
    if not isinstance(raw,dict)or descriptor.get('event_coverage_complete')is not True:return None
    cache=getattr(program,'_source_field_match_indices',None)
    if cache is None:cache={};program._source_field_match_indices=cache
    key=(raw.get('id'),descriptor.get('translation_unit'),id(raw))
    if key in cache:return cache[key]
    events={};metadata={};count=0;values=0
    for block in raw.get('blocks',[]):
        for i,event in enumerate(block.get('events',[])):
            count+=1
            if count>MAX_EVENTS:cache[key]=None;return None
            events.setdefault(event.get('id'),[]).append((block.get('id'),i,event))
    todo=[raw]
    while todo:
        x=todo.pop();values+=1
        if values>MAX_VALUES:cache[key]=None;return None
        if isinstance(x,dict):
            meta=field_metadata(x)
            if meta:
                signature=json.dumps(meta,sort_keys=True,separators=(',',':'),ensure_ascii=False)
                for identity in {meta.get('canonical_id'),meta.get('id')}:
                    if isinstance(identity,str):metadata.setdefault((identity,meta['name']),{})[signature]=meta
            todo.extend(x.values())
        elif isinstance(x,list):todo.extend(x)
    result={'raw_function':raw,'events':events,'metadata':metadata,'events_scanned':count,'values_scanned':values}
    cache[key]=result
    return result


def _raw_selected_field(expression):
    x=expression;steps=0
    while isinstance(x,dict)and steps<32:
        steps+=1
        if x.get('kind')=='cast'and x.get('cast_kind')in ('NoOp','Qualification','LValueToRValue','ArrayToPointerDecay'):
            x=x.get('operand');continue
        if x.get('kind')=='index':x=x.get('base');continue
        if x.get('kind')=='deref':
            base=x.get('base',{})
            if base.get('kind')!='address':return None
            x=base.get('base');continue
        return field_metadata(x)
    return None


def matched_source_field(program,match,*,topology=False):
    """FieldExpr-like static dict or None; index depth is separately reported.

    Root may use this solely for E/ordinary-storage metadata filtering. The
    returned record says nothing about alias, owner, current pointee, lifetime,
    Pin or HB. Other matches of the same node must be checked independently.
    """
    if topology:return None
    node=getattr(match,'node',None);storage=getattr(match,'source_storage',None)
    if isinstance(node,str):node=program.nodes.get(node)
    if node is None or storage is None or program.nodes.get(node.id)is not node:return None
    terminal=terminal_field(storage)
    if terminal is None:return None
    identity,name,depth=terminal;data=node.data
    if node.kind!='access'or data.get('source_read')is not True or data.get('source_consumption')is not True:return None
    consumer=getattr(program,'source_consumption',None)
    if consumer is None:return None
    descriptor=consumer._descriptor(node.activation)
    if not isinstance(descriptor,dict):return None
    index=_index(program,descriptor)
    if index is None:return None
    records=index['events'].get(data.get('source_metadata_event'),[])
    if len(records)!=1:return None
    block,position,raw=records[0]
    if raw.get('kind')!='access'or raw.get('mode')!='read'or raw.get('cast_kind')!='LValueToRValue'or raw.get('implicit')!='compiler_lvalue_to_rvalue':return None
    width=raw.get('memory_access_width_bits')
    if type(width)is not int or width<=0:return None
    for key in ('id','kind','mode','file','line','offset','resource','cast_kind','memory_access_width_bits'):
        if data.get(key)!=raw.get(key):return None
    placement=data.get('source_placement',{})
    if placement.get('supplement_block')!=block or placement.get('supplement_index')!=position:return None
    start,end=placement.get('previous'),placement.get('next')
    if not any(b==node.id and k=='cfg'for a,b,k,v in program.successors.get(start,[])):return None
    if not any(b==end and k=='cfg'for a,b,k,v in program.successors.get(node.id,[])):return None
    selected=frozen(storage)
    allowed=[frozen(t)for t in data.get('source_storage_locations',[])]
    allowed += [frozen(row.get('term'))for row in data.get('source_guarded_storage',[])
                if isinstance(row,dict)and row.get('unknown_residual')is False]
    if selected not in allowed:return None
    direct=_raw_selected_field(raw.get('resource'))
    if direct and matching(direct,identity,name):
        meta=direct
    else:
        choices=index['metadata'].get((identity,name),{})
        if len(choices)!=1:return None
        meta=next(iter(choices.values()))
    layout=meta['storage_layout']
    if width>layout['size_bits']:return None
    if depth:
        rank=len(re.findall(r'\[[0-9]+\]',meta['canonical_type']))
        if rank<depth or layout.get('pointer_like')is not False:return None
    result=deepcopy(meta)
    result['_source_storage_index_depth']=depth
    result['_source_metadata_basis']='current selected physical storage + exact actual L2R + unique same-function FieldDecl metadata'
    return result
