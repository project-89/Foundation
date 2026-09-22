"""Saved B16 qualification checker; standard library only, no owner imports."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,hashlib,re,math,struct,sys
root=Path(sys.argv[1]);base=root/'experiments/lm_core/substrate_hybrid/rr03_b16_phase_feedback_v1';out=base/'artifacts/qualification_v1';S=2**24
def j(p):return json.loads(p.read_bytes())
def lines(p):return [json.loads(x) for x in p.read_bytes().splitlines()]
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def pair(x):return [x.numerator,x.denominator]
def rnd(x):
 s=-1 if x<0 else 1;x=abs(x);return s*((2*x.numerator+x.denominator)//(2*x.denominator))
def f32(x):return struct.unpack('<f',struct.pack('<f',x))[0]
def unbits(x):return struct.unpack('<f',struct.pack('<I',x))[0]
def dbits(x):return struct.unpack('>Q',struct.pack('>d',x))[0]
pins=j(base/'budget_chain_pins.json')
for p,h in pins.items():assert sha((root/p).read_bytes())==h,p
inv=j(out/'manifest.json')
for n,v in inv.items():
 b=(out/n).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes']
cand=j(root/'program/living_mind/work_objects/lmw2-094b9382c4d61b7077e7fada4eb3e732/candidate/07340c78f7d115f1d8a1266720559192d2929bece9abcc80318c48c1d7708266.json')
for v in cand['content_inventory']:
 b=(root/v['path']).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes']
prior=(base.parent/'rr03_b14_finite_precision_bridge_v1/FinitePrecisionBridge.lean').read_text();owned=(base/'PhaseFeedbackBridge.lean').read_text();joined=prior+'\n'+owned
names=re.findall(r'^(?:abbrev|def|theorem) (\w+)',joined,re.M);actual=(out/'formal.stderr.txt').read_text()
assert re.findall(r'^RR03_B16_BEGIN (\w+)$',actual,re.M)==names and len(names)==44
assembly=(out/'assembly.lean').read_text();assert sha(assembly.encode())=='ace3b7d2168ac90b9f51e9dd5f279c20de97d2acd51913ceaca2a797c0dfcd9e'
for name in names:assembly=assembly.replace('#eval do\n  let s ← IO.getStderr\n  s.putStrLn "RR03_B16_BEGIN '+name+'"\n  s.flush\n\n','',1)
assert assembly==joined
stdout=(out/'formal.stdout.txt').read_text();assert 'sorryAx' not in stdout and not re.search(r'\berror:',stdout)
reports=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",stdout,re.S)
expected=['Foundation.Rung0.RR03FinitePrecisionBridge.'+x for x in re.findall(r'^theorem (\w+)',prior,re.M)]+['Foundation.Rung0.RR03PhaseFeedbackBridge.'+x for x in re.findall(r'^theorem (\w+)',owned,re.M)]
assert [n for n,_ in reports]==expected and len(set(expected))==35
assert all(set(x.strip() for x in a.split(','))<=set(['propext','Classical.choice','Quot.sound']) for _,a in reports)
reqs=lines(out/'phase.requests.jsonl');resp=lines(out/'phase.responses.jsonl');aud=lines(out/'reader_audit.jsonl');assert len(reqs)==len(resp)==len(aud)==14
maxerr=F(0);cost=Counter()
for ix,(q,r,a) in enumerate(zip(reqs,resp,aud)):
 assert set(q)=={'weights','signs','mode','steps'} and q['steps']==512 and r['status']=='ok'
 assert r['state']['weights']==q['weights'] and r['state']['signs']==q['signs'] and r['state']['mode']==q['mode']
 angles=[unbits(v)-(f32(math.tau) if unbits(v)>f32(math.pi) else 0) for v in r['phase_bits'][33:]]
 assert angles==r['signed_angles'] and all(abs(v)<=1 for v in angles)
 scores=[128*math.tan(v) for v in angles];exact=[F(sum(w*s for w,s in zip(row,q['signs'])),4*S) for row in q['weights']]
 assert all(abs(x-y)<=2*math.ulp(y) for x,y in zip(r['scores'],scores))
 ce=[abs(F(x)-y) for x,y in zip(r['scores'],exact)];pe=[abs(F(x)-y) for x,y in zip(scores,exact)]
 assert a['passed'] and a['index']==ix and a['consumed_errors']==list(map(pair,ce)) and a['reconstructed_errors']==list(map(pair,pe))
 if q['mode']=='evolved':assert max(ce+pe)<=F(1,64);maxerr=max(maxerr,*ce,*pe)
 else:assert r['scores']==[0]*3 and r['answer'] is None
 answer=None if any(abs(v)<=.5 for v in r['scores']) else sum(1<<i for i,v in enumerate(r['scores']) if v>.5)
 assert r['answer']==answer
 c=r['cost'];calls=0 if q['mode']=='frozen' else 512
 for k,v in {'solver_calls':calls,'node_updates':36*calls,'edge_sines':198*calls,'normal_samples':36*calls,'phase_remainders':72*calls,'clamp_assignments':33+66*calls,'decoder_tans':3,'input_bytes':len(canon(q))}.items():assert c[k]==v
 cost.update(c)
obs=lines(out/'fixture_observations.jsonl');assert [(r['key'],r['value'],r['tick']) for r in obs]==[(0,3,1),(1,5,2),(0,6,3)]
max_target=F(0);max_drift=F(0);seen=0;last=None
for r in obs:
 before=json.loads(bytes.fromhex(r['before']))['state'];after=json.loads(bytes.fromhex(r['after']))['state'];report=r['result']
 assert before['domain']=='RR03-B13-fixture-v1' and before['lineage']==0
 if last is not None:assert before==last
 expected=json.loads(json.dumps(before));expected['clock']=r['tick'];expected['tags']=[t if t is not None and r['tick']-t[1]<4 else None for t in before['tags']];slot=(r['tick']-1)%4;expected['tags'][slot]=None
 endpoint=192
 for bank,kind,addr in [('current','C',r['key']),('history','H',slot)]:
  t=report[bank];assert t['admitted'] and t['operation_start']==endpoint;endpoint=t['operation_end']
  ids=[k for k in expected['keys'] if k!=addr] if kind=='C' else [i for i,tag in enumerate(expected['tags']) if tag is not None and i!=slot]
  def cue(address):
   b=b'RR03-B13-cue-v1\0'+before['domain'].encode()+b'\0'+(0).to_bytes(4,'big')+kind.encode()+address.to_bytes(2,'big')
   return [S//4 if x&1 else -S//4 for x in hashlib.sha256(b).digest()[:16]]
  c=cue(addr);protected=[cue(i) for i in ids];assert t['cue']==c and t['protected_ids']==ids and t['protected_cues']==protected
  v=t['direction'];assert abs(sum(x*y for x,y in zip(v,c))-S*S)<=S*S//65536
  assert all(abs(sum(x*y for x,y in zip(v,p)))<=S*S//65536 for p in protected)
  idx=t['feedback']['reader']['request_index'];q=reqs[idx];res=resp[idx];seen+=1
  assert q=={'weights':before[bank],'signs':[1 if x>0 else -1 for x in c],'steps':512,'mode':'evolved'}
  candidate=[]
  for bit,(w,conv,detail) in enumerate(zip(before[bank],t['feedback']['conversions'],t['bits'])):
   consumed=res['scores'][bit];z=rnd(F(consumed)*S)
   assert conv['complete'] and conv['consumed_score']==consumed and conv['binary64_bits']==dbits(consumed) and conv['quantized_score']==z
   assert abs(F(consumed)-F(z,S))<=F(1,2*S)
   e=(S if r['value']&(1<<bit) else -S)-z;assert detail['own_score']==z and detail['error']==e and abs(e)<=256*S
   new=[x+rnd(F(e*y,S)) for x,y in zip(w,v)]
   residual=[S*(y-x)-e*d for x,y,d in zip(w,new,v)]
   assert detail['complete'] and new==detail['partial_candidate'] and residual==detail['rounding_residuals'] and max(map(abs,residual))<=S//2
   te=abs(F(sum(x*y for x,y in zip(new,c)),S*S)-(1 if r['value']&(1<<bit) else -1));max_target=max(max_target,te)
   assert te<=F(1,64)+F(1,2*S)+F(256,65536)+F(2,S)
   for p in protected:
    drift=abs(F(sum((y-x)*d for x,y,d in zip(w,new,p)),S*S));assert drift<=F(256,65536)+F(2,S);max_drift=max(max_drift,drift)
   candidate.append(new)
  assert candidate==t['candidate'];expected[bank]=candidate
  if bank=='current':expected['keys']=sorted(set(expected['keys']+[r['key']]))
  else:expected['tags'][slot]=[r['key'],r['tick']]
 assert expected==after and endpoint==report['cost']['integer_operations']<=100000;last=after
assert seen==6
qa=j(out/'fixture_queries.jsonl');assert [x['answer'] for x in qa]==[6,5,3,5,6]
for x in qa:assert resp[x['request_index']]['answer']==x['answer']
assert [x['answer'] for x in resp[11:]]==[7,None,None]
summary=j(out/'summary.json');assert summary['fixtures']=={'child_launches':8,'errors':0,'failures':0,'requests':14,'tests':26}
assert summary['reader_audit']['phase']['verified_costs']==dict(cost)==summary['reader_audit']['phase']['reported_costs']
assert not summary['errors'] and summary['formal']['passed']
print(json.dumps({'PASS':True,'pins':len(pins),'inventory':len(cand['content_inventory']),'axioms':len(reports),'markers':len(names),'warnings':stdout.count('warning:'),'fixtures':26,'requests':14,'feedback_updates':6,'bit_updates':18,'max_evolved_score_error':pair(maxerr),'max_target_error':pair(max_target),'max_protected_drift':pair(max_drift),'costs':dict(cost)},indent=2))
