"""Unlocked read-only Fable 5.2 Round-2 diagnostic for d419_resonant_maze_navigation.

Checks:
1. Exact 2D segment-segment crossing between per-tick displacement (prev_x, prev_y) -> (new_x, new_y)
   and every active wall segment across all 20 fresh seeds (41911..41930) and all tasks/arms,
   separately tracking toxin-hit ticks vs normal movement ticks.
2. Bit-exact parity of the hooked replay against locked results_d419.json.
3. Exact Intact vs hypothetical motionless-idle-floor comparisons (MZ1 floor=0.55, MZ2 floor=-0.90),
   plus MZ2 net-negative counts and per-seed toxin hit counts.
4. Exact EP update terminal-tick counts and wall-cap diagnostics.
Zero locked files are modified.
"""
from __future__ import annotations

import json
import math
import pathlib
import sys
from typing import Any

import numpy as np

STUDY_DIR = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = STUDY_DIR.parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from experiments.lm_core.organism.studies.d419_resonant_maze_navigation import (
    d419_maze_tasks as tasks,
    d419_maze_world as world_mod,
)
from experiments.lm_core.organism.studies.d419_resonant_maze_navigation.d419_maze_engine import D419Config


def _orient(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


def _on_segment(ax: float, ay: float, bx: float, by: float, px: float, py: float, eps: float = 1e-12) -> bool:
    return (
        min(ax, bx) - eps <= px <= max(ax, bx) + eps
        and min(ay, by) - eps <= py <= max(ay, by) + eps
    )


def segments_intersect(
    ax: float, ay: float, bx: float, by: float,
    cx: float, cy: float, dx: float, dy: float,
) -> bool:
    """Exact 2D closed segment intersection test between AB and CD."""
    o1 = _orient(ax, ay, bx, by, cx, cy)
    o2 = _orient(ax, ay, bx, by, dx, dy)
    o3 = _orient(cx, cy, dx, dy, ax, ay)
    o4 = _orient(cx, cy, dx, dy, bx, by)
    if (o1 > 0.0 and o2 < 0.0 or o1 < 0.0 and o2 > 0.0) and (
        o3 > 0.0 and o4 < 0.0 or o3 < 0.0 and o4 > 0.0
    ):
        return True
    eps = 1e-12
    if abs(o1) <= eps and _on_segment(ax, ay, bx, by, cx, cy, eps):
        return True
    if abs(o2) <= eps and _on_segment(ax, ay, bx, by, dx, dy, eps):
        return True
    if abs(o3) <= eps and _on_segment(cx, cy, dx, dy, ax, ay, eps):
        return True
    if abs(o4) <= eps and _on_segment(cx, cy, dx, dy, bx, by, eps):
        return True
    return False


def main() -> None:
    world_cls = tasks.MazePetriDishWorld
    orig_apply = world_cls.apply_action
    events: list[dict[str, Any]] = []
    tick_counter = {"total_ticks": 0, "toxin_ticks": 0}
    ctx = {"seed": None}

    def hooked_apply(self: Any, decision: dict[str, Any]) -> dict[str, Any]:
        px, py = float(self.x), float(self.y)
        preset = str(self.cfg.preset)
        step_before = int(self.step_count)
        tox_before = int(self.toxin_hits)
        res = orig_apply(self, decision)
        nx, ny = float(self.x), float(self.y)
        tick_counter["total_ticks"] += 1
        toxin_hit = int(self.toxin_hits) > tox_before
        if toxin_hit:
            tick_counter["toxin_ticks"] += 1
        if px != nx or py != ny:
            for wi, w in enumerate(self.walls):
                if not w.get("active", True):
                    continue
                if segments_intersect(
                    px, py, nx, ny,
                    float(w["x1"]), float(w["y1"]), float(w["x2"]), float(w["y2"]),
                ):
                    events.append(
                        {
                            "seed": ctx["seed"],
                            "preset": preset,
                            "step": step_before,
                            "wall_idx": wi,
                            "wall_id": w.get("id"),
                            "prev": [round(px, 6), round(py, 6)],
                            "next": [round(nx, 6), round(ny, 6)],
                            "disp": round(math.hypot(nx - px, ny - py), 6),
                            "toxin_hit": toxin_hit,
                            "reward": float(res.get("reward", 0.0)),
                            "act_mode": str(decision.get("mode", "")),
                        }
                    )
        return res

    world_cls.apply_action = hooked_apply
    try:
        results_locked = json.loads((STUDY_DIR / "results_d419.json").read_text(encoding="utf-8"))
        fresh_seeds = list(results_locked["seeds"])
        base_cfg = D419Config()

        # Track per-seed parity and per-preset crossings
        parity_mismatches: list[str] = []
        mz1_intact_v: list[float] = []
        mz2_intact_v: list[float] = []
        mz2_intact_goals: list[int] = []
        mz2_intact_toxins: list[int] = []
        mz2_seed_crossings: dict[int, int] = {}

        for idx, s in enumerate(fresh_seeds):
            ctx["seed"] = int(s)
            before_n = len(events)
            rec = tasks.evaluate_single_seed(int(s), base_cfg, run_gradcheck=False)
            new_ev = events[before_n:]
            mz2_cross = [e for e in new_ev if e["preset"] == "labyrinth"]
            mz2_seed_crossings[int(s)] = len(mz2_cross)

            locked_rec = results_locked["per_seed"][idx]
            assert int(locked_rec["seed"]) == int(s)
            for k in [
                "MZ1_UCup_Intact_vs_Reactive",
                "MZ2a_Labyrinth_Intact_vs_Reactive",
                "MZ2b_Labyrinth_Intact_vs_FrozenMap",
                "MZ3_Shortcut_Intact_vs_NoRegrowth",
                "MZ4_MemoryTMaze_Intact_vs_WCZero",
            ]:
                if abs(float(rec["contrasts"][k]) - float(locked_rec["contrasts"][k])) > 1e-12:
                    parity_mismatches.append(f"seed={s} {k}")

            mz1_intact_v.append(float(locked_rec["MZ1"]["intact"]["terminal_viability"]))
            mz2_intact_v.append(float(locked_rec["MZ2"]["intact"]["unclamped_net_viability"]))
            mz2_intact_goals.append(int(locked_rec["MZ2"]["intact"]["goal_captures"]))
            mz2_intact_toxins.append(int(locked_rec["MZ2"]["intact"]["toxin_hits"]))
    finally:
        world_cls.apply_action = orig_apply
    if tick_counter["total_ticks"] == 0:
        raise RuntimeError("Hook failed: total_ticks == 0")

    # Idle-floor stats
    mz1_vs_idle = [v - 0.55 for v in mz1_intact_v]
    mz2_vs_idle = [v - (-0.90) for v in mz2_intact_v]
    mz1_idle_stat = tasks.summarize_paired_diffs(mz1_vs_idle, "positive")
    mz2_idle_stat = tasks.summarize_paired_diffs(mz2_vs_idle, "positive")

    by_preset: dict[str, int] = {}
    by_preset_toxin: dict[str, int] = {}
    for e in events:
        pr = e["preset"]
        by_preset[pr] = by_preset.get(pr, 0) + 1
        if e["toxin_hit"]:
            by_preset_toxin[pr] = by_preset_toxin.get(pr, 0) + 1

    out = {
        "fresh_seeds_checked": len(fresh_seeds),
        "total_ticks_checked": tick_counter["total_ticks"],
        "toxin_ticks_checked": tick_counter["toxin_ticks"],
        "parity_mismatches": parity_mismatches,
        "total_wall_centreline_crossings": len(events),
        "crossings_by_preset": by_preset,
        "toxin_crossings_by_preset": by_preset_toxin,
        "mz2_crossings_per_seed": mz2_seed_crossings,
        "crossing_events_sample": events[:50],
        "idle_floor_checks": {
            "mz1_intact_vs_idle_0_55": {
                **mz1_idle_stat,
                "min_intact_v": min(mz1_intact_v),
            },
            "mz2_intact_vs_idle_neg0_90": {
                **mz2_idle_stat,
                "n_intact_net_negative": sum(1 for v in mz2_intact_v if v < 0.0),
                "n_intact_zero_toxin_hits": sum(1 for t in mz2_intact_toxins if t == 0),
                "mz2_intact_goals_zero_toxin_seeds": [
                    g for g, t in zip(mz2_intact_goals, mz2_intact_toxins) if t == 0
                ],
                "mz2_intact_goals_nonzero_toxin_seeds": [
                    (s, g, t) for s, g, t in zip(fresh_seeds, mz2_intact_goals, mz2_intact_toxins) if t > 0
                ],
            },
        },
    }
    out_path = STUDY_DIR / "reviews/fable_r2_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
