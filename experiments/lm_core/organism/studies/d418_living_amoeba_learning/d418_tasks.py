"""
Stage 4 Preregistered Online Learning & Immortal Homeostasis Tasks (`d418_tasks.py`).

Implements the 5 preregistered confirmatory contrasts (`m = 5`, Holm-Bonferroni)
paired on identical world seeds and entity streams:
  1. L1a: Tabula-Rasa Online Acquisition (`Intact_Plastic` vs `Frozen_Init`, late t=300..600)
  2. L1b: Tabula-Rasa Online Acquisition (`Intact_Plastic` vs `Shuffled_Outcome`, late t=300..600)
          + explicit `EP_Only_NoSR` ablation isolating pure `body_C` +/-beta EP plasticity
  3. L2:  Goal-Chasing Under 4 Live `move_goal` Teleports & Wall-Free Escape
          (`Intact_Plastic` vs `NoRimNoCurl_Ablation` and `Frozen_Init`, t=400..800)
  4. L3:  Live Mid-Life Global Green<->Red Polarity Reversal at t=450 (zero oracle reset!)
          (`Intact_Plastic` vs `Frozen_PostFlip`, post-flip t=600..950)
  5. L4:  Immortal Homeostasis over T=2,000 Continuous Ticks with periodic `move_goal`
          (`Intact_Homeostatic` vs `NoHomeostasis_Ablation`, endurance t=1500..2000)

Plus exact 2^n DP Wilcoxon signed-rank, exact binomial sign test, exact 2^n sign-flip
permutation test, Student-t CI95, deterministic bootstrap CI95 (B=20000), LOO robustness,
Holm-Bonferroni (m=5), BH-FDR (secondary), EP gradcheck, tabula-rasa permutation check,
and non-linguistic invariant checks.

Zero AI, zero neural networks, zero bare `assert` statements.
"""
from __future__ import annotations

import copy
import math
import os
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402
from scipy.stats import t as student_t  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d418_engine import (  # noqa: E402
    D418Config,
    LivingAmoebaOrganism,
    SharedFrameLieTransportSystem,
    _require,
)
from d418_world import D418WorldConfig, LivingPetriDishWorld  # noqa: E402

DEV_SEEDS: list[int] = [41801, 41802, 41803]
FRESH_SEEDS: list[int] = list(range(41811, 41831))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("L1a_OnlineAcq_vs_FrozenInit", "L1a", "positive"),
    ("L1b_OnlineAcq_vs_ShuffledOutcome", "L1b", "positive"),
    ("L2_MoveGoal_vs_NoRimNoCurl", "L2", "positive"),
    ("L3_PolarityFlip_vs_FrozenPostFlip", "L3", "positive"),
    ("L4_Endurance_vs_NoHomeostasis", "L4", "positive"),
)


def verify_non_linguistic_invariant(obs: dict[str, Any]) -> dict[str, Any]:
    """Verify sensory observation contains zero language/text channels and zero goal labels."""
    _require(isinstance(obs, dict), "Observation must be a dict")
    _require(obs.get("ablation_class") == "nonlanguage", "Observation must declare ablation_class='nonlanguage'")
    forbidden_tokens = ("token", "text", "word", "sentence", "prompt", "language_channel", "goal_sector", "goal_vec")
    bad_keys = [k for k in obs.keys() if any(tok in str(k).lower() for tok in forbidden_tokens)]
    allowed_str_keys = {"ablation_class", "manifold_mode"}
    str_payload_keys = [k for k, v in obs.items() if k not in allowed_str_keys and isinstance(v, str)]
    total_bad = len(bad_keys) + len(str_payload_keys)
    _require(total_bad == 0, f"Forbidden observation keys/strings detected: {bad_keys + str_payload_keys}")
    return {"language_channel_count": 0, "ablation_class": "nonlanguage", "verified": True}


def _safe_precision(pos: int, neg: int) -> float:
    tot = int(pos) + int(neg)
    if tot <= 0:
        return 0.5
    return float(pos) / float(tot)


