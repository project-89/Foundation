"""CB-007 live confirmatory driver (16 independent 0xCB07 living blocks, stages 1..5).

Run from a clean detached worktree of the locked pre-run Git commit:
  python3 experiments/physics/coherence_bridge/spin_study.py --out-dir <DIR> --require-clean-git
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

from metric_engine import compile_engine
from spin_audit import audit_cb007_archive
from spin_controls import (
    DT_BI,
    DT_CUB,
    D_MASS_BI,
    D_MASS_CUBIC,
    KX_BI_MASS,
    KX_BI_NULL,
    KX_CUB_MASS,
    KX_CUB_NULL,
    N_BLOCKS,
    TWIN_BI_MASS,
    TWIN_BI_NULL,
    TWIN_CUB_MASS,
    TWIN_CUB_NULL,
    _build_bath_pulse_fields,
    build_active_spin_sources,
    build_bilayer_flying_packet,
    build_closed_spin_twobody_pairs,
    build_cubic_afm_flying_packet,
    build_scalar_4arm_packet,
    build_scalar_cubic_matched_packet,
    calibrate_cb07_block_operating_point,
    prepare_cb07_living_bowl,
    run_active_tolman_block,
    run_deterministic_controls_007,
    run_flying_and_conformal_block,
    run_g3_uniform_dispersion_suite,
    run_pillar3_block,
    run_ruler_and_clock_block,
    run_v2a_wall_suite,
    run_v2b_skyrmion_suite,
)
from spin_engine import check_spin_primitives, compile_spin_engine
from spin_ledger import (
    BRIDGE_DIR,
    build_manifest,
    check_lean_companion,
    git_head_and_dirty,
    save_block_archive,
    write_json_canonical,
)
from spin_score import evaluate_gates, evaluate_hypotheses_and_verdicts

CONFIRMATORY_STAGES = {"calib": 1, "bowl": 2, "active": 3, "pillar3": 4, "ctrl": 5}


def run_cb007_study(
    out_dir: Path,
    n_blocks: int = N_BLOCKS,
    stages: dict[str, int] | None = None,
    run_mode: str = "confirmatory",
    max_workers: int = 8,
    require_clean_git: bool = False,
) -> dict[str, Any]:
    """Execute complete CB-007 study (shared identically by rehearsal & live confirmatory runs)."""
    t_start = time.perf_counter()
    st_map = dict(CONFIRMATORY_STAGES if stages is None else stages)
    head, dirty = git_head_and_dirty(BRIDGE_DIR)
    if require_clean_git and dirty:
        raise RuntimeError(f"Refusing confirmatory run on dirty coherence_bridge tree (HEAD={head})")

    out_dir.mkdir(parents=True, exist_ok=True)
    timings: dict[str, float] = {}

    with TemporaryDirectory(prefix="cb007_build_") as td:
        t0 = time.perf_counter()
        (Path(td) / "metric").mkdir(parents=True, exist_ok=True)
        slib = compile_spin_engine(Path(td) / "spin")
        mlib = compile_engine(Path(td) / "metric")
        timings["compile_s"] = time.perf_counter() - t0

        # Build shared deterministic packet & source fixtures
        t0 = time.perf_counter()
        pkts = {
            "bi_null": build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0]),
            "bi_mass": build_bilayer_flying_packet(KX_BI_MASS, D_MASS_BI, TWIN_BI_MASS[0]),
            "cub_null": build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0]),
            "cub_mass": build_cubic_afm_flying_packet(KX_CUB_MASS, D_MASS_CUBIC, TWIN_CUB_MASS[0]),
            "scalar_4arm": build_scalar_4arm_packet(KX_BI_NULL, TWIN_BI_NULL[0]),
            "scalar_cubic_matched": build_scalar_cubic_matched_packet(KX_CUB_NULL, TWIN_CUB_NULL[0]),
        }
        act_sources = build_active_spin_sources()
        tb_pairs = build_closed_spin_twobody_pairs()
        bath_pulses = _build_bath_pulse_fields()
        timings["build_fixtures_s"] = time.perf_counter() - t0

        # Run independent blocks + deterministic suites (G1, G3, V2a, V2b) in parallel
        block_results: list[dict[str, Any] | None] = [None] * n_blocks
        block_hashes: dict[str, str] = {}
        block0_raw: dict[str, Any] = {}

        def _run_block(bid: int) -> tuple[int, dict[str, Any], dict[str, str], dict[str, Any] | None]:
            tb0 = time.perf_counter()
            calib = calibrate_cb07_block_operating_point(mlib, bid, stage_id=st_map["calib"])
            bowl = prepare_cb07_living_bowl(mlib, calib, stage_id=st_map["bowl"])
            fly_conf = run_flying_and_conformal_block(slib, mlib, calib, bowl, pkts)
            ruler_clk = run_ruler_and_clock_block(slib, mlib, calib, bowl)
            active = run_active_tolman_block(slib, calib, act_sources, stage_id=st_map["active"])
            pillar3 = run_pillar3_block(slib, calib, tb_pairs, bath_pulses, stage_id=st_map["pillar3"])
            bhashes = save_block_archive(out_dir, bid, calib, bowl, fly_conf, ruler_clk, active, pillar3)
            rec = json.loads((out_dir / "blocks" / f"block_{bid:02d}.json").read_text(encoding="utf-8"))
            timings[f"block_{bid:02d}_s"] = time.perf_counter() - tb0
            raw0 = {"calib": calib, "bowl": bowl} if bid == 0 else None
            return bid, rec, bhashes, raw0

        t_par = time.perf_counter()
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            f_prim = pool.submit(check_spin_primitives, slib)
            f_g3 = pool.submit(run_g3_uniform_dispersion_suite, slib)
            f_v2a = pool.submit(run_v2a_wall_suite, slib)
            f_v2b = pool.submit(run_v2b_skyrmion_suite, slib)
            f_blocks = [pool.submit(_run_block, bid) for bid in range(n_blocks)]

            primitives = f_prim.result()
            g3_disp = f_g3.result()
            v2a_wall = f_v2a.result()
            v2b_skyrmion = f_v2b.result()
            for fb in f_blocks:
                bid, rec, bhashes, raw0 = fb.result()
                block_results[bid] = rec
                block_hashes.update(bhashes)
                if raw0 is not None:
                    block0_raw = raw0
        timings["parallel_blocks_and_det_s"] = time.perf_counter() - t_par

        blocks = [b for b in block_results if b is not None]
        assert len(blocks) == n_blocks

        # Deterministic integrity controls anchored on block 0 (G2 U_CLR, G4 half-E0, G5 live CLR, G8, G9)
        t_ctrl = time.perf_counter()
        ctrl = run_deterministic_controls_007(
            slib, mlib, block0_raw["calib"], block0_raw["bowl"],
            pkts, tb_pairs, stage_ctrl=st_map["ctrl"], h7_eq0=blocks[0]["pillar3"]["h7_eq"],
        )
        timings["controls_s"] = time.perf_counter() - t_ctrl

        lean_info = check_lean_companion(BRIDGE_DIR)
        det_obj = {
            "primitives": primitives,
            "lean_info": lean_info,
            "g3_disp": g3_disp,
            "v2a_wall": v2a_wall,
            "v2b_skyrmion": v2b_skyrmion,
            "controls": ctrl,
            "packet_specs": {
                k: {kk: vv for kk, vv in v.items() if isinstance(vv, (int, float, str))}
                for k, v in pkts.items()
            },
            "integrator_dt": {"bilayer": DT_BI, "cubic_afm": DT_CUB},
        }
        gates_res = evaluate_gates(primitives, lean_info, g3_disp, v2a_wall, v2b_skyrmion, ctrl, blocks)
        eval_res = evaluate_hypotheses_and_verdicts(blocks, gates_res, v2a_wall, v2b_skyrmion)
        summary_obj = {
            "experiment": "CB-007",
            "run_mode": run_mode,
            "n_blocks": n_blocks,
            "gates": gates_res,
            "evaluation": eval_res,
        }

        art_hashes = dict(block_hashes)
        art_hashes["deterministic.json"] = write_json_canonical(out_dir / "deterministic.json", det_obj)
        art_hashes["summary.json"] = write_json_canonical(out_dir / "summary.json", summary_obj)
        manifest_obj = build_manifest(run_mode, n_blocks, st_map, art_hashes, base_dir=BRIDGE_DIR)
        write_json_canonical(out_dir / "manifest.json", manifest_obj)

        timings["total_s"] = time.perf_counter() - t_start
        # Non-manifest timing file (excluded from bit-exact replay diff)
        write_json_canonical(out_dir / "timings.json", timings)

    audit_res = audit_cb007_archive(out_dir, expect_clean_git=require_clean_git)
    if not audit_res["ok"]:
        raise RuntimeError(f"CB-007 post-run self-audit FAILED: {audit_res['errors']}")
    return {"summary": summary_obj, "audit": audit_res, "timings": timings}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run CB-007 live confirmatory study")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--n-blocks", type=int, default=N_BLOCKS)
    ap.add_argument("--max-workers", type=int, default=8)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args(argv)
    res = run_cb007_study(
        args.out_dir,
        n_blocks=args.n_blocks,
        stages=CONFIRMATORY_STAGES,
        run_mode="confirmatory",
        max_workers=args.max_workers,
        require_clean_git=args.require_clean_git,
    )
    print(json.dumps({"audit": res["audit"], "total_s": round(res["timings"]["total_s"], 2)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
