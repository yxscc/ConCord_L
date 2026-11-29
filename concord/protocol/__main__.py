from pathlib import Path
from dataclasses import asdict
import argparse,hashlib,json,time,sys,traceback

from .dsl import Parser, Spec, DSLParseError
from .input_graphs import load_compiler_graphs
from .graph import Program
from .engine import Engine
from .reporting import deduplicate_findings, source_location_key, REPORTING_UNIT
from .scene_runner import run_scenes


def sarif(findings,version='development-unfrozen'):
    results=[]
    for finding in findings:
        locations=[]
        source_locations=finding.get('source_locations')
        if source_locations is None:
            source_locations=[{'file':file,'line':line} for file,line in source_location_key(finding)[1]]
        for location in source_locations:
            locations.append({'physicalLocation':{'artifactLocation':{'uri':location['file']},'region':{'startLine':location['line']}}})
        results.append({'ruleId':finding['pattern'],'level':'warning','message':{'text':'Concurrency symptom candidate under the declared graph and synchronization contracts.'},
                        'locations':locations,'partialFingerprints':{'concordProtocol':finding['fingerprint']},
                        'properties':{'reportingUnit':REPORTING_UNIT,'patterns':finding.get('patterns',[finding['pattern']])}})
    return {'version':'2.1.0','$schema':'https://json.schemastore.org/sarif-2.1.0.json',
            'runs':[{'tool':{'driver':{'name':'ConCord Protocol Engine','version':version}},'results':results}]}


