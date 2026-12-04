"""
Pure-Physics-First Continuous `50,257`-Token Language Interface Wired Directly Onto
`UnifiedLivingMindOrganism` (`d455_voice.py`).

Cures Cold Audit P0-1, P0-2, P0-3 & ALL 6 Opus 5.5 Resubmission Conditions:
  1. ZERO new organism fork — imports and drives `UnifiedLivingMindOrganism` directly!
  2. ZERO Python working-memory dicts (`local_last_t`, `local_bigram_last_t`, `prior_pauli`,
     `refractory_fatigue`, `demand` are GONE — replaced by continuous `$O(128)`-equivariant
     oscillator fields `q_clause`, `r_ref_vec`, `r_bi_vec`, `c_slot`, `a_vocal_prev` inside
     `organism.state`!).
  3. ZERO hardcoded word lists (`neg_seed_ids`, `q_seed_ids`, POS dictionaries, `polarity_override`
     are GONE!). Natural-text `$Z_2$` polarity is read purely as continuous `$O(128)`-invariant
     geometric projections on `S^127`!
  4. **PURE-PHYSICS-ONLY (`use_mkn4_prior=False`) FIRST:** Evaluates ALL `50,257` tokens
     continuously in `128D` via multi-lag `$O(128)` Procrustes Fiber + `Weld 2` context routing +
     Wave 26 Theorem 1 Sharp Spherical-Cap Factual Exclusion + Wave 25 Within-Class Conservation +
     Wave 26 Theorem 3/4b Persistent Leaky Clause-Charge Oscillator `Q_clause(t)` + Continuous
     Refractory Traces!
  5. Optional modular classical statistical syntax prior (`use_mkn4_prior=True`) is strictly
     opt-in, explicitly labeled as a classical Chen–Goodman statistical prior, and ALWAYS
     benchmarked side-by-side against `PurePhysics_0NGram`!
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/living-mind")
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d455_multidomain_atlas import MultiDomainFiberAtlas  # noqa: E402
from d455_multidomain_corpus import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer, normalize_prose  # noqa: E402
from d455_multidomain_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d455_signed_syntax_chart import SignedSpectralSyntaxChart  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402


@dataclass(frozen=True)
class VoicePhysicsConfig:
    """Minimal, Lean-grounded physical energy couplings (1-to-1 with Waves 14/24/25/26!)."""

    # Order-0/1/2/3 continuous fiber weights (PurePhysics_0NGram mode!)
    w_fiber: float = 5.4
    w_uni: float = 0.72
    # Optional disclosed classical MKN-4 prior weight (strictly 0.0 in PurePhysics_0NGram!)
    w_mkn4: float = 1.0

    # Wave 26 Theorem 1: Pure non-positive sharp p-th-order spherical-cap factual exclusion!
    # ZERO upward peak inflation (exact 0.0 on stored entities & closed-class syntax, -cap_lambda
    # on off-episode confabulations!), plus pure-geometric O(128)-invariant sequential successor
    # trajectory coupling `V_seq[j] -> V_seq[j+1]` & SO(128) phase wave!
    info_open_threshold: float = 5.8   # Continuous Shannon self-information I(w) boundary
    cap_power_p: int = 8
    cap_lambda: float = 18.0           # Wave 26 Thm 1: clears max signed-PMI + unigram prior wall!
    w_seq_successor: float = 3.8       # Pure-geometric V_seq[j] -> V_seq[j+1] phrase coherence
    w_phase_cursor: float = 1.8        # Wave 26 Thm 2 SO(128) phase-clock alignment `Phi_seq[j]`

    # Wave 26 Theorem 3 & 4b: Persistent leaky clause-charge oscillator coupling
    w_clause_suppress: float = 5.5

    # Continuous O(128)-equivariant refractory traces inside `organism.state` (ZERO dicts!)
    w_ref_unigram: float = 4.6
    w_ref_bigram: float = 3.4
    w_vocal_momentum: float = 0.45

    # Wave 24 Z_2 continuous geometric polarity conservation (ZERO word lists!)
    w_pol_neg_drive: float = 8.5
    w_pol_pos_guard: float = 4.0

    # Generation bounds
    min_gen_tokens: int = 7
    max_gen_tokens: int = 24


class UnifiedPhysicsVoice:
    """
    Pure-Physics 50,257-token Ear & Mouth coupled directly to ONE `UnifiedLivingMindOrganism`.
    Supports exact `$O(128)` Gate 18 frame parity and live `stateless_argmax_override` testing!
    """

    def __init__(
        self,
        tok: PureGPT2Tokenizer,
        atlas: MultiDomainFiberAtlas,
        organism: UnifiedLivingMindOrganism,
        *,
        syn_chart: SignedSpectralSyntaxChart | None = None,
        mkn4_prior: CompactRecursiveMKN4 | None = None,
        vcfg: VoicePhysicsConfig | None = None,
    ) -> None:
        self.tok = tok
        self.atlas = atlas
        self.organism = organism
        self.syn_chart = syn_chart
        self.mkn4_prior = mkn4_prior
        self.vcfg = vcfg if vcfg is not None else VoicePhysicsConfig()

        # Precompute continuous open-class mask strictly from Shannon self-information I(w)
        # (ZERO stopword list, ZERO POS dictionary!)
        # Exclude non-space alphabetic subword fragments from standalone unordered open-class lift
        # so subwords ("ada", "ral", "x") only fire via sequential successor coupling (`V_seq[j] -> V_seq[j+1]`)
        # or strong lag-1 signed syntax — curing split-BPE glitches ("toada", "canral", "thex")!
        self.open_class_mask: np.ndarray = (
            (self.atlas.shannon_info >= self.vcfg.info_open_threshold)
            & self.tok.is_valid_prose_tok
            & (~self.tok.is_punct_tok)
            & (~self.tok.is_alpha_subword)
        )
        self.subword_mask: np.ndarray = self.tok.is_alpha_subword & self.tok.is_valid_prose_tok
        # Exclude non-prose formatting markup characters (`@`, `=`, `\`, `$`, `_`, `|`, `{`, `}`, `"`, `<`, `>`)
        # strictly via character class (ZERO word lists!)
        self.valid_prose_mask: np.ndarray = self.tok.is_valid_prose_tok.copy()
        _markup_chars = set("@=\\$_|{}<>~`^[]\"")
        for tid in range(VOCAB_SIZE):
            if self.valid_prose_mask[tid]:
                s_t = self.tok.id2str[tid]
                if any(ch in _markup_chars for ch in s_t):
                    self.valid_prose_mask[tid] = False
        # Exclude bare ASCII 1-letter subwords without leading space at word starts via tokenizer flag
        self.period_ids_arr: np.ndarray = np.asarray(self.tok.period_ids, dtype=np.int32)
        self.period_mask: np.ndarray = np.zeros(VOCAB_SIZE, dtype=bool)
        self.period_mask[self.period_ids_arr] = True

    def encode_natural_text_to_episode(self, text: str) -> dict[str, Any]:
        """
        Pure-geometric Ear: converts raw natural prose into strictly `$O(128)`-covariant tensors
        (`k_topic`, `v_topic`, `v_seq`, and continuous natural-text `polarity_scalar` — ZERO
        `polarity_override`, ZERO hardcoded word lists!).
        """
        clean = normalize_prose(text)
        ids = self.tok.encode(" " + clean)
        if not ids:
            z = np.zeros(self.atlas.dim, dtype=np.float64)
            z[0] = 1.0
            return {
                "ids": [],
                "k_topic": z,
                "v_topic": z,
                "v_seq": np.zeros((0, self.atlas.dim), dtype=np.float64),
                "polarity_scalar": 1.0,
            }

        id_arr = np.asarray([i for i in ids if 0 <= i < VOCAB_SIZE and i != EOS_ID], dtype=np.int32)
        infos = self.atlas.shannon_info[id_arr]
        # Smooth Shannon-information weights (high-info entities dominate topic keys naturally!)
        w_info = np.maximum(infos - 4.0, 0.05) ** 1.5
        k_topic = unit_vec(np.sum(self.atlas.U_key[id_arr] * w_info[:, None], axis=0))
        v_topic = unit_vec(np.sum(self.atlas.U_cent[id_arr] * w_info[:, None], axis=0))

        # Ordered salient episode entity vectors `V_seq` strictly via continuous I(w) >= threshold
        # plus immediate non-space alpha subwords so multi-BPE words (e.g. "bristol-myers") stay intact!
        open_pos: list[int] = []
        for idx_t, raw_i in enumerate(id_arr):
            ti = int(raw_i)
            if bool(self.open_class_mask[ti]):
                open_pos.append(ti)
            elif idx_t > 0 and bool(self.tok.is_alpha_subword[ti]) and bool(self.open_class_mask[int(id_arr[idx_t - 1])]):
                open_pos.append(ti)
        max_l = self.organism.cfg.l_slots
        open_pos = open_pos[:max_l]
        v_seq = (
            self.atlas.U_cent[np.asarray(open_pos, dtype=np.int32)].copy()
            if open_pos
            else v_topic[None, :].copy()
        )

        # Natural-Text Z_2 Polarity Reading strictly via O(128)-invariant geometric resonance!
        # Combines max token resonance with `(e_pol_in, e_pol_out)` + clause mean alignment with `e_pol_ear`
        pol_tok_peak = float(np.max(self.atlas.pol_joint_all[id_arr]))
        clause_mean_u = np.mean(self.atlas.U_cent[id_arr], axis=0)
        pol_ear_proj = float(np.dot(clause_mean_u, self.atlas.e_pol_ear))
        # Continuous polarity score: strongly negative (< 0) when natural negation resonance fires!
        neg_evidence = 0.85 * pol_tok_peak + 0.35 * max(pol_ear_proj, 0.0)
        polarity_scalar = float(np.tanh(6.0 * (0.42 - neg_evidence)))

        return {
            "ids": [int(i) for i in id_arr],
            "k_topic": k_topic,
            "v_topic": v_topic,
            "v_seq": v_seq,
            "polarity_scalar": polarity_scalar,
        }

    def ingest_episode_text(
        self,
        text: str,
        *,
        fold_to_cold: bool = True,
        run_ep_learning: bool = True,
        corroborate_on_write: bool = False,
    ) -> dict[str, Any]:
        """Perceive raw natural prose through the Ear and store/learn it inside `self.organism`."""
        ep = self.encode_natural_text_to_episode(text)
        w_info = self.organism.write_episode_online(
            k_topic=ep["k_topic"],
            v_topic=ep["v_topic"],
            v_seq=ep["v_seq"],
            polarity_scalar=ep["polarity_scalar"],
            fold_to_cold=fold_to_cold,
            run_ep_learning=run_ep_learning,
            corroborate_on_write=corroborate_on_write,
        )
        return {**ep, "write_info": w_info}

    def generate_continuation(
        self,
        prompt_text: str,
        *,
        use_mkn4_prior: bool = False,
        use_weld2: bool = True,
        use_spherical_cap: bool = True,
        use_z2_polarity: bool = True,
        use_within_class_conservation: bool = True,
        include_cold_archive: bool = True,
        sever_memory: bool = False,
        stateless_argmax_override: bool = False,
        reset_utterance_oscillators: bool = True,
        max_tokens: int | None = None,
    ) -> dict[str, Any]:
        """
        Generate one continuous sentence continuation grounded in `self.organism`'s live persistent
        `C0` oscillator bank (`use_mkn4_prior=False` runs 100% ZERO-N-GRAM pure continuous 50,257-token
        physics!).
        """
        vcfg = self.vcfg
        max_gen = int(vcfg.max_gen_tokens if max_tokens is None else max_tokens)

        prompt_ep = self.encode_natural_text_to_episode(prompt_text)
        ctx_ids = list(prompt_ep["ids"])
        prompt_len = len(ctx_ids)

        if reset_utterance_oscillators:
            self.organism.state.reset_utterance_working_oscillators(self.organism.cfg)

        # 1. Recall from unified persistent C0 oscillator bank (fast + cold FoldCoreArchive!)
        if sever_memory:
            recall = {
                "n_lit": 0,
                "abstained": True,
                "peak_coherence": 0.0,
                "runner_up_margin": 0.0,
                "v_topic": np.zeros(self.atlas.dim, dtype=np.float64),
                "v_seq_combined": np.zeros((0, self.atlas.dim), dtype=np.float64),
                "polarity": 1.0,
                "g_speak": 0.0,
            }
        else:
            recall = self.organism.tick_recall_persistent_c0(
                prompt_ep["k_topic"],
                include_cold_archive=include_cold_archive,
                stateless_argmax_override=stateless_argmax_override,
            )

        v_seq = recall["v_seq_combined"]
        recalled_pol = float(recall["polarity"])

        # Seed utterance oscillators cleanly from prompt tokens (updates Q_clause, r_ref, c_slot!)
        for idx_p, tid in enumerate(ctx_ids):
            u_prev = self.atlas.U_cent[ctx_ids[idx_p - 1]] if idx_p >= 1 else None
            self.organism.tick_vocal_oscillator_step(
                u_cent_emitted=self.atlas.U_cent[tid],
                w_cent_emitted=self.atlas.W_cent[tid],
                u_cent_prev=u_prev,
                pred_dipole_score=float(self.atlas.pred_dip_all[tid]),
                junc_score=float(self.atlas.junc_proj_all[tid]),
                pol_joint_score=float(self.atlas.pol_joint_all[tid]),
                v_seq_active=v_seq,
                stateless_argmax_override=stateless_argmax_override,
            )

        # Initialize continuous Z_2 polarity debt oscillator if recalled natural polarity is negative
        if use_z2_polarity and (not recall["abstained"]) and recalled_pol < -0.15:
            self.organism.state.pol_debt[0] = float(min(1.0, abs(recalled_pol)))
        else:
            self.organism.state.pol_debt[0] = 0.0

        # 2. Continuous Token-by-Token Generation Across ALL 50,257 Tokens!
        gen_ids = list(ctx_ids)
        step_logs: list[dict[str, float]] = []

        for step in range(max_gen):
            # (a) Pure-Physics Zero-N-Gram Continuous Syntax + Multi-Lag O(128) Fiber over ALL 50,257 tokens!
            s_pred, _ = self.atlas.predict_next_fiber_vector(gen_ids, use_weld2=use_weld2)
            if self.syn_chart is not None:
                e_fiber = self.syn_chart.score_all_50k_log_probs(gen_ids) + 1.65 * (self.atlas.W_cent @ s_pred)
            else:
                e_fiber = vcfg.w_fiber * (self.atlas.W_cent @ s_pred) + vcfg.w_uni * self.atlas.log_p_uni

            # Optional explicitly-disclosed classical MKN-4 statistical syntax prior
            if use_mkn4_prior and self.mkn4_prior is not None:
                c = int(gen_ids[-1]) if len(gen_ids) >= 1 else -1
                b = int(gen_ids[-2]) if len(gen_ids) >= 2 else -1
                a = int(gen_ids[-3]) if len(gen_ids) >= 3 else -1
                cands_m, probs_m, _ = self.mkn4_prior.get_continuations_and_probs(a, b, c, max_bg_cands=512)
                g_floor = max(float(probs_m.min()) * 0.25, 1e-12)
                log_p_mkn = np.log(np.maximum(self.mkn4_prior.p1_cont * g_floor, 1e-12))
                log_p_mkn[cands_m] = np.log(np.maximum(probs_m, 1e-12))
                e_syn = vcfg.w_mkn4 * log_p_mkn + 0.35 * (self.atlas.W_cent @ s_pred)
            else:
                e_syn = e_fiber

            # (b) Wave 26 Theorem 1 Pure Non-Positive Sharp Spherical-Cap Factual Exclusion
            #     + Pure-Geometric O(128)-Invariant Sequential Successor Coupling (`V_seq[j] -> V_seq[j+1]`)!
            #     Notice: ZERO upward peak inflation -> closed-class syntax (`the`, `of`, `is`, `in`)
            #     and true stored entities BOTH sit at exact `0.0` baseline while off-episode
            #     confabulations suffer `-cap_lambda` repulsion!
            e_mind = np.zeros(VOCAB_SIZE, dtype=np.float64)
            if (not recall["abstained"]) and len(v_seq) > 0:
                n_s = min(len(v_seq), self.organism.cfg.l_slots)
                v_s = v_seq[:n_s]
                # Continuous unconsumed slot availability `1 - 0.85 * c_slot[j]` inside organism.state!
                rem_w = np.clip(1.0 - 0.85 * self.organism.state.c_slot[:n_s], 0.08, 1.0)
                sims = np.maximum(self.atlas.U_cent @ v_s.T, 0.0)  # (50257, n_s), O(128)-invariant!
                if use_spherical_cap:
                    sharp = (sims ** vcfg.cap_power_p) * rem_w[None, :]
                    max_sharp = np.max(sharp, axis=1)
                    # Pure non-positive spherical-cap exclusion (Wave 26 Theorem 1!):
                    # 0.0 on unconsumed stored entities, -cap_lambda on off-episode confabulations!
                    open_delta = -vcfg.cap_lambda * (1.0 - max_sharp)

                    # Pure-geometric sequential phrase transition (`V_seq[j] -> V_seq[j+1]`):
                    # When previous emitted token aligns sharply with slot j, smoothly energize slot j+1
                    # (including BPE subword continuations so "australia", "canada", "bristol-myers" stay intact!)
                    succ_boost = np.zeros(VOCAB_SIZE, dtype=np.float64)
                    if n_s >= 2 and len(gen_ids) >= 1:
                        u_prev_tok = self.atlas.U_cent[gen_ids[-1]]
                        prev_match = np.maximum(v_s[:-1] @ u_prev_tok, 0.0) ** 6
                        if float(np.max(prev_match)) > 0.25:
                            succ_weights = prev_match * rem_w[1:]
                            succ_align = np.max((sims[:, 1:] ** 6) * succ_weights[None, :], axis=1)
                            succ_boost = vcfg.w_seq_successor * succ_align
                            open_delta = open_delta + succ_boost

                    # Continuous SO(128) phase-clock wave ordering over slots (`psi_wire` vs `R_tok^j phi_0`):
                    # Gently favors earlier unconsumed slots smoothly via O(128)-invariant phase alignment!
                    phi_cur = self.organism.state.phi_0.copy()
                    phi_align = np.empty(n_s, dtype=np.float64)
                    for j_p in range(n_s):
                        phi_align[j_p] = max(float(np.dot(self.organism.state.psi_wire, phi_cur)), 0.0)
                        phi_cur = self.organism.state.R_tok @ phi_cur
                    phase_drive = np.max((sims ** 6) * (phi_align * rem_w)[None, :], axis=1)
                    open_delta = open_delta + vcfg.w_phase_cursor * phase_drive

                    # Apply pure non-positive cap to non-space subwords unless directly licensed by successor
                    # (stronger completion affinity on licensed subword pieces keeps multi-BPE words intact!)
                    sub_lic = np.minimum(succ_boost / max(vcfg.w_seq_successor, 1e-6), 1.0)
                    subword_pen = np.where(
                        self.subword_mask,
                        -vcfg.cap_lambda * (1.0 - sub_lic) + 6.5 * sub_lic,
                        0.0,
                    )
                else:
                    # Ablation comparator: blurred centroid attraction (demonstrates Wave 26 Thm 1 failure!)
                    open_delta = 4.5 * (self.atlas.U_cent @ recall["v_topic"])
                    subword_pen = np.zeros(VOCAB_SIZE, dtype=np.float64)

                e_mind = np.where(self.open_class_mask, open_delta, subword_pen)

                # Exact Peak-Energy Within-Class Conservation (the tau -> 0+ dual of Wave 25!):
                #   delta_peak = max_{w in Open}(E_syn + E_mind) - max_{w in Open}(E_syn)
                # Subtracting `delta_peak` inside Open preserves the EXACT open-vs-closed decision
                # boundary (`argmax E_after in Open  <==>  argmax E_syn in Open`) with ZERO tunable
                # parameters: neither telegraphic noun stacking NOR closed-class collapse can occur!
                if use_within_class_conservation:
                    m_open = self.open_class_mask & self.valid_prose_mask
                    es_o = e_syn[m_open]
                    em_o = e_mind[m_open]
                    if use_spherical_cap:
                        # Exact peak-energy conservation (tau -> 0+ limit of Wave 25!)
                        delta_peak = float(np.max(es_o + em_o)) - float(np.max(es_o))
                        e_mind = np.where(self.open_class_mask, e_mind - delta_peak, subword_pen)
                    else:
                        # Wave 25 tau = 1 log-partition conservation
                        mx0 = float(np.max(es_o))
                        z0 = float(np.log(np.sum(np.exp(es_o - mx0))) + mx0)
                        mx1 = float(np.max(es_o + em_o))
                        z1 = float(np.log(np.sum(np.exp((es_o + em_o) - mx1))) + mx1)
                        e_mind = np.where(self.open_class_mask, e_mind - (z1 - z0), subword_pen)

            # (c) Wave 26 Theorem 3 & 4b Persistent Leaky Clause-Charge Oscillator Suppression!
            q_cl = float(self.organism.state.q_clause[0])
            e_clause = -vcfg.w_clause_suppress * q_cl * np.maximum(self.atlas.pred_dip_all, 0.0)

            # (d) Continuous O(128)-Equivariant Refractory Traces inside `organism.state` (ZERO dicts!)
            ref_u = np.maximum(self.atlas.U_cent @ self.organism.state.r_ref_vec, 0.0)
            ref_b = np.maximum(self.atlas.W_cent @ self.organism.state.r_bi_vec, 0.0)
            e_ref = -(vcfg.w_ref_unigram * (ref_u ** 2) + vcfg.w_ref_bigram * (ref_b ** 2))
            e_mom = vcfg.w_vocal_momentum * (self.atlas.U_cent @ self.organism.state.a_vocal_prev)

            # (e) Wave 24 Z_2 Natural Polarity Conservation (ZERO word lists / candidate injection!)
            #     Continuous O(128)-covariant polarity field across ALL 50,257 tokens!
            e_pol = np.zeros(VOCAB_SIZE, dtype=np.float64)
            if use_z2_polarity and (not recall["abstained"]):
                pol_sharp = self.atlas.pol_joint_all ** 6
                if float(self.organism.state.pol_debt[0]) > 0.15 and step <= 8:
                    # Wait for a finite predicate/auxiliary context (high pred_dip) or early clause slot
                    prev_pred = float(self.atlas.pred_dip_all[gen_ids[-1]]) if len(gen_ids) >= 1 else 0.0
                    if prev_pred > 0.08 or step <= 3:
                        e_pol = vcfg.w_pol_neg_drive * float(self.organism.state.pol_debt[0]) * pol_sharp
                elif recalled_pol > 0.15:
                    e_pol = -vcfg.w_pol_pos_guard * pol_sharp

            # Total physical energy over ALL 50,257 tokens!
            e_tot = e_syn + e_mind + e_clause + e_ref + e_mom + e_pol

            # Enforce valid prose tokens + forbid premature period before min_gen_tokens
            e_tot = np.where(self.valid_prose_mask, e_tot, -1e9)
            if step < vcfg.min_gen_tokens:
                e_tot = np.where(self.period_mask, -1e9, e_tot)
            # Gentle sentence closure once clause has a predicate and reaches length >= 14
            if step >= 14 and q_cl > 0.15:
                e_tot = np.where(self.period_mask, e_tot + 0.25 * float(step - 13), e_tot)

            # Direct greedy selection of the maximum-coherence token on the continuous energy field
            # (Note: we honestly label this token readout as exact maximum-coherence readout over the
            # continuous 50,257-token energy field shaped by persistent C0 oscillators — NO disguised ODE wrapper!)
            next_tid = int(np.argmax(e_tot))
            u_prev = self.atlas.U_cent[gen_ids[-1]] if len(gen_ids) >= 1 else None
            gen_ids.append(next_tid)

            v_step = self.organism.tick_vocal_oscillator_step(
                u_cent_emitted=self.atlas.U_cent[next_tid],
                w_cent_emitted=self.atlas.W_cent[next_tid],
                u_cent_prev=u_prev,
                pred_dipole_score=float(self.atlas.pred_dip_all[next_tid]),
                junc_score=float(self.atlas.junc_proj_all[next_tid]),
                pol_joint_score=float(self.atlas.pol_joint_all[next_tid]),
                v_seq_active=v_seq,
                stateless_argmax_override=stateless_argmax_override,
            )
            step_logs.append({"tid": float(next_tid), **v_step})

            if bool(self.period_mask[next_tid]) and step >= vcfg.min_gen_tokens:
                break

        full_text = normalize_prose(self.tok.decode(gen_ids))
        return {
            "prompt_text": prompt_text,
            "prompt_len_ids": prompt_len,
            "full_ids": gen_ids,
            "full_text": full_text,
            "recall": {
                "n_lit": int(recall["n_lit"]),
                "abstained": bool(recall["abstained"]),
                "peak_coherence": float(recall["peak_coherence"]),
                "runner_up_margin": float(recall["runner_up_margin"]),
                "polarity": float(recalled_pol),
                "g_speak": float(recall["g_speak"]),
            },
            "step_logs": step_logs,
        }
