"""
Wave 5 Track 5D (`d407_v1_true_holonomy`):
True Label-Free Circular Plaquette Holonomy Gate (M1') +
Settled-Manifold Edge-Partitioned Bank-Scoped Multi-Readout (M2') on Unmodified `v1` Organism.
==============================================================================================

STRICT ISOLATION, ZERO BARE ASSERTS & EPISTEMIC HONESTY:
  - Lives strictly inside `/Users/parzival/workspace/foundation-scratch/v1_true_holonomy/`.
  - Imports `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism`
    strictly READ-ONLY (zero edits, zero bytecode, isolated Numba cache).
  - ZERO bare `assert` statements anywhere (all runtime invariants use `if not ...: raise RuntimeError(...)`,
    so behavior under `python3` and `python3 -O` is identical).
  - Pure coupled-oscillator / discrete-holonomy physics and Equilibrium Propagation:
    zero task IDs, zero oracle labels.
  - Orthogonal mechanisms:
      * `comp_gate_mode`:
          - `"none"`                : d401 baseline (g_comp = 1.0)
          - `"plaquette_flatness"`  : d403 comparator (reward-selected EMA hit on mature edges)
          - `"plaquette_holonomy"`  : M1' TRUE label-free circular loop holonomy
                                      h_cycle = prod (c_{a(u_t,v_t)} * conj(c_{a(u_{t+1},v_t)}))
                                      + 2x2 combinatorial cancellation + modal purity
                                      + unbiased bandit (rewarded + predicted-wrong unrewarded) EMA
                                      + live (non-stale!) free-phase fit + target dispersion g_sep.
      * `readout_mode`:
          - `"single"`              : shared (W, c_a, U, R)
          - `"cluster_multi"`       : d403 M2 (2-core component banks, shared U/R, merges on shared half)
          - `"settled_edge_multi"`  : M2' settled-manifold edge-partitioned banks with bank-scoped
                                      (W_k, c_k, U_k, R_k) — zero cross-bank leakage even when a
                                      shared half-key enters both 2-cores!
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_true_holonomy"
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
    with open(D1244_CFG_PATH) as f:
        return dict(json.load(f)["config"])


def d1244_config_provenance() -> dict:
    return {
        "path": D1244_CFG_PATH,
        "sha256": code_sha256(D1244_CFG_PATH),
        "mtime_utc": file_mtime_utc(D1244_CFG_PATH),
    }


def make_canonical_factor_rule_world(seed: int, rule_kind: str = "G2", width: int = 64) -> World1:
    w = make_factor_world(seed, "G2", width=width)
    if rule_kind == "G2":
        return w
    elif rule_kind == "G2_perm":
        rule = {4 * f1 + f2: int(G2_PERM[(f1 + f2) % 4]) for f1 in range(4) for f2 in range(4)}
        return replace(w, rule=rule)
    else:
        raise ValueError(f"Unknown rule_kind: {rule_kind!r}")


def make_disjoint_g2b_perm_world(w_g2: World1, seed: int) -> World1:
    w_b = make_canonical_factor_rule_world(int(seed) + 50000, rule_kind="G2_perm", width=w_g2.width)
    return replace(w_b, action_codes=w_g2.action_codes)


def make_shared_factor_g2b_perm_world(w_g2: World1, seed: int) -> World1:
    """
    H3 Shared-Factor Merge Stress World (`G2_B_shared`):
    A 4x4 permuted Z_4 (`G2_perm`) block whose f1=0 left half-key IS IDENTICAL to `w_g2`'s
    f1=0 left half-key (`w_g2.cue_codes[0, :half]`), while f1=1,2,3 and f2=0,1,2,3 are fresh.
    Because f1=0 has >= 2 core partners in BOTH G2 and G2_B_shared, it enters BOTH 2-cores!
    """
    w_b = make_canonical_factor_rule_world(int(seed) + 60000, rule_kind="G2_perm", width=w_g2.width)
    half = w_g2.width // 2
    g2_h1_0 = w_g2.cue_codes[0, :half].copy()
    codes = w_b.cue_codes.copy()
    for f2 in range(4):
        codes[f2, :half] = g2_h1_0
    return replace(w_b, cue_codes=codes, action_codes=w_g2.action_codes)


def organism_digest(org: Organism) -> dict:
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


def _find_bipartite_cycle_basis(
    adj1: dict[int, set[int]], adj2: dict[int, set[int]]
) -> list[list[tuple[int, int]]]:
    """
    Deterministic spanning-forest fundamental cycle basis on a bipartite graph (L, R).
    Each returned cycle is a list of alternating edges [(u0, v0), (u1, v0), (u1, v1), ...]
    of even length 2L, so alternating target products prod (c_{a(2t)} * conj(c_{a(2t+1)}))
    compute exact circular loop holonomy.
    """
    # Represent left nodes as (0, u), right nodes as (1, v)
    visited: set[tuple[int, int]] = set()
    parent: dict[tuple[int, int], tuple[int, int] | None] = {}
    depth: dict[tuple[int, int], int] = {}
    tree_edges: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    non_tree_edges: list[tuple[int, int]] = []

    def norm_e(a, b):
        return (a, b) if a < b else (b, a)

    for u0 in sorted(adj1.keys()):
        start = (0, u0)
        if start in visited:
            continue
        visited.add(start)
        parent[start] = None
        depth[start] = 0
        q = deque([start])
        while q:
            node = q.popleft()
            side, idx = node
            nbrs = [(1, v) for v in sorted(adj1.get(idx, ()))] if side == 0 else [(0, u) for u in sorted(adj2.get(idx, ()))]
            for nb in nbrs:
                if nb not in visited:
                    visited.add(nb)
                    parent[nb] = node
                    depth[nb] = depth[node] + 1
                    tree_edges.add(norm_e(node, nb))
                    q.append(nb)

    # Collect all non-tree edges deterministically
    for u in sorted(adj1.keys()):
        for v in sorted(adj1[u]):
            ne = norm_e((0, u), (1, v))
            if ne not in tree_edges:
                non_tree_edges.append((u, v))

    cycles: list[list[tuple[int, int]]] = []
    for (u_nt, v_nt) in non_tree_edges:
        # Walk up from (0, u_nt) and (1, v_nt) to LCA
        a = (0, u_nt)
        b = (1, v_nt)
        path_a = [a]
        path_b = [b]
        while depth[a] > depth[b]:
            a = parent[a]
            path_a.append(a)
        while depth[b] > depth[a]:
            b = parent[b]
            path_b.append(b)
        while a != b:
            a = parent[a]
            b = parent[b]
            path_a.append(a)
            path_b.append(b)
        # Full cycle of vertices: path_a[0] -> ... -> lca -> ... -> path_b[0] -> path_a[0]
        cyc_nodes = path_a + list(reversed(path_b[:-1]))
        # Rotate so cyc_nodes[0] is a left vertex (0, u)
        if cyc_nodes[0][0] == 1:
            cyc_nodes = cyc_nodes[1:] + cyc_nodes[:1]
        edges: list[tuple[int, int]] = []
        m = len(cyc_nodes)
        for i in range(m):
            n1 = cyc_nodes[i]
            n2 = cyc_nodes[(i + 1) % m]
            if n1[0] == 0 and n2[0] == 1:
                edges.append((n1[1], n2[1]))
            elif n1[0] == 1 and n2[0] == 0:
                edges.append((n2[1], n1[1]))
            else:
                raise RuntimeError(f"Non-bipartite cycle step: {n1} -> {n2}")
        cycles.append(edges)
    return cycles


# =============================================================================
# True-Holonomy + Settled-Manifold Bank-Scoped Operator Organ (M1' + M2')
# =============================================================================

class TrueHolonomyOrgan:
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
        freeze_Wc: bool = False,
        router_mode: str = "plaquette_core",            # "per_slot" | "plaquette_core"
        comp_gate_mode: str = "plaquette_holonomy",     # "none" | "plaquette_flatness" | "plaquette_holonomy"
        readout_mode: str = "settled_edge_multi",       # "single" | "cluster_multi" | "settled_edge_multi"
        pair_ema_alpha: float = 0.15,
        pair_mat_target: float = 10.0,
        tau_comp: float = 0.65,
        s_comp: float = 0.08,
        hol_tau_sep: float = 0.80,                      # ~45.8 deg minimum mode-target spacing in M1'
        hol_s_sep: float = 0.12,
        settle_threshold: float = 0.80,                 # local bank seal threshold for M2'
    ):
        self.width = int(width)
        self.half = self.width // 2
        self.n_ch = int(n_ch)
        self.n_out = int(n_out)
        if self.n_out != 1:
            raise ValueError("TrueHolonomyOrgan requires n_out == 1.")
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
        if self.comp_gate_mode not in ("none", "plaquette_flatness", "plaquette_holonomy"):
            raise ValueError(f"Unknown comp_gate_mode: {self.comp_gate_mode!r}")
        self.readout_mode = str(readout_mode)
        if self.readout_mode not in ("single", "cluster_multi", "settled_edge_multi"):
            raise ValueError(f"Unknown readout_mode: {self.readout_mode!r}")

        self.pair_ema_alpha = float(pair_ema_alpha)
        self.pair_mat_target = float(pair_mat_target)
        self.tau_comp = float(tau_comp)
        self.s_comp = float(s_comp)
        self.hol_tau_sep = float(hol_tau_sep)
        self.hol_s_sep = float(hol_s_sep)
        self.settle_threshold = float(settle_threshold)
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

        # Sparse strong-edge graph
        self.cooccur: dict[tuple[int, int], int] = {}
        self._strong_adj1: dict[int, set[int]] = {}
        self._strong_adj2: dict[int, set[int]] = {}

        # Per-pair local statistics (rewarded + unrewarded!)
        self.pair_pos_ep: dict[tuple[int, int], int] = {}
        self.pair_total_trials: dict[tuple[int, int], int] = {}
        self.pair_act_counts: dict[tuple[int, int], list[int]] = {}  # [c0, c1, c2, c3] on reward==1
        self.pair_ema_hit: dict[tuple[int, int], float] = {}         # d403 reward-selected EMA (for comparator)
        self.pair_ema_unbiased: dict[tuple[int, int], float] = {}    # M1' unbiased bandit EMA (incl. pred==unrew_act)

        # Bank-0 initialized with exact RNG sequence matching d401/d403!
        self.U_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
        self.R_ops = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.max_slots, self.n_ch)))
        W0 = self._init_W()
        init_angles0, C0 = self._init_mode_targets()
        self.init_mode_angles = init_angles0

        self.W_banks: list[np.ndarray] = [W0]
        self.mode_targets_banks: list[np.ndarray] = [C0]
        # Bank-scoped U_ops/R_ops dicts for M2' (`settled_edge_multi`); Bank 0 aliases self.U_ops/R_ops!
        self.U_banks: list[dict[int, np.ndarray]] = [{}]
        self.R_banks: list[dict[int, np.ndarray]] = [{}]
        self.bank_pos_ep: list[int] = [0]
        self.bank_settled: list[bool] = [False]
        self.bank_edges: list[set[tuple[int, int]]] = [set()]
        self.bank_L: list[set[int]] = [set()]
        self.bank_R: list[set[int]] = [set()]
        self.bank_param_ver: list[int] = [0]
        self._hol_cache: dict[int, tuple[int, int, dict]] = {}  # bank_id -> (param_ver, stats_ver, result)
        self._stats_ver: int = 0

        self.W = self.W_banks[0]
        self.mode_targets = self.mode_targets_banks[0]

        # Graph cache
        self._graph_dirty: bool = True
        self._core_comp1: dict[int, int] = {}
        self._core_comp2: dict[int, int] = {}
        self._comp_plaquettes: dict[int, list[tuple[int, int, int, int]]] = {}
        self._comp_bank: dict[int, int] = {}
        self._slot_bank1: dict[int, int] = {}
        self._slot_bank2: dict[int, int] = {}
        self._open_claimed: bool = False  # whether Bank 0 has been claimed by its first component

        self.stats = {
            "total_reads": 0,
            "factored_reads": 0,
            "ep_updates": 0,
            "ep_pos_updates": 0,
            "ep_neg_updates": 0,
            "ep_zero_write_skips": 0,
            "unrew_pred_falsifications": 0,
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
            "banks_settled": 0,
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
        self.U_banks.append({})
        self.R_banks.append({})
        self.bank_pos_ep.append(0)
        self.bank_settled.append(False)
        self.bank_edges.append(set())
        self.bank_L.append(set())
        self.bank_R.append(set())
        self.bank_param_ver.append(0)
        self.stats["banks_allocated"] = len(self.W_banks)
        return k

    def _get_U(self, bk: int, s1: int) -> np.ndarray:
        if self.readout_mode != "settled_edge_multi" or bk == 0:
            return self.U_ops[s1]
        d = self.U_banks[bk]
        s1_i = int(s1)
        if s1_i not in d:
            d[s1_i] = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.n_ch,)))
        return d[s1_i]

    def _set_U(self, bk: int, s1: int, val: np.ndarray):
        if self.readout_mode != "settled_edge_multi" or bk == 0:
            self.U_ops[s1] = val
        else:
            self.U_banks[bk][int(s1)] = val

    def _get_R(self, bk: int, s2: int) -> np.ndarray:
        if self.readout_mode != "settled_edge_multi" or bk == 0:
            return self.R_ops[s2]
        d = self.R_banks[bk]
        s2_i = int(s2)
        if s2_i not in d:
            d[s2_i] = np.exp(1j * self.rng.uniform(-np.pi, np.pi, size=(self.n_ch,)))
        return d[s2_i]

    def _set_R(self, bk: int, s2: int, val: np.ndarray):
        if self.readout_mode != "settled_edge_multi" or bk == 0:
            self.R_ops[s2] = val
        else:
            self.R_banks[bk][int(s2)] = val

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
            "readout_mode": self.readout_mode,
            "pair_ema_alpha": self.pair_ema_alpha,
            "pair_mat_target": self.pair_mat_target,
            "tau_comp": self.tau_comp,
            "s_comp": self.s_comp,
            "hol_tau_sep": self.hol_tau_sep,
            "hol_s_sep": self.hol_s_sep,
            "settle_threshold": self.settle_threshold,
        }

    def expand_max_slots(self, new_max: int):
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

    @staticmethod
    def _peel_2core_and_components(
        adj1_in: dict[int, set[int]], adj2_in: dict[int, set[int]]
    ) -> list[tuple[list[int], list[int], list[tuple[int, int]], list[tuple[int, int, int, int]]]]:
        adj1 = {u: set(vs) for u, vs in adj1_in.items() if vs}
        adj2 = {v: set(us) for v, us in adj2_in.items() if us}
        changed = True
        while changed:
            changed = False
            for u in [u for u, vs in adj1.items() if len(vs) < 2]:
                for v in adj1.pop(u):
                    s = adj2.get(v)
                    if s is not None:
                        s.discard(u)
                changed = True
            for v in [v for v, us in adj2.items() if len(us) < 2]:
                for u in adj2.pop(v):
                    s = adj1.get(u)
                    if s is not None:
                        s.discard(v)
                changed = True

        comps = []
        vis1: set[int] = set()
        vis2: set[int] = set()
        for u0 in sorted(adj1.keys()):
            if u0 in vis1:
                continue
            q = deque([(0, u0)])
            vis1.add(u0)
            c_left = [u0]
            c_right = []
            edges = []
            while q:
                side, node = q.popleft()
                if side == 0:
                    for v in sorted(adj1[node]):
                        edges.append((node, v))
                        if v not in vis2:
                            vis2.add(v)
                            c_right.append(v)
                            q.append((1, v))
                else:
                    for u in sorted(adj2[node]):
                        if u not in vis1:
                            vis1.add(u)
                            c_left.append(u)
                            q.append((0, u))
            c_left.sort()
            c_right.sort()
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
            comps.append((c_left, c_right, edges, plaqs))
        return comps

    def _rebuild_graph_cache(self):
        self._graph_dirty = False
        if self.readout_mode != "settled_edge_multi":
            # d403 exact 2-core component logic (used by "single" and "cluster_multi")
            comps = self._peel_2core_and_components(self._strong_adj1, self._strong_adj2)
            comp1: dict[int, int] = {}
            comp2: dict[int, int] = {}
            comp_plaqs: dict[int, list[tuple[int, int, int, int]]] = {}
            comp_bank: dict[int, int] = {}
            for cid, (c_left, c_right, edges, plaqs) in enumerate(comps):
                for u in c_left:
                    comp1[u] = cid
                for v in c_right:
                    comp2[v] = cid
                comp_plaqs[cid] = plaqs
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
                            bk = 0 if not self._open_claimed else self._allocate_new_bank()
                            self._open_claimed = True
                        elif len(existing) == 1:
                            bk = next(iter(existing))
                        else:
                            bk = max(existing, key=lambda b: (self.bank_pos_ep[b], -b))
                        comp_bank[cid] = bk
                        self.bank_edges[bk] = set(edges)
                        self.bank_L[bk] = set(c_left)
                        self.bank_R[bk] = set(c_right)
                        for u in c_left:
                            self._slot_bank1[u] = bk
                        for v in c_right:
                            self._slot_bank2[v] = bk
                    else:
                        comp_bank[cid] = -1
                else:
                    comp_bank[cid] = 0
                    if len(plaqs) >= 1:
                        self.bank_edges[0].update(edges)
                        self.bank_L[0].update(c_left)
                        self.bank_R[0].update(c_right)
            self._core_comp1 = comp1
            self._core_comp2 = comp2
            self._comp_plaquettes = comp_plaqs
            self._comp_bank = comp_bank
            return

        # ---------------------------------------------------------------------
        # M2' (`settled_edge_multi`): Sealed-Manifold Edge-Partitioned Banks!
        # 1. Absorb any new interior edge (u in bank_L[k] and v in bank_R[k]) into settled bank k.
        # 2. Collect all remaining (exterior / unsealed) strong edges E_open.
        # 3. Peel E_open to 2-core components; components with >= 1 closed C4 plaquette claim
        #    an open bank (never merging into any already-settled bank!).
        # ---------------------------------------------------------------------
        sealed_edges: set[tuple[int, int]] = set()
        for bk, is_set in enumerate(self.bank_settled):
            if not is_set:
                continue
            L_k = self.bank_L[bk]
            R_k = self.bank_R[bk]
            for u in L_k:
                for v in self._strong_adj1.get(u, ()):
                    if v in R_k:
                        self.bank_edges[bk].add((u, v))
            sealed_edges.update(self.bank_edges[bk])

        open_adj1: dict[int, set[int]] = {}
        open_adj2: dict[int, set[int]] = {}
        for u, vs in self._strong_adj1.items():
            for v in vs:
                if (u, v) not in sealed_edges:
                    open_adj1.setdefault(u, set()).add(v)
                    open_adj2.setdefault(v, set()).add(u)

        open_comps = self._peel_2core_and_components(open_adj1, open_adj2)
        # Clear non-settled bank edge sets and rebuild cleanly from open_comps
        open_bank_ids = [bk for bk, is_set in enumerate(self.bank_settled) if not is_set]
        prev_open_edge_to_bank: dict[tuple[int, int], int] = {}
        for bk in open_bank_ids:
            for e in self.bank_edges[bk]:
                prev_open_edge_to_bank[e] = bk
            self.bank_edges[bk] = set()
            self.bank_L[bk] = set()
            self.bank_R[bk] = set()

        for (c_left, c_right, edges, plaqs) in open_comps:
            if len(plaqs) < 1:
                continue
            existing = {prev_open_edge_to_bank[e] for e in edges if e in prev_open_edge_to_bank}
            # Also match by open bank vertices that are not exclusively sealed
            if not existing:
                if not self._open_claimed:
                    bk = 0
                    self._open_claimed = True
                else:
                    # Reuse an empty open bank if one exists, else allocate fresh
                    bk = self._allocate_new_bank()
            elif len(existing) == 1:
                bk = next(iter(existing))
            else:
                bk = max(existing, key=lambda b: (self.bank_pos_ep[b], -b))
            self.bank_edges[bk].update(edges)
            self.bank_L[bk].update(c_left)
            self.bank_R[bk].update(c_right)

        # Invalidate holonomy cache for all open banks whose topology updated
        for bk in open_bank_ids:
            self._hol_cache.pop(bk, None)

    def _ensure_graph_cache(self):
        if self._graph_dirty:
            self._rebuild_graph_cache()

    def _resolve_bank_for_pair(self, s1: int, s2: int) -> int:
        """
        Resolve exact bank ID for pair (s1, s2). Returns -1 if (s1, s2) does not belong to
        any active plaquette-verified bank (under plaquette_core / settled_edge_multi).
        """
        self._ensure_graph_cache()
        s1_i, s2_i = int(s1), int(s2)
        if self.readout_mode == "settled_edge_multi":
            cands = []
            for bk in range(len(self.W_banks)):
                if not self.bank_edges[bk]:
                    continue
                if s1_i in self.bank_L[bk] and s2_i in self.bank_R[bk]:
                    cands.append(bk)
            if not cands:
                return -1
            if len(cands) == 1:
                return cands[0]
            # If pair is an observed edge of one candidate bank, prefer that bank; else highest pos_ep
            edge_hits = [bk for bk in cands if (s1_i, s2_i) in self.bank_edges[bk]]
            if len(edge_hits) == 1:
                return edge_hits[0]
            return max(edge_hits if edge_hits else cands, key=lambda b: (self.bank_pos_ep[b], -b))

        c1 = self._core_comp1.get(s1_i, -1)
        c2 = self._core_comp2.get(s2_i, -1)
        if c1 >= 0 and c1 == c2 and len(self._comp_plaquettes.get(c1, ())) >= 1:
            if self.readout_mode == "cluster_multi":
                return self._comp_bank.get(c1, -1)
            return 0
        return -1

    def get_bank_id(self, s1: int, s2: int) -> int:
        if self.readout_mode == "single":
            return 0
        bk = self._resolve_bank_for_pair(s1, s2)
        if bk < 0:
            if self.router_mode == "plaquette_core":
                raise RuntimeError(f"get_bank_id called on unrouted pair ({s1}, {s2}) under plaquette_core!")
            return 0
        return bk

    def _compute_bank_metrics(self, bk: int, s1: int, s2: int) -> dict:
        """
        Compute both d403 `plaquette_flatness` AND M1' `plaquette_holonomy` metrics for bank `bk`
        (strictly read-only on bank weights, cached by (bank_param_ver, _stats_ver) so never stale!).
        """
        self._ensure_graph_cache()
        if bk < 0:
            return {
                "F_flat": 0.0,
                "g_flat": 0.0,
                "H_hol": 0.0,
                "g_hol": 0.0,
                "beta1_topo": 0,
                "beta1_rew": 0,
                "n_plaq_topo": 0,
                "n_plaq_mature": 0,
                "cancel_min": 0.0,
                "phasor_hol_min": 0.0,
                "purity_min": 0.0,
                "live_fit_min": 0.0,
                "g_sep_hol": 0.0,
                "min_gap_deg": 0.0,
            }

        pver = self.bank_param_ver[bk]
        cached = self._hol_cache.get(bk)
        if cached is not None and cached[0] == pver and cached[1] == self._stats_ver:
            return cached[2]

        # Extract bank edges & vertices
        if self.readout_mode == "settled_edge_multi":
            edges_topo = sorted(self.bank_edges[bk])
            c_left = sorted(self.bank_L[bk])
            c_right = sorted(self.bank_R[bk])
        else:
            c1 = self._core_comp1.get(int(s1), -1)
            if c1 < 0:
                return {
                    "F_flat": 0.0, "g_flat": 0.0, "H_hol": 0.0, "g_hol": 0.0,
                    "beta1_topo": 0, "beta1_rew": 0, "n_plaq_topo": 0, "n_plaq_mature": 0,
                    "cancel_min": 0.0, "phasor_hol_min": 0.0, "purity_min": 0.0,
                    "live_fit_min": 0.0, "g_sep_hol": 0.0, "min_gap_deg": 0.0,
                }
            c_left = sorted(u for u, c_u in self._core_comp1.items() if c_u == c1)
            c_right = sorted(v for v, c_v in self._core_comp2.items() if c_v == c1)
            cr_set = set(c_right)
            edges_topo = sorted((u, v) for u in c_left for v in self._strong_adj1.get(u, ()) if v in cr_set)

        # Build topo adjacency and enumerate topo plaquettes
        t_adj1: dict[int, set[int]] = {}
        for (u, v) in edges_topo:
            t_adj1.setdefault(u, set()).add(v)
        plaqs_topo: list[tuple[int, int, int, int]] = []
        for idx_a in range(len(c_left)):
            u1 = c_left[idx_a]
            nv1 = t_adj1.get(u1, set())
            for idx_b in range(idx_a + 1, len(c_left)):
                u2 = c_left[idx_b]
                common = sorted(nv1 & t_adj1.get(u2, set()))
                for j1 in range(len(common)):
                    for j2 in range(j1 + 1, len(common)):
                        plaqs_topo.append((u1, u2, common[j1], common[j2]))

        n_plaq_topo = len(plaqs_topo)
        beta1_topo = len(edges_topo) - (len(c_left) + len(c_right)) + 1

        m_req = max(1, int(round(self.pair_mat_target)))
        mature_edges = [e for e in edges_topo if self.pair_pos_ep.get(e, 0) >= m_req]

        # Mode target dispersion g_sep_hol
        C_bk = self.mode_targets_banks[bk][:, 0]
        ang = np.sort(np.mod(np.angle(C_bk), 2.0 * np.pi))
        min_gap_rad = float(np.min(np.diff(np.append(ang, ang[0] + 2.0 * np.pi))))
        min_gap_deg = float(np.degrees(min_gap_rad))
        g_sep_hol = _sigmoid((min_gap_rad - self.hol_tau_sep) / max(self.hol_s_sep, 1e-6))

        if beta1_topo < 2 or n_plaq_topo == 0 or not mature_edges:
            res = {
                "F_flat": 0.0, "g_flat": 0.0, "H_hol": 0.0, "g_hol": 0.0,
                "beta1_topo": int(beta1_topo), "beta1_rew": 0,
                "n_plaq_topo": int(n_plaq_topo), "n_plaq_mature": 0,
                "cancel_min": 0.0, "phasor_hol_min": 0.0, "purity_min": 0.0,
                "live_fit_min": 0.0, "g_sep_hol": float(g_sep_hol), "min_gap_deg": round(min_gap_deg, 2),
            }
            self._hol_cache[bk] = (pver, self._stats_ver, res)
            return res

        # Peel mature_edges to 2-core G_rew2
        r_adj1: dict[int, set[int]] = {}
        r_adj2: dict[int, set[int]] = {}
        for (u, v) in mature_edges:
            r_adj1.setdefault(u, set()).add(v)
            r_adj2.setdefault(v, set()).add(u)
        rew_comps = self._peel_2core_and_components(r_adj1, r_adj2)
        max_beta1_rew = 0
        for (rl, rr, redges, _) in rew_comps:
            b1 = len(redges) - (len(rl) + len(rr)) + 1
            if b1 > max_beta1_rew:
                max_beta1_rew = b1

        if max_beta1_rew < 1:
            res = {
                "F_flat": 0.0, "g_flat": 0.0, "H_hol": 0.0, "g_hol": 0.0,
                "beta1_topo": int(beta1_topo), "beta1_rew": 0,
                "n_plaq_topo": int(n_plaq_topo), "n_plaq_mature": 0,
                "cancel_min": 0.0, "phasor_hol_min": 0.0, "purity_min": 0.0,
                "live_fit_min": 0.0, "g_sep_hol": float(g_sep_hol), "min_gap_deg": round(min_gap_deg, 2),
            }
            self._hol_cache[bk] = (pver, self._stats_ver, res)
            return res

        # d403 plaquette_flatness comparator value
        F_flat = float(min(self.pair_ema_hit.get(e, 0.0) for e in mature_edges))
        g_flat = _sigmoid((F_flat - self.tau_comp) / max(self.s_comp, 1e-6))

        # M1' TRUE HOLONOMY:
        # 1. Modal action & purity per mature edge
        modal_act: dict[tuple[int, int], int] = {}
        purity_map: dict[tuple[int, int], float] = {}
        for e in mature_edges:
            cnts = self.pair_act_counts.get(e, [0, 0, 0, 0])
            tot_c = sum(cnts)
            if tot_c <= 0:
                modal_act[e] = 0
                purity_map[e] = 0.0
            else:
                best_a = int(np.argmax(cnts))
                modal_act[e] = best_a
                purity_map[e] = float(cnts[best_a]) / float(tot_c)
        purity_min = float(min(purity_map[e] for e in mature_edges))

        # 2. Live (non-stale!) operator fit & unbiased bandit EMA across all mature edges
        live_fit_vals = []
        for (u, v) in mature_edges:
            _, o_live, _, _ = self.relax(u, v, bank_id=bk)
            coeffs = np.real(C_bk.conj() * o_live[0])
            pred_a = int(np.argmax(coeffs))
            a_star = modal_act[(u, v)]
            o_unit = o_live[0] / max(abs(o_live[0]), 1e-12)
            cos_live = max(0.0, float(np.real(np.conj(o_unit) * C_bk[a_star])))
            live_ok = cos_live if pred_a == a_star else 0.0
            unb_ema = self.pair_ema_unbiased.get((u, v), 0.0)
            live_fit_vals.append(min(live_ok, unb_ema))
        live_fit_min = float(min(live_fit_vals))

        # 3. Combinatorial cancellation + circular target-phasor holonomy on ALL mature C4 plaquettes
        mature_edge_set = set(mature_edges)
        mature_plaqs = [
            p for p in plaqs_topo
            if (p[0], p[2]) in mature_edge_set
            and (p[0], p[3]) in mature_edge_set
            and (p[1], p[2]) in mature_edge_set
            and (p[1], p[3]) in mature_edge_set
        ]
        cancel_min = 1.0
        phasor_hol_vals: list[float] = []
        for (u1, u2, v1, v2) in mature_plaqs:
            a11 = modal_act[(u1, v1)]
            a12 = modal_act[(u1, v2)]
            a21 = modal_act[(u2, v1)]
            a22 = modal_act[(u2, v2)]
            # Exact Latin / quasigroup cancellation: row-eq iff row-eq, col-eq iff col-eq
            c_ok = 1.0 if (((a11 == a12) == (a21 == a22)) and ((a11 == a21) == (a12 == a22))) else 0.0
            if c_ok < cancel_min:
                cancel_min = c_ok
            h_sq = C_bk[a11] * np.conj(C_bk[a12]) * np.conj(C_bk[a21]) * C_bk[a22]
            phasor_hol_vals.append(max(0.0, float(np.real(h_sq))))

        # 4. Also compute fundamental-cycle circular holonomy on G_rew2 (handles 6-cycle bootstrap
        #    like G2 when 1 shared corner of 2 plaquettes is not yet mature!)
        for (rl, rr, redges, _) in rew_comps:
            if len(redges) - (len(rl) + len(rr)) + 1 < 1:
                continue
            ca1: dict[int, set[int]] = {}
            ca2: dict[int, set[int]] = {}
            for (u, v) in redges:
                ca1.setdefault(u, set()).add(v)
                ca2.setdefault(v, set()).add(u)
            for cyc in _find_bipartite_cycle_basis(ca1, ca2):
                h_c = 1.0 + 0.0j
                for idx_e, e in enumerate(cyc):
                    a_e = modal_act[e]
                    h_c *= C_bk[a_e] if (idx_e % 2 == 0) else np.conj(C_bk[a_e])
                phasor_hol_vals.append(max(0.0, float(np.real(h_c))))

        phasor_hol_min = float(min(phasor_hol_vals)) if phasor_hol_vals else 0.0
        H_hol = float(cancel_min * phasor_hol_min * purity_min * live_fit_min)
        g_hol = float(_sigmoid((H_hol - self.tau_comp) / max(self.s_comp, 1e-6)) * g_sep_hol)

        res = {
            "F_flat": F_flat,
            "g_flat": g_flat,
            "H_hol": H_hol,
            "g_hol": g_hol,
            "beta1_topo": int(beta1_topo),
            "beta1_rew": int(max_beta1_rew),
            "n_plaq_topo": int(n_plaq_topo),
            "n_plaq_mature": len(mature_plaqs),
            "cancel_min": float(cancel_min),
            "phasor_hol_min": float(phasor_hol_min),
            "purity_min": float(purity_min),
            "live_fit_min": float(live_fit_min),
            "g_sep_hol": float(g_sep_hol),
            "min_gap_deg": round(min_gap_deg, 2),
        }
        self._hol_cache[bk] = (pver, self._stats_ver, res)
        return res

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
                self._ensure_graph_cache()
        return s1, s2, sc1, sc2, ov1, ov2

    def is_factored(self, s1: int, s2: int) -> bool:
        if s1 < 0 or s2 < 0:
            return False
        if self.router_mode == "per_slot":
            return (
                len(self._strong_adj1.get(int(s1), ())) >= 2
                and len(self._strong_adj2.get(int(s2), ())) >= 2
            )
        return self._resolve_bank_for_pair(s1, s2) >= 0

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
        drive = self.K2 * (self._get_R(bk, s2) * self._get_U(bk, s1))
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

        m = self._compute_bank_metrics(bk, s1, s2)
        if self.comp_gate_mode == "plaquette_holonomy":
            g_comp = m["g_hol"]
            F_comp = m["H_hol"]
        elif self.comp_gate_mode == "plaquette_flatness":
            g_comp = m["g_flat"]
            F_comp = m["F_flat"]
        else:
            g_comp = 1.0
            F_comp = m["H_hol"]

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
            "H_hol": float(m["H_hol"]),
            "g_hol": float(m["g_hol"]),
            "F_flat": float(m["F_flat"]),
            "cancel_min": float(m["cancel_min"]),
            "phasor_hol_min": float(m["phasor_hol_min"]),
            "purity_min": float(m["purity_min"]),
            "live_fit_min": float(m["live_fit_min"]),
            "g_sep_hol": float(m["g_sep_hol"]),
            "beta1_topo": int(m["beta1_topo"]),
            "beta1_rew": int(m["beta1_rew"]),
            "n_plaq_topo": int(m["n_plaq_topo"]),
            "n_plaq_mature": int(m["n_plaq_mature"]),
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
    ):
        bk = self.get_bank_id(s1, s2)
        C_bk = self.mode_targets_banks[bk]
        pair = (int(s1), int(s2))
        a_ema = self.pair_ema_alpha

        # Record BOTH rewarded AND unrewarded bandit evidence BEFORE early return on reward==0!
        self.pair_total_trials[pair] = self.pair_total_trials.get(pair, 0) + 1
        o_free = x0[1]
        coeffs = np.real(C_bk.conj() @ o_free)
        pred_a = int(np.argmax(coeffs))

        if reward == 1:
            hit = 1.0 if pred_a == int(action) else 0.0
            prev_cnt = self.pair_pos_ep.get(pair, 0)
            self.pair_pos_ep[pair] = prev_cnt + 1
            cnts = self.pair_act_counts.get(pair)
            if cnts is None:
                cnts = [0, 0, 0, 0]
                self.pair_act_counts[pair] = cnts
            cnts[int(action)] += 1
            if prev_cnt == 0:
                self.pair_ema_hit[pair] = hit
                self.pair_ema_unbiased[pair] = hit
            else:
                self.pair_ema_hit[pair] = (1.0 - a_ema) * self.pair_ema_hit[pair] + a_ema * hit
                self.pair_ema_unbiased[pair] = (1.0 - a_ema) * self.pair_ema_unbiased[pair] + a_ema * hit
            self._stats_ver += 1
        else:
            # Unbiased bandit falsification: if operator's own predicted action was unrewarded!
            if pred_a == int(action):
                self.stats["unrew_pred_falsifications"] += 1
                if pair in self.pair_ema_unbiased:
                    self.pair_ema_unbiased[pair] = (1.0 - a_ema) * self.pair_ema_unbiased[pair]
                else:
                    self.pair_ema_unbiased[pair] = 0.0
                self._stats_ver += 1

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
        U = self._get_U(bk, s1)
        R = self._get_R(bk, s2)
        gW = -(np.outer(o_p, x2_p.conj()) - np.outer(o_m, x2_m.conj())) / denom
        gR = -(self.K2 / denom) * dx2 * U.conj()
        gU = -(self.K2 / denom) * dx2 * R.conj()

        gR_tan = gR - np.real(gR.conj() * R) * R
        R_new = R - self.lr_op * gR_tan
        self._set_R(bk, s2, R_new / np.maximum(np.abs(R_new), 1e-12))

        gU_tan = gU - np.real(gU.conj() * U) * U
        U_new = U - self.lr_op * gU_tan
        self._set_U(bk, s1, U_new / np.maximum(np.abs(U_new), 1e-12))

        if not self.freeze_Wc:
            W_bk = self.W_banks[bk]
            W_new = W_bk - self.lr_W * (gW + self.wd_W * W_bk)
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

            g_tan = g_all - np.real(g_all.conj() * c_all) * c_all
            c_new = c_all - self.lr_c * g_tan
            C_bk[:, 0] = c_new / np.maximum(np.abs(c_new), 1e-12)

        self.bank_param_ver[bk] += 1

        # M2' local bank sealing: once a bank achieves settled flat holonomy (beta1_topo >= 2,
        # g_hol >= settle_threshold, H_hol >= settle_threshold), seal its edge boundary locally!
        if self.readout_mode == "settled_edge_multi" and not self.bank_settled[bk]:
            if self.bank_pos_ep[bk] >= int(round(self.pair_mat_target)) * 4:
                m = self._compute_bank_metrics(bk, s1, s2)
                if m["beta1_topo"] >= 2 and m["g_hol"] >= self.settle_threshold and m["H_hol"] >= self.settle_threshold:
                    self.bank_settled[bk] = True
                    self.stats["banks_settled"] = sum(int(x) for x in self.bank_settled)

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
        m = self._compute_bank_metrics(bk_main, f1_to_slot[0][0], f2_to_slot[0][0]) if banks_seen else {
            "H_hol": 0.0, "g_hol": 0.0, "F_flat": 0.0, "g_flat": 0.0,
            "beta1_topo": 0, "beta1_rew": 0, "n_plaq_topo": 0, "n_plaq_mature": 0,
            "cancel_min": 0.0, "phasor_hol_min": 0.0, "g_sep_hol": 0.0,
        }
        return {
            "n_slots1": self.n_slots1,
            "n_slots2": self.n_slots2,
            "n_banks": len(self.W_banks),
            "banks_settled": list(self.bank_settled),
            "world_banks_seen": sorted(banks_seen),
            "world_beta1_topo": m["beta1_topo"],
            "world_beta1_rew": m["beta1_rew"],
            "world_n_plaq_topo": m["n_plaq_topo"],
            "world_n_plaq_mature": m["n_plaq_mature"],
            "world_H_hol": round(float(m["H_hol"]), 5),
            "world_g_hol": round(float(m["g_hol"]), 5),
            "world_F_flat": round(float(m["F_flat"]), 5),
            "world_cancel_min": round(float(m["cancel_min"]), 5),
            "world_phasor_hol_min": round(float(m["phasor_hol_min"]), 5),
            "world_g_sep_hol": round(float(m["g_sep_hol"]), 5),
            "f1_to_slot": f1_to_slot,
            "f2_to_slot": f2_to_slot,
            "readout_phases": analyze_readout_phases(self.mode_targets_banks[bk_main]),
            "grid_classification": classify_action_grid_4x4(op_action_grid, world),
        }


class TrueHolonomyOrganism(Organism):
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
        op_router_mode: str = "plaquette_core",
        op_comp_gate_mode: str = "plaquette_holonomy",
        op_readout_mode: str = "settled_edge_multi",
        op_pair_ema_alpha: float = 0.15,
        op_pair_mat_target: float = 10.0,
        op_tau_comp: float = 0.65,
        op_s_comp: float = 0.08,
        op_hol_tau_sep: float = 0.80,
        op_hol_s_sep: float = 0.12,
        op_settle_threshold: float = 0.80,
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
        self._op_clamped_branch_calls = 0

        if self.operator_organ:
            op_rng = np.random.default_rng([0 if seed is None else int(seed), 7777, int(tag)])
            self.op_organ = TrueHolonomyOrgan(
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
                readout_mode=op_readout_mode,
                pair_ema_alpha=op_pair_ema_alpha,
                pair_mat_target=op_pair_mat_target,
                tau_comp=op_tau_comp,
                s_comp=op_s_comp,
                hol_tau_sep=op_hol_tau_sep,
                hol_s_sep=op_hol_s_sep,
                settle_threshold=op_settle_threshold,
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
        """Read-only exact per-trigger arbitration telemetry (zero state mutation; cache already clean)."""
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
                "H_hol": 0.0,
                "g_hol": 0.0,
                "cancel_min": 0.0,
                "phasor_hol_min": 0.0,
                "purity_min": 0.0,
                "live_fit_min": 0.0,
                "g_sep_hol": 0.0,
                "beta1_topo": 0,
                "beta1_rew": 0,
                "n_plaq_topo": 0,
                "n_plaq_mature": 0,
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
            "H_hol": round(float(arb["H_hol"]), 5),
            "g_hol": round(float(arb["g_hol"]), 5),
            "cancel_min": round(float(arb["cancel_min"]), 5),
            "phasor_hol_min": round(float(arb["phasor_hol_min"]), 5),
            "purity_min": round(float(arb["purity_min"]), 5),
            "live_fit_min": round(float(arb["live_fit_min"]), 5),
            "g_sep_hol": round(float(arb["g_sep_hol"]), 5),
            "beta1_topo": int(arb["beta1_topo"]),
            "beta1_rew": int(arb["beta1_rew"]),
            "n_plaq_topo": int(arb["n_plaq_topo"]),
            "n_plaq_mature": int(arb["n_plaq_mature"]),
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
        I_op_used = np.zeros(self.body.width, dtype=np.complex128) if self.op_force_zero_current else arb["I_op"]
        extra_drive[self.body.mouth] = I_op_used

        if self._last_op_ctx is not None:
            self._last_op_ctx.update({
                "k_v1": float(arb["k_v1"]),
                "g_v1": float(arb["g_v1"]),
                "g_coh": float(arb["g_coh"]),
                "g_mat": float(arb["g_mat"]),
                "g_comp": float(arb["g_comp"]),
                "F_comp": float(arb["F_comp"]),
                "H_hol": float(arb["H_hol"]),
                "g_hol": float(arb["g_hol"]),
                "cancel_min": float(arb["cancel_min"]),
                "phasor_hol_min": float(arb["phasor_hol_min"]),
                "g_sep_hol": float(arb["g_sep_hol"]),
                "beta1_topo": int(arb["beta1_topo"]),
                "beta1_rew": int(arb["beta1_rew"]),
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
                "s1": int(s1), "s2": int(s2), "sc1": float(sc1), "sc2": float(sc2),
                "ov1": int(ov1), "ov2": int(ov2), "factored": True, "x0": (x2, o),
                "max_r": float(max_r), "steps_used": int(steps_used),
                "k_v1": 0.0, "g_v1": 0.0, "g_coh": 0.0, "g_mat": 0.0, "g_comp": 0.0,
                "F_comp": 0.0, "H_hol": 0.0, "g_hol": 0.0, "cancel_min": 0.0,
                "phasor_hol_min": 0.0, "beta1_topo": 0, "beta1_rew": 0, "bank_id": -1,
                "J_eff": 0.0, "delta_u": 0.0, "p_margin": 0.0, "I_op_rms": 0.0,
                "op_coeffs": None, "op_arg_action": -1,
            }
        else:
            self._pending_op_recall = None
            self._last_op_ctx = {
                "s1": int(s1), "s2": int(s2), "sc1": float(sc1), "sc2": float(sc2),
                "ov1": int(ov1), "ov2": int(ov2), "factored": False, "x0": None,
                "max_r": 0.0, "steps_used": 0,
                "k_v1": 0.0, "g_v1": 0.0, "g_coh": 0.0, "g_mat": 0.0, "g_comp": 0.0,
                "F_comp": 0.0, "H_hol": 0.0, "g_hol": 0.0, "cancel_min": 0.0,
                "phasor_hol_min": 0.0, "beta1_topo": 0, "beta1_rew": 0, "bank_id": -1,
                "J_eff": 0.0, "delta_u": 0.0, "p_margin": 0.0, "I_op_rms": 0.0,
                "op_coeffs": None, "op_arg_action": -1,
            }

        try:
            return super().respond(cue, mask, learn=learn, rng=rng)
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
# Finite-Difference EP Gradcheck (Bank-0 + Bank-1 + Shared-Slot Zero-Leakage)
# =============================================================================

def run_ep_gradcheck_on_organ(
    org: TrueHolonomyOrgan,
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
    C_orig = org.mode_targets_banks[bank_id].copy()
    U_orig = [org._get_U(bank_id, s).copy() for s in range(4)]
    R_orig = [org._get_R(bank_id, s).copy() for s in range(4)]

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
        gR_ep = [np.zeros(org.n_ch, dtype=np.complex128) for _ in range(4)]
        gU_ep = [np.zeros(org.n_ch, dtype=np.complex128) for _ in range(4)]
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
            gR_ep[s2] += -(org.K2 / denom) * dx2 * U_orig[s1].conj()
            gU_ep[s1] += -(org.K2 / denom) * dx2 * R_orig[s2].conj()
            c_all = org.mode_targets_banks[bank_id][:, 0]
            if rew == 1:
                pp = _softmax_probs(o_p[0], c_all, org.boltz_gamma)
                pp[act] -= 1.0
                pm = _softmax_probs(o_m[0], c_all, org.boltz_gamma)
                pm[act] -= 1.0
                gC_ep[:, 0] += 0.5 * (pp * o_p[0] + pm * o_m[0])
            else:
                gC_ep[act, 0] += org.neg_scale * 0.5 * (o_p[0] + o_m[0])

        gR_tan = [gR_ep[s] - np.real(gR_ep[s].conj() * R_orig[s]) * R_orig[s] for s in range(4)]
        gU_tan = [gU_ep[s] - np.real(gU_ep[s].conj() * U_orig[s]) * U_orig[s] for s in range(4)]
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
                u_mod = U_orig[s].copy()
                u_mod[j] = U_orig[s][j] * np.exp(1j * eps)
                org._set_U(bank_id, s, u_mod)
                lp = total_loss_exact()
                u_mod[j] = U_orig[s][j] * np.exp(-1j * eps)
                org._set_U(bank_id, s, u_mod)
                lm = total_loss_exact()
                org._set_U(bank_id, s, U_orig[s].copy())
                fd_vec.append((lp - lm) / (2 * eps))
                ep_vec.append(float(np.real(gU_tan[s][j].conj() * (1j * U_orig[s][j]))))

                r_mod = R_orig[s].copy()
                r_mod[j] = R_orig[s][j] * np.exp(1j * eps)
                org._set_R(bank_id, s, r_mod)
                lp = total_loss_exact()
                r_mod[j] = R_orig[s][j] * np.exp(-1j * eps)
                org._set_R(bank_id, s, r_mod)
                lm = total_loss_exact()
                org._set_R(bank_id, s, R_orig[s].copy())
                fd_vec.append((lp - lm) / (2 * eps))
                ep_vec.append(float(np.real(gR_tan[s][j].conj() * (1j * R_orig[s][j]))))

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
            "beta": beta,
            "cos_sim": cos_sim,
            "rel_err": rel_err,
            "c_only_cos_sim": c_cos,
            "c_only_rel_err": c_rel,
            "max_free_residual": max(free_res) if free_res else 0.0,
            "max_pos_residual": max(pos_res) if pos_res else 0.0,
            "max_neg_residual": max(neg_res) if neg_res else 0.0,
        }
    finally:
        org.W_banks[bank_id] = W_orig
        org.mode_targets_banks[bank_id] = C_orig
        if bank_id == 0:
            org.W = org.W_banks[0]
            org.mode_targets = org.mode_targets_banks[0]
        for s in range(4):
            org._set_U(bank_id, s, U_orig[s])
            org._set_R(bank_id, s, R_orig[s])


def verify_ep_gradcheck(boltz_gamma: float = 0.50, neg_scale: float = 0.0, check_bank1_shared_slot: bool = False) -> dict:
    w = make_factor_world(101, "G2", width=64)
    org = TrueHolonomyOrgan(
        w.action_codes, width=64, rng=np.random.default_rng(20261127),
        n_ch=1, n_out=1, boltz_gamma=boltz_gamma, neg_scale=neg_scale,
        readout_mode="settled_edge_multi" if check_bank1_shared_slot else "single",
    )
    bk = 0
    if check_bank1_shared_slot:
        bk = org._allocate_new_bank()
    ideal = run_ep_gradcheck_on_organ(org, beta=1e-3, dt=0.06, free_steps=3000, nudged_steps=2000, tol=1e-12, bank_id=bk)
    actual = run_ep_gradcheck_on_organ(org, beta=0.05, dt=0.11, free_steps=250, nudged_steps=250, tol=1e-6, bank_id=bk)
    passed = bool(
        ideal["cos_sim"] >= 0.9999 and ideal["rel_err"] <= 0.005
        and actual["cos_sim"] >= 0.9999 and actual["rel_err"] <= 0.01
    )
    out = {
        "gradcheck_mode": ideal["gradcheck_mode"],
        "bank_id": int(bk),
        "ideal_asymptotic": {**ideal, "pass": bool(ideal["cos_sim"] >= 0.9999 and ideal["rel_err"] <= 0.005)},
        "actual_training_config": {**actual, "pass": bool(actual["cos_sim"] >= 0.9999 and actual["rel_err"] <= 0.01)},
        "pass": passed,
    }
    if check_bank1_shared_slot:
        # Verify ZERO cross-bank leakage on W_0, C_0, AND shared slot U_ops[0] when Bank 1 updates (s1=0, s2=4)!
        # Wire Bank 0 on {0,1}x{0,1} (settled) and Bank 1 on {0,2}x{4,5} (sharing s1=0!)
        for u in (0, 1):
            for v in (0, 1):
                org.cooccur[(u, v)] = org.min_partner_count
                org._strong_adj1.setdefault(u, set()).add(v)
                org._strong_adj2.setdefault(v, set()).add(u)
                org.bank_edges[0].add((u, v))
        org.bank_L[0] = {0, 1}
        org.bank_R[0] = {0, 1}
        org.bank_settled[0] = True
        org._open_claimed = True
        for u in (0, 2):
            for v in (4, 5):
                org.cooccur[(u, v)] = org.min_partner_count
                org._strong_adj1.setdefault(u, set()).add(v)
                org._strong_adj2.setdefault(v, set()).add(u)
                org.bank_edges[bk].add((u, v))
        org.bank_L[bk] = {0, 2}
        org.bank_R[bk] = {4, 5}
        org._graph_dirty = False

        W0_before = org.W_banks[0].copy()
        C0_before = org.mode_targets_banks[0].copy()
        U0_before = org.U_ops.copy()
        R0_before = org.R_ops.copy()

        routed_bk = org.get_bank_id(0, 4)
        x2_0, o_0, _, _ = org.relax(0, 4, bank_id=routed_bk)
        org.ep_update(0, 4, (x2_0, o_0), action=2, reward=1)
        zero_leak = bool(
            routed_bk == bk
            and np.array_equal(W0_before, org.W_banks[0])
            and np.array_equal(C0_before, org.mode_targets_banks[0])
            and np.array_equal(U0_before, org.U_ops)
            and np.array_equal(R0_before, org.R_ops)
        )
        out["shared_slot_bank0_zero_leak_verified"] = zero_leak
        out["pass"] = bool(out["pass"] and zero_leak)
    return out
