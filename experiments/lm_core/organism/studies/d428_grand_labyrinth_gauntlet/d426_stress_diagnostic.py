"""
Step 1A: Honest Unmodified `d426` Scaling Stress Diagnostic (`d426_stress_diagnostic.py`).

Tests the UNMODIFIED `d426` organism (`DirectionalChiralOrganism`, `D426Config` from
`d426_stage7b_directional_chiral_obs/d426_engine.py`) read-only on genuinely hard
procedural random labyrinths built strictly via Kruskal random union-find spanning
trees + deterministic braiding (ZERO BFS/DFS/A*/queues anywhere!):
  1. Random `7x7` (~34 walls) braided labyrinth
  2. Random `8x8` (~48 walls) braided labyrinth
  3. Random `10x10` (~78 walls) grand braided labyrinth
  4. Random `8x8` multi-door causal quest (`Switch A -> Door A -> Switch B -> Vault`)

Honest empirical measurements archived to:
  `artifacts/d426_scaling_stress_diagnostic.json`
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_STUDY_DIR = Path(__file__).resolve().parent
_D426_DIR = _STUDY_DIR.parent / "d426_stage7b_directional_chiral_obs"
if str(_D426_DIR) not in sys.path:
    sys.path.insert(0, str(_D426_DIR))

import numpy as np  # noqa: E402

from d426_engine import D426Config, DirectionalChiralOrganism, _nb_bond_weighted_grad  # noqa: E402
from d426_world import (  # noqa: E402
    D426WorldConfig,
    Stage7BWorld,
    _canon_edge,
    _require,
    _rot_pt,
    _wrap_angle,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)


# ---------------------------------------------------------------------------
# Pure Algebraic Kruskal Union-Find Procedural Maze Generator (ZERO BFS/DFS/A*)
# ---------------------------------------------------------------------------
class _UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.n_components = int(n)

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


def generate_kruskal_braided_maze(
    n_cells: int,
    seed: int,
    n_braid_openings: int,
) -> dict[str, Any]:
    """
    Build a 100%-connected procedural `n_cells x n_cells` labyrinth via Kruskal
    random union-find spanning tree + deterministic braiding wall removal.
    ZERO BFS, ZERO DFS, ZERO A*, ZERO queues!
    """
    rng = np.random.default_rng([20261130, 88101, int(n_cells), int(seed)])
    edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
    for ci in range(n_cells):
        for cj in range(n_cells):
            if ci + 1 < n_cells:
                edges.append(((ci, cj), (ci + 1, cj)))
            if cj + 1 < n_cells:
                edges.append(((ci, cj), (ci, cj + 1)))

    perm = rng.permutation(len(edges))
    uf = _UnionFind(n_cells * n_cells)
    open_edges: set[tuple[str, int, int]] = set()
    closed_edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
    deg = np.zeros((n_cells, n_cells), dtype=np.int32)

    for idx in perm:
        c1, c2 = edges[int(idx)]
        u = c1[0] * n_cells + c1[1]
        v = c2[0] * n_cells + c2[1]
        if uf.union(u, v):
            open_edges.add(_canon_edge(c1, c2))
            deg[c1[0], c1[1]] += 1
            deg[c2[0], c2[1]] += 1
        else:
            closed_edges.append((c1, c2))

    _require(uf.n_components == 1, f"Kruskal spanning tree failed to connect: {uf.n_components}")

    # Deterministic braiding: prefer removing closed walls adjacent to degree-1 dead-ends
    braid_opened = 0
    for c1, c2 in closed_edges:
        if braid_opened >= n_braid_openings:
            break
        if deg[c1[0], c1[1]] == 1 or deg[c2[0], c2[1]] == 1:
            open_edges.add(_canon_edge(c1, c2))
            deg[c1[0], c1[1]] += 1
            deg[c2[0], c2[1]] += 1
            braid_opened += 1
    if braid_opened < n_braid_openings:
        for c1, c2 in closed_edges:
            if braid_opened >= n_braid_openings:
                break
            ce = _canon_edge(c1, c2)
            if ce not in open_edges:
                open_edges.add(ce)
                deg[c1[0], c1[1]] += 1
                deg[c2[0], c2[1]] += 1
                braid_opened += 1

    # Random corner pair for start and goal (maximum Manhattan separation = 2*(N-1))
    corner_idx = int(rng.integers(0, 4))
    corners = [(0, 0), (n_cells - 1, 0), (n_cells - 1, n_cells - 1), (0, n_cells - 1)]
    start_cell = corners[corner_idx]
    goal_cell = corners[(corner_idx + 2) % 4]

    n_total_interior = 2 * n_cells * (n_cells - 1)
    n_interior_walls = n_total_interior - len(open_edges)
    return {
        "n_cells": int(n_cells),
        "open_edges": open_edges,
        "start_cell": start_cell,
        "goal_cell": goal_cell,
        "n_interior_walls": int(n_interior_walls),
        "braid_opened": int(braid_opened),
    }


def generate_kruskal_causal_quest_maze(n_cells: int, seed: int) -> dict[str, Any]:
    """
    Pure algebraic Kruskal union-find 3-zone causal quest generator (`Switch A -> Door A -> Switch B -> Door B -> Vault`).
    Builds 3 strictly disjoint spanning-tree zones (C0, C1, C2) via union-find alone,
    bridged ONLY by Door A (C0<->C1, opens in regimes 1,2) and Door B (C1<->C2, opens in regime 2).
    ZERO BFS/DFS/A*!
    """
    rng = np.random.default_rng([20261130, 88201, int(n_cells), int(seed)])
    total_cells = n_cells * n_cells
    edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
    for ci in range(n_cells):
        for cj in range(n_cells):
            if ci + 1 < n_cells:
                edges.append(((ci, cj), (ci + 1, cj)))
            if cj + 1 < n_cells:
                edges.append(((ci, cj), (ci, cj + 1)))

    # Partition grid into 3 contiguous algebraic zones (with random orientation/rotation)
    # and run independent Kruskal spanning trees inside each zone so Door A and Door B are
    # guaranteed unique cut-set bridges with ZERO search!
    rot_q = int(rng.integers(0, 4))
    flip_u = bool(int(rng.integers(0, 2)) == 1)

    def _map_cell(ci: int, cj: int) -> tuple[int, int]:
        u, v = ci, cj
        if flip_u:
            u = n_cells - 1 - u
        for _ in range(rot_q):
            u, v = n_cells - 1 - v, u
        return (u, v)

    # Split coordinates algebraically into 3 balanced zones:
    # Zone 0 (Start + Switch A): left strip (cols 0..2, 24 cells)
    # Zone 1 (Mid + Switch B): middle-bottom/top strip (cols 3..5, 24 cells)
    # Zone 2 (Vault): right strip (cols 6..7, 16 cells)
    zone_of: dict[tuple[int, int], int] = {}
    zone_cells: list[list[tuple[int, int]]] = [[], [], []]
    for ci in range(n_cells):
        for cj in range(n_cells):
            mc = _map_cell(ci, cj)
            if ci <= 2:
                z = 0
            elif ci <= 5:
                z = 1
            else:
                z = 2
            zone_of[mc] = z
            zone_cells[z].append(mc)

    open_edges: set[tuple[str, int, int]] = set()
    uf = _UnionFind(total_cells)
    perm = rng.permutation(len(edges))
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

    _require(uf.n_components == 3, f"Expected 3 connected zones, got {uf.n_components}")

    # Light intra-zone braiding (2 openings strictly within zones -> never bypasses doors!)
    for c1, c2 in intra_closed[:2]:
        open_edges.add(_canon_edge(c1, c2))

    door_a_pair = bridge_01[int(rng.integers(0, len(bridge_01)))]
    door_b_pair = bridge_12[int(rng.integers(0, len(bridge_12)))]
    door_a_edge = _canon_edge(*door_a_pair)
    door_b_edge = _canon_edge(*door_b_pair)

    # Pick Start, Switch A (in zone 0, far from Start), Switch B (in zone 1, far from Door A), Vault (in zone 2, far from Door B)
    start_cell = zone_cells[0][int(rng.integers(0, len(zone_cells[0])))]
    sw_a_cell = max(zone_cells[0], key=lambda c: abs(c[0] - start_cell[0]) + abs(c[1] - start_cell[1]))
    d_a_z1 = door_a_pair[1] if zone_of[door_a_pair[1]] == 1 else door_a_pair[0]
    sw_b_cell = max(zone_cells[1], key=lambda c: abs(c[0] - d_a_z1[0]) + abs(c[1] - d_a_z1[1]))
    d_b_z2 = door_b_pair[1] if zone_of[door_b_pair[1]] == 2 else door_b_pair[0]
    vault_cell = max(zone_cells[2], key=lambda c: abs(c[0] - d_b_z2[0]) + abs(c[1] - d_b_z2[1]))

    barrier_edges = {
        door_a_edge: (1, 2),
        door_b_edge: (2,),
    }
    n_total_interior = 2 * n_cells * (n_cells - 1)
    n_walls_locked = n_total_interior - len(open_edges)
    return {
        "n_cells": int(n_cells),
        "open_edges": open_edges,
        "barrier_edges": barrier_edges,
        "start_cell": start_cell,
        "switch_a_cell": sw_a_cell,
        "switch_b_cell": sw_b_cell,
        "vault_cell": vault_cell,
        "n_interior_walls": int(n_walls_locked),
    }


class _ProceduralD426StressWorld(Stage7BWorld):
    """Thin subclass of unmodified Stage7BWorld mounting Kruskal procedural mazes with identical d426 physics."""

    def __init__(self, seed: int, maze_spec: dict[str, Any], half: float, dish_radius: float, is_quest: bool = False):
        self._stress_spec = maze_spec
        self._stress_half = float(half)
        self._stress_is_quest = bool(is_quest)
        cfg = D426WorldConfig(
            preset="chiral_labyrinth",
            dish_radius=float(dish_radius),
            initial_viability=2.0,
            max_viability=2.2,
            starvation_enabled=False,
            permute_banks=True,
        )
        super().__init__(seed, cfg)

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        self.order_lock_state = "init"

        spec = self._stress_spec
        n_cells = int(spec["n_cells"])
        half = float(self._stress_half)
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self._stress_cell_w = cell_w
        self._add_outer_box(half)

        active_cells = {(ci, cj) for ci in range(n_cells) for cj in range(n_cells)}
        barrier_edges = spec.get("barrier_edges", {})
        self._build_grid_walls_from_active_cells(n_cells, half, active_cells, spec["open_edges"], barrier_edges)

        def _cc(c: tuple[int, int]) -> tuple[float, float]:
            return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

        sc = spec["start_cell"]
        su, sv = _cc(sc)
        # Point start heading toward an open neighbor cell
        open_e = spec["open_edges"]
        start_hd = 0.0
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nc = (sc[0] + di, sc[1] + dj)
            if 0 <= nc[0] < n_cells and 0 <= nc[1] < n_cells:
                if _canon_edge(sc, nc) in open_e:
                    start_hd = math.atan2(float(dj), float(di))
                    break
        self._set_start_local(su, sv, start_hd)

        if self._stress_is_quest:
            au, av = _cc(spec["switch_a_cell"])
            bu, bv = _cc(spec["switch_b_cell"])
            vu, vv = _cc(spec["vault_cell"])
            self.secret_order = 0  # alpha -> beta unlocks Door A then Door B
            self._add_entity_local("pad_alpha", au, av, value_override=0.0, pad_label="alpha")
            self._add_entity_local("pad_beta", bu, bv, value_override=0.0, pad_label="beta")
            self._add_entity_local("goal", vu, vv, tag="vault_goal")
            self._goal_xy = (vu, vv)
        else:
            gu, gv = _cc(spec["goal_cell"])
            self._add_entity_local("goal", gu, gv, tag="labyrinth_goal")
            self._goal_xy = (gu, gv)

        # Place sparse landmarks on a regular checkerboard stride so SLAM has realistic visual anchors (~16-24 landmarks)
        lm_idx = 0
        self._add_landmark_local(su, sv, lm_idx, grain_local=0.0)
        lm_idx += 1
        stride = 2
        for ci in range(0, n_cells, stride):
            for cj in range(0, n_cells, stride):
                if (ci, cj) == sc:
                    continue
                lu, lv = _cc((ci, cj))
                self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
                lm_idx += 1


def _world_to_subj(wx: float, wy: float, bx: float, by: float, bhd: float) -> tuple[float, float]:
    dx = wx - bx
    dy = wy - by
    c = math.cos(-bhd)
    s = math.sin(-bhd)
    return float(dx * c - dy * s), float(dx * s + dy * c)


def _measure_doorway_pinching(
    org: DirectionalChiralOrganism,
    world: _ProceduralD426StressWorld,
    bx: float,
    by: float,
    bhd: float,
) -> dict[str, Any]:
    """
    For EVERY open doorway edge `(c1, c2)` in the maze whose midpoint was visited/explored
    (or within explored cells), count how many conductance cells in `org.gx[0], org.gy[0]`
    remain open (`>= 0.25`) across the doorway cross-section!
    """
    n_cells = int(world._stress_spec["n_cells"])
    half = float(world._stress_half)
    cell_w = float(world._stress_cell_w)
    gx = org.gx[0]
    gy = org.gy[0]
    exp = org.exposure[0]
    G = org.G

    def _cc(c: tuple[int, int]) -> tuple[float, float]:
        return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

    total_open_edges = 0
    explored_doorways = 0
    pinched_doorways = 0
    narrow_lt3_doorways = 0
    open_cell_counts: list[int] = []

    for edge in world._stress_spec["open_edges"]:
        kind, ci, cj = edge
        c1 = (ci, cj)
        c2 = (ci + 1, cj) if kind == "V" else (ci, cj + 1)
        x1, y1 = _cc(c1)
        x2, y2 = _cc(c2)
        mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
        sx, sy = _world_to_subj(mx, my, bx, by, bhd)
        gi, gj = org._pos_to_cell(sx, sy)
        total_open_edges += 1
        # Check if this doorway neighborhood was exposed/mapped by tactile whiskers
        loc_exp = float(np.max(exp[max(0, gi - 2) : min(G, gi + 3), max(0, gj - 2) : min(G, gj + 3)]))
        if loc_exp < 0.05:
            continue
        explored_doorways += 1
        # Sample cross-section perpendicular to edge (width = cell_w - 2*wall_half)
        tx = -(y2 - y1) / max(1e-9, math.hypot(x2 - x1, y2 - y1))
        ty = (x2 - x1) / max(1e-9, math.hypot(x2 - x1, y2 - y1))
        nx_w = (x2 - x1) / max(1e-9, math.hypot(x2 - x1, y2 - y1))
        ny_w = (y2 - y1) / max(1e-9, math.hypot(x2 - x1, y2 - y1))
        # Rotate tangent and normal into subjective frame
        stx, sty = _world_to_subj(mx + tx, my + ty, bx, by, bhd)
        stx -= sx
        sty -= sy
        snx, sny = _world_to_subj(mx + nx_w, my + ny_w, bx, by, bhd)
        snx -= sx
        sny -= sy
        # Check distinct grid cells across the doorway width [-0.45*cell_w, +0.45*cell_w]
        seen_cells: set[tuple[int, int]] = set()
        open_cells = 0
        for s_frac in np.linspace(-0.42 * cell_w, 0.42 * cell_w, 15):
            px = sx + float(s_frac) * stx
            py = sy + float(s_frac) * sty
            pi, pj = org._pos_to_cell(px, py)
            if (pi, pj) in seen_cells:
                continue
            seen_cells.add((pi, pj))
            # Check bond conductance across normal direction from (pi, pj)
            # Use max conductance among bonds aligned with normal step
            step_i = int(round(snx))
            step_j = int(round(sny))
            cond_vals: list[float] = []
            if step_i != 0:
                bi = pi if step_i > 0 else pi - 1
                if 0 <= bi < G - 1:
                    cond_vals.append(float(gx[bi, pj]))
                bi2 = pi - 1 if step_i > 0 else pi
                if 0 <= bi2 < G - 1:
                    cond_vals.append(float(gx[bi2, pj]))
            if step_j != 0:
                bj = pj if step_j > 0 else pj - 1
                if 0 <= bj < G - 1:
                    cond_vals.append(float(gy[pi, bj]))
                bj2 = pj - 1 if step_j > 0 else pj
                if 0 <= bj2 < G - 1:
                    cond_vals.append(float(gy[pi, bj2]))
            if cond_vals and min(cond_vals) >= 0.25:
                open_cells += 1
        open_cell_counts.append(open_cells)
        if open_cells == 0:
            pinched_doorways += 1
        if open_cells < 3:
            narrow_lt3_doorways += 1

    return {
        "total_open_edges": total_open_edges,
        "explored_doorways": explored_doorways,
        "pinched_zero_open_count": pinched_doorways,
        "pinched_rate": round(float(pinched_doorways) / float(max(1, explored_doorways)), 4),
        "lt3_open_cells_count": narrow_lt3_doorways,
        "lt3_open_cells_rate": round(float(narrow_lt3_doorways) / float(max(1, explored_doorways)), 4),
        "mean_open_cells_per_doorway": round(float(np.mean(open_cell_counts)) if open_cell_counts else 0.0, 3),
        "min_open_cells_per_doorway": int(min(open_cell_counts)) if open_cell_counts else 0,
    }


def run_scenario(
    name: str,
    n_cells: int,
    half: float,
    dish_radius: float,
    n_braid: int,
    is_quest: bool,
    seeds: list[int],
    max_steps_per_life: int,
    n_lives: int = 2,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for seed in seeds:
        if is_quest:
            spec = generate_kruskal_causal_quest_maze(n_cells, seed)
        else:
            spec = generate_kruskal_braided_maze(n_cells, seed, n_braid)
        world = _ProceduralD426StressWorld(seed, spec, half=half, dish_radius=dish_radius, is_quest=is_quest)
        cfg = D426Config()
        org = DirectionalChiralOrganism(seed * 100 + 7, cfg)

        bx, by, bhd = float(world.x), float(world.y), float(world.heading)
        slam_errs: list[float] = []
        act_ticks = 0
        muted_ticks = 0
        muted_nonzero_grad_ticks = 0
        life_completions: list[bool] = []
        life_steps: list[int] = []
        out_of_atlas_ticks = 0

        for life_idx in range(n_lives):
            if life_idx > 0:
                world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            g_before = int(world.goal_captures)
            steps_used = max_steps_per_life
            for t in range(max_steps_per_life):
                obs = world.observe()
                verify_egocentric_zero_gps_obs(obs)
                w_min = float(min(obs["whiskers"]))
                dec = org.step(obs)
                if dec["mode"] == "act":
                    act_ticks += 1
                    if w_min < float(cfg.chiral_contact_gate_dist):
                        muted_ticks += 1
                        sm_g = org.last_sm_grad_ego
                        if math.hypot(float(sm_g[0]), float(sm_g[1])) > 1e-6:
                            muted_nonzero_grad_ticks += 1
                cons_full = world.apply_action(dec)
                cons_san = sanitize_consequence(cons_full)
                verify_sanitized_cons(cons_san)
                org.observe_consequence(cons_san)

                sx_true, sy_true = _world_to_subj(world.x, world.y, bx, by, bhd)
                if abs(sx_true) > org.L - 0.08 or abs(sy_true) > org.L - 0.08:
                    out_of_atlas_ticks += 1
                slam_errs.append(math.hypot(sx_true - org.x_hat, sy_true - org.y_hat))

                if int(world.goal_captures) > g_before:
                    steps_used = t + 1
                    break
            life_completions.append(int(world.goal_captures) > g_before)
            life_steps.append(int(steps_used))

        pinch = _measure_doorway_pinching(org, world, bx, by, bhd)

        # Measure psi screening decay across long path from start to goal on the mapped atlas!
        # Stamp a unit source at subjective goal location on floor 0, relax 240 steps on org's gx[0], gy[0],
        # and measure psi(start) / psi(goal) and gradient magnitude at start!
        gx_s, gy_s = _world_to_subj(world._goal_xy[0], world._goal_xy[1], bx, by, bhd)
        gi_g, gj_g = org._pos_to_cell(gx_s, gy_s)
        gi_0, gj_0 = org._pos_to_cell(0.0, 0.0)
        psi_probe = np.zeros((org.G, org.G), dtype=np.float64)
        nxt_probe = np.zeros((org.G, org.G), dtype=np.float64)
        src_probe = np.zeros((org.G, org.G), dtype=np.float64)
        src_probe[gi_g, gj_g] = 24.0
        kap_probe = np.full((org.G, org.G), float(cfg.wave_kappa0), dtype=np.float64)
        from d426_engine import _nb_relax_single_floor_field
        _nb_relax_single_floor_field(
            psi_probe, nxt_probe, org.gx[0], org.gy[0], float(cfg.wave_diff_D),
            kap_probe, src_probe, float(cfg.wave_dt_max), 240, False,
        )
        psi_goal = float(psi_probe[gi_g, gj_g])
        psi_start = float(psi_probe[gi_0, gj_0])
        psi_ratio = psi_start / max(1e-30, psi_goal)
        rep_zero = np.zeros((org.G, org.G), dtype=np.float64)
        gvx, gvy = _nb_bond_weighted_grad(
            psi_probe, rep_zero, org.gx[0], org.gy[0], 0.0, 0.0, 0.0, org.L, float(cfg.grad_eps_log),
        )
        grad_start_mag = math.hypot(float(gvx), float(gvy))

        rows.append({
            "seed": int(seed),
            "interior_walls": int(spec["n_interior_walls"]),
            "cell_w": round(float(world._stress_cell_w), 5),
            "atlas_dx": round(float(org.dx), 5),
            "cells_per_corridor_raw": round(float(world._stress_cell_w / org.dx), 3),
            "life_completions": life_completions,
            "life_steps": life_steps,
            "completion_rate": round(float(sum(life_completions)) / float(len(life_completions)), 4),
            "life2_completed": bool(life_completions[-1]),
            "life2_steps": int(life_steps[-1]),
            "wall_crossings": int(world.wall_crossings_count),
            "slam_err_mean": round(float(np.mean(slam_errs)), 5),
            "slam_err_max": round(float(np.max(slam_errs)), 5),
            "out_of_atlas_ticks": int(out_of_atlas_ticks),
            "act_ticks": int(act_ticks),
            "in_wall_contact_muted_ticks": int(muted_ticks),
            "in_wall_contact_muted_pct": round(100.0 * float(muted_ticks) / float(max(1, act_ticks)), 2),
            "muted_nonzero_grad_pct": round(100.0 * float(muted_nonzero_grad_ticks) / float(max(1, muted_ticks)), 2),
            "psi_start_over_goal": float(f"{psi_ratio:.3e}"),
            "psi_grad_start_mag": round(float(grad_start_mag), 6),
            "psi_washed_out_at_start": bool(psi_start < 1e-10 or grad_start_mag < 1e-4),
            "doorway_pinching": pinch,
        })

    return {
        "scenario": name,
        "n_cells": int(n_cells),
        "half": float(half),
        "cell_w": round(float(2.0 * half / n_cells), 5),
        "d426_grid_n": 56,
        "d426_atlas_dx": round(3.36 / 56.0, 5),
        "max_steps_per_life": int(max_steps_per_life),
        "n_lives": int(n_lives),
        "n_seeds": len(seeds),
        "summary": {
            "mean_interior_walls": round(float(np.mean([r["interior_walls"] for r in rows])), 2),
            "overall_completion_rate": round(float(np.mean([r["completion_rate"] for r in rows])), 4),
            "life2_completion_rate": round(float(np.mean([1.0 if r["life2_completed"] else 0.0 for r in rows])), 4),
            "mean_life2_steps": round(float(np.mean([r["life2_steps"] for r in rows])), 2),
            "mean_slam_err": round(float(np.mean([r["slam_err_mean"] for r in rows])), 5),
            "max_slam_err": round(float(np.max([r["slam_err_max"] for r in rows])), 5),
            "total_out_of_atlas_ticks": sum(int(r["out_of_atlas_ticks"]) for r in rows),
            "mean_in_wall_contact_muted_pct": round(float(np.mean([r["in_wall_contact_muted_pct"] for r in rows])), 2),
            "mean_doorway_pinched_rate": round(float(np.mean([r["doorway_pinching"]["pinched_rate"] for r in rows])), 4),
            "mean_doorway_lt3_open_rate": round(float(np.mean([r["doorway_pinching"]["lt3_open_cells_rate"] for r in rows])), 4),
            "mean_open_cells_per_doorway": round(float(np.mean([r["doorway_pinching"]["mean_open_cells_per_doorway"] for r in rows])), 3),
            "psi_washed_out_seeds": sum(1 for r in rows if r["psi_washed_out_at_start"]),
            "median_psi_start_over_goal": float(f"{float(np.median([r['psi_start_over_goal'] for r in rows])):.3e}"),
            "total_wall_crossings": sum(int(r["wall_crossings"]) for r in rows),
        },
        "per_seed": rows,
    }


def main() -> int:
    t0 = time.perf_counter()
    diag_seeds = [9101, 9102, 9103, 9104, 9105]
    scenarios = [
        run_scenario("rand_7x7_braided", n_cells=7, half=0.77, dish_radius=1.22, n_braid=2, is_quest=False, seeds=diag_seeds, max_steps_per_life=700, n_lives=2),
        run_scenario("rand_8x8_braided", n_cells=8, half=0.80, dish_radius=1.26, n_braid=1, is_quest=False, seeds=diag_seeds, max_steps_per_life=850, n_lives=2),
        run_scenario("rand_10x10_grand_braided", n_cells=10, half=0.85, dish_radius=1.35, n_braid=3, is_quest=False, seeds=diag_seeds, max_steps_per_life=1100, n_lives=2),
        run_scenario("rand_8x8_multidoor_causal_quest", n_cells=8, half=0.80, dish_radius=1.26, n_braid=2, is_quest=True, seeds=diag_seeds, max_steps_per_life=1000, n_lives=2),
    ]
    elapsed = round(time.perf_counter() - t0, 3)
    out = {
        "diagnostic": "step_1a_unmodified_d426_scaling_stress",
        "d426_baseline_grid_n": 56,
        "d426_baseline_map_half_extent": 1.68,
        "d426_baseline_wave_kappa0": 0.028,
        "d426_baseline_chiral_contact_gate_dist": 0.138,
        "duration_s": elapsed,
        "scenarios": scenarios,
    }
    out_path = _STUDY_DIR / "artifacts" / "d426_scaling_stress_diagnostic.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    compact = {s["scenario"]: s["summary"] for s in scenarios}
    print(json.dumps({"duration_s": elapsed, "summaries": compact}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
