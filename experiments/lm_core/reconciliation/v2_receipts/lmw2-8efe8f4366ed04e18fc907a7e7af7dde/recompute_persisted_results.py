"""Read-only independent arithmetic; no experiment import, RNG or evolution."""
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import numpy as np

ROOT = Path(__file__).resolve().parents[5]
WORK = 'lmw2-8efe8f4366ed04e18fc907a7e7af7dde'
SPEC = 'dc1cd90b69166053badfd4a32ccf7247e22b6805e72b3c0a7e27ead9d70ca03e'
CANDIDATE = 'f44a71daa60d6da6e44266d8b81d423ce0a281ec87c469687882b77e47529fd2'
P = ROOT / 'experiments/lm_core/nursery_arbitrary_association_v1'
def read(path):
    return json.loads(path.read_bytes())
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)
def stable(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode()
def authenticate(obj):
    preimage = dict(obj)
    expected = preimage.pop('object_sha256')
    assert sha(stable(preimage)) == expected
def digest(a):
    a = np.ascontiguousarray(a, dtype='<f8')
    assert np.isfinite(a).all()
    return sha(a.tobytes())
def matrix_digest(a):
    return digest(np.stack((a.real, a.imag), axis=-1))
def matrix(rec):
    a = np.asarray(rec['real']) + 1j*np.asarray(rec['imag'])
    assert a.shape == (7, 7) and np.isfinite(a).all()
    assert matrix_digest(a) == rec['sha256']
    assert abs(np.linalg.norm(a)-rec['frobenius_norm']) <= 1e-13
    return a
def same(a, b, path=''):
    if isinstance(b, dict):
        assert a.keys() == b.keys(), path
        for key in b:
            same(a[key], b[key], path+'/'+key)
    elif isinstance(b, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            same(x, y, path+'/'+str(i))
    elif isinstance(b, (float, np.floating)):
        assert np.isfinite(a) and abs(a-b) <= 1e-13, (path, a, b)
    else:
        assert a == b, (path, a, b)

objects = ROOT / 'program/living_mind/work_objects' / WORK
c = read(objects/'candidate'/f'{CANDIDATE}.json')
s = read(objects/'work_spec'/f'{SPEC}.json')
authenticate(c)
authenticate(s)
assert c['work_spec_sha256'] == SPEC and c['work_id'] == WORK
assert git('rev-parse', c['candidate_commit']+'^{tree}').decode().strip() == c['candidate_tree']
for row in c['content_inventory']:
    raw = (ROOT/row['path']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['path']
    assert git('show', c['candidate_commit']+':'+row['path']) == raw
    assert git('rev-parse', c['candidate_commit']+':'+row['path']).decode().strip() == row['git_blob']
raw = (P/'artifacts/result.json').read_bytes()
assert len(raw) == 7435937 and sha(raw) == 'd02d1fe95adb6947ad212c6cd2a3b59e8b83703c9ec66e679a754fb81c715f9c'
r = json.loads(raw)
p = read(P/'protocol.json')
assert p == r['protocol']
assert not r['scientific_credit'] and not r['capability_credit']
assert r['source_commit'] == '0d8099f47e93fea50b0a3cc79da48b3bd34c391d'
for path, h in r['source_sha256'].items():
    assert sha((ROOT/path).read_bytes()) == h
    assert sha(git('show', r['source_commit']+':'+path)) == h
assert not git('diff', '5cfb3b9c4b3286a7f5fe207e36f89da0c7edeced', r['source_commit'], '--',
               str(P.relative_to(ROOT)), 'experiments/lm_core/nursery_cue_association_frontier_v1_2/model.py')
git('merge-base', '--is-ancestor', '7a0e73cd', r['source_commit'])
attempt = read(P/'artifacts/attempt.json')
assert attempt == {k:r[k] for k in ('protocol', 'source_commit', 'source_sha256')}
focused = c['focused_receipts'][0]
fr = read(ROOT/focused['receipt_path'])
assert sha((ROOT/focused['receipt_path']).read_bytes()) == focused['receipt_sha256']
assert fr['exit_code'] == 0 and fr['passed'] and focused['passed']
assert fr['authority_commit'] == r['source_commit']
assert fr['argv'] == read(P/'manifest.json')['command']['argv']
assert fr['actual_environment']['sha256'] == fr['expected_environment_sha256'] == focused['environment_sha256']
assert fr['stderr']['bytes'] == 0 and fr['stdout']['bytes'] == 341

def wrap(a):
    return (a+np.pi) % (2*np.pi)-np.pi
templates = [wrap(2*np.pi*t*(np.arange(14)%7)/7) for t in range(1,6)]
def receipt(theta, requested):
    expected = {'addresses':list(range(1,6)), 'requested':requested, 'state_sha256':digest(theta)}
    for prefix, nodes in [('full',range(14)), ('output',range(7,14))]:
        i,j = np.array(list(itertools.combinations(nodes,2))).T
        distances = [float(np.sqrt(np.mean(wrap((theta[j]-theta[i])-(t[j]-t[i]))**2))) for t in templates]
        order = sorted(range(5), key=lambda q:(distances[q],q+1))
        margin = distances[order[1]]-distances[order[0]]
        expected.update({prefix+'_distance_by_address':distances, prefix+'_closest_address':order[0]+1,
                         prefix+'_margin_to_second':margin, prefix+'_requested_rank':order.index(requested-1)+1,
                         prefix+'_unique':bool(margin>1e-12)})
        if prefix == 'output':
            expected['output_requested_error'] = distances[requested-1]
            expected['requested_output_correct'] = bool(margin>1e-12 and order[0]+1==requested)
    return expected

learned = {}
max_update_residual = 0.
for h, mapping in p['histories'].items():
    t = r['training'][h]
    assert t == read(P/'artifacts'/f'training_{h}.json')
    assert t['mapping'] == mapping and t['carrier_sha256'] == r['carrier_sha256']
    prior = matrix(t['initial_association'])
    assert np.array_equal(prior,np.zeros((7,7)))
    schedule = list(itertools.product([8,4,2,1], range(1,6)))
    assert len(t['presentations']) == len(schedule) == 20
    for index, (q, (clamp,cue)) in enumerate(zip(t['presentations'],schedule)):
        assert q['presentation'] == index+1 and q['clamp'] == clamp
        assert q['cue'] == cue and q['taught'] == mapping[cue-1]
        assert np.array_equal(q['initial_state'],np.zeros(14))
        for key in ['transient_state','completed_state']:
            state = np.array(q[key])
            assert state.shape == (14,) and np.isfinite(state).all()
        assert matrix_digest(prior) == q['association_before_sha256']
        phase = np.array(q['completed_state'])
        x,y = np.exp(1j*phase[:7]),np.exp(1j*phase[7:])
        expected = prior + 7*np.outer(y-prior@x/7,np.conj(x))/np.vdot(x,x).real
        actual = matrix(q['association_after'])
        residual = float(np.max(np.abs(actual-expected)))
        assert residual <= 1e-12
        assert np.linalg.norm(actual@x/7-y)/np.sqrt(7) <= 1e-12
        max_update_residual = max(max_update_residual,residual)
        prior = actual
    learned[h] = matrix(t['final_association'])
    assert np.array_equal(learned[h],prior)
assert not np.array_equal(learned['H1'],learned['H2'])

def turnover(rows):
    a = np.array([q['cue']['requested_output_correct'] for q in rows])
    b = np.array([q['release']['requested_output_correct'] for q in rows])
    return dict(retained=int(sum(a&b)),lost=int(sum(a&~b)),gained=int(sum(~a&b)),neither=int(sum(~a&~b)))
def counts(rows):
    return {ep:sum(q[ep]['requested_output_correct'] for q in rows) for ep in ['cue','release']}

unit_stats = []
failures = []
all_records = []
gates = dict(oracle_entry=True, learned_entry=True, entry_advantage=True, entry_experience=True,
             release_absolute_and_drop=True, release_advantage=True, release_experience=True)
assert [u['seed_text'] for u in r['units']] == p['seed_text']
for u in r['units']:
    seed = u['seed_text']
    assert u == read(P/'artifacts'/f'bank_{seed}.json')
    assert read(P/'artifacts'/f'inputs_{seed}.json') == {k:u[k] for k in ('initial_states','random_base')}
    bank = np.array(u['initial_states'])
    assert bank.shape == (8,14) and np.all(bank>=-np.pi) and np.all(bank<np.pi)
    assert digest(bank) == u['bank_sha256']
    base = matrix(u['random_base'])
    assert np.allclose(np.abs(base),1,rtol=0,atol=1e-15)
    for h in p['histories']:
        for name,b in [('fixed_copy',np.eye(7)),('random_phase',base)]:
            a = matrix(u['null_matrices'][h][name])
            assert np.allclose(a,b*np.linalg.norm(learned[h])/np.linalg.norm(b),rtol=0,atol=1e-13)
            assert abs(np.linalg.norm(a)-np.linalg.norm(learned[h]))<1e-12
    rows = u['records']
    keys = {(q['history'],q['cue_address'],q['start'],q['arm']):q for q in rows}
    assert len(rows) == len(keys) == 480
    assert set(keys) == set(itertools.product(p['histories'],range(1,6),range(8),p['arms']))
    for (h,cue,start,arm),q in keys.items():
        target = p['histories'][h][cue-1]
        assert q['requested'] == target and q['initial_sha256'] == digest(bank[start])
        for ep in ['cue','release']:
            theta = np.array(q[ep+'_state'])
            assert theta.shape == (14,) and np.isfinite(theta).all()
            computed = receipt(theta,target)
            same(q[ep],computed)
            q[ep] = computed
            if arm == 'learned_no_cue':
                assert np.array_equal(theta, keys[(h,1,start,arm)][ep+'_state'])
            if arm == 'untrained_correct':
                assert np.array_equal(theta, keys[('H1',cue,start,arm)][ep+'_state'])
    summary = {'histories':{},'paired_experience_accuracy':{}}
    stats = {'seed':seed,'histories':{}}
    for h in p['histories']:
        summary['histories'][h] = {}
        stats['histories'][h] = {}
        for arm in p['arms']:
            ars = [q for q in rows if q['history']==h and q['arm']==arm]
            groups = {}
            for cue in range(1,6):
                qs = [q for q in ars if q['cue_address']==cue]
                ns = counts(qs)
                acc = {ep:n/8 for ep,n in ns.items()}
                errors = {ep:float(np.median([q[ep]['output_requested_error'] for q in qs])) for ep in ns}
                groups[str(cue)] = dict(accuracy=acc,median_error=errors,turnover=turnover(qs),
                    entry=ns['cue']>=6 and errors['cue']<=.25,
                    retention=ns['release']>=6 and errors['release']<=.25 and ns['cue']<=ns['release'])
                if arm in ['learned_correct','teacher_oracle'] and not groups[str(cue)]['retention']:
                    failures.append(dict(seed=seed,history=h,cue=cue,arm=arm,counts=ns,median_error=errors))
            ns = counts(ars)
            summary['histories'][h][arm] = dict(cues=groups,accuracy={ep:n/40 for ep,n in ns.items()},
                turnover=turnover(ars),entry=all(g['entry'] for g in groups.values()),
                retention=all(g['retention'] for g in groups.values()))
            stats['histories'][h][arm] = dict(counts=ns,turnover=turnover(ars),
                max_group_error={ep:max(g['median_error'][ep] for g in groups.values()) for ep in ns})
        sh = summary['histories'][h]
        gates['oracle_entry'] &= sh['teacher_oracle']['entry']
        gates['learned_entry'] &= sh['learned_correct']['entry']
        gates['release_absolute_and_drop'] &= sh['learned_correct']['retention']
        for ep,gate in [('cue','entry_advantage'),('release','release_advantage')]:
            lc = stats['histories'][h]['learned_correct']['counts'][ep]
            for null in p['null_arms']:
                gates[gate] &= lc-stats['histories'][h][null]['counts'][ep]>=12
        assert all(sh['learned_no_cue']['accuracy'][ep] <= .2 for ep in ['cue','release'])
    for cue in range(1,6):
        pair = {}
        for ep,gate in [('cue','entry_experience'),('release','release_experience')]:
            n = 0
            for i in range(8):
                a,b = [keys[(h,cue,i,'learned_correct')] for h in p['histories']]
                assert a['requested'] != b['requested'] and a['initial_sha256']==b['initial_sha256']
                n += a[ep]['requested_output_correct'] and b[ep]['requested_output_correct']
            pair[ep] = n/8
            gates[gate] &= n>=6
        summary['paired_experience_accuracy'][str(cue)] = pair
    same(u['summary'],summary)
    unit_stats.append(stats)
    all_records.extend(rows)
assert gates == r['gates']
token = next((p['terminal_priority'][i] for i,g in enumerate(list(gates)[:4]) if not gates[g]),
             p['terminal_priority'][4] if not all(list(gates.values())[4:]) else p['terminal_priority'][5])
assert token == r['terminal']
totals,confusions = {},{}
for arm in p['arms']:
    ars = [q for q in all_records if q['arm']==arm]
    assert len(ars) == 320
    totals[arm] = dict(counts=counts(ars),turnover=turnover(ars))
    confusions[arm] = {}
    for h in p['histories']:
        confusions[arm][h] = {}
        for ep in ['cue','release']:
            table = np.zeros((5,6),dtype=int)
            for q in ars:
                if q['history']==h:
                    # Rows are source cues; columns output1..5, then nonunique.
                    col = q[ep]['output_closest_address']-1 if q[ep]['output_unique'] else 5
                    table[q['cue_address']-1,col] += 1
            confusions[arm][h][ep] = table.tolist()
print(json.dumps(dict(verified_records=len(all_records),verified_endpoints=2*len(all_records),
    source_files=len(r['source_sha256']),candidate_artifacts=len(c['content_inventory']),
    verified_updates=40,max_update_residual=max_update_residual,
    focused_receipt_sha256=focused['receipt_sha256'],terminal=token,gates=gates,
    totals=totals,units=unit_stats,retention_failed_groups=failures,confusions=confusions),indent=2,sort_keys=True))
