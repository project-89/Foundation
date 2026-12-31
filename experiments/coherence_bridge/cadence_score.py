"""CB-003X. One vote per preparation, compact 7-test Holm family, and explicit falsifiers."""
from itertools import product

import numpy as np

from average_verdict import adjust
from cadence_control import ARMS
from interior_paths import WALL, stem
from interior_score import TOL, X, paired, panel
from surprise_score import score
from timing_score import FIRST, FORKS, LAST

# Seven preregistered Holm-adjusted paired tests (one independent vote per preparation).
# First four define the primary storage-pacing mechanism criterion; all seven define full suite.
PRIMARY_PACING_KEYS = (
    'dense.mse.sparse',
    'dense.mse.w_f6',
    'dense.mse.dense_distance',
    'dense_half.mse.single',
)

TEST_SPECS = (
    ('dense', 'sparse', 'mse', -1),
    ('dense', 'w_f6', 'mse', -1),
    ('dense', 'dense_distance', 'mse', -1),
    ('dense_half', 'single', 'mse', -1),
    ('dense_half', 'w_f6', 'mse', -1),
    ('dense', 'sparse', 'walls', 1),
    ('dense_live', 'dense_plan', 'mse', -1),
)

LEDGER_FIELDS = ('write', 'reset_distance', 'peak_lag', 'rate_work', 'dissipation',
                 'partner_loss', 'correction', 'weighted', 'align_work', 'cost',
                 'source_in', 'source_out', 'source_net', 'terminal',
                 'post_rate_work', 'post_dissipation', 'post_partner_loss', 'post_weighted')


def window(raw, r, k, arm):
    """Wall couplings over updates 12..20 (indices FIRST-1..LAST-1)."""
    return raw[stem(r, k, arm) + '_post'][FIRST - 1:LAST, WALL]


def world_score(raw, world_ledger=None):
    """Score one independent preparation across both repeats and both shock signs."""
    policies = {}
    for arm in ARMS:
        late = np.stack([window(raw, r, k, arm) for r, k in FORKS])
        assert late.shape == (4, 9, 2)
        result = score(late.reshape(2, 2, 9, 2))
        result['instant'] = (abs(late - X) < TOL).all(axis=(0, 2)).tolist()
        result['first_mse'] = float(np.mean((late[:, 0] - X) ** 2))
        mid = late.mean(axis=-1) - X
        half_gap = (late[:, :, 0] - late[:, :, 1]) / 2.0
        result['center_mse'] = float(np.mean(mid ** 2))
        result['gap_mse'] = float(np.mean(half_gap ** 2))
        result['paths_held'] = int((abs(late - X).max(axis=(1, 2)) < TOL).sum())
        result['centers_held'] = int((abs(mid).max(axis=1) < TOL).sum())
        if world_ledger is not None:
            accts = [world_ledger['paths'][stem(r, k, arm)] for r, k in FORKS]
            result['ledger'] = {f: float(np.mean([a[f] for a in accts])) for f in LEDGER_FIELDS}
        policies[arm] = result
    return dict(batch=int(raw['case'][3]), rep=int(raw['case'][4]), policies=policies)


def evaluate(rows):
    """Aggregate 32 independent preparations, 7-test Holm family, and explicit falsifiers."""
    assert [(r['batch'], r['rep']) for r in rows] == list(product(range(4), range(8)))
    data = {k: [r['policies'][k] for r in rows] for k in ARMS}
    policies = {}
    for key, group in data.items():
        rec = dict(panel(group),
                   mse=float(np.mean([v['mse'] for v in group])),
                   first_mse=float(np.mean([v['first_mse'] for v in group])),
                   center_mse=float(np.mean([v['center_mse'] for v in group])),
                   gap_mse=float(np.mean([v['gap_mse'] for v in group])),
                   paths_held=int(sum(v['paths_held'] for v in group)),
                   centers_held=int(sum(v['centers_held'] for v in group)),
                   instant=np.sum([v['instant'] for v in group], axis=0).tolist())
        rec['both_wall_bar'] = rec['walls'] >= 24
        if 'ledger' in group[0]:
            rec['ledger'] = {f: float(np.mean([v['ledger'][f] for v in group]))
                             for f in LEDGER_FIELDS}
        policies[key] = rec

    tests = {}
    for a, b, field, sense in TEST_SPECS:
        key = f'{a}.{field}.{b}'
        tests[key] = paired([sense * (x[field] - y[field])
                             for x, y in zip(data[a], data[b], strict=True)])
    adjust(list(tests.values()))
    for t in tests.values():
        t['gain'] = bool(t['adjusted'] <= 0.05 and t['wins'] > t['losses'] and t['mean_change'] > 0)

    # Exploratory/diagnostic reversal check: under fixed distance, does dense_distance fail to beat sparse?
    falsifiers = dict(
        distance_vs_sparse_mse=paired([y['mse'] - x['mse']
                                       for x, y in zip(data['dense_distance'], data['sparse'], strict=True)]),
        dense_vs_single_mse=paired([y['mse'] - x['mse']
                                    for x, y in zip(data['dense'], data['single'], strict=True)]),
        dense_live_vs_dense_mse=paired([y['mse'] - x['mse']
                                        for x, y in zip(data['dense_live'], data['dense'], strict=True)]),
    )

    pacing_passed = bool(all(tests[k]['gain'] for k in PRIMARY_PACING_KEYS)
                         and policies['dense']['legacy_target'])
    full_passed = bool(all(t['gain'] for t in tests.values())
                       and policies['dense']['legacy_target']
                       and policies['dense']['both_wall_bar'])
    return dict(starts=rows, policies=policies, tests=tests, falsifiers=falsifiers,
                pacing_passed=pacing_passed, passed=full_passed)
