"""
Next-Wave Physics Track D (`v1_s9_uncapped`):
True Uncapped (`max_slots = 4096`) + Live-`v1` S9 2x2 Ablation & Non-Vacuous Set-A Retention Falsifier.
=======================================================================================================

STRICT ISOLATION & EPISTEMIC HONESTY:
  - Lives strictly inside `/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped/`.
  - Imports `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism`
    strictly READ-ONLY (zero edits, zero bytecode, isolated Numba cache).
  - Never modifies any git repository or prior scratch directories.
  - Identical local physical equations to d398 (`ArbitratedOperatorOrgan` + `ArbitratedOperatorOrganism`),
    extended strictly with A1-A3 diagnostic instrumentation:
      * Exact slot-bank saturation hit tracking (`saturation_hits_s1`, `saturation_hits_s2`,
        `first_saturation_step_s1`, `first_saturation_step_s2`).
      * Read-only per-trigger arbitration telemetry (`inspect_trigger_arbitration`) logging exact
        `(factored, k_v1, g_v1, g_coh, g_mat, delta_u, J_eff, I_op_rms, op_arg_action)` on every trigger.
      * Unambiguous gradcheck labels (`pos_only_gradcheck` when `neg_scale == 0`,
        `mixed_reward_gradcheck` when `neg_scale > 0`).
      * Runtime d1244 gate config SHA-256 & mtime provenance helper.
"""
from __future__ import annotations

import datetime
import hashlib
import itertools
import json
import math
import os
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"
D1244_CFG_PATH = os.path.join(RUNS_ROOT, "d1244", "gate_l", "FCXP0KSL_R64_W64_life_101.json")
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import dynamics, keys as v1_keys  # noqa: E402
from lm_core.organism.body import DT, read_mouth  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from lm_core.organism.worlds import World1, make_factor_world  # noqa: E402

G2_PERM = (0, 2, 1, 3)


def _sigmoid(x: float) -> float:
    if x >= 40.0:
        return 1.0
    if x <= -40.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-x))


def code_sha256(path: str | None = None) -> str:
    p = __file__ if path is None else path
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def file_mtime_utc(path: str) -> str:
    return datetime.datetime.fromtimestamp(
        os.stat(path).st_mtime, datetime.timezone.utc
    ).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_fcxp0ksl_gate_config() -> dict:
    """Load exact standing FCXP0KSL_R64_W64 Gate config from d1244/gate_l."""
    with open(D1244_CFG_PATH) as f:
        return dict(json.load(f)["config"])


def d1244_config_provenance() -> dict:
    return {
        "path": D1244_CFG_PATH,
        "sha256": code_sha256(D1244_CFG_PATH),
        "mtime_utc": file_mtime_utc(D1244_CFG_PATH),
    }


def make_canonical_factor_rule_world(seed: int, rule_kind: str = "G2", width: int = 64) -> World1:
    """Build exact canonical `make_factor_world(seed, 'G2', width=width)` patterns and 10/6 split."""
    w = make_factor_world(seed, "G2", width=width)
    if rule_kind == "G2":
        return w
    elif rule_kind == "G2_perm":
        rule = {4 * f1 + f2: int(G2_PERM[(f1 + f2) % 4]) for f1 in range(4) for f2 in range(4)}
        return replace(w, rule=rule)
    elif rule_kind == "xor":
        rule = {4 * f1 + f2: int(f1 ^ f2) for f1 in range(4) for f2 in range(4)}
        return replace(w, rule=rule)
    else:
        raise ValueError(f"Unknown rule_kind: {rule_kind!r}")


def organism_digest(org: Organism) -> dict:
    """Exact SHA-256 hashes of every mutable array and counter in a v1 Organism (all 11 fields)."""
    def h(x):
        return hashlib.sha256(np.ascontiguousarray(np.asarray(x)).tobytes()).hexdigest()

    sub, body, filing = org.substrate, org.body, org.filing
    out = {
        "C": h(body.C),
        "state": h(sub.state),
        "in_use": h(filing.in_use),
        "presentations": h(filing.presentations),
        "stats": hashlib.sha256(repr(sorted(filing.stats.items())).encode()).hexdigest(),
        "elapsed": repr(float(getattr(sub, "elapsed", 0.0))),
    }
    if getattr(sub, "bank_state", None) is not None:
        out["bank_state"] = h(sub.bank_state)
    if getattr(sub, "amp_mean", None) is not None:
        out["amp_mean"] = h(sub.amp_mean)
    if getattr(sub, "bank_resource", None) is not None:
        out["bank_resource"] = h(sub.bank_resource)
    if getattr(body, "key_weight", None) is not None:
        out["key_weight"] = h(body.key_weight)
    if getattr(body, "ctx_w", None) is not None:
        out["ctx_w"] = h(body.ctx_w)
    return out


# =============================================================================
# 2-Layer Complex U(1) Damped Saturating Energy Module (Boltzmann Free Energy)
# =============================================================================

