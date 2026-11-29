"""Read-only verified visibility catalog over an existing source-proof body.

The loader, not this catalog, authenticates file bytes against its retained
extraction manifest. Expected native binary comes from a separate build receipt.
No old CFG, parameter, value, UF or lock fact is overwritten.
"""
from collections import defaultdict
from copy import deepcopy
import hashlib
import json

SCHEMA = 'concord-source-interface-catalog-v1'
PROOF_PROFILE = 'concord-interface-call-key-alpha-v1'
INTERFACE_BINDING_PROFILE = 'concord-source-interface-binding-v1'
INTERFACE_BINDING_FIELDS = ('canonical_id','id','identity_scope','translation_unit',
    'file','offset','line','name','signature','return_type','returns_reference',
    'record','static_method','overrides','record_lineage','parameters')


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
        separators=(',', ':')).encode()).hexdigest()


def body_digest(raw):
    return digest({k:v for k,v in raw.items() if k not in ('interface_metadata', 'interface_parameters')})


def interface_binding(raw):
    """Exact declaration identity projection, NOT a CFG-equivalence profile.

    Missing and explicitly-null fields remain different. Formal parameters
    retain their entire metadata, including qualifiers/reference and IDs.
    Translation unit is additionally checked in the external source receipt.
    """
    return {key:deepcopy(raw[key])for key in INTERFACE_BINDING_FIELDS if key in raw}


def proof_body_digest(raw):
    """Exact tree modulo specified nonsemantic transport representation.

    Only direct call EVENT duplicate signatures are removed. Call-result key
    renaming is bijective, deterministic sorted-dict/original-list traversal;
    all occurrences retain the original equality/distinctness pattern.
    """
    body=deepcopy({k:v for k,v in raw.items() if k not in ('interface_metadata','interface_parameters')})
    for block in body.get('blocks',[]):
        for event in block.get('events',[]):
            if event.get('kind')=='call':event.pop('callee_parameters',None)
    renaming={}
    def project(value):
        if isinstance(value,list):return [project(x)for x in value]
        if not isinstance(value,dict):return value
        result={}
        for key in sorted(value):
            child=value[key]
            if key=='key'and value.get('kind')=='call_result'and isinstance(child,str):
                if child not in renaming:renaming[child]='interface-call-result-'+str(len(renaming))
                result[key]=renaming[child]
            else:result[key]=project(child)
        return result
    return digest(project(body))


