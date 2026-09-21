"""Independent B14 sealed-row audit. Standard library only; no owner imports/reruns."""
import collections, hashlib, json, sys
from fractions import Fraction as F
from pathlib import Path

root=Path(sys.argv[1]); p=root/'experiments/lm_core/substrate_hybrid/rr03_b14_finite_precision_bridge_v1'
artifact=p/'artifacts/competence_v1'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
def digest(x):return hashlib.sha256(x).hexdigest()
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def frac(x):return F(*x)
S=2**24;S2=S*S;fixed={'projected','delta','zero','reset','mismatch'}
pins=json.loads((p/'formal_corrected_pins.json').read_bytes())
assert len(pins)==207
for name,h in pins.items():assert digest((root/name).read_bytes())==h,name
for name,entry in json.loads((artifact/'manifest.json').read_bytes()).items():
 b=(artifact/name).read_bytes();assert len(b)==entry['bytes'] and digest(b)==entry['sha256']
raw=(artifact/'rows.jsonl').read_bytes();assert raw.endswith(b'\n')
rows=[json.loads(x) for x in raw.splitlines()];summary=json.loads((artifact/'summary.json').read_bytes())
def cue(l,kind,k):
 b=b'RR03-B13-cue-v1\0RR03-B13-evaluation-v1\0'+l.to_bytes(4,'big')+kind.encode()+k.to_bytes(2,'big')
 return [S//4 if v&1 else -S//4 for v in hashlib.sha256(b).digest()[:16]]
def checkpoint(h):
 b=bytes.fromhex(h);c=json.loads(b);assert canonical(c)==b and len(b)<=32768
 return c
def rounded(a,b):
 assert b>0
 return (1 if a>=0 else -1)*((2*abs(a)+b)//(2*b))
def read_saved(c,k,t):
 if c.get('arm')=='kv':return (dict(c['current']).get(k) if t is None else next((v for tt,kk,v in c['records'] if (tt,kk)==(t,k)),None)),None
 addr=k if t is None and k in c['keys'] else None
 if t is not None:addr=next((i for i,tag in enumerate(c['tags']) if tag==[k,t]),None)
 if addr is None:return None,[]
 cv=cue(c['lineage'],'C' if t is None else 'H',addr);w=c['current' if t is None else 'history']
 if c['version']=='RR03-B14-fixed-v1':scores=[F(rounded(dot(row,cv),S),S) for row in w]
 else:scores=[dot(list(map(frac,row)),[F(x,S) for x in cv]) for row in w]
 bits=[1 if x>F(1,2) else 0 if x<F(-1,2) else None for x in scores]
 return (None if None in bits else sum(v<<i for i,v in enumerate(bits))),scores

costs=collections.defaultdict(lambda:collections.defaultdict(dict));total=collections.defaultdict(collections.Counter)
cohorts=collections.defaultdict(lambda:collections.defaultdict(collections.Counter));refs={};states={};starts={};fresh={}
history=collections.defaultdict(list);truth=collections.defaultdict(dict);diagnostics=collections.defaultdict(dict);answers=collections.defaultdict(dict)
refine=collections.Counter();state_refinements=[];certs=0;exactcerts=0;roundings=0;geometry=[];max_error=F(0);max_score_error=F(0)
max_target=0;max_drift=0;max_direction_defect=0;max_protected_dot=0
def addcost(arm,cat,c):
 d=costs[arm][cat]
 for k,v in c.items():
  assert type(v)==int and v>=0
  d[k]=max(d.get(k,0),v) if k in ('workspace_slots_upper_bound','operation_limit') else d.get(k,0)+v
def check_round(a,b,q,r):
 global roundings
 assert b*q-a==r and 2*abs(r)<=b and rounded(a,b)==q
 roundings+=1
def sweep_certificate(original,basis,norms,steps):
 assert len(steps)==len(basis);v=list(original)
 assert max(map(abs,v))<=4*S
 for b,n,st in zip(basis,norms,steps,strict=True):
  d=dot(v,b);assert st['dot']==d and st['denominator']==n and st['complete']
  shifts=[]
  for x,r in zip(b,st['rounding_residuals'],strict=True):
   assert (d*x+r)%n==0;q=(d*x+r)//n;check_round(d*x,n,q,r);shifts.append(q)
  v=[x-y for x,y in zip(v,shifts,strict=True)];assert max(map(abs,v))<=4*S
 return v
def sweep_cost(basis,steps):
 return 32+sum(304+sum(st['dot']*x<0 for x in b) for b,st in zip(basis,steps,strict=True))
def proposal_cost(tr,delta):
 ps=tr['protected_cues'];v=tr['direction']
 if delta:n=32
 else:
  basis=tr['basis'];rank=0;n=0
  for steps in tr['basis_sweeps']:
   n+=sweep_cost(basis[:len(steps)],steps)+33
  n+=sweep_cost(basis,tr['projection_sweep'])+64+2+224+sum(x<0 for x in tr['residual'])+32+32+32*len(ps)+3+2*len(ps)
 for b in tr['bits']:n+=397+int(b['raw_before']<0)+sum(b['error']*x<0 for x in v)+67*len(ps)
 return n

for r in rows:
 kind=r['kind']
 if kind=='geometry':
  cs=[[F(x,S) for x in cue(r['lineage'],'C',i)] for i in range(8)];assert [[frac(x) for x in row] for row in r['cues']]==cs
  pairs=[[i,j,dot(cs[i],cs[j])] for i in range(8) for j in range(i+1,8)]
  assert [(i,j,frac(v)) for i,j,v in r['pairs']]==[tuple(v) for v in pairs]
  nz=sum(v!=0 for _,_,v in pairs);assert r['nonorthogonal_pairs']==nz and r['gate'] and nz>=14;geometry.append(nz)
 elif kind=='schedule':
  l=r['lineage'];init=[hashlib.sha256(b'RR03-B13-label-v1\0RR03-B13-evaluation-v1\0'+l.to_bytes(4,'big')+k.to_bytes(2,'big')).digest()[0]%8 for k in range(8)]
  assert r['events']==[[8*e+j+1,(3*j+e)%8,(init[(3*j+e)%8]+3*e)%8] for e in range(4) for j in range(8)]
 elif kind=='started':assert r['id'] not in starts;starts[r['id']]=r
 elif kind=='observation':
  l,a,t,k,y=r['lineage'],r['arm'],r['tick'],r['key'],r['value'];sid=(l,a);res=r['result'];old=checkpoint(starts[r['id']]['checkpoint_hex']);new=checkpoint(r['checkpoint_hex'])
  if sid in states:assert old==states[sid]
  assert digest(canonical(old))==res['before_sha256'];pre=checkpoint(res['pre_reset_checkpoint_hex']) if a=='reset' and t==16 else new
  assert digest(canonical(pre))==res['after_sha256'];assert t==len(history[sid])+1 and r['actual_revision']==(k in truth[sid])
  if a in fixed or a=='exact':
   tags=[v if v is not None and t-v[1]<4 else None for v in old['tags']];slot=(t-1)%4;tags[slot]=None;keys=list(old['keys'])
   expected=dict(old);expected.update(clock=t,keys=keys,tags=tags);assert res['supplied_value']==(y^1 if a=='mismatch' else y)
   for name,kindcue,address in [('current','C',k),('history','H',slot)]:
    tr=res[name];ids=[v for v in keys if v!=k] if name=='current' else [i for i,tag in enumerate(tags) if tag is not None and i!=slot]
    cv=cue(l,kindcue,address);ps=[] if a=='delta' else [cue(l,kindcue,i) for i in ids];assert tr['reference_ids']==ids and tr['protected_ids']==([] if a=='delta' else ids)
    if a in fixed:
     assert tr['cue']==cv and tr['protected_cues']==ps and tr['direction_complete'] and tr['proposal_complete']
     v=tr['direction'];assert max(map(abs,v))<=128*S
     if a!='delta':
      bs=[];ns=[];assert len(tr['basis_sweeps'])==len(ps)
      for pc,steps in zip(ps,tr['basis_sweeps'],strict=True):
       b=sweep_certificate(pc,bs,ns,steps);n=dot(b,b)
       if n:bs.append(b);ns.append(n)
      assert bs==tr['basis'] and ns==tr['basis_norms'];rv=sweep_certificate(cv,bs,ns,tr['projection_sweep']);assert rv==tr['residual']
      assert dot(rv,rv)==tr['energy']>=S2//64 and dot(cv,rv)==tr['normalizer']>=S2//64
      for x,q,rr in zip(rv,v,tr['normalization_residuals'],strict=True):check_round(x*S2,tr['normalizer'],q,rr)
     else:assert v==cv and ps==[]
     td=dot(cv,v);assert tr['target_dot']==td and abs(td-S2)<=S2//65536
     assert tr['protected_dots']==[dot(pc,v) for pc in ps] and all(abs(x)<=S2//65536 for x in tr['protected_dots'])
     max_direction_defect=max(max_direction_defect,abs(td-S2));max_protected_dot=max([max_protected_dot]+list(map(abs,tr['protected_dots'])))
     assert tr['target_bound_raw']==S//2+256*S2//65536+2*S and tr['drift_bound_raw']==256*S2//65536+2*S
     for bit,(w,after,bt) in enumerate(zip(old[name],tr['candidate'],tr['bits'],strict=True)):
      raw=dot(w,cv);z=bt['own_score'];assert bt['raw_before']==raw;check_round(raw,S,z,bt['reader_residual']);target=S if res['supplied_value']>>bit&1 else -S;e=target-z
      assert bt['error']==e and abs(e)<=256*S and bt['complete'] and bt['bit']==bit and bt['partial_candidate']==after
      for x,d,yp,rr in zip(w,v,after,bt['rounding_residuals'],strict=True):check_round(e*d,S,yp-x,rr);assert abs(yp)<=32*S
      te=dot(after,cv)-target*S;assert te==bt['target_error_raw'] and abs(te)<=tr['target_bound_raw']
      assert S*te==S*(raw-z*S)+e*(td-S2)+dot(bt['rounding_residuals'],cv)
      drifts=[dot(after,pc)-dot(w,pc) for pc in ps];assert drifts==bt['protected_drifts_raw'] and all(abs(x)<=tr['drift_bound_raw'] for x in drifts)
      max_target=max(max_target,abs(te));max_drift=max([max_drift]+list(map(abs,drifts)))
     certs+=1
    else:
     cv=[F(x,S) for x in cv];ps=[[F(x,S) for x in pp] for pp in ps];v=list(map(frac,tr['direction']));assert list(map(frac,tr['cue']))==cv
     assert dot(cv,v)==1 and all(dot(pc,v)==0 for pc in ps)
     for bit,(w,after) in enumerate(zip(old[name],tr['candidate'],strict=True)):
      wf=list(map(frac,w));e=(1 if y>>bit&1 else -1)-dot(wf,cv);assert list(map(frac,after))==[x+e*d for x,d in zip(wf,v,strict=True)]
     exactcerts+=1
    assert tr['admitted']==(a!='zero')
    if tr['admitted']:
     expected[name]=tr['candidate']
     if name=='current':keys=sorted(set(keys+[k]));expected['keys']=keys
     else:tags[slot]=[k,t]
    else:assert tr['refusal']=='writes_disabled'
   assert expected==pre
   if a=='reset' and t==16:assert new['clock']==0 and new['keys']==[] and new['tags']==[None]*4 and all(x==0 for n in ['current','history'] for row in new[n] for x in row)
   if a in fixed:
    assert res['cost']['integer_operations']==192+sum(proposal_cost(res[name],a=='delta') for name in ['current','history']),r['id']
    assert res['cost']['integer_operations']<=100000 and res['cost']['workspace_slots_upper_bound']==4096
  else:
   assert a=='kv';latest=dict(old['current']);latest[k]=y;assert new['current']==[list(v) for v in sorted(latest.items())] and new['records']==old['records']+[[t,k,y]] and new['clock']==t
   assert res['cost']['record_evictions']==res['cost']['discarded_record_evictions']==res['cost']['attempted_record_evictions']==0
  states[sid]=new;refs[l,a,t]=new;history[sid].append((t,k,y));truth[sid][k]=y;total[a]['observations']+=1
  total[a]['max_checkpoint_bytes']=max(total[a]['max_checkpoint_bytes'],len(canonical(old)),len(canonical(new)))
  total[a]['max_observation_operations']=max(total[a]['max_observation_operations'],res['cost'].get('integer_operations',res['cost'].get('rational_operations',0)))
  for name in ['current','history']:total[a][name+'_admissions']+=res[name]['admitted']
  addcost(a,'costs',res['cost']);addcost(a,'observation_costs',res['cost'])
 elif kind in ('query','diagnostic'):
  l,a,t,*tail=r['id'].split(':');l=int(l);t=int(t);sid=(l,a);c=states[sid];assert starts[r['id']]['checkpoint_sha256']==digest(canonical(c))
  actual,scores=read_saved(c,r['key'],r.get('at'));assert actual==r['actual']
  if scores is not None:assert list(map(frac,r['detail']['scores']))==scores
  if a in fixed and scores:
   addr=r['key'] if r.get('at') is None else next(i for i,tag in enumerate(c['tags']) if tag==[r['key'],r['at']])
   cv=cue(l,'C' if r.get('at') is None else 'H',addr);rawscores=[dot(w,cv) for w in c['current' if r.get('at') is None else 'history']]
   assert r['detail']['raw_scores']==rawscores
   assert r['detail']['reader_residuals']==[S*int(s*S)-z for s,z in zip(scores,rawscores,strict=True)]
   assert r['detail']['cost']['integer_operations']==138+sum(z<0 for z in rawscores)+sum(s<=F(1,2) for s in scores)
  if kind=='diagnostic':
   assert r['expected']==truth[sid][r['key']];diagnostics[sid,t][r['key']]=actual==r['expected'];addcost(a,'diagnostic_costs',r['detail']['cost'])
  else:
   index=int(tail[-1]);refs[l,a,t,index]=r['detail'].get('scores',[])
   if index<8:assert r['key']==index and r['at'] is None;expected=truth[sid].get(index);cohort='known_current' if index in truth[sid] else 'unknown_current'
   else:
    tt,kk,expected=list(reversed(history[sid][-8:]))[index-8];assert (r['key'],r['at'])==(kk,tt);cohort='window_history' if t-tt<4 else 'expired_history'
   assert r['expected']==expected and r['cohort']==cohort and r['correct']==(actual==expected)
   if r['at'] is None:answers[sid,t][r['key']]=r['correct']
   cohorts[a][cohort]['queries']+=1;cohorts[a][cohort]['correct']+=r['correct'];addcost(a,'costs',r['detail']['cost']);addcost(a,'query_costs',r['detail']['cost'])
 elif kind=='competence':
  sid=(r['lineage'],r['arm']);t=r['tick'];a=r['arm'];want=[]
  for k,b in sorted(diagnostics[sid,t].items()):
   after=answers[sid,t][k];label=('correct_held' if after else 'correct_lost') if b else ('incorrect_gained' if after else 'incorrect_held');want.append({'key':k,'transition':label});total[a]['unchanged_'+label]+=1
  assert r['unchanged']==want and r['target_correct']==answers[sid,t][history[sid][-1][1]]
  total[a]['current_'+('acquisitions' if t<=8 else 'revisions')+'_correct']+=r['target_correct']
 elif kind=='fresh_restore_started':fresh[r['lineage'],r['arm'],r['tick']]=r
 elif kind=='fresh_restore':
  l,a,t=r['lineage'],r['arm'],r['tick'];st=fresh[l,a,t];c=states[l,a];assert r['result']['checkpoint_hex']==st['checkpoint_hex']==canonical(c).hex() and r['checkpoint_sha256']==digest(canonical(c))
  req=[[k,None] for k in range(8)]+[[k,tt] for tt,k,y in reversed(history[l,a][-4:])];assert r['requests']==st['requests']==req
  assert r['passed'] and r['result']['answers']==[read_saved(c,k,at)[0] for k,at in req]
  for (k,at),detail in zip(req,r['result']['details'],strict=True):
   scores=read_saved(c,k,at)[1]
   if scores is not None:assert list(map(frac,detail['scores']))==scores
   for _ in range(2):addcost(a,'fresh_restore_costs',detail['cost'])
  for _ in range(2):addcost(a,'fresh_restore_costs',r['result']['restore_codec_cost'])
  assert r['transport_input_bytes']==len(canonical({'checkpoint_hex':canonical(c).hex(),'requests':req}))
  assert r['transport_output_bytes']==len(canonical(r['result']))+1
  if a in fixed or a=='exact':assert r['result']['restore_codec_cost']['codec_bytes']==3*len(canonical(c)) and r['result']['restore_codec_cost']['dispatch_decode_bytes']==len(canonical(c))
  total[a]['fresh_restores']+=1
 elif kind=='refinement_state':
  state_refinements.append(r);refine.update(r['cost'])
 elif kind=='refinement_scores':
  l,t,i=r['lineage'],r['tick'],r['index'];assert r['fixed_scores']==refs[l,'projected',t,i] and r['exact_scores']==refs[l,'exact',t,i]
  errors=[abs(frac(x)-frac(y)) for x,y in zip(r['fixed_scores'],r['exact_scores'],strict=True)];assert errors==list(map(frac,r['absolute_errors']));max_score_error=max([max_score_error]+errors);refine.update(r['cost'])
 elif kind=='hostility':assert r['results']=={'competence_credit':False,'invalid_error_certificate_fatal':True,'unprotected_direction_rejected':True,'zero_innovation_refused':True}
 else:raise AssertionError(kind)

for r in state_refinements:
 l,t=r['lineage'],r['tick'];a=refs[l,'projected',t];b=refs[l,'exact',t]
 errors=[abs(F(x,S)-frac(y)) for n in ['current','history'] for row,rr in zip(a[n],b[n],strict=True) for x,y in zip(row,rr,strict=True)]
 assert frac(r['max_coordinate_error'])==max(errors);max_error=max(max_error,max(errors))
counts=collections.Counter(r['kind'] for r in rows);assert (counts['observation'],counts['query'],counts['fresh_restore'])==(896,13552,56)
assert len(rows)==42953 and counts['diagnostic']==5488 and counts['competence']==896 and certs==1280 and exactcerts==256
for a,s in summary['arms'].items():
 for k,v in total[a].items():assert s[k]==v,(a,k,s[k],v)
 assert s['cohorts']==cohorts[a]
 for cat in ['costs','observation_costs','query_costs','diagnostic_costs','fresh_restore_costs']:assert s[cat]==costs[a][cat],(a,cat)
 assert total[a]['observations']==128 and total[a]['fresh_restores']==8
 assert {k:v['queries'] for k,v in cohorts[a].items()}=={'known_current':912,'unknown_current':112,'window_history':488,'expired_history':424}
for k,v in refine.items():assert summary['evaluator_refinement_costs'][k]==v
peak=max(sum(96 for key in refs if len(key)==3 and key[0]==l and key[1]=='exact')+sum(len(v) for key,v in refs.items() if len(key)==4 and key[0]==l and key[1]=='exact') for l in range(4));assert summary['evaluator_refinement_costs']['retained_reference_scalar_peak']==peak
assert summary['counts']=={'observations':896,'queries':13552,'fresh_restores':56} and summary['errors']==summary['failures']==[]
print(json.dumps({'rows':len(rows),'counts':dict(counts),'fixed_bank_certificates':certs,'exact_bank_certificates':exactcerts,'rounding_certificates':roundings,'geometry_nonzero_pairs':geometry,'max_fixed_exact_coordinate_error':str(max_error),'max_fixed_exact_score_error':str(max_score_error),'max_abs_raw_target_error':max_target,'max_abs_raw_protected_drift':max_drift,'max_abs_direction_target_defect':max_direction_defect,'max_abs_direction_protected_dot':max_protected_dot,'refinement_costs':dict(refine),'reference_scalar_peak':peak,'arms':{a:{'cohorts':dict(cohorts[a]),'checked_totals':dict(total[a])} for a in total}},sort_keys=True,indent=2))
