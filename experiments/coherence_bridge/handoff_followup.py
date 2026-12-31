"""Post-lock diagnostics and interactive view for CB-003Y support substitution."""
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import A, BLOCK, REPEATS, SIZE, WALL, R
from handoff_control import BRANCH_KEYS, BRANCH_SPEC, MODEL
from handoff_model import (COAST_HORIZON, DENSE_TIMES, HORIZON, SINGLE_TIMES,
                           SPARSE_TIMES, executed_linear_forecast)
from interior_design import I
from interior_score import TOL, X
from observer_model import read as read_observer
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE / 'receipts/cb-003y'
TEMPLATE = HERE / 'handoff_view.html.in'
VIEW = HERE / 'handoff-003y.html'


def batch_executed_forecasts():
    """Exact executed-policy linear forecasts per batch and branch (no refit)."""
    _, step, _ = read_observer()
    out = {}
    for b_idx, jb in enumerate(MODEL['batch_j']):
        out[b_idx] = {}
        for reg_name in ('half_off', 'full_off'):
            reg = MODEL['regimes'][reg_name]
            alpha = reg['alpha']
            bp = reg['batches'][b_idx]
            bb = float(bp['budget'])
            out[b_idx][f'{reg_name}_sham'] = executed_linear_forecast(
                step, jb, alpha, 'radius', (), (), COAST_HORIZON if alpha == 1.0 else HORIZON)
            out[b_idx][f'{reg_name}_single'] = executed_linear_forecast(
                step, jb, alpha, 'radius', (bb,), SINGLE_TIMES, HORIZON)
            out[b_idx][f'{reg_name}_sparse'] = executed_linear_forecast(
                step, jb, alpha, 'radius', bp['sparse_fuels'], SPARSE_TIMES, HORIZON)
            out[b_idx][f'{reg_name}_dense'] = executed_linear_forecast(
                step, jb, alpha, 'radius', bp['dense_fuels'], DENSE_TIMES,
                COAST_HORIZON if alpha == 1.0 else HORIZON)
            out[b_idx][f'{reg_name}_dense_distance'] = executed_linear_forecast(
                step, jb, alpha, 'distance', bp['distance_jumps'], DENSE_TIMES, HORIZON)
            if alpha == 1.0:
                out[b_idx]['full_off_dense_half'] = executed_linear_forecast(
                    step, jb, alpha, 'radius', bp['dense_half_fuels'], DENSE_TIMES, HORIZON)
    return out


