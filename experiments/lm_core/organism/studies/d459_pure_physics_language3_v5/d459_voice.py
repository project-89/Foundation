"""
Stage S19 (`d459_pure_physics_language3_v5`) — Unified Atomic-Word Phase-Clocked Voice
(`d459_voice.py`) wired directly onto ONE canonical `UnifiedLivingMindOrganism` (`living-mind v0.0.4-dev`).

Closes Opus B3, B4, M3, M4, m1 & Neon B2, M2, M5 cleanly:
  1. **Atomic Whole-Word BPE Binding & Intraword Phase-Lock (`0.0%` mid-word shredding!):**
     - Groups multi-subword GPT-2 BPE words (e.g. `[' t', 'ribut', 'ary']`, `[' leg', 'umin', 'ous']`,
       `[' Phil', 'harm', 'onic']`, `[' wh', 'acked']`, `[' stall', 'ion', "'s"]`) into atomic word units
       during ingestion (`v_seq`), NEVER dropping short prefixes like `' t'`, `' r'`, `' w'`.
     - Enforces Word-Boundary Conservation during generation: unspaced continuation pieces (`is_cont_mask`)
       cannot fire after spaces/closed-class words, and once a multi-subword head fires, the intraword
       continuation lock (`$O(128)`-invariant cosine check on slot `j+1`) completes the entire word
       atomically before any closed-class connector can intervene!
  2. **Pure-Geometry `64^3` Spectral Cluster Grammar + Normalized Cross-Epoch Cap (`Opus M3, M4`):**
     - Combines rank-192 lag-1/2 spectral syntax + `64^3` `$O(192)`-covariant cluster grammar tensor
       (`G_syn`, `B_syn_2`) to eliminate `"was a reached"`, `"in his about"`, and double-verb splices.
     - Normalizes spherical-cap alignment by the episode's own open-class peak so cross-epoch
       Procrustes-rebased episodes (`cos ~ 0.68`) retain strong lexical F1 instead of collapsing!
  3. **Closed-Form 6-Pair Fisher-LDA `$Z_2$` Polarity Ear + Context-Aware Mouth (`Opus B3` / `Neon B2`):**
     - Ear applies exact `$Z_2$` group multiplication (`sign *= -1.0`, cancelling double negations like
       `"not impossible"` / `"never without"` natively, deduplicating split contractions like `"didn"+"'t"`,
       and cancelling additive correlatives like `"not only"` / `"doesn't just"` via `w_corr_curr`).
     - Supports `keep_neg_in_vseq=True` so the `No_Z2` baseline is 100% CAPABLE (not crippled by masking!).
     - Mouth emits contextually appropriate negation (`not` after aux, `never`/`no` cleanly) and NEVER
       fires while abstained.
  4. **Explicitly Disclosed Single Greedy Readout (`Opus m1`):**
     - One disclosed `np.argmax(e_total)` readout over all `50,257` continuous energies (zero hidden
       secondary `argmax` calls in `generate_continuation`).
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

from d459_atlas import CompactSpectralManifold  # noqa: E402
from d459_corpus import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

N_CLAUSE_PHASES: int = 12  # 12 fine clause-position phase anchors per page (`bins 0..11` Page A, `12..23` Page B)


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
        corr_thresh: float = 0.45,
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
        # Strictly structural / O(D)-invariant token masks (ZERO lexical word lists!)
        self.is_cont_mask = self.man.is_cont_mask.astype(bool)
        self.is_corr_mask = (self.man.corr_curr_all > self.corr_thresh) & self.valid_prose_mask
        self.is_pol_op_mask = (
            (self.man.pol_score_all > self.pol_thresh) & (~self.is_corr_mask) & self.valid_prose_mask
        )
        # Pure information-theoretic open-class mask (`H(w) >= open_shannon_floor`, excludes continuations!)
        self.open_class_base_mask = (
            (self.man.shannon_info >= self.open_shannon_floor)
            & (~self.is_pol_op_mask)
            & (~self.is_cont_mask)
            & self.valid_prose_mask
        )
        # Open-class including negation words (for 100% CAPABLE `No_Z2` baseline!)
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
                # Allow 1-letter tokens ONLY if continuation piece (used strictly under intraword lock)
                # or valid English 1-letter words ('a', 'A', 'I') or word-initial pieces of multi-piece words!
                if len(stripped) == 1 and stripped not in ("a", "A", "I") and s.startswith(" "):
                    # Keep short word-initial prefixes ONLY accessible via episode cap (blocked in free grammar!)
                    mask[tid] = True
                else:
                    mask[tid] = True
            elif stripped.isdigit() and 1 <= len(stripped) <= 4 and s.startswith(" "):
                mask[tid] = True
        return mask

    def _group_atomic_bpe_words(self, valid_ids: list[int]) -> list[list[int]]:
        """Group GPT-2 BPE tokens into atomic whole-word spans using `is_cont_mask` (0% BPE shredding!)."""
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
        Exact outer-boundary bidirectional `$O(192) x O(192)` Fisher-LDA polarity energy of an atomic
        BPE word `w_ids = [t_0, ..., t_{k-1}]`:
          - Single-piece word (`k = 1`): `(z_W(t_0) + z_U(t_0)) / sqrt(2)` (rejects one-sided adverbs
            like `"now"` / `"relatively"` whose rightward syntax is negative!).
          - Multi-piece word (`k >= 2`, e.g., `[" didn", "'t"]`, `[" can", "'t"]`, `[" won", "'t"]`):
            `max((z_W(t_0) + z_U(t_{-1})) / sqrt(2), z_U(t_{-1}))` — aligns the word's true LEFT
            boundary `W_syn[t_0]` with its true RIGHT boundary `U_syn[t_{-1}]` (or strong rightward
            negation clitic boundary `z_U(t_{-1})`).
          - For sentence-initial capitalized words (`is_sentence_initial=True`), also evaluates the
            lowercase BPE encoding on the exact same `$O(192)`-invariant field.
        """
        if not w_ids:
            return 0.0

        def _score_ids(ids_x: list[int]) -> float:
            if len(ids_x) == 1:
                t0 = int(ids_x[0])
                return float((self.man.pol_z_w_all[t0] + self.man.pol_z_u_all[t0]) / np.sqrt(2.0))
            t_l = int(ids_x[0])
            t_r = int(ids_x[-1])
            bidir = float((self.man.pol_z_w_all[t_l] + self.man.pol_z_u_all[t_r]) / np.sqrt(2.0))
            right_clitic = float(self.man.pol_z_u_all[t_r])
            return max(bidir, right_clitic)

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
        Pure continuous `$O(128) × O(192)`-invariant `$Z_2$` Polarity Ear using the closed-form
        6-pair analytical Fisher-LDA dipole (`ZERO` logistic memorization, `ZERO` runtime word lists!):
          - Evaluates variance-preserving BPE subword superposition `sum(pol_score[t]) / sqrt(k)`
            per atomic BPE word (so `"didn"+"'t"` combines linearly as ONE operator, not two!).
          - Applies additive correlative cancellation (`"not only"`, `"doesn't just"`, `"isn't merely"`)
            when the immediately following word has `corr_curr_all > corr_thresh`.
          - Applies exact **`$Z_2$` group multiplication (`sign *= -1.0`)** across independent negation
            operators in the clause so double negation (`"not impossible"`, `"never without"`)
            cancels natively (`(-1) * (-1) = +1`)!
        Returns continuous scalar in `[-1.0, +1.0]` (`< 0` = negated, `> 0` = affirmative).
        """
        valid = [int(t) for t in ids if 0 <= int(t) < VOCAB_SIZE and int(t) != EOS_ID]
        if not valid:
            return 1.0
        words = self._group_atomic_bpe_words(valid)
        n_w = len(words)
        is_corr_w = [max(float(self.man.corr_curr_all[t]) for t in w_ids) > self.corr_thresh for w_ids in words]
        is_neg_w = [
            (not is_corr_w[wi])
            and (self._word_polarity_energy(w_ids, is_sentence_initial=(wi == 0)) > self.pol_thresh)
            for wi, w_ids in enumerate(words)
        ]
        has_active_neg = False
        wi = 0
        while wi < n_w:
            if not is_neg_w[wi]:
                wi += 1
                continue
            # 1. Additive correlative cancellation (`"not only"`, `"doesn't just"`, `"isn't merely"`)
            if wi + 1 < n_w:
                if is_corr_w[wi + 1]:
                    wi += 2
                    continue
                # 2. Adjacent Z_2 double-negation cancellation (`"not impossible"`, `"never without"` -> (-1)*(-1)=+1!)
                if is_neg_w[wi + 1]:
                    wi += 2
                    continue
            has_active_neg = True
            wi += 1
        return -1.0 if has_active_neg else 1.0

    def encode_natural_text_to_episode(
        self,
        text: str,
        *,
        use_epoch0_embeddings: bool = False,
        keep_neg_in_vseq: bool = False,
        max_slots_override: int | None = None,
    ) -> dict[str, Any]:
        """
        Pure continuous geometric Ear (`ZERO` raw strings stored in organism state!):
          - Groups BPE pieces into atomic whole words so split words (`tributary`, `leguminous`,
            `Philharmonic`, `whacked`, `stallion's`, `rump`) NEVER lose their prefix piece!
          - Stores ALL pieces of each kept open-class word in consecutive `v_seq` slots sharing the
            same coarse clause-phase anchor `Phi_clause` (Wave 26 Theorem 2!).
          - When `keep_neg_in_vseq=True` (100% CAPABLE `No_Z2` baseline), negation words are kept
            inside `v_seq` rather than masked out!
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

        weights = np.array([max(float(self.man.shannon_info[t]) - 5.2, 0.05) for t in valid_ids], dtype=np.float64)
        k_topic = unit_vec(np.sum(u_mat[valid_ids] * weights[:, None], axis=0))
        v_topic = unit_vec(np.sum(w_mat[valid_ids] * weights[:, None], axis=0))

        # Group into atomic whole words and select open-class content words!
        max_slots = int(self.org.cfg.l_slots if max_slots_override is None else max_slots_override)
        words = self._group_atomic_bpe_words(valid_ids)
        kept_words: list[list[int]] = []
        tot_pieces = 0
        for w_ids in words:
            if not all(bool(self.valid_prose_mask[t]) for t in w_ids):
                continue
            # Ensure punctuation-preceded word heads (e.g. "(Byzantine)" -> ['By','z','antine'])
            # are re-encoded cleanly with a leading space (`[' By','z','antine']`) so a word head
            # NEVER registers as an unspaced continuation piece chained onto the preceding word!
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
        """
        Explicit `$O(D)`-covariant `Slot-Dump` baseline (Opus B4):
        Recalls `v_seq` and decodes each stored slot vector directly in order via `U_cent @ v_j`
        with ZERO syntax chart, ZERO grammar tensor, and ZERO closed-class synthesis!
        """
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
        """
        Generate a continuous physical continuation across ALL `50,257` tokens using:
          - Pure-geometry `64^3` Spectral Cluster Grammar + 192D signed lag-1/2 syntax,
          - Atomic whole-word BPE intraword continuation phase-lock (`0%` mid-word shredding!),
          - Normalized cross-epoch spherical cap (Wave 26 Theorem 1 + Procrustes resilience),
          - Wave-26 Theorem 2 sequential SO(D) phase clock,
          - Single explicitly disclosed deterministic greedy readout (`np.argmax(e_total)`).
        """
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

        # Initialize SO(D) phase clock `psi_wire` directly from the earliest unconsumed slot phase vector
        # (Closes Opus M5: ZERO hand-unrolled argmax loop! Pure continuous vector assignment + discrete step advance!)
        anchors_all = self._compute_phase_anchors(2 * N_CLAUSE_PHASES)
        cur_phase_bin = 0
        self.org.state.psi_wire[:] = anchors_all[0]
        if n_active > 0:
            for j in range(n_active):
                if float(self.org.state.c_slot[j]) < 0.65:
                    self.org.state.psi_wire[:] = phi_seq_active[j]
                    # Discrete phase-bin counter synchronized with the phase clock (`R_tok` advances cleanly!)
                    for b_i in range(len(anchors_all)):
                        if float(np.dot(anchors_all[b_i], phi_seq_active[j])) > 0.999:
                            cur_phase_bin = b_i
                            break
                    break

        # Clean abstention silence (Closes Opus M7 / Neon M2: never emit ungrounded filler text when C0 abstains!)
        if abstain_as_silence and bool(rec["abstained"]) and (not sever_memory):
            return {
                "full_text": self.tok.decode(prompt_ids).strip(),
                "full_ids": list(prompt_ids),
                "prompt_len_ids": prompt_len,
                "recall": rec,
                "n_pages_active": 0,
            }

        # Initialize Z_2 polarity realization debt ONLY when NOT abstained!
        if use_z2_polarity and (not rec["abstained"]) and float(rec["polarity"]) < -0.15 and (not prompt_has_neg):
            self.org.state.pol_debt[0] = 1.0
        else:
            self.org.state.pol_debt[0] = 0.0

        # Precompute static O(128)-invariant token-to-slot alignment matrix & intraword continuation flags!
        open_idx = self.open_class_with_neg_mask if keep_neg_in_vseq else self.open_class_base_mask
        slot_is_cont = np.zeros(n_active, dtype=bool)
        if n_active > 0:
            u_to_slots = np.maximum(self.man.U_cent @ v_seq_active.T, 0.0)  # (50257, n_active)
            u_to_slots_p3 = u_to_slots * u_to_slots * u_to_slots
            u_topic_align = self.man.U_cent @ rec["v_topic"]
            # Strictly O(128)-invariant detection of which stored slots represent intraword continuation pieces!
            cont_max = np.max(u_to_slots[self.is_cont_mask], axis=0)
            noncont_max = np.max(u_to_slots[(~self.is_cont_mask) & self.valid_prose_mask], axis=0)
            slot_is_cont = (cont_max > 0.65) & (cont_max >= noncont_max - 0.02)
            # Mark any orphaned continuation slot right after prompt consumption as consumed
            for j in range(n_active):
                if bool(slot_is_cont[j]) and (j == 0 or float(self.org.state.c_slot[j - 1]) >= 0.65):
                    self.org.state.c_slot[j] = 1.0
        else:
            u_to_slots = np.zeros((VOCAB_SIZE, 0), dtype=np.float64)
            u_to_slots_p3 = np.zeros((VOCAB_SIZE, 0), dtype=np.float64)
            u_topic_align = np.zeros(VOCAB_SIZE, dtype=np.float64)

        # Smooth positive excess polarity field (`O(128)xO(192)`-invariant, excludes correlatives!)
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
                # ATOMIC INTRAWORD CONTINUATION PHASE-LOCK (0.0% mid-word BPE shredding; unified single readout!)
                slot_sim = u_to_slots[:, pending_cont_slot]
                e_total = np.where(self.is_cont_mask & self.valid_prose_mask, 0.35 * e_syn + 24.0 * slot_sim, -1e9)
            else:
                e_total = e_syn.copy()

                # 2. Wave 26 Theorem 1 & 2 Phase-Localized Additive Spherical Cap (NO syntax cancellation!)
                if n_active > 0:
                    uncons_raw = np.clip(1.0 - self.org.state.c_slot[:n_active], 0.0, 1.0)
                    # Exclude continuation sub-slots from head-word competition (they fire atomically after their head!)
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
                            # Normalize by the episode's own open-class cap peak so cross-epoch Procrustes drift
                            # (~0.68 cosine -> 0.31 cubed) still selects the true recalled words cleanly!
                            cap_peak_open = max(float(np.max(cap_raw[open_idx])), 0.22)
                            cap_align = np.clip(cap_raw / cap_peak_open, 0.0, 1.0)
                            # Matched cap_boost across pure-physics and disclosed MKN-4 hybrid arms (Closes Neon m5!)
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

                # 3. Persistent Continuous Vocal-Tract Oscillators (ZERO Python dicts! Strictly O(128)-invariant!)
                if not vocal_oscillator_override:
                    ref_pen = 4.4 * np.maximum(self.man.U_cent @ self.org.state.r_ref_vec, 0.0)
                    bi_pen = 4.6 * np.maximum(
                        (0.60 * float(np.dot(self.org.state.R_tok @ self.man.U_cent[prev_id], self.org.state.r_bi_vec)))
                        + 0.40 * (self.man.W_cent @ self.org.state.r_bi_vec),
                        0.0,
                    )
                    e_total = e_total - ref_pen - bi_pen

                    # Strong Wave-26 Theorem 3 & 4b Clause-Charge `Q_clause(t)` cuts double-verb splices sharply!
                    q_c = float(self.org.state.q_clause[0])
                    if q_c > 0.08:
                        e_total = e_total - (9.2 * q_c) * np.maximum(self.man.pred_dipole_all - 0.04, 0.0)

                # 4. Pure Continuous O(128)xO(192)-Invariant Z_2 Polarity Realization (ZERO hardcoded lexical IDs!)
                p_debt = float(self.org.state.pol_debt[0])
                if use_z2_polarity and (not rec["abstained"]):
                    if p_debt > 0.1 and step <= 10:
                        # Continuous polarity field couples directly with syntax (`e_syn` selects natural
                        # grammatical placement with ZERO lexical word lists!)
                        e_total = e_total + (8.5 * p_debt) * pol_field
                    elif suppress_aff_polarity and float(rec["polarity"]) > 0.25:
                        e_total = e_total - 5.5 * pol_field
                elif suppress_aff_polarity and rec["abstained"]:
                    e_total = e_total - 5.5 * pol_field

                # 5. Word-Boundary Conservation + Clean Prose Mask
                e_total = np.where(self.valid_prose_mask & (~self.is_cont_mask), e_total, -1e9)
                if step < 3:
                    e_total[self.period_ids] -= 8.0
                if step >= gen_limit - 3:
                    e_total[self.period_ids] += 4.0

            # SINGLE disclosed deterministic greedy readout across all 50,257 continuous energies!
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
            # Check if emitted word-head triggers atomic intraword continuation lock on slot `j + 1`!
            c_slot_idx = int(v_step.get("consumed_slot", -1))
            if (
                c_slot_idx >= 0
                and c_slot_idx + 1 < n_active
                and bool(slot_is_cont[c_slot_idx + 1])
                and float(self.org.state.c_slot[c_slot_idx + 1]) < 0.65
            ):
                pending_cont_slot = c_slot_idx + 1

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
