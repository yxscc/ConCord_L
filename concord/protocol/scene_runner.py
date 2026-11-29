"""Run bounded source-derived input worlds independently of the original graph.

Each world gets its own Program, Engine, UF and candidate budgets. A provider
receives source facts and input contracts, never case IDs, phases or queries.
The same selected topology and all its patterns run in every applicable world.
"""
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from pathlib import Path
import json,time

from .engine import Engine
from .graph import IncompleteModel
from .reporting import deduplicate_findings

MAX_SCENES=4


class UnsupportedScene(Exception):
    """A new source world cannot be constructed; original analysis is intact."""


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False)


def describe_recipe(recipe):
    if hasattr(recipe,'serial'):return recipe.serial()
    return asdict(recipe)if is_dataclass(recipe)else recipe


def providers():
    from . import pernet_provider
    return (pernet_provider,)


def run_scenes(baseline,native_reports,entry_model,spec,output,dump_graph=True,*,provider_modules=None,group_name=''):
    """Original Program is read-only; additional warnings retain world receipts."""
    options=dict(baseline.analysis_options)
    if not entry_model or not options.get('entry_recovery')or not options.get('lifecycle'):
        return {'runs':[],'discovery':[],'findings':[],'query_evaluations':0,'scenes_limit':MAX_SCENES}
    modules=providers()if provider_modules is None else provider_modules
    rows=[];discovery=[];findings=[];evaluations=0;count=0
    for provider in modules:
        name=provider.__name__.rsplit('.',1)[-1]
        discovered=provider.enumerate_scenes(baseline,entry_model)
        recipes,gaps=discovered if isinstance(discovered,tuple)else(discovered,[])
        discovery.append({'provider':name,'recipes':len(recipes),'notes':gaps})
        for recipe in recipes:
            if count>=MAX_SCENES:
                rows.append({'provider':name,'status':'budget_limit','reason':'independent_source_scene_limit','omitted':len(recipes)-sum(r.get('provider')==name and r.get('recipe')is not None for r in rows)})
                break
            count+=1;started=time.monotonic();packed=describe_recipe(recipe)
            contract_hash=sha256(canonical(packed).encode()).hexdigest();scene_id=name+'-'+contract_hash[:20]
            row={'provider':name,'id':scene_id,'recipe':packed,'contract_sha256':contract_hash,'scope':'independent source-contracted input world; original world retained'}
            try:
                prepared=provider.build_scene(native_reports,options,entry_model,recipe)
                if isinstance(prepared,dict):
                    if 'program'not in prepared:raise UnsupportedScene(str(prepared.get('reason','source scene prerequisites unavailable')))
                    program,receipt=prepared['program'],prepared['receipt']
                else:program,receipt=prepared
                engine=provider.make_engine(program,spec,recipe,receipt)if hasattr(provider,'make_engine')else Engine(program,spec)
                if engine.spec is not spec:raise ValueError('A source scene must execute the unchanged selected system specification')
                fixedpoint=engine.augment()
                if isinstance(prepared,dict)and prepared.get('after_augment'):
                    receipt=prepared['after_augment'](engine)
                    if receipt.get('status')in('blocked','unsupported'):raise UnsupportedScene(str(receipt.get('reason','source scene prerequisites unavailable')))
                else:receipt=provider.finalize_scene(program,engine,recipe,receipt)
                generated=engine.run()
                if set(engine.query_stats)!={p.name for p in spec.patterns}:raise ValueError('A source scene omitted system queries')
                evaluations+=len(engine.query_stats)
                scene_findings=[]
                for group in generated:
                    for witness in group.get('witnesses',[group]):
                        witness=dict(witness,source_scene={'id':scene_id,'provider':name,'contract_sha256':contract_hash})
                        scene_findings.append(witness)
                scene_findings=deduplicate_findings(scene_findings);findings+=scene_findings
                graph=program.serialize();graph_text=canonical(graph)
                row.update(status='complete',receipt=program._plain_data(receipt),queries=engine.query_stats,
                    query_evaluations=len(engine.query_stats),findings=scene_findings,warning_count=len(scene_findings),
                    graph_sha256=sha256(graph_text.encode()).hexdigest(),analysis_metrics=program.analysis_metrics(),
                    lock_fixedpoint=fixedpoint,diagnostics=program.diagnostics,diagnostic_counts=dict(program.diagnostic_counts),
                    candidate_decisions=engine.decisions)
                if dump_graph:
                    prefix=sha256(group_name.encode()).hexdigest()[:12]+'-'if group_name else''
                    path=Path(output)/'source-scenes'/(prefix+scene_id+'.json');path.parent.mkdir(parents=True,exist_ok=True)
                    path.write_text(json.dumps(graph,ensure_ascii=False,indent=2)+'\n',encoding='utf8');row['graph_file']=path.relative_to(output).as_posix()
            except (UnsupportedScene,IncompleteModel) as exc:
                row.update(status='unsupported',reason=str(exc),original_analysis_retained=True)
            row['elapsed_seconds']=time.monotonic()-started;rows.append(row)
    return {'runs':rows,'discovery':discovery,'findings':deduplicate_findings(findings),'query_evaluations':evaluations,'scenes_limit':MAX_SCENES}