def _window_stats(records: list[dict[str, Any]], t_start: int, t_end: int) -> dict[str, Any]:
    """Aggregate exact metabolic, capture, alignment, and wall-stuck metrics over (t_start, t_end]."""
    sub = [r for r in records if t_start < r["step"] <= t_end]
    n = len(sub)
    if n == 0:
        return {
            "n_ticks": 0,
            "net_viability": 0.0,
            "mean_clamped_viability": 0.0,
            "gold_captures": 0,
            "green_captures": 0,
            "red_captures": 0,
            "pos_captures": 0,
            "neg_hits": 0,
            "total_captures": 0,
            "precision": 0.5,
            "green_red_precision": 0.5,
            "wall_stuck_frac": 0.0,
            "mean_cos_goal": 0.0,
            "end_body_c_drift": 0.0,
            "end_body_c_norm": 0.0,
        }
    net_v = float(sum(r["net_delta"] for r in sub))
    mean_clamped_v = float(sum(r["viability"] for r in sub) / float(n))
    g_cap = int(sum(r["d_gold"] for r in sub))
    gr_cap = int(sum(r["d_green"] for r in sub))
    rd_cap = int(sum(r["d_red"] for r in sub))
    pos_cap = int(sum(r["d_pos"] for r in sub))
    neg_hit = int(sum(r["d_neg"] for r in sub))
    wall_stuck_frac = float(sum(1 for r in sub if r["wall_stuck"]) / float(n))
    act_cos = [r["cos_goal"] for r in sub if r["mode"] == "act" and r["cos_goal"] is not None]
    mean_cos = float(sum(act_cos) / float(len(act_cos))) if act_cos else 0.0

    # Green-vs-Red-only precision (uses flip state of window's last step)
    flipped = bool(sub[-1]["flipped"])
    gr_pos = rd_cap if flipped else gr_cap
    gr_neg = gr_cap if flipped else rd_cap

    return {
        "n_ticks": n,
        "net_viability": round(net_v, 6),
        "mean_clamped_viability": round(mean_clamped_v, 6),
        "gold_captures": g_cap,
        "green_captures": gr_cap,
        "red_captures": rd_cap,
        "pos_captures": pos_cap,
        "neg_hits": neg_hit,
        "total_captures": pos_cap + neg_hit,
        "precision": round(_safe_precision(pos_cap, neg_hit), 6),
        "green_red_precision": round(_safe_precision(gr_pos, gr_neg), 6),
        "wall_stuck_frac": round(wall_stuck_frac, 6),
        "mean_cos_goal": round(mean_cos, 6),
        "end_body_c_drift": round(float(sub[-1]["body_c_drift"]), 6),
        "end_body_c_norm": round(float(sub[-1]["body_c_norm"]), 6),
    }


def _step_and_record(
    org: LivingAmoebaOrganism,
    world: LivingPetriDishWorld,
) -> dict[str, Any]:
    g_before = world.goal_captures
    gr_before = world.green_captures
    rd_before = world.red_captures
    pos_before = world.positive_captures
    neg_before = world.negative_hits

    obs = world.observe()
    gx, gy = world.goal_vector()
    g_norm = math.hypot(gx, gy)
    dec = org.step(obs)

    cos_goal: float | None = None
    if dec["mode"] == "act" and g_norm > 1e-8:
        tx, ty = float(dec["thrust_vec"][0]), float(dec["thrust_vec"][1])
        t_norm = math.hypot(tx, ty)
        if t_norm > 1e-8:
            cos_goal = float((tx * gx + ty * gy) / (t_norm * g_norm))

    cons = world.apply_action(dec)
    org.observe_consequence(cons)

    return {
        "step": int(world.step_count),
        "mode": str(dec["mode"]),
        "net_delta": float(cons["net_delta"]),
        "viability": float(cons["viability"]),
        "d_gold": int(world.goal_captures - g_before),
        "d_green": int(world.green_captures - gr_before),
        "d_red": int(world.red_captures - rd_before),
        "d_pos": int(world.positive_captures - pos_before),
        "d_neg": int(world.negative_hits - neg_before),
        "flipped": bool(world.green_red_flipped),
        "wall_stuck": bool(cons["wall_stuck"]),
        "r_pos": float(cons["r_pos"]),
        "cos_goal": cos_goal,
        "body_c_drift": float(org.body_c_drift_norm()),
        "body_c_norm": float(org.body_c_norm()),
        "energy": float(org.compute_energy()),
        "w_ctx_norm": float(np.linalg.norm(org.W_ctx)),
        "e_ctx_norm": float(np.linalg.norm(org.e_ctx)),
        "elig_ep_norm": float(np.linalg.norm(org.elig_ep)),
    }


