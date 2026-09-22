"""Independent saved-only B15 qualification audit; no owner imports or dynamics."""
import hashlib, json, math, re, struct, subprocess, tomllib
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parents[5]
B=ROOT/'experiments/lm_core/substrate_hybrid/rr03_b15_oscillator_readout_v1'
A=B/'artifacts/qualification_v1'
WORK='lmw2-7be9b49d1ba3148983d9768099d05f56'
CAND='73fb03c518ddd147f3b5c554295f7d5716ba8e039e03d1d707470c6b035e074b'
R=Path('/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation/.git/foundation-coordination-v1/research-runtime-v1/runs')/WORK/'20260922T070219Z-99d05f56-qualify-rr03-b15-phase-r-26e4da1a'
def sha(b): return hashlib.sha256(b).hexdigest()
def obj(p): return json.loads(p.read_bytes())
def bits(x): return struct.unpack('<I',struct.pack('<f',x))[0]
def f32(x): return struct.unpack('<f',struct.pack('<f',x))[0]
def unbits(x): return struct.unpack('<f',struct.pack('<I',x))[0]
S=2**24
pins=obj(B/'source_pins.json'); external=obj(B/'external_pins.json')
for path,h in pins.items(): assert sha((ROOT/path).read_bytes())==h,path
for path,h in external.items(): assert sha(Path(path).read_bytes())==h,path
assert sha((B/'source_pins.json').read_bytes())=='3a0be8be67c2372cf07bbbbd56ef753fec8981f5a374ae66cc015da4c005c285'
candidate=obj(ROOT/f'program/living_mind/work_objects/{WORK}/candidate/{CAND}.json')
for row in candidate['content_inventory']:
    data=(ROOT/row['path']).read_bytes(); assert len(data)==row['bytes'] and sha(data)==row['sha256']
for path,info in obj(A/'manifest.json').items():
    data=(A/path).read_bytes(); assert len(data)==info['bytes'] and sha(data)==info['sha256']
summary=obj(A/'summary.json'); native=obj(R/'receipt.json')
for stream in ('stdout','stderr'):
    data=(R/(stream+'.txt')).read_bytes()
    assert sha(data)==native[stream]['sha256'] and len(data)==native[stream]['bytes']
    assert not native[stream+'_truncated']
assert native['exit_code']==0 and not native['lifecycle_errors'] and not native['cleanup']['errors']
assert native['cleanup']['handoff_event_committed'] and native['source_commit_after']=='0e3b80ed166800c11c9ca5074044cccf6fd29764'
assert native['actual_environment']['sha256']==native['expected_environment_sha256']
lock=tomllib.loads((B/'rust/Cargo.lock').read_text())
locked={(p['name'],p['version']):p.get('checksum') for p in lock['package']}
built=set(re.findall(r'^\s*Compiling (\S+) v(\S+)',(R/'stderr.txt').read_text(),re.M))
active={(d['name'],d['version']) for d in summary['dependencies'] if d['built']}
assert built==active|{('b15-phase-reader','0.1.0')} and len(active)==23
assert {d['name'] for d in summary['dependencies'] if not d['built']}=={'wasi','zerocopy-derive'}
for d in summary['dependencies']:
    assert locked[d['name'],d['version']]==d['checksum']
    if d['built']:
        archive=Path('/Users/parzival/.cargo/registry/cache/index.crates.io-1949cf8c6b5b557f')/(d['name']+'-'+d['version']+'.crate')
        assert sha(archive.read_bytes())==d['checksum']
