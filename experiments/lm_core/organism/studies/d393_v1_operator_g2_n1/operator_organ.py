"""
Promotion Packet 4b (`v1_operator_g2_n1`): Output-Relabel & Learned-Readout-Phase Falsifier,
Op-Branch Bit-Identity (N4), Direct Counterfactuals & J_mouth Sweep (S1/S2), and Trained-Module
False-Trigger Audit (S9).
=============================================================================================

STRICT ISOLATION & EPISTEMIC HONESTY:
  - Lives strictly inside `/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/`.
  - Imports `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism`
    strictly READ-ONLY (zero edits, zero bytecode, isolated Numba cache).
  - Never modifies `/Users/parzival/workspace/foundation-scratch/v1_operator_g2_v2/` or any git repo.
  - Architecture disclosure (honest scope):
      * Hybrid of a symbolic half-sensory slot router (hard-coded sensory half-split
        S_1 = [0:W/2], S_2 = [W/2:W] matching `worlds.make_factor_world`, argmax cosine
        matching, integer co-occurrence gating) and an EP-trained 2-layer complex U(1)
        energy module (damped saturating complex nodes, mu = -0.35, g = -1.0, omega = 0).
      * Fixed readout mode (`learn_readout_phases=False`, `readout_loss="mse"`):
        mode targets fixed at c_a = exp(i a pi/2) (identical to v2; carries Opus N1 output-order prior).
      * Learned readout phase mode (`learn_readout_phases=True`, `readout_loss="boltzmann"`):
        4 readout phases c_a = exp(i theta_a) initialized i.i.d. Uniform(-pi, pi) (ZERO
        output-order prior; 100% S_4 permutation-equivariant across action labels {0, 1, 2, 3})
        and adapted strictly by local reward-gated two-phase symmetric EP on the local Boltzmann
        readout free energy L_+(o; c, a) = -Re(o* c_a) + (1/gamma) log sum_b exp(gamma Re(o* c_b))
        on reward == 1, and L_-(o; c_a) = +alpha Re(o* c_a) on reward == 0.
      * Genuine one-way additive current injection I_op into v1's real mouth oscillators via
        `dynamics._run(..., extra_drive=..., extra_mouth=...)` with explicit `extra_drive[self.body.mouth]`
        indexing and strict `body.mouth == slice(body.width, 2 * body.width)` assertion (Opus N4).
      * Strict binary reward only (`reward in {0, 1}`). Zero target leakage.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import sys
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1"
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
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import dynamics  # noqa: E402
from lm_core.organism.body import DT, read_mouth  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from lm_core.organism.worlds import World1, make_factor_world  # noqa: E402

# Fixed non-affine output relabeling from Opus 5.5 N1: pi = [0, 2, 1, 3]
G2_PERM = (0, 2, 1, 3)


# =============================================================================
# Config, Provenance & Rule-Variant World Helpers
# =============================================================================

def code_sha256(path: str | None = None) -> str:
    p = __file__ if path is None else path
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load_fcxp0ksl_gate_config() -> dict:
    """Load exact standing FCXP0KSL_R64_W64 Gate config from d1244/gate_l (11.263)."""
    ref_path = os.path.join(RUNS_ROOT, "d1244", "gate_l", "FCXP0KSL_R64_W64_life_101.json")
    return dict(json.load(open(ref_path))["config"])


def make_canonical_factor_rule_world(seed: int, rule_kind: str = "G2", width: int = 64) -> World1:
    """
    Build the EXACT canonical `make_factor_world(seed, "G2", width=width)` cue patterns,
    action codes, and 10-train / 6-held-out split, swapping ONLY the 4x4 rule table:
      - "G2"          : (f1 + f2) mod 4
      - "G2_perm"     : pi((f1 + f2) mod 4) with non-affine pi = [0, 2, 1, 3] (Opus N1)
      - "xor"         : f1 XOR f2 (Z_2 x Z_2)
      - "random_table": balanced random permutation of 4 copies of {0,1,2,3} (leak detector)
    """
    w = make_factor_world(seed, "G2", width=width)
    if rule_kind == "G2":
        return w
    elif rule_kind == "G2_perm":
        rule = {4 * f1 + f2: int(G2_PERM[(f1 + f2) % 4]) for f1 in range(4) for f2 in range(4)}
        return replace(w, rule=rule)
    elif rule_kind == "xor":
        rule = {4 * f1 + f2: int(f1 ^ f2) for f1 in range(4) for f2 in range(4)}
        return replace(w, rule=rule)
    elif rule_kind == "random_table":
        rng = np.random.default_rng([20261125, 99, int(seed)])
        vals = rng.permutation(np.array([i % 4 for i in range(16)], dtype=np.int64))
        rule = {c: int(vals[c]) for c in range(16)}
        return replace(w, rule=rule)
    else:
        raise ValueError(f"Unknown rule_kind: {rule_kind!r}")


def organism_digest(org: Organism) -> dict:
    """Exact SHA-256 hashes of every mutable array and counter in a v1 Organism."""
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
# 2-Layer Complex U(1) Damped Saturating Energy Module (RK2 Gradient Flow)
# =============================================================================

@njit(cache=True)
def _relax_2layer_u1_mse(drive, W, mu, g, x2_init, o_init, cc, b_pos, b_neg, dt, max_steps, tol):
    """
    RK2 gradient-flow relaxation with MSE positive nudge (v2 exact):
        reward == 1: L_+(o; c_a) = +0.5 ||o - c_a||^2   ->  grad_o L_+ = (o - c_a)
        reward == 0: L_-(o; c_a) = +alpha Re<o, c_a>    ->  grad_o L_- = +alpha c_a
    """
    n_ch = x2_init.shape[0]
    n_out = o_init.shape[0]
    x2 = x2_init.copy()
    o = o_init.copy()
    d2 = np.empty(n_ch, dtype=np.complex128)
    do = np.empty(n_out, dtype=np.complex128)
    mx2 = np.empty(n_ch, dtype=np.complex128)
    mo = np.empty(n_out, dtype=np.complex128)
    hdt = 0.5 * dt
    last_max_r = 0.0
    steps_used = 0

    for step in range(max_steps):
        max_r = 0.0
        for j in range(n_ch):
            acc = 0.0 + 0.0j
            for a in range(n_out):
                acc += np.conj(W[a, j]) * o[a]
            xr = x2[j].real
            xi = x2[j].imag
            v = (mu + g * (xr * xr + xi * xi)) * x2[j] + drive[j] + acc
            d2[j] = v
            av = abs(v)
            if av > max_r:
                max_r = av
        for a in range(n_out):
            acc = 0.0 + 0.0j
            for j in range(n_ch):
                acc += W[a, j] * x2[j]
            or_ = o[a].real
            oi_ = o[a].imag
            v = (mu + g * (or_ * or_ + oi_ * oi_)) * o[a] + acc
            if b_pos != 0.0:
                v -= b_pos * (o[a] - cc[a])
            elif b_neg != 0.0:
                v -= b_neg * cc[a]
            do[a] = v
            av = abs(v)
            if av > max_r:
                max_r = av
        last_max_r = max_r
        if max_r < tol:
            steps_used = step
            return x2, o, last_max_r, steps_used
        for j in range(n_ch):
            mx2[j] = x2[j] + hdt * d2[j]
        for a in range(n_out):
            mo[a] = o[a] + hdt * do[a]
        for j in range(n_ch):
            acc = 0.0 + 0.0j
            for a in range(n_out):
                acc += np.conj(W[a, j]) * mo[a]
            xr = mx2[j].real
            xi = mx2[j].imag
            x2[j] += dt * ((mu + g * (xr * xr + xi * xi)) * mx2[j] + drive[j] + acc)
        for a in range(n_out):
            acc = 0.0 + 0.0j
            for j in range(n_ch):
                acc += W[a, j] * mx2[j]
            or_ = mo[a].real
            oi_ = mo[a].imag
            v = (mu + g * (or_ * or_ + oi_ * oi_)) * mo[a] + acc
            if b_pos != 0.0:
                v -= b_pos * (mo[a] - cc[a])
            elif b_neg != 0.0:
                v -= b_neg * cc[a]
            o[a] += dt * v
        steps_used = step + 1

    max_r = 0.0
    for j in range(n_ch):
        acc = 0.0 + 0.0j
        for a in range(n_out):
            acc += np.conj(W[a, j]) * o[a]
        xr = x2[j].real
        xi = x2[j].imag
        av = abs((mu + g * (xr * xr + xi * xi)) * x2[j] + drive[j] + acc)
        if av > max_r:
            max_r = av
    for a in range(n_out):
        acc = 0.0 + 0.0j
        for j in range(n_ch):
            acc += W[a, j] * x2[j]
        or_ = o[a].real
        oi_ = o[a].imag
        v = (mu + g * (or_ * or_ + oi_ * oi_)) * o[a] + acc
        if b_pos != 0.0:
            v -= b_pos * (o[a] - cc[a])
        elif b_neg != 0.0:
            v -= b_neg * cc[a]
        av = abs(v)
        if av > max_r:
            max_r = av
    return x2, o, max_r, steps_used


@njit(cache=True)
def _relax_2layer_u1_boltz(drive, W, mu, g, x2_init, o_init, mode_c, act, b_pos, b_neg, gamma, dt, max_steps, tol):
    """
    RK2 gradient-flow relaxation with local Boltzmann readout free energy (n_out == 1):
        reward == 1: L_+(o; c, a) = -Re(o* c_a) + (1/gamma) log sum_{b=0}^3 exp(gamma Re(o* c_b))
                     -> grad_o L_+ = sum_b (p_b(o) - delta_{ba}) c_b
        reward == 0: L_-(o; c_a) = +alpha Re(o* c_a)
                     -> grad_o L_- = +alpha c_a
    100% S_4 permutation-equivariant across action labels {0, 1, 2, 3}; eliminates trivial
    all-phases-collapse mode without any hardcoded pairwise barrier or output-order prior.
    """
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

    # Exact final residual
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


def _softmax_probs(o_scalar: complex, mode_c: np.ndarray, gamma: float) -> np.ndarray:
    u = np.real(np.conj(o_scalar) * mode_c)
    u = gamma * (u - float(np.max(u)))
    e = np.exp(u)
    return e / float(np.sum(e))


# =============================================================================
# Readout-Phase Geometry & XOR Action-Grid Classifiers (Opus N1 & N2)
# =============================================================================

def analyze_readout_phases(mode_targets: np.ndarray) -> dict:
    """
    Analyze the 4 readout phasors c_a = exp(i theta_a) on S^1 (n_out == 1).
    Reports exact angles, cyclic order around S^1, angular gaps, and whether the dihedral
    cyclic order matches G2 ([0,1,2,3]) or G2_perm ([0,2,1,3]).
    """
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
        "magnitudes": [round(float(abs(x)), 4) for x in c],
        "cyclic_order": order,
        "dihedral_canonical_order": canon,
        "matches_g2_cyclic_order": bool(canon == [0, 1, 2, 3]),
        "matches_g2_perm_cyclic_order": bool(canon == [0, 2, 1, 3]),
        "angular_gaps_deg": [round(float(g), 2) for g in gaps_deg],
        "min_gap_deg": round(float(np.min(gaps_deg)), 2),
        "max_gap_deg": round(float(np.max(gaps_deg)), 2),
        "first_harmonic_mag": round(float(abs(np.sum(c))), 5),
        "second_harmonic_mag": round(float(abs(np.sum(c ** 2))), 5),
    }


def classify_action_grid_4x4(grid: list[list[int]], world: World1) -> dict:
    """
    Opus 5.5 N2 classifier for any logged 4x4 `op_action_grid_4x4`.
    """
    arr = np.asarray(grid, dtype=int)
    valid = bool(np.all((arr >= 0) & (arr < 4)))
    if not valid:
        return {"valid": False, "category": "incomplete_unfactored"}

    def is_z4_add(M: np.ndarray) -> bool:
        g = M[:, 0]
        h = (M[0, :] - M[0, 0]) % 4
        return bool(np.all((g[:, None] + h[None, :]) % 4 == M))

    def is_z2x2_add(M: np.ndarray) -> bool:
        g = M[:, 0]
        h = M[0, :] ^ M[0, 0]
        return bool(np.all((g[:, None] ^ h[None, :]) == M))

    exact_z4_fixed = is_z4_add(arr)
    exact_z2x2_fixed = is_z2x2_add(arr)

    z4_perm = None
    z2x2_perm = None
    for perm in itertools.permutations(range(4)):
        inv = np.empty(4, dtype=int)
        for idx, val in enumerate(perm):
            inv[val] = idx
        relab = inv[arr]
        if z4_perm is None and is_z4_add(relab):
            z4_perm = list(perm)
        if z2x2_perm is None and is_z2x2_add(relab):
            z2x2_perm = list(perm)
        if z4_perm is not None and z2x2_perm is not None:
            break

    train_cues = set(world.cues("train"))
    test_cues = set(world.cues("test"))
    train_hits = 0
    test_hits = 0
    test_err_mod4 = {"pm1": 0, "pm2": 0}
    test_err_xor_bits = {"bit0_only": 0, "bit1_only": 0, "both_bits": 0}
    for f1 in range(4):
        for f2 in range(4):
            c = 4 * f1 + f2
            pred = int(arr[f1, f2])
            true_y = int(world.rule[c])
            if c in train_cues:
                train_hits += int(pred == true_y)
            else:
                if pred == true_y:
                    test_hits += 1
                else:
                    d4 = (pred - true_y) % 4
                    if d4 == 2:
                        test_err_mod4["pm2"] += 1
                    else:
                        test_err_mod4["pm1"] += 1
                    xb = pred ^ true_y
                    if xb == 1:
                        test_err_xor_bits["bit0_only"] += 1
                    elif xb == 2:
                        test_err_xor_bits["bit1_only"] += 1
                    else:
                        test_err_xor_bits["both_bits"] += 1

    exact_rule_match = (train_hits == len(train_cues) and test_hits == len(test_cues))
    exact_test_match = (test_hits == len(test_cues))
    n_distinct_actions = int(len(set(arr.ravel().tolist())))
    n_distinct_rows = int(len({tuple(row.tolist()) for row in arr}))
    n_distinct_cols = int(len({tuple(arr[:, j].tolist()) for j in range(4)}))

    if exact_rule_match:
        category = "exact_rule_match"
    elif exact_z4_fixed:
        category = "exact_z4_additive_fixed_order"
    elif z4_perm is not None:
        category = "exact_z4_additive_permuted_order"
    elif exact_z2x2_fixed or z2x2_perm is not None:
        category = "exact_z2x2_additive_other"
    else:
        category = "non_additive_other"

    return {
        "valid": True,
        "category": category,
        "exact_rule_match": exact_rule_match,
        "exact_test_match": exact_test_match,
        "train_cell_hits": f"{train_hits}/{len(train_cues)}",
        "test_cell_hits": f"{test_hits}/{len(test_cues)}",
        "train_hits_int": train_hits,
        "test_hits_int": test_hits,
        "exact_z4_additive_fixed": exact_z4_fixed,
        "exact_z4_additive_any_perm": z4_perm is not None,
        "z4_perm": z4_perm,
        "exact_z2x2_additive_fixed": exact_z2x2_fixed,
        "exact_z2x2_additive_any_perm": z2x2_perm is not None,
        "n_distinct_actions": n_distinct_actions,
        "n_distinct_rows": n_distinct_rows,
        "n_distinct_cols": n_distinct_cols,
        "test_err_mod4": test_err_mod4,
        "test_err_xor_bits": test_err_xor_bits,
    }


# =============================================================================
# Hybrid Symbolic Half-Slot Router + EP-Trained Complex U(1) Energy Module
# =============================================================================

class OperatorBondOrgan:
    """
    Hybrid symbolic half-slot router + EP-trained 2-layer complex U(1) energy module.
    """

    def __init__(
        self,
        action_codes: np.ndarray,
        width: int,
        rng: np.random.Generator,
        n_ch: int = 2,
        n_out: int = 1,
        max_slots: int = 32,
        half_bar: float = 0.52,
        min_partner_count: int = 3,
        K2: float = 1.0,
        mu: float = -0.35,
        g: float = -1.0,
        beta: float = 0.05,
        lr_op: float = 0.35,
        lr_W: float = 0.06,
        wd_W: float = 0.08,
        neg_scale: float = 1.0 / 3.0,
        key_rate: float = 0.02,
        dt: float = 0.11,
        relax_steps: int = 250,
        ep_steps: int = 250,
        relax_tol: float = 1e-6,
        J_mouth: float = 1.6,
        J_damp: float = 0.0,
        freeze_weights: bool = False,
        learn_readout_phases: bool = False,
        readout_mode: str = "fixed",
        readout_loss: str = "mse",
        boltz_gamma: float = 3.0,
        lr_c: float = 0.15,
        wd_c: float = 0.12,
        init_c_scale: float = 0.10,
        c_cap: float = 1.2,
    ):
        self.width = int(width)
        self.half = self.width // 2
        self.n_ch = int(n_ch)
        self.n_out = int(n_out)
        self.max_slots = int(max_slots)
        self.half_bar = float(half_bar)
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
        self.J_damp = float(J_damp)
        self.freeze_weights = bool(freeze_weights)
        self.learn_readout_phases = bool(learn_readout_phases)
        if self.learn_readout_phases and readout_mode == "fixed":
            readout_mode = "circle"
        self.readout_mode = str(readout_mode)
        self.readout_loss = str(readout_loss)
        self.boltz_gamma = float(boltz_gamma)
        self.lr_c = float(lr_c)
        self.wd_c = float(wd_c)
        self.init_c_scale = float(init_c_scale)
        self.c_cap = float(c_cap)
        self.rng = rng

        if self.readout_mode not in ("fixed", "circle", "complex_disk"):
            raise ValueError(f"Unknown readout_mode: {self.readout_mode!r}")
        if self.readout_loss not in ("mse", "boltzmann"):
            raise ValueError(f"Unknown readout_loss: {self.readout_loss!r}")
        if (self.learn_readout_phases or self.readout_loss == "boltzmann") and self.n_out != 1:
            raise ValueError("learn_readout_phases and boltzmann readout_loss require n_out == 1.")

        self.action_codes = np.asarray(action_codes, dtype=np.float64)
        self.action_phasors = np.exp(1j * self.action_codes)
        self._action_proj = np.stack(
            [np.outer(p, p.conj()) / float(self.width) for p in self.action_phasors], axis=0
        )

        self._zero_cc = np.zeros(self.n_out, dtype=np.complex128)
        self._zero_x2 = np.zeros(self.n_ch, dtype=np.complex128)
        self._zero_o = np.zeros(self.n_out, dtype=np.complex128)

        # Two half-sensory Hebbian key banks (fixed sensory half split [0:W/2], [W/2:W])
        self.keys1 = np.zeros((self.max_slots, self.half), dtype=np.complex128)
        self.keys2 = np.zeros((self.max_slots, self.half), dtype=np.complex128)
        self.counts1 = np.zeros(self.max_slots, dtype=np.int64)
        self.counts2 = np.zeros(self.max_slots, dtype=np.int64)
        self.n_slots1 = 0
        self.n_slots2 = 0
        self.cooccur = np.zeros((self.max_slots, self.max_slots), dtype=np.int64)

        # Complex U(1) operator twists U^(s1), R^(s2) in (S^1)^{n_ch}
        self.U_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
        self.R_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))

        # Complex readout coupling W: (n_out, n_ch)
        scale_W = 0.30 / np.sqrt(float(self.n_ch))
        self.W = scale_W * (
            self.rng.standard_normal((self.n_out, self.n_ch))
            + 1j * self.rng.standard_normal((self.n_out, self.n_ch))
        )

        # Readout phases drawn AFTER U, R, W so U, R, W are identical at birth when n_ch matches
        a = np.arange(4, dtype=np.float64)
        if self.learn_readout_phases:
            # ZERO output-order prior: 4 i.i.d. uniform phases on S^1 (unit circle or small complex disk)!
            self.init_mode_angles = self.rng.uniform(-np.pi, np.pi, size=4)
            scale0 = self.init_c_scale if self.readout_mode == "complex_disk" else 1.0
            self.mode_targets = (scale0 * np.exp(1j * self.init_mode_angles))[:, None]
        else:
            self.init_mode_angles = 0.5 * np.pi * a
            if self.n_out == 1:
                self.mode_targets = np.exp(1j * self.init_mode_angles)[:, None]
            elif self.n_out == 2:
                self.mode_targets = np.stack(
                    [np.exp(1j * 0.5 * np.pi * a), np.exp(-1j * 0.5 * np.pi * a)], axis=1
                )
            else:
                j = np.arange(self.n_out, dtype=np.float64)
                self.mode_targets = np.exp(1j * 0.5 * np.pi * np.outer(a, j))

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
        }

    def config_dict(self) -> dict:
        return {
            "width": self.width,
            "n_ch": self.n_ch,
            "n_out": self.n_out,
            "max_slots": self.max_slots,
            "half_bar": self.half_bar,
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
            "J_damp": self.J_damp,
            "freeze_weights": self.freeze_weights,
            "learn_readout_phases": self.learn_readout_phases,
            "readout_mode": self.readout_mode,
            "readout_loss": self.readout_loss,
            "boltz_gamma": self.boltz_gamma,
            "lr_c": self.lr_c,
            "wd_c": self.wd_c,
            "init_c_scale": self.init_c_scale,
            "c_cap": self.c_cap,
        }

    def parameter_counts(self) -> dict:
        active_U = self.n_slots1 * self.n_ch
        active_R = self.n_slots2 * self.n_ch
        w_params = 2 * self.n_out * self.n_ch
        c_params = (8 if self.readout_mode == "complex_disk" else 4) if self.learn_readout_phases else 0
        active_keys = 2 * (self.n_slots1 + self.n_slots2) * self.half
        return {
            "n_ch": self.n_ch,
            "n_out": self.n_out,
            "n_slots1": self.n_slots1,
            "n_slots2": self.n_slots2,
            "active_op_angles": active_U + active_R,
            "W_real_params": w_params,
            "readout_phase_params": c_params,
            "active_transport_params": active_U + active_R + w_params + c_params,
            "active_half_key_params": active_keys,
            "max_allocated_transport_params": 2 * self.max_slots * self.n_ch + w_params + c_params,
        }

    def _match_half(self, z_half: np.ndarray, m_half: np.ndarray, keys: np.ndarray, n_active: int):
        if n_active == 0 or not np.any(m_half):
            return -1, 0.0
        best, best_sc = -1, 0.0
        for s in range(n_active):
            both = m_half & (np.abs(keys[s]) > 1e-6)
            if int(np.sum(both)) < 4:
                continue
            kv = keys[s, both]
            zv = z_half[both]
            denom = float(np.linalg.norm(kv) * np.linalg.norm(zv))
            sc = float(abs(np.vdot(kv, zv))) / denom if denom > 1e-12 else 0.0
            if sc > best_sc:
                best_sc = sc
                best = s
        return best, best_sc

    def _update_half_bank(self, z, m_mask, keys, counts, n_slots, learn: bool):
        s, sc = self._match_half(z, m_mask, keys, n_slots)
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
            else:
                s = -1
        else:
            if sc < self.half_bar:
                s = -1
        return s, sc, n_slots

    def sense_halves(self, cue: np.ndarray, mask: np.ndarray, learn: bool):
        cue = np.asarray(cue, dtype=np.float64).ravel()
        mask = np.asarray(mask, dtype=bool).ravel()
        m1, m2 = mask[:self.half], mask[self.half:]
        z1 = np.where(m1, np.exp(1j * cue[:self.half]), 0.0 + 0.0j)
        z2 = np.where(m2, np.exp(1j * cue[self.half:]), 0.0 + 0.0j)
        s1, sc1, self.n_slots1 = self._update_half_bank(z1, m1, self.keys1, self.counts1, self.n_slots1, learn)
        s2, sc2, self.n_slots2 = self._update_half_bank(z2, m2, self.keys2, self.counts2, self.n_slots2, learn)
        if learn and s1 >= 0 and s2 >= 0:
            self.cooccur[s1, s2] += 1
        return s1, s2, sc1, sc2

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
        if self.readout_loss == "boltzmann":
            mode_c = np.ascontiguousarray(self.mode_targets[:, 0])
            return _relax_2layer_u1_boltz(
                drive, self.W, self.mu, self.g, x2_0, o_0, mode_c, act_idx,
                b_pos, b_neg, self.boltz_gamma, dt_, steps_, tol_,
            )
        cc = self.mode_targets[act_idx] if (beta != 0.0 and action is not None) else self._zero_cc
        return _relax_2layer_u1_mse(drive, self.W, self.mu, self.g, x2_0, o_0, cc, b_pos, b_neg, dt_, steps_, tol_)

    def mouth_coupling_fields(self, o: np.ndarray) -> tuple[np.ndarray, np.ndarray | None, np.ndarray]:
        coeffs = np.real(self.mode_targets.conj() @ o) / float(self.n_out)
        pos = np.maximum(coeffs, 0.0)
        I_op = self.J_mouth * (pos @ self.action_phasors)
        M_op = None
        if self.J_damp > 0.0:
            neg = np.maximum(-coeffs, 0.0)
            if float(np.sum(neg)) > 1e-12:
                M_op = -self.J_damp * np.tensordot(neg, self._action_proj, axes=([0], [0]))
        return I_op, M_op, coeffs

    def ep_update(self, s1: int, s2: int, x0: tuple[np.ndarray, np.ndarray], action: int, reward: int):
        """Strict binary reward-only local two-phase symmetric EP update."""
        if self.freeze_weights:
            self.stats["ep_zero_write_skips"] += 1
            return

        if reward == 0 and self.neg_scale == 0.0:
            self.stats["ep_zero_write_skips"] += 1
            return

        self.stats["ep_updates"] += 1
        if reward == 1:
            self.stats["ep_pos_updates"] += 1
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

        if self.learn_readout_phases:
            c_all = self.mode_targets[:, 0]
            if self.readout_loss == "boltzmann":
                if reward == 1:
                    pp = _softmax_probs(o_p[0], c_all, self.boltz_gamma)
                    pp[action] -= 1.0
                    pm = _softmax_probs(o_m[0], c_all, self.boltz_gamma)
                    pm[action] -= 1.0
                    g_all = 0.5 * (pp * o_p[0] + pm * o_m[0])
                else:
                    g_all = np.zeros(4, dtype=np.complex128)
                    g_all[action] = self.neg_scale * 0.5 * (o_p[0] + o_m[0])
            else:
                o_bar = 0.5 * (o_p[0] + o_m[0])
                g_all = np.zeros(4, dtype=np.complex128)
                g_all[action] = (c_all[action] - o_bar) if reward == 1 else (self.neg_scale * o_bar)

            if self.readout_mode == "complex_disk":
                c_new = c_all - self.lr_c * (g_all + self.wd_c * c_all)
                mag = np.abs(c_new)
                c_new = np.where(mag > self.c_cap, c_new * (self.c_cap / np.maximum(mag, 1e-12)), c_new)
                self.mode_targets[:, 0] = c_new
            else:
                g_tan = g_all - np.real(g_all.conj() * c_all) * c_all
                c_new = c_all - self.lr_c * g_tan
                self.mode_targets[:, 0] = c_new / np.maximum(np.abs(c_new), 1e-12)

    def inspect_learned_tables(self, world: World1) -> dict:
        full_mask = np.ones(self.width, dtype=bool)
        f1_to_slot = {}
        f2_to_slot = {}
        for f1 in range(4):
            z1 = np.exp(1j * world.cue_codes[4 * f1, :self.half])
            s1, sc1 = self._match_half(z1, full_mask[:self.half], self.keys1, self.n_slots1)
            f1_to_slot[f1] = (int(s1), round(float(sc1), 4))
        for f2 in range(4):
            z2 = np.exp(1j * world.cue_codes[f2, self.half:])
            s2, sc2 = self._match_half(z2, full_mask[self.half:], self.keys2, self.n_slots2)
            f2_to_slot[f2] = (int(s2), round(float(sc2), 4))

        u_angles = np.round(np.angle(self.U_ops[:self.n_slots1]), 4).tolist()
        r_angles = np.round(np.angle(self.R_ops[:self.n_slots2]), 4).tolist()

        u_by_f1 = []
        for f1 in range(4):
            s1 = f1_to_slot[f1][0]
            u_by_f1.append(np.round(np.angle(self.U_ops[s1]), 4).tolist() if s1 >= 0 else None)
        r_by_f2 = []
        for f2 in range(4):
            s2 = f2_to_slot[f2][0]
            r_by_f2.append(np.round(np.angle(self.R_ops[s2]), 4).tolist() if s2 >= 0 else None)

        op_action_grid = [[-1] * 4 for _ in range(4)]
        op_margin_grid = [[0.0] * 4 for _ in range(4)]
        for f1 in range(4):
            for f2 in range(4):
                s1 = f1_to_slot[f1][0]
                s2 = f2_to_slot[f2][0]
                if self.is_factored(s1, s2):
                    _, o, _, _ = self.relax(s1, s2)
                    coeffs = np.real(self.mode_targets.conj() @ o) / float(self.n_out)
                    order = np.argsort(coeffs)
                    op_action_grid[f1][f2] = int(order[-1])
                    op_margin_grid[f1][f2] = round(float(coeffs[order[-1]] - coeffs[order[-2]]), 4)

        init_phase_info = analyze_readout_phases(np.exp(1j * self.init_mode_angles)[:, None]) if self.n_out == 1 else None
        readout_phase_info = analyze_readout_phases(self.mode_targets) if self.n_out == 1 else None
        grid_class = classify_action_grid_4x4(op_action_grid, world)

        return {
            "n_slots1": self.n_slots1,
            "n_slots2": self.n_slots2,
            "f1_to_slot": f1_to_slot,
            "f2_to_slot": f2_to_slot,
            "U_angles_by_slot": u_angles,
            "R_angles_by_slot": r_angles,
            "U_angles_by_f1": u_by_f1,
            "R_angles_by_f2": r_by_f2,
            "sigma_max_W": round(float(np.linalg.svd(self.W, compute_uv=False)[0]), 5),
            "init_readout_phases": init_phase_info,
            "readout_phases": readout_phase_info,
            "op_action_grid_4x4": op_action_grid,
            "op_margin_grid_4x4": op_margin_grid,
            "grid_classification": grid_class,
        }


# =============================================================================
# Opt-In Scratch Subclass of Real v1 Organism with Genuine Additive Mouth Coupling
# =============================================================================

class OperatorOrganism(Organism):
    """
    Opt-in subclass of real v1 `Organism` coupling `OperatorBondOrgan` ADDITIVELY into
    v1's real 64-unit mouth oscillators during v1's actual 800-step recall dynamics.
    """

    def __init__(
        self,
        action_codes,
        seed=None,
        tag=0,
        *,
        operator_organ: bool = False,
        op_n_ch: int = 2,
        op_n_out: int = 1,
        op_max_slots: int = 32,
        op_half_bar: float = 0.52,
        op_min_partner_count: int = 3,
        op_lr_op: float = 0.35,
        op_lr_W: float = 0.06,
        op_wd_W: float = 0.08,
        op_neg_scale: float = 1.0 / 3.0,
        op_beta: float = 0.05,
        op_key_rate: float = 0.02,
        op_dt: float = 0.11,
        op_relax_steps: int = 250,
        op_ep_steps: int = 250,
        op_relax_tol: float = 1e-6,
        op_J_mouth: float = 1.6,
        op_J_damp: float = 0.0,
        op_freeze_weights: bool = False,
        op_learn_readout_phases: bool = False,
        op_readout_mode: str = "fixed",
        op_readout_loss: str = "mse",
        op_boltz_gamma: float = 3.0,
        op_lr_c: float = 0.15,
        op_wd_c: float = 0.12,
        op_init_c_scale: float = 0.10,
        op_c_cap: float = 1.2,
        op_force_zero_current: bool = False,
        **kwargs,
    ):
        super().__init__(action_codes, seed=seed, tag=tag, **kwargs)
        assert self.body.mouth == slice(self.body.width, 2 * self.body.width), (
            f"Unexpected body.mouth layout: {self.body.mouth} vs width={self.body.width}"
        )
        assert self.body.first_hidden == 2 * self.body.width, (
            f"Unexpected body.first_hidden={self.body.first_hidden} vs 2*width={2 * self.body.width}"
        )
        self.operator_organ = bool(operator_organ)
        self.op_force_zero_current = bool(op_force_zero_current)
        self._force_op_off = False
        self._last_op_ctx = None
        self._pending_op_recall = None
        self._eval_trace = None
        self._op_clamped_branch_calls = 0
        if self.operator_organ:
            op_rng = np.random.default_rng([0 if seed is None else int(seed), 7777, int(tag)])
            self.op_organ = OperatorBondOrgan(
                action_codes=action_codes,
                width=self.body.width,
                rng=op_rng,
                n_ch=op_n_ch,
                n_out=op_n_out,
                max_slots=op_max_slots,
                half_bar=op_half_bar,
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
                J_damp=op_J_damp,
                freeze_weights=op_freeze_weights,
                learn_readout_phases=op_learn_readout_phases,
                readout_mode=op_readout_mode,
                readout_loss=op_readout_loss,
                boltz_gamma=op_boltz_gamma,
                lr_c=op_lr_c,
                wd_c=op_wd_c,
                init_c_scale=op_init_c_scale,
                c_cap=op_c_cap,
            )
        else:
            self.op_organ = None

    def _run_substrate_with_op(
        self,
        steps: int,
        cue,
        mask,
        target,
        nudge,
        excitability_offset,
        rng,
        record_every: int,
        extra_drive: np.ndarray,
        extra_mouth: np.ndarray | None,
    ) -> np.ndarray:
        self.substrate.elapsed += steps * DT
        out = dynamics._run(
            self.substrate,
            steps,
            cue,
            mask,
            target,
            nudge,
            excitability_offset,
            rng,
            record_every,
            None,
            extra_drive=extra_drive,
            extra_mouth=extra_mouth,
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
        extra_drive, extra_mouth = self._pending_op_recall
        self._pending_op_recall = None

        quench = self.search_quench.copy()
        t = self.timing
        window = t.recall
        clock = getattr(self, "_window_clock", None)
        head, recorded = (self._clocked(clock) if clock else None) or (window - t.record, t.record)
        self._run_substrate_with_op(
            head, cue, mask, target, nudge, quench, rng, 0, extra_drive, extra_mouth
        )
        samples = self._run_substrate_with_op(
            recorded, cue, mask, target, nudge, quench, rng, t.record_every, extra_drive, extra_mouth
        )
        return self.substrate.state.copy(), samples

    def respond(self, cue, mask, learn=True, rng=None):
        if not self.operator_organ:
            return super().respond(cue, mask, learn=learn, rng=rng)

        import time as _time

        org = self.op_organ
        org.stats["total_reads"] += 1
        s1, s2, sc1, sc2 = org.sense_halves(cue, mask, learn=learn)
        factored = org.is_factored(s1, s2)
        if factored and not self._force_op_off:
            org.stats["factored_reads"] += 1
            t0 = _time.perf_counter()
            x2, o, max_r, steps_used = org.relax(s1, s2)
            org.stats["op_relax_seconds"] += _time.perf_counter() - t0
            if float(max_r) > org.stats["max_free_residual"]:
                org.stats["max_free_residual"] = float(max_r)
            I_op, M_op, coeffs = org.mouth_coupling_fields(o)
            extra_drive = np.zeros(self.body.first_hidden, dtype=np.complex128)
            if self.op_force_zero_current:
                M_op = None
                I_op_used = np.zeros(self.body.width, dtype=np.complex128)
            else:
                I_op_used = I_op
            extra_drive[self.body.mouth] = I_op_used
            self._pending_op_recall = (extra_drive, M_op)
            self._last_op_ctx = {
                "s1": int(s1),
                "s2": int(s2),
                "sc1": float(sc1),
                "sc2": float(sc2),
                "factored": True,
                "x0": (x2, o),
                "max_r": float(max_r),
                "steps_used": int(steps_used),
                "I_op_rms": float(np.sqrt(np.mean(np.abs(I_op_used) ** 2))),
                "op_coeffs": coeffs.copy(),
                "op_arg_action": int(np.argmax(coeffs)),
            }
        else:
            self._pending_op_recall = None
            self._last_op_ctx = {
                "s1": int(s1),
                "s2": int(s2),
                "sc1": float(sc1),
                "sc2": float(sc2),
                "factored": False,
                "x0": None,
                "max_r": 0.0,
                "steps_used": 0,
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

        import time as _time

        action, rewarded = super().learn_from_reward(cue, mask, is_rewarded)
        ctx = self._last_op_ctx
        if ctx is not None and ctx["factored"] and ctx["x0"] is not None:
            t0 = _time.perf_counter()
            self.op_organ.ep_update(ctx["s1"], ctx["s2"], ctx["x0"], int(action), int(rewarded))
            self.op_organ.stats["op_ep_seconds"] += _time.perf_counter() - t0
        return action, rewarded


# =============================================================================
# Exact Mixed-Reward Finite-Difference EP Gradcheck (U, R, W, AND Learned c_a!)
# =============================================================================

def run_ep_gradcheck_on_organ(
    org: OperatorBondOrgan,
    beta: float,
    dt: float,
    free_steps: int,
    nudged_steps: int,
    tol: float,
    include_c: bool = True,
    eps: float = 1e-5,
) -> dict:
    """
    Compare local symmetric two-phase EP gradients at `(beta, dt, free_steps, nudged_steps, tol)`
    against high-precision central finite differences of the exact equilibrium loss on `org`.
    Works at BOTH random initialization AND trained parameters (Opus M9, N1, S3).
    Restores all parameters of `org` cleanly.
    """
    trials = [(0, 1, 2, 1), (1, 2, 0, 0), (2, 0, 1, 1), (3, 3, 3, 0)]

    W_orig = org.W.copy()
    U_orig = org.U_ops.copy()
    R_orig = org.R_ops.copy()
    C_orig = org.mode_targets.copy()

    def total_loss_exact():
        tot = 0.0
        for s1, s2, act, rew in trials:
            _, o, _, _ = org.relax(s1, s2, dt=0.06, max_steps=3000, tol=1e-12)
            if org.readout_loss == "boltzmann":
                c_all = org.mode_targets[:, 0]
                u = np.real(np.conj(o[0]) * c_all)
                if rew == 1:
                    um = float(np.max(u))
                    tot += -float(u[act]) + um + math.log(float(np.sum(np.exp(org.boltz_gamma * (u - um))))) / org.boltz_gamma
                else:
                    tot += org.neg_scale * float(u[act])
            else:
                cc = org.mode_targets[act]
                if rew == 1:
                    d = o - cc
                    tot += 0.5 * float(np.sum(np.real(d.conj() * d)))
                else:
                    tot += org.neg_scale * float(np.sum(np.real(o.conj() * cc)))
        return tot

    try:
        gW_ep = np.zeros_like(org.W)
        gR_ep = np.zeros_like(org.R_ops)
        gU_ep = np.zeros_like(org.U_ops)
        gC_ep = np.zeros_like(org.mode_targets)
        free_res, pos_res, neg_res = [], [], []
        free_used, pos_used, neg_used = [], [], []
        for s1, s2, act, rew in trials:
            x2_0, o_0, r0, st0 = org.relax(s1, s2, dt=dt, max_steps=free_steps, tol=tol)
            x2_p, o_p, rp, stp = org.relax(s1, s2, act, rew, +beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol)
            x2_m, o_m, rm, stm = org.relax(s1, s2, act, rew, -beta, (x2_0, o_0), dt=dt, max_steps=nudged_steps, tol=tol)
            free_res.append(float(r0))
            pos_res.append(float(rp))
            neg_res.append(float(rm))
            free_used.append(int(st0))
            pos_used.append(int(stp))
            neg_used.append(int(stm))
            denom = 2.0 * beta
            dx2 = x2_p - x2_m
            gW_ep += -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
            gR_ep[s2] += -(org.K2 / denom) * dx2 * org.U_ops[s1].conj()
            gU_ep[s1] += -(org.K2 / denom) * dx2 * org.R_ops[s2].conj()
            if include_c:
                c_all = org.mode_targets[:, 0]
                if org.readout_loss == "boltzmann":
                    if rew == 1:
                        pp = _softmax_probs(o_p[0], c_all, org.boltz_gamma)
                        pp[act] -= 1.0
                        pm = _softmax_probs(o_m[0], c_all, org.boltz_gamma)
                        pm[act] -= 1.0
                        gC_ep[:, 0] += 0.5 * (pp * o_p[0] + pm * o_m[0])
                    else:
                        gC_ep[act, 0] += org.neg_scale * 0.5 * (o_p[0] + o_m[0])
                else:
                    o_bar = 0.5 * (o_p[0] + o_m[0])
                    if rew == 1:
                        gC_ep[act, 0] += c_all[act] - o_bar
                    else:
                        gC_ep[act, 0] += org.neg_scale * o_bar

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

        if include_c:
            if org.readout_mode == "complex_disk":
                for act in range(4):
                    for part in (1.0, 1j):
                        org.mode_targets = C_orig.copy()
                        org.mode_targets[act, 0] = C_orig[act, 0] + eps * part
                        lp = total_loss_exact()
                        org.mode_targets[act, 0] = C_orig[act, 0] - eps * part
                        lm = total_loss_exact()
                        org.mode_targets = C_orig.copy()
                        fd_val = (lp - lm) / (2 * eps)
                        ep_val = float(np.real(gC_ep[act, 0] * np.conj(part)))
                        fd_vec.append(fd_val)
                        ep_vec.append(ep_val)
                        fd_c_vec.append(fd_val)
                        ep_c_vec.append(ep_val)
            else:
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

        c_only = None
        if include_c:
            epc, fdc = np.array(ep_c_vec), np.array(fd_c_vec)
            c_norm = float(np.linalg.norm(fdc))
            c_only = {
                "n_c_dirs": len(ep_c_vec),
                "cos_sim": float(np.dot(epc, fdc) / (np.linalg.norm(epc) * c_norm)) if c_norm > 1e-12 else 1.0,
                "rel_err": float(np.linalg.norm(epc - fdc) / c_norm) if c_norm > 1e-12 else 0.0,
            }

        return {
            "n_ch": org.n_ch,
            "n_out": org.n_out,
            "readout_loss": org.readout_loss,
            "boltz_gamma": org.boltz_gamma if org.readout_loss == "boltzmann" else None,
            "beta": beta,
            "dt": dt,
            "free_steps": free_steps,
            "nudged_steps": nudged_steps,
            "tol": tol,
            "include_c": include_c,
            "n_directions": len(ep_vec),
            "cos_sim": cos_sim,
            "rel_err": rel_err,
            "c_only": c_only,
            "max_free_residual": max(free_res),
            "max_pos_residual": max(pos_res),
            "max_neg_residual": max(neg_res),
            "free_steps_used": free_used,
            "pos_steps_used": pos_used,
            "neg_steps_used": neg_used,
            "sigma_max_W": float(np.linalg.svd(org.W, compute_uv=False)[0]),
        }
    finally:
        org.W = W_orig
        org.U_ops = U_orig
        org.R_ops = R_orig
        org.mode_targets = C_orig


def verify_ep_gradcheck(
    n_ch: int = 1,
    n_out: int = 1,
    readout_mode: str = "complex_disk",
    readout_loss: str = "boltzmann",
    boltz_gamma: float = 2.5,
    train_beta: float = 0.05,
    train_dt: float = 0.11,
    train_free_steps: int = 250,
    train_nudged_steps: int = 250,
    train_tol: float = 1e-6,
) -> dict:
    """
    Mixed-reward FD EP gradcheck for ALL parameters (W, U, R, and learned readout c_a)
    at BOTH ideal asymptotic limit (beta=1e-3, tol=1e-12) AND actual training config (beta=0.05).
    """
    w = make_factor_world(101, "G2", width=64)
    org = OperatorBondOrgan(
        w.action_codes,
        width=64,
        rng=np.random.default_rng(20261125),
        n_ch=n_ch,
        n_out=n_out,
        beta=train_beta,
        neg_scale=1.0 / 3.0,
        dt=train_dt,
        relax_steps=train_free_steps,
        ep_steps=train_nudged_steps,
        relax_tol=train_tol,
        learn_readout_phases=True,
        readout_mode=readout_mode,
        readout_loss=readout_loss,
        boltz_gamma=boltz_gamma,
        init_c_scale=0.5 if readout_mode == "complex_disk" else 1.0,
    )
    ideal = run_ep_gradcheck_on_organ(
        org, beta=1e-3, dt=0.06, free_steps=3000, nudged_steps=2000, tol=1e-12, include_c=True,
    )
    actual = run_ep_gradcheck_on_organ(
        org, beta=train_beta, dt=train_dt, free_steps=train_free_steps, nudged_steps=train_nudged_steps,
        tol=train_tol, include_c=True,
    )
    return {
        "n_ch": n_ch,
        "n_out": n_out,
        "readout_loss": readout_loss,
        "boltz_gamma": boltz_gamma if readout_loss == "boltzmann" else None,
        "ideal_asymptotic": {**ideal, "pass": bool(ideal["cos_sim"] >= 0.9999 and ideal["c_only"]["cos_sim"] >= 0.9999)},
        "actual_training_config": {**actual, "pass": bool(actual["cos_sim"] >= 0.999 and actual["c_only"]["cos_sim"] >= 0.999)},
        "pass": bool(
            ideal["cos_sim"] >= 0.9999
            and ideal["c_only"]["cos_sim"] >= 0.9999
            and actual["cos_sim"] >= 0.999
            and actual["c_only"]["cos_sim"] >= 0.999
        ),
    }
