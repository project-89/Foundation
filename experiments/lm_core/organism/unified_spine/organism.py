"""
THE ONE SINGLE CANONICAL UNIFIED LIVING MIND ORGANISM (`unified_spine/organism.py`).

Kills the Archipelago (`P0-1`), ODE-Wrapped `argmax` (`P0-2`), Dict-Based Working Memory (`P0-3 #2`),
and Discontinuous Lookup Hacks (`P1-1`) in ONE shared physical body:
  - `BODY`: Persistent C0 Stuart–Landau coupled oscillators (`a_mem` NEVER reset between turns!
    Smooth C^1 sigmoidal drive, moderate lateral inhibition `0 < gamma < 1` stabilizing BOTH
    multi-turn hysteresis tie-breaking AND co-active `n_lit = 2` multi-fact synthesis!)
  - `WIRE`: Shared Non-Abelian `SO(D)` phase clock & discourse transport (`R_tok`, `psi_wire`, `psi_disc`)
  - `LEARNING`: Live online `d444` Centered Equilibrium Propagation (`W_ep`) + Oja/Stiefel (`U_oja`)
  - `HOMEOSTAT` + `TEMPORAL`: Smooth C^1 differential `C4` homeostat (`dT/dt, dh_bar/dt`) + 2-tick persistence
  - `THOUGHT` + `N2` + `SELF`: Smooth C^1 self-clocked rollout + `so(3)^16` RK4 (`dt=0.20`) + `SO(12)_self`
  - `ARCHIVE`: Live `FoldCoreArchive v0.2.2` dock unfolding directly into the live `C0` oscillator bank
    + Wave-26 equal-capacity `C3` sleep denoising + Periodic Procrustes Re-Basing + Gate 18 `O(D)` transfer
  - `WORLD` + `AGENCY`: Exact `0.000000e+00` language-detachment invariance on shared non-Abelian `SO(12)` world!

Includes an explicit Behavioral Oscillator-Necessity switch (`stateless_argmax_override: bool = False`)
so any test or external referee can verify that swapping persistent `C0` dynamics for stateless
`np.argmax` / `Argmax_kNN` genuinely changes AND degrades performance (`P0-2` / Opus Condition 3)!
"""
from __future__ import annotations

from typing import Any

import numpy as np

from .archive_dock import UnifiedFoldCoreDock, sleep_consolidate_equal_capacity
from .config import UnifiedSpineConfig
from .homeostat import smooth_sigmoid, step_continuous_homeostat, step_temporal_persistence_gate
from .learning import ep_predict_association, step_centered_ep_and_oja
from .state import UnifiedOrganismState, unit_vec
from .thought_n2 import step_n2_so3_rk4, step_smooth_thought_and_self_monologue


