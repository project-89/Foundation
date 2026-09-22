"""One frozen answer-blind phase retrieval test of all saved B14 learned states."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
import os
from pathlib import Path
import signal
import time

from . import qualification as q

BASE = Path(__file__).resolve().parent
CORPUS = BASE.parent/'rr03_b14_finite_precision_bridge_v1/artifacts/competence_v1'
MODES = ('evolved', 'frozen', 'severed')
CENSUS = {'known_current':912, 'unknown_current':112, 'window_history':488, 'expired_history':424}
FILE_CAP = 16*1024**2
ARTIFACT_CAP = 128*1024**2
COST_FIELDS = frozenset(('signed_coordinates','rail_coefficients','anchors','directed_edges',
    'solver_calls','node_updates','edge_sines','normal_samples','phase_remainders',
    'clamp_assignments','weight_conversions','decoder_tans','rng_u32','rng_u64',
    'rng_fill_bytes','input_bytes'))


class Artifacts:
    def __init__(self, root):
        self.root, self.total, self.sizes = root, 0, {}
        root.mkdir(parents=True, exist_ok=False)

    def open(self, name):
        if name in self.sizes or Path(name).name != name:
            raise ValueError('duplicate/invalid artifact')
        self.sizes[name] = 0
        return (self.root/name).open('xb')

    def append(self, file, data):
        name = Path(file.name).name
        if self.sizes[name]+len(data)>FILE_CAP or self.total+len(data)>ARTIFACT_CAP:
            raise RuntimeError('artifact ceiling')
        written = file.write(data)
        if written != len(data): raise RuntimeError('short artifact write')
        file.flush()
        self.sizes[name] += written; self.total += written

    def write(self, name, data):
        with self.open(name) as file: self.append(file, data)


def budget_for(pc, artifacts):
    # Inherit the qualified build-tree cap and existing cooperative supervision.
    parent = type(q.budget_for(pc, 1680))
    class Bounded(parent):
        capture = None
        reader_stdout_bytes = 0
        reader_stderr_bytes = 0
        def emit(self, stream, chunk):
            if self.capture is not None:
                artifacts.append(self.capture[stream], chunk)
                if stream == 'stdout':
                    self.reader_stdout_bytes += len(chunk)
                    return  # raw evidence is an artifact, not native console output
                self.reader_stderr_bytes += len(chunk)
            super().emit(stream, chunk)
    return Bounded(seconds=1680)


def checkpoint(row):
    raw = bytes.fromhex(row['checkpoint_hex'])
    if len(raw)>1084: raise ValueError('checkpoint byte ceiling')
    cp = json.loads(raw)
    if set(cp)!={'clock','current','domain','history','keys','lineage','mode','scale','tags','version'}:
        raise ValueError('checkpoint schema')
    expected = {'version':'RR03-B14-fixed-v1','domain':'RR03-B13-evaluation-v1',
                'mode':'projected','scale':q.S,'lineage':row['lineage'],'clock':row['tick']}
    if any(cp[k]!=v for k,v in expected.items()): raise ValueError('checkpoint identity')
    if cp['keys']!=sorted(set(cp['keys'])) or len(cp['keys'])>8:
        raise ValueError('key inventory')
    if any(type(k) is not int or not 0<=k<=65535 for k in cp['keys']): raise ValueError('key')
    if len(cp['tags'])!=4: raise ValueError('tag census')
    for slot,tag in enumerate(cp['tags']):
        if tag is not None and (type(tag) is not list or len(tag)!=2 or
            any(type(x) is not int for x in tag) or not 0<=tag[0]<=65535 or
            not 1<=tag[1]<=cp['clock'] or cp['clock']-tag[1]>=4 or (tag[1]-1)%4!=slot):
            raise ValueError('history tag')
    for bank in ('current','history'):
        if len(cp[bank])!=3 or any(len(w)!=16 for w in cp[bank]): raise ValueError('bank shape')
        if any(type(x) is not int or abs(x)>32*q.S for w in cp[bank] for x in w): raise ValueError('bank bound')
    return cp, sha256(raw).hexdigest(), len(raw)


def request(cp, key, at):
    # Deliberately cannot accept a label, reference, result or outcome.
    if at is None:
        address = key if key in cp['keys'] else None
        kind, bank = 'C', 'current'
    else:
        address = next((i for i,t in enumerate(cp['tags']) if t==[key,at]), None)
        kind, bank = 'H', 'history'
    if address is None: return None
    raw = (b'RR03-B13-cue-v1\0'+cp['domain'].encode('ascii')+b'\0'+
           cp['lineage'].to_bytes(4,'big')+kind.encode('ascii')+address.to_bytes(2,'big'))
    signs = [1 if b&1 else -1 for b in sha256(raw).digest()[:16]]
    return {'weights':cp[bank], 'signs':signs, 'mode':'evolved', 'steps':512}


def load_corpus(budget):
    observations, queries, current = [], [], None
    cohorts, seen = Counter(), set()
    for line in (CORPUS/'rows.jsonl').open():
        budget.check()
        row = json.loads(line)
        if row.get('arm')!='projected': continue
        if row['kind']=='observation':
            pair = (row['lineage'],row['tick'])
            if pair != (len(observations)//32,len(observations)%32+1): raise ValueError('observation chronology')
            cp, digest, size = checkpoint(row)
            current = pair, cp, digest
            observations.append({'lineage':pair[0],'tick':pair[1], 'checkpoint_sha256':digest,
                'checkpoint_bytes':size,'actual_revision':row['actual_revision'],
                'current_admitted':row['result']['current']['admitted'],
                'history_admitted':row['result']['history']['admitted']})
        elif row['kind']=='query':
            if current is None or current[0]!=(row['lineage'],row['tick']): raise ValueError('query chronology')
            if row['id'] in seen: raise ValueError('duplicate query')
            seen.add(row['id']); cohorts[row['cohort']]+=1
            payload = request(current[1],row['key'],row['at'])
            known = row['cohort'] in ('known_current','window_history')
            if (payload is not None)!=known: raise ValueError('metadata/cohort mismatch')
            if known and (type(row['expected']) is not int or not 0<=row['expected']<8): raise ValueError('label')
            queries.append({'id':row['id'],'lineage':row['lineage'],'tick':row['tick'],
                'cohort':row['cohort'],'key':row['key'],'at':row['at'],'expected':row['expected'],
                'inherited_actual':row['actual'],'checkpoint_sha256':current[2],'request':payload})
    if len(observations)!=128 or len(queries)!=1936 or cohorts!=CENSUS: raise ValueError('full corpus census')
    if sum(bool(x['actual_revision']) for x in observations)!=96: raise ValueError('revision census')
    if not all(x['current_admitted'] and x['history_admitted'] for x in observations): raise ValueError('inherited admissions')
    # This selection occurs before building or executing any learned-state reader.
    recovery = [next(i for i,x in enumerate(queries) if x['lineage']==lineage and
                x['tick']==32 and x['cohort']==cohort)
                for lineage in range(4) for cohort in ('known_current','window_history')]
    return observations, queries, recovery


def run_batch(name, requests, binary, pc, budget, artifacts):
    payload = b''.join(q.canonical(x)+b'\n' for x in requests)
    artifacts.write(name+'.requests.jsonl',payload)
    with artifacts.open(name+'.responses.jsonl') as stdout, artifacts.open(name+'.stderr.txt') as stderr:
        budget.capture = {'stdout':stdout,'stderr':stderr}
        try:
            raw = pc.run_bounded([str(binary)],budget,payload)
        finally:
            budget.capture = None
    if artifacts.sizes[name+'.stderr.txt']: raise RuntimeError('reader stderr')
    return raw.splitlines(), {'request_bytes':len(payload),'response_bytes':len(raw.encode())}


def pair(f): return [f.numerator,f.denominator]


def reported_accounting(result):
    """Preserve shaped reports without treating them as verified measurements."""
    result = result if type(result) is dict else {}
    raw = result.get('cost')
    raw = raw if type(raw) is dict else {}
    cost = {k:v for k,v in raw.items() if k in COST_FIELDS and type(v) is int and v>=0}
    sizes = {k:result[k] for k in ('state_bytes','trace_bytes')
             if type(result.get(k)) is int and result[k]>=0}
    return {'costs':cost,'sizes':sizes,
            'incomplete_or_unknown':set(cost)!=COST_FIELDS or len(sizes)!=2,
            'scope':'unverified reader report; missing work is unknown, not zero'}


def audit_mode(mode, queries, lines, artifacts, budget):
    audits, costs, reported_costs, unverified_costs = [], Counter(), Counter(), Counter()
    totals = {'queries':1936,'reader_requests':1400,'received_responses':len(lines),
        'cohorts':{k:{'queries':0,'correct':0} for k in CENSUS}, 'failures':[],
        'max_score_error':None, 'max_learned_score_error':None,
        'max_serialized_state_bytes':0,'trace_bytes':0,'max_response_bytes':0,
        'evaluator_exact_scores':0,'evaluator_integer_products':0,
        'evaluator_phase_score_reconstructions':0,'formal_premise_bits':0,
        'verified_responses':0,'reported_unverified_responses':0,'unknown_work_responses':0,
        'reported_max_state_bytes':None,'reported_trace_bytes':0,
        'failed_evaluator_audits_partial_work_unquantified':0,
        'accounting_scope':'costs/state/trace/evaluator counts cover verified responses; all reported costs include unverified responses separately; unknown work is not zero'}
    position = 0; saved = {}
    maximum = learned_max = F(0)
    for index,row in enumerate(queries):
        budget.check()
        result, error, actual, verified = None, None, None, False
        audit = {k:row[k] for k in ('id','lineage','tick','cohort','key','at','expected','inherited_actual','checkpoint_sha256')}
        audit.update(mode=mode,metadata_abstention=row['request'] is None)
        if row['request'] is not None:
            req = {**row['request'],'mode':mode}
            audit.update(reader_index=position,request_sha256=sha256(q.canonical(req)).hexdigest())
            reported = reported_accounting(None)
            try:
                raw = lines[position]; saved[index] = raw
                result = json.loads(raw)
                reported = reported_accounting(result)
                reported_costs.update(reported['costs'])
                if 'state_bytes' in reported['sizes']:
                    totals['reported_max_state_bytes']=max(totals['reported_max_state_bytes'] or 0,reported['sizes']['state_bytes'])
                totals['reported_trace_bytes']+=reported['sizes'].get('trace_bytes',0)
                actual = result.get('answer')
                checked = q.verify(row['id'],req,True,result)
                verified=True; totals['verified_responses']+=1
                audit.update(checked)
                costs.update(result['cost'])
                totals['max_serialized_state_bytes']=max(totals['max_serialized_state_bytes'],result['state_bytes'])
                totals['trace_bytes']+=result['trace_bytes']
                totals['max_response_bytes']=max(totals['max_response_bytes'],len(raw.encode())+1)
                totals['evaluator_exact_scores']+=3; totals['evaluator_integer_products']+=48
                totals['evaluator_phase_score_reconstructions']+=3
                exact = [F(*x) for x in checked['exact_scores']]
                errors = [abs(F(*a.as_integer_ratio())-z) for a,z in
                          zip(checked['phase_reconstructed_scores'],exact,strict=True)]
                audit['errors']=list(map(pair,errors))
                maximum=max(maximum,*errors)
                if mode=='evolved':
                    distances=[abs(z-(1 if row['expected']&(1<<b) else -1)) for b,z in enumerate(exact)]
                    learned_max=max(learned_max,*distances)
                    audit['learned_score_errors']=list(map(pair,distances))
                    audit['formal_premise_passed']=all(e<=F(1,4) for e in distances)
                    totals['formal_premise_bits']+=3
                    if not audit['formal_premise_passed']: raise RuntimeError('learned-score premise')
                    if actual!=row['expected']: raise RuntimeError('learned label retrieval')
                    if not all(e<abs(z) for e,z in zip(errors,exact,strict=True)): raise RuntimeError('strict ablation gap')
                elif actual is not None: raise RuntimeError('null did not abstain')
            except Exception as exc:
                error=repr(exc)
                totals['failures'].append({'id':row['id'],'error':error})
            audit['reported_accounting']=reported
            audit['response_verified']=verified
            totals['unknown_work_responses']+=int(reported['incomplete_or_unknown'])
            if not verified:
                unverified_costs.update(reported['costs'])
                totals['reported_unverified_responses']+=1
                totals['failed_evaluator_audits_partial_work_unquantified']+=1
            position+=1
        elif row['inherited_actual'] is not None:
            error='metadata changed inherited outcome'; totals['failures'].append({'id':row['id'],'error':error})
        audit.update(actual=actual,correct=actual==row['expected'],error=error,
                     inherited_agreement=actual==row['inherited_actual'])
        totals['cohorts'][row['cohort']]['queries']+=1
        totals['cohorts'][row['cohort']]['correct']+=int(audit['correct'])
        audits.append(audit)
    if len(lines)!=1400 or position!=1400: totals['failures'].append({'error':'reader census'})
    totals.update(costs=dict(costs),reported_all_response_costs=dict(reported_costs),
        reported_unverified_response_costs=dict(unverified_costs),
        max_score_error=pair(maximum) if totals['verified_responses'] else None,
        max_learned_score_error=pair(learned_max) if totals['formal_premise_bits'] else None)
    artifacts.write(mode+'.audit.jsonl',b''.join(q.canonical(x)+b'\n' for x in audits))
    return totals,saved


def main():
    from ..rr01_runtime_repair_v1 import process_control as pc
    artifacts=Artifacts(BASE/'artifacts/learned_state_v1')
    old=pc.FREE_BYTES,pc.RSS_BYTES;pc.FREE_BYTES,pc.RSS_BYTES=5*1024**3,2*1024**3
    budget=budget_for(pc,artifacts)
    summary={'status':'failed','errors':[],'arms':{},'gates':{},
        'learning_executed':False,'oscillator_native_learning':False,'independent_validation':False,
        'known_development_corpus':True,'selection_budget_each_arm':0,'milestone_complete':False,
        'accounting_scope':'logical counts/serialized bytes and cooperative sampled RSS, not host containment or efficiency'}
    def interrupt(sig,frame): raise InterruptedError('signal:'+str(sig))
    previous={sig:signal.signal(sig,interrupt) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        budget.check();summary['dependencies']=q.authenticate()
        observations,queries,recovery=load_corpus(budget)
        artifacts.write('observations.jsonl',b''.join(q.canonical(x)+b'\n' for x in observations))
        artifacts.write('recovery_selection.json',q.canonical([queries[i]['id'] for i in recovery])+b'\n')
        inherited=json.loads((CORPUS/'summary.json').read_bytes())
        summary['inherited_comparators']={'scope':'saved B14 results, not new equal-compute executions',
            'arms':{k:inherited['arms'][k] for k in ('projected','exact','kv')}}
        summary['observations']={'count':128,'acquisitions':32,'revisions':96,
            'max_checkpoint_bytes':max(x['checkpoint_bytes'] for x in observations)}
        binary,summary['build']=q.build(pc,budget)
        primary={}; recovery_costs=Counter(); recovery_reported=Counter(); recovery_unverified=Counter()
        for mode in MODES:
            budget.phase='learned_state_'+mode
            requests=[{**x['request'],'mode':mode} for x in queries if x['request'] is not None]
            lines,transport=run_batch(mode,requests,binary,pc,budget,artifacts)
            stats,saved=audit_mode(mode,queries,lines,artifacts,budget)
            summary['arms'][mode]={**stats,'transport':transport}
            primary[mode]={i:saved.get(i) for i in recovery}
            print(json.dumps({'b15_arm_complete':mode,'cohorts':stats['cohorts'],'failures':len(stats['failures'])}),flush=True)
        budget.phase='fresh_process_recovery'
        selected=[(i,m) for i in recovery for m in MODES]
        requests=[{**queries[i]['request'],'mode':m} for i,m in selected]
        lines,transport=run_batch('recovery',requests,binary,pc,budget,artifacts)
        checks=[]
        for j,(i,m) in enumerate(selected):
            error=None; verified=False; reported=reported_accounting(None)
            identical=j<len(lines) and lines[j]==primary[m][i]
            try:
                result=json.loads(lines[j])
                reported=reported_accounting(result); recovery_reported.update(reported['costs'])
                q.verify(queries[i]['id'],requests[j],True,result)
                if not identical: raise RuntimeError('fresh response differs from primary')
                verified=True; recovery_costs.update(result['cost'])
            except Exception as exc:
                error=repr(exc); recovery_unverified.update(reported['costs'])
            checks.append({'id':queries[i]['id'],'mode':m,'byte_identical':identical,
                'verified':verified,'error':error,'reported_accounting':reported})
        artifacts.write('recovery.audit.json',q.canonical(checks)+b'\n')
        summary['recovery']={'requests':24,'received_responses':len(lines),'transport':transport,
            'costs':dict(recovery_costs),'reported_all_response_costs':dict(recovery_reported),
            'reported_unverified_response_costs':dict(recovery_unverified),
            'unknown_work_responses':sum(x['reported_accounting']['incomplete_or_unknown'] for x in checks),
            'failed_evaluator_audits_partial_work_unquantified':sum(not x['verified'] for x in checks),
            'verified_evaluator_exact_scores':3*sum(x['verified'] for x in checks),
            'verified_evaluator_integer_products':48*sum(x['verified'] for x in checks),
            'outside_performance_denominator':True,'accounting_scope':'costs verified only; reported costs unverified; partial evaluator work unknown on failures'}
        full=all(not summary['arms'][m]['failures'] for m in MODES)
        evolved=summary['arms']['evolved']['cohorts']
        positive=full and evolved['known_current']['correct']==912 and evolved['window_history']['correct']==488
        ablations=all(summary['arms'][m]['cohorts'][c]['correct']==0 for m in ('frozen','severed') for c in ('known_current','window_history'))
        metadata=all(summary['arms'][m]['cohorts']['unknown_current']['correct']==112 and summary['arms'][m]['cohorts']['expired_history']['correct']==0 for m in MODES)
        summary['gates']={'complete_census_and_numerical_audit':full,'phase_mediated_retrieval':positive,
            'causal_ablations':ablations,'unchanged_metadata_outcomes':metadata,
            'fresh_process_recovery':len(lines)==24 and all(x['verified'] for x in checks),
            'conditional_lean_premise':summary['arms']['evolved']['formal_premise_bits']==4200 and F(*summary['arms']['evolved']['max_learned_score_error'])<=F(1,4)}
        budget.check()
        if not all(summary['gates'].values()): raise RuntimeError('one or more frozen toy gates failed')
        summary['status']='development_unadjudicated'
    except BaseException as exc:
        summary['errors'].append(repr(exc));raise
    finally:
        summary.update(seconds=time.monotonic()-budget.started,peak_observed_rss_bytes=budget.peak_observed_rss,
            native_child_stream_bytes=budget.stream_bytes,reader_stdout_artifact_bytes=budget.reader_stdout_bytes,
            reader_stderr_artifact_bytes=budget.reader_stderr_bytes,artifact_bytes_before_summary=artifacts.total)
        try:
            artifacts.write('summary.json',q.canonical(summary)+b'\n')
            inventory={p.name:{'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in sorted(artifacts.root.iterdir()) if p.is_file()}
            artifacts.write('manifest.json',q.canonical(inventory)+b'\n')
            print(json.dumps({'b15_status':summary['status'],'gates':summary['gates'],'artifact_bytes':artifacts.total}),flush=True)
        finally:
            for sig,handler in previous.items(): signal.signal(sig,handler)
            pc.FREE_BYTES,pc.RSS_BYTES=old
