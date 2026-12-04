"""
Single Continuous Physical State Bundle `UnifiedOrganismState` (`unified_spine/state.py`).

Zero-Sidecar-State Invariant (Cold Audit P0-1 & P0-3 #2):
  - EVERY live dynamical variable of ALL organs (BODY, WIRE, LEARNING, HOMEOSTAT, TEMPORAL,
    THOUGHT, N2, SELF, ARCHIVE fast buffer, WORLD, and LANGUAGE working-memory oscillators)
    lives in ONE contiguous physical state bundle of NumPy float64/int64 arrays.
  - ZERO Python dicts of token IDs, ZERO `prior_pauli`/`local_last_t`/`refractory_fatigue` dicts,
    ZERO `pickle`, exact `0.0` bit-for-bit `R3` reboot round-trip, and exact `$O(D)` frame covariance!
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np

from .config import UnifiedSpineConfig


def unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    n = float(np.linalg.norm(v))
    if n <= eps:
        out = np.zeros_like(v, dtype=np.float64)
        if out.size > 0:
            out.flat[0] = 1.0
        return out
    return (v / n).astype(np.float64)


def unit_rows(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    norms = np.linalg.norm(x, axis=-1, keepdims=True)
    return np.where(norms > eps, x / np.maximum(norms, eps), 0.0).astype(np.float64)


def build_so_d_phase_clock(dim: int, omega: float) -> np.ndarray:
    """
    Deterministic block-2x2 orthogonal rotation `R_tok ∈ SO(dim)` with incommensurate planar
    frequencies `omega * (1 + 0.07 * k)` (exact `R^T R = I`, `det R = +1`, Wave 26 Theorem 2!).
    """
    r = np.eye(dim, dtype=np.float64)
    n_blocks = dim // 2
    for k in range(n_blocks):
        th = float(omega) * (1.0 + 0.07 * float(k))
        c, s = float(np.cos(th)), float(np.sin(th))
        i0 = 2 * k
        r[i0, i0] = c
        r[i0, i0 + 1] = -s
        r[i0 + 1, i0] = s
        r[i0 + 1, i0 + 1] = c
    return r


def build_canonical_phi0(dim: int) -> np.ndarray:
    """Deterministic unit initial phase vector `phi_0 ∈ S^{dim-1}` spanning all 2x2 rotation planes."""
    v = np.zeros(dim, dtype=np.float64)
    for k in range(dim // 2):
        v[2 * k] = 1.0
    return unit_vec(v)


@dataclass
class UnifiedOrganismState:
    """Complete continuous physical tensor state `S(t)` of the unified Living Mind organism."""

    # --- 1. Persistent C0 Fast Memory Oscillator Bank (BODY + RETENTION + SEPARATION) ---
    a_mem: np.ndarray            # (M_fast,) persistent positive amplitudes (NEVER reset per tick!)
    K_fast: np.ndarray           # (M_fast, D) episode topic keys on S^{D-1}
    V_fast: np.ndarray           # (M_fast, D) episode value summaries on S^{D-1}
    slot_seq_fast: np.ndarray    # (M_fast, L_slots, D) pure-geometric S^{D-1} token sequences
    slot_seq_len: np.ndarray     # (M_fast,) int64 active sequence length <= L_slots
    slot_pol_fast: np.ndarray    # (M_fast,) continuous natural-text Z_2 polarity in [-1, +1]
    slot_valid_fast: np.ndarray  # (M_fast,) occupancy in [0, 1]
    slot_corrob_fast: np.ndarray # (M_fast,) continuous corroboration weight (>= 0)
    slot_age_fast: np.ndarray    # (M_fast,) continuous tick timestamp of last resonance/update

    # --- 2. Online Learning Couplings (LEARNING: d444 Centered EP + Oja/Stiefel) ---
    W_ep: np.ndarray             # (D, D) local Centered EP associative matrix (Gershgorin bounded)
    U_oja: np.ndarray            # (D, r_oja) orthonormal Stiefel subspace tracker

    # --- 3. Persistent Oscillator-Native Working Memory (ZERO Python dicts!) ---
    q_clause: np.ndarray         # (1,) continuous leaky clause-charge oscillator Q_clause(t)
    r_ref_vec: np.ndarray        # (D,) continuous O(D)-equivariant unigram refractory trace
    r_bi_vec: np.ndarray         # (D,) continuous O(D)-equivariant bigram refractory trace
    c_slot: np.ndarray           # (L_slots,) continuous per-slot episodic consumption in [0, 1]
    a_vocal_prev: np.ndarray     # (D,) persistent continuous vocal-tract trajectory momentum
    pol_debt: np.ndarray         # (1,) continuous Z_2 polarity realization debt oscillator

    # --- 4. Shared Non-Abelian SO(D) Gauge Wire (WIRE) ---
    psi_wire: np.ndarray         # (D,) live SO(D) phase-clocked discourse/role vector
    psi_disc: np.ndarray         # (D,) live multi-sentence discourse anchor on S^{D-1}
    R_tok: np.ndarray            # (D, D) orthogonal phase-clock operator in SO(D)
    phi_0: np.ndarray            # (D,) canonical phase origin on S^{D-1}

    # --- 5. Smooth Continuous Differential C4 Homeostat & Temporal Persistence ---
    T_hom: np.ndarray            # (1,) smooth differential temperature
    h_bar_hom: np.ndarray        # (1,) smooth differential excitation threshold
    hom_energy_ema: np.ndarray   # (1,) smooth energy-rate observer (strict no-rewind damping)
    temp_onset_trace: np.ndarray # (2,) 2-tick temporal persistence onset trace (d450 TEMPORAL-1)

    # --- 6. Live THOUGHT + N2 (so(3)^16) + SO(12)_self Reflexive Monologue ---
    h_thought_inner: np.ndarray  # (D,) inner counterfactual rollout vector on S^{D-1}
    h_thought_outer: np.ndarray  # (D,) outer committed thought state (smooth C^1 gated)
    n2_so3: np.ndarray           # (16, 3, 3) SO(3)^16 strict-minimum bank (Wave 24 RK4 dt=0.20)
    s_self: np.ndarray           # (12,) SO(12)_self reflexive self-monitoring vector on S^{11}
    g_speak: np.ndarray          # (1,) smooth voluntary speech gate amplitude in (0, 1)

    # --- 7. Live WORLD / AGENCY Seam (d448 exact 0.0 detachment invariance) ---
    world_state: np.ndarray      # (12,) non-Abelian SO(12) world register

    # --- 8. Monotonic Physical Clock ---
    tick: np.ndarray             # (1,) int64 monotonic tick counter

    @classmethod
    def initialize(cls, cfg: UnifiedSpineConfig, seed: int = 0) -> UnifiedOrganismState:
        rng = np.random.default_rng(int(seed))
        d = cfg.dim
        m = cfg.m_fast
        l_s = cfg.l_slots

        # Orthonormal initial Oja/Stiefel subspace (deterministic from seed)
        raw_oja = rng.standard_normal((d, cfg.oja_rank))
        u_oja, _ = np.linalg.qr(raw_oja, mode="reduced")

        # Identity SO(3)^16 bank perturbed deterministically near strict-minimum basin
        n2_init = np.broadcast_to(np.eye(3, dtype=np.float64), (cfg.n2_modes, 3, 3)).copy()
        s_self = np.zeros(cfg.d_self, dtype=np.float64)
        s_self[0] = 1.0
        world = np.zeros(cfg.d_self, dtype=np.float64)
        world[0] = 1.0

        phi_0 = build_canonical_phi0(d)
        r_tok = build_so_d_phase_clock(d, cfg.phase_omega)

        return cls(
            a_mem=np.full(m, cfg.c0_resting_floor, dtype=np.float64),
            K_fast=np.zeros((m, d), dtype=np.float64),
            V_fast=np.zeros((m, d), dtype=np.float64),
            slot_seq_fast=np.zeros((m, l_s, d), dtype=np.float64),
            slot_seq_len=np.zeros(m, dtype=np.int64),
            slot_pol_fast=np.zeros(m, dtype=np.float64),
            slot_valid_fast=np.zeros(m, dtype=np.float64),
            slot_corrob_fast=np.zeros(m, dtype=np.float64),
            slot_age_fast=np.zeros(m, dtype=np.float64),
            W_ep=np.zeros((d, d), dtype=np.float64),
            U_oja=u_oja.astype(np.float64),
            q_clause=np.zeros(1, dtype=np.float64),
            r_ref_vec=np.zeros(d, dtype=np.float64),
            r_bi_vec=np.zeros(d, dtype=np.float64),
            c_slot=np.zeros(l_s, dtype=np.float64),
            a_vocal_prev=np.zeros(d, dtype=np.float64),
            pol_debt=np.zeros(1, dtype=np.float64),
            psi_wire=phi_0.copy(),
            psi_disc=phi_0.copy(),
            R_tok=r_tok,
            phi_0=phi_0,
            T_hom=np.array([cfg.hom_T_init], dtype=np.float64),
            h_bar_hom=np.array([cfg.hom_h_bar_init], dtype=np.float64),
            hom_energy_ema=np.zeros(1, dtype=np.float64),
            temp_onset_trace=np.zeros(2, dtype=np.float64),
            h_thought_inner=phi_0.copy(),
            h_thought_outer=phi_0.copy(),
            n2_so3=n2_init,
            s_self=s_self,
            g_speak=np.array([0.5], dtype=np.float64),
            world_state=world,
            tick=np.zeros(1, dtype=np.int64),
        )

    def copy(self) -> UnifiedOrganismState:
        return UnifiedOrganismState(**{k: v.copy() for k, v in self.to_arrays().items()})

    def to_arrays(self) -> dict[str, np.ndarray]:
        """Pure-tensor R3 serialization (ZERO pickle, ZERO Python working-memory dicts!)."""
        return {
            "a_mem": self.a_mem.copy(),
            "K_fast": self.K_fast.copy(),
            "V_fast": self.V_fast.copy(),
            "slot_seq_fast": self.slot_seq_fast.copy(),
            "slot_seq_len": self.slot_seq_len.copy(),
            "slot_pol_fast": self.slot_pol_fast.copy(),
            "slot_valid_fast": self.slot_valid_fast.copy(),
            "slot_corrob_fast": self.slot_corrob_fast.copy(),
            "slot_age_fast": self.slot_age_fast.copy(),
            "W_ep": self.W_ep.copy(),
            "U_oja": self.U_oja.copy(),
            "q_clause": self.q_clause.copy(),
            "r_ref_vec": self.r_ref_vec.copy(),
            "r_bi_vec": self.r_bi_vec.copy(),
            "c_slot": self.c_slot.copy(),
            "a_vocal_prev": self.a_vocal_prev.copy(),
            "pol_debt": self.pol_debt.copy(),
            "psi_wire": self.psi_wire.copy(),
            "psi_disc": self.psi_disc.copy(),
            "R_tok": self.R_tok.copy(),
            "phi_0": self.phi_0.copy(),
            "T_hom": self.T_hom.copy(),
            "h_bar_hom": self.h_bar_hom.copy(),
            "hom_energy_ema": self.hom_energy_ema.copy(),
            "temp_onset_trace": self.temp_onset_trace.copy(),
            "h_thought_inner": self.h_thought_inner.copy(),
            "h_thought_outer": self.h_thought_outer.copy(),
            "n2_so3": self.n2_so3.copy(),
            "s_self": self.s_self.copy(),
            "g_speak": self.g_speak.copy(),
            "world_state": self.world_state.copy(),
            "tick": self.tick.copy(),
        }

    @classmethod
    def from_arrays(cls, arrs: dict[str, np.ndarray]) -> UnifiedOrganismState:
        return cls(**{k: np.asarray(v).copy() for k, v in arrs.items()})

    def max_abs_diff(self, other: UnifiedOrganismState) -> float:
        a1 = self.to_arrays()
        a2 = other.to_arrays()
        mx = 0.0
        for k in a1:
            d = float(np.max(np.abs(a1[k].astype(np.float64) - a2[k].astype(np.float64))))
            if d > mx:
                mx = d
        return mx

    def apply_orthogonal_frame(self, q_mat: np.ndarray) -> UnifiedOrganismState:
        """
        Exact `$O(D)` frame rotation of EVERY geometric vector & operator in `S(t)` (`v -> Q v`,
        `M -> Q M Q^T`), leaving scalar invariants (`a_mem`, `q_clause`, `c_slot`, `T_hom`, `h_bar_hom`,
        `n2_so3`, `s_self`, `world_state`, `tick`) strictly identical!
        """
        q = np.asarray(q_mat, dtype=np.float64)
        qt = q.T
        out = self.copy()
        out.K_fast = self.K_fast @ qt
        out.V_fast = self.V_fast @ qt
        out.slot_seq_fast = np.einsum("mld,kd->mlk", self.slot_seq_fast, q)
        out.W_ep = q @ self.W_ep @ qt
        out.U_oja = q @ self.U_oja
        out.r_ref_vec = q @ self.r_ref_vec
        out.r_bi_vec = q @ self.r_bi_vec
        out.a_vocal_prev = q @ self.a_vocal_prev
        out.psi_wire = q @ self.psi_wire
        out.psi_disc = q @ self.psi_disc
        out.R_tok = q @ self.R_tok @ qt
        out.phi_0 = q @ self.phi_0
        out.h_thought_inner = q @ self.h_thought_inner
        out.h_thought_outer = q @ self.h_thought_outer
        return out

    def reset_utterance_working_oscillators(self, cfg: UnifiedSpineConfig) -> None:
        """
        Smoothly relax per-utterance clause/slot traces at a new independent episode boundary
        (WITHOUT resetting `a_mem` across multi-turn conversation!).
        """
        self.q_clause[0] = 0.0
        self.r_ref_vec[:] = 0.0
        self.r_bi_vec[:] = 0.0
        self.c_slot[:] = 0.0
        self.a_vocal_prev[:] = 0.0
        self.pol_debt[0] = 0.0
        self.psi_wire[:] = self.phi_0
        del cfg
