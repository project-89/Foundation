"""
Stage S18 (`d458_pure_physics_language3_v4`) — Cryptographically Locked Runner, `val_dev` Calibration
Receipt Logger (`VAL_DEV_TUNING_LOG.json`), Exact `2^20` DP Wilcoxon + Holm + BH-FDR, Dual-Mode
`python3 == python3 -O` Bit-Parity Verifier, & Candid Report Generator (`run_d458.py`).

Closes ALL custody, lock-scope, & reporting minors from `d456`:
  - Cryptographically locks ALL `d458_*.py`, `run_d458.py`, `PREREGISTRATION_D458.md`,
    `VAL_DEV_TUNING_LOG.json`, cache manifests/metas, ALL `living_mind/*.py` + `ci/` + `tests/`,
    AND `coherence-compression/clr_runtime/foldcore_archive/foldcore_vault.py` (`FoldCoreArchive v0.2.2`)!
  - Binds `d458_test_episodes_SEALED.json` via the SHA-256 recorded in `d458_corpus_manifest.json`
    WITHOUT reading `d458_test_episodes_SEALED.json` prior to `--confirmatory`!
  - Uses repo-relative paths inside `PREREG_LOCK.json` (zero hardcoded host absolute paths!).
  - Emits gallery sections ONLY for seeds with captured examples (no empty seed headers!).
  - Discloses BOTH `live_continuous_parameters` AND `total_npz_elements` + single greedy readout!
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

STUDY_DIR = Path(__file__).resolve().parent
CACHE_DIR = STUDY_DIR / "cache"
COHERENCE_ROOT = Path(__file__).resolve().parents[6]
LIVING_MIND_ROOT = COHERENCE_ROOT / "living-mind"
FOLDCORE_VAULT_PY = COHERENCE_ROOT / "coherence-compression" / "clr_runtime" / "foldcore_archive" / "foldcore_vault.py"

for p in (str(STUDY_DIR), str(LIVING_MIND_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d458_atlas import CompactSpectralManifold, EPOCH0_NPZ, MANIFOLD_META, MANIFOLD_NPZ  # noqa: E402
from d458_corpus import PureGPT2Tokenizer, load_episodes, sha256_file  # noqa: E402
from d458_mkn4 import CompactRecursiveMKN4  # noqa: E402
import d458_probes as P  # noqa: E402
from d458_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind import UnifiedLivingMindOrganism, UnifiedSpineConfig  # noqa: E402

LOCK_FILE = STUDY_DIR / "PREREG_LOCK.json"
PREREG_MD = STUDY_DIR / "PREREGISTRATION_D458.md"
TUNING_LOG_JSON = STUDY_DIR / "VAL_DEV_TUNING_LOG.json"
RESULTS_JSON = STUDY_DIR / "results_d458.json"
REPORT_MD = STUDY_DIR / "REPORT.md"
GALLERY_MD = STUDY_DIR / "SPEECH_GALLERY.md"
GALLERY_DEV_MD = STUDY_DIR / "GALLERY_DEV_VAL.md"

DEV_SEEDS: list[int] = [45801, 45802, 45803, 45804, 45805]
CONFIRMATORY_SEEDS: list[int] = [45811 + i for i in range(20)]  # Fresh n = 20 sealed seeds!


# ---------------------------------------------------------------------------
# Exact 2^n Dynamic-Programming Two-Sided Wilcoxon Signed-Rank Test + Holm + BH
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_two_sided(diffs: list[float]) -> dict[str, Any]:
    """Exact two-sided Wilcoxon signed-rank p-value via integer DP over doubled midranks (zero scipy!)."""
    nz = [float(x) for x in diffs if abs(float(x)) > 1e-12]
    n_pos = sum(1 for x in nz if x > 0.0)
    n_neg = sum(1 for x in nz if x < 0.0)
    n_tie = len(diffs) - len(nz)
    m = len(nz)
    if m == 0:
        return {"p_exact": 1.0, "w_plus": 0.0, "m_nonzero": 0, "pos_neg_tie": f"{n_pos}/{n_neg}/{n_tie}"}

    abs_vals = sorted((abs(x), x > 0.0) for x in nz)
    ranks2: list[int] = []
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_vals[j + 1][0] - abs_vals[i][0]) <= 1e-12:
            j += 1
        r2 = (i + 1) + (j + 1)
        for _ in range(i, j + 1):
            ranks2.append(r2)
        i = j + 1

    w_plus2 = sum(r2 for (_, is_p), r2 in zip(abs_vals, ranks2) if is_p)
    tot2 = sum(ranks2)
    tail_bound2 = min(w_plus2, tot2 - w_plus2)

    dp: dict[int, int] = {0: 1}
    for r2 in ranks2:
        ndp: dict[int, int] = dict(dp)
        for s_val, cnt in dp.items():
            ns = s_val + r2
            ndp[ns] = ndp.get(ns, 0) + cnt
        dp = ndp

    tail_cnt = sum(cnt for s_val, cnt in dp.items() if s_val <= tail_bound2)
    p_exact = min(1.0, float(2 * tail_cnt) / float(1 << m))
    return {
        "p_exact": p_exact,
        "w_plus": 0.5 * float(w_plus2),
        "m_nonzero": m,
        "pos_neg_tie": f"{n_pos}/{n_neg}/{n_tie}",
    }


def holm_bonferroni(p_vals: list[float]) -> list[float]:
    k = len(p_vals)
    order = sorted(range(k), key=lambda i: p_vals[i])
    adj = [0.0] * k
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, p_vals[idx] * float(k - rank))
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj


def bh_fdr(p_vals: list[float]) -> list[float]:
    k = len(p_vals)
    order = sorted(range(k), key=lambda i: p_vals[i])
    adj = [0.0] * k
    running_min = 1.0
    for rank in range(k - 1, -1, -1):
        idx = order[rank]
        val = min(1.0, p_vals[idx] * float(k) / float(rank + 1))
        running_min = min(running_min, val)
        adj[idx] = running_min
    return adj


def _locked_file_list() -> list[Path]:
    files: list[Path] = [
        PREREG_MD,
        TUNING_LOG_JSON,
        STUDY_DIR / "d458_corpus.py",
        STUDY_DIR / "d458_mkn4.py",
        STUDY_DIR / "d458_atlas.py",
        STUDY_DIR / "d458_evaluators.py",
        STUDY_DIR / "d458_voice.py",
        STUDY_DIR / "d458_probes.py",
        STUDY_DIR / "run_d458.py",
        CACHE_DIR / "d458_corpus_manifest.json",
        CACHE_DIR / "d458_org_mkn4_meta.json",
        CACHE_DIR / "d458_ext_fluency_mkn4_meta.json",
        MANIFOLD_META,
        FOLDCORE_VAULT_PY,
        LIVING_MIND_ROOT / "ci" / "check_ast_invariants.py",
        LIVING_MIND_ROOT / "tests" / "test_unified_spine.py",
    ]
    files.extend(sorted((LIVING_MIND_ROOT / "living_mind").glob("*.py")))
    return files


def create_prereg_lock() -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for p in _locked_file_list():
        if not p.exists():
            raise FileNotFoundError(f"Cannot lock missing file: {p}")
        rel = str(p.resolve().relative_to(COHERENCE_ROOT.resolve()))
        entries.append({
            "rel_path": rel,
            "sha256": sha256_file(p),
            "size_bytes": int(p.stat().st_size),
        })
    corpus_manifest = json.loads((CACHE_DIR / "d458_corpus_manifest.json").read_text(encoding="utf-8"))
    sealed_expected_sha = corpus_manifest["sha256"]["d458_test_episodes_SEALED.json"]
    payload = {
        "study": "d458_pure_physics_language3_v4",
        "locked_at_unix": float(time.time()),
        "n_locked_files": len(entries),
        "confirmatory_seeds": CONFIRMATORY_SEEDS,
        "sealed_test_episodes_expected_sha256": sealed_expected_sha,
        "files": entries,
    }
    LOCK_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"LOCKED {len(entries)} files (+ sealed test SHA-256 bound via manifest) -> {LOCK_FILE}")
    return payload


def verify_prereg_lock(*, verify_sealed_file: bool = False) -> dict[str, Any]:
    if not LOCK_FILE.exists():
        raise FileNotFoundError(f"Missing cryptographic lock: {LOCK_FILE}")
    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    for ent in lock["files"]:
        p = COHERENCE_ROOT / ent["rel_path"]
        if not p.exists():
            raise ValueError(f"Locked file missing: {ent['rel_path']}")
        cur_sha = sha256_file(p)
        if cur_sha != ent["sha256"]:
            raise ValueError(f"CRYPTOGRAPHIC LOCK MISMATCH on {ent['rel_path']}: expected {ent['sha256']}, got {cur_sha}")
    if verify_sealed_file:
        sealed_path = CACHE_DIR / "d458_test_episodes_SEALED.json"
        cur_sealed = sha256_file(sealed_path)
        exp_sealed = lock["sealed_test_episodes_expected_sha256"]
        if cur_sealed != exp_sealed:
            raise ValueError(f"SEALED TEST SHA MISMATCH: expected {exp_sealed}, got {cur_sealed}")
    return lock


def _strip_gallery_hash(row: dict[str, Any]) -> str:
    clean = {k: v for k, v in row.items() if k != "gallery"}
    return hashlib.sha256(json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def run_val_dev_comparator_grid_log(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
) -> dict[str, Any]:
    """
    Archive exact `val_dev` comparator threshold grid searches (`L3-4` 1D/2D/3D and `L3-5` OnlineDedup)
    strictly on `val_dev` (`seeds 45801..45805`, ZERO sealed-test access!) into `VAL_DEV_TUNING_LOG.json`.
    """
    cfg = UnifiedSpineConfig()
    # 1. L3-5 OnlineDedup threshold grid across DEV_SEEDS
    od_grid_vals = (0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80)
    od_scores_by_th: dict[str, list[float]] = {f"{th:.2f}": [] for th in od_grid_vals}
    for sd in DEV_SEEDS:
        rng = np.random.default_rng(sd + 505)
        tmp_o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=False)
        tmp_v = UnifiedPhaseClockedVoice(tok, man, tmp_o)
        multi = [e for e in episodes if len(e["sentences"]) >= 2]
        hard_pool = []
        for e in multi:
            e0 = tmp_v.encode_natural_text_to_episode(e["sentences"][0]["clean"])
            e1 = tmp_v.encode_natural_text_to_episode(e["sentences"][1]["clean"])
            if len(e0["v_seq"]) >= 3 and len(e1["v_seq"]) >= 3:
                c01 = float(np.dot(e0["k_topic"], e1["k_topic"]))
                if 0.48 <= c01 <= 0.78:
                    hard_pool.append((e, e0, e1))
        chosen = []
        for idx in rng.permutation(len(hard_pool)):
            cand = hard_pool[int(idx)]
            if all(abs(float(np.dot(cand[1]["k_topic"], c[1]["k_topic"]))) < 0.28 for c in chosen):
                chosen.append(cand)
            if len(chosen) == 6:
                break
        c_eps = [chosen[i][1] for i in range(3)]
        ab_eps = [chosen[i][k] for i in range(3, 6) for k in (1, 2)]
        from living_mind.state import unit_vec as _uv
        stream = [(ep_d["k_topic"], ep_d["v_topic"], ep_d["v_seq"], ep_d["phi_seq"]) for ep_d in ab_eps]
        for _ in range(4):
            for ep_d in c_eps:
                k_n = _uv(ep_d["k_topic"] + 0.88 * _uv(rng.standard_normal(cfg.dim)))
                v_n = _uv(ep_d["v_topic"] + 0.88 * _uv(rng.standard_normal(cfg.dim)))
                vs_n = np.stack([_uv(ep_d["v_seq"][j] + 0.88 * _uv(rng.standard_normal(cfg.dim))) for j in range(len(ep_d["v_seq"]))], axis=0)
                stream.append((k_n, v_n, vs_n, ep_d["phi_seq"]))
        used_ids = {c[0]["doc_id"] for c in chosen}
        ch_pool = [e for e in episodes if e["doc_id"] not in used_ids]
        chatters = [tmp_v.encode_natural_text_to_episode(ch_pool[int(i)]["sentences"][0]["clean"]) for i in rng.choice(len(ch_pool), size=24, replace=False)]

        def _cos_eval(o_ev: UnifiedLivingMindOrganism, tgts: list[dict[str, Any]]) -> float:
            vi = [i for i in range(cfg.m_fast) if float(o_ev.state.slot_valid_fast[i]) > 0.5]
            if not vi:
                return 0.0
            km = np.stack([o_ev.state.K_fast[i] for i in vi], axis=0)
            vals = []
            for te in tgts:
                sims = km @ te["k_topic"]
                bsi = vi[int(np.argmax(sims))]
                if float(np.max(sims)) < 0.25:
                    vals.append(0.0)
                else:
                    nc = min(len(te["v_seq"]), 6)
                    sl = int(o_ev.state.slot_seq_len[bsi])
                    vals.append(float(np.mean([max(float(np.dot(o_ev.state.slot_seq_fast[bsi, j], te["v_seq"][j])), 0.0) if j < sl else 0.0 for j in range(nc)])))
            return float(np.mean(vals))

        for th in od_grid_vals:
            o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=False)
            for ks, vt, vs, ps in stream:
                o.write_episode_online(k_topic=ks, v_topic=vt, v_seq=vs, phi_seq=ps, fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True, corroborate_threshold=th)
            ab_c = _cos_eval(o, ab_eps)
            cs = []
            for n_ch in (0, 6, 12, 18, 24):
                oc = o.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
                for ch in chatters[:n_ch]:
                    oc.write_episode_online(k_topic=ch["k_topic"], v_topic=ch["v_topic"], v_seq=ch["v_seq"], phi_seq=ch["phi_seq"], fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True, corroborate_threshold=th)
                cs.append(_cos_eval(oc, c_eps))
            od_scores_by_th[f"{th:.2f}"].append(0.5 * ab_c + 0.5 * float(np.mean(cs)))

    od_means = {k: round(float(np.mean(v)), 5) for k, v in od_scores_by_th.items()}
    best_od_th = float(max(od_means.items(), key=lambda kv: kv[1])[0])

    # 2. L3-4 1D/2D/3D threshold grid across DEV_SEEDS (matching `pair_any_2plus` identically!)
    from d458_evaluators import _ordered_content_lemmas
    sub_lures = []
    for ep in episodes:
        sents = [s["clean"] for s in ep["sentences"]]
        if len(sents) < 2:
            continue
        matched = None
        for i_s, si in enumerate(sents):
            li = set(_ordered_content_lemmas(si))
            if len(li) < 3:
                continue
            lures = [
                sj
                for j_s, sj in enumerate(sents)
                if j_s != i_s
                and len(set(_ordered_content_lemmas(P._prompt_4w(sj)))) >= 2
                and (set(_ordered_content_lemmas(P._prompt_4w(sj))) <= li)
            ]
            if lures:
                matched = (ep, si, lures)
                break
        if matched is not None:
            sub_lures.append(matched)

    l34_recs = []
    for sd in DEV_SEEDS:
        rng = np.random.default_rng(sd + 404)
        stored_pairs = [sub_lures[int(i)] for i in rng.choice(len(sub_lures), size=20, replace=False)]
        used_ids = {ep["doc_id"] for ep, _, _ in stored_pairs}
        ood_pool = [e for e in episodes if e["doc_id"] not in used_ids]
        ood_eps = [ood_pool[int(i)] for i in rng.choice(len(ood_pool), size=10, replace=False)]
        o_f = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=True)
        vf = UnifiedPhaseClockedVoice(tok, man, o_f)
        st_keys = [vf.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)["k_topic"] for _, si, _ in stored_pairs]
        stream = [(P._prompt_4w(stored_pairs[i][1]), True, i) for i in range(6)]
        for b in range(5):
            stream.append((P._prompt_4w(ood_eps[b]["sentences"][0]["clean"]), False, -1))
        for j in range(10):
            stream.append((P._prompt_4w(stored_pairs[j][2][0]), False, -1))
        for i in range(6, 13):
            stream.append((P._prompt_4w(stored_pairs[i][1]), True, i))
        for b in range(5, 10):
            stream.append((P._prompt_4w(ood_eps[b]["sentences"][0]["clean"]), False, -1))
        for j in range(10, 20):
            stream.append((P._prompt_4w(stored_pairs[j][2][0]), False, -1))
        for i in range(13, 20):
            stream.append((P._prompt_4w(stored_pairs[i][1]), True, i))
        sr = []
        for pr, is_id, tgt_i in stream:
            o_f.state.a_mem[:] = cfg.c0_resting_floor
            pe = vf.encode_natural_text_to_episode(pr)
            rf = o_f.tick_recall_persistent_c0(pe["k_topic"], include_cold_archive=True, prompt_ent_vecs=pe["v_seq"], disable_self_gate=False)
            na = not bool(rf["abstained"])
            right = is_id and any(float(np.dot(rf["candidates"][ci]["k_topic"], st_keys[tgt_i])) > 0.99 for ci in rf["lit_indices"])
            pay = 1.0 if right else -2.0
            sr.append((na, float(rf["peak_coherence"]), float(rf["runner_up_margin"]), float(rf["entity_grounding"]), pay))
        l34_recs.append(sr)

    best1 = max(((float(np.mean([np.mean([p if (na and pk >= th) else 0.0 for na, pk, mg, gd, p in sr]) for sr in l34_recs])), float(th)) for th in np.linspace(0.25, 0.85, 25)), key=lambda x: x[0])
    best2 = max(((float(np.mean([np.mean([p if (na and pk >= t1 and mg >= t2) else 0.0 for na, pk, mg, gd, p in sr]) for sr in l34_recs])), float(t1), float(t2)) for t1 in np.linspace(0.25, 0.75, 11) for t2 in np.linspace(0.0, 0.40, 9)), key=lambda x: x[0])
    best3 = max(((float(np.mean([np.mean([p if (na and pk >= t1 and mg >= t2 and gd >= t3) else 0.0 for na, pk, mg, gd, p in sr]) for sr in l34_recs])), float(t1), float(t2), float(t3)) for t1 in np.linspace(0.25, 0.70, 10) for t2 in np.linspace(0.0, 0.30, 7) for t3 in np.linspace(0.20, 0.99, 9)), key=lambda x: x[0])

    log_payload = {
        "split": "val_dev",
        "sealed_test_accessed": False,
        "dev_seeds": DEV_SEEDS,
        "L3_5_online_dedup_grid": {
            "grid_means": od_means,
            "best_val_dev_threshold": best_od_th,
            "registered_threshold_in_d458_probes": P.VAL_TUNED_ONLINEDEDUP_THRESH,
        },
        "L3_4_stateless_comparator_grids": {
            "best_1d": {"util": round(best1[0], 5), "peak": round(best1[1], 3), "registered": P.VAL_TUNED_L34_1D_PEAK},
            "best_2d": {"util": round(best2[0], 5), "peak": round(best2[1], 3), "margin": round(best2[2], 3), "registered": [P.VAL_TUNED_L34_2D_PEAK, P.VAL_TUNED_L34_2D_MARGIN]},
            "best_3d": {"util": round(best3[0], 5), "peak": round(best3[1], 3), "margin": round(best3[2], 3), "ground": round(best3[3], 3), "registered": [P.VAL_TUNED_L34_3D_PEAK, P.VAL_TUNED_L34_3D_MARGIN, P.VAL_TUNED_L34_3D_GROUND]},
        },
        "voice_constants": {
            "pol_thresh_override": None,
            "pol_thresh_analytical_q9960": round(float(man.pol_thresh), 5),
            "corr_thresh": 0.45,
            "open_shannon_floor": 6.75,
            "cap_boost": 9.5,
        },
    }
    TUNING_LOG_JSON.write_text(json.dumps(log_payload, indent=2), encoding="utf-8")
    return log_payload


def _summarize_and_score(rows: list[dict[str, Any]], man_meta: dict[str, Any], poison_ok: bool) -> dict[str, Any]:
    primary_specs = [
        ("L3-1", "Joint Grounded Grammatical Synthesis GGS (FactoredSpectral_C0 vs max[Unordered, Blurred, Severed, OD_SlotDump])", "L3_1_diff"),
        ("L3-2", "Unified 5-Regime Bistable C0 Composite on Natural Keys vs Best Capable Baseline (incl. Oracle EMA-RelMargin)", "L3_2_diff"),
        ("L3-3", "Held-Out Unseen Z_2 Polarity Mouth Transfer under Noisy v_seq (Full_Z2 vs Capable No_Z2_KeepNegInVSeq)", "L3_3_diff"),
        ("L3-4", "100% Natural-Text 2-Cycle 50-Turn Equator-Bounded 12D SO(12)_self Calibration vs max[Val1D, Val2D, Val3D, Always, 0]", "L3_4_diff"),
        ("L3-5", "Equal-Capacity |clique|>=3 C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ValTuned_OnlineDedup]", "L3_5_diff"),
        ("L3-6", "Post-Eviction Cross-Article Radial-O(D) Centered EP Synaptic Field vs max[EP_Off, RawCue, PostEvict_Recall]", "L3_6_diff"),
    ]
    secondary_specs = [
        ("S1", "Exact Isolated SO(12)_self Ablation Gain (Full_C0_Thought_Self vs NoSelf disable_self_gate=True)", "S1_isolated_so12_self_diff"),
        ("S2", "Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0)", "S2_pure_n0_denoise_diff"),
        ("S3", "Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1)", "S3_procrustes_f1_diff"),
        ("S4", "Vocal-Tract Working Oscillator Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4)", "S4_loop_suppression_diff"),
        ("S5", "Non-Inferiority Margin of C0 Recall vs Isolated RecallOnly_ArgmaxKNN on L3-1 GGS", "S5_c0_vs_argmax_ggs_diff"),
        ("S6", "Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov)", "S6_dual_gen_min_cov_diff"),
    ]

    prim_out: list[dict[str, Any]] = []
    prim_p: list[float] = []
    for cid, desc, key in primary_specs:
        vals = [float(r[key]) for r in rows]
        w = exact_wilcoxon_signed_rank_two_sided(vals)
        prim_p.append(w["p_exact"])
        prim_out.append({
            "id": cid,
            "description": desc,
            "key": key,
            "mean": float(np.mean(vals)),
            "std": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
            "min": float(np.min(vals)),
            "max": float(np.max(vals)),
            **w,
        })
    p_holms = holm_bonferroni(prim_p)
    for item, ph in zip(prim_out, p_holms):
        item["p_holm"] = ph
        item["pass_holm_005"] = bool(item["mean"] > 0.0 and ph < 0.05)

    sec_out: list[dict[str, Any]] = []
    sec_p: list[float] = []
    for cid, desc, key in secondary_specs:
        vals = [float(r[key]) for r in rows]
        w = exact_wilcoxon_signed_rank_two_sided(vals)
        sec_p.append(w["p_exact"])
        sec_out.append({
            "id": cid,
            "description": desc,
            "key": key,
            "mean": float(np.mean(vals)),
            "std": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
            **w,
        })
    q_bhs = bh_fdr(sec_p)
    for item, qb in zip(sec_out, q_bhs):
        item["q_bh"] = qb

    scalar_keys = [k for k in rows[0] if k not in ("seed", "split", "gallery")]
    means = {k: float(np.mean([float(r[k]) for r in rows])) for k in scalar_keys}

    max_g18_vec = float(max(r["gate18_stored_vec_err"] for r in rows))
    max_g18_hraw = float(max(r["gate18_hraw_err"] for r in rows))
    total_nat_par = int(sum(r["gate18_nat_parity_of_3"] for r in rows))
    total_nat_nonab = int(sum(r["gate18_nonabstain_count"] for r in rows))
    total_nat_nonab_par = int(sum(r["gate18_nonabstain_parity"] for r in rows))
    total_wrong_nonab_par = int(sum(r["gate18_wrong_frame_nonabstain_parity"] for r in rows))
    total_wrong_ign = int(sum(r["gate18_wrong_frame_ignited"] for r in rows))
    max_r3_diff = float(max(r["r3_tensor_diff"] for r in rows))

    gates = {
        "G1_behavioral_all3_pass": bool(all(r["behavioral_all3_pass"] == 1.0 for r in rows)),
        "G2_poison_mkn4_zero_access": bool(poison_ok),
        "G3_r3_tensor_diff_zero": bool(max_r3_diff == 0.0),
        "G4_r3_text_parity_100pct": bool(all(r["r3_text_parity"] == 1.0 for r in rows)),
        "G5_gate18_exact_od_lt_1e13": bool(max_g18_vec < 1e-13 and max_g18_hraw < 1e-13),
        "G6_gate18_nat_parity_100pct": bool(
            total_nat_par == 3 * len(rows)
            and total_nat_nonab_par == total_nat_nonab
            and total_nat_nonab >= int(1.5 * len(rows))
        ),
        "G7_gate18_wrong_frame_fails_nonabstain": bool(total_wrong_nonab_par == 0),
        "G8_procrustes_cross_epoch_cos_ge_070": bool(
            means["S3_procrustes_rebased_cos"] >= 0.70 and means["S3_procrustes_f1_diff"] >= 0.15
        ),
        "G9_heldout_unseen_ear_ge_85pct": bool(
            means["L3_3_ear_unseen_bal"] >= 0.85
            and means["L3_3_fresh_comp_probe_acc"] >= 0.90
            and float(man_meta["polarity_diagnostics"]["heldout_unseen_neg_auc"]) >= 0.80
            and float(man_meta["polarity_diagnostics"]["heldout_unseen_neg_auc"])
            > float(man_meta["polarity_diagnostics"]["random_6pair_20draw_max_auc"])
        ),
        "G10_zero_bpe_shredding_and_loops": bool(
            means["L3_1_FactoredSpectral_C0_bpe_splice"] < 0.02
            and means["L3_1_FactoredSpectral_C0_rep4"] < 0.02
        ),
        "G11_zero_markup_leaks_and_low_copy": bool(
            means["L3_1_FactoredSpectral_C0_markup_leak"] < 0.02
            and means["L3_1_FactoredSpectral_C0_copy6"] < 0.10
        ),
        "G12_l32_and_l35_beat_oracle_controls": bool(
            means["L3_2_diff"] > 0.15 and means["L3_5_vs_oracle_odedup_diff"] > 0.03
        ),
    }

    return {
        "n_seeds": len(rows),
        "n_primaries_pass_holm": sum(1 for p in prim_out if p["pass_holm_005"]),
        "n_gates_pass": sum(1 for v in gates.values() if v),
        "n_gates_total": len(gates),
        "primaries": prim_out,
        "secondaries": sec_out,
        "gates": gates,
        "gate18_summary": {
            "max_stored_vec_err": max_g18_vec,
            "mean_stored_vec_err": means["gate18_stored_vec_err"],
            "max_hraw_err": max_g18_hraw,
            "mean_hraw_err": means["gate18_hraw_err"],
            "nat_parity": f"{total_nat_par}/{3 * len(rows)}",
            "nat_nonabstain_parity": f"{total_nat_nonab_par}/{total_nat_nonab}",
            "wrong_frame_nonabstain_parity": f"{total_wrong_nonab_par}/{total_nat_nonab}",
            "wrong_frame_ignited": f"{total_wrong_ign}/{total_nat_nonab}",
        },
        "means": means,
        "manifold_summary": {
            "architecture_label": man_meta["architecture_label"],
            "live_continuous_parameters": man_meta["live_continuous_parameters"],
            "total_npz_elements": man_meta["total_npz_elements"],
            "live_manifold_mb": man_meta["live_manifold_mb"],
            "procrustes_anchor_cos_before": man_meta["procrustes_anchor_cos_before"],
            "procrustes_anchor_cos_after": man_meta["procrustes_anchor_cos_after"],
            "heldout_unseen_neg_auc": man_meta["polarity_diagnostics"]["heldout_unseen_neg_auc"],
            "random_6pair_neg_auc_mean": man_meta["polarity_diagnostics"]["random_6pair_20draw_mean_auc"],
            "random_6pair_neg_auc_max": man_meta["polarity_diagnostics"]["random_6pair_20draw_max_auc"],
        },
    }


def _write_gallery_md(rows: list[dict[str, Any]], out_path: Path, title_suffix: str) -> None:
    lines = [
        f"# Stage S18 (`d458_pure_physics_language3_v4`) — Uncherrypicked 4-Domain Speech Gallery ({title_suffix})",
        "",
        "Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.",
        "",
    ]
    for r in rows:
        gal = r.get("gallery") or []
        if not gal:
            continue  # Never emit empty seed headers (Opus m6)!
        lines.append(f"## Seed `{r['seed']}` (`{r['split']}`)")
        lines.append("")
        for item in gal:
            lines.append(f"### `[{item['domain']}]` Prompt: `\"{item['prompt']}\"`")
            lines.append(f"- **Human Source (`ext_nll = {item['human_nll']:.2f}`):** {item['source']}")
            for arm_name in ("FactoredSpectral_C0", "Unordered_NoPhaseClock", "OD_SlotDump", "Hybrid_DisclosedMKN4"):
                ad = item["arms"][arm_name]
                lines.append(
                    f"- **`{arm_name}`** (`ggs={ad['ggs']:.3f}`, `signed_ord_F1={ad['signed_ord_f1']:.3f}`, "
                    f"`gram_fid={ad['gram_fidelity']:.3f}`, `lemma_F1={ad['lemma_f1']:.3f}`, "
                    f"`ext_nll={ad['ext_nll']:.2f}`, `bpe={ad['bpe_splice']}`, `dblV={ad['dbl_verb']}`, "
                    f"`clash={ad['clash']}`, `leak={ad['leak']}`, `rep4={ad['rep4']:.3f}`): {ad['text']}"
                )
            lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def _write_report_md(
    summary: dict[str, Any],
    py_hash: str,
    pyo_hash: str,
    runtime_s: float,
    out_path: Path,
) -> None:
    m = summary["means"]
    g18 = summary["gate18_summary"]
    man_s = summary["manifold_summary"]
    lines = [
        "# Stage S18 (`d458_pure_physics_language3_v4`) — Confirmatory Report",
        "",
        "## 1. Honest Architectural, Parameter & Readout Disclosure",
        "- **Canonical Spine:** `living-mind` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\\infty$` Schmitt-trigger `C0`, equator-bounded connected 12D `SO(12)_self`, complete-linkage `|clique| >= 3` offline `C3` sleep, radial-`$O(D)` Centered EP synaptic field, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).",
        f"- **Language Manifold (`FactoredSpectral_C0`):** {man_s['architecture_label']} — **`{man_s['live_continuous_parameters']:,}` live continuous parameters** (**`{man_s['total_npz_elements']:,}` total `.npz` elements**, `{man_s['live_manifold_mb']:.1f} MB` fp32). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = {summary['gates']['G2_poison_mkn4_zero_access']}`). Single explicitly disclosed deterministic greedy `np.argmax(e_total)` readout over all `50,257` continuous energies.",
        f"- **Closed-Form 6-Pair Fisher-LDA Polarity Dipole (ZERO Optimization):** Held-out unseen negation `AUC = {man_s['heldout_unseen_neg_auc']:.4f}` across `32` unseen negation forms vs `30` affirmatives (20-draw Random-6-Pair Control `mean = {man_s['random_6pair_neg_auc_mean']:.4f}`, `max = {man_s['random_6pair_neg_auc_max']:.4f}`).",
        f"- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `{man_s['procrustes_anchor_cos_before']:.4f}` → **`{man_s['procrustes_anchor_cos_after']:.4f}`**.",
        "- **Corpus:** 4 external public benchmark corpora ONLY (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`); `0` source-file/novel cross-split overlap; `0` word-8-gram AND `0` BPE-8-gram overlap across all 6 split pairs in all 4 domains.",
        f"- **Runtime & Determinism:** `n = {summary['n_seeds']}` fresh sealed seeds (`45811..45830`), runtime `{runtime_s:.1f}s`, `python3 == python3 -O` bit-parity `{py_hash == pyo_hash}` (`{py_hash}`).",
        "",
        "## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)",
        "",
        "| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for p in summary["primaries"]:
        lines.append(
            f"| `{p['id']}` | {p['description']} | `{p['mean']:+.4f}` | `{p['std']:.4f}` | `{p['pos_neg_tie']}` | `{p['p_exact']:.3e}` | `{p['p_holm']:.3e}` | {'PASS' if p['pass_holm_005'] else 'FAIL'} |"
        )
    lines += [
        "",
        "## 3. Secondary Contrasts (BH-FDR)",
        "",
        "| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for s in summary["secondaries"]:
        lines.append(
            f"| `{s['id']}` | {s['description']} | `{s['mean']:+.4f}` | `{s['pos_neg_tie']}` | `{s['p_exact']:.3e}` | `{s['q_bh']:.3e}` |"
        )
    lines += [
        "",
        "## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)",
        f"- **`L3-1` Grounded Grammatical Synthesis (`GGS = signed_ord_f1 * gram_fidelity`):** `FactoredSpectral_C0 = {m['L3_1_FactoredSpectral_C0_ggs']:.4f}` (`ord={m['L3_1_FactoredSpectral_C0_signed_ord_f1']:.4f}`, `gram={m['L3_1_FactoredSpectral_C0_gram_fidelity']:.4f}`, `lemma_F1={m['L3_1_FactoredSpectral_C0_lemma_f1']:.4f}`) vs `OD_SlotDump = {m['L3_1_OD_SlotDump_ggs']:.4f}` (`ord={m['L3_1_OD_SlotDump_signed_ord_f1']:.4f}`, `gram={m['L3_1_OD_SlotDump_gram_fidelity']:.4f}`), `Unordered_NoPhaseClock = {m['L3_1_Unordered_NoPhaseClock_ggs']:.4f}`, `BlurredCap = {m['L3_1_BlurredCap_ggs']:.4f}`, `Severed = {m['L3_1_Severed_ggs']:.4f}`, `RecallOnly_ArgmaxKNN = {m['L3_1_RecallOnly_ArgmaxKNN_ggs']:.4f}`, `Hybrid_DisclosedMKN4 = {m['L3_1_Hybrid_DisclosedMKN4_ggs']:.4f}` (Disclosed R3-violating `Verbatim_kNN_Recite` = `{m['L3_1_Verbatim_kNN_Recite_ggs']:.4f}`).",
        f"- **`L3-1` Structural Quality & Human-Calibrated Fluency:** `ext_nll = {m['L3_1_FactoredSpectral_C0_ext_nll']:.3f}` vs **`Human_Reference ext_nll = {m['L3_1_FactoredSpectral_C0_human_nll']:.3f}`** (`|gap| = {m['L3_1_FactoredSpectral_C0_nll_gap']:.3f}`); `bpe_splice = {m['L3_1_FactoredSpectral_C0_bpe_splice']:.4f}`, `dbl_verb = {m['L3_1_FactoredSpectral_C0_dbl_verb']:.4f}`, `syntax_clash = {m['L3_1_FactoredSpectral_C0_syntax_clash']:.4f}`, `dangling = {m['L3_1_FactoredSpectral_C0_dangling']:.4f}`, `markup_leak = {m['L3_1_FactoredSpectral_C0_markup_leak']:.4f}`, `rep4 = {m['L3_1_FactoredSpectral_C0_rep4']:.4f}` (vs `VocalOnly_NoOsc = {m['L3_1_VocalOnly_NoOsc_rep4']:.4f}`), `copy6 = {m['L3_1_FactoredSpectral_C0_copy6']:.4f}`.",
        f"- **`L3-2` Unified 5-Regime Bistable `C0` (100% Natural Keys):** `Persistent_C0 = {m['L3_2_c0_comp']:.4f}` (`R1={m['L3_2_c0_r1_single']:.3f}`, `R2={m['L3_2_c0_r2_dual']:.3f}`, `R3={m['L3_2_c0_r3_ood']:.3f}`, `R4_Hold12={m['L3_2_c0_r4_hold12']:.3f}`, `R5_Switch1={m['L3_2_c0_r5_switch1']:.3f}`) vs `Oracle_EMA_RelMargin = {m['L3_2_oracle_ema_relmargin_comp']:.4f}`, `Oracle_Thresh = {m['L3_2_oracle_thresh_comp']:.4f}`, `RelMargin = {m['L3_2_relmargin_comp']:.4f}`, `Argmax = {m['L3_2_argmax_comp']:.4f}`, `Oracle_Softmax = {m['L3_2_oracle_softmax_comp']:.4f}`, `Oracle_EMA_Softmax = {m['L3_2_oracle_ema_softmax_comp']:.4f}`; Dual generated `min_cov`: `C0 = {m['L3_2_c0_r2_gen_min_cov']:.4f}` vs `Argmax = {m['L3_2_argmax_r2_gen_min_cov']:.4f}`.",
        f"- **`L3-3` Held-Out Unseen `$Z_2$` Polarity (Zero Hardcoded Mouth IDs):** Ear `unseen_rec = {m['L3_3_ear_unseen_rec']:.4f}`, `seed6_rec = {m['L3_3_ear_seed6_rec']:.4f}`, `aff_spec = {m['L3_3_ear_aff_spec']:.4f}`, **`unseen_bal = {m['L3_3_ear_unseen_bal']:.4f}`**, `fresh_comp_probes = {m['L3_3_fresh_comp_probe_acc']:.4f}`; Mouth (noisy `v_seq`, strict non-abstaining): `Full_Z2 = {m['L3_3_mouth_full_bal']:.4f}` (`neg={m['L3_3_mouth_full_neg']:.4f}`, `aff={m['L3_3_mouth_full_aff']:.4f}`) vs capable `No_Z2_KeepNegInVSeq = {m['L3_3_mouth_noz2_capable_bal']:.4f}` (`neg={m['L3_3_mouth_noz2_capable_neg']:.4f}`, `aff={m['L3_3_mouth_noz2_capable_aff']:.4f}`).",
        f"- **`L3-4` 2-Cycle 50-Turn Natural-Text Multi-Turn `SO(12)_self` Calibration (`(+1, 0, -2)` utility):** `Full_C0_Thought_Self = {m['L3_4_full_util']:+.4f}` (`flips={m['L3_4_self_decision_flips']:.2f}`, `||s_self[2:]||={m['L3_4_s_self_offplane_mean']:.3f}`) vs isolated `NoSelf = {m['L3_4_noself_isolated_util']:+.4f}`, `ValTuned_3D = {m['L3_4_val3d_util']:+.4f}`, `ValTuned_2D = {m['L3_4_val2d_util']:+.4f}`, `ValTuned_1D = {m['L3_4_val1d_util']:+.4f}`, `AlwaysAssert = {m['L3_4_always_util']:+.4f}`.",
        f"- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep:** `Sleep_C3 = {m['L3_5_sleep_total']:.4f}` (`ab_clean={m['L3_5_sleep_ab_clean']:.4f}`, `c_n0={m['L3_5_sleep_c_n0']:.4f}`, `c_n24={m['L3_5_sleep_c_n24']:.4f}`) vs `StayAwake = {m['L3_5_awake_total']:.4f}`, `StayAwake_ReadPool = {m['L3_5_readpool_total']:.4f}`, `ValTuned_OnlineDedup = {m['L3_5_val_odedup_total']:.4f}`, AND per-seed **`Oracle_OnlineDedup = {m['L3_5_oracle_odedup_total']:.4f}`** (`diff vs Oracle = {m['L3_5_vs_oracle_odedup_diff']:+.4f}`).",
        f"- **`L3-6` Post-Eviction Cross-Article Centered EP & Cross-Epoch Procrustes:** `EP_On = {m['L3_6_ep_on_sel']:+.4f}` vs `EP_Off = {m['L3_6_ep_off_sel']:+.4f}`, `RawCue_Identity = {m['L3_6_raw_cue_sel']:+.4f}`, `PostEvict_Recall = {m['L3_6_post_evict_rec_sel']:+.4f}`; Cross-epoch `Rebased_Q cos = {m['S3_procrustes_rebased_cos']:.4f}` (`F1 = {m['S3_procrustes_rebased_f1']:.4f}`) vs `Unaligned_NoQ cos = {m['S3_procrustes_unaligned_cos']:.4f}` (`F1 = {m['S3_procrustes_unaligned_f1']:.4f}`).",
        "",
        "## 5. Integrity & Physics Gates (`G1..G12`)",
        f"- **Gate 18 (`O(128) × O(192)` with live radial-`O(D)` EP + `64^3` cluster grammar):** `max_stored_vec_err = {g18['max_stored_vec_err']:.3e}` (`mean = {g18['mean_stored_vec_err']:.3e}`), `max_hraw_err = {g18['max_hraw_err']:.3e}` (`mean = {g18['mean_hraw_err']:.3e}`), `nat_parity = {g18['nat_parity']}`, `nonabstain_parity = {g18['nat_nonabstain_parity']}`, `wrong_frame_nonabstain_parity = {g18['wrong_frame_nonabstain_parity']}`, `wrong_frame_ignited = {g18['wrong_frame_ignited']}`.",
        "",
        "| Gate | Status |",
        "|---|---|",
    ]
    for gk, gv in summary["gates"].items():
        lines.append(f"| `{gk}` | {'PASS' if gv else 'FAIL'} |")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "--dev-val"
    if mode == "--lock":
        create_prereg_lock()
        return

    tok = PureGPT2Tokenizer()
    man = CompactSpectralManifold(MANIFOLD_NPZ, EPOCH0_NPZ)
    man_meta = json.loads(MANIFOLD_META.read_text(encoding="utf-8"))
    ext_lm = CompactRecursiveMKN4(CACHE_DIR / "d458_ext_fluency_mkn4.npz")
    org_mkn4 = CompactRecursiveMKN4(CACHE_DIR / "d458_org_mkn4.npz")

    if mode == "--one-seed-hash":
        seed = int(sys.argv[2])
        split = sys.argv[3]
        allow_sealed = split == "test_sealed"
        if allow_sealed:
            verify_prereg_lock(verify_sealed_file=True)
        eps = load_episodes(split, allow_sealed_test=allow_sealed)
        row = P.run_single_seed_d458(
            seed=seed, split=split, tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4, episodes=eps
        )
        print(_strip_gallery_hash(row))
        return

    if mode == "--dev-val":
        t0 = time.perf_counter()
        eps = load_episodes("val_dev", allow_sealed_test=False)
        poison_ok = P.verify_poison_mkn4_zero_access(tok, man)
        tuning_log = run_val_dev_comparator_grid_log(eps, tok, man)
        rows = [
            P.run_single_seed_d458(
                seed=sd, split="val_dev", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(i < 2),
            )
            for i, sd in enumerate(DEV_SEEDS)
        ]
        summary = _summarize_and_score(rows, man_meta, poison_ok)
        _write_gallery_md(rows, GALLERY_DEV_MD, "val_dev")
        print(json.dumps({
            "mode": "dev_val",
            "runtime_s": round(time.perf_counter() - t0, 2),
            "tuning_log_written": str(TUNING_LOG_JSON.name),
            "best_val_od_thresh": tuning_log["L3_5_online_dedup_grid"]["best_val_dev_threshold"],
            "best_val_l34_3d": tuning_log["L3_4_stateless_comparator_grids"]["best_3d"],
            "n_gates_pass": f"{summary['n_gates_pass']}/{summary['n_gates_total']}",
            "gates": summary["gates"],
            "gate18_summary": summary["gate18_summary"],
            "primaries": [(p["id"], round(p["mean"], 4), p["pos_neg_tie"]) for p in summary["primaries"]],
            "secondaries": [(s["id"], round(s["mean"], 4), s["pos_neg_tie"]) for s in summary["secondaries"]],
            "key_means": {
                k: round(summary["means"][k], 4)
                for k in (
                    "L3_1_FactoredSpectral_C0_ggs", "L3_1_FactoredSpectral_C0_signed_ord_f1",
                    "L3_1_FactoredSpectral_C0_gram_fidelity", "L3_1_FactoredSpectral_C0_lemma_f1",
                    "L3_1_FactoredSpectral_C0_ext_nll", "L3_1_FactoredSpectral_C0_human_nll",
                    "L3_1_FactoredSpectral_C0_bpe_splice", "L3_1_FactoredSpectral_C0_dbl_verb",
                    "L3_1_FactoredSpectral_C0_syntax_clash", "L3_1_FactoredSpectral_C0_markup_leak",
                    "L3_1_FactoredSpectral_C0_rep4", "L3_1_FactoredSpectral_C0_copy6",
                    "L3_1_OD_SlotDump_ggs", "L3_1_Unordered_NoPhaseClock_ggs",
                    "L3_1_RecallOnly_ArgmaxKNN_ggs", "L3_1_Hybrid_DisclosedMKN4_ggs",
                    "L3_2_c0_comp", "L3_2_best_ctrl_comp", "L3_2_c0_r2_gen_min_cov", "L3_2_argmax_r2_gen_min_cov",
                    "L3_3_ear_unseen_bal", "L3_3_fresh_comp_probe_acc", "L3_3_mouth_full_bal", "L3_3_mouth_noz2_capable_bal",
                    "L3_4_full_util", "L3_4_noself_isolated_util", "L3_4_val3d_util", "L3_4_val2d_util", "L3_4_val1d_util",
                    "L3_5_sleep_total", "L3_5_val_odedup_total", "L3_5_oracle_odedup_total", "L3_5_awake_total", "L3_5_readpool_total",
                    "L3_6_ep_on_sel", "L3_6_ep_off_sel", "L3_6_raw_cue_sel", "L3_6_post_evict_rec_sel",
                    "S3_procrustes_rebased_cos", "S3_procrustes_rebased_f1", "S3_procrustes_unaligned_f1",
                )
            },
        }, indent=2))
        return

    if mode == "--confirmatory":
        lock = verify_prereg_lock(verify_sealed_file=True)
        t0 = time.perf_counter()
        eps = load_episodes("test_sealed", allow_sealed_test=True)
        poison_ok = P.verify_poison_mkn4_zero_access(tok, man)
        rows = []
        for idx, sd in enumerate(CONFIRMATORY_SEEDS):
            ts = time.perf_counter()
            row = P.run_single_seed_d458(
                seed=sd, split="test_sealed", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(idx < 2),
            )
            rows.append(row)
            print(
                f"[d458] seed {sd} ({idx+1}/20) done in {time.perf_counter()-ts:.1f}s | "
                f"ggs={row['L3_1_FactoredSpectral_C0_ggs']:.3f} L32={row['L3_2_diff']:+.2f} "
                f"L34={row['L3_4_diff']:+.3f} L35={row['L3_5_diff']:+.3f} L36={row['L3_6_diff']:+.3f} "
                f"g18={row['gate18_stored_vec_err']:.2e}",
                flush=True,
            )

        runtime_s = float(time.perf_counter() - t0)
        summary = _summarize_and_score(rows, man_meta, poison_ok)

        # Dual-mode `python3 == python3 -O` bit-exact reproduction check on first sealed seed!
        py_hash = _strip_gallery_hash(rows[0])
        proc_o = subprocess.run(
            [sys.executable, "-O", str(Path(__file__).resolve()), "--one-seed-hash", str(CONFIRMATORY_SEEDS[0]), "test_sealed"],
            capture_output=True, text=True, check=True,
        )
        pyo_hash = proc_o.stdout.strip().splitlines()[-1].strip()
        if py_hash != pyo_hash:
            raise RuntimeError(f"python3 != python3 -O mismatch: {py_hash} vs {pyo_hash}")

        payload = {
            "study": "d458_pure_physics_language3_v4",
            "lock_n_files": lock["n_locked_files"],
            "runtime_s": runtime_s,
            "py_hash_seed0": py_hash,
            "pyo_hash_seed0": pyo_hash,
            "py_eq_pyo": (py_hash == pyo_hash),
            "summary": summary,
            "rows": rows,
        }
        RESULTS_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        _write_gallery_md(rows, GALLERY_MD, "test_sealed")
        _write_report_md(summary, py_hash, pyo_hash, runtime_s, REPORT_MD)
        print(
            f"CONFIRMATORY DONE ({runtime_s:.1f}s): {summary['n_primaries_pass_holm']}/6 primaries, "
            f"{summary['n_gates_pass']}/{summary['n_gates_total']} gates, py==pyO={py_hash==pyo_hash}",
            flush=True,
        )
        return

    raise ValueError(f"Unknown mode: {mode!r}")


if __name__ == "__main__":
    main()
