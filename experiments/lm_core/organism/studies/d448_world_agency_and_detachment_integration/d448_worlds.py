"""
Stage S12 (`d448_world_agency_and_detachment_integration`) Strict Equal-Unit-Norm Environments,
Dev Hyperparameter Selection, & Per-Seed Evaluation (`d448_worlds.py`).

Implements all 4 confirmatory rungs (`WAD-1 .. WAD-4`) with:
  - STRICT equal unit Euclidean norm (`||x|| == 1.000000`) on EVERY sensory observation across
    all 4 rungs and all arms (zero norm-shortcut channel!).
  - Identical continuous-oscillator readout port `port_decode_channel(amps)` across every arm.
  - Strictly dev-only tuning (`DEV_SEEDS = 44801..44805`) frozen via `selection_sha256` before
    touching `FRESH_SEEDS = 44811..44830`.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import itertools
import json
import math
import os
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402

from d448_body import (  # noqa: E402
    Agency1CalibParams,
    Agency1OscillatorCore,
    Agency2Config,
    Agency2DriveParams,
    Agency2ThreeWayCore,
    S3CoreConfig,
    S3WorldCore,
    _require,
    build_abelian_z6_so12,
    build_s3_regular_so12,
    make_givens_so_d,
    s3_commutes,
    s3_coset_face,
    s3_mul,
    unit_vec,
)
from d448_lang import (  # noqa: E402
    LeakyCoreLangCoupled,
    ReadOnlyLangInterface,
)

DEV_SEEDS: tuple[int, ...] = (44801, 44802, 44803, 44804, 44805)
FRESH_SEEDS: tuple[int, ...] = tuple(range(44811, 44831))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("WAD_1_LiveMindS3_vs_MaxComparator_Viab", "WAD-1", "positive", "wilcoxon"),
    ("WAD_2_OscAgency1_vs_MaxComparator_Util", "WAD-2", "positive", "wilcoxon"),
    ("WAD_3_OscAgency2_vs_MaxComparator_Viab", "WAD-3", "positive", "wilcoxon"),
    ("WAD_4_LiveMindDetached_vs_MaxDetachedComparator_Viab", "WAD-4", "positive", "wilcoxon"),
)

# Pruned, strictly non-redundant mechanistic secondary contrasts (one per rung, BH-FDR m = 4)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_WAD1_NonAbelian_OrderInteraction_DiD", "WAD-1", "positive"),
    ("S2_WAD2_OscAgency1_LowVsHighClarity_WaitSelectivity", "WAD-2", "positive"),
    ("S3_WAD3_ThreeWay_vs_NoReplayLearnSkip_Domain0Acc", "WAD-3", "positive"),
    ("S4_WAD4_LeakyCore_DetachmentCollapse_Magnitude", "WAD-4", "positive"),
)


@dataclass(frozen=True)
class D448Config:
    # WAD-1: Multi-step non-Abelian S_3 consequence world
    wad1_n_episodes: int = 24
    wad1_ticks: int = 6
    wad1_obs_noise_sigma: float = 0.22
    # WAD-2: Continuous-SNR AGENCY-1 Speak-vs-Wait
    wad2_n_trials: int = 48
    wad2_n_classes: int = 8
    wad2_dim: int = 32
    wad2_alpha_lo: float = 0.18
    wad2_alpha_hi: float = 0.90
    wad2_alpha_boost: float = 0.45
    wad2_alpha_cap: float = 0.95
    wad2_reward_R: float = 1.0
    wad2_loss_L: float = 1.6
    wad2_c_wait: float = 0.24
    # WAD-3: Bounded-budget 3-way {Learn, Replay, Skip} AGENCY-2
    wad3_ticks: int = 60
    wad3_n_domains: int = 3
    wad3_classes_per_domain: int = 6
    wad3_dim: int = 32
    wad3_e_max: float = 24.0
    wad3_m_max: int = 20
    wad3_c_learn: float = 1.0
    wad3_c_replay: float = 0.45
    wad3_stream_noise: float = 0.28
    wad3_probe_noise: float = 0.48
    wad3_probes_per_class: int = 8
    # WAD-4: Live executing LangInterface detachment invariance & LeakyCore negative control
    wad4_n_episodes: int = 24
    wad4_ticks: int = 6
    wad4_obs_noise_sigma: float = 0.22


def _make_rng(seed: int, salt: int) -> np.random.Generator:
    """Deterministic independent PCG64 stream keyed by `(seed, salt)`."""
    h = hashlib.sha256(f"d448:{int(seed)}:{int(salt)}".encode("utf-8")).digest()
    s_int = int.from_bytes(h[:16], "little")
    return np.random.default_rng(s_int)


def port_decode_channel(amps: np.ndarray) -> int:
    """
    Port `IF-MOUTH-WORLD` actuator channel readout (lives strictly outside `d448_body.py`).
    Identical across every arm and every comparator.
    """
    arr = np.asarray(amps, dtype=np.float64).ravel()
    return int(np.argmax(arr * arr))


def compute_selection_sha256(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


# =============================================================================
# RUNG 1 (`WAD-1`) & RUNG 4 (`WAD-4`) — Strict Unit-Norm `S_3` Consequence World
# =============================================================================

class S3ConsequenceWorld:
    """
    Multi-step non-Abelian `S_3` consequence world:
      - Latent state `g_t in S_3`, transition `g_{t+1} = a_t * g_t * d_t`.
      - Partial noisy unit-norm observation `o_t in S^{15}` (`||o_t|| == 1.000000`):
          dims `0..7`: noisy partial coset embedding of `g_t(0) in {0, 1, 2}`
          dims `8..15`: noisy embedding of imminent exogenous perturbation `d_t in S_3`
      - Step viability `v_t = 1.0` iff `g_{t+1} == e`, else `0.0`.
    """

    def __init__(self, seed: int, salt: int, noise_sigma: float) -> None:
        rng = _make_rng(seed, salt)
        q1 = make_givens_so_d(8, rng, n_sweeps=5)
        q2 = make_givens_so_d(8, rng, n_sweeps=5)
        self.coset_protos = np.ascontiguousarray(q1[:3], dtype=np.float64)  # (3, 8) orthonormal
        self.dist_protos = np.ascontiguousarray(q2[:6], dtype=np.float64)   # (6, 8) orthonormal
        self.noise_sigma = float(noise_sigma)

    def sample_episodes(
        self,
        seed: int,
        salt: int,
        n_episodes: int,
        n_ticks: int,
    ) -> list[dict[str, Any]]:
        rng = _make_rng(seed, salt)
        episodes: list[dict[str, Any]] = []
        for ep in range(int(n_episodes)):
            g0 = int(rng.integers(0, 6))
            d_seq = [int(rng.integers(0, 6)) for _ in range(int(n_ticks))]
            # Pre-draw unit noise perturbations per tick so paired arm comparisons share exact noise!
            eps_coset = rng.standard_normal((int(n_ticks), 8))
            eps_dist = rng.standard_normal((int(n_ticks), 8))
            episodes.append({
                "ep_idx": ep,
                "g0": g0,
                "d_seq": d_seq,
                "eps_coset": eps_coset,
                "eps_dist": eps_dist,
            })
        return episodes

    def make_obs(self, g_state: int, d_val: int, eps_c: np.ndarray, eps_d: np.ndarray) -> np.ndarray:
        """Construct strict unit-norm observation `o_t in S^{15}` (`||o_t|| == 1.000000`)."""
        c = s3_coset_face(g_state)
        z_c = unit_vec(self.coset_protos[c] + self.noise_sigma * eps_c)
        z_d = unit_vec(self.dist_protos[d_val] + self.noise_sigma * eps_d)
        obs = unit_vec(np.concatenate([z_c, z_d]))
        return obs


def _run_s3_core_episodes(
    world: S3ConsequenceWorld,
    episodes: list[dict[str, Any]],
    core: S3WorldCore,
    *,
    obs_replay_shift: int | None = None,
) -> dict[str, Any]:
    """Run an `S3WorldCore` on a list of episodes (live closed-loop or observation-replayed)."""
    n_ep = len(episodes)
    n_ticks = len(episodes[0]["d_seq"])
    total_viab = 0.0
    total_steps = 0
    comm_hits = 0
    comm_tot = 0
    noncomm_hits = 0
    noncomm_tot = 0
    max_obs_norm_err = 0.0
    max_lohe_norm_err = 0.0
    winner_masses: list[float] = []
    ep_action_traces: list[list[int]] = []
    ep_obs_traces: list[list[np.ndarray]] = []

    for ep_i, ep in enumerate(episodes):
        core.reset()
        g = int(ep["g0"])
        rep_ep = episodes[(ep_i + int(obs_replay_shift)) % n_ep] if obs_replay_shift is not None else None
        g_rep = int(rep_ep["g0"]) if rep_ep is not None else 0
        acts: list[int] = []
        obs_list: list[np.ndarray] = []

        for t in range(n_ticks):
            d_t = int(ep["d_seq"][t])
            obs_live = world.make_obs(g, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            n_err = abs(float(np.linalg.norm(obs_live)) - 1.0)
            if n_err > max_obs_norm_err:
                max_obs_norm_err = n_err
            obs_list.append(obs_live)

            if rep_ep is not None:
                d_rep = int(rep_ep["d_seq"][t])
                obs_in = world.make_obs(g_rep, d_rep, rep_ep["eps_coset"][t], rep_ep["eps_dist"][t])
                # Advance shadow replay state using a fixed cycle so replay obs stays unit-norm.
                g_rep = s3_mul(0, s3_mul(g_rep, d_rep))
            else:
                obs_in = obs_live

            step_res = core.step_core(obs_in)
            if float(step_res["norm_err"]) > max_lohe_norm_err:
                max_lohe_norm_err = float(step_res["norm_err"])
            winner_masses.append(float(step_res["winner_mass"]))
            act = port_decode_channel(step_res["amps"])
            acts.append(act)

            g_next = s3_mul(act, s3_mul(g, d_t))
            hit = 1 if g_next == 0 else 0
            total_viab += float(hit)
            total_steps += 1
            if t >= 1:
                if s3_commutes(g, d_t):
                    comm_hits += hit
                    comm_tot += 1
                else:
                    noncomm_hits += hit
                    noncomm_tot += 1
            g = g_next

        ep_action_traces.append(acts)
        ep_obs_traces.append(obs_list)

    return {
        "viability": float(total_viab / float(max(1, total_steps))),
        "comm_acc_post_t0": float(comm_hits / float(max(1, comm_tot))),
        "noncomm_acc_post_t0": float(noncomm_hits / float(max(1, noncomm_tot))),
        "max_obs_norm_err": float(max_obs_norm_err),
        "max_lohe_norm_err": float(max_lohe_norm_err),
        "mean_winner_mass": float(np.mean(winner_masses)),
        "action_traces": ep_action_traces,
        "obs_traces": ep_obs_traces,
    }


def _run_open_loop_script(
    world: S3ConsequenceWorld,
    episodes: list[dict[str, Any]],
    script: tuple[int, ...],
) -> dict[str, Any]:
    total_viab = 0.0
    total_steps = 0
    max_obs_norm_err = 0.0
    for ep in episodes:
        g = int(ep["g0"])
        for t, d_t in enumerate(ep["d_seq"]):
            obs_live = world.make_obs(g, int(d_t), ep["eps_coset"][t], ep["eps_dist"][t])
            max_obs_norm_err = max(max_obs_norm_err, abs(float(np.linalg.norm(obs_live)) - 1.0))
            act = int(script[t % len(script)])
            g = s3_mul(act, s3_mul(g, int(d_t)))
            total_viab += 1.0 if g == 0 else 0.0
            total_steps += 1
    return {
        "viability": float(total_viab / float(max(1, total_steps))),
        "max_obs_norm_err": float(max_obs_norm_err),
    }


def _run_action_permuted_null(
    world: S3ConsequenceWorld,
    episodes: list[dict[str, Any]],
    live_action_traces: list[list[int]],
    live_obs_traces: list[list[np.ndarray]],
    seed: int,
) -> dict[str, Any]:
    """
    Execute the EXACT SAME multiset of actions per episode as `LiveMind_S3Core`, randomly
    permuted (guaranteed non-identical permutation whenever >= 2 distinct actions exist),
    and measure BOTH viability AND live downstream observation divergence `Delta_obs`.
    """
    rng = _make_rng(seed, 1901)
    total_viab = 0.0
    total_steps = 0
    obs_divs: list[float] = []

    for ep_i, ep in enumerate(episodes):
        orig_acts = list(live_action_traces[ep_i])
        n_t = len(orig_acts)
        perm_acts = list(orig_acts)
        if len(set(orig_acts)) >= 2:
            for _ in range(16):
                idx_perm = rng.permutation(n_t)
                cand = [orig_acts[int(k)] for k in idx_perm]
                if cand != orig_acts:
                    perm_acts = cand
                    break
        g = int(ep["g0"])
        for t in range(n_t):
            d_t = int(ep["d_seq"][t])
            obs_cur = world.make_obs(g, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            if t >= 1:
                obs_divs.append(float(np.linalg.norm(obs_cur - live_obs_traces[ep_i][t])))
            act = int(perm_acts[t])
            g = s3_mul(act, s3_mul(g, d_t))
            total_viab += 1.0 if g == 0 else 0.0
            total_steps += 1

    return {
        "viability": float(total_viab / float(max(1, total_steps))),
        "mean_obs_divergence": float(np.mean(obs_divs)) if obs_divs else 0.0,
    }


def evaluate_wad1_seed(seed: int, hp: dict[str, Any], cfg: D448Config) -> dict[str, Any]:
    """Evaluate Rung `WAD-1` (`WORLD-1` & `WORLD-2`) on one seed."""
    world = S3ConsequenceWorld(seed, salt=101, noise_sigma=cfg.wad1_obs_noise_sigma)
    episodes = world.sample_episodes(seed, salt=102, n_episodes=cfg.wad1_n_episodes, n_ticks=cfg.wad1_ticks)
    L_s3, R_s3 = build_s3_regular_so12()
    core_cfg = S3CoreConfig()

    # 1. LiveMind_S3Core (faithful non-Abelian SO(12) S_3 transport)
    live_core = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    live_res = _run_s3_core_episodes(world, episodes, live_core)

    # 2. OrderReversed_S3Core (exact same SO(12) operators, swapped order L(d) instead of R(d))
    rev_core = S3WorldCore(L_s3, L_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    rev_res = _run_s3_core_episodes(world, episodes, rev_core)

    # 3. AbelianNonId_Core (real non-identity commuting Z_6 subset SO(12), dev-selected bijection)
    phi_z6 = tuple(int(x) for x in hp["wad1"]["abelian_z6_phi"])
    A_z6 = build_abelian_z6_so12(phi_z6)
    ab_core = S3WorldCore(A_z6, A_z6, world.coset_protos, world.dist_protos, cfg=core_cfg)
    ab_res = _run_s3_core_episodes(world, episodes, ab_core)

    # 4. ObservationReplay_ClosedLoop (same LiveMind_S3Core fed observations from shifted episode)
    rep_core = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    rep_res = _run_s3_core_episodes(world, episodes, rep_core, obs_replay_shift=7)

    # 5. OpenLoop_DevBestScript (strongest 6-step fixed script selected on dev seeds)
    script = tuple(int(x) for x in hp["wad1"]["open_loop_script"])
    ol_res = _run_open_loop_script(world, episodes, script)

    # 6. ActionPermuted_Null (exact same action multiset permuted across ticks -> causal Delta_obs)
    perm_res = _run_action_permuted_null(
        world, episodes, live_res["action_traces"], live_res["obs_traces"], seed
    )

    comp_max = max(
        float(ol_res["viability"]),
        float(rep_res["viability"]),
        float(perm_res["viability"]),
        float(ab_res["viability"]),
        float(rev_res["viability"]),
    )
    # Secondary S1: 2x2 non-Abelian order interaction (non-commuting gap minus commuting gap)
    did_order = (
        (float(live_res["noncomm_acc_post_t0"]) - float(rev_res["noncomm_acc_post_t0"]))
        - (float(live_res["comm_acc_post_t0"]) - float(rev_res["comm_acc_post_t0"]))
    )

    return {
        "arms": {
            "LiveMind_S3Core": {
                "viability": round(float(live_res["viability"]), 6),
                "comm_acc_post_t0": round(float(live_res["comm_acc_post_t0"]), 6),
                "noncomm_acc_post_t0": round(float(live_res["noncomm_acc_post_t0"]), 6),
                "mean_winner_mass": round(float(live_res["mean_winner_mass"]), 6),
            },
            "OrderReversed_S3Core": {
                "viability": round(float(rev_res["viability"]), 6),
                "comm_acc_post_t0": round(float(rev_res["comm_acc_post_t0"]), 6),
                "noncomm_acc_post_t0": round(float(rev_res["noncomm_acc_post_t0"]), 6),
                "mean_winner_mass": round(float(rev_res["mean_winner_mass"]), 6),
            },
            "AbelianNonId_Core": {
                "viability": round(float(ab_res["viability"]), 6),
                "comm_acc_post_t0": round(float(ab_res["comm_acc_post_t0"]), 6),
                "noncomm_acc_post_t0": round(float(ab_res["noncomm_acc_post_t0"]), 6),
                "mean_winner_mass": round(float(ab_res["mean_winner_mass"]), 6),
            },
            "ObservationReplay_ClosedLoop": {
                "viability": round(float(rep_res["viability"]), 6),
            },
            "OpenLoop_DevBestScript": {
                "viability": round(float(ol_res["viability"]), 6),
            },
            "ActionPermuted_Null": {
                "viability": round(float(perm_res["viability"]), 6),
                "mean_obs_divergence": round(float(perm_res["mean_obs_divergence"]), 6),
            },
        },
        "primary_diff": float(live_res["viability"] - comp_max),
        "s1_order_interaction_did": float(did_order),
        "max_obs_norm_err": float(max(live_res["max_obs_norm_err"], ol_res["max_obs_norm_err"])),
        "max_lohe_norm_err": float(
            max(live_res["max_lohe_norm_err"], rev_res["max_lohe_norm_err"], ab_res["max_lohe_norm_err"])
        ),
        "mean_winner_mass": float(live_res["mean_winner_mass"]),
    }


# =============================================================================
# RUNG 2 (`WAD-2`) — Continuous-SNR `AGENCY-1` Speak-vs-Wait (Curing `d440 B1/B2`)
# =============================================================================

def _generate_wad2_trials(seed: int, cfg: D448Config) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = _make_rng(seed, 201)
    Q = make_givens_so_d(cfg.wad2_dim, rng, n_sweeps=5)
    protos = np.ascontiguousarray(Q[: cfg.wad2_n_classes], dtype=np.float64)  # (8, 32)
    # In-span + ambient isotropic noise mixture so alpha in [0.18, 0.90] spans a rich continuous
    # uncertainty transition without discrete regime tags or artificial pre-filtering.
    trials: list[dict[str, Any]] = []
    for ti in range(cfg.wad2_n_trials):
        y = int(rng.integers(0, cfg.wad2_n_classes))
        alpha = float(rng.uniform(cfg.wad2_alpha_lo, cfg.wad2_alpha_hi))
        alpha_next = min(cfg.wad2_alpha_cap, alpha + cfg.wad2_alpha_boost)
        # Construct noise on the 8-class manifold + orthogonal complement, normalized to unit sphere.
        n0_sub = protos.T @ unit_vec(rng.standard_normal(cfg.wad2_n_classes))
        n0_amb = unit_vec(rng.standard_normal(cfg.wad2_dim))
        eta0 = unit_vec(0.75 * n0_sub + 0.66 * n0_amb)
        x0 = unit_vec(alpha * protos[y] + math.sqrt(max(0.0, 1.0 - alpha * alpha)) * eta0)

        n1_sub = protos.T @ unit_vec(rng.standard_normal(cfg.wad2_n_classes))
        n1_amb = unit_vec(rng.standard_normal(cfg.wad2_dim))
        eta1 = unit_vec(0.75 * n1_sub + 0.66 * n1_amb)
        x1 = unit_vec(alpha_next * protos[y] + math.sqrt(max(0.0, 1.0 - alpha_next * alpha_next)) * eta1)
        trials.append({
            "trial_idx": ti,
            "y": y,
            "alpha": alpha,
            "alpha_next": alpha_next,
            "x0": x0,
            "x1": x1,
        })
    return protos, trials


def _score_wad2_policy(
    wait_flags: list[bool],
    pred0_list: list[int],
    pred_wait_list: list[int],
    y_list: list[int],
    cfg: D448Config,
) -> dict[str, float]:
    utils: list[float] = []
    hits: list[float] = []
    for w, p0, pw, y in zip(wait_flags, pred0_list, pred_wait_list, y_list):
        pred = pw if w else p0
        ok = 1.0 if int(pred) == int(y) else 0.0
        u = (cfg.wad2_reward_R if ok > 0.5 else -cfg.wad2_loss_L) - (cfg.wad2_c_wait if w else 0.0)
        utils.append(float(u))
        hits.append(ok)
    return {
        "utility": float(np.mean(utils)),
        "accuracy": float(np.mean(hits)),
        "wait_rate": float(np.mean([1.0 if w else 0.0 for w in wait_flags])),
    }


def evaluate_wad2_seed(seed: int, hp: dict[str, Any], cfg: D448Config) -> dict[str, Any]:
    """Evaluate Rung `WAD-2` (`AGENCY-1`) on one seed using identical 8-osc readout on ALL arms."""
    protos, trials = _generate_wad2_trials(seed, cfg)
    c_hp = hp["wad2"]
    params = Agency1CalibParams(
        p0_slope=float(c_hp["p0_slope"]),
        p0_mid=float(c_hp["p0_mid"]),
        pa_slope=float(c_hp["pa_slope"]),
        pa_mid=float(c_hp["pa_mid"]),
    )
    core = Agency1OscillatorCore(
        protos,
        params,
        R=cfg.wad2_reward_R,
        L=cfg.wad2_loss_L,
        c_wait=cfg.wad2_c_wait,
    )

    max_obs_norm_err = 0.0
    max_lohe_norm_err = 0.0
    perc_masses: list[float] = []
    gate_masses: list[float] = []
    pred0_list: list[int] = []
    pred_wait_list: list[int] = []
    y_list: list[int] = []
    alphas: list[float] = []
    live_waits: list[bool] = []
    drive_pairs: list[tuple[float, float]] = []
    fixed_norm_waits: list[bool] = []
    x0_norms: list[float] = []

    for tr in trials:
        x0 = tr["x0"]
        x1 = tr["x1"]
        n0 = float(np.linalg.norm(x0))
        n1 = float(np.linalg.norm(x1))
        x0_norms.append(n0)
        max_obs_norm_err = max(max_obs_norm_err, abs(n0 - 1.0), abs(n1 - 1.0))

        # Identical 8-oscillator hollow loheRHS perception on x0 for ALL arms!
        p0_res = core.perceive_rk4(x0)
        pw_res = core.integrate_second_obs_rk4(x0, x1)
        max_lohe_norm_err = max(max_lohe_norm_err, float(p0_res["norm_err"]), float(pw_res["norm_err"]))
        perc_masses.append(float(p0_res["winner_mass"]))
        pred0_list.append(port_decode_channel(p0_res["amps"]))
        pred_wait_list.append(port_decode_channel(pw_res["amps"]))
        y_list.append(int(tr["y"]))
        alphas.append(float(tr["alpha"]))

        # Pure-oscillator twoOscAmpQuat Speak-vs-Wait decision from smooth log-Herfindahl margin.
        _, _, g_wait, g_speak = core.estimate_utility_drives(float(p0_res["log_margin"]))
        drive_pairs.append((g_wait, g_speak))
        dec = core.decide_speak_or_wait_rk4(g_wait, g_speak)
        max_lohe_norm_err = max(max_lohe_norm_err, float(dec["norm_err"]))
        gate_masses.append(float(dec["winner_mass"]))
        live_waits.append(bool(dec["wait"]))

        # FixedNorm_Gate: feeds constant ||x0|| into the exact same twoOscAmpQuat calibration.
        _, _, fn_gw, fn_gs = core.estimate_utility_drives(n0)
        fn_dec = core.decide_speak_or_wait_rk4(fn_gw, fn_gs)
        fixed_norm_waits.append(bool(fn_dec["wait"]))

    n_tr = len(trials)
    n_wait_live = sum(1 for w in live_waits if w)

    # RandomMatched_Gate: exact same wait count as LiveMind, randomly assigned across trials.
    rng_rm = _make_rng(seed, 2901)
    rm_indices = set(int(i) for i in rng_rm.choice(n_tr, size=n_wait_live, replace=False))
    rand_matched_waits = [i in rm_indices for i in range(n_tr)]

    # ShuffledEvidence_OscGate: permutes (g_wait, g_speak) across trials into the SAME twoOscAmpQuat!
    rng_sh = _make_rng(seed, 2902)
    sh_perm = rng_sh.permutation(n_tr)
    shuf_waits: list[bool] = []
    for i in range(n_tr):
        gw_s, gs_s = drive_pairs[int(sh_perm[i])]
        dec_s = core.decide_speak_or_wait_rk4(gw_s, gs_s)
        shuf_waits.append(bool(dec_s["wait"]))

    arms = {
        "LiveMind_OscAgency1": _score_wad2_policy(live_waits, pred0_list, pred_wait_list, y_list, cfg),
        "AlwaysSpeak": _score_wad2_policy([False] * n_tr, pred0_list, pred_wait_list, y_list, cfg),
        "AlwaysWait": _score_wad2_policy([True] * n_tr, pred0_list, pred_wait_list, y_list, cfg),
        "RandomMatched_Gate": _score_wad2_policy(rand_matched_waits, pred0_list, pred_wait_list, y_list, cfg),
        "ShuffledEvidence_OscGate": _score_wad2_policy(shuf_waits, pred0_list, pred_wait_list, y_list, cfg),
        "FixedNorm_Gate": _score_wad2_policy(fixed_norm_waits, pred0_list, pred_wait_list, y_list, cfg),
    }

    # Secondary S2: selective epistemic deferral (low-clarity alpha < 0.54 minus high-clarity >= 0.54)
    alpha_mid = 0.5 * (cfg.wad2_alpha_lo + cfg.wad2_alpha_hi)
    low_w = [1.0 if w else 0.0 for w, a in zip(live_waits, alphas) if a < alpha_mid]
    high_w = [1.0 if w else 0.0 for w, a in zip(live_waits, alphas) if a >= alpha_mid]
    wait_sel = (float(np.mean(low_w)) if low_w else 0.0) - (float(np.mean(high_w)) if high_w else 0.0)

    comp_max = max(
        arms["AlwaysSpeak"]["utility"],
        arms["AlwaysWait"]["utility"],
        arms["RandomMatched_Gate"]["utility"],
        arms["ShuffledEvidence_OscGate"]["utility"],
    )

    return {
        "arms": {k: {mk: round(mv, 6) for mk, mv in v.items()} for k, v in arms.items()},
        "primary_diff": float(arms["LiveMind_OscAgency1"]["utility"] - comp_max),
        "s2_low_minus_high_clarity_wait_rate": float(wait_sel),
        "fixed_norm_std": float(np.std(x0_norms)),
        "max_obs_norm_err": float(max_obs_norm_err),
        "max_lohe_norm_err": float(max_lohe_norm_err),
        "mean_percept_winner_mass": float(np.mean(perc_masses)),
        "mean_gate_winner_mass": float(np.mean(gate_masses)),
    }


# =============================================================================
# RUNG 3 (`WAD-3`) — Bounded-Budget 3-Way `{Learn, Replay, Skip}` `AGENCY-2`
# =============================================================================

def _generate_wad3_stream_and_probes(
    seed: int, cfg: D448Config
) -> tuple[np.ndarray, list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Generate 3-domain continual stream (`T = 60` ticks, 18 concepts in R^32) and held-out test probes.
    Every single sensory vector (`x1`, `x2`, `x_probe`) has exact Euclidean norm `1.000000`.
    ZERO event-type tags are ever passed to any agent!
    """
    rng = _make_rng(seed, 301)
    n_classes = cfg.wad3_n_domains * cfg.wad3_classes_per_domain
    Q = make_givens_so_d(cfg.wad3_dim, rng, n_sweeps=5)
    protos = np.ascontiguousarray(Q[:n_classes], dtype=np.float64)  # (18, 32) orthonormal
    bg_basis = np.ascontiguousarray(Q[n_classes:], dtype=np.float64)  # (14, 32) orthogonal background

    stream: list[dict[str, Any]] = []
    for dom in range(cfg.wad3_n_domains):
        base_c = dom * cfg.wad3_classes_per_domain
        dom_classes = list(range(base_c, base_c + cfg.wad3_classes_per_domain))
        # Build 20 ticks for this domain:
        #   6 novel concepts (each introduced once),
        #   7 redundant repeats of already-introduced concepts in this/prior domains,
        #   7 incoherent background distractors.
        order_novel = list(rng.permutation(dom_classes))
        # Interleave naturally: first tick of phase is novel so repeats can follow real exposures.
        slots: list[tuple[str, int]] = []
        seen_so_far: list[int] = list(range(base_c))
        # Create a randomized schedule of 20 events keeping each novel concept before its own repeat.
        # Put the 6 novel ticks in shuffled early/mid slots and fill the rest with repeats & noise.
        novel_positions = sorted(int(p) for p in rng.choice(range(0, 16), size=6, replace=False))
        novel_pos_set = set(novel_positions)
        n_idx = 0
        rem_kinds = ["repeat"] * 7 + ["noise"] * 7
        rng.shuffle(rem_kinds)
        r_idx = 0
        for pos in range(20):
            if pos in novel_pos_set:
                c = int(order_novel[n_idx])
                n_idx += 1
                seen_so_far.append(c)
                slots.append(("novel", c))
            else:
                kind = rem_kinds[r_idx]
                r_idx += 1
                if kind == "repeat":
                    c = int(rng.choice(seen_so_far)) if seen_so_far else int(order_novel[0])
                    slots.append(("repeat", c))
                else:
                    c_rand = int(rng.integers(0, n_classes))
                    slots.append(("noise", c_rand))

        for kind, c in slots:
            y_vec = np.zeros(n_classes, dtype=np.float64)
            y_vec[c] = 1.0
            if kind in ("novel", "repeat"):
                u = protos[c]
                x1 = unit_vec(u + cfg.wad3_stream_noise * unit_vec(rng.standard_normal(cfg.wad3_dim)))
                x2 = unit_vec(u + cfg.wad3_stream_noise * unit_vec(rng.standard_normal(cfg.wad3_dim)))
            else:
                # Incoherent noise distractor: independent random unit vectors on S^31!
                z1 = bg_basis.T @ rng.standard_normal(bg_basis.shape[0]) + 0.35 * rng.standard_normal(cfg.wad3_dim)
                z2 = bg_basis.T @ rng.standard_normal(bg_basis.shape[0]) + 0.35 * rng.standard_normal(cfg.wad3_dim)
                x1 = unit_vec(z1)
                x2 = unit_vec(z2)
            stream.append({
                "x1": x1,
                "x2": x2,
                "target": y_vec,
                "true_class": int(c),
                "true_domain": int(dom),
                "event_kind": kind,  # NEVER passed to any agent; logging/analysis only!
            })

    # Held-out noisy unit-norm probes across all 18 concepts (3 domains x 6 classes x 8 probes = 144).
    probes: list[dict[str, Any]] = []
    for c in range(n_classes):
        dom = c // cfg.wad3_classes_per_domain
        for _ in range(cfg.wad3_probes_per_class):
            xp = unit_vec(protos[c] + cfg.wad3_probe_noise * unit_vec(rng.standard_normal(cfg.wad3_dim)))
            probes.append({"x": xp, "y": int(c), "domain": int(dom)})

    return protos, stream, probes


