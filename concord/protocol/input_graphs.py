"""Read available CFGs; one bad/partial input never rejects unrelated units."""
from pathlib import Path
import hashlib
import json


def load_compiler_graphs(directory):
    root=Path(directory);diagnostics=[];reports=[]
    def note(code,message,site=None):
        diagnostics.append({'stage':'graph','code':code,'message':message,'site':site})
    files=sorted(p for p in root.glob('*.json') if p.name!='extraction-status.json')
    manifest=root/'extraction-status.json';indexed={}
    if manifest.exists():
        try:
            rows=json.loads(manifest.read_text(encoding='utf8'))
            if not isinstance(rows,list):raise ValueError('Manifest must be a list')
            indexed={Path(row['output']).name:row for row in rows if isinstance(row,dict) and row.get('output')}
        except (OSError,ValueError,TypeError) as exc:
            note('unreadable_graph_manifest',str(exc),str(manifest))
    else:note('missing_graph_manifest','No extraction receipt; available graph data is still analyzed',str(manifest))
    for path in files:
        try:
            raw=path.read_bytes();row=indexed.get(path.name)
            if row and row.get('sha256') and hashlib.sha256(raw).hexdigest()!=row['sha256']:
                note('stale_graph_file','Receipt hash differs; this file omitted, other units retained',str(path));continue
            if row is None:note('unindexed_graph_file','Graph lacks an extraction receipt entry',str(path))
            elif row.get('exit') or not row.get('valid',True):
                note('partial_graph_receipt','Frontend reports a partial unit; available function CFGs retained',str(path))
            graph=json.loads(raw)
            if not isinstance(graph,dict) or not isinstance(graph.get('functions'),list):
                note('unsupported_graph_schema','No function CFG list; file omitted',str(path));continue
            reports.append(graph)
        except (OSError,ValueError,TypeError) as exc:
            note('unreadable_graph_file',str(exc),str(path))
    if not files:note('no_compiler_graphs','No available compiler graphs; selectors will have empty matches',str(root))
    return reports,diagnostics,{'files_seen':len(files),'units_loaded':len(reports),'files_omitted':len(files)-len(reports)}
