"""
Stage 8 Grand Procedural Labyrinth Gauntlet 2D Continuous Physics Worlds (`d428_world.py`).

Pure continuous 2D geometry, Kruskal union-find spanning-tree topology & tunnel-proof swept
collision physics — ZERO AI/ML, ZERO discrete graph search (ZERO BFS/DFS/A*/Dijkstra/queues
EVEN in maze generation!), ZERO (x, y) world GPS leaked in `observe()`, ZERO pickle, ZERO
bare `assert` statements (`wall_crossings_count == 0`).

Every seed builds a genuinely distinct procedural labyrinth via Kruskal random union-find
spanning trees + deterministic braiding / algebraic cut-set zone decomposition:
  1. `rat_labyrinth_8x8` (`GL1` & Observatory "8x8 Rat Labyrinth"):
     Procedural 8x8 braided labyrinth (~47-48 walls) with far Phase-1 Goal + secret Phase-2
     relocation & shortcut wall opening for single-factor logistic shared-pool `W_seq` pruning.
  2. `causal_quest_8x8` (`GL2` & Observatory "8x8 Multi-Door Causal Quest"):
     Procedural 8x8 3-zone union-find causal chain (`Switch A -> Door A -> Switch B -> Door B
     -> Vault`, ~48-49 locked walls, 0.0 direct pad reward) under noisy intermittent `regime_sig`.
  3. `grand_gauntlet_10x10` (`GL3` & Observatory "10x10 Grand Gauntlet"):
     Procedural 10x10 braided grand labyrinth (78 interior walls) with distant Goal, Nutrients,
     and Toxins testing zero-GPS 32D orthonormal oscillator SLAM + 96x96 multi-scale navigation.
  4. `branching_deadend_8x8` (`GL4`):
     Procedural 8x8 unbraided spanning-tree dead-end labyrinth (49 interior walls) with rich
     branch landmarks & blank dead-end spurs isolating corridor-unblocked `grad_ego I_t` and
     active signed Aharonov-Bohm Peierls `ChiralRing` wall-following in a clean 2x2 factorial.
  5. `tolman_rewiring_8x8` (`GL5` & Observatory "8x8 Shifting Tolman World"):
     Procedural 8x8 labyrinth with algebraically verified cut-set wall-sealing (`e_block`) and
     reconnecting wall-opening (`e_open`) via union-find (ZERO search!) testing live tactile
     conductance atlas plasticity.
  6. `full_stack_survival_8x8` (`GL6` & Observatory "8x8 Full-Stack Survival"):
     Procedural 8x8 2-zone braided survival labyrinth combining shifting anonymous bank valences,
     binding shared-pool Coherence Capital, real Toxins & Nutrients, noisy regime-locked Vault,
     and symmetric `R3` zero-pickle byte kill-and-restart.

Exposes clean `PRESET_METADATA`, `get_narrator_state()`, and `to_snapshot()` / `from_snapshot()`
so Pillar 2's Grand Labyrinth Observatory (`18426`) can mount strictly read-only atop locked `d428`.
"""
from __future__ import annotations

import copy
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_PKG_ROOT = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_ROOT / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    """Runtime invariant guard immune to `python3 -O` (zero bare `assert`s)."""
    if not cond:
        raise RuntimeError(msg)


N_WHISKERS = 8
N_CHEM_BANKS = 4
N_LM_ISO_DIM = 52   # 52 strictly orthonormal complex landmark channels (zero 10x10 aliasing!)
N_LM_ORI_DIM = 52   # 52 strictly orthonormal orientation channels
N_LANDMARK_DIM = N_LM_ISO_DIM + N_LM_ORI_DIM  # 104D complex landmark observation
N_REGIME_DIM = 8
MAX_WORLD_REGIMES = 6

BODY_RAY_ANGLES = np.array([k * (0.25 * math.pi) for k in range(N_WHISKERS)], dtype=np.float64)
BODY_RAY_DIRS = np.stack([np.cos(BODY_RAY_ANGLES), np.sin(BODY_RAY_ANGLES)], axis=1)

MAZE_PRESETS: tuple[str, ...] = (
    "rat_labyrinth_8x8",
    "causal_quest_8x8",
    "grand_gauntlet_10x10",
    "branching_deadend_8x8",
    "tolman_rewiring_8x8",
    "full_stack_survival_8x8",
)

PRESET_METADATA: dict[str, dict[str, Any]] = {
    "rat_labyrinth_8x8": {
        "title": "8x8 Rat Labyrinth",
        "rung": "GL1",
        "grid_n": 8,
        "half": 0.80,
        "dish_radius": 1.28,
        "description": "Procedural 8x8 braided labyrinth (~47-48 walls) with Phase-2 shortcut & secret goal relocation.",
    },
    "causal_quest_8x8": {
        "title": "8x8 Multi-Door Causal Quest",
        "rung": "GL2",
        "grid_n": 8,
        "half": 0.80,
        "dish_radius": 1.28,
        "description": "Procedural 8x8 3-zone union-find Switch A -> Door A -> Switch B -> Door B -> Vault quest under noisy regimes.",
    },
    "grand_gauntlet_10x10": {
        "title": "10x10 Grand Gauntlet",
        "rung": "GL3",
        "grid_n": 10,
        "half": 0.96,
        "dish_radius": 1.54,
        "description": "Procedural 10x10 braided grand labyrinth (78 interior walls) with toxins, nutrients, and zero-GPS SLAM.",
    },
    "branching_deadend_8x8": {
        "title": "8x8 Deep Branching Dead-Ends",
        "rung": "GL4",
        "grid_n": 8,
        "half": 0.80,
        "dish_radius": 1.28,
        "description": "Procedural 8x8 unbraided spanning-tree labyrinth (49 interior walls) isolating directional grad I_t x Chiral Omega.",
    },
    "tolman_rewiring_8x8": {
        "title": "8x8 Shifting Tolman World",
        "rung": "GL5",
        "grid_n": 8,
        "half": 0.80,
        "dish_radius": 1.28,
        "description": "Procedural 8x8 labyrinth with live cut-set wall-sealing & wall-opening rewiring.",
    },
    "full_stack_survival_8x8": {
        "title": "8x8 Full-Stack Survival",
        "rung": "GL6",
        "grid_n": 8,
        "half": 0.80,
        "dish_radius": 1.28,
        "description": "Procedural 8x8 survival labyrinth with shifting bank valences, shared-pool capital, toxins, locked vault & R3 restart.",
    },
}

ALLOWED_OBS_KEYS: frozenset[str] = frozenset({
    "ablation_class",
    "step",
    "ego_odom",
    "whiskers",
    "whisker_range",
    "scents",
    "landmarks",
    "landmark_rays",
    "viability",
    "last_outcome",
    "regime_sig",
    "starved",
})

ALLOWED_CONS_KEYS: frozenset[str] = frozenset({
    "outcome_shock",
    "starved",
})

FORBIDDEN_OBS_EXACT_KEYS: frozenset[str] = frozenset({
    "pos", "x", "y", "z", "px", "py", "vx", "vy", "vel", "heading", "theta", "angle",
    "goal_pos", "goal_vec", "walls", "wall_segments", "arm_beacons", "room_id", "true_room",
    "cued_arm", "color_labels", "landmark_ids", "landmark_pos", "door_open", "regime_id",
    "floor", "stage",
})

FORBIDDEN_OBS_SUBSTRINGS: tuple[str, ...] = (
    "goal", "wall", "segment", "beacon", "room", "cued_arm", "color", "label",
    "nutrient", "toxin", "oracle", "maze", "blueprint", "graph", "shortest",
    "token", "text", "prompt", "word", "sentence", "language_channel", "true_",
    "coord", "heading", "_pos", "pos_", "vel_", "door", "key", "bridge", "stage",
    "trigger", "pad", "lock", "floor", "regime_id", "shortcut", "detour",
)

_require(
    all(
        k.lower() not in FORBIDDEN_OBS_EXACT_KEYS
        and not any(tok in k.lower() for tok in FORBIDDEN_OBS_SUBSTRINGS)
        for k in ALLOWED_OBS_KEYS
    ),
    "ALLOWED_OBS_KEYS contains a forbidden token",
)


def verify_egocentric_zero_gps_obs(obs: dict[str, Any]) -> dict[str, Any]:
    """Verify observation strictly obeys the 12-key Zero-(x,y)-GPS egocentric contract."""
    _require(isinstance(obs, dict), "Observation must be a dict")
    if obs.keys() != ALLOWED_OBS_KEYS:
        keys = set(obs.keys())
        bad_keys = [
            str(k) for k in keys
            if str(k).lower() in FORBIDDEN_OBS_EXACT_KEYS
            or any(tok in str(k).lower() for tok in FORBIDDEN_OBS_SUBSTRINGS)
        ]
        if bad_keys:
            _require(False, f"Forbidden obs keys/strings: {bad_keys}")
        extra = sorted(keys - ALLOWED_OBS_KEYS)
        missing = sorted(ALLOWED_OBS_KEYS - keys)
        _require(False, f"Obs key whitelist mismatch: extra={extra}, missing={missing}")
    _require(obs.get("ablation_class") == "nonlanguage", "Missing ablation_class='nonlanguage'")

    for k, v in obs.items():
        if k != "ablation_class" and isinstance(v, str):
            _require(False, f"Forbidden obs string value at key {k!r}")

    odom = obs["ego_odom"]
    _require(isinstance(odom, (tuple, list)) and len(odom) == 3, "ego_odom must be 3-tuple")
    _require(
        math.isfinite(float(odom[0])) and math.isfinite(float(odom[1])) and math.isfinite(float(odom[2])),
        "Non-finite ego_odom",
    )

    whisk = obs["whiskers"]
    w_rng = float(obs["whisker_range"])
    _require(isinstance(whisk, (tuple, list)) and len(whisk) == N_WHISKERS, "whiskers must have length 8")
    w_hi = w_rng + 1e-9
    for v in whisk:
        fv = float(v)
        if not (-1e-9 <= fv <= w_hi):
            _require(False, "whisker distance out of bounds")

    scents = obs["scents"]
    if not isinstance(scents, np.ndarray) or scents.dtype != np.float64:
        scents = np.asarray(scents, dtype=np.float64)
    _require(scents.shape == (N_CHEM_BANKS, N_WHISKERS), f"scents shape mismatch: {scents.shape}")
    _require(bool(np.isfinite(scents).all()) and float(scents.min()) >= -1e-9, "Invalid scents values")

    lm = obs["landmarks"]
    if not isinstance(lm, np.ndarray) or lm.dtype != np.complex128:
        lm = np.asarray(lm, dtype=np.complex128)
    _require(lm.shape == (N_LANDMARK_DIM,), f"landmarks shape mismatch: {lm.shape}")
    _require(bool(np.isfinite(lm.real).all()) and bool(np.isfinite(lm.imag).all()), "Non-finite landmarks")

    lm_r = obs["landmark_rays"]
    if not isinstance(lm_r, np.ndarray) or lm_r.dtype != np.complex128:
        lm_r = np.asarray(lm_r, dtype=np.complex128)
    _require(lm_r.shape == (N_WHISKERS, N_LM_ISO_DIM), f"landmark_rays shape mismatch: {lm_r.shape}")
    _require(bool(np.isfinite(lm_r.real).all()) and bool(np.isfinite(lm_r.imag).all()), "Non-finite landmark_rays")

    rsig = obs["regime_sig"]
    if not isinstance(rsig, np.ndarray) or rsig.dtype != np.complex128:
        rsig = np.asarray(rsig, dtype=np.complex128)
    _require(rsig.shape == (N_REGIME_DIM,), f"regime_sig shape mismatch: {rsig.shape}")
    _require(bool(np.isfinite(rsig.real).all()) and bool(np.isfinite(rsig.imag).all()), "Non-finite regime_sig")
    r_nrm = float(np.linalg.norm(rsig))
    _require(0.0 <= r_nrm <= 6.0, f"regime_sig norm out of physical range: {r_nrm}")

    _require(math.isfinite(float(obs["viability"])), "Non-finite viability")
    _require(math.isfinite(float(obs["last_outcome"])), "Non-finite last_outcome")
    _require(isinstance(obs["starved"], bool), "starved must be bool")

    return {
        "verified": True,
        "ablation_class": "nonlanguage",
        "forbidden_key_count": 0,
        "n_keys": len(ALLOWED_OBS_KEYS),
    }


