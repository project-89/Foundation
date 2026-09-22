"""Independent standard-library saved-data audit; never imports owner code."""
import json, math, struct, hashlib, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
root=Path(sys.argv[1]); base=root/'experiments/lm_core/substrate_hybrid/rr03_b15_oscillator_readout_v1'; out=base/'artifacts/learned_state_v1'
def j(p): return json.loads(p.read_bytes())
def lines(p): return [json.loads(x) for x in p.read_bytes().splitlines()]
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest(b): return hashlib.sha256(b).hexdigest()
def f32(x): return struct.unpack('<f',struct.pack('<f',x))[0]
def bits(x): return struct.unpack('<I',struct.pack('<f',x))[0]
def unbits(x): return struct.unpack('<f',struct.pack('<I',x))[0]
def pair(x): return [x.numerator,x.denominator]
S=2**24
pins=j(base/'learned_state_pins.json')
for p,h in pins.items(): assert digest((root/p).read_bytes())==h,p
inv=j(out/'manifest.json')
for p,v in inv.items():
 b=(out/p).read_bytes(); assert len(b)==v['bytes'] and digest(b)==v['sha256'],p
assert all(p.stat().st_size<=16*1024**2 for p in out.iterdir())
assert sum(p.stat().st_size for p in out.iterdir())<=128*1024**2
cand=j(root/'program/living_mind/work_objects/lmw2-fa34edcde65f208cc17192286b4321f7/candidate/a5d7aa463e1abb88e10b472117fdb2dd6f190adffe5e245ea3fa20d26f4df3d2.json')
for v in cand['content_inventory']:
 b=(root/v['path']).read_bytes(); assert len(b)==v['bytes'] and digest(b)==v['sha256']
