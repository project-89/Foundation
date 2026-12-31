"""CB-008 disjoint 2-block pre-lock rehearsal driver (stages 91..95).
Invokes the exact same `run_cb008_study()` driver and `audit_cb008_archive()` verifier
as the 16-block confirmatory study."""
from __future__ import annotations

import argparse
from pathlib import Path

from su2_study import REHEARSAL_STAGES, run_cb008_study


def main() -> None:
    ap = argparse.ArgumentParser(description="Run CB-008 disjoint 2-block rehearsal.")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--max-workers", type=int, default=8)
    args = ap.parse_args()
    run_cb008_study(
        args.out_dir,
        run_mode="rehearsal",
        n_blocks=2,
        stage_ids=REHEARSAL_STAGES,
        require_clean_git=False,
        max_workers=args.max_workers,
    )


if __name__ == "__main__":
    main()