def sanitize_consequence(cons: dict[str, Any]) -> dict[str, Any]:
    """Strip ALL harness diagnostics so ONLY `outcome_shock` and `starved` reach the organism."""
    return {
        "outcome_shock": float(cons.get("outcome_shock", 0.0)),
        "starved": bool(cons.get("starved", False)),
    }


def verify_sanitized_cons(cons: dict[str, Any]) -> dict[str, Any]:
    _require(isinstance(cons, dict), "Sanitized cons must be a dict")
    keys = set(cons.keys())
    _require(keys == ALLOWED_CONS_KEYS, f"Sanitized cons key mismatch: got {sorted(keys)}")
    _require(math.isfinite(float(cons["outcome_shock"])), "Non-finite outcome_shock")
    _require(isinstance(cons["starved"], bool), "starved must be bool")
    return {"verified": True, "n_keys": len(keys)}


def _wrap_angle(ang: float) -> float:
    return float(math.atan2(math.sin(ang), math.cos(ang)))


def _rot_pt(u: float, v: float, ang: float) -> tuple[float, float]:
    c = math.cos(ang)
    s = math.sin(ang)
    return float(u * c - v * s), float(u * s + v * c)


# ---------------------------------------------------------------------------
# Pure Algebraic Union-Find Spanning-Tree Maze Primitives (ZERO BFS/DFS/A*!)
# ---------------------------------------------------------------------------
class UnionFind:
    """Path-compressed union-by-size algebraic disjoint-set forest (ZERO search)."""

    def __init__(self, n: int) -> None:
        self.parent: list[int] = list(range(n))
        self.size: list[int] = [1] * n
        self.n_components: int = int(n)

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.n_components -= 1
        return True


def _canon_edge(c1: tuple[int, int], c2: tuple[int, int]) -> tuple[str, int, int]:
    i1, j1 = c1
    i2, j2 = c2
    if i1 == i2:
        _require(abs(j1 - j2) == 1, f"Non-adjacent horizontal edge {c1}-{c2}")
        return ("H", i1, min(j1, j2))
    _require(j1 == j2 and abs(i1 - i2) == 1, f"Non-adjacent vertical edge {c1}-{c2}")
    return ("V", min(i1, i2), j1)


def _edge_cells(edge: tuple[str, int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    kind, ci, cj = edge
    if kind == "V":
        return (ci, cj), (ci + 1, cj)
    return (ci, cj), (ci, cj + 1)


def _all_grid_edges(n_cells: int) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
    for ci in range(n_cells):
        for cj in range(n_cells):
            if ci + 1 < n_cells:
                edges.append(((ci, cj), (ci + 1, cj)))
            if cj + 1 < n_cells:
                edges.append(((ci, cj), (ci, cj + 1)))
    return edges


def build_kruskal_spanning_tree(
    n_cells: int,
    rng: np.random.Generator,
    *,
    n_braid_openings: int = 0,
    prefer_deadend_braid: bool = True,
) -> dict[str, Any]:
    """
    Construct a 100%-connected procedural `n_cells x n_cells` maze via Kruskal random
    union-find spanning tree + optional deterministic braiding wall removal.
    """
    edges = _all_grid_edges(n_cells)
    perm = rng.permutation(len(edges))
    uf = UnionFind(n_cells * n_cells)
    tree_edges: list[tuple[str, int, int]] = []
    open_edges: set[tuple[str, int, int]] = set()
    closed_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = []
    deg = np.zeros((n_cells, n_cells), dtype=np.int32)

    for idx in perm:
        c1, c2 = edges[int(idx)]
        u = c1[0] * n_cells + c1[1]
        v = c2[0] * n_cells + c2[1]
        ce = _canon_edge(c1, c2)
        if uf.union(u, v):
            tree_edges.append(ce)
            open_edges.add(ce)
            deg[c1[0], c1[1]] += 1
            deg[c2[0], c2[1]] += 1
        else:
            closed_pairs.append((c1, c2))

    _require(uf.n_components == 1, f"Kruskal tree failed to connect: {uf.n_components}")

    braided_edges: list[tuple[str, int, int]] = []
    if n_braid_openings > 0:
        if prefer_deadend_braid:
            for c1, c2 in closed_pairs:
                if len(braided_edges) >= n_braid_openings:
                    break
                if deg[c1[0], c1[1]] == 1 or deg[c2[0], c2[1]] == 1:
                    ce = _canon_edge(c1, c2)
                    open_edges.add(ce)
                    braided_edges.append(ce)
                    deg[c1[0], c1[1]] += 1
                    deg[c2[0], c2[1]] += 1
        for c1, c2 in closed_pairs:
            if len(braided_edges) >= n_braid_openings:
                break
            ce = _canon_edge(c1, c2)
            if ce not in open_edges:
                open_edges.add(ce)
                braided_edges.append(ce)
                deg[c1[0], c1[1]] += 1
                deg[c2[0], c2[1]] += 1

    return {
        "tree_edges": tree_edges,
        "open_edges": open_edges,
        "braided_edges": braided_edges,
        "closed_pairs": [p for p in closed_pairs if _canon_edge(*p) not in open_edges],
        "deg": deg,
    }


def _find_cut_edge_and_bridge_union_find(
    n_cells: int,
    tree_edges: list[tuple[str, int, int]],
    closed_pairs: list[tuple[tuple[int, int], tuple[int, int]]],
    start_cell: tuple[int, int],
    goal_cell: tuple[int, int],
    rng: np.random.Generator,
) -> tuple[tuple[str, int, int], tuple[str, int, int]]:
    """
    Pure algebraic cut-set identification using ONLY UnionFind (ZERO BFS/DFS/A*!):
    Finds an interior spanning-tree edge `e_block` whose removal separates `start_cell`
    from `goal_cell` into two components (C_A, C_B), AND a distinct closed edge `e_open`
    with endpoints in opposite components so `(T \\ {e_block}) U {e_open}` is mathematically
    guaranteed to be a 100%-connected Tolman detour tree!
    """
    s_id = start_cell[0] * n_cells + start_cell[1]
    g_id = goal_cell[0] * n_cells + goal_cell[1]
    candidates: list[tuple[int, tuple[str, int, int], list[tuple[str, int, int]]]] = []

    for e_cand in tree_edges:
        c1, c2 = _edge_cells(e_cand)
        if c1 in (start_cell, goal_cell) or c2 in (start_cell, goal_cell):
            continue
        uf = UnionFind(n_cells * n_cells)
        for te in tree_edges:
            if te == e_cand:
                continue
            a, b = _edge_cells(te)
            uf.union(a[0] * n_cells + a[1], b[0] * n_cells + b[1])
        rs = uf.find(s_id)
        rg = uf.find(g_id)
        if rs == rg:
            continue
        # Collect all closed edges bridging C_A and C_B!
        bridges: list[tuple[str, int, int]] = []
        for p1, p2 in closed_pairs:
            r1 = uf.find(p1[0] * n_cells + p1[1])
            r2 = uf.find(p2[0] * n_cells + p2[1])
            if r1 != r2:
                bridges.append(_canon_edge(p1, p2))
        if bridges:
            bal = min(uf.size[rs], uf.size[rg])
            candidates.append((bal, e_cand, bridges))

    _require(len(candidates) > 0, "Failed to find algebraic cut-edge and Tolman bridge via UnionFind")
    # Pick among the best balanced central cut-edges so sealing genuinely rewires the main path
    candidates.sort(key=lambda item: item[0], reverse=True)
    top_k = max(1, min(4, len(candidates)))
    _, e_block, bridges = candidates[int(rng.integers(0, top_k))]
    # Prefer a bridge wall spatially separated from e_block so the organism must detour genuinely
    b1, b2 = _edge_cells(e_block)
    bmx, bmy = 0.5 * (b1[0] + b2[0]), 0.5 * (b1[1] + b2[1])
    bridges_sorted = sorted(
        bridges,
        key=lambda e: abs(0.5 * (_edge_cells(e)[0][0] + _edge_cells(e)[1][0]) - bmx)
        + abs(0.5 * (_edge_cells(e)[0][1] + _edge_cells(e)[1][1]) - bmy),
        reverse=True,
    )
    e_open = bridges_sorted[int(rng.integers(0, min(3, len(bridges_sorted))))]
    return e_block, e_open


# ---------------------------------------------------------------------------
# Numba-Accelerated Pure 2D Exact Geometry Kernels
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_orient2d(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


@njit(cache=True, nogil=True)
def _nb_on_segment(ax: float, ay: float, bx: float, by: float, px: float, py: float) -> bool:
    eps = 1e-11
    return (
        min(ax, bx) - eps <= px <= max(ax, bx) + eps
        and min(ay, by) - eps <= py <= max(ay, by) + eps
    )


@njit(cache=True, nogil=True)
def _nb_segments_intersect(
    ax: float, ay: float, bx: float, by: float,
    cx: float, cy: float, dx: float, dy: float,
) -> bool:
    if max(ax, bx) < min(cx, dx) - 1e-11 or max(cx, dx) < min(ax, bx) - 1e-11:
        return False
    if max(ay, by) < min(cy, dy) - 1e-11 or max(cy, dy) < min(ay, by) - 1e-11:
        return False
    o1 = _nb_orient2d(ax, ay, bx, by, cx, cy)
    o2 = _nb_orient2d(ax, ay, bx, by, dx, dy)
    o3 = _nb_orient2d(cx, cy, dx, dy, ax, ay)
    o4 = _nb_orient2d(cx, cy, dx, dy, bx, by)
    eps = 1e-12
    if ((o1 > eps and o2 < -eps) or (o1 < -eps and o2 > eps)) and (
        (o3 > eps and o4 < -eps) or (o3 < -eps and o4 > eps)
    ):
        return True
    if abs(o1) <= eps and _nb_on_segment(ax, ay, bx, by, cx, cy):
        return True
    if abs(o2) <= eps and _nb_on_segment(ax, ay, bx, by, dx, dy):
        return True
    if abs(o3) <= eps and _nb_on_segment(cx, cy, dx, dy, ax, ay):
        return True
    if abs(o4) <= eps and _nb_on_segment(cx, cy, dx, dy, bx, by):
        return True
    return False


@njit(cache=True, nogil=True)
def _nb_any_wall_crossed(ax: float, ay: float, bx: float, by: float, wall_arr: np.ndarray) -> bool:
    n_w = wall_arr.shape[0]
    for i in range(n_w):
        if _nb_segments_intersect(ax, ay, bx, by, wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3]):
            return True
    return False


@njit(cache=True, nogil=True)
def _nb_ray_capsule_hit(
    ox: float, oy: float, dx: float, dy: float, max_t: float,
    x1: float, y1: float, x2: float, y2: float, rad: float,
) -> float:
    best = max_t
    for idx in range(2):
        ex = x1 if idx == 0 else x2
        ey = y1 if idx == 0 else y2
        fx = ox - ex
        fy = oy - ey
        b = 2.0 * (fx * dx + fy * dy)
        c = fx * fx + fy * fy - rad * rad
        if c <= 0.0:
            if b < 0.0:
                return 0.0
            continue
        disc = b * b - 4.0 * c
        if disc >= 0.0:
            t0 = 0.5 * (-b - math.sqrt(disc))
            if 0.0 <= t0 < best:
                best = t0

    sx = x2 - x1
    sy = y2 - y1
    slen = math.hypot(sx, sy)
    if slen > 1e-12:
        ux = sx / slen
        uy = sy / slen
        nx = -uy
        ny = ux
        rx = ox - x1
        ry = oy - y1
        p_n = rx * nx + ry * ny
        d_n = dx * nx + dy * ny
        p_u = rx * ux + ry * uy
        d_u = dx * ux + dy * uy
        if abs(p_n) <= rad and 0.0 <= p_u <= slen:
            if p_n * d_n < 0.0 or abs(p_n) < 1e-9:
                return 0.0
        elif abs(d_n) > 1e-12:
            for sgn in (-1.0, 1.0):
                t_hit = (sgn * rad - p_n) / d_n
                if 0.0 <= t_hit < best:
                    u_hit = p_u + t_hit * d_u
                    if 0.0 <= u_hit <= slen:
                        best = t_hit
    return best


@njit(cache=True, nogil=True)
def _nb_ray_circle_rim_hit(ox: float, oy: float, dx: float, dy: float, max_t: float, lim_r: float) -> float:
    b = 2.0 * (ox * dx + oy * dy)
    c = ox * ox + oy * oy - lim_r * lim_r
    if c >= 0.0:
        if b >= 0.0:
            return 0.0
        disc = b * b - 4.0 * c
        if disc < 0.0:
            return max_t
        t_far = 0.5 * (-b + math.sqrt(disc))
        if 0.0 < t_far < max_t:
            return t_far
        return max_t
    disc = b * b - 4.0 * c
    if disc < 0.0:
        return max_t
    t_hit = 0.5 * (-b + math.sqrt(disc))
    if 0.0 <= t_hit < max_t:
        return t_hit
    return max_t


@njit(cache=True, nogil=True)
def _nb_update_whiskers(
    out_dists: np.ndarray,
    ox: float, oy: float, hd: float,
    body_angles: np.ndarray,
    r_max: float, dish_r: float,
    wall_arr: np.ndarray,
) -> None:
    n_w = wall_arr.shape[0]
    for k in range(body_angles.shape[0]):
        ray_ang = hd + body_angles[k]
        dx = math.cos(ray_ang)
        dy = math.sin(ray_ang)
        best = _nb_ray_circle_rim_hit(ox, oy, dx, dy, r_max, dish_r)
        for i in range(n_w):
            t_hit = _nb_ray_capsule_hit(
                ox, oy, dx, dy, best,
                wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3], wall_arr[i, 4],
            )
            if t_hit < best:
                best = t_hit
        if best < 0.0:
            best = 0.0
        elif best > r_max:
            best = r_max
        out_dists[k] = best


@njit(cache=True, nogil=True)
def _nb_point_to_segment(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> tuple[float, float, float]:
    dx = x2 - x1
    dy = y2 - y1
    l2 = dx * dx + dy * dy
    if l2 <= 1e-14:
        return math.hypot(px - x1, py - y1), x1, y1
    t = ((px - x1) * dx + (py - y1) * dy) / l2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    cx = x1 + t * dx
    cy = y1 + t * dy
    return math.hypot(px - cx, py - cy), cx, cy


@njit(cache=True, nogil=True)
def _nb_sweep_once(
    ox: float, oy: float, dx: float, dy: float,
    ra: float, dish_r: float, wall_arr: np.ndarray,
) -> tuple[float, float, bool, float, float]:
    dist = math.hypot(dx, dy)
    if dist <= 1e-12:
        return ox, oy, False, 0.0, 0.0
    ux = dx / dist
    uy = dy / dist
    lim_r = dish_r - ra

    best_t = dist
    hit_kind = 0
    hit_idx = -1

    t_rim = _nb_ray_circle_rim_hit(ox, oy, ux, uy, best_t, lim_r)
    if t_rim < best_t:
        best_t = t_rim
        hit_kind = 1

    n_w = wall_arr.shape[0]
    for i in range(n_w):
        r_eff = ra + wall_arr[i, 4]
        t_w = _nb_ray_capsule_hit(
            ox, oy, ux, uy, best_t,
            wall_arr[i, 0], wall_arr[i, 1], wall_arr[i, 2], wall_arr[i, 3], r_eff,
        )
        if t_w < best_t:
            best_t = t_w
            hit_kind = 2
            hit_idx = i

    if hit_kind == 0:
        return ox + dx, oy + dy, False, 0.0, 0.0

    t_safe = max(0.0, best_t * 0.96)
    nx = ox + t_safe * ux
    ny = oy + t_safe * uy
    rem = max(0.0, dist - t_safe)

    if hit_kind == 1:
        rr = max(1e-9, math.hypot(nx, ny))
        norm_x = -nx / rr
        norm_y = -ny / rr
    else:
        _, cx, cy = _nb_point_to_segment(
            nx, ny,
            wall_arr[hit_idx, 0], wall_arr[hit_idx, 1],
            wall_arr[hit_idx, 2], wall_arr[hit_idx, 3],
        )
        dd = math.hypot(nx - cx, ny - cy)
        if dd > 1e-9:
            norm_x = (nx - cx) / dd
            norm_y = (ny - cy) / dd
        else:
            wx = wall_arr[hit_idx, 2] - wall_arr[hit_idx, 0]
            wy = wall_arr[hit_idx, 3] - wall_arr[hit_idx, 1]
            wl = max(1e-9, math.hypot(wx, wy))
            norm_x = -wy / wl
            norm_y = wx / wl

    rdx = rem * ux
    rdy = rem * uy
    vn = rdx * norm_x + rdy * norm_y
    if vn < 0.0:
        rdx -= vn * norm_x
        rdy -= vn * norm_y
    return nx, ny, True, rdx, rdy


def _make_orthonormal_complex_bank(rng: np.random.Generator, n_patterns: int, dim: int) -> np.ndarray:
    """Generate strictly mutually orthonormal complex vectors (`n_patterns <= dim` guarantees 0.0 cross-talk!)."""
    _require(n_patterns <= dim, f"Requested {n_patterns} orthonormal vectors in dim={dim}; aliasing forbidden!")
    raw = rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim))
    q, _ = np.linalg.qr(raw)
    out = np.ascontiguousarray(q.T[:n_patterns], dtype=np.complex128)
    for i in range(n_patterns):
        nrm = float(np.linalg.norm(out[i]))
        out[i] = out[i] / max(1e-12, nrm)
    return out


