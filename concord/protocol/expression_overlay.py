"""Replace only a validated source-proof view, retaining all legacy facts."""
from .native_layers import canonical_hash
from copy import deepcopy

def cfg_identity(function):
    return [(b.get('id'),b.get('successors',[]),[(e.get('id'),e.get('file'),e.get('offset'),e.get('ast_kind'),e.get('callee'))for e in b.get('events',[])])for b in function.get('blocks',[])]

def install(layers,unit,facts):
    rows=facts.get('source_expression_proofs',[])
    if not rows:return
    receipt=facts.get('expression_source_receipt',{});old=facts.get('identity_receipt',{})
    if (receipt.get('source_sha256')!=old.get('primary_source_sha256')or receipt.get('config_sha256')!=old.get('primary_config_sha256')or receipt.get('primary_semantic_sha256')not in layers._verified_primary_hashes or not receipt.get('native_binary_sha256')):
        layers._note('expression_source_identity_unproved',unit);return
    if not hasattr(layers,'_source_expression_patches'):layers._source_expression_patches={}
    for row in rows:
        layers._source_expression_patches[(unit,row.get('function_id'))]=(row,receipt)

def materialize(layers,key,descriptor):
    pending=getattr(layers,'_source_expression_patches',{})
    if key not in pending:return descriptor
    row,receipt=pending.pop(key);previous=descriptor['raw_function'];current=deepcopy(previous)
    try:
        if canonical_hash(previous)!=row.get('previous_proof_sha256'):raise ValueError('old proof mismatch')
        for patch in row.get('patches',[]):
            path=patch['path']
            if not isinstance(path,list)or not path or len(path)>128:raise ValueError('invalid expression path')
            target=current
            for part in path[:-1]:target=target[part]
            target[path[-1]]=deepcopy(patch['value'])
        if previous.get('id')!=current.get('id')or cfg_identity(previous)!=cfg_identity(current):raise ValueError('CFG changed')
    except (TypeError,KeyError,IndexError,ValueError):
        layers._note('expression_source_cfg_mismatch',key[1]);return descriptor
    value=dict(descriptor,raw_function=current,origin='verified_expression_enrichment',expression_native_binary_sha256=receipt['native_binary_sha256'])
    layers._proof_cache[key]=value
    return value
