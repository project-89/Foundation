#!/usr/bin/env python3
"""
Post-Results External Evidence Extractor for `d402_mute_home_partB`.

Runs OUTSIDE the locked confirmatory analyzer (`analyze_partb.py`) to:
  1. Hash all 172 external scratch files (`.final.pkl`, `.trace.npz`, `.r0.npz`, raw JSONs,
     and manifests) plus all 8 locked git files at `12e1fb544`/`9b0dee9b0`.
  2. Extract post-results descriptive diagnostics not serialized by locked `analyze_partb.py`:
     - Band-level `B1(ii)` `r0` stats (`n_lit`, `r0_p05`, `r0_min`, `frac_lt_025`) on all 11
       `B1(i-CL-all)` band homes (using `analyze_partb.extract_homes_from_life`).
     - `pos==0` win counts (`>= 16` per `R12`) and denominator values for the 2 `B1(i-CL-ctx)` homes.
     - Signed per-life `S8` relative differences and raw all-homes pooled `S8` check.
  3. Record verified git commit timestamps, `stage2_gate_confirmatory.json` APFS birthtime/mtime,
     and `dev1303/manifest.jsonl` UTC timestamps.

Exact command line:
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  NUMBA_CACHE_DIR=/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/.numba_cache_w0 \
  python3 /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/promotion_bundle/extract_external_evidence.py
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True

WT = "/Users/parzival/workspace/foundation-d402-lock"
STUDY_REL = "experiments/lm_core/organism/studies/d402_mute_home_partB"
OUT_C1 = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1"
OUT_C2 = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate"
RUNS_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs"
DEV1303 = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_dev1303"
HERE = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, os.path.join(WT, STUDY_REL))
import analyze_partb as ap  # noqa: E402
import numpy as np  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"EXTRACT_FAILED: {msg}")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def git_commit_utc(sha: str) -> str:
    ts = int(subprocess.check_output(["git", "-C", WT, "show", "-s", "--format=%ct", sha], text=True).strip())
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts))


def main() -> None:
    with open(os.path.join(HERE, "final_confirmatory_verdict.json"), "r", encoding="utf-8") as f:
        verdict = json.load(f)
    cl_all = verdict["B1_details"]["cl_all_rows"]

    band_r0_rows = []
    cl_ctx_extra = []
    s8_signed_rows = []
    mono_meds, u0_meds = [], []
    all_mono_nb, all_u0_nb = [], []

    for s in range(2801, 2809):
        pm = os.path.join(OUT_C1, f"C1_d32_{s}_monopole.json")
        pu = os.path.join(OUT_C1, f"C1_d32_{s}_unit0_phasor.json")
        lm = ap.extract_homes_from_life(pm)
        lu = ap.extract_homes_from_life(pu)

        all_mono_nb.extend(hm["slow_mean"] for hm in lm["homes"] if hm["role"] == "context" and not hm["in_band"])
        all_u0_nb.extend(hm["slow_mean"] for hm in lu["homes"] if hm["role"] == "context" and not hm["in_band"])

        mm = float(lm["nonband_ctx_slow_median"])
        um = float(lu["nonband_ctx_slow_median"])
        mono_meds.append(mm)
        u0_meds.append(um)
        signed_rel = (um / mm) - 1.0
        s8_signed_rows.append({
            "seed": s,
            "mono_nonband_ctx_slow_med": round(mm, 6),
            "unit0_nonband_ctx_slow_med": round(um, 6),
            "signed_rel_diff": round(signed_rel, 6),
            "abs_rel_diff": round(abs(signed_rel), 6),
        })

        tz = np.load(pu + ".trace.npz", allow_pickle=True)
        pres = np.asarray(tz["pres"])
        pos0_cnt = collections.Counter(int(row[3]) for row in pres if int(row[1]) == 0)
        tot_cnt = collections.Counter(int(x) for x in pres[:, 3])

        by_h = {hm["home"]: hm for hm in lu["homes"]}
        for r in cl_all:
            if r["seed"] != s:
                continue
            hm = by_h[r["home"]]
            lr0 = hm.get("live_r0")
            _require(lr0 is not None, f"Missing live_r0 on {s}/{r['home']}")
            band_r0_rows.append({
                "seed": s,
                "home": r["home"],
                "role": r["role"],
                "near_pi": r["near_pi"],
                "total_pres": int(tot_cnt.get(r["home"], 0)),
                "pos0_wins": int(pos0_cnt.get(r["home"], 0)),
                "r0_n_lit": int(lr0["n"]),
                "r0_p05": round(float(lr0["p05"]), 6),
                "r0_min": round(float(lr0["min"]), 6),
                "r0_frac_lt_025": round(float(lr0["frac_lt_025"]), 6),
            })
            if r["role"] == "context":
                cl_ctx_extra.append({
                    "seed": s,
                    "home": r["home"],
                    "modal_pos0_cue": int(hm["modal_cue"]),
                    "near_pi": round(float(hm["near_pi"]), 6),
                    "total_pres": int(tot_cnt.get(r["home"], 0)),
                    "pos0_wins": int(pos0_cnt.get(r["home"], 0)),
                    "slow_mean": round(float(hm["slow_mean"]), 6),
                    "nonband_ctx_slow_med": round(um, 6),
                    "slow_rel": round(float(hm["slow_rel"]), 6),
                    "read_share": round(float(hm["read_share"]), 6),
                    "read_rel": round(float(hm["read_rel"]), 6),
                })

    pooled_med_of_meds = (float(np.median(u0_meds)) / float(np.median(mono_meds))) - 1.0
    pooled_all_homes_signed = (float(np.median(all_u0_nb)) / float(np.median(all_mono_nb))) - 1.0

    ext_hashes = {}
    for s in range(2801, 2809):
        for arm in ("monopole", "unit0_phasor"):
            for suf in (".json", ".json.cert.json", ".json.law.json", ".final.pkl", ".json.trace.npz", ".json.r0.npz"):
                p = os.path.join(OUT_C1, f"C1_d32_{s}_{arm}{suf}")
                ext_hashes[p] = {"sha256": sha256_file(p), "bytes": os.path.getsize(p)}
    for p in [
        os.path.join(OUT_C1, "manifest.jsonl"),
        os.path.join(OUT_C1, "exposure_only.json"),
        os.path.join(OUT_C1, "final_confirmatory_verdict.json"),
        os.path.join(RUNS_ROOT, "stage2_gate_confirmatory.json"),
        os.path.join(OUT_C2, "manifest.jsonl"),
        os.path.join(DEV1303, "manifest.jsonl"),
        os.path.join(DEV1303, "C1_d32_1303_unit0_phasor.json"),
        os.path.join(DEV1303, "C1_d32_1303_unit0_phasor.json.cert.json"),
        os.path.join(DEV1303, "C1_d32_1303_unit0_phasor.final.pkl"),
        os.path.join(DEV1303, "C1_d32_1303_unit0_phasor.json.trace.npz"),
        os.path.join(DEV1303, "C1_d32_1303_unit0_phasor.json.r0.npz"),
        os.path.join(DEV1303, "r13b_dev1303_comparison.json"),
    ]:
        ext_hashes[p] = {"sha256": sha256_file(p), "bytes": os.path.getsize(p)}
    for s in range(2601, 2617):
        for arm in ("monopole", "unit0_phasor"):
            for part in ("life", "controls"):
                p = os.path.join(OUT_C2, arm, f"FCXP0KSL_bt-{arm}_R64_W64_{part}_{s}.json")
                ext_hashes[p] = {"sha256": sha256_file(p), "bytes": os.path.getsize(p)}

    repo_locked_hashes = {}
    for rel in [
        f"{STUDY_REL}/PREREG_LOCK.json",
        f"{STUDY_REL}/joint_oc_decide.json",
        f"{STUDY_REL}/analyze_partb.py",
        f"{STUDY_REL}/run_partb_launcher.py",
        f"{STUDY_REL}/run_joint_oc.py",
        f"{STUDY_REL}/test_analyze_partb.py",
        "experiments/lm_core/organism/tests/test_bank_target.py",
        f"{STUDY_REL}/exposure_only.json",
    ]:
        repo_locked_hashes[rel] = sha256_file(os.path.join(WT, rel))

    st_s2 = os.stat(os.path.join(RUNS_ROOT, "stage2_gate_confirmatory.json"))
    s2_mtime = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(st_s2.st_mtime))
    s2_birth = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(getattr(st_s2, "st_birthtime", st_s2.st_mtime)))

    with open(os.path.join(DEV1303, "manifest.jsonl"), "r", encoding="utf-8") as f:
        dev_mf = [json.loads(ln) for ln in f if ln.strip()]
    dev_utc = sorted(e["utc"] for e in dev_mf)

    out = {
        "note": "Post-results descriptive extracts and SHA-256 bindings computed outside locked analyze_partb.py.",
        "extractor_script": "extract_external_evidence.py",
        "stage2_gate_confirmatory_birthtime_utc": s2_birth,
        "stage2_gate_confirmatory_mtime_utc": s2_mtime,
        "dev1303_manifest_utc": [dev_utc[0], dev_utc[-1]],
        "git_commit_timestamps": {
            sha: git_commit_utc(sha) for sha in ("7f5b28658", "12e1fb544", "c51950498", "9b0dee9b0")
        },
        "band_level_r0_H8": band_r0_rows,
        "cl_ctx_pos0_wins_H9": cl_ctx_extra,
        "s8_signed_per_life_Opt2": {
            "pooled_definition": "abs(median(u0_per_life_medians) / median(mono_per_life_medians) - 1.0)",
            "pooled_mono_median_of_life_medians": round(float(np.median(mono_meds)), 6),
            "pooled_unit0_median_of_life_medians": round(float(np.median(u0_meds)), 6),
            "pooled_signed_rel_diff_med_of_meds": round(pooled_med_of_meds, 6),
            "pooled_all_homes_mono_n": len(all_mono_nb),
            "pooled_all_homes_unit0_n": len(all_u0_nb),
            "pooled_all_homes_signed_rel_diff": round(pooled_all_homes_signed, 6),
            "per_life": s8_signed_rows,
        },
        "repo_locked_hashes_at_9b0dee9b0": repo_locked_hashes,
        "external_scratch_evidence_hashes_P7_G5": ext_hashes,
    }
    out_p = os.path.join(HERE, "external_evidence_extracted.json")
    with open(out_p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"EXTRACTED_OK ext_files={len(ext_hashes)} out={out_p} sha256={sha256_file(out_p)}")


if __name__ == "__main__":
    main()
