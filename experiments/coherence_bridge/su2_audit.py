"""CB-008 standalone raw-archive verifier (`CB008_AUDIT_OK`).
Recomputes SHA-256 digests, verifies clean provenance / stage disjointness / NPZ field finiteness /
Lean companion log, and independently recomputes all 9 gates, all 9 exact binomial + Holm-Bonferroni
p-values, and all 4 pillar verdicts directly from raw per-block rows."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np

from su2_ledger import BRIDGE_DIR, CODE_FILES, SHARED_COMMITTED_MODULES, check_lean_companion, compute_code_bundle_sha256, sha256_file
from su2_score import evaluate_cb008


def audit_cb008_archive(
    archive_dir: str | Path,
    require_clean_git: bool = False,
    base_dir: Path = BRIDGE_DIR,
) -> dict[str, Any]:
    adir = Path(archive_dir)
    manifest_p = adir / "manifest.json"
    det_p = adir / "deterministic.json"
    sum_p = adir / "summary.json"
    errors: list[str] = []

    for p in (manifest_p, det_p, sum_p):
        if not p.exists():
            errors.append(f"Missing required archive file: {p.name}")
    if errors:
        return {"ok": False, "errors": errors}

    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    det = json.loads(det_p.read_text(encoding="utf-8"))
    summary = json.loads(sum_p.read_text(encoding="utf-8"))

    # 1. Provenance & code bundle SHA-256
    if manifest.get("experiment") != "CB-008" or manifest.get("philox_namespace") != "0xCB08":
        errors.append("Manifest experiment/namespace mismatch")
    if require_clean_git and manifest.get("git_dirty", True):
        errors.append("Confirmatory archive was run on a dirty working tree")
    cur_bundle, cur_digests = compute_code_bundle_sha256(base_dir)
    if manifest.get("pre_run_bundle_sha256") != cur_bundle:
        errors.append(f"Bundle SHA mismatch: manifest={manifest.get('pre_run_bundle_sha256')} vs cur={cur_bundle}")
    for fn in CODE_FILES:
        if manifest.get("code_file_sha256", {}).get(fn) != cur_digests.get(fn):
            errors.append(f"Code file SHA mismatch for {fn}")
    for fn in SHARED_COMMITTED_MODULES:
        p_sh = base_dir / fn
        if p_sh.exists() and manifest.get("shared_module_sha256", {}).get(fn) != sha256_file(p_sh):
            errors.append(f"Shared module SHA mismatch for {fn}")

    # 2. Lean companion check
    lean_cur = check_lean_companion(base_dir)
    if not lean_cur["ok"]:
        errors.append("Lean companion verification failed")
    if manifest.get("lean_companion", {}).get("log_sha256") != lean_cur["log_sha256"]:
        errors.append("Lean log SHA mismatch vs manifest")

    # 3. Stage disjointness
    st = manifest.get("stage_ids", {})
    if len(set(st.values())) != len(st) or len(st) != 5:
        errors.append(f"Stage IDs are not 5 disjoint integers: {st}")
    if manifest.get("run_mode") == "confirmatory":
        if sorted(st.values()) != [1, 2, 3, 4, 5]:
            errors.append(f"Confirmatory stage IDs must be 1..5, got {st}")
        if int(manifest.get("n_blocks", 0)) != 16:
            errors.append(f"Confirmatory n_blocks must be 16, got {manifest.get('n_blocks')}")
    elif manifest.get("run_mode") == "rehearsal":
        if sorted(st.values()) != [91, 92, 93, 94, 95]:
            errors.append(f"Rehearsal stage IDs must be 91..95, got {st}")

    # 4. File digests & raw per-block rows + NPZ finiteness
    if sha256_file(det_p) != manifest.get("deterministic_sha256"):
        errors.append("deterministic.json SHA mismatch")
    if sha256_file(sum_p) != manifest.get("summary_sha256"):
        errors.append("summary.json SHA mismatch")

    n_blk = int(manifest.get("n_blocks", 0))
    blk_entries = manifest.get("blocks", [])
    if len(blk_entries) != n_blk:
        errors.append(f"Block entry count mismatch: {len(blk_entries)} vs {n_blk}")

    blocks: list[dict[str, Any]] = []
    seen_ids = set()
    for entry in blk_entries:
        jp = adir / entry["json_file"]
        np_p = adir / entry["npz_file"]
        if not jp.exists() or sha256_file(jp) != entry["json_sha256"]:
            errors.append(f"Block JSON missing or SHA mismatch: {entry['json_file']}")
            continue
        if not np_p.exists() or sha256_file(np_p) != entry["npz_sha256"]:
            errors.append(f"Block NPZ missing or SHA mismatch: {entry['npz_file']}")
            continue
        rec = json.loads(jp.read_text(encoding="utf-8"))
        bid = int(rec["block_id"])
        if bid in seen_ids:
            errors.append(f"Duplicate block_id: {bid}")
        seen_ids.add(bid)
        if rec.get("npz_sha256") != entry["npz_sha256"]:
            errors.append(f"Block {bid} internal NPZ SHA mismatch")
        with np.load(np_p) as z:
            for k in ("K_star_near_mean", "K_star_near_sc", "K_star_far_mean", "K_sky_mean", "K_sky_sc"):
                if k not in z or not np.all(np.isfinite(z[k])):
                    errors.append(f"Block {bid} NPZ key {k} missing or non-finite")
        blocks.append(rec)

    blocks.sort(key=lambda r: int(r["block_id"]))
    if sorted(seen_ids) != list(range(1, n_blk + 1)):
        errors.append(f"Block IDs not contiguous 1..{n_blk}: {sorted(seen_ids)}")

    # 5. Exact summary recomputation directly from raw per-block rows
    if not errors:
        recomp = evaluate_cb008(blocks, det, lean_cur)
        stored_eval = summary.get("evaluation", {})
        if json.dumps(recomp, sort_keys=True) != json.dumps(stored_eval, sort_keys=True):
            errors.append("Recomputed evaluation differs from stored summary.json")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "run_mode": manifest.get("run_mode"),
        "n_blocks": n_blk,
        "all_gates": bool(summary.get("evaluation", {}).get("all_gates", False)),
        "all_verdicts_pass": bool(summary.get("evaluation", {}).get("all_verdicts_pass", False)),
        "all_secondary_pass": bool(summary.get("evaluation", {}).get("all_secondary_pass", False)),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit a CB-008 archive.")
    ap.add_argument("archive_dir", type=Path)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()
    res = audit_cb008_archive(args.archive_dir, require_clean_git=args.require_clean_git)
    if res["ok"]:
        print(
            f"CB008_AUDIT_OK mode={res['run_mode']} n_blocks={res['n_blocks']} "
            f"all_gates={res['all_gates']} all_verdicts={res['all_verdicts_pass']} "
            f"all_secondary={res['all_secondary_pass']}"
        )
    else:
        print("CB008_AUDIT_FAILED:", json.dumps(res, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
