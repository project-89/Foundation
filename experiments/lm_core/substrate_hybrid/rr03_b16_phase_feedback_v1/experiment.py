"""One fresh-learning full census. Exact rulers run only after every trajectory."""
from hashlib import sha256
import json
from pathlib import Path
import signal
import time

from . import learner as B, transport
from ..rr03_b14_finite_precision_bridge_v1 import controls as C, experiment as prior
from ..rr03_b15_oscillator_readout_v1 import qualification as q
L=B.L
ARMS=('phase','digital','frozen','severed','b14','kv')
CENSUS={'known_current':912,'unknown_current':112,'window_history':488,'expired_history':424}


def new_totals():
    return {'observations':0,'current_admissions':0,'history_admissions':0,
        'acquisitions':0,'revisions':0,'current_acquisitions_correct':0,'current_revisions_correct':0,
        'unchanged_correct_held':0,'unchanged_correct_lost':0,'unchanged_incorrect_gained':0,'unchanged_incorrect_held':0,
        'fresh_restores':0,'max_checkpoint_bytes':0,'max_observation_operations':0,
        'observation_costs':{},'query_costs':{},'restore_costs':{},'refusals':{},
        'cohorts':{k:{'queries':0,'correct':0} for k in CENSUS}}


def read_batch(memory,reader,requests,purpose='query'):
    if reader is not None:return reader.queries(memory,requests,purpose)
    answers=[];cost={}
    for key,at in requests:
        answer,detail=memory.read(key,at)
        prior.add_cost(cost,detail);answers.append({'answer':answer,'detail':detail})
    return answers,cost


def posthoc(artifacts,budget):
    from . import audit as A
    records,reader_summary=A.readers(artifacts,ARMS[:4],budget)
    digital={};digital_queries={};digital_restores={};checks=query_checks=restore_checks=0;learned_max=A.F(0)
    for arm in ARMS:
        current=None;memory=None
        for line in (artifacts.root/(arm+'.rows.jsonl')).open():
            budget.check();row=json.loads(line)
            if row['kind']=='query':
                identity=row['lineage'],row['tick'],row['index'],row['key'],row['at'],row['cohort']
                if arm=='digital':digital_queries[identity]=row['result']['answer']
                elif arm=='b14':
                    A.require(identity in digital_queries and digital_queries[identity]==row['result']['answer'],'digital/B14 query decision parity')
                    query_checks+=1
            elif row['kind']=='restore':
                identity=row['lineage'],row['tick']
                decisions=(row['requests'],[r['answer'] for r in row['answers']])
                if arm=='digital':digital_restores[identity]=decisions
                elif arm=='b14':
                    A.require(digital_restores.get(identity)==decisions,'digital/B14 restore decision parity');restore_checks+=1
            if row['kind']=='observation':
                current=row
                if arm in ARMS[:4]:
                    checked=A.observation(row,records)
                    artifacts.row('update_audit.jsonl',{'arm':arm,'lineage':row['lineage'],'tick':row['tick'],**checked})
                    memory=B.Memory.restore(bytes.fromhex(row['after']))
                if arm=='digital':digital[row['lineage'],row['tick']]=(A.state(row['after']),row['result'])
                if arm=='b14':
                    expected,report=digital[row['lineage'],row['tick']]
                    A.require(expected==A.state(row['after']),'digital/B14 state parity')
                    for name in ('current','history'):
                        for field in ('admitted','refusal'):
                            A.require(report[name].get(field)==row['result'][name].get(field),'digital/B14 decision parity')
                    checks+=1
            elif row['kind'] in ('query','restore') and arm in ARMS[:4]:
                if row['kind']=='query':items=[row]
                else:items=[{'key':x[0],'at':x[1],'result':r} for x,r in zip(row['requests'],row['answers'],strict=True)]
                for item in items:
                    plan=memory.query_plan(item['key'],item['at']);result=item['result']
                    if plan is None:
                        A.require(result['metadata_abstention'] and result['answer'] is None,'metadata abstention');continue
                    r=A.use(records,arm,result,plan)
                    A.require(result['answer']==r['answer'],'recorded answer')
                    if arm=='phase' and row['kind']=='query' and item['cohort'] in ('known_current','window_history'):
                        exact=q.exact_scores(plan)
                        for bit,score in enumerate(exact):
                            error=abs(score-(1 if item['expected']>>bit&1 else -1))
                            learned_max=max(learned_max,error)
                            A.require(error<=A.R+A.Q+32*A.D,'retained competence error premise')
    A.require(checks==128,'matched digital control census')
    A.require(query_checks==1936 and restore_checks==8,'matched output decision census')
    for arm,items in records.items():
        A.require(all(item is not None and item['used']==1 for item in items),'unmatched/duplicate reader use:'+arm)
    return {'passed':True,'digital_b14_matches':checks,'digital_b14_query_matches':query_checks,
            'digital_b14_restore_matches':restore_checks,'max_treatment_learned_error':A.pair(learned_max),
            'readers':reader_summary,'evaluator_scope':'post-hoc exact rational arithmetic; no trajectory selection',
            'evaluator_cpu_primitives_not_exhaustively_counted':True}


