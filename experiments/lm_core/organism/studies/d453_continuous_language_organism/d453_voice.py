"""
Pure-Physics Zero-Harness `50,257`-Token Continuous Language Voice (`d453_voice.py`)
Coupled Live to Unified `128D` `LivingMindS14Body` + `SO(128)` Wire + `FoldCoreArchive v0.2.2`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO neural networks, ZERO backpropagation, ZERO templates, ZERO `scipy`, ZERO `pickle`!
  - ZERO `ClauseChargeGauge` boolean grammar if-rules!
  - ZERO hand-coded English POS word lists (`is_det`, `is_prep`, `is_fin_verb`, `is_fin_aux`,
    `is_bad_end`, `clean_discourse_starters`, `no_bpe_glue_after_ids`, `is_neg` — NONE used
    anywhere in generation; retained solely in `compute_independent_prose_metrics` as an external auditor!)
  - ZERO discrete beam search (`beam_width = 5` eliminated -> strictly 1-step causal physical
    `C0` Stuart–Landau vocal-tract oscillator competition via `LivingMindS14Body`!)
  - ZERO separate `generate_question()` decoder (ONE unified physical vocal tract for BOTH
    assertions and interrogatives!)
  - Unifies:
      1. Exact `119M`-token WikiText-103 recursive Chen & Goodman (1999) `MKN-4` acoustic/syntax prior
      2. `128D` Directed Coherence Capital (`U_out, W_in, U_cent, W_cent`) + `$O(128)$` Procrustes
         syntax fiber + `Weld 2` Dynamic Context-Conditioned `$O(128)$` Subspace Routing
      3. Pure-geometric centered `W_cent` local syntactic hyperplane `gamma_syn(w|h) = <W_cent[w], s_slot(h)>`
      4. Live `SO(128)` `MetriplecticGaugeWireS14` true-time phase-clock `z_clause = R_tok @ z_clause`
         reading unfolded `Phi_seq` (`K_page[1..21]`) and `V_seq` (`V_page[1..21]`) — ZERO integers!
      5. Wave 25 Exact Within-Class Syntax-Marginal Conservation (`- log Z_open(beta)`) partitioned
         purely by Shannon self-information `I(w) = -log P_train(w)`
      6. Wave 24 SPD Mahalanobis contextual sense disambiguation (`E_spd`)
      7. Pure-geometric `$O(128)`-covariant `$Z_2$` polarity (`(U_out · e_pol * W_in · e_pol_in)^12`)
      8. Continuous exponential Pauli refractory field + `MKN-4` boundary-probability clause closure
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

from d453_body import (  # noqa: E402
    LivingMindS14Body,
    MetriplecticGaugeWireS14,
    PureGeometricFoldCoreDock,
    S14BodyConfig,
    _unit_vec,
)
from d453_fiber_atlas import CoherenceFiberAtlas50K  # noqa: E402
from d453_mkn4_cache import CompactRecursiveMKN4  # noqa: E402
from d453_weld2_router import DynamicContextO128Router  # noqa: E402
from d453_wt103_data import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer  # noqa: E402


@dataclass(frozen=True)
class VoiceConfig:
    max_sent_toks: int = 24
    grace_close_toks: int = 4
    # Core pure-physics PoE couplings (Module 31 + Wave 14 + Wave 24 + Wave 25)
    w_mkn4: float = 1.00
    w_fiber_o128: float = 1.50
    w_weld2_dyn: float = 1.80
    w_base_discourse: float = 1.60
    w_mind_topic: float = 2.40
    w_mind_role_peak: float = 6.20
    w_seq_contig: float = 5.80
    role_sharpness_p: float = 8.0
    w_spd_sense: float = 2.20
    # Smooth C^infinity boilerplate saturation center on open-class MKN-4 log-probs
    boilerplate_cap_c: float = 1.45
    # Pure-geometric Z_2 polarity couplings (joint (U_out * W_in)^12)
    pol_suppress_strength: float = 12.0
    pol_boost_strength: float = 11.5
    # Continuous exponential Pauli refractory decay
    pauli_alpha: float = 6.5
    pauli_tau: float = 14.0
    # Physical ablation switches
    enable_spd_sense: bool = True
    enable_z2_polarity: bool = True
    enable_o128_fiber: bool = True
    enable_weld2_routing: bool = True
    enable_so128_phase_clock: bool = True
    enable_contig_chain: bool = True
    enable_wave25_within_class_norm: bool = True


class FiberBundleOrganismVoice50K:
    """
    Pure-Physics Zero-Harness `50K` Fiber-Bundle Continuous Language Voice coupled directly to
    `LivingMindS14Body` (`C0` Stuart–Landau oscillators) + `MetriplecticGaugeWireS14` (`SO(128)`).
    """

    def __init__(
        self,
        tok: PureGPT2Tokenizer,
        mkn4: CompactRecursiveMKN4,
        atlas: CoherenceFiberAtlas50K,
        cfg: VoiceConfig | None = None,
        weld2_router: DynamicContextO128Router | None = None,
    ) -> None:
        self.tok = tok
        self.mkn4 = mkn4
        self.atlas = atlas
        self.cfg = cfg if cfg is not None else VoiceConfig()
        self.weld2_router = weld2_router
        self.period_id: int = tok.space_period_id
        self.bare_period_id: int = tok.bare_period_id
        self.question_id: int = tok.space_question_id
        # Standalone vocal-tract oscillator body used ONLY when `body=None` (Severed/Pure-MKN4 baselines)
        self._fallback_vocal_body = LivingMindS14Body(S14BodyConfig(dim=atlas.dim), seed=45300)

    def _gather_geometric_episode_cands(self, recalled: dict[str, Any] | None, *, k_topic: int = 32) -> np.ndarray:
        """Pure-geometric candidate expansion strictly from unfolded `S^127` vectors (`v_topic`, `V_seq`)."""
        if recalled is None or recalled.get("abstained", True):
            return np.empty(0, dtype=np.int32)
        parts: list[np.ndarray] = []
        v_top = recalled.get("v_topic")
        if v_top is not None and float(np.linalg.norm(v_top)) > 1e-8:
            ids_t, _ = self.atlas.top_k_geometric_neighbors(v_top, k=k_topic, use_centered=True)
            parts.append(ids_t)
        V_seq = recalled.get("V_seq")
        if V_seq is not None and len(V_seq) > 0:
            sims = np.asarray(V_seq, dtype=np.float64) @ self.atlas.U_out.astype(np.float64).T
            sims[:, self.atlas.markup_ban] = -2.0
            for j in range(sims.shape[0]):
                parts.append(np.argpartition(sims[j], -4)[-4:].astype(np.int32))
        if not parts:
            return np.empty(0, dtype=np.int32)
        return np.unique(np.concatenate(parts))

    @staticmethod
    def _smooth_upper_cap(x: np.ndarray, cap_neg_c: float) -> np.ndarray:
        """Smooth `C^infinity` soft upper saturation `min_smooth(x, -c) = -c - log(1 + exp(-(x + c)))`."""
        z = -(x + float(cap_neg_c))
        # Numerically stable softplus(z) = max(z, 0) + log1p(exp(-|z|))
        sp = np.maximum(z, 0.0) + np.log1p(np.exp(-np.abs(z)))
        return -float(cap_neg_c) - sp

    def generate_sentence(
        self,
        *,
        prompt_ids: list[int],
        recalled: dict[str, Any] | None,
        discourse_vec: np.ndarray,
        wire: MetriplecticGaugeWireS14 | None = None,
        body: LivingMindS14Body | None = None,
        prior_pauli: dict[int, float] | None = None,
        interrogative: bool = False,
        max_new_toks: int | None = None,
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """
        Unified Pure-Physics Single-Step `C0` Vocal-Tract Sentence Generator (Assertions AND Questions!):
          - ZERO beam search (strictly 1-step causal `C0` Stuart–Landau vocal-tract emission!)
          - ZERO `ClauseChargeGauge` boolean rules, ZERO English POS word lists!
          - LIVE `SO(128)` `MetriplecticGaugeWireS14` phase clock stepping token-by-token through `Phi_seq`!
        """
        cfg = self.cfg
        atlas = self.atlas
        tok = self.tok
        vocal_body = body if body is not None else self._fallback_vocal_body
        active_wire = wire if wire is not None else MetriplecticGaugeWireS14(dim=atlas.dim, outer_dim=32, seed=45301)
        prior_p = {} if prior_pauli is None else prior_pauli

        max_steps = int((14 if interrogative else cfg.max_sent_toks) if max_new_toks is None else max_new_toks)
        term_id = self.question_id if interrogative else self.period_id

        has_mind = recalled is not None and not recalled.get("abstained", True)
        R_tok = active_wire.R_tok
        z_clause = active_wire.phi_0.copy()

        if has_mind:
            v_topic = _unit_vec(recalled["v_topic"])
            V_seq = np.asarray(recalled["V_seq"], dtype=np.float64)
            Phi_seq = np.asarray(recalled["Phi_seq"], dtype=np.float64)
            L = int(min(len(V_seq), len(Phi_seq)))
            V_seq = V_seq[:L]
            Phi_seq = Phi_seq[:L]
            polarity = int(recalled.get("polarity", +1))
            ctx_stack = np.vstack([v_topic[None, :], V_seq]) if L > 0 else v_topic[None, :]
            spd_vt, spd_eig, spd_lam = atlas.build_spd_sense_projector(ctx_stack, lam_spd=0.25)
            # Pure-geometric physical contiguity (`dt == 1`): detected strictly via <Phi[j+1], R_tok @ Phi[j]>!
            if L >= 2:
                rot_prev = Phi_seq[:-1] @ R_tok.T
                contig_cos = np.sum(Phi_seq[1:] * rot_prev, axis=1)
                is_contig_next = contig_cos >= 0.995
            else:
                is_contig_next = np.zeros(0, dtype=bool)
            demand = np.ones(L, dtype=np.float64)
            mind_cands = self._gather_geometric_episode_cands(recalled)
        else:
            L = 0
            v_topic = np.zeros(atlas.dim, dtype=np.float64)
            V_seq = np.zeros((0, atlas.dim), dtype=np.float64)
            Phi_seq = np.zeros((0, atlas.dim), dtype=np.float64)
            is_contig_next = np.zeros(0, dtype=bool)
            polarity = +1
            spd_vt = np.zeros((0, atlas.dim), dtype=np.float64)
            spd_eig = np.zeros(0, dtype=np.float64)
            spd_lam = 0.25
            demand = np.zeros(0, dtype=np.float64)
            mind_cands = np.empty(0, dtype=np.int32)

        init_ids = [int(i) for i in prompt_ids if 0 <= int(i) < VOCAB_SIZE and int(i) != EOS_ID]
        # True sentence-boundary physical context `[EOS, "."]` -> native MKN-4 sentence-start physics!
        ctx: list[int] = [EOS_ID, self.period_id] + list(init_ids)
        out_ids: list[int] = list(init_ids)

        # Advance live SO(128) phase clock through prompt tokens & consume already-spoken slots!
        if cfg.enable_so128_phase_clock:
            for _ in init_ids:
                z_clause = _unit_vec(R_tok @ z_clause)
        if has_mind and L > 0 and init_ids:
            u_p = atlas.U_out[init_ids].astype(np.float64)
            for j in range(L):
                if float(np.max(u_p @ V_seq[j])) >= 0.92:
                    demand[j] = 0.08

        b_loc = _unit_vec(discourse_vec)
        if init_ids:
            bp = atlas.encode_centered_bag(init_ids, for_key=False)
            b_loc = _unit_vec(0.65 * b_loc + 0.35 * bp) if float(np.linalg.norm(b_loc)) > 1e-8 else bp

        local_last_t: dict[int, int] = {}
        local_bigram_last_t: dict[tuple[int, int], int] = {}
        neg_seen = any(float(atlas.pol_joint_all[i]) >= 0.85 for i in init_ids)
        mkn_nll_sum = 0.0
        n_gen = 0

        # Precompute float64 polarity poles for exact Gate 18 O(128) precision!
        e_pol_out = atlas.e_pol.astype(np.float64)
        e_pol_in = atlas.e_pol_in.astype(np.float64)
        e_wh = atlas.e_wh.astype(np.float64)
        U64 = atlas.U_out.astype(np.float64)
        Uc64 = atlas.U_cent.astype(np.float64)
        W64 = atlas.W_in.astype(np.float64)
        Wc64 = atlas.W_cent.astype(np.float64)

        total_budget = max_steps + int(cfg.grace_close_toks) + 6
        for step in range(total_budget):
            a, b, c = (ctx[-3], ctx[-2], ctx[-1]) if len(ctx) >= 3 else (-1, ctx[-2], ctx[-1])

            extra_list: list[np.ndarray] = []
            if len(mind_cands) > 0:
                extra_list.append(mind_cands)
            if has_mind and cfg.enable_z2_polarity and polarity < 0 and not neg_seen:
                extra_list.append(atlas.neg_seed_ids)
            if interrogative and len(out_ids) == 0:
                extra_list.append(atlas.q_seed_ids)
            if step >= 5:
                extra_list.append(np.asarray([term_id], dtype=np.int32))
            extra_arr = np.unique(np.concatenate(extra_list)) if extra_list else None

            cands, p_mkn, meta = self.mkn4.get_continuations_and_probs(
                a, b, c, extra_cands=extra_arr, max_bg_cands=280
            )
            keep = ~atlas.markup_ban[cands]
            if interrogative:
                keep &= (cands != self.period_id) & (cands != self.bare_period_id)
            else:
                keep &= cands != self.question_id
            cands = cands[keep]
            p_mkn = p_mkn[keep]
            if len(cands) == 0:
                break
            log_mkn = np.log(np.maximum(p_mkn, 1e-12))

            # 1. Pure-Geometric Centered `W_cent` Local Syntactic Hyperplane (exact O(128) equivariant!)
            p_norm = p_mkn / max(float(np.sum(p_mkn)), 1e-12)
            wc_c = Wc64[cands]
            s_slot = _unit_vec(p_norm @ wc_c)
            gamma_syn = wc_c @ s_slot

            # Smooth C^infinity boilerplate cap on high-probability open-class WT-103 clichés
            is_open = atlas.open_mask_pure[cands]
            log_mkn_eff = np.where(
                is_open,
                self._smooth_upper_cap(log_mkn, cfg.boilerplate_cap_c),
                log_mkn,
            )

            # 2. Pure Syntax Energy: MKN-4 + O(128) Procrustes Fiber + Weld 2 Dynamic O(128) Routing!
            log_syn = cfg.w_mkn4 * log_mkn_eff
            w_c = W64[cands]
            if b >= 0 and c >= 0 and b != EOS_ID and c != EOS_ID:
                g_gate = float(meta["g4"]) * float(meta["g3"])
                if cfg.enable_o128_fiber:
                    f_fib = atlas.transport_syntax_fiber(b, c)
                    if float(np.linalg.norm(f_fib)) > 1e-8:
                        log_syn = log_syn + (cfg.w_fiber_o128 * (0.25 + 0.75 * g_gate)) * (w_c @ f_fib)
                if cfg.enable_weld2_routing and self.weld2_router is not None:
                    disc_q = v_topic if (has_mind and float(np.linalg.norm(v_topic)) > 1e-8) else b_loc
                    f_dyn = self.weld2_router.route_transport(b, c, disc_q, use_dynamic=True)
                    if float(np.linalg.norm(f_dyn)) > 1e-8:
                        log_syn = log_syn + (cfg.w_weld2_dyn * (0.30 + 0.70 * g_gate)) * (w_c @ f_dyn)

            # 3. Pure Open-Class Semantic / Mind Field (partitioned strictly by Shannon self-information I(w)!)
            u_c = U64[cands]
            uc_c = Uc64[cands]
            g_open = atlas.g_open_pure[cands]
            is_subword = (~tok.starts_with_space[cands]) & (~tok.is_punct_tok[cands])

            delta_sem = np.zeros(len(cands), dtype=np.float64)
            if float(np.linalg.norm(b_loc)) > 1e-8:
                delta_sem = delta_sem + cfg.w_base_discourse * g_open * (uc_c @ b_loc)

            contig_next_hit = np.zeros(len(cands), dtype=bool)
            if has_mind:
                syn_soft = np.clip((gamma_syn + 0.04) / 0.24, 0.0, 1.0)
                delta_sem = delta_sem + cfg.w_mind_topic * g_open * syn_soft * (uc_c @ v_topic)
                if cfg.enable_spd_sense and len(spd_vt) > 0:
                    spd_a = atlas.score_spd_sense_alignment(uc_c, v_topic, spd_vt, spd_eig, spd_lam)
                    delta_sem = delta_sem + cfg.w_spd_sense * g_open * syn_soft * spd_a

                if L > 0:
                    # LIVE SO(128) MetriplecticGaugeWire True-Time Phase Readout!
                    # (Ablating `enable_so128_phase_clock=False` flattens phase weights across all slots!)
                    if cfg.enable_so128_phase_clock:
                        phase_align = np.maximum(Phi_seq @ z_clause, 0.0)
                        w_slot = (0.04 + 0.96 * (phase_align ** 3)) * demand
                        lift_gate = w_slot > 0.25
                    else:
                        w_slot = demand.copy()
                        lift_gate = demand > 0.50

                    raw_sim = u_c @ V_seq.T
                    role_peak = np.max((np.maximum(raw_sim, 0.0) ** float(cfg.role_sharpness_p)) * w_slot[None, :], axis=1)
                    exact_hit = np.max(raw_sim * lift_gate[None, :], axis=1) >= 0.94

                    # Pure-geometric contiguous (`dt == 1`) phrase coupling via `<Phi[j+1], R_tok @ Phi[j]> >= 0.995`!
                    seq_boost = np.zeros(len(cands), dtype=np.float64)
                    if cfg.enable_contig_chain and c >= 0 and c != EOS_ID and L >= 2:
                        u_prev = U64[c]
                        hits_p = np.flatnonzero((V_seq[:-1] @ u_prev) >= 0.94)
                        for j in hits_p:
                            if is_contig_next[j] and demand[j + 1] > 0.5:
                                ns = np.maximum(u_c @ V_seq[j + 1], 0.0)
                                seq_boost = np.maximum(seq_boost, ns ** float(cfg.role_sharpness_p))
                                contig_next_hit |= ns >= 0.94

                    # Fiber-authorized open-class lift strictly gated by centered W_cent hyperplane `gamma_syn`!
                    open_lp = log_mkn_eff[is_open & (~is_subword)]
                    slot_fl = float(np.percentile(open_lp, 90)) if len(open_lp) >= 3 else -12.0
                    if slot_fl >= -6.2:
                        word_compat = (gamma_syn > 0.02) & (~is_subword)
                        lift_m = ((exact_hit & word_compat) | contig_next_hit) & is_open
                        lifted = np.maximum(log_mkn_eff, slot_fl - 1.5)
                        compat_w = np.where(contig_next_hit, 1.0, np.clip(gamma_syn / 0.16, 0.0, 1.0))
                        delta_sem = np.where(lift_m, delta_sem + compat_w * (lifted - log_mkn_eff), delta_sem)

                    valid_boost = (~is_subword) | contig_next_hit | (log_mkn > -5.5)
                    delta_sem = delta_sem + np.where(
                        valid_boost,
                        cfg.w_mind_role_peak * np.where(contig_next_hit, 1.0, syn_soft) * role_peak
                        + cfg.w_seq_contig * seq_boost,
                        0.0,
                    )

            # 4. WAVE 25 EXACT WITHIN-CLASS SYNTAX-MARGINAL CONSERVATION (`- log Z_open(beta)`)!
            scores = log_syn.copy()
            oi = np.flatnonzero(is_open)
            if len(oi) > 0:
                ls0 = log_syn[oi]
                ls1 = ls0 + delta_sem[oi]
                if cfg.enable_wave25_within_class_norm:
                    m0, m1 = float(np.max(ls0)), float(np.max(ls1))
                    lz0 = m0 + float(np.log(np.sum(np.exp(ls0 - m0))))
                    lz1 = m1 + float(np.log(np.sum(np.exp(ls1 - m1))))
                    scores[oi] = ls1 - (lz1 - lz0)
                else:
                    scores[oi] = ls1
            covalent_sub = contig_next_hit & is_subword
            if np.any(covalent_sub):
                scores = np.where(covalent_sub, scores + 4.5, scores)

            # Unified Interrogative Boundary Field (`step == 0` excites pure-geometric Wh-pole `e_wh`!)
            if interrogative and len(out_ids) == 0:
                scores = scores + 10.0 * (np.maximum(u_c @ e_wh, 0.0) ** 4.0)

            # 5. Pure-Geometric Covariant Z_2 Polarity Field (`(U_out · e_pol * W_in · e_pol_in)^12`)!
            if has_mind and cfg.enable_z2_polarity:
                pol_field = (np.maximum(u_c @ e_pol_out, 0.0) * np.maximum(w_c @ e_pol_in, 0.0)) ** 12.0
                if polarity > 0:
                    scores = scores - cfg.pol_suppress_strength * pol_field
                elif not neg_seen:
                    scores = scores + cfg.pol_boost_strength * np.clip((gamma_syn + 0.05) / 0.25, 0.0, 1.0) * pol_field

            # 6. Continuous Exponential Pauli Refractory Field (universal token + bigram phase-space exclusion!)
            for idx_c, tid_r in enumerate(cands):
                tid = int(tid_r)
                if tid == c:
                    scores[idx_c] -= 10.0
                bg_key = (c, tid)
                if bg_key in local_bigram_last_t:
                    dt_bg = float(step - local_bigram_last_t[bg_key])
                    scores[idx_c] -= 3.2 * math.exp(-dt_bg / 18.0)
                if atlas.open_mask_pure[tid]:
                    if tid in local_last_t:
                        dt_p = float(step - local_last_t[tid])
                        scores[idx_c] -= cfg.pauli_alpha * math.exp(-dt_p / cfg.pauli_tau)
                    if tid in prior_p:
                        scores[idx_c] -= prior_p[tid]

            # Unprompted sentence-start anchor onto active SO(128)-illuminated slot `V_seq[0]`!
            if len(out_ids) == 0 and has_mind and L > 0 and not interrogative:
                s0_sim = np.maximum(u_c @ V_seq[0], 0.0) ** 8.0
                scores = scores + np.where(~is_subword, 3.2 * s0_sim, 0.0)

            # Natural physical clause-depletion closure modulated purely by `MKN-4` boundary probability!
            # (ZERO `is_bad_end` English dictionary — after "the"/"of", `log_mkn(period)` is ~ -11 -> sigmoid ~ 0!)
            rem_frac = float(np.mean(demand)) if L > 0 else 0.0
            term_m = (cands == term_id) | ((cands == self.bare_period_id) if not interrogative else False)
            if np.any(term_m):
                per_hits = np.flatnonzero((cands == self.period_id) | (cands == self.bare_period_id))
                if len(per_hits) > 0:
                    log_per_ok = float(np.max(log_mkn[per_hits]))
                else:
                    tc_p, tp_p, _ = self.mkn4.get_continuations_and_probs(
                        a, b, c, extra_cands=np.asarray([self.period_id], dtype=np.int32), max_bg_cands=1
                    )
                    p_idx = np.flatnonzero(tc_p == self.period_id)
                    log_per_ok = math.log(max(float(tp_p[p_idx[0]]) if len(p_idx) > 0 else 1e-12, 1e-12))
                bnd_gate = 1.0 / (1.0 + math.exp(-(log_per_ok + 4.5) / 0.65))
                min_close = 6 if interrogative else 9
                if step < min_close:
                    scores = np.where(term_m, scores - 5.5, scores)
                else:
                    pressure = 2.5 * (1.0 - rem_frac) + 0.25 * max(step - (min_close + 4), 0)
                    if step >= max_steps:
                        pressure += 7.5
                    scores = np.where(term_m, scores + bnd_gate * pressure - (1.0 - bnd_gate) * 8.5, scores)

            # 7. PURE PHYSICAL SINGLE-STEP `C0` VOCAL-TRACT OSCILLATOR COMPETITION (ZERO BEAM SEARCH!)
            loc_idx = vocal_body.run_vocal_tract_c0_competition(scores, seed_offset=seed_offset + step * 31)
            chosen = int(cands[loc_idx])
            mkn_nll_sum -= float(log_mkn[loc_idx])
            n_gen += 1
            local_bigram_last_t[(c, chosen)] = step
            ctx.append(chosen)
            out_ids.append(chosen)

            if chosen == term_id or (not interrogative and chosen == self.bare_period_id):
                break

            # Advance live SO(128) phase clock by ONE physical tick on every emitted token!
            if cfg.enable_so128_phase_clock:
                z_clause = _unit_vec(R_tok @ z_clause)

            if atlas.open_mask_pure[chosen]:
                local_last_t[chosen] = step
                b_loc = _unit_vec(0.88 * b_loc + 0.12 * Uc64[chosen])
            pol_ch = (max(float(np.dot(U64[chosen], e_pol_out)), 0.0) * max(float(np.dot(W64[chosen], e_pol_in)), 0.0)) ** 12.0
            if pol_ch >= 0.85:
                neg_seen = True

            if has_mind and L > 0 and atlas.open_mask_pure[chosen]:
                sims_ch = V_seq @ U64[chosen]
                hit_j = np.flatnonzero(sims_ch >= 0.90)
                if len(hit_j) > 0:
                    demand[hit_j] *= 0.08
                    if cfg.enable_so128_phase_clock:
                        j_hi = int(np.max(hit_j))
                        if j_hi + 1 < L:
                            z_clause = _unit_vec(0.60 * z_clause + 0.40 * Phi_seq[j_hi + 1])

        if out_ids and out_ids[-1] not in (self.period_id, self.bare_period_id, self.question_id):
            out_ids.append(term_id)

        mean_mkn_nll = mkn_nll_sum / max(float(n_gen), 1.0)
        return {
            "ids": out_ids,
            "text": tok.clean_prose_text(out_ids),
            "n_gen": int(n_gen),
            "mean_mkn_nll": float(mean_mkn_nll),
            "mkn_ppl": float(math.exp(min(mean_mkn_nll, 20.0))),
            "neg_realized": bool(neg_seen),
            "b_local": b_loc,
            "polarity_target": int(polarity),
        }

    @staticmethod
    def serialize_discourse_state(
        cur_query: np.ndarray,
        z_disc: np.ndarray,
        prior_pauli: dict[int, float],
        refractory_fatigue: dict[int, float],
    ) -> bytes:
        """Zero-pickle deterministic mid-paragraph discourse state serialization for genuine `R3` reboot!"""
        buf = bytearray(b"LM14DISC")
        buf.extend(np.ascontiguousarray(cur_query, dtype="<f8").tobytes())
        buf.extend(np.ascontiguousarray(z_disc, dtype="<f8").tobytes())
        pp_items = sorted(prior_pauli.items())
        rf_items = sorted(refractory_fatigue.items())
        buf.extend(struct.pack("<II", len(pp_items), len(rf_items)))
        for k, v in pp_items:
            buf.extend(struct.pack("<Id", int(k), float(v)))
        for k, v in rf_items:
            buf.extend(struct.pack("<Id", int(k), float(v)))
        return bytes(buf)

    @staticmethod
    def deserialize_discourse_state(data: bytes, dim: int = 128) -> tuple[np.ndarray, np.ndarray, dict[int, float], dict[int, float]]:
        off = 8
        n_b = dim * 8
        cur_q = np.frombuffer(data, dtype="<f8", count=dim, offset=off).copy()
        off += n_b
        z_d = np.frombuffer(data, dtype="<f8", count=dim, offset=off).copy()
        off += n_b
        n_pp, n_rf = struct.unpack_from("<II", data, off)
        off += 8
        pp: dict[int, float] = {}
        for _ in range(n_pp):
            k, v = struct.unpack_from("<Id", data, off)
            pp[int(k)] = float(v)
            off += 12
        rf: dict[int, float] = {}
        for _ in range(n_rf):
            k, v = struct.unpack_from("<Id", data, off)
            rf[int(k)] = float(v)
            off += 12
        return cur_q, z_d, pp, rf

    def step_one_paragraph_sentence(
        self,
        *,
        s_idx: int,
        prompt_ids: list[int],
        cur_query: np.ndarray,
        z_disc: np.ndarray,
        prior_pauli: dict[int, float],
        refractory_fatigue: dict[int, float],
        dock: PureGeometricFoldCoreDock | None,
        wire: MetriplecticGaugeWireS14 | None,
        seed_offset: int = 0,
        h_bar_override: float | None = None,
    ) -> tuple[dict[str, Any], np.ndarray, np.ndarray]:
        """Execute ONE closed-loop sentence step (`EAR -> C0/FoldCore -> SO(128) Wire -> C0 Vocal Tract -> EAR`)."""
        if dock is not None and float(np.linalg.norm(cur_query)) > 1e-8:
            recalled = dock.recall_pure_geometric_episode(
                cur_query,
                h_bar_override=h_bar_override,
                refractory_page_fatigue=refractory_fatigue,
                seed_offset=seed_offset + s_idx * 17,
            )
            body_use = dock.body
        else:
            recalled = None
            body_use = None

        gen = self.generate_sentence(
            prompt_ids=prompt_ids if s_idx == 0 else [],
            recalled=recalled,
            discourse_vec=z_disc,
            wire=wire,
            body=body_use,
            prior_pauli=prior_pauli,
            seed_offset=seed_offset + s_idx * 97,
        )
        gen["sentence_idx"] = s_idx
        gen["abstained"] = bool(recalled is None or recalled.get("abstained", True))
        gen["selected_pages"] = [] if recalled is None else list(recalled.get("selected_pages", []))

        s_ids = gen["ids"]
        for tid in s_ids:
            if self.atlas.open_mask_pure[tid]:
                prior_pauli[int(tid)] = min(prior_pauli.get(int(tid), 0.0) + 1.8, 4.5)

        z_spoken = self.atlas.encode_centered_bag(s_ids, for_key=False)
        if wire is not None:
            z_disc_next = wire.step_sentence_discourse(z_spoken, blend=0.45)
        else:
            z_disc_next = _unit_vec(0.60 * z_disc + 0.40 * z_spoken)

        if recalled is not None and not recalled.get("abstained", True):
            p_w = recalled.get("page_weights")
            for p_i, pid in enumerate(recalled.get("selected_pages", [])):
                w_val = float(p_w[p_i]) if p_w is not None and p_i < len(p_w) else 0.0
                if w_val >= 0.25:
                    refractory_fatigue[int(pid)] = refractory_fatigue.get(int(pid), 0.0) + 0.55 * w_val
            v_next = _unit_vec(recalled["v_next"])
            z_sp_key = self.atlas.encode_centered_bag(s_ids, for_key=True)
            next_query = _unit_vec(0.85 * v_next + 0.15 * z_sp_key)
        else:
            next_query = self.atlas.encode_centered_bag(s_ids, for_key=True)

        return gen, next_query, z_disc_next

    def generate_continuous_paragraph(
        self,
        *,
        prompt_text: str,
        dock: PureGeometricFoldCoreDock | None,
        wire: MetriplecticGaugeWireS14 | None,
        n_sentences: int = 3,
        seed_offset: int = 0,
        h_bar_override: float | None = None,
    ) -> dict[str, Any]:
        """Closed-loop multi-sentence pure-physics paragraph generation on the unified `128D` organism."""
        prompt_ids = self.tok.encode(" " + prompt_text.strip()) if prompt_text.strip() else []
        cur_query = self.atlas.encode_centered_bag(prompt_ids, for_key=True) if prompt_ids else np.zeros(self.atlas.dim)
        cue_sem = self.atlas.encode_centered_bag(prompt_ids, for_key=False) if prompt_ids else np.zeros(self.atlas.dim)
        z_disc = wire.set_discourse(cue_sem, blend=1.0) if (wire is not None and float(np.linalg.norm(cue_sem)) > 1e-8) else cue_sem.copy()
        prior_pauli: dict[int, float] = {int(i): 1.2 for i in prompt_ids if self.atlas.open_mask_pure[i]}
        refractory_fatigue: dict[int, float] = {}

        sentences_out: list[dict[str, Any]] = []
        for s_idx in range(int(n_sentences)):
            gen, cur_query, z_disc = self.step_one_paragraph_sentence(
                s_idx=s_idx,
                prompt_ids=prompt_ids,
                cur_query=cur_query,
                z_disc=z_disc,
                prior_pauli=prior_pauli,
                refractory_fatigue=refractory_fatigue,
                dock=dock,
                wire=wire,
                seed_offset=seed_offset,
                h_bar_override=h_bar_override,
            )
            sentences_out.append(gen)

        full_text = " ".join(s["text"] for s in sentences_out)
        mean_nll = float(np.mean([s["mean_mkn_nll"] for s in sentences_out]))
        return {
            "paragraph": full_text,
            "sentences": sentences_out,
            "mean_mkn_nll": mean_nll,
            "mean_mkn_ppl": float(math.exp(min(mean_nll, 20.0))),
        }


def compute_independent_prose_metrics(
    text: str,
    tok: PureGPT2Tokenizer,
    atlas: CoherenceFiberAtlas50K,
    *,
    source_sents: list[str] | None = None,
) -> dict[str, float]:
    """
    Strictly INDEPENDENT external prose auditor (uses POS masks that NEVER touch the Ear or Mouth!):
      - `det_verb_glitches`: count of `Det -> FiniteVerb/Aux` glitches (`d440 M5` independent check!)
      - `rep4_rate`: fraction of repeated 4-grams inside generated paragraph
      - `src_6gram_copy`: verbatim 6-gram overlap with source sentences
      - `lex_idf_precision` / `lex_idf_recall` / `lex_idf_f1`: IDF-weighted open-class lexical overlap
    """
    ids = tok.encode(" " + text.strip())
    n = len(ids)
    det_verb = 0
    for i in range(n - 1):
        if atlas.is_det[ids[i]] and (atlas.is_fin_verb[ids[i + 1]] or atlas.is_fin_aux[ids[i + 1]]):
            det_verb += 1

    if n >= 4:
        g4 = [tuple(ids[i : i + 4]) for i in range(n - 3)]
        rep4 = 1.0 - (len(set(g4)) / float(len(g4)))
    else:
        rep4 = 0.0

    neg_cnt = sum(1 for i in ids if atlas.is_neg[i])

    out: dict[str, float] = {
        "n_tokens": float(n),
        "det_verb_glitches": float(det_verb),
        "rep4_rate": float(rep4),
        "neg_count": float(neg_cnt),
    }

    if source_sents:
        src_ids_all: list[int] = []
        src_6g: set[tuple[int, ...]] = set()
        for ss in source_sents:
            s_i = tok.encode(" " + ss.strip())
            src_ids_all.extend(s_i)
            for k in range(len(s_i) - 5):
                src_6g.add(tuple(s_i[k : k + 6]))
        if n >= 6 and src_6g:
            g6 = [tuple(ids[k : k + 6]) for k in range(n - 5)]
            copy6 = sum(1 for x in g6 if x in src_6g) / float(len(g6))
        else:
            copy6 = 0.0
        out["src_6gram_copy"] = float(copy6)

        gen_c = {int(i) for i in ids if atlas.is_content[i]}
        src_c = {int(i) for i in src_ids_all if atlas.is_content[i]}
        inter = gen_c & src_c
        w_inter = sum(float(atlas.idf[i]) for i in inter)
        w_gen = max(sum(float(atlas.idf[i]) for i in gen_c), 1e-12)
        w_src = max(sum(float(atlas.idf[i]) for i in src_c), 1e-12)
        prec = w_inter / w_gen
        rec = w_inter / w_src
        f1 = (2.0 * prec * rec / (prec + rec)) if (prec + rec) > 1e-12 else 0.0
        out["lex_idf_prec"] = float(prec)
        out["lex_idf_rec"] = float(rec)
        out["lex_idf_f1"] = float(f1)

    return out
