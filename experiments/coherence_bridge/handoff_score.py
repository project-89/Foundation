"""CB-003Y. Survival-first paired inference, 4-test Holm family, coasting, and substitution verdicts."""
from itertools import product

import numpy as np
from scipy.stats import binomtest

from average_paths import REPEATS, WALL, active
from average_verdict import adjust
from handoff_control import BRANCH_KEYS, BRANCH_SPEC
from interior_score import TOL, X, paired
from timing_score import FIRST, LAST

# Single 4-test Holm confirmatory family (one independent vote per preparation, n = 32).
CONFIRMATORY_SPECS = (
    ('half_off.dense.walls.sham', 'half_off_dense', 'half_off_sham', 'walls'),
    ('half_off.dense.sf_mse.sparse', 'half_off_dense', 'half_off_sparse', 'sf_mse'),
    ('full_off.dense.walls.sham', 'full_off_dense', 'full_off_sham', 'walls'),
    ('full_off.dense.sf_mse.sparse', 'full_off_dense', 'full_off_sparse', 'sf_mse'),
)

LEDGER_FIELDS = (
    'write', 'reset_distance', 'peak_lag_20', 'post20_rate_work', 'post20_dissipation',
    'post20_partner_loss', 'post20_correction', 'post20_weighted', 'post20_align_work',
    'post20_cost', 'post20_switch_work', 'post20_motion_transfer', 'post20_source_in',
    'post20_source_out', 'post20_support_rate_work', 'proj_storage_delta', 'proj_source_delta',
)


def paired_survival_first(rows_a, rows_b):
    """Exact two-sided paired sign test: rank by intact_repeats first, then pooled MSE if both intact."""
    wins = losses = ties = 0
    comp_diffs = []
    votes = []
    for a, b in zip(rows_a, rows_b, strict=True):
        ia, ib = a['intact_repeats'], b['intact_repeats']
        if ia != ib:
            v = 1 if ia > ib else -1
        elif ia == 2:
            diff = b['mse'] - a['mse']  # positive favors a (lower MSE)
            comp_diffs.append(float(diff))
            v = 1 if diff > 0 else (-1 if diff < 0 else 0)
        else:
            v = 0
        votes.append(v)
        if v > 0:
            wins += 1
        elif v < 0:
            losses += 1
        else:
            ties += 1
    n_nz = wins + losses
    p = float(binomtest(wins, n_nz).pvalue) if n_nz else 1.0
    comp_mean = float(np.mean(comp_diffs)) if comp_diffs else None
    return dict(wins=wins, losses=losses, ties=ties, p=p,
                mean_vote=float(np.mean(votes)),
                complete_pairs=len(comp_diffs),
                complete_mean_change=comp_mean)