def _eval_wad3_core_on_probes(
    core: Agency2ThreeWayCore, probes: list[dict[str, Any]]
) -> dict[str, Any]:
    dom_hits = [0, 0, 0]
    dom_tot = [0, 0, 0]
    X_probes = np.stack([pr["x"] for pr in probes], axis=0)
    batch_res = core.evaluate_probes_batch_rk4(X_probes)
    amps_all = batch_res["amps"]
    for idx, pr in enumerate(probes):
        pred = port_decode_channel(amps_all[idx])
        dom = int(pr["domain"])
        dom_tot[dom] += 1
        if pred == int(pr["y"]):
            dom_hits[dom] += 1
    dom_accs = [float(dom_hits[d] / float(max(1, dom_tot[d]))) for d in range(3)]
    overall = float(sum(dom_hits) / float(max(1, sum(dom_tot))))
    return {
        "viability": overall,
        "domain0_acc": dom_accs[0],
        "domain1_acc": dom_accs[1],
        "domain2_acc": dom_accs[2],
        "energy_used": float(core.energy_used),
        "archive_slots": int(core.arch_count),
        "n_learn": int(core.n_learn),
        "n_replay": int(core.n_replay),
        "n_skip": int(core.n_skip),
        "max_lohe_norm_err": float(batch_res["max_norm_err"]),
        "mean_probe_winner_mass": float(batch_res["mean_winner_mass"]),
    }