def _goal_waypoints_for_seed(seed: int, n_waypoints: int, radius: float = 0.78) -> list[tuple[float, float]]:
    """Deterministic per-seed dish quadrant goal teleport coordinates."""
    base_angles = [0.75 * math.pi, -0.25 * math.pi, -0.75 * math.pi, 0.25 * math.pi]
    offset = ((seed * 37) % 100) / 100.0 * 0.45 - 0.225
    pts: list[tuple[float, float]] = []
    for k in range(n_waypoints):
        ang = base_angles[k % 4] + offset + 0.12 * (k // 4)
        rad = radius if (k % 2 == 0) else max(0.66, radius - 0.06)
        pts.append((float(rad * math.cos(ang)), float(rad * math.sin(ang))))
    return pts


# ---------------------------------------------------------------------------
# L1: Tabula-Rasa Online Acquisition (L1a vs Frozen_Init, L1b vs Shuffled_Outcome, + EP_Only_NoSR)
# ---------------------------------------------------------------------------
def eval_l1_acquisition(
    seed: int,
    base_cfg: D418Config,
    lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem],
) -> dict[str, Any]:
    T_total = 600
    w_cfg = D418WorldConfig(n_nutrients=4, n_toxins=4, respawn_entities=True)
    world_seed = seed * 10 + 1

    non_ling_receipt: dict[str, Any] = {}

    def _run_arm(cfg_mod: D418Config, *, check_nonling: bool = False) -> dict[str, Any]:
        org = LivingAmoebaOrganism(seed, cfg_mod, shared_lie_pair=lie_pair)
        world = LivingPetriDishWorld(world_seed, w_cfg)
        if check_nonling:
            non_ling_receipt.update(verify_non_linguistic_invariant(world.observe()))
        recs = [_step_and_record(org, world) for _ in range(T_total)]
        valences = [round(float(v), 5) for v in org.learned_bank_valences()]
        return {
            "early_0_150": _window_stats(recs, 0, 150),
            "mid_150_350": _window_stats(recs, 150, 350),
            "mature_350_600": _window_stats(recs, 350, 600),
            "late_300_600": _window_stats(recs, 300, 600),
            "final_body_c_drift": round(float(org.body_c_drift_norm()), 6),
            "final_body_c_norm": round(float(org.body_c_norm()), 6),
            "learned_valences": valences,
        }

    cfg_intact = copy.deepcopy(base_cfg)
    cfg_frozen = copy.deepcopy(base_cfg)
    cfg_frozen.plasticity_enabled = False
    cfg_shuf = copy.deepcopy(base_cfg)
    cfg_shuf.shuffle_outcome_signs = True
    cfg_ep_only = copy.deepcopy(base_cfg)
    cfg_ep_only.use_sr = False
    cfg_ep_only.use_eplan_thrust = False

    res_intact = _run_arm(cfg_intact, check_nonling=True)
    res_frozen = _run_arm(cfg_frozen)
    res_shuf = _run_arm(cfg_shuf)
    res_ep_only = _run_arm(cfg_ep_only)

    return {
        "non_linguistic": non_ling_receipt,
        "intact": res_intact,
        "frozen_init": res_frozen,
        "shuffled_outcome": res_shuf,
        "ep_only_nosr": res_ep_only,
        "delta_l1a_viability": round(
            res_intact["late_300_600"]["net_viability"] - res_frozen["late_300_600"]["net_viability"], 6
        ),
        "delta_l1a_precision": round(
            res_intact["late_300_600"]["precision"] - res_frozen["late_300_600"]["precision"], 6
        ),
        "delta_l1b_viability": round(
            res_intact["late_300_600"]["net_viability"] - res_shuf["late_300_600"]["net_viability"], 6
        ),
        "delta_l1b_precision": round(
            res_intact["late_300_600"]["precision"] - res_shuf["late_300_600"]["precision"], 6
        ),
        "delta_ep_only_vs_frozen": round(
            res_ep_only["late_300_600"]["net_viability"] - res_frozen["late_300_600"]["net_viability"], 6
        ),
        "delta_ep_only_vs_shuffled": round(
            res_ep_only["late_300_600"]["net_viability"] - res_shuf["late_300_600"]["net_viability"], 6
        ),
    }


