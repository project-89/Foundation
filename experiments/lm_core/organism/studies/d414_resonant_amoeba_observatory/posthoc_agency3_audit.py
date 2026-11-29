"""
Post-Hoc AGENCY-3 Action-Budget & Cost-Adjusted Audit (`posthoc_agency3_audit.py`).

Non-preregistered secondary diagnostic replaying `eval_agency_3`'s exact locked setup
(`d414_tasks.py:574-692`, `FRESH_SEEDS = 3001..3020`) across all 5 preregistered arms
(`intact`, `open_loop`, `obs_replay`, `wc_zero`, `elig_zero`) plus an auxiliary
non-preregistered `schedule_matched_posthoc` arm.

Verifies exact reproduction (`<= 1e-12`) against `artifacts/confirmatory_results.json`,
logs exact per-seed/per-arm pre-flip and post-flip `act` tick counts, post-flip
fallback-vs-scripted tick counts (`open_loop` and `schedule_matched_posthoc`
receive live `w.observe()` with `polarity_flipped=True` and fall back to
`org.current_motor_thrust(obs_step)` on `[0, 0]` pre-flip think slots),
metabolic costs, and zero-viability episode counts, and computes:
  (a) `R9_cost_adjusted`: `v_intact - (v_open_loop + (cost_open_loop - cost_intact))`
  (b) `R9_schedule_matched_posthoc`: `v_intact - v_schedule_matched_posthoc`

Zero AI, zero neural networks, zero bare `assert` statements, deterministic `py == pyO`.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True

THREAD_ENV_PIN: dict[str, str] = {
    "PYTHONDONTWRITEBYTECODE": "1",
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
    "ORGANISM_SPARSE": "0",
    "ORGANISM_NOISE_THREAD": "0",
    "ORGANISM_KERNEL": "exact",
}
for _env_k, _env_v in THREAD_ENV_PIN.items():
    os.environ[_env_k] = _env_v

from pathlib import Path

_PKG_DIR = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_DIR / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(_CACHE_DIR)

if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import argparse  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
from typing import Any  # noqa: E402

import numpy as np  # noqa: E402

from d414_amoeba_engine import AmoebaConfig, UnifiedResonantAmoeba, _require  # noqa: E402
from d414_tasks import FRESH_SEEDS, summarize_paired_diffs  # noqa: E402
from d414_world import PetriDishWorld, WorldConfig  # noqa: E402

PREREG_ARMS: tuple[str, ...] = (
    "intact",
    "open_loop",
    "obs_replay",
    "wc_zero",
    "elig_zero",
)
ALL_ARMS: tuple[str, ...] = (
    "intact",
    "open_loop",
    "obs_replay",
    "wc_zero",
    "elig_zero",
    "schedule_matched_posthoc",
)

CONFIRMATORY_ARM_KEY: dict[str, str] = {
    "intact": "intact_viability",
    "open_loop": "open_loop_viability",
    "obs_replay": "obs_replay_viability",
    "wc_zero": "wc_zero_viability",
    "elig_zero": "elig_zero_viability",
}


def _audit_single_seed(seed: int) -> dict[str, Any]:
    base_org = UnifiedResonantAmoeba(int(seed), AmoebaConfig())
    n_episodes = 12
    t_ep = 56
    t_flip = 20
    w_cfg = WorldConfig(
        respawn_entities=False,
        n_nutrients=2,
        n_toxins=1,
        n_distractors=1,
        initial_viability=1.0,
        entity_capture_radius=0.10,
        thrust_step_speed=1.05,
    )

    def _setup_flip_world(ep_seed: int, ep_idx: int) -> tuple[PetriDishWorld, int]:
        w = PetriDishWorld(ep_seed, w_cfg)
        ang = (ep_idx * 2.0 * math.pi) / float(n_episodes) + 0.4
        nuts = [e for e in w.entities if e["kind"] == "nutrient"]
        toxs = [e for e in w.entities if e["kind"] == "toxin"]
        nuts[0]["x"], nuts[0]["y"] = 0.48 * math.cos(ang), 0.48 * math.sin(ang)
        bx, by = 0.36 * math.cos(ang + math.pi), 0.36 * math.sin(ang + math.pi)
        nuts[1]["x"], nuts[1]["y"] = bx, by
        g = w._goal_entity()
        g["x"], g["y"] = 0.88 * math.cos(ang), 0.88 * math.sin(ang)
        if toxs:
            toxs[0]["x"], toxs[0]["y"] = (
                0.62 * math.cos(ang + 0.5 * math.pi),
                0.62 * math.sin(ang + 0.5 * math.pi),
            )
        return w, int(nuts[0]["id"])

    def _run_episode(
        ep: int,
        arm: str,
        *,
        yoked_obs: list[dict[str, Any]] | None = None,
        intact_modes: list[str] | None = None,
    ) -> dict[str, Any]:
        ep_seed = int(seed) * 500 + ep
        w, flip_id = _setup_flip_world(ep_seed, ep)
        org = base_org.clone(int(seed) * 5000 + ep)
        if arm == "wc_zero":
            org.intervene("wc_zero", True)
        elif arm == "elig_zero":
            org.intervene("elig_zero", True)
        elif arm == "obs_replay":
            org.intervene("elig_zero", True)

        recorded_obs: list[dict[str, Any]] = []
        mode_trace: list[str] = []
        pre_flip_dirs: list[list[float]] = []
        flipped_triggered = False
        pre_flip_act_ticks = 0
        post_flip_act_ticks = 0
        post_flip_fallback_ticks = 0
        post_flip_scripted_ticks = 0

        for t in range(t_ep):
            if t == t_flip:
                w.flip_entity(flip_id)
                w.drop_distractor()
                flipped_triggered = True

            if arm == "obs_replay" and yoked_obs is not None:
                obs = dict(yoked_obs[t])
                obs["polarity_flipped"] = False
                obs["last_outcome"] = 0.0
            else:
                obs = w.observe()
            recorded_obs.append(dict(obs))

            if flipped_triggered and (t_flip + 1) <= t <= (t_flip + 3):
                obs_step = dict(obs)
                obs_step["sensory_phasor"] = None
                obs_step["goal_vec"] = [0.0, 0.0]
            else:
                obs_step = obs

            dec = org.step(obs_step)

            if arm == "open_loop":
                if t < t_flip:
                    pre_flip_dirs.append(list(dec["thrust_vec"]))
                else:
                    idx_p = (t - t_flip) % max(len(pre_flip_dirs), 1)
                    dec["mode"] = "act"
                    tv_p = pre_flip_dirs[idx_p] if pre_flip_dirs else [1.0, 0.0]
                    if math.hypot(tv_p[0], tv_p[1]) < 1e-6:
                        tv_p = org.current_motor_thrust(obs_step)
                        post_flip_fallback_ticks += 1
                    else:
                        post_flip_scripted_ticks += 1
                    dec["thrust_vec"] = tv_p
            elif arm == "schedule_matched_posthoc":
                _require(intact_modes is not None and len(intact_modes) == t_ep, "Missing intact_modes")
                if t < t_flip:
                    pre_flip_dirs.append(list(dec["thrust_vec"]))
                else:
                    idx_p = (t - t_flip) % max(len(pre_flip_dirs), 1)
                    target_mode = str(intact_modes[t])
                    dec["mode"] = target_mode
                    if target_mode == "act":
                        tv_p = pre_flip_dirs[idx_p] if pre_flip_dirs else [1.0, 0.0]
                        if math.hypot(tv_p[0], tv_p[1]) < 1e-6:
                            tv_p = org.current_motor_thrust(obs_step)
                            post_flip_fallback_ticks += 1
                        else:
                            post_flip_scripted_ticks += 1
                        dec["thrust_vec"] = tv_p
                    else:
                        dec["thrust_vec"] = [0.0, 0.0]

            eff_mode = str(dec["mode"])
            mode_trace.append(eff_mode)
            if eff_mode == "act":
                if t < t_flip:
                    pre_flip_act_ticks += 1
                else:
                    post_flip_act_ticks += 1

            cons = w.apply_action(dec)
            if arm != "obs_replay":
                org.observe_consequence(cons)

        think_cost = float(w.think_cost_total)
        act_cost = float(w.act_cost_total)
        return {
            "viability": float(w.viability),
            "pre_flip_act_ticks": int(pre_flip_act_ticks),
            "post_flip_act_ticks": int(post_flip_act_ticks),
            "post_flip_fallback_ticks": int(post_flip_fallback_ticks),
            "post_flip_scripted_ticks": int(post_flip_scripted_ticks),
            "total_act_ticks": int(pre_flip_act_ticks + post_flip_act_ticks),
            "think_cost": think_cost,
            "act_cost": act_cost,
            "total_metabolic_cost": think_cost + act_cost,
            "zero_viability": bool(float(w.viability) <= 1e-12),
            "recorded_obs": recorded_obs,
            "mode_trace": mode_trace,
        }

    ep_records: dict[str, list[dict[str, Any]]] = {arm: [] for arm in ALL_ARMS}
    for ep in range(n_episodes):
        ri = _run_episode(ep, "intact")
        ro = _run_episode(ep, "open_loop")
        rr = _run_episode(ep, "obs_replay", yoked_obs=ro["recorded_obs"])
        rw = _run_episode(ep, "wc_zero")
        re_ = _run_episode(ep, "elig_zero")
        rs = _run_episode(ep, "schedule_matched_posthoc", intact_modes=ri["mode_trace"])
        ep_records["intact"].append(ri)
        ep_records["open_loop"].append(ro)
        ep_records["obs_replay"].append(rr)
        ep_records["wc_zero"].append(rw)
        ep_records["elig_zero"].append(re_)
        ep_records["schedule_matched_posthoc"].append(rs)

    arms_out: dict[str, dict[str, Any]] = {}
    for arm in ALL_ARMS:
        recs = ep_records[arm]
        arms_out[arm] = {
            "mean_pre_flip_act_ticks": float(np.mean([r["pre_flip_act_ticks"] for r in recs])),
            "mean_post_flip_act_ticks": float(np.mean([r["post_flip_act_ticks"] for r in recs])),
            "mean_post_flip_fallback_ticks": float(np.mean([r["post_flip_fallback_ticks"] for r in recs])),
            "mean_post_flip_scripted_ticks": float(np.mean([r["post_flip_scripted_ticks"] for r in recs])),
            "mean_total_act_ticks": float(np.mean([r["total_act_ticks"] for r in recs])),
            "mean_think_cost": float(np.mean([r["think_cost"] for r in recs])),
            "mean_act_cost": float(np.mean([r["act_cost"] for r in recs])),
            "mean_total_metabolic_cost": float(np.mean([r["total_metabolic_cost"] for r in recs])),
            "n_zero_viability_episodes": int(sum(1 for r in recs if r["zero_viability"])),
            "raw_viability": float(np.mean([r["viability"] for r in recs])),
        }

    v_int = arms_out["intact"]["raw_viability"]
    v_opn = arms_out["open_loop"]["raw_viability"]
    v_sch = arms_out["schedule_matched_posthoc"]["raw_viability"]
    c_int = arms_out["intact"]["mean_total_metabolic_cost"]
    c_opn = arms_out["open_loop"]["mean_total_metabolic_cost"]
    c_sch = arms_out["schedule_matched_posthoc"]["mean_total_metabolic_cost"]
    cost_gap = c_opn - c_int

    return {
        "seed": int(seed),
        "n_episodes": n_episodes,
        "t_ep": t_ep,
        "t_flip": t_flip,
        "arms": arms_out,
        "contrasts": {
            "R9_raw": float(v_int - v_opn),
            "R9_cost_adjusted": float(v_int - (v_opn + cost_gap)),
            "R9_schedule_matched_posthoc": float(v_int - v_sch),
            "cost_gap_open_loop_minus_intact": float(cost_gap),
            "cost_gap_schedule_matched_minus_intact": float(c_sch - c_int),
        },
    }


def run_audit(workers: int = 2) -> dict[str, Any]:
    _require(
        not isinstance(workers, bool) and isinstance(workers, int) and 1 <= workers <= 2,
        f"Local CPU worker cap is [1, 2], got {workers!r}",
    )
    conf_path = _PKG_DIR / "artifacts" / "confirmatory_results.json"
    _require(conf_path.is_file(), f"Missing confirmatory_results.json at {conf_path}")
    conf_data = json.loads(conf_path.read_text(encoding="utf-8"))
    conf_by_seed = {int(row["seed"]): row["AGENCY-3"] for row in conf_data["per_seed"]}

    seeds = list(FRESH_SEEDS)
    if workers == 1:
        per_seed = [_audit_single_seed(s) for s in seeds]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            per_seed = list(pool.map(_audit_single_seed, seeds))

    max_abs_diff = 0.0
    for row in per_seed:
        s = int(row["seed"])
        _require(s in conf_by_seed, f"Seed {s} missing from confirmatory_results.json")
        conf_a3 = conf_by_seed[s]
        for arm in PREREG_ARMS:
            rep_v = float(row["arms"][arm]["raw_viability"])
            ref_v = float(conf_a3[CONFIRMATORY_ARM_KEY[arm]])
            diff = abs(rep_v - ref_v)
            if diff > max_abs_diff:
                max_abs_diff = diff
            _require(
                diff <= 1e-12,
                f"Confirmatory mismatch on seed={s}, arm={arm}: reproduced={rep_v} vs ref={ref_v} (diff={diff})",
            )

    # Also verify exact schedule match for schedule_matched_posthoc vs intact
    max_schedule_cost_diff = max(
        abs(float(r["contrasts"]["cost_gap_schedule_matched_minus_intact"])) for r in per_seed
    )
    _require(
        max_schedule_cost_diff <= 1e-12,
        f"Schedule-matched cost mismatch: {max_schedule_cost_diff}",
    )

    arm_summary: dict[str, dict[str, Any]] = {}
    for arm in ALL_ARMS:
        arm_summary[arm] = {
            "mean_pre_flip_act_ticks": round(float(np.mean([r["arms"][arm]["mean_pre_flip_act_ticks"] for r in per_seed])), 6),
            "mean_post_flip_act_ticks": round(float(np.mean([r["arms"][arm]["mean_post_flip_act_ticks"] for r in per_seed])), 6),
            "mean_post_flip_fallback_ticks": round(float(np.mean([r["arms"][arm]["mean_post_flip_fallback_ticks"] for r in per_seed])), 6),
            "mean_post_flip_scripted_ticks": round(float(np.mean([r["arms"][arm]["mean_post_flip_scripted_ticks"] for r in per_seed])), 6),
            "mean_total_act_ticks": round(float(np.mean([r["arms"][arm]["mean_total_act_ticks"] for r in per_seed])), 6),
            "mean_think_cost": round(float(np.mean([r["arms"][arm]["mean_think_cost"] for r in per_seed])), 6),
            "mean_act_cost": round(float(np.mean([r["arms"][arm]["mean_act_cost"] for r in per_seed])), 6),
            "mean_total_metabolic_cost": round(float(np.mean([r["arms"][arm]["mean_total_metabolic_cost"] for r in per_seed])), 6),
            "total_zero_viability_episodes": int(sum(int(r["arms"][arm]["n_zero_viability_episodes"]) for r in per_seed)),
            "mean_raw_viability": round(float(np.mean([r["arms"][arm]["raw_viability"] for r in per_seed])), 6),
            "sd_raw_viability": round(float(np.std([r["arms"][arm]["raw_viability"] for r in per_seed], ddof=1)), 6),
        }

    r9_raw_vals = [float(r["contrasts"]["R9_raw"]) for r in per_seed]
    r9_cost_adj_vals = [float(r["contrasts"]["R9_cost_adjusted"]) for r in per_seed]
    r9_sched_vals = [float(r["contrasts"]["R9_schedule_matched_posthoc"]) for r in per_seed]
    cost_gaps = [float(r["contrasts"]["cost_gap_open_loop_minus_intact"]) for r in per_seed]

    return {
        "study_id": "d414_resonant_amoeba_observatory",
        "diagnostic_id": "posthoc_agency3_budget_audit",
        "preregistered": False,
        "non_preregistered_disclosure": (
            "Post-hoc secondary audit on locked FRESH_SEEDS (3001..3020); "
            "does not modify or replace preregistered confirmatory_results.json."
        ),
        "seeds": seeds,
        "n_seeds": len(seeds),
        "n_episodes_per_seed": 12,
        "t_ep": 56,
        "t_flip": 20,
        "think_wait_cost_per_tick": 0.0025,
        "act_thrust_cost_per_tick": 0.0120,
        "confirmatory_match_ok": True,
        "max_confirmatory_viability_abs_diff": float(max_abs_diff),
        "max_schedule_matched_cost_diff": float(max_schedule_cost_diff),
        "mean_cost_gap_open_loop_minus_intact": round(float(np.mean(cost_gaps)), 6),
        "sd_cost_gap_open_loop_minus_intact": round(float(np.std(cost_gaps, ddof=1)), 6),
        "arm_summary": arm_summary,
        "diagnostics": {
            "R9_raw": summarize_paired_diffs(r9_raw_vals, expected_direction="positive"),
            "R9_cost_adjusted": summarize_paired_diffs(r9_cost_adj_vals, expected_direction="positive"),
            "R9_schedule_matched_posthoc": summarize_paired_diffs(r9_sched_vals, expected_direction="positive"),
        },
        "per_seed": per_seed,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post-hoc AGENCY-3 action-budget audit.")
    parser.add_argument(
        "--out",
        type=str,
        default=str(_PKG_DIR / "artifacts" / "posthoc_agency3_audit.json"),
        help="Output JSON path (default: artifacts/posthoc_agency3_audit.json).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=2,
        help="Worker count (strictly 1 <= workers <= 2).",
    )
    parser.add_argument(
        "--stdout-json",
        action="store_true",
        help="Print deterministic JSON to stdout without writing output files.",
    )
    args = parser.parse_args(argv)

    if isinstance(args.workers, bool) or not (1 <= args.workers <= 2):
        print(f"Error: --workers must be in [1, 2], got {args.workers}", file=sys.stderr)
        return 2

    payload = run_audit(workers=int(args.workers))
    if args.stdout_json:
        print(json.dumps(payload, sort_keys=True))
        return 0

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    compact = {
        "confirmatory_match_ok": payload["confirmatory_match_ok"],
        "max_confirmatory_viability_abs_diff": payload["max_confirmatory_viability_abs_diff"],
        "mean_cost_gap_open_loop_minus_intact": payload["mean_cost_gap_open_loop_minus_intact"],
        "arm_summary": payload["arm_summary"],
        "diagnostics": payload["diagnostics"],
    }
    print(json.dumps(compact, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