assert summary['build']['target_bytes']<512*1024**2 and summary['peak_observed_rss_bytes']<2*1024**3
assert summary['seconds']<780 and native['resources']['wall_seconds']<900
rawq=(A/'requests.jsonl').read_bytes().splitlines(); rawr=(A/'responses.jsonl').read_bytes().splitlines()
assert len(rawq)==len(rawr)==77
responses=[json.loads(x) for x in rawr]; saved=obj(A/'audit.json')
assert len(saved)==77 and all(x['passed'] for x in saved)
assert sum(r['status']=='ok' for r in responses)==65
assert all(responses[i]['status']=='rejected' for i in range(64,76))
assert b'expected' in rawq[71] and rawq[72].count(b'"steps"')==2
assert b'0.0' in rawq[73] and rawq[74].endswith(b'x') and rawq[75]==b' '*16385
assert rawq[76]==rawq[3] and rawr[76]==rawr[3]
maxerr=F(0); maxstep=F(0); worst=None; totals={}; rng=set(); scores_by_case={}
for i,(raw,response) in enumerate(zip(rawq,responses)):
    if 64<=i<76: continue
    q=json.loads(raw); state=response['state']; cost=response['cost']
    assert set(q)=={'weights','signs','mode','steps'}
    assert state['weights']==q['weights'] and state['signs']==q['signs'] and state['mode']==q['mode']
    case=i//3 if i<48 else i-48 if i<64 else 1
    expected=[0]*16; signs=[1]*16
    if case in (1,2): expected[0]=(4 if case==1 else -4)*S
    elif case in (3,4): expected=[(32 if case==3 else -32)*S]*16
    elif case in (5,14): expected=[32*S if j%2==0 else (-32*S if case==5 else 1-32*S) for j in range(16)]
    elif case==6: expected=[32*S]*16; signs=[1 if j%2==0 else -1 for j in range(16)]
    elif 7<=case<=12: expected[0]=[2*S,-2*S,2*S+4,2*S-4,-2*S+4,-2*S-4][case-7]
    elif case==13: expected=[1]*16
    matrix=[expected]*3 if case!=15 else [[4*S*(b+1) if j==b else 0 for j in range(16)] for b in range(3)]
    assert q['weights']==matrix and q['signs']==signs
    mode=['evolved','frozen','severed'][i%3] if i<48 else 'evolved'
    steps=1 if 48<=i<64 else 512
    assert q['mode']==mode and q['steps']==steps
    calls=0 if mode=='frozen' else steps
    for key,value in {'solver_calls':calls,'node_updates':36*calls,'edge_sines':198*calls,'normal_samples':36*calls,'phase_remainders':72*calls,'clamp_assignments':33+66*calls,'weight_conversions':0 if mode=='severed' else 192,'decoder_tans':3,'input_bytes':len(raw),'signed_coordinates':48,'rail_coefficients':96,'anchors':3,'directed_edges':198}.items():
        assert cost[key]==value,(i,key)
    for key,value in cost.items(): totals[key]=totals.get(key,0)+value
    rng.add((calls,cost['rng_u32'],cost['rng_u64'],cost['rng_fill_bytes']))
    g=state['graph']; k=state['coupling']; phase=state['phase']
    assert g['n_nodes']==phase['n']==36 and g['n_edges']==k['n_edges']==198
    assert g['row_ptr'][0]==0 and g['row_ptr'][-1]==198 and len(g['row_ptr'])==37
    assert k['k_slow']==[0.0]*198 and k['k_succ']==[] and k['k_min']==0 and k['k_max']==10
    observed={}
    for node in range(36):
        ns=[]
        for e in range(g['row_ptr'][node],g['row_ptr'][node+1]):
            u,v=g['src'][e],g['dst'][e]; assert u==node
            o,c=(u,v) if u>=33 else (v,u)
            assert 33<=o<36 and 0<=c<33
            w=matrix[o-33][c%16] if c<32 else 0
            kval=1.0 if c==32 else 0.0 if mode=='severed' else f32(max(w if c<16 else -w,0))/2**33
            assert k['k_fast'][e]==kval
            observed[u,v]=kval;ns.append(v)
        assert len(ns)==len(set(ns)) and set(ns)==(set(range(33)) if node>=33 else {33,34,35})
    assert len(observed)==198 and all(observed[v,u]==value for (u,v),value in observed.items())
    assert phase['omega']==[0.0]*36 and phase['amplitude']==[1.0]*36
    assert state['config']=={'dt':0.0625,'substeps':1,'noise_d':0.0,'per_node_noise':None,'drive_scale':0.0}
    pb=response['phase_bits']; assert len(pb)==36
    assert [bits(x) for x in phase['theta']]==pb
    pos=unbits(0x3fc90fdb);neg=f32(3*pos)
    rails=[pos if s==1 else neg for s in signs]+[neg if s==1 else pos for s in signs]+[0.0]
    assert pb[:33]==[bits(x) for x in rails]
    trace=response['trace'];assert [t['step'] for t in trace]==[0]+[2**j for j in range(10) if 2**j<=calls]
    assert trace[0]['bits']==[0,0,0] and trace[-1]['bits']==pb[33:]
    angles=[unbits(x) for x in pb[33:]]
    angles=[a-unbits(0x40c90fdb) if a>unbits(0x40490fdb) else a for a in angles]
    assert all(math.isfinite(a) and abs(a)<=1 for a in angles) and angles==response['signed_angles']
    scores=[128*math.tan(a) for a in angles]
    assert all(abs(a-b)<=2*math.ulp(b) for a,b in zip(response['scores'],scores))
    decoded=sum(1<<b for b,x in enumerate(response['scores']) if x>0.5) if all(abs(x)>0.5 for x in response['scores']) else None
    assert response['answer']==decoded
    exact=[F(sum(w*s for w,s in zip(row,signs)),4*S) for row in matrix]
    assert saved[i]['exact_scores']==[[z.numerator,z.denominator] for z in exact]
    if mode!='evolved': assert scores==[0.0]*3 and decoded is None
    elif steps==512:
        es=[abs(F(x)-z) for x,z in zip(scores,exact)]
        assert saved[i]['errors']==[[e.numerator,e.denominator] for e in es]
        for e in es:
            assert e<=F(1,64)
            if e>maxerr:maxerr=e;worst=i
        scores_by_case[case]=(scores,exact)
        if all(min(abs(z-F(1,2)),abs(z+F(1,2)))>F(1,64) for z in exact):
            want=sum(1<<b for b,z in enumerate(exact) if z>F(1,2)) if all(abs(z)>F(1,2) for z in exact) else None
            assert decoded==want
    else:
        for a,z in zip(angles,exact):
            err=abs(F(a)-z/2048);assert err<=F(1,2**19);maxstep=max(maxstep,err)
    text=rawr[i].decode(); decoder=json.JSONDecoder()
    for field in ('state','trace'):
        start=text.index('"'+field+'":')+len(field)+3
        _,end=decoder.raw_decode(text,start)
        assert len(text[start:end].encode())==response[field+'_bytes']
    scratch=response['scratch']
    for key,value in {'solver_drift_f32':36,'clamps_f32':33,'input_edge_pairs_u32':99,'reverse_map_u32':198,'graph_construction_degree_u32':36,'graph_construction_offset_u32':36,'input_buffer_limit_bytes':16384}.items():assert scratch[key]==value
