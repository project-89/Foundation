"""CB-009 disjoint 2-block rehearsal driver (`0xCB09`, stages 91..95, writes outside confirmatory streams)."""
from __future__ import annotations

import argparse
from pathlib import Path

from ctrl_study import run_cb009_study

REHEARSAL_STAGES = {
    "calib": 91,
    "pillar1_antibowl": 92,
    "pillar2_skyrmion": 93,
    "pillar3_pacing": 94,
    "deterministic": 95,
}


def main() -> int:
    ap = argparse.ArgumentParser(description="Run CB-009 disjoint 2-block rehearsal (stages 91..95).")
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--n-blocks", type=int, default=2)
    args = ap.parse_args()
    run_cb009_study(
        args.out_dir,
        n_blocks=args.n_blocks,
        run_mode="rehearsal",
        stage_ids=REHEARSAL_STAGES,
        allow_dirty=True,
        block_workers=1,
        inner_workers=8,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
