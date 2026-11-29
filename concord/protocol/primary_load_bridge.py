"""Metadata-only role proof for an already existing primary field-read node.

An address expression is not a read. A verified immediate, unique actual L2R
consumer can establish that read role without inventing an operation, owner,
alias, storage Location, path, Pin, or synchronization relation. The caller
retains its original graph node/Match/may bindings and uses only returned static
storage-expression metadata for its E filter. This module never mutates inputs.
"""
from copy import deepcopy

_PURE_CASTS=frozenset(('NoOp','Qualification','LValueToRValue','ArrayToPointerDecay'))
_PROOF_ORIGINS=frozenset(('verified_source_function','source_only_definition','added_definition','verified_expression_enrichment'))

def _unknown(reason):return {'status':'unknown','storage':None,'reason':reason,'evidence':None}

def _shape(expression,depth=0):
    """Compare source expression identity/shape, never UF or guessed type alias."""
    if not isinstance(expression,dict)or depth>24:return None
    kind=expression.get('kind')
    if kind=='cast':
        if expression.get('cast_kind')not in _PURE_CASTS:return None
        return _shape(expression.get('operand'),depth+1)
    if kind=='field':
        identity=expression.get('canonical_id');name=expression.get('name')
        if not isinstance(identity,str)or not identity or not isinstance(name,str)or not name:return None
        base=_shape(expression.get('base'),depth+1)
        return ('field',identity,name,base)if base is not None else None
    if kind=='this':return ('this',)
    if kind in('decl','param','call_result','enum_constant'):
        key=expression.get('key')if kind=='call_result'else expression.get('id')
        return (kind,key)if isinstance(key,str)and key else None
    if kind=='literal':
        text=expression.get('text')
        return ('literal',text)if isinstance(text,str)and text else None
    if kind=='index':
        base=_shape(expression.get('base'),depth+1);index=_shape(expression.get('index'),depth+1)
        return ('index',base,index)if base is not None and index is not None else None
    if kind in('address','deref'):
        base=_shape(expression.get('base'),depth+1)
        return (kind,base)if base is not None else None
    return None

def _load(event):
    return (isinstance(event,dict)and event.get('kind')=='access'and
            event.get('mode')=='read'and event.get('ast_kind')=='ImplicitCastExpr'and
            event.get('implicit')=='compiler_lvalue_to_rvalue'and
            event.get('cast_kind')=='LValueToRValue'and
            isinstance(event.get('expr_id'),str)and bool(event['expr_id']))

