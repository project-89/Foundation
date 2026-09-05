"""Read-only result attack: standard-library arithmetic, no rig imports or RNG."""
import hashlib
import json
import math
import subprocess
from pathlib import Path
from statistics import median
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[5]
WORK = 'lmw2-05130357ef59be7e98e7bb07710f35d0'
RROOT = ROOT / 'program/living_mind/work_objects' / WORK
OUT = ROOT / 'experiments/lm_core/results/nursery_cue_association_frontier_v1_4/governed-v1-4'
def read(p):
    return json.loads(p.read_text())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def same(a, b):
    if isinstance(b, dict):
        assert set(a) == set(b), (set(a), set(b))
        for k in b: same(a[k], b[k])
    elif isinstance(b, float):
        assert type(a) in (float, int) and abs(a-b) <= 1e-12 * max(1, abs(b)), (a,b)
    else: assert a == b, (a,b)
def artifact(a):
    p = ROOT / a['path']
    assert p.is_file() and not p.is_symlink()
    assert p.stat().st_size == a['bytes'] and sha(p) == a['sha256'], a['path']
receipt = read(RROOT/'run_receipt/b099c8348125c31de6bee09f1f62d9830dfbb834a13536131e8ea05b5091f4e3.json')
preimage = dict(receipt); digest = preimage.pop('object_sha256')
assert hashlib.sha256((json.dumps(preimage,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()).hexdigest() == digest
for a in receipt['inputs']+receipt['outputs']+[receipt['sealed_manifest']]: artifact(a)
publisher=read(ROOT/receipt['sealed_manifest']['path'])
for a in publisher['result']['corpus_inventory']: artifact(a)
stable=lambda x:(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
leaves=sorted(publisher['result']['corpus_inventory'],key=stable)
assert hashlib.sha256(stable(leaves)).hexdigest()==publisher['result']['corpus_merkle']['sha256']
assert publisher['result']['corpus_bytes']==sum(a['bytes'] for a in leaves)<5000000
candidate=read(RROOT/('candidate/'+receipt['candidate_sha256']+'.json'))
spec=read(RROOT/('work_spec/'+receipt['work_spec_sha256']+'.json'))
assert receipt['argv']==spec['exact_commands'][0]['argv'] and receipt['cwd']==spec['exact_commands'][0]['cwd']
assert receipt['execution']['environment_sha256']==spec['exact_commands'][0]['environment_sha256']
for commit in (candidate['candidate_commit'],candidate['prepublication_commit'],spec['prepublication_commit'],receipt['prepublication_commit']):
    subprocess.run(['git','merge-base','--is-ancestor',commit,'44b1d6b972e9bae58be4636e740a9a28e2e641cf'],cwd=ROOT,check=True)
for record in (candidate,spec,receipt):
    actual=subprocess.check_output(['git','rev-parse',record['prepublication_commit']+'^{tree}'],cwd=ROOT,text=True).strip()
    assert actual==record['prepublication_tree']
assert receipt['exit'] == {'exit_code':0,'signal':None,'timed_out':False}
assert receipt['executor']['actor_id'] == 'foundation-ci'
assert receipt['resources']['wall_seconds'] < 480
assert set(p.name for p in OUT.iterdir()) == {'result.json','EXPERIMENT_JOURNAL.md','output-manifest.json','COMPLETE.json'}
manifest, complete, r = (read(OUT/p) for p in ('output-manifest.json','COMPLETE.json','result.json'))
for a in manifest['files']:
    p=OUT/a['path']; assert sha(p)==a['sha256'] and p.stat().st_size==a['bytes']
assert complete['output_manifest_sha256']==sha(OUT/'output-manifest.json')
assert complete['result_sha256']==manifest['result_sha256']==sha(OUT/'result.json')
assert r['scientific_credit'] is False and complete['credit'] is False
for p,h in r['custody']['source_manifest'].items(): assert sha(ROOT/p)==h, p
prereg=read(ROOT/'experiments/lm_core/nursery_cue_association_frontier_v1_4/scientific_preregistration.json')
assert r['configuration']['master_seed_text']==prereg['execution']['master_seed_text']
assert len(r['units'])==4
for key,value in {'unit_count':4,'pulse_duration':20,'release_duration':20,'rk4_dt':.005,'direct_replicates':16,'direct_duration':12,'cue_strength':8,'association_drive_strength':8,'half_cue_strength':4,'pair_perturbation_rms':.1,'direct_perturbation_rms':.2,'training_stage_duration':.25,'training_target_clamp_schedule':[8,4,2,1],'dropout_source_mask':[True,False,True,False,True,False,True],'prefixes':[1,2,3,4,5],'frontier_prefixes':[2,3,4,5]}.items():
    assert r['configuration'][key]==value
assert set(r['training'])=={'1','2','3','4','5'}
for p in range(1,6):
    tr=r['training'][str(p)]
    assert tr['carrier_bytes_preserved'] is True and tr['presentation_count']==4*p
    assert tr['learning_rule']=='source_held_decaying_output_teacher_trace_half_life_20_then_literal_cnlms_mu_1'
    assert tr['target_order']==list(range(1,p+1)) and tr['target_clamp_schedule']==[8,4,2,1]
    assert len(tr['endpoint_receipts'])==4*p
    for i,(strength,t) in enumerate((s,t) for s in [8,4,2,1] for t in range(1,p+1)):
        x=tr['endpoint_receipts'][i]
        assert x['presentation']==i+1 and x['clamp_strength']==strength and x['target']==t and len(x['endpoint_sha256'])==64
counts=Counter(); metrics=defaultdict(list); pair_hashes={}; direct_hashes={}; by_prefix=defaultdict(Counter)
ARMS={'learned_correct','learned_no_cue','untrained_correct','learned_wrong','target_specific_oracle','learned_half_strength','learned_dropout'}
def endpoint(e,p,t):
    assert e['addresses']==list(range(1,p+1)) and e['requested']==t
    for kind in ('full','output'):
        v=e[kind+'_distance_by_address']; assert len(v)==p
        assert all(type(x) in (int,float) and math.isfinite(x) and x>=0 for x in v)
        order=sorted(range(p),key=lambda i:(v[i],i))
        margin=None if p==1 else v[order[1]]-v[order[0]]
        unique=margin is None or margin>1e-12
        assert e[kind+'_closest_address']==order[0]+1
        assert e[kind+'_requested_rank']==order.index(t-1)+1
        assert e[kind+'_unique'] is unique
        same(e[kind+'_margin_to_second'],margin)
    assert e['output_requested_error']==e['output_distance_by_address'][t-1]
    correct=e['output_unique'] and e['output_closest_address']==t
    assert e['requested_output_correct'] is correct
    assert len(e['state_sha256'])==64
    counts['endpoints_exactly_bound']+=1
    return e['output_distance_by_address'][t-1],correct
def summary(cue,release,nocue,untrained,oracle=False):
    n=len(cue); c=sum(x[1] for x in cue); q=sum(x[1] for x in release)
    ce=median(x[0] for x in cue); re=median(x[0] for x in release)
    def advantage(other): return median(1-max(a[0],1e-15)/max(b[0],1e-15) for a,b in zip(cue,other,strict=True))
    nc=median(1-a[0]/max(b[0],1e-15) for a,b in zip(cue,nocue,strict=True)) if oracle else advantage(nocue)
    ut=None if untrained is None else advantage(untrained)
    entry=c/n>=.75 and ce<=.25 and (oracle or (nc>=.30 and (ut is None or ut>=.30)))
    released=q/n>=.75 and re<=.25 and (c-q)/n<=.05+1e-15
    return dict(cue_correct=c,cue_fidelity=c/n,cue_output_error_median=float(ce),entry_passed=entry,paired_no_cue_relative_advantage_median=float(nc),paired_untrained_relative_advantage_median=None if ut is None else float(ut),release_correct=q,release_fidelity=q/n,release_fidelity_drop=(c-q)/n,release_output_error_median=float(re),release_passed=released,retained_entry_passed=entry and released,trial_count=n)
computed_units=[]
for uidx,u in enumerate(r['units']):
    assert u['unit_index']==uidx
    assert u['seed_commitment_sha256']==prereg['execution']['master_seed_commitments_sha256'][uidx]
    assert set(u['prefixes'])=={'1','2','3','4','5'}
    computed_prefixes=[]
    for p in range(1,6):
        row=u['prefixes'][str(p)]; assert set(row['targets'])=={str(t) for t in range(1,p+1)}
        ts=[]
        for t in range(1,p+1):
            target=row['targets'][str(t)]; ds=target['distractors']; expected=[6] if p==1 else [x for x in range(1,p+1) if x!=t]
            assert set(ds)==set(map(str,expected))
            cue=defaultdict(list); release=defaultdict(list)
            for d in expected:
                pair=ds[str(d)]; assert set(pair['arms'])==ARMS and pair['checksum_only'] is (p==1)
                assert pair['shared_carrier_sha256']==row['carrier_sha256']
                assert pair['trained_association_sha256']==r['training'][str(p)]['association_sha256']
                key=(uidx,t,d)
                assert pair_hashes.setdefault(key,pair['perturbation_sha256'])==pair['perturbation_sha256']
                for arm,a in pair['arms'].items():
                    cue[arm].append(endpoint(a['cue_end'],p,t)); release[arm].append(endpoint(a['release_end'],p,t))
                    if p>1:
                        counts[arm+'_cue_correct']+=cue[arm][-1][1]; counts[arm+'_release_correct']+=release[arm][-1][1]
                        metrics[arm+'_cue_errors'].append(cue[arm][-1][0]); metrics[arm+'_release_errors'].append(release[arm][-1][0])
                if p>1:
                    counts['frontier_pairs']+=1
                    l,n=cue['learned_correct'][-1][0],cue['learned_no_cue'][-1][0]
                    counts['both_no_cue_errors_at_floor']+=l<=1e-15 and n<=1e-15
            s=target['summary']; derived={}
            for label,arm in [('learned','learned_correct'),('learned_half_strength','learned_half_strength'),('learned_dropout','learned_dropout'),('oracle','target_specific_oracle'),('untrained','untrained_correct')]:
                ut=None if label in ('oracle','untrained') else cue['untrained_correct']
                z=summary(cue[arm],release[arm],cue['learned_no_cue'],ut,label=='oracle'); same(s[label],z); derived[label]=z
                if p>1:
                    for k in ('entry_passed','release_passed','retained_entry_passed'):
                        counts[label+'_'+k]+=z[k]; by_prefix[p][label+'_'+k]+=z[k]
                    for k in ('paired_no_cue_relative_advantage_median','paired_untrained_relative_advantage_median','cue_output_error_median','release_output_error_median'):
                        if z[k] is not None: metrics[label+'_'+k].append(z[k])
            wrong=sum(x[1] for x in release['learned_wrong'])/len(expected)
            same(s['wrong_cue'],dict(passed=wrong<=.25,release_target_correct=sum(x[1] for x in release['learned_wrong']),release_target_fidelity=wrong,trial_count=len(expected)))
            direct=s['direct']; ratio=direct['terminal_error_median']/max(direct['initial_error_median'],1e-15)
            same(direct['terminal_to_initial_median_ratio'],ratio); same(direct['fidelity'],direct['correct']/16)
            assert direct['replicates']==16
            dp=direct['correct']>=15 and ratio<=.1 and direct['terminal_error_median']<=.03
            assert direct['passed'] is dp
            key=(uidx,t); assert direct_hashes.setdefault(key,direct['perturbation_sha256'])==direct['perturbation_sha256']
            counts['direct_target_passes']+=dp; counts['direct_correct']+=direct['correct']; counts['direct_trials']+=16
            ts.append(dict(direct_passed=dp,learned_dropout_retained_passed=derived['learned_dropout']['retained_entry_passed'],learned_entry_passed=derived['learned']['entry_passed'],learned_half_strength_retained_passed=derived['learned_half_strength']['retained_entry_passed'],learned_retained_entry_passed=derived['learned']['retained_entry_passed'],oracle_entry_passed=derived['oracle']['entry_passed'],oracle_retention_passed=derived['oracle']['retained_entry_passed'],untrained_retained_passed=derived['untrained']['retained_entry_passed'],wrong_cue_passed=wrong<=.25))
        ps={k:all(x[k] for x in ts) for k in ts[0]}; ps['checksum_only']=p==1
        same(row['summary'],ps); computed_prefixes.append(ps)
    cp=computed_prefixes
    control={k:all(x[k] for x in (cp if k=='direct_passed' else cp[1:])) for k in ('direct_passed','oracle_entry_passed','oracle_retention_passed','wrong_cue_passed')}
    entry=[x['learned_entry_passed'] for x in cp[1:]]; retained=[x['learned_retained_entry_passed'] for x in cp[1:]]
    same(u['controls'],control); same(u['entry_pass'],entry); same(u['retained_entry_pass'],retained)
    same(u['degraded_cue'],{'dropout_retained_pass':[x['learned_dropout_retained_passed'] for x in cp[1:]],'half_strength_retained_pass':[x['learned_half_strength_retained_passed'] for x in cp[1:]]})
    computed_units.append(dict(controls=control,entry_pass=entry,retained_entry_pass=retained))
controls={k:all(u['controls'][k] for u in computed_units) for k in computed_units[0]['controls']}
entry=[all(u['entry_pass'][i] for u in computed_units) for i in range(4)]
retained=[all(u['retained_entry_pass'][i] for u in computed_units) for i in range(4)]
tokens=prereg['terminal_tokens_in_order']
def monotone(v): return all(v[i] or not any(v[i+1:]) for i in range(4))
if not all(controls.values()): terminal=tokens[next(i for i,k in enumerate(controls) if not controls[k])]
elif not monotone(entry) or not monotone(retained): terminal=tokens[4]
elif not any(entry): terminal=tokens[5]
elif not any(retained): terminal=tokens[6]
else: terminal=tokens[6+sum(retained)]
same(r['summary']['controls'],controls); same(r['summary']['entry_pass'],entry); same(r['summary']['retained_entry_pass'],retained)
same(r['summary']['degraded_cue'],{k:[all(u['degraded_cue'][k][i] for u in r['units']) for i in range(4)] for k in ('dropout_retained_pass','half_strength_retained_pass')})
assert r['summary']['terminal_token']==complete['terminal_token']==terminal
print(json.dumps(dict(terminal=terminal,controls=controls,units=computed_units,counts=counts,by_prefix=dict(by_prefix),ranges={k:[min(v),median(v),max(v)] for k,v in metrics.items()},input_count=len(receipt['inputs']),output_count=len(receipt['outputs']),source_count=len(r['custody']['source_manifest'])),sort_keys=True,indent=2))
