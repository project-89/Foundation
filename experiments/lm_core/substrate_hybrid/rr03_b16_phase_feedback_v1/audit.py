"""Post-hoc exact rulers. Never imported by learner or invoked during learning."""
from collections import Counter
from contextlib import nullcontext
from fractions import Fraction as F
import itertools
import json
import struct

from . import learner as B
from ..rr03_b15_oscillator_readout_v1 import qualification as q, learned_state as saved
L=B.L
R,Q,D=F(1,64),F(1,2*L.S),F(256,65536)+F(2,L.S)


def pair(x):return [x.numerator,x.denominator]


def require(ok,reason):
    if not ok:raise RuntimeError(reason)


def round_exact(x):
    sign=-1 if x<0 else 1;x=abs(x)
    return sign*((2*x.numerator+x.denominator)//(2*x.denominator))


def readers(artifacts,arms,budget):
    """Census all raw responses, including unverified/failed reports; no truncation."""
    records={};summaries={};failures=[]
    for arm in arms:
        rp=artifacts.root/(arm+'.requests.jsonl');sp=artifacts.root/(arm+'.responses.jsonl')
        rows=[];summary={'verified':0,'reported':0,'unknown':0,'unverified':0,
            'verified_costs':Counter(),'reported_costs':Counter(),'unverified_costs':Counter(),
            'max_state_bytes':0,'trace_bytes':0,'max_consumed_error':[0,1],'max_reconstructed_error':[0,1],
            'reported_max_state_bytes':None,'reported_trace_bytes':0,
            'scope':'all recognized reports retained; failed or missing work not assumed zero'}
        maxerror=maxreconstructed=F(0)
        if not rp.exists():records[arm]=rows;summaries[arm]=summary;continue
        with rp.open() as rf, (sp.open() if sp.exists() else nullcontext(iter(()))) as sf:
            for index,(requestline,responseline) in enumerate(itertools.zip_longest(rf,sf)):
                budget.check();report=saved.reported_accounting(None);verified=False
                try:
                    require(responseline is not None,'missing response')
                    result=json.loads(responseline,object_pairs_hook=L.unique)
                    report=saved.reported_accounting(result);summary['reported']+=1
                    summary['reported_costs'].update(report['costs'])
                    if 'state_bytes' in report['sizes']:
                        summary['reported_max_state_bytes']=max(summary['reported_max_state_bytes'] or 0,report['sizes']['state_bytes'])
                    summary['reported_trace_bytes']+=report['sizes'].get('trace_bytes',0)
                    require(requestline is not None,'unsolicited response')
                    request=json.loads(requestline)
                    scores,answer=B.parse_response(result,request)
                    audit=q.verify(f'{arm}:{index}',request,True,result)
                    exact=q.exact_scores(request)
                    consumed=[abs(F.from_float(x)-y) for x,y in zip(scores,exact,strict=True)]
                    reconstructed=[abs(F.from_float(x)-y) for x,y in zip(audit['phase_reconstructed_scores'],exact,strict=True)]
                    if request['mode']=='evolved':require(max(consumed)<=R,'consumed score error')
                    else:require(scores==[0.0]*3,'nonzero feedback null')
                    maxerror=max(maxerror,*consumed);maxreconstructed=max(maxreconstructed,*reconstructed)
                    summary['verified']+=1;verified=True;summary['verified_costs'].update(result['cost'])
                    summary['max_state_bytes']=max(summary['max_state_bytes'],result['state_bytes'])
                    summary['trace_bytes']+=result['trace_bytes']
                    rows.append({'request':request,'scores':scores,'answer':answer,'used':0})
                    artifacts.row('reader_audit.jsonl',{'arm':arm,'index':index,'passed':True,
                        'consumed_errors':list(map(pair,consumed)),'reconstructed_errors':list(map(pair,reconstructed))})
                except Exception as exc:
                    failures.append(f'{arm}:{index}:{exc!r}');rows.append(None)
                    artifacts.row('reader_audit.jsonl',{'arm':arm,'index':index,'passed':False,'error':repr(exc),
                        'reported':report,'partial_audit_work_unquantified':True})
                finally:
                    if not verified:
                        summary['unverified']+=1;summary['unverified_costs'].update(report['costs'])
                    summary['unknown']+=int(report['incomplete_or_unknown'])
        summary.update(max_consumed_error=pair(maxerror),max_reconstructed_error=pair(maxreconstructed))
        records[arm]=rows;summaries[arm]=summary
    artifacts.row('reader_summary.json',summaries)
    require(not failures,'reader audit failures: '+repr(failures))
    return records,summaries


def use(records,arm,detail,expected):
    item=records[arm][detail['request_index']]
    require(item is not None and item['request']==expected,'immediate bank/cue/request identity')
    item['used']+=1
    return item


def state(raw):
    data=json.loads(bytes.fromhex(raw));return data['state'] if data.get('version')==B.VERSION else data


def observation(row,records,operation_limit=L.LIMIT):
    """Reconstruct decisions, geometry and every accepted fixed update independently."""
    before,after=state(row['before']),state(row['after']);report=row['result'];arm=row['arm']
    key,value,tick=row['key'],row['value'],row['tick']
    require(type(operation_limit) is int and 0<=operation_limit<=L.LIMIT and
            report['cost']['operation_limit']==operation_limit,'frozen observation operation limit')
    meter=L.Meter(operation_limit)
    restored=B.Memory.restore(bytes.fromhex(row['before']),meter=meter)
    require(restored.feedback==arm,'checkpoint feedback identity')
    # Restore independently pays the two banks' range checks from zero. The
    # surrounding checkpoint/metadata/cue operations pay codec/structural/hash
    # counts, but no checked integer operations. Never seed from reported starts.
    setup_operations=meter.operations
    expected=json.loads(json.dumps(before));expected['clock']=tick
    expected['tags']=[tag if tag is not None and tick-tag[1]<4 else None for tag in before['tags']]
    slot=(tick-1)%4;expected['tags'][slot]=None
    result={'banks':0,'bits':0,'protected_effects':0,'max_target_error':[0,1],'max_protected_drift':[0,1]}
    targetmax=driftmax=F(0)
    for bank,kind,address in (('current','C',key),('history','H',slot)):
        trace=report[bank];result['banks']+=1
        if trace.get('refusal')=='current_capacity':
            require(bank=='current' and key not in before['keys'] and len(before['keys'])==8 and
                    not trace['admitted'] and 'operation_start' not in trace and
                    trace['operation_end']==meter.operations,'capacity refusal/budget chain');continue
        ids=([k for k in expected['keys'] if k!=key] if kind=='C' else
             [s for s,t in enumerate(expected['tags']) if t is not None and s!=slot])
        cue=L.cue(before['domain'],before['lineage'],kind,address)
        protected=[L.cue(before['domain'],before['lineage'],kind,k) for k in ids]
        require(trace['protected_ids']==ids and trace['cue']==list(cue),'protected identity')
        weights=before[bank]
        feedback=trace.get('feedback',{});item=None;scores=None
        if arm!='digital' and 'reader' in feedback:
            mode='evolved' if arm=='phase' else arm
            item=use(records,arm,feedback['reader'],B.phase_request(weights,cue,mode))
            scores=item['scores']
        start=trace['operation_start'];end=trace['operation_end']
        require(type(start) is int and type(end) is int and
                start==meter.operations and start<=end<=operation_limit,'observation budget chain')
        replayed={};refusal=None;called=[]
        def recorded_reader(w,c):
            require(item is not None,'unrecorded paid feedback')
            called.append(1)
            return item['scores'],feedback['reader']
        # A bounded proposal-prefix rederivation, after all trajectories. It never
        # commits state or executes dynamics. Independent rational rulers follow.
        try:reconstructed=B.propose(weights,cue,protected,value,meter,arm,recorded_reader,replayed)
        except L.Refusal as exc:refusal=str(exc);reconstructed=None
        for field,wanted in replayed.items():
            require(L.canonical(trace.get(field))==L.canonical(wanted),'proposal prefix:'+field)
        require(meter.operations==end and bool(called)==(item is not None),'prefix cost/reader census')
        result['rederived_integer_operations']=result.get('rederived_integer_operations',0)+end-start
        if refusal is not None:require(not trace['admitted'] and trace.get('refusal')==refusal,'refusal reason/prefix')
        elif reconstructed is None:require(not trace['admitted'] and trace.get('refusal')==replayed.get('refusal'),'direction refusal')
        elif not trace['admitted']:
            require(trace.get('refusal')=='checkpoint_bytes','unexplained nonadmission')
            tentative=json.loads(json.dumps(expected));tentative[bank]=reconstructed
            if kind=='C':tentative['keys']=sorted(set(tentative['keys']+[key]))
            else:tentative['tags'][slot]=[key,tick]
            require(len(L.canonical({'version':B.VERSION,'feedback':arm,'state':tentative}))>L.BYTE_LIMIT,'codec refusal')
        v=trace.get('direction')
        conversions=feedback.get('conversions',[]);zs=[]
        for bit,conv in enumerate(conversions):
            w=weights[bit]
            exact=F(sum(x*y for x,y in zip(w,cue,strict=True)),L.S2)
            if scores is None:z=round_exact(exact*L.S)
            else:
                consumed=F.from_float(scores[bit]);z=round_exact(consumed*L.S)
                if 'binary64_bits' in conv:require(conv['binary64_bits']==struct.unpack('>Q',struct.pack('>d',scores[bit]))[0],'consumed bit identity')
                if 'consumed_score' in conv:require(conv['consumed_score']==scores[bit],'consumed value identity')
                require(abs(consumed-F(z,L.S))<=Q,'conversion error')
            if conv['complete']:require(conv['quantized_score']==z,'quantized score')
            zs.append(z)
        candidate=[]
        for bit,detail in enumerate(trace.get('bits',[])):
            e=(L.S if value>>bit&1 else -L.S)-zs[bit]
            require(detail['own_score']==zs[bit],'own score')
            if 'error' in detail:require(detail['error']==e,'update error')
            if not detail['complete']:continue  # Already checked the exact bounded partial prefix above.
            require(abs(e)<=256*L.S,'update error bound')
            values=[x+round_exact(F(e*d,L.S)) for x,d in zip(weights[bit],v,strict=True)]
            require(values==detail['partial_candidate'],'candidate reconstruction')
            residuals=[L.S*(y-x)-e*d for x,y,d in zip(weights[bit],values,v,strict=True)]
            require(residuals==detail['rounding_residuals'] and max(map(abs,residuals))<=L.S//2,'coordinate rounding')
            candidate.append(values);result['bits']+=1
            target=L.S if value>>bit&1 else -L.S
            targeterror=abs(F(sum(x*y for x,y in zip(values,cue,strict=True)),L.S2)-F(target,L.S))
            targetmax=max(targetmax,targeterror)
            if arm in ('phase','digital'):require(targeterror<=(R if arm=='phase' else F(0))+Q+D,'target bound')
            for p in protected:
                drift=abs(F(sum((y-x)*c for x,y,c in zip(weights[bit],values,p,strict=True)),L.S2))
                require(drift<=D,'protected drift');driftmax=max(driftmax,drift);result['protected_effects']+=1
        if trace['admitted']:
            require(len(candidate)==3 and candidate==trace['candidate'],'whole-bank commit')
            expected[bank]=candidate
            if kind=='C':expected['keys']=sorted(set(expected['keys']+[key]))
            else:expected['tags'][slot]=[key,tick]
    require(expected==after,'checkpoint/metadata reconstruction')
    require(report['cost']['integer_operations']==meter.operations,'final observation budget total')
    require(report['cost']['integer_operations']<=100000 and report['cost']['workspace_slots_upper_bound']<=4096,'digital resource envelope')
    result.update(max_target_error=pair(targetmax),max_protected_drift=pair(driftmax),
                  setup_integer_operations=setup_operations,total_integer_operations=meter.operations)
    return result