def main():
    from ..rr01_runtime_repair_v1 import process_control as pc
    old=pc.FREE_BYTES,pc.RSS_BYTES;pc.FREE_BYTES,pc.RSS_BYTES=5*1024**3,2*1024**3
    artifacts=transport.Artifacts(Path(__file__).with_name('artifacts')/'competence_v1',192*1024**2)
    budget=transport.budget_for(pc,artifacts,1680)
    totals={arm:new_totals() for arm in ARMS}
    summary={'status':'failed','totals':totals,'errors':[],'posthoc':None,'counts':{'observations':0,'queries':0,'restores':0,'restore_queries':0}}
    active=None;memory=None;readers={}
    def interrupt(sig,frame):raise InterruptedError('signal:'+str(sig))
    handlers={sig:signal.signal(sig,interrupt) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        budget.check();summary['dependencies']=q.authenticate()
        binary,summary['build']=q.build(pc,budget)
        readers={arm:transport.Reader(binary,pc,budget,artifacts,arm,
            'evolved' if arm in ('phase','digital') else arm) for arm in ARMS[:4]}
        for lineage in range(4):
            geometry=prior.geometry(L.DOMAINS[1],lineage)
            artifacts.row('geometry.jsonl',geometry)
            # Geometry is recorded, never used to select/replace a lineage.
            schedule=prior.events(L.DOMAINS[1],lineage)
            artifacts.row('schedules.jsonl',{'lineage':lineage,'events':schedule})
            for arm in ARMS:
                reader=readers.get(arm)
                memory=(B.Memory(arm,L.DOMAINS[1],lineage,reader.feedback) if reader else
                        L.Memory('projected',L.DOMAINS[1],lineage) if arm=='b14' else C.make('kv',L.DOMAINS[1],lineage))
                history=[];truth={};previous={};total=totals[arm]
                for tick,key,value in schedule:
                    event=f'{lineage}:{arm}:{tick}';budget.phase=event;budget.check()
                    if reader:reader.event=event
                    before=memory.checkpoint();active={'arm':arm,'lineage':lineage,'tick':tick,'key':key,'value':value,'before':before.hex()}
                    artifacts.row(arm+'.rows.jsonl',{'kind':'started',**active})
                    revision=key in truth
                    report=memory.observe(key,value,tick)
                    after=memory.checkpoint()
                    artifacts.row(arm+'.rows.jsonl',{'kind':'observation',**active,'after':after.hex(),'result':report,'revision':revision})
                    summary['counts']['observations']+=1;total['observations']+=1
                    total['revisions' if revision else 'acquisitions']+=1
                    for name in ('current','history'):
                        total[name+'_admissions']+=int(report[name]['admitted'])
                        if 'refusal' in report[name]:
                            reason=name+':'+report[name]['refusal'];total['refusals'][reason]=total['refusals'].get(reason,0)+1
                    prior.add_cost(total['observation_costs'],report)
                    total['max_observation_operations']=max(total['max_observation_operations'],report['cost'].get('integer_operations',0))
                    total['max_checkpoint_bytes']=max(total['max_checkpoint_bytes'],len(after))
                    history.append((tick,key,value));truth[key]=value
                    requests=prior.requests(history)
                    answers,cost=read_batch(memory,reader,[(x['key'],x['at']) for x in requests])
                    prior.add_cost(total['query_costs'],{'cost':cost})
                    current={};query_lookup={}
                    for i,(request,result) in enumerate(zip(requests,answers,strict=True)):
                        correct=result['answer']==request['expected']
                        cohort=total['cohorts'][request['cohort']];cohort['queries']+=1;cohort['correct']+=int(correct)
                        artifacts.row(arm+'.rows.jsonl',{'kind':'query','arm':arm,'lineage':lineage,'tick':tick,'index':i,
                            **request,'result':result,'correct':correct})
                        summary['counts']['queries']+=1
                        query_lookup[request['key'],request['at']]=result['answer']
                        if request['at'] is None:current[request['key']]=correct
                    total['current_revisions_correct' if revision else 'current_acquisitions_correct']+=int(current[key])
                    for old in truth:
                        if old==key:continue
                        was=previous[old];now=current[old]
                        label=('correct_held' if now else 'correct_lost') if was else ('incorrect_gained' if now else 'incorrect_held')
                        total['unchanged_'+label]+=1
                    previous=current
                    if tick in (16,32):
                        req=[[k,None] for k in range(8)]+[[k,t] for t,k,_ in reversed(history[-4:])]
                        if reader:
                            meter=L.Meter();restored=B.Memory.restore(after,reader.feedback,meter)
                            values,cost=read_batch(restored,reader,req,'restore')
                        else:
                            restored,meter=C.restore(after,with_cost=True)
                            values,cost=read_batch(restored,None,req,'restore')
                        restored_after=restored.checkpoint(meter)
                        prior.add_cost(total['restore_costs'],{'cost':meter if type(meter) is dict else meter.audit()})
                        prior.add_cost(total['restore_costs'],{'cost':cost})
                        passed=restored_after==after and [r['answer'] for r in values]==[query_lookup[tuple(x)] for x in req]
                        artifacts.row(arm+'.rows.jsonl',{'kind':'restore','arm':arm,'lineage':lineage,'tick':tick,
                            'requests':req,'answers':values,'passed':passed,'checkpoint_sha256':sha256(after).hexdigest()})
                        if not passed:raise RuntimeError('fresh restore mismatch')
                        total['fresh_restores']+=1;summary['counts']['restores']+=1;summary['counts']['restore_queries']+=len(req)
                    if memory.checkpoint()!=after:raise RuntimeError('query mutation')
                    active=None
        # All six complete trajectories precede all exact-score accuracy/admission audits.
        budget.phase='posthoc_exact_certificates';summary['posthoc']=posthoc(artifacts,budget)
        for arm,total in totals.items():
            if {k:v['queries'] for k,v in total['cohorts'].items()}!=CENSUS:raise RuntimeError('full cohort census')
        if summary['counts']!={'observations':768,'queries':11616,'restores':48,'restore_queries':576}:
            raise RuntimeError('full experiment census')
        treatment=totals['phase']
        score=lambda arm:sum(totals[arm]['cohorts'][k]['correct'] for k in ('known_current','window_history'))
        competence=(treatment['current_admissions']==treatment['history_admissions']==128 and
            treatment['current_acquisitions_correct']==32 and treatment['current_revisions_correct']==96 and
            score('phase')==1400 and treatment['unchanged_correct_lost']==0 and treatment['fresh_restores']==8)
        gap=all(score('phase')>score(arm) for arm in ('frozen','severed'))
        summary.update(status='completed_unadjudicated',treatment_competence=competence,feedback_gap=gap,
            all_gates=competence and gap,selection_budget_per_arm=0,oscillator_native_learning=False,
            transformer_executed=False,scientific_credit=False)
        budget.check()
    except BaseException as exc:
        summary['errors'].append(repr(exc))
        artifacts.row('failure.json',{'error':repr(exc),'active':active,
            'persisted_checkpoint_hex':memory.checkpoint().hex() if memory is not None else None,
            'partial_observation':getattr(exc,'partial_observation',None),
            'accounting':'raw reports preserved; unaudited or missing work unknown; no retry/remaining arms'})
        raise
    finally:
        summary.update(seconds=time.monotonic()-budget.started,peak_observed_rss_bytes=budget.peak_observed_rss,
            stream_bytes=budget.stream_bytes,artifact_bytes_before_summary=artifacts.total,
            evaluator_instrumentation='outer before/after/query-immutability checkpoint snapshots paid in wall/RSS/bytes but codec primitive counts unmetered; learner and fresh-restore codec calls metered',
            transport={arm:{'child_launches':r.calls,'requests':r.requests} for arm,r in readers.items()})
        artifacts.row('summary.json',summary);artifacts.finish()
        for sig,handler in handlers.items():signal.signal(sig,handler)
        pc.FREE_BYTES,pc.RSS_BYTES=old
        print(json.dumps(summary),flush=True)