@njit(cache=True)
def _relax_2layer_u1_boltz(drive, W, mu, g, x2_init, o_init, mode_c, act, b_pos, b_neg, gamma, dt, max_steps, tol):
    n_ch = x2_init.shape[0]
    x2 = x2_init.copy()
    o = o_init[0]
    d2 = np.empty(n_ch, dtype=np.complex128)
    mx2 = np.empty(n_ch, dtype=np.complex128)
    u = np.empty(4, dtype=np.float64)
    p = np.empty(4, dtype=np.float64)
    hdt = 0.5 * dt
    last_max_r = 0.0
    steps_used = 0

    for step in range(max_steps):
        max_r = 0.0
        for j in range(n_ch):
            xr = x2[j].real
            xi = x2[j].imag
            v = (mu + g * (xr * xr + xi * xi)) * x2[j] + drive[j] + np.conj(W[0, j]) * o
            d2[j] = v
            av = abs(v)
            if av > max_r:
                max_r = av
        acc = 0.0 + 0.0j
        for j in range(n_ch):
            acc += W[0, j] * x2[j]
        or_ = o.real
        oi_ = o.imag
        vo = (mu + g * (or_ * or_ + oi_ * oi_)) * o + acc
        if b_pos != 0.0:
            umax = -1e300
            for b in range(4):
                ub = or_ * mode_c[b].real + oi_ * mode_c[b].imag
                u[b] = ub
                if ub > umax:
                    umax = ub
            s = 0.0
            for b in range(4):
                p[b] = math.exp(gamma * (u[b] - umax))
                s += p[b]
            grad_o = -mode_c[act]
            for b in range(4):
                grad_o += (p[b] / s) * mode_c[b]
            vo -= b_pos * grad_o
        elif b_neg != 0.0:
            vo -= b_neg * mode_c[act]
        av = abs(vo)
        if av > max_r:
            max_r = av
        last_max_r = max_r
        if max_r < tol:
            steps_used = step
            out_o = np.empty(1, dtype=np.complex128)
            out_o[0] = o
            return x2, out_o, last_max_r, steps_used

        for j in range(n_ch):
            mx2[j] = x2[j] + hdt * d2[j]
        mo = o + hdt * vo

        for j in range(n_ch):
            xr = mx2[j].real
            xi = mx2[j].imag
            x2[j] += dt * ((mu + g * (xr * xr + xi * xi)) * mx2[j] + drive[j] + np.conj(W[0, j]) * mo)
        acc = 0.0 + 0.0j
        for j in range(n_ch):
            acc += W[0, j] * mx2[j]
        or_ = mo.real
        oi_ = mo.imag
        vo2 = (mu + g * (or_ * or_ + oi_ * oi_)) * mo + acc
        if b_pos != 0.0:
            umax = -1e300
            for b in range(4):
                ub = or_ * mode_c[b].real + oi_ * mode_c[b].imag
                u[b] = ub
                if ub > umax:
                    umax = ub
            s = 0.0
            for b in range(4):
                p[b] = math.exp(gamma * (u[b] - umax))
                s += p[b]
            grad_o = -mode_c[act]
            for b in range(4):
                grad_o += (p[b] / s) * mode_c[b]
            vo2 -= b_pos * grad_o
        elif b_neg != 0.0:
            vo2 -= b_neg * mode_c[act]
        o += dt * vo2
        steps_used = step + 1

    max_r = 0.0
    for j in range(n_ch):
        xr = x2[j].real
        xi = x2[j].imag
        av = abs((mu + g * (xr * xr + xi * xi)) * x2[j] + drive[j] + np.conj(W[0, j]) * o)
        if av > max_r:
            max_r = av
    acc = 0.0 + 0.0j
    for j in range(n_ch):
        acc += W[0, j] * x2[j]
    or_ = o.real
    oi_ = o.imag
    vo = (mu + g * (or_ * or_ + oi_ * oi_)) * o + acc
    if b_pos != 0.0:
        umax = -1e300
        for b in range(4):
            ub = or_ * mode_c[b].real + oi_ * mode_c[b].imag
            u[b] = ub
            if ub > umax:
                umax = ub
        s = 0.0
        for b in range(4):
            p[b] = math.exp(gamma * (u[b] - umax))
            s += p[b]
        grad_o = -mode_c[act]
        for b in range(4):
            grad_o += (p[b] / s) * mode_c[b]
        vo -= b_pos * grad_o
    elif b_neg != 0.0:
        vo -= b_neg * mode_c[act]
    av = abs(vo)
    if av > max_r:
        max_r = av
    out_o = np.empty(1, dtype=np.complex128)
    out_o[0] = o
    return x2, out_o, max_r, steps_used


@njit(cache=True)
def _match_half_jit(z_half, m_half, keys, n_active, min_overlap):
    half = z_half.shape[0]
    best = -1
    best_sc = -1.0
    best_ov = 0
    for i in range(n_active):
        ov = 0
        dot_r = 0.0
        dot_i = 0.0
        kn2 = 0.0
        zn2 = 0.0
        for j in range(half):
            if m_half[j]:
                kr = keys[i, j].real
                ki = keys[i, j].imag
                if kr * kr + ki * ki > 1e-12:
                    ov += 1
                    zr = z_half[j].real
                    zi = z_half[j].imag
                    dot_r += kr * zr + ki * zi
                    dot_i += kr * zi - ki * zr
                    kn2 += kr * kr + ki * ki
                    zn2 += zr * zr + zi * zi
        if ov >= min_overlap:
            denom = math.sqrt(kn2) * math.sqrt(zn2)
            sc = math.sqrt(dot_r * dot_r + dot_i * dot_i) / denom if denom > 1e-12 else 0.0
            if sc > best_sc:
                best_sc = sc
                best = i
                best_ov = ov
    if best < 0:
        return -1, 0.0, 0
    return best, best_sc, best_ov


def _softmax_probs(o_scalar: complex, mode_c: np.ndarray, gamma: float) -> np.ndarray:
    u = np.real(np.conj(o_scalar) * mode_c)
    u = gamma * (u - float(np.max(u)))
    e = np.exp(u)
    return e / float(np.sum(e))


def analyze_readout_phases(mode_targets: np.ndarray) -> dict:
    c = np.asarray(mode_targets[:, 0], dtype=np.complex128)
    angles = np.angle(c)
    angles_0_2pi = np.mod(angles, 2.0 * np.pi)
    order = np.argsort(angles_0_2pi).tolist()
    sorted_ang = angles_0_2pi[order]
    gaps = np.diff(np.append(sorted_ang, sorted_ang[0] + 2.0 * np.pi))
    gaps_deg = np.degrees(gaps)
    pos0 = order.index(0)
    rot = order[pos0:] + order[:pos0]
    rev = [rot[0]] + list(reversed(rot[1:]))
    canon = min(rot, rev)
    return {
        "angles_rad": [round(float(a), 5) for a in angles],
        "angles_deg": [round(float(np.degrees(a)), 2) for a in angles_0_2pi],
        "cyclic_order": order,
        "dihedral_canonical_order": canon,
        "min_gap_deg": round(float(np.min(gaps_deg)), 2),
        "max_gap_deg": round(float(np.max(gaps_deg)), 2),
    }


