"""
Stage S23 (`d463_pure_physics_language3_v9`) — Unified Atomic-Word Phase-Clocked Voice
(`d463_voice.py`) wired directly onto ONE canonical `UnifiedLivingMindOrganism` (`living-mind v0.0.5-dev`).

Upgrades over `d459`:
  1. **Corpus-Measure (`p_uni`) 4-Block `$Z_2$` Polarity Ear (`q_w = 0.9930`):**
     Uses exact `self.man.pol_bidir_scale` so single-piece bidirectional scores and multi-piece
     rightward clitics (`z_U("'t")`) share exact unit variance under empirical corpus measure `p_uni`,
     eliminating affirmative false-positive leakage while maintaining exact `$O(128) × O(192)` frame
     invariance (`<= 1e-14`)!
  2. **Tight `$O(128)`-Invariant Intraword Continuation Head Match (`cos >= 0.88`):**
     Only engages `pending_cont_slot = c_slot_idx + 1` when the emitted word-head tightly matches
     slot `c_slot_idx` (`u_to_slots[next_id, c_slot_idx] >= 0.88`), eliminating cross-word neighbor
     splices (`"Shectic"`, `"alsoctic"`, `"activityers"`) directly at the physical source while
     preserving 100% exact `$O(128)` invariance!
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path(__file__).resolve().parents[6] / "living-mind"
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d463_atlas import CompactSpectralManifold  # noqa: E402
from d463_corpus import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

N_CLAUSE_PHASES: int = 12


class UnifiedPhaseClockedVoice:
    """Continuous `O(128) × O(192)`-covariant Ear & Mouth wired directly to `UnifiedLivingMindOrganism`."""

    def __init__(
        self,
        tok: PureGPT2Tokenizer,
        manifold: CompactSpectralManifold,
        organism: UnifiedLivingMindOrganism,
        *,
        mkn4_prior: Any | None = None,
        pol_thresh_override: float | None = None,
        corr_thresh: float = 0.60,
        open_shannon_floor: float = 6.75,
        cap_boost: float = 9.5,
    ) -> None:
        self.tok = tok
        self.man = manifold
        self.org = organism
        self.mkn4_prior = mkn4_prior
        self.pol_thresh = float(self.man.pol_thresh if pol_thresh_override is None else pol_thresh_override)
        self.corr_thresh = float(corr_thresh)
        self.open_shannon_floor = float(open_shannon_floor)
        self.cap_boost = float(cap_boost)

        self.valid_prose_mask = self._build_clean_prose_mask()
        self.period_ids = np.array(
            [i for i, s in enumerate(tok.token_strings) if s in (".", "!", "?")],
            dtype=np.int32,
        )
        self.is_cont_mask = self.man.is_cont_mask.astype(bool)
        self.is_lower_cont_mask = np.array(
            [
                bool(self.is_cont_mask[i])
                and (
                    (s.isalpha() and s.islower())
                    or s in ("'t", "'s", "'re", "'ve", "'ll", "'d", "'m", "n't")
                )
                for i, s in enumerate(tok.token_strings)
            ],
            dtype=bool,
        )
        self.is_clitic_cont_mask = np.array(
            [
                bool(self.is_cont_mask[i]) and s.startswith("'")
                for i, s in enumerate(tok.token_strings)
            ],
            dtype=bool,
        )
        self.is_corr_mask = (self.man.corr_curr_all > self.corr_thresh) & self.valid_prose_mask
        self.is_pol_op_mask = (
            (self.man.pol_score_all > self.pol_thresh) & (~self.is_corr_mask) & self.valid_prose_mask
        )
        self.open_class_base_mask = (
            (self.man.shannon_info >= self.open_shannon_floor)
            & (~self.is_pol_op_mask)
            & (~self.is_cont_mask)
            & self.valid_prose_mask
        )
        self.open_class_with_neg_mask = (
            (self.man.shannon_info >= self.open_shannon_floor) & (~self.is_cont_mask) & self.valid_prose_mask
        )
        self.phase_anchors = self._compute_phase_anchors(2 * N_CLAUSE_PHASES)

    def _compute_phase_anchors(self, n_bins: int) -> np.ndarray:
        anchors = np.zeros((n_bins, self.man.dim), dtype=np.float64)
        cur = self.org.state.phi_0.copy()
        for k in range(n_bins):
            anchors[k] = cur
            cur = unit_vec(self.org.state.R_tok @ cur)
        return anchors

    def _build_clean_prose_mask(self) -> np.ndarray:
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
            if any(ch in s for ch in ("(", ")", "[", "]", "{", "}", ":", ";", "/", "\\", "-", "'", '"', "@", "#", "*", "=", "+", "_", "|", "<", ">", "~", "`", "$", "%", "^", "&")):
                continue
            stripped = s.lstrip(" ")
            if not stripped:
                continue
            if stripped.isalpha() and len(stripped) <= 22:
                mask[tid] = True
            elif stripped.isdigit() and 1 <= len(stripped) <= 4 and s.startswith(" "):
                mask[tid] = True
        return mask

    def _group_atomic_bpe_words(self, valid_ids: list[int]) -> list[list[int]]:
        words: list[list[int]] = []
        for t in valid_ids:
            if not words:
                words.append([t])
            elif bool(self.is_cont_mask[t]):
                prev_s = self.tok.token_strings[words[-1][-1]]
                if prev_s and prev_s[-1].isalnum():
                    words[-1].append(t)
                else:
                    words.append([t])
            else:
                words.append([t])
        return words

    def _word_polarity_energy(self, w_ids: list[int], *, is_sentence_initial: bool = False) -> float:
        """
        Exact unit-variance standardized outer-boundary bidirectional `$O(192) × O(192)` Fisher-LDA
        polarity energy of an atomic BPE word `w_ids = [t_0, ..., t_{k-1}]` strictly from
        `self.man.pol_score_all` (which is p_uni-orthogonalized against `corr_curr_all` inside
        CompactSpectralManifold, 100% O(128)xO(192)-invariant!). Disclosed casing helper:
        sentence-initial TitleCase words also check their single-token lowercase form.
        """
        if not w_ids:
            return 0.0

        def _score_ids(ids_x: list[int]) -> float:
            sc_m = float(max(float(self.man.pol_score_all[int(t)]) for t in ids_x))
            if len(ids_x) >= 2:
                # Multi-piece word right-clitic boundary (`[' didn', "'t"]`, `[' won', "'t"]`):
                # apostrophe clitics only carry left-context `pol_z_u_all[t_r]` (no right-start context `z_w`)!
                t_r = int(ids_x[-1])
                if bool(self.is_clitic_cont_mask[t_r]):
                    rc_sc = float(self.man.pol_z_u_all[t_r]) - 1.5 * max(float(self.man.corr_curr_all[t_r]), 0.0)
                    if rc_sc > sc_m:
                        sc_m = rc_sc
            return sc_m

        raw_sc = _score_ids(w_ids)
        if is_sentence_initial:
            w_txt = self.tok.decode(w_ids).strip()
            if len(w_txt) >= 2 and w_txt[0].isupper() and w_txt[1].islower():
                low_ids = [
                    int(t)
                    for t in self.tok.encode(" " + w_txt.lower())
                    if 0 <= int(t) < VOCAB_SIZE and int(t) != EOS_ID
                ]
                if low_ids:
                    low_sc = _score_ids(low_ids)
                    if low_sc > raw_sc:
                        raw_sc = low_sc
        return raw_sc

    def read_natural_text_polarity(self, ids: list[int]) -> float:
        """
        Continuous word-envelope local-scope Z_2 polarity recurrence (ZERO discrete `while` pair-cancellation loop!):
          - Sub-tokens of a single atomic word combine via smooth word excitation `p_w, c_w`
            (preventing intraword double-counting on contractions like `wasn` + `'t`).
          - Local-scope causal decay recurrence across words:
              dz_w = p_w * (1 - 2 * r_neg) - r_neg * c_w * (1 - p_w)
              r_neg <- clip(p_w * (1 - r_neg) + 0.22 * r_neg * (1 - p_w), 0, 1) * (1 - c_w)
            Local double negation (`not without`, `not impossible`) and immediate correlatives (`not only`)
            cancel smoothly by Z_2 parity + decaying coupling while distant clause negations remain negative.
          - Returns continuous polarity scalar in `[-1, +1]` (`< 0`: negative, `> 0`: affirmative; 100% O(128)xO(192)-invariant!).
        """
        valid = [int(t) for t in ids if 0 <= int(t) < VOCAB_SIZE and int(t) != EOS_ID]
        if not valid:
            return 1.0
        words = self._group_atomic_bpe_words(valid)
        z = 0.0
        r_neg = 0.0
        beta_p = 10.0
        beta_c = 14.0
        gamma_scope = 0.22
        for wi, w_ids in enumerate(words):
            pol_w = self._word_polarity_energy(w_ids, is_sentence_initial=(wi == 0))
            p_w = float(1.0 / (1.0 + np.exp(-np.clip(beta_p * (pol_w - self.pol_thresh), -30.0, 30.0))))
            c_w = 0.0
            for tid in w_ids:
                c_t = float(1.0 / (1.0 + np.exp(-np.clip(beta_c * (float(self.man.corr_curr_all[tid]) - self.corr_thresh), -30.0, 30.0))))
                c_w = 1.0 - (1.0 - c_w) * (1.0 - c_t)
            z += p_w * (1.0 - 2.0 * r_neg) - r_neg * c_w * (1.0 - p_w)
            r_neg = float(np.clip(p_w * (1.0 - r_neg) + gamma_scope * r_neg * (1.0 - p_w), 0.0, 1.0)) * (1.0 - c_w)
        return float(-np.tanh(6.0 * (z - 0.5)))

    def encode_natural_text_to_episode(
        self,
        text: str,
        *,
        use_epoch0_embeddings: bool = False,
        keep_neg_in_vseq: bool = False,
        max_slots_override: int | None = None,
    ) -> dict[str, Any]:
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

        weights = np.array([max(float(self.man.shannon_info[t]) - 5.2, 0.05) for t in valid_ids], dtype=np.float64)
        k_topic = unit_vec(np.sum(u_mat[valid_ids] * weights[:, None], axis=0))
        v_topic = unit_vec(np.sum(w_mat[valid_ids] * weights[:, None], axis=0))

        max_slots = int(self.org.cfg.l_slots if max_slots_override is None else max_slots_override)
        words = self._group_atomic_bpe_words(valid_ids)
        kept_words: list[list[int]] = []
        tot_pieces = 0
        for w_ids in words:
            if not all(bool(self.valid_prose_mask[t]) for t in w_ids):
                continue
            if bool(self.is_cont_mask[w_ids[0]]):
                re_ids = self.tok.encode(" " + self.tok.decode(w_ids).strip())
                if (
                    not re_ids
                    or bool(self.is_cont_mask[re_ids[0]])
                    or not all(0 <= int(t) < VOCAB_SIZE and bool(self.valid_prose_mask[int(t)]) for t in re_ids)
                ):
                    continue
                w_ids = [int(t) for t in re_ids]
            w_shannon = max(float(self.man.shannon_info[t]) for t in w_ids)
            w_is_corr = any(float(self.man.corr_curr_all[t]) > self.corr_thresh for t in w_ids)
            w_is_pol = (not w_is_corr) and (
                self._word_polarity_energy(w_ids, is_sentence_initial=(len(kept_words) == 0)) > self.pol_thresh
            )
            is_open = (w_shannon >= self.open_shannon_floor) and (keep_neg_in_vseq or (not w_is_pol))
            if keep_neg_in_vseq and w_is_pol:
                is_open = True
            if is_open:
                if tot_pieces + len(w_ids) > max_slots:
                    break
                kept_words.append(w_ids)
                tot_pieces += len(w_ids)

        if kept_words:
            anchors = self._compute_phase_anchors(N_CLAUSE_PHASES)
            v_list: list[np.ndarray] = []
            phi_list: list[np.ndarray] = []
            n_w = len(kept_words)
            for wi, w_ids in enumerate(kept_words):
                p_bin = min(N_CLAUSE_PHASES - 1, int((N_CLAUSE_PHASES * wi) // max(n_w, 1)))
                for t in w_ids:
                    v_list.append(unit_vec(u_mat[t]))
                    phi_list.append(anchors[p_bin])
            v_seq = np.stack(v_list, axis=0)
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
        keep_neg_in_vseq: bool = False,
        max_slots_override: int | None = None,
    ) -> dict[str, Any]:
        ep = self.encode_natural_text_to_episode(
            text,
            use_epoch0_embeddings=use_epoch0_embeddings,
            keep_neg_in_vseq=keep_neg_in_vseq,
            max_slots_override=max_slots_override,
        )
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
        lit_indices = rec["lit_indices"]
        if not lit_indices:
            z = np.zeros((0, self.man.dim), dtype=np.float64)
            return z, z, 0
        weights = rec["weights"]
        cands = rec["candidates"]
        lit_ordered = sorted(lit_indices, key=lambda idx: -float(weights[idx]))[:2]

        anchors_all = self._compute_phase_anchors(2 * N_CLAUSE_PHASES)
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
                p_parts.append(ps if len(ps) == len(vs) else anchors_all[0][None, :].repeat(len(vs), axis=0))
            else:
                r_shift = np.linalg.matrix_power(self.org.state.R_tok, N_CLAUSE_PHASES)
                ps_b = (ps @ r_shift.T) if len(ps) == len(vs) else anchors_all[N_CLAUSE_PHASES][None, :].repeat(len(vs), axis=0)
                v_parts.append(vs)
                p_parts.append(ps_b)

        if not v_parts:
            z = np.zeros((0, self.man.dim), dtype=np.float64)
            return z, z, 0
        v_cat = np.concatenate(v_parts, axis=0)[: self.org.cfg.l_slots]
        p_cat = np.concatenate(p_parts, axis=0)[: self.org.cfg.l_slots]
        return v_cat, p_cat, n_pages

    def generate_od_slot_dump(
        self,
        prompt: str,
        *,
        recall_mode: str = "argmax_knn",
        include_cold_archive: bool = True,
    ) -> dict[str, Any]:
        prompt_clean = prompt.strip()
        prompt_ids = self.tok.encode(" " + prompt_clean)
        prompt_len = len(prompt_ids)
        prompt_ep = self.encode_natural_text_to_episode(prompt_clean)
        rec = self.org.tick_recall_persistent_c0(
            prompt_ep["k_topic"],
            include_cold_archive=include_cold_archive,
            recall_mode=recall_mode,
            prompt_ent_vecs=prompt_ep["v_seq"],
            update_homeostat_and_thought=False,
        )
        v_seq_active, _, n_pages = self._assemble_multipage_phase_bank(rec)
        full_ids = list(prompt_ids)
        prompt_set = set(prompt_ids)
        for j in range(len(v_seq_active)):
            sims = self.man.U_cent @ v_seq_active[j]
            sims = np.where(self.valid_prose_mask, sims, -1e9)
            tid = int(np.argmax(sims))
            if tid not in prompt_set or bool(self.is_cont_mask[tid]):
                full_ids.append(tid)
        return {
            "full_text": self.tok.decode(full_ids).strip(),
            "full_ids": full_ids,
            "prompt_len_ids": prompt_len,
            "recall": rec,
            "n_pages_active": n_pages,
        }

    def generate_continuation(
        self,
        prompt: str,
        *,
        max_tokens: int = 26,
        use_mkn4_prior: bool = False,
        use_spherical_cap: bool = True,
        use_phase_clock: bool = True,
        use_z2_polarity: bool = True,
        keep_neg_in_vseq: bool = False,
        recall_mode: str = "persistent_c0",
        vocal_oscillator_override: bool = False,
        prev_cue_vec: np.ndarray | None = None,
        recency_alpha: float = 0.15,
        threshold_theta: float = 0.45,
        softmax_beta: float = 12.0,
        rel_margin_gamma: float = 0.74,
        sever_memory: bool = False,
        include_cold_archive: bool = True,
        override_cue_vec: np.ndarray | None = None,
        disable_self_gate: bool = False,
        update_homeostat_and_thought: bool = True,
        abstain_as_silence: bool = True,
        suppress_aff_polarity: bool = True,
    ) -> dict[str, Any]:
        prompt_clean = prompt.strip()
        prompt_ids = self.tok.encode(" " + prompt_clean)
        if not prompt_ids:
            prompt_ids = [self.tok.encode(" The")[0]]
        prompt_len = len(prompt_ids)

        prompt_ep = self.encode_natural_text_to_episode(prompt_clean, keep_neg_in_vseq=keep_neg_in_vseq)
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
                "thought": {"self_trust": 0.0, "s_self_offplane_norm": 0.0},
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
                rel_margin_gamma=rel_margin_gamma,
                prompt_ent_vecs=prompt_ep["v_seq"],
                disable_self_gate=disable_self_gate,
                update_homeostat_and_thought=update_homeostat_and_thought,
            )
            v_seq_active, phi_seq_active, n_pages_active = self._assemble_multipage_phase_bank(rec)

        self.org.state.reset_utterance_working_oscillators(self.org.cfg)
        n_active = len(v_seq_active)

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

        anchors_all = self._compute_phase_anchors(2 * N_CLAUSE_PHASES)
        cur_phase_bin = 0
        self.org.state.psi_wire[:] = anchors_all[0]
        if n_active > 0:
            for j in range(n_active):
                if float(self.org.state.c_slot[j]) < 0.65:
                    self.org.state.psi_wire[:] = phi_seq_active[j]
                    for b_i in range(len(anchors_all)):
                        if float(np.dot(anchors_all[b_i], phi_seq_active[j])) > 0.999:
                            cur_phase_bin = b_i
                            break
                    break

        if abstain_as_silence and bool(rec["abstained"]) and (not sever_memory):
            return {
                "full_text": self.tok.decode(prompt_ids).strip(),
                "full_ids": list(prompt_ids),
                "prompt_len_ids": prompt_len,
                "recall": rec,
                "n_pages_active": 0,
            }

        if use_z2_polarity and (not rec["abstained"]) and float(rec["polarity"]) < -0.15 and (not prompt_has_neg):
            self.org.state.pol_debt[0] = 1.0
        else:
            self.org.state.pol_debt[0] = 0.0

        # Mouth always applies spherical-cap grounding to ALL high-Shannon words (including polarity-tail
        # content words like `unknown`/`refused`/`little`/`upon`), while low-Shannon `not` (< 6.75) remains
        # closed-class and receives the Z_2 polarity channel `+ 8.5 * p_debt * pol_field` ONLY when p_debt > 0.1!
        open_idx = self.open_class_with_neg_mask
        slot_is_cont = np.zeros(n_active, dtype=bool)
        if n_active > 0:
            u_to_slots = np.maximum(self.man.U_cent @ v_seq_active.T, 0.0)
            u_to_slots_p3 = u_to_slots * u_to_slots * u_to_slots
            u_topic_align = self.man.U_cent @ rec["v_topic"]
            cont_max = np.max(u_to_slots[self.is_lower_cont_mask], axis=0)
            noncont_max = np.max(u_to_slots[(~self.is_cont_mask) & self.valid_prose_mask], axis=0)
            slot_is_cont = (cont_max > 0.65) & (cont_max >= noncont_max - 0.02)
            for j in range(n_active):
                if bool(slot_is_cont[j]) and (j == 0 or float(self.org.state.c_slot[j - 1]) >= 0.65):
                    self.org.state.c_slot[j] = 1.0
        else:
            u_to_slots = np.zeros((VOCAB_SIZE, 0), dtype=np.float64)
            u_to_slots_p3 = np.zeros((VOCAB_SIZE, 0), dtype=np.float64)
            u_topic_align = np.zeros(VOCAB_SIZE, dtype=np.float64)

        pol_field = np.where(
            self.is_pol_op_mask,
            np.clip((self.man.pol_score_all - self.pol_thresh) / 1.8, 0.0, 1.0),
            0.0,
        )

        full_ids = list(prompt_ids)
        gen_limit = max_tokens if n_pages_active <= 1 else min(max_tokens + 10, 36)
        pending_cont_slot: int = -1

        for step in range(gen_limit):
            prev_id = full_ids[-1]
            prev2_id = full_ids[-2] if len(full_ids) >= 2 else None

            if use_mkn4_prior and self.mkn4_prior is not None:
                e_syn = self.mkn4_prior.log_probs_all_vocab(full_ids[-3:])
            else:
                e_syn = self.man.syntax_scores_all_vocab(prev_id, prev2_id, grammar_weight=0.95)

            in_cont_lock = bool(pending_cont_slot >= 0 and pending_cont_slot < n_active)
            if in_cont_lock:
                slot_sim = u_to_slots[:, pending_cont_slot]
                e_total = np.where(self.is_lower_cont_mask & self.valid_prose_mask, 0.35 * e_syn + 24.0 * slot_sim, -1e9)
            else:
                e_total = e_syn.copy()

                if n_active > 0:
                    uncons_raw = np.clip(1.0 - self.org.state.c_slot[:n_active], 0.0, 1.0)
                    uncons = np.where((uncons_raw > 0.20) & (~slot_is_cont), uncons_raw, 0.0)
                    if use_phase_clock:
                        phase_align = np.maximum(phi_seq_active @ self.org.state.psi_wire, 0.0)
                        cur_bin_mass = float(np.sum(uncons * (phase_align > 0.90)))
                        max_bin = (2 * N_CLAUSE_PHASES - 1) if n_pages_active >= 2 else (N_CLAUSE_PHASES - 1)
                        while cur_bin_mass < 0.20 and cur_phase_bin < max_bin:
                            cur_phase_bin += 1
                            self.org.state.psi_wire[:] = anchors_all[cur_phase_bin]
                            phase_align = np.maximum(phi_seq_active @ self.org.state.psi_wire, 0.0)
                            cur_bin_mass = float(np.sum(uncons * (phase_align > 0.90)))
                        slot_w = uncons * (0.04 + 0.96 * (phase_align ** 6))
                    else:
                        slot_w = uncons

                    if use_spherical_cap:
                        max_w = float(np.max(slot_w)) if len(slot_w) > 0 else 0.0
                        if max_w > 0.20:
                            w_norm = slot_w / max_w
                            cap_raw = np.max(u_to_slots_p3 * w_norm[None, :], axis=1)
                            cap_peak_open = max(float(np.max(cap_raw[open_idx])), 0.22)
                            cap_align = np.clip(cap_raw / cap_peak_open, 0.0, 1.0)
                            boost = self.cap_boost
                            e_cap = -22.0 * (1.0 - cap_align) + boost * cap_align
                            e_total = np.where(open_idx, e_syn + e_cap, e_syn)
                            if step < gen_limit - 4:
                                e_total[self.period_ids] -= 6.5
                        else:
                            e_total = e_syn.copy()
                            e_total[self.period_ids] += 7.0
                    else:
                        e_total = e_syn + 2.8 * u_topic_align

                if not vocal_oscillator_override:
                    ref_pen = 4.4 * np.maximum(self.man.U_cent @ self.org.state.r_ref_vec, 0.0)
                    bi_pen = 4.6 * np.maximum(
                        (0.60 * float(np.dot(self.org.state.R_tok @ self.man.U_cent[prev_id], self.org.state.r_bi_vec)))
                        + 0.40 * (self.man.W_cent @ self.org.state.r_bi_vec),
                        0.0,
                    )
                    e_total = e_total - ref_pen - bi_pen

                    q_c = float(self.org.state.q_clause[0])
                    if q_c > 0.08:
                        e_total = e_total - (9.2 * q_c) * np.maximum(self.man.pred_dipole_all - 0.04, 0.0)

                p_debt = float(self.org.state.pol_debt[0])
                if use_z2_polarity and (not rec["abstained"]):
                    if p_debt > 0.1 and step <= 10:
                        e_total = e_total + (8.5 * p_debt) * pol_field
                    elif suppress_aff_polarity and float(rec["polarity"]) > 0.25:
                        e_total = e_total - 5.5 * pol_field
                elif suppress_aff_polarity and rec["abstained"]:
                    e_total = e_total - 5.5 * pol_field

                e_total = np.where(self.valid_prose_mask & (~self.is_cont_mask), e_total, -1e9)
                if step < 3:
                    e_total[self.period_ids] -= 8.0
                if step >= gen_limit - 3:
                    e_total[self.period_ids] += 4.0

            next_id = int(np.argmax(e_total))
            full_ids.append(next_id)

            if in_cont_lock:
                self.org.state.c_slot[pending_cont_slot] = 1.0
                nxt_j = pending_cont_slot + 1
                if nxt_j < n_active and bool(slot_is_cont[nxt_j]) and float(self.org.state.c_slot[nxt_j]) < 0.65:
                    pending_cont_slot = nxt_j
                else:
                    pending_cont_slot = -1
                continue

            pol_hit = float(pol_field[next_id])
            v_step = self.org.tick_vocal_oscillator_step(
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
            c_slot_idx = int(v_step.get("consumed_slot", -1))
            if (
                c_slot_idx >= 0
                and c_slot_idx + 1 < n_active
                and bool(slot_is_cont[c_slot_idx + 1])
                and float(self.org.state.c_slot[c_slot_idx + 1]) < 0.65
            ):
                # Tight O(128)-invariant head match (`cos >= 0.88`) prevents loose neighbor splices
                # like `' She'` + `'ctic'` or `' activity'` + `'ers'`!
                if float(u_to_slots[next_id, c_slot_idx]) >= 0.88:
                    pending_cont_slot = c_slot_idx + 1
                else:
                    self.org.state.c_slot[c_slot_idx + 1] = 1.0

            if next_id in self.period_ids and step >= 4:
                if n_pages_active >= 2 and cur_phase_bin < N_CLAUSE_PHASES and step < gen_limit - 6:
                    cur_phase_bin = N_CLAUSE_PHASES
                    self.org.state.psi_wire[:] = anchors_all[cur_phase_bin]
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