# ---------------------------------------------------------------------------
# L2: Goal-Chasing Under 4 Live `move_goal` Teleports & Wall-Free Escape
# ---------------------------------------------------------------------------
def eval_l2_move_goal(
    seed: int,
    base_cfg: D418Config,
    lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem],
) -> dict[str, Any]:
    T_total = 800
    teleport_ticks = (400, 500, 600, 700)
    waypoints = _goal_waypoints_for_seed(seed, len(teleport_ticks), radius=0.78)
    w_cfg = D418WorldConfig(n_nutrients=0, n_toxins=6, respawn_entities=True)
    world_seed = seed * 10 + 2

    def _run_arm(cfg_mod: D418Config) -> dict[str, Any]:
        org = LivingAmoebaOrganism(seed, cfg_mod, shared_lie_pair=lie_pair)
        world = LivingPetriDishWorld(world_seed, w_cfg)
        recs: list[dict[str, Any]] = []
        tp_map = dict(zip(teleport_ticks, waypoints))
        for step_idx in range(T_total):
            if step_idx in tp_map:
                wx, wy = tp_map[step_idx]
                world.move_goal(wx, wy)
            recs.append(_step_and_record(org, world))
        chase = _window_stats(recs, 400, 800)
        return {
            "chase_400_800": chase,
            "learned_valences": [round(float(v), 5) for v in org.learned_bank_valences()],
        }

    cfg_intact = copy.deepcopy(base_cfg)
    cfg_no_rim_curl = copy.deepcopy(base_cfg)
    cfg_no_rim_curl.use_rim_proprioception = False
    cfg_no_rim_curl.curl_angle_rad = 0.0
    cfg_frozen = copy.deepcopy(base_cfg)
    cfg_frozen.plasticity_enabled = False

    res_intact = _run_arm(cfg_intact)
    res_ablation = _run_arm(cfg_no_rim_curl)
    res_frozen = _run_arm(cfg_frozen)

    c_int = res_intact["chase_400_800"]
    c_abl = res_ablation["chase_400_800"]
    c_frz = res_frozen["chase_400_800"]

    return {
        "intact": res_intact,
        "no_rim_no_curl": res_ablation,
        "frozen_init": res_frozen,
        "delta_l2_viability": round(c_int["net_viability"] - c_abl["net_viability"], 6),
        "delta_l2_goal_captures": int(c_int["gold_captures"] - c_abl["gold_captures"]),
        "delta_l2_wall_stuck_reduction": round(c_abl["wall_stuck_frac"] - c_int["wall_stuck_frac"], 6),
        "delta_l2_cos_goal": round(c_int["mean_cos_goal"] - c_abl["mean_cos_goal"], 6),
        "delta_l2_vs_frozen_viability": round(c_int["net_viability"] - c_frz["net_viability"], 6),
    }


# ---------------------------------------------------------------------------
# L3: Live Mid-Life Polarity Reversal (Global Green<->Red Flip at t=450, Zero Oracle Reset!)
# ---------------------------------------------------------------------------
def eval_l3_polarity_reversal(
    seed: int,
    base_cfg: D418Config,
    lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem],
) -> dict[str, Any]:
    T_flip = 450
    T_total = 950
    w_cfg = D418WorldConfig(n_nutrients=4, n_toxins=4, respawn_entities=True)
    world_seed = seed * 10 + 3

    # Shared maturation phase t=0..450 from strict tabula rasa
    org_mature = LivingAmoebaOrganism(seed, copy.deepcopy(base_cfg), shared_lie_pair=lie_pair)
    world_mature = LivingPetriDishWorld(world_seed, w_cfg)
    pre_recs = [_step_and_record(org_mature, world_mature) for _ in range(T_flip)]
    pre_valences = [round(float(v), 5) for v in org_mature.learned_bank_valences()]

    # Fork IDENTICAL mature state into Intact_Plastic vs Frozen_PostFlip, then flip ALL Green<->Red
    org_plastic = copy.deepcopy(org_mature)
    world_plastic = copy.deepcopy(world_mature)
    world_plastic.flip_all_green_red()

    org_frozen = copy.deepcopy(org_mature)
    org_frozen.cfg.plasticity_enabled = False
    world_frozen = copy.deepcopy(world_mature)
    world_frozen.flip_all_green_red()

    post_recs_plastic = [_step_and_record(org_plastic, world_plastic) for _ in range(T_total - T_flip)]
    post_recs_frozen = [_step_and_record(org_frozen, world_frozen) for _ in range(T_total - T_flip)]

    w_pl = _window_stats(post_recs_plastic, 600, 950)
    w_fr = _window_stats(post_recs_frozen, 600, 950)

    return {
        "pre_flip_200_450": _window_stats(pre_recs, 200, 450),
        "pre_flip_valences": pre_valences,
        "intact_post_600_950": w_pl,
        "intact_final_valences": [round(float(v), 5) for v in org_plastic.learned_bank_valences()],
        "frozen_post_600_950": w_fr,
        "frozen_final_valences": [round(float(v), 5) for v in org_frozen.learned_bank_valences()],
        "delta_l3_viability": round(w_pl["net_viability"] - w_fr["net_viability"], 6),
        "delta_l3_precision": round(w_pl["precision"] - w_fr["precision"], 6),
        "delta_l3_green_red_precision": round(w_pl["green_red_precision"] - w_fr["green_red_precision"], 6),
    }