for case in (1,2,3,4,15):
    sc,z=scores_by_case[case];assert all(abs(F(x)-y)<abs(y) for x,y in zip(sc,z))
assert summary['transport_bytes']=={'requests':sum(len(x)+1 for x in rawq),'responses':sum(len(x)+1 for x in rawr)}
assert summary['response_bytes']==[len(x)+1 for x in rawr]
assert summary['received_responses']==summary['completed_requests']==77 and summary['fixture_failures']==0
assert summary['rulers']==[True]*4
stdout=(R/'stdout.txt').read_text().splitlines(); emitted=[];quiescence=[];samples=[]
for line in stdout:
    if not line.startswith('{'):continue
    x=json.loads(line)
    if x.get('status') in ('ok','rejected','execution_failed'):emitted.append(x)
    if 'rr01_group_quiescence' in x:quiescence.append(x['rr01_group_quiescence'])
    if 'rr01_resource_sample' in x:samples.append(x['rr01_resource_sample'])
assert emitted==responses and len(quiescence)==3
assert all(q['leader_returncode']==0 and q['empty_censuses']>=2 and not q['term_sent'] and not q['kill_sent'] for q in quiescence)
print(json.dumps({'status':'PASS','source_pins':len(pins),'external_pins':len(external),'active_crates':len(active),'requests':77,'valid':65,'invalid':12,'one_step':16,'evolved512':17,'null512':32,'max_score_error':str(maxerr),'max_score_error_float':float(maxerr),'worst_request_index':worst,'max_one_step_error':str(maxstep),'total_costs':totals,'rng_counts':sorted(rng),'quiescence':len(quiescence),'resource_samples':len(samples),'native_wall_seconds':native['resources']['wall_seconds'],'internal_seconds':summary['seconds']},sort_keys=True,indent=2))