def derive():
    assert manifest(OUT) == (OUT / 'SHA256SUMS').read_text()
    summary = json.loads((OUT / 'summary.json').read_bytes())
    exec_fc = batch_executed_forecasts()

    # Collect per-world (32 preparations) trajectories, interior K, R'(K_I), plaquettes, and c_wall.
    wall_mid = {k: [] for k in BRANCH_KEYS}      # (32, 2, horizon)
    wall_raw = {k: [] for k in BRANCH_KEYS}      # (32, 2, horizon, 2)
    int_k_win = {k: [] for k in BRANCH_KEYS}     # mean K_I over updates 12..20
    int_rp_win = {k: [] for k in BRANCH_KEYS}    # mean R'(K_I) over updates 12..20
    plaq_int_win = {k: [] for k in BRANCH_KEYS}  # mean horizontal plaq p_I over 12..20
    plaq_wall_win = {k: [] for k in BRANCH_KEYS} # mean horizontal wall plaq p_wall over 12..20
    c_wall_win = {k: [] for k in BRANCH_KEYS}    # mean gauge alignment c_wall (without j) over 12..20
    batch_ids = []
    full_off_dense_misses = []

    for w_idx, path in enumerate(sorted(OUT.glob('world-*.npz'))):
        with np.load(path, allow_pickle=False) as f:
            raw = dict(f)
        b_idx = int(raw['case'][3])
        batch_ids.append(b_idx)
        for k in BRANCH_KEYS:
            wm_reps, wr_reps = [], []
            ki_vals, rp_vals, pi_vals, pw_vals, cw_vals = [], [], [], [], []
            for rep in REPEATS:
                base = f'{rep}_{k}'
                post = raw[base + '_post']
                blocks = raw[base + '_plaq'].reshape(len(post), BLOCK, SIZE).mean(axis=1)
                w = post[:, WALL] - X
                wm_reps.append(w.mean(axis=1))
                wr_reps.append(w)
                # Window 12..20 (indices 11..19)
                ki = post[11:20, I]
                ki_vals.append(float(ki.mean()))
                rp_vals.append(float(R(ki, 1).mean()))
                pi_vals.append(float(blocks[11:20, I].mean()))
                pw_vals.append(float(blocks[11:20, WALL].mean()))
                c_al = (np.maximum(blocks[11:20], 0.0) @ A.T)[:, WALL]
                cw_vals.append(float(c_al.mean()))
                if k == 'full_off_dense':
                    win = w[11:20]
                    if float(abs(win).max()) >= TOL:
                        pk_t = int(np.argmax(abs(win).max(axis=1)))
                        full_off_dense_misses.append(dict(
                            world=path.stem, rep=rep, batch=b_idx,
                            peak_update=12 + pk_t,
                            peak_wall_err=float(abs(win).max()),
                            excess=float(abs(win).max() - TOL),
                            center_max_err=float(abs(win.mean(axis=1)).max()),
                            walls_at_peak=win[pk_t].tolist(),
                        ))
            wall_mid[k].append(np.stack(wm_reps))
            wall_raw[k].append(np.stack(wr_reps))
            int_k_win[k].append(float(np.mean(ki_vals)))
            int_rp_win[k].append(float(np.mean(rp_vals)))
            plaq_int_win[k].append(float(np.mean(pi_vals)))
            plaq_wall_win[k].append(float(np.mean(pw_vals)))
            c_wall_win[k].append(float(np.mean(cw_vals)))

    wall_mid = {k: np.stack(v) for k, v in wall_mid.items()}  # (32, 2, H)
    wall_raw = {k: np.stack(v) for k, v in wall_raw.items()}  # (32, 2, H, 2)

    # 1. Executed-policy nonlinear fidelity with preparation-cluster SE (n = 32, 0 missing pairs).
    fidelity = {}
    fs_win = wall_mid['full_support'][:, :, 11:20].mean(axis=(1, 2))
    for reg_name in ('half_off', 'full_off'):
        sham_key = f'{reg_name}_sham'
        sham_win = wall_mid[sham_key][:, :, 11:20].mean(axis=(1, 2))
        pred_sham = np.array([exec_fc[b][sham_key]['mean_12_20'] for b in batch_ids])
        obs_drop = sham_win - fs_win
        drop_ratios = obs_drop / pred_sham
        fidelity[f'{reg_name}_withdrawal_drop'] = dict(
            n_pairs=32, missing_pairs=0,
            obs_mean=float(obs_drop.mean()),
            pred_mean=float(pred_sham.mean()),
            ratio_of_means=float(obs_drop.mean() / pred_sham.mean()),
            mean_pair_ratio=float(drop_ratios.mean()),
            cluster_se=float(drop_ratios.std(ddof=1) / np.sqrt(32)),
        )
        for k in BRANCH_KEYS:
            if BRANCH_SPEC[k]['regime'] == reg_name and BRANCH_SPEC[k]['arm'] != 'sham':
                arm_win = wall_mid[k][:, :, 11:20].mean(axis=(1, 2))
                pred_arm = np.array([exec_fc[b][k]['mean_12_20'] for b in batch_ids])
                obs_lift = arm_win - sham_win
                pred_lift = pred_arm - pred_sham
                pair_ratios = obs_lift / pred_lift
                fidelity[k] = dict(
                    n_pairs=32, missing_pairs=0,
                    obs_lift_mean=float(obs_lift.mean()),
                    pred_lift_mean=float(pred_lift.mean()),
                    ratio_of_means=float(obs_lift.mean() / pred_lift.mean()),
                    mean_pair_ratio=float(pair_ratios.mean()),
                    cluster_se=float(pair_ratios.std(ddof=1) / np.sqrt(32)),
                    obs_offset_mean=float(arm_win.mean()),
                    pred_offset_mean=float(pred_arm.mean()),
                    deficit_vs_pred=float(arm_win.mean() - pred_arm.mean()),
                )

    # 2. Dose-response ratio under identical full_off withdrawal (dense 1.00 B vs dense_half 0.25 B).
    lift_full = (wall_mid['full_off_dense'][:, :, 11:20].mean(axis=(1, 2))
                 - wall_mid['full_off_sham'][:, :, 11:20].mean(axis=(1, 2)))
    lift_half = (wall_mid['full_off_dense_half'][:, :, 11:20].mean(axis=(1, 2))
                 - wall_mid['full_off_sham'][:, :, 11:20].mean(axis=(1, 2)))
    dose_ratio_arr = lift_full / lift_half
    dose_response = dict(
        full_lift_mean=float(lift_full.mean()),
        half_lift_mean=float(lift_half.mean()),
        ratio_of_means=float(lift_full.mean() / lift_half.mean()),
        mean_pair_ratio=float(dose_ratio_arr.mean()),
        cluster_se=float(dose_ratio_arr.std(ddof=1) / np.sqrt(32)),
        linear_expected_ratio=2.0,
    )

    # 3. Realized interior derivative R'(K_I) and gauge plaquette / c_wall response.
    fs_k = float(np.mean(int_k_win['full_support']))
    fs_rp = float(np.mean(int_rp_win['full_support']))
    fs_pi = float(np.mean(plaq_int_win['full_support']))
    fs_pw = float(np.mean(plaq_wall_win['full_support']))
    fs_cw = float(np.mean(c_wall_win['full_support']))
    mechanism = {}
    for k in BRANCH_KEYS:
        mk = float(np.mean(int_k_win[k]))
        mrp = float(np.mean(int_rp_win[k]))
        mpi = float(np.mean(plaq_int_win[k]))
        mpw = float(np.mean(plaq_wall_win[k]))
        mcw = float(np.mean(c_wall_win[k]))
        mechanism[k] = dict(
            mean_K_I=mk,
            delta_K_I=mk - fs_k,
            mean_Rprime_I=mrp,
            Rprime_rel_change=(mrp - fs_rp) / fs_rp,
            mean_p_I=mpi,
            delta_p_I=mpi - fs_pi,
            mean_p_wall=mpw,
            delta_p_wall=mpw - fs_pw,
            mean_c_wall_gauge=mcw,
            delta_c_wall_gauge=mcw - fs_cw,
        )

    # 4. Mean wall trajectories across t=1..20 (all 12 branches) and t=1..32 (coasting trio).
    trajectories = {k: wall_mid[k].mean(axis=(0, 1)).tolist() for k in BRANCH_KEYS}
    pred_trajectories = {
        'full_off_dense': MODEL['regimes']['full_off']['executed_at_j_mean']['dense']['walls'],
        'full_off_sham': MODEL['regimes']['full_off']['executed_at_j_mean']['sham']['walls'],
        'half_off_dense': MODEL['regimes']['half_off']['executed_at_j_mean']['dense']['walls'],
        'half_off_sham': MODEL['regimes']['half_off']['executed_at_j_mean']['sham']['walls'],
    }

    return dict(
        fidelity=fidelity,
        dose_response=dose_response,
        mechanism=mechanism,
        full_off_dense_misses=full_off_dense_misses,
        trajectories=trajectories,
        pred_trajectories=pred_trajectories,
    )