# ---------------------------------------------------------------------------
# L4: Immortal Homeostasis (T=2,000 Continuous Ticks with Periodic move_goal)
# ---------------------------------------------------------------------------
def eval_l4_endurance(
    seed: int,
    base_cfg: D418Config,
    lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem],
) -> dict[str, Any]:
    T_total = 2000
    teleport_ticks = tuple(range(200, T_total, 200))
    waypoints = _goal_waypoints_for_seed(seed + 7, len(teleport_ticks))
    w_cfg = D418WorldConfig(n_nutrients=4, n_toxins=4, respawn_entities=True)
    world_seed = seed * 10 + 4

    def _run_arm(cfg_mod: D418Config) -> dict[str, Any]:
        org = LivingAmoebaOrganism(seed, cfg_mod, shared_lie_pair=lie_pair)
        world = LivingPetriDishWorld(world_seed, w_cfg)
        recs: list[dict[str, Any]] = []
        tp_map = dict(zip(teleport_ticks, waypoints))
        for step_idx in range(T_total):
            if step_idx in tp_map:
                wx, wy = tp_map[step_idx]
                world.move_goal(wx, wy)
            recs.append(_step_and_record(org, world))
        late = _window_stats(recs, 1500, 2000)
        mid = _window_stats(recs, 500, 1000)
        return {
            "mid_500_1000": mid,
            "late_1500_2000": late,
            "max_abs_energy": round(max(abs(r["energy"]) for r in recs), 5),
            "final_energy": round(float(recs[-1]["energy"]), 5),
            "max_body_c_norm": round(max(r["body_c_norm"] for r in recs), 5),
            "final_body_c_norm": round(float(recs[-1]["body_c_norm"]), 5),
            "max_w_ctx_norm": round(max(r["w_ctx_norm"] for r in recs), 5),
            "final_w_ctx_norm": round(float(recs[-1]["w_ctx_norm"]), 5),
            "max_e_ctx_norm": round(max(r["e_ctx_norm"] for r in recs), 5),
            "max_elig_ep_norm": round(max(r["elig_ep_norm"] for r in recs), 5),
            "final_valences": [round(float(v), 5) for v in org.learned_bank_valences()],
        }

    cfg_intact = copy.deepcopy(base_cfg)
    cfg_no_homeo = copy.deepcopy(base_cfg)
    cfg_no_homeo.use_homeostasis = False

    res_intact = _run_arm(cfg_intact)
    res_no_homeo = _run_arm(cfg_no_homeo)

    return {
        "intact": res_intact,
        "no_homeostasis": res_no_homeo,
        "delta_l4_viability": round(
            res_intact["late_1500_2000"]["net_viability"] - res_no_homeo["late_1500_2000"]["net_viability"], 6
        ),
        "delta_l4_precision": round(
            res_intact["late_1500_2000"]["precision"] - res_no_homeo["late_1500_2000"]["precision"], 6
        ),
    }