def classify_action_grid_4x4(grid: list[list[int]], world: World1) -> dict:
    arr = np.asarray(grid, dtype=int)
    if not bool(np.all((arr >= 0) & (arr < 4))):
        return {"valid": False, "category": "incomplete_unfactored", "exact_rule_match": False}

    def is_z4_add(M: np.ndarray) -> bool:
        g = M[:, 0]
        h = (M[0, :] - M[0, 0]) % 4
        return bool(np.all((g[:, None] + h[None, :]) % 4 == M))

    exact_z4_fixed = is_z4_add(arr)
    z4_perm = None
    for perm in itertools.permutations(range(4)):
        inv = np.empty(4, dtype=int)
        for idx, val in enumerate(perm):
            inv[val] = idx
        if is_z4_add(inv[arr]):
            z4_perm = list(perm)
            break

    train_cues = set(world.cues("train"))
    test_cues = set(world.cues("test"))
    train_hits = sum(
        int(int(arr[c // 4, c % 4]) == int(world.rule[c])) for c in train_cues
    )
    test_hits = sum(
        int(int(arr[c // 4, c % 4]) == int(world.rule[c])) for c in test_cues
    )
    exact_rule_match = (train_hits == len(train_cues) and test_hits == len(test_cues))
    n_distinct_rows = int(len({tuple(row.tolist()) for row in arr}))
    n_distinct_cols = int(len({tuple(arr[:, j].tolist()) for j in range(4)}))
    bijective = (n_distinct_rows == 4 and n_distinct_cols == 4)
    if exact_rule_match:
        category = "exact_rule_match"
    elif exact_z4_fixed and bijective:
        category = "bijective_z4_additive_fixed"
    elif z4_perm is not None and bijective:
        category = "bijective_z4_additive_permuted"
    else:
        category = "non_additive_or_degenerate"
    return {
        "valid": True,
        "category": category,
        "exact_rule_match": exact_rule_match,
        "exact_test_match": (test_hits == len(test_cues)),
        "train_hits_int": train_hits,
        "test_hits_int": test_hits,
        "bijective": bijective,
    }


# =============================================================================
# Arbitrated Operator Organ with A1 Saturation Telemetry
# =============================================================================

class ArbitratedOperatorOrgan:
    def __init__(
        self,
        action_codes: np.ndarray,
        width: int,
        rng: np.random.Generator,
        n_ch: int = 1,
        n_out: int = 1,
        max_slots: int = 32,
        half_bar: float = 0.52,
        min_overlap: int = 10,
        min_partner_count: int = 8,
        K2: float = 1.0,
        mu: float = -0.35,
        g: float = -1.0,
        beta: float = 0.05,
        lr_op: float = 0.35,
        lr_W: float = 0.06,
        wd_W: float = 0.16,
        neg_scale: float = 0.0,
        key_rate: float = 0.02,
        dt: float = 0.11,
        relax_steps: int = 250,
        ep_steps: int = 250,
        relax_tol: float = 1e-6,
        J_mouth: float = 1.6,
        J_floor: float = 0.0,
        arb_mode: str = "full_local",
        tau_v1: float = 0.56,
        s_v1: float = 0.035,
        tau_op: float = 0.15,
        s_op: float = 0.05,
        mat_target: float = 40.0,
        tau_sep: float = 0.0,
        s_sep: float = 0.12,
        mouth_beta: float = 6.0,
        boltz_gamma: float = 0.50,
        lr_c: float = 0.50,
        freeze_weights: bool = False,
    ):
        self.width = int(width)
        self.half = self.width // 2
        self.n_ch = int(n_ch)
        self.n_out = int(n_out)
        if self.n_out != 1:
            raise ValueError("ArbitratedOperatorOrgan requires n_out == 1.")
        self.max_slots = int(max_slots)
        self.half_bar = float(half_bar)
        self.min_overlap = int(min_overlap)
        self.min_partner_count = int(min_partner_count)
        self.K2 = float(K2)
        self.mu = float(mu)
        self.g = float(g)
        self.beta = float(beta)
        self.lr_op = float(lr_op)
        self.lr_W = float(lr_W)
        self.wd_W = float(wd_W)
        self.neg_scale = float(neg_scale)
        self.key_rate = float(key_rate)
        self.dt = float(dt)
        self.relax_steps = int(relax_steps)
        self.ep_steps = int(ep_steps)
        self.relax_tol = float(relax_tol)
        self.J_mouth = float(J_mouth)
        self.J_floor = float(J_floor)
        self.arb_mode = str(arb_mode)
        if self.arb_mode not in ("fixed", "op_coh_only", "full_local"):
            raise ValueError(f"Unknown arb_mode: {self.arb_mode!r}")
        self.tau_v1 = float(tau_v1)
        self.s_v1 = float(s_v1)
        self.tau_op = float(tau_op)
        self.s_op = float(s_op)
        self.mat_target = float(mat_target)
        self.tau_sep = float(tau_sep)
        self.s_sep = float(s_sep)
        self.mouth_beta = float(mouth_beta)
        self.boltz_gamma = float(boltz_gamma)
        self.lr_c = float(lr_c)
        self.freeze_weights = bool(freeze_weights)
        self.rng = rng

        self.action_codes = np.asarray(action_codes, dtype=np.float64)
        self.action_phasors = np.exp(1j * self.action_codes)
        self._zero_x2 = np.zeros(self.n_ch, dtype=np.complex128)
        self._zero_o = np.zeros(self.n_out, dtype=np.complex128)

        self.keys1 = np.zeros((self.max_slots, self.half), dtype=np.complex128)
        self.keys2 = np.zeros((self.max_slots, self.half), dtype=np.complex128)
        self.counts1 = np.zeros(self.max_slots, dtype=np.int64)
        self.counts2 = np.zeros(self.max_slots, dtype=np.int64)
        self.pos_ep1 = np.zeros(self.max_slots, dtype=np.int64)
        self.pos_ep2 = np.zeros(self.max_slots, dtype=np.int64)
        self.n_slots1 = 0
        self.n_slots2 = 0
        self.cooccur = np.zeros((self.max_slots, self.max_slots), dtype=np.int64)

        self.U_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
        self.R_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))

        scale_W = 0.30 / np.sqrt(float(self.n_ch))
        self.W = scale_W * (
            self.rng.standard_normal((self.n_out, self.n_ch))
            + 1j * self.rng.standard_normal((self.n_out, self.n_ch))
        )

        self.init_mode_angles = self.rng.uniform(-np.pi, np.pi, size=4)
        self.mode_targets = np.exp(1j * self.init_mode_angles)[:, None]

        self.stats = {
            "total_reads": 0,
            "factored_reads": 0,
            "ep_updates": 0,
            "ep_pos_updates": 0,
            "ep_neg_updates": 0,
            "ep_zero_write_skips": 0,
            "op_relax_seconds": 0.0,
            "op_ep_seconds": 0.0,
            "max_free_residual": 0.0,
            "max_nudged_residual": 0.0,
            "sense_learn_calls": 0,
            "saturation_hits_s1": 0,
            "saturation_hits_s2": 0,
            "first_saturation_step_s1": -1,
            "first_saturation_step_s2": -1,
        }

    def reset_saturation_counters(self):
        self.stats["sense_learn_calls"] = 0
        self.stats["saturation_hits_s1"] = 0
        self.stats["saturation_hits_s2"] = 0
        self.stats["first_saturation_step_s1"] = -1
        self.stats["first_saturation_step_s2"] = -1

    def config_dict(self) -> dict:
        return {
            "width": self.width,
            "n_ch": self.n_ch,
            "n_out": self.n_out,
            "max_slots": self.max_slots,
            "half_bar": self.half_bar,
            "min_overlap": self.min_overlap,
            "min_partner_count": self.min_partner_count,
            "K2": self.K2,
            "mu": self.mu,
            "g": self.g,
            "beta": self.beta,
            "lr_op": self.lr_op,
            "lr_W": self.lr_W,
            "wd_W": self.wd_W,
            "neg_scale": self.neg_scale,
            "key_rate": self.key_rate,
            "dt": self.dt,
            "relax_steps": self.relax_steps,
            "ep_steps": self.ep_steps,
            "relax_tol": self.relax_tol,
            "J_mouth": self.J_mouth,
            "J_floor": self.J_floor,
            "arb_mode": self.arb_mode,
            "tau_v1": self.tau_v1,
            "s_v1": self.s_v1,
            "tau_op": self.tau_op,
            "s_op": self.s_op,
            "mat_target": self.mat_target,
            "tau_sep": self.tau_sep,
            "s_sep": self.s_sep,
            "mouth_beta": self.mouth_beta,
            "boltz_gamma": self.boltz_gamma,
            "lr_c": self.lr_c,
            "freeze_weights": self.freeze_weights,
        }

    def expand_max_slots(self, new_max: int):
        """Expand slot buffers cleanly (e.g. max_slots = 4096) while preserving trained state."""
        if new_max <= self.max_slots:
            return
        old_m = self.max_slots
        self.max_slots = int(new_max)
        for attr, shape_tail, dt_ in [
            ("keys1", (self.half,), np.complex128),
            ("keys2", (self.half,), np.complex128),
            ("counts1", (), np.int64),
            ("counts2", (), np.int64),
            ("pos_ep1", (), np.int64),
            ("pos_ep2", (), np.int64),
        ]:
            arr = np.zeros((self.max_slots,) + shape_tail, dtype=dt_)
            arr[:old_m] = getattr(self, attr)
            setattr(self, attr, arr)
        co = np.zeros((self.max_slots, self.max_slots), dtype=np.int64)
        co[:old_m, :old_m] = self.cooccur
        self.cooccur = co
        for attr in ("U_ops", "R_ops"):
            arr = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
            arr[:old_m] = getattr(self, attr)
            setattr(self, attr, arr)

    def _match_half(self, z_half: np.ndarray, m_half: np.ndarray, keys: np.ndarray, n_active: int):
        if n_active == 0 or not np.any(m_half):
            return -1, 0.0, 0
        best, sc, ov = _match_half_jit(z_half, m_half, keys, int(n_active), int(self.min_overlap))
        return int(best), float(sc), int(ov)

    def _update_half_bank(self, z, m_mask, keys, counts, n_slots, learn: bool, bank_idx: int):
        s, sc, ov = self._match_half(z, m_mask, keys, n_slots)
        if learn:
            if s >= 0 and sc >= self.half_bar:
                both = m_mask & (np.abs(keys[s]) > 1e-6)
                ip = np.vdot(keys[s, both], z[both]) if np.any(both) else 1.0
                align = np.exp(-1j * np.angle(ip)) if abs(ip) > 1e-12 else 1.0
                counts[s] += 1
                eta = max(self.key_rate, 1.0 / float(counts[s]))
                k_cur = keys[s].copy()
                unpop = m_mask & (np.abs(k_cur) < 1e-6)
                pop = m_mask & (~unpop)
                k_cur[unpop] = align * z[unpop]
                k_cur[pop] = (1.0 - eta) * k_cur[pop] + eta * (align * z[pop])
                nz = np.abs(k_cur) > 1e-9
                k_cur[nz] /= np.abs(k_cur[nz])
                keys[s] = k_cur
            elif n_slots < self.max_slots:
                s = n_slots
                n_slots += 1
                keys[s] = z
                counts[s] = 1
                sc = 1.0
                ov = int(np.sum(m_mask))
            else:
                s = -1
                if bank_idx == 1:
                    self.stats["saturation_hits_s1"] += 1
                    if self.stats["first_saturation_step_s1"] < 0:
                        self.stats["first_saturation_step_s1"] = int(self.stats["sense_learn_calls"])
                else:
                    self.stats["saturation_hits_s2"] += 1
                    if self.stats["first_saturation_step_s2"] < 0:
                        self.stats["first_saturation_step_s2"] = int(self.stats["sense_learn_calls"])
        else:
            if sc < self.half_bar:
                s = -1
        return s, sc, ov, n_slots

    def sense_halves(self, cue: np.ndarray, mask: np.ndarray, learn: bool):
        cue = np.asarray(cue, dtype=np.float64).ravel()
        mask = np.asarray(mask, dtype=bool).ravel()
        if learn:
            self.stats["sense_learn_calls"] += 1
        m1, m2 = mask[:self.half], mask[self.half:]
        z1 = np.where(m1, np.exp(1j * cue[:self.half]), 0.0 + 0.0j)
        z2 = np.where(m2, np.exp(1j * cue[self.half:]), 0.0 + 0.0j)
        s1, sc1, ov1, self.n_slots1 = self._update_half_bank(z1, m1, self.keys1, self.counts1, self.n_slots1, learn, 1)
        s2, sc2, ov2, self.n_slots2 = self._update_half_bank(z2, m2, self.keys2, self.counts2, self.n_slots2, learn, 2)
        if learn and s1 >= 0 and s2 >= 0:
            self.cooccur[s1, s2] += 1
        return s1, s2, sc1, sc2, ov1, ov2

    def is_factored(self, s1: int, s2: int) -> bool:
        if s1 < 0 or s2 < 0:
            return False
        d1 = int(np.sum(self.cooccur[s1, :self.n_slots2] >= self.min_partner_count))
        d2 = int(np.sum(self.cooccur[:self.n_slots1, s2] >= self.min_partner_count))
        return d1 >= 2 and d2 >= 2

    def relax(
        self,
        s1: int,
        s2: int,
        action: int | None = None,
        reward: int | None = None,
        beta: float = 0.0,
        x_init: tuple[np.ndarray, np.ndarray] | None = None,
        dt: float | None = None,
        max_steps: int | None = None,
        tol: float | None = None,
    ):
        drive = self.K2 * (self.R_ops[s2] * self.U_ops[s1])
        x2_0, o_0 = (self._zero_x2, self._zero_o) if x_init is None else x_init
        if beta != 0.0 and action is not None and reward is not None:
            b_pos = beta if reward == 1 else 0.0
            b_neg = beta * self.neg_scale if reward == 0 else 0.0
            act_idx = int(action)
        else:
            b_pos = 0.0
            b_neg = 0.0
            act_idx = 0
        dt_ = self.dt if dt is None else float(dt)
        steps_ = (self.ep_steps if beta != 0.0 else self.relax_steps) if max_steps is None else int(max_steps)
        tol_ = self.relax_tol if tol is None else float(tol)
        mode_c = np.ascontiguousarray(self.mode_targets[:, 0])
        return _relax_2layer_u1_boltz(
            drive, self.W, self.mu, self.g, x2_0, o_0, mode_c, act_idx,
            b_pos, b_neg, self.boltz_gamma, dt_, steps_, tol_,
        )

    def compute_local_arbitration(self, o: np.ndarray, s1: int, s2: int, k_v1: float) -> dict:
        coeffs = np.real(self.mode_targets.conj() @ o)
        s_c = np.sort(coeffs)
        delta_u = float(s_c[-1] - s_c[-2])
        probs = _softmax_probs(o[0], self.mode_targets[:, 0], self.boltz_gamma)
        s_p = np.sort(probs)
        p_margin = float(s_p[-1] - s_p[-2])

        if self.arb_mode == "fixed":
            g_v1 = 1.0
            g_coh = 1.0
            g_mat = 1.0
            g_sep = 1.0
            J_eff = self.J_mouth
        else:
            g_coh = _sigmoid((delta_u - self.tau_op) / max(self.s_op, 1e-6))
            if self.mat_target > 0.0:
                m1 = min(1.0, float(self.pos_ep1[s1]) / self.mat_target)
                m2 = min(1.0, float(self.pos_ep2[s2]) / self.mat_target)
                g_mat = m1 * m2
            else:
                g_mat = 1.0
            if self.tau_sep > 0.0:
                ang = np.sort(np.mod(np.angle(self.mode_targets[:, 0]), 2.0 * np.pi))
                min_gap_rad = float(np.min(np.diff(np.append(ang, ang[0] + 2.0 * np.pi))))
                g_sep = _sigmoid((min_gap_rad - self.tau_sep) / max(self.s_sep, 1e-6))
            else:
                g_sep = 1.0
            if self.arb_mode == "op_coh_only":
                g_v1 = 1.0
                J_eff = self.J_mouth * g_coh * g_mat * g_sep
            else:
                g_v1 = _sigmoid((self.tau_v1 - float(k_v1)) / max(self.s_v1, 1e-6))
                J_eff = (self.J_floor + (self.J_mouth - self.J_floor) * g_v1) * g_coh * g_mat * g_sep

        if self.mouth_beta > 0.0:
            weights = _softmax_probs(o[0], self.mode_targets[:, 0], self.mouth_beta)
            I_op = J_eff * (weights @ self.action_phasors)
        else:
            pos = np.maximum(coeffs, 0.0)
            I_op = J_eff * (pos @ self.action_phasors)
        return {
            "I_op": I_op,
            "coeffs": coeffs,
            "delta_u": delta_u,
            "p_margin": p_margin,
            "k_v1": float(k_v1),
            "g_v1": float(g_v1),
            "g_coh": float(g_coh),
            "g_mat": float(g_mat),
            "g_sep": float(g_sep),
            "J_eff": float(J_eff),
        }

    def ep_update(self, s1: int, s2: int, x0: tuple[np.ndarray, np.ndarray], action: int, reward: int):
        if self.freeze_weights:
            self.stats["ep_zero_write_skips"] += 1
            return
        if reward == 0 and self.neg_scale == 0.0:
            self.stats["ep_zero_write_skips"] += 1
            return

        self.stats["ep_updates"] += 1
        if reward == 1:
            self.stats["ep_pos_updates"] += 1
            self.pos_ep1[s1] += 1
            self.pos_ep2[s2] += 1
        else:
            self.stats["ep_neg_updates"] += 1

        x2_p, o_p, rp, _ = self.relax(s1, s2, action, reward, +self.beta, x0)
        x2_m, o_m, rm, _ = self.relax(s1, s2, action, reward, -self.beta, x0)
        r_max = max(float(rp), float(rm))
        if r_max > self.stats["max_nudged_residual"]:
            self.stats["max_nudged_residual"] = r_max

        denom = 2.0 * self.beta
        dx2 = x2_p - x2_m
        gW = -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
        gR = -(self.K2 / denom) * dx2 * self.U_ops[s1].conj()
        gU = -(self.K2 / denom) * dx2 * self.R_ops[s2].conj()

        R = self.R_ops[s2]
        gR_tan = gR - np.real(gR.conj() * R) * R
        R_new = R - self.lr_op * gR_tan
        self.R_ops[s2] = R_new / np.maximum(np.abs(R_new), 1e-12)

        U = self.U_ops[s1]
        gU_tan = gU - np.real(gU.conj() * U) * U
        U_new = U - self.lr_op * gU_tan
        self.U_ops[s1] = U_new / np.maximum(np.abs(U_new), 1e-12)

        self.W = self.W - self.lr_W * (gW + self.wd_W * self.W)

        c_all = self.mode_targets[:, 0]
        if reward == 1:
            pp = _softmax_probs(o_p[0], c_all, self.boltz_gamma)
            pp[action] -= 1.0
            pm = _softmax_probs(o_m[0], c_all, self.boltz_gamma)
            pm[action] -= 1.0
            g_all = 0.5 * (pp * o_p[0] + pm * o_m[0])
        else:
            g_all = np.zeros(4, dtype=np.complex128)
            g_all[action] = self.neg_scale * 0.5 * (o_p[0] + o_m[0])

        g_tan = g_all - np.real(g_all.conj() * c_all) * c_all
        c_new = c_all - self.lr_c * g_tan
        self.mode_targets[:, 0] = c_new / np.maximum(np.abs(c_new), 1e-12)

    def inspect_learned_tables(self, world: World1) -> dict:
        full_mask = np.ones(self.width, dtype=bool)
        f1_to_slot = {}
        f2_to_slot = {}
        for f1 in range(4):
            z1 = np.exp(1j * world.cue_codes[4 * f1, :self.half])
            s1, sc1, _ = self._match_half(z1, full_mask[:self.half], self.keys1, self.n_slots1)
            f1_to_slot[f1] = (int(s1), round(float(sc1), 4))
        for f2 in range(4):
            z2 = np.exp(1j * world.cue_codes[f2, self.half:])
            s2, sc2, _ = self._match_half(z2, full_mask[self.half:], self.keys2, self.n_slots2)
            f2_to_slot[f2] = (int(s2), round(float(sc2), 4))

        op_action_grid = [[-1] * 4 for _ in range(4)]
        for f1 in range(4):
            for f2 in range(4):
                s1 = f1_to_slot[f1][0]
                s2 = f2_to_slot[f2][0]
                if self.is_factored(s1, s2):
                    _, o, _, _ = self.relax(s1, s2)
                    coeffs = np.real(self.mode_targets.conj() @ o)
                    op_action_grid[f1][f2] = int(np.argmax(coeffs))

        return {
            "n_slots1": self.n_slots1,
            "n_slots2": self.n_slots2,
            "f1_to_slot": f1_to_slot,
            "f2_to_slot": f2_to_slot,
            "pos_ep1_top": self.pos_ep1[:min(self.n_slots1, 12)].tolist(),
            "pos_ep2_top": self.pos_ep2[:min(self.n_slots2, 12)].tolist(),
            "readout_phases": analyze_readout_phases(self.mode_targets),
            "grid_classification": classify_action_grid_4x4(op_action_grid, world),
        }


class ArbitratedOperatorOrganism(Organism):
    def __init__(
        self,
        action_codes,
        seed=None,
        tag=0,
        *,
        operator_organ: bool = False,
        op_n_ch: int = 1,
        op_n_out: int = 1,
        op_max_slots: int = 32,
        op_half_bar: float = 0.52,
        op_min_overlap: int = 10,
        op_min_partner_count: int = 8,
        op_lr_op: float = 0.35,
        op_lr_W: float = 0.06,
        op_wd_W: float = 0.16,
        op_neg_scale: float = 0.0,
        op_beta: float = 0.05,
        op_key_rate: float = 0.02,
        op_dt: float = 0.11,
        op_relax_steps: int = 250,
        op_ep_steps: int = 250,
        op_relax_tol: float = 1e-6,
        op_J_mouth: float = 1.6,
        op_J_floor: float = 0.0,
        op_arb_mode: str = "full_local",
        op_tau_v1: float = 0.56,
        op_s_v1: float = 0.035,
        op_tau_op: float = 0.15,
        op_s_op: float = 0.05,
        op_mat_target: float = 40.0,
        op_tau_sep: float = 0.0,
        op_s_sep: float = 0.12,
        op_mouth_beta: float = 6.0,
        op_boltz_gamma: float = 0.50,
        op_lr_c: float = 0.50,
        op_freeze_weights: bool = False,
        op_force_zero_current: bool = False,
        **kwargs,
    ):
        super().__init__(action_codes, seed=seed, tag=tag, **kwargs)
        if self.body.mouth != slice(self.body.width, 2 * self.body.width):
            raise RuntimeError("Unexpected v1 mouth slice.")
        if self.body.first_hidden != 2 * self.body.width:
            raise RuntimeError("Unexpected v1 first_hidden.")
        self.operator_organ = bool(operator_organ)
        self.op_force_zero_current = bool(op_force_zero_current)
        self._force_op_off = False
        self._last_op_ctx = None
        self._pending_op_recall = None
        self._eval_trace = None
        self._op_clamped_branch_calls = 0

        if self.operator_organ:
            op_rng = np.random.default_rng([0 if seed is None else int(seed), 7777, int(tag)])
            self.op_organ = ArbitratedOperatorOrgan(
                action_codes=action_codes,
                width=self.body.width,
                rng=op_rng,
                n_ch=op_n_ch,
                n_out=op_n_out,
                max_slots=op_max_slots,
                half_bar=op_half_bar,
                min_overlap=op_min_overlap,
                min_partner_count=op_min_partner_count,
                beta=op_beta,
                lr_op=op_lr_op,
                lr_W=op_lr_W,
                wd_W=op_wd_W,
                neg_scale=op_neg_scale,
                key_rate=op_key_rate,
                dt=op_dt,
                relax_steps=op_relax_steps,
                ep_steps=op_ep_steps,
                relax_tol=op_relax_tol,
                J_mouth=op_J_mouth,
                J_floor=op_J_floor,
                arb_mode=op_arb_mode,
                tau_v1=op_tau_v1,
                s_v1=op_s_v1,
                tau_op=op_tau_op,
                s_op=op_s_op,
                mat_target=op_mat_target,
                tau_sep=op_tau_sep,
                s_sep=op_s_sep,
                mouth_beta=op_mouth_beta,
                boltz_gamma=op_boltz_gamma,
                lr_c=op_lr_c,
                freeze_weights=op_freeze_weights,
            )
        else:
            self.op_organ = None

    def _v1_holistic_key_match(self, cue, mask) -> float:
        if not np.any(self.filing.in_use):
            return 0.0
        pat = v1_keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool))
        ks = v1_keys.all_key_matches(self.body.C, self.body, pat)
        return float(np.max(ks[self.filing.in_use]))

    def inspect_trigger_arbitration(self, cue, mask, s1: int, s2: int) -> dict:
        """Read-only exact per-trigger arbitration telemetry (ZERO state mutation)."""
        factored = self.op_organ.is_factored(s1, s2)
        k_v1 = self._v1_holistic_key_match(cue, mask)
        if not factored:
            return {
                "factored": False,
                "k_v1": round(float(k_v1), 5),
                "g_v1": 0.0,
                "g_coh": 0.0,
                "g_mat": 0.0,
                "delta_u": 0.0,
                "J_eff": 0.0,
                "I_op_rms": 0.0,
                "op_arg_action": -1,
            }
        _, o, _, _ = self.op_organ.relax(s1, s2)
        arb = self.op_organ.compute_local_arbitration(o, s1, s2, k_v1)
        I_rms = float(np.sqrt(np.mean(np.abs(arb["I_op"]) ** 2)))
        return {
            "factored": True,
            "k_v1": round(float(arb["k_v1"]), 5),
            "g_v1": round(float(arb["g_v1"]), 5),
            "g_coh": round(float(arb["g_coh"]), 5),
            "g_mat": round(float(arb["g_mat"]), 5),
            "delta_u": round(float(arb["delta_u"]), 5),
            "J_eff": round(float(arb["J_eff"]), 5),
            "I_op_rms": round(I_rms, 5),
            "op_arg_action": int(np.argmax(arb["coeffs"])),
        }

    def _run_substrate_with_op(
        self, steps, cue, mask, target, nudge, excitability_offset, rng, record_every, extra_drive
    ) -> np.ndarray:
        self.substrate.elapsed += steps * DT
        out = dynamics._run(
            self.substrate, steps, cue, mask, target, nudge, excitability_offset,
            rng, record_every, None, extra_drive=extra_drive, extra_mouth=None,
        )
        dynamics._recover_resource(self.substrate, steps)
        return out

    def _clamped_window(self, cue, mask, target=None, nudge=0.0, rng=None):
        if (
            not self.operator_organ
            or target is not None
            or getattr(self, "_window_clock", None) != "recall"
            or self._pending_op_recall is None
        ):
            return super()._clamped_window(cue, mask, target=target, nudge=nudge, rng=rng)

        self._op_clamped_branch_calls += 1
        s1, s2, x2, o = self._pending_op_recall
        self._pending_op_recall = None

        k_v1 = self._v1_holistic_key_match(cue, mask)
        arb = self.op_organ.compute_local_arbitration(o, s1, s2, k_v1)

        extra_drive = np.zeros(self.body.first_hidden, dtype=np.complex128)
        if self.op_force_zero_current:
            I_op_used = np.zeros(self.body.width, dtype=np.complex128)
        else:
            I_op_used = arb["I_op"]
        extra_drive[self.body.mouth] = I_op_used

        if self._last_op_ctx is not None:
            self._last_op_ctx.update({
                "k_v1": float(arb["k_v1"]),
                "g_v1": float(arb["g_v1"]),
                "g_coh": float(arb["g_coh"]),
                "g_mat": float(arb["g_mat"]),
                "J_eff": float(arb["J_eff"]),
                "delta_u": float(arb["delta_u"]),
                "p_margin": float(arb["p_margin"]),
                "I_op_rms": float(np.sqrt(np.mean(np.abs(I_op_used) ** 2))),
                "op_coeffs": arb["coeffs"].copy(),
                "op_arg_action": int(np.argmax(arb["coeffs"])),
            })

        quench = self.search_quench.copy()
        t = self.timing
        window = t.recall
        clock = getattr(self, "_window_clock", None)
        head, recorded = (self._clocked(clock) if clock else None) or (window - t.record, t.record)
        self._run_substrate_with_op(head, cue, mask, target, nudge, quench, rng, 0, extra_drive)
        samples = self._run_substrate_with_op(recorded, cue, mask, target, nudge, quench, rng, t.record_every, extra_drive)
        return self.substrate.state.copy(), samples

    def respond(self, cue, mask, learn=True, rng=None):
        if not self.operator_organ:
            return super().respond(cue, mask, learn=learn, rng=rng)

        org = self.op_organ
        org.stats["total_reads"] += 1
        s1, s2, sc1, sc2, ov1, ov2 = org.sense_halves(cue, mask, learn=learn)
        factored = org.is_factored(s1, s2)
        if factored and not self._force_op_off:
            org.stats["factored_reads"] += 1
            t0 = time.perf_counter()
            x2, o, max_r, steps_used = org.relax(s1, s2)
            org.stats["op_relax_seconds"] += time.perf_counter() - t0
            if float(max_r) > org.stats["max_free_residual"]:
                org.stats["max_free_residual"] = float(max_r)
            self._pending_op_recall = (int(s1), int(s2), x2, o)
            self._last_op_ctx = {
                "s1": int(s1),
                "s2": int(s2),
                "sc1": float(sc1),
                "sc2": float(sc2),
                "ov1": int(ov1),
                "ov2": int(ov2),
                "factored": True,
                "x0": (x2, o),
                "max_r": float(max_r),
                "steps_used": int(steps_used),
                "k_v1": 0.0,
                "g_v1": 0.0,
                "g_coh": 0.0,
                "g_mat": 0.0,
                "J_eff": 0.0,
                "delta_u": 0.0,
                "p_margin": 0.0,
                "I_op_rms": 0.0,
                "op_coeffs": None,
                "op_arg_action": -1,
            }
        else:
            self._pending_op_recall = None
            self._last_op_ctx = {
                "s1": int(s1),
                "s2": int(s2),
                "sc1": float(sc1),
                "sc2": float(sc2),
                "ov1": int(ov1),
                "ov2": int(ov2),
                "factored": False,
                "x0": None,
                "max_r": 0.0,
                "steps_used": 0,
                "k_v1": 0.0,
                "g_v1": 0.0,
                "g_coh": 0.0,
                "g_mat": 0.0,
                "J_eff": 0.0,
                "delta_u": 0.0,
                "p_margin": 0.0,
                "I_op_rms": 0.0,
                "op_coeffs": None,
                "op_arg_action": -1,
            }

        try:
            resp = super().respond(cue, mask, learn=learn, rng=rng)
            if not learn and self._eval_trace is not None:
                st = resp.state[0]
                v1_mh = self.body.C[self.body.mouth, self.body.first_hidden:] @ st[self.body.first_hidden:]
                v1_rms = float(np.sqrt(np.mean(np.abs(v1_mh) ** 2)))
                v1_act = int(read_mouth(v1_mh[None, :], self.action_codes)[0]) if v1_rms > 1e-12 else -1
                ctx = self._last_op_ctx
                self._eval_trace.append({
                    "factored": bool(ctx["factored"]),
                    "s1": int(ctx["s1"]),
                    "s2": int(ctx["s2"]),
                    "sc1": round(float(ctx["sc1"]), 4),
                    "sc2": round(float(ctx["sc2"]), 4),
                    "ov1": int(ctx["ov1"]),
                    "ov2": int(ctx["ov2"]),
                    "k_v1": round(float(ctx["k_v1"]), 4),
                    "g_v1": round(float(ctx["g_v1"]), 4),
                    "g_coh": round(float(ctx["g_coh"]), 4),
                    "g_mat": round(float(ctx["g_mat"]), 4),
                    "J_eff": round(float(ctx["J_eff"]), 4),
                    "delta_u": round(float(ctx["delta_u"]), 4),
                    "max_r": float(ctx["max_r"]),
                    "I_v1_rms": round(v1_rms, 4),
                    "I_op_rms": round(float(ctx["I_op_rms"]), 4),
                    "v1_only_action": v1_act,
                    "op_only_action": int(ctx["op_arg_action"]),
                    "combined_action": int(resp.action),
                    "register": int(resp.register),
                })
            return resp
        finally:
            self._pending_op_recall = None

    def learn_from_reward(self, cue, mask, is_rewarded):
        if not self.operator_organ:
            return super().learn_from_reward(cue, mask, is_rewarded)

        action, rewarded = super().learn_from_reward(cue, mask, is_rewarded)
        ctx = self._last_op_ctx
        if ctx is not None and ctx["factored"] and ctx["x0"] is not None:
            t0 = time.perf_counter()
            self.op_organ.ep_update(ctx["s1"], ctx["s2"], ctx["x0"], int(action), int(rewarded))
            self.op_organ.stats["op_ep_seconds"] += time.perf_counter() - t0
        return action, rewarded


# =============================================================================
# Finite-Difference EP Gradcheck (Explicitly Labeled Pos-Only vs Mixed-Reward)
# =============================================================================

def run_ep_gradcheck_on_organ(
    org: ArbitratedOperatorOrgan,
    beta: float,
    dt: float,
    free_steps: int,
    nudged_steps: int,
    tol: float,
    eps: float = 1e-5,
) -> dict:
    trials = [(0, 1, 2, 1), (1, 2, 0, 0), (2, 0, 1, 1), (3, 3, 3, 0)]
    active_trials = [t for t in trials if not (t[3] == 0 and org.neg_scale == 0.0)]
    mode_label = "pos_only_gradcheck" if org.neg_scale == 0.0 else "mixed_reward_gradcheck"

    W_orig = org.W.copy()
    U_orig = org.U_ops.copy()
    R_orig = org.R_ops.copy()
    C_orig = org.mode_targets.copy()

    def total_loss_exact():
        tot = 0.0
        for s1, s2, act, rew in active_trials:
            _, o, _, _ = org.relax(s1, s2, dt=0.06, max_steps=3000, tol=1e-12)
            c_all = org.mode_targets[:, 0]
            u = np.real(np.conj(o[0]) * c_all)
            if rew == 1:
                um = float(np.max(u))
                tot += -float(u[act]) + um + math.log(float(np.sum(np.exp(org.boltz_gamma * (u - um))))) / org.boltz_gamma
            else:
                tot += org.neg_scale * float(u[act])
        return tot

    try:
        gW_ep = np.zeros_like(org.W)
        gR_ep = np.zeros_like(org.R_ops)
        gU_ep = np.zeros_like(org.U_ops)
        gC_ep = np.zeros_like(org.mode_targets)
        free_res, pos_res, neg_res = [], [], []
        for s1, s2, act, rew in active_trials:
            x2_0, o_0, r0, _ = org.relax(s1, s2, dt=dt, max_steps=free_steps, tol=tol)
            x2_p, o_p, rp, _ = org.relax(s1, s2, act, rew, +beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol)
            x2_m, o_m, rm, _ = org.relax(s1, s2, act, rew, -beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol)
            free_res.append(float(r0))
            pos_res.append(float(rp))
            neg_res.append(float(rm))
            denom = 2.0 * beta
            dx2 = x2_p - x2_m
            gW_ep += -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
            gR_ep[s2] += -(org.K2 / denom) * dx2 * org.U_ops[s1].conj()
            gU_ep[s1] += -(org.K2 / denom) * dx2 * org.R_ops[s2].conj()
            c_all = org.mode_targets[:, 0]
            if rew == 1:
                pp = _softmax_probs(o_p[0], c_all, org.boltz_gamma)
                pp[act] -= 1.0
                pm = _softmax_probs(o_m[0], c_all, org.boltz_gamma)
                pm[act] -= 1.0
                gC_ep[:, 0] += 0.5 * (pp * o_p[0] + pm * o_m[0])
            else:
                gC_ep[act, 0] += org.neg_scale * 0.5 * (o_p[0] + o_m[0])

        gR_tan = gR_ep - np.real(gR_ep.conj() * org.R_ops) * org.R_ops
        gU_tan = gU_ep - np.real(gU_ep.conj() * org.U_ops) * org.U_ops
        gC_tan = gC_ep - np.real(gC_ep.conj() * org.mode_targets) * org.mode_targets

        ep_vec, fd_vec = [], []
        ep_c_vec, fd_c_vec = [], []
        for k in range(org.n_out):
            for j in range(org.n_ch):
                for part in (1.0, 1j):
                    org.W = W_orig.copy()
                    org.W[k, j] = W_orig[k, j] + eps * part
                    lp = total_loss_exact()
                    org.W[k, j] = W_orig[k, j] - eps * part
                    lm = total_loss_exact()
                    org.W = W_orig.copy()
                    fd_vec.append((lp - lm) / (2 * eps))
                    ep_vec.append(float(np.real(gW_ep[k, j] * np.conj(part))))
        for s in range(4):
            for j in range(org.n_ch):
                org.U_ops = U_orig.copy()
                org.U_ops[s, j] = U_orig[s, j] * np.exp(1j * eps)
                lp = total_loss_exact()
                org.U_ops[s, j] = U_orig[s, j] * np.exp(-1j * eps)
                lm = total_loss_exact()
                org.U_ops = U_orig.copy()
                fd_vec.append((lp - lm) / (2 * eps))
                ep_vec.append(float(np.real(gU_tan[s, j].conj() * (1j * U_orig[s, j]))))

                org.R_ops = R_orig.copy()
                org.R_ops[s, j] = R_orig[s, j] * np.exp(1j * eps)
                lp = total_loss_exact()
                org.R_ops[s, j] = R_orig[s, j] * np.exp(-1j * eps)
                lm = total_loss_exact()
                org.R_ops = R_orig.copy()
                fd_vec.append((lp - lm) / (2 * eps))
                ep_vec.append(float(np.real(gR_tan[s, j].conj() * (1j * R_orig[s, j]))))

        for act in range(4):
            org.mode_targets = C_orig.copy()
            org.mode_targets[act, 0] = C_orig[act, 0] * np.exp(1j * eps)
            lp = total_loss_exact()
            org.mode_targets[act, 0] = C_orig[act, 0] * np.exp(-1j * eps)
            lm = total_loss_exact()
            org.mode_targets = C_orig.copy()
            fd_val = (lp - lm) / (2 * eps)
            ep_val = float(np.real(gC_tan[act, 0].conj() * (1j * C_orig[act, 0])))
            fd_vec.append(fd_val)
            ep_vec.append(ep_val)
            fd_c_vec.append(fd_val)
            ep_c_vec.append(ep_val)

        ep_arr, fd_arr = np.array(ep_vec), np.array(fd_vec)
        cos_sim = float(np.dot(ep_arr, fd_arr) / (np.linalg.norm(ep_arr) * np.linalg.norm(fd_arr)))
        rel_err = float(np.linalg.norm(ep_arr - fd_arr) / np.linalg.norm(fd_arr))
        epc, fdc = np.array(ep_c_vec), np.array(fd_c_vec)
        c_norm = float(np.linalg.norm(fdc))
        c_cos = float(np.dot(epc, fdc) / (np.linalg.norm(epc) * c_norm)) if c_norm > 1e-12 else 1.0
        c_rel = float(np.linalg.norm(epc - fdc) / c_norm) if c_norm > 1e-12 else 0.0

        return {
            "gradcheck_mode": mode_label,
            "n_active_trials": len(active_trials),
            "n_ch": org.n_ch,
            "boltz_gamma": org.boltz_gamma,
            "neg_scale": org.neg_scale,
            "beta": beta,
            "n_directions": len(ep_vec),
            "cos_sim": cos_sim,
            "rel_err": rel_err,
            "c_only_cos_sim": c_cos,
            "c_only_rel_err": c_rel,
            "max_free_residual": max(free_res) if free_res else 0.0,
            "max_pos_residual": max(pos_res) if pos_res else 0.0,
            "max_neg_residual": max(neg_res) if neg_res else 0.0,
            "sigma_max_W": float(np.linalg.svd(org.W, compute_uv=False)[0]),
        }
    finally:
        org.W = W_orig
        org.U_ops = U_orig
        org.R_ops = R_orig
        org.mode_targets = C_orig


def verify_ep_gradcheck(boltz_gamma: float = 0.50, neg_scale: float = 0.0) -> dict:
    w = make_factor_world(101, "G2", width=64)
    org = ArbitratedOperatorOrgan(
        w.action_codes, width=64, rng=np.random.default_rng(20261126),
        n_ch=1, n_out=1, boltz_gamma=boltz_gamma, neg_scale=neg_scale,
    )
    ideal = run_ep_gradcheck_on_organ(org, beta=1e-3, dt=0.06, free_steps=3000, nudged_steps=2000, tol=1e-12)
    actual = run_ep_gradcheck_on_organ(org, beta=0.05, dt=0.11, free_steps=250, nudged_steps=250, tol=1e-6)
    return {
        "gradcheck_mode": ideal["gradcheck_mode"],
        "boltz_gamma": boltz_gamma,
        "neg_scale": neg_scale,
        "ideal_asymptotic": {**ideal, "pass": bool(ideal["cos_sim"] >= 0.9999 and ideal["c_only_cos_sim"] >= 0.9999)},
        "actual_training_config": {**actual, "pass": bool(actual["cos_sim"] >= 0.9999 and actual["c_only_cos_sim"] >= 0.9999)},
        "pass": bool(
            ideal["cos_sim"] >= 0.9999
            and ideal["c_only_cos_sim"] >= 0.9999
            and actual["cos_sim"] >= 0.9999
            and actual["c_only_cos_sim"] >= 0.9999
        ),
    }