# ---------------------------------------------------------------------------
# World Configuration & Stage 8 Procedural Labyrinth World
# ---------------------------------------------------------------------------
@dataclass
class D428WorldConfig:
    preset: str = "rat_labyrinth_8x8"
    rotation_rad: float = 0.0
    dish_radius: float = 1.54
    dt_world: float = 0.05
    amoeba_radius: float = 0.032
    wall_half_thickness: float = 0.008
    whisker_range: float = 0.22
    scent_range: float = 0.30
    landmark_range: float = 0.30
    landmark_ray_range: float = 0.54
    sigma_odom: float = 0.0045
    sigma_gyro: float = 0.011
    regime_noise_std: float = 0.0
    regime_dropout_prob: float = 0.0
    regime_dropout_amp: float = 0.12
    initial_viability: float = 1.90
    min_viability: float = 0.0
    max_viability: float = 2.40
    think_wait_cost: float = 0.0010
    act_thrust_cost: float = 0.0032
    goal_gain: float = 0.72
    nutrient_gain: float = 0.30
    toxin_penalty: float = -0.36
    toxin_knockback: float = 0.09
    toxin_cooldown_ticks: int = 12
    entity_capture_radius: float = 0.082
    thrust_step_speed: float = 1.52
    max_turn_rad: float = 0.44
    starvation_enabled: bool = True
    permute_banks: bool = True

    def __post_init__(self) -> None:
        _require(self.preset in MAZE_PRESETS, f"Unknown maze preset: {self.preset!r}")
        _require(self.dish_radius > 0.5, "Invalid dish_radius")
        _require(0.01 <= self.amoeba_radius <= 0.08, "Invalid amoeba_radius")
        _require(0.004 <= self.wall_half_thickness <= 0.03, "Invalid wall_half_thickness")
        _require(self.sigma_odom > 0.0 and self.sigma_gyro > 0.0, "Odometry and gyro noise must be > 0")
        _require(self.regime_noise_std >= 0.0, "regime_noise_std must be >= 0")
        _require(0.0 <= self.regime_dropout_prob <= 0.9, "Invalid regime_dropout_prob")