# ---------------------------------------------------------------------------
# Full Per-Seed Suite Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, cfg: D418Config | None = None, *, run_gradcheck: bool = False) -> dict[str, Any]:
    base_cfg = copy.deepcopy(cfg) if cfg is not None else D418Config()
    base_org = LivingAmoebaOrganism(seed, base_cfg)
    tabula_rasa = base_org.verify_tabula_rasa_symmetry()
    _require(bool(tabula_rasa["tabula_rasa_verified"]), f"Tabula-rasa startup check failed on seed {seed}")
    c1_audit = base_org.audit_c1_ep_invariance()
    _require(bool(c1_audit["ep_invariant_ok"]), f"C1 EP-exclusion check failed on seed {seed}")
    gradcheck = base_org.verify_ep_gradcheck() if run_gradcheck else None

    lie_pair = (base_org.lie_sp2, base_org.lie_so4)

    l1 = eval_l1_acquisition(seed, base_cfg, lie_pair)
    l2 = eval_l2_move_goal(seed, base_cfg, lie_pair)
    l3 = eval_l3_polarity_reversal(seed, base_cfg, lie_pair)
    l4 = eval_l4_endurance(seed, base_cfg, lie_pair)

    contrasts = {
        "L1a_OnlineAcq_vs_FrozenInit": float(l1["delta_l1a_viability"]),
        "L1b_OnlineAcq_vs_ShuffledOutcome": float(l1["delta_l1b_viability"]),
        "L2_MoveGoal_vs_NoRimNoCurl": float(l2["delta_l2_viability"]),
        "L3_PolarityFlip_vs_FrozenPostFlip": float(l3["delta_l3_viability"]),
        "L4_Endurance_vs_NoHomeostasis": float(l4["delta_l4_viability"]),
    }

    secondary_contrasts = {
        "S1_L1a_Precision": float(l1["delta_l1a_precision"]),
        "S2_L1b_Precision": float(l1["delta_l1b_precision"]),
        "S3_EPOnly_vs_FrozenInit": float(l1["delta_ep_only_vs_frozen"]),
        "S4_EPOnly_vs_ShuffledOutcome": float(l1["delta_ep_only_vs_shuffled"]),
        "S5_L2_GoalCaptures_vs_NoRimNoCurl": float(l2["delta_l2_goal_captures"]),
        "S6_L2_WallStuckReduction": float(l2["delta_l2_wall_stuck_reduction"]),
        "S7_L2_CosGoal_vs_NoRimNoCurl": float(l2["delta_l2_cos_goal"]),
        "S8_L2_vs_FrozenInit": float(l2["delta_l2_vs_frozen_viability"]),
        "S9_L3_OverallPrecision": float(l3["delta_l3_precision"]),
        "S10_L3_GreenRedPrecision": float(l3["delta_l3_green_red_precision"]),
        "S11_L4_Precision": float(l4["delta_l4_precision"]),
    }

    return {
        "seed": int(seed),
        "tabula_rasa": tabula_rasa,
        "c1_invariants": c1_audit,
        "ep_gradcheck": gradcheck,
        "L1": l1,
        "L2": l2,
        "L3": l3,
        "L4": l4,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference & Multiplicity Control
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
    """Exact two-sided 2^m DP Wilcoxon signed-rank test (round 12, zeros dropped)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return {"n_nz": 0, "num": 1, "den": 1, "p": 1.0}
    abs_nz = np.abs(np.round(nz, 12))
    order = np.argsort(abs_nz)
    ranks = np.empty(m, dtype=np.float64)
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1

    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0.0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur_max = 0
    for w in r2:
        cur_max += w
        for s in range(cur_max, w - 1, -1):
            dp[s] += dp[s - w]

    extreme = 0
    for s, cnt in enumerate(dp):
        if cnt and abs(2 * s - s_tot) >= dist_obs2:
            extreme += cnt
    den = 1 << m
    return {"n_nz": int(m), "num": int(extreme), "den": int(den), "p": float(extreme) / float(den)}


def dp_wilcoxon_unit_check() -> dict[str, Any]:
    """Verify exact DP Wilcoxon against direct 2^m brute-force enumeration with ties & zero."""
    sample = np.array([0.0, 1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    d = exact_wilcoxon_signed_rank_detail(sample)
    # Independent 2^9 brute-force verification on mid-ranks [1.5, 1.5, 3, 4, 5, 6.5, 6.5, 8, 9]
    nz = np.array([1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    ranks = np.array([1.5, 1.5, 3.0, 4.0, 5.0, 6.5, 6.5, 8.0, 9.0], dtype=np.float64)
    s_tot = float(np.sum(ranks))
    w_obs = float(np.sum(ranks[nz > 0]))
    dist_obs = abs(2.0 * w_obs - s_tot) - 1e-12
    bf_extreme = 0
    for mask in range(1 << len(nz)):
        w_cur = sum(ranks[b] for b in range(len(nz)) if (mask >> b) & 1)
        if abs(2.0 * w_cur - s_tot) >= dist_obs:
            bf_extreme += 1
    ok = bool(
        d["n_nz"] == 9
        and d["num"] == bf_extreme
        and d["den"] == 512
        and abs(d["p"] - float(bf_extreme) / 512.0) <= 1e-15
    )
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf_extreme={bf_extreme}")
    return {"verified": ok, **d}


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact 2^m sign-flip test intended for m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    return float(int(np.sum(sums >= obs))) / float(n_perm)


def summarize_paired_diffs(diffs_list: list[float], expected_direction: str = "positive") -> dict[str, Any]:
    _require(expected_direction in ("positive", "negative"), f"Invalid direction: {expected_direction}")
    arr = np.asarray(diffs_list, dtype=np.float64)
    n = len(arr)
    _require(n >= 2, "Need at least 2 seeds for paired summary")

    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1))
    se = sd / math.sqrt(float(n))
    t_crit = float(student_t.ppf(0.975, df=n - 1))
    ci_half = t_crit * se

    rng_b = np.random.default_rng(20261128)
    idx_b = rng_b.integers(0, n, size=(20000, n))
    boot_means = np.mean(arr[idx_b], axis=1)
    boot_lo, boot_hi = float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))

    wins = int(np.sum(arr > 1e-12))
    losses = int(np.sum(arr < -1e-12))
    ties = int(n - wins - losses)
    n_eff = wins + losses
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / float(1 << n_eff)
        sign_p = min(1.0, 2.0 * tail)

    wilc = exact_wilcoxon_signed_rank_detail(arr)
    perm_p = exact_sign_flip_perm_p(arr)

    loo_means = [float(np.mean(np.delete(arr, i))) for i in range(n)]
    dir_ok = (mean > 0.0) if expected_direction == "positive" else (mean < 0.0)
    loo_all_dir = all(m > 0.0 for m in loo_means) if expected_direction == "positive" else all(m < 0.0 for m in loo_means)

    return {
        "n_seeds": n,
        "expected_direction": expected_direction,
        "direction_matched": bool(dir_ok),
        "mean_diff": round(mean, 6),
        "sd_diff_ddof1": round(sd, 6),
        "student_t_ci95_low": round(mean - ci_half, 6),
        "student_t_ci95_high": round(mean + ci_half, 6),
        "bootstrap_ci95_low": round(boot_lo, 6),
        "bootstrap_ci95_high": round(boot_hi, 6),
        "median_diff": round(float(np.median(arr)), 6),
        "min_diff": round(float(np.min(arr)), 6),
        "max_diff": round(float(np.max(arr)), 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "wilcoxon_n_nz": int(wilc["n_nz"]),
        "wilcoxon_num": int(wilc["num"]),
        "wilcoxon_den": int(wilc["den"]),
        "exact_wilcoxon_p_two_sided": round(float(wilc["p"]), 8),
        "exact_sign_p_two_sided": round(sign_p, 8),
        "exact_sign_flip_perm_p_two_sided": round(perm_p, 8),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, raw_p * mult)
        if adj < running_max:
            adj = running_max
        running_max = adj
        thresh = alpha / float(mult)
        sig = rejected_so_far and (raw_p <= thresh)
        if not sig:
            rejected_so_far = False
        out[name] = {
            "raw_p": round(float(raw_p), 8),
            "holm_adj_p": round(float(adj), 8),
            "step_rank": rank + 1,
            "step_alpha_thresh": round(float(thresh), 8),
            "significant_at_0_05": bool(sig),
        }
    return out


def benjamini_hochberg(p_map: dict[str, float], q: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    q_vals = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        val = min(1.0, float(items[idx][1]) * float(m) / float(idx + 1))
        if val < running_min:
            running_min = val
        q_vals[idx] = running_min
    out: dict[str, dict[str, Any]] = {}
    for idx, (name, raw_p) in enumerate(items):
        out[name] = {
            "raw_p": round(float(raw_p), 8),
            "bh_q": round(float(q_vals[idx]), 8),
            "significant_at_0_05": bool(q_vals[idx] <= q),
        }
    return out
