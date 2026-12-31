"""CB-007 standalone receipt & reproducibility auditor.

Verifies schema, finiteness, Philox namespace/stage disjointness, SHA-256 digests of all
code & artifact files, Lean 4 companion log integrity, and exact recomputation of all 9
gates, 9 Holm-Bonferroni p-values, and 7 verdicts directly from raw per-block archives.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys
from typing import Any

from spin_ledger import BRIDGE_DIR, check_lean_companion, compute_code_bundle_sha256, sha256_file
from spin_score import evaluate_gates, evaluate_hypotheses_and_verdicts


def _all_finite(obj: Any, path: str = "") -> list[str]:
    bad: list[str] = []
    if isinstance(obj, bool) or obj is None or isinstance(obj, str):
        return bad
    if isinstance(obj, (int, float)):
        if not math.isfinite(float(obj)):
            bad.append(path)
        return bad
    if isinstance(obj, dict):
        for k, v in obj.items():
            bad.extend(_all_finite(v, f"{path}.{k}" if path else str(k)))
        return bad
    if isinstance(obj, list):
        for i, v in enumerate(obj):
            bad.extend(_all_finite(v, f"{path}[{i}]"))
        return bad
    return bad


def audit_cb007_archive(run_dir: Path, expect_clean_git: bool = False) -> dict[str, Any]:
    errors: list[str] = []
    manifest_p = run_dir / "manifest.json"
    summary_p = run_dir / "summary.json"
    det_p = run_dir / "deterministic.json"
    for p in (manifest_p, summary_p, det_p):
        if not p.exists():
            return {"ok": False, "errors": [f"Missing required archive file: {p.name}"]}

    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    summary = json.loads(summary_p.read_text(encoding="utf-8"))
    det = json.loads(det_p.read_text(encoding="utf-8"))

    # 1. Namespace & stage disjointness
    if manifest.get("experiment") != "CB-007" or manifest.get("philox_namespace") != "0xCB07":
        errors.append("Invalid experiment or Philox namespace")
    stages = manifest.get("stage_ids", {})
    if len(set(stages.values())) != len(stages):
        errors.append(f"Non-disjoint stage_ids: {stages}")
    run_mode = manifest.get("run_mode")
    if run_mode == "confirmatory":
        if any(int(v) >= 90 for v in stages.values()):
            errors.append(f"Confirmatory run used rehearsal stage IDs: {stages}")
        if expect_clean_git and manifest.get("git_bridge_dirty", True):
            errors.append("Confirmatory run recorded dirty bridge git state")
    elif run_mode == "rehearsal":
        if any(int(v) < 90 for v in stages.values()):
            errors.append(f"Rehearsal run used confirmatory stage IDs: {stages}")

    # 2. Code bundle & Lean companion check
    bundle_sha, _ = compute_code_bundle_sha256(BRIDGE_DIR)
    if manifest.get("code_bundle_sha256") != bundle_sha:
        errors.append(f"code_bundle_sha256 mismatch: manifest={manifest.get('code_bundle_sha256')} vs live={bundle_sha}")
    lean_info = check_lean_companion(BRIDGE_DIR)
    if not lean_info["ok"]:
        errors.append("Lean companion check failed")

    # 3. Artifact SHA-256 verification (all manifest-listed JSON & NPZ files)
    art_hashes = manifest.get("artifact_sha256", {})
    for rel, expected_sha in art_hashes.items():
        fp = run_dir / rel
        if not fp.exists():
            errors.append(f"Missing artifact: {rel}")
        else:
            got = sha256_file(fp)
            if got != expected_sha:
                errors.append(f"SHA-256 mismatch on {rel}: {got} != {expected_sha}")

    # 4. Load raw per-block JSONs & check finiteness
    n_blocks = int(manifest["n_blocks"])
    blocks: list[dict[str, Any]] = []
    for bid in range(n_blocks):
        bp = run_dir / "blocks" / f"block_{bid:02d}.json"
        if not bp.exists():
            errors.append(f"Missing block JSON: {bp.name}")
            continue
        rec = json.loads(bp.read_text(encoding="utf-8"))
        if int(rec.get("block_id", -1)) != bid:
            errors.append(f"Block ID mismatch in {bp.name}")
        bad_f = _all_finite(rec, f"block_{bid:02d}")
        if bad_f:
            errors.append(f"Non-finite values in {bp.name}: {bad_f[:5]}")
        blocks.append(rec)

    bad_det = _all_finite(det, "deterministic")
    if bad_det:
        errors.append(f"Non-finite values in deterministic.json: {bad_det[:5]}")

    # 5. Exact independent recomputation of gates, Holm p-values, and 7 verdicts from raw blocks
    if len(blocks) == n_blocks:
        gates_re = evaluate_gates(
            det["primitives"], det["lean_info"], det["g3_disp"],
            det["v2a_wall"], det["v2b_skyrmion"], det["controls"], blocks,
        )
        eval_re = evaluate_hypotheses_and_verdicts(blocks, gates_re, det["v2a_wall"], det["v2b_skyrmion"])
        if gates_re != summary.get("gates"):
            errors.append("Recomputed gates do NOT match summary.json")
        if eval_re != summary.get("evaluation"):
            errors.append("Recomputed hypotheses/verdicts do NOT match summary.json")

    return {
        "ok": len(errors) == 0,
        "run_mode": run_mode,
        "n_blocks": n_blocks,
        "n_artifacts_verified": len(art_hashes),
        "gates_pass": summary.get("gates", {}).get("n_pass"),
        "gates_total": summary.get("gates", {}).get("n_total"),
        "holm_pass": summary.get("evaluation", {}).get("n_holm_pass"),
        "holm_total": summary.get("evaluation", {}).get("n_holm_total"),
        "verdicts": {k: v["pass"] for k, v in summary.get("evaluation", {}).get("verdicts", {}).items()},
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit CB-007 archive")
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args(argv)
    res = audit_cb007_archive(args.run_dir, expect_clean_git=args.require_clean_git)
    print(json.dumps(res, indent=2))
    if res["ok"]:
        print("CB007_AUDIT_OK")
        return 0
    print("CB007_AUDIT_FAILED", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