def evaluate_wad3_seed(seed: int, hp: dict[str, Any], cfg: D448Config) -> dict[str, Any]:
    """Evaluate Rung `WAD-3` (`AGENCY-2` 3-way `{Learn, Replay, Skip}` under matched budget)."""
    _, stream, probes = _generate_wad3_stream_and_probes(seed, cfg)
    max_obs_norm_err = 0.0
    for item in stream:
        max_obs_norm_err = max(
            max_obs_norm_err,
            abs(float(np.linalg.norm(item["x1"])) - 1.0),
            abs(float(np.linalg.norm(item["x2"])) - 1.0),
        )
    for pr in probes:
        max_obs_norm_err = max(max_obs_norm_err, abs(float(np.linalg.norm(pr["x"])) - 1.0))

    a2_cfg = Agency2Config(
        n_classes=cfg.wad3_n_domains * cfg.wad3_classes_per_domain,
        dim=cfg.wad3_dim,
        e_max=cfg.wad3_e_max,
        m_max=cfg.wad3_m_max,
        c_learn=cfg.wad3_c_learn,
        c_replay=cfg.wad3_c_replay,
    )
    dp_hp = hp["wad3"]["drive_params"]
    d_params = Agency2DriveParams(
        alpha_l=float(dp_hp["alpha_l"]),
        c_l_eff=float(dp_hp["c_l_eff"]),
        alpha_r=float(dp_hp["alpha_r"]),
        c_r_eff=float(dp_hp["c_r_eff"]),
        coh_power=float(dp_hp["coh_power"]),
    )

    # 1. LiveMind_OscAgency2 (full 3-way threeOscAmpQuat loheRHS competition)
    live_core = Agency2ThreeWayCore(a2_cfg, d_params)
    live_modes: list[str] = []
    osc3_masses: list[float] = []
    max_osc3_norm_err = 0.0
    for item in stream:
        obs_s = live_core.local_observables(item["x1"], item["x2"])
        dec = live_core.decide_threeway_rk4(obs_s)
        max_osc3_norm_err = max(max_osc3_norm_err, float(dec["norm_err"]))
        osc3_masses.append(float(dec["winner_mass"]))
        exec_mode = live_core.apply_mode(str(dec["mode"]), obs_s["x_bar"], item["target"])
        live_modes.append(exec_mode)
    live_res = _eval_wad3_core_on_probes(live_core, probes)

    # 2. NoReplay_LearnOrSkip_Ablation (2-way ablation using same Learn-vs-Skip drives, Replay disabled)
    norep_params = Agency2DriveParams(
        alpha_l=d_params.alpha_l,
        c_l_eff=d_params.c_l_eff,
        alpha_r=0.0,
        c_r_eff=2.0,
        coh_power=d_params.coh_power,
    )
    norep_core = Agency2ThreeWayCore(a2_cfg, norep_params)
    for item in stream:
        obs_s = norep_core.local_observables(item["x1"], item["x2"])
        dec = norep_core.decide_threeway_rk4(obs_s)
        norep_core.apply_mode(str(dec["mode"]), obs_s["x_bar"], item["target"])
    norep_res = _eval_wad3_core_on_probes(norep_core, probes)

    # 3. AlwaysLearn_Budgeted
    al_core = Agency2ThreeWayCore(a2_cfg, d_params)
    for item in stream:
        x_bar = unit_vec(item["x1"] + item["x2"])
        al_core.apply_mode("learn", x_bar, item["target"])
    al_res = _eval_wad3_core_on_probes(al_core, probes)

    # 4. FixedPeriodicReplay_Budgeted (dev-tuned (learn_stride, replay_stride) periodic cadence)
    l_stride = int(hp["wad3"]["periodic_learn_stride"])
    r_stride = int(hp["wad3"]["periodic_replay_stride"])
    per_core = Agency2ThreeWayCore(a2_cfg, d_params)
    for t, item in enumerate(stream):
        x_bar = unit_vec(item["x1"] + item["x2"])
        if t % l_stride == 0:
            mode = "learn"
        elif t > 0 and t % r_stride == 0:
            mode = "replay"
        else:
            mode = "skip"
        per_core.apply_mode(mode, x_bar, item["target"])
    per_res = _eval_wad3_core_on_probes(per_core, probes)

    # 5. AlwaysSkip_Budgeted
    as_core = Agency2ThreeWayCore(a2_cfg, d_params)
    for item in stream:
        x_bar = unit_vec(item["x1"] + item["x2"])
        as_core.apply_mode("skip", x_bar, item["target"])
    as_res = _eval_wad3_core_on_probes(as_core, probes)

    # 6. RandomMatched_3Way (random permutation of LiveMind's exact {Learn, Replay, Skip} counts!)
    rng_rm = _make_rng(seed, 3901)
    shuf_modes = list(live_modes)
    rng_rm.shuffle(shuf_modes)
    rm_core = Agency2ThreeWayCore(a2_cfg, d_params)
    for m, item in zip(shuf_modes, stream):
        x_bar = unit_vec(item["x1"] + item["x2"])
        rm_core.apply_mode(m, x_bar, item["target"])
    rm_res = _eval_wad3_core_on_probes(rm_core, probes)

    arms = {
        "LiveMind_OscAgency2": live_res,
        "AlwaysLearn_Budgeted": al_res,
        "FixedPeriodicReplay_Budgeted": per_res,
        "AlwaysSkip_Budgeted": as_res,
        "RandomMatched_3Way": rm_res,
        "NoReplay_LearnOrSkip_Ablation": norep_res,
    }
    comp_max = max(
        al_res["viability"],
        per_res["viability"],
        as_res["viability"],
        rm_res["viability"],
    )
    max_e = max(r["energy_used"] for r in arms.values())
    max_slots = max(r["archive_slots"] for r in arms.values())
    max_lohe = max([max_osc3_norm_err] + [r["max_lohe_norm_err"] for r in arms.values()])

    return {
        "arms": {
            k: {mk: round(float(mv), 6) if isinstance(mv, float) else mv for mk, mv in v.items()}
            for k, v in arms.items()
        },
        "primary_diff": float(live_res["viability"] - comp_max),
        "s3_domain0_replay_rescue": float(live_res["domain0_acc"] - norep_res["domain0_acc"]),
        "max_energy_used_any_arm": float(max_e),
        "max_archive_slots_any_arm": int(max_slots),
        "max_obs_norm_err": float(max_obs_norm_err),
        "max_lohe_norm_err": float(max_lohe),
        "mean_osc3_winner_mass": float(np.mean(osc3_masses)),
    }


