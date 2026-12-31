"""CB-007 disjoint 2-block pre-lock rehearsal (stages 91..95, zero contact with confirmatory 1..5).

Invokes the exact same `run_cb007_study` pipeline and `audit_cb007_archive` verifier as the live run.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from spin_study import run_cb007_study

REHEARSAL_STAGES = {"calib": 91, "bowl": 92, "active": 93, "pillar3": 94, "ctrl": 95}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run disjoint 2-block CB-007 rehearsal (stages 91..95)")
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--max-workers", type=int, default=6)
    args = ap.parse_args(argv)
    if args.out_dir is None:
        with TemporaryDirectory(prefix="cb007_rehearsal_") as td:
            res = run_cb007_study(
                Path(td),
                n_blocks=2,
                stages=REHEARSAL_STAGES,
                run_mode="rehearsal",
                max_workers=args.max_workers,
                require_clean_git=False,
            )
            print(json.dumps({
                "audit": res["audit"],
                "gates": res["summary"]["gates"],
                "summaries": res["summary"]["evaluation"]["summaries"],
                "sec_ok": {k: v["secondary_ok"] for k, v in res["summary"]["evaluation"]["hypotheses"].items()},
                "timings": {k: round(v, 2) for k, v in res["timings"].items()},
            }, indent=2))
    else:
        res = run_cb007_study(
            args.out_dir,
            n_blocks=2,
            stages=REHEARSAL_STAGES,
            run_mode="rehearsal",
            max_workers=args.max_workers,
            require_clean_git=False,
        )
        print(json.dumps({
            "out_dir": str(args.out_dir),
            "audit": res["audit"],
            "gates": {k: v["pass"] for k, v in res["summary"]["gates"]["gates"].items()},
            "sec_ok": {k: v["secondary_ok"] for k, v in res["summary"]["evaluation"]["hypotheses"].items()},
            "timings": {k: round(v, 2) for k, v in res["timings"].items()},
        }, indent=2))
    assert res["summary"]["gates"]["all_pass"], "Rehearsal gates FAILED!"
    assert all(v["secondary_ok"] for v in res["summary"]["evaluation"]["hypotheses"].values()), "Rehearsal secondary checks FAILED!"
    print("CB007_REHEARSAL_ALL_GATES_AND_SECONDARY_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