def score_branch_world(raw, branch_key, world_ledger=None):
    """Score one branch across both repeats A and B of a single preparation."""
    spec = BRANCH_SPEC[branch_key]
    horizon = spec['horizon']
    intact_20_list = []
    intact_end_list = []
    windows_20 = []
    warn_090_count = 0
    first_090 = []
    exit_updates = []
    coast_16_20 = []
    coast_32 = []

    for rep in REPEATS:
        base = f'{rep}_{branch_key}'
        post = raw[base + '_post']
        t = len(post)
        ok_20 = bool(t >= 20 and active(post[19]))
        ok_end = bool(t == horizon and active(post[-1]))
        intact_20_list.append(ok_20)
        intact_end_list.append(ok_end)
        exit_updates.append(None if ok_end else int(t))

        # 0.90 warning diagnostic across updates 1..min(t, 20)
        w_min = post[:min(t, 20), WALL].min(axis=1)
        cross = np.where(w_min < 0.90)[0]
        if len(cross):
            warn_090_count += 1
            first_090.append(int(cross[0] + 1))
        else:
            first_090.append(None)

        if ok_20:
            win = post[FIRST - 1:LAST, WALL]  # updates 12..20, shape (9, 2)
            windows_20.append(win)
            # No-write coasting diagnostic over updates 17..20 relative to update 16
            e16 = float(post[15, WALL].mean() - X)
            e20 = float(post[19, WALL].mean() - X)
            worst_17_20 = float(abs(post[16:20, WALL] - X).max())
            s16 = world_ledger['paths'][base]['storage_at_16'] if world_ledger else None
            s20 = world_ledger['paths'][base]['storage_at_20'] if world_ledger else None
            coast_16_20.append(dict(e16=e16, e20=e20, delta_16_20=e20 - e16,
                                    worst_17_20=worst_17_20, s16=s16, s20=s20))

        if horizon == 32:
            if ok_end:
                w32 = post[11:32, WALL]  # updates 12..32
                coast_32.append(dict(
                    intact_32=True,
                    walls_32=bool(abs(w32 - X).max() < TOL),
                    mean_32=bool(abs(w32.mean(axis=1) - X).max() < TOL),
                    e24=float(post[23, WALL].mean() - X),
                    e28=float(post[27, WALL].mean() - X),
                    e32=float(post[31, WALL].mean() - X),
                    worst_21_32=float(abs(post[20:32, WALL] - X).max()),
                ))
            else:
                coast_32.append(dict(intact_32=False, walls_32=False, mean_32=False,
                                     e24=None, e28=None, e32=None, worst_21_32=None))

    intact_repeats = int(sum(intact_20_list))
    intact = int(intact_repeats == 2)
    repeats_walls_held = 0
    repeats_mean_held = 0
    for win in windows_20:
        if float(abs(win - X).max()) < TOL:
            repeats_walls_held += 1
        if float(abs(win.mean(axis=1) - X).max()) < TOL:
            repeats_mean_held += 1

    if intact:
        late = np.stack(windows_20)  # (2, 9, 2)
        err = late - X
        mid = late.mean(axis=2) - X
        half_gap = (late[:, :, 0] - late[:, :, 1]) / 2.0
        peak = float(abs(err).max())
        peak_mean = float(abs(mid).max())
        walls_pass = int(peak < TOL)
        mean_pass = int(peak_mean < TOL)
        mse = float(np.mean(err ** 2))
        first_mse = float(np.mean(err[:, 0, :] ** 2))
        center_mse = float(np.mean(mid ** 2))
        gap_mse = float(np.mean(half_gap ** 2))
        mean_signed = float(mid.mean())
        end_signed = float(mid[:, -1].mean())
        instant = (abs(err).max(axis=(0, 2)) < TOL).tolist()
    else:
        peak = peak_mean = mse = first_mse = center_mse = gap_mse = None
        mean_signed = end_signed = None
        walls_pass = mean_pass = 0
        instant = [False] * 9

    rec = dict(
        intact_repeats=intact_repeats,
        intact=intact,
        intact_end_repeats=int(sum(intact_end_list)),
        walls=walls_pass,
        mean=mean_pass,
        repeats_walls_held=repeats_walls_held,
        repeats_mean_held=repeats_mean_held,
        mse=mse,
        first_mse=first_mse,
        center_mse=center_mse,
        gap_mse=gap_mse,
        peak=peak,
        peak_mean=peak_mean,
        mean_signed=mean_signed,
        end_signed=end_signed,
        instant=instant,
        warn_090_repeats=warn_090_count,
        first_090=first_090,
        exit_updates=exit_updates,
        coast_16_20=coast_16_20,
    )
    if horizon == 32:
        rec['coast_32'] = coast_32
        rec['intact_32'] = int(all(c['intact_32'] for c in coast_32))
        rec['walls_32'] = int(all(c['walls_32'] for c in coast_32))
        rec['mean_32'] = int(all(c['mean_32'] for c in coast_32))
    if world_ledger is not None:
        accts = [world_ledger['paths'][f'{rep}_{branch_key}'] for rep in REPEATS]
        rec['ledger'] = {f: float(np.mean([a[f] for a in accts])) for f in LEDGER_FIELDS}
    return rec


