"""Bounded saved-only B16 audit. No owner imports, solver, reader or trajectory execution."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,hashlib,struct,math,sys
root=Path(sys.argv[1]);base=root/'experiments/lm_core/substrate_hybrid/rr03_b16_phase_feedback_v1';out=base/'artifacts/competence_v1';S=2**24
def j(p):return json.loads(p.read_bytes())
def rows(p):return [json.loads(x) for x in p.read_bytes().splitlines()]
def sha(b):return hashlib.sha256(b).hexdigest()
def state(h):
 x=json.loads(bytes.fromhex(h));return x.get('state',x)
def rnd(x):
 sign=-1 if x<0 else 1;x=abs(x);return sign*((2*x.numerator+x.denominator)//(2*x.denominator))
def pair(x):return [x.numerator,x.denominator]
def f32(x):return struct.unpack('<f',struct.pack('<f',x))[0]
def unbits(x):return struct.unpack('<f',struct.pack('<I',x))[0]
pins=j(base/'budget_chain_pins.json')
for p,h in pins.items():assert sha((root/p).read_bytes())==h,p
manifest=j(out/'manifest.json')
for n,v in manifest.items():
 b=(out/n).read_bytes();assert len(b)==v['bytes'] and sha(b)==v['sha256'];assert len(b)<=32*1024**2
assert sum((out/n).stat().st_size for n in manifest)<192*1024**2
w='lmw2-a7252ca2f732e80f02ab403783bff7e0';cand=j(root/f'program/living_mind/work_objects/{w}/candidate/5f009ddb79d65c2cddcfb25875a2ca00b9d4b9c3ba8d8ccdadbcbc1f4ac3332c.json')
for v in cand['content_inventory']:
 b=(root/v['path']).read_bytes();assert len(b)==v['bytes'] and sha(b)==v['sha256']
summary=j(out/'summary.json');arms=['phase','digital','frozen','severed','b14','kv'];req={};resp={};reader_max={};cohorts={};counts=Counter();digital={};null={};maxlearned=F(0);max_target=F(0);max_drift=F(0);updates=0
audit={(x['arm'],x['index']):x for x in rows(out/'reader_audit.jsonl')};assert len(audit)==6752
for arm in arms[:4]:
 req[arm]=rows(out/(arm+'.requests.jsonl'));resp[arm]=rows(out/(arm+'.responses.jsonl'));assert len(req[arm])==len(resp[arm]);mx=F(0)
 for i,(q,r) in enumerate(zip(req[arm],resp[arm])):
  assert set(q)=={'weights','signs','mode','steps'} and q['steps']==512 and r['status']=='ok'
  assert all(q[k]==r['state'][k] for k in ['weights','signs','mode'])
  angles=[unbits(b)-(f32(math.tau) if unbits(b)>f32(math.pi) else 0) for b in r['phase_bits'][33:]]
  assert angles==r['signed_angles'];scores=[128*math.tan(x) for x in angles]
  assert all(abs(x-y)<=2*math.ulp(y) for x,y in zip(r['scores'],scores))
  exact=[F(sum(a*b for a,b in zip(w,q['signs'])),4*S) for w in q['weights']]
  ce=[abs(F(x)-y) for x,y in zip(r['scores'],exact)];pe=[abs(F(x)-y) for x,y in zip(scores,exact)]
  a=audit[arm,i];assert a['passed'] and a['consumed_errors']==list(map(pair,ce)) and a['reconstructed_errors']==list(map(pair,pe))
  if q['mode']=='evolved':assert max(ce+pe)<=F(1,64);mx=max(mx,*ce,*pe)
  else:assert r['scores']==[0]*3 and r['answer'] is None
  answer=None if any(abs(x)<=.5 for x in r['scores']) else sum(1<<b for b,x in enumerate(r['scores']) if x>.5)
  assert r['answer']==answer
 reader_max[arm]=pair(mx)
for arm in arms:
 data=rows(out/(arm+'.rows.jsonl'));assert Counter(r['kind'] for r in data)=={'started':128,'observation':128,'query':1936,'restore':8}
 previous=None;lineage=None;truth={};history=[];lookup={};cohort=Counter();lasttick=0;lastcp=None;obscost=Counter();stats=Counter();old_correct={};current={};saved_queries={}
 for r in data:
  if r['lineage']!=lineage:
   if lineage is not None:assert lasttick==32
   lineage=r['lineage'];previous=None;truth={};history=[];old_correct={};lasttick=0
  if r['kind']=='observation':
   before=state(r['before']);after=state(r['after']);assert r['tick']==lasttick+1;lasttick=r['tick']
   assert before['clock']==r['tick']-1 and after['clock']==r['tick'];assert previous is None or r['before']==lastcp
   if previous is None:
    assert before.get('keys',[])==[] and (arm=='kv' or before['current']==before['history']==[[0]*16 for _ in range(3)])
   assert r['revision']==(r['key'] in truth);assert sha(bytes.fromhex(r['before']))==r['result']['before_sha256'] and sha(bytes.fromhex(r['after']))==r['result']['after_sha256']
   stats['revisions' if r['revision'] else 'acquisitions']+=1
   truth[r['key']]=r['value'];history.append((r['tick'],r['key'],r['value']));lookup={};current={}
   if arm=='digital':digital[lineage,r['tick']]=after
   if arm=='b14':assert digital[lineage,r['tick']]==after
   if arm=='frozen':null[lineage,r['tick']]=after
   if arm=='severed':assert null[lineage,r['tick']]==after
   if arm=='phase':
    endpoint=192
    for bank,kind,addr in [('current','C',r['key']),('history','H',(r['tick']-1)%4)]:
     t=r['result'][bank];assert t['admitted'] and t['operation_start']==endpoint;endpoint=t['operation_end']
     def cue(k):
      raw=b'RR03-B13-cue-v1\0'+before['domain'].encode()+b'\0'+lineage.to_bytes(4,'big')+kind.encode()+k.to_bytes(2,'big')
      return [S//4 if b&1 else -S//4 for b in hashlib.sha256(raw).digest()[:16]]
     c=cue(addr);assert t['cue']==c;v=t['direction'];assert abs(sum(x*y for x,y in zip(c,v))-S*S)<=S*S//65536
     protected=t['protected_cues'];assert protected==[cue(k) for k in t['protected_ids']]
     assert all(abs(sum(x*y for x,y in zip(p,v)))<=S*S//65536 for p in protected)
     i=t['feedback']['reader']['request_index'];q=req[arm][i];res=resp[arm][i];assert q=={'weights':before[bank],'signs':[1 if x>0 else -1 for x in c],'mode':'evolved','steps':512}
     for bit,(w,conv,d,new) in enumerate(zip(before[bank],t['feedback']['conversions'],t['bits'],after[bank])):
      z=rnd(F(res['scores'][bit])*S);assert z==conv['quantized_score']==d['own_score'];assert conv['binary64_bits']==struct.unpack('>Q',struct.pack('>d',res['scores'][bit]))[0]
      assert abs(F(res['scores'][bit])-F(z,S))<=F(1,2*S)
      e=(S if r['value']>>bit&1 else -S)-z;assert e==d['error']
      assert new==[x+rnd(F(e*y,S)) for x,y in zip(w,v)]==d['partial_candidate']
      assert d['rounding_residuals']==[S*(y-x)-e*a for x,y,a in zip(w,new,v)]
      te=abs(F(sum(x*y for x,y in zip(new,c)),S*S)-(1 if r['value']>>bit&1 else -1));assert te<=F(1,64)+F(1,2*S)+F(256,65536)+F(2,S);max_target=max(max_target,te)
      for p in protected:
       drift=abs(F(sum((y-x)*a for x,y,a in zip(w,new,p)),S*S));assert drift<=F(256,65536)+F(2,S);max_drift=max(max_drift,drift)
      updates+=1
    assert endpoint==r['result']['cost']['integer_operations']<=100000
   previous=after;lastcp=r['after'];counts['observations']+=1
  elif r['kind']=='query':
   if r['at'] is None:expected=truth.get(r['key']);expectedcohort='known_current' if r['key'] in truth else 'unknown_current'
   else:
    matches=[v for t,k,v in history if t==r['at'] and k==r['key']];assert len(matches)==1;expected=matches[0];expectedcohort='window_history' if r['tick']-r['at']<4 else 'expired_history'
   assert r['expected']==expected and r['cohort']==expectedcohort;answer=r['result']['answer'];correct=answer==expected;assert correct==r['correct'];cohort[expectedcohort,'queries']+=1;cohort[expectedcohort,'correct']+=correct
   if arm in arms[:4]:
    detail=r['result']
    if 'request_index' in detail:
     q=req[arm][detail['request_index']];response=resp[arm][detail['request_index']];assert q['mode']=='evolved' and response['answer']==answer
     bank='current' if r['at'] is None else 'history';assert q['weights']==previous[bank]
     if arm=='phase' and expectedcohort in ['known_current','window_history']:
      for b,w in enumerate(q['weights']):
       err=abs(F(sum(x*y for x,y in zip(w,q['signs'])),4*S)-(1 if expected>>b&1 else -1));maxlearned=max(maxlearned,err);assert err<=F(1,64)+F(1,2*S)+32*(F(256,65536)+F(2,S))
    else:assert detail['metadata_abstention'] and answer is None
   lookup[r['key'],r['at']]=answer;counts['queries']+=1
  elif r['kind']=='restore':
   assert r['passed'] and sha(bytes.fromhex(lastcp))==r['checkpoint_sha256'];assert r['requests']==[[k,None] for k in range(8)]+[[k,t] for t,k,v in reversed(history[-4:])]
   assert [x['answer'] for x in r['answers']]==[lookup[tuple(x)] for x in r['requests']];counts['restores']+=1;counts['restore_queries']+=len(r['answers'])
 for k,v in summary['totals'][arm]['cohorts'].items():assert v=={'queries':cohort[k,'queries'],'correct':cohort[k,'correct']}
 assert stats['revisions']==96 and stats['acquisitions']==32;cohorts[arm]=summary['totals'][arm]['cohorts']
assert counts==summary['counts']=={'observations':768,'queries':11616,'restores':48,'restore_queries':576};assert updates==768
assert pair(maxlearned)==summary['posthoc']['max_treatment_learned_error']
print(json.dumps({'saved_checks_pass':True,'native_success_inferred':False,'pins':len(pins),'inventory':len(cand['content_inventory']),'counts':dict(counts),'reader_records':len(audit),'treatment_bit_updates':updates,'max_evolved_reader_error':reader_max,'max_treatment_target_error':pair(max_target),'max_protected_drift':pair(max_drift),'max_retained_error':pair(maxlearned),'cohorts':cohorts},indent=2))
