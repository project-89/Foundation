"""Post-lock diagnostics for CB-003X: directional response, rollout steering, distance vs sparse, and misses."""
import json
from pathlib import Path
import sys

import numpy as np

from cadence_control import ARMS, DIRECTIONS, MODEL, opposing_index
from cadence_model import DENSE_TIMES
from cadence_score import window
from interior_paths import KICKS, REPEATS, stem
from interior_score import TOL, X, paired
from thickness_study import encode, manifest
from timing_score import FORKS

HERE = Path(__file__).resolve().parent
OUT = HERE / 'receipts/cb-003x'
VIEW = HERE / 'cadence-003x.html'
TEMPLATE = HERE / 'cadence_view.html.in'


def linear_predictions():
    return dict(
        sham=(0.0, 0.0),
        single=(MODEL['single']['response_12'], MODEL['single']['response_window']),
        dense_distance=(MODEL['dense_distance']['response_12'], MODEL['dense_distance']['response_window']),
        sparse=(MODEL['sparse']['response_12'], MODEL['sparse']['response_window']),
        w_f6=(MODEL['sparse']['response_12'], MODEL['sparse']['response_window']),
        dense_half=(MODEL['dense_half']['response_12'], MODEL['dense_half']['response_window']),
        dense=(MODEL['dense']['response_12'], MODEL['dense']['response_window']),
        dense_plan=(MODEL['dense']['response_12'], MODEL['dense']['response_window']),
        dense_live=(MODEL['dense']['response_12'], MODEL['dense']['response_window']),
    )


