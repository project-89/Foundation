"""CB-009 standalone raw-archive verifier (`CB009_AUDIT_OK`).

Validates provenance, clean Git status (when `--require-clean-git`), code bundle + shared module
SHA-256 digests, `ActiveGravityControl.lean` companion log, stage disjointness (`1..5` confirmatory
/ `91..95` rehearsal), raw per-block JSON + NPZ SHA-256 & finiteness, absence of host-local `/Users/`
paths, and exact recomputation of all decoupled gates (`G0_global`, `G1`, `G2`, `G3`), per-pillar
Holm-adjusted exact binomial p-values, and independent pillar verdicts (`V1`, `V2`, `V3`).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np

from ctrl_ledger import (
    BRIDGE_DIR,
    CODE_FILES,
    REQUIRED_NPZ_KEYS,
    SHARED_COMMITTED_MODULES,
    check_lean_companion,
    compute_code_bundle_sha256,
    sha256_file,
)
from ctrl_score import evaluate_cb009


def audit_cb009_archive(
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

    for p in (manifest_p, det_p, sum_p):
        if "/Users/" in p.read_text(encoding="utf-8"):
            errors.append(f"Host-local /Users/ path leaked into {p.name}")

    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    det = json.loads(det_p.read_text(encoding="utf-8"))
    summary = json.loads(sum_p.read_text(encoding="utf-8"))

    # 1. Provenance & code bundle SHA-256
    if manifest.get("experiment") != "CB-009" or manifest.get("philox_namespace") != "0xCB09":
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
        raw_txt = jp.read_text(encoding="utf-8")
        if "/Users/" in raw_txt:
            errors.append(f"Host-local /Users/ path leaked into {entry['json_file']}")
        rec = json.loads(raw_txt)
        bid = int(rec["block_id"])
        if bid in seen_ids:
            errors.append(f"Duplicate block_id: {bid}")
        seen_ids.add(bid)
        if rec.get("npz_sha256") != entry["npz_sha256"]:
            errors.append(f"Block {bid} internal NPZ SHA mismatch")
        with np.load(np_p) as z:
            for k in REQUIRED_NPZ_KEYS:
                if k not in z or not np.all(np.isfinite(z[k])):
                    errors.append(f"Block {bid} NPZ key {k} missing or non-finite")
        blocks.append(rec)

    blocks.sort(key=lambda r: int(r["block_id"]))
    if sorted(seen_ids) != list(range(1, n_blk + 1)):
        errors.append(f"Block IDs not contiguous 1..{n_blk}: {sorted(seen_ids)}")

    # 5. Exact summary recomputation directly from raw per-block rows
    recomp = None
    if not errors:
        recomp = evaluate_cb009(blocks, det, lean_cur)
        stored_eval = summary.get("evaluation", {})
        if json.dumps(recomp, sort_keys=True) != json.dumps(stored_eval, sort_keys=True):
            errors.append("Recomputed evaluation differs from stored summary.json")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "n_blocks": n_blk,
        "run_mode": manifest.get("run_mode"),
        "git_head": manifest.get("git_head"),
        "git_dirty": manifest.get("git_dirty"),
        "pre_run_bundle_sha256": manifest.get("pre_run_bundle_sha256"),
        "gates": {k: v["pass"] for k, v in (recomp or {}).get("gates", {}).items()},
        "verdicts": (recomp or {}).get("verdicts", {}),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify a CB-009 raw archive.")
    ap.add_argument("archive_dir", type=Path)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()
    res = audit_cb009_archive(args.archive_dir, require_clean_git=args.require_clean_git)
    if res["ok"]:
        print(f"CB009_AUDIT_OK mode={res['run_mode']} n={res['n_blocks']} head={res['git_head'][:12]} dirty={res['git_dirty']}")
        print(f"  gates   : {res['gates']}")
        print(f"  verdicts: {res['verdicts']}")
        return 0
    print("CB009_AUDIT_FAILED:", file=sys.stderr)
    for err in res["errors"]:
        print(f"  - {err}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