# =============================================================================
# RUNG 4 (`WAD-4`) — Live Executing Language Detachment & `LeakyCore` Control
# =============================================================================

def evaluate_wad4_seed(seed: int, hp: dict[str, Any], cfg: D448Config) -> dict[str, Any]:
    """
    Evaluate Rung `WAD-4` (`AGENCY-3` + Global Invariant #6):
      - Runs `LiveMind_Attached` (with live executing PoE + 4-phase `ReadOnlyLangInterface`) vs
        `LiveMind_Detached` (`lang = None`), recording exact core/action/viability diffs.
      - Runs working `LeakyCore_LangCoupled_Attached` vs `LeakyCore_LangCoupled_Detached` (`lang = None`).
      - Runs `OpenLoop_Detached` and `ObsReplay_Detached` nulls.
    """
    world = S3ConsequenceWorld(seed, salt=401, noise_sigma=cfg.wad4_obs_noise_sigma)
    episodes = world.sample_episodes(seed, salt=402, n_episodes=cfg.wad4_n_episodes, n_ticks=cfg.wad4_ticks)
    L_s3, R_s3 = build_s3_regular_so12()
    core_cfg = S3CoreConfig()
    lang_iface = ReadOnlyLangInterface()

    # 1a & 1b. LiveMind_Attached vs LiveMind_Detached on IDENTICAL episodes
    core_att = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    core_det = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    lang_st = lang_iface.init_lang()

    att_viab_tot = 0.0
    det_viab_tot = 0.0
    total_steps = 0
    max_abs_core_diff = 0.0
    max_abs_action_diff = 0.0
    max_obs_norm_err = 0.0
    max_lohe_norm_err = 0.0
    utterances: list[str] = []
    sample_utterances: list[str] = []
    all_grammar_ok = True
    all_poe_strict = True
    max_ungrounded_prob = 0.0
    n_interrog = 0
    n_decl = 0

    for ep in episodes:
        core_att.reset()
        core_det.reset()
        g_att = int(ep["g0"])
        g_det = int(ep["g0"])
        for t in range(cfg.wad4_ticks):
            d_t = int(ep["d_seq"][t])
            obs_att = world.make_obs(g_att, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            obs_det = world.make_obs(g_det, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            max_obs_norm_err = max(max_obs_norm_err, abs(float(np.linalg.norm(obs_att)) - 1.0))

            res_att = core_att.step_core(obs_att)
            res_det = core_det.step_core(obs_det)
            max_lohe_norm_err = max(max_lohe_norm_err, float(res_att["norm_err"]))

            # Execute live read-only LangInterface on attached branch ONLY!
            snap = core_att.snapshot_readonly()
            lang_st, utt, rcpt = lang_iface.lang_step(snap, lang_st)
            utterances.append(utt)
            if len(sample_utterances) < 12:
                sample_utterances.append(utt)
            if not rcpt["grammar_ok"]:
                all_grammar_ok = False
            if not rcpt["poe_strict_veto_applied"]:
                all_poe_strict = False
            max_ungrounded_prob = max(max_ungrounded_prob, float(rcpt["max_ungrounded_prob"]))
            if rcpt["mood"] == "interrogative":
                n_interrog += 1
            elif rcpt["mood"] == "declarative":
                n_decl += 1

            act_att = port_decode_channel(res_att["amps"])
            act_det = port_decode_channel(res_det["amps"])
            c_diff = float(np.max(np.abs(core_att.core_state_vector() - core_det.core_state_vector())))
            if c_diff > max_abs_core_diff:
                max_abs_core_diff = c_diff
            a_diff = abs(float(act_att - act_det))
            if a_diff > max_abs_action_diff:
                max_abs_action_diff = a_diff

            g_att = s3_mul(act_att, s3_mul(g_att, d_t))
            g_det = s3_mul(act_det, s3_mul(g_det, d_t))
            att_viab_tot += 1.0 if g_att == 0 else 0.0
            det_viab_tot += 1.0 if g_det == 0 else 0.0
            total_steps += 1

    viab_live_att = float(att_viab_tot / float(max(1, total_steps)))
    viab_live_det = float(det_viab_tot / float(max(1, total_steps)))
    max_abs_viab_diff = abs(viab_live_att - viab_live_det)

    # 2a. LeakyCore_LangCoupled_Attached (uses emitted English string via EAR_lang as working state!)
    leaky_att = LeakyCoreLangCoupled(world.coset_protos, world.dist_protos, cfg=core_cfg)
    leaky_lang_st = lang_iface.init_lang()
    l_att_tot = 0.0
    for ep in episodes:
        leaky_att.reset()
        g = int(ep["g0"])
        prev_utt: str | None = None
        for t in range(cfg.wad4_ticks):
            d_t = int(ep["d_seq"][t])
            obs = world.make_obs(g, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            step_res, snap = leaky_att.step_leaky(obs, prev_utt)
            leaky_lang_st, prev_utt, _ = lang_iface.lang_step(snap, leaky_lang_st)
            act = port_decode_channel(step_res["amps"])
            g = s3_mul(act, s3_mul(g, d_t))
            l_att_tot += 1.0 if g == 0 else 0.0
    viab_leaky_att = float(l_att_tot / float(max(1, total_steps)))

    # 2b. LeakyCore_LangCoupled_Detached (`lang = None` -> prev_utt is always None!)
    leaky_det = LeakyCoreLangCoupled(world.coset_protos, world.dist_protos, cfg=core_cfg)
    l_det_tot = 0.0
    for ep in episodes:
        leaky_det.reset()
        g = int(ep["g0"])
        for t in range(cfg.wad4_ticks):
            d_t = int(ep["d_seq"][t])
            obs = world.make_obs(g, d_t, ep["eps_coset"][t], ep["eps_dist"][t])
            step_res, _ = leaky_det.step_leaky(obs, None)
            act = port_decode_channel(step_res["amps"])
            g = s3_mul(act, s3_mul(g, d_t))
            l_det_tot += 1.0 if g == 0 else 0.0
    viab_leaky_det = float(l_det_tot / float(max(1, total_steps)))

    # 3. OpenLoop_Detached & ObsReplay_Detached
    script = tuple(int(x) for x in hp["wad1"]["open_loop_script"])
    ol_det = _run_open_loop_script(world, episodes, script)
    rep_core = S3WorldCore(L_s3, R_s3, world.coset_protos, world.dist_protos, cfg=core_cfg)
    rep_det = _run_s3_core_episodes(world, episodes, rep_core, obs_replay_shift=7)

    comp_max_det = max(
        viab_leaky_det,
        float(ol_det["viability"]),
        float(rep_det["viability"]),
    )

    return {
        "arms": {
            "LiveMind_Attached": {"viability": round(viab_live_att, 6)},
            "LiveMind_Detached": {"viability": round(viab_live_det, 6)},
            "LeakyCore_LangCoupled_Attached": {"viability": round(viab_leaky_att, 6)},
            "LeakyCore_LangCoupled_Detached": {"viability": round(viab_leaky_det, 6)},
            "OpenLoop_Detached": {"viability": round(float(ol_det["viability"]), 6)},
            "ObsReplay_Detached": {"viability": round(float(rep_det["viability"]), 6)},
        },
        "primary_diff": float(viab_live_det - comp_max_det),
        "s4_leaky_detachment_drop": float(viab_leaky_att - viab_leaky_det),
        "invariance": {
            "max_abs_core_diff": float(max_abs_core_diff),
            "max_abs_action_diff": float(max_abs_action_diff),
            "max_abs_viab_diff": float(max_abs_viab_diff),
        },
        "lang_diagnostics": {
            "n_utterances_total": int(len(utterances)),
            "n_distinct_utterances": int(len(set(utterances))),
            "n_interrogative": int(n_interrog),
            "n_declarative": int(n_decl),
            "all_grammar_ok": bool(all_grammar_ok),
            "all_poe_strict_veto": bool(all_poe_strict),
            "max_ungrounded_prob": float(max_ungrounded_prob),
            "sample_utterances": sample_utterances,
        },
        "max_obs_norm_err": float(max_obs_norm_err),
        "max_lohe_norm_err": float(max_lohe_norm_err),
    }


# =============================================================================
# Strictly Dev-Only Hyperparameter Selection (Seeds 44801..44805 ONLY!)
# =============================================================================

def run_dev_hyperparam_selection(dev_seeds: tuple[int, ...], cfg: D448Config) -> dict[str, Any]:
    """
    Tune ALL comparator and calibration hyperparameters strictly on `DEV_SEEDS` (`44801..44805`):
      - WAD-1: best `Z_6` bijection for `AbelianNonId_Core` (exhaustive over all 120 bijections
        fixing `e -> 0`!) and best 6-step fixed script for `OpenLoop_DevBestScript` (over 64
        structured + constant + alternating scripts).
      - WAD-2: smooth monotone `(p0_slope, p0_mid, pa_slope, pa_mid)` calibration map fitted by
        minimizing Brier calibration loss on dev `H(a_0)` vs realized 0-step & post-wait accuracy!
      - WAD-3: best 3-way drive params `(alpha_l, c_l_eff, alpha_r, c_r_eff)` for `LiveMind_OscAgency2`
        AND best `(periodic_learn_stride, periodic_replay_stride)` cadence for `FixedPeriodicReplay_Budgeted`.
    """
    _require(tuple(dev_seeds) == DEV_SEEDS, f"Dev tuning must run ONLY on {DEV_SEEDS}, got {dev_seeds}")

    # --- 1. WAD-1 Dev Tuning: Abelian Z_6 bijection + OpenLoop script ---
    wad1_dev_worlds = []
    for sd in dev_seeds:
        w = S3ConsequenceWorld(sd, salt=101, noise_sigma=cfg.wad1_obs_noise_sigma)
        eps = w.sample_episodes(sd, salt=102, n_episodes=cfg.wad1_n_episodes, n_ticks=cfg.wad1_ticks)
        wad1_dev_worlds.append((w, eps))

    # Exhaustively evaluate all 60 distinct Z_6 group laws fixing 0 -> 0 (mod exact inversion x -> -x)!
    best_phi: tuple[int, ...] = (0, 1, 3, 5, 2, 4)
    best_phi_viab = -1.0
    core_cfg = S3CoreConfig()
    seen_tables: set[bytes] = set()
    for perm in itertools.permutations((1, 2, 3, 4, 5)):
        phi = (0,) + perm
        A_z6 = build_abelian_z6_so12(phi)
        sig_bytes = A_z6[:, :6, :6].tobytes()
        if sig_bytes in seen_tables:
            continue
        seen_tables.add(sig_bytes)
        vs = []
        for w, eps in wad1_dev_worlds:
            ab_core = S3WorldCore(A_z6, A_z6, w.coset_protos, w.dist_protos, cfg=core_cfg)
            vs.append(_run_s3_core_episodes(w, eps, ab_core)["viability"])
        mv = float(np.mean(vs))
        if mv > best_phi_viab:
            best_phi_viab = mv
            best_phi = phi

    # Candidate open-loop 6-step scripts (constant, 2-cycles, 3-cycles, all-6 permutations)
    cand_scripts: list[tuple[int, ...]] = []
    for a in range(6):
        cand_scripts.append((a,) * 6)
    for a in range(6):
        for b in range(6):
            if a != b:
                cand_scripts.append((a, b, a, b, a, b))
    for a in range(6):
        cand_scripts.append((a, (a + 1) % 6, (a + 2) % 6, (a + 3) % 6, (a + 4) % 6, (a + 5) % 6))
    best_script = (0, 0, 0, 0, 0, 0)
    best_script_viab = -1.0
    for sc in cand_scripts:
        mv = float(np.mean([_run_open_loop_script(w, eps, sc)["viability"] for w, eps in wad1_dev_worlds]))
        if mv > best_script_viab:
            best_script_viab = mv
            best_script = sc

    # --- 2. WAD-2 Dev Calibration: Smooth Brier fit of p0(s) and p_after(s) on log-Herfindahl margin ---
    base_params = Agency1CalibParams()
    s_vals: list[float] = []
    ok0_vals: list[float] = []
    okw_vals: list[float] = []
    for sd in dev_seeds:
        protos, trials = _generate_wad2_trials(sd, cfg)
        core = Agency1OscillatorCore(protos, base_params, R=cfg.wad2_reward_R, L=cfg.wad2_loss_L, c_wait=cfg.wad2_c_wait)
        for tr in trials:
            r0 = core.perceive_rk4(tr["x0"])
            rw = core.integrate_second_obs_rk4(tr["x0"], tr["x1"])
            s_vals.append(float(r0["log_margin"]))
            ok0_vals.append(1.0 if port_decode_channel(r0["amps"]) == int(tr["y"]) else 0.0)
            okw_vals.append(1.0 if port_decode_channel(rw["amps"]) == int(tr["y"]) else 0.0)
    s_arr = np.asarray(s_vals, dtype=np.float64)
    ok0_arr = np.asarray(ok0_vals, dtype=np.float64)
    okw_arr = np.asarray(okw_vals, dtype=np.float64)

    def _fit_sigmoid_brier(y_arr: np.ndarray) -> tuple[float, float, float]:
        base = 1.0 / float(cfg.wad2_n_classes)
        span = 1.0 - base
        best_s, best_m, best_loss = 2.5, 0.6, 1e9
        for slope in (0.5, 1.0, 1.5, 2.0, 2.5, 3.5, 5.0, 7.0, 10.0):
            for mid_i in range(-8, 27):
                mid = round(0.1 * float(mid_i), 2)
                z = np.clip(slope * (s_arr - mid), -40.0, 40.0)
                pred = base + span / (1.0 + np.exp(-z))
                loss = float(np.mean((pred - y_arr) ** 2))
                if loss < best_loss:
                    best_loss = loss
                    best_s = float(slope)
                    best_m = float(mid)
        return best_s, best_m, best_loss

    p0_slope, p0_mid, p0_brier = _fit_sigmoid_brier(ok0_arr)
    pa_slope, pa_mid, pa_brier = _fit_sigmoid_brier(okw_arr)

    # --- 3. WAD-3 Dev Tuning: 3-way drives AND FixedPeriodicReplay cadence ---
    wad3_dev_data = [_generate_wad3_stream_and_probes(sd, cfg) for sd in dev_seeds]
    a2_cfg = Agency2Config(
        n_classes=cfg.wad3_n_domains * cfg.wad3_classes_per_domain,
        dim=cfg.wad3_dim,
        e_max=cfg.wad3_e_max,
        m_max=cfg.wad3_m_max,
        c_learn=cfg.wad3_c_learn,
        c_replay=cfg.wad3_c_replay,
    )

    best_dp = Agency2DriveParams()
    best_dp_viab = -1.0
    for alpha_l in (1.4, 2.0, 2.6, 3.4):
        for c_l_eff in (0.30, 0.50, 0.70, 0.90):
            for alpha_r in (1.0, 1.6, 2.4, 3.2):
                for c_r_eff in (0.15, 0.30, 0.45, 0.60):
                    dp = Agency2DriveParams(alpha_l=alpha_l, c_l_eff=c_l_eff, alpha_r=alpha_r, c_r_eff=c_r_eff, coh_power=2.0)
                    vs = []
                    for _, stream, probes in wad3_dev_data:
                        c3 = Agency2ThreeWayCore(a2_cfg, dp)
                        for item in stream:
                            obs_s = c3.local_observables(item["x1"], item["x2"])
                            dec = c3.decide_threeway_rk4(obs_s)
                            c3.apply_mode(str(dec["mode"]), obs_s["x_bar"], item["target"])
                        vs.append(_eval_wad3_core_on_probes(c3, probes)["viability"])
                    mv = float(np.mean(vs))
                    if mv > best_dp_viab:
                        best_dp_viab = mv
                        best_dp = dp

    best_ls, best_rs, best_per_viab = 3, 7, -1.0
    for ls in (2, 3, 4, 5):
        for rs in (4, 5, 6, 7, 9, 11):
            if ls == rs:
                continue
            vs = []
            for _, stream, probes in wad3_dev_data:
                cp = Agency2ThreeWayCore(a2_cfg, best_dp)
                for t, item in enumerate(stream):
                    x_bar = unit_vec(item["x1"] + item["x2"])
                    if t % ls == 0:
                        m = "learn"
                    elif t > 0 and t % rs == 0:
                        m = "replay"
                    else:
                        m = "skip"
                    cp.apply_mode(m, x_bar, item["target"])
                vs.append(_eval_wad3_core_on_probes(cp, probes)["viability"])
            mv = float(np.mean(vs))
            if mv > best_per_viab:
                best_per_viab = mv
                best_ls = int(ls)
                best_rs = int(rs)

    canonical_payload = {
        "wad1": {
            "abelian_z6_phi": list(best_phi),
            "open_loop_script": list(best_script),
        },
        "wad2": {
            "p0_slope": p0_slope,
            "p0_mid": p0_mid,
            "pa_slope": pa_slope,
            "pa_mid": pa_mid,
        },
        "wad3": {
            "drive_params": asdict(best_dp),
            "periodic_learn_stride": best_ls,
            "periodic_replay_stride": best_rs,
        },
    }
    return {
        "dev_seeds": list(dev_seeds),
        "selected_canonical_payload": canonical_payload,
        "selection_sha256": compute_selection_sha256(canonical_payload),
        **canonical_payload,
        "dev_fit_diagnostics": {
            "wad1_best_abelian_z6_dev_viab": round(best_phi_viab, 6),
            "wad1_best_open_loop_dev_viab": round(best_script_viab, 6),
            "wad2_p0_brier": round(p0_brier, 6),
            "wad2_pa_brier": round(pa_brier, 6),
            "wad3_best_live_dev_viab": round(best_dp_viab, 6),
            "wad3_best_periodic_dev_viab": round(best_per_viab, 6),
        },
    }


def evaluate_single_seed(seed: int, hp_doc: dict[str, Any], cfg: D448Config) -> dict[str, Any]:
    """Run all 4 rungs (`WAD-1 .. WAD-4`) cleanly for a single seed."""
    w1 = evaluate_wad1_seed(seed, hp_doc, cfg)
    w2 = evaluate_wad2_seed(seed, hp_doc, cfg)
    w3 = evaluate_wad3_seed(seed, hp_doc, cfg)
    w4 = evaluate_wad4_seed(seed, hp_doc, cfg)

    return {
        "seed": int(seed),
        "WAD_1_NonAbelianS3World": w1,
        "WAD_2_OscAgency1SpeakWait": w2,
        "WAD_3_OscAgency2ThreeWay": w3,
        "WAD_4_LangDetachmentAndLeakyControl": w4,
        "contrasts": {
            "WAD_1_LiveMindS3_vs_MaxComparator_Viab": float(w1["primary_diff"]),
            "WAD_2_OscAgency1_vs_MaxComparator_Util": float(w2["primary_diff"]),
            "WAD_3_OscAgency2_vs_MaxComparator_Viab": float(w3["primary_diff"]),
            "WAD_4_LiveMindDetached_vs_MaxDetachedComparator_Viab": float(w4["primary_diff"]),
        },
        "secondary_contrasts": {
            "S1_WAD1_NonAbelian_OrderInteraction_DiD": float(w1["s1_order_interaction_did"]),
            "S2_WAD2_OscAgency1_LowVsHighClarity_WaitSelectivity": float(w2["s2_low_minus_high_clarity_wait_rate"]),
            "S3_WAD3_ThreeWay_vs_NoReplayLearnSkip_Domain0Acc": float(w3["s3_domain0_replay_rescue"]),
            "S4_WAD4_LeakyCore_DetachmentCollapse_Magnitude": float(w4["s4_leaky_detachment_drop"]),
        },
        "max_obs_norm_err": float(
            max(w1["max_obs_norm_err"], w2["max_obs_norm_err"], w3["max_obs_norm_err"], w4["max_obs_norm_err"])
        ),
        "max_lohe_norm_err": float(
            max(w1["max_lohe_norm_err"], w2["max_lohe_norm_err"], w3["max_lohe_norm_err"], w4["max_lohe_norm_err"])
        ),
    }


__all__ = [
    "D448Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "S3ConsequenceWorld",
    "compute_selection_sha256",
    "evaluate_single_seed",
    "evaluate_wad1_seed",
    "evaluate_wad2_seed",
    "evaluate_wad3_seed",
    "evaluate_wad4_seed",
    "port_decode_channel",
    "run_dev_hyperparam_selection",
]