class InterfaceCatalog:
    def __init__(self, program, catalogs, *, expected_binary):
        if not isinstance(expected_binary, str) or len(expected_binary) != 64 or any(c not in '0123456789abcdef' for c in expected_binary):
            raise ValueError('Expected native binary must be supplied by an independent frozen build receipt')
        self.p=program;self.expected_binary=expected_binary
        self.units=defaultdict(list);self.diagnostics=[];self.stats=defaultdict(int)
        self._receipts=defaultdict(list);self._cache={}
        # Only NativeLayers verified proof descriptors carry this authority.
        # Source-only additions lacking the old pairing receipt remain local
        # unsupported rather than being guessed into an original compile.
        for (unit, fid), (facts, row) in program.native_layers._proof_descriptors.items():
            receipt=facts.get('identity_receipt',{})
            if facts.get('pairing_accepted') is True and receipt not in self._receipts[unit]:
                self._receipts[unit].append(receipt)
        for offered in catalogs:
            # This wrapper is produced only by the SHA-validating loader.
            if not isinstance(offered,dict) or offered.get('transport_verified') is not True:
                self.gap('catalog_transport_unverified');continue
            catalog=offered.get('catalog',{})
            if catalog.get('schema') != SCHEMA:
                self.gap('catalog_schema_unknown');continue
            if catalog.get('native_binary_sha256') != expected_binary:
                self.gap('catalog_native_binary_mismatch');continue
            if catalog.get('static_compile_exit') != 0 or catalog.get('extraction_exit') != 0 or catalog.get('valid') is not True or catalog.get('extraction_complete') is not True or catalog.get('facts_version') != 2:
                self.gap('catalog_extraction_incomplete');continue
            unit=catalog.get('translation_unit')
            if not isinstance(unit,str):
                self.gap('catalog_unit_missing');continue
            expected=offered.get('expected_context',{})
            fields=('translation_unit','source_sha256','config_sha256','compiler_arguments_sha256')
            if any(catalog.get(k)!=expected.get(k) or not isinstance(expected.get(k),str) for k in fields):
                self.gap('catalog_independent_context_mismatch',unit=unit);continue
            headers=offered.get('expected_header_sources')
            if not isinstance(headers,dict) or headers!=catalog.get('header_sources') or any(
                not isinstance(path,str) or not isinstance(h,str) or len(h)!=64 or any(c not in '0123456789abcdef' for c in h)
                for path,h in headers.items()):
                self.gap('catalog_independent_header_inventory_mismatch',unit=unit);continue
            matched=[]
            for old in self._receipts.get(unit,[]):
                pairs=[('source_sha256','primary_source_sha256'),('config_sha256','primary_config_sha256'),
                       ('compiler_arguments_sha256','primary_compiler_arguments_sha256')]
                if all(isinstance(catalog.get(a),str) and len(catalog[a])==64 and catalog[a]==old.get(b) for a,b in pairs):
                    matched.append(old)
            if len(matched)!=1:
                self.gap('catalog_old_source_config_arguments_mismatch',unit=unit);continue
            rows=defaultdict(list)
            for row in catalog.get('functions',[]):
                if isinstance(row,dict) and isinstance(row.get('id'),str):rows[row['id']].append(row)
            self.units[unit].append({'catalog':catalog,'rows':rows,'transport_sha256':offered.get('sha256')})
            self.stats['verified_unit_catalogs']+=1

    def gap(self, code, **details):
        self.stats[code]+=1
        if len(self.diagnostics)<128:self.diagnostics.append(dict(code=code,**details))

    def metadata_for(self, fid, unit, raw):
        rows=[(item,row)for item in self.units.get(unit,[])for row in item['rows'].get(fid,[])]
        binding=interface_binding(raw)
        binding_only=bool(rows)and all('interface_binding_profile'in row for item,row in rows)
        actual=None if binding_only else body_digest(raw)
        key=(fid,unit,'declaration'if binding_only else'body',digest(binding)if binding_only else actual)
        if key in self._cache:return self._cache[key]
        choices={};normalized=None
        for item,row in rows:
                if 'interface_binding_profile'in row:
                    offered_binding=row.get('interface_binding')
                    if row.get('interface_binding_profile')!=INTERFACE_BINDING_PROFILE or not isinstance(offered_binding,dict)or row.get('interface_binding_sha256')!=digest(offered_binding)or offered_binding!=binding:
                        self.gap('catalog_interface_binding_mismatch',function_id=fid,unit=unit);continue
                    match_kind='source_interface_identity_only'
                else:
                    match_kind='raw_exact'
                if match_kind!='source_interface_identity_only'and row.get('body_sha256')!=actual:
                    if row.get('proof_body_profile')==PROOF_PROFILE:
                        if normalized is None:normalized=proof_body_digest(raw)
                        if row.get('proof_body_sha256')==normalized:
                            match_kind='proof_representation_exact'
                        else:match_kind=None
                    else:match_kind=None
                if match_kind is None:
                    self.gap('catalog_body_hash_mismatch',function_id=fid,unit=unit,
                             expected=row.get('body_sha256'),actual=actual,
                             expected_proof=row.get('proof_body_sha256'),actual_proof=normalized);continue
                metadata=row.get('interface_metadata',{})
                if metadata.get('schema')!='concord-source-interface-metadata-v1':
                    self.gap('catalog_interface_schema_missing',function_id=fid);continue
                declarations=metadata.get('declarations',[])
                sources=item['catalog'].get('header_sources',{})
                if any(not isinstance(d,dict) or d.get('file') not in sources for d in declarations):
                    self.gap('catalog_declaration_source_digest_missing',function_id=fid,unit=unit);continue
                parameters=row.get('interface_parameters',[])
                if not isinstance(parameters,list):
                    self.gap('catalog_parameter_metadata_invalid',function_id=fid);continue
                value={'interface_metadata':metadata,'interface_parameters':parameters}
                choices[digest(value)]=value
                self.stats['matched_'+match_kind]+=1
        if len(choices)>1:
            self.gap('conflicting_catalog_interface_metadata',function_id=fid,unit=unit)
            self._cache[key]=None
        elif len(choices)==1:
            self._cache[key]=deepcopy(next(iter(choices.values())))
            self.stats['interface_metadata_functions']+=1
        else:self._cache[key]=None
        return self._cache[key]

    def serialize(self):
        return {'schema':SCHEMA,'expected_native_binary_sha256':self.expected_binary,
            'statistics':dict(self.stats),'diagnostics':self.diagnostics,
            'old_body_or_bindings_mutated':False,
            'source_identity_scope':'Old verified main-source/config/compiler-arguments plus independently inventoried current retained headers. Matching raw/proof body is a stronger path; source-interface-binding-v1 only identifies the same declaration/formal signature for visibility metadata and does NOT assert CFG/value equivalence. Historical per-header equality is not inferred. No old body/value/UF/HB is replaced.'}
