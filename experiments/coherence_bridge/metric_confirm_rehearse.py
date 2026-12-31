"""Disjoint 2-block pre-lock rehearsal for CB-006B using stages 111, 112, 115, 116
(zero contact with CB-006 stages 0..6 / 90..95 or CB-006B live stages 21, 22, 25, 26)."""
from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from metric_confirm_audit import audit_receipts
from metric_confirm_study import REHEARSE_STAGES, run_study, verify_receipts


def main() -> None:
    with TemporaryDirectory() as td:
        out = Path(td) / "rehearse"
        res = run_study(out, block_ids=[0, 1], stage_ids=REHEARSE_STAGES, max_workers=8, require_clean=False)
        verify_receipts(out)
        aud = audit_receipts(out)
        s = res["summary"]
        c = res["checks"]
        print("=== CB-006B 2-BLOCK DISJOINT REHEARSAL ===")
        print("Timings (s):", json.dumps(res["timings_sec"]))
        print("Gates:", json.dumps(c["gates"], indent=2))
        print("Wins (2 blocks):", json.dumps(s["wins"], indent=2))
        print("Setup meta:", json.dumps(c["setup_meta"], indent=2))
        print("Uniform clock control:", json.dumps(c["deterministic_controls"]["uniform_clock_control"], indent=2))
        print("Key metrics (mean across 2 rehearsal blocks):")
        for k, v in s["metric_stats"].items():
            print(f"  {k:30s}: mean={v['mean']:+.6g}  [min={v['min']:+.6g}, max={v['max']:+.6g}]")
        print("Audit:", json.dumps(aud))


if __name__ == "__main__":
    main()