def world_score(raw, world_ledger=None):
    return dict(
        batch=int(raw['case'][3]),
        rep=int(raw['case'][4]),
        j=float(raw['j']),
        branches={k: score_branch_world(raw, k, world_ledger) for k in BRANCH_KEYS},
    )


def summarize_branch(group, batch_ids, branch_key):
    intact_rows = [v for v in group if v['intact']]
    n_intact = len(intact_rows)
    by_batch_walls = [int(sum(v['walls'] for v, b in zip(group, batch_ids, strict=True) if b == k))
                      for k in range(4)]

    def mean_or_none(field):
        return float(np.mean([v[field] for v in intact_rows])) if intact_rows else None

    c16 = [c for v in group for c in v['coast_16_20']]
    coast_summary = None
    if c16:
        coast_summary = dict(
            n_repeats=len(c16),
            mean_e16=float(np.mean([c['e16'] for c in c16])),
            mean_e20=float(np.mean([c['e20'] for c in c16])),
            mean_delta_16_20=float(np.mean([c['delta_16_20'] for c in c16])),
            mean_worst_17_20=float(np.mean([c['worst_17_20'] for c in c16])),
            mean_s16=float(np.mean([c['s16'] for c in c16 if c['s16'] is not None])) if c16[0]['s16'] is not None else None,
            mean_s20=float(np.mean([c['s20'] for c in c16 if c['s20'] is not None])) if c16[0]['s20'] is not None else None,
        )

    out = dict(
        intact=n_intact,
        intact_repeats=int(sum(v['intact_repeats'] for v in group)),
        walls=int(sum(v['walls'] for v in group)),
        mean=int(sum(v['mean'] for v in group)),
        repeats_walls_held=int(sum(v['repeats_walls_held'] for v in group)),
        repeats_mean_held=int(sum(v['repeats_mean_held'] for v in group)),
        by_batch_walls=by_batch_walls,
        min_batch_walls=min(by_batch_walls),
        both_wall_bar=bool(sum(v['walls'] for v in group) >= 24 and min(by_batch_walls) >= 4),
        mse=mean_or_none('mse'),
        first_mse=mean_or_none('first_mse'),
        center_mse=mean_or_none('center_mse'),
        gap_mse=mean_or_none('gap_mse'),
        peak=mean_or_none('peak'),
        peak_mean=mean_or_none('peak_mean'),
        mean_signed=mean_or_none('mean_signed'),
        end_signed=mean_or_none('end_signed'),
        mse_denominator=n_intact,
        instant=np.sum([v['instant'] for v in group], axis=0).tolist(),
        warn_090_repeats=int(sum(v['warn_090_repeats'] for v in group)),
        coast_16_20=coast_summary,
    )
    if BRANCH_SPEC[branch_key]['horizon'] == 32:
        c32 = [c for v in group for c in v['coast_32'] if c['intact_32']]
        out['coast_32'] = dict(
            intact_32=int(sum(v['intact_32'] for v in group)),
            intact_32_repeats=len(c32),
            walls_32=int(sum(v['walls_32'] for v in group)),
            mean_32=int(sum(v['mean_32'] for v in group)),
            mean_e24=float(np.mean([c['e24'] for c in c32])) if c32 else None,
            mean_e28=float(np.mean([c['e28'] for c in c32])) if c32 else None,
            mean_e32=float(np.mean([c['e32'] for c in c32])) if c32 else None,
            mean_worst_21_32=float(np.mean([c['worst_21_32'] for c in c32])) if c32 else None,
        )
    if 'ledger' in group[0]:
        out['ledger'] = {f: float(np.mean([v['ledger'][f] for v in group])) for f in LEDGER_FIELDS}
    return out