def render_html(summary, data):
    payload = dict(
        branches={k: dict(
            walls=summary['result']['branches'][k]['walls'],
            mean=summary['result']['branches'][k]['mean'],
            mse=summary['result']['branches'][k]['mse'],
            mean_signed=summary['result']['branches'][k]['mean_signed'],
            end_signed=summary['result']['branches'][k]['end_signed'],
            warn_090=summary['result']['branches'][k]['warn_090_repeats'],
            ledger=summary['result']['branches'][k]['ledger'],
        ) for k in BRANCH_KEYS},
        fidelity=data['fidelity'],
        mechanism=data['mechanism'],
        trajectories=data['trajectories'],
        pred_trajectories=data['pred_trajectories'],
    )
    html = TEMPLATE.read_text().replace('__DATA__', json.dumps(payload, separators=(',', ':'), sort_keys=True))
    return html.encode()


if __name__ == '__main__':
    data = derive()
    blob = encode(data)
    path = HERE / 'receipts/followup-003y.json'
    if sys.argv[1:] == ['create']:
        path.write_bytes(blob)
        if TEMPLATE.exists():
            summary = json.loads((OUT / 'summary.json').read_bytes())
            VIEW.write_bytes(render_html(summary, data))
    assert path.read_bytes() == blob
    if TEMPLATE.exists() and VIEW.exists():
        summary = json.loads((OUT / 'summary.json').read_bytes())
        assert VIEW.read_bytes() == render_html(summary, data)
    print('=== NONLINEAR FIDELITY ===')
    for k, v in data['fidelity'].items():
        if 'ratio_of_means' in v:
            obs = v.get('obs_lift_mean', v.get('obs_mean'))
            pred = v.get('pred_lift_mean', v.get('pred_mean'))
            print(f"  {k:28s}: obs={obs:+.5f}, pred={pred:+.5f}, ratio={v['ratio_of_means']*100:5.1f}% (SE={v['cluster_se']*100:.2f}%)")
    print('=== DOSE RESPONSE (full_off dense vs dense_half) ===', data['dose_response'])
    print('=== INTERIOR & GAUGE MECHANISM (key branches) ===')
    for k in ('full_support', 'half_off_dense', 'full_off_dense_half', 'full_off_sparse', 'full_off_dense', 'full_off_sham'):
        m = data['mechanism'][k]
        print(f"  {k:22s}: dK_I={m['delta_K_I']:+.4f}, dR'/R'={m['Rprime_rel_change']*100:+5.1f}%, dp_I={m['delta_p_I']:+.5f}, dp_w={m['delta_p_wall']:+.5f}, dc_w={m['delta_c_wall_gauge']:+.5f}")
    print(f"=== full_off_dense misses ({len(data['full_off_dense_misses'])} repeats out of 64) ===")
    for item in data['full_off_dense_misses']:
        print(' ', item)
