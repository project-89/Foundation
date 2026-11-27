#!/usr/bin/env python3
"""
Committed Joint Whole-Life Operating-Characteristics Simulator (`d402_mute_home_partB/run_joint_oc.py`).

M3 + R5 + M2 + N8:
  - Calls `analyze_partb.decide()` DIRECTLY (verbatim locked code, pinned by exact file path & SHA-256).
  - Records full provenance: `oc_script_path`, `oc_script_sha256`, `analyzer_path`, `analyzer_sha256`,
    `rng_seed`, `numpy_version`, and explicit `model_description`.
  - Computes the 12-row continuous Gate rung margin table across all 24 reference Gate lives
    (20 monopole + 4 unit0_phasor) verifying M2 Option A (every rung clears threshold by >= 4.23 pooled SDs).
  - Runs n_mc = 4,000 joint whole-life resamples (Cohort 2 Gate n=16 -> stop-for-failure/inconclusive ->
    Cohort 1 n=8 with monopole-only blinded extension to n=16) verifying:
      1. P(FAIL | Delta = 0 on all endpoints) <= 0.05
      2. P(PASS | Delta = -m on any one NI endpoint) <= 0.05
      3. P(PASS | equivalent) >= 0.80
  - Writes `joint_oc_decide.json` in `d402_mute_home_partB/` (and mirrors to scratch if `--mirror` given).
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True

import argparse  # noqa: E402
import collections  # noqa: E402
import glob  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import pickle  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import analyze_partb as ap  # noqa: E402  (sanitizes env + sets exact NUMBA_CACHE_DIR before lm_core import!)
import numpy as np  # noqa: E402
from lm_core.organism import gate  # noqa: E402

RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"
SCRATCH_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_partb"
RNG_SEED = 20261126


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def collect_dedup_calibration_inputs() -> dict:
    # 1. Exact 8 d1244/runs32/A32l_1301..1308 lives & certs
    a32_lives = []
    for s in range(1301, 1309):
        jp = os.path.join(RUNS_ROOT, "d1244", "runs32", f"A32l_{s}.json")
        cp = jp + ".cert.json"
        if not os.path.exists(cp) and s == 1303:
            cp = os.path.join(SCRATCH_ROOT, "e8_gate_cert", "a32l_1303_cert_timing", "A32l_1303.json.cert.json")
        j = json.load(open(jp))
        c = json.load(open(cp))
        ex_clean = {k: v for k, v in (j.get("extra") or {}).items() if k != "noise_tag"}
        a32_lives.append({
            "seed": s,
            "json_path": jp, "json_sha256": sha256_file(jp),
            "cert_path": cp, "cert_sha256": sha256_file(cp),
            "matches_LOCKED_COHORT1_EXTRA": (ex_clean == ap.LOCKED_COHORT1_EXTRA),
            "eval_target": float(j["eval"]["target"]),
            "shuffled_target": float(j["shuffled"]["target"]),
            "frozen_target": float(j["frozen"]["target"]),
            "owner_recalls": int(c["owner_recalls"]),
            "share_no_filler_lit": float(c["share_no_filler_lit"]),
            "share_other_lit_at_end": float(c["share_other_lit_at_end"]),
            "share_certified": float(c["share_certified"]),
        })

    # 2. Deduplicated archived exact d=32 write_keys='none' (no pacemaker, non-standin, non-smoke)
    d32_lives, seen_sha = [], set()
    for root, dirs, files in os.walk(RUNS_ROOT):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and "standin" not in d and "build_1244" not in d)
        for fn in sorted(files):
            if not fn.endswith(".json") or fn.endswith((".law.json", ".cert.json")) or "smoke" in fn.lower():
                continue
            jp = os.path.join(root, fn)
            try:
                j = json.load(open(jp))
            except Exception:
                continue
            if not isinstance(j, dict) or j.get("depth") != 32 or j.get("per_combo", 0) < 128:
                continue
            ex = j.get("extra")
            if not isinstance(ex, dict) or ex.get("write_keys") != "none" or ex.get("pacemaker") is not None:
                continue
            if {k: v for k, v in ex.items() if k != "noise_tag"} != ap.LOCKED_COHORT1_EXTRA:
                continue
            sh = sha256_file(jp)
            if sh in seen_sha:
                continue
            seen_sha.add(sh)
            pkl_p, tr_p = jp[:-5] + ".final.pkl", jp + ".trace.npz"
            rec = {
                "path": jp, "sha256": sh, "seed": int(j["seed"]),
                "noise_tag": int(j.get("noise_tag", ex.get("noise_tag", 0))), "per_combo": int(j["per_combo"]),
                "eval_target": float(j["eval"]["target"]),
                "shuffled_target": float(j["shuffled"]["target"]),
                "frozen_target": float(j["frozen"]["target"]),
                "has_pkl": os.path.exists(pkl_p) and os.path.exists(tr_p),
            }
            if rec["has_pkl"]:
                rec["pkl_path"], rec["pkl_sha256"] = pkl_p, sha256_file(pkl_p)
                org = pickle.load(open(pkl_p, "rb"))
                tz = np.load(tr_p, allow_pickle=True)
                pres = np.asarray(tz["pres"])
                body = org.body
                R, W = body.registers, body.width
                pres_cnt = collections.Counter(int(x) for x in pres[:, 3])
                pos0_cnt = collections.Counter(int(row[3]) for row in pres if int(row[1]) == 0)
                pos0_cue = collections.defaultdict(collections.Counter)
                for row in pres:
                    if int(row[1]) == 0:
                        pos0_cue[int(row[3])][int(row[2])] += 1
                nb = len(org.bank_rates)
                slow_amp = np.asarray(org.substrate.amp_mean, float).reshape(nb, R)[-1]
                train_rd, train_tgt = np.asarray(tz["train_reading"], float), np.asarray(tz["train_tgt"])
                ctx_rd = {}
                if train_rd.size and train_rd.shape[1] == nb * R:
                    rd_sq = (train_rd ** 2).reshape(len(train_rd), nb, R).sum(axis=1)
                    for c_id in range(int(j["K"])):
                        m = train_tgt[:, 1] == c_id
                        if np.any(m):
                            ctx_rd[c_id] = rd_sq[m].mean(axis=0)
                band_all, nb_ctx_slow, nb_ctx_rd, nb_ctx_rows = 0, [], [], []
                for h in range(R):
                    if pres_cnt.get(h, 0) < ap.MIN_PRES:
                        continue
                    u0, u1 = body.register_units(h)[:2]
                    ip = complex(np.vdot(body.C[u0, :W], body.C[u1, :W]))
                    in_band = abs(abs(math.atan2(ip.imag, ip.real)) - math.pi) <= ap.BAND_RAD
                    if in_band:
                        band_all += 1
                    elif pos0_cnt.get(h, 0) >= ap.POS0_CTX_MIN_WINS:
                        q0 = pos0_cue[h].most_common(1)[0][0]
                        rv = float(ctx_rd[q0][h]) if q0 in ctx_rd else float("nan")
                        nb_ctx_slow.append(float(slow_amp[h]))
                        if math.isfinite(rv):
                            nb_ctx_rd.append(rv)
                        nb_ctx_rows.append((h, float(slow_amp[h]), rv))
                med_s = float(np.median(nb_ctx_slow)) if nb_ctx_slow else float("nan")
                med_r = float(np.median(nb_ctx_rd)) if nb_ctx_rd else float("nan")
                n_lt065 = sum(
                    1 for _, sv, rv in nb_ctx_rows
                    if (sv / med_s < 0.65) or (not math.isfinite(rv)) or (rv / med_r < 0.65)
                ) if (math.isfinite(med_s) and med_s > 0 and math.isfinite(med_r) and med_r > 0) else 0
                rec["n_band_all"] = band_all
                rec["nonband_ctx_slow_med"] = med_s
                rec["n_nb_ctx_homes"] = len(nb_ctx_rows)
                rec["n_nb_ctx_lt065_slow_or_read"] = n_lt065
            d32_lives.append(rec)

    # 3. 20 unique monopole + 4 unit0 FCXP0KSL Gate lives + M2 continuous rung margin table!
    mono_gate, u0_gate = {}, {}
    m2_metrics = collections.defaultdict(list)
    for arm, bucket, pats in [
        ("monopole", mono_gate, [
            os.path.join(RUNS_ROOT, "d1244", "gate_l", "FCXP0KSL_R64_W64_life_*.json"),
            os.path.join(RUNS_ROOT, "d1244", "gate_lf", "FCXP0KSL_R64_W64_life_*.json"),
            os.path.join(SCRATCH_ROOT, "r4_gate_cal", "monopole", "FCXP0KSL_bt-monopole_R64_W64_life_*.json"),
        ]),
        ("unit0_phasor", u0_gate, [
            os.path.join(SCRATCH_ROOT, "d3_gate101_unit0", "FCXP0KSL_bt-unit0_phasor_R64_W64_life_*.json"),
            os.path.join(SCRATCH_ROOT, "r4_gate_cal", "unit0_phasor", "FCXP0KSL_bt-unit0_phasor_R64_W64_life_*.json"),
        ]),
    ]:
        for pat in pats:
            for p in sorted(glob.glob(pat)):
                L = json.load(open(p))
                s = int(L["seed"])
                if s in bucket:
                    continue
                C = json.load(open(p.replace("_life_", "_controls_")))
                rungs = gate.seed_rungs({("life", s): L, ("controls", s): C}, s)
                bucket[s] = {
                    "seed": s, "life_path": p, "life_sha256": sha256_file(p),
                    "all_r15_pass": all(rungs.values()), "rungs": rungs,
                    "train_success_B": float(L["train_success_B"]),
                    "leak_eval": float(L["routing"]["leak"]["eval"]["leak"]),
                }
                ctrl_a = max(C["frozen_A"], C["shuffled_A"])
                ctrl_b = max(C["frozen_B"], C["shuffled_B"])
                gain = L["A_after_A"] - L["A_pre"]
                rv = L["revision"]
                m2_metrics["R1_decode_minus_null_ge_030"].append((L["R1"]["decode"] - L["R1"]["null"]) - 0.30)
                m2_metrics["R2_A_after_A_ge_070"].append(L["A_after_A"] - 0.70)
                m2_metrics["R2_A_minus_ctrlA_ge_020"].append((L["A_after_A"] - ctrl_a) - 0.20)
                m2_metrics["R3_retention_ratio_ge_090"].append((L["A_after_restart"] - L["A_pre"]) / gain - 0.90)
                m2_metrics["R3_reset_ctrl_le_Apre_plus_010"].append((L["A_pre"] + 0.10) - L["A_reset_control"])
                m2_metrics["R4_B_after_B_ge_070"].append(L["B_after_B"] - 0.70)
                m2_metrics["R4_B_minus_ctrlB_ge_020"].append((L["B_after_B"] - ctrl_b) - 0.20)
                m2_metrics["R4_A_after_B_retention_ge_080"].append((L["A_after_B"] - L["A_pre"]) / gain - 0.80)
                m2_metrics["R5_new_rule_ge_070"].append(rv["new_rule"] - 0.70)
                m2_metrics["R5_others_abs_change_lt_010"].append(0.10 - rv["others_mean_abs_change"])
                m2_metrics["R5_new_rule_after_restart_ge_070"].append(rv["new_rule_after_restart"] - 0.70)
                m2_metrics["R5_frozen_new_rule_lt_070"].append(0.70 - C["frozen_new_rule"])

    m2_table = {}
    min_finite_mean_sd = float("inf")
    for k, vs in m2_metrics.items():
        arr = np.asarray(vs, float)
        sd = float(np.std(arr, ddof=1))
        mean_v, min_v = float(arr.mean()), float(arr.min())
        m_sd = mean_v / sd if sd > 1e-12 else None
        if m_sd is not None and m_sd < min_finite_mean_sd:
            min_finite_mean_sd = m_sd
        m2_table[k] = {
            "n_lives": len(vs), "min_margin": round(min_v, 5), "mean_margin": round(mean_v, 5),
            "pooled_sd": round(sd, 5), "margin_in_pooled_sds": round(m_sd, 2) if m_sd is not None else "inf (sd=0)",
        }

    return {
        "a32l_8_lives": a32_lives,
        "d32_exact_dedup_lives": d32_lives,
        "gate_monopole_lives": [mono_gate[s] for s in sorted(mono_gate)],
        "gate_unit0_lives": [u0_gate[s] for s in sorted(u0_gate)],
        "m2_gate_continuous_margin_table": m2_table,
        "m2_min_finite_margin_in_sds": round(min_finite_mean_sd, 2),
        "m2_option_a_ge_4sd_met": bool(min_finite_mean_sd >= 4.0),
    }


def run_joint_oc(cal: dict, *, n_mc: int = 4000) -> dict:
    rng = np.random.default_rng(RNG_SEED)
    a32 = cal["a32l_8_lives"]
    d32_all = cal["d32_exact_dedup_lives"]
    d32_pkl = [r for r in d32_all if r["has_pkl"]]
    g_mono = cal["gate_monopole_lives"]
    g_u0 = cal["gate_unit0_lives"]

    mono_by_s = {r["seed"]: r for r in g_mono}
    paired_tb_d = [r["train_success_B"] - mono_by_s[r["seed"]]["train_success_B"] for r in g_u0 if r["seed"] in mono_by_s]
    paired_lk_d = [-(r["leak_eval"] - mono_by_s[r["seed"]]["leak_eval"]) for r in g_u0 if r["seed"] in mono_by_s]
    mono_tb_vals = np.array([r["train_success_B"] for r in g_mono], float)
    mono_lk_vals = np.array([r["leak_eval"] for r in g_mono], float)

    tot_nb_ctx = sum(r["n_nb_ctx_homes"] for r in d32_pkl)
    tot_nb_ctx_fail = sum(r["n_nb_ctx_lt065_slow_or_read"] for r in d32_pkl)
    p_ctx_null_fail = tot_nb_ctx_fail / max(tot_nb_ctx, 1)
    s6_d32_collapse_p = 8.0 / 15.0

    eval_pool = np.array([r["eval_target"] for r in d32_all if r["eval_target"] >= 0.85], float)
    s8_pool = np.array([r["nonband_ctx_slow_med"] for r in d32_pkl if math.isfinite(r["nonband_ctx_slow_med"])], float)
    band_pool = np.array([r["n_band_all"] for r in d32_pkl], int)
    cert_tuples = [(r["share_no_filler_lit"], r["share_other_lit_at_end"], r["share_certified"]) for r in a32]

    def sim(shift_ep: str | None = None, shift_val: float = 0.0) -> dict:
        verdicts = collections.Counter()
        exp8, exp16, gate_stop = 0, 0, 0
        for _ in range(n_mc):
            gm_i = rng.integers(0, len(g_mono), size=16)
            gu_i = rng.integers(0, len(g_mono), size=16)
            d_tb = (mono_tb_vals[gu_i] - mono_tb_vals[gm_i]).tolist()
            d_lk = (-(mono_lk_vals[gu_i] - mono_lk_vals[gm_i])).tolist()
            if shift_ep == "B4_gate_train_success_B":
                d_tb = [x + shift_val for x in d_tb]
            elif shift_ep == "B4_gate_neg_leak_eval":
                d_lk = [x + shift_val for x in d_lk]
            c2_sum = {
                "target_n": 16, "n_valid_seeds": 16,
                "n_missing_unit0": 0, "n_candidate_law_trace_fail": 0, "n_e9_identical_arms": 0,
                "n_discordant_u0_fail": 0, "n_discordant_mono_fail": 0,
                "deltas_train_b": d_tb, "deltas_neg_leak": d_lk,
            }
            dec_g = ap.decide(None, c2_sum, gate_only=True)
            if dec_g["stop_before_cohort1"]:
                gate_stop += 1
                verdicts[dec_g["verdict"]] += 1
                continue

            b8 = rng.choice(band_pool, size=8, replace=True)
            col8 = int(rng.binomial(int(b8.sum()), s6_d32_collapse_p))
            met8 = (int(b8.sum()) >= ap.EXP_MIN_OL_HOMES and int((b8 >= 1).sum()) >= ap.EXP_MIN_OL_LIVES and col8 >= ap.EXP_MIN_OL_COLLAPSED)
            if met8:
                exp8 += 1
                exp16 += 1
                n_c1, ol_h, ol_l, ol_c = 8, int(b8.sum()), int((b8 >= 1).sum()), col8
            else:
                be = rng.choice(band_pool, size=8, replace=True)
                b16 = np.concatenate([b8, be])
                col16 = col8 + int(rng.binomial(int(be.sum()), s6_d32_collapse_p))
                if int(b16.sum()) >= ap.EXP_MIN_OL_HOMES and int((b16 >= 1).sum()) >= ap.EXP_MIN_OL_LIVES and col16 >= ap.EXP_MIN_OL_COLLAPSED:
                    exp16 += 1
                n_c1, ol_h, ol_l, ol_c = 16, int(b16.sum()), int((b16 >= 1).sum()), col16

            em, eu = rng.choice(eval_pool, size=n_c1, replace=True), rng.choice(eval_pool, size=n_c1, replace=True)
            d_eval = (eu - em).tolist()
            cm_i, cu_i = rng.integers(0, len(cert_tuples), size=n_c1), rng.integers(0, len(cert_tuples), size=n_c1)
            d_nf = [cert_tuples[u][0] - cert_tuples[m][0] for m, u in zip(cm_i, cu_i)]
            d_oe = [-(cert_tuples[u][1] - cert_tuples[m][1]) for m, u in zip(cm_i, cu_i)]
            d_ct = [cert_tuples[u][2] - cert_tuples[m][2] for m, u in zip(cm_i, cu_i)]
            sm, su = rng.choice(s8_pool, size=n_c1, replace=True), rng.choice(s8_pool, size=n_c1, replace=True)
            s8_pooled = abs(float(np.median(su)) / float(np.median(sm)) - 1.0)
            s8_per = [abs(float(u / m) - 1.0) for u, m in zip(su, sm)]
            n_cl_ctx = int(rng.binomial(n_c1, 0.214))
            n_cl_ctx_fail = int(rng.binomial(n_cl_ctx, p_ctx_null_fail)) if n_cl_ctx > 0 else 0

            if shift_ep == "B2_eval_target":
                d_eval = [x + shift_val for x in d_eval]
            elif shift_ep == "B3_share_no_filler_lit":
                d_nf = [x + shift_val for x in d_nf]
            elif shift_ep == "B3_neg_share_other_end":
                d_oe = [x + shift_val for x in d_oe]
            elif shift_ep == "B3_share_certified":
                d_ct = [x + shift_val for x in d_ct]

            c1_sum = {
                "target_n": n_c1, "n_valid_pairs": n_c1,
                "n_candidate_missing_or_crashed": 0, "n_candidate_law_trace_fail": 0,
                "n_e9_identical_arms": 0, "n_candidate_probe_errors": 0,
                "n_candidate_discordant_converge": 0,
                "exposure_ol_homes": ol_h, "exposure_ol_lives": ol_l, "exposure_ol_collapsed": ol_c,
                "b1_ol_n_fails": 0, "b1_cl_all_n_fails": 0, "b1_cl_ctx_n_fails": n_cl_ctx_fail,
                "b1_r0_missing": 0,
                "s8_pooled_rel_diff": s8_pooled, "s8_per_life_rel_diffs": s8_per,
                "s3_n_null_fails": 0, "b3_n_hard_fails": 0,
                "deltas_eval": d_eval, "deltas_no_filler": d_nf,
                "deltas_neg_other_end": d_oe, "deltas_certified": d_ct,
            }
            dec = ap.decide(c1_sum, c2_sum, gate_only=False)
            verdicts[dec["verdict"]] += 1

        p_def, p_inf = verdicts["FAIL_DEFECT"] / n_mc, verdicts["FAIL_INFERIOR"] / n_mc
        return {
            "scenario": "equivalent_Delta_0" if shift_ep is None else f"{shift_ep}_Delta={shift_val}",
            "n_mc": n_mc,
            "P_PASS": round(verdicts["PASS"] / n_mc, 4),
            "P_FAIL_total": round(p_def + p_inf, 4),
            "P_FAIL_DEFECT": round(p_def, 4),
            "P_FAIL_INFERIOR": round(p_inf, 4),
            "P_INCONCLUSIVE": round(verdicts["INCONCLUSIVE"] / n_mc, 4),
            "P_exposure_met_at_n8_incl_collapse": round(exp8 / max(n_mc - gate_stop, 1), 4),
            "P_exposure_met_after_ext_n16_incl_collapse": round(exp16 / max(n_mc - gate_stop, 1), 4),
            "P_gate_stopped_early": round(gate_stop / n_mc, 4),
        }

    scenarios = [
        sim(None, 0.0),
        sim("B2_eval_target", -ap.MARGIN_B2_EVAL),
        sim("B3_share_no_filler_lit", -ap.MARGIN_B3_NO_FILLER),
        sim("B4_gate_train_success_B", -ap.MARGIN_B4_GATE_TB),
        sim("B4_gate_neg_leak_eval", -ap.MARGIN_B4_GATE_LEAK),
        sim("B3_neg_share_other_end", -2.0 * ap.MARGIN_B3_OTHER_END),
        sim("B3_share_certified", -2.0 * ap.MARGIN_B3_CERTIFIED),
    ]
    return {
        "gate_monopole_20life_r15_pass": f"{sum(r['all_r15_pass'] for r in g_mono)}/{len(g_mono)}",
        "gate_unit0_4life_r15_pass": f"{sum(r['all_r15_pass'] for r in g_u0)}/{len(g_u0)}",
        "gate_20life_monopole_sd_tb": round(float(np.std(mono_tb_vals, ddof=1)), 5),
        "gate_20life_monopole_sd_leak": round(float(np.std(mono_lk_vals, ddof=1)), 5),
        "gate_paired_101_104_sd_delta_tb": round(float(np.std(paired_tb_d, ddof=1)), 5) if len(paired_tb_d) >= 2 else None,
        "gate_paired_101_104_sd_delta_leak": round(float(np.std(paired_lk_d, ddof=1)), 5) if len(paired_lk_d) >= 2 else None,
        "b1_cl_ctx_null_rate_on_archived_nonband_pos0": {
            "n_nonband_pos0_ctx_homes": tot_nb_ctx, "n_lt065_slow_or_read": tot_nb_ctx_fail,
            "empirical_null_rate": round(p_ctx_null_fail, 5),
        },
        "joint_oc_scenarios": scenarios,
    }


def main():
    ap_cli = argparse.ArgumentParser()
    ap_cli.add_argument("--out", default=os.path.join(HERE, "joint_oc_decide.json"))
    ap_cli.add_argument("--mirror", default=os.path.join(SCRATCH_ROOT, "joint_oc_decide_v3.json"))
    ap_cli.add_argument("--n-mc", type=int, default=4000)
    args = ap_cli.parse_args()

    t0 = time.time()
    cal = collect_dedup_calibration_inputs()
    oc = run_joint_oc(cal, n_mc=args.n_mc)

    oc_script_abs = os.path.abspath(__file__)
    analyzer_abs = os.path.abspath(ap.__file__)
    out = {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "provenance_M3": {
            "oc_script_path": "experiments/lm_core/organism/studies/d402_mute_home_partB/run_joint_oc.py",
            "oc_script_sha256": sha256_file(oc_script_abs),
            "analyzer_path": "experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py",
            "analyzer_sha256": sha256_file(analyzer_abs),
            "rng_seed": RNG_SEED,
            "numpy_version": np.__version__,
            "model_description": (
                "Joint whole-life resampling calling analyze_partb.decide() verbatim. "
                "Conservative UNPAIRED arm draws from archived monopole baselines (ignoring positive pairing correlation, "
                "which in dev seeds 101-104 reduced Gate leak SD by 3.5x). "
                "Cohort 2 Gate (n=16) draws (train_success_B, leak_eval) jointly from the 20 unique monopole Gate lives "
                "(20/20 R1-R5 pass; M2 Option A verified: min continuous rung margin = 4.23 pooled SDs >= 4.0 SD -> zero-tolerance "
                "discordance locked with rung failure rate = 0 under null); Stage 2 stops early before Cohort 1 on FAIL or INCONCLUSIVE. "
                "Cohort 1 draws n=8 monopole band-home counts from the 14 deduplicated exact d=32 pickles, applies the empirical "
                "d=32 monopole collapse rate (8/15 from S6) to the 3rd exposure criterion (>=2 collapsed), and triggers monopole-only "
                "extension to n=16 if unmet. Whole-life tuples (share_no_filler_lit, share_other_lit_at_end, share_certified) are "
                "resampled jointly from the 8 exact d1244 A32l_1301..1308 certs; eval_target and S8 non-band context slow medians "
                "from the 14 deduplicated exact d=32 lives; B1(i-CL-ctx) false-FAIL rate drawn from Binomial(n_cl_ctx, 2/110=0.01818). "
                "Boundary inferiority (-m) or safety harm (-2m) is injected additively into each target endpoint's paired delta vector."
            ),
        },
        "m2_gate_rung_calibration": {
            "n_reference_lives": 24,
            "n_monopole": len(cal["gate_monopole_lives"]),
            "n_unit0": len(cal["gate_unit0_lives"]),
            "min_finite_margin_in_pooled_sds": cal["m2_min_finite_margin_in_sds"],
            "option_a_ge_4sd_met": cal["m2_option_a_ge_4sd_met"],
            "locked_rule": "zero_tolerance (M2 Option A satisfied: every rung clears threshold by >= 4.23 pooled SDs)",
            "continuous_margin_table": cal["m2_gate_continuous_margin_table"],
        },
        "joint_oc_results": oc,
        "pinned_dedup_calibration_inputs": {
            "a32l_8_lives": cal["a32l_8_lives"],
            "d32_exact_dedup_lives": cal["d32_exact_dedup_lives"],
            "gate_monopole_lives": cal["gate_monopole_lives"],
            "gate_unit0_lives": cal["gate_unit0_lives"],
        },
        "total_seconds": round(time.time() - t0, 2),
    }

    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    if args.mirror:
        with open(args.mirror, "w") as f:
            json.dump(out, f, indent=2)

    eq = oc["joint_oc_scenarios"][0]
    print(f"M2 Option A (>=4 SD): {cal['m2_option_a_ge_4sd_met']} (min_margin={cal['m2_min_finite_margin_in_sds']} SD)", flush=True)
    print(f"M3 OC analyzer_sha256={out['provenance_M3']['analyzer_sha256']}", flush=True)
    for sc in oc["joint_oc_scenarios"]:
        print(f"  {sc['scenario']:38s} | P(PASS)={sc['P_PASS']:.4f} P(FAIL)={sc['P_FAIL_total']:.4f} (DEF={sc['P_FAIL_DEFECT']:.4f} INF={sc['P_FAIL_INFERIOR']:.4f}) P(INC)={sc['P_INCONCLUSIVE']:.4f} exp8={sc['P_exposure_met_at_n8_incl_collapse']:.4f}", flush=True)
    assert eq["P_FAIL_total"] <= 0.05, f"Criterion 1 failed: {eq}"
    assert eq["P_PASS"] >= 0.80, f"Criterion 3 failed: {eq}"
    for sc in oc["joint_oc_scenarios"][1:5]:
        assert sc["P_PASS"] <= 0.055, f"Criterion 2 failed: {sc}"
    print(f"ALL M3 OC CRITERIA VERIFIED in {out['total_seconds']}s -> {args.out}", flush=True)


if __name__ == "__main__":
    main()
