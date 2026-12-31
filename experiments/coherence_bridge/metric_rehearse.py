"""CB-006 disjoint 2-block pre-lock rehearsal on stages 90..95 (never touches confirmatory 1..6)."""
from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from metric_audit import audit_receipts
from metric_study import run_study, verify_receipts

REHEARSAL_STAGES = {
    "calib": 90,
    "bowl": 91,
    "act_near": 92,
    "act_far": 93,
    "ctrl": 94,
    "static_val": 95,
}


def main() -> None:
    with TemporaryDirectory() as td:
        out = Path(td) / "rehearsal-006"
        res = run_study(out, block_ids=[0, 1], stage_ids=REHEARSAL_STAGES, max_workers=8, require_clean=False)
        verify_receipts(out)
        audit = audit_receipts(out)
        chk = res["checks"]
        summ = res["summary"]
        print("=== CB-006 2-BLOCK DISJOINT REHEARSAL ===")
        print("Timings (s):", json.dumps(res["timings_sec"]))
        print("Gates:", json.dumps(chk["gates"], indent=2))
        print("Wins (2 blocks):", json.dumps(summ["wins"], indent=2))
        print("Key metrics (mean across 2 rehearsal blocks):")
        for k, v in summ["metric_stats"].items():
            print(f"  {k:34s}: mean={v['mean']:+.6g}  [min={v['min']:+.6g}, max={v['max']:+.6g}]")
        print("Deterministic controls:")
        print(json.dumps(chk["deterministic_controls"], indent=2))
        print("Static U_CLR validation:")
        print(json.dumps({k: v for k, v in chk["static_uclr_validation"].items() if k != "shells_pred" and k != "shells_live"}, indent=2))
        print("Block ledgers:")
        for bl in chk["block_ledgers"]:
            print(json.dumps(bl))
        print("Audit:", json.dumps(audit))


if __name__ == "__main__":
    main()
