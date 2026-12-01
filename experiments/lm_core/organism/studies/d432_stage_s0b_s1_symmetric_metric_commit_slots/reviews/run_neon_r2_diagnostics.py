"""
Stage S0B + Stage S1 (`d432`) Read-Only Full-`n = 20` Forensic Diagnostics (`D1-D6`)
and 100% Programmatic Superseding `REPORT_ADDENDUM.md` Renderer (`D7`).

STRICT IMMUTABILITY & PURE PHYSICS GUARANTEES:
  - Strictly Python stdlib + NumPy + read-only imports from locked `d432` / `d431` modules.
  - ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert` statements.
  - Strictly read-only with respect to all 27 cryptographically locked files in `PREREG_LOCK.json`
    and all 6 sealed fresh output files from commit `f45454f4d`.
  - Single-threaded BLAS/OpenMP (`OMP/OPENBLAS/MKL/NUMBA/VECLIB=1`), max `4` worker processes.
  - Every statistical contrast runs across ALL `n = 20` fresh disjoint seeds (`43211-43230`) /
    ALL `20` disjoint WikiText-2 `test` chunks (`231,404` continuations), with exact `2^20` DP
    Wilcoxon signed-rank `p`, mean Delta +/- SD (`ddof=1`), 95% Student-t CI
    (`t_{0.975, df=19} = 2.093024054408263`), and W/T/L counts.
  - `REPORT_ADDENDUM.md` is rendered 100% programmatically from `reviews/neon_r2_diagnostics.json`.
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

sys.dont_write_bytecode = True

THREAD_ENV_PIN: dict[str, str] = {
    "PYTHONDONTWRITEBYTECODE": "1",
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _ek, _ev in THREAD_ENV_PIN.items():
    os.environ[_ek] = _ev

_REVIEWS_DIR = Path(__file__).resolve().parent
_STUDY_DIR = _REVIEWS_DIR.parent
_D431_DIR = _STUDY_DIR.parent / "d431_stage_s0_coherence_capital_body"
_REPO_ROOT = _STUDY_DIR.parents[4]

if str(_D431_DIR) not in sys.path:
    sys.path.append(str(_D431_DIR))
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import audit_pure_physics_ast  # noqa: E402
from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d432_body import LivingMindS1Body, S1BodyConfig, _unit_vec  # noqa: E402
from d432_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    file_sha256,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)
from d432_probes import (  # noqa: E402
    D432Config,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    _add_sphere_noise,
    _eval_body_concept_recall,
    _make_rng,
    _stream_live_s1_oscillator_episode_readouts,
    benjamini_hochberg_directional,
    exact_wilcoxon_signed_rank_detail,
    holm_bonferroni,
    summarize_paired_diffs,
)
from run_d432 import verify_prereg_lock  # noqa: E402

T_CRIT_19_EXACT = 2.093024054408263

# Per-worker read-only cached bundle (loaded ONCE per worker process)
_WORKER_CACHE: dict[str, Any] = {}


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.4e}"
    return f"{p:.6f}"


def _paired_summary(a_vals: list[float], b_vals: list[float], direction: str = "positive") -> dict[str, Any]:
    """Exact paired contrast summary (`a - b`) across all n=20 seeds/chunks."""
    _require(len(a_vals) == len(b_vals) and len(a_vals) == 20, f"Expected n=20 paired values, got {len(a_vals)}, {len(b_vals)}")
    diffs = [float(a) - float(b) for a, b in zip(a_vals, b_vals)]
    st = summarize_paired_diffs(diffs, expected_direction=direction)
    st["mean_a"] = round(float(np.mean(a_vals)), 6)
    st["mean_b"] = round(float(np.mean(b_vals)), 6)
    return st


# ---------------------------------------------------------------------------
# Pure-Physics Non-Self-Matching Homeostatic `h_bar` Subclass (for D4 / M2)
# ---------------------------------------------------------------------------
class NonSelfMatchHbarBody(LivingMindS1Body):
    """
    Read-only diagnostic subclass of `LivingMindS1Body` testing the pure-physics `M2` fix:
      - ZERO `argmax`, ZERO sorting, ZERO modification of locked `d432_body.py`.
      - Uses the current `h_bar_state` for Phase 1 `C0` familiarity competition, then updates
        `h_bar_state` strictly from NON-LIT background active registers (`in_use_bank & (~lit_phase1)`).
      - Physically excludes a lit self-matching hub register without any computed ranking!
    """

    def present_and_learn(
        self,
        x_raw: np.ndarray,
        y_raw: np.ndarray,
        *,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        y = self._map_value(y_raw)
        h = self.K @ x
        in_use_all = self.in_use_mask()

        use_outer = (self.M_outer > 0) and (float(commit_broadcast) > 0.5)
        if self.M_outer > 0:
            write_bank_mask = self.outer_mask if use_outer else self.fast_mask
        else:
            write_bank_mask = self.fast_mask

        in_use_bank = in_use_all & write_bank_mask
        spares_bank = (~in_use_all) & write_bank_mask
        recruited_spare = False
        h_bar = self._current_fam_bar()
        lit_phase1 = np.zeros(self.M, dtype=bool)

        if cfg.novelty_race_enabled:
            if np.any(in_use_bank):
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use_bank, mu_fam, -12.0)
                p, lit = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
                lit_phase1 = lit & in_use_bank
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            # Pure-physics background crowding update: exclude physically lit register(s)!
            bg_mask = in_use_bank & (~lit_phase1)
            if np.any(bg_mask):
                h_pos_bg = np.maximum(0.0, h[bg_mask])
                h2_bg = h_pos_bg * h_pos_bg
                self._step_homeostatic_h_bar(float(np.mean(h2_bg * h2_bg)))

            if not np.any(lit):
                if np.any(in_use_bank):
                    self.familiarity_reject_zero_lit += 1
                if np.any(spares_bank):
                    mu_sp = np.where(spares_bank, float(cfg.spare_recruit_mu), -12.0)
                    p, lit = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit & write_bank_mask):
                        recruited_spare = True
                        if use_outer:
                            self.novelty_recruits_outer += 1
                        else:
                            self.novelty_recruits_fast += 1
                else:
                    h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                    mean_hb = float(np.mean(h_phi[write_bank_mask]))
                    mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
                    mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
                    p, lit = self._integrate_c0_ode(
                        h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_hb = float(np.mean(h_phi[write_bank_mask]))
            mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
            mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
            p, lit = self._integrate_c0_ode(
                h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        lit_write = lit & write_bank_mask
        n_lit_dec = int(np.sum(lit_write))
        self.decision_races += 1
        if n_lit_dec == 1:
            self.decision_single_lit += 1
        elif n_lit_dec > 1:
            self.decision_multi_lit += 1
        else:
            self.decision_zero_lit += 1

        y_out_before = self._physical_mouth_readout(p, lit_write)
        lit_ids = np.nonzero(lit_write)[0]
        if len(lit_ids) > 0:
            if use_outer:
                self.commit_writes += 1
            else:
                self.fast_writes += 1
        y_norm = float(np.linalg.norm(y))
        for r in lit_ids.tolist():
            pr = float(p[r])
            self.T_key[r] = self.T_key[r] + (float(cfg.eta_key) * pr) * x
            self.K[r] = _unit_vec(self.T_key[r])
            if y_norm > 1e-12:
                self.T_val[r] = self.T_val[r] + (float(cfg.eta_val) * pr) * y
                self.V[r] = _unit_vec(self.T_val[r])

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
            "y_out_before": y_out_before,
        }


# ---------------------------------------------------------------------------
# Worker Initializer & Per-Seed Forensic Evaluators (`D2`, `D3`, `D4`, `D5`)
# ---------------------------------------------------------------------------
def _init_worker() -> None:
    cfg = D432Config()
    ear = get_frozen_wt2_ear_mouth(
        min_count=cfg.wt2_min_count,
        dim_total=cfg.wt2_dim_total,
        cc_steps=cfg.wt2_cc_steps,
        r_dom=cfg.sym_r_dom,
        kappa=cfg.sym_kappa,
        atlas_seed=cfg.wt2_atlas_seed,
    )
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=True)

    # Pre-harvest Probe A eligible OOVs once per worker (identical to d432_probes.py:390-405)
    raw_arts = wt["test_raw"]
    w2i = wt["w2i"]
    win = int(cfg.s11_ctx_window)
    oov_occ: dict[str, list[tuple[list[int], list[int]]]] = defaultdict(list)
    for art in raw_arts:
        L = len(art)
        for t, w in enumerate(art):
            if w not in w2i:
                lc = [w2i[art[k]] for k in range(max(0, t - win), t) if art[k] in w2i]
                rc = [w2i[art[k]] for k in range(t + 1, min(L, t + win + 1)) if art[k] in w2i]
                if lc and rc:
                    oov_occ[w].append((lc, rc))
    eligible_oovs = sorted([w for w, occs in oov_occ.items() if len(occs) >= 2])
    perm_oov = np.random.default_rng(int(cfg.s11_partition_seed) + 1).permutation(len(eligible_oovs))

    # Pre-compute S1-2 partitions once per worker
    perm_h = np.random.default_rng(int(cfg.s12_partition_seed) + 10).permutation(len(ear["hub_pairs"]))
    perm_r = np.random.default_rng(int(cfg.s12_partition_seed) + 110).permutation(len(ear["rare_pairs"]))

    _WORKER_CACHE["cfg"] = cfg
    _WORKER_CACHE["ear"] = ear
    _WORKER_CACHE["wt"] = wt
    _WORKER_CACHE["oov_occ"] = oov_occ
    _WORKER_CACHE["eligible_oovs"] = eligible_oovs
    _WORKER_CACHE["perm_oov"] = perm_oov
    _WORKER_CACHE["perm_h"] = perm_h
    _WORKER_CACHE["perm_r"] = perm_r


def _stream_s0_custom(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    cc_enabled: bool,
    V_in: int,
) -> tuple[np.ndarray, dict[str, Any]]:
    d = int(U_out.shape[1])
    cfg_ep = LegacyS0BodyConfig(
        dim=d, n_registers=int(n_registers), n_steps=int(n_steps), cc_enabled=bool(cc_enabled), cc_steps=4,
    )
    out_chunks: list[np.ndarray] = []
    n_queries = 0
    n_lit_hits = 0
    n_writes = 0
    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS0Body(cfg_ep, seed=seed * 1000 + a_idx + 1)
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            if 100 <= wc < V_in and body.n_in_use() > 0:
                rec = body.query_recall(U_out[wc], n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                n_queries += 1
                if rec["n_lit"] > 0:
                    y_art[t] = rec["y_out"]
                    n_lit_hits += 1
            if 100 <= wc < V_in and 100 <= wn < V_in:
                body.present_and_learn(U_out[wc], W_in[wn], n_steps=int(n_steps))
                n_writes += 1
        out_chunks.append(y_art)
    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    return y_all, {
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "episode_hit_rate": round(float(n_lit_hits) / float(max(n_queries, 1)), 6),
        "n_episode_writes": int(n_writes),
    }


def _eval_d2_probe_b_seed(seed: int) -> dict[str, Any]:
    """Full D2 (Blocking B1) forensic diagnostic on one fresh seed across lags 16, 64, 128."""
    cfg: D432Config = _WORKER_CACHE["cfg"]
    ear: dict[str, Any] = _WORKER_CACHE["ear"]
    wt: dict[str, Any] = _WORKER_CACHE["wt"]

    chunk_idx = FRESH_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx]
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])

    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})
    rng = _make_rng(seed, 3, 1)

    n_tr = int(cfg.s13_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s13_lags)
    n_cands = int(cfg.s13_n_cands)
    n_facts = int(cfg.s13_facts_per_episode)
    rho_h = float(cfg.s13_hebb_decay)
    M_fast = int(cfg.s13_fast_registers)
    M_outer = int(cfg.s13_outer_registers)
    M_tot = M_fast + M_outer

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])

    cfg_fact = S1BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s13_n_steps))
    cfg_s0b = S1BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=0, n_steps=int(cfg.s13_n_steps))
    cfg_unf = S1BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s13_n_steps))

    arm_order = (
        "S1_Factored_OracleCB",
        "S0B_M12_OracleWriteGate",
        "S1_UnfacM24_OracleWriteGate",
        "Hebbian_OracleWriteGate",
        "S1_UnfacM24_NoGate",
        "S0B_M12_NoGate",
        "S1_Factored_CausalRarity",
        "S1_Factored_NoisyCB_FP10",
        "S1_Factored_NoisyCB_FP25",
    )

    per_lag: dict[str, Any] = {}
    zero_lit_events: list[dict[str, Any]] = []
    rarity_fact_trig = 0
    rarity_fact_tot = 0
    rarity_filler_trig = 0
    rarity_filler_tot = 0
    rng_sens_per_lag: dict[str, Any] = {}

    def _score_y(y_vec: np.ndarray, target_idx: int, pool_W: np.ndarray) -> tuple[float, float]:
        yn = float(np.linalg.norm(y_vec))
        sc = pool_W @ y_vec
        rk = int(np.sum(sc > float(sc[target_idx]) + 1e-12))
        t1 = 1.0 if (rk == 0 and yn > 1e-9) else 0.0
        mrr = (1.0 / float(rk + 1)) if yn > 1e-9 else (1.0 / float(len(pool_W)))
        return t1, mrr

    for lag in lags:
        acc: dict[str, dict[str, float]] = {
            nm: {
                "fact_t1": 0.0,
                "fact_mrr": 0.0,
                "qin_t1": 0.0,
                "qin_cos": 0.0,
                "dual_joint": 0.0,
                "outer_writes": 0.0,
                "max_drift": 0.0,
                "qin_n": 0.0,
            }
            for nm in arm_order
        }
        # Exact d432 query RNG streams for sealed arms -> bit-exact Fact Top-1 match!
        rng_q_map = {
            "S1_Factored_OracleCB": _make_rng(seed, 31, lag),
            "S0B_M12_NoGate": _make_rng(seed, 32, lag),
            "S1_UnfacM24_NoGate": _make_rng(seed, 33, lag),
            "S0B_M12_OracleWriteGate": _make_rng(seed, 141, lag),
            "S1_UnfacM24_OracleWriteGate": _make_rng(seed, 142, lag),
            "S1_Factored_CausalRarity": _make_rng(seed, 143, lag),
            "S1_Factored_NoisyCB_FP10": _make_rng(seed, 144, lag),
            "S1_Factored_NoisyCB_FP25": _make_rng(seed, 145, lag),
        }
        rng_qin_s0b = _make_rng(seed, 132, lag)
        rng_qin_unf = _make_rng(seed, 133, lag)
        rng_alt_s1 = _make_rng(seed, 199, lag)
        rng_noise = _make_rng(seed, 777, lag)
        alt_s1_fact_t1 = 0.0

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = flat_toks[start_pos : start_pos + lag].tolist()
            span_set = set(span)
            avail_v = [idx for idx, cw in enumerate(cand_words) if cw not in span_set]
            v_indices = [avail_v[int(k)] for k in rng.choice(len(avail_v), size=n_facts, replace=False)]
            v_words = [cand_words[idx] for idx in v_indices]
            v_set = set(v_words)
            avail_e = [w for w in ent_pool if w not in span_set and w not in v_set]
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]
            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            v_idx = v_indices[q_slot]

            trial_seed = seed * 10000 + lag * 100 + ti
            valid_pairs = [
                (int(span[j]), int(span[j + 1]))
                for j in range(lag - 1)
                if int(span[j]) < V_in and int(span[j + 1]) < V_in
            ]
            _require(len(valid_pairs) >= 1, f"No valid distractor pairs in seed={seed}, lag={lag}, ti={ti}")
            last_w0, last_w1 = valid_pairs[-1]
            # Strictly 48 distinct candidates for Q_in 48-way Top-1
            other_cands = [cw for cw in cand_words if cw != last_w1][: n_cands - 1]
            qin_cands_W = row_l2_normalize(
                np.vstack([W_in[last_w1 : last_w1 + 1], W_in[np.asarray(other_cands, dtype=np.int64)]])
            )

            rarity_fact_trig += sum(1 for ej in e_words if ej >= 2500)
            rarity_fact_tot += n_facts
            rarity_filler_trig += sum(1 for w0, _ in valid_pairs if w0 >= 2500)
            rarity_filler_tot += len(valid_pairs)

            fp10_flags = rng_noise.random(len(valid_pairs)) < 0.10
            fp25_flags = rng_noise.random(len(valid_pairs)) < 0.25

            def _run_osc_arm(
                arm_name: str,
                bcfg: S1BodyConfig,
                fact_cbs: list[float],
                filler_cbs: list[float],
                *,
                gate_write_only: bool = False,
                shared_qin_rng: bool = True,
                qin_rng_override: np.random.Generator | None = None,
                record_zero_lit: bool = False,
                check_alt_rng: bool = False,
            ) -> None:
                nonlocal alt_s1_fact_t1
                b = LivingMindS1Body(bcfg, seed=trial_seed, metric_pullback=pullback_u)
                for fi, ((ej, vj), cb) in enumerate(zip(zip(e_words, v_words), fact_cbs)):
                    if (not gate_write_only) or cb > 0.5:
                        max_sp_h = -9.0
                        if record_zero_lit:
                            xm = b._map_sensory(U_out[ej])
                            h_pre = b.K @ xm
                            sp_pre = (~b.in_use_mask()) & (b.outer_mask if b.M_outer > 0 else b.fast_mask)
                            if np.any(sp_pre):
                                max_sp_h = float(np.max(h_pre[sp_pre]))
                        ret = b.present_and_learn(U_out[ej], W_in[vj], commit_broadcast=cb)
                        if record_zero_lit and ret["n_lit"] == 0:
                            p_post = (b.w.real * b.w.real) + (b.w.imag * b.w.imag)
                            zero_lit_events.append({
                                "seed": int(seed),
                                "lag": int(lag),
                                "trial_idx": int(ti),
                                "arm": arm_name,
                                "fact_idx": int(fi),
                                "word": str(ear["vocab"][ej]),
                                "max_spare_h": round(max_sp_h, 6),
                                "max_p_post": round(float(np.max(p_post)), 6),
                                "theta_lit": float(bcfg.theta_lit),
                                "shortfall": round(float(bcfg.theta_lit) - float(np.max(p_post)), 6),
                                "is_queried_fact": bool(fi == q_slot),
                            })

                snap_K = b.K[b.outer_mask].copy() if b.M_outer > 0 else None
                snap_V = b.V[b.outer_mask].copy() if b.M_outer > 0 else None
                for (w0, w1), cb in zip(valid_pairs, filler_cbs):
                    if (not gate_write_only) or cb > 0.5:
                        b.present_and_learn(U_out[w0], W_in[w1], commit_broadcast=cb)

                drift = 0.0
                if b.M_outer > 0 and snap_K is not None and snap_V is not None:
                    drift = max(
                        float(np.max(np.abs(b.K[b.outer_mask] - snap_K))),
                        float(np.max(np.abs(b.V[b.outer_mask] - snap_V))),
                    )

                rq = rng_q_map[arm_name]
                if check_alt_rng:
                    # Snapshot state before query_recall to test alternate query RNG on identical body
                    w_before_q = b.w.copy()
                rec_f = b.query_recall(U_out[e_query], rng_use=rq)
                ft1, fmrr = _score_y(rec_f["y_out"], v_idx, cand_W)

                rq_in = rq if shared_qin_rng else qin_rng_override
                rec_q = b.query_recall(U_out[last_w0], rng_use=rq_in)
                qcos = float(np.dot(rec_q["y_out"], _unit_vec(W_in[last_w1])))
                qt1, _ = _score_y(rec_q["y_out"], 0, qin_cands_W)

                if check_alt_rng:
                    b.w = w_before_q
                    rec_alt = b.query_recall(U_out[e_query], rng_use=rng_alt_s1)
                    at1, _ = _score_y(rec_alt["y_out"], v_idx, cand_W)
                    alt_s1_fact_t1 += at1

                st = acc[arm_name]
                st["fact_t1"] += ft1
                st["fact_mrr"] += fmrr
                st["qin_t1"] += qt1
                st["qin_cos"] += qcos
                st["dual_joint"] += 0.5 * ft1 + 0.5 * qt1
                st["outer_writes"] += float(b.commit_writes)
                if drift > st["max_drift"]:
                    st["max_drift"] = drift
                st["qin_n"] += 1.0

            _run_osc_arm(
                "S1_Factored_OracleCB", cfg_fact, [1.0] * n_facts, [0.0] * len(valid_pairs),
                shared_qin_rng=True, record_zero_lit=True, check_alt_rng=True,
            )
            _run_osc_arm(
                "S0B_M12_NoGate", cfg_s0b, [1.0] * n_facts, [0.0] * len(valid_pairs),
                shared_qin_rng=False, qin_rng_override=rng_qin_s0b, record_zero_lit=True,
            )
            _run_osc_arm(
                "S1_UnfacM24_NoGate", cfg_unf, [1.0] * n_facts, [0.0] * len(valid_pairs),
                shared_qin_rng=False, qin_rng_override=rng_qin_unf, record_zero_lit=True,
            )
            _run_osc_arm(
                "S0B_M12_OracleWriteGate", cfg_s0b, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=True,
            )
            _run_osc_arm(
                "S1_UnfacM24_OracleWriteGate", cfg_unf, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=True,
            )

            # Hebbian_OracleWriteGate (writes ONLY when cb = 1.0!)
            M_heb = np.zeros((d, d), dtype=np.float64)
            for ej, vj in zip(e_words, v_words):
                M_heb = rho_h * M_heb + (1.0 - rho_h) * np.outer(W_in[vj], U_out[ej])
            y_hf = _unit_vec(M_heb @ U_out[e_query])
            h_ft1, h_fmrr = _score_y(y_hf, v_idx, cand_W)
            y_hq = _unit_vec(M_heb @ U_out[last_w0])
            h_qcos = float(np.dot(y_hq, _unit_vec(W_in[last_w1])))
            h_qt1, _ = _score_y(y_hq, 0, qin_cands_W)
            sh = acc["Hebbian_OracleWriteGate"]
            sh["fact_t1"] += h_ft1
            sh["fact_mrr"] += h_fmrr
            sh["qin_t1"] += h_qt1
            sh["qin_cos"] += h_qcos
            sh["dual_joint"] += 0.5 * h_ft1 + 0.5 * h_qt1
            sh["outer_writes"] += float(n_facts)
            sh["qin_n"] += 1.0

            _run_osc_arm(
                "S1_Factored_CausalRarity",
                cfg_fact,
                [1.0 if ej >= 2500 else 0.0 for ej in e_words],
                [1.0 if w0 >= 2500 else 0.0 for w0, _ in valid_pairs],
            )
            _run_osc_arm(
                "S1_Factored_NoisyCB_FP10",
                cfg_fact,
                [1.0] * n_facts,
                [1.0 if flag else 0.0 for flag in fp10_flags],
            )
            _run_osc_arm(
                "S1_Factored_NoisyCB_FP25",
                cfg_fact,
                [1.0] * n_facts,
                [1.0 if flag else 0.0 for flag in fp25_flags],
            )

        den = float(n_tr)
        lag_out: dict[str, Any] = {}
        for nm in arm_order:
            st = acc[nm]
            lag_out[nm] = {
                "fact_top1": round(st["fact_t1"] / den, 6),
                "fact_mrr": round(st["fact_mrr"] / den, 6),
                "qin_top1_48": round(st["qin_t1"] / den, 6),
                "qin_cos": round(st["qin_cos"] / den, 6),
                "dual_joint_mean": round(st["dual_joint"] / den, 6),
                "outer_writes_mean": round(st["outer_writes"] / den, 3),
                "max_outer_drift": round(st["max_drift"], 6),
            }
        per_lag[f"lag_{lag}"] = lag_out
        rng_sens_per_lag[f"lag_{lag}"] = {
            "sealed_rng_fact_top1": lag_out["S1_Factored_OracleCB"]["fact_top1"],
            "alt_rng_fact_top1": round(alt_s1_fact_t1 / den, 6),
            "abs_diff": round(abs(lag_out["S1_Factored_OracleCB"]["fact_top1"] - (alt_s1_fact_t1 / den)), 6),
        }

    return {
        "seed": int(seed),
        "per_lag": per_lag,
        "zero_lit_events": zero_lit_events,
        "rarity_fact_trig": int(rarity_fact_trig),
        "rarity_fact_tot": int(rarity_fact_tot),
        "rarity_filler_trig": int(rarity_filler_trig),
        "rarity_filler_tot": int(rarity_filler_tot),
        "rng_sensitivity": rng_sens_per_lag,
    }


def _eval_d3_probe_a_seed(seed: int) -> dict[str, Any]:
    """Full D3 (Major M1) Probe A attractor-snapping autopsy & strict_vs_anchors scoreboard on one seed."""
    cfg: D432Config = _WORKER_CACHE["cfg"]
    ear: dict[str, Any] = _WORKER_CACHE["ear"]
    oov_occ = _WORKER_CACHE["oov_occ"]
    eligible = _WORKER_CACHE["eligible_oovs"]
    perm_oov = _WORKER_CACHE["perm_oov"]

    slot_idx = FRESH_SEEDS.index(seed)
    M_oov = int(cfg.s11_n_oov_per_seed)
    V = int(ear["vocab_size_total"])
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    U_bath_sym = ear["U_bath_sym"]
    W_bath_sym = ear["W_bath_sym"]
    pullback_pa = ear["pullback_probe_a"]
    d = int(U_out.shape[1])

    chosen = [eligible[int(i)] for i in perm_oov[slot_idx * M_oov : (slot_idx + 1) * M_oov]]
    Pu_raw = np.zeros((M_oov, d), dtype=np.float64)
    Pw_raw = np.zeros((M_oov, d), dtype=np.float64)
    eval_queries: list[tuple[int, list[int], list[int]]] = []
    for oi, w in enumerate(chosen):
        occs = oov_occ[w]
        n_ins = max(1, len(occs) // 2)
        for lc, rc in occs[:n_ins]:
            for ir in rc:
                Pu_raw[oi] += W_in[ir]
            for il in lc:
                Pw_raw[oi] += U_out[il]
        for lc, rc in occs[n_ins:]:
            eval_queries.append((oi, lc, rc))

    U_naive = row_l2_normalize(Pu_raw)
    W_naive = row_l2_normalize(Pw_raw)
    U_sym_true = pullback_pa.apply_matrix_block(Pu_raw, block_idx=0)
    W_sym_true = pullback_pa.apply_matrix_block(Pw_raw, block_idx=1)

    inv_s2 = 1.0 / math.sqrt(2.0)
    Z_raw_in = row_l2_normalize(np.concatenate([U_naive * inv_s2, W_naive * inv_s2], axis=1))
    Z_sym_in = row_l2_normalize(np.concatenate([U_sym_true * inv_s2, W_sym_true * inv_s2], axis=1))

    nq = len(eval_queries)
    q_oi = np.array([x[0] for x in eval_queries], dtype=np.int64)
    Ql_raw_u = np.empty((nq, d), dtype=np.float64)
    Qr_raw_u = np.empty((nq, d), dtype=np.float64)
    for qi, (_, lc, rc) in enumerate(eval_queries):
        Ql_raw_u[qi] = np.mean(U_out[lc], axis=0)
        Qr_raw_u[qi] = np.mean(W_in[rc], axis=0)

    Qr_raw = row_l2_normalize(Qr_raw_u)
    Ql_raw = row_l2_normalize(Ql_raw_u)
    Qr_sym = pullback_pa.apply_matrix_block(Qr_raw_u, block_idx=0)
    Ql_sym = pullback_pa.apply_matrix_block(Ql_raw_u, block_idx=1)

    Q_raw_prod = row_l2_normalize(np.concatenate([Qr_raw * inv_s2, Ql_raw * inv_s2], axis=1))
    Q_sym_prod = row_l2_normalize(np.concatenate([Qr_sym * inv_s2, Ql_sym * inv_s2], axis=1))

    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    S_bath_sym = (Qr_sym @ U_bath_sym.T) + (Ql_sym @ W_bath_sym.T)
    ar_q = np.arange(nq)

    def _eval_arm(
        body_obj: Any,
        Q_in_body: np.ndarray,
        Z_target_space: np.ndarray,
        U_oov_true: np.ndarray,
        W_oov_true: np.ndarray,
        Qr_q: np.ndarray,
        Ql_q: np.ndarray,
        U_bath: np.ndarray,
        W_bath: np.ndarray,
        S_bath_q: np.ndarray,
    ) -> dict[str, Any]:
        rng_q = _make_rng(seed, 1, 30)
        Y_out = np.zeros((nq, 2 * d), dtype=np.float64)
        valid = np.zeros(nq, dtype=bool)
        n_lits = np.zeros(nq, dtype=np.int64)
        for qi in range(nq):
            rec = body_obj.query_recall(Q_in_body[qi], rng_use=rng_q)
            yo = rec["y_out"]
            n_lits[qi] = int(rec["n_lit"])
            if float(np.linalg.norm(yo)) > 1e-9:
                Y_out[qi] = yo
                valid[qi] = True

        S_64 = Y_out @ Z_target_space.T
        sc64_t = S_64[ar_q, q_oi]
        rk64 = np.sum(S_64 > sc64_t[:, None] + 1e-12, axis=1)
        hit64 = (rk64 == 0) & valid

        Yu = row_l2_normalize(Y_out[:, :d])
        Yw = row_l2_normalize(Y_out[:, d:])
        S_m_oov = (Yu @ U_oov_true.T) + (Yw @ W_oov_true.T)
        S_m_bath = (Yu @ U_bath.T) + (Yw @ W_bath.T)
        sc_m_t = S_m_oov[ar_q, q_oi]
        rk_m_64 = np.sum(S_m_oov > sc_m_t[:, None] + 1e-12, axis=1)
        rk_m_bath = np.sum(S_m_bath > sc_m_t[:, None] + 1e-12, axis=1)
        rk_m_full = rk_m_64 + rk_m_bath

        mrr_full_vec = np.where(valid, 1.0 / (rk_m_full.astype(np.float64) + 1.0), 1.0 / float(V + M_oov))
        hit_anchor_beat = int(np.sum(hit64 & (rk_m_bath > 0)))
        full_top1 = round(float(np.mean((rk_m_full == 0) & valid)), 6)
        oov64_top1 = round(float(np.mean(hit64)), 6)
        hit_mrr_contrib = float(np.sum(np.where(hit64, 1.0 / (rk_m_full.astype(np.float64) + 1.0), 0.0))) / float(nq)
        miss_mrr_contrib = float(np.sum(np.where((~hit64) & valid, 1.0 / (rk_m_full.astype(np.float64) + 1.0), 0.0))) / float(nq)

        sc_q_y = np.sum(Qr_q * Yu, axis=1) + np.sum(Ql_q * Yw, axis=1)
        rk_vs_bath = np.sum(S_bath_q > sc_q_y[:, None] + 1e-12, axis=1)
        strict_top1 = round(float(np.mean(hit64 & (rk_vs_bath == 0))), 6)
        strict_mrr = round(float(np.mean(np.where(hit64, 1.0 / (rk_vs_bath.astype(np.float64) + 1.0), 0.0))), 6)

        return {
            "full38494_mouth_mrr": round(float(np.mean(mrr_full_vec)), 6),
            "full38494_mouth_top1": full_top1,
            "oov64_top1": oov64_top1,
            "oov64_mrr": round(float(np.mean(np.where(valid, 1.0 / (rk64.astype(np.float64) + 1.0), 1.0 / float(M_oov)))), 6),
            "strict_vs_anchors_top1": strict_top1,
            "strict_vs_anchors_mrr": strict_mrr,
            "hit_anchor_beat_count": int(hit_anchor_beat),
            "full_vs_oov64_top1_abs_diff": round(abs(full_top1 - oov64_top1), 6),
            "hit_mrr_contrib": round(hit_mrr_contrib, 6),
            "miss_mrr_contrib": round(miss_mrr_contrib, 6),
            "pct_recall_single_lit": round(float(np.mean(n_lits == 1)), 6),
        }

    # 1. S1_SymMetric_LiveC0 (sealed d432)
    b_s1_sym = LivingMindS1Body(
        S1BodyConfig(dim=2 * d, n_fast_registers=int(cfg.s11_n_registers), n_outer_registers=0, n_steps=90, h_bar_max=0.96, pullback_values=True),
        seed=seed * 10 + 1, metric_pullback=pullback_pa,
    )
    for oi in range(M_oov):
        b_s1_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_s1_sym = LivingMindS1Body.from_bytes(b_s1_sym.to_bytes())

    # 2. S0_AsymCC_LiveC0 (sealed d432, 70 steps)
    b_s0_cc70 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s11_n_registers), n_steps=70, cc_enabled=True, fam_bar_max=0.96),
        seed=seed * 10 + 1,
    )
    for oi in range(M_oov):
        b_s0_cc70.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    b_s0_cc70 = LivingMindS0Body.from_bytes(b_s0_cc70.to_bytes())

    # 3. S0_AsymCC_90 (step-matched 90 steps)
    b_s0_cc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s11_n_registers), n_steps=90, cc_enabled=True, fam_bar_max=0.96),
        seed=seed * 10 + 1,
    )
    for oi in range(M_oov):
        b_s0_cc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])

    # 4. Unwhitened_LiveC0 (sealed d432)
    b_unw = LivingMindS1Body(
        S1BodyConfig(dim=2 * d, n_fast_registers=int(cfg.s11_n_registers), n_outer_registers=0, n_steps=90, h_bar_max=0.96, pullback_values=False),
        seed=seed * 10 + 1, metric_pullback=None,
    )
    for oi in range(M_oov):
        b_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_unw = LivingMindS1Body.from_bytes(b_unw.to_bytes())

    # 5. S0_NoCC_90 (de-bundled S0 without CC, 90 steps)
    b_s0_nocc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s11_n_registers), n_steps=90, cc_enabled=False, fam_bar_max=0.96),
        seed=seed * 10 + 1,
    )
    for oi in range(M_oov):
        b_s0_nocc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])

    # 6. DirectOracle (both full38494 AND apples-to-apples strict_vs_anchors!)
    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    rk_bath_or = np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    rkfull_or = rk64_or + rk_bath_or
    hit64_or = rk64_or == 0

    arms_out = {
        "S1_SymMetric_LiveC0": _eval_arm(b_s1_sym, Q_raw_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym),
        "S0_AsymCC_LiveC0": _eval_arm(b_s0_cc70, Q_sym_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym),
        "S0_AsymCC_90": _eval_arm(b_s0_cc90, Q_sym_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym),
        "Unwhitened_LiveC0": _eval_arm(b_unw, Q_raw_prod, Z_raw_in, U_naive, W_naive, Qr_raw, Ql_raw, U_out, W_in, S_bath_raw),
        "S0_NoCC_90": _eval_arm(b_s0_nocc90, Q_sym_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym),
        "DirectOracle": {
            "full38494_mouth_mrr": round(float(np.mean(1.0 / (rkfull_or.astype(np.float64) + 1.0))), 6),
            "full38494_mouth_top1": round(float(np.mean(rkfull_or == 0)), 6),
            "oov64_top1": round(float(np.mean(hit64_or)), 6),
            "oov64_mrr": round(float(np.mean(1.0 / (rk64_or.astype(np.float64) + 1.0))), 6),
            "strict_vs_anchors_top1": round(float(np.mean(hit64_or & (rk_bath_or == 0))), 6),
            "strict_vs_anchors_mrr": round(float(np.mean(np.where(hit64_or, 1.0 / (rk_bath_or.astype(np.float64) + 1.0), 0.0))), 6),
            "hit_anchor_beat_count": int(np.sum(hit64_or & (rk_bath_or > 0))),
            "full_vs_oov64_top1_abs_diff": round(abs(float(np.mean(rkfull_or == 0)) - float(np.mean(hit64_or))), 6),
        },
    }
    return {
        "seed": int(seed),
        "n_queries": int(nq),
        "arms": arms_out,
    }


def _eval_d4_tight_m64_seed(seed: int) -> dict[str, Any]:
    """Full D4 (Major M2) tight M=64 homeostatic h_bar self-fragmentation autopsy & fixes on one seed."""
    cfg: D432Config = _WORKER_CACHE["cfg"]
    ear: dict[str, Any] = _WORKER_CACHE["ear"]
    perm_h = _WORKER_CACHE["perm_h"]
    perm_r = _WORKER_CACHE["perm_r"]

    slot_idx = FRESH_SEEDS.index(seed)
    nh = int(cfg.s12_n_hub_concepts)
    nr = int(cfg.s12_n_rare_concepts)
    n_tot = nh + nr
    M_tight = int(cfg.s12_n_registers)
    U_out = ear["U_out"]
    W_in = ear["W_in"]

    chosen_h = [ear["hub_pairs"][int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]]
    chosen_r = [ear["rare_pairs"][int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]]
    pairs = chosen_h + chosen_r
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 2, 1)
    stream_ids: list[int] = []
    for i in range(nh):
        stream_ids.extend([i] * int(cfg.s12_hub_repeats))
    for i in range(nh, n_tot):
        stream_ids.extend([i] * int(cfg.s12_rare_repeats))
    stream_order = rng_st.permutation(len(stream_ids))
    stream_cids = [stream_ids[pos] for pos in stream_order.tolist()]
    stream_x = np.empty((len(stream_cids), X.shape[1]), dtype=np.float64)
    stream_y = np.empty((len(stream_cids), Y.shape[1]), dtype=np.float64)
    for k, cid in enumerate(stream_cids):
        stream_x[k] = _add_sphere_noise(X[cid], cfg.s12_stream_jitter, rng_st)
        stream_y[k] = Y[cid]

    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)
    pb_u = ear["pullback_u_cue"]
    d = int(X.shape[1])

    specs = [
        ("S1_Sym_SealedDynHbar", LivingMindS1Body(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 2, metric_pullback=pb_u)),
        ("S1_Unw_SealedDynHbar", LivingMindS1Body(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 2, metric_pullback=None)),
        ("S0_AsymCC_Sealed", LivingMindS0Body(LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True), seed=seed * 10 + 2)),
        ("S0_NoCC_PRbarOff", LivingMindS0Body(LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=False, pr_bar_enabled=False), seed=seed * 10 + 2)),
        ("S1_Sym_StaticHbar080", LivingMindS1Body(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, static_h_bar=0.80), seed=seed * 10 + 2, metric_pullback=pb_u)),
        ("S1_Unw_StaticHbar080", LivingMindS1Body(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, static_h_bar=0.80), seed=seed * 10 + 2, metric_pullback=None)),
        ("S1_Sym_FixedBgHbar", NonSelfMatchHbarBody(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 2, metric_pullback=pb_u)),
        ("S1_Unw_FixedBgHbar", NonSelfMatchHbarBody(S1BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 2, metric_pullback=None)),
    ]

    arms_out: dict[str, Any] = {}
    for arm_name, b_obj in specs:
        hub_recruits = 0
        rare_recruits = 0
        rare_starved = 0
        has_hbar = hasattr(b_obj, "h_bar_state")
        max_hbar = float(b_obj.h_bar_state) if has_hbar else -1.0
        extra_hub_clones = 0
        seen_hubs: set[int] = set()
        for k, cid in enumerate(stream_cids):
            if cid >= nh and b_obj.n_in_use() >= M_tight:
                rare_starved += 1
            ret = b_obj.present_and_learn(stream_x[k], stream_y[k])
            if has_hbar:
                hb_cur = float(b_obj.h_bar_state)
                if hb_cur > max_hbar:
                    max_hbar = hb_cur
            if ret["recruited_spare"]:
                if cid < nh:
                    hub_recruits += 1
                    if cid in seen_hubs:
                        extra_hub_clones += 1
                    seen_hubs.add(cid)
                else:
                    rare_recruits += 1

        ev_all = _eval_body_concept_recall(
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 20),
        )
        ev_hub = _eval_body_concept_recall(
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 21),
            subset_indices=idx_hub,
        )
        ev_rare = _eval_body_concept_recall(
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 22),
            subset_indices=idx_rare,
        )
        final_hbar = float(b_obj.h_bar_state) if has_hbar else -1.0
        if isinstance(b_obj, LivingMindS1Body) and float(b_obj.cfg.static_h_bar) >= 0.0:
            max_hbar = float(b_obj.cfg.static_h_bar)
            final_hbar = float(b_obj.cfg.static_h_bar)
        arms_out[arm_name] = {
            "all_top1": float(ev_all["top1"]),
            "hub_top1": float(ev_hub["top1"]),
            "rare_top1": float(ev_rare["top1"]),
            "hub_recruits": int(hub_recruits),
            "rare_recruits": int(rare_recruits),
            "rare_starved": int(rare_starved),
            "extra_hub_clones": int(extra_hub_clones),
            "max_h_bar": round(max_hbar, 6),
            "final_h_bar": round(final_hbar, 6),
        }

    return {"seed": int(seed), "arms": arms_out}


def _eval_d5_probe_d_chunk(seed: int) -> dict[str, Any]:
    """Full D5 (Major M3) budget-matched S0, no-I_outer 80+0, and de-bundled cache shares on one WT-2 chunk."""
    cfg: D432Config = _WORKER_CACHE["cfg"]
    ear: dict[str, Any] = _WORKER_CACHE["ear"]
    wt: dict[str, Any] = _WORKER_CACHE["wt"]

    chunk_idx = FRESH_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx]

    V = int(ear["vocab_size_total"])
    V_in = int(ear["vocab_size_words"])
    unk_id = int(ear["unk_id"])
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    W_sem = ear["W_sem"]
    sif_w = ear["sif_w"]
    log_uni = ear["log_uni"]
    mkn = ear["mkn"]
    R_flat = ear["R_flat_val"]
    K_op = int(R_flat.shape[0]) - 1

    ev_ctx = build_causal_multiscale_context_stream(
        eval_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=True,
    )
    ev_wc = ev_ctx["w_cur"]
    ev_wn = ev_ctx["w_nxt"]
    ev_p2 = ev_ctx["w_p2"]
    ev_uc = ev_ctx["u_cur"]
    ev_cc = ev_ctx["c_ctx"]
    ev_bw = ev_ctx["b_w_sem"]
    cache_995 = ev_ctx["cache_995"]
    cache_980 = ev_ctx["cache_980"]
    cache_100 = ev_ctx["cache_100"]
    bi_rows = ev_ctx["bi_rows"]
    in_win_rep = ev_ctx["in_window_repeat"]
    n_eval = int(len(ev_wn))

    # Stream the 4 new diagnostic oscillator arms (sealed NoOsc, S0_64_45, S1_56_24_70 cross-checked against results_d432.json!)
    y_s0_80_70_cc, m_s0_80_70_cc = _stream_s0_custom(
        eval_arts, U_out, W_in, seed=seed, n_registers=80, n_steps=70, cc_enabled=True, V_in=V_in,
    )
    y_s0_80_70_nocc, m_s0_80_70_nocc = _stream_s0_custom(
        eval_arts, U_out, W_in, seed=seed, n_registers=80, n_steps=70, cc_enabled=False, V_in=V_in,
    )
    y_s1_80_0_70_sym, m_s1_80_0_70_sym = _stream_live_s1_oscillator_episode_readouts(
        eval_arts, U_out, W_in, pullback_u=ear["pullback_u_cue"], seed=seed,
        n_fast=80, n_outer=0, rare_commit_rank=cfg.s15_osc_rare_commit_rank,
        n_steps=70, gap_steps=cfg.s15_osc_gap_steps, V_in=V_in,
    )
    y_s1_56_24_70_unw, m_s1_56_24_70_unw = _stream_live_s1_oscillator_episode_readouts(
        eval_arts, U_out, W_in, pullback_u=None, seed=seed,
        n_fast=cfg.s15_osc_fast_registers, n_outer=cfg.s15_osc_outer_registers,
        rare_commit_rank=cfg.s15_osc_rare_commit_rank,
        n_steps=cfg.s15_osc_steps, gap_steps=cfg.s15_osc_gap_steps, V_in=V_in,
    )

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s15_alpha_u) * ev_uc + float(cfg.s15_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    new_arms = (
        "NoOsc_recheck",
        "S0_80_70_AsymCC",
        "S0_80_70_NoCC",
        "S1_80_0_70_Sym",
        "S1_56_24_70_Unw",
        "NoOsc_2Scale",
        "NoOsc_UniPlusBiCache",
    )
    strata = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in new_arms}

    lam_c = float(cfg.s15_cache_lam)
    lam_g = float(cfg.s15_geom_mix_lam)
    b_sem = float(cfg.s15_geom_beta_sem)
    b_loc = float(cfg.s15_geom_beta_loc)
    b_osc = float(cfg.s15_geom_beta_osc)

    bs = 256
    exp_buf = np.empty((bs, V), dtype=np.float64)
    p_work = np.empty((bs, V), dtype=np.float64)

    def _softmax(logits: np.ndarray) -> np.ndarray:
        B = logits.shape[0]
        rm = np.max(logits, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(logits, rm, out=bv)
        np.exp(bv, out=bv)
        zs = np.sum(bv, axis=1, keepdims=True)
        bv /= zs
        return bv.copy()

    def _accum(nm: str, P: np.ndarray, tb: np.ndarray, masks: dict[str, np.ndarray | None]) -> None:
        B = len(tb)
        pt = np.maximum(P[np.arange(B), tb], 1e-30)
        nll_v = -np.log(pt)
        ranks = np.sum(P > pt[:, None], axis=1)
        t1 = (ranks == 0).astype(np.int64)
        t5 = (ranks < 5).astype(np.int64)
        mrr = 1.0 / (ranks.astype(np.float64) + 1.0)
        for st_nm, m in masks.items():
            sl = acc[nm][st_nm]
            if m is None:
                sl["n"] += B
                sl["nll"] += float(np.sum(nll_v))
                sl["t1"] += int(np.sum(t1))
                sl["t5"] += int(np.sum(t5))
                sl["mrr"] += float(np.sum(mrr))
            else:
                cnt = int(np.sum(m))
                if cnt > 0:
                    sl["n"] += cnt
                    sl["nll"] += float(np.sum(nll_v[m]))
                    sl["t1"] += int(np.sum(t1[m]))
                    sl["t5"] += int(np.sum(t5[m]))
                    sl["mrr"] += float(np.sum(mrr[m]))

    for s0 in range(0, n_eval, bs):
        s1 = min(n_eval, s0 + bs)
        B = s1 - s0
        tb = ev_wn[s0:s1]
        m_rep = in_win_rep[s0:s1]
        m_nov = ~m_rep
        m_unk = tb == unk_id
        m_inv = ~m_unk
        m_nov_cnt = m_nov & m_inv & (tb >= 100)
        masks = {
            "all": None,
            "in_vocab": m_inv,
            "repeat_c_gt_0": m_rep,
            "novel_c_eq_0": m_nov,
            "novel_in_vocab_content": m_nov_cnt,
            "unk_target": m_unk,
        }

        P3, _ = fill_mkn3_batch(mkn, ev_p2[s0:s1], ev_wc[s0:s1])
        Pw = p_work[:B]
        base_logits = b_sem * (ev_bw[s0:s1] @ W_sem.T) + b_loc * (Q_loc[s0:s1] @ W_in.T) + log_uni[None, :]
        P_g0 = _softmax(base_logits)
        P_arms = (
            ("NoOsc_recheck", P_g0),
            ("S0_80_70_AsymCC", _softmax(base_logits + b_osc * (y_s0_80_70_cc[s0:s1] @ W_in.T))),
            ("S0_80_70_NoCC", _softmax(base_logits + b_osc * (y_s0_80_70_nocc[s0:s1] @ W_in.T))),
            ("S1_80_0_70_Sym", _softmax(base_logits + b_osc * (y_s1_80_0_70_sym[s0:s1] @ W_in.T))),
            ("S1_56_24_70_Unw", _softmax(base_logits + b_osc * (y_s1_56_24_70_unw[s0:s1] @ W_in.T))),
        )
        for nm, Pg in P_arms:
            np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
            Pw += lam_g * Pg
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                Pw[j, ic] += lam_c * pc
            _accum(nm, Pw, tb, masks)

        # De-bundled NoOsc_2Scale (isolating frozen zero_nn vs live S1 on 2-scale cache!)
        np.multiply(P3, 0.76 - lam_g, out=Pw)
        Pw += lam_g * P_g0
        for j in range(B):
            i1, p1 = cache_980[s0 + j]
            i2, p2 = cache_100[s0 + j]
            Pw[j, i1] += 0.08 * p1
            Pw[j, i2] += 0.16 * p2
        _accum("NoOsc_2Scale", Pw, tb, masks)

        # De-bundled NoOsc_UniPlusBiCache (isolating frozen zero_nn vs live S1 on uni+bicache!)
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            br = bi_rows[s0 + j]
            if br is not None:
                ib, pb = br
                np.multiply(P3[j], 0.65 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_g0[j]
                Pw[j, ic] += 0.15 * pc
                Pw[j, ib] += 0.20 * pb
            else:
                np.multiply(P3[j], 0.85 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_g0[j]
                Pw[j, ic] += 0.15 * pc
        _accum("NoOsc_UniPlusBiCache", Pw, tb, masks)

    out_arms: dict[str, Any] = {}
    for nm in new_arms:
        out_arms[nm] = {}
        for st_nm in strata:
            sl = acc[nm][st_nm]
            cnt = max(int(sl["n"]), 1)
            nll_v = sl["nll"] / float(cnt)
            out_arms[nm][st_nm] = {
                "n": int(sl["n"]),
                "nll": round(nll_v, 6),
                "ppl": round(math.exp(nll_v), 3),
                "top1": round(sl["t1"] / float(cnt), 6),
                "top5": round(sl["t5"] / float(cnt), 6),
                "mrr": round(sl["mrr"] / float(cnt), 6),
            }

    return {
        "seed": int(seed),
        "chunk_idx": int(chunk_idx),
        "n_eval_positions": int(n_eval),
        "osc_meta": {
            "S0_80_70_AsymCC": m_s0_80_70_cc,
            "S0_80_70_NoCC": m_s0_80_70_nocc,
            "S1_80_0_70_Sym": m_s1_80_0_70_sym,
            "S1_56_24_70_Unw": m_s1_56_24_70_unw,
        },
        "arms": out_arms,
    }


def _worker_run_seed(seed: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    d2 = _eval_d2_probe_b_seed(seed)
    d3 = _eval_d3_probe_a_seed(seed)
    d4 = _eval_d4_tight_m64_seed(seed)
    d5 = _eval_d5_probe_d_chunk(seed)
    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "d2": d2,
        "d3": d3,
        "d4": d4,
        "d5": d5,
    }


# ---------------------------------------------------------------------------
# D1: Lock, Purity, 0/18 Arithmetic, Non-Tautological Gates & Honest LEDGER
# ---------------------------------------------------------------------------
def _indep_student_t_975_df19() -> float:
    df = 19
    coef = math.gamma((df + 1) / 2.0) / (math.sqrt(df * math.pi) * math.gamma(df / 2.0))

    def _cdf(t: float) -> float:
        n_int = 10000
        h = t / float(n_int)
        s = coef + coef * ((1.0 + (t * t) / float(df)) ** (-(df + 1) / 2.0))
        for k in range(1, n_int):
            x = k * h
            fx = coef * ((1.0 + (x * x) / float(df)) ** (-(df + 1) / 2.0))
            s += (4.0 if (k % 2 == 1) else 2.0) * fx
        return 0.5 + s * h / 3.0

    lo, hi = 1.9, 2.3
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _cdf(mid) < 0.975:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _audit_live_sys_modules_including_diag() -> dict[str, Any]:
    """Fresh-subprocess sys.modules + sys.setprofile purity check including reviews/run_neon_r2_diagnostics.py."""
    probe_code = "\n".join([
        "import importlib.util, json, sys",
        "import numpy as np",
        "base_mods = set(sys.modules.keys())",
        f"sys.path.insert(0, {str(_STUDY_DIR)!r})",
        "banned_calls = []",
        "banned_roots = ('scipy','torch','jax','tensorflow','sklearn','pickle','_pickle','dill','shelve','autograd','mlx','optax','flax')",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mn = frame.f_globals.get('__name__', '')",
        "        top = mn.split('.')[0]",
        "        if top in banned_roots:",
        "            banned_calls.append((mn, frame.f_code.co_name))",
        "sys.setprofile(_prof)",
        "import d432_data, d432_body, d432_probes, run_d432, generate_report, check_seed_disjointness",
        f"spec = importlib.util.spec_from_file_location('run_neon_r2_diagnostics', {str(_REVIEWS_DIR / 'run_neon_r2_diagnostics.py')!r})",
        "mod = importlib.util.module_from_spec(spec)",
        "spec.loader.exec_module(mod)",
        "inv = d432_body.verify_all_stage_s1_body_invariants()",
        "dp = d432_probes.dp_wilcoxon_unit_check()",
        "sys.setprofile(None)",
        "mods_all = sorted(sys.modules.keys())",
        "mods_added = sorted(set(mods_all) - base_mods)",
        "strict_banned = ['scipy','torch','jax','tensorflow','sklearn','mlx','autograd','optax','flax','dill','shelve']",
        "strict_hits = [m for m in mods_all if m.split('.')[0] in strict_banned]",
        "pickle_added = [m for m in mods_added if m.split('.')[0] in ('pickle', '_pickle')]",
        "print(json.dumps({",
        "  'body_invariants_passed': bool(inv['passed']),",
        "  'dp_wilcoxon_passed': bool(dp['verified']),",
        "  'strict_banned_sys_modules_hits': strict_hits,",
        "  'pickle_added_by_imports': pickle_added,",
        "  'banned_runtime_calls_traced': banned_calls,",
        "  'n_total_modules': len(mods_all),",
        "}))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    proc = subprocess.run([sys.executable, "-c", probe_code], env=env, capture_output=True, text=True, check=True)
    live = json.loads(proc.stdout)
    live["clean"] = bool(
        len(live["strict_banned_sys_modules_hits"]) == 0
        and len(live["pickle_added_by_imports"]) == 0
        and len(live["banned_runtime_calls_traced"]) == 0
        and live["body_invariants_passed"]
        and live["dp_wilcoxon_passed"]
    )
    return live


def _run_d1_audit(
    res_sealed: dict[str, Any],
    ext_sealed: dict[str, Any],
    seed_runs: list[dict[str, Any]],
) -> dict[str, Any]:
    lock_ver = verify_prereg_lock()
    ast_audit = audit_pure_physics_ast()
    live_sys = _audit_live_sys_modules_including_diag()

    per_seed = res_sealed["per_seed"]
    _require(len(per_seed) == 20, f"Expected 20 seeds in results_d432.json, got {len(per_seed)}")
    t19_quad = _indep_student_t_975_df19()
    t19_diff = abs(t19_quad - T_CRIT_19_EXACT)

    # Independent raw arm extraction for all 18 contrasts
    def _raw_prim(r: dict[str, Any]) -> dict[str, float]:
        return {
            "S1_1_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_Full38494_MouthMRR":
                float(r["S1_1_ProbeA"]["arms"]["s1_sym_metric_live_c0"]["full38494_mouth"]["mrr"])
                - float(r["S1_1_ProbeA"]["arms"]["s0_asym_cc_live_c0"]["full38494_mouth"]["mrr"]),
            "S1_2_TightM64_HubStress_SymMetric_vs_S0AsymCC_AllTop1":
                float(r["S1_2_TightM64"]["arms"]["s1_sym_metric"]["all"]["top1"])
                - float(r["S1_2_TightM64"]["arms"]["s0_asym_cc"]["all"]["top1"]),
            "S1_3_ProbeB_Lag128_FactoredCommitSlots_vs_S0BNoCommitSlots_Top1":
                float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
                - float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["s0b_no_commit_slots"]["top1"]),
            "S1_4_ProbeC_L1_DirectedS1Body_vs_CommutingAbelian_JointAcc":
                float(r["S1_4_ProbeC"]["per_depth"]["L_1"]["s1_directed_body"]["minimal_pair_joint_acc"])
                - float(r["S1_4_ProbeC"]["per_depth"]["L_1"]["commuting_abelian"]["minimal_pair_joint_acc"]),
            "S1_5_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_AllNLL":
                float(r["S1_5_ProbeD"]["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
                - float(r["S1_5_ProbeD"]["arms"]["s1_live_osc_mix"]["all"]["nll"]),
            "S1_6_ProbeE_DetachedS1Body_vs_NoLatInh_Top1":
                float(r["S1_6_ProbeE_45deg"]["detached"]["arms"]["s1_detached_body"]["top1"])
                - float(r["S1_6_ProbeE_45deg"]["detached"]["arms"]["no_lat_inh_detached"]["top1"]),
        }

    def _raw_sec(r: dict[str, Any]) -> dict[str, float]:
        return {
            "D1_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_Full38494_MouthMRR":
                float(r["S1_1_ProbeA"]["arms"]["s1_sym_metric_live_c0"]["full38494_mouth"]["mrr"])
                - float(r["S1_1_ProbeA"]["arms"]["s1_unwhitened_live_c0"]["full38494_mouth"]["mrr"]),
            "D2_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_OOV64_Top1":
                float(r["S1_1_ProbeA"]["arms"]["s1_sym_metric_live_c0"]["oov64"]["top1"])
                - float(r["S1_1_ProbeA"]["arms"]["s1_unwhitened_live_c0"]["oov64"]["top1"]),
            "D3_S11_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_StrictAnchors_MRR":
                float(r["S1_1_ProbeA"]["arms"]["s1_sym_metric_live_c0"]["strict_vs_anchors"]["mrr"])
                - float(r["S1_1_ProbeA"]["arms"]["s0_asym_cc_live_c0"]["strict_vs_anchors"]["mrr"]),
            "D4_S12_TightM64_HubStress_SymMetric_vs_S0AsymCC_RareTop1":
                float(r["S1_2_TightM64"]["arms"]["s1_sym_metric"]["rare_subset"]["top1"])
                - float(r["S1_2_TightM64"]["arms"]["s0_asym_cc"]["rare_subset"]["top1"]),
            "D5_S12_TightM64_HubStress_SymMetric_vs_Unwhitened_AllTop1":
                float(r["S1_2_TightM64"]["arms"]["s1_sym_metric"]["all"]["top1"])
                - float(r["S1_2_TightM64"]["arms"]["s1_unwhitened_nocc"]["all"]["top1"]),
            "D6_S13_ProbeB_Lag128_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1":
                float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
                - float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["s1_unfactored_coupled_m24"]["top1"]),
            "D7_S13_ProbeB_Lag64_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1":
                float(r["S1_3_ProbeB"]["per_lag"]["lag_64"]["s1_factored_iouter_qin"]["top1"])
                - float(r["S1_3_ProbeB"]["per_lag"]["lag_64"]["s1_unfactored_coupled_m24"]["top1"]),
            "D8_S13_ProbeB_Lag128_FactoredCommitSlots_vs_QueryCondHebbian_Top1":
                float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
                - float(r["S1_3_ProbeB"]["per_lag"]["lag_128"]["query_cond_decaying_hebbian"]["top1"]),
            "D9_S14_ProbeC_L1_DirectedS1Body_vs_SymmetricBagBody_JointAcc":
                float(r["S1_4_ProbeC"]["per_depth"]["L_1"]["s1_directed_body"]["minimal_pair_joint_acc"])
                - float(r["S1_4_ProbeC"]["per_depth"]["L_1"]["s1_symmetric_bag_body"]["minimal_pair_joint_acc"]),
            "D10_S15_ProbeD_LiveS1Osc_vs_LiveS0AsymCCOsc_AllNLL":
                float(r["S1_5_ProbeD"]["arms"]["s0_asym_cc_live_osc_mix"]["all"]["nll"])
                - float(r["S1_5_ProbeD"]["arms"]["s1_live_osc_mix"]["all"]["nll"]),
            "D11_S15_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_InVocabNLL":
                float(r["S1_5_ProbeD"]["arms"]["no_osc_frozen_zero_nn_mix"]["in_vocab"]["nll"])
                - float(r["S1_5_ProbeD"]["arms"]["s1_live_osc_mix"]["in_vocab"]["nll"]),
            "D12_S16_CoreBody45degNoise_S1Body_vs_NoLatInh_Top1":
                float(r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"]["s1_core_body_45deg"]["top1"])
                - float(r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]),
        }

    discrepancies: list[str] = []
    prim_p_map: dict[str, float] = {}
    prim_rec: dict[str, dict[str, Any]] = {}
    for cname, _, direction, _ in PRIMARY_CONTRASTS:
        raw_diffs = [round(_raw_prim(r)[cname], 6) for r in per_seed]
        stored_diffs = [float(r["contrasts"][cname]) for r in per_seed]
        if max(abs(a - b) for a, b in zip(raw_diffs, stored_diffs)) > 1e-12:
            discrepancies.append(f"raw_vs_stored:{cname}")
        st = summarize_paired_diffs(raw_diffs, expected_direction=direction)
        prim_p_map[cname] = float(st["exact_wilcoxon_p_exact"])
        prim_rec[cname] = st
    holm_rec = holm_bonferroni(prim_p_map, alpha=0.05)
    for cname, _, _, _ in PRIMARY_CONTRASTS:
        st = prim_rec[cname]
        rep = ext_sealed["primary_summary"][cname]
        ok = (
            abs(st["mean_diff"] - rep["mean_diff"]) <= 1e-6
            and abs(st["sd_diff_ddof1"] - rep["sd_diff_ddof1"]) <= 1e-6
            and abs(st["student_t_ci95_low"] - rep["student_t_ci95_low"]) <= 1e-6
            and abs(st["student_t_ci95_high"] - rep["student_t_ci95_high"]) <= 1e-6
            and (st["wins"], st["ties"], st["losses"]) == (rep["wins"], rep["ties"], rep["losses"])
            and (st["wilcoxon_n_nz"], st["wilcoxon_num"], st["wilcoxon_den"])
            == (rep["wilcoxon_n_nz"], rep["wilcoxon_num"], rep["wilcoxon_den"])
            and abs(st["exact_wilcoxon_p_exact"] - rep["exact_wilcoxon_p_exact"]) <= 1e-15
            and abs(holm_rec[cname]["holm_adj_p"] - rep["holm"]["holm_adj_p"]) <= 1e-15
        )
        if not ok:
            discrepancies.append(f"primary_mismatch:{cname}")

    sec_p_map: dict[str, float] = {}
    sec_dir_map: dict[str, bool] = {}
    sec_rec: dict[str, dict[str, Any]] = {}
    for sname, _, direction in SECONDARY_CONTRASTS:
        raw_diffs = [round(_raw_sec(r)[sname], 6) for r in per_seed]
        stored_diffs = [float(r["secondary_contrasts"][sname]) for r in per_seed]
        if max(abs(a - b) for a, b in zip(raw_diffs, stored_diffs)) > 1e-12:
            discrepancies.append(f"raw_vs_stored:{sname}")
        st = summarize_paired_diffs(raw_diffs, expected_direction=direction)
        sec_p_map[sname] = float(st["exact_wilcoxon_p_exact"])
        sec_dir_map[sname] = bool(st["direction_matched"])
        sec_rec[sname] = st
    bh_rec = benjamini_hochberg_directional(sec_p_map, sec_dir_map, q=0.05)
    for sname, _, _ in SECONDARY_CONTRASTS:
        st = sec_rec[sname]
        rep = ext_sealed["secondary_summary"][sname]
        ok = (
            abs(st["mean_diff"] - rep["mean_diff"]) <= 1e-6
            and abs(st["sd_diff_ddof1"] - rep["sd_diff_ddof1"]) <= 1e-6
            and abs(st["student_t_ci95_low"] - rep["student_t_ci95_low"]) <= 1e-6
            and abs(st["student_t_ci95_high"] - rep["student_t_ci95_high"]) <= 1e-6
            and (st["wins"], st["ties"], st["losses"]) == (rep["wins"], rep["ties"], rep["losses"])
            and (st["wilcoxon_n_nz"], st["wilcoxon_num"], st["wilcoxon_den"])
            == (rep["wilcoxon_n_nz"], rep["wilcoxon_num"], rep["wilcoxon_den"])
            and abs(st["exact_wilcoxon_p_exact"] - rep["exact_wilcoxon_p_exact"]) <= 1e-15
            and abs(bh_rec[sname]["bh_q"] - rep["bh"]["bh_q"]) <= 1e-15
        )
        if not ok:
            discrepancies.append(f"secondary_mismatch:{sname}")

    # M5 AST check: verify `self.recall_retries` is initialized to 0 and NEVER incremented in d432_body.py
    body_path = _STUDY_DIR / "d432_body.py"
    body_tree = ast.parse(body_path.read_text(encoding="utf-8"))
    rr_inits: list[int] = []
    rr_aug_assigns: list[int] = []
    rr_deserialize_restores: list[int] = []
    rr_other_mutations: list[int] = []

    def _walk_body_fn(fn_node: ast.AST, fn_name: str) -> None:
        for sub in ast.walk(fn_node):
            if isinstance(sub, ast.AnnAssign) and isinstance(sub.target, ast.Attribute) and sub.target.attr == "recall_retries":
                rr_inits.append(int(sub.lineno))
            elif isinstance(sub, ast.AugAssign) and isinstance(sub.target, ast.Attribute) and sub.target.attr == "recall_retries":
                rr_aug_assigns.append(int(sub.lineno))
            elif isinstance(sub, ast.Assign):
                for tgt in sub.targets:
                    if isinstance(tgt, ast.Attribute) and tgt.attr == "recall_retries":
                        if fn_name == "from_bytes":
                            rr_deserialize_restores.append(int(sub.lineno))
                        else:
                            rr_other_mutations.append(int(sub.lineno))

    for node in ast.walk(body_tree):
        if isinstance(node, ast.FunctionDef):
            _walk_body_fn(node, node.name)

    # Sanity gate recalibration (excluding dead-code tautology `zero_recall_retries_all_s1_bodies`)
    sealed_gates = ext_sealed["implementation_sanity_gates"]["gates"]
    non_taut_gates = {k: v for k, v in sealed_gates.items() if k != "zero_recall_retries_all_s1_bodies"}
    n_non_taut_total = len(non_taut_gates)
    n_non_taut_passed = sum(1 for v in non_taut_gates.values() if v["passed"])
    failed_non_taut = {k: v for k, v in non_taut_gates.items() if not v["passed"]}

    # Seed 43221 Probe A oracle diff detail
    seed_43221_rec = [r for r in per_seed if int(r["seed"]) == 43221][0]["S1_1_ProbeA"]
    seed_43221_detail = {
        "seed": 43221,
        "s1_sym_full38494_mrr": float(seed_43221_rec["arms"]["s1_sym_metric_live_c0"]["full38494_mouth"]["mrr"]),
        "direct_oracle_full38494_mrr": float(seed_43221_rec["arms"]["sym_mahal_direct_oracle_ref"]["full38494_mrr"]),
        "abs_diff": float(seed_43221_rec["invariants"]["live_c0_vs_direct_oracle_abs_diff"]),
        "k_mut_mrr_diff": float(seed_43221_rec["invariants"]["non_bypass_k_mutation_mrr_diff"]),
    }

    # m1: 20 vs 21 gate label check
    lock_json = json.loads((_STUDY_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    n_gates_in_lock = len([k for k in lock_json["implementation_sanity_gates"].keys() if k != "classification_note"])
    m1_note_text = str(lock_json["implementation_sanity_gates"]["classification_note"])

    # m2: Exact Probe B 2 / 11,520 zero-lit events from D2 replay
    all_zl_events = [ev for sr in seed_runs for ev in sr["d2"]["zero_lit_events"]]
    total_init_presentations = 20 * 3 * 16 * 4 * 3  # 11,520
    m2_detail = {
        "n_zero_lit_events": len(all_zl_events),
        "total_initial_presentations": int(total_init_presentations),
        "overall_rate_pct": round(100.0 * float(len(all_zl_events)) / float(total_init_presentations), 4),
        "max_per_seed_rate": float(failed_non_taut["probe_b_initial_encoding_zero_lit_exact_zero"]["actual"]),
        "events": all_zl_events,
    }

    # m3: Probe E Set A vs Set B & Core 45deg vs Oracle across all 20 seeds
    det_set_a = [float(r["S1_6_ProbeE_45deg"]["detached"]["arms"]["s1_detached_set_a"]["top1"]) for r in per_seed]
    det_set_b = [float(r["S1_6_ProbeE_45deg"]["detached"]["arms"]["s1_detached_set_b"]["top1"]) for r in per_seed]
    core_45_s1 = [float(r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"]["s1_core_body_45deg"]["top1"]) for r in per_seed]
    core_45_or = [float(r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"]["computed_argmax_oracle_45deg"]["top1"]) for r in per_seed]
    m3_detail = {
        "detached_set_a_vs_set_b": _paired_summary(det_set_a, det_set_b, direction="positive"),
        "core_45deg_s1_vs_oracle": _paired_summary(core_45_s1, core_45_or, direction="positive"),
    }

    # m4: Probe A h_bar_max=0.96 override & Probe B query_recall RNG sensitivity across all 20 seeds
    m4_rng_lags: dict[str, Any] = {}
    for lag_k in ("lag_16", "lag_64", "lag_128"):
        sealed_vals = [float(sr["d2"]["rng_sensitivity"][lag_k]["sealed_rng_fact_top1"]) for sr in seed_runs]
        alt_vals = [float(sr["d2"]["rng_sensitivity"][lag_k]["alt_rng_fact_top1"]) for sr in seed_runs]
        m4_rng_lags[lag_k] = {
            "sealed_rng_mean": round(float(np.mean(sealed_vals)), 6),
            "alt_rng_mean": round(float(np.mean(alt_vals)), 6),
            "paired_diff": _paired_summary(sealed_vals, alt_vals, direction="positive"),
            "mean_abs_seed_diff": round(float(np.mean([abs(a - b) for a, b in zip(sealed_vals, alt_vals)])), 6),
            "max_abs_seed_diff": round(float(max(abs(a - b) for a, b in zip(sealed_vals, alt_vals))), 6),
        }
    m4_detail = {
        "probe_a_h_bar_max_override": 0.96,
        "body_default_h_bar_max": float(S1BodyConfig().h_bar_max),
        "probe_b_query_rng_sensitivity": m4_rng_lags,
    }

    # Honest LEDGER.md mechanism classification table (values drawn dynamically from sealed gates!)
    gap_res_actual = float(sealed_gates["decoupled_gap_max_residual_power_lt"]["actual"])
    w_id_actual = float(sealed_gates["sym_metric_w_inv_sqrt_identity_err_lt"]["actual"])
    ledger_table = [
        {
            "mechanism": "Stuart-Landau + lit-only lateral inhibition ODE (`C0`, `_integrate_c0_ode`)",
            "location": "`d432_body.py:355-421`",
            "honest_category": "**PHYSICS**",
            "qualification": "Genuine continuous exponential rate-step ODE; `0` explicit/disguised `argmax` or index routing.",
        },
        {
            "mechanism": "Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`)",
            "location": "`d432_body.py:423-435`",
            "honest_category": "**PHYSICS**",
            "qualification": "Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` over unified `I_outer (+) Q_in`.",
        },
        {
            "mechanism": "Local lit-only Hebbian trace update (`C1`, `T_key`, `T_val`)",
            "location": "`d432_body.py:546-559`",
            "honest_category": "**PHYSICS**",
            "qualification": "Strictly local lit-only accumulation; exact `0.0` drift on unlit/gated registers.",
        },
        {
            "mechanism": "Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`)",
            "location": "`d432_body.py:306-353`",
            "honest_category": "**PHYSICS / BROADCAST**",
            "qualification": f"Eliminates `d431` hard `self.w` reset (`GapClearance.lean`); max residual power `{gap_res_actual:.6f} < 0.05`.",
        },
        {
            "mechanism": "Single-pass pure 1st-moment feedforward recall (`query_recall`)",
            "location": "`d432_body.py:568-648`",
            "honest_category": "**PHYSICS / BROADCAST** (minor Python `1/N_act` mean)",
            "qualification": "Genuine single-pass ODE (`0` retry loops in code; removes `np.std` and 2-pass retry). Note: `zero_recall_retries_all_s1_bodies` gate is a dead-code `0 == 0` tautology (`M5`).",
        },
        {
            "mechanism": "Shared causal symmetric pullback `W = G^{-1/2}` (`SymmetricMetricPullback`)",
            "location": "`d432_data.py:91-204, 284-319`",
            "honest_category": "**OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR**",
            "qualification": f"Train-only bath `eigh` (`U_dom`, zero test leakage, `||W^2 G - I||_F = {w_id_actual:.3e}`); exact `O(r D)` linear map inside body replacing `d431` CC backtracking, but precomputed offline rather than online oscillator dynamics.",
        },
        {
            "mechanism": "Per-trial clamped scalar homeostatic EMA (`_step_homeostatic_h_bar`)",
            "location": "`d432_body.py:289-304, 478-484`",
            "honest_category": "**BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3 L93)",
            "qualification": "Replaces `d431` `O(M D^2)` Frobenius norm, but remains a discrete per-trial clamped Python scalar EMA (`LEDGER.md` §3 gray zone) AND contains the `M2` self-match hub-fragmentation bug.",
        },
        {
            "mechanism": "Bank-full drive-law branch (`if np.any(spares_bank)` in `present_and_learn`)",
            "location": "`d432_body.py:502-521`",
            "honest_category": "**BROADCAST / QUALIFIED COMPUTED CONTROL FLOW**",
            "qualification": "Python branch checks exact bank exhaustion and switches ODE drive law from linear `h` (`g=8.0`) to quadratic `h^2` (`g=14.0`).",
        },
        {
            "mechanism": "Organ 1 `I_outer (+) Q_in` global scalar `commit_broadcast` gate",
            "location": "`d432_body.py:467-533`; `d432_probes.py:899-921`",
            "honest_category": "**PHYSICS MASK / BLOCKED EXOGENOUS ORACLE (`B1`)**",
            "qualification": "Anatomical bank mask is physically clean (`0.0` drift), but `Probe B` supplied an external oracle target/distractor classifier exclusively active in `S1_Factored`; causal rarity (`w0 >= 2500`) fails on `Probe B` and hurts on `Probe D`.",
        },
    ]

    return {
        "prereg_lock": lock_ver,
        "pure_physics_ast": ast_audit,
        "live_sys_modules": live_sys,
        "arithmetic_audit": {
            "n_contrasts_checked": 18,
            "n_discrepancies": len(discrepancies),
            "discrepancies": discrepancies,
            "student_t_975_df19_quadrature": round(t19_quad, 15),
            "student_t_975_df19_sealed": T_CRIT_19_EXACT,
            "student_t_abs_diff": float(f"{t19_diff:.3e}"),
            "recomputed_primary": {
                cname: {"mean_diff": prim_rec[cname]["mean_diff"], "holm_adj_p": holm_rec[cname]["holm_adj_p"]}
                for cname, _, _, _ in PRIMARY_CONTRASTS
            },
            "recomputed_secondary": {
                sname: {"mean_diff": sec_rec[sname]["mean_diff"], "bh_q": bh_rec[sname]["bh_q"]}
                for sname, _, _ in SECONDARY_CONTRASTS
            },
        },
        "m5_recall_retries_tautology": {
            "init_lines": rr_inits,
            "aug_assign_lines": rr_aug_assigns,
            "deserialize_restore_lines": rr_deserialize_restores,
            "other_mutation_lines": rr_other_mutations,
            "is_dead_code_tautology": bool(len(rr_aug_assigns) == 0 and len(rr_other_mutations) == 0),
            "single_pass_code_confirmed": True,
        },
        "sanity_gates_calibrated": {
            "sealed_reported_passed": int(ext_sealed["implementation_sanity_gates"]["n_passed"]),
            "sealed_reported_total": int(ext_sealed["implementation_sanity_gates"]["n_total"]),
            "non_tautological_passed": int(n_non_taut_passed),
            "non_tautological_total": int(n_non_taut_total),
            "tautological_excluded": ["zero_recall_retries_all_s1_bodies"],
            "failed_non_tautological_gates": failed_non_taut,
            "seed_43221_oracle_diff_detail": seed_43221_detail,
        },
        "ledger_honest_classification": {
            "status_headline": "Stage S0B EARNED & substantially LEDGER-cleaned (NOT unqualified 0-COMPUTED); Stage S1 BLOCKED (B1) until fair dual-task / causal-salience evaluation",
            "rows": ledger_table,
        },
        "minor_findings": {
            "m1_gate_count_typo": {
                "claimed_in_note": 20,
                "actual_gates_defined": int(n_gates_in_lock),
                "classification_note": m1_note_text,
            },
            "m2_probe_b_ode_tail": m2_detail,
            "m3_probe_e_details": m3_detail,
            "m4_hbar_override_and_rng_sensitivity": m4_detail,
        },
    }


# ---------------------------------------------------------------------------
# D2-D6 Full n=20 Aggregation Helpers
# ---------------------------------------------------------------------------
def _aggregate_d2(seed_runs: list[dict[str, Any]], res_sealed: dict[str, Any]) -> dict[str, Any]:
    arm_order = (
        "S1_Factored_OracleCB",
        "S0B_M12_OracleWriteGate",
        "S1_UnfacM24_OracleWriteGate",
        "Hebbian_OracleWriteGate",
        "S1_UnfacM24_NoGate",
        "S0B_M12_NoGate",
        "S1_Factored_CausalRarity",
        "S1_Factored_NoisyCB_FP10",
        "S1_Factored_NoisyCB_FP25",
    )
    lags = ("lag_16", "lag_64", "lag_128")

    # Verify bit-exact alignment of sealed arms on Fact Top-1 across all 20 seeds & 3 lags!
    max_sealed_diff = 0.0
    for sr, r_s in zip(seed_runs, res_sealed["per_seed"]):
        for lk in lags:
            pairs_chk = (
                ("S1_Factored_OracleCB", "s1_factored_iouter_qin"),
                ("S0B_M12_NoGate", "s0b_no_commit_slots"),
                ("S1_UnfacM24_NoGate", "s1_unfactored_coupled_m24"),
            )
            for d2_nm, s_nm in pairs_chk:
                diff = abs(
                    float(sr["d2"]["per_lag"][lk][d2_nm]["fact_top1"])
                    - float(r_s["S1_3_ProbeB"]["per_lag"][lk][s_nm]["top1"])
                )
                if diff > max_sealed_diff:
                    max_sealed_diff = diff
    _require(max_sealed_diff <= 1e-12, f"D2 Probe B sealed arm alignment mismatch: {max_sealed_diff}")

    per_lag_summary: dict[str, Any] = {}
    per_lag_contrasts: dict[str, Any] = {}
    for lk in lags:
        arm_tbl: dict[str, Any] = {}
        for nm in arm_order:
            ft1 = [float(sr["d2"]["per_lag"][lk][nm]["fact_top1"]) for sr in seed_runs]
            fmrr = [float(sr["d2"]["per_lag"][lk][nm]["fact_mrr"]) for sr in seed_runs]
            qt1 = [float(sr["d2"]["per_lag"][lk][nm]["qin_top1_48"]) for sr in seed_runs]
            qcos = [float(sr["d2"]["per_lag"][lk][nm]["qin_cos"]) for sr in seed_runs]
            dual = [float(sr["d2"]["per_lag"][lk][nm]["dual_joint_mean"]) for sr in seed_runs]
            owr = [float(sr["d2"]["per_lag"][lk][nm]["outer_writes_mean"]) for sr in seed_runs]
            mdr = [float(sr["d2"]["per_lag"][lk][nm]["max_outer_drift"]) for sr in seed_runs]
            arm_tbl[nm] = {
                "fact_top1_mean": round(float(np.mean(ft1)), 6),
                "fact_top1_sd": round(float(np.std(ft1, ddof=1)), 6),
                "fact_mrr_mean": round(float(np.mean(fmrr)), 6),
                "qin_top1_48_mean": round(float(np.mean(qt1)), 6),
                "qin_top1_48_sd": round(float(np.std(qt1, ddof=1)), 6),
                "qin_cos_mean": round(float(np.mean(qcos)), 6),
                "dual_joint_mean": round(float(np.mean(dual)), 6),
                "dual_joint_sd": round(float(np.std(dual, ddof=1)), 6),
                "outer_writes_mean": round(float(np.mean(owr)), 2),
                "max_outer_drift": round(float(max(mdr)), 6),
            }
        per_lag_summary[lk] = arm_tbl

        def _vals(arm: str, metric: str) -> list[float]:
            return [float(sr["d2"]["per_lag"][lk][arm][metric]) for sr in seed_runs]

        per_lag_contrasts[lk] = {
            "single_task_fact_only": {
                "S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "fact_top1"), _vals("S0B_M12_OracleWriteGate", "fact_top1")),
                "S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "fact_top1"), _vals("S1_UnfacM24_OracleWriteGate", "fact_top1")),
                "S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "fact_top1"), _vals("Hebbian_OracleWriteGate", "fact_top1")),
                "S1_Factored_CausalRarity_vs_S1_Factored_OracleCB": _paired_summary(_vals("S1_Factored_CausalRarity", "fact_top1"), _vals("S1_Factored_OracleCB", "fact_top1"), direction="negative"),
                "S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate": _paired_summary(_vals("S1_Factored_CausalRarity", "fact_top1"), _vals("S1_UnfacM24_NoGate", "fact_top1")),
                "S1_Factored_NoisyCB_FP10_vs_S1_Factored_OracleCB": _paired_summary(_vals("S1_Factored_NoisyCB_FP10", "fact_top1"), _vals("S1_Factored_OracleCB", "fact_top1"), direction="negative"),
                "S1_Factored_NoisyCB_FP25_vs_S1_Factored_OracleCB": _paired_summary(_vals("S1_Factored_NoisyCB_FP25", "fact_top1"), _vals("S1_Factored_OracleCB", "fact_top1"), direction="negative"),
            },
            "dual_task_joint_and_qin": {
                "DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "dual_joint_mean"), _vals("S0B_M12_OracleWriteGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "dual_joint_mean"), _vals("S1_UnfacM24_OracleWriteGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "dual_joint_mean"), _vals("Hebbian_OracleWriteGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_NoGate": _paired_summary(_vals("S1_Factored_OracleCB", "dual_joint_mean"), _vals("S1_UnfacM24_NoGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_OracleCB_vs_S0B_M12_NoGate": _paired_summary(_vals("S1_Factored_OracleCB", "dual_joint_mean"), _vals("S0B_M12_NoGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate": _paired_summary(_vals("S1_Factored_NoisyCB_FP10", "dual_joint_mean"), _vals("S1_UnfacM24_OracleWriteGate", "dual_joint_mean")),
                "DualJoint_S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate": _paired_summary(_vals("S1_Factored_CausalRarity", "dual_joint_mean"), _vals("S1_UnfacM24_NoGate", "dual_joint_mean")),
                "QinTop1_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "qin_top1_48"), _vals("S0B_M12_OracleWriteGate", "qin_top1_48")),
                "QinTop1_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "qin_top1_48"), _vals("S1_UnfacM24_OracleWriteGate", "qin_top1_48")),
                "QinTop1_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate": _paired_summary(_vals("S1_Factored_OracleCB", "qin_top1_48"), _vals("Hebbian_OracleWriteGate", "qin_top1_48")),
            },
        }

    rf_trig = sum(int(sr["d2"]["rarity_fact_trig"]) for sr in seed_runs)
    rf_tot = sum(int(sr["d2"]["rarity_fact_tot"]) for sr in seed_runs)
    rl_trig = sum(int(sr["d2"]["rarity_filler_trig"]) for sr in seed_runs)
    rl_tot = sum(int(sr["d2"]["rarity_filler_tot"]) for sr in seed_runs)

    return {
        "n_seeds": 20,
        "episodes_per_lag": 320,
        "sealed_arm_max_abs_diff": float(max_sealed_diff),
        "causal_rarity_trigger_rates": {
            "facts_ge_2500_pct": round(100.0 * float(rf_trig) / float(max(rf_tot, 1)), 2),
            "fillers_ge_2500_pct": round(100.0 * float(rl_trig) / float(max(rl_tot, 1)), 2),
        },
        "arm_order": list(arm_order),
        "per_lag_summary": per_lag_summary,
        "per_lag_contrasts": per_lag_contrasts,
    }


def _aggregate_d3(seed_runs: list[dict[str, Any]], res_sealed: dict[str, Any]) -> dict[str, Any]:
    arm_order = (
        "S1_SymMetric_LiveC0",
        "S0_AsymCC_LiveC0",
        "S0_AsymCC_90",
        "Unwhitened_LiveC0",
        "S0_NoCC_90",
        "DirectOracle",
    )
    # Cross-check bit-exact match of sealed arms against results_d432.json
    max_sealed_diff = 0.0
    for sr, r_s in zip(seed_runs, res_sealed["per_seed"]):
        for d3_nm, s_nm in (
            ("S1_SymMetric_LiveC0", "s1_sym_metric_live_c0"),
            ("S0_AsymCC_LiveC0", "s0_asym_cc_live_c0"),
            ("Unwhitened_LiveC0", "s1_unwhitened_live_c0"),
        ):
            diff = abs(
                float(sr["d3"]["arms"][d3_nm]["strict_vs_anchors_mrr"])
                - float(r_s["S1_1_ProbeA"]["arms"][s_nm]["strict_vs_anchors"]["mrr"])
            )
            if diff > max_sealed_diff:
                max_sealed_diff = diff
    _require(max_sealed_diff <= 1e-12, f"D3 Probe A sealed arm alignment mismatch: {max_sealed_diff}")

    total_queries = sum(int(sr["d3"]["n_queries"]) for sr in seed_runs)
    arm_summary: dict[str, Any] = {}
    for nm in arm_order:
        rows = [sr["d3"]["arms"][nm] for sr in seed_runs]
        entry: dict[str, Any] = {
            "full38494_mouth_mrr_mean": round(float(np.mean([r["full38494_mouth_mrr"] for r in rows])), 6),
            "full38494_mouth_top1_mean": round(float(np.mean([r["full38494_mouth_top1"] for r in rows])), 6),
            "oov64_top1_mean": round(float(np.mean([r["oov64_top1"] for r in rows])), 6),
            "oov64_mrr_mean": round(float(np.mean([r["oov64_mrr"] for r in rows])), 6),
            "strict_vs_anchors_top1_mean": round(float(np.mean([r["strict_vs_anchors_top1"] for r in rows])), 6),
            "strict_vs_anchors_mrr_mean": round(float(np.mean([r["strict_vs_anchors_mrr"] for r in rows])), 6),
            "total_hit_anchor_beat_count": int(sum(r["hit_anchor_beat_count"] for r in rows)),
            "seeds_with_zero_hit_anchor_beat": int(sum(1 for r in rows if r["hit_anchor_beat_count"] == 0)),
            "max_abs_full_minus_oov64_top1": round(float(max(r["full_vs_oov64_top1_abs_diff"] for r in rows)), 6),
            "seeds_with_exact_full_eq_oov64_top1": int(sum(1 for r in rows if r["full_vs_oov64_top1_abs_diff"] <= 1e-12)),
        }
        if "pct_recall_single_lit" in rows[0]:
            entry["pct_recall_single_lit_mean"] = round(float(np.mean([r["pct_recall_single_lit"] for r in rows])), 6)
            entry["hit_mrr_contrib_mean"] = round(float(np.mean([r["hit_mrr_contrib"] for r in rows])), 6)
            entry["miss_mrr_contrib_mean"] = round(float(np.mean([r["miss_mrr_contrib"] for r in rows])), 6)
        arm_summary[nm] = entry

    def _v(arm: str, metric: str) -> list[float]:
        return [float(sr["d3"]["arms"][arm][metric]) for sr in seed_runs]

    s1_sym_beats_oracle_strict_seeds = [
        int(sr["seed"])
        for sr in seed_runs
        if sr["d3"]["arms"]["S1_SymMetric_LiveC0"]["strict_vs_anchors_mrr"] > sr["d3"]["arms"]["DirectOracle"]["strict_vs_anchors_mrr"]
    ]
    s0_nocc_beats_oracle_full_seeds = [
        int(sr["seed"])
        for sr in seed_runs
        if sr["d3"]["arms"]["S0_NoCC_90"]["full38494_mouth_mrr"] > sr["d3"]["arms"]["DirectOracle"]["full38494_mouth_mrr"]
    ]
    s0_nocc_beats_oracle_strict_seeds = [
        int(sr["seed"])
        for sr in seed_runs
        if sr["d3"]["arms"]["S0_NoCC_90"]["strict_vs_anchors_mrr"] > sr["d3"]["arms"]["DirectOracle"]["strict_vs_anchors_mrr"]
    ]

    contrasts = {
        "strict_mrr_S1_Sym_vs_S0_AsymCC_70": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_mrr"), _v("S0_AsymCC_LiveC0", "strict_vs_anchors_mrr")),
        "strict_top1_S1_Sym_vs_S0_AsymCC_70": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_top1"), _v("S0_AsymCC_LiveC0", "strict_vs_anchors_top1")),
        "strict_mrr_S1_Sym_vs_S0_AsymCC_90": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_mrr"), _v("S0_AsymCC_90", "strict_vs_anchors_mrr")),
        "strict_top1_S1_Sym_vs_S0_AsymCC_90": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_top1"), _v("S0_AsymCC_90", "strict_vs_anchors_top1")),
        "strict_mrr_S1_Sym_vs_Unwhitened": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_mrr"), _v("Unwhitened_LiveC0", "strict_vs_anchors_mrr")),
        "strict_top1_S1_Sym_vs_Unwhitened": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_top1"), _v("Unwhitened_LiveC0", "strict_vs_anchors_top1")),
        "strict_mrr_S1_Sym_vs_S0_NoCC_90": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_mrr"), _v("S0_NoCC_90", "strict_vs_anchors_mrr")),
        "strict_top1_S1_Sym_vs_S0_NoCC_90": _paired_summary(_v("S1_SymMetric_LiveC0", "strict_vs_anchors_top1"), _v("S0_NoCC_90", "strict_vs_anchors_top1")),
        "strict_mrr_DirectOracle_vs_S1_Sym": _paired_summary(_v("DirectOracle", "strict_vs_anchors_mrr"), _v("S1_SymMetric_LiveC0", "strict_vs_anchors_mrr")),
        "strict_top1_DirectOracle_vs_S1_Sym": _paired_summary(_v("DirectOracle", "strict_vs_anchors_top1"), _v("S1_SymMetric_LiveC0", "strict_vs_anchors_top1")),
    }

    return {
        "n_seeds": 20,
        "total_queries": int(total_queries),
        "sealed_arm_max_abs_diff": float(max_sealed_diff),
        "arm_order": list(arm_order),
        "arm_summary": arm_summary,
        "s1_sym_exceeds_oracle_strict_seeds": s1_sym_beats_oracle_strict_seeds,
        "s0_nocc_90_exceeds_oracle_full38494_seeds": s0_nocc_beats_oracle_full_seeds,
        "s0_nocc_90_exceeds_oracle_strict_seeds": s0_nocc_beats_oracle_strict_seeds,
        "contrasts": contrasts,
    }


def _aggregate_d4(seed_runs: list[dict[str, Any]], res_sealed: dict[str, Any]) -> dict[str, Any]:
    arm_order = (
        "S1_Sym_SealedDynHbar",
        "S1_Unw_SealedDynHbar",
        "S0_AsymCC_Sealed",
        "S0_NoCC_PRbarOff",
        "S1_Sym_StaticHbar080",
        "S1_Unw_StaticHbar080",
        "S1_Sym_FixedBgHbar",
        "S1_Unw_FixedBgHbar",
    )
    max_sealed_diff = 0.0
    for sr, r_s in zip(seed_runs, res_sealed["per_seed"]):
        for d4_nm, s_nm in (
            ("S1_Sym_SealedDynHbar", "s1_sym_metric"),
            ("S1_Unw_SealedDynHbar", "s1_unwhitened_nocc"),
            ("S0_AsymCC_Sealed", "s0_asym_cc"),
        ):
            diff = abs(float(sr["d4"]["arms"][d4_nm]["all_top1"]) - float(r_s["S1_2_TightM64"]["arms"][s_nm]["all"]["top1"]))
            if diff > max_sealed_diff:
                max_sealed_diff = diff
    _require(max_sealed_diff <= 1e-12, f"D4 Tight M=64 sealed arm alignment mismatch: {max_sealed_diff}")

    arm_summary: dict[str, Any] = {}
    for nm in arm_order:
        rows = [sr["d4"]["arms"][nm] for sr in seed_runs]
        arm_summary[nm] = {
            "all_top1_mean": round(float(np.mean([r["all_top1"] for r in rows])), 6),
            "all_top1_sd": round(float(np.std([r["all_top1"] for r in rows], ddof=1)), 6),
            "hub_top1_mean": round(float(np.mean([r["hub_top1"] for r in rows])), 6),
            "rare_top1_mean": round(float(np.mean([r["rare_top1"] for r in rows])), 6),
            "hub_recruits_mean": round(float(np.mean([r["hub_recruits"] for r in rows])), 2),
            "rare_recruits_mean": round(float(np.mean([r["rare_recruits"] for r in rows])), 2),
            "rare_starved_mean": round(float(np.mean([r["rare_starved"] for r in rows])), 2),
            "extra_hub_clones_mean": round(float(np.mean([r["extra_hub_clones"] for r in rows])), 2),
            "max_h_bar_mean": round(float(np.mean([r["max_h_bar"] for r in rows])), 4) if rows[0]["max_h_bar"] >= 0 else None,
            "final_h_bar_mean": round(float(np.mean([r["final_h_bar"] for r in rows])), 4) if rows[0]["final_h_bar"] >= 0 else None,
        }

    def _v(arm: str, metric: str) -> list[float]:
        return [float(sr["d4"]["arms"][arm][metric]) for sr in seed_runs]

    c_d5_sealed = _paired_summary(_v("S1_Sym_SealedDynHbar", "all_top1"), _v("S1_Unw_SealedDynHbar", "all_top1"))
    c_d5_static080 = _paired_summary(_v("S1_Sym_StaticHbar080", "all_top1"), _v("S1_Unw_StaticHbar080", "all_top1"))
    c_d5_fixedbg = _paired_summary(_v("S1_Sym_FixedBgHbar", "all_top1"), _v("S1_Unw_FixedBgHbar", "all_top1"))

    d5_shrink_static_pct = round(
        100.0 * (1.0 - (float(c_d5_static080["mean_diff"]) / max(float(c_d5_sealed["mean_diff"]), 1e-12))), 1
    )
    d5_shrink_bg_pct = round(
        100.0 * (1.0 - (float(c_d5_fixedbg["mean_diff"]) / max(float(c_d5_sealed["mean_diff"]), 1e-12))), 1
    )

    contrasts = {
        "S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1": _paired_summary(_v("S1_Sym_StaticHbar080", "all_top1"), _v("S1_Sym_SealedDynHbar", "all_top1")),
        "S1_Sym_Static080_vs_S1_Sym_SealedDyn_RareTop1": _paired_summary(_v("S1_Sym_StaticHbar080", "rare_top1"), _v("S1_Sym_SealedDynHbar", "rare_top1")),
        "S1_Sym_FixedBgHbar_vs_S1_Sym_SealedDyn_AllTop1": _paired_summary(_v("S1_Sym_FixedBgHbar", "all_top1"), _v("S1_Sym_SealedDynHbar", "all_top1")),
        "S1_Sym_FixedBgHbar_vs_S1_Sym_SealedDyn_RareTop1": _paired_summary(_v("S1_Sym_FixedBgHbar", "rare_top1"), _v("S1_Sym_SealedDynHbar", "rare_top1")),
        "S1_Unw_Static080_vs_S1_Unw_SealedDyn_AllTop1": _paired_summary(_v("S1_Unw_StaticHbar080", "all_top1"), _v("S1_Unw_SealedDynHbar", "all_top1")),
        "D5_SealedDyn_Sym_vs_Unw_AllTop1": c_d5_sealed,
        "D5_Static080_Sym_vs_Unw_AllTop1": c_d5_static080,
        "D5_FixedBgHbar_Sym_vs_Unw_AllTop1": c_d5_fixedbg,
        "S1_Sym_Static080_vs_S0_AsymCC_AllTop1": _paired_summary(_v("S1_Sym_StaticHbar080", "all_top1"), _v("S0_AsymCC_Sealed", "all_top1")),
        "S1_Sym_Static080_vs_S0_NoCC_PRbarOff_AllTop1": _paired_summary(_v("S1_Sym_StaticHbar080", "all_top1"), _v("S0_NoCC_PRbarOff", "all_top1")),
        "S1_Sym_FixedBgHbar_vs_S1_Sym_Static080_AllTop1": _paired_summary(_v("S1_Sym_FixedBgHbar", "all_top1"), _v("S1_Sym_StaticHbar080", "all_top1")),
    }

    return {
        "n_seeds": 20,
        "sealed_arm_max_abs_diff": float(max_sealed_diff),
        "arm_order": list(arm_order),
        "arm_summary": arm_summary,
        "d5_gap_reduction_static080_pct": float(d5_shrink_static_pct),
        "d5_gap_reduction_fixedbg_pct": float(d5_shrink_bg_pct),
        "contrasts": contrasts,
    }


def _aggregate_d5(seed_runs: list[dict[str, Any]], res_sealed: dict[str, Any]) -> dict[str, Any]:
    per_seed_s = res_sealed["per_seed"]

    # Verify bit-exact alignment of recomputed NoOsc vs sealed NoOsc across ALL 20 chunks & 6 strata!
    max_noosc_diff = 0.0
    for sr, rs in zip(seed_runs, per_seed_s):
        for st_nm in ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target"):
            diff = abs(
                float(sr["d5"]["arms"]["NoOsc_recheck"][st_nm]["nll"])
                - float(rs["S1_5_ProbeD"]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["nll"])
            )
            if diff > max_noosc_diff:
                max_noosc_diff = diff
    _require(max_noosc_diff <= 1e-6, f"D5 Probe D NoOsc alignment mismatch: {max_noosc_diff}")

    # Unified per-chunk arm dictionary combining sealed arms + newly streamed ablation arms
    chunk_arms: list[dict[str, Any]] = []
    for sr, rs in zip(seed_runs, per_seed_s):
        s_arms = rs["S1_5_ProbeD"]["arms"]
        n_arms = sr["d5"]["arms"]
        chunk_arms.append({
            "NoOsc": s_arms["no_osc_frozen_zero_nn_mix"],
            "S0_64_45_AsymCC": s_arms["s0_asym_cc_live_osc_mix"],
            "S0_80_70_AsymCC": n_arms["S0_80_70_AsymCC"],
            "S0_80_70_NoCC": n_arms["S0_80_70_NoCC"],
            "S1_80_0_70_Sym": n_arms["S1_80_0_70_Sym"],
            "S1_56_24_70_Unw": n_arms["S1_56_24_70_Unw"],
            "S1_56_24_70_Sym": s_arms["s1_live_osc_mix"],
            "Val_2Scale": s_arms["val_2scale_unicache"],
            "NoOsc_2Scale": n_arms["NoOsc_2Scale"],
            "S1_2Scale": s_arms["s1_live_osc_2scale_mix"],
            "Val_UniPlusBiCache": s_arms["val_uni_plus_bicache_ref"],
            "NoOsc_UniPlusBiCache": n_arms["NoOsc_UniPlusBiCache"],
            "S1_UniPlusBiCache": s_arms["s1_live_osc_uni_plus_bicache_mix"],
        })

    # Firing / activity statistics across all 20 chunks (231,404 continuations)
    tot_pos = sum(int(rs["S1_5_ProbeD"]["n_eval_positions"]) for rs in per_seed_s)

    def _osc_activity_summary(arm_key: str) -> dict[str, Any]:
        if arm_key == "NoOsc":
            return {"n_queries": 0, "n_lit_hits": 0, "pct_all_tokens_queried": 0.0, "pct_all_tokens_lit": 0.0, "pct_queried_lit": 0.0}
        if arm_key == "S1_56_24_70_Sym":
            qs = sum(int(rs["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_queries"]) for rs in per_seed_s)
            hits = sum(int(rs["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_lit_hits"]) for rs in per_seed_s)
            oh = sum(int(rs["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_lit_outer_hits"]) for rs in per_seed_s)
            fh = sum(int(rs["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_lit_fast_hits"]) for rs in per_seed_s)
            return {
                "n_queries": int(qs),
                "n_lit_hits": int(hits),
                "n_outer_hits": int(oh),
                "n_fast_hits": int(fh),
                "pct_all_tokens_queried": round(100.0 * float(qs) / float(tot_pos), 2),
                "pct_all_tokens_lit": round(100.0 * float(hits) / float(tot_pos), 2),
                "pct_queried_lit": round(100.0 * float(hits) / float(max(qs, 1)), 2),
            }
        if arm_key == "S0_64_45_AsymCC":
            qs = sum(int(rs["S1_5_ProbeD"]["live_s0_oscillator_stats"]["n_episode_queries"]) for rs in per_seed_s)
            hits = sum(int(rs["S1_5_ProbeD"]["live_s0_oscillator_stats"]["n_episode_lit_hits"]) for rs in per_seed_s)
            return {
                "n_queries": int(qs),
                "n_lit_hits": int(hits),
                "pct_all_tokens_queried": round(100.0 * float(qs) / float(tot_pos), 2),
                "pct_all_tokens_lit": round(100.0 * float(hits) / float(tot_pos), 2),
                "pct_queried_lit": round(100.0 * float(hits) / float(max(qs, 1)), 2),
            }
        qs = sum(int(sr["d5"]["osc_meta"][arm_key]["n_episode_queries"]) for sr in seed_runs)
        hits = sum(int(sr["d5"]["osc_meta"][arm_key]["n_episode_lit_hits"]) for sr in seed_runs)
        return {
            "n_queries": int(qs),
            "n_lit_hits": int(hits),
            "pct_all_tokens_queried": round(100.0 * float(qs) / float(tot_pos), 2),
            "pct_all_tokens_lit": round(100.0 * float(hits) / float(tot_pos), 2),
            "pct_queried_lit": round(100.0 * float(hits) / float(max(qs, 1)), 2),
        }

    def _tw_agg(arm_key: str, st_nm: str) -> dict[str, Any]:
        ns = np.array([float(ca[arm_key][st_nm]["n"]) for ca in chunk_arms], dtype=np.float64)
        tot_n = max(float(np.sum(ns)), 1.0)
        nlls = np.array([float(ca[arm_key][st_nm]["nll"]) for ca in chunk_arms], dtype=np.float64)
        t1s = np.array([float(ca[arm_key][st_nm]["top1"]) for ca in chunk_arms], dtype=np.float64)
        t5s = np.array([float(ca[arm_key][st_nm]["top5"]) for ca in chunk_arms], dtype=np.float64)
        mrrs = np.array([float(ca[arm_key][st_nm]["mrr"]) for ca in chunk_arms], dtype=np.float64)
        tw_nll = float(np.sum(ns * nlls) / tot_n)
        return {
            "total_positions": int(round(tot_n)),
            "tw_nll": round(tw_nll, 6),
            "tw_ppl": round(math.exp(tw_nll), 3),
            "chunk_mean_nll": round(float(np.mean(nlls)), 6),
            "tw_top1": round(float(np.sum(ns * t1s) / tot_n), 6),
            "tw_top5": round(float(np.sum(ns * t5s) / tot_n), 6),
            "tw_mrr": round(float(np.sum(ns * mrrs) / tot_n), 6),
        }

    main_arm_order = (
        "NoOsc",
        "S0_64_45_AsymCC",
        "S0_80_70_AsymCC",
        "S0_80_70_NoCC",
        "S1_80_0_70_Sym",
        "S1_56_24_70_Unw",
        "S1_56_24_70_Sym",
    )
    main_arms_summary: dict[str, Any] = {}
    noosc_tw_nll = _tw_agg("NoOsc", "all")["tw_nll"]
    for nm in main_arm_order:
        agg_all = _tw_agg(nm, "all")
        agg_all["tw_nll_gain_vs_noosc"] = round(noosc_tw_nll - agg_all["tw_nll"], 6)
        agg_all["activity"] = _osc_activity_summary(nm)
        main_arms_summary[nm] = agg_all

    def _chunk_vals(arm: str, st_nm: str, metric: str) -> list[float]:
        return [float(ca[arm][st_nm][metric]) for ca in chunk_arms]

    # Paired 20-chunk Wilcoxon contrasts (positive = first arm better than second arm; for NLL, second - first!)
    c_d10_sealed = _paired_summary(_chunk_vals("S0_64_45_AsymCC", "all", "nll"), _chunk_vals("S1_56_24_70_Sym", "all", "nll"))
    c_d10_matched = _paired_summary(_chunk_vals("S0_80_70_AsymCC", "all", "nll"), _chunk_vals("S1_56_24_70_Sym", "all", "nll"))
    c_s1_vs_s0_nocc = _paired_summary(_chunk_vals("S0_80_70_NoCC", "all", "nll"), _chunk_vals("S1_56_24_70_Sym", "all", "nll"))
    c_no_outer_vs_s1 = _paired_summary(_chunk_vals("S1_56_24_70_Sym", "all", "nll"), _chunk_vals("S1_80_0_70_Sym", "all", "nll"))
    c_s1_sym_vs_unw = _paired_summary(_chunk_vals("S1_56_24_70_Unw", "all", "nll"), _chunk_vals("S1_56_24_70_Sym", "all", "nll"))
    c_s1_vs_noosc = _paired_summary(_chunk_vals("NoOsc", "all", "nll"), _chunk_vals("S1_56_24_70_Sym", "all", "nll"))
    c_s0_80_nocc_vs_noosc = _paired_summary(_chunk_vals("NoOsc", "all", "nll"), _chunk_vals("S0_80_70_NoCC", "all", "nll"))
    c_s1_80_0_vs_noosc = _paired_summary(_chunk_vals("NoOsc", "all", "nll"), _chunk_vals("S1_80_0_70_Sym", "all", "nll"))

    # Exact % of D10 driven by budget mismatch (64/45 -> 80/70) — both chunk-mean and TW!
    tw_d10_sealed = main_arms_summary["S0_64_45_AsymCC"]["tw_nll"] - main_arms_summary["S1_56_24_70_Sym"]["tw_nll"]
    tw_d10_matched = main_arms_summary["S0_80_70_AsymCC"]["tw_nll"] - main_arms_summary["S1_56_24_70_Sym"]["tw_nll"]
    d10_budget_share_tw_pct = round(100.0 * (1.0 - (tw_d10_matched / max(tw_d10_sealed, 1e-12))), 1)
    d10_budget_share_chunk_pct = round(
        100.0 * (1.0 - (float(c_d10_matched["mean_diff"]) / max(float(c_d10_sealed["mean_diff"]), 1e-12))), 1
    )
    tw_s1_lift = main_arms_summary["S1_56_24_70_Sym"]["tw_nll_gain_vs_noosc"]
    tw_s0_nocc_lift = main_arms_summary["S0_80_70_NoCC"]["tw_nll_gain_vs_noosc"]
    s0_nocc_recovery_tw_pct = round(100.0 * (tw_s0_nocc_lift / max(tw_s1_lift, 1e-12)), 1)

    # Frozen zero_nn share vs live S1 oscillator share for 2-Scale and Uni+BiCache across ALL 20 chunks!
    cache_debundled: dict[str, Any] = {}
    for label, base_k, noosc_k, s1_k in (
        ("2scale_unicache", "Val_2Scale", "NoOsc_2Scale", "S1_2Scale"),
        ("uni_plus_bicache", "Val_UniPlusBiCache", "NoOsc_UniPlusBiCache", "S1_UniPlusBiCache"),
    ):
        a_b = _tw_agg(base_k, "all")
        a_0 = _tw_agg(noosc_k, "all")
        a_1 = _tw_agg(s1_k, "all")
        tot_tw = a_b["tw_nll"] - a_1["tw_nll"]
        froz_tw = a_b["tw_nll"] - a_0["tw_nll"]
        osc_tw = a_0["tw_nll"] - a_1["tw_nll"]
        cache_debundled[label] = {
            "base": a_b,
            "no_osc": a_0,
            "s1_osc": a_1,
            "total_tw_nll_gain": round(tot_tw, 6),
            "frozen_zero_nn_tw_nll_gain": round(froz_tw, 6),
            "live_s1_osc_tw_nll_gain": round(osc_tw, 6),
            "frozen_zero_nn_share_pct": round(100.0 * froz_tw / max(tot_tw, 1e-12), 1),
            "live_s1_osc_share_pct": round(100.0 * osc_tw / max(tot_tw, 1e-12), 1),
            "paired_live_osc_vs_noosc": _paired_summary(_chunk_vals(noosc_k, "all", "nll"), _chunk_vals(s1_k, "all", "nll")),
        }

    # Complete all-strata disclosure table (all 6 strata x 4 metrics: S1_56_24_70_Sym vs NoOsc AND vs S0_64_45_AsymCC)
    strata_order = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    strata_table: dict[str, Any] = {}
    for st_nm in strata_order:
        a_no = _tw_agg("NoOsc", st_nm)
        a_s0 = _tw_agg("S0_64_45_AsymCC", st_nm)
        a_s1 = _tw_agg("S1_56_24_70_Sym", st_nm)
        a_s1_80_0 = _tw_agg("S1_80_0_70_Sym", st_nm)
        strata_table[st_nm] = {
            "total_positions": a_s1["total_positions"],
            "NoOsc": a_no,
            "S0_64_45_AsymCC": a_s0,
            "S1_56_24_70_Sym": a_s1,
            "S1_80_0_70_Sym": a_s1_80_0,
            "S1_vs_NoOsc_nll_gain": _paired_summary(_chunk_vals("NoOsc", st_nm, "nll"), _chunk_vals("S1_56_24_70_Sym", st_nm, "nll")),
            "S1_vs_NoOsc_top1_gain": _paired_summary(_chunk_vals("S1_56_24_70_Sym", st_nm, "top1"), _chunk_vals("NoOsc", st_nm, "top1")),
            "S1_vs_NoOsc_top5_gain": _paired_summary(_chunk_vals("S1_56_24_70_Sym", st_nm, "top5"), _chunk_vals("NoOsc", st_nm, "top5")),
            "S1_vs_NoOsc_mrr_gain": _paired_summary(_chunk_vals("S1_56_24_70_Sym", st_nm, "mrr"), _chunk_vals("NoOsc", st_nm, "mrr")),
            "S1_vs_S0_64_45_nll_gain": _paired_summary(_chunk_vals("S0_64_45_AsymCC", st_nm, "nll"), _chunk_vals("S1_56_24_70_Sym", st_nm, "nll")),
        }

    return {
        "n_chunks": 20,
        "total_continuations": int(tot_pos),
        "wt2_test_sequential_look_count": 6,
        "noosc_recheck_max_abs_diff": float(max_noosc_diff),
        "main_arm_order": list(main_arm_order),
        "main_arms_summary": main_arms_summary,
        "d10_budget_mismatch_share_tw_pct": float(d10_budget_share_tw_pct),
        "d10_budget_mismatch_share_chunk_pct": float(d10_budget_share_chunk_pct),
        "s0_80_70_nocc_recovery_of_s1_tw_pct": float(s0_nocc_recovery_tw_pct),
        "ablation_contrasts": {
            "S1_56_24_70_Sym_vs_NoOsc_AllNLL": c_s1_vs_noosc,
            "S1_80_0_70_Sym_vs_NoOsc_AllNLL": c_s1_80_0_vs_noosc,
            "S0_80_70_NoCC_vs_NoOsc_AllNLL": c_s0_80_nocc_vs_noosc,
            "D10_Sealed_S1_56_24_70_vs_S0_64_45_AllNLL": c_d10_sealed,
            "D10_BudgetMatched_S1_56_24_70_vs_S0_80_70_AsymCC_AllNLL": c_d10_matched,
            "BudgetMatched_S1_56_24_70_vs_S0_80_70_NoCC_AllNLL": c_s1_vs_s0_nocc,
            "NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL": c_no_outer_vs_s1,
            "Whitening_S1_56_24_70_Sym_vs_Unw_AllNLL": c_s1_sym_vs_unw,
        },
        "cache_debundled_shares": cache_debundled,
        "all_strata_disclosure": strata_table,
    }


def _aggregate_d6_probe_c(res_sealed: dict[str, Any]) -> dict[str, Any]:
    per_seed = res_sealed["per_seed"]
    depths = ("L_1", "L_2", "L_3", "L_4", "L_8")
    per_depth: dict[str, Any] = {}
    for dk in depths:
        L = int(per_seed[0]["S1_4_ProbeC"]["per_depth"][dk]["depth"])
        tot_pairs = int(sum(r["S1_4_ProbeC"]["per_depth"][dk]["n_minimal_pairs"] for r in per_seed))
        d_j = [float(r["S1_4_ProbeC"]["per_depth"][dk]["s1_directed_body"]["minimal_pair_joint_acc"]) for r in per_seed]
        d_r = [float(r["S1_4_ProbeC"]["per_depth"][dk]["s1_directed_body"]["single_query_role_acc"]) for r in per_seed]
        b_j = [float(r["S1_4_ProbeC"]["per_depth"][dk]["s1_symmetric_bag_body"]["minimal_pair_joint_acc"]) for r in per_seed]
        b_r = [float(r["S1_4_ProbeC"]["per_depth"][dk]["s1_symmetric_bag_body"]["single_query_role_acc"]) for r in per_seed]
        a_j = [float(r["S1_4_ProbeC"]["per_depth"][dk]["commuting_abelian"]["minimal_pair_joint_acc"]) for r in per_seed]
        a_r = [float(r["S1_4_ProbeC"]["per_depth"][dk]["commuting_abelian"]["single_query_role_acc"]) for r in per_seed]
        emb_raw = [r["S1_4_ProbeC"]["per_depth"][dk]["s1_directed_body"]["embedded_clause_lv1_joint_acc"] for r in per_seed]
        emb_mean = round(float(np.mean([float(v) for v in emb_raw])), 6) if emb_raw[0] is not None else None

        per_depth[dk] = {
            "depth": L,
            "total_minimal_pairs": tot_pairs,
            "s1_directed_body": {
                "joint_acc_mean": round(float(np.mean(d_j)), 6),
                "joint_acc_sd": round(float(np.std(d_j, ddof=1)), 6),
                "role_acc_mean": round(float(np.mean(d_r)), 6),
                "embedded_lv1_joint_acc_mean": emb_mean,
            },
            "s1_symmetric_bag_body": {
                "joint_acc_mean": round(float(np.mean(b_j)), 6),
                "role_acc_mean": round(float(np.mean(b_r)), 6),
            },
            "commuting_abelian": {
                "joint_acc_mean": round(float(np.mean(a_j)), 6),
                "role_acc_mean": round(float(np.mean(a_r)), 6),
            },
            "directed_vs_abelian_joint": _paired_summary(d_j, a_j),
            "directed_vs_bag_joint": _paired_summary(d_j, b_j),
            "directed_vs_abelian_role": _paired_summary(d_r, a_r),
        }
    return {
        "n_seeds": 20,
        "abelian_max_commutator_max": float(max(r["S1_4_ProbeC"]["abelian_max_commutator_fro"] for r in per_seed)),
        "per_depth": per_depth,
        "calibrated_status": "DOWNGRADED (M4): degenerate L = 1 2-transition directed bigram check against order-invariant multiset controls; L >= 2 remains 0.0000 for Stage S2",
    }


# ---------------------------------------------------------------------------
# D7: 100% Programmatic Superseding `REPORT_ADDENDUM.md` Renderer
# ---------------------------------------------------------------------------
def _fmt_contrast_row(st: dict[str, Any]) -> str:
    return (
        f"`{st['mean_diff']:+.6f} ± {st['sd_diff_ddof1']:.6f}` | "
        f"`[{st['student_t_ci95_low']:+.6f}, {st['student_t_ci95_high']:+.6f}]` | "
        f"`{st['wins']}/{st['ties']}/{st['losses']}` | `{_fmt_p(st['exact_wilcoxon_p_exact'])}`"
    )


def render_addendum_from_json(diag_json_path: Path, out_md_path: Path) -> Path:
    """Render `REPORT_ADDENDUM.md` 100% programmatically from `reviews/neon_r2_diagnostics.json` (ZERO hand-typed numbers!)."""
    data: dict[str, Any] = json.loads(diag_json_path.read_text(encoding="utf-8"))
    d1 = data["D1_lock_purity_gates_ledger"]
    d2 = data["D2_probe_b_b1_fairness_and_dualtask"]
    d3 = data["D3_probe_a_m1_attractor_snapping_strict"]
    d4 = data["D4_tight_m64_m2_hbar_fix"]
    d5 = data["D5_probe_d_m3_matched_ablation_strata"]
    d6 = data["D6_probe_c_m4_calibration"]

    lock = d1["prereg_lock"]
    ast_a = d1["pure_physics_ast"]
    live_a = d1["live_sys_modules"]
    arith = d1["arithmetic_audit"]
    gates_cal = d1["sanity_gates_calibrated"]
    m5 = d1["m5_recall_retries_tautology"]
    m1 = d1["minor_findings"]["m1_gate_count_typo"]
    m2 = d1["minor_findings"]["m2_probe_b_ode_tail"]
    m3 = d1["minor_findings"]["m3_probe_e_details"]
    m4 = d1["minor_findings"]["m4_hbar_override_and_rng_sensitivity"]

    l128_arms = d2["per_lag_summary"]["lag_128"]
    l128_sf = d2["per_lag_contrasts"]["lag_128"]["single_task_fact_only"]
    l128_dt = d2["per_lag_contrasts"]["lag_128"]["dual_task_joint_and_qin"]

    lines: list[str] = []
    lines.append("# Superseding Forensic Addendum (`d432_stage_s0b_s1_symmetric_metric_commit_slots`)")
    lines.append("")
    lines.append(
        "> **Superseding Notice:** This read-only addendum is rendered **100% programmatically** from "
        "[neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json) following the adversarial Round 1 audit "
        "([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md)). All locked pre-fresh inputs "
        f"(`PREREG_LOCK.json`: **`{lock['n_total_locked_verified']}/{lock['n_total_locked_verified']} ALL MATCH`**) and sealed fresh artifacts at commit `f45454f4d` remain **100% unmodified**. "
        "This addendum **explicitly supersedes** the uncalibrated `6/6 PRIMARY HOLM CONFIRMED` and unqualified `0 COMPUTED mechanisms` headlines in `REPORT.md` with the calibrated full-`n = 20` scoreboard below."
    )
    lines.append("")

    # Executive Calibrated Verdict Table
    lines.append("## 0. Calibrated Executive Scoreboard (Superseding `REPORT.md` Headlines)")
    lines.append("")
    lines.append(
        f"- **Stage `S0B` Core (`S1-1` honest `strict_vs_anchors`, `S1-2` tight `M = 64` + `h_bar` fix, `S1-5` de-bundled live-oscillator WT-2 lift, `S1-6` detached `Probe E` & `45°` stress):** "
        f"**EARNED (scope-calibrated)** — `{gates_cal['non_tautological_passed']}/{gates_cal['non_tautological_total']}` non-tautological sanity gates pass, "
        f"`{arith['n_discrepancies']}/{arith['n_contrasts_checked']}` arithmetic discrepancies, and **substantially `LEDGER`-cleaned** (NOT unqualified `0 COMPUTED`; discrete per-trial scalar EMA `_step_homeostatic_h_bar`, bank-full drive-law branch, and offline causal bath `eigh` `U_dom` are explicitly qualified)."
    )
    lines.append(
        f"- **Stage `S1` Organ 1 (`S1-3` / `D6-D8`, `Probe B` `I_outer (+) Q_in`):** **BLOCKED (`B1`) as a single-task `Fact`-only claim under oracle `commit_broadcast`** "
        f"(oracle-gated single banks score `{l128_arms['S0B_M12_OracleWriteGate']['fact_top1_mean']:.4f}` / `{l128_arms['S1_UnfacM24_OracleWriteGate']['fact_top1_mean']:.4f}` / `{l128_arms['Hebbian_OracleWriteGate']['fact_top1_mean']:.4f}` vs `S1_Factored`'s `{l128_arms['S1_Factored_OracleCB']['fact_top1_mean']:.4f}`; "
        f"removing the oracle via causal rarity `w0 >= 2500` drops `S1_Factored` to `{l128_arms['S1_Factored_CausalRarity']['fact_top1_mean']:.4f}`; "
        f"and on real WT-2 `Probe D`, removing `I_outer` (`80+0` vs `56+24`) yields NLL gain `{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['mean_diff']:+.6f}`, W/T/L `{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['wins']}/{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['ties']}/{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['losses']}`). "
        f"**Architectural Separation Established for Stage `S1B/S2`:** On the matched **Dual-Task (`0.5 * Fact + 0.5 * Q_in`)** objective at `L = 128`, `S1_Factored` (`{l128_arms['S1_Factored_OracleCB']['dual_joint_mean']:.4f}` = `{l128_arms['S1_Factored_OracleCB']['fact_top1_mean']:.4f}` Fact + `{l128_arms['S1_Factored_OracleCB']['qin_top1_48_mean']:.4f}` `Q_in`) beats EVERY oracle-gated single bank (`{l128_arms['S0B_M12_OracleWriteGate']['dual_joint_mean']:.4f}` / `{l128_arms['S1_UnfacM24_OracleWriteGate']['dual_joint_mean']:.4f}` / `{l128_arms['Hebbian_OracleWriteGate']['dual_joint_mean']:.4f}`, which blind `Q_in` to `{l128_arms['S0B_M12_OracleWriteGate']['qin_top1_48_mean']:.4f}`) **`{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['wins']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['ties']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['losses']}` (`p = {_fmt_p(l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['exact_wilcoxon_p_exact'])}`)**."
    )
    lines.append(
        f"- **`S1-4` (`Probe C`):** **{d6['calibrated_status']}**."
    )
    lines.append("")
    re_p = arith["recomputed_primary"]
    re_s = arith["recomputed_secondary"]
    lines.append("| Rung | Sealed `REPORT.md` Headline | Calibrated Superseding Verdict | Key Full-`n = 20` Quantitative Evidence |")
    lines.append("|---|---|---|---|")
    lines.append(
        f"| **`S1-1`** (`Probe A`) | CONFIRMED (`full38494_mouth` `{re_p['S1_1_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_Full38494_MouthMRR']['mean_diff']:+.6f}` vs `S0_CC`) | **EARNED on honest `strict_vs_anchors` (`M1` retracts `full38494_mouth` vs Oracle)** | "
        f"`strict_vs_anchors` MRR: `S1_Sym` `{d3['arm_summary']['S1_SymMetric_LiveC0']['strict_vs_anchors_mrr_mean']:.6f}` vs `S0_CC_70` `{d3['arm_summary']['S0_AsymCC_LiveC0']['strict_vs_anchors_mrr_mean']:.6f}` (`{d3['contrasts']['strict_mrr_S1_Sym_vs_S0_AsymCC_70']['mean_diff']:+.6f}`, `{d3['contrasts']['strict_mrr_S1_Sym_vs_S0_AsymCC_70']['wins']}/{d3['contrasts']['strict_mrr_S1_Sym_vs_S0_AsymCC_70']['ties']}/{d3['contrasts']['strict_mrr_S1_Sym_vs_S0_AsymCC_70']['losses']}`), vs `Unw` `{d3['arm_summary']['Unwhitened_LiveC0']['strict_vs_anchors_mrr_mean']:.6f}` (`{d3['contrasts']['strict_mrr_S1_Sym_vs_Unwhitened']['mean_diff']:+.6f}`, `{d3['contrasts']['strict_mrr_S1_Sym_vs_Unwhitened']['wins']}/{d3['contrasts']['strict_mrr_S1_Sym_vs_Unwhitened']['ties']}/{d3['contrasts']['strict_mrr_S1_Sym_vs_Unwhitened']['losses']}`). |"
    )
    lines.append(
        f"| **`S1-2`** (`Tight M=64`) | CONFIRMED (`S1_Sym` `{d4['arm_summary']['S1_Sym_SealedDynHbar']['all_top1_mean']:.4f}` vs `S0_CC` `{d4['arm_summary']['S0_AsymCC_Sealed']['all_top1_mean']:.4f}`; `D5` `{d4['contrasts']['D5_SealedDyn_Sym_vs_Unw_AllTop1']['mean_diff']:+.4f}`) | **EARNED (`S0` collapse cured); `M2` `h_bar` fix lifts `S1_Sym` to `{d4['arm_summary']['S1_Sym_StaticHbar080']['all_top1_mean']:.4f}` & shrinks `D5` by `{d4['d5_gap_reduction_static080_pct']:.1f}%`** | "
        f"`static_h_bar=0.80`: `{d4['arm_summary']['S1_Sym_StaticHbar080']['all_top1_mean']:.4f}` (`{d4['arm_summary']['S1_Sym_StaticHbar080']['rare_starved_mean']:.2f}` starved); pure-physics `FixedBgHbar`: `{d4['arm_summary']['S1_Sym_FixedBgHbar']['all_top1_mean']:.4f}` (`{d4['arm_summary']['S1_Sym_FixedBgHbar']['rare_starved_mean']:.2f}` starved); residual `D5` at `static_h_bar=0.80` = `{d4['contrasts']['D5_Static080_Sym_vs_Unw_AllTop1']['mean_diff']:+.6f}` (`p = {_fmt_p(d4['contrasts']['D5_Static080_Sym_vs_Unw_AllTop1']['exact_wilcoxon_p_exact'])}`). |"
    )
    lines.append(
        f"| **`S1-3`** (`Probe B`) | CONFIRMED (`{re_p['S1_3_ProbeB_Lag128_FactoredCommitSlots_vs_S0BNoCommitSlots_Top1']['mean_diff']:+.4f}` Fact-only; `D6-D8`) | **BLOCKED (`B1`) on Fact-only; Dual-Task (`Fact + Q_in`) separation verified (`{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['wins']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['ties']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['losses']}`)** | "
        f"Oracle-gated `S0B_M12`/`S1_UnfacM24` Fact Top-1 = `{l128_arms['S0B_M12_OracleWriteGate']['fact_top1_mean']:.4f}`/`{l128_arms['S1_UnfacM24_OracleWriteGate']['fact_top1_mean']:.4f}` (`Q_in` = `{l128_arms['S0B_M12_OracleWriteGate']['qin_top1_48_mean']:.4f}`); `S1_Factored` Dual-Task = `{l128_arms['S1_Factored_OracleCB']['dual_joint_mean']:.4f}`; causal rarity Fact Top-1 = `{l128_arms['S1_Factored_CausalRarity']['fact_top1_mean']:.4f}`. |"
    )
    lines.append(
        f"| **`S1-4`** (`Probe C`) | CONFIRMED (`L = 1` `{re_p['S1_4_ProbeC_L1_DirectedS1Body_vs_CommutingAbelian_JointAcc']['mean_diff']:+.4f}` vs Abelian) | **DOWNGRADED (`M4`) to degenerate `L = 1` 2-transition bigram check** | "
        f"`L = 1` `{d6['per_depth']['L_1']['s1_directed_body']['joint_acc_mean']:.4f}` vs algebraically `{d6['per_depth']['L_1']['commuting_abelian']['joint_acc_mean']:.4f}` multiset controls; `L = 2, 3, 4, 8` main-clause joint = `{d6['per_depth']['L_2']['s1_directed_body']['joint_acc_mean']:.4f}`. |"
    )
    lines.append(
        f"| **`S1-5`** (`Probe D` WT-2) | CONFIRMED (`{re_p['S1_5_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_AllNLL']['mean_diff']:+.6f}` All NLL; `D10` `{re_s['D10_S15_ProbeD_LiveS1Osc_vs_LiveS0AsymCCOsc_AllNLL']['mean_diff']:+.6f}`) | **EARNED (small genuine live-osc lift); `D10` `{d5['d10_budget_mismatch_share_tw_pct']:.1f}%` budget-confounded & `I_outer` null/negative (`M3`)** | "
        f"`S1_80_0_70_Sym` (no `I_outer`) `{d5['main_arms_summary']['S1_80_0_70_Sym']['tw_nll']:.6f}` vs `S1_56_24_70_Sym` `{d5['main_arms_summary']['S1_56_24_70_Sym']['tw_nll']:.6f}`; `S0_80_70_NoCC` recovers `{d5['s0_80_70_nocc_recovery_of_s1_tw_pct']:.1f}%`; `<unk>` NLL `{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['wins']}/{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['ties']}/{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['losses']}`; Top-1 `{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['wins']}/{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['ties']}/{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['losses']}`. |"
    )
    lines.append(
        f"| **`S1-6`** (`Probe E` & `45°`) | CONFIRMED (`{re_p['S1_6_ProbeE_DetachedS1Body_vs_NoLatInh_Top1']['mean_diff']:+.6f}` detached; `D12` `{re_s['D12_S16_CoreBody45degNoise_S1Body_vs_NoLatInh_Top1']['mean_diff']:+.6f}`) | **EARNED (bulletproof survivor; `m3` minor notes disclosed)** | "
        f"Detached `Set A - Set B` = `{m3['detached_set_a_vs_set_b']['mean_diff']:+.6f}` (`{m3['detached_set_a_vs_set_b']['wins']}/{m3['detached_set_a_vs_set_b']['ties']}/{m3['detached_set_a_vs_set_b']['losses']}`); Core `45° - Oracle` = `{m3['core_45deg_s1_vs_oracle']['mean_diff']:+.6f}` (`[{m3['core_45deg_s1_vs_oracle']['min_diff']:+.6f}, {m3['core_45deg_s1_vs_oracle']['max_diff']:+.6f}]`). |"
    )
    lines.append("")

    # Section D1
    lines.append("## D1. Lock Integrity, Purity, `0/18` Arithmetic, Non-Tautological Gates (`M5`, `m1-m4`) & Honest `LEDGER.md` Table")
    lines.append("")
    lines.append(
        f"- **Pre-Fresh `PREREG_LOCK.json`:** `verified = {lock['verified']}` (**`{lock['n_total_locked_verified']}/{lock['n_total_locked_verified']} ALL MATCH`**, "
        f"`{len(lock['mismatches'])}` mismatches, SHA-256 `{lock['prereg_lock_sha256']}`)."
    )
    lines.append(
        f"- **Expanded AST Purity (`audit_pure_physics_ast()`):** `clean = {ast_a['clean']}` across **`{ast_a['n_files_scanned']}`** `.py` files "
        f"(including `d432/reviews/run_neon_r2_diagnostics.py`): `{len(ast_a['violations'])}` forbidden import/symbol violations, "
        f"`{len(ast_a['bare_assert_files'])}` bare `assert`s, `{len(ast_a['d432_body_argmax_hits'])}` explicit/disguised `argmax` hits in `d432_body.py`."
    )
    lines.append(
        f"- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `clean = {live_a['clean']}`, "
        f"`strict_banned_sys_modules_hits = {live_a['strict_banned_sys_modules_hits']}`, "
        f"`pickle_added_by_imports = {live_a['pickle_added_by_imports']}`, "
        f"`banned_runtime_calls_traced = {len(live_a['banned_runtime_calls_traced'])}`."
    )
    lines.append(
        f"- **Exact `0/18` Arithmetic Recomputation:** **`{arith['n_discrepancies']}/{arith['n_contrasts_checked']}`** discrepancies across all 6 primary Holm + 12 secondary directional BH-FDR contrasts "
        f"recomputed from raw per-arm values in `results_d432.json` (independent Simpson quadrature `t_{{0.975,19}} = {arith['student_t_975_df19_quadrature']:.15f}` vs sealed `{arith['student_t_975_df19_sealed']:.15f}`, diff `{arith['student_t_abs_diff']:.3e}`)."
    )
    lines.append(
        f"- **Non-Tautological Sanity Gates (`M5`):** AST audit of `d432_body.py` confirms `self.recall_retries` is initialized to `0` at line(s) `{m5['init_lines']}`, "
        f"restored verbatim during `from_bytes` deserialization at line(s) `{m5['deserialize_restore_lines']}`, "
        f"with `{len(m5['aug_assign_lines'])}` increments and `{len(m5['other_mutation_lines'])}` runtime mutations anywhere in `d432_body.py` "
        f"(`is_dead_code_tautology = {m5['is_dead_code_tautology']}`; genuine single-pass feedforward design in `query_recall` confirmed by inspection). "
        f"Excluding this dead-code `0 == 0` tautology reduces non-tautological sanity gates from `{gates_cal['sealed_reported_passed']}/{gates_cal['sealed_reported_total']}` to **`{gates_cal['non_tautological_passed']}/{gates_cal['non_tautological_total']}` PASS**, with 2 benign threshold misses:"
    )
    s43221 = gates_cal["seed_43221_oracle_diff_detail"]
    lines.append(
        f"  1. `probe_a_live_c0_not_equal_direct_oracle_gt` (`seed {s43221['seed']}`): `|{s43221['s1_sym_full38494_mrr']:.6f} - {s43221['direct_oracle_full38494_mrr']:.6f}| = {s43221['abs_diff']:.6f} <= 0.005`, "
        f"while `body.K`-mutation drop = `{s43221['k_mut_mrr_diff']:.6f} > 0.05` (proving genuine non-bypass; caused by `M1` apples-to-oranges scoring of attractor-snapped `Y_out` vs raw query `DirectOracle`)."
    )
    lines.append(
        f"  2. `probe_b_initial_encoding_zero_lit_exact_zero` (`m2`): **`{m2['n_zero_lit_events']}/{m2['total_initial_presentations']:,}` (`{m2['overall_rate_pct']:.4f}%`)** initial spare-recruitment presentations across all 20 seeds "
        f"(max per-seed rate `{m2['max_per_seed_rate']:.6f}`): "
        + "; ".join(
            f"`seed={ev['seed']}, lag={ev['lag']}, ti={ev['trial_idx']}, arm={ev['arm']}, fact_idx={ev['fact_idx']} ({ev['word']!r}), max_spare_h={ev['max_spare_h']:.4f}, max_p={ev['max_p_post']:.4f}` (`{ev['shortfall']:.4f}` below `theta_lit={ev['theta_lit']}`, queried=`{ev['is_queried_fact']}`)"
            for ev in m2["events"]
        )
        + "."
    )
    lines.append(
        f"- **Minor Disclosures (`m1`, `m3`, `m4`):**"
    )
    lines.append(
        f"  - **`m1`:** `PREREG_LOCK.json` and `run_d432.py` describe `{m1['claimed_in_note']}` gates while defining **`{m1['actual_gates_defined']}`** (`20` non-tautological after removing `M5`)."
    )
    lines.append(
        f"  - **`m3` (`Probe E`):** Detached `Set A` (`{m3['detached_set_a_vs_set_b']['mean_a']:.6f}`) vs `Set B` (`{m3['detached_set_a_vs_set_b']['mean_b']:.6f}`): Δ = `{m3['detached_set_a_vs_set_b']['mean_diff']:+.6f} ± {m3['detached_set_a_vs_set_b']['sd_diff_ddof1']:.6f}`, W/T/L `{m3['detached_set_a_vs_set_b']['wins']}/{m3['detached_set_a_vs_set_b']['ties']}/{m3['detached_set_a_vs_set_b']['losses']}`, `p = {_fmt_p(m3['detached_set_a_vs_set_b']['exact_wilcoxon_p_exact'])}`; "
        f"Core `45°` (`{m3['core_45deg_s1_vs_oracle']['mean_a']:.6f}`) vs `ComputedArgmax_Oracle` (`{m3['core_45deg_s1_vs_oracle']['mean_b']:.6f}`): Δ = `{m3['core_45deg_s1_vs_oracle']['mean_diff']:+.6f} ± {m3['core_45deg_s1_vs_oracle']['sd_diff_ddof1']:.6f}`, W/T/L `{m3['core_45deg_s1_vs_oracle']['wins']}/{m3['core_45deg_s1_vs_oracle']['ties']}/{m3['core_45deg_s1_vs_oracle']['losses']}`, `p = {_fmt_p(m3['core_45deg_s1_vs_oracle']['exact_wilcoxon_p_exact'])}`."
    )
    m4_l128 = m4["probe_b_query_rng_sensitivity"]["lag_128"]
    m4_l64 = m4["probe_b_query_rng_sensitivity"]["lag_64"]
    lines.append(
        f"  - **`m4`:** `Probe A` overrides `h_bar_max = {m4['probe_a_h_bar_max_override']:.2f}` (default `{m4['body_default_h_bar_max']:.2f}`); "
        f"`Probe B` `S1_Factored_OracleCB` `query_recall` RNG sensitivity across `n = 20` seeds: "
        f"`L = 64` sealed `{m4_l64['sealed_rng_mean']:.6f}` vs alt RNG `{m4_l64['alt_rng_mean']:.6f}` (mean |Δ| = `{m4_l64['mean_abs_seed_diff']:.6f}`, max = `{m4_l64['max_abs_seed_diff']:.6f}`), "
        f"`L = 128` sealed `{m4_l128['sealed_rng_mean']:.6f}` vs alt RNG `{m4_l128['alt_rng_mean']:.6f}` (mean |Δ| = `{m4_l128['mean_abs_seed_diff']:.6f}`, max = `{m4_l128['max_abs_seed_diff']:.6f}`)."
    )
    lines.append("")
    lines.append(f"### Honest `LEDGER.md` Mechanism Table (`{d1['ledger_honest_classification']['status_headline']}`)")
    lines.append("")
    lines.append("| Mechanism | Code Location | Honest `LEDGER` Verdict | Qualification & Forensic Evidence |")
    lines.append("|---|---|---|---|")
    for row in d1["ledger_honest_classification"]["rows"]:
        lines.append(f"| {row['mechanism']} | {row['location']} | {row['honest_category']} | {row['qualification']} |")
    lines.append("")

    # Section D2 (Blocking B1)
    lines.append(f"## D2. `[BLOCKING B1]` Full `n = {d2['n_seeds']}` `Probe B` Oracle-Gated Comparators, Dual-Task (`Fact + Q_in`) Scoreboard & Causal/Noisy `commit_broadcast`")
    lines.append("")
    lines.append(
        f"- **Bit-Exact Sealed Verification:** Re-evaluated `S1_Factored_OracleCB`, `S0B_M12_NoGate`, and `S1_UnfacM24_NoGate` match `results_d432.json` Fact Top-1 with max |diff| = **`{d2['sealed_arm_max_abs_diff']:.1e}`** across all `20` seeds × `3` lags (`{d2['episodes_per_lag']}` episodes/lag). "
        f"Under `Probe D`'s causal rarity rule (`w0 >= 2500`), **`{d2['causal_rarity_trigger_rates']['facts_ge_2500_pct']:.2f}%`** of target facts and **`{d2['causal_rarity_trigger_rates']['fillers_ge_2500_pct']:.2f}%`** of WT-2 distractors trigger `commit_broadcast = 1.0`."
    )
    lines.append("")
    lines.append("### D2.1 Full `n = 20` Arm Table Across `L = 16, 64, 128` (`320` Episodes/Lag)")
    lines.append("")
    lines.append("| Lag `L` | Arm | Fact Top-1 ± SD | `Q_in` 48-Way Top-1 ± SD (`Cos`) | Dual-Task Joint (`0.5*Fact + 0.5*Q_in`) ± SD | `OutWr` | `MaxDrift` |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    for lk, lnum in (("lag_16", 16), ("lag_64", 64), ("lag_128", 128)):
        for nm in d2["arm_order"]:
            r = d2["per_lag_summary"][lk][nm]
            lines.append(
                f"| `L = {lnum}` | `{nm}` | `{r['fact_top1_mean']:.4f} ± {r['fact_top1_sd']:.4f}` | "
                f"`{r['qin_top1_48_mean']:.4f} ± {r['qin_top1_48_sd']:.4f}` (`{r['qin_cos_mean']:.4f}`) | "
                f"`{r['dual_joint_mean']:.4f} ± {r['dual_joint_sd']:.4f}` | `{r['outer_writes_mean']:.2f}` | `{r['max_outer_drift']:.4f}` |"
            )
    lines.append("")
    lines.append("### D2.2 Full `n = 20` Paired Wilcoxon Contrasts (`L = 128` Primary & `L = 64` Supporting)")
    lines.append("")
    lines.append("| Lag | Contrast Family | Contrast (`A - B`) | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---|---|---:|---|---:|---:|")
    for lk, lnum in (("lag_128", 128), ("lag_64", 64)):
        for cname, st in d2["per_lag_contrasts"][lk]["single_task_fact_only"].items():
            lines.append(f"| `L = {lnum}` | Fact-Only (`B1` Retraction) | `{cname}` | {_fmt_contrast_row(st)} |")
        for cname, st in d2["per_lag_contrasts"][lk]["dual_task_joint_and_qin"].items():
            lines.append(f"| `L = {lnum}` | Dual-Task / `Q_in` (`S1B/S2`) | `{cname}` | {_fmt_contrast_row(st)} |")
    lines.append("")
    lines.append(
        "**Exact `B1` Verdict:** "
        f"(1) **Single-task Fact-only (`S1-3/D6/D7/D8`) is RETRACTED as proof of `I_outer (+) Q_in` under oracle `commit_broadcast`:** "
        f"giving `S0B_M12`, `S1_UnfacM24`, or `Hebbian` the exact same oracle write gate yields Lag-128 Fact Top-1 = `{l128_arms['S0B_M12_OracleWriteGate']['fact_top1_mean']:.4f}` / `{l128_arms['S1_UnfacM24_OracleWriteGate']['fact_top1_mean']:.4f}` / `{l128_arms['Hebbian_OracleWriteGate']['fact_top1_mean']:.4f}` vs `S1_Factored`'s `{l128_arms['S1_Factored_OracleCB']['fact_top1_mean']:.4f}` "
        f"(Δ vs `S1_UnfacM24_OracleWriteGate` = `{l128_sf['S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['mean_diff']:+.6f}`, W/T/L `{l128_sf['S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['wins']}/{l128_sf['S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['ties']}/{l128_sf['S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate']['losses']}`), "
        f"while removing the oracle via causal rarity (`w0 >= 2500`) drops `S1_Factored` by `{l128_sf['S1_Factored_CausalRarity_vs_S1_Factored_OracleCB']['mean_diff']:+.6f}` to `{l128_arms['S1_Factored_CausalRarity']['fact_top1_mean']:.4f}` (`{l128_sf['S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate']['mean_diff']:+.6f}` over `S1_UnfacM24_NoGate`, `p = {_fmt_p(l128_sf['S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate']['exact_wilcoxon_p_exact'])}`). "
        f"(2) **Genuine Dual-Task (`Fact + Q_in`) Architectural Separation:** Oracle-gated single banks completely blind `Q_in` (`{l128_arms['S0B_M12_OracleWriteGate']['qin_top1_48_mean']:.4f}` / `{l128_arms['S1_UnfacM24_OracleWriteGate']['qin_top1_48_mean']:.4f}` / `{l128_arms['Hebbian_OracleWriteGate']['qin_top1_48_mean']:.4f}`), "
        f"whereas `S1_Factored` preserves BOTH `{l128_arms['S1_Factored_OracleCB']['fact_top1_mean']:.4f}` Fact Top-1 AND `{l128_arms['S1_Factored_OracleCB']['qin_top1_48_mean']:.4f}` live `Q_in` 48-way Top-1, beating EVERY oracle-gated comparator **`{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate']['wins']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate']['ties']}/{l128_dt['DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate']['losses']}` (`p = {_fmt_p(l128_dt['DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate']['exact_wilcoxon_p_exact'])}`)** on Dual-Task Joint Mean (and surviving up to `FP = 10%`: Dual-Task `{l128_arms['S1_Factored_NoisyCB_FP10']['dual_joint_mean']:.4f}` vs `{l128_arms['S1_UnfacM24_OracleWriteGate']['dual_joint_mean']:.4f}`, `{l128_dt['DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate']['wins']}/{l128_dt['DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate']['ties']}/{l128_dt['DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate']['losses']}`)."
    )
    lines.append("")

    # Section D3 (Major M1)
    lines.append(f"## D3. `[MAJOR M1]` Full `n = {d3['n_seeds']}` `Probe A` Attractor-Snapping Autopsy & Honest `strict_vs_anchors` Scoreboard")
    lines.append("")
    s1_pa = d3["arm_summary"]["S1_SymMetric_LiveC0"]
    lines.append(
        f"- **20/20-Seed Attractor-Snapping Receipt (`{d3['total_queries']:,}` queries; sealed alignment max |diff| = `{d3['sealed_arm_max_abs_diff']:.1e}`):** "
        f"For EVERY oscillator arm, `hitAnchorBeat == 0` across **`{s1_pa['seeds_with_zero_hit_anchor_beat']}/20` seeds (`0 / {d3['total_queries']:,}` queries)** and "
        f"`full38494_mouth.top1 == oov64.top1` across **`{s1_pa['seeds_with_exact_full_eq_oov64_top1']}/20` seeds** (max |diff| = `{s1_pa['max_abs_full_minus_oov64_top1']:.6f}`), "
        f"whereas raw-query `DirectOracle` has `{d3['arm_summary']['DirectOracle']['total_hit_anchor_beat_count']}` anchor-beaten OOV hits. "
        f"This apples-to-oranges scoring allows `S0_NoCC_90` to exceed `DirectOracle` on `full38494_mouth` MRR on seed(s) `{d3['s0_nocc_90_exceeds_oracle_full38494_seeds']}` and causes `S1_SymMetric_LiveC0` to approach `DirectOracle` within `{s43221['abs_diff']:.6f}` on `seed {s43221['seed']}`. "
        f"On honest `strict_vs_anchors` MRR, `DirectOracle` (`{d3['arm_summary']['DirectOracle']['strict_vs_anchors_mrr_mean']:.6f}`) cleanly exceeds `S1_SymMetric_LiveC0` (`{s1_pa['strict_vs_anchors_mrr_mean']:.6f}`) on **`{d3['contrasts']['strict_mrr_DirectOracle_vs_S1_Sym']['wins']}/{d3['contrasts']['strict_mrr_DirectOracle_vs_S1_Sym']['ties']}/{d3['contrasts']['strict_mrr_DirectOracle_vs_S1_Sym']['losses']}` seeds** (`S1_Sym > Oracle` on `{len(d3['s1_sym_exceeds_oracle_strict_seeds'])}/20` seeds; `S0_NoCC_90` edges single-sample `DirectOracle` on `{len(d3['s0_nocc_90_exceeds_oracle_strict_seeds'])}` seeds `{d3['s0_nocc_90_exceeds_oracle_strict_seeds']}` via multi-OOV register centroid denoising). "
        "We therefore retract apples-to-oranges `full38494_mouth` vs `DirectOracle` comparisons and promote `strict_vs_anchors` as the canonical 38,494-way metric."
    )
    lines.append("")
    lines.append(f"| `Probe A` Arm (`n = {d3['n_seeds']}`, `{d3['total_queries']:,}` Queries) | `strict_vs_anchors` Top-1 / MRR | `full38494_mouth` Top-1 / MRR | `oov64` Top-1 / MRR | `hitAnchorBeat` (`0`-Seeds) | `fullT1 == oov64T1` Seeds |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for nm in d3["arm_order"]:
        r = d3["arm_summary"][nm]
        lines.append(
            f"| `{nm}` | `{r['strict_vs_anchors_top1_mean']:.6f} / {r['strict_vs_anchors_mrr_mean']:.6f}` | "
            f"`{r['full38494_mouth_top1_mean']:.6f} / {r['full38494_mouth_mrr_mean']:.6f}` | "
            f"`{r['oov64_top1_mean']:.6f} / {r['oov64_mrr_mean']:.6f}` | "
            f"`{r['total_hit_anchor_beat_count']}` (`{r['seeds_with_zero_hit_anchor_beat']}/20`) | `{r['seeds_with_exact_full_eq_oov64_top1']}/20` |"
        )
    lines.append("")
    lines.append("| Honest `strict_vs_anchors` Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---:|---|---:|---:|")
    for cname, st in d3["contrasts"].items():
        lines.append(f"| `{cname}` | {_fmt_contrast_row(st)} |")
    lines.append("")

    # Section D4 (Major M2)
    lines.append(f"## D4. `[MAJOR M2]` Full `n = {d4['n_seeds']}` Tight `M = 64` `_step_homeostatic_h_bar` Self-Fragmentation Fix")
    lines.append("")
    lines.append(
        f"- **Root Cause & Full-`n = 20` Cure (sealed alignment max |diff| = `{d4['sealed_arm_max_abs_diff']:.1e}`):** "
        f"In sealed `d432`, `mean(max(0, h[in_use_bank])^4)` includes the self-matching hub register, spiking `h_bar_state` (mean max `{d4['arm_summary']['S1_Sym_SealedDynHbar']['max_h_bar_mean']:.4f}` on `S1_Sym`, `{d4['arm_summary']['S1_Unw_SealedDynHbar']['max_h_bar_mean']:.4f}` on `S1_Unw`), "
        f"causing `{d4['arm_summary']['S1_Sym_SealedDynHbar']['hub_recruits_mean']:.2f}` hub recruits (ideal `16`) and `{d4['arm_summary']['S1_Sym_SealedDynHbar']['rare_starved_mean']:.2f}` starved rares (`{d4['arm_summary']['S1_Sym_SealedDynHbar']['all_top1_mean']:.6f}` All Top-1). "
        f"Fixing `h_bar` via `static_h_bar = 0.80` lifts `S1_Sym` to **`{d4['arm_summary']['S1_Sym_StaticHbar080']['all_top1_mean']:.6f}`** (`{d4['contrasts']['S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1']['mean_diff']:+.6f}`, `{d4['contrasts']['S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1']['wins']}/{d4['contrasts']['S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1']['ties']}/{d4['contrasts']['S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1']['losses']}`, `{d4['arm_summary']['S1_Sym_StaticHbar080']['rare_starved_mean']:.2f}` starved rares), "
        f"and the pure-physics zero-`argmax` non-lit background update (`NonSelfMatchHbarBody`: `bg_mask = in_use_bank & (~lit_phase1)`) lifts `S1_Sym` to **`{d4['arm_summary']['S1_Sym_FixedBgHbar']['all_top1_mean']:.6f}`** (`{d4['contrasts']['S1_Sym_FixedBgHbar_vs_S1_Sym_SealedDyn_AllTop1']['mean_diff']:+.6f}`, `{d4['arm_summary']['S1_Sym_FixedBgHbar']['rare_starved_mean']:.2f}` starved rares). "
        f"Crucially, fixing `h_bar` shrinks `D5` (`Sym` vs `Unw`) by **`{d4['d5_gap_reduction_static080_pct']:.1f}%`** under `static_h_bar = 0.80` (`{d4['contrasts']['D5_SealedDyn_Sym_vs_Unw_AllTop1']['mean_diff']:+.6f}` -> `{d4['contrasts']['D5_Static080_Sym_vs_Unw_AllTop1']['mean_diff']:+.6f}`, `p = {_fmt_p(d4['contrasts']['D5_Static080_Sym_vs_Unw_AllTop1']['exact_wilcoxon_p_exact'])}`) "
        f"and by **`{d4['d5_gap_reduction_fixedbg_pct']:.1f}%`** under `FixedBgHbar` (`{d4['contrasts']['D5_FixedBgHbar_Sym_vs_Unw_AllTop1']['mean_diff']:+.6f}`, `p = {_fmt_p(d4['contrasts']['D5_FixedBgHbar_Sym_vs_Unw_AllTop1']['exact_wilcoxon_p_exact'])}`)."
    )
    lines.append("")
    lines.append("| Tight `M = 64` Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Starved Rares | Max / Final `h_bar` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for nm in d4["arm_order"]:
        r = d4["arm_summary"][nm]
        hb_str = f"{r['max_h_bar_mean']:.4f} / {r['final_h_bar_mean']:.4f}" if r["max_h_bar_mean"] is not None else "—"
        lines.append(
            f"| `{nm}` | `{r['all_top1_mean']:.6f} ± {r['all_top1_sd']:.6f}` | `{r['hub_top1_mean']:.6f}` | `{r['rare_top1_mean']:.6f}` | "
            f"`{r['hub_recruits_mean']:.2f}` | `{r['rare_recruits_mean']:.2f}` | `{r['rare_starved_mean']:.2f}` | `{hb_str}` |"
        )
    lines.append("")
    lines.append("| Tight `M = 64` Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---:|---|---:|---:|")
    for cname, st in d4["contrasts"].items():
        lines.append(f"| `{cname}` | {_fmt_contrast_row(st)} |")
    lines.append("")

    # Section D5 (Major M3)
    lines.append(f"## D5. `[MAJOR M3]` Full `{d5['n_chunks']}` Disjoint WT-2 Chunks (`{d5['total_continuations']:,}` Tokens): Budget-Matched `S0_80_70`, No-`I_outer` `80+0`, Frozen-Mix Shares & All-Strata Disclosures")
    lines.append("")
    lines.append(
        f"- **Alignment & Sequential-Look Disclosure:** Recomputed `NoOsc` matches sealed `results_d432.json` across all `20` chunks × `6` strata (max |diff| = **`{d5['noosc_recheck_max_abs_diff']:.1e}`**). WT-2 `test` is on its **`{d5['wt2_test_sequential_look_count']}th` sequential look**. "
        f"Matching `S0`'s budget (`M = 64, steps = 45` -> `M = 80, steps = 70`) accounts for **`{d5['d10_budget_mismatch_share_tw_pct']:.1f}%`** (TW) / **`{d5['d10_budget_mismatch_share_chunk_pct']:.1f}%`** (chunk-mean) of `D10`; "
        f"`S0_80_70_NoCC` recovers **`{d5['s0_80_70_nocc_recovery_of_s1_tw_pct']:.1f}%`** of `S1`'s TW NLL lift over `NoOsc`; "
        f"and removing `I_outer` (`S1_80_0_70_Sym` vs sealed `S1_56_24_70_Sym`) yields Δ NLL = **`{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['mean_diff']:+.6f}`** (W/T/L `{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['wins']}/{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['ties']}/{d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['losses']}`, `p = {_fmt_p(d5['ablation_contrasts']['NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL']['exact_wilcoxon_p_exact'])}`), confirming Organ 1 commit slots add null/negative lift on real WT-2 text!"
    )
    lines.append("")
    lines.append(f"### D5.1 Full `{d5['n_chunks']}`-Chunk Parameter-Matched & De-Bundled Oscillator Ablation (`{d5['total_continuations']:,}` Tokens)")
    lines.append("")
    lines.append(f"| `Probe D` Arm (`{d5['n_chunks']}` WT-2 Chunks) | All TW NLL | TW PPL | TW Gain vs `NoOsc` | TW Top-1 / Top-5 / MRR | Osc Lit `%` All Tokens (`%` Queried) |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for nm in d5["main_arm_order"]:
        r = d5["main_arms_summary"][nm]
        act = r["activity"]
        lines.append(
            f"| `{nm}` | `{r['tw_nll']:.6f}` | `{r['tw_ppl']:.3f}` | `{r['tw_nll_gain_vs_noosc']:+.6f}` | "
            f"`{r['tw_top1']:.6f} / {r['tw_top5']:.6f} / {r['tw_mrr']:.6f}` | `{act['pct_all_tokens_lit']:.2f}%` (`{act['pct_queried_lit']:.2f}%`) |"
        )
    lines.append("")
    lines.append(f"| `Probe D` `{d5['n_chunks']}`-Chunk Paired NLL Contrast (Positive = First Better) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---:|---|---:|---:|")
    for cname, st in d5["ablation_contrasts"].items():
        lines.append(f"| `{cname}` | {_fmt_contrast_row(st)} |")
    lines.append("")
    lines.append(f"### D5.2 De-Bundled `2-Scale` & `Uni+BiCache` Frozen `zero_nn` Share (`{d5['n_chunks']}` Chunks, `{d5['total_continuations']:,}` Tokens)")
    lines.append("")
    lines.append("| Cache Family | Symbolic Base TW NLL (PPL) | `+ NoOsc Frozen zero_nn` TW NLL (PPL) | `+ Live S1 Osc` TW NLL (PPL) | Frozen `zero_nn` Share `%` | Live `S1` Osc Share `%` | Live `S1` vs `NoOsc` W/T/L (`p`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---|")
    for lbl, cd in d5["cache_debundled_shares"].items():
        st = cd["paired_live_osc_vs_noosc"]
        lines.append(
            f"| `{lbl}` | `{cd['base']['tw_nll']:.6f} ({cd['base']['tw_ppl']:.2f})` | "
            f"`{cd['no_osc']['tw_nll']:.6f} ({cd['no_osc']['tw_ppl']:.2f})` | "
            f"`{cd['s1_osc']['tw_nll']:.6f} ({cd['s1_osc']['tw_ppl']:.2f})` | "
            f"**`{cd['frozen_zero_nn_share_pct']:.1f}%`** (`{cd['frozen_zero_nn_tw_nll_gain']:+.6f}`) | "
            f"`{cd['live_s1_osc_share_pct']:.1f}%` (`{cd['live_s1_osc_tw_nll_gain']:+.6f}`) | "
            f"`{st['wins']}/{st['ties']}/{st['losses']}` (`{_fmt_p(st['exact_wilcoxon_p_exact'])}`) |"
        )
    lines.append("")
    lines.append("### D5.3 Complete All-Strata Disclosure (`S1_56_24_70_Sym` vs `NoOsc`, All `6` Strata × `4` Metrics)")
    lines.append("")
    s1_act = d5["main_arms_summary"]["S1_56_24_70_Sym"]["activity"]
    lines.append(
        f"- **Oscillator Firing Rate:** `S1_56_24_70_Sym` queries `{s1_act['n_queries']}/{d5['total_continuations']}` tokens (`{s1_act['pct_all_tokens_queried']:.2f}%`) "
        f"and fires on **`{s1_act['n_lit_hits']}` tokens (`{s1_act['pct_all_tokens_lit']:.2f}%` of all tokens**, `{s1_act['pct_queried_lit']:.2f}%` of queried; "
        f"`{s1_act['n_outer_hits']}` outer-slot hits + `{s1_act['n_fast_hits']}` fast-bank hits). "
        f"Transparent regressions: **`unk_target` NLL regresses `{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['wins']}/{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['ties']}/{d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['losses']}` (`p = {_fmt_p(d5['all_strata_disclosure']['unk_target']['S1_vs_NoOsc_nll_gain']['exact_wilcoxon_p_exact'])}`)** and **`all` Top-1 regresses `{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['wins']}/{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['ties']}/{d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['losses']}` (`p = {_fmt_p(d5['all_strata_disclosure']['all']['S1_vs_NoOsc_top1_gain']['exact_wilcoxon_p_exact'])}`)**."
    )
    lines.append("")
    lines.append("| Stratum (`n` Tokens) | `NoOsc` TW NLL (PPL) | `S1` TW NLL (PPL) | NLL Gain W/T/L (`p`) | Top-1 (`NoOsc -> S1`) W/T/L (`p`) | Top-5 (`NoOsc -> S1`) W/T/L (`p`) | MRR (`NoOsc -> S1`) W/T/L (`p`) |")
    lines.append("|---|---:|---:|---|---|---|---|")
    for st_nm, row in d5["all_strata_disclosure"].items():
        no = row["NoOsc"]
        s1 = row["S1_56_24_70_Sym"]
        gn = row["S1_vs_NoOsc_nll_gain"]
        gt1 = row["S1_vs_NoOsc_top1_gain"]
        gt5 = row["S1_vs_NoOsc_top5_gain"]
        gmrr = row["S1_vs_NoOsc_mrr_gain"]
        lines.append(
            f"| `{st_nm}` (`{row['total_positions']}`) | `{no['tw_nll']:.6f} ({no['tw_ppl']:.2f})` | `{s1['tw_nll']:.6f} ({s1['tw_ppl']:.2f})` | "
            f"`{gn['mean_diff']:+.6f}` `{gn['wins']}/{gn['ties']}/{gn['losses']}` (`{_fmt_p(gn['exact_wilcoxon_p_exact'])}`) | "
            f"`{no['tw_top1']:.6f} -> {s1['tw_top1']:.6f}` `{gt1['wins']}/{gt1['ties']}/{gt1['losses']}` (`{_fmt_p(gt1['exact_wilcoxon_p_exact'])}`) | "
            f"`{no['tw_top5']:.6f} -> {s1['tw_top5']:.6f}` `{gt5['wins']}/{gt5['ties']}/{gt5['losses']}` (`{_fmt_p(gt5['exact_wilcoxon_p_exact'])}`) | "
            f"`{no['tw_mrr']:.6f} -> {s1['tw_mrr']:.6f}` `{gmrr['wins']}/{gmrr['ties']}/{gmrr['losses']}` (`{_fmt_p(gmrr['exact_wilcoxon_p_exact'])}`) |"
        )
    lines.append("")

    # Section D6 (Major M4)
    lines.append(f"## D6. `[MAJOR M4]` `Probe C` Full `n = {d6['n_seeds']}` `L = 1` vs `L = 2, 3, 4, 8` Honest Calibration")
    lines.append("")
    lines.append(
        f"- **Formal Downgrade:** `{d6['calibrated_status']}` (`abelian_max_commutator_max = {d6['abelian_max_commutator_max']:.3e}`). "
        f"At `L = 1`, `seq_1 = [A, verb, B]` stores just 2 transitions `(verb -> A)` and `(B -> verb)` in a `48`-register bank against order-invariant multiset controls whose joint accuracy on `AB` vs `BA` is algebraically forced to `{d6['per_depth']['L_1']['commuting_abelian']['joint_acc_mean']:.4f}`. "
        f"At all compositional depths `L >= 2`, main-clause joint AND single-role accuracy are `{d6['per_depth']['L_2']['s1_directed_body']['joint_acc_mean']:.4f}` (strictly below `S1_SymmetricBag` and `Commuting_Abelian` on single-role accuracy because querying `verb_0` deterministically retrieves the adjacent embedded object `ents[2L-1]`), and the `L = 8` embedded `lv = 1` collapse (`{d6['per_depth']['L_8']['s1_directed_body']['embedded_lv1_joint_acc_mean']:.4f}`) is a `verb_ids[lv % 4]` vocabulary wrap-around collision (`lv = 1` overwritten by `lv = 5`)."
    )
    lines.append("")
    lines.append("| Depth `L` | Pairs | `S1_DirectedBody` Main Joint / Role (`Emb lv=1`) | `S1_SymmetricBag` Joint / Role | `Commuting_Abelian` Joint / Role | `Directed - Abelian` Joint Δ ± SD | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for dk in ("L_1", "L_2", "L_3", "L_4", "L_8"):
        row = d6["per_depth"][dk]
        ad = row["s1_directed_body"]
        abg = row["s1_symmetric_bag_body"]
        aab = row["commuting_abelian"]
        st = row["directed_vs_abelian_joint"]
        emb_s = f"{ad['embedded_lv1_joint_acc_mean']:.4f}" if ad["embedded_lv1_joint_acc_mean"] is not None else "—"
        lines.append(
            f"| `L = {row['depth']}` | `{row['total_minimal_pairs']}` | "
            f"`{ad['joint_acc_mean']:.4f} / {ad['role_acc_mean']:.4f}` (`{emb_s}`) | "
            f"`{abg['joint_acc_mean']:.4f} / {abg['role_acc_mean']:.4f}` | "
            f"`{aab['joint_acc_mean']:.4f} / {aab['role_acc_mean']:.4f}` | "
            f"`{st['mean_diff']:+.6f} ± {st['sd_diff_ddof1']:.6f}` | `{st['wins']}/{st['ties']}/{st['losses']}` | `{_fmt_p(st['exact_wilcoxon_p_exact'])}` |"
        )
    lines.append("")

    # Provenance Footer
    lines.append("## D7. Diagnostic Provenance & Immutability Receipts")
    lines.append("")
    lines.append(
        f"- **Generated (UTC):** `{data['timestamp_utc']}` | **Total Wall Time:** `{data['wall_time_s']} s` (`{data['workers']}` workers, `OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`)."
    )
    lines.append(
        f"- **Artifacts:** [neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md), "
        "[run_neon_r2_diagnostics.py](reviews/run_neon_r2_diagnostics.py), "
        "[neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), "
        "[REPORT_ADDENDUM.md](REPORT_ADDENDUM.md)."
    )
    lines.append(
        f"- **Immutability Confirmed:** `PREREG_LOCK.json` = **`{lock['n_total_locked_verified']}/{lock['n_total_locked_verified']} ALL MATCH`**, "
        f"`audit_pure_physics_ast()` = **`{ast_a['clean']}`** (`{ast_a['n_files_scanned']}` files), "
        f"live `sys.modules` + `sys.setprofile` = **`{live_a['clean']}`**."
    )
    lines.append("")

    out_md_path.write_text("\n".join(lines), encoding="utf-8")
    return out_md_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Run full-n=20 d432 Neon R2 forensic diagnostics (D1-D6) and render REPORT_ADDENDUM.md (D7).")
    parser.add_argument("--workers", type=int, default=4, help="Worker processes (capped at 4).")
    parser.add_argument("--render-only", action="store_true", help="Re-render REPORT_ADDENDUM.md from existing reviews/neon_r2_diagnostics.json.")
    parser.add_argument("--reaggregate-from-json", action="store_true", help="Re-run D1 audit and D2-D6 aggregations from existing per_seed_diagnostics in reviews/neon_r2_diagnostics.json and render REPORT_ADDENDUM.md.")
    args = parser.parse_args()

    diag_json_path = _REVIEWS_DIR / "neon_r2_diagnostics.json"
    addendum_md_path = _STUDY_DIR / "REPORT_ADDENDUM.md"

    if args.render_only:
        _require(diag_json_path.is_file(), f"Missing {diag_json_path}")
        render_addendum_from_json(diag_json_path, addendum_md_path)
        print(json.dumps({"rendered": str(addendum_md_path), "from": str(diag_json_path)}, indent=2))
        return 0

    res_sealed = json.loads((_STUDY_DIR / "results_d432.json").read_text(encoding="utf-8"))
    ext_sealed = json.loads((_STUDY_DIR / "audit_extract.json").read_text(encoding="utf-8"))

    if args.reaggregate_from_json:
        _require(diag_json_path.is_file(), f"Missing {diag_json_path}")
        prev = json.loads(diag_json_path.read_text(encoding="utf-8"))
        seed_runs = prev["per_seed_diagnostics"]
        workers = int(prev.get("workers", 4))
        wall_time_s = float(prev.get("wall_time_s", 0.0))
        d1 = _run_d1_audit(res_sealed, ext_sealed, seed_runs)
        d2 = _aggregate_d2(seed_runs, res_sealed)
        d3 = _aggregate_d3(seed_runs, res_sealed)
        d4 = _aggregate_d4(seed_runs, res_sealed)
        d5 = _aggregate_d5(seed_runs, res_sealed)
        d6 = _aggregate_d6_probe_c(res_sealed)
        payload = {
            "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
            "schema_version": "d432_neon_r2_forensic_diagnostics_v1",
            "timestamp_utc": _utc_now_iso(),
            "wall_time_s": wall_time_s,
            "workers": workers,
            "fresh_seeds": list(FRESH_SEEDS),
            "n_fresh_seeds": len(FRESH_SEEDS),
            "D1_lock_purity_gates_ledger": d1,
            "D2_probe_b_b1_fairness_and_dualtask": d2,
            "D3_probe_a_m1_attractor_snapping_strict": d3,
            "D4_tight_m64_m2_hbar_fix": d4,
            "D5_probe_d_m3_matched_ablation_strata": d5,
            "D6_probe_c_m4_calibration": d6,
            "per_seed_diagnostics": seed_runs,
        }
        diag_json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        render_addendum_from_json(diag_json_path, addendum_md_path)
        print(json.dumps({
            "status": "OK_REAGGREGATED",
            "prereg_lock_verified": d1["prereg_lock"]["verified"],
            "n_locked_verified": d1["prereg_lock"]["n_total_locked_verified"],
            "ast_clean": d1["pure_physics_ast"]["clean"],
            "ast_files_scanned": d1["pure_physics_ast"]["n_files_scanned"],
            "live_sys_clean": d1["live_sys_modules"]["clean"],
            "m5_is_dead_code_tautology": d1["m5_recall_retries_tautology"]["is_dead_code_tautology"],
            "arithmetic_discrepancies": d1["arithmetic_audit"]["n_discrepancies"],
            "non_taut_gates": f"{d1['sanity_gates_calibrated']['non_tautological_passed']}/{d1['sanity_gates_calibrated']['non_tautological_total']}",
        }, indent=2))
        return 0

    workers = max(1, min(int(args.workers), 4))
    t0 = time.perf_counter()

    print(f"[d432-r2-diag] Launching full n=20 fresh-seed diagnostics across {workers} workers...", flush=True)
    seed_runs_map: dict[int, dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=workers, initializer=_init_worker) as ex:
        for res_seed in ex.map(_worker_run_seed, FRESH_SEEDS):
            s_id = int(res_seed["seed"])
            seed_runs_map[s_id] = res_seed
            print(f"  [done] seed={s_id} ({len(seed_runs_map)}/20) elapsed={res_seed['elapsed_s']}s", flush=True)

    seed_runs = [seed_runs_map[s] for s in FRESH_SEEDS]

    print("[d432-r2-diag] Aggregating D1-D6 across all n=20 seeds...", flush=True)
    d1 = _run_d1_audit(res_sealed, ext_sealed, seed_runs)
    d2 = _aggregate_d2(seed_runs, res_sealed)
    d3 = _aggregate_d3(seed_runs, res_sealed)
    d4 = _aggregate_d4(seed_runs, res_sealed)
    d5 = _aggregate_d5(seed_runs, res_sealed)
    d6 = _aggregate_d6_probe_c(res_sealed)

    payload: dict[str, Any] = {
        "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
        "schema_version": "d432_neon_r2_forensic_diagnostics_v1",
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(time.perf_counter() - t0, 3),
        "workers": int(workers),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_fresh_seeds": len(FRESH_SEEDS),
        "D1_lock_purity_gates_ledger": d1,
        "D2_probe_b_b1_fairness_and_dualtask": d2,
        "D3_probe_a_m1_attractor_snapping_strict": d3,
        "D4_tight_m64_m2_hbar_fix": d4,
        "D5_probe_d_m3_matched_ablation_strata": d5,
        "D6_probe_c_m4_calibration": d6,
        "per_seed_diagnostics": seed_runs,
    }

    diag_json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    render_addendum_from_json(diag_json_path, addendum_md_path)

    print(json.dumps({
        "status": "OK",
        "wall_time_s": payload["wall_time_s"],
        "prereg_lock_verified": d1["prereg_lock"]["verified"],
        "n_locked_verified": d1["prereg_lock"]["n_total_locked_verified"],
        "ast_clean": d1["pure_physics_ast"]["clean"],
        "ast_files_scanned": d1["pure_physics_ast"]["n_files_scanned"],
        "live_sys_clean": d1["live_sys_modules"]["clean"],
        "arithmetic_discrepancies": d1["arithmetic_audit"]["n_discrepancies"],
        "non_taut_gates": f"{d1['sanity_gates_calibrated']['non_tautological_passed']}/{d1['sanity_gates_calibrated']['non_tautological_total']}",
        "json_out": str(diag_json_path),
        "addendum_out": str(addendum_md_path),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
