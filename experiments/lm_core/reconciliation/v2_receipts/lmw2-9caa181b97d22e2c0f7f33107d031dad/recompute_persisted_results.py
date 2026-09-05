"""Independent read-only arithmetic over sealed arrays; no model/RNG/dynamics."""
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import numpy as np

ROOT = Path(__file__).resolve().parents[5]
P = ROOT / 'experiments/lm_core/nursery_target_neutral_cue_v1'
raw = (P / 'artifacts/result.json').read_bytes()
assert len(raw) == 5789453
assert hashlib.sha256(raw).hexdigest() == '30f77a1ee584a60ad0d4db28378c3c6543f6b174a78663e0a48d426fc7d5183b'
r = json.loads(raw)
p = json.loads((P / 'protocol.json').read_bytes())
assert r['protocol'] == p
assert not r['scientific_credit'] and not r['capability_credit']
assert r['source_commit'] == 'da3bd8b2d7884edac424b2bcd7c355b346f675bd'
for path, h in r['source_sha256'].items():
    assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == h, path
    assert hashlib.sha256(subprocess.check_output(['git', 'show', r['source_commit']+':'+path], cwd=ROOT)).hexdigest() == h

def digest(a):
    a = np.ascontiguousarray(a, dtype='<f8')
    assert np.isfinite(a).all()
    return hashlib.sha256(a.tobytes()).hexdigest()

def wrap(a):
    return (a + np.pi) % (2*np.pi) - np.pi

targets = range(1, 6)
templates = [wrap(2*np.pi*t*(np.arange(14)%7)/7) for t in targets]
assert all(np.array_equal(t[:7], t[7:]) for t in templates)
matrix = np.stack((r['association_real'], r['association_imag']), axis=-1)
assert digest(matrix) == r['association_sha256'] == r['training']['association_sha256']
assert r['training']['presentation_count'] == 20
assert r['training']['target_order'] == list(targets)

def receipt(theta, requested):
    expected = {'addresses': list(targets), 'requested': requested, 'state_sha256': digest(theta)}
    for prefix, nodes in [('full', range(14)), ('output', range(7,14))]:
        pairs = list(itertools.combinations(nodes, 2))
        i, j = np.array(pairs).T
        distances = [float(np.sqrt(np.mean(wrap((theta[j]-theta[i])-(t[j]-t[i]))**2))) for t in templates]
        order = sorted(range(5), key=lambda q:(distances[q], q+1))
        margin = distances[order[1]] - distances[order[0]]
        expected.update({prefix+'_distance_by_address': distances,
                         prefix+'_closest_address': order[0]+1,
                         prefix+'_margin_to_second': margin,
                         prefix+'_requested_rank': order.index(requested-1)+1,
                         prefix+'_unique': margin > 1e-12})
        if prefix == 'output':
            expected['output_requested_error'] = distances[requested-1]
            expected['requested_output_correct'] = bool(margin > 1e-12 and order[0]+1 == requested)
    return expected

def same(actual, expected):
    assert actual.keys() == expected.keys()
    for key in expected:
        a, e = actual[key], expected[key]
        if isinstance(e, float) or isinstance(e, list) and e and isinstance(e[0], float):
            assert np.allclose(a, e, rtol=0, atol=1e-13), (key,a,e)
        else:
            assert a == e, (key,a,e)

assert [u['seed_text'] for u in r['units']] == p['seed_text']
units = []
for u in r['units']:
    bank = np.array(u['initial_states'])
    assert bank.shape == (16,14) and np.all(bank >= -np.pi) and np.all(bank < np.pi)
    assert digest(bank) == u['bank_sha256']
    records = u['records']
    keyed = {(q['target'],q['start'],q['arm']):q for q in records}
    assert set(keyed) == set(itertools.product(targets,range(16),p['arms']))
    assert len(records) == len(keyed) == 400
    for (target,start,arm), q in keyed.items():
        assert q['initial_sha256'] == digest(bank[start])
        for ep in ['cue','release']:
            state = np.array(q[ep+'_state'])
            assert state.shape == (14,) and np.isfinite(state).all()
            same(q[ep], receipt(state,target))
            if arm == 'learned_no_cue':
                assert np.array_equal(state,keyed[(1,start,arm)][ep+'_state'])
            if arm == 'learned_wrong':
                assert np.array_equal(state,keyed[(target%5+1,start,'learned_correct')][ep+'_state'])
    arm_stats = {}
    for arm in p['arms']:
        rows = [q for q in records if q['arm']==arm]
        recomputed = {}
        for target in targets:
            qs = [q for q in rows if q['target']==target]
            a = {ep: sum(q[ep]['requested_output_correct'] for q in qs)/16 for ep in ['cue','release']}
            e = {ep: float(np.median([q[ep]['output_requested_error'] for q in qs])) for ep in ['cue','release']}
            expected = {'accuracy':a, 'median_error':e,
                        'entry': a['cue']>=.75 and e['cue']<=.25,
                        'retention':a['release']>=.75 and e['release']<=.25 and a['cue']-a['release']<=.05}
            assert expected == u['summary'][arm]['targets'][str(target)]
            recomputed[str(target)] = expected
        counts = {ep: sum(q[ep]['requested_output_correct'] for q in rows) for ep in ['cue','release']}
        accuracy = {ep: n/80 for ep,n in counts.items()}
        assert u['summary'][arm] == {'targets':recomputed,'accuracy':accuracy,
            'entry':all(t['entry'] for t in recomputed.values()),
            'retention':all(t['retention'] for t in recomputed.values())}
        arm_stats[arm] = {'correct':counts,
            'cue_correct_retained':sum(q['cue']['requested_output_correct'] and q['release']['requested_output_correct'] for q in rows),
            'cue_correct_lost':sum(q['cue']['requested_output_correct'] and not q['release']['requested_output_correct'] for q in rows),
            'release_newly_correct':sum(not q['cue']['requested_output_correct'] and q['release']['requested_output_correct'] for q in rows),
            'max_target_median_error':{ep:max(t['median_error'][ep] for t in recomputed.values()) for ep in ['cue','release']}}
    s = u['summary']
    assert s['learned_no_cue']['accuracy']['cue'] <= .2 and s['learned_no_cue']['accuracy']['release'] <= .2
    gates = {'oracle':s['target_specific_oracle']['entry'] and s['target_specific_oracle']['retention'],
             'wrong_cue':s['learned_wrong']['accuracy']['release']<=.25,
             'entry':s['learned_correct']['entry'],'retention':s['learned_correct']['retention'],
             'accuracy_advantage':all(arm_stats['learned_correct']['correct'][ep]-arm_stats[c]['correct'][ep]>=24
                 for c in ['learned_no_cue','untrained_correct'] for ep in ['cue','release'])}
    units.append({'seed':u['seed_text'],'arms':arm_stats,'gates':gates})
gates = {g:all(u['gates'][g] for u in units) for g in units[0]['gates']}
assert gates == r['gates']
token = next((t for g,t in zip(gates.values(),p['terminal_priority'][:-1]) if not g),p['terminal_priority'][-1])
assert token == r['terminal']
print(json.dumps({'verified_records':1600,'verified_endpoints':3200,'source_files':len(r['source_sha256']),
                  'terminal':token,'gates':gates,'units':units},indent=2,sort_keys=True))