corpus=root/'experiments/lm_core/substrate_hybrid/rr03_b14_finite_precision_bridge_v1/artifacts/competence_v1'
queries=[];obs=[]
for r in lines(corpus/'rows.jsonl'):
 if r.get('arm')!='projected': continue
 if r['kind']=='observation':
  assert (r['lineage'],r['tick'])==(len(obs)//32,len(obs)%32+1)
  raw=bytes.fromhex(r['checkpoint_hex']);cp=json.loads(raw);dh=digest(raw)
  assert cp['lineage']==r['lineage'] and cp['clock']==r['tick'] and cp['scale']==S
  assert r['result']['current']['admitted'] and r['result']['history']['admitted']
  obs.append({'lineage':r['lineage'],'tick':r['tick'],'checkpoint_sha256':dh,'checkpoint_bytes':len(raw),'actual_revision':r['actual_revision'],'current_admitted':True,'history_admitted':True})
 elif r['kind']=='query':
  assert (r['lineage'],r['tick'])==(cp['lineage'],cp['clock'])
  addr=(r['key'] if r['key'] in cp['keys'] else None) if r['at'] is None else next((i for i,t in enumerate(cp['tags']) if t==[r['key'],r['at']]),None)
  req=None
  if addr is not None:
   kind=b'C' if r['at'] is None else b'H'
   h=hashlib.sha256(b'RR03-B13-cue-v1\0'+cp['domain'].encode()+b'\0'+r['lineage'].to_bytes(4,'big')+kind+addr.to_bytes(2,'big')).digest()
   req={'weights':cp['current' if kind==b'C' else 'history'],'signs':[1 if x&1 else -1 for x in h[:16]],'mode':'evolved','steps':512}
  queries.append((r,req,dh))
assert len(obs)==128 and len(queries)==1936 and len({r['id'] for r,_,_ in queries})==1936
assert sum(r['actual_revision'] for r in obs)==96 and obs==lines(out/'observations.jsonl')
assert Counter(r['cohort'] for r,_,_ in queries)=={'known_current':912,'window_history':488,'unknown_current':112,'expired_history':424}
summary=j(out/'summary.json'); results={}; bymode={}; allcost=Counter()
for mode in ('evolved','frozen','severed'):
 reqs=lines(out/(mode+'.requests.jsonl'));resp=lines(out/(mode+'.responses.jsonl'));audit=lines(out/(mode+'.audit.jsonl'))
 assert len(reqs)==len(resp)==1400 and len(audit)==1936
 assert not (out/(mode+'.stderr.txt')).read_bytes()
 cost=Counter();counts=Counter();correct=Counter();maxerr=F(0);maxmargin=F(0);k=0;states=[];traces=0;resultmap={}
 for (r,req,dh),a in zip(queries,audit,strict=True):
  for field in ('id','lineage','tick','key','at','cohort','expected'): assert a[field]==r[field]
  assert a['checkpoint_sha256']==dh and a['error'] is None
  actual=None
  if req is not None:
   req={**req,'mode':mode};assert reqs[k]==req and set(req)=={'weights','signs','mode','steps'}
   x=resp[k];k+=1;resultmap[r['id']]=x
   assert a['request_sha256']==digest(canon(req)) and a['response_verified']
   assert x['status']=='ok' and x['reason'] is None
   st=x['state'];assert st['weights']==req['weights'] and st['signs']==req['signs'] and st['mode']==mode
   assert st['config']=={'drive_scale':0.0,'dt':.0625,'noise_d':0.0,'per_node_noise':None,'substeps':1}
   g=st['graph'];assert g['n_nodes']==36 and g['n_edges']==198
   assert len(g['src'])==len(g['dst'])==len(st['coupling']['k_fast'])==198
   for u,v,w in zip(g['src'],g['dst'],st['coupling']['k_fast'],strict=True):
    if u>=33: u,v=v,u
    assert u<33 and v>=33
    want=1.0 if u==32 else (0.0 if mode=='severed' else f32(max((1 if u<16 else -1)*req['weights'][v-33][u%16],0))/2**33)
    assert w==want
   assert st['coupling']['k_slow']==[0]*198 and st['phase']['omega']==[0]*36
   assert x['phase_bits']==list(map(bits,st['phase']['theta']))
   assert x['phase_bits'][:32]==[bits(f32(math.pi/2) if s==1 else f32(f32(math.pi/2)*3)) for s in req['signs']]+[bits(f32(math.pi/2) if s==-1 else f32(f32(math.pi/2)*3)) for s in req['signs']]
   assert x['phase_bits'][32]==0
   ang=[unbits(b)-(f32(math.tau) if unbits(b)>f32(math.pi) else 0) for b in x['phase_bits'][33:]]
   assert ang==x['signed_angles'] and all(abs(t)<=1 and math.isfinite(t) for t in ang)
   scores=[128*math.tan(t) for t in ang]
   assert all(abs(s-z)<=2*math.ulp(z) for s,z in zip(x['scores'],scores))
   actual=None if any(abs(z)<=.5 for z in scores) else sum(1<<i for i,z in enumerate(scores) if z>.5)
   assert actual==x['answer']==a['actual']
   exact=[F(sum(w*s for w,s in zip(ws,req['signs'])),4*S) for ws in req['weights']]
   errors=[abs(F(z)-e) for z,e in zip(scores,exact)]
   assert list(map(pair,exact))==a['exact_scores'] and list(map(pair,errors))==a['errors']
   maxerr=max(maxerr,*errors)
   if mode=='evolved':
    margins=[abs(e-(1 if r['expected']&(1<<i) else -1)) for i,e in enumerate(exact)]
    assert max(errors)<=F(1,64) and max(margins)<=F(1,4) and actual==r['expected']
    assert all(e<abs(z) for e,z in zip(errors,exact));maxmargin=max(maxmargin,*margins)
    assert list(map(pair,margins))==a['learned_score_errors'] and a['formal_premise_passed']
   else: assert scores==[0]*3 and actual is None
   calls=0 if mode=='frozen' else 512;c=x['cost']
   for name,value in {'signed_coordinates':48,'rail_coefficients':96,'anchors':3,'directed_edges':198,'solver_calls':calls,'node_updates':36*calls,'edge_sines':198*calls,'normal_samples':36*calls,'phase_remainders':72*calls,'clamp_assignments':33+66*calls,'weight_conversions':0 if mode=='severed' else 192,'decoder_tans':3,'input_bytes':len(canon(req))}.items(): assert c[name]==value,name
   assert all(type(v) is int and v>=0 for v in c.values());cost.update(c)
   assert a['reported_accounting']['costs']==c and not a['reported_accounting']['incomplete_or_unknown']
   schedule=[0] if mode=='frozen' else [0,1,2,4,8,16,32,64,128,256,512]
   assert [t['step'] for t in x['trace']]==schedule and x['trace'][0]['bits']==[0]*3
   assert x['trace'][-1]['bits']==x['phase_bits'][33:]
   states.append(x['state_bytes']);traces+=x['trace_bytes']
  else: assert a['metadata_abstention'] and r['actual'] is None
  assert a['correct']==(actual==r['expected']) and a['inherited_agreement']==(actual==r['actual'])
  counts[r['cohort']]+=1;correct[r['cohort']]+=int(actual==r['expected'])
 s=summary['arms'][mode]
 assert s['costs']==s['reported_all_response_costs']==dict(cost)
 assert not s['failures'] and not s['reported_unverified_response_costs']
 assert all(s[n]==0 for n in ('unknown_work_responses','reported_unverified_responses','failed_evaluator_audits_partial_work_unquantified'))
 assert s['max_score_error']==pair(maxerr) and s['max_serialized_state_bytes']==max(states) and s['trace_bytes']==traces
 assert s['cohorts']=={c:{'queries':counts[c],'correct':correct[c]} for c in counts}
 assert s['transport']=={'request_bytes':(out/(mode+'.requests.jsonl')).stat().st_size,'response_bytes':(out/(mode+'.responses.jsonl')).stat().st_size}
 results[mode]={'max_error':pair(maxerr),'max_margin':pair(maxmargin),'cohorts':s['cohorts'],'costs':dict(cost)};bymode[mode]=resultmap;allcost.update(cost)
selection=[next(r['id'] for r,_,_ in queries if r['lineage']==lin and r['tick']==32 and r['cohort']==co) for lin in range(4) for co in ('known_current','window_history')]
assert selection==j(out/'recovery_selection.json')
rr=lines(out/'recovery.responses.jsonl');rq=lines(out/'recovery.requests.jsonl');ra=j(out/'recovery.audit.json');rc=Counter()
assert len(rr)==len(rq)==len(ra)==24
for ix,(qid,mode) in enumerate((qid,m) for qid in selection for m in ('evolved','frozen','severed')):
 x=bymode[mode][qid];assert rr[ix]==x and ra[ix]['byte_identical'] and ra[ix]['verified']
 assert rq[ix]['weights']==x['state']['weights'] and rq[ix]['signs']==x['state']['signs'] and rq[ix]['mode']==mode
 rc.update(x['cost'])
assert summary['recovery']['costs']==dict(rc)==summary['recovery']['reported_all_response_costs'];allcost.update(rc)
inherited=j(corpus/'summary.json')
assert summary['inherited_comparators']['arms']=={m:inherited['arms'][m] for m in ('projected','exact','kv')}
assert all(summary['gates'].values()) and not summary['errors']
print(json.dumps({'PASS':True,'pins':len(pins),'candidate_inventory':len(cand['content_inventory']),'observations':len(obs),'queries_each_arm':len(queries),'primary_responses':4200,'recovery':24,'results':results,'total_costs_including_recovery':dict(allcost),'artifact_bytes':sum(p.stat().st_size for p in out.iterdir())},indent=2))