def derive():
    assert manifest(OUT) == (OUT / 'SHA256SUMS').read_text()
    summary = json.loads((OUT / 'summary.json').read_bytes())
    preds = linear_predictions()

    # Collect per-history wall windows, indices, distances, and writes.
    walls = {a: [] for a in ARMS}
    kicks_list = []
    worlds_list = []
    dists = {a: [] for a in ARMS}
    writes = {a: [] for a in ARMS}
    indices = {a: [] for a in ('dense', 'dense_plan', 'dense_live')}
    opp_indices = []

    for w_idx, path in enumerate(sorted(OUT.glob('world-*.npz'))):
        with np.load(path, allow_pickle=False) as f:
            raw = dict(f)
        w_ledger = summary['worlds'][w_idx]['ledger']['paths']
        for r, k in FORKS:
            kicks_list.append(k)
            worlds_list.append(f'{path.stem}_{r}_{k}')
            k_sh = raw[stem(r, k, 'sham') + '_pre'][0]
            opp_indices.append(opposing_index(k_sh))
            for a in ARMS:
                walls[a].append(window(raw, r, k, a) - X)
                acct = w_ledger[stem(r, k, a)]
                dists[a].append(acct['reset_distance'])
                writes[a].append(acct['write'])
                if a in indices:
                    indices[a].append(raw[stem(r, k, a) + '_indices'])

    walls = {a: np.stack(v) for a, v in walls.items()}  # (128, 9, 2)
    signs = np.array([-1.0 if k == 'plus' else 1.0 for k in kicks_list])
    plus_mask = np.array([k == 'plus' for k in kicks_list])
    minus_mask = ~plus_mask

    # 1. Directional response vs linear carryover projection (relative to sham).
    sham_mid = walls['sham'].mean(axis=-1)  # (128, 9)
    directional = {}
    for a in ARMS:
        if a == 'sham':
            continue
        mid = walls[a].mean(axis=-1)
        shift = signs[:, None] * (mid - sham_mid)  # positive = opposing shock
        obs_12 = shift[:, 0]
        obs_win = shift.mean(axis=1)
        p12, pwin = preds[a]
        directional[a] = dict(
            pred_12=float(p12),
            obs_12_mean=float(obs_12.mean()),
            obs_12_std=float(obs_12.std()),
            ratio_12=float(obs_12.mean() / p12) if p12 else None,
            pred_win=float(pwin),
            obs_win_mean=float(obs_win.mean()),
            obs_win_std=float(obs_win.std()),
            ratio_win=float(obs_win.mean() / pwin) if pwin else None,
            positive_win=int((obs_win > 0).sum()),
            plus_obs_win=float(obs_win[plus_mask].mean()),
            minus_obs_win=float(obs_win[minus_mask].mean()),
        )

    # 2. Per-arm recovery anatomy (plus vs minus, first_miss, later_only, wall_only, travel range).
    anatomy = {}
    for a in ARMS:
        w = walls[a]
        peak_hist = abs(w).max(axis=(1, 2))
        mid_hist = abs(w.mean(axis=-1)).max(axis=1)
        first_peak = abs(w[:, 0, :]).max(axis=1)
        passed = peak_hist < TOL
        ctr_passed = mid_hist < TOL
        first_ok = first_peak < TOL
        d_arr = np.array(dists[a])
        w_arr = np.array(writes[a])
        anatomy[a] = dict(
            paths_held=int(passed.sum()),
            plus_held=int(passed[plus_mask].sum()),
            minus_held=int(passed[minus_mask].sum()),
            centers_held=int(ctr_passed.sum()),
            first_miss=int((~first_ok).sum()),
            later_only=int((first_ok & ~passed).sum()),
            wall_only=int((ctr_passed & ~passed).sum()),
            max_excess=float(max(0.0, float(peak_hist.max() - TOL))),
            dist_min=float(d_arr.min()),
            dist_median=float(np.median(d_arr)),
            dist_max=float(d_arr.max()),
            write_min=float(w_arr.min()),
            write_mean=float(w_arr.mean()),
            write_max=float(w_arr.max()),
        )

    # 3. Steering divergence: dense vs dense_plan vs dense_live.
    opp_arr = np.array(opp_indices)
    idx_plan = np.stack(indices['dense_plan'])  # (128, 11)
    idx_live = np.stack(indices['dense_live'])  # (128, 11)
    diff_live_plan = idx_live[:, 1:] != idx_plan[:, 1:]  # (128, 10)
    plan_non_high = idx_plan[:, 1:] != opp_arr[:, None]
    live_non_high = idx_live[:, 1:] != opp_arr[:, None]

    # Compute mean cosine alignment with opposing HIGH for post-launch steps 1..10.
    opp_vecs = DIRECTIONS[opp_arr]  # (128, 9)
    plan_cos = np.einsum('hi,hti->ht', opp_vecs, DIRECTIONS[idx_plan[:, 1:]])
    live_cos = np.einsum('hi,hti->ht', opp_vecs, DIRECTIONS[idx_live[:, 1:]])

    pass_d = abs(walls['dense']).max(axis=(1, 2)) < TOL
    pass_p = abs(walls['dense_plan']).max(axis=(1, 2)) < TOL
    pass_l = abs(walls['dense_live']).max(axis=(1, 2)) < TOL
    sens_steer = (pass_d.astype(int) + pass_p.astype(int) + pass_l.astype(int))
    sens_mask = (sens_steer > 0) & (sens_steer < 3)
    steering = dict(
        total_post_launch_steps=int(diff_live_plan.size),
        live_vs_plan_changed_steps=int(diff_live_plan.sum()),
        live_vs_plan_changed_histories=int(diff_live_plan.any(axis=1).sum()),
        plan_non_high_steps=int(plan_non_high.sum()),
        live_non_high_steps=int(live_non_high.sum()),
        plan_mean_high_cos=float(plan_cos.mean()),
        live_mean_high_cos=float(live_cos.mean()),
        plan_min_high_cos=float(plan_cos.min()),
        live_min_high_cos=float(live_cos.min()),
        sensitive_histories=int(sens_mask.sum()),
        sensitive_live_changed=int(diff_live_plan[sens_mask].any(axis=1).sum()),
        dense_held_on_sensitive=int(pass_d[sens_mask].sum()),
        plan_held_on_sensitive=int(pass_p[sens_mask].sum()),
        live_held_on_sensitive=int(pass_l[sens_mask].sum()),
        hindsight_dense_trio_paths=int((pass_d | pass_p | pass_l).sum()),
    )

    # 4. Anatomy of the 4 remaining misses of dense!
    dense_misses = []
    for h in np.where(~pass_d)[0]:
        w = walls['dense'][h]
        peak_t = int(np.argmax(abs(w).max(axis=1)))
        dense_misses.append(dict(
            history=worlds_list[h],
            kick=kicks_list[h],
            peak_update=12 + peak_t,
            peak_wall_err=float(abs(w).max()),
            excess=float(abs(w).max() - TOL),
            center_max_err=float(abs(w.mean(axis=-1)).max()),
            half_gap_at_peak=float(abs(w[peak_t, 0] - w[peak_t, 1]) / 2.0),
            walls_at_peak=w[peak_t].tolist(),
            plan_passed=bool(pass_p[h]),
            live_passed=bool(pass_l[h]),
        ))

    # 5. Exploratory paired contrasts for dense_distance vs sparse (walls, gap_mse, center_mse)
    #    and dense vs w_f6 on walls!
    starts = summary['result']['starts']
    extra_paired = dict(
        dense_vs_w_f6_walls=paired([s['policies']['dense']['walls'] - s['policies']['w_f6']['walls'] for s in starts]),
        distance_vs_sparse_walls=paired([s['policies']['dense_distance']['walls'] - s['policies']['sparse']['walls'] for s in starts]),
        distance_vs_sparse_gap_mse=paired([s['policies']['sparse']['gap_mse'] - s['policies']['dense_distance']['gap_mse'] for s in starts]),
        dense_vs_sparse_post_diss=paired([s['policies']['sparse']['ledger']['post_dissipation'] - s['policies']['dense']['ledger']['post_dissipation'] for s in starts]),
        dense_vs_sparse_total_post_loss=paired([
            (s['policies']['sparse']['ledger']['post_dissipation'] + s['policies']['sparse']['ledger']['post_partner_loss'])
            - (s['policies']['dense']['ledger']['post_dissipation'] + s['policies']['dense']['ledger']['post_partner_loss'])
            for s in starts]),
    )

    return dict(directional=directional, anatomy=anatomy, steering=steering,
                dense_misses=dense_misses, extra_paired=extra_paired)


def render_html(summary, data):
    payload = dict(
        policies={a: dict(
            walls=summary['result']['policies'][a]['walls'],
            mean=summary['result']['policies'][a]['mean'],
            mse=summary['result']['policies'][a]['mse'],
            paths_held=summary['result']['policies'][a]['paths_held'],
            ledger=summary['result']['policies'][a]['ledger'],
        ) for a in ARMS},
        directional=data['directional'],
    )
    html = TEMPLATE.read_text().replace('__DATA__', json.dumps(payload, separators=(',', ':'), sort_keys=True))
    return html.encode()


if __name__ == '__main__':
    data = derive()
    blob = encode(data)
    path = HERE / 'receipts/followup-003x.json'
    summary = json.loads((OUT / 'summary.json').read_bytes())
    page = render_html(summary, data)
    if sys.argv[1:] == ['create']:
        path.write_bytes(blob)
        VIEW.write_bytes(page)
    assert path.read_bytes() == blob
    assert VIEW.read_bytes() == page
    print('Rebuilt CB-003X post-lock diagnostics and interactive view.')
