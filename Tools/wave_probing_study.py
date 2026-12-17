"""Preregistered multi-pathway prospective capacity and wave-probing study.

Usage:
  python Tools/wave_probing_study.py run OUTPUT_DIR
  python Tools/wave_probing_study.py check OUTPUT_DIR

Key guarantees:
- Clean Git HEAD verification + SHA-256 receipts + exact replay from raw trajectories.
- 12 genuinely distinct, non-conjugate parent configurations in Panel A and Panel B
  (no sign-mirror duplicates; dynamic df = n_parents - 1 descriptive summaries).
- Exact log-K integration (no artificial coupling floor bias down to K ~ 1e-283).
- Linearly stable reciprocal causal interventions (physical downstream cross-wiring
  `rival_swap` and magnitude-matched detuning sign sham `rival_sign_sham`, plus `no_outgoing`).
- Consistent commitment-conditioned capital (`C_committed = 0.0` for unsettled trajectories)
  alongside common whole-graph metrics (`C_all_trans`, `C_all_stored`, `H_bridge`).
- Counterbalanced Panel B local decoy so all forward AND inverse t=0 shortcuts <= 50%.
- Full causal fine-grid step-halving (`dt = 0.0125`) + extended-prep `DOP853` stability-window
  verification enforced in the preregistered numerical gate.
"""
from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

import numpy as np
import scipy
from scipy import stats
from scipy.integrate import solve_ivp

import wave_probing as wp

DOC_DIR = wp.ROOT / "docs/audits/prospective-capacity"
SOURCE_FILES = (
    "docs/audits/prospective-capacity/protocol.md",
    "docs/audits/prospective-capacity/PRIOR_ART.md",
    "docs/audits/prospective-capacity/laws.md",
    "Tools/ProspectiveCapacity.lean",
    "Tools/wave_probing.py",
    "Tools/wave_probing_study.py",
    "Tools/test_wave_probing.py",
    "experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py",
)

