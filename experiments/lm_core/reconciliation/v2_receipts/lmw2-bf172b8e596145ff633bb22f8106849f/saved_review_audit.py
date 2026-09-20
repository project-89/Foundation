"""Independent saved-artifact audit; imports no learner or experiment code."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json, re, sys, collections

path=Path(sys.argv[1]); raw=path.read_bytes()
rows=[json.loads(line) for line in raw.splitlines(keepends=True) if line.endswith(b'\n')]
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
def digest(b):return sha256(b).hexdigest()
def q(v):
    f=F(*v);assert [f.numerator,f.denominator]==v
    assert max(abs(f.numerator).bit_length(),f.denominator.bit_length())<=128
    return f
def vec(v):return tuple(map(q,v))
def mat(v):return tuple(map(vec,v))
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),F(0))
def cue(l,k,key):
    h=sha256(b'RR03-B13-cue-v1\0RR03-B13-evaluation-v1\0'+l.to_bytes(4,'big')+k.encode()+key.to_bytes(2,'big')).digest()
    return tuple(F(1 if x&1 else -1,4) for x in h[:16])
def cp(h):
    b=bytes.fromhex(h);v=json.loads(b);assert canon(v)==b and len(b)<=32768
    if v['version']=='RR03-B13-linear-v1':
        for name in ['current','history']:
            m=mat(v[name]);assert len(m)==3 and all(len(w)==16 and all(abs(x)<=32 for x in w) for w in m)
        assert set(v)=={'version','mode','domain','lineage','clock','keys','tags','current','history'}
    return v
def bank(v):
    b=bytes.fromhex(v['bank']);assert b[:6]==b'R3CT01' and int.from_bytes(b[6:9],'little')==75 and b[9]==4
    assert b[10:16]==b'R3BK01' and int.from_bytes(b[16:18],'little')==128 and len(b)==412
    values=tuple(int.from_bytes(b[i:i+3],'little')-32768 for i in range(18,402,3));assert all(abs(x)<=32768 for x in values)
    seen=int.from_bytes(b[402:],'little');assert seen>>75==0
    return values,seen
def read(v,key,at):
    if v.get('arm')=='kv':
        return dict(v['current']).get(key) if at is None else next((val for t,k,val in v['records'] if (t,k)==(at,key)),None),None
    if v.get('arm')=='sh06':return None,None
    address=key if at is None and key in v['keys'] else None
    if at is not None:address=next((s for s,tag in enumerate(v['tags']) if tag==[key,at]),None)
    if address is None:return None,[]
    scores=[dot(w,cue(v['lineage'],'C' if at is None else 'H',address)) for w in mat(v['current' if at is None else 'history'])]
    bits=[1 if x>F(1,2) else 0 if x<F(-1,2) else None for x in scores]
    return None if None in bits else sum(b<<i for i,b in enumerate(bits)),scores
costs=collections.defaultdict(lambda:collections.defaultdict(dict))
def addcost(arm,category,detail):
    d=costs[arm][category]
    for k,v in detail.get('cost',{}).items():
        assert type(v)==int and v>=0
        d[k]=max(d.get(k,0),v) if k in ['workspace_slots_upper_bound','operation_limit'] else d.get(k,0)+v
    if 'tapes' in detail:
        a=detail['tapes'];d['generated_tape_bytes']=d.get('generated_tape_bytes',0)+a['bytes'];d['generated_tapes']=d.get('generated_tapes',0)+a['tapes']
states={};starts={};history=collections.defaultdict(list);truth=collections.defaultdict(dict);diagnostics=collections.defaultdict(dict);answers=collections.defaultdict(dict)
totals=collections.defaultdict(collections.Counter);cohorts=collections.defaultdict(lambda:collections.defaultdict(collections.Counter));certs=0;fresh={};geometries=[]
for r in rows:
 kind=r['kind']
 if kind=='geometry':
    l=r['lineage'];cs=[cue(l,'C',k) for k in range(8)];assert mat(r['cues'])==tuple(cs)
    pairs=[[i,j,[dot(cs[i],cs[j]).numerator,dot(cs[i],cs[j]).denominator]] for i in range(8) for j in range(i+1,8)]
    assert pairs==r['pairs'];nz=[(i,j) for i,j,x in pairs if x[0]]
    assert r['nonorthogonal_pairs']==len(nz) and r['gate']==(len(nz)>=14 and set(k for t in nz for k in t)==set(range(8)))
    geometries.append(len(nz))
 elif kind=='schedule':
    l=r['lineage'];initial=[sha256(b'RR03-B13-label-v1\0RR03-B13-evaluation-v1\0'+l.to_bytes(4,'big')+k.to_bytes(2,'big')).digest()[0]%8 for k in range(8)]
    assert r['events']==[[8*e+j+1,(3*j+e)%8,(initial[(3*j+e)%8]+3*e)%8] for e in range(4) for j in range(8)]
 elif kind=='started':
    starts[r['id']]=r
 elif kind=='observation':
    l,a,t,k,y=r['lineage'],r['arm'],r['tick'],r['key'],r['value'];sid=(l,a)
    oldhex=starts[r['id']]['checkpoint_hex'];old=cp(oldhex);new=cp(r['checkpoint_hex']);res=r['result']
    if sid in states:assert canon(states[sid])==bytes.fromhex(oldhex)
    assert digest(bytes.fromhex(oldhex))==res['before_sha256']
    pre=cp(res['pre_reset_checkpoint_hex']) if a=='reset' and t==16 else new
    assert digest(canon(pre))==res['after_sha256'];assert r['actual_revision']==(k in truth[sid]);assert t==len(history[sid])+1
    if old['version']=='RR03-B13-linear-v1':
        assert res['supplied_value']==(y^1 if a=='mismatch' else y)
        tags=[tag if tag is not None and t-tag[1]<4 else None for tag in old['tags']];slot=(t-1)%4;tags[slot]=None
        keys=list(old['keys']);expected=dict(old);expected.update(clock=t,keys=keys,tags=tags)
        opcount=192;codecs=3*len(bytes.fromhex(oldhex));codec_rats=288;maxprotect=0
        for name,kindcue,address in [('current','C',k),('history','H',slot)]:
            tr=res[name];ids=[z for z in keys if z!=k] if name=='current' else [s for s,tag in enumerate(tags) if tag is not None and s!=slot]
            c=cue(l,kindcue,address);assert vec(tr['cue'])==c;assert tr['reference_ids']==ids
            ps=[] if a=='delta' else [cue(l,kindcue,i) for i in ids]
            assert mat(tr['protected_cues'])==tuple(ps);assert tr['protected_ids']==([] if a=='delta' else ids)
            v=vec(tr['direction']);assert dot(c,v)==1 and q(tr['target_dot'])==1
            if a!='delta':
                basis=mat(tr['basis']);norms=vec(tr['basis_norms']);resid=vec(tr['residual']);energy=dot(resid,resid)
                assert q(tr['energy'])==energy==dot(c,resid) and energy>=F(1,64)
                assert all(dot(b,b)==n and n>0 for b,n in zip(basis,norms,strict=True))
                assert all(dot(b,basis[j])==0 for i,b in enumerate(basis) for j in range(i))
                assert all(dot(p,resid)==dot(p,v)==0 for p in ps)
                assert vec(tr['protected_dots'])==(F(0),)*len(ps)
                rebuilt=tuple(c[i]-sum(dot(c,b)/n*b[i] for b,n in zip(basis,norms,strict=True)) for i in range(16))
                assert resid==rebuilt and v==tuple(z/energy for z in resid)
                rank=0;gsops=0
                for p in ps:
                    proj=tuple(p[i]-sum(dot(p,b)/n*b[i] for b,n in zip(basis[:rank],norms[:rank],strict=True)) for i in range(16))
                    gsops+=66*rank+33
                    if any(proj):assert proj==basis[rank];rank+=1
                assert rank==len(basis)
                rr=len(basis);pp=len(ps)
                opcount+=gsops+66*rr+32+33*rr+33*rr*(rr-1)//2+33*pp+33+66*rr+16+1+32+32+32*pp+1+pp
                normalizer=energy
            else:
                normalizer=dot(c,c);assert q(tr['normalizer'])==normalizer and v==tuple(x/normalizer for x in c)
                opcount+=97
            maxprotect=max(maxprotect,len(ps))
            before=mat(old[name]);scores=tuple(dot(w,c) for w in before);errors=tuple(F(1 if res['supplied_value']>>bit&1 else -1)-s for bit,s in enumerate(scores))
            assert vec(tr['old_scores'])==scores and vec(tr['errors'])==errors
            candidate=tuple(tuple(x+e*d for x,d in zip(w,v,strict=True)) for w,e in zip(before,errors,strict=True))
            assert mat(tr['candidate'])==candidate
            opcount+=195
            assert tr['coordinate_bound_passed']==all(abs(x)<=32 for w in candidate for x in w)
            for bit,w in enumerate(candidate):
                rooms=tuple(F(32)-abs(x) for x in w);bounds=tuple(abs(before[bit][i])+abs(errors[bit])*abs(v[i]) for i in range(16))
                assert vec(tr['coordinate_headroom'][bit])==rooms and vec(tr['triangle_bounds'][bit])==bounds
                assert tr['triangle_headroom_premises'][bit]==[x<=32 for x in bounds]
                g=tr['gains'][bit];assert q(g['coefficient'])==errors[bit]/normalizer and q(g['floor_bound'])==64*abs(errors[bit])
                assert g['floor_bound_holds']==(abs(errors[bit]/normalizer)<=64*abs(errors[bit]))
                opcount+=6+2*int(errors[bit]<0)
                opcount+=sum(10+int(w[i]<0)+int(before[bit][i]<0)+int(errors[bit]<0)+int(v[i]<0) for i in range(16))
            assert tr['admitted']==(a!='zero')
            if tr['admitted']:
                expected[name]=tr['candidate']
                if name=='current':keys=sorted(set(keys+[k]));expected['keys']=keys
                else:tags[slot]=[k,t]
                codecs+=len(canon(expected));codec_rats+=96
            else:assert tr['refusal']=='writes_disabled'
            certs+=1
        assert expected==pre
        codecs+=len(canon(pre));codec_rats+=96
        if a=='reset' and t==16:assert new['keys']==[] and new['tags']==[None]*4 and new['clock']==0 and all(x==0 for n in ['current','history'] for w in mat(new[n]) for x in w)
        cost=res['cost'];assert cost['rational_operations']<=50000 and cost['workspace_slots_upper_bound']<=4096
        assert cost['rational_operations']==opcount,(r['id'],cost['rational_operations'],opcount)
        assert cost['workspace_slots_upper_bound']==1024+34*maxprotect
        assert cost['codec_bytes']==codecs and cost['codec_rationals']==codec_rats
        assert cost['metadata_scans']==8+len(old['keys'])
    elif a=='kv':
        latest=dict(old['current']);latest[k]=y
        assert new['current']==[list(x) for x in sorted(latest.items())] and new['records']==old['records']+[[t,k,y]] and new['clock']==t
        assert res['cost']['record_evictions']==res['cost']['attempted_record_evictions']==res['cost']['discarded_record_evictions']==0
    else:
        oldvals,seen=bank(old);newvals,newseen=bank(new)
        keys=sorted(set(old['keys']+[k]));tags=[tag if tag is not None and t-tag[1]<4 else None for tag in old['tags']];slot=(t-1)%4;tags[slot]=[k,t]
        assert new['keys']==keys and new['tags']==tags and new['clock']==t
        cc=collections.Counter();active=set()
        for name,address in [('current',k),('history',17+slot)]:
            assert res[name]['admitted']
            for i,b in enumerate(res[name]['bits']):
                atom=address*3+i;assert b['atom']==atom
                known=bool(seen&(1<<atom));prediction=b['prediction'];observed=bool(y>>i&1)
                mode,rounds=('acquire',2) if not known else ('reacquire',8) if prediction is None else ('revise',8) if prediction!=observed else ('agree',0)
                assert (b['mode'],b['rounds'])==(mode,rounds) and b['knownness_changed']==(not known)
                assert b['proposals']==rounds*4 and b['admitted_proposals']+b['saturations']==b['proposals']
                assert 0<=b['changed_coordinates']<=b['admitted_proposals']
                assert b['endpoint_samples']==8192+rounds*4*32768 and b['provided_training_bytes']==32*589824 and b['used_training_bytes']==rounds*4*589824
                for field in ['proposals','admitted_proposals','saturations','changed_coordinates','endpoint_samples','provided_training_bytes','used_training_bytes']:cc[field]+=b[field]
                seen|=1<<atom
                ranked=sorted((sha256(b'RR03-B1-cue-v1\0'+atom.to_bytes(2,'little')+j.to_bytes(2,'little')).digest(),j) for j in range(128));active.update(j for h,j in ranked[:4])
        assert seen==newseen and all(oldvals[j]==newvals[j] for j in range(128) if j not in active)
        for field,n in cc.items():assert res['cost'][field]==n
        ta=res['tapes'];assert ta['tapes']==198 and ta['bytes']==6*(147456+32*589824)
        assert len(bytes.fromhex(ta['nonce']))==32 and len(bytes.fromhex(ta['digest_chain']))==32
    history[sid].append((t,k,y));truth[sid][k]=y;states[sid]=new
    totals[a]['observations']+=1
    for name in ['current','history']:totals[a][name+'_admissions']+=res[name]['admitted']
    addcost(a,'costs',res)
 elif kind in ['diagnostic','query']:
    l,a,t,*tail=r['id'].split(':');l=int(l);t=int(t);sid=(l,a);state=states.get(sid)
    assert state is not None
    assert starts[r['id']]['checkpoint_sha256']==digest(canon(state))
    at=r.get('at');actual,scores=read(state,r['key'],at)
    if a!='sh06':
        assert actual==r['actual']
        if scores is not None:assert vec(r['detail']['scores'])==tuple(scores)
    else:
        bits=r['detail']['bits'];dec=[v['decision'] for v in bits]
        assert r['actual']==(None if not bits or None in dec else sum(int(x)<<i for i,x in enumerate(dec)))
        assert all(0<=v['positives']<=v['samples'] for v in bits)
        for bit in bits:
            n=bit['positives'];assert bit['samples']==8192 and bit['decision']==(True if 128*n>64*8192 else False if 128*n<62*8192 else None)
        if bits:
            ta=r['detail']['tapes'];assert ta['tapes']==3 and ta['bytes']==3*147456 and len(bytes.fromhex(ta['nonce']))==32
    if kind=='diagnostic':
        assert r['expected']==truth[sid][r['key']];diagnostics[(sid,t)][r['key']]=r['actual']==r['expected'];addcost(a,'diagnostic_costs',r['detail'])
    else:
        idx=int(tail[-1]);hist=history[sid]
        if idx<8:assert r['key']==idx and at is None;expected=truth[sid].get(idx);cohort='known_current' if idx in truth[sid] else 'unknown_current'
        else:
            tt,kk,expected=list(reversed(hist[-8:]))[idx-8];assert (r['key'],at)==(kk,tt);cohort='window_history' if t-tt<4 else 'expired_history'
        assert r['expected']==expected and r['cohort']==cohort and r['correct']==(r['actual']==expected)
        if at is None:answers[(sid,t)][r['key']]=r['correct']
        cohorts[a][cohort]['queries']+=1;cohorts[a][cohort]['correct']+=r['correct'];addcost(a,'costs',r['detail'])
 elif kind=='competence':
    sid=(r['lineage'],r['arm']);t=r['tick'];a=r['arm'];key=history[sid][-1][1]
    want=[]
    for k,before in sorted(diagnostics[(sid,t)].items()):
        after=answers[(sid,t)][k];label=('correct_held' if after else 'correct_lost') if before else ('incorrect_gained' if after else 'incorrect_held')
        want.append({'key':k,'transition':label});totals[a]['unchanged_'+label]+=1
    assert r['unchanged']==want and r['target_correct']==answers[(sid,t)][key]
    totals[a]['current_'+('acquisitions' if t<=8 else 'revisions')+'_correct']+=r['target_correct']
 elif kind=='fresh_restore_started':fresh[(r['lineage'],r['arm'],r['tick'])]=r
 elif kind=='fresh_restore':
    l,a,t=r['lineage'],r['arm'],r['tick'];start=fresh[(l,a,t)];v=states[(l,a)]
    nonce=digest(b'RR03-B13-restore-v1\0'+l.to_bytes(4,'big')+a.encode()+b'\0'+t.to_bytes(2,'big'))
    assert r['nonce']==start['nonce']==nonce and start['checkpoint_hex']==r['result']['checkpoint_hex']==canon(v).hex()
    assert r['checkpoint_sha256']==digest(canon(v)) and r['requests']==start['requests']
    expectedreq=[[k,None] for k in range(8)]+[[k,tt] for tt,k,y in reversed(history[(l,a)][-4:])];assert r['requests']==expectedreq
    if a!='sh06':assert r['result']['answers']==[read(v,k,at)[0] for k,at in expectedreq]
    for detail in r['result']['details']:
        for _ in range(2):addcost(a,'fresh_restore_costs',detail)
    if 'tapes' in r['result']:
        for _ in range(2):addcost(a,'fresh_restore_costs',{'tapes':r['result']['tapes']})
    assert r['passed'];totals[a]['fresh_restores']+=1
summarypath=path.with_name('summary.json')
if summarypath.exists():
 s=json.loads(summarypath.read_bytes())
 assert len(rows)==40889 and len([r for r in rows if r['kind']=='observation'])==896 and len([r for r in rows if r['kind']=='query'])==13552 and len([r for r in rows if r['kind']=='fresh_restore'])==56
 assert len([r for r in rows if r['kind']=='started'])==len(starts)
 for a,v in s['arms'].items():
    assert totals[a]['observations']==128 and totals[a]['fresh_restores']==8
    assert {k:v['queries'] for k,v in cohorts[a].items()}=={'known_current':912,'unknown_current':112,'window_history':488,'expired_history':424}
 for a,v in s['arms'].items():
    for k,n in totals[a].items():assert v[k]==n,(a,k,n,v[k])
    assert v['cohorts']==cohorts[a],a
    for cat in ['costs','diagnostic_costs','fresh_restore_costs']:assert v[cat]==costs[a][cat],(a,cat)
 assert s['counts']=={'observations':sum(v['observations'] for v in totals.values()),'queries':sum(v['queries'] for a in cohorts.values() for v in a.values()),'fresh_restores':sum(v['fresh_restores'] for v in totals.values())}
print(json.dumps({'complete_lines':len(rows),'certificates':certs,'geometry_nonzero_pairs':geometries,'counts':dict(collections.Counter(r['kind'] for r in rows)),'arms':{a:{**dict(v),'cohorts':dict(cohorts[a])} for a,v in totals.items()},'summary_checked':summarypath.exists()},sort_keys=True))
