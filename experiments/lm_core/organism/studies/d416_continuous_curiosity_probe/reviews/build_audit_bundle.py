"""Build self-contained zero-truncation audit bundle for independent claude-opus-5-5 review."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def build_bundle(round_num: int, extra_files: list[str] | None = None, extra_notes: str = "") -> Path:
    root = Path(__file__).resolve().parent.parent
    res = json.load(open(root / "results_d416.json"))
    extract = {
        k: res[k]
        for k in (
            "study", "start_utc", "finish_utc", "runtime_sec", "sys_flags_optimize",
            "libraries", "fresh_seeds", "group_algebra_verified", "continuous_gradcheck",
            "lie_gradchecks", "replay_export", "primary_tests", "secondary_tests",
            "negative_control_tests",
        )
    }
    extract["per_seed_summary"] = []
    for r in res["raw_seeds"]:
        ab = r["parts_ab"]
        sh = r["parts_ab_shuffled_null"]
        extract["per_seed_summary"].append({
            "seed": r["seed"],
            "ab_hi_snr_viab": ab["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"],
            "ab_hi_bare_viab": ab["high_stakes"]["Cont_BareDelta_Curiosity"]["mean_viability"],
            "ab_hi_rnd_viab": ab["high_stakes"]["Cont_Random_Probe"]["mean_viability"],
            "ab_hi_blind_viab": ab["high_stakes"]["Blind_Rush"]["mean_viability"],
            "ab_hi_qhat": ab["high_stakes"]["mean_q_hat_snr"],
            "ab_hi_id_snr": ab["high_stakes"]["Cont_SNR_Curiosity"]["probe_id_acc"],
            "ab_hi_gate_pr": ab["high_stakes"]["Internal_qhat_Gate"]["probe_rate"],
            "ab_lo_gate_pr": ab["low_stakes"]["Internal_qhat_Gate"]["probe_rate"],
            "ab_cc3": ab["combined"]["CC3_Gate_Minus_BestFixed"],
            "shuf_cc3": sh["combined"]["CC3_Gate_Minus_BestFixed"],
            "shuf_qhat": sh["high_stakes"]["mean_q_hat_snr"],
            "part_c_viab": {ck: cv["part_c"]["Curiosity_Probe"]["mean_viability"] for ck, cv in r["part_c_cells"].items()},
            "part_c_polid": {ck: cv["part_c"]["polarity_id_acc_curiosity"] for ck, cv in r["part_c_cells"].items()},
            "part_c_1hop": {ck: cv["unseen_1hop_acc"] for ck, cv in r["part_c_cells"].items()},
            "part_c_plan": {ck: cv["part_c"]["plan_acc_mean"] for ck, cv in r["part_c_cells"].items()},
        })
    (root / "audit_extract.json").write_text(json.dumps(extract, indent=2), encoding="utf-8")

    prompt = (
        f"You are an independent, ruthless, journal-referee adversarial auditor reviewing Stage 3A study "
        f"`d416_continuous_curiosity_probe` (Audit Round {round_num}).\n"
        "Your job is to inspect EVERY line of the locked scripts, preregistration lock, dev sweep, "
        "confirmatory results extract, determinism log, and `REPORT.md` below, and deliver a brutally honest audit.\n\n"
        "Specifically check:\n"
        "1. **Preregistration & Determinism Hygiene:** Verify lock timestamps, SHA-256 integrity, seed disjointness "
        "(`DEV_SEEDS [41601..41603]` vs `FRESH_SEEDS 41611..41630`), zero bare asserts, pure physics/math/geometry "
        "(zero ML/NN), and `py == pyO` receipt.\n"
        "2. **Part A (Menu-Free Continuous-Space Curiosity in Anisotropic Noise):** Is there ANY hidden discrete probe "
        "menu, oracle leak into the organism, or subtle bug in `J_SNR` / `J_Bare` / `Cont_Random_Probe`? Check the "
        "continuous ODE gradient flow, polish monotonicity, and `CC1`/`CC2` validity.\n"
        "3. **Part B (Unconfounded Constant-`c_probe` Phase Boundary `CC3`):** Check the algebra and empirical null of "
        "`CC3 = V_comb(Gate) - max(V_comb(Always_Blind), V_comb(Always_Probe))` at constant `c_probe = 0.35`, internal "
        "`q_hat` self-calibration (no oracle leak, no winner's curse), independent High vs Low episodes, and negative "
        "controls (`Untrained`, `Shuffled`). Does ANY `C1` or `N3`-style flaw remain?\n"
        "4. **Part C (3-Geometry Capacity Decomposition `CC4`):** Check `Sp2_ch2` (8D H) vs `SO8_ch2` (8D R) vs "
        "`SO4_ch4` (4D R) on `E_-` and `E_+`. Check dev LR calibration (`edge_cfg3` for Sp2/SO4 vs `interior_plateau` "
        "for SO8), Lie algebra parameter counts, `SO8_ch2` `E_-` negative viability (`-0.393` vs `SO4` `-1.031` vs "
        "`Sp2` `+0.583`), `E_+` `SO8_ch2` `faith=0/2` vs `polID=1.000`, `CC4` min-margin statistical validity, and any "
        "overclaiming or missing nuance in `REPORT.md`.\n"
        "5. **Statistical Rigor & Report Accuracy:** Verify EVERY number in `REPORT.md` against `audit_extract.json`, "
        "`PREREG_LOCK.json`, and `dev_sweep_d416.json`. Flag any exact duplicate secondary contrasts, rounding/wording "
        "discrepancies, or missing disclosures.\n\n"
        "Classify every finding strictly as:\n"
        "- **CRITICAL (`C#`)**: invalidates a confirmatory claim, math/code bug, oracle/data leak, or integrity breach.\n"
        "- **MAJOR (`M#`)**: substantive methodological caveat, missing decomposition/control, or overstatement requiring remediation.\n"
        "- **MINOR (`m#`)**: precision, wording, formatting, or table clarity fix.\n"
        "End with an explicit verdict: **`PASS`**, **`PASS WITH MINOR REVISIONS`**, **`REVISE AND RE-AUDIT`**, or **`FAIL`**.\n"
    )
    if extra_notes:
        prompt += "\n" + extra_notes + "\n"

    parts = [prompt]
    files = [
        "REPORT.md",
        "PREREG_LOCK.json",
        "dev_sweep_d416.json",
        "artifacts/seed_disjointness.json",
        "reviews/verify_seed_41611.log",
        "audit_extract.json",
        "d416_tasks.py",
        "d416_continuous_engine.py",
        "d416_lie_engine.py",
        "check_seed_disjointness.py",
        "dev_sweep_d416.py",
        "run_d416.py",
        "generate_report.py",
    ]
    if extra_files:
        files.extend(extra_files)

    for fn in files:
        fp = root / fn
        txt = fp.read_text(encoding="utf-8")
        if fn.endswith(".json"):
            # Compact JSON whitespace without truncating or dropping a single field
            txt = json.dumps(json.loads(txt), separators=(",", ":"))
        parts.append(f"\n\n==================== FILE: {fn} ({len(txt)} bytes) ====================\n{txt}")

    bundle = "".join(parts)
    out_b = root / "reviews" / f"audit_bundle_r{round_num}.txt"
    out_b.write_text(bundle, encoding="utf-8")
    n_bytes = len(bundle.encode("utf-8"))
    if n_bytes >= 460000:
        raise ValueError(f"Audit bundle too large: {n_bytes} bytes >= 460000")
    print(f"Wrote {out_b}: {n_bytes} bytes (< 460000 OK, zero truncation).")
    return out_b


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--notes", type=str, default="")
    args = ap.parse_args()
    build_bundle(args.round, extra_files=args.extra, extra_notes=args.notes)