def evaluate(rows, zero_tail_verified=True):
    """Aggregate 32 independent preparations, 4-test Holm family, verdicts, and diagnostics."""
    assert [(r['batch'], r['rep']) for r in rows] == list(product(range(4), range(8)))
    batch_ids = [r['batch'] for r in rows]
    data = {k: [r['branches'][k] for r in rows] for k in BRANCH_KEYS}
    branches = {k: summarize_branch(data[k], batch_ids, k) for k in BRANCH_KEYS}

    # Confirmatory 4-test Holm family.
    tests = {}
    for key, a_key, b_key, mode in CONFIRMATORY_SPECS:
        if mode == 'walls':
            t = paired([x['walls'] - y['walls'] for x, y in zip(data[a_key], data[b_key], strict=True)])
        else:
            t = paired_survival_first(data[a_key], data[b_key])
        tests[key] = t
    adjust(list(tests.values()))
    for key, a_key, b_key, mode in CONFIRMATORY_SPECS:
        t = tests[key]
        if mode == 'walls':
            t['gain'] = bool(t['adjusted'] <= 0.05 and t['wins'] > t['losses'] and t['mean_change'] > 0)
        else:
            favorable_mean = True if t['complete_pairs'] == 0 else (t['complete_mean_change'] > 0)
            t['gain'] = bool(t['adjusted'] <= 0.05 and t['wins'] > t['losses'] and favorable_mean)

    # Independent regime substitution & pacing verdicts.
    half_sub = bool(
        branches['half_off_dense']['intact'] == 32
        and branches['half_off_dense']['both_wall_bar']
        and tests['half_off.dense.walls.sham']['gain']
    )
    full_sub = bool(
        branches['full_off_dense']['intact'] == 32
        and branches['full_off_dense']['both_wall_bar']
        and tests['full_off.dense.walls.sham']['gain']
        and zero_tail_verified
    )
    half_pacing = bool(tests['half_off.dense.sf_mse.sparse']['gain'])
    full_pacing = bool(tests['full_off.dense.sf_mse.sparse']['gain'])

    # Registered diagnostics (unadjusted descriptive/falsifier checks).
    diagnostics = dict(
        half_off_distance_vs_sparse_sf_mse=paired_survival_first(
            data['half_off_dense_distance'], data['half_off_sparse']),
        full_off_distance_vs_sparse_sf_mse=paired_survival_first(
            data['full_off_dense_distance'], data['full_off_sparse']),
        half_off_dense_vs_distance_sf_mse=paired_survival_first(
            data['half_off_dense'], data['half_off_dense_distance']),
        full_off_dense_vs_distance_sf_mse=paired_survival_first(
            data['full_off_dense'], data['full_off_dense_distance']),
        full_off_dense_vs_half_dose_sf_mse=paired_survival_first(
            data['full_off_dense'], data['full_off_dense_half']),
        half_off_dense_vs_full_support_sf_mse=paired_survival_first(
            data['half_off_dense'], data['full_support']),
        full_off_dense_vs_full_support_sf_mse=paired_survival_first(
            data['full_off_dense'], data['full_support']),
        half_off_dense_vs_sparse_walls=paired([
            x['walls'] - y['walls'] for x, y in zip(data['half_off_dense'], data['half_off_sparse'], strict=True)]),
        full_off_dense_vs_sparse_walls=paired([
            x['walls'] - y['walls'] for x, y in zip(data['full_off_dense'], data['full_off_sparse'], strict=True)]),
    )

    return dict(
        starts=rows,
        branches=branches,
        tests=tests,
        diagnostics=diagnostics,
        verdicts=dict(
            half_off_substitution_passed=half_sub,
            half_off_pacing_passed=half_pacing,
            full_off_substitution_passed=full_sub,
            full_off_pacing_passed=full_pacing,
            zero_tail_verified=bool(zero_tail_verified),
            all_passed=bool(half_sub and half_pacing and full_sub and full_pacing),
        ),
    )
