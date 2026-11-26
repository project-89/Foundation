"""
Wave 4 Track 4B (`d403_v1_pair_consistency`):
Pair-Level Plaquette-Flatness Compositional Consistency (M1) +
Local Connected-Component Multi-Readout Banks (M2) on Unmodified `v1` Organism.
================================================================================

STRICT ISOLATION & EPISTEMIC HONESTY:
  - Lives strictly inside `/Users/parzival/workspace/foundation-scratch/v1_pair_consistency/`.
  - Imports `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism`
    strictly READ-ONLY (zero edits, zero bytecode, isolated Numba cache).
  - Pure coupled-oscillator / discrete-holonomy physics and Equilibrium Propagation:
    zero task IDs, zero oracle labels, zero neural-network training terminology.
  - Supports clean orthogonal ablation of:
      * `router_mode`: `"per_slot"` (exact d401 baseline) vs `"plaquette_core"` (M1 2-core + C4 plaquette closure).
      * `comp_gate_mode`: `"none"` (exact d401 baseline) vs `"plaquette_flatness"` (M1 4-corner worst-case pair maturity x EMA alignment).
      * `plasticity_gate_mode`: `"none"` (exact d401 baseline) vs `"v1_comp_protect"` (M1 g_plast = 1 - (1 - g_v1) * g_comp).
      * `readout_mode`: `"single"` (exact d401 shared W, c_a) vs `"cluster_multi"` (M2 local component-routed (W_k, c_k) banks).
      * `freeze_Wc`: causal ablation freezing (W, c_a) while keeping (U_ops, R_ops) plastic.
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
from collections import deque
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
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


def make_disjoint_g2b_perm_world(w_g2: World1, seed: int) -> World1:
    """
    Build a second distinct compositional Z_4-permuted (`G2_perm`) 4x4 factor world (`G2_B_perm`)
    sharing the exact `action_codes` of `w_g2` but with independent half-keys and 10/6 train/test split.
    Tests both (i) `G2_perm` compositional generalization and (ii) dual-manifold coexistence with `G2`.
    """
    w_b = make_canonical_factor_rule_world(int(seed) + 50000, rule_kind="G2_perm", width=w_g2.width)
    return replace(w_b, action_codes=w_g2.action_codes)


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
    train_hits = sum(int(int(arr[c // 4, c % 4]) == int(world.rule[c])) for c in train_cues)
    test_hits = sum(int(int(arr[c // 4, c % 4]) == int(world.rule[c])) for c in test_cues)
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
# Pair-Consistency + Local Multi-Readout Operator Organ (M1 + M2)
# =============================================================================

class PairConsistencyOrgan:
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
        # New Track 4B parameters (pure local physics)
        freeze_Wc: bool = False,
        router_mode: str = "per_slot",              # "per_slot" | "plaquette_core"
        comp_gate_mode: str = "none",               # "none" | "plaquette_flatness"
        plasticity_gate_mode: str = "none",         # "none" | "v1_comp_protect"
        readout_mode: str = "single",               # "single" | "cluster_multi"
        pair_ema_alpha: float = 0.15,
        pair_mat_target: float = 10.0,
        tau_comp: float = 0.65,
        s_comp: float = 0.08,
    ):
        self.width = int(width)
        self.half = self.width // 2
        self.n_ch = int(n_ch)
        self.n_out = int(n_out)
        if self.n_out != 1:
            raise ValueError("PairConsistencyOrgan requires n_out == 1.")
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
        self.freeze_Wc = bool(freeze_Wc)

        self.router_mode = str(router_mode)
        if self.router_mode not in ("per_slot", "plaquette_core"):
            raise ValueError(f"Unknown router_mode: {self.router_mode!r}")
        self.comp_gate_mode = str(comp_gate_mode)
        if self.comp_gate_mode not in ("none", "plaquette_flatness"):
            raise ValueError(f"Unknown comp_gate_mode: {self.comp_gate_mode!r}")
        self.plasticity_gate_mode = str(plasticity_gate_mode)
        if self.plasticity_gate_mode not in ("none", "v1_comp_protect"):
            raise ValueError(f"Unknown plasticity_gate_mode: {self.plasticity_gate_mode!r}")
        self.readout_mode = str(readout_mode)
        if self.readout_mode not in ("single", "cluster_multi"):
            raise ValueError(f"Unknown readout_mode: {self.readout_mode!r}")

        self.pair_ema_alpha = float(pair_ema_alpha)
        self.pair_mat_target = float(pair_mat_target)
        self.tau_comp = float(tau_comp)
        self.s_comp = float(s_comp)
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
        # Sparse co-occurrence & strong-edge adjacency (O(1) lookup, <10 KB even at max_slots=4096)
        self.cooccur: dict[tuple[int, int], int] = {}
        self._strong_adj1: dict[int, set[int]] = {}
        self._strong_adj2: dict[int, set[int]] = {}

        # Per-pair local consistency statistics (sparse dicts, passively tracked in ALL modes)
        self.pair_pos_ep: dict[tuple[int, int], int] = {}
        self.pair_ema_hit: dict[tuple[int, int], float] = {}
        self.pair_ema_cos: dict[tuple[int, int], float] = {}

        # 2-core connected component & plaquette cache
        self._graph_dirty: bool = True
        self._core_comp1: dict[int, int] = {}
        self._core_comp2: dict[int, int] = {}
        self._comp_plaquettes: dict[int, list[tuple[int, int, int, int]]] = {}
        self._comp_bank: dict[int, int] = {}
        self._slot_bank1: dict[int, int] = {}
        self._slot_bank2: dict[int, int] = {}

        self.U_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
        self.R_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))

        # Bank 0 initialized with EXACT same RNG draw sequence as d401!
        W0 = self._init_W()
        init_angles0, C0 = self._init_mode_targets()
        self.init_mode_angles = init_angles0
        self.W_banks: list[np.ndarray] = [W0]
        self.mode_targets_banks: list[np.ndarray] = [C0]
        self.bank_pos_ep: list[int] = [0]
        # Keep backward-compatible aliases to Bank 0
        self.W = self.W_banks[0]
        self.mode_targets = self.mode_targets_banks[0]

        self.stats = {
            "total_reads": 0,
            "factored_reads": 0,
            "ep_updates": 0,
            "ep_pos_updates": 0,
            "ep_neg_updates": 0,
            "ep_zero_write_skips": 0,
            "ep_plast_gated_skips": 0,
            "op_relax_seconds": 0.0,
            "op_ep_seconds": 0.0,
            "max_free_residual": 0.0,
            "max_nudged_residual": 0.0,
            "sense_learn_calls": 0,
            "saturation_hits_s1": 0,
            "saturation_hits_s2": 0,
            "first_saturation_step_s1": -1,
            "first_saturation_step_s2": -1,
            "banks_allocated": 1,
        }

    def _init_W(self) -> np.ndarray:
        scale_W = 0.30 / np.sqrt(float(self.n_ch))
        return scale_W * (
            self.rng.standard_normal((self.n_out, self.n_ch))
            + 1j * self.rng.standard_normal((self.n_out, self.n_ch))
        )

    def _init_mode_targets(self) -> tuple[np.ndarray, np.ndarray]:
        angles = self.rng.uniform(-np.pi, np.pi, size=4)
        return angles, np.exp(1j * angles)[:, None]

    def _allocate_new_bank(self) -> int:
        k = len(self.W_banks)
        self.W_banks.append(self._init_W())
        _, Ck = self._init_mode_targets()
        self.mode_targets_banks.append(Ck)
        self.bank_pos_ep.append(0)
        self.stats["banks_allocated"] = len(self.W_banks)
        return k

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
            "freeze_Wc": self.freeze_Wc,
            "router_mode": self.router_mode,
            "comp_gate_mode": self.comp_gate_mode,
            "plasticity_gate_mode": self.plasticity_gate_mode,
            "readout_mode": self.readout_mode,
            "pair_ema_alpha": self.pair_ema_alpha,
            "pair_mat_target": self.pair_mat_target,
            "tau_comp": self.tau_comp,
            "s_comp": self.s_comp,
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
        for attr in ("U_ops", "R_ops"):
            arr = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
            arr[:old_m] = getattr(self, attr)
            setattr(self, attr, arr)

    def _rebuild_graph_cache(self):
        """Compute exact 2-core connected components, closed C4 plaquettes, and local bank IDs."""
        self._graph_dirty = False
        # Copy adjacency sets for iterative 2-core peeling
        adj1 = {u: set(vs) for u, vs in self._strong_adj1.items() if vs}
        adj2 = {v: set(us) for v, us in self._strong_adj2.items() if us}

        changed = True
        while changed:
            changed = False
            rem1 = [u for u, vs in adj1.items() if len(vs) < 2]
            for u in rem1:
                for v in adj1.pop(u):
                    s = adj2.get(v)
                    if s is not None:
                        s.discard(u)
                changed = True
            rem2 = [v for v, us in adj2.items() if len(us) < 2]
            for v in rem2:
                for u in adj2.pop(v):
                    s = adj1.get(u)
                    if s is not None:
                        s.discard(v)
                changed = True

        # Connected components of the 2-core via deterministic BFS
        comp1: dict[int, int] = {}
        comp2: dict[int, int] = {}
        comp_plaqs: dict[int, list[tuple[int, int, int, int]]] = {}
        comp_bank: dict[int, int] = {}
        cid = 0

        for u0 in sorted(adj1.keys()):
            if u0 in comp1:
                continue
            q = deque([(0, u0)])
            comp1[u0] = cid
            c_left = [u0]
            c_right = []
            while q:
                side, node = q.popleft()
                if side == 0:
                    for v in sorted(adj1[node]):
                        if v not in comp2:
                            comp2[v] = cid
                            c_right.append(v)
                            q.append((1, v))
                else:
                    for u in sorted(adj2[node]):
                        if u not in comp1:
                            comp1[u] = cid
                            c_left.append(u)
                            q.append((0, u))
            c_left.sort()
            c_right.sort()

            # Enumerate all closed 2x2 plaquettes (u1 < u2, v1 < v2) in this component
            plaqs: list[tuple[int, int, int, int]] = []
            n_l = len(c_left)
            for idx_a in range(n_l):
                u1 = c_left[idx_a]
                nv1 = adj1[u1]
                for idx_b in range(idx_a + 1, n_l):
                    u2 = c_left[idx_b]
                    common = sorted(nv1 & adj1[u2])
                    nc = len(common)
                    if nc >= 2:
                        for j1 in range(nc):
                            for j2 in range(j1 + 1, nc):
                                plaqs.append((u1, u2, common[j1], common[j2]))
            comp_plaqs[cid] = plaqs

            # Local readout bank assignment (strictly from graph component, zero task IDs!)
            if self.readout_mode == "cluster_multi":
                if len(plaqs) >= 1:
                    existing = set()
                    for u in c_left:
                        if u in self._slot_bank1:
                            existing.add(self._slot_bank1[u])
                    for v in c_right:
                        if v in self._slot_bank2:
                            existing.add(self._slot_bank2[v])
                    if not existing:
                        # Reuse Bank 0 if it has never been claimed yet, else allocate a new bank!
                        if len(self._slot_bank1) == 0 and len(self._slot_bank2) == 0:
                            bk = 0
                        else:
                            bk = self._allocate_new_bank()
                    elif len(existing) == 1:
                        bk = next(iter(existing))
                    else:
                        # Canonical merge: keep bank with highest total positive EP (tie-break lowest id)
                        bk = max(existing, key=lambda b: (self.bank_pos_ep[b], -b))
                    comp_bank[cid] = bk
                    for u in c_left:
                        self._slot_bank1[u] = bk
                    for v in c_right:
                        self._slot_bank2[v] = bk
                else:
                    comp_bank[cid] = -1
            else:
                comp_bank[cid] = 0

            cid += 1

        self._core_comp1 = comp1
        self._core_comp2 = comp2
        self._comp_plaquettes = comp_plaqs
        self._comp_bank = comp_bank

    def _ensure_graph_cache(self):
        if self._graph_dirty:
            self._rebuild_graph_cache()

    def get_component_and_bank(self, s1: int, s2: int) -> tuple[int, int, int]:
        """Return (cid, bank_id, n_plaquettes) for pair (s1, s2). cid=-1 if not in same 2-core component."""
        self._ensure_graph_cache()
        c1 = self._core_comp1.get(int(s1), -1)
        c2 = self._core_comp2.get(int(s2), -1)
        if c1 >= 0 and c1 == c2:
            n_plaq = len(self._comp_plaquettes.get(c1, []))
            if self.readout_mode == "cluster_multi":
                bk = self._comp_bank.get(c1, -1)
                return c1, bk, n_plaq
            return c1, 0, n_plaq
        if self.readout_mode == "cluster_multi":
            return -1, -1, 0
        return -1, 0, 0

    def get_bank_id(self, s1: int, s2: int) -> int:
        if self.readout_mode == "single":
            return 0
        _, bk, _ = self.get_component_and_bank(s1, s2)
        return 0 if bk < 0 else bk

    def compute_plaquette_flatness(self, s1: int, s2: int) -> tuple[float, float, int]:
        """
        Compute local compositional flatness F(C) for the 2-core component containing (s1, s2):
        1. Topological overdetermination on the observed 2-core component G_2(C):
               beta1_topo = |E(G_2(C))| - |V(G_2(C))| + 1 >= 2  AND  n_plaquettes(C) >= 1.
           This excludes trees/stars (beta1 = 0, e.g. U4 random streams) AND single chordless
           cycles (beta1 = 1, e.g. U5 6-cycle and Set-A-Hard 2x2) where free readout targets can
           trivially absorb a single cycle constraint.
        2. Empirical holonomy flatness on mature rewarded edges
           E_rew(C) = {(u, v) in E(G_2(C)) : pair_pos_ep[(u, v)] >= pair_mat_target}:
           Require the 2-core G_rew2 of E_rew(C) to contain at least one closed rewarded cycle
           (beta1_rew >= 1), and evaluate worst-case consistency across ALL mature rewarded edges
           in C:
               F_comp = min_{e in E_rew(C)} pair_ema_hit[e],
               g_comp = sigmoid((F_comp - tau_comp) / s_comp).
           So any frustrated mature edge drives F_comp -> 0, while a compositional world whose
           v1 exploration has initially solved 8/10 cues (beta1_topo=3, beta1_rew=1) still passes
           and self-bootstraps the remaining cues.
        Returns (F_comp, g_comp, beta1_rew).
        """
        cid, _, n_plaq = self.get_component_and_bank(s1, s2)
        if cid < 0 or n_plaq == 0:
            return 0.0, 0.0, 0
        m_req = max(1, int(round(self.pair_mat_target)))

        # Compute exact topological beta1 on the observed 2-core component cid
        c_left = [u for u, c_u in self._core_comp1.items() if c_u == cid]
        c_right = [v for v, c_v in self._core_comp2.items() if c_v == cid]
        c_right_set = set(c_right)
        n_edges_topo = 0
        r_adj1: dict[int, set[int]] = {}
        r_adj2: dict[int, set[int]] = {}
        mature_edges_all: list[tuple[int, int]] = []
        for u in c_left:
            for v in self._strong_adj1.get(u, ()):
                if v in c_right_set:
                    n_edges_topo += 1
                    if self.pair_pos_ep.get((u, v), 0) >= m_req:
                        mature_edges_all.append((u, v))
                        r_adj1.setdefault(u, set()).add(v)
                        r_adj2.setdefault(v, set()).add(u)

        beta1_topo = n_edges_topo - (len(c_left) + len(c_right)) + 1
        if beta1_topo < 2 or not mature_edges_all:
            return 0.0, 0.0, 0

        # Peel E_rew(C) to its 2-core G_rew2 to verify >= 1 closed mature rewarded cycle
        changed = True
        while changed:
            changed = False
            rem1 = [u for u, vs in r_adj1.items() if len(vs) < 2]
            for u in rem1:
                for v in r_adj1.pop(u):
                    s = r_adj2.get(v)
                    if s is not None:
                        s.discard(u)
                changed = True
            rem2 = [v for v, us in r_adj2.items() if len(us) < 2]
            for v in rem2:
                for u in r_adj2.pop(v):
                    s = r_adj1.get(u)
                    if s is not None:
                        s.discard(v)
                changed = True

        if not r_adj1 or not r_adj2:
            return 0.0, 0.0, 0

        # Compute max beta1_rew across connected components of G_rew2
        vis1: set[int] = set()
        vis2: set[int] = set()
        max_beta1_rew = 0
        for u0 in r_adj1:
            if u0 in vis1:
                continue
            cc1 = {u0}
            cc2: set[int] = set()
            vis1.add(u0)
            q = deque([(0, u0)])
            e_cnt = 0
            while q:
                side, node = q.popleft()
                if side == 0:
                    for v in r_adj1[node]:
                        e_cnt += 1
                        if v not in vis2:
                            vis2.add(v)
                            cc2.add(v)
                            q.append((1, v))
                else:
                    for u in r_adj2[node]:
                        if u not in vis1:
                            vis1.add(u)
                            cc1.add(u)
                            q.append((0, u))
            b1 = e_cnt - (len(cc1) + len(cc2)) + 1
            if b1 > max_beta1_rew:
                max_beta1_rew = b1

        if max_beta1_rew < 1:
            return 0.0, 0.0, 0

        min_F = float(min(self.pair_ema_hit.get(e, 0.0) for e in mature_edges_all))
        g_comp = _sigmoid((min_F - self.tau_comp) / max(self.s_comp, 1e-6))
        return min_F, float(g_comp), int(max_beta1_rew)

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
            pair = (int(s1), int(s2))
            prev = self.cooccur.get(pair, 0)
            self.cooccur[pair] = prev + 1
            if prev + 1 == self.min_partner_count:
                self._strong_adj1.setdefault(int(s1), set()).add(int(s2))
                self._strong_adj2.setdefault(int(s2), set()).add(int(s1))
                self._graph_dirty = True
        return s1, s2, sc1, sc2, ov1, ov2

    def is_factored(self, s1: int, s2: int) -> bool:
        if s1 < 0 or s2 < 0:
            return False
        if self.router_mode == "per_slot":
            return (
                len(self._strong_adj1.get(int(s1), ())) >= 2
                and len(self._strong_adj2.get(int(s2), ())) >= 2
            )
        # "plaquette_core": both slots in SAME 2-core connected component with >= 1 closed C4 plaquette!
        cid, _, n_plaq = self.get_component_and_bank(s1, s2)
        return cid >= 0 and n_plaq >= 1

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
        bank_id: int | None = None,
    ):
        bk = self.get_bank_id(s1, s2) if bank_id is None else int(bank_id)
        W_bk = self.W_banks[bk]
        C_bk = self.mode_targets_banks[bk]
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
        mode_c = np.ascontiguousarray(C_bk[:, 0])
        return _relax_2layer_u1_boltz(
            drive, W_bk, self.mu, self.g, x2_0, o_0, mode_c, act_idx,
            b_pos, b_neg, self.boltz_gamma, dt_, steps_, tol_,
        )

    def compute_local_arbitration(self, o: np.ndarray, s1: int, s2: int, k_v1: float) -> dict:
        bk = self.get_bank_id(s1, s2)
        C_bk = self.mode_targets_banks[bk]
        coeffs = np.real(C_bk.conj() @ o)
        s_c = np.sort(coeffs)
        delta_u = float(s_c[-1] - s_c[-2])
        probs = _softmax_probs(o[0], C_bk[:, 0], self.boltz_gamma)
        s_p = np.sort(probs)
        p_margin = float(s_p[-1] - s_p[-2])

        F_comp, g_comp_raw, n_plaq = self.compute_plaquette_flatness(s1, s2)
        if self.comp_gate_mode == "plaquette_flatness":
            g_comp = g_comp_raw
        else:
            g_comp = 1.0

        if self.arb_mode == "fixed":
            g_v1 = 1.0
            g_coh = 1.0
            g_mat = 1.0
            g_sep = 1.0
            J_eff = self.J_mouth * g_comp
        else:
            g_coh = _sigmoid((delta_u - self.tau_op) / max(self.s_op, 1e-6))
            if self.mat_target > 0.0:
                m1 = min(1.0, float(self.pos_ep1[s1]) / self.mat_target)
                m2 = min(1.0, float(self.pos_ep2[s2]) / self.mat_target)
                g_mat = m1 * m2
            else:
                g_mat = 1.0
            if self.tau_sep > 0.0:
                ang = np.sort(np.mod(np.angle(C_bk[:, 0]), 2.0 * np.pi))
                min_gap_rad = float(np.min(np.diff(np.append(ang, ang[0] + 2.0 * np.pi))))
                g_sep = _sigmoid((min_gap_rad - self.tau_sep) / max(self.s_sep, 1e-6))
            else:
                g_sep = 1.0
            if self.arb_mode == "op_coh_only":
                g_v1 = 1.0
                J_eff = self.J_mouth * g_coh * g_mat * g_comp * g_sep
            else:
                g_v1 = _sigmoid((self.tau_v1 - float(k_v1)) / max(self.s_v1, 1e-6))
                J_eff = (self.J_floor + (self.J_mouth - self.J_floor) * g_v1) * g_coh * g_mat * g_comp * g_sep

        if self.mouth_beta > 0.0:
            weights = _softmax_probs(o[0], C_bk[:, 0], self.mouth_beta)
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
            "g_comp": float(g_comp),
            "F_comp": float(F_comp),
            "n_plaq": int(n_plaq),
            "bank_id": int(bk),
            "g_sep": float(g_sep),
            "J_eff": float(J_eff),
        }

    def ep_update(
        self,
        s1: int,
        s2: int,
        x0: tuple[np.ndarray, np.ndarray],
        action: int,
        reward: int,
        k_v1: float | None = None,
    ):
        if self.freeze_weights:
            self.stats["ep_zero_write_skips"] += 1
            return
        if reward == 0 and self.neg_scale == 0.0:
            self.stats["ep_zero_write_skips"] += 1
            return

        bk = self.get_bank_id(s1, s2)
        C_bk = self.mode_targets_banks[bk]

        # Always record passive pair-level free-phase alignment BEFORE updating weights
        if reward == 1:
            o_free = x0[1]
            coeffs = np.real(C_bk.conj() @ o_free)
            pred_a = int(np.argmax(coeffs))
            hit = 1.0 if pred_a == int(action) else 0.0
            o_unit = o_free[0] / max(abs(o_free[0]), 1e-12)
            cos_a = float(np.real(np.conj(o_unit) * C_bk[int(action), 0]))
            pair = (int(s1), int(s2))
            prev_cnt = self.pair_pos_ep.get(pair, 0)
            self.pair_pos_ep[pair] = prev_cnt + 1
            if prev_cnt == 0:
                self.pair_ema_hit[pair] = hit
                self.pair_ema_cos[pair] = cos_a
            else:
                a_ema = self.pair_ema_alpha
                self.pair_ema_hit[pair] = (1.0 - a_ema) * self.pair_ema_hit[pair] + a_ema * hit
                self.pair_ema_cos[pair] = (1.0 - a_ema) * self.pair_ema_cos[pair] + a_ema * cos_a

        # Local plasticity gate (M1: protects mature flat compositional manifolds against v1-familiar conflicts)
        g_plast = 1.0
        if self.plasticity_gate_mode == "v1_comp_protect" and k_v1 is not None:
            g_v1 = _sigmoid((self.tau_v1 - float(k_v1)) / max(self.s_v1, 1e-6))
            _, g_comp_raw, _ = self.compute_plaquette_flatness(s1, s2)
            g_plast = 1.0 - (1.0 - g_v1) * g_comp_raw
            if g_plast < 1e-4:
                self.stats["ep_plast_gated_skips"] += 1
                return

        self.stats["ep_updates"] += 1
        if reward == 1:
            self.stats["ep_pos_updates"] += 1
            self.pos_ep1[s1] += 1
            self.pos_ep2[s2] += 1
            self.bank_pos_ep[bk] += 1
        else:
            self.stats["ep_neg_updates"] += 1

        x2_p, o_p, rp, _ = self.relax(s1, s2, action, reward, +self.beta, x0, bank_id=bk)
        x2_m, o_m, rm, _ = self.relax(s1, s2, action, reward, -self.beta, x0, bank_id=bk)
        r_max = max(float(rp), float(rm))
        if r_max > self.stats["max_nudged_residual"]:
            self.stats["max_nudged_residual"] = r_max

        denom = 2.0 * self.beta
        dx2 = x2_p - x2_m
        gW = -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
        gR = -(self.K2 / denom) * dx2 * self.U_ops[s1].conj()
        gU = -(self.K2 / denom) * dx2 * self.R_ops[s2].conj()

        eff_lr_op = self.lr_op * g_plast
        R = self.R_ops[s2]
        gR_tan = gR - np.real(gR.conj() * R) * R
        R_new = R - eff_lr_op * gR_tan
        self.R_ops[s2] = R_new / np.maximum(np.abs(R_new), 1e-12)

        U = self.U_ops[s1]
        gU_tan = gU - np.real(gU.conj() * U) * U
        U_new = U - eff_lr_op * gU_tan
        self.U_ops[s1] = U_new / np.maximum(np.abs(U_new), 1e-12)

        if not self.freeze_Wc:
            eff_lr_W = self.lr_W * g_plast
            W_bk = self.W_banks[bk]
            W_new = W_bk - eff_lr_W * (gW + self.wd_W * W_bk)
            self.W_banks[bk] = W_new
            if bk == 0:
                self.W = W_new

            c_all = C_bk[:, 0]
            if reward == 1:
                pp = _softmax_probs(o_p[0], c_all, self.boltz_gamma)
                pp[action] -= 1.0
                pm = _softmax_probs(o_m[0], c_all, self.boltz_gamma)
                pm[action] -= 1.0
                g_all = 0.5 * (pp * o_p[0] + pm * o_m[0])
            else:
                g_all = np.zeros(4, dtype=np.complex128)
                g_all[action] = self.neg_scale * 0.5 * (o_p[0] + o_m[0])

            eff_lr_c = self.lr_c * g_plast
            g_tan = g_all - np.real(g_all.conj() * c_all) * c_all
            c_new = c_all - eff_lr_c * g_tan
            C_bk[:, 0] = c_new / np.maximum(np.abs(c_new), 1e-12)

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
        banks_seen = set()
        for f1 in range(4):
            for f2 in range(4):
                s1 = f1_to_slot[f1][0]
                s2 = f2_to_slot[f2][0]
                if self.is_factored(s1, s2):
                    bk = self.get_bank_id(s1, s2)
                    banks_seen.add(bk)
                    _, o, _, _ = self.relax(s1, s2, bank_id=bk)
                    coeffs = np.real(self.mode_targets_banks[bk].conj() @ o)
                    op_action_grid[f1][f2] = int(np.argmax(coeffs))

        bk_main = min(banks_seen) if banks_seen else 0
        F_sample, g_comp_sample, n_plaq_sample = (0.0, 0.0, 0)
        if f1_to_slot[0][0] >= 0 and f2_to_slot[0][0] >= 0:
            F_sample, g_comp_sample, n_plaq_sample = self.compute_plaquette_flatness(
                f1_to_slot[0][0], f2_to_slot[0][0]
            )
        return {
            "n_slots1": self.n_slots1,
            "n_slots2": self.n_slots2,
            "n_banks": len(self.W_banks),
            "world_banks_seen": sorted(banks_seen),
            "world_plaquettes": n_plaq_sample,
            "world_F_comp": round(float(F_sample), 5),
            "world_g_comp": round(float(g_comp_sample), 5),
            "f1_to_slot": f1_to_slot,
            "f2_to_slot": f2_to_slot,
            "pos_ep1_top": self.pos_ep1[:min(self.n_slots1, 12)].tolist(),
            "pos_ep2_top": self.pos_ep2[:min(self.n_slots2, 12)].tolist(),
            "readout_phases": analyze_readout_phases(self.mode_targets_banks[bk_main]),
            "grid_classification": classify_action_grid_4x4(op_action_grid, world),
        }


class PairConsistencyOrganism(Organism):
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
        op_freeze_Wc: bool = False,
        op_router_mode: str = "per_slot",
        op_comp_gate_mode: str = "none",
        op_plasticity_gate_mode: str = "none",
        op_readout_mode: str = "single",
        op_pair_ema_alpha: float = 0.15,
        op_pair_mat_target: float = 10.0,
        op_tau_comp: float = 0.65,
        op_s_comp: float = 0.08,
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
            self.op_organ = PairConsistencyOrgan(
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
                freeze_Wc=op_freeze_Wc,
                router_mode=op_router_mode,
                comp_gate_mode=op_comp_gate_mode,
                plasticity_gate_mode=op_plasticity_gate_mode,
                readout_mode=op_readout_mode,
                pair_ema_alpha=op_pair_ema_alpha,
                pair_mat_target=op_pair_mat_target,
                tau_comp=op_tau_comp,
                s_comp=op_s_comp,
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
                "g_comp": 0.0,
                "F_comp": 0.0,
                "n_plaq": 0,
                "bank_id": -1,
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
            "g_comp": round(float(arb["g_comp"]), 5),
            "F_comp": round(float(arb["F_comp"]), 5),
            "n_plaq": int(arb["n_plaq"]),
            "bank_id": int(arb["bank_id"]),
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
                "g_comp": float(arb["g_comp"]),
                "F_comp": float(arb["F_comp"]),
                "n_plaq": int(arb["n_plaq"]),
                "bank_id": int(arb["bank_id"]),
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
                "g_comp": 0.0,
                "F_comp": 0.0,
                "n_plaq": 0,
                "bank_id": -1,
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
                "g_comp": 0.0,
                "F_comp": 0.0,
                "n_plaq": 0,
                "bank_id": -1,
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
                    "g_comp": round(float(ctx["g_comp"]), 4),
                    "F_comp": round(float(ctx["F_comp"]), 4),
                    "bank_id": int(ctx["bank_id"]),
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
            self.op_organ.ep_update(
                ctx["s1"], ctx["s2"], ctx["x0"], int(action), int(rewarded), k_v1=float(ctx["k_v1"])
            )
            self.op_organ.stats["op_ep_seconds"] += time.perf_counter() - t0
        return action, rewarded


# =============================================================================
# Finite-Difference EP Gradcheck (Single Bank + Multi-Bank Isolation)
# =============================================================================

def run_ep_gradcheck_on_organ(
    org: PairConsistencyOrgan,
    beta: float,
    dt: float,
    free_steps: int,
    nudged_steps: int,
    tol: float,
    eps: float = 1e-5,
    bank_id: int = 0,
) -> dict:
    trials = [(0, 1, 2, 1), (1, 2, 0, 0), (2, 0, 1, 1), (3, 3, 3, 0)]
    active_trials = [t for t in trials if not (t[3] == 0 and org.neg_scale == 0.0)]
    mode_label = "pos_only_gradcheck" if org.neg_scale == 0.0 else "mixed_reward_gradcheck"

    W_orig = org.W_banks[bank_id].copy()
    U_orig = org.U_ops.copy()
    R_orig = org.R_ops.copy()
    C_orig = org.mode_targets_banks[bank_id].copy()

    def total_loss_exact():
        tot = 0.0
        for s1, s2, act, rew in active_trials:
            _, o, _, _ = org.relax(s1, s2, dt=0.06, max_steps=3000, tol=1e-12, bank_id=bank_id)
            c_all = org.mode_targets_banks[bank_id][:, 0]
            u = np.real(np.conj(o[0]) * c_all)
            if rew == 1:
                um = float(np.max(u))
                tot += -float(u[act]) + um + math.log(float(np.sum(np.exp(org.boltz_gamma * (u - um))))) / org.boltz_gamma
            else:
                tot += org.neg_scale * float(u[act])
        return tot

    try:
        gW_ep = np.zeros_like(W_orig)
        gR_ep = np.zeros_like(org.R_ops)
        gU_ep = np.zeros_like(org.U_ops)
        gC_ep = np.zeros_like(C_orig)
        free_res, pos_res, neg_res = [], [], []
        for s1, s2, act, rew in active_trials:
            x2_0, o_0, r0, _ = org.relax(s1, s2, dt=dt, max_steps=free_steps, tol=tol, bank_id=bank_id)
            x2_p, o_p, rp, _ = org.relax(s1, s2, act, rew, +beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol, bank_id=bank_id)
            x2_m, o_m, rm, _ = org.relax(s1, s2, act, rew, -beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol, bank_id=bank_id)
            free_res.append(float(r0))
            pos_res.append(float(rp))
            neg_res.append(float(rm))
            denom = 2.0 * beta
            dx2 = x2_p - x2_m
            gW_ep += -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
            gR_ep[s2] += -(org.K2 / denom) * dx2 * org.U_ops[s1].conj()
            gU_ep[s1] += -(org.K2 / denom) * dx2 * org.R_ops[s2].conj()
            c_all = org.mode_targets_banks[bank_id][:, 0]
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
        gC_tan = gC_ep - np.real(gC_ep.conj() * C_orig) * C_orig

        ep_vec, fd_vec = [], []
        ep_c_vec, fd_c_vec = [], []
        for k in range(org.n_out):
            for j in range(org.n_ch):
                for part in (1.0, 1j):
                    org.W_banks[bank_id] = W_orig.copy()
                    org.W_banks[bank_id][k, j] = W_orig[k, j] + eps * part
                    lp = total_loss_exact()
                    org.W_banks[bank_id][k, j] = W_orig[k, j] - eps * part
                    lm = total_loss_exact()
                    org.W_banks[bank_id] = W_orig.copy()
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
            org.mode_targets_banks[bank_id] = C_orig.copy()
            org.mode_targets_banks[bank_id][act, 0] = C_orig[act, 0] * np.exp(1j * eps)
            lp = total_loss_exact()
            org.mode_targets_banks[bank_id][act, 0] = C_orig[act, 0] * np.exp(-1j * eps)
            lm = total_loss_exact()
            org.mode_targets_banks[bank_id] = C_orig.copy()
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
            "bank_id": int(bank_id),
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
            "sigma_max_W": float(np.linalg.svd(W_orig, compute_uv=False)[0]),
        }
    finally:
        org.W_banks[bank_id] = W_orig
        org.mode_targets_banks[bank_id] = C_orig
        if bank_id == 0:
            org.W = org.W_banks[0]
            org.mode_targets = org.mode_targets_banks[0]
        org.U_ops = U_orig
        org.R_ops = R_orig


def verify_ep_gradcheck(boltz_gamma: float = 0.50, neg_scale: float = 0.0, check_bank1: bool = False) -> dict:
    w = make_factor_world(101, "G2", width=64)
    org = PairConsistencyOrgan(
        w.action_codes, width=64, rng=np.random.default_rng(20261126),
        n_ch=1, n_out=1, boltz_gamma=boltz_gamma, neg_scale=neg_scale,
        readout_mode="cluster_multi" if check_bank1 else "single",
    )
    bk = 0
    if check_bank1:
        bk = org._allocate_new_bank()
    ideal = run_ep_gradcheck_on_organ(org, beta=1e-3, dt=0.06, free_steps=3000, nudged_steps=2000, tol=1e-12, bank_id=bk)
    actual = run_ep_gradcheck_on_organ(org, beta=0.05, dt=0.11, free_steps=250, nudged_steps=250, tol=1e-6, bank_id=bk)
    out = {
        "gradcheck_mode": ideal["gradcheck_mode"],
        "bank_id": int(bk),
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
    if check_bank1:
        # Also verify exact zero cross-bank leakage on bank 0 when bank 1 updates!
        W0_before = org.W_banks[0].copy()
        C0_before = org.mode_targets_banks[0].copy()
        # Wire slots (0, 1) into bank 1 via a synthetic closed plaquette in slots (0,1) x (0,1)
        for u in (0, 1):
            for v in (0, 1):
                org.cooccur[(u, v)] = org.min_partner_count
                org._strong_adj1.setdefault(u, set()).add(v)
                org._strong_adj2.setdefault(v, set()).add(u)
        org._slot_bank1[0] = bk
        org._slot_bank1[1] = bk
        org._slot_bank2[0] = bk
        org._slot_bank2[1] = bk
        org._graph_dirty = True
        org._ensure_graph_cache()
        x2_0, o_0, _, _ = org.relax(0, 1, bank_id=bk)
        org.ep_update(0, 1, (x2_0, o_0), action=2, reward=1, k_v1=0.3)
        zero_leak = bool(np.array_equal(W0_before, org.W_banks[0]) and np.array_equal(C0_before, org.mode_targets_banks[0]))
        out["bank0_zero_cross_leakage_verified"] = zero_leak
        out["pass"] = bool(out["pass"] and zero_leak)
    return out