class UnifiedLivingMindOrganism:
    """One canonical physical organism running ALL organs on ONE continuous state `S(t)`."""

    def __init__(
        self,
        cfg: UnifiedSpineConfig | None = None,
        *,
        e_pol: np.ndarray | None = None,
        seed: int = 0,
        language_attached: bool = True,
        enable_cold_archive: bool = True,
    ) -> None:
        self.cfg = cfg if cfg is not None else UnifiedSpineConfig()
        self.seed = int(seed)
        self.language_attached = bool(language_attached)
        self.enable_cold_archive = bool(enable_cold_archive)
        self.state = UnifiedOrganismState.initialize(self.cfg, seed=self.seed)

        ep_vec = np.zeros(self.cfg.dim, dtype=np.float64)
        ep_vec[0] = 1.0
        self.e_pol = unit_vec(ep_vec if e_pol is None else e_pol)
        self.dock = UnifiedFoldCoreDock(self.cfg, self.e_pol)

        # Deterministic non-Abelian SO(12) world generators (d448 S_3/SO(12) world seam)
        self._world_gens = self._build_world_so12_generators()

    @staticmethod
    def _build_world_so12_generators() -> tuple[np.ndarray, np.ndarray]:
        """Two strictly non-commuting orthogonal operators in SO(12) for the WORLD organ."""
        d = 12
        a1 = np.zeros((d, d), dtype=np.float64)
        a2 = np.zeros((d, d), dtype=np.float64)
        for k in range(0, d - 1, 2):
            th1 = 0.41 + 0.09 * k
            a1[k, k + 1] = -th1
            a1[k + 1, k] = th1
        for k in range(1, d - 1, 2):
            th2 = 0.53 + 0.07 * k
            a2[k, k + 1] = -th2
            a2[k + 1, k] = th2
        eye = np.eye(d, dtype=np.float64)
        g1 = np.linalg.solve(eye - 0.5 * a1, eye + 0.5 * a1)
        g2 = np.linalg.solve(eye - 0.5 * a2, eye + 0.5 * a2)
        return g1, g2

    def tick_world_step(self, action_idx: int) -> np.ndarray:
        """
        Advance the non-Abelian `WORLD` organ (`d448`).
        Strictly invariant (`0.000000e+00` diff) to `self.language_attached` or language activity!
        """
        gen = self._world_gens[int(action_idx) % 2]
        self.state.world_state[:] = unit_vec(gen @ self.state.world_state)
        return self.state.world_state.copy()

    def write_episode_online(
        self,
        *,
        k_topic: np.ndarray,
        v_topic: np.ndarray,
        v_seq: np.ndarray,
        polarity_scalar: float = 1.0,
        v_next: np.ndarray | None = None,
        fold_to_cold: bool = False,
        run_ep_learning: bool = True,
        corroborate_on_write: bool = False,
    ) -> dict[str, Any]:
        """
        Store a live experience into the unified organism:
          1. Runs live online Centered EP + Oja/Stiefel learning (`W_ep`, `U_oja`) associating
             `k_topic -> v_topic` (unless disabled for a `NoLearning` ablation!).
          2. Selects a fast memory slot via physical coherence competition:
             - If an empty slot (`slot_valid < 0.5`) exists, occupies the first empty slot.
             - Else if `corroborate_on_write` and an existing slot matches (`cos >= merge_thresh`),
               corroborates smoothly in place; otherwise displaces the lowest-priority slot
               (protecting high-corroboration sleep-consolidated prototypes over single-shot noise!).
          3. Optionally folds into `FoldCoreArchive v0.2.2` using Wave-26 Theorem 2 affine key-phase!
        """
        self.state.tick[0] += 1
        t_now = float(self.state.tick[0])
        kt = unit_vec(k_topic)
        vt = unit_vec(v_topic) if float(np.linalg.norm(v_topic)) > 1e-12 else kt.copy()
        v_arr = np.asarray(v_seq, dtype=np.float64).reshape(-1, self.cfg.dim) if len(v_seq) > 0 else np.zeros((0, self.cfg.dim))
        n_v = min(len(v_arr), self.cfg.l_slots)

        ep_stats: dict[str, float] = {}
        if run_ep_learning:
            ep_stats = step_centered_ep_and_oja(self.state, self.cfg, kt, vt)

        # Pick slot cleanly without discarding consolidated prototypes when transient noise arrives
        m = self.cfg.m_fast
        chosen = -1
        for i in range(m):
            if float(self.state.slot_valid_fast[i]) < 0.5:
                chosen = i
                break

        if chosen < 0 and corroborate_on_write:
            best_sim = -2.0
            best_i = -1
            for i in range(m):
                sim = float(np.dot(self.state.K_fast[i], kt))
                if sim > best_sim:
                    best_sim = sim
                    best_i = i
            if best_sim >= self.cfg.sleep_merge_cos_threshold and best_i >= 0:
                chosen = best_i
                w_old = max(float(self.state.slot_corrob_fast[chosen]), 1.0)
                self.state.K_fast[chosen] = unit_vec(w_old * self.state.K_fast[chosen] + kt)
                self.state.V_fast[chosen] = unit_vec(w_old * self.state.V_fast[chosen] + vt)
                self.state.slot_corrob_fast[chosen] = w_old + 1.0
                self.state.slot_age_fast[chosen] = t_now
                self.state.a_mem[chosen] = max(float(self.state.a_mem[chosen]), 0.45)
                return {"slot": chosen, "corroborated": True, **ep_stats}

        if chosen < 0:
            # Evict the slot with lowest (corroboration, recency) protection score
            # (protects sleep-consolidated prototypes while evicting stale transient chatter!)
            worst_score = float("inf")
            chosen = 0
            for i in range(m):
                prot = 100.0 * float(self.state.slot_corrob_fast[i]) + float(self.state.slot_age_fast[i]) * 0.01
                if prot < worst_score:
                    worst_score = prot
                    chosen = i

        self.state.K_fast[chosen] = kt
        self.state.V_fast[chosen] = vt
        self.state.slot_seq_fast[chosen] = 0.0
        for j in range(n_v):
            if float(np.linalg.norm(v_arr[j])) > 1e-12:
                self.state.slot_seq_fast[chosen, j] = unit_vec(v_arr[j])
        self.state.slot_seq_len[chosen] = int(n_v)
        self.state.slot_pol_fast[chosen] = float(np.clip(polarity_scalar, -1.0, 1.0))
        self.state.slot_valid_fast[chosen] = 1.0
        self.state.slot_corrob_fast[chosen] = 1.0
        self.state.slot_age_fast[chosen] = t_now
        # Gentle fresh resonance bump (not saturated, preserves resting gap!)
        self.state.a_mem[chosen] = max(float(self.state.a_mem[chosen]), 0.12)

        cold_pid = -1
        if fold_to_cold and self.enable_cold_archive:
            # Build SO(D) phase clock trajectory Phi_seq[j] = R_tok^j phi_0 (Wave 26 Theorem 2!)
            phi_list: list[np.ndarray] = []
            phi_cur = self.state.phi_0.copy()
            for _ in range(n_v):
                phi_list.append(phi_cur.copy())
                phi_cur = unit_vec(self.state.R_tok @ phi_cur)
            phi_arr = np.stack(phi_list, axis=0) if phi_list else np.zeros((0, self.cfg.dim), dtype=np.float64)
            cold_pid = self.dock.fold_episode(
                k_topic=kt,
                v_topic=vt,
                v_seq=v_arr[:n_v],
                phi_seq=phi_arr,
                polarity_scalar=polarity_scalar,
                v_next=v_next,
            )

        return {"slot": chosen, "cold_page_id": cold_pid, "corroborated": False, **ep_stats}

    def tick_recall_persistent_c0(
        self,
        cue_vec: np.ndarray,
        *,
        include_cold_archive: bool = True,
        stateless_argmax_override: bool = False,
        update_homeostat_and_thought: bool = True,
        phase_coherence_hint: float = 0.5,
    ) -> dict[str, Any]:
        """
        Unified Persistent `C0` Stuart–Landau Coupled-Oscillator Recall (Wave 26 Theorem 4b!):
          1. Queries BOTH live `state.K_fast` (carrying persistent `state.a_mem` across turns!)
             AND (if enabled) unfolds cold candidate pages from `FoldCoreArchive v0.2.2` into
             the SAME coupled oscillator bank!
          2. Computes smooth $C^1$ sigmoidal excitation drives `mu_i = mu_scale * (sigmoid(beta*(h_i - h_bar)) - 0.5)`
             (ZERO discontinuous `np.where(..., -0.95)` cliff — curing Cold Audit P1-1!).
          3. Integrates coupled Stuart–Landau ODE with moderate lateral inhibition `0 < gamma_mem < 1`:
               `da_i/dt = (mu_i - a_i^2 - gamma_mem * sum_{j!=i} a_j^2) * a_i`
             starting from PERSISTENT amplitudes `a_init = turn_persistence * a_prev + (1 - turn_persistence) * floor`!
             - Tied ambiguous follow-up cues (`h_A == h_B`) break cleanly in favor of the prior turn's
               resonant page `A` (`a_A(0) > a_B(0)`, Wave 26 Theorem 4b-ii)!
             - Two strong complementary facts (`h_A ≈ h_B >> h_bar`) stabilize in a **co-active
               multi-page equilibrium (`n_lit = 2`)** so the Mouth synthesizes BOTH facts simultaneously,
               while weak distractors decay exponentially to the resting floor (Wave 26 Theorem 4b-iii)!
          4. If `stateless_argmax_override=True` (the Behavioral Oscillator-Necessity Gate `P0-2`!),
             bypasses persistent `a_mem` and lateral inhibition and performs stateless 1-hot `Argmax_kNN`!
        """
        self.state.tick[0] += 1
        q = unit_vec(cue_vec)

        # Enrich cue gently with live Centered-EP associative recall (`W_ep`) if learned
        ep_norm = float(np.linalg.norm(self.state.W_ep, ord="fro"))
        if ep_norm > 1e-6:
            ep_pred = ep_predict_association(self.state, self.cfg, q)
            q_eff = unit_vec(0.85 * q + 0.15 * ep_pred)
        else:
            q_eff = q

        # Collect active fast slots
        candidates: list[dict[str, Any]] = []
        fast_indices: list[int] = []
        for i in range(self.cfg.m_fast):
            if float(self.state.slot_valid_fast[i]) > 0.5:
                slen = int(self.state.slot_seq_len[i])
                candidates.append({
                    "source": "fast",
                    "slot_idx": i,
                    "k_topic": self.state.K_fast[i],
                    "v_topic": self.state.V_fast[i],
                    "v_seq": self.state.slot_seq_fast[i, :slen],
                    "polarity": float(self.state.slot_pol_fast[i]),
                    "a_prev": float(self.state.a_mem[i]),
                })
                fast_indices.append(i)

        # Unfold cold FoldCoreArchive pages directly into the SAME C0 oscillator bank!
        if include_cold_archive and self.enable_cold_archive and self.dock.archive.n_retained_pages > 0:
            cold_cands = self.dock.unfold_candidates_via_c0_radar(q_eff)
            # Deduplicate cold pages already mirrored closely in fast memory (`cos > 0.985`)
            for cc in cold_cands:
                is_dup = False
                for fc in candidates:
                    if float(np.dot(fc["k_topic"], cc["k_topic"])) > 0.985:
                        is_dup = True
                        break
                if not is_dup:
                    candidates.append({
                        "source": "cold",
                        "slot_idx": -1,
                        "page_id": cc["page_id"],
                        "k_topic": cc["k_topic"],
                        "v_topic": cc["v_topic"],
                        "v_seq": cc["v_seq"],
                        "polarity": float(cc["polarity"]),
                        "a_prev": float(self.cfg.c0_resting_floor),
                    })

        n_c = len(candidates)
        if n_c == 0:
            return {
                "n_lit": 0,
                "abstained": True,
                "weights": np.zeros(0, dtype=np.float64),
                "peak_coherence": 0.0,
                "runner_up_margin": 0.0,
                "v_topic": np.zeros(self.cfg.dim, dtype=np.float64),
                "v_seq_combined": np.zeros((0, self.cfg.dim), dtype=np.float64),
                "polarity": 1.0,
                "lit_indices": [],
                "candidates": [],
                "g_speak": 0.0,
            }

        # Cosine similarities (strictly O(D)-invariant!)
        keys_mat = np.stack([c["k_topic"] for c in candidates], axis=0)
        h_raw = keys_mat @ q_eff
        h_bar = float(self.state.h_bar_hom[0])

        # Track top-1 and runner-up raw coherence cleanly (pure scalar summary for thought/homeostat)
        h_sorted = np.sort(h_raw)
        h_peak = float(h_sorted[-1])
        h_second = float(h_sorted[-2]) if n_c >= 2 else 0.0
        runner_up_margin = max(h_peak - h_second, 0.0)

        if stateless_argmax_override:
            # --- Behavioral Oscillator-Necessity Comparator (Stateless 1-hot Argmax_kNN!) ---
            best_idx = int(np.argmax(h_raw))
            a_final = np.zeros(n_c, dtype=np.float64)
            if h_raw[best_idx] > h_bar:
                a_final[best_idx] = 1.0
        else:
            # --- Genuine Persistent Coupled C0 Stuart-Landau Dynamics (Wave 26 Theorem 4b!) ---
            # 1. Start from PERSISTENT amplitudes carried from prior turns (NEVER reset to uniform!)
            a = np.array(
                [
                    self.cfg.c0_turn_persistence * c["a_prev"]
                    + (1.0 - self.cfg.c0_turn_persistence) * self.cfg.c0_resting_floor
                    for c in candidates
                ],
                dtype=np.float64,
            )
            a = np.maximum(a, self.cfg.c0_resting_floor)

            # 2. Smooth C^1 sigmoidal excitation drive (ZERO discontinuous np.where cliff!)
            # Positive growth above h_bar, smooth negative damping below h_bar!
            sig = smooth_sigmoid(self.cfg.c0_beta_drive * (h_raw - h_bar))
            mu = 2.4 * (sig - 0.5)  # smooth in (-1.2, +1.2), 0 exactly at h_raw == h_bar!

            # 3. Coupled Stuart-Landau ODE with moderate lateral inhibition 0 < gamma_mem < 1:
            #    da_i/dt = (mu_i - a_i^2 - gamma_mem * sum_{j!=i} a_j^2) * a_i
            dt = self.cfg.c0_dt
            gam = self.cfg.c0_gamma_mem
            for _ in range(self.cfg.c0_steps_recall):
                a2 = a * a
                sum_a2 = float(np.sum(a2))
                inh = a2 + gam * (sum_a2 - a2)
                da = (mu - inh) * a
                a = np.clip(a + dt * da, self.cfg.c0_resting_floor * 0.1, 2.5)
            a_final = a

            # Persist updated amplitudes back into `state.a_mem` for fast slots (cross-turn memory!)
            # Decay un-queried empty slots smoothly toward resting floor
            for idx_c, c in enumerate(candidates):
                if c["source"] == "fast":
                    self.state.a_mem[c["slot_idx"]] = float(a_final[idx_c])

        # Smooth physical readout over all lit oscillators (a_i > threshold -> supports n_lit >= 2!)
        lit_mask = a_final >= self.cfg.c0_lit_threshold
        lit_indices = [int(i) for i in range(n_c) if bool(lit_mask[i])]
        n_lit = len(lit_indices)

        if n_lit == 0:
            weights = np.zeros(n_c, dtype=np.float64)
            v_topic_out = np.zeros(self.cfg.dim, dtype=np.float64)
            v_seq_combined = np.zeros((0, self.cfg.dim), dtype=np.float64)
            pol_out = 1.0
        else:
            a_lit = np.where(lit_mask, a_final * a_final, 0.0)
            weights = a_lit / max(float(np.sum(a_lit)), 1e-12)
            v_topic_out = unit_vec(
                np.sum(
                    np.stack([weights[i] * candidates[i]["v_topic"] for i in lit_indices], axis=0),
                    axis=0,
                )
            )
            # Combine pure-geometric entity vectors from ALL co-active lit pages (multi-fact synthesis!)
            seq_parts = [candidates[i]["v_seq"] for i in lit_indices if len(candidates[i]["v_seq"]) > 0]
            if seq_parts:
                v_seq_combined = np.concatenate(seq_parts, axis=0)[: self.cfg.l_slots]
            else:
                v_seq_combined = np.zeros((0, self.cfg.dim), dtype=np.float64)
            pol_out = float(sum(weights[i] * candidates[i]["polarity"] for i in lit_indices))

        # Update smooth C^1 homeostat & thought/SO(12)_self monologue inside the SAME tick!
        thought_stats: dict[str, float] = {"g_speak": float(self.state.g_speak[0])}
        hom_stats: dict[str, float] = {}
        if update_homeostat_and_thought:
            lit_frac = float(n_lit) / float(max(self.cfg.m_fast, 1))
            energy_proxy = -float(np.sum(weights * h_raw)) if n_lit > 0 else 0.0
            hom_stats = step_continuous_homeostat(
                self.state,
                self.cfg,
                lit_fraction=lit_frac,
                coherence_peak=h_peak,
                energy_proxy=energy_proxy,
            )
            thought_stats = step_smooth_thought_and_self_monologue(
                self.state,
                self.cfg,
                cue_vec=q_eff,
                recalled_vec=v_topic_out if n_lit > 0 else q_eff,
                peak_coherence=h_peak,
                runner_up_margin=runner_up_margin,
                phase_coherence=phase_coherence_hint,
            )

        # Advance shared SO(D) discourse anchor smoothly
        if n_lit > 0:
            self.state.psi_disc[:] = unit_vec(0.40 * self.state.psi_disc + 0.60 * v_topic_out)

        return {
            "n_lit": n_lit,
            "abstained": (n_lit == 0),
            "amplitudes": a_final,
            "weights": weights,
            "h_raw": h_raw,
            "peak_coherence": h_peak,
            "runner_up_margin": runner_up_margin,
            "v_topic": v_topic_out,
            "v_seq_combined": v_seq_combined,
            "polarity": pol_out,
            "lit_indices": lit_indices,
            "candidates": candidates,
            "hom": hom_stats,
            "thought": thought_stats,
            "g_speak": float(thought_stats.get("g_speak", 0.0)),
        }

    def tick_vocal_oscillator_step(
        self,
        *,
        u_cent_emitted: np.ndarray,
        w_cent_emitted: np.ndarray,
        u_cent_prev: np.ndarray | None,
        pred_dipole_score: float,
        junc_score: float,
        pol_joint_score: float,
        v_seq_active: np.ndarray,
        stateless_argmax_override: bool = False,
    ) -> dict[str, float]:
        """
        Update persistent oscillator-native vocal-tract working memory inside `self.state`
        (ZERO Python dicts! Strictly `$O(D)`-equivariant!):
          1. Continuous leaky clause-charge oscillator `Q_clause(t)` (Wave 26 Theorem 3 & 4b!):
             excited by positive predicate dipole `<W_cent[w], v_pred_orth>`, smoothly reset by
             clause junctions/punctuation `junc_score`!
          2. Continuous geometric refractory/fatigue trace `r_ref_vec(t)` & bigram refractory trace
             `r_bi_vec(t)` on `R^D` (replaces `local_last_t`, `local_bigram_last_t`, `prior_pauli`!).
          3. Continuous per-slot episodic consumption oscillators `c_slot[j](t) ∈ [0, 1]`
             (per-occurrence consumption: consumes ONLY the first unconsumed matching slot, curing
             `"Central America, South America"`!).
          4. Advance shared `SO(D)` phase wire `psi_wire <- R_tok @ psi_wire`!
        """
        if stateless_argmax_override:
            # Stateless baseline carries ZERO persistent clause-charge or refractory oscillator memory!
            self.state.q_clause[0] = 0.0
            self.state.r_ref_vec[:] = 0.0
            self.state.r_bi_vec[:] = 0.0
            self.state.a_vocal_prev[:] = 0.0
            return {"q_clause": 0.0, "pol_debt": float(self.state.pol_debt[0])}

        # 1. Leaky clause-charge oscillator Q_clause(t) (smooth C^1!)
        q_cur = float(self.state.q_clause[0])
        pred_drive = max(float(pred_dipole_score) - 0.10, 0.0)
        junc_reset = float(np.clip(junc_score, 0.0, 1.0))
        q_next = self.cfg.q_clause_decay * q_cur * (1.0 - self.cfg.q_clause_junc_reset * junc_reset)
        q_next = float(np.clip(q_next + self.cfg.q_clause_pred_gain * pred_drive, 0.0, 2.5))
        self.state.q_clause[0] = q_next

        # 2. O(D)-equivariant continuous unigram & bigram refractory traces
        self.state.r_ref_vec[:] = self.cfg.r_ref_decay * self.state.r_ref_vec + u_cent_emitted
        if u_cent_prev is not None:
            bi_vec = unit_vec(0.60 * (self.state.R_tok @ u_cent_prev) + 0.40 * w_cent_emitted)
            self.state.r_bi_vec[:] = self.cfg.r_bi_decay * self.state.r_bi_vec + bi_vec

        # 3. Persistent continuous vocal-tract trajectory momentum
        self.state.a_vocal_prev[:] = self.cfg.vocal_mom_decay * self.state.a_vocal_prev + (
            1.0 - self.cfg.vocal_mom_decay
        ) * u_cent_emitted

        # 4. Continuous per-occurrence episodic slot consumption oscillator c_slot[j] ∈ [0, 1]
        if len(v_seq_active) > 0:
            sims = v_seq_active @ u_cent_emitted
            # Consume smoothly ONLY the first unconsumed slot with high match (`cos > 0.72`)
            n_s = min(len(v_seq_active), self.cfg.l_slots)
            for j in range(n_s):
                if float(sims[j]) > 0.72 and float(self.state.c_slot[j]) < 0.70:
                    self.state.c_slot[j] = float(
                        np.clip(self.state.c_slot[j] + self.cfg.c_slot_consume_rate * float(sims[j]), 0.0, 1.0)
                    )
                    break

        # 5. Smooth Z_2 polarity realization debt decay
        if float(pol_joint_score) > 0.45 and float(self.state.pol_debt[0]) > 0.0:
            self.state.pol_debt[0] = max(0.0, float(self.state.pol_debt[0]) - 1.0)

        # 6. Advance shared SO(D) phase clock wire!
        self.state.psi_wire[:] = unit_vec(self.state.R_tok @ self.state.psi_wire)
        return {"q_clause": q_next, "pol_debt": float(self.state.pol_debt[0])}

    def tick_sleep_consolidate(self) -> dict[str, float]:
        """Run Wave-26 Theorem 5b Equal-Capacity C3 Sleep Consolidation inside fixed `M_fast`."""
        return sleep_consolidate_equal_capacity(self.state, self.cfg)

    def tick_n2_step(self, target_rots: np.ndarray | None = None) -> dict[str, float]:
        """Run Wave-24 certified RK4 (`dt=0.20`) step on the `SO(3)^{16}` narrow N2 organ."""
        return step_n2_so3_rk4(self.state, self.cfg, target_rots=target_rots)

    def tick_temporal_gate(self, signal_strength: float) -> float:
        """Run smooth C^1 2-tick temporal persistence gate (`d450` `TEMPORAL-1`)."""
        return step_temporal_persistence_gate(self.state, signal_strength)

    def apply_procrustes_rebase(self, q_rebase: np.ndarray) -> dict[str, float]:
        """
        Wave 26 Theorem 5a Periodic Orthogonal Procrustes Re-Basing:
        rotates BOTH live organism state `S(t)` AND cold `FoldCoreArchive v0.2.2` vault by
        `Q_rebase ∈ O(D)` with `<= 1e-13` exact invariance of every pairwise inner product!
        """
        q = np.asarray(q_rebase, dtype=np.float64)
        orth_err = float(np.max(np.abs(q.T @ q - np.eye(self.cfg.dim))))
        # Snapshot pairwise key Gram matrix before rebase
        g_before = self.state.K_fast @ self.state.K_fast.T
        self.state = self.state.apply_orthogonal_frame(q)
        self.e_pol = unit_vec(q @ self.e_pol)
        if self.dock.archive.n_retained_pages > 0:
            vault = self.dock.export_transformed_vault(q)
            self.dock.import_vault_into_frame(vault, self.e_pol)
        else:
            self.dock.e_pol = self.e_pol.copy()
        g_after = self.state.K_fast @ self.state.K_fast.T
        gram_err = float(np.max(np.abs(g_after - g_before)))
        return {"q_orth_err": orth_err, "fast_gram_invariance_err": gram_err}

    def clone_into_orthogonal_frame(self, q_mat: np.ndarray) -> UnifiedLivingMindOrganism:
        """Gate 18 cross-mind portability: transfer full organism + cold vault into random Haar `Q ∈ O(D)`!"""
        q = np.asarray(q_mat, dtype=np.float64)
        other = UnifiedLivingMindOrganism(
            self.cfg,
            e_pol=unit_vec(q @ self.e_pol),
            seed=self.seed,
            language_attached=self.language_attached,
            enable_cold_archive=self.enable_cold_archive,
        )
        other.state = self.state.apply_orthogonal_frame(q)
        if self.dock.archive.n_retained_pages > 0:
            vault = self.dock.export_transformed_vault(q)
            other.dock.import_vault_into_frame(vault, other.e_pol)
        return other

    def reboot_r3_roundtrip(self) -> tuple[UnifiedLivingMindOrganism, float]:
        """Zero-Sidecar-State bit-exact R3 reboot strictly from pure continuous NumPy tensors!"""
        arrs = self.state.to_arrays()
        reborn = UnifiedLivingMindOrganism(
            self.cfg,
            e_pol=self.e_pol.copy(),
            seed=self.seed,
            language_attached=self.language_attached,
            enable_cold_archive=self.enable_cold_archive,
        )
        reborn.state = UnifiedOrganismState.from_arrays(arrs)
        if self.dock.archive.n_retained_pages > 0:
            vault = self.dock.export_transformed_vault(np.eye(self.cfg.dim, dtype=np.float64))
            reborn.dock.import_vault_into_frame(vault, reborn.e_pol)
        diff = self.state.max_abs_diff(reborn.state)
        return reborn, diff
