"""
Exploratory Post-Audit Diagnostics for Round 1 `claude-opus-5-5` Findings (`reviews/run_r1_diagnostics.py`).

STRICT PREREGISTRATION DISCIPLINE:
  - Does NOT modify ANY locked code file (`__init__.py`, `d418_engine.py`, `d418_world.py`,
    `d418_tasks.py`, `check_seed_disjointness.py`, `run_d418.py`, `generate_report.py`),
    `PREREG_LOCK.json`, `artifacts/results_dev.json`, `artifacts/seed_disjointness.json`,
    or `results_d418.json`.
  - Runs purely exploratory diagnostics requested by the Round 1 audit:
      1. Exact Bessel A&S 9.7.1 comparison (locked vs fixed vs scipy.special.i0e/i1e).
      2. Runtime max(kappa), frac(kappa > 18), and max(ep_relax_res) across all 20 fresh
         seeds in L1 Intact, L4 Intact, and L4 NoHomeostasis (locked kernel).
      3. Exploratory Patched-Bessel L4 replay across all 20 fresh seeds (local runtime-only
         fixed Bessel kernel) testing whether L4 Intact is bit-exact invariant and whether
         L4 NoHomeostasis still collapses when the kappa > 18 sign error is corrected.
      4. Exploratory matched EP_Only control (EP_Only_NoSR vs EP_Only_NoSR_Shuffled, n=20).
      5. Complete L2 per-seed Gold/Red ledger & unrounded wall-stuck/cosine statistics.
      6. Committed-HEAD d414 observatory_adapter.py SHA-256 & 120-frame replay verification,
         d414 git diff reconciliation, live SHA-256 verification of all 9 locked files,
         and hardened d418_server.py live HTTP + WebSocket smoke test (including N12 guards).

Zero AI, zero neural networks, zero bare `assert` statements.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

from pathlib import Path

_REV_DIR = Path(__file__).resolve().parent
_STUDY_DIR = _REV_DIR.parent
os.environ["NUMBA_CACHE_DIR"] = str(_STUDY_DIR / ".numba_cache")
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import ast
import base64
from concurrent.futures import ProcessPoolExecutor
import copy
import hashlib
import importlib.util
import json
import math
import socket
import struct
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from typing import Any

from numba import njit
import numpy as np
from scipy.special import i0e, i1e

import d418_engine as eng
from d418_engine import (
    D418Config,
    FIRST_HIDDEN,
    MOTOR_DEMOD_C,
    N_BODY,
    N_HIDDEN,
    N_SENSORY,
    LivingAmoebaOrganism,
    SharedFrameLieTransportSystem,
    _nb_bessel_log_i0_and_ratio,
    _require,
)
from d418_tasks import (
    FRESH_SEEDS,
    _goal_waypoints_for_seed,
    _step_and_record,
    _window_stats,
    summarize_paired_diffs,
)
from d418_world import D418WorldConfig, LivingPetriDishWorld


# ---------------------------------------------------------------------------
# Runtime-Only Fixed Bessel A&S 9.7.1 Kernel (NEVER touches locked d418_engine.py)
# Line-for-line copy of d418_engine.py::_nb_bessel_log_i0_and_ratio &
# _nb_relax_body_ep_phase with ONLY the 1-line (odd2*odd2 - 4.0) sign fix + kappa logging.
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_bessel_log_i0_and_ratio_fixed(kappa: float) -> tuple[float, float]:
    if kappa < 1e-8:
        k2 = kappa * kappa
        return 0.25 * k2, 0.5 - k2 / 16.0
    if kappa <= 18.0:
        half = 0.5 * kappa
        h2 = half * half
        s0 = 1.0
        s1_over_k = 0.5
        term0 = 1.0
        term1 = 0.5
        for m in range(1, 50):
            fm = float(m)
            term0 *= h2 / (fm * fm)
            term1 *= h2 / (fm * (fm + 1.0))
            s0 += term0
            s1_over_k += term1
            if term0 < 1e-16 * s0:
                break
        return math.log(s0), s1_over_k / s0
    inv_8k = 1.0 / (8.0 * kappa)
    p0 = 1.0
    p1 = 1.0
    t0 = 1.0
    t1 = 1.0
    for m in range(1, 10):
        odd2 = float(2 * m - 1)
        t0 *= (odd2 * odd2) * inv_8k / float(m)
        t1 *= (odd2 * odd2 - 4.0) * inv_8k / float(m)
        p0 += t0
        p1 += t1
    log_i0 = kappa - 0.5 * math.log(2.0 * math.pi * kappa) + math.log(p0)
    ratio_over_k = (p1 / p0) / kappa
    return log_i0, ratio_over_k


@njit(cache=True, nogil=True)
def _nb_relax_body_ep_phase_diag(
    z_init: np.ndarray,
    body_C: np.ndarray,
    excitability: np.ndarray,
    cubic: np.ndarray,
    quintic: np.ndarray,
    drive: np.ndarray,
    frozen_inh: np.ndarray,
    motor_demod: np.ndarray,
    target_dir: complex,
    beta: float,
    t_act: float,
    dt: float,
    mom: float,
    max_steps: int,
    tol: float,
    use_fixed_bessel: bool,
) -> tuple[np.ndarray, float, int, float]:
    N = z_init.shape[0]
    n_s = 16
    n_m = 16
    first_h = 32
    inv_t = 1.0 / t_act

    z = z_init.copy()
    v = np.zeros(N, dtype=np.complex128)
    f = np.empty(N, dtype=np.complex128)
    has_nudge = (beta != 0.0)

    res = 1e9
    steps_used = max_steps
    max_kappa = 0.0
    c_f2 = 0.0
    for i in range(N):
        for j in range(N):
            cij = body_C[i, j]
            c_f2 += cij.real * cij.real + cij.imag * cij.imag
    c_norm_est = math.sqrt(c_f2)
    inv_diag = np.empty(N, dtype=np.float64)
    for i in range(N):
        d_i = abs(excitability[i]) + 1.5 + c_norm_est
        if i >= first_h:
            d_i += abs(frozen_inh[i - first_h])
        inv_diag[i] = min(dt, 0.50 / d_i)
    rail_z = 6.0

    for step in range(max_steps):
        nudge_coeff = 0.0 + 0.0j
        if has_nudge:
            zbar_r = 0.0
            zbar_i = 0.0
            for o in range(n_m):
                dm = motor_demod[o]
                zm = z[n_s + o]
                zbar_r += dm.real * zm.real - dm.imag * zm.imag
                zbar_i += dm.real * zm.imag + dm.imag * zm.real
            z_mag = math.hypot(zbar_r, zbar_i)
            kappa = z_mag * inv_t
            if kappa > max_kappa:
                max_kappa = kappa
            if use_fixed_bessel:
                _, r_over_k = _nb_bessel_log_i0_and_ratio_fixed(kappa)
            else:
                _, r_over_k = _nb_bessel_log_i0_and_ratio(kappa)
            scale_mean = r_over_k * inv_t
            diff_r = target_dir.real - scale_mean * zbar_r
            diff_i = target_dir.imag - scale_mean * zbar_i
            nudge_coeff = (beta * inv_t) * (diff_r + 1j * diff_i)

        res = 0.0
        for i in range(N):
            zi = z[i]
            a2 = zi.real * zi.real + zi.imag * zi.imag
            exc_i = excitability[i]
            if i >= first_h:
                exc_i -= frozen_inh[i - first_h]
            acc_r = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.real + drive[i].real
            acc_i = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.imag + drive[i].imag
            for j in range(N):
                cij = body_C[i, j]
                if cij.real != 0.0 or cij.imag != 0.0:
                    zj = z[j]
                    acc_r += cij.real * zj.real - cij.imag * zj.imag
                    acc_i += cij.real * zj.imag + cij.imag * zj.real
            if has_nudge and n_s <= i < first_h:
                dm = motor_demod[i - n_s]
                acc_r += dm.real * nudge_coeff.real + dm.imag * nudge_coeff.imag
                acc_i += dm.real * nudge_coeff.imag - dm.imag * nudge_coeff.real
            f[i] = acc_r + 1j * acc_i
            mag = math.hypot(acc_r, acc_i)
            if mag > res:
                res = mag

        if res < tol:
            steps_used = step
            break

        dot_vf = 0.0
        for i in range(N):
            dot_vf += v[i].real * f[i].real + v[i].imag * f[i].imag
        m_eff = 0.0 if dot_vf < 0.0 else mom
        for i in range(N):
            nv = m_eff * v[i] + inv_diag[i] * f[i]
            v[i] = nv
            zn = z[i] + nv
            az = math.hypot(zn.real, zn.imag)
            if az > rail_z:
                zn = zn * (rail_z / az)
                v[i] = 0.0 + 0.0j
            z[i] = zn

    return z, res, steps_used, max_kappa


@njit(cache=True, nogil=True)
def _nb_body_ep_contrast_diag(
    z_start: np.ndarray,
    body_C: np.ndarray,
    allowed_bonds: np.ndarray,
    excitability: np.ndarray,
    cubic: np.ndarray,
    quintic: np.ndarray,
    drive: np.ndarray,
    frozen_inh: np.ndarray,
    motor_demod: np.ndarray,
    target_dir: complex,
    beta: float,
    t_act: float,
    dt: float,
    mom: float,
    max_steps: int,
    tol: float,
    use_fixed_bessel: bool,
) -> tuple[np.ndarray, np.ndarray, float, int, float, int]:
    z0, r0, s0, k0 = _nb_relax_body_ep_phase_diag(
        z_start, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, 0.0, t_act, dt, mom, max_steps, tol, use_fixed_bessel,
    )
    zp, rp, sp, kp = _nb_relax_body_ep_phase_diag(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, +beta, t_act, dt, mom, max_steps, tol, use_fixed_bessel,
    )
    zm, rm, sm, km = _nb_relax_body_ep_phase_diag(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, -beta, t_act, dt, mom, max_steps, tol, use_fixed_bessel,
    )
    N = z0.shape[0]
    grad = np.zeros((N, N), dtype=np.complex128)
    inv_2b = 1.0 / (2.0 * beta)
    for i in range(N):
        zpi = zp[i]
        zmi = zm[i]
        for j in range(i + 1, N):
            if allowed_bonds[i, j]:
                gp = zpi * np.conj(zp[j]) - zmi * np.conj(zm[j])
                val = gp * inv_2b
                grad[i, j] = val
                grad[j, i] = np.conj(val)
    max_res = r0
    if rp > max_res:
        max_res = rp
    if rm > max_res:
        max_res = rm
    max_k = k0
    if kp > max_k:
        max_k = kp
    if km > max_k:
        max_k = km
    gt18 = 1 if (kp > 18.0 or km > 18.0) else 0
    return z0, grad, max_res, s0 + sp + sm, max_k, gt18


class DiagnosticAmoeba(LivingAmoebaOrganism):
    """Subclass logging runtime kappa & EP residuals and optionally using the fixed Bessel kernel."""

    def __init__(
        self,
        seed: int,
        config: D418Config | None = None,
        *,
        shared_lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem] | None = None,
        use_fixed_bessel: bool = False,
    ) -> None:
        super().__init__(seed, config, shared_lie_pair=shared_lie_pair)
        self._use_fixed_bessel = bool(use_fixed_bessel)
        self.diag_max_kappa = 0.0
        self.diag_n_ep_calls = 0
        self.diag_n_kappa_gt18 = 0
        self.diag_max_ep_res = 0.0
        self.diag_n_unconverged = 0

    def ep_measure_contrast(
        self,
        drive: np.ndarray,
        target_angle: float,
        *,
        beta: float | None = None,
        tol: float | None = None,
        max_steps: int | None = None,
        frozen_inh: np.ndarray | None = None,
    ) -> dict[str, Any]:
        cfg = self.cfg
        b_val = float(cfg.ep_beta if beta is None else beta)
        tol_val = float(cfg.ep_relax_tol if tol is None else tol)
        ms_val = int(cfg.ep_relax_max_steps if max_steps is None else max_steps)
        f_inh = np.zeros(N_HIDDEN, dtype=np.float64) if frozen_inh is None else np.ascontiguousarray(frozen_inh, dtype=np.float64)
        u_dir = complex(math.cos(float(target_angle)), math.sin(float(target_angle)))

        z0, grad, max_res, steps_used, max_k, gt18 = _nb_body_ep_contrast_diag(
            self.state, self.body_C, self.allowed_bonds,
            self.excitability, self.cubic, self.quintic,
            np.ascontiguousarray(drive, dtype=np.complex128), f_inh,
            MOTOR_DEMOD_C, u_dir, b_val, cfg.t_act,
            cfg.ep_relax_dt, cfg.ep_relax_mom, ms_val, tol_val,
            self._use_fixed_bessel,
        )
        self.diag_n_ep_calls += 1
        self.diag_n_kappa_gt18 += int(gt18)
        if max_k > self.diag_max_kappa:
            self.diag_max_kappa = float(max_k)
        if max_res > self.diag_max_ep_res:
            self.diag_max_ep_res = float(max_res)
        if max_res > tol_val:
            self.diag_n_unconverged += 1
        if self._interventions["elig_zero"]:
            grad = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self.c1_audit["max_ep_relax_res"] = max(float(self.c1_audit["max_ep_relax_res"]), float(max_res))
        return {
            "z0": z0,
            "grad": grad,
            "max_res": float(max_res),
            "steps_used": int(steps_used),
            "max_refrac_inh_during_ep": 0.0,
            "max_onset_pulse_during_ep": 0.0,
            "max_gate_during_ep": 0.0,
            "max_c4_delta_during_ep": 0.0,
        }


def _diag_worker_seed(seed: int) -> dict[str, Any]:
    base_cfg = D418Config()
    base_org = LivingAmoebaOrganism(seed, base_cfg)
    lie_pair = (base_org.lie_sp2, base_org.lie_so4)

    # 1. L1 Intact runtime kappa & residual + Matched EP_Only_NoSR vs EP_Only_NoSR_Shuffled
    w_cfg_l1 = D418WorldConfig(n_nutrients=4, n_toxins=4, respawn_entities=True)
    ws_l1 = seed * 10 + 1

    org_l1 = DiagnosticAmoeba(seed, copy.deepcopy(base_cfg), shared_lie_pair=lie_pair, use_fixed_bessel=False)
    w_l1 = LivingPetriDishWorld(ws_l1, w_cfg_l1)
    for _ in range(600):
        _step_and_record(org_l1, w_l1)

    cfg_ep = copy.deepcopy(base_cfg)
    cfg_ep.use_sr = False
    cfg_ep.use_eplan_thrust = False
    cfg_ep_shuf = copy.deepcopy(cfg_ep)
    cfg_ep_shuf.shuffle_outcome_signs = True

    org_ep = LivingAmoebaOrganism(seed, cfg_ep, shared_lie_pair=lie_pair)
    w_ep = LivingPetriDishWorld(ws_l1, w_cfg_l1)
    recs_ep = [_step_and_record(org_ep, w_ep) for _ in range(600)]
    ep_late = _window_stats(recs_ep, 300, 600)

    org_eps = LivingAmoebaOrganism(seed, cfg_ep_shuf, shared_lie_pair=lie_pair)
    w_eps = LivingPetriDishWorld(ws_l1, w_cfg_l1)
    recs_eps = [_step_and_record(org_eps, w_eps) for _ in range(600)]
    eps_late = _window_stats(recs_eps, 300, 600)

    # 2. L4 (T=2000): Locked Intact, Locked NoHomeostasis, Patched Intact, Patched NoHomeostasis
    T_total = 2000
    teleport_ticks = tuple(range(200, T_total, 200))
    waypoints = _goal_waypoints_for_seed(seed + 7, len(teleport_ticks))
    w_cfg_l4 = D418WorldConfig(n_nutrients=4, n_toxins=4, respawn_entities=True)
    ws_l4 = seed * 10 + 4

    def _run_l4(use_homeo: bool, use_fixed: bool) -> dict[str, Any]:
        cfg_m = copy.deepcopy(base_cfg)
        cfg_m.use_homeostasis = use_homeo
        org = DiagnosticAmoeba(seed, cfg_m, shared_lie_pair=lie_pair, use_fixed_bessel=use_fixed)
        world = LivingPetriDishWorld(ws_l4, w_cfg_l4)
        tp_map = dict(zip(teleport_ticks, waypoints))
        recs = []
        for idx in range(T_total):
            if idx in tp_map:
                world.move_goal(*tp_map[idx])
            recs.append(_step_and_record(org, world))
        late = _window_stats(recs, 1500, 2000)
        return {
            "late_netV": late["net_viability"],
            "late_prec": late["precision"],
            "max_abs_energy": round(max(abs(r["energy"]) for r in recs), 5),
            "max_body_c_norm": round(max(r["body_c_norm"] for r in recs), 5),
            "max_kappa": round(float(org.diag_max_kappa), 6),
            "n_ep_calls": int(org.diag_n_ep_calls),
            "n_kappa_gt18": int(org.diag_n_kappa_gt18),
            "frac_kappa_gt18": round(float(org.diag_n_kappa_gt18) / float(max(1, org.diag_n_ep_calls)), 6),
            "max_ep_res": float(org.diag_max_ep_res),
            "n_unconverged": int(org.diag_n_unconverged),
            "frac_unconverged": round(float(org.diag_n_unconverged) / float(max(1, org.diag_n_ep_calls)), 6),
        }

    l4_int_lock = _run_l4(True, False)
    l4_noh_lock = _run_l4(False, False)
    l4_int_fix = _run_l4(True, True)
    l4_noh_fix = _run_l4(False, True)

    return {
        "seed": int(seed),
        "l1_intact_diag": {
            "max_kappa": round(float(org_l1.diag_max_kappa), 6),
            "n_ep_calls": int(org_l1.diag_n_ep_calls),
            "n_kappa_gt18": int(org_l1.diag_n_kappa_gt18),
            "max_ep_res": float(org_l1.diag_max_ep_res),
            "n_unconverged": int(org_l1.diag_n_unconverged),
        },
        "ep_only_matched": {
            "ep_only_netV": ep_late["net_viability"],
            "ep_only_prec": ep_late["precision"],
            "ep_only_shuf_netV": eps_late["net_viability"],
            "ep_only_shuf_prec": eps_late["precision"],
            "delta_netV": round(ep_late["net_viability"] - eps_late["net_viability"], 6),
            "delta_prec": round(ep_late["precision"] - eps_late["precision"], 6),
        },
        "l4_intact_locked": l4_int_lock,
        "l4_nohomeo_locked": l4_noh_lock,
        "l4_intact_fixed": l4_int_fix,
        "l4_nohomeo_fixed": l4_noh_fix,
        "l4_intact_exact_match": bool(
            l4_int_lock["late_netV"] == l4_int_fix["late_netV"]
            and l4_int_lock["max_abs_energy"] == l4_int_fix["max_abs_energy"]
            and l4_int_lock["max_body_c_norm"] == l4_int_fix["max_body_c_norm"]
        ),
        "l4_delta_locked": round(l4_int_lock["late_netV"] - l4_noh_lock["late_netV"], 6),
        "l4_delta_fixed": round(l4_int_fix["late_netV"] - l4_noh_fix["late_netV"], 6),
    }


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _verify_bessel_table() -> list[dict[str, Any]]:
    kappas = [0.0, 0.01, 1.0, 5.0, 10.0, 17.9, 18.0, 18.001, 20.0, 30.0, 45.0]
    rows: list[dict[str, Any]] = []
    for k in kappas:
        l_lock, rok_lock = _nb_bessel_log_i0_and_ratio(float(k))
        l_fix, rok_fix = _nb_bessel_log_i0_and_ratio_fixed(float(k))
        r_lock = float(k) * float(rok_lock)
        r_fix = float(k) * float(rok_fix)
        r_ref = 0.0 if k == 0.0 else float(i1e(k) / i0e(k))
        l_ref = 0.0 if k == 0.0 else float(k + math.log(float(i0e(k))))
        rows.append({
            "kappa": float(k),
            "ratio_scipy": round(r_ref, 12),
            "ratio_locked": round(r_lock, 12),
            "ratio_fixed": round(r_fix, 12),
            "ratio_err_locked": float(abs(r_lock - r_ref)),
            "ratio_err_fixed": float(abs(r_fix - r_ref)),
            "log_i0_err_locked": float(abs(float(l_lock) - l_ref)),
            "log_i0_err_fixed": float(abs(float(l_fix) - l_ref)),
        })
    return rows


def _verify_committed_d414_and_hardened_server() -> dict[str, Any]:
    repo_root = _STUDY_DIR.parents[4]
    rel_adapter = "experiments/lm_core/organism/studies/d414_resonant_amoeba_observatory/observatory_adapter.py"
    head_bytes = subprocess.check_output(["git", "-C", str(repo_root), "show", f"HEAD:{rel_adapter}"])
    head_sha = hashlib.sha256(head_bytes).hexdigest()
    wt_path = repo_root / rel_adapter
    wt_sha = _sha256_file(wt_path)
    adapter_matches_head = bool(head_sha == wt_sha)

    diff_stat = subprocess.check_output(
        ["git", "-C", str(repo_root), "diff", "--stat", "--", "experiments/lm_core/organism/studies/d414_resonant_amoeba_observatory"],
        text=True,
    ).strip()

    # Load committed HEAD observatory_adapter.py into isolated module namespace
    d414_dir = str(wt_path.parent)
    if d414_dir not in sys.path:
        sys.path.insert(0, d414_dir)
    with tempfile.NamedTemporaryFile("wb", suffix=".py", delete=False) as tf:
        tf.write(head_bytes)
        tmp_path = Path(tf.name)
    try:
        spec = importlib.util.spec_from_file_location("d414_head_adapter_ro", str(tmp_path))
        d414_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(d414_mod)
    finally:
        tmp_path.unlink(missing_ok=True)

    # Validate all 120 frames of artifacts/d418_learning_replay.jsonl against committed HEAD d414 adapter
    replay_path = _STUDY_DIR / "artifacts" / "d418_learning_replay.jsonl"
    lines = [ln for ln in replay_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    _require(len(lines) == 120, f"Expected 120 replay frames, got {len(lines)}")
    for idx, ln in enumerate(lines):
        norm = d414_mod.normalize_frame_record(json.loads(ln), idx=idx, source_mode="replay")
        _require(norm["schema_version"] == 1 and len(norm["nodes"]) == 144, f"HEAD schema fail on frame {idx}")

    # Re-run live HTTP + WebSocket smoke test against hardened d418_server.py (including N12 hardening probes)
    port = 18418
    env = dict(os.environ)
    proc = subprocess.Popen(
        [sys.executable, str(_STUDY_DIR / "d418_server.py"), "--host", "127.0.0.1", "--port", str(port), "--seed", "41811", "--paused"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env,
    )
    http_ok = False
    ws_ok = False
    hardening_ok = False
    ws_cmds_tested: list[str] = []
    try:
        t0 = time.monotonic()
        health_resp = None
        while time.monotonic() - t0 < 30.0:
            if proc.poll() is not None:
                _, err = proc.communicate(timeout=2)
                raise RuntimeError(f"Server exited early: {err}")
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=2.0) as r:
                    if r.status == 200:
                        health_resp = json.loads(r.read().decode("utf-8"))
                        break
            except Exception:
                time.sleep(0.25)
        _require(health_resp is not None and health_resp["status"] == "ok", "Server failed health check")

        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/snapshot", timeout=3.0) as r:
            snap = json.loads(r.read().decode("utf-8"))
            norm_live = d414_mod.normalize_frame_record(snap, idx=0, source_mode="live")
            http_ok = (r.status == 200 and norm_live["schema_version"] == 1 and len(norm_live["nodes"]) == 144)

        # N12 hardening checks: cross-site export -> 403, deep recursion JSON -> 400, huge seed -> 400
        req_cs = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/replay/export?sample=1",
            headers={"Sec-Fetch-Site": "cross-site"},
        )
        cs_status = 0
        try:
            urllib.request.urlopen(req_cs, timeout=3.0)
        except urllib.error.HTTPError as e:
            cs_status = int(e.code)

        deep_json = ("[" * 1200 + "0" + "]" * 1200).encode("utf-8")
        req_rec = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/replay/load",
            data=deep_json,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        rec_status = 0
        try:
            urllib.request.urlopen(req_rec, timeout=3.0)
        except urllib.error.HTTPError as e:
            rec_status = int(e.code)

        req_seed = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/replay/load",
            data=json.dumps({"sample": True, "seed": 9_999_999_999_999}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        seed_status = 0
        try:
            urllib.request.urlopen(req_seed, timeout=3.0)
        except urllib.error.HTTPError as e:
            seed_status = int(e.code)

        hardening_ok = (cs_status == 403 and rec_status == 400 and seed_status == 400)

        # Real RFC 6455 WS test
        def ws_recv_frame(sock: socket.socket) -> tuple[int, bytes]:
            hdr = b""
            while len(hdr) < 2:
                hdr += sock.recv(2 - len(hdr))
            b0, b1 = hdr[0], hdr[1]
            length = b1 & 0x7F
            if length == 126:
                ext = b""
                while len(ext) < 2:
                    ext += sock.recv(2 - len(ext))
                length = struct.unpack("!H", ext)[0]
            elif length == 127:
                ext = b""
                while len(ext) < 8:
                    ext += sock.recv(8 - len(ext))
                length = struct.unpack("!Q", ext)[0]
            data = b""
            while len(data) < length:
                data += sock.recv(min(65536, length - len(data)))
            return b0 & 0x0F, data

        def ws_send_text(sock: socket.socket, text: str) -> None:
            raw = text.encode("utf-8")
            mask = os.urandom(4)
            n = len(raw)
            hdr = bytes([0x81, 0x80 | n]) if n < 126 else (
                bytes([0x81, 0x80 | 126]) + struct.pack("!H", n) if n < 65536 else bytes([0x81, 0x80 | 127]) + struct.pack("!Q", n)
            )
            sock.sendall(hdr + mask + bytes(raw[i] ^ mask[i % 4] for i in range(n)))

        s = socket.create_connection(("127.0.0.1", port), timeout=5.0)
        try:
            key = base64.b64encode(os.urandom(16)).decode("ascii")
            s.sendall((
                f"GET /ws HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\n"
                f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
            ).encode("ascii"))
            resp_hdr = b""
            while b"\r\n\r\n" not in resp_hdr:
                resp_hdr += s.recv(4096)
            _require(b"101 Switching Protocols" in resp_hdr, "WS handshake failed")
            _, data = ws_recv_frame(s)
            d414_mod.normalize_frame_record(json.loads(data.decode("utf-8")), idx=0, source_mode="live")

            cmds = [
                {"cmd": "step", "n": 4},
                {"cmd": "move_goal", "x": -0.55, "y": 0.45},
                {"cmd": "flip_all_green_red"},
                {"cmd": "set_manifold_mode", "mode": "wrong"},
                {"cmd": "set_manifold_mode", "mode": "matched"},
                {"cmd": "reset", "seed": 41811},
            ]
            for c in cmds:
                ws_send_text(s, json.dumps(c))
                while True:
                    op, d_bytes = ws_recv_frame(s)
                    if op == 1:
                        msg = json.loads(d_bytes.decode("utf-8"))
                        _require(msg.get("type") != "error", f"WS error on {c}: {msg}")
                        if msg.get("type") == "snapshot":
                            d414_mod.normalize_frame_record(msg, idx=len(ws_cmds_tested), source_mode="live")
                            ws_cmds_tested.append(c["cmd"])
                            break
            ws_ok = (len(ws_cmds_tested) == len(cmds))
        finally:
            s.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5.0)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=3.0)

    port_released = False
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.5):
            port_released = False
    except OSError:
        port_released = True

    # Count bare asserts across ALL .py files in d418 including reviews/
    bare_asserts = []
    for pf in sorted(_STUDY_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        lines_a = [int(n.lineno) for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        if lines_a:
            bare_asserts.append({"file": str(pf.relative_to(_STUDY_DIR)), "lines": lines_a})

    # Update artifacts/observatory_verification.json with committed-HEAD verification & N12 hardening results
    ver_path = _STUDY_DIR / "artifacts" / "observatory_verification.json"
    ver = json.loads(ver_path.read_text(encoding="utf-8"))
    ver["d414_head_adapter_sha256"] = head_sha
    ver["d414_adapter_matches_head"] = adapter_matches_head
    ver["d414_head_schema_valid_120_frames"] = True
    ver["d414_working_tree_diff_stat"] = diff_stat
    ver["http_ok"] = bool(http_ok)
    ver["ws_ok"] = bool(ws_ok)
    ver["n12_hardening_ok"] = bool(hardening_ok)
    ver["n12_status_codes"] = {"cross_site_export": cs_status, "deep_recursion_json": rec_status, "oversized_seed": seed_status}
    ver["port_released"] = bool(port_released)
    ver["all_py_bare_asserts"] = len(bare_asserts)
    ver["overall_observatory_ok"] = bool(http_ok and ws_ok and hardening_ok and port_released and adapter_matches_head and len(bare_asserts) == 0)
    ver_path.write_text(json.dumps(ver, indent=2) + "\n", encoding="utf-8")

    return {
        "d414_head_adapter_sha256": head_sha,
        "d414_working_tree_adapter_sha256": wt_sha,
        "d414_adapter_matches_head": adapter_matches_head,
        "d414_head_schema_valid_120_frames": True,
        "d414_working_tree_diff_stat": diff_stat,
        "http_ok": bool(http_ok),
        "ws_ok": bool(ws_ok),
        "n12_hardening_ok": bool(hardening_ok),
        "n12_status_codes": {"cross_site_export": cs_status, "deep_recursion_json": rec_status, "oversized_seed": seed_status},
        "port_released": bool(port_released),
        "all_py_bare_asserts": len(bare_asserts),
    }


def main() -> int:
    t0 = time.monotonic()

    # 1. Bessel numerical table
    bessel_table = _verify_bessel_table()

    # 2. Live SHA-256 verification of all 9 locked files + lock + results
    lock = json.loads((_STUDY_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    sha_checks = []
    for sec in ("locked_code_sha256", "locked_dev_artifacts_sha256"):
        for rel, exp in lock[sec].items():
            act = _sha256_file(_STUDY_DIR / rel)
            sha_checks.append({"file": rel, "expected": exp, "actual": act, "match": act == exp})
    all_locked_match = all(r["match"] for r in sha_checks)
    _require(all_locked_match, "Locked SHA-256 mismatch!")

    # 3. Complete L2 per-seed Gold & Red ledger from untouched results_d418.json
    res = json.loads((_STUDY_DIR / "results_d418.json").read_text(encoding="utf-8"))
    ps = res["per_seed"]
    l2_ledger = []
    for r in ps:
        ci = r["L2"]["intact"]["chase_400_800"]
        ca = r["L2"]["no_rim_no_curl"]["chase_400_800"]
        l2_ledger.append({
            "seed": r["seed"],
            "intact_V": ci["net_viability"],
            "intact_G": ci["gold_captures"],
            "intact_R": ci["red_captures"],
            "intact_stuck": ci["wall_stuck_frac"],
            "intact_cos": ci["mean_cos_goal"],
            "norim_V": ca["net_viability"],
            "norim_G": ca["gold_captures"],
            "norim_R": ca["red_captures"],
            "norim_stuck": ca["wall_stuck_frac"],
            "norim_cos": ca["mean_cos_goal"],
        })
    g_int = np.array([x["intact_G"] for x in l2_ledger], dtype=float)
    r_int = np.array([x["intact_R"] for x in l2_ledger], dtype=float)
    g_abl = np.array([x["norim_G"] for x in l2_ledger], dtype=float)
    r_abl = np.array([x["norim_R"] for x in l2_ledger], dtype=float)
    st_int = np.array([x["intact_stuck"] for x in l2_ledger], dtype=float)
    st_abl = np.array([x["norim_stuck"] for x in l2_ledger], dtype=float)
    cos_int = np.array([x["intact_cos"] for x in l2_ledger], dtype=float)
    cos_abl = np.array([x["norim_cos"] for x in l2_ledger], dtype=float)

    l2_exact = {
        "intact_gold_mean_sd": [round(float(g_int.mean()), 4), round(float(g_int.std(ddof=1)), 4)],
        "norim_gold_mean_sd": [round(float(g_abl.mean()), 4), round(float(g_abl.std(ddof=1)), 4)],
        "intact_red_mean_sd": [round(float(r_int.mean()), 4), round(float(r_int.std(ddof=1)), 4)],
        "norim_red_mean_sd": [round(float(r_abl.mean()), 4), round(float(r_abl.std(ddof=1)), 4)],
        "intact_stuck_mean_median": [round(float(st_int.mean()), 6), round(float(np.median(st_int)), 6)],
        "norim_stuck_mean_median": [round(float(st_abl.mean()), 6), round(float(np.median(st_abl)), 6)],
        "wall_stuck_ratio_unrounded": round(float(st_abl.mean() / st_int.mean()), 4),
        "intact_cos_mean_median": [round(float(cos_int.mean()), 6), round(float(np.median(cos_int)), 6)],
        "norim_cos_mean_median": [round(float(cos_abl.mean()), 6), round(float(np.median(cos_abl)), 6)],
        "intact_zero_total_capture_seeds": [x["seed"] for x in l2_ledger if x["intact_G"] == 0 and x["intact_R"] == 0],
        "norim_zero_total_capture_seeds": [x["seed"] for x in l2_ledger if x["norim_G"] == 0 and x["norim_R"] == 0],
        "per_seed": l2_ledger,
    }

    # 4. Run 20-seed runtime kappa, residual, Patched-Bessel L4, and Matched EP_Only diagnostics (2 workers)
    with ProcessPoolExecutor(max_workers=2) as pool:
        seed_diags = list(pool.map(_diag_worker_seed, list(FRESH_SEEDS)))

    # Verify locked L4 replay matches untouched results_d418.json bit-for-bit!
    l4_replay_exact = True
    for r_orig, r_diag in zip(ps, seed_diags):
        if (
            r_orig["L4"]["intact"]["late_1500_2000"]["net_viability"] != r_diag["l4_intact_locked"]["late_netV"]
            or r_orig["L4"]["no_homeostasis"]["late_1500_2000"]["net_viability"] != r_diag["l4_nohomeo_locked"]["late_netV"]
        ):
            l4_replay_exact = False
    _require(l4_replay_exact, "Diagnostic locked L4 replay diverged from results_d418.json!")

    l4_fixed_summary = summarize_paired_diffs([r["l4_delta_fixed"] for r in seed_diags], expected_direction="positive")
    l4_locked_summary = summarize_paired_diffs([r["l4_delta_locked"] for r in seed_diags], expected_direction="positive")
    ep_matched_v = summarize_paired_diffs([r["ep_only_matched"]["delta_netV"] for r in seed_diags], expected_direction="positive")
    ep_matched_p = summarize_paired_diffs([r["ep_only_matched"]["delta_prec"] for r in seed_diags], expected_direction="positive")

    agg_diag = {
        "l1_intact_max_kappa_across_20": max(r["l1_intact_diag"]["max_kappa"] for r in seed_diags),
        "l1_intact_total_kappa_gt18": sum(r["l1_intact_diag"]["n_kappa_gt18"] for r in seed_diags),
        "l1_intact_max_ep_res_across_20": max(r["l1_intact_diag"]["max_ep_res"] for r in seed_diags),
        "l1_intact_total_unconverged": sum(r["l1_intact_diag"]["n_unconverged"] for r in seed_diags),
        "l4_intact_locked_max_kappa_across_20": max(r["l4_intact_locked"]["max_kappa"] for r in seed_diags),
        "l4_intact_locked_total_kappa_gt18": sum(r["l4_intact_locked"]["n_kappa_gt18"] for r in seed_diags),
        "l4_intact_locked_max_ep_res_across_20": max(r["l4_intact_locked"]["max_ep_res"] for r in seed_diags),
        "l4_intact_locked_total_unconverged": sum(r["l4_intact_locked"]["n_unconverged"] for r in seed_diags),
        "l4_intact_bit_exact_under_bessel_fix": all(r["l4_intact_exact_match"] for r in seed_diags),
        "l4_nohomeo_locked_max_kappa_across_20": max(r["l4_nohomeo_locked"]["max_kappa"] for r in seed_diags),
        "l4_nohomeo_locked_mean_frac_kappa_gt18": round(float(np.mean([r["l4_nohomeo_locked"]["frac_kappa_gt18"] for r in seed_diags])), 6),
        "l4_nohomeo_locked_max_ep_res_across_20": max(r["l4_nohomeo_locked"]["max_ep_res"] for r in seed_diags),
        "l4_nohomeo_locked_mean_frac_unconverged": round(float(np.mean([r["l4_nohomeo_locked"]["frac_unconverged"] for r in seed_diags])), 6),
        "l4_nohomeo_fixed_max_kappa_across_20": max(r["l4_nohomeo_fixed"]["max_kappa"] for r in seed_diags),
        "l4_nohomeo_fixed_mean_frac_kappa_gt18": round(float(np.mean([r["l4_nohomeo_fixed"]["frac_kappa_gt18"] for r in seed_diags])), 6),
        "l4_nohomeo_fixed_max_ep_res_across_20": max(r["l4_nohomeo_fixed"]["max_ep_res"] for r in seed_diags),
        "l4_nohomeo_fixed_mean_frac_unconverged": round(float(np.mean([r["l4_nohomeo_fixed"]["frac_unconverged"] for r in seed_diags])), 6),
        "l4_nohomeo_fixed_mean_late_netV": round(float(np.mean([r["l4_nohomeo_fixed"]["late_netV"] for r in seed_diags])), 4),
        "l4_nohomeo_fixed_mean_max_abs_energy": round(float(np.mean([r["l4_nohomeo_fixed"]["max_abs_energy"] for r in seed_diags])), 2),
        "l4_nohomeo_fixed_min_max_abs_energy": round(float(min(r["l4_nohomeo_fixed"]["max_abs_energy"] for r in seed_diags)), 2),
        "l4_nohomeo_fixed_mean_max_body_c_norm": round(float(np.mean([r["l4_nohomeo_fixed"]["max_body_c_norm"] for r in seed_diags])), 3),
    }

    # 5. Committed-HEAD d414 check + hardened server smoke test
    obs_diag = _verify_committed_d414_and_hardened_server()

    out = {
        "note": "EXPLORATORY POST-AUDIT DIAGNOSTICS ONLY — locked code and results_d418.json are strictly untouched.",
        "duration_s": round(time.monotonic() - t0, 3),
        "locked_sha256_all_match": all_locked_match,
        "locked_sha256_table": sha_checks,
        "results_d418_sha256": _sha256_file(_STUDY_DIR / "results_d418.json"),
        "prereg_lock_sha256": _sha256_file(_STUDY_DIR / "PREREG_LOCK.json"),
        "bessel_asymptotic_verification": bessel_table,
        "l4_locked_replay_bit_exact_with_results_d418": l4_replay_exact,
        "runtime_kappa_and_residual_summary": agg_diag,
        "l4_locked_summary_check": l4_locked_summary,
        "l4_patched_bessel_exploratory_summary": l4_fixed_summary,
        "ep_only_matched_shuffled_exploratory_viability": ep_matched_v,
        "ep_only_matched_shuffled_exploratory_precision": ep_matched_p,
        "l2_exact_capture_and_metric_ledger": l2_exact,
        "committed_d414_and_hardened_observatory": obs_diag,
        "per_seed_diagnostics": seed_diags,
    }
    out_path = _REV_DIR / "r1_audit_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "duration_s": out["duration_s"],
        "locked_sha256_all_match": all_locked_match,
        "l4_locked_replay_bit_exact": l4_replay_exact,
        "runtime_kappa_and_residual_summary": agg_diag,
        "l4_patched_bessel_mean_wins_p": [
            l4_fixed_summary["mean_diff"], l4_fixed_summary["wins"], l4_fixed_summary["exact_wilcoxon_p_two_sided"]
        ],
        "ep_only_matched_shuf_mean_wins_p": [
            ep_matched_v["mean_diff"], ep_matched_v["wins"], ep_matched_v["exact_wilcoxon_p_two_sided"]
        ],
        "committed_d414_and_hardened_observatory": obs_diag,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