def run(graphs,spec_file,output,entry='main',dump_graph=True,entry_model=None,analysis_options=None):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    for name in ['report.json','report.sarif','compiled-spec.json','protocol-graph.json','failure.json']:
        (output/name).unlink(missing_ok=True)
    started=time.monotonic()
    spec_text=Path(spec_file).read_text(encoding='utf-8');spec=Parser().parse(spec_text)
    native_reports,input_diagnostics,input_metrics=load_compiler_graphs(graphs)
    groups={}
    for pattern in spec.patterns:groups.setdefault(pattern.topology,[]).append(pattern)
    if not groups:groups={name:[] for name in spec.topologies} or {'':[]}
    findings=[];original_findings=[];queries={};graph_groups={};group_metrics={};external={};decisions=[];diagnostics={};diagnostic_counts={};source_scenes={}
    for topology,patterns in sorted(groups.items()):
        program=Program(native_reports,analysis_options=analysis_options)
        for diagnostic in input_diagnostics:program.note(**diagnostic)
        if entry_model:program.start_entries(entry_model)
        else:program.start(entry)
        selected=Spec({topology:spec.topologies[topology]} if topology else {},patterns)
        engine=Engine(program,selected);fixedpoint=engine.augment();base_findings=engine.run();findings+=base_findings;original_findings+=base_findings;queries.update(engine.query_stats)
        decisions+=engine.decisions
        diagnostics[topology or '<base>']=program.diagnostics
        diagnostic_counts[topology or '<base>']=dict(program.diagnostic_counts)
        graph_groups[topology or '<base>']=program.serialize()
        group_metrics[topology or '<base>']={'functions_in_module':len(program.functions),'activated_functions':len(program.activations),
            'nodes':len(program.nodes),'edges':len(program.edges),'contexts':len(program.contexts),
            'binding_facts':len(program.binding.facts),'lock_fixedpoint':fixedpoint,
            'features':program.analysis_metrics()}
        for name,count in program.external_calls.items():external[name]=external.get(name,0)+count
        extra=run_scenes(program,native_reports,entry_model,selected,output,dump_graph,group_name=topology or '<base>')
        findings+=extra.pop('findings');source_scenes[topology or '<base>']=extra
    findings=deduplicate_findings(findings)
    graph=next(iter(graph_groups.values())) if len(graph_groups)==1 else {'independent_topology_groups':graph_groups}
    metrics=next(iter(group_metrics.values())) if len(group_metrics)==1 else {'independent_topology_groups':group_metrics}
    graph_json=json.dumps(graph,sort_keys=True,separators=(',',':'))
    identity_path=Path(__file__).resolve().parents[2]/'tool-version.json'
    identity=json.loads(identity_path.read_text(encoding='utf-8')) if identity_path.exists() else {'status':'development-unfrozen'}
    report={'tool_identity':identity,'status':'complete','frontend':'clang-native-cfg-v1','entry':entry,'entry_model':entry_model,
            'analysis_options':dict(program.analysis_options),'primary_analysis':'v24_legacy_pointer_dataflow',
            'spec_sha256':hashlib.sha256(spec_text.encode()).hexdigest(),
            'graph_sha256':hashlib.sha256(graph_json.encode()).hexdigest(),
            'scope':'available compiler CFGs plus matched DSL graph relationships; unsupported facts omitted locally',
            'metrics':metrics,'topology_groups':group_metrics,
            'analysis_policy':'best_effort','input_graphs':input_metrics,'analysis_diagnostics':diagnostics,'diagnostic_counts':diagnostic_counts,'coverage_complete':not any(diagnostics.values()),
            'queries':queries,'findings':findings,'warning_count':len(findings),'warning_unit':REPORTING_UNIT,'candidate_decisions':decisions,
            'original_findings':deduplicate_findings(original_findings),
            'query_stats_scope':'queries and anchor_domains describe the retained original world; source_scenes records every additional full-library world; findings combines source-location groups across all worlds',
            'query_warning_counts_all_worlds':{name:sum(name in g['patterns']for g in findings)for name in queries},
            'external_api_calls':dict(sorted(external.items())),
            'elapsed_seconds':time.monotonic()-started,
            'source_scenes':source_scenes,
            'source_scene_query_evaluations':sum(s['query_evaluations']for s in source_scenes.values()),
            'source_scene_coverage_complete':all(r['status']=='complete'for s in source_scenes.values()for r in s['runs']),
            'limitations':['May-path graph abstraction; no general path-feasibility proof.',
                           'Library entries, initial object relationships, API effects and opaque boundaries are explicit contracts.',
                           'Findings are static symptom candidates; graph reachability is not complete must-HB/MHP or lifetime/path feasibility.']}
    report['anchor_domains']={name:{'empty':[event for event,count in stats.get('event_matches',{}).items() if count==0], 'core_branches':stats.get('branch_anchors',[]), 'compatible_anchor_tuples':stats.get('compatible_anchor_tuples')} for name,stats in queries.items()}
    (output/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'report.sarif').write_text(json.dumps(sarif(findings,identity.get('version','development-unfrozen')),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'compiled-spec.json').write_text(json.dumps(asdict(spec),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if dump_graph:(output/'protocol-graph.json').write_text(json.dumps(graph,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    assert len(sarif(findings)['runs'][0]['results'])==report['warning_count']
    return report


def main():
    parser=argparse.ArgumentParser(description='Run ConCord on complete native compiler graphs')
    parser.add_argument('--graphs',required=True);parser.add_argument('--spec',required=True)
    parser.add_argument('--output',required=True);parser.add_argument('--entry',default='main')
    parser.add_argument('--entry-model',help='JSON file declaring explicit concurrent library entry assumptions')
    parser.add_argument('--analysis-options',help='Versioned JSON of global additive feature flags; default all off')
    args=parser.parse_args()
    try:
        model=json.loads(Path(args.entry_model).read_text(encoding='utf-8')) if args.entry_model else None
        options=json.loads(Path(args.analysis_options).read_text(encoding='utf-8')) if args.analysis_options else None
        report=run(args.graphs,args.spec,args.output,args.entry,entry_model=model,analysis_options=options)
        print(json.dumps({k:report[k] for k in ['status','warning_count','metrics','elapsed_seconds']}))
    except Exception as exc:
        output=Path(args.output);output.mkdir(parents=True,exist_ok=True)
        failure={'status':'failed','kind':'invalid_dsl' if isinstance(exc,DSLParseError) else 'invalid_input_or_internal_error','error':type(exc).__name__+': '+str(exc)}
        (output/'failure.json').write_text(json.dumps(failure,indent=2)+'\n',encoding='utf-8')
        traceback.print_exc();raise SystemExit(2)

if __name__=='__main__':main()
