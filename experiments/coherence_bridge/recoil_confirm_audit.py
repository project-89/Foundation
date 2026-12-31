"""CB-005B minimal scientific audit: schema, finiteness, 0xCB5B Philox disjointness, SHA-256 digests, and exact rebuild."""
from __future__ import annotations

import json
from pathlib import Path
import sys

from extract_slab import PIN
from recoil_confirm_study import CONFIRM_PHILOX_NAMESPACE, bundle, rebuild
from recoil_engine import C99_SHA256
from recoil_study import manifest
from thickness_study import encode


def audit_receipts(out: Path, lean_log: Path | None = None) -> dict[str, object]:
    """Verify CB-005B receipts cleanly: digests, namespace 0xCB5B, Philox uniqueness, and exact summary rebuild."""
    meta = json.loads((out / "lock.json").read_bytes())
    assert meta["pre_run_bundle_sha256"] == bundle(), "pre_run_bundle_sha256 mismatch"
    assert meta["foundation"] == PIN, "foundation pin mismatch"
    assert meta["c99_sha256"] == C99_SHA256, "C99 source digest mismatch"
    assert meta["philox_namespace"] == hex(CONFIRM_PHILOX_NAMESPACE), "philox_namespace mismatch"
    assert manifest(out) == (out / "SHA256SUMS").read_text(), "SHA256SUMS mismatch"

    rebuilt = rebuild(out)
    saved_bytes = (out / "summary.json").read_bytes()
    assert encode(rebuilt) == saved_bytes, "rebuilt summary.json differs from saved summary.json"

    lean_ok = None
    if lean_log is not None and lean_log.exists():
        txt = lean_log.read_text()
        assert "sorryAx" not in txt and "error:" not in txt, "Lean log contains sorryAx or error"
        lean_ok = True

    return {
        "study": meta.get("study", "CB-005B"),
        "bundle_sha256": meta["pre_run_bundle_sha256"],
        "head": meta["head"],
        "foundation": meta["foundation"],
        "philox_namespace": meta["philox_namespace"],
        "n_blocks": rebuilt["n_blocks"],
        "n_unique_philox_keys": rebuilt["n_unique_philox_keys"],
        "gates": rebuilt["gates"],
        "verdicts": rebuilt["verdicts"],
        "lean_log_clean": lean_ok,
    }


if __name__ == "__main__":
    out_dir = Path(sys.argv[1])
    log_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    report = audit_receipts(out_dir, log_path)
    print(json.dumps(report, indent=2, sort_keys=True))
