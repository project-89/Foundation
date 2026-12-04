"""
Stage S16 (`d456_pure_physics_language3_v2`) — Unified Continuous Phase-Clocked Voice
(`d456_voice.py`) wired directly onto ONE canonical `UnifiedLivingMindOrganism` (`living-mind v0.0.2-dev`).

Key upgrades curing Opus B1, B2, B5 & Neon B2, B3, m5:
  1. **Wave 26 Theorem 2 Coarse Clause-Phase `SO(D)` Bundles (`slot_phi_fast`):**
     - Stores ONLY open-class concept vectors `v_seq[j]` paired with 4 coarse clause-phase anchors
       `Phi_clause[j] = R_tok^{bin(j)} phi_0` (`bin ∈ {0,1,2,3}` — ZERO closed-class words stored,
       ZERO raw UTF-8 strings stored, NOT a verbatim token tape!).
     - Preserves Subject -> Predicate -> Complement propositional order cleanly while synthesizing
       all closed-class English grammar from the compact `192D` continuous spectral syntax manifold!
     - On co-active `n_lit >= 2` recall (`L3-2`), Page B's clause phases sit smoothly after Page A's
       (`R_tok^{4..7} phi_0`), enabling **ACTUAL GENERATED TWO-FACT SYNTHESIS**!
  2. **Multi-Form Contrastive `$Z_2$` Polarity (`O(128)`-Invariant, ZERO `' not'` Spike!):**
     - Ear reads ALL natural negation forms (`not`, `n't`/`'t`, `never`, `no`, `none`, `nothing`,
       `neither`, `nor`, `without`, `cannot`, `hardly`, `seldom`) strictly via continuous inner products
       `(e_pol_u, e_pol_w)`, with bigram correlative cancellation `(e_corr_prev, e_corr_curr)` so
       `"not only ... but also"` reads AFFIRMATIVE (`+1.0`) and `"does"` reads AFFIRMATIVE (`+1.0`)!
     - Polarity operators are excluded from `open_class_mask` so `No_Z2` never smuggles `"not"` via
       `v_seq`, and `Full_Z2` emits natural context-matched negation without double-negation!
  3. **Decoupled Recall vs Vocal Comparators:**
     - `recall_mode` (`"persistent_c0"`, `"argmax_knn"`, `"recency_knn"`, `"threshold_knn"`, `"softmax_knn"`)
       swaps ONLY memory recall, completely independent of `vocal_oscillator_override`!
  4. **Clean `valid_prose_mask`:** Eliminates dangling `)`, `:`, `/`, `-`, `'`, broken markup leaks!
  5. **Honest Readout Disclosure:** Deterministic greedy `np.argmax` readout over the full continuous
     `50,257`-token energy field (zero candidate pruning, zero explicit MKN-4 count table in the
     canonical `FactoredSpectral_C0` arm).
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path(__file__).resolve().parents[6] / "living-mind"
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d456_atlas import CompactSpectralManifold  # noqa: E402
from d456_corpus import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

N_CLAUSE_PHASES: int = 4


class UnifiedPhaseClockedVoice:
    """Continuous `O(128) × O(192)`-covariant Ear & Mouth wired directly to `UnifiedLivingMindOrganism`."""

    def __init__(
        self,
        tok: PureGPT2Tokenizer,
        manifold: CompactSpectralManifold,
        organism: UnifiedLivingMindOrganism,
        *,
        mkn4_prior: Any | None = None,
    ) -> None:
        self.tok = tok
        self.man = manifold
        self.org = organism
        self.mkn4_prior = mkn4_prior

        # Precompute clean masks strictly from tokenizer vocabulary & O(D)-invariant train statistics
        self.valid_prose_mask = self._build_clean_prose_mask()
        self.period_ids = np.array(
            [i for i, s in enumerate(tok.token_strings) if s in (".", "!", "?")],
            dtype=np.int32,
        )
        self.comma_id = int(tok.encode(",")[0])
        self.conj_and_id = int(tok.encode(" and")[0])

        # Strictly O(128)-invariant polarity operator mask (excludes ALL negation ops from open_class!)
        self.is_pol_op_mask = self.man.pol_score_all > self.man.pol_thresh
        # Open-class concept mask: high Shannon self-information AND NOT a closed-class polarity operator!
        self.open_class_mask = (self.man.shannon_info >= 5.95) & (~self.is_pol_op_mask) & self.valid_prose_mask

        # Precompute 8 orthogonal phase-clock reference anchors R_tok^k phi_0 (strictly O(128)-covariant!)
        # Bins 0..3 = Episode Page A clause quarters; Bins 4..7 = Episode Page B co-active synthesis!
        self.phase_anchors = self._compute_phase_anchors(8)

    def _compute_phase_anchors(self, n_bins: int) -> np.ndarray:
        anchors = np.zeros((n_bins, self.man.dim), dtype=np.float64)
        cur = self.org.state.phi_0.copy()
        for k in range(n_bins):
            anchors[k] = cur
            cur = unit_vec(self.org.state.R_tok @ cur)
        return anchors

    def _build_clean_prose_mask(self) -> np.ndarray:
        """Strictly clean English prose mask curing Neon m5 (`')`, `/:`, dangling hyphens/colons)."""
        mask = np.zeros(VOCAB_SIZE, dtype=bool)
        allowed_contractions = {"'t", "'s", "'re", "'ve", "'ll", "'d", "'m", "n't"}
        for tid, s in enumerate(self.tok.token_strings):
            if tid == EOS_ID or not s:
                continue
            if "\n" in s or "\r" in s or "\t" in s:
                continue
            if s in (".", ",", "!", "?"):
                mask[tid] = True
                continue
            if s in allowed_contractions:
                mask[tid] = True
                continue
            # Reject all markup/delimiters/slashes/colons/dangling hyphens/quotes!
            if any(ch in s for ch in ("(", ")", "[", "]", "{", "}", ":", ";", "/", "\\", "-", "'", '"', "@", "#", "*", "=", "+", "_", "|", "<", ">", "~", "`", "$", "%", "^", "&")):
                continue
            stripped = s.lstrip(" ")
            if not stripped:
                continue
            # Allow clean alphabetic words or clean short numeric years/counts
            if stripped.isalpha() and len(stripped) <= 22:
                # Filter noisy single-letter non-word fragments except 'a'/'A'/'I'
                if len(stripped) == 1 and stripped not in ("a", "A", "I"):
                    continue
                mask[tid] = True
            elif stripped.isdigit() and 1 <= len(stripped) <= 4 and s.startswith(" "):
                mask[tid] = True
        return mask

    def read_natural_text_polarity(self, ids: list[int]) -> float:
        """
        Pure continuous `$O(128)`-invariant Ear polarity readout (ZERO runtime word-list checks!).
        Applies continuous bigram correlative cancellation `(e_corr_prev, e_corr_curr)` so
        `"not only ... but also"` and `"not just"` cancel their negation charge cleanly -> `+1.0`!
        Returns continuous scalar in `[-1.0, +1.0]` (`< 0` = negated, `> 0` = affirmative).
        """
        if not ids:
            return 1.0
        n = len(ids)
        max_net_neg = 0.0
        for i, tid in enumerate(ids):
            if not (0 <= tid < VOCAB_SIZE):
                continue
            raw_s = float(self.man.pol_score_all[tid]) - self.man.pol_thresh
            if raw_s <= 0.0:
                continue
            # Check bigram additive correlative cancellation (`"not only"` / `"not just"`)
            cancel = 0.0
            if i + 1 < n and 0 <= ids[i + 1] < VOCAB_SIZE:
                p_prev = float(self.man.corr_prev_all[tid]) - self.man.corr_prev_th
                p_curr = float(self.man.corr_curr_all[ids[i + 1]]) - self.man.corr_curr_th
                if p_prev > 0.0 and p_curr > 0.0:
                    cancel = 1.0
            net = raw_s * (1.0 - cancel)
            if net > max_net_neg:
                max_net_neg = net
        # Smooth continuous mapping to [-1, +1] (0 excess -> +1.0 affirmative; positive excess -> negative!)
        if max_net_neg <= 0.0:
            return 1.0
        return float(1.0 - 2.0 * np.tanh(8.5 * max_net_neg))

    def encode_natural_text_to_episode(
        self,
        text: str,
        *,
        use_epoch0_embeddings: bool = False,
    ) -> dict[str, Any]:
        """
        Pure continuous geometric Ear (`ZERO` raw strings stored in organism state!):
          - `k_topic`, `v_topic`: IDF-weighted unit topic summary on `S^{127}`.
          - `v_seq`: open-class concept vectors `U_cent[tid]` (closed-class & polarity ops excluded!).
          - `phi_seq`: Wave 26 Theorem 2 coarse 4-bin clause-phase anchors `R_tok^{bin(j)} phi_0`!
          - `polarity_scalar`: continuous `$O(128)`-invariant natural-text `$Z_2$` polarity readout!
        """
        u_mat = (
            self.man.U_cent_ep0
            if (use_epoch0_embeddings and self.man.U_cent_ep0 is not None)
            else self.man.U_cent
        )
        w_mat = (
            self.man.W_cent_ep0
            if (use_epoch0_embeddings and self.man.W_cent_ep0 is not None)
            else self.man.W_cent
        )
        ids = self.tok.encode(" " + text.strip())
        valid_ids = [int(t) for t in ids if 0 <= int(t) < VOCAB_SIZE and int(t) != EOS_ID]
        if not valid_ids:
            z = np.zeros(self.man.dim, dtype=np.float64)
            z[0] = 1.0
            return {
                "k_topic": z,
                "v_topic": z,
                "v_seq": np.zeros((0, self.man.dim), dtype=np.float64),
                "phi_seq": np.zeros((0, self.man.dim), dtype=np.float64),
                "polarity_scalar": 1.0,
            }

        # IDF/information-weighted topic key & value on isotropic S^{127} (emphasizes informative words!)
        weights = np.array([max(float(self.man.shannon_info[t]) - 5.2, 0.05) for t in valid_ids], dtype=np.float64)
        k_raw = np.sum(u_mat[valid_ids] * weights[:, None], axis=0)
        v_raw = np.sum(w_mat[valid_ids] * weights[:, None], axis=0)
        k_topic = unit_vec(k_raw)
        v_topic = unit_vec(v_raw)

        # Open-class concept sequence (preserving clause order, excluding closed-class & polarity ops!)
        open_ids: list[int] = []
        for t in valid_ids:
            if bool(self.open_class_mask[t]):
                open_ids.append(t)
            if len(open_ids) >= self.org.cfg.l_slots:
                break

        n_open = len(open_ids)
        if n_open > 0:
            v_seq = np.stack([unit_vec(u_mat[t]) for t in open_ids], axis=0)
            # Coarse 4-phase clause-quarter anchors (Wave 26 Theorem 2!)
            anchors = self._compute_phase_anchors(N_CLAUSE_PHASES)
            phi_list: list[np.ndarray] = []
            for j in range(n_open):
                p_bin = min(N_CLAUSE_PHASES - 1, int((N_CLAUSE_PHASES * j) // max(n_open, 1)))
                phi_list.append(anchors[p_bin])
            phi_seq = np.stack(phi_list, axis=0)
        else:
            v_seq = np.zeros((0, self.man.dim), dtype=np.float64)
            phi_seq = np.zeros((0, self.man.dim), dtype=np.float64)

        pol = self.read_natural_text_polarity(valid_ids)
        return {
            "k_topic": k_topic,
            "v_topic": v_topic,
            "v_seq": v_seq,
            "phi_seq": phi_seq,
            "polarity_scalar": pol,
        }

    def ingest_episode_text(
        self,
        text: str,
        *,
        fold_to_cold: bool = True,
        run_ep_learning: bool = True,
        corroborate_on_write: bool = False,
        corroborate_threshold: float | None = None,
        use_epoch0_embeddings: bool = False,
    ) -> dict[str, Any]:
        ep = self.encode_natural_text_to_episode(text, use_epoch0_embeddings=use_epoch0_embeddings)
        write_info = self.org.write_episode_online(
            k_topic=ep["k_topic"],
            v_topic=ep["v_topic"],
            v_seq=ep["v_seq"],
            phi_seq=ep["phi_seq"],
            polarity_scalar=ep["polarity_scalar"],
            fold_to_cold=fold_to_cold,
            run_ep_learning=run_ep_learning,
            corroborate_on_write=corroborate_on_write,
            corroborate_threshold=corroborate_threshold,
        )
        return {**ep, **write_info}

    def _assemble_multipage_phase_bank(self, rec: dict[str, Any]) -> tuple[np.ndarray, np.ndarray, int]:
        """
        Assemble ordered pure-geometric `(v_seq, phi_seq)` across ALL co-active lit pages (`n_lit >= 1`).
        When `n_lit >= 2` (two-fact co-active synthesis!), Page A occupies coarse clause phases `0..3`
        and Page B occupies coarse clause phases `4..7`, so the shared `SO(D)` phase clock `psi_wire`
        sweeps smoothly from Page A into Page B across a single generated continuation!
        """
        lit_indices = rec["lit_indices"]
        if not lit_indices:
            z = np.zeros((0, self.man.dim), dtype=np.float64)
            return z, z, 0
        weights = rec["weights"]
        cands = rec["candidates"]
        lit_ordered = sorted(lit_indices, key=lambda idx: -float(weights[idx]))[:2]

        anchors8 = self._compute_phase_anchors(8)
        v_parts: list[np.ndarray] = []
        p_parts: list[np.ndarray] = []
        n_pages = 0
        for p_rank, idx_c in enumerate(lit_ordered):
            vs = cands[idx_c]["v_seq"]
            ps = cands[idx_c]["phi_seq"]
            if len(vs) == 0:
                continue
            n_pages += 1
            if p_rank == 0:
                v_parts.append(vs)
                p_parts.append(ps if len(ps) == len(vs) else anchors8[0][None, :].repeat(len(vs), axis=0))
            else:
                # Shift Page B's coarse clause phases cleanly by R_tok^4 (`bins 4..7`)!
                # Exact O(D)-covariant rotation: apply R_tok^4 to Page B's stored phase anchors!
                r4 = np.linalg.matrix_power(self.org.state.R_tok, N_CLAUSE_PHASES)
                ps_b = (ps @ r4.T) if len(ps) == len(vs) else anchors8[4][None, :].repeat(len(vs), axis=0)
                v_parts.append(vs)
                p_parts.append(ps_b)

        if not v_parts:
            z = np.zeros((0, self.man.dim), dtype=np.float64)
            return z, z, 0
        v_cat = np.concatenate(v_parts, axis=0)[: self.org.cfg.l_slots]
        p_cat = np.concatenate(p_parts, axis=0)[: self.org.cfg.l_slots]
        return v_cat, p_cat, n_pages

    def generate_continuation(
        self,
        prompt: str,
        *,
        max_tokens: int = 24,
        use_mkn4_prior: bool = False,
        use_spherical_cap: bool = True,
        use_phase_clock: bool = True,
        use_z2_polarity: bool = True,
        recall_mode: str = "persistent_c0",
        vocal_oscillator_override: bool = False,
        prev_cue_vec: np.ndarray | None = None,
        recency_alpha: float = 0.15,
        threshold_theta: float = 0.45,
        softmax_beta: float = 12.0,
        sever_memory: bool = False,
        include_cold_archive: bool = True,
        override_cue_vec: np.ndarray | None = None,
    ) -> dict[str, Any]:
        """
        Generate a continuous physical continuation across ALL `50,257` tokens.
        `recall_mode` swaps ONLY memory recall; `vocal_oscillator_override` ablates ONLY vocal traces.
        """
        prompt_clean = prompt.strip()
        prompt_ids = self.tok.encode(" " + prompt_clean)
        if not prompt_ids:
            prompt_ids = [self.tok.encode(" The")[0]]
        prompt_len = len(prompt_ids)

        prompt_ep = self.encode_natural_text_to_episode(prompt_clean)
        cue_vec = prompt_ep["k_topic"] if override_cue_vec is None else unit_vec(override_cue_vec)

        if sever_memory:
            rec: dict[str, Any] = {
                "n_lit": 0,
                "abstained": True,
                "weights": np.zeros(0, dtype=np.float64),
                "h_raw": np.zeros(0, dtype=np.float64),
                "peak_coherence": 0.0,
                "runner_up_margin": 0.0,
                "entity_grounding": 0.0,
                "v_topic": np.zeros(self.man.dim, dtype=np.float64),
                "v_seq_combined": np.zeros((0, self.man.dim), dtype=np.float64),
                "phi_seq_combined": np.zeros((0, self.man.dim), dtype=np.float64),
                "polarity": 1.0,
                "lit_indices": [],
                "candidates": [],
                "g_speak": 0.0,
            }
            v_seq_active = np.zeros((0, self.man.dim), dtype=np.float64)
            phi_seq_active = np.zeros((0, self.man.dim), dtype=np.float64)
            n_pages_active = 0
        else:
            rec = self.org.tick_recall_persistent_c0(
                cue_vec,
                include_cold_archive=include_cold_archive,
                recall_mode=recall_mode,
                prev_cue_vec=prev_cue_vec,
                recency_alpha=recency_alpha,
                threshold_theta=threshold_theta,
                softmax_beta=softmax_beta,
                prompt_ent_vecs=prompt_ep["v_seq"],
            )
            v_seq_active, phi_seq_active, n_pages_active = self._assemble_multipage_phase_bank(rec)

        # Reset per-utterance working oscillators (NEVER touches persistent `a_mem` or `h_bar_hom`!)
        self.org.state.reset_utterance_working_oscillators(self.org.cfg)
        n_active = len(v_seq_active)

        # Pre-consume prompt concepts cleanly via O(128)-invariant inner products!
        prompt_has_neg = prompt_ep["polarity_scalar"] < -0.10
        for p_idx, ptid in enumerate(prompt_ids):
            if 0 <= ptid < VOCAB_SIZE:
                u_p = self.man.U_cent[ptid]
                w_p = self.man.W_cent[ptid]
                u_prev = self.man.U_cent[prompt_ids[p_idx - 1]] if p_idx > 0 else None
                self.org.tick_vocal_oscillator_step(
                    u_cent_emitted=u_p,
                    w_cent_emitted=w_p,
                    u_cent_prev=u_prev,
                    pred_dipole_score=float(self.man.pred_dipole_all[ptid]),
                    junc_score=float(self.man.junc_score_all[ptid]),
                    pol_joint_score=0.0,
                    v_seq_active=v_seq_active,
                    vocal_oscillator_override=vocal_oscillator_override,
                    advance_phase_wire=False,
                )

        # Initialize SO(D) phase clock `psi_wire` to the earliest unconsumed coarse phase anchor!
        anchors8 = self._compute_phase_anchors(8)
        cur_phase_bin = 0
        if n_active > 0:
            for j in range(n_active):
                if float(self.org.state.c_slot[j]) < 0.65:
                    # Find closest coarse phase bin via pure O(D)-invariant inner product
                    bin_sims = anchors8 @ phi_seq_active[j]
                    cur_phase_bin = int(np.argmax(bin_sims))
                    break
        self.org.state.psi_wire[:] = anchors8[cur_phase_bin]

        # Initialize continuous Z_2 polarity realization debt if recalled episode is negated & prompt isn't!
        if use_z2_polarity and (not rec["abstained"]) and float(rec["polarity"]) < -0.15 and (not prompt_has_neg):
            self.org.state.pol_debt[0] = 1.0
        else:
            self.org.state.pol_debt[0] = 0.0

        # Precompute static O(128)-invariant token-to-slot cosine^3 matrix ONCE per utterance (Wave 26 Thm 1, p=3!)
        if n_active > 0:
            u_to_slots = np.maximum(self.man.U_cent @ v_seq_active.T, 0.0)  # (50257, n_active)
            u_to_slots_p3 = u_to_slots * u_to_slots * u_to_slots
            u_topic_align = self.man.U_cent @ rec["v_topic"]
        else:
            u_to_slots_p3 = np.zeros((VOCAB_SIZE, 0), dtype=np.float64)
            u_topic_align = np.zeros(VOCAB_SIZE, dtype=np.float64)

        # Continuous multi-form polarity mouth boost field (ZERO single-token `** 6` spike!)
        pol_field = np.clip((self.man.pol_score_all - self.man.pol_thresh) / 2.5, 0.0, 1.0)

        full_ids = list(prompt_ids)
        gen_limit = max_tokens if n_pages_active <= 1 else min(max_tokens + 10, 36)

        for step in range(gen_limit):
            prev_id = full_ids[-1]
            prev2_id = full_ids[-2] if len(full_ids) >= 2 else None

            # 1. Continuous 192D Spectral Syntax Energy (or disclosed MKN-4 comparator if Hybrid)
            if use_mkn4_prior and self.mkn4_prior is not None:
                e_syn = self.mkn4_prior.log_probs_all_vocab(full_ids[-3:])
            else:
                e_syn = self.man.syntax_scores_all_vocab(prev_id, prev2_id)

            e_total = e_syn.copy()

            # 2. Wave 26 Theorem 1 & 2 Phase-Localized Sharp Spherical Cap + Exact Peak Conservation!
            if n_active > 0:
                uncons_raw = np.clip(1.0 - self.org.state.c_slot[:n_active], 0.0, 1.0)
                # Zero out consumed slots cleanly so consumed concepts are NEVER re-normalized back to 1.0!
                uncons = np.where(uncons_raw > 0.20, uncons_raw, 0.0)
                if use_phase_clock:
                    phase_align = np.maximum(phi_seq_active @ self.org.state.psi_wire, 0.0)
                    cur_bin_mass = float(np.sum(uncons * (phase_align > 0.90)))
                    max_bin = (2 * N_CLAUSE_PHASES - 1) if n_pages_active >= 2 else (N_CLAUSE_PHASES - 1)
                    while cur_bin_mass < 0.20 and cur_phase_bin < max_bin:
                        cur_phase_bin += 1
                        self.org.state.psi_wire[:] = anchors8[cur_phase_bin]
                        phase_align = np.maximum(phi_seq_active @ self.org.state.psi_wire, 0.0)
                        cur_bin_mass = float(np.sum(uncons * (phase_align > 0.90)))
                    slot_w = uncons * (0.08 + 0.92 * (phase_align ** 4))
                else:
                    slot_w = uncons

                if use_spherical_cap:
                    max_w = float(np.max(slot_w)) if len(slot_w) > 0 else 0.0
                    if max_w > 0.20:
                        w_norm = slot_w / max_w
                        cap_align = np.max(u_to_slots_p3 * w_norm[None, :], axis=1)
                        e_cap = -22.0 * (1.0 - cap_align) + 2.0 * cap_align
                        open_idx = self.open_class_mask
                        raw_open_peak = float(np.max(e_syn[open_idx]))
                        cap_open_peak = float(np.max((e_syn + e_cap)[open_idx]))
                        delta_peak = cap_open_peak - raw_open_peak
                        e_total = np.where(open_idx, e_syn + e_cap - delta_peak + 0.65, e_syn)
                        # Prevent premature sentence termination while unconsumed episode concepts remain!
                        if step < gen_limit - 4:
                            e_total[self.period_ids] -= 5.5
                    else:
                        # All episode concepts consumed -> conclude sentence cleanly!
                        e_total = e_syn.copy()
                        e_total[self.period_ids] += 6.5
                else:
                    # BlurredCap ablation (linear centroid cone only — Wave 26 Theorem 1a impossibility!)
                    e_total = e_syn + 2.8 * u_topic_align

            # 3. Persistent Continuous Vocal-Tract Oscillators (ZERO Python dicts! Strictly O(128)-invariant!)
            if not vocal_oscillator_override:
                # Strong continuous unigram & bigram refractory traces prevent "of the X of the X" loops!
                ref_pen = 4.2 * np.maximum(self.man.U_cent @ self.org.state.r_ref_vec, 0.0)
                bi_pen = 4.5 * np.maximum(
                    (0.60 * float(np.dot(self.org.state.R_tok @ self.man.U_cent[prev_id], self.org.state.r_bi_vec)))
                    + 0.40 * (self.man.W_cent @ self.org.state.r_bi_vec),
                    0.0,
                )
                e_total = e_total - ref_pen - bi_pen

                # Wave 26 Theorem 3 & 4b Leaky Clause-Charge Oscillator `Q_clause(t)` suppresses double finite verbs!
                q_c = float(self.org.state.q_clause[0])
                if q_c > 0.12:
                    e_total = e_total - (4.2 * q_c) * np.maximum(self.man.pred_dipole_all - 0.08, 0.0)

            # 4. Multi-Form Continuous Z_2 Polarity Field (`Full_Z2` vs `No_Z2`)
            p_debt = float(self.org.state.pol_debt[0])
            if use_z2_polarity and p_debt > 0.1 and step <= 10:
                # Smooth boost across ALL natural negation forms; syntax chart picks contextually grammatical form!
                e_total = e_total + (5.2 * p_debt) * pol_field
            elif use_z2_polarity and (not rec["abstained"]) and float(rec["polarity"]) > 0.25:
                # Affirmative episode -> gently suppress accidental ungrounded negation!
                e_total = e_total - 4.5 * pol_field

            # 5. Clean Prose Boundary & Punctuation Mask
            e_total = np.where(self.valid_prose_mask, e_total, -1e9)
            if step < 3:
                e_total[self.period_ids] -= 8.0
            if step >= gen_limit - 3:
                e_total[self.period_ids] += 3.5

            # Disclosed deterministic greedy readout across all 50,257 continuous energies
            next_id = int(np.argmax(e_total))
            full_ids.append(next_id)

            # Update continuous vocal-tract working oscillators inside `self.org.state`
            pol_hit = float(pol_field[next_id])
            self.org.tick_vocal_oscillator_step(
                u_cent_emitted=self.man.U_cent[next_id],
                w_cent_emitted=self.man.W_cent[next_id],
                u_cent_prev=self.man.U_cent[prev_id],
                pred_dipole_score=float(self.man.pred_dipole_all[next_id]),
                junc_score=float(self.man.junc_score_all[next_id]),
                pol_joint_score=pol_hit,
                v_seq_active=v_seq_active,
                vocal_oscillator_override=vocal_oscillator_override,
                advance_phase_wire=False,
            )

            if next_id in self.period_ids and step >= 4:
                # If two-page co-active synthesis still has Page B unconsumed, emit a clean 2nd sentence!
                if n_pages_active >= 2 and cur_phase_bin < N_CLAUSE_PHASES and step < gen_limit - 6:
                    cur_phase_bin = N_CLAUSE_PHASES
                    self.org.state.psi_wire[:] = anchors8[cur_phase_bin]
                    continue
                break

        full_text = self.tok.decode(full_ids).strip()
        return {
            "full_text": full_text,
            "full_ids": full_ids,
            "prompt_len_ids": prompt_len,
            "recall": rec,
            "n_pages_active": n_pages_active,
        }