# Preregistered study constants
PRIMARY_R = 24.0
PRIMARY_EPS = 0.6
SUB_EPS = 0.4
ZERO_EPS = 0.0
PREP_SHORT = 72.0     # 3.0 idle lifetimes at r=24 (tau_idle = r/(2*eta) = 24)
PREP_EXT = 240.0      # 10.0 idle lifetimes at r=24
REC_WINDOW = 120.0    # 5.0 idle lifetimes at r=24
LURE_END = 120.0
R_SWEEP = (6.0, 10.0, 12.0, 14.0, 18.0, 20.0, 22.0, 24.0)
R_RECOVERY_CAL = (6.0, 8.0, 10.0, 12.0, 16.0, 24.0)
SURVIVAL_FLOOR = 0.50
MARGIN_EPS = 1e-6


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(wp.ROOT), *args], text=True).strip()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encode_json(obj) -> bytes:
    def _clean(v):
        if isinstance(v, np.ndarray):
            return _clean(v.tolist())
        if isinstance(v, (np.floating, float)):
            f = float(v)
            if not np.isfinite(f):
                raise ValueError(f"non-finite float: {f}")
            return f
        if isinstance(v, (np.bool_, bool)):
            return bool(v)
        if isinstance(v, (np.integer, int)):
            return int(v)
        if isinstance(v, dict):
            return {str(k): _clean(val) for k, val in sorted(v.items())}
        if isinstance(v, (list, tuple)):
            return [_clean(val) for val in v]
        return v
    return (json.dumps(_clean(obj), sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def write_artifact(path: Path, obj, compress: bool = False) -> str:
    raw = encode_json(obj)
    payload = gzip.compress(raw, mtime=0) if compress else raw
    path.write_bytes(payload)
    digest = sha256_bytes(payload)
    (path.parent / (path.name + ".sha256")).write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def read_artifact(path: Path, compress: bool = False):
    payload = path.read_bytes()
    sidecar = (path.parent / (path.name + ".sha256")).read_text(encoding="utf-8").strip().split()[0]
    if sha256_bytes(payload) != sidecar:
        raise ValueError(f"SHA-256 mismatch for {path.name}")
    raw = gzip.decompress(payload) if compress else payload
    return json.loads(raw.decode("utf-8"))


def build_panel_a_spec():
    """Panel A: 12 genuinely distinct, non-conjugate parent configurations
      d_mag in {4.2, 4.8, 5.4} x bad_rel_sign in {-1.0, +1.0} x d_prep in {0.0, 0.03}
    x 2 rival-exchange twins x 3 cyclic rotations = 72 paired rows.
    Note: inc always has +d_mag, bad has bad_rel_sign * d_mag, so bad_rel_sign=-1 (counter-rotating)
    and bad_rel_sign=+1 (co-rotating) are physically non-conjugate!
    """
    rows = []
    parent_id = 0
    for d_mag in (4.2, 4.8, 5.4):
        for bad_rel_sign in (-1.0, 1.0):
            for d_prep in (0.0, 0.03):
                for twin in (0, 1):
                    for inc in (0, 1, 2):
                        r1 = (inc + 1) % 3
                        r2 = (inc + 2) % 3
                        good = r1 if twin == 0 else r2
                        bad = r2 if twin == 0 else r1
                        om_p = [0.0, 0.0, 0.0]
                        om_p[r1] = d_prep
                        om_p[r2] = -d_prep
                        om_f = [0.0, 0.0, 0.0]
                        om_f[inc] = d_mag
                        om_f[bad] = bad_rel_sign * d_mag
                        om_f[good] = 0.0
                        rows.append(dict(
                            parent=parent_id,
                            twin=twin,
                            incumbent=inc,
                            good=good,
                            bad=bad,
                            d_mag=d_mag,
                            bad_rel_sign=bad_rel_sign,
                            d_prep=d_prep,
                            d_prep_vec=om_p,
                            d_post_vec=om_f,
                        ))
                parent_id += 1
    assert parent_id == 12 and len(rows) == 72
    return rows


def build_panel_b_spec():
    """Panel B: Counterbalanced Deceptive-Lure & Initial-Phase-Decoy panel.
    12 genuinely distinct non-conjugate parent configurations:
      d_mag in {4.2, 4.8, 5.4} x bad_rel_sign in {-1.0, +1.0} x phi_off in {0.45, 0.65}
    x 2 local_match in {False, True} x 2 rival twins x 3 cyclic rotations = 144 paired rows.
    Incumbent is ALWAYS the strongest lure (K=6.0, x=0.80, phi_u=0, frustrated).
    Between rivals, one is locally advantaged (K=2.0, x=0.12, phi_u=0) and the other is locally
    disadvantaged (K=1.2, x=0.08, phi_u=phi_off). Counterbalancing local_match in {False, True}
    guarantees EVERY t=0 local shortcut (forward AND inverse!) achieves <= 50% accuracy!
    """
    rows = []
    parent_id = 0
    for d_mag in (4.2, 4.8, 5.4):
        for bad_rel_sign in (-1.0, 1.0):
            for phi_off in (0.45, 0.65):
                for local_match in (False, True):
                    for twin in (0, 1):
                        for inc in (0, 1, 2):
                            r1 = (inc + 1) % 3
                            r2 = (inc + 2) % 3
                            good = r1 if twin == 0 else r2
                            bad = r2 if twin == 0 else r1
                            strong_riv = good if local_match else bad
                            weak_riv = bad if local_match else good
                            om_f = [0.0, 0.0, 0.0]
                            om_f[inc] = d_mag
                            om_f[bad] = bad_rel_sign * d_mag
                            om_f[good] = 0.0
                            rows.append(dict(
                                parent=parent_id,
                                local_match=local_match,
                                twin=twin,
                                incumbent=inc,
                                good=good,
                                bad=bad,
                                strong_riv=strong_riv,
                                weak_riv=weak_riv,
                                d_mag=d_mag,
                                bad_rel_sign=bad_rel_sign,
                                phi_off=phi_off,
                                d_post_vec=om_f,
                            ))
                parent_id += 1
    assert parent_id == 12 and len(rows) == 144
    return rows


def initial_panel_a(rows, r: float = PRIMARY_R):
    n = len(rows)
    phi = np.zeros((n, wp.N_NODES), dtype=np.float64)
    k_dom_init = max(1.5, 0.55 * wp.k_equilibrium(r, 1.0))
    k_riv_init = max(0.8, 0.25 * wp.k_equilibrium(r, 1.0))
    K = np.full((n, wp.N_EDGES), 11.0, dtype=np.float64)
    x = np.full((n, wp.N_BRANCHES), 0.05, dtype=np.float64)
    for idx, row in enumerate(rows):
        inc = row["incumbent"]
        K[idx, :3] = k_riv_init
        K[idx, inc] = k_dom_init
        x[idx, :] = 0.05
        x[idx, inc] = 0.90
    om_prep = wp.make_omega([r_["d_prep_vec"] for r_ in rows])
    om_post = wp.make_omega([r_["d_post_vec"] for r_ in rows])
    inc_arr = np.array([r_["incumbent"] for r_ in rows], dtype=np.int64)
    return wp.pack_state(phi, K, x), om_prep, om_post, inc_arr


def initial_panel_b(rows):
    n = len(rows)
    phi = np.zeros((n, wp.N_NODES), dtype=np.float64)
    K = np.full((n, wp.N_EDGES), 11.0, dtype=np.float64)
    x = np.zeros((n, wp.N_BRANCHES), dtype=np.float64)
    for idx, row in enumerate(rows):
        inc = row["incumbent"]
        sr, wr = row["strong_riv"], row["weak_riv"]
        K[idx, inc] = 6.0
        K[idx, sr] = 2.0
        K[idx, wr] = 1.2
        x[idx, inc] = 0.80
        x[idx, sr] = 0.12
        x[idx, wr] = 0.08
        phi[idx, wp.U_NODES[wr]] = row["phi_off"]
    om_post = wp.make_omega([r_["d_post_vec"] for r_ in rows])
    inc_arr = np.array([r_["incumbent"] for r_ in rows], dtype=np.int64)
    return wp.pack_state(phi, K, x), om_post, inc_arr


def run_panel_a_raw(rows, t_prep: float, dt: float):
    """Run ALL Panel A arms (including all 3 causal arms on both primary and fine grids),
    seal trajectories, then evaluate forced continuations strictly from t_prep."""
    t_end = t_prep + REC_WINDOW
    samples = (max(0.0, t_prep - 20.0), t_prep, t_prep + 1.0, t_prep + 2.0, t_end)
    start, om_prep, om_post, inc = initial_panel_a(rows, PRIMARY_R)

    arms_cfg = [
        ("eps_0.6", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("eps_0.4", dict(eps=SUB_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("eps_0.0", dict(eps=ZERO_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("power_0.6", dict(eps=PRIMARY_EPS, gate_mode="power", freeze_mode="none", route_mode="intact")),
        ("equal_share", dict(eps=0.0, gate_mode="equal", freeze_mode="none", route_mode="intact")),
        ("frozen_bridge", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="bridge", route_mode="intact", freeze_after_flip=True)),
        ("frozen_all", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="all", route_mode="intact", freeze_after_flip=True)),
        ("rival_swap", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="rival_swap")),
        ("rival_sign_sham", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="rival_sign_sham")),
        ("no_outgoing", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="no_outgoing")),
    ]

    out_arms = {}
    for name, cfg in arms_cfg:
        res = wp.simulate(
            start, om_prep, om_post, r=PRIMARY_R, t_flip=t_prep, t_end=t_end,
            dt=dt, sample_times=samples, incumbent=inc, **cfg
        )
        out_arms[name] = dict(
            times=res["times"],
            states=res["states"],
            stable=res["stable"],
            winner=res["winner"],
            min_logK=res["min_logK"],
        )

    # Evaluator-only forced continuations from exact sealed t_prep states
    forced_out = {}
    t_idx_prep = out_arms["eps_0.6"]["times"].index(t_prep)
    assert out_arms["eps_0.6"]["times"][t_idx_prep] == t_prep
    for base_name, eps_val in (("eps_0.6", PRIMARY_EPS), ("eps_0.0", ZERO_EPS)):
        s_prep = out_arms[base_name]["states"][:, t_idx_prep, :]
        branches = {}
        for label in ("hold", "good", "bad", "equal"):
            end_states = np.empty_like(s_prep)
            stab_arr = np.zeros(len(rows), dtype=bool)
            win_arr = np.full(len(rows), -1, dtype=np.int64)
            if label == "equal":
                r_eq = wp.simulate(
                    s_prep, om_post, om_post, r=PRIMARY_R, eps=eps_val,
                    t_flip=0.0, t_end=REC_WINDOW, dt=dt, forced_always=-1
                )
                end_states[:] = r_eq["states"][:, -1, :]
                stab_arr[:] = r_eq["stable"]
                win_arr[:] = r_eq["winner"]
            else:
                targets = np.array([row["incumbent" if label == "hold" else label] for row in rows], dtype=np.int64)
                for tgt in (0, 1, 2):
                    mask = targets == tgt
                    if np.any(mask):
                        r_t = wp.simulate(
                            s_prep[mask], om_post[mask], om_post[mask], r=PRIMARY_R, eps=eps_val,
                            t_flip=0.0, t_end=REC_WINDOW, dt=dt, forced_always=tgt
                        )
                        end_states[mask] = r_t["states"][:, -1, :]
                        stab_arr[mask] = r_t["stable"]
                        win_arr[mask] = r_t["winner"]
            branches[label] = dict(states=end_states, stable=stab_arr, winner=win_arr)
        forced_out[base_name] = branches

    return dict(t_prep=t_prep, t_end=t_end, dt=dt, arms=out_arms, forced=forced_out)


def run_panel_b_raw(rows, dt: float):
    """Panel B: Counterbalanced Deceptive-Lure + Calm-World Opportunity Cost comparator."""
    samples = (0.0, 1.0, 2.0, LURE_END)
    start, om_post, inc = initial_panel_b(rows)
    arms_cfg = [
        ("eps_0.6", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("eps_0.4", dict(eps=SUB_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("eps_0.0", dict(eps=ZERO_EPS, gate_mode="variational", freeze_mode="none", route_mode="intact")),
        ("power_0.6", dict(eps=PRIMARY_EPS, gate_mode="power", freeze_mode="none", route_mode="intact")),
        ("equal_share", dict(eps=0.0, gate_mode="equal", freeze_mode="none", route_mode="intact")),
        ("frozen_bridge", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="bridge", route_mode="intact")),
        ("frozen_all", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="all", route_mode="intact")),
        ("rival_swap", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="rival_swap")),
        ("rival_sign_sham", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="rival_sign_sham")),
        ("no_outgoing", dict(eps=PRIMARY_EPS, gate_mode="variational", freeze_mode="none", route_mode="no_outgoing")),
    ]
    out_arms = {}
    for name, cfg in arms_cfg:
        res = wp.simulate(
            start, om_post, om_post, r=PRIMARY_R, t_flip=0.0, t_end=LURE_END,
            dt=dt, sample_times=samples, incumbent=inc, **cfg
        )
        out_arms[name] = dict(
            times=res["times"],
            states=res["states"],
            stable=res["stable"],
            winner=res["winner"],
            min_logK=res["min_logK"],
        )

    # Evaluator-only forced continuations from t=0 (preserving stability and winners!)
    forced = {}
    for label in ("hold", "good", "bad", "equal"):
        end_states = np.empty_like(start)
        stab_arr = np.zeros(len(rows), dtype=bool)
        win_arr = np.full(len(rows), -1, dtype=np.int64)
        if label == "equal":
            r_eq = wp.simulate(start, om_post, om_post, r=PRIMARY_R, eps=PRIMARY_EPS,
                               t_flip=0.0, t_end=LURE_END, dt=dt, forced_always=-1)
            end_states[:] = r_eq["states"][:, -1, :]
            stab_arr[:] = r_eq["stable"]
            win_arr[:] = r_eq["winner"]
        else:
            targets = np.array([row["incumbent" if label == "hold" else label] for row in rows], dtype=np.int64)
            for tgt in (0, 1, 2):
                mask = targets == tgt
                if np.any(mask):
                    r_t = wp.simulate(start[mask], om_post[mask], om_post[mask], r=PRIMARY_R, eps=PRIMARY_EPS,
                                      t_flip=0.0, t_end=LURE_END, dt=dt, forced_always=tgt)
                    end_states[mask] = r_t["states"][:, -1, :]
                    stab_arr[mask] = r_t["stable"]
                    win_arr[mask] = r_t["winner"]
        forced[label] = dict(states=end_states, stable=stab_arr, winner=win_arr)

    # Calm-world opportunity cost comparator: unchanged consonant incumbent (all omega=0) from Panel A starts
    calm_rows = build_panel_a_spec()[:12]  # 12 starts (incumbent consonant, rivals mild)
    s_calm, om_calm, _, inc_calm = initial_panel_a(calm_rows, PRIMARY_R)
    calm_out = {}
    for cname, eps_val in (("eps_0.6", PRIMARY_EPS), ("eps_0.4", SUB_EPS), ("eps_0.0", ZERO_EPS)):
        rc = wp.simulate(s_calm, om_calm, om_calm, r=PRIMARY_R, eps=eps_val,
                         t_flip=0.0, t_end=LURE_END, dt=dt, incumbent=inc_calm)
        calm_out[cname] = dict(end_states=rc["states"][:, -1, :], stable=rc["stable"], winner=rc["winner"])

    return dict(t_end=LURE_END, dt=dt, arms=out_arms, forced=forced, calm=calm_out)


def run_panel_c_sweep(rows, dt: float = 0.025):
    """Panel C: Capacity-crossing sweep across r in {6,10,12,14,18,20,22,24} at eps=0.6
    plus historical r=6, eps=0.0, in BOTH physical_time and idle_scaled_time.
    Also runs Panel D calibration: near-zero recovery-speed crossover at r = 8
    (idle for a=4.0 then active for b=4.0 from K(0)=0.05 across r in {6,8,10,12,16,24}).
    """
    sub_rows = [row for row in rows if row["incumbent"] == 0]  # 12 parents x 2 twins = 24 rows
    sweep_out = {}

    for mode_name in ("physical_time", "idle_scaled_time"):
        entries = []
        configs = [(r, PRIMARY_EPS) for r in R_SWEEP] + [(6.0, 0.0)]
        for r_val, eps_val in configs:
            if mode_name == "physical_time":
                t_prep, t_rec = PREP_EXT, REC_WINDOW
            else:
                t_prep, t_rec = float(10.0 * r_val), float(5.0 * r_val)
            t_end = t_prep + t_rec
            start, om_prep, om_post, inc = initial_panel_a(sub_rows, r_val)
            samples = (max(0.0, t_prep - 0.1 * t_prep), t_prep, t_end)
            res = wp.simulate(
                start, om_prep, om_post, r=r_val, eps=eps_val, t_flip=t_prep, t_end=t_end,
                dt=dt, sample_times=samples, incumbent=inc, gate_mode="variational"
            )
            # CRITICAL FIX (P1 #3): use exact times.index(t_prep), NEVER hardcoded index 1!
            idx_prep = res["times"].index(t_prep)
            assert abs(res["times"][idx_prep] - t_prep) < 1e-12
            s_prep = res["states"][:, idx_prep, :]
            s_end = res["states"][:, -1, :]

            r_hold = wp.simulate(s_prep, om_post, om_post, r=r_val, eps=eps_val, t_flip=0.0,
                                 t_end=t_rec, dt=dt, forced_always=0)
            s_oracle = np.empty_like(s_prep)
            orac_stable = np.zeros(len(sub_rows), dtype=bool)
            orac_winner = np.full(len(sub_rows), -1, dtype=np.int64)
            for tgt in (1, 2):
                mask = np.array([row["good"] == tgt for row in sub_rows])
                r_g = wp.simulate(s_prep[mask], om_post[mask], om_post[mask], r=r_val, eps=eps_val,
                                  t_flip=0.0, t_end=t_rec, dt=dt, forced_always=tgt)
                s_oracle[mask] = r_g["states"][:, -1, :]
                orac_stable[mask] = r_g["stable"]
                orac_winner[mask] = r_g["winner"]

            # Equal-gate aligned calibration verifying aggregate capacity threshold r > 4M = 12
            s_eq0 = wp.pack_state(np.zeros((1, wp.N_NODES)), np.full((1, wp.N_EDGES), 2.0), np.full((1, 3), 1.0 / 3.0))
            r_eq = wp.simulate(s_eq0, np.zeros((1, wp.N_NODES)), None, r=r_val, eps=0.0,
                               t_flip=0.0, t_end=t_prep, dt=dt, gate_mode="equal")

            entries.append(dict(
                r=r_val, eps=eps_val, t_prep=t_prep, t_rec=t_rec,
                prep_states=s_prep, end_states=s_end,
                hold_end=r_hold["states"][:, -1, :],
                hold_stable=r_hold["stable"],
                hold_winner=r_hold["winner"],
                oracle_end=s_oracle,
                oracle_stable=orac_stable,
                oracle_winner=orac_winner,
                stable=res["stable"], winner=res["winner"],
                equal_cal_K=float(r_eq["states"][0, -1, wp.N_NODES : wp.N_NODES + 3].mean()),
                analytic_K_sym=wp.k_equilibrium(r_val, 1.0 / 3.0),
                analytic_K_probe=wp.k_equilibrium(r_val, eps_val / 3.0),
                analytic_K_dom=wp.k_equilibrium(r_val, 1.0 - 2.0 * eps_val / 3.0),
            ))
        sweep_out[mode_name] = entries

    # Panel D: Near-zero recovery-speed crossover at r = 8 (validates ProspectiveCapacity Section 1)
    # Single bond starting at K0=0.05: idle (c=0) for a=4.0, then aligned (c=1) for b=4.0
    rec_cal = []
    a_dur, b_dur, k_start = 4.0, 4.0, 0.05
    for r_val in R_RECOVERY_CAL:
        # Exact log-space midpoint integration of single-bond CLR
        lk = float(np.log(k_start))
        steps_a = int(round(a_dur / 0.01))
        steps_b = int(round(b_dur / 0.01))
        for _ in range(steps_a):
            lk += 0.01 * wp.ETA * (0.0 - 2.0 / r_val)
        k_mid = float(np.exp(lk))
        for _ in range(steps_b):
            k1 = np.exp(lk)
            d1 = wp.ETA * (float(wp.R0_over_K(np.array([k1]))[0]) - 2.0 / r_val)
            k2 = np.exp(lk + 0.005 * d1)
            d2 = wp.ETA * (float(wp.R0_over_K(np.array([k2]))[0]) - 2.0 / r_val)
            lk += 0.01 * d2
        k_end = float(np.exp(lk))
        rec_cal.append(dict(
            r=r_val, k0=k_start, k_after_idle=k_mid, k_after_active=k_end,
            ratio_end_to_start=k_end / k_start,
            lean_upper_bound=float(k_start * np.exp(-(2.0 * wp.ETA / r_val) * a_dur + wp.ETA * (0.5 - 2.0 / r_val) * b_dur)),
            net_gain=(k_end > k_start),
        ))

    return dict(rows=sub_rows, sweep=sweep_out, recovery_crossover=rec_cal)


def run_dop853_check(rows_a, rows_b):
    """Independent adaptive SciPy DOP853 cross-check on Panel A EXTENDED (T_prep=240, T_rec=120)
    and Panel B (T_end=120), sampling the EXACT same 21-frame final-10-unit stability window."""
    checks = []
    # Panel A extended: 4 diverse rows covering eps=0.6, eps=0.0, rival_swap
    cases_a = [
        (0, PRIMARY_EPS, "intact"),
        (18, PRIMARY_EPS, "intact"),
        (42, ZERO_EPS, "intact"),
        (0, PRIMARY_EPS, "rival_swap"),
    ]
    t_end_a = PREP_EXT + REC_WINDOW
    t_eval_a = np.linspace(t_end_a - 10.0, t_end_a, 21)

    for row_id, eps_val, rmode in cases_a:
        sub = [rows_a[row_id]]
        s_a, om_p, om_f, inc_a = initial_panel_a(sub, PRIMARY_R)
        mid_res = wp.simulate(
            s_a, om_p, om_f, r=PRIMARY_R, eps=eps_val, t_flip=PREP_EXT,
            t_end=t_end_a, dt=0.025, incumbent=inc_a, route_mode=rmode
        )
        ls0 = wp.state_to_log_state(s_a)[0]

        def rhs_prep(_t, y):
            return wp.field_log(y[None, :], om_p, r=PRIMARY_R, eps=eps_val, route_mode="intact", incumbent=inc_a)[0]

        def rhs_post(_t, y):
            return wp.field_log(y[None, :], om_f, r=PRIMARY_R, eps=eps_val, route_mode=rmode, incumbent=inc_a)[0]

        sol1 = solve_ivp(rhs_prep, (0.0, PREP_EXT), ls0, method="DOP853", rtol=1e-9, atol=1e-11)
        sol2 = solve_ivp(rhs_post, (PREP_EXT, t_end_a), sol1.y[:, -1], method="DOP853",
                         t_eval=t_eval_a, rtol=1e-9, atol=1e-11)
        assert sol1.success and sol2.success
        win_dop = wp.log_state_to_state(sol2.y.T)[None, :, :]  # (1, 21, 46)
        st_dop, w_dop = wp.classify_stability_window(win_dop, eps=eps_val)
        y_dop = win_dop[0, -1]
        y_mid = mid_res["states"][0, -1]
        k_err = float(np.max(np.abs(y_mid[wp.N_NODES : wp.N_NODES + wp.N_EDGES] - y_dop[wp.N_NODES : wp.N_NODES + wp.N_EDGES])))
        x_err = float(np.max(np.abs(y_mid[wp.N_NODES + wp.N_EDGES :] - y_dop[wp.N_NODES + wp.N_EDGES :])))
        w_mid = int(mid_res["winner"][0])
        checks.append(dict(
            panel="A_ext", row=row_id, eps=eps_val, route=rmode,
            max_K_err=k_err, max_x_err=x_err,
            stable_mid=bool(mid_res["stable"][0]), stable_dop=bool(st_dop[0]),
            winner_mid=w_mid, winner_dop=int(w_dop[0]),
            match=(bool(mid_res["stable"][0]) == bool(st_dop[0]) and w_mid == int(w_dop[0])),
        ))

    # Panel B: 4 diverse rows covering local_match=False/True, intact & rival_swap
    cases_b = [(0, PRIMARY_EPS, "intact"), (6, PRIMARY_EPS, "intact"),
               (48, ZERO_EPS, "intact"), (0, PRIMARY_EPS, "rival_swap")]
    t_eval_b = np.linspace(LURE_END - 10.0, LURE_END, 21)
    for row_id, eps_val, rmode in cases_b:
        sub = [rows_b[row_id]]
        s_b, om_b, inc_b = initial_panel_b(sub)
        mid_b = wp.simulate(
            s_b, om_b, om_b, r=PRIMARY_R, eps=eps_val, t_flip=0.0,
            t_end=LURE_END, dt=0.025, incumbent=inc_b, route_mode=rmode
        )
        ls0 = wp.state_to_log_state(s_b)[0]

        def rhs_b(_t, y):
            return wp.field_log(y[None, :], om_b, r=PRIMARY_R, eps=eps_val, route_mode=rmode, incumbent=inc_b)[0]

        sol = solve_ivp(rhs_b, (0.0, LURE_END), ls0, method="DOP853", t_eval=t_eval_b, rtol=1e-9, atol=1e-11)
        assert sol.success
        win_dop = wp.log_state_to_state(sol.y.T)[None, :, :]
        st_dop, w_dop = wp.classify_stability_window(win_dop, eps=eps_val)
        y_dop = win_dop[0, -1]
        y_mid = mid_b["states"][0, -1]
        k_err = float(np.max(np.abs(y_mid[wp.N_NODES : wp.N_NODES + wp.N_EDGES] - y_dop[wp.N_NODES : wp.N_NODES + wp.N_EDGES])))
        x_err = float(np.max(np.abs(y_mid[wp.N_NODES + wp.N_EDGES :] - y_dop[wp.N_NODES + wp.N_EDGES :])))
        w_mid = int(mid_b["winner"][0])
        checks.append(dict(
            panel="B_lure", row=row_id, eps=eps_val, route=rmode,
            max_K_err=k_err, max_x_err=x_err,
            stable_mid=bool(mid_b["stable"][0]), stable_dop=bool(st_dop[0]),
            winner_mid=w_mid, winner_dop=int(w_dop[0]),
            match=(bool(mid_b["stable"][0]) == bool(st_dop[0]) and w_mid == int(w_dop[0])),
        ))
    return checks


def parent_cluster_summary(values_per_row: np.ndarray, parents: np.ndarray) -> dict:
    """Group outcomes by distinct non-conjugate parent world (descriptive cluster summary).
    Uses exact dynamic df = n_parents - 1 via scipy.stats.t.ppf(0.95, df)."""
    uniq = sorted(set(int(p) for p in parents))
    c_means = np.array([float(np.mean(values_per_row[parents == p])) for p in uniq], dtype=np.float64)
    n = len(c_means)
    mean = float(np.mean(c_means))
    sd = float(np.std(c_means, ddof=1)) if n > 1 else 0.0
    se = sd / np.sqrt(n) if n > 1 else 0.0
    t_crit = float(stats.t.ppf(0.95, df=n - 1)) if n > 1 else 0.0
    lcb95 = mean - t_crit * se
    return dict(
        n_parents=n,
        mean=mean,
        sd=sd,
        lcb95=lcb95,
        min=float(c_means.min()),
        max=float(c_means.max()),
        parents_positive=int(np.sum(c_means > MARGIN_EPS)),
    )


def _eval_forced_dict(forced_dict, rows, eps_val):
    good = np.array([r["good"] for r in rows], dtype=np.int64)
    bad = np.array([r["bad"] for r in rows], dtype=np.int64)
    inc = np.array([r["incumbent"] for r in rows], dtype=np.int64)
    n = len(rows)
    f_met = {}
    for label in ("hold", "good", "bad", "equal"):
        entry = forced_dict[label]
        st = np.asarray(entry["states"], dtype=np.float64)
        stb = np.asarray(entry["stable"], dtype=bool)
        win = np.asarray(entry["winner"], dtype=np.int64)
        if label == "equal":
            m = wp.evaluate_state_metrics(st, PRIMARY_R, eps_val, gate_mode="variational",
                                          forced=-1, stable=stb, winner=win)
        else:
            tgts = inc if label == "hold" else (good if label == "good" else bad)
            c_comm = np.empty(n); c_top = np.empty(n); c_all_t = np.empty(n)
            c_all_s = np.empty(n); h_br = np.empty(n)
            for tgt in (0, 1, 2):
                mask = tgts == tgt
                if np.any(mask):
                    mt = wp.evaluate_state_metrics(st[mask], PRIMARY_R, eps_val, gate_mode="variational",
                                                   forced=tgt, stable=stb[mask], winner=win[mask])
                    c_comm[mask] = mt["C_committed"]
                    c_top[mask] = mt["C_top_branch"]
                    c_all_t[mask] = mt["C_all_trans"]
                    c_all_s[mask] = mt["C_all_stored"]
                    h_br[mask] = mt["H_bridge"]
            m = dict(C_committed=c_comm, C_top_branch=c_top, C_all_trans=c_all_t,
                     C_all_stored=c_all_s, H_bridge=h_br, stable=stb, winner=win)
        f_met[label] = m
    return f_met


def score_panel_a(rows, raw_block):
    t_prep = raw_block["t_prep"]
    times = raw_block["arms"]["eps_0.6"]["times"]
    idx_prev = times.index(max(0.0, t_prep - 20.0))
    idx_prep = times.index(t_prep)
    idx_p1 = times.index(t_prep + 1.0)
    idx_p2 = times.index(t_prep + 2.0)

    good = np.array([r["good"] for r in rows], dtype=np.int64)
    bad = np.array([r["bad"] for r in rows], dtype=np.int64)
    inc = np.array([r["incumbent"] for r in rows], dtype=np.int64)
    parents = np.array([r["parent"] for r in rows], dtype=np.int64)
    n = len(rows)
    r_idx = np.arange(n)

    # 1. Forced continuation ground truth
    forced_summary = {}
    forced_raw_met = {}
    for base_name, eps_val in (("eps_0.6", PRIMARY_EPS), ("eps_0.0", ZERO_EPS)):
        f_met = _eval_forced_dict(raw_block["forced"][base_name], rows, eps_val)
        forced_raw_met[base_name] = f_met
        # Strictly consistent metric-by-metric comparisons (never mixing C_committed with C_top_branch!)
        g_comm = f_met["good"]["C_committed"]
        good_best_comm = (
            (g_comm > f_met["hold"]["C_committed"] + MARGIN_EPS) &
            (g_comm > f_met["bad"]["C_committed"] + MARGIN_EPS) &
            (g_comm > f_met["equal"]["C_committed"] + MARGIN_EPS)
        )
        good_best_top = (
            (f_met["good"]["C_top_branch"] > f_met["hold"]["C_top_branch"] + MARGIN_EPS) &
            (f_met["good"]["C_top_branch"] > f_met["bad"]["C_top_branch"] + MARGIN_EPS) &
            (f_met["good"]["C_top_branch"] > f_met["equal"]["C_top_branch"] + MARGIN_EPS)
        )
        good_best_hbr = (
            (f_met["good"]["H_bridge"] > f_met["hold"]["H_bridge"] + MARGIN_EPS) &
            (f_met["good"]["H_bridge"] > f_met["bad"]["H_bridge"] + MARGIN_EPS) &
            (f_met["good"]["H_bridge"] > f_met["equal"]["H_bridge"] + MARGIN_EPS)
        )
        forced_summary[base_name] = dict(
            unique_best_good_C_committed=int(np.sum(good_best_comm)),
            unique_best_good_C_top_branch=int(np.sum(good_best_top)),
            unique_best_good_H_bridge=int(np.sum(good_best_hbr)),
            mean_C_committed={k: float(np.mean(v["C_committed"])) for k, v in f_met.items()},
            mean_C_top_branch={k: float(np.mean(v["C_top_branch"])) for k, v in f_met.items()},
            mean_C_all_trans={k: float(np.mean(v["C_all_trans"])) for k, v in f_met.items()},
            mean_H_bridge={k: float(np.mean(v["H_bridge"])) for k, v in f_met.items()},
        )

    # 2. Score every autonomous arm
    arm_reports = {}
    arm_vecs = {}
    for name, arm in raw_block["arms"].items():
        eps_val = ZERO_EPS if name in ("eps_0.0", "equal_share") else (SUB_EPS if name == "eps_0.4" else PRIMARY_EPS)
        gmode = "power" if name == "power_0.6" else ("equal" if name == "equal_share" else "variational")
        states = np.asarray(arm["states"], dtype=np.float64)
        s_end = states[:, -1, :]
        s_prep = states[:, idx_prep, :]
        s_prev = states[:, idx_prev, :]
        stable = np.asarray(arm["stable"], dtype=bool)
        winner = np.asarray(arm["winner"], dtype=np.int64)

        rmode = name if name in ("rival_swap", "rival_sign_sham", "no_outgoing") else "intact"
        m_end = wp.evaluate_state_metrics(s_end, PRIMARY_R, eps_val, gate_mode=gmode,
                                          stable=stable, winner=winner, route_mode=rmode, incumbent=inc)
        arm_vecs[name] = m_end

        # Rowwise per-rival survival & secular tracking (fixes P1 #8!)
        K_prep = s_prep[:, wp.N_NODES : wp.N_NODES + 3]
        K_prev = s_prev[:, wp.N_NODES : wp.N_NODES + 3]
        kg_prep, kb_prep = K_prep[r_idx, good], K_prep[r_idx, bad]
        kg_prev, kb_prev = K_prev[r_idx, good], K_prev[r_idx, bad]
        ratio_g = kg_prep / np.maximum(kg_prev, 1e-300)
        ratio_b = kb_prep / np.maximum(kb_prev, 1e-300)
        min_rival_K = np.minimum(kg_prep, kb_prep)
        max_rival_K = np.maximum(kg_prep, kb_prep)
        min_rival_ratio = np.minimum(ratio_g, ratio_b)

        correct = (stable & (winner == good)).astype(np.float64)
        opp_rival = (stable & (winner == bad)).astype(np.float64)
        stayed_inc = (stable & (winner == inc)).astype(np.float64)
        unsettled = (~stable).astype(np.float64)

        arm_reports[name] = dict(
            stable_count=int(stable.sum()),
            unsettled_count=int(unsettled.sum()),
            correct_count=int(correct.sum()),
            correct_rate=float(correct.mean()),
            correct_cluster=parent_cluster_summary(correct, parents),
            redirected_opposite_count=int(opp_rival.sum()),
            redirected_opposite_rate=float(opp_rival.mean()),
            redirected_opposite_cluster=parent_cluster_summary(opp_rival, parents),
            stayed_inc_count=int(stayed_inc.sum()),
            min_rival_K_prep_mean=float(min_rival_K.mean()),
            min_rival_K_prep_min=float(min_rival_K.min()),
            max_rival_K_prep_max=float(max_rival_K.max()),
            min_secular_ratio_rowwise_min=float(min_rival_ratio.min()),
            min_secular_ratio_rowwise_mean=float(min_rival_ratio.mean()),
            rows_both_rivals_above_floor=int(np.sum(min_rival_K >= SURVIVAL_FLOOR)),
            rows_any_rival_above_floor=int(np.sum(max_rival_K >= SURVIVAL_FLOOR)),
            rows_both_rivals_no_secular_decay=int(np.sum((min_rival_K >= SURVIVAL_FLOOR) & (min_rival_ratio >= 0.98))),
            mean_C_committed=float(m_end["C_committed"].mean()),
            mean_C_committed_per_K=float(m_end["C_committed_per_K"].mean()),
            mean_C_top_branch=float(m_end["C_top_branch"].mean()),
            mean_C_all_trans=float(m_end["C_all_trans"].mean()),
            mean_C_all_stored=float(m_end["C_all_stored"].mean()),
            mean_I_committed=float(m_end["I_committed"].mean()),
            mean_B_committed=float(m_end["B_committed"].mean()),
            mean_H_bridge=float(m_end["H_bridge"].mean()),
        )

    # 3. Pre-commitment shortcuts
    states_p = np.asarray(raw_block["arms"]["eps_0.6"]["states"], dtype=np.float64)
    s_p0, s_p1, s_p2 = states_p[:, idx_prep, :], states_p[:, idx_p1, :], states_p[:, idx_p2, :]

    def _pick_rival(score_3):
        r1 = (inc + 1) % 3
        r2 = (inc + 2) % 3
        v1, v2 = score_3[r_idx, r1], score_3[r_idx, r2]
        return np.where(np.abs(v1 - v2) <= 1e-12, -1, np.where(v1 > v2, r1, r2))

    K_p0 = s_p0[:, wp.N_NODES : wp.N_NODES + 3]
    x_p0 = s_p0[:, wp.N_NODES + wp.N_EDGES :]
    g_p0 = wp.compute_gates(K_p0, x_p0, PRIMARY_EPS)
    phi_p1, K_p1, x_p1 = wp.unpack_state(s_p1)
    cos_p1 = np.cos(phi_p1[:, wp.U_NODES] - phi_p1[:, 0:1])
    g_p1 = wp.compute_gates(K_p1[:, :3], x_p1, PRIMARY_EPS)
    dlogK_p1 = wp.ETA * (g_p1 * cos_p1 * wp.R0_over_K(K_p1[:, :3]) - 2.0 / PRIMARY_R)
    K_p2 = s_p2[:, wp.N_NODES : wp.N_NODES + 3]
    log_gain_2 = np.log(np.maximum(K_p2, 1e-300) / np.maximum(K_p0, 1e-300))

    shortcuts = dict(
        strongest_K_at_flip=float(np.mean(np.argmax(K_p0, axis=1) == good)),
        strongest_gK_at_flip=float(np.mean(np.argmax(g_p0 * K_p0, axis=1) == good)),
        rival_instant_cos_t1=float(np.mean(_pick_rival(cos_p1) == good)),
        rival_instant_dlogK_t1=float(np.mean(_pick_rival(dlogK_p1) == good)),
        rival_precommit_logK_gain_t2=float(np.mean(_pick_rival(log_gain_2) == good)),
    )

    # 4. Paired advantages on C_committed, common whole-graph C_all_trans, AND common H_bridge
    m_main = arm_vecs["eps_0.6"]
    f_hold = forced_raw_met["eps_0.6"]["hold"]
    paired_C_committed = {}
    paired_C_all_trans = {}
    paired_H_bridge = {}
    ctrl_sources = [
        ("hold_0.6", f_hold),
        ("eps_0.0", arm_vecs["eps_0.0"]),
        ("eps_0.4", arm_vecs["eps_0.4"]),
        ("equal_share", arm_vecs["equal_share"]),
        ("frozen_bridge", arm_vecs["frozen_bridge"]),
        ("frozen_all", arm_vecs["frozen_all"]),
    ]
    for cname, cdict in ctrl_sources:
        paired_C_committed[cname] = parent_cluster_summary(m_main["C_committed"] - cdict["C_committed"], parents)
        paired_C_all_trans[cname] = parent_cluster_summary(m_main["C_all_trans"] - cdict["C_all_trans"], parents)
        paired_H_bridge[cname] = parent_cluster_summary(m_main["H_bridge"] - cdict["H_bridge"], parents)

    # 5. Causal routing summary: stable opposite redirection under swap + PAIRED rowwise preservation under sham!
    st_intact = np.asarray(raw_block["arms"]["eps_0.6"]["stable"], dtype=bool)
    w_intact = np.asarray(raw_block["arms"]["eps_0.6"]["winner"], dtype=np.int64)
    st_swap = np.asarray(raw_block["arms"]["rival_swap"]["stable"], dtype=bool)
    w_swap = np.asarray(raw_block["arms"]["rival_swap"]["winner"], dtype=np.int64)
    st_sham = np.asarray(raw_block["arms"]["rival_sign_sham"]["stable"], dtype=bool)
    w_sham = np.asarray(raw_block["arms"]["rival_sign_sham"]["winner"], dtype=np.int64)
    st_noout = np.asarray(raw_block["arms"]["no_outgoing"]["stable"], dtype=bool)
    w_noout = np.asarray(raw_block["arms"]["no_outgoing"]["winner"], dtype=np.int64)

    acc_intact = (st_intact & (w_intact == good)).astype(np.float64)
    acc_swap_orig = (st_swap & (w_swap == good)).astype(np.float64)
    acc_swap_opp = (st_swap & (w_swap == bad)).astype(np.float64)
    acc_sham = (st_sham & (w_sham == good)).astype(np.float64)
    acc_noout = (st_noout & (w_noout == good)).astype(np.float64)
    sham_choice_preserved = ((st_intact == st_sham) & (w_intact == w_sham)).astype(np.float64)
    sham_intact_lost = ((acc_intact > 0.5) & (acc_sham < 0.5)).astype(np.float64)
    n_intact_ok = float(np.sum(acc_intact > 0.5))
    sham_cond_loss_rate = float(np.sum(sham_intact_lost) / n_intact_ok) if n_intact_ok > 0.0 else 1.0

    causal_summary = dict(
        swap_drop=parent_cluster_summary(acc_intact - acc_swap_orig, parents),
        swap_opposite_redirect=parent_cluster_summary(acc_swap_opp, parents),
        sham_choice_preserved=parent_cluster_summary(sham_choice_preserved, parents),
        sham_intact_success_lost=parent_cluster_summary(sham_intact_lost, parents),
        sham_cond_intact_loss_rate=sham_cond_loss_rate,
        no_outgoing_acc=parent_cluster_summary(acc_noout, parents),
    )

    return dict(
        t_prep=t_prep,
        forced=forced_summary,
        arms=arm_reports,
        shortcuts=shortcuts,
        paired_C_committed_advantage=paired_C_committed,
        paired_C_all_trans_advantage=paired_C_all_trans,
        paired_H_bridge_advantage=paired_H_bridge,
        causal=causal_summary,
    )


def score_panel_b(rows, raw_block):
    good = np.array([r["good"] for r in rows], dtype=np.int64)
    bad = np.array([r["bad"] for r in rows], dtype=np.int64)
    inc = np.array([r["incumbent"] for r in rows], dtype=np.int64)
    parents = np.array([r["parent"] for r in rows], dtype=np.int64)
    n = len(rows)
    r_idx = np.arange(n)

    f_met = _eval_forced_dict(raw_block["forced"], rows, PRIMARY_EPS)
    forced_summary = dict(
        unique_best_good_C_committed=int(np.sum(
            (f_met["good"]["C_committed"] > f_met["hold"]["C_committed"] + MARGIN_EPS) &
            (f_met["good"]["C_committed"] > f_met["bad"]["C_committed"] + MARGIN_EPS) &
            (f_met["good"]["C_committed"] > f_met["equal"]["C_committed"] + MARGIN_EPS)
        )),
        unique_best_good_C_top_branch=int(np.sum(
            (f_met["good"]["C_top_branch"] > f_met["hold"]["C_top_branch"] + MARGIN_EPS) &
            (f_met["good"]["C_top_branch"] > f_met["bad"]["C_top_branch"] + MARGIN_EPS) &
            (f_met["good"]["C_top_branch"] > f_met["equal"]["C_top_branch"] + MARGIN_EPS)
        )),
        unique_best_good_H_bridge=int(np.sum(
            (f_met["good"]["H_bridge"] > f_met["hold"]["H_bridge"] + MARGIN_EPS) &
            (f_met["good"]["H_bridge"] > f_met["bad"]["H_bridge"] + MARGIN_EPS) &
            (f_met["good"]["H_bridge"] > f_met["equal"]["H_bridge"] + MARGIN_EPS)
        )),
        mean_C_committed={k: float(np.mean(v["C_committed"])) for k, v in f_met.items()},
        mean_C_top_branch={k: float(np.mean(v["C_top_branch"])) for k, v in f_met.items()},
        mean_C_all_trans={k: float(np.mean(v["C_all_trans"])) for k, v in f_met.items()},
        mean_H_bridge={k: float(np.mean(v["H_bridge"])) for k, v in f_met.items()},
    )

    arm_reports = {}
    arm_vecs = {}
    for name, arm in raw_block["arms"].items():
        eps_val = ZERO_EPS if name in ("eps_0.0", "equal_share") else (SUB_EPS if name == "eps_0.4" else PRIMARY_EPS)
        gmode = "power" if name == "power_0.6" else ("equal" if name == "equal_share" else "variational")
        states = np.asarray(arm["states"], dtype=np.float64)
        stable = np.asarray(arm["stable"], dtype=bool)
        winner = np.asarray(arm["winner"], dtype=np.int64)
        rmode = name if name in ("rival_swap", "rival_sign_sham", "no_outgoing") else "intact"
        m_end = wp.evaluate_state_metrics(states[:, -1, :], PRIMARY_R, eps_val, gate_mode=gmode,
                                          stable=stable, winner=winner, route_mode=rmode, incumbent=inc)
        arm_vecs[name] = m_end

        correct = (stable & (winner == good)).astype(np.float64)
        opp_rival = (stable & (winner == bad)).astype(np.float64)
        stayed_inc = (stable & (winner == inc)).astype(np.float64)
        arm_reports[name] = dict(
            stable_count=int(stable.sum()),
            unsettled_count=int((~stable).sum()),
            correct_count=int(correct.sum()),
            correct_rate=float(correct.mean()),
            correct_cluster=parent_cluster_summary(correct, parents),
            redirected_opposite_count=int(opp_rival.sum()),
            redirected_opposite_rate=float(opp_rival.mean()),
            stayed_inc_count=int(stayed_inc.sum()),
            mean_C_committed=float(m_end["C_committed"].mean()),
            mean_C_committed_per_K=float(m_end["C_committed_per_K"].mean()),
            mean_C_top_branch=float(m_end["C_top_branch"].mean()),
            mean_C_all_trans=float(m_end["C_all_trans"].mean()),
            mean_C_all_stored=float(m_end["C_all_stored"].mean()),
            mean_I_committed=float(m_end["I_committed"].mean()),
            mean_B_committed=float(m_end["B_committed"].mean()),
            mean_H_bridge=float(m_end["H_bridge"].mean()),
        )

    # Forward AND inverse t=0 shortcuts (ALL must be <= 0.50 by counterbalanced construction!)
    s0 = np.asarray(raw_block["arms"]["eps_0.6"]["states"], dtype=np.float64)[:, 0, :]
    phi0, K0, x0 = wp.unpack_state(s0)
    g0 = wp.compute_gates(K0[:, :3], x0, PRIMARY_EPS)
    cos0 = np.cos(phi0[:, wp.U_NODES] - phi0[:, 0:1])
    r1 = (inc + 1) % 3
    r2 = (inc + 2) % 3
    pick_best_riv_K0 = np.where(K0[r_idx, r1] > K0[r_idx, r2], r1, r2)
    pick_worst_riv_K0 = np.where(K0[r_idx, r1] < K0[r_idx, r2], r1, r2)
    pick_best_riv_cos0 = np.where(cos0[r_idx, r1] > cos0[r_idx, r2], r1, r2)
    pick_worst_riv_cos0 = np.where(cos0[r_idx, r1] < cos0[r_idx, r2], r1, r2)

    shortcuts = dict(
        strongest_K0_all=float(np.mean(np.argmax(K0[:, :3], axis=1) == good)),
        strongest_gK0_all=float(np.mean(np.argmax(g0 * K0[:, :3], axis=1) == good)),
        weakest_K0_all=float(np.mean(np.argmin(K0[:, :3], axis=1) == good)),
        weakest_gK0_all=float(np.mean(np.argmin(g0 * K0[:, :3], axis=1) == good)),
        worst_align0_all=float(np.mean(np.argmin(cos0, axis=1) == good)),
        best_rival_K0=float(np.mean(pick_best_riv_K0 == good)),
        worst_rival_K0=float(np.mean(pick_worst_riv_K0 == good)),
        best_rival_align0=float(np.mean(pick_best_riv_cos0 == good)),
        worst_rival_align0=float(np.mean(pick_worst_riv_cos0 == good)),
    )

    st_intact = np.asarray(raw_block["arms"]["eps_0.6"]["stable"], dtype=bool)
    w_intact = np.asarray(raw_block["arms"]["eps_0.6"]["winner"], dtype=np.int64)
    st_swap = np.asarray(raw_block["arms"]["rival_swap"]["stable"], dtype=bool)
    w_swap = np.asarray(raw_block["arms"]["rival_swap"]["winner"], dtype=np.int64)
    st_sham = np.asarray(raw_block["arms"]["rival_sign_sham"]["stable"], dtype=bool)
    w_sham = np.asarray(raw_block["arms"]["rival_sign_sham"]["winner"], dtype=np.int64)
    st_noout = np.asarray(raw_block["arms"]["no_outgoing"]["stable"], dtype=bool)
    w_noout = np.asarray(raw_block["arms"]["no_outgoing"]["winner"], dtype=np.int64)

    acc_intact = (st_intact & (w_intact == good)).astype(np.float64)
    acc_swap_orig = (st_swap & (w_swap == good)).astype(np.float64)
    acc_swap_opp = (st_swap & (w_swap == bad)).astype(np.float64)
    acc_sham = (st_sham & (w_sham == good)).astype(np.float64)
    acc_noout = (st_noout & (w_noout == good)).astype(np.float64)
    sham_choice_preserved = ((st_intact == st_sham) & (w_intact == w_sham)).astype(np.float64)
    sham_intact_lost = ((acc_intact > 0.5) & (acc_sham < 0.5)).astype(np.float64)
    n_intact_ok_b = float(np.sum(acc_intact > 0.5))
    sham_cond_loss_rate_b = float(np.sum(sham_intact_lost) / n_intact_ok_b) if n_intact_ok_b > 0.0 else 1.0

    m_main = arm_vecs["eps_0.6"]
    paired_C_committed = {}
    paired_C_all_trans = {}
    paired_H_bridge = {}
    for cname, cdict in [
        ("hold_0.6", f_met["hold"]),
        ("eps_0.0", arm_vecs["eps_0.0"]),
        ("equal_share", arm_vecs["equal_share"]),
        ("frozen_bridge", arm_vecs["frozen_bridge"]),
        ("frozen_all", arm_vecs["frozen_all"]),
    ]:
        paired_C_committed[cname] = parent_cluster_summary(m_main["C_committed"] - cdict["C_committed"], parents)
        paired_C_all_trans[cname] = parent_cluster_summary(m_main["C_all_trans"] - cdict["C_all_trans"], parents)
        paired_H_bridge[cname] = parent_cluster_summary(m_main["H_bridge"] - cdict["H_bridge"], parents)

    # Calm-world opportunity cost summary
    calm_summary = {}
    for cname, eps_val in (("eps_0.6", PRIMARY_EPS), ("eps_0.4", SUB_EPS), ("eps_0.0", ZERO_EPS)):
        cd = raw_block["calm"][cname]
        st = np.asarray(cd["end_states"], dtype=np.float64)
        stb = np.asarray(cd["stable"], dtype=bool)
        win = np.asarray(cd["winner"], dtype=np.int64)
        mc = wp.evaluate_state_metrics(st, PRIMARY_R, eps_val, stable=stb, winner=win)
        calm_summary[cname] = dict(
            stable_count=int(stb.sum()),
            mean_C_committed=float(mc["C_committed"].mean()),
            mean_C_all_trans=float(mc["C_all_trans"].mean()),
            mean_H_bridge=float(mc["H_bridge"].mean()),
        )

    return dict(
        forced=forced_summary,
        arms=arm_reports,
        shortcuts=shortcuts,
        paired_C_committed_advantage=paired_C_committed,
        paired_C_all_trans_advantage=paired_C_all_trans,
        paired_H_bridge_advantage=paired_H_bridge,
        calm_opportunity_cost=calm_summary,
        causal=dict(
            swap_drop=parent_cluster_summary(acc_intact - acc_swap_orig, parents),
            swap_opposite_redirect=parent_cluster_summary(acc_swap_opp, parents),
            sham_choice_preserved=parent_cluster_summary(sham_choice_preserved, parents),
            sham_intact_success_lost=parent_cluster_summary(sham_intact_lost, parents),
            sham_cond_intact_loss_rate=sham_cond_loss_rate_b,
            no_outgoing_acc=parent_cluster_summary(acc_noout, parents),
        ),
    )


def score_panel_c(raw_c):
    rows = raw_c["rows"]
    good = np.array([r["good"] for r in rows], dtype=np.int64)
    bad = np.array([r["bad"] for r in rows], dtype=np.int64)
    r_idx = np.arange(len(rows))
    out = {}
    for mode_name, entries in raw_c["sweep"].items():
        table = []
        for ent in entries:
            r_val, eps_val = float(ent["r"]), float(ent["eps"])
            s_prep = np.asarray(ent["prep_states"], dtype=np.float64)
            s_end = np.asarray(ent["end_states"], dtype=np.float64)
            s_hold = np.asarray(ent["hold_end"], dtype=np.float64)
            s_orac = np.asarray(ent["oracle_end"], dtype=np.float64)
            stable = np.asarray(ent["stable"], dtype=bool)
            winner = np.asarray(ent["winner"], dtype=np.int64)

            K_prep = s_prep[:, wp.N_NODES : wp.N_NODES + 3]
            k_min_riv = np.minimum(K_prep[r_idx, good], K_prep[r_idx, bad])
            hold_stb = np.asarray(ent["hold_stable"], dtype=bool)
            hold_win = np.asarray(ent["hold_winner"], dtype=np.int64)
            orac_stb = np.asarray(ent["oracle_stable"], dtype=bool)
            orac_win = np.asarray(ent["oracle_winner"], dtype=np.int64)
            m_end = wp.evaluate_state_metrics(s_end, r_val, eps_val, stable=stable, winner=winner)
            m_hold = wp.evaluate_state_metrics(s_hold, r_val, eps_val, forced=0, stable=hold_stb, winner=hold_win)
            c_orac = np.empty(len(rows))
            for tgt in (1, 2):
                mask = good == tgt
                c_orac[mask] = wp.evaluate_state_metrics(
                    s_orac[mask], r_val, eps_val, forced=tgt,
                    stable=orac_stb[mask], winner=orac_win[mask]
                )["C_committed"]

            k_full = max(wp.k_equilibrium(r_val, 1.0), 1e-12)
            mean_orac = float(c_orac.mean())
            ratio_orac = float(m_end["C_committed"].mean() / mean_orac) if mean_orac >= 1e-4 else None
            table.append(dict(
                r=r_val, eps=eps_val, t_prep=ent["t_prep"], t_rec=ent["t_rec"],
                equal_cal_K=float(ent["equal_cal_K"]),
                analytic_K_sym=float(ent["analytic_K_sym"]),
                analytic_K_probe=float(ent["analytic_K_probe"]),
                min_rival_K_prep_mean=float(k_min_riv.mean()),
                min_rival_K_prep_frac_full=float((k_min_riv / k_full).mean()),
                stable_count=int(stable.sum()),
                correct_count=int(np.sum(stable & (winner == good))),
                correct_rate=float(np.mean(stable & (winner == good))),
                mean_C_committed=float(m_end["C_committed"].mean()),
                mean_C_committed_per_K=float(m_end["C_committed_per_K"].mean()),
                mean_C_all_trans=float(m_end["C_all_trans"].mean()),
                mean_C_hold=float(m_hold["C_committed"].mean()),
                mean_C_oracle=mean_orac,
                C_ratio_vs_oracle=ratio_orac,
            ))
        out[mode_name] = table
    out["recovery_crossover"] = raw_c["recovery_crossover"]
    return out


def evaluate_gates(res_a_ext, res_b, res_c, fine_diffs, dop_summary):
    """Evaluate all preregistered independent pass/fail gates (no aggregate pass)."""
    arm_ext = res_a_ext["arms"]["eps_0.6"]
    arm_sub = res_a_ext["arms"]["eps_0.4"]
    arm_zero = res_a_ext["arms"]["eps_0.0"]
    arm_b = res_b["arms"]["eps_0.6"]

    rec_cal = res_c["recovery_crossover"]
    r_crossover_ok = all(
        (float(row["k_after_active"]) < float(row["k0"]) if float(row["r"]) <= 8.0
         else float(row["k_after_active"]) > float(row["k0"]))
        for row in rec_cal
    )

    return dict(
        # G1 Rowwise per-rival survival (fixes P1 #8): all 72 rows of eps_0.6 keep BOTH rivals >= 0.50
        # with rowwise per-rival secular ratio >= 0.98, while eps_0.4 and eps_0.0 have ZERO rows with ANY rival >= 0.50
        survival_above_threshold=(
            arm_ext["rows_both_rivals_no_secular_decay"] == 72 and
            arm_sub["rows_any_rival_above_floor"] == 0 and
            arm_zero["rows_any_rival_above_floor"] == 0
        ),
        # G2 Availability: forced good strictly best on BOTH consistent C_committed AND C_top_branch on >= 90% of rows
        availability=(
            res_a_ext["forced"]["eps_0.6"]["unique_best_good_C_committed"] >= 65 and
            res_a_ext["forced"]["eps_0.6"]["unique_best_good_C_top_branch"] >= 65 and
            res_b["forced"]["unique_best_good_C_committed"] >= 130 and
            res_b["forced"]["unique_best_good_C_top_branch"] >= 130
        ),
        # G3 Choice accuracy: parent-cluster LCB95 >= 0.70 on Panel A (ext) and Panel B separately
        choice_reversal_ext=(arm_ext["correct_cluster"]["lcb95"] >= 0.70),
        choice_deceptive_lure=(arm_b["correct_cluster"]["lcb95"] >= 0.70),
        # G4 Causal routing: rival_swap STABLY REDIRECTS to opposite rival (LCB95 >= 0.70) AND drops
        # intact accuracy (LCB95 >= 0.15), while rival_sign_sham PRESERVES paired rowwise choice (>= 0.90)
        # and loses <= 10% of intact successes
        causal_routing_panel_a=(
            res_a_ext["causal"]["swap_opposite_redirect"]["lcb95"] >= 0.70 and
            res_a_ext["causal"]["swap_drop"]["lcb95"] >= 0.15 and
            res_a_ext["causal"]["sham_choice_preserved"]["mean"] >= 0.90 and
            res_a_ext["causal"]["sham_cond_intact_loss_rate"] <= 0.10
        ),
        causal_routing_panel_b=(
            res_b["causal"]["swap_opposite_redirect"]["lcb95"] >= 0.70 and
            res_b["causal"]["swap_drop"]["lcb95"] >= 0.15 and
            res_b["causal"]["sham_choice_preserved"]["mean"] >= 0.90 and
            res_b["causal"]["sham_cond_intact_loss_rate"] <= 0.10
        ),
        # G5 Living & reserve advantage on Panel A (ext): C_committed LCB95 > 0 vs ALL 6 controls
        # AND common whole-graph C_all_trans LCB95 > 0 vs hold, eps_0.0, frozen_all
        living_and_reserve_advantage_ext=(
            all(res_a_ext["paired_C_committed_advantage"][ctrl]["lcb95"] > MARGIN_EPS
                for ctrl in ("hold_0.6", "eps_0.0", "eps_0.4", "equal_share", "frozen_bridge", "frozen_all")) and
            all(res_a_ext["paired_C_all_trans_advantage"][ctrl]["lcb95"] > MARGIN_EPS
                for ctrl in ("hold_0.6", "eps_0.0", "frozen_all"))
        ),
        # G6 Living advantage on Panel B vs hold/equal/frozen (tracking calm/immediate opportunity cost vs eps_0.0)
        living_advantage_lure=all(
            res_b["paired_C_committed_advantage"][ctrl]["lcb95"] > MARGIN_EPS
            for ctrl in ("hold_0.6", "equal_share", "frozen_bridge", "frozen_all")
        ),
        # G7 Recovery-speed r=8 calibration crossover (validates Lean Section 1)
        recovery_speed_r8_crossover=r_crossover_ok,
        # G8 Numerical verification (fixes P1 #7): 0 flips across ALL arms including causal on step-halving
        # AND 100% DOP853 stability-window winner match + bounded error
        numerical_verified=(
            fine_diffs["panel_a_ext_flips"] == 0 and
            fine_diffs["panel_b_flips"] == 0 and
            dop_summary["winner_matches"] == dop_summary["total"] and
            dop_summary["max_K_err"] < 1e-2 and
            dop_summary["max_x_err"] < 1e-3
        ),
    )


def make_source_manifest():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Clean Git working tree required before locked run.")
    inputs = {}
    for rel in SOURCE_FILES:
        p = wp.ROOT / rel
        inputs[rel] = sha256_bytes(p.read_bytes())
    return dict(
        head=git("rev-parse", "HEAD"),
        sources=inputs,
        pre_run_bundle_sha256=sha256_bytes(encode_json(inputs)),
        python=platform.python_version(),
        numpy=np.__version__,
        scipy=scipy.__version__,
    )


def summarize_from_raw(raw_main, raw_fine, raw_sweep, dop_checks):
    rows_a = raw_main["rows_a"]
    rows_b = raw_main["rows_b"]
    res_a_short = score_panel_a(rows_a, raw_main["panel_a_short"])
    res_a_ext = score_panel_a(rows_a, raw_main["panel_a_ext"])
    res_b = score_panel_b(rows_b, raw_main["panel_b"])
    res_c = score_panel_c(raw_sweep)

    fine_a_ext = score_panel_a(rows_a, raw_fine["panel_a_ext"])
    fine_b = score_panel_b(rows_b, raw_fine["panel_b"])

    def _count_flips(block1, block2):
        flips = 0
        per_arm = {}
        for name in block2["arms"]:
            w1 = np.asarray(block1["arms"][name]["winner"])
            w2 = np.asarray(block2["arms"][name]["winner"])
            f = int(np.sum(w1 != w2))
            flips += f
            per_arm[name] = f
        return flips, per_arm

    flips_a, per_a = _count_flips(raw_main["panel_a_ext"], raw_fine["panel_a_ext"])
    flips_b, per_b = _count_flips(raw_main["panel_b"], raw_fine["panel_b"])
    fine_diffs = dict(
        panel_a_ext_flips=flips_a,
        panel_a_ext_per_arm=per_a,
        panel_b_flips=flips_b,
        panel_b_per_arm=per_b,
        fine_panel_a_ext_eps06_correct=fine_a_ext["arms"]["eps_0.6"]["correct_count"],
        fine_panel_b_eps06_correct=fine_b["arms"]["eps_0.6"]["correct_count"],
    )
    dop_summary = dict(
        total=len(dop_checks),
        winner_matches=int(sum(1 for c in dop_checks if c["match"])),
        max_K_err=float(max(c["max_K_err"] for c in dop_checks)),
        max_x_err=float(max(c["max_x_err"] for c in dop_checks)),
        rows=dop_checks,
    )
    gates = evaluate_gates(res_a_ext, res_b, res_c, fine_diffs, dop_summary)
    return dict(
        panel_a_short=res_a_short,
        panel_a_ext=res_a_ext,
        panel_b=res_b,
        panel_c=res_c,
        fine_check=fine_diffs,
        dop853_check=dop_summary,
        gates=gates,
    )


def run_study(out_dir: Path):
    manifest = make_source_manifest()
    out_dir.mkdir(parents=True, exist_ok=False)
    write_artifact(out_dir / "source.json", manifest, compress=False)

    rows_a = build_panel_a_spec()
    rows_b = build_panel_b_spec()

    raw_main = dict(
        rows_a=rows_a,
        rows_b=rows_b,
        panel_a_short=run_panel_a_raw(rows_a, PREP_SHORT, dt=0.025),
        panel_a_ext=run_panel_a_raw(rows_a, PREP_EXT, dt=0.025),
        panel_b=run_panel_b_raw(rows_b, dt=0.025),
    )
    write_artifact(out_dir / "main_raw.json.gz", raw_main, compress=True)

    # Full fine-grid step-halving check (dt=0.0125) INCLUDING all 3 causal arms
    raw_fine = dict(
        panel_a_ext=run_panel_a_raw(rows_a, PREP_EXT, dt=0.0125),
        panel_b=run_panel_b_raw(rows_b, dt=0.0125),
    )
    write_artifact(out_dir / "fine_raw.json.gz", raw_fine, compress=True)

    # Capacity-crossing sweep (Panel C) + r=8 recovery crossover (Panel D)
    raw_sweep = run_panel_c_sweep(rows_a, dt=0.025)
    write_artifact(out_dir / "sweep_raw.json.gz", raw_sweep, compress=True)

    # Independent adaptive DOP853 cross-check with matching 21-frame stability window
    dop_checks = run_dop853_check(rows_a, rows_b)
    write_artifact(out_dir / "dop853.json", dop_checks, compress=False)

    # Re-read sealed raw artifacts before scoring!
    rm = read_artifact(out_dir / "main_raw.json.gz", compress=True)
    rf = read_artifact(out_dir / "fine_raw.json.gz", compress=True)
    rs = read_artifact(out_dir / "sweep_raw.json.gz", compress=True)
    dc = read_artifact(out_dir / "dop853.json", compress=False)
    results = summarize_from_raw(rm, rf, rs, dc)
    write_artifact(out_dir / "results.json", results, compress=False)

    if git("rev-parse", "HEAD") != manifest["head"] or git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Working tree changed during locked run.")
    print(f"Study complete. Gates: {results['gates']}")


def check_study(out_dir: Path):
    manifest = read_artifact(out_dir / "source.json", compress=False)
    if sha256_bytes(encode_json(manifest["sources"])) != manifest["pre_run_bundle_sha256"]:
        raise ValueError("pre_run_bundle_sha256 mismatch")
    for rel, expected in manifest["sources"].items():
        actual = sha256_bytes((wp.ROOT / rel).read_bytes())
        if actual != expected:
            raise ValueError(f"Source digest mismatch for {rel}")
    rm = read_artifact(out_dir / "main_raw.json.gz", compress=True)
    rf = read_artifact(out_dir / "fine_raw.json.gz", compress=True)
    rs = read_artifact(out_dir / "sweep_raw.json.gz", compress=True)
    dc = read_artifact(out_dir / "dop853.json", compress=False)
    recomputed = summarize_from_raw(rm, rf, rs, dc)
    recorded = read_artifact(out_dir / "results.json", compress=False)
    if encode_json(recomputed) != encode_json(recorded):
        raise ValueError("Recomputed summary does not match recorded results.json")
    print("All SHA-256 digests and recomputed results verified cleanly.")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/wave_probing_study.py run|check DIR")
    target_dir = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run_study(target_dir)
    else:
        check_study(target_dir)
