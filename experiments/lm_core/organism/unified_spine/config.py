"""Canonical configuration for the unified physical Living Mind spine (`unified_spine/config.py`)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UnifiedSpineConfig:
    """
    Physical parameters for ONE unified Living Mind organism (all organs active on one hypersphere).
    Every dynamical law is smooth C^1, O(D)-equivariant, zero-NN, and zero-sidecar-dict.
    """

    # Shared hypersphere & memory capacity
    dim: int = 128
    m_fast: int = 24
    l_slots: int = 24
    d_self: int = 12
    n2_modes: int = 16
    oja_rank: int = 8

    # Persistent C0 Stuart-Landau memory oscillator bank (Wave 26 Theorem 4b!)
    # Moderate lateral inhibition 0 < gamma_mem < 1 stabilizes co-active multi-page equilibria
    # for strong complementary matches while extinguishing weak distractors!
    c0_dt: float = 0.08
    c0_steps_recall: int = 48
    c0_gamma_mem: float = 0.58
    c0_beta_drive: float = 9.0
    c0_turn_persistence: float = 0.52  # Persistent amplitude carried across turns (kills reset-argmax!)
    c0_resting_floor: float = 0.035    # Resting gap floor > 0 so silent modes can smoothly wake
    c0_lit_threshold: float = 0.22

    # Smooth C^1 Continuous Differential C4 Homeostat (kills P1-1 Lloyd 3-means lookup table!)
    hom_T_init: float = 0.16
    hom_T_min: float = 0.07
    hom_T_max: float = 0.35
    hom_h_bar_init: float = 0.21
    hom_h_bar_min: float = 0.14
    hom_h_bar_max: float = 0.36
    hom_alpha_T: float = 0.25
    hom_alpha_h: float = 0.20
    hom_target_lit_frac: float = 0.10

    # Online Learning (d444 Centered EP + Oja/Stiefel + FiniteNudge Gershgorin bound)
    ep_beta_nudge: float = 0.18
    ep_lr: float = 0.045
    ep_gershgorin_cap: float = 0.85
    ep_settle_steps: int = 10
    ep_settle_dt: float = 0.15
    oja_lr: float = 0.06

    # Persistent Oscillator-Native Working Memory (kills Python working-memory dicts!)
    q_clause_decay: float = 0.86
    q_clause_pred_gain: float = 1.35
    q_clause_junc_reset: float = 0.92
    r_ref_decay: float = 0.78
    r_bi_decay: float = 0.72
    c_slot_consume_rate: float = 0.88
    vocal_mom_decay: float = 0.45

    # Non-Abelian SO(D) Phase Clock & Affine Key-Phase Encoding (Wave 26 Theorem 2!)
    phase_alpha: float = 0.80
    phase_beta: float = 0.60
    phase_omega: float = 0.31

    # Wave 24 / d452 N2 (so(3)^16 RK4 dt=0.20) & Smooth C^1 Thought / SO(12)_self Monologue
    n2_rk4_dt: float = 0.20
    n2_rk4_steps: int = 8
    thought_rollout_steps: int = 5
    thought_onset_sharpness: float = 12.0
    thought_onset_theta: float = 0.45

    # Wave 26 Theorem 5b Equal-Capacity C3 Sleep Consolidation
    sleep_merge_cos_threshold: float = 0.68
    sleep_pruning_min_corrob: float = 1.5