class SourceLoadIndex:
    """Finite index over one immutable, verified actual compiler function CFG."""
    def __init__(self,proof,max_events=8192,max_blocks=2048):
        self.proof=proof;self.reason=None;self.events={};self.consumers={};self.block_positions={}
        if not isinstance(proof,dict)or proof.get('event_coverage_complete')is not True:
            self.reason='source_cfg_not_complete';return
        if proof.get('origin')not in _PROOF_ORIGINS:
            self.reason='source_cfg_not_verified_origin';return
        function=proof.get('raw_function',{})
        blocks=function.get('blocks')
        if not isinstance(blocks,list)or not blocks or len(blocks)>max_blocks:
            self.reason='source_cfg_missing_or_block_budget';return
        count=0
        for block in blocks:
            events=block.get('events');bid=block.get('id')
            if not isinstance(events,list)or bid in self.block_positions:
                self.reason='ambiguous_source_block';return
            self.block_positions[bid]=events
            count+=len(events)
            if count>max_events:self.reason='source_cfg_event_budget';return
            for index,event in enumerate(events):
                identity=event.get('id')
                if not isinstance(identity,str)or not identity or identity in self.events:
                    self.reason='ambiguous_source_event_id';return
                self.events[identity]=(bid,index,event)
                if _load(event):
                    operand=event.get('operand',{})
                    eid=operand.get('expr_id')
                    if isinstance(eid,str)and eid:self.consumers.setdefault(eid,[]).append((bid,index,event))

    def resolve(self,primary,descriptor,*,function_id,unit):
        if self.reason:return _unknown(self.reason)
        proof=self.proof;function=proof['raw_function']
        if function.get('id')!=function_id or proof.get('translation_unit')!=unit:
            return _unknown('source_function_or_unit_mismatch')
        if not isinstance(primary,dict)or primary.get('kind')!='access'or primary.get('mode')!='read':
            return _unknown('not_an_existing_primary_read')
        if not isinstance(descriptor,dict):return _unknown('missing_exact_paired_descriptor')
        if (descriptor.get('function_id')!=function_id or descriptor.get('translation_unit')!=unit or
            descriptor.get('primary_event_id')!=primary.get('id')):
            return _unknown('paired_primary_function_unit_or_event_mismatch')
        if descriptor.get('proof')!='unique source/AST/direct-callee correspondence within verified TU/config':
            return _unknown('descriptor_not_verified_pair')
        raw=descriptor.get('raw_event')
        if (not isinstance(raw,dict)or raw.get('kind')!='stmt'or raw.get('location_only')is not True or
            raw.get('mode')!='address'or raw.get('ast_kind')not in('MemberExpr','ArraySubscriptExpr')):
            return _unknown('not_a_paired_location_only_member_or_index')
        actual=self.events.get(raw.get('id'))
        if actual is None or actual[2]!=raw:return _unknown('paired_event_not_exact_in_source_cfg')
        block,index,_=actual
        if descriptor.get('supplement_block')!=block or descriptor.get('supplement_index')!=index:
            return _unknown('paired_source_position_mismatch')
        location=raw.get('resource')
        expected_kind='field'if raw['ast_kind']=='MemberExpr'else'index'
        if not isinstance(location,dict)or location.get('kind')!=expected_kind:
            return _unknown('paired_ast_storage_shape_mismatch')
        expression_id=location.get('expr_id')
        if not isinstance(expression_id,str)or not expression_id:return _unknown('missing_location_expression_id')
        shape=_shape(location)
        if shape is None or _shape(primary.get('resource'))!=shape:
            return _unknown('primary_and_source_storage_shapes_differ')
        consumers=self.consumers.get(expression_id,[])
        if len(consumers)!=1:return _unknown('actual_load_consumer_not_unique')
        load_block,load_index,event=consumers[0]
        # Exact adjacency is deliberate: do not move a load across a call,
        # assignment, declaration, branch, extra expression or block edge.
        if load_block!=block or load_index!=index+1:
            return _unknown('actual_load_not_immediately_next_in_same_block')
        operand=event.get('operand')
        if operand!=location or event.get('resource')!=location:
            return _unknown('actual_load_operand_or_resource_differs')
        cast=event.get('value',{})
        if (cast.get('kind')!='cast'or cast.get('cast_kind')!='LValueToRValue'or
            cast.get('expr_id')!=event['expr_id']or cast.get('operand')!=location):
            return _unknown('actual_load_value_not_same_compiler_cast')
        if event['expr_id']==expression_id:return _unknown('load_and_location_expression_ids_collide')
        return {'status':'proven_metadata_only','storage':deepcopy(location),'reason':None,
                'evidence':{'basis':'unique immediate actual compiler LValueToRValue consumes exact paired location expression',
                'function_id':function_id,'translation_unit':unit,'primary_event':primary['id'],
                'source_location_event':raw['id'],'source_load_event':event['id'],
                'location_expr_id':expression_id,'load_expr_id':event['expr_id'],'source_block':block,
                'same_block_adjacent':True,'no_graph_or_alias_fact_added':True,'original_may_bindings_unchanged':True}}

def primary_load_metadata(primary,descriptor,proof,*,function_id,unit):
    """Pure one-shot API; reuse SourceLoadIndex for repeated immutable proof CFGs."""
    return SourceLoadIndex(proof).resolve(primary,descriptor,function_id=function_id,unit=unit)

class PrimaryLoadBridge:
    """On-demand adapter. The caller supplies an independently exact primary event.

    A retained source descriptor/proof is never inferred from a source line,
    function name, field spelling, selected getter or binding representative.
    Only this resolver's private read-only index cache is populated.
    """
    def __init__(self,program):self.program=program;self.indices={}

    def resolve(self,node,primary):
        p=self.program;info=p.activations.get(node.activation,{})
        fid=info.get('function_id');unit=info.get('env',{}).get('_translation_unit')
        if not fid or not unit:return _unknown('missing_actual_function_or_unit')
        if (node.kind!='access'or node.data.get('mode')!='read'or not isinstance(primary,dict)or
            primary.get('id')!=node.data.get('id')or primary.get('resource')!=node.data.get('resource')):
            return _unknown('not_the_callers_exact_primary_read')
        descriptor=p.node_supplement.get(node.id)
        if descriptor is None:return _unknown('missing_exact_paired_descriptor')
        raw=descriptor.get('raw_event',{})
        if (raw.get('kind')!='stmt'or raw.get('location_only')is not True or
            raw.get('mode')!='address'or raw.get('ast_kind')not in('MemberExpr','ArraySubscriptExpr')):
            return _unknown('not_a_paired_location_only_member_or_index')
        proof=p.native_layers.proof_function_for(fid,unit)
        if not proof:return _unknown('complete_verified_source_proof_unavailable')
        # NativeLayers proofs are immutable snapshots; a new overlay snapshot
        # has a new raw_function identity and cannot reuse an older index.
        key=(fid,proof.get('translation_unit'),id(proof.get('raw_function')))
        index=self.indices.get(key)
        if index is None:index=self.indices[key]=SourceLoadIndex(proof)
        return index.resolve(primary,descriptor,function_id=fid,unit=descriptor.get('translation_unit'))