class GrandLabyrinthWorld:
    """
    Strictly egocentric, zero-(x,y)-GPS, tunnel-proof continuous 2D Procedural Labyrinth World (`d428`).
    Every seed constructs a fresh Kruskal union-find spanning-tree maze with ZERO BFS/DFS/A*!
    """

    def __init__(self, seed: int, config: D428WorldConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D428WorldConfig()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261130, 94801, self.seed])
        self._reg_noise_rng = np.random.default_rng([20261130, 94802, self.seed])

        if self.cfg.permute_banks:
            perm_rng = np.random.default_rng([20261130, 94803, self.seed])
            perm = [int(v) for v in perm_rng.permutation(N_CHEM_BANKS)]
        else:
            perm = [0, 1, 2, 3]
        self.bank_perm: tuple[int, int, int, int] = (perm[0], perm[1], perm[2], perm[3])
        self.role_to_bank: dict[str, int] = {
            "goal": perm[0],
            "nutrient": perm[1],
            "toxin": perm[2],
            "pad_alpha": perm[3],
            "pad_beta": perm[3],
            "neutral_scent": perm[1],
        }

        tex_rng = np.random.default_rng([20261130, 94807, self.seed])
        self._lm_iso_bank = _make_orthonormal_complex_bank(tex_rng, N_LM_ISO_DIM, N_LM_ISO_DIM)
        self._lm_ori_bank = _make_orthonormal_complex_bank(tex_rng, N_LM_ORI_DIM, N_LM_ORI_DIM)

        reg_rng = np.random.default_rng([20261130, 94809, self.seed])
        self._regime_bank = _make_orthonormal_complex_bank(reg_rng, MAX_WORLD_REGIMES, N_REGIME_DIM)

        self.walls: list[dict[str, Any]] = []
        self._active_wall_arr: np.ndarray = np.zeros((0, 5), dtype=np.float64)
        self.entities: list[dict[str, Any]] = []
        self.landmarks: list[dict[str, Any]] = []
        self._start_local: tuple[float, float] = (0.0, 0.0)
        self._start_heading_local: float = 0.0
        self._initial_entities: list[dict[str, Any]] = []
        self._next_wall_id: int = 1
        self._next_ent_id: int = 1
        self._next_lm_id: int = 1

        self.maze_grid_n: int = 8
        self.maze_half: float = 0.80
        self.maze_cell_w: float = 0.20
        self.open_edges: set[tuple[str, int, int]] = set()
        self.interior_wall_count: int = 0
        self.initial_interior_wall_count: int = 0

        self.x: float = 0.0
        self.y: float = 0.0
        self.heading: float = 0.0
        self.ego_odom: tuple[float, float, float] = (0.0, 0.0, 0.0)
        self.current_regime: int = 0

        self.viability: float = float(self.cfg.initial_viability)
        self.unclamped_net_viability: float = 0.0
        self.energy_spent_total: float = 0.0
        self.reward_gained_total: float = 0.0
        self.starved: bool = False
        self.step_count: int = 0
        self.last_outcome: float = 0.0
        self.last_wall_contact: bool = False
        self.last_capture_kind: str | None = None
        self.last_capture_tag: str = ""
        self.wall_crossings_count: int = 0
        self.ticks_verified_zero_crossings: int = 0
        self.legs_verified_zero_crossings: int = 0

        self.trigger_activations: int = 0
        self.trigger_direct_reward_total: float = 0.0
        self.goal_captures: int = 0
        self.nutrient_captures: int = 0
        self.toxin_hits: int = 0
        self.obsolete_decoy_visits: int = 0
        self.think_ticks: int = 0
        self.act_ticks: int = 0
        self.path_length_total: float = 0.0
        self.capture_steps: list[int] = []

        # Preset-specific stateful hooks (for tasks & Pillar 2 Observatory read-only controls)
        self._reloc_targets_local: list[tuple[float, float]] = []
        self._reloc_index: int = 0
        self._shortcut_wall: dict[str, Any] | None = None
        self._phase1_goal_world: tuple[float, float] = (0.0, 0.0)
        self.visited_old_goal_zone: bool = False

        self._tolman_block_wall: dict[str, Any] | None = None
        self._tolman_open_wall: dict[str, Any] | None = None
        self.tolman_rewired: bool = False

        self.quest_stage: str = "init"  # "init" | "door_a_open" | "vault_open"
        self.foraging_phase: int = 0
        self.foraging_bank_order: tuple[int, int, int, int] = self.bank_perm

        self._whisker_dists = np.full(N_WHISKERS, float(self.cfg.whisker_range), dtype=np.float64)
        self._setup_preset(self.cfg.preset)
        self._apply_regime_barriers(0)
        self.initial_interior_wall_count = int(self.interior_wall_count)
        self._initial_entities = copy.deepcopy(self.entities)
        self._update_whiskers()

    def _cell_center_local(self, cell: tuple[int, int]) -> tuple[float, float]:
        return (
            -self.maze_half + (float(cell[0]) + 0.5) * self.maze_cell_w,
            -self.maze_half + (float(cell[1]) + 0.5) * self.maze_cell_w,
        )

    def _rebuild_active_wall_arr(self) -> None:
        rows = [
            [float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]), float(w["thickness"])]
            for w in self.walls
            if w.get("active", True)
        ]
        if rows:
            self._active_wall_arr = np.asarray(rows, dtype=np.float64)
        else:
            self._active_wall_arr = np.zeros((0, 5), dtype=np.float64)
        self.interior_wall_count = sum(1 for w in self.walls if w.get("is_interior", True) and w.get("active", True))

    def _apply_regime_barriers(self, new_regime: int) -> None:
        self.current_regime = int(new_regime)
        for w in self.walls:
            open_regs = w.get("open_regimes")
            if open_regs is not None:
                w["active"] = (self.current_regime not in open_regs)
        self._rebuild_active_wall_arr()
        self._update_whiskers()

    def _add_wall_local(
        self,
        u1: float, v1: float, u2: float, v2: float,
        *,
        open_regimes: tuple[int, ...] | None = None,
        active: bool = True,
        is_interior: bool = True,
        tag: str = "",
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x1, y1 = _rot_pt(u1, v1, ang)
        x2, y2 = _rot_pt(u2, v2, ang)
        seg = {
            "id": int(self._next_wall_id),
            "x1": float(x1), "y1": float(y1),
            "x2": float(x2), "y2": float(y2),
            "thickness": float(self.cfg.wall_half_thickness),
            "open_regimes": open_regimes,
            "active": bool(active),
            "is_interior": bool(is_interior),
            "tag": str(tag),
        }
        self._next_wall_id += 1
        self.walls.append(seg)
        return seg

    def _add_entity_local(
        self,
        kind: str, u: float, v: float,
        *,
        bank_override: int | None = None,
        value_override: float | None = None,
        pad_label: str = "",
        tag: str = "",
    ) -> dict[str, Any]:
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        if value_override is not None:
            val = float(value_override)
        elif kind == "goal":
            val = float(self.cfg.goal_gain)
        elif kind == "nutrient":
            val = float(self.cfg.nutrient_gain)
        elif kind == "toxin":
            val = float(self.cfg.toxin_penalty)
        else:
            val = 0.0
        bank_idx = int(bank_override) if bank_override is not None else int(self.role_to_bank.get(kind, 0))
        ent = {
            "id": int(self._next_ent_id),
            "kind": str(kind),
            "bank": bank_idx,
            "x": float(x), "y": float(y),
            "u_local": float(u), "v_local": float(v),
            "value": float(val),
            "active": True,
            "cooldown": 0,
            "pad_label": str(pad_label),
            "tag": str(tag),
        }
        self._next_ent_id += 1
        self.entities.append(ent)
        return ent

    def _add_landmark_local(self, u: float, v: float, pattern_idx: int, grain_local: float = 0.0) -> dict[str, Any]:
        _require(0 <= int(pattern_idx) < N_LM_ISO_DIM, f"Landmark pattern_idx={pattern_idx} exceeds orthonormal dim {N_LM_ISO_DIM}")
        ang = float(self.cfg.rotation_rad)
        x, y = _rot_pt(u, v, ang)
        p_idx = int(pattern_idx)
        lm = {
            "id": int(self._next_lm_id),
            "pattern_idx": p_idx,
            "x": float(x), "y": float(y),
            "u_local": float(u), "v_local": float(v),
            "iso_vec": self._lm_iso_bank[p_idx],
            "ori_vec": self._lm_ori_bank[p_idx],
            "grain_ang": _wrap_angle(ang + float(grain_local)),
        }
        self._next_lm_id += 1
        self.landmarks.append(lm)
        return lm

    def _add_outer_box(self, half: float) -> None:
        self._add_wall_local(-half, -half, +half, -half, is_interior=False)
        self._add_wall_local(+half, -half, +half, +half, is_interior=False)
        self._add_wall_local(+half, +half, -half, +half, is_interior=False)
        self._add_wall_local(-half, +half, -half, -half, is_interior=False)

    def _set_start_local(self, u: float, v: float, heading_local: float) -> None:
        self._start_local = (float(u), float(v))
        self._start_heading_local = float(heading_local)
        ang = float(self.cfg.rotation_rad)
        self.x, self.y = _rot_pt(u, v, ang)
        self.heading = _wrap_angle(ang + float(heading_local))

    def _heading_to_open_neighbor(self, cell: tuple[int, int], n_cells: int, open_edges: set[tuple[str, int, int]]) -> float:
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nc = (cell[0] + di, cell[1] + dj)
            if 0 <= nc[0] < n_cells and 0 <= nc[1] < n_cells:
                if _canon_edge(cell, nc) in open_edges:
                    return math.atan2(float(dj), float(di))
        return 0.0

    def _build_grid_walls(
        self,
        n_cells: int,
        half: float,
        open_edges: set[tuple[str, int, int]],
        barrier_edges: dict[tuple[str, int, int], tuple[int, ...]] | None = None,
        tagged_edges: dict[tuple[str, int, int], str] | None = None,
        initially_inactive_edges: set[tuple[str, int, int]] | None = None,
    ) -> dict[str, dict[str, Any]]:
        cell_w = (2.0 * half) / float(n_cells)
        b_map = barrier_edges or {}
        t_map = tagged_edges or {}
        inact = initially_inactive_edges or set()
        tagged_walls: dict[str, dict[str, Any]] = {}

        for ci in range(n_cells - 1):
            for cj in range(n_cells):
                e = ("V", ci, cj)
                if e in open_edges and e not in t_map and e not in inact:
                    continue
                u = -half + float(ci + 1) * cell_w
                v1 = -half + float(cj) * cell_w
                v2 = -half + float(cj + 1) * cell_w
                tg = t_map.get(e, "")
                is_act = (e not in inact) and (e not in open_edges)
                seg = self._add_wall_local(
                    u, v1, u, v2,
                    open_regimes=b_map.get(e),
                    active=is_act,
                    is_interior=True,
                    tag=tg,
                )
                if tg:
                    tagged_walls[tg] = seg

        for ci in range(n_cells):
            for cj in range(n_cells - 1):
                e = ("H", ci, cj)
                if e in open_edges and e not in t_map and e not in inact:
                    continue
                v = -half + float(cj + 1) * cell_w
                u1 = -half + float(ci) * cell_w
                u2 = -half + float(ci + 1) * cell_w
                tg = t_map.get(e, "")
                is_act = (e not in inact) and (e not in open_edges)
                seg = self._add_wall_local(
                    u1, v, u2, v,
                    open_regimes=b_map.get(e),
                    active=is_act,
                    is_interior=True,
                    tag=tg,
                )
                if tg:
                    tagged_walls[tg] = seg

        return tagged_walls

    def _place_orthonormal_landmarks(
        self,
        n_cells: int,
        start_cell: tuple[int, int],
        exclude_cells: set[tuple[int, int]],
        max_landmarks: int = 50,
    ) -> None:
        """
        Place up to `max_landmarks <= 52` strictly mutually orthonormal landmarks on a
        checkerboard `(ci + cj) % 2 == (s_i + s_j) % 2` lattice across the procedural grid
        (NEVER placing a beacon on an exact goal coordinate), so every corridor cell is within
        1 step of a line-of-sight orthonormal spatial anchor with ZERO aliasing!
        """
        lm_idx = 0
        su, sv = self._cell_center_local(start_cell)
        self._add_landmark_local(su, sv, lm_idx, grain_local=0.0)
        lm_idx += 1

        parity = (start_cell[0] + start_cell[1]) % 2
        for ci in range(n_cells):
            for cj in range(n_cells):
                if lm_idx >= min(max_landmarks, N_LM_ISO_DIM):
                    break
                if (ci + cj) % 2 != parity:
                    continue
                c = (ci, cj)
                if c == start_cell or c in exclude_cells:
                    continue
                lu, lv = self._cell_center_local(c)
                self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
                lm_idx += 1

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self.open_edges = set()
        self.quest_stage = "init"
        self.tolman_rewired = False
        self.visited_old_goal_zone = False
        self._reloc_targets_local = []
        self._reloc_index = 0
        self._shortcut_wall = None
        self._tolman_block_wall = None
        self._tolman_open_wall = None

        if preset == "rat_labyrinth_8x8":
            self._build_rat_labyrinth_8x8()
        elif preset == "causal_quest_8x8":
            self._build_causal_quest_8x8()
        elif preset == "grand_gauntlet_10x10":
            self._build_grand_gauntlet_10x10()
        elif preset == "branching_deadend_8x8":
            self._build_branching_deadend_8x8()
        elif preset == "tolman_rewiring_8x8":
            self._build_tolman_rewiring_8x8()
        elif preset == "full_stack_survival_8x8":
            self._build_full_stack_survival_8x8()
        else:
            raise ValueError(f"Unsupported preset: {preset!r}")

    # ------------------------------------------------------------------
    # Preset 1 (`GL1`): Random 8x8 Braided Rat Labyrinth + Secret Relocation
    # ------------------------------------------------------------------
    def _build_rat_labyrinth_8x8(self) -> None:
        n_cells = 8
        half = 0.80
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94811, self.seed])

        # Pure Kruskal spanning tree on 8x8 (49 interior walls), then select a random corner
        # Start with guaranteed Phase-1 branch & sealed Phase-2 shortcut branch right off Start!
        corners = [(0, 0), (n_cells - 1, 0), (n_cells - 1, n_cells - 1), (0, n_cells - 1)]
        c_idx = int(maze_rng.integers(0, 4))
        start_cell = corners[c_idx]
        goal1_cell = corners[(c_idx + 2) % 4]

        # The two orthogonal neighbor cells adjacent to corner `start_cell`:
        di_s = 1 if start_cell[0] == 0 else -1
        dj_s = 1 if start_cell[1] == 0 else -1
        nb_a = (start_cell[0] + di_s, start_cell[1])
        nb_b = (start_cell[0], start_cell[1] + dj_s)
        if int(maze_rng.integers(0, 2)) == 1:
            nb_a, nb_b = nb_b, nb_a
        # Build Kruskal tree with edge (start_cell, nb_b) excluded during Phase 1 (sealed shortcut door!)
        # and edge (start_cell, nb_a) forced open so Phase 1 MUST exit via nb_a!
        e_phase1_stem = _canon_edge(start_cell, nb_a)
        e_shortcut = _canon_edge(start_cell, nb_b)

        edges = _all_grid_edges(n_cells)
        perm = maze_rng.permutation(len(edges))
        uf = UnionFind(n_cells * n_cells)
        open_edges: set[tuple[str, int, int]] = set()
        closed_pairs: list[tuple[tuple[int, int], tuple[int, int]]] = []
        deg = np.zeros((n_cells, n_cells), dtype=np.int32)

        # Force Phase-1 stem open first
        uf.union(start_cell[0] * n_cells + start_cell[1], nb_a[0] * n_cells + nb_a[1])
        open_edges.add(e_phase1_stem)
        deg[start_cell[0], start_cell[1]] += 1
        deg[nb_a[0], nb_a[1]] += 1

        for idx in perm:
            c1, c2 = edges[int(idx)]
            ce = _canon_edge(c1, c2)
            if ce in (e_phase1_stem, e_shortcut):
                continue
            if uf.union(c1[0] * n_cells + c1[1], c2[0] * n_cells + c2[1]):
                open_edges.add(ce)
                deg[c1[0], c1[1]] += 1
                deg[c2[0], c2[1]] += 1
            else:
                closed_pairs.append((c1, c2))
        _require(uf.n_components == 1, f"GL1 Kruskal tree disconnected: {uf.n_components}")

        # Add 1 dead-end braiding opening strictly away from start_cell (~48 interior walls in Phase 1!)
        for c1, c2 in closed_pairs:
            if start_cell in (c1, c2):
                continue
            if deg[c1[0], c1[1]] == 1 or deg[c2[0], c2[1]] == 1:
                open_edges.add(_canon_edge(c1, c2))
                break

        self.open_edges = set(open_edges)
        tagged = self._build_grid_walls(n_cells, half, self.open_edges, tagged_edges={e_shortcut: "shortcut_wall"})
        self._shortcut_wall = tagged["shortcut_wall"]

        # Phase-2 relocated Goal sits 5-7 cells along the nb_b side of the procedural maze
        # (far enough that high-dissipation psi decays at start, yet >2x shorter via the opened shortcut!)
        cand_p2 = [
            (ci, cj)
            for ci in range(n_cells)
            for cj in range(n_cells)
            if 5 <= (abs(ci - nb_b[0]) + abs(cj - nb_b[1])) <= 7
            and (abs(ci - nb_b[0]) + abs(cj - nb_b[1])) < (abs(ci - nb_a[0]) + abs(cj - nb_a[1]))
            and (ci, cj) not in (start_cell, goal1_cell, nb_a, nb_b)
        ]
        if not cand_p2:
            cand_p2 = [(nb_b[0], nb_b[1] + 4 * dj_s) if nb_b[0] == start_cell[0] else (nb_b[0] + 4 * di_s, nb_b[1])]
        goal2_cell = cand_p2[int(maze_rng.integers(0, len(cand_p2)))]

        su, sv = self._cell_center_local(start_cell)
        au, av = self._cell_center_local(nb_a)
        self._set_start_local(su, sv, math.atan2(av - sv, au - su))

        g1u, g1v = self._cell_center_local(goal1_cell)
        g2u, g2v = self._cell_center_local(goal2_cell)
        self._add_entity_local("goal", g1u, g1v, tag="phase1_goal")
        self._phase1_goal_world = _rot_pt(g1u, g1v, float(self.cfg.rotation_rad))
        self._reloc_targets_local = [(g2u, g2v), (g1u, g1v)]

        # Place orthonormal landmarks at start_cell, nb_a (Phase-1 branch), nb_b (Phase-2 shortcut branch),
        # plus checkerboard across the rest of the 8x8 maze (strictly off exact goal coordinates!)
        lm_idx = 0
        for special_c in (start_cell, nb_a, nb_b):
            lu, lv = self._cell_center_local(special_c)
            self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
            lm_idx += 1
        parity = (start_cell[0] + start_cell[1]) % 2
        for ci in range(n_cells):
            for cj in range(n_cells):
                if lm_idx >= 34:
                    break
                c = (ci, cj)
                if c in (start_cell, nb_a, nb_b, goal1_cell, goal2_cell):
                    continue
                if (ci + cj) % 2 != parity:
                    continue
                lu, lv = self._cell_center_local(c)
                self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
                lm_idx += 1

    def relocate_goal_phase2(self) -> bool:
        """Open Phase-2 shortcut (if present) and secretly relocate Goal to closer pocket."""
        if self._shortcut_wall is not None:
            self._shortcut_wall["active"] = False
            self._rebuild_active_wall_arr()
            self._update_whiskers()
        if not self._reloc_targets_local:
            return False
        u, v = self._reloc_targets_local[self._reloc_index % len(self._reloc_targets_local)]
        self._reloc_index += 1
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(u, v, ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(u)
                    e["v_local"] = float(v)
                    e["active"] = True
                    e["tag"] = f"reloc_{self._reloc_index}"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 2 (`GL2`): Random 8x8 Multi-Door Causal Quest (Switch A -> Door A -> Switch B -> Door B -> Vault)
    # ------------------------------------------------------------------
    def _build_causal_quest_8x8(self) -> None:
        n_cells = 8
        half = 0.80
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94821, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)

        def _map_cell(ci: int, cj: int) -> tuple[int, int]:
            u, v = ci, cj
            if flip_u:
                u = n_cells - 1 - u
            for _ in range(rot_q):
                u, v = n_cells - 1 - v, u
            return (u, v)

        # Pure algebraic 3-zone partition: Zone 0 (24 cells), Zone 1 (24 cells), Zone 2 (16 cells)
        zone_of: dict[tuple[int, int], int] = {}
        zone_cells: list[list[tuple[int, int]]] = [[], [], []]
        for ci in range(n_cells):
            for cj in range(n_cells):
                mc = _map_cell(ci, cj)
                z = 0 if ci <= 2 else (1 if ci <= 5 else 2)
                zone_of[mc] = z
                zone_cells[z].append(mc)

        edges = _all_grid_edges(n_cells)
        perm = maze_rng.permutation(len(edges))
        uf = UnionFind(n_cells * n_cells)
        open_edges: set[tuple[str, int, int]] = set()
        intra_closed: list[tuple[tuple[int, int], tuple[int, int]]] = []
        bridge_01: list[tuple[tuple[int, int], tuple[int, int]]] = []
        bridge_12: list[tuple[tuple[int, int], tuple[int, int]]] = []

        for idx in perm:
            c1, c2 = edges[int(idx)]
            z1, z2 = zone_of[c1], zone_of[c2]
            if z1 == z2:
                u = c1[0] * n_cells + c1[1]
                v = c2[0] * n_cells + c2[1]
                if uf.union(u, v):
                    open_edges.add(_canon_edge(c1, c2))
                else:
                    intra_closed.append((c1, c2))
            elif (z1, z2) in ((0, 1), (1, 0)):
                bridge_01.append((c1, c2))
            elif (z1, z2) in ((1, 2), (2, 1)):
                bridge_12.append((c1, c2))

        _require(uf.n_components == 3, f"Causal quest expected 3 union-find zones, got {uf.n_components}")

        # 2 intra-zone braiding openings (strictly within zones so doors are NEVER bypassed!)
        for c1, c2 in intra_closed[:2]:
            open_edges.add(_canon_edge(c1, c2))

        door_a_pair = bridge_01[int(maze_rng.integers(0, len(bridge_01)))]
        door_b_pair = bridge_12[int(maze_rng.integers(0, len(bridge_12)))]
        door_a_edge = _canon_edge(*door_a_pair)
        door_b_edge = _canon_edge(*door_b_pair)
        self.open_edges = set(open_edges) | {door_a_edge, door_b_edge}

        barrier_edges = {
            door_a_edge: (1, 2),
            door_b_edge: (2,),
        }
        tagged_edges = {
            door_a_edge: "door_a",
            door_b_edge: "door_b",
        }
        self._build_grid_walls(n_cells, half, open_edges, barrier_edges=barrier_edges, tagged_edges=tagged_edges)

        # Place Start in Zone 0 near Door A, Switch A in Zone 0 separated from Start,
        # Switch B in Zone 1, and Vault Goal in Zone 2!
        da_z0 = door_a_pair[0] if zone_of[door_a_pair[0]] == 0 else door_a_pair[1]
        da_z1 = door_a_pair[1] if zone_of[door_a_pair[1]] == 1 else door_a_pair[0]
        db_z2 = door_b_pair[1] if zone_of[door_b_pair[1]] == 2 else door_b_pair[0]

        start_cands = [c for c in zone_cells[0] if 1 <= (abs(c[0] - da_z0[0]) + abs(c[1] - da_z0[1])) <= 3]
        start_cell = start_cands[int(maze_rng.integers(0, len(start_cands)))] if start_cands else zone_cells[0][0]
        sw_a_cell = max(zone_cells[0], key=lambda c: abs(c[0] - start_cell[0]) + abs(c[1] - start_cell[1]))
        sw_b_cell = max(zone_cells[1], key=lambda c: abs(c[0] - da_z1[0]) + abs(c[1] - da_z1[1]))
        vault_cell = max(zone_cells[2], key=lambda c: abs(c[0] - db_z2[0]) + abs(c[1] - db_z2[1]))

        su, sv = self._cell_center_local(start_cell)
        self._set_start_local(su, sv, self._heading_to_open_neighbor(start_cell, n_cells, open_edges))

        au, av = self._cell_center_local(sw_a_cell)
        bu, bv = self._cell_center_local(sw_b_cell)
        vu, vv = self._cell_center_local(vault_cell)
        self._add_entity_local("pad_alpha", au, av, value_override=0.0, pad_label="alpha", tag="switch_a")
        self._add_entity_local("pad_beta", bu, bv, value_override=0.0, pad_label="beta", tag="switch_b")
        self._add_entity_local("goal", vu, vv, tag="vault_goal")
        self._reloc_targets_local = [(vu, vv)]

        self._place_orthonormal_landmarks(n_cells, start_cell, {sw_a_cell, sw_b_cell, vault_cell}, max_landmarks=32)

    # ------------------------------------------------------------------
    # Preset 3 (`GL3`): Random 10x10 Grand Braided Gauntlet (78 Interior Walls)
    # ------------------------------------------------------------------
    def _build_grand_gauntlet_10x10(self) -> None:
        n_cells = 10
        half = 0.96
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94831, self.seed])

        # 10x10 spanning tree has (10-1)^2 = 81 walls; 3 braided openings -> exact 78 interior walls!
        spec = build_kruskal_spanning_tree(n_cells, maze_rng, n_braid_openings=3, prefer_deadend_braid=True)
        self.open_edges = set(spec["open_edges"])
        self._build_grid_walls(n_cells, half, self.open_edges)

        corners = [(0, 0), (n_cells - 1, 0), (n_cells - 1, n_cells - 1), (0, n_cells - 1)]
        c_idx = int(maze_rng.integers(0, 4))
        start_cell = corners[c_idx]
        goal_cell = corners[(c_idx + 2) % 4]

        su, sv = self._cell_center_local(start_cell)
        self._set_start_local(su, sv, self._heading_to_open_neighbor(start_cell, n_cells, self.open_edges))
        gu, gv = self._cell_center_local(goal_cell)
        self._add_entity_local("goal", gu, gv, tag="grand_goal")

        # Place 3 nutrients on interior corridor cells and 3 toxins strictly on non-blocking
        # degree-1 dead-end alcoves (`deg == 1`, algebraically NEVER a cut-vertex!)
        deg = spec["deg"]
        interior_pool = [
            (ci, cj)
            for ci in range(n_cells)
            for cj in range(n_cells)
            if (abs(ci - start_cell[0]) + abs(cj - start_cell[1])) >= 3
            and (abs(ci - goal_cell[0]) + abs(cj - goal_cell[1])) >= 3
        ]
        perm_p = maze_rng.permutation(len(interior_pool))
        used_ent: set[tuple[int, int]] = {start_cell, goal_cell}
        placed_nut = 0
        for idx in perm_p:
            c = interior_pool[int(idx)]
            if any(abs(c[0] - u[0]) + abs(c[1] - u[1]) <= 2 for u in used_ent):
                continue
            cu, cv = self._cell_center_local(c)
            self._add_entity_local("nutrient", cu, cv, tag=f"nut_{placed_nut}")
            placed_nut += 1
            used_ent.add(c)
            if placed_nut >= 3:
                break

        deadend_pool = [
            c for c in interior_pool
            if int(deg[c[0], c[1]]) == 1 and c not in used_ent
        ]
        perm_d = maze_rng.permutation(len(deadend_pool))
        placed_tox = 0
        for idx in perm_d:
            c = deadend_pool[int(idx)]
            if any(abs(c[0] - u[0]) + abs(c[1] - u[1]) <= 1 for u in used_ent):
                continue
            cu, cv = self._cell_center_local(c)
            self._add_entity_local("toxin", cu, cv, tag=f"tox_{placed_tox}")
            placed_tox += 1
            used_ent.add(c)
            if placed_tox >= 3:
                break

        self._reloc_targets_local = [self._cell_center_local(corners[(c_idx + 1) % 4]), self._cell_center_local(corners[(c_idx + 3) % 4])]
        # Up to 49 checkerboard orthonormal landmarks in 52D space (ZERO aliasing across 10x10!)
        self._place_orthonormal_landmarks(n_cells, start_cell, {goal_cell}, max_landmarks=50)

    # ------------------------------------------------------------------
    # Preset 4 (`GL4`): Random 8x8 Deep Branching Dead-Ends (2x2 Factorial: GradSM x Chiral Omega)
    # ------------------------------------------------------------------
    def _build_branching_deadend_8x8(self) -> None:
        n_cells = 8
        half = 0.80
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94841, self.seed])

        # Pure Kruskal spanning tree (0 braiding -> exact 49 interior walls, maximal dead-end pockets!)
        spec = build_kruskal_spanning_tree(n_cells, maze_rng, n_braid_openings=0)
        self.open_edges = set(spec["open_edges"])
        self._build_grid_walls(n_cells, half, self.open_edges)

        # Start near central hub so multiple deep dead-end branches radiate outward
        center_cands = [(3, 3), (4, 3), (3, 4), (4, 4)]
        start_cell = center_cands[int(maze_rng.integers(0, len(center_cands)))]
        su, sv = self._cell_center_local(start_cell)
        self._set_start_local(su, sv, self._heading_to_open_neighbor(start_cell, n_cells, self.open_edges))

        # Collect degree-1 dead-end leaves separated across the 4 quadrants as secret relocation targets
        deg = spec["deg"]
        quad_leaves: list[list[tuple[int, int]]] = [[], [], [], []]
        for ci in range(n_cells):
            for cj in range(n_cells):
                if (ci, cj) == start_cell:
                    continue
                if int(deg[ci, cj]) == 1 and (abs(ci - start_cell[0]) + abs(cj - start_cell[1])) >= 3:
                    q_id = (0 if ci < 4 else 1) + (0 if cj < 4 else 2)
                    quad_leaves[q_id].append((ci, cj))

        target_cells: list[tuple[int, int]] = []
        quad_perm = [int(v) for v in maze_rng.permutation(4)]
        for q_id in quad_perm:
            if quad_leaves[q_id]:
                pick = max(quad_leaves[q_id], key=lambda c: abs(c[0] - start_cell[0]) + abs(c[1] - start_cell[1]))
                target_cells.append(pick)
        # Fallback to outer corners if any quadrant lacked a leaf
        for corner in ((0, 0), (7, 0), (7, 7), (0, 7)):
            if len(target_cells) >= 4:
                break
            if corner not in target_cells:
                target_cells.append(corner)

        self._reloc_targets_local = [self._cell_center_local(c) for c in target_cells]
        g0u, g0v = self._reloc_targets_local[0]
        self._add_entity_local("goal", g0u, g0v, tag="branch_0")
        self._reloc_index = 1

        # Place distinctive orthonormal landmarks in structured branch corridors (leaving some leaves blank!)
        self._place_orthonormal_landmarks(n_cells, start_cell, set(target_cells), max_landmarks=20)

    def set_branch_goal_index(self, idx: int) -> bool:
        if not self._reloc_targets_local:
            return False
        gi = int(idx) % len(self._reloc_targets_local)
        u, v = self._reloc_targets_local[gi]
        ang = float(self.cfg.rotation_rad)
        nx, ny = _rot_pt(u, v, ang)
        moved = False
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                if e["kind"] == "goal":
                    e["x"] = float(nx)
                    e["y"] = float(ny)
                    e["u_local"] = float(u)
                    e["v_local"] = float(v)
                    e["active"] = True
                    e["tag"] = f"branch_{gi}"
                    moved = True
        return moved

    # ------------------------------------------------------------------
    # Preset 5 (`GL5`): Random 8x8 Live Tolman Wall-Opening / Sealing Rewiring
    # ------------------------------------------------------------------
    def _build_tolman_rewiring_8x8(self) -> None:
        n_cells = 8
        half = 0.80
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94851, self.seed])

        spec = build_kruskal_spanning_tree(n_cells, maze_rng, n_braid_openings=0)
        corners = [(0, 0), (n_cells - 1, 0), (n_cells - 1, n_cells - 1), (0, n_cells - 1)]
        c_idx = int(maze_rng.integers(0, 4))
        start_cell = corners[c_idx]
        goal_cell = corners[(c_idx + 2) % 4]

        e_block, e_open = _find_cut_edge_and_bridge_union_find(
            n_cells, spec["tree_edges"], spec["closed_pairs"], start_cell, goal_cell, maze_rng,
        )
        self.open_edges = set(spec["open_edges"])
        tagged = self._build_grid_walls(
            n_cells, half, self.open_edges,
            tagged_edges={e_block: "tolman_block", e_open: "tolman_open"},
            initially_inactive_edges={e_block},
        )
        self._tolman_block_wall = tagged["tolman_block"]
        self._tolman_open_wall = tagged["tolman_open"]
        # Phase 1: e_block is OPEN (active=False), e_open is SEALED (active=True)
        self._tolman_block_wall["active"] = False
        self._tolman_open_wall["active"] = True

        su, sv = self._cell_center_local(start_cell)
        self._set_start_local(su, sv, self._heading_to_open_neighbor(start_cell, n_cells, self.open_edges))
        gu, gv = self._cell_center_local(goal_cell)
        self._add_entity_local("goal", gu, gv, tag="tolman_goal")
        self._reloc_targets_local = [(gu, gv)]

        self._place_orthonormal_landmarks(n_cells, start_cell, {goal_cell}, max_landmarks=32)

    def apply_tolman_rewiring(self) -> bool:
        """Live Tolman intervention: seal the Phase-1 corridor cut-wall and open the reconnecting detour wall!"""
        if self._tolman_block_wall is None or self._tolman_open_wall is None:
            return False
        self._tolman_block_wall["active"] = True
        self._tolman_open_wall["active"] = False
        self.tolman_rewired = True
        self._rebuild_active_wall_arr()
        self._update_whiskers()
        return True

    # ------------------------------------------------------------------
    # Preset 6 (`GL6`): Random 8x8 Full-Stack Non-Stationary Survival Labyrinth
    # ------------------------------------------------------------------
    def _build_full_stack_survival_8x8(self) -> None:
        n_cells = 8
        half = 0.80
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = (2.0 * half) / float(n_cells)
        self._add_outer_box(half)
        maze_rng = np.random.default_rng([20261130, 94861, self.seed])

        rot_q = int(maze_rng.integers(0, 4))
        flip_u = bool(int(maze_rng.integers(0, 2)) == 1)

        def _map_cell(ci: int, cj: int) -> tuple[int, int]:
            u, v = ci, cj
            if flip_u:
                u = n_cells - 1 - u
            for _ in range(rot_q):
                u, v = n_cells - 1 - v, u
            return (u, v)

        # 2-zone algebraic partition: Main Foraging Labyrinth (48 cells, cols 0..5) + Locked Vault (16 cells, cols 6..7)
        zone_of: dict[tuple[int, int], int] = {}
        zone_cells: list[list[tuple[int, int]]] = [[], []]
        for ci in range(n_cells):
            for cj in range(n_cells):
                mc = _map_cell(ci, cj)
                z = 0 if ci <= 5 else 1
                zone_of[mc] = z
                zone_cells[z].append(mc)

        edges = _all_grid_edges(n_cells)
        perm = maze_rng.permutation(len(edges))
        uf = UnionFind(n_cells * n_cells)
        open_edges: set[tuple[str, int, int]] = set()
        intra_closed: list[tuple[tuple[int, int], tuple[int, int]]] = []
        bridges: list[tuple[tuple[int, int], tuple[int, int]]] = []

        for idx in perm:
            c1, c2 = edges[int(idx)]
            if zone_of[c1] == zone_of[c2]:
                if uf.union(c1[0] * n_cells + c1[1], c2[0] * n_cells + c2[1]):
                    open_edges.add(_canon_edge(c1, c2))
                else:
                    intra_closed.append((c1, c2))
            else:
                bridges.append((c1, c2))

        _require(uf.n_components == 2, f"Full-stack survival expected 2 zones, got {uf.n_components}")
        for c1, c2 in intra_closed[:2]:
            open_edges.add(_canon_edge(c1, c2))

        v_door_pair = bridges[int(maze_rng.integers(0, len(bridges)))]
        v_door_edge = _canon_edge(*v_door_pair)
        self.open_edges = set(open_edges) | {v_door_edge}
        self._build_grid_walls(
            n_cells, half, open_edges,
            barrier_edges={v_door_edge: (1, 2)},
            tagged_edges={v_door_edge: "vault_door"},
        )

        # Pick Start near center of Zone 0, 3 shifting-bank stations, 2 toxins, Switch Pad, and Vault Goal!
        z0 = zone_cells[0]
        start_cell = min(z0, key=lambda c: abs(c[0] - 3) + abs(c[1] - 3))
        su, sv = self._cell_center_local(start_cell)
        self._set_start_local(su, sv, self._heading_to_open_neighbor(start_cell, n_cells, open_edges))

        b_a, b_b, b_tox, b_d = self.bank_perm[0], self.bank_perm[1], self.bank_perm[2], self.bank_perm[3]
        self.foraging_bank_order = (b_a, b_b, b_d, b_tox)

        used: set[tuple[int, int]] = {start_cell}
        z0_perm = [z0[int(i)] for i in maze_rng.permutation(len(z0))]

        def _pick_cell(min_d_start: int, min_d_used: int) -> tuple[int, int]:
            for c in z0_perm:
                if (abs(c[0] - start_cell[0]) + abs(c[1] - start_cell[1])) < min_d_start:
                    continue
                if any((abs(c[0] - u[0]) + abs(c[1] - u[1])) < min_d_used for u in used):
                    continue
                used.add(c)
                return c
            for c in z0_perm:
                if c not in used:
                    used.add(c)
                    return c
            return z0[0]

        c_a = _pick_cell(2, 2)
        c_b = _pick_cell(2, 2)
        c_d = _pick_cell(2, 2)
        c_sw = _pick_cell(2, 2)

        # Compute algebraic vertex degrees in Zone 0 so Toxins sit strictly in dead-end alcoves (never blocking passages!)
        deg_z0: dict[tuple[int, int], int] = {c: 0 for c in z0}
        for e_op in open_edges:
            a_c, b_c = _edge_cells(e_op)
            if a_c in deg_z0:
                deg_z0[a_c] += 1
            if b_c in deg_z0:
                deg_z0[b_c] += 1
        dead_z0 = [c for c in z0_perm if deg_z0.get(c, 0) == 1 and c not in used]
        tox_cells: list[tuple[int, int]] = []
        for c in dead_z0:
            if len(tox_cells) >= 2:
                break
            tox_cells.append(c)
            used.add(c)
        while len(tox_cells) < 2:
            tox_cells.append(_pick_cell(2, 2))
        c_tox1, c_tox2 = tox_cells[0], tox_cells[1]

        vd_z1 = v_door_pair[1] if zone_of[v_door_pair[1]] == 1 else v_door_pair[0]
        vault_cell = max(zone_cells[1], key=lambda c: abs(c[0] - vd_z1[0]) + abs(c[1] - vd_z1[1]))

        for cell, kind, b_id, val, tag in (
            (c_a, "goal", b_a, float(self.cfg.goal_gain), "bank_A"),
            (c_b, "neutral_scent", b_b, 0.0, "bank_B"),
            (c_d, "neutral_scent", b_d, 0.0, "bank_D"),
            (c_tox1, "toxin", b_tox, float(self.cfg.toxin_penalty), "bank_tox_1"),
            (c_tox2, "toxin", b_tox, float(self.cfg.toxin_penalty), "bank_tox_2"),
        ):
            eu, ev = self._cell_center_local(cell)
            self._add_entity_local(kind, eu, ev, bank_override=b_id, value_override=val, tag=tag)

        swu, swv = self._cell_center_local(c_sw)
        self._add_entity_local("pad_alpha", swu, swv, bank_override=b_d, value_override=0.0, pad_label="alpha", tag="vault_switch")
        vu, vv = self._cell_center_local(vault_cell)
        self._add_entity_local("goal", vu, vv, bank_override=b_a, value_override=float(self.cfg.goal_gain) + 0.15, tag="vault_goal")
        self._reloc_targets_local = [(vu, vv)]
        self.foraging_phase = 0

        self._place_orthonormal_landmarks(n_cells, start_cell, {c_a, c_b, c_d, vault_cell}, max_landmarks=32)

    def set_foraging_phase(self, phase_idx: int) -> None:
        p = int(phase_idx)
        _require(p in (0, 1, 2), f"Invalid foraging phase: {p}")
        self.foraging_phase = p
        b_a, b_b, b_d, _ = self.foraging_bank_order
        active_tag = ("bank_A", "bank_B", "bank_D")[p]
        active_bank = (b_a, b_b, b_d)[p]
        for lst in (self.entities, self._initial_entities):
            for e in lst:
                tg = str(e.get("tag", ""))
                if tg.startswith("bank_tox"):
                    e["kind"] = "toxin"
                    e["value"] = float(self.cfg.toxin_penalty)
                    e["active"] = True
                elif tg == "vault_goal":
                    e["kind"] = "goal"
                    e["bank"] = int(active_bank)
                    e["value"] = float(self.cfg.goal_gain) + 0.15
                    e["active"] = True
                elif tg == active_tag:
                    e["kind"] = "goal"
                    e["value"] = float(self.cfg.goal_gain)
                    e["active"] = True
                elif tg in ("bank_A", "bank_B", "bank_D"):
                    e["kind"] = "neutral_scent"
                    e["value"] = 0.0
                    e["active"] = True

    # ------------------------------------------------------------------
    # Respawn, Observation & Swept Continuous 2D Physics
    # ------------------------------------------------------------------
    def respawn_at_start(
        self,
        *,
        jitter_pos: float = 0.014,
        jitter_ang: float = 0.10,
        reset_entities: bool = True,
        reset_viability: bool = True,
        reset_regime: bool = True,
    ) -> None:
        if reset_regime:
            self._apply_regime_barriers(0)
        ang = float(self.cfg.rotation_rad)
        sx, sy = _rot_pt(self._start_local[0], self._start_local[1], ang)
        r_eff = float(self.cfg.amoeba_radius) + float(self.cfg.wall_half_thickness) + 0.010
        nx, ny = sx, sy
        if jitter_pos > 0.0:
            for _ in range(16):
                du = float(self.rng.uniform(-jitter_pos, jitter_pos))
                dv = float(self.rng.uniform(-jitter_pos, jitter_pos))
                cand_x = sx + du
                cand_y = sy + dv
                if math.hypot(cand_x, cand_y) > float(self.cfg.dish_radius) - float(self.cfg.amoeba_radius) - 0.02:
                    continue
                clear = True
                for i in range(self._active_wall_arr.shape[0]):
                    d, _, _ = _nb_point_to_segment(
                        cand_x, cand_y,
                        float(self._active_wall_arr[i, 0]), float(self._active_wall_arr[i, 1]),
                        float(self._active_wall_arr[i, 2]), float(self._active_wall_arr[i, 3]),
                    )
                    if d < r_eff:
                        clear = False
                        break
                if clear:
                    nx, ny = cand_x, cand_y
                    break
        self.x = float(nx)
        self.y = float(ny)
        d_ang = float(self.rng.uniform(-jitter_ang, jitter_ang)) if jitter_ang > 0.0 else 0.0
        self.heading = _wrap_angle(ang + self._start_heading_local + d_ang)
        self.ego_odom = (0.0, 0.0, 0.0)
        self.last_outcome = 0.0
        self.last_wall_contact = False
        self.last_capture_kind = None
        self.last_capture_tag = ""
        self.visited_old_goal_zone = False
        self.quest_stage = "init"
        if reset_entities:
            self.entities = copy.deepcopy(self._initial_entities)
        if reset_viability:
            self.viability = float(self.cfg.initial_viability)
            self.starved = False
        self._update_whiskers()

    def _line_blocked_by_walls(self, ax: float, ay: float, bx: float, by: float) -> bool:
        return bool(_nb_any_wall_crossed(ax, ay, bx, by, self._active_wall_arr))

    def _update_whiskers(self) -> None:
        _nb_update_whiskers(
            self._whisker_dists,
            float(self.x), float(self.y), float(self.heading),
            BODY_RAY_ANGLES, float(self.cfg.whisker_range), float(self.cfg.dish_radius),
            self._active_wall_arr,
        )

    def observe(self) -> dict[str, Any]:
        """Return strictly egocentric, zero-(x,y)-GPS, unlabeled local sensory observation (12 keys)."""
        self._update_whiskers()
        ox, oy = float(self.x), float(self.y)
        hd = float(self.heading)

        r_scent = float(self.cfg.scent_range)
        scents = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
        for e in self.entities:
            if not e.get("active", True):
                continue
            ex, ey = float(e["x"]), float(e["y"])
            dx, dy = ex - ox, ey - oy
            dist = math.hypot(dx, dy)
            if dist > r_scent:
                continue
            if self._line_blocked_by_walls(ox, oy, ex, ey):
                continue
            bank = int(e["bank"])
            falloff = max(0.0, 1.0 - dist / r_scent)
            falloff = falloff * (0.45 + 0.55 * falloff)
            if dist > 1e-8:
                rel_ang = _wrap_angle(math.atan2(dy, dx) - hd)
                for k in range(N_WHISKERS):
                    dir_w = max(0.0, math.cos(float(BODY_RAY_ANGLES[k]) - rel_ang)) ** 2
                    val = falloff * (0.15 + 0.85 * dir_w)
                    if val > scents[bank, k]:
                        scents[bank, k] = val
            else:
                scents[bank, :] = np.maximum(scents[bank, :], falloff)

        r_lm = float(self.cfg.landmark_range)
        r_lm_ray = float(self.cfg.landmark_ray_range)
        z_lm = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        lm_rays = np.zeros((N_WHISKERS, N_LM_ISO_DIM), dtype=np.complex128)
        for lm in self.landmarks:
            lx, ly = float(lm["x"]), float(lm["y"])
            dx, dy = lx - ox, ly - oy
            dist = math.hypot(dx, dy)
            if dist > max(r_lm, r_lm_ray):
                continue
            if self._line_blocked_by_walls(ox, oy, lx, ly):
                continue
            if dist <= r_lm:
                g_dist = math.exp(-(dist * dist) / (2.0 * 0.115 * 0.115))
                if dist > 1e-8:
                    brg_ego = _wrap_angle(math.atan2(dy, dx) - hd)
                    brg_mod = 0.88 + 0.12 * math.cos(brg_ego)
                else:
                    brg_mod = 1.0
                env = g_dist * brg_mod
                z_lm[0:N_LM_ISO_DIM] += env * lm["iso_vec"]
                ori_rot = complex(math.cos(hd - float(lm["grain_ang"])), math.sin(hd - float(lm["grain_ang"])))
                z_lm[N_LM_ISO_DIM:N_LANDMARK_DIM] += env * ori_rot * lm["ori_vec"]
            if 0.10 < dist <= r_lm_ray:
                fall_r = max(0.0, 1.0 - dist / r_lm_ray)
                rel_ang = _wrap_angle(math.atan2(dy, dx) - hd)
                for k in range(N_WHISKERS):
                    cw = max(0.0, math.cos(float(BODY_RAY_ANGLES[k]) - rel_ang))
                    if cw > 0.35:
                        lm_rays[k] += (fall_r * (cw ** 4)) * lm["iso_vec"]

        rsig = self._regime_bank[self.current_regime % MAX_WORLD_REGIMES].copy()
        sig_n = float(self.cfg.regime_noise_std)
        drop_p = float(self.cfg.regime_dropout_prob)
        if sig_n > 0.0 or drop_p > 0.0:
            amp_c = 1.0
            if drop_p > 0.0 and float(self._reg_noise_rng.uniform()) < drop_p:
                amp_c = float(self.cfg.regime_dropout_amp)
            rsig = amp_c * rsig
            if sig_n > 0.0:
                scale_c = sig_n / math.sqrt(2.0 * float(N_REGIME_DIM))
                noise_c = scale_c * (
                    self._reg_noise_rng.standard_normal(N_REGIME_DIM)
                    + 1j * self._reg_noise_rng.standard_normal(N_REGIME_DIM)
                )
                rsig = rsig + noise_c
            nrm_r = float(np.linalg.norm(rsig))
            if nrm_r > 5.0:
                rsig = rsig * (5.0 / nrm_r)

        return {
            "ablation_class": "nonlanguage",
            "step": int(self.step_count),
            "ego_odom": (float(self.ego_odom[0]), float(self.ego_odom[1]), float(self.ego_odom[2])),
            "whiskers": [float(v) for v in self._whisker_dists],
            "whisker_range": float(self.cfg.whisker_range),
            "scents": scents,
            "landmarks": z_lm,
            "landmark_rays": lm_rays,
            "viability": float(self.viability),
            "last_outcome": float(self.last_outcome),
            "regime_sig": rsig,
            "starved": bool(self.starved),
        }

    def _move_swept(self, dx: float, dy: float) -> bool:
        x0, y0 = float(self.x), float(self.y)
        x1, y1, hit1, rdx, rdy = _nb_sweep_once(
            x0, y0, dx, dy,
            float(self.cfg.amoeba_radius), float(self.cfg.dish_radius), self._active_wall_arr,
        )
        self.legs_verified_zero_crossings += 1
        if _nb_any_wall_crossed(x0, y0, x1, y1, self._active_wall_arr):
            self.wall_crossings_count += 1
            return True

        hit_any = bool(hit1)
        if hit1 and math.hypot(rdx, rdy) > 1e-9:
            x2, y2, hit2, _, _ = _nb_sweep_once(
                x1, y1, rdx, rdy,
                float(self.cfg.amoeba_radius), float(self.cfg.dish_radius), self._active_wall_arr,
            )
            self.legs_verified_zero_crossings += 1
            if _nb_any_wall_crossed(x1, y1, x2, y2, self._active_wall_arr):
                self.wall_crossings_count += 1
                self.x, self.y = float(x1), float(y1)
                return True
            hit_any = hit_any or bool(hit2)
        else:
            x2, y2 = x1, y1

        self.x = float(x2)
        self.y = float(y2)
        return hit_any

    def apply_action(self, decision: dict[str, Any]) -> dict[str, Any]:
        """Advance continuous 2D physics strictly from egocentric body-frame motor command."""
        self.step_count += 1
        self.last_capture_kind = None
        self.last_capture_tag = ""

        if self.starved:
            self.ego_odom = (0.0, 0.0, 0.0)
            self.last_outcome = 0.0
            self.ticks_verified_zero_crossings += 1
            return {
                "step": int(self.step_count), "mode": "starved", "net_delta": 0.0,
                "outcome_shock": 0.0, "cost": 0.0, "viability": 0.0, "starved": True,
                "wall_contact": False, "captured_kind": None, "step_disp": 0.0,
            }

        mode = str(decision.get("mode", "act"))
        _require(mode in ("think", "act"), f"Invalid mode: {mode!r}")
        x_prev, y_prev, hd_prev = float(self.x), float(self.y), float(self.heading)
        wall_hit = False

        if mode == "think":
            self.think_ticks += 1
            cost = float(self.cfg.think_wait_cost)
        else:
            self.act_ticks += 1
            cost = float(self.cfg.act_thrust_cost)
            thrust_ego = decision.get("thrust_ego", (0.0, 0.0))
            u_fwd = float(thrust_ego[0])
            u_lat = float(thrust_ego[1])
            u_mag = math.hypot(u_fwd, u_lat)
            if u_mag > 1.0:
                u_fwd /= u_mag
                u_lat /= u_mag
                u_mag = 1.0

            ch = math.cos(hd_prev)
            sh = math.sin(hd_prev)
            step_scale = float(self.cfg.thrust_step_speed) * float(self.cfg.dt_world)
            dx_cmd = step_scale * (u_fwd * ch - u_lat * sh)
            dy_cmd = step_scale * (u_fwd * sh + u_lat * ch)
            wall_hit = self._move_swept(dx_cmd, dy_cmd)

            if "turn_cmd" in decision and decision["turn_cmd"] is not None:
                raw_turn = float(decision["turn_cmd"])
            elif u_mag > 0.08:
                raw_turn = 0.62 * math.atan2(u_lat, u_fwd)
            else:
                raw_turn = 0.0
            max_t = float(self.cfg.max_turn_rad)
            dtheta_true = max(-max_t, min(max_t, raw_turn))
            self.heading = _wrap_angle(hd_prev + dtheta_true)

        if self.cfg.preset == "rat_labyrinth_8x8" and not self.visited_old_goal_zone:
            if math.hypot(self.x - self._phase1_goal_world[0], self.y - self._phase1_goal_world[1]) < 0.16:
                self.visited_old_goal_zone = True

        outcome_shock = 0.0
        cap_r = float(self.cfg.entity_capture_radius)
        for e in self.entities:
            if not e.get("active", True):
                continue
            if int(e.get("cooldown", 0)) > 0:
                e["cooldown"] = int(e["cooldown"]) - 1
                continue
            dx_e = float(e["x"]) - self.x
            dy_e = float(e["y"]) - self.y
            d_e = math.hypot(dx_e, dy_e)
            eff_cap = 0.062 if e["kind"] == "toxin" else cap_r
            if d_e <= eff_cap:
                kind = str(e["kind"])
                tg = str(e.get("tag", ""))
                if kind == "neutral_scent":
                    _require(float(e["value"]) == 0.0, "Neutral scent MUST have strictly 0.0 direct reward!")
                    self.obsolete_decoy_visits += 1
                    self.last_capture_kind = "neutral_scent"
                    self.last_capture_tag = tg
                    e["cooldown"] = 14
                elif kind in ("pad_alpha", "pad_beta"):
                    _require(float(e["value"]) == 0.0, "Switch pad MUST have strictly 0.0 direct reward!")
                    self.trigger_direct_reward_total += float(e["value"])
                    lbl = str(e["pad_label"])
                    if self.current_regime == 0 and lbl == "alpha":
                        self.trigger_activations += 1
                        e["cooldown"] = 20
                        self.quest_stage = "door_a_open"
                        self.last_capture_kind = "switch_a"
                        self.last_capture_tag = tg
                        self._apply_regime_barriers(1)
                    elif self.current_regime == 1 and lbl == "beta":
                        self.trigger_activations += 1
                        e["cooldown"] = 20
                        self.quest_stage = "vault_open"
                        self.last_capture_kind = "switch_b"
                        self.last_capture_tag = tg
                        self._apply_regime_barriers(2)
                elif kind == "goal":
                    val = float(e["value"])
                    outcome_shock += val
                    self.goal_captures += 1
                    self.capture_steps.append(int(self.step_count))
                    self.last_capture_kind = "goal"
                    self.last_capture_tag = tg
                    e["active"] = False
                elif kind == "nutrient":
                    val = float(e["value"])
                    outcome_shock += val
                    self.nutrient_captures += 1
                    self.last_capture_kind = "nutrient"
                    self.last_capture_tag = tg
                    e["active"] = False
                elif kind == "toxin":
                    val = float(e["value"])
                    outcome_shock += val
                    self.toxin_hits += 1
                    self.last_capture_kind = "toxin"
                    self.last_capture_tag = tg
                    e["cooldown"] = int(self.cfg.toxin_cooldown_ticks)
                    if d_e > 1e-8:
                        kb = float(self.cfg.toxin_knockback)
                        self._move_swept(-(dx_e / d_e) * kb, -(dy_e / d_e) * kb)

        if _nb_any_wall_crossed(x_prev, y_prev, self.x, self.y, self._active_wall_arr):
            self.wall_crossings_count += 1
            self.x, self.y = x_prev, y_prev
        self.ticks_verified_zero_crossings += 1

        dx_tot = float(self.x) - x_prev
        dy_tot = float(self.y) - y_prev
        step_disp = math.hypot(dx_tot, dy_tot)
        self.path_length_total += step_disp

        ch_p = math.cos(hd_prev)
        sh_p = math.sin(hd_prev)
        ds_fwd_true = dx_tot * ch_p + dy_tot * sh_p
        ds_lat_true = -dx_tot * sh_p + dy_tot * ch_p
        dtheta_act = _wrap_angle(self.heading - hd_prev)

        if mode == "act":
            n_fwd = float(self.rng.normal(0.0, float(self.cfg.sigma_odom)))
            n_lat = float(self.rng.normal(0.0, float(self.cfg.sigma_odom)))
            n_gyr = float(self.rng.normal(0.0, float(self.cfg.sigma_gyro)))
            self.ego_odom = (ds_fwd_true + n_fwd, ds_lat_true + n_lat, dtheta_act + n_gyr)
        else:
            self.ego_odom = (0.0, 0.0, 0.0)

        self.energy_spent_total += cost
        self.reward_gained_total += outcome_shock
        net_delta = outcome_shock - cost
        self.unclamped_net_viability += net_delta
        self.viability = max(
            float(self.cfg.min_viability),
            min(float(self.cfg.max_viability), self.viability + net_delta),
        )
        if self.cfg.starvation_enabled and self.viability <= float(self.cfg.min_viability) + 1e-12:
            self.viability = 0.0
            self.starved = True

        self.last_outcome = float(outcome_shock)
        self.last_wall_contact = bool(wall_hit)

        return {
            "step": int(self.step_count),
            "mode": mode,
            "net_delta": float(net_delta),
            "outcome_shock": float(outcome_shock),
            "cost": float(cost),
            "viability": float(self.viability),
            "starved": bool(self.starved),
            "wall_contact": bool(wall_hit),
            "captured_kind": self.last_capture_kind,
            "step_disp": float(step_disp),
        }

    # ------------------------------------------------------------------
    # Read-Only Narrator & Snapshot Hooks for Pillar 2 Observatory (`18426`)
    # ------------------------------------------------------------------
    def get_narrator_state(self) -> dict[str, Any]:
        return {
            "preset": str(self.cfg.preset),
            "seed": int(self.seed),
            "step": int(self.step_count),
            "maze_grid_n": int(self.maze_grid_n),
            "maze_half": float(self.maze_half),
            "maze_cell_w": float(self.maze_cell_w),
            "interior_wall_count": int(self.interior_wall_count),
            "current_regime": int(self.current_regime),
            "quest_stage": str(self.quest_stage),
            "foraging_phase": int(self.foraging_phase),
            "tolman_rewired": bool(self.tolman_rewired),
            "viability": round(float(self.viability), 5),
            "starved": bool(self.starved),
            "goal_captures": int(self.goal_captures),
            "nutrient_captures": int(self.nutrient_captures),
            "toxin_hits": int(self.toxin_hits),
            "obsolete_decoy_visits": int(self.obsolete_decoy_visits),
            "trigger_activations": int(self.trigger_activations),
            "wall_crossings_count": int(self.wall_crossings_count),
            "last_capture_kind": self.last_capture_kind,
            "last_capture_tag": str(self.last_capture_tag),
            "n_active_walls": int(self._active_wall_arr.shape[0]),
            "n_landmarks": int(len(self.landmarks)),
        }

    def to_snapshot(self) -> dict[str, Any]:
        """Pure-JSON-safe world state snapshot for Pillar 2 Observatory replay & live restore."""
        return {
            "seed": int(self.seed),
            "preset": str(self.cfg.preset),
            "step_count": int(self.step_count),
            "x": float(self.x), "y": float(self.y), "heading": float(self.heading),
            "ego_odom": [float(v) for v in self.ego_odom],
            "current_regime": int(self.current_regime),
            "viability": float(self.viability),
            "starved": bool(self.starved),
            "quest_stage": str(self.quest_stage),
            "foraging_phase": int(self.foraging_phase),
            "tolman_rewired": bool(self.tolman_rewired),
            "walls": [
                {k: (list(v) if isinstance(v, tuple) else v) for k, v in w.items()}
                for w in self.walls
            ],
            "entities": copy.deepcopy(self.entities),
        }

    def load_snapshot(self, snap: dict[str, Any]) -> None:
        self.step_count = int(snap["step_count"])
        self.x = float(snap["x"])
        self.y = float(snap["y"])
        self.heading = float(snap["heading"])
        eo = snap["ego_odom"]
        self.ego_odom = (float(eo[0]), float(eo[1]), float(eo[2]))
        self.current_regime = int(snap["current_regime"])
        self.viability = float(snap["viability"])
        self.starved = bool(snap["starved"])
        self.quest_stage = str(snap["quest_stage"])
        self.foraging_phase = int(snap["foraging_phase"])
        self.tolman_rewired = bool(snap["tolman_rewired"])
        self.walls = [
            {k: (tuple(v) if k == "open_regimes" and v is not None else v) for k, v in w.items()}
            for w in snap["walls"]
        ]
        self.entities = copy.deepcopy(snap["entities"])
        self._rebuild_active_wall_arr()
        self._update_whiskers()

    @classmethod
    def from_snapshot(
        cls,
        snap: dict[str, Any],
        cfg: D428WorldConfig | None = None,
    ) -> "GrandLabyrinthWorld":
        world_cfg = copy.deepcopy(cfg) if cfg is not None else D428WorldConfig(preset=str(snap["preset"]))
        w = cls(int(snap["seed"]), world_cfg)
        w.load_snapshot(snap)
        return w
