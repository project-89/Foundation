"""CB-009 locked confirmatory 16-block driver (`0xCB09`, stages 1..5, clean-Git enforced by default)."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

from ctrl_audit import audit_cb009_archive
from ctrl_controls import (
    build_cb09_control_profiles,
    calibrate_cb09_block_operating_point,
    run_cb09_deterministic_checks,
    run_pillar1_antibowl_block,
    run_pillar2_skyrmion_control_block,
    run_pillar3_live_pacing_block,
)
from ctrl_engine import compile_ctrl_engine
from ctrl_ledger import BRIDGE_DIR, capture_pre_run_provenance, save_block_archive, write_study_archive
from ctrl_score import evaluate_cb009
from metric_engine import compile_engine
from spin_engine import compile_spin_engine

CONFIRMATORY_STAGES = {
    "calib": 1,
    "pillar1_antibowl": 2,
    "pillar2_skyrmion": 3,
    "pillar3_pacing": 4,
    "deterministic": 5,
}


def run_cb009_study(
    out_dir: str | Path,
    n_blocks: int = 16,
    run_mode: str = "confirmatory",
    stage_ids: dict[str, int] | None = None,
    allow_dirty: bool = False,
    block_workers: int = 8,
    inner_workers: int = 1,
) -> dict[str, Any]:
    out_p = Path(out_dir)
    stages = dict(stage_ids or CONFIRMATORY_STAGES)
    pre_prov = capture_pre_run_provenance(BRIDGE_DIR)
    head, dirty = pre_prov["git_head"], pre_prov["git_dirty"]
    if (not allow_dirty) and dirty:
        raise RuntimeError("Refusing confirmatory run on a dirty coherence_bridge tree; commit lock first or pass --allow-dirty.")
    lean_info = pre_prov["lean_companion"]
    if not lean_info["ok"]:
        raise RuntimeError(f"Lean companion verification failed: {lean_info}")

    t_all = time.perf_counter()
    timings: dict[str, Any] = {"blocks": []}
    with TemporaryDirectory() as td:
        tdp = Path(td)
        (tdp / "ctrl").mkdir(); (tdp / "spin").mkdir(); (tdp / "metric").mkdir()
        t_cmp = time.perf_counter()
        clib = compile_ctrl_engine(tdp / "ctrl")
        slib = compile_spin_engine(tdp / "spin")
        mlib = compile_engine(tdp / "metric")
        timings["compile_s"] = round(time.perf_counter() - t_cmp, 3)

        t_det = time.perf_counter()
        det, sky = run_cb09_deterministic_checks(clib, stage_det=stages["deterministic"])
        profs = build_cb09_control_profiles()
        timings["deterministic_s"] = round(time.perf_counter() - t_det, 3)
        print(
            f"[CB-009 {run_mode}] head={head[:12]} dirty={dirty} bw={block_workers} iw={inner_workers} | "
            f"det={timings['deterministic_s']:.1f}s B={det['skyrmion_canonical']['B_num']:.5f} "
            f"bessel_err={det['bessel_max_R_err']:.2e}",
            flush=True,
        )

        def _run_one_block(bid: int) -> tuple[dict[str, Any], dict[str, str], dict[str, Any]]:
            tb = time.perf_counter()
            t1 = time.perf_counter()
            calib = calibrate_cb09_block_operating_point(clib, bid, stage_id=stages["calib"], max_workers=inner_workers)
            dt1 = time.perf_counter() - t1

            t2 = time.perf_counter()
            p1_rec, p1_arr = run_pillar1_antibowl_block(
                clib, slib, mlib, calib, profs, bid, stage_id=stages["pillar1_antibowl"], max_workers=inner_workers,
            )
            dt2 = time.perf_counter() - t2

            t3 = time.perf_counter()
            p2_rec, p2_arr = run_pillar2_skyrmion_control_block(
                clib, slib, mlib, calib, sky, profs, bid, stage_id=stages["pillar2_skyrmion"], max_workers=inner_workers,
            )
            dt3 = time.perf_counter() - t3

            t4 = time.perf_counter()
            p3_rec = run_pillar3_live_pacing_block(
                clib, calib, profs, bid, stage_id=stages["pillar3_pacing"], max_workers=inner_workers,
            )
            dt4 = time.perf_counter() - t4

            rec, entry = save_block_archive(out_p, bid, calib, p1_rec, p1_arr, p2_rec, p2_arr, p3_rec)
            dt_tot = time.perf_counter() - tb
            trow = {
                "block_id": bid, "calib_s": round(dt1, 2), "p1_s": round(dt2, 2),
                "p2_s": round(dt3, 2), "p3_s": round(dt4, 2), "total_s": round(dt_tot, 2),
            }
            def _fmt(val: Any, spec: str) -> str:
                return "NA" if val is None else format(val, spec)

            print(
                f"  block {bid:02d}/{n_blocks:02d} ({dt_tot:.1f}s) | "
                f"P1: amp={_fmt(p1_rec['amp_near_over_far'], '.2f')}x L/F={_fmt(p1_rec['bending_ext6']['bi_outward_ratio'], '.2f')}x c={p1_rec['constitutive_clock_rod']['c_local_32']:.5f} | "
                f"P2: cloak={100*p2_rec['b7_primary']['cloak_suppression_frac']:.1f}% over={_fmt(p2_rec['b7_primary']['overcool_ratio'], '+.2f')}x "
                f"exc_sh={100*p2_rec['b7_primary']['excess_suppression_frac']:.1f}% exc_dK={p2_rec['monopole_taper_independent']['excess_over_sky_ratio']:.2f}x "
                f"dipLF={_fmt(p2_rec['dipole_steerer']['plus_L_over_F'], '.2f')}x | "
                f"P3: L2/B={p3_rec['comparisons']['paced_L2_over_best_burst']:.2f}x tr/B={p3_rec['comparisons']['paced_transit_L2_over_best_burst']:.2f}x "
                f"L1/e={p3_rec['comparisons']['paced_L1_over_burst_early']:.2f}x L1/l={p3_rec['comparisons']['paced_L1_over_burst_launch']:.2f}x",
                flush=True,
            )
            return rec, entry, trow

        with ThreadPoolExecutor(max_workers=min(block_workers, n_blocks)) as bex:
            done = list(bex.map(_run_one_block, range(1, n_blocks + 1)))

        done.sort(key=lambda item: int(item[0]["block_id"]))
        blocks = [d[0] for d in done]
        block_entries = [d[1] for d in done]
        timings["blocks"] = [d[2] for d in done]

    timings["total_s"] = round(time.perf_counter() - t_all, 3)
    evaluation = evaluate_cb009(blocks, det, lean_info)
    manifest = write_study_archive(
        out_p, run_mode, stages, n_blocks, det, block_entries, evaluation, timings,
        base_dir=BRIDGE_DIR, pre_run_provenance=pre_prov,
    )
    audit = audit_cb009_archive(out_p, require_clean_git=(not allow_dirty), base_dir=BRIDGE_DIR)
    if not audit["ok"]:
        raise RuntimeError(f"Post-run self-audit FAILED: {audit['errors']}")
    print(f"[CB-009 {run_mode}] DONE in {timings['total_s']:.1f}s | gates={audit['gates']} | verdicts={audit['verdicts']}", flush=True)
    return {"manifest": manifest, "evaluation": evaluation, "audit": audit}


def main() -> int:
    ap = argparse.ArgumentParser(description="Run CB-009 locked confirmatory 16-block study.")
    ap.add_argument("--out-dir", type=Path, default=BRIDGE_DIR / "receipts" / "cb-009")
    ap.add_argument("--n-blocks", type=int, default=16)
    ap.add_argument("--block-workers", type=int, default=8)
    ap.add_argument("--inner-workers", type=int, default=1)
    ap.add_argument("--allow-dirty", action="store_true")
    args = ap.parse_args()
    run_cb009_study(
        args.out_dir,
        n_blocks=args.n_blocks,
        run_mode="confirmatory",
        allow_dirty=args.allow_dirty,
        block_workers=args.block_workers,
        inner_workers=args.inner_workers,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
