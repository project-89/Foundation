"""CB-008 shared confirmatory & rehearsal study driver (`0xCB08`).
Both `su2_rehearse.py` (N=2, stages 91..95) and `su2_study.py` (N=16, stages 1..5)
invoke the exact same `run_cb008_study()` driver and `audit_cb008_archive()` verifier."""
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
from spin_controls import (
    D_MASS_BI,
    D_MASS_CUBIC,
    IMPACT_B,
    KX_BI_MASS,
    KX_BI_NULL,
    KX_CUB_MASS,
    KX_CUB_NULL,
    TWIN_BI_MASS,
    TWIN_BI_NULL,
    TWIN_CUB_MASS,
    TWIN_CUB_NULL,
    build_active_spin_sources,
    build_bilayer_flying_packet,
    build_closed_spin_twobody_pairs,
    build_cubic_afm_flying_packet,
    build_scalar_cubic_matched_packet,
)
from spin_engine import compile_spin_engine
from su2_audit import audit_cb008_archive
from su2_controls import (
    ACT_E0,
    L_BOX,
    N_BLOCKS,
    SKY_E4,
    SKY_IMPACT_B,
    SKY_M2,
    SKY_R0,
    build_canonical_skyrmion,
    build_su2_h8_pulse_fields,
    calibrate_su2_block_operating_point,
    prepare_su2_point_star_bowls,
    run_deterministic_controls_008,
    run_su2_closed_recoil_block,
    run_su2_skyrmion_active_and_bending_block,
    run_su2_star_gravity_block,
)
from su2_engine import compile_su2_engine
from su2_ledger import (
    BRIDGE_DIR,
    check_lean_companion,
    compute_code_bundle_sha256,
    git_head_and_dirty,
    save_block_archive,
    write_json_canonical,
    write_manifest,
)
from su2_score import evaluate_cb008

CONFIRMATORY_STAGES = {"calib": 1, "bowl": 2, "active": 3, "pillar4": 4, "ctrl": 5}
REHEARSAL_STAGES = {"calib": 91, "bowl": 92, "active": 93, "pillar4": 94, "ctrl": 95}


def run_cb008_study(
    out_dir: str | Path,
    run_mode: str = "confirmatory",
    n_blocks: int = N_BLOCKS,
    stage_ids: dict[str, int] | None = None,
    require_clean_git: bool = False,
    max_workers: int = 8,
) -> dict[str, Any]:
    t_start = time.perf_counter()
    odir = Path(out_dir)
    odir.mkdir(parents=True, exist_ok=True)
    stages = dict(CONFIRMATORY_STAGES if run_mode == "confirmatory" else REHEARSAL_STAGES)
    if stage_ids is not None:
        stages.update(stage_ids)

    git_head, git_dirty = git_head_and_dirty(BRIDGE_DIR)
    if require_clean_git and git_dirty:
        raise RuntimeError("Refusing confirmatory run on a dirty coherence_bridge working tree!")

    bundle_sha, file_digests = compute_code_bundle_sha256(BRIDGE_DIR)
    lean_info = check_lean_companion(BRIDGE_DIR)

    with TemporaryDirectory() as td:
        td_p = Path(td)
        (td_p / "su2").mkdir(parents=True, exist_ok=True)
        (td_p / "spin").mkdir(parents=True, exist_ok=True)
        (td_p / "metric").mkdir(parents=True, exist_ok=True)
        ulib = compile_su2_engine(td_p / "su2")
        slib = compile_spin_engine(td_p / "spin")
        mlib = compile_engine(td_p / "metric")

        # Build shared deterministic initial packets & canonical flat-space Skyrmion once
        t_prep0 = time.perf_counter()
        sky_ref = build_canonical_skyrmion(ulib, L=L_BOX, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0)
        spin_srcs = build_active_spin_sources(L_BOX, E0=ACT_E0)
        twobody_pairs = build_closed_spin_twobody_pairs(L_BOX)
        pulses = build_su2_h8_pulse_fields(L_BOX, Dz=D_MASS_BI)

        pkts_star = {
            "bi_null": build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=IMPACT_B),
            "bi_mass": build_bilayer_flying_packet(KX_BI_MASS, D_MASS_BI, TWIN_BI_MASS[0], b=IMPACT_B),
            "cub_null": build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0], b=IMPACT_B),
            "cub_mass": build_cubic_afm_flying_packet(KX_CUB_MASS, D_MASS_CUBIC, TWIN_CUB_MASS[0], b=IMPACT_B),
            "minkg_null": build_scalar_cubic_matched_packet(KX_CUB_NULL, TWIN_CUB_NULL[0], b=IMPACT_B),
        }
        pkts_sky = {
            "bi_null": build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=SKY_IMPACT_B),
            "bi_mass": build_bilayer_flying_packet(KX_BI_MASS, D_MASS_BI, TWIN_BI_MASS[0], b=SKY_IMPACT_B),
            "cub_null": build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0], b=SKY_IMPACT_B),
            "minkg_null": build_scalar_cubic_matched_packet(KX_CUB_NULL, TWIN_CUB_NULL[0], b=SKY_IMPACT_B),
        }
        t_prep = time.perf_counter() - t_prep0

        workers = max(1, min(int(max_workers), int(n_blocks)))
        sub_w = max(1, int(max_workers) // workers)

        def _run_one_block(bid: int) -> tuple[int, dict[str, Any], dict[str, str], dict[str, Any], float]:
            tb0 = time.perf_counter()
            calib = calibrate_su2_block_operating_point(ulib, bid, stage_id=stages["calib"], L=L_BOX)
            star_bowls = prepare_su2_point_star_bowls(ulib, mlib, calib, bid, stage_id=stages["bowl"], L=L_BOX)
            star_grav = run_su2_star_gravity_block(slib, mlib, calib, star_bowls, pkts_star, sub_workers=sub_w)
            sky_blk = run_su2_skyrmion_active_and_bending_block(
                ulib, slib, mlib, calib, sky_ref, spin_srcs, pkts_sky, bid, stage_id=stages["active"], L=L_BOX, sub_workers=sub_w,
            )
            p4 = run_su2_closed_recoil_block(ulib, calib, twobody_pairs, pulses, bid, stage_id=stages["pillar4"])
            hashes = save_block_archive(odir, bid, calib, star_bowls, star_grav, sky_blk, p4)
            rec = json.loads((odir / hashes["json_file"]).read_text(encoding="utf-8"))
            ref_objs = {}
            if bid == 1:
                ref_objs = {
                    "calib": calib,
                    "star_near": star_bowls["near"],
                    "sky_arrays": sky_blk["sky_bowl_arrays"],
                }
            return bid, rec, hashes, ref_objs, time.perf_counter() - tb0

        block_results: dict[int, tuple[dict[str, Any], dict[str, str], float]] = {}
        ref_b1: dict[str, Any] = {}
        t_blk0 = time.perf_counter()
        with ThreadPoolExecutor(max_workers=workers) as ex:
            for bid, rec, hashes, ref_objs, dt_b in ex.map(_run_one_block, range(1, n_blocks + 1)):
                block_results[bid] = (rec, hashes, dt_b)
                if bid == 1:
                    ref_b1 = ref_objs
                print(
                    f"[CB-008 {run_mode}] block {bid:02d}/{n_blocks:02d} done ({dt_b:.1f}s) | "
                    f"amp={rec['star_bowls']['amp_near_over_far']:.3f}x "
                    f"star_LF={rec['star_gravity']['liv_over_frz']:.3f}x "
                    f"rad/sky={rec['skyrmion_block']['active']['rad_over_sky']:.3f}x "
                    f"sky_LF={rec['skyrmion_block']['bending_b7']['liv_over_frz']:.3f}x "
                    f"H7_gain={rec['pillar4']['h7_equal_comp']['closure_gain']:.0f}x",
                    flush=True,
                )
        t_blocks = time.perf_counter() - t_blk0

        blocks_sorted = [block_results[b][0] for b in range(1, n_blocks + 1)]
        hashes_sorted = [block_results[b][1] for b in range(1, n_blocks + 1)]

        # Deterministic integrity controls (Stage 5 / 95)
        t_det0 = time.perf_counter()
        det = run_deterministic_controls_008(
            ulib, slib, mlib,
            ref_b1["calib"], ref_b1["star_near"], ref_b1["sky_arrays"],
            sky_ref, spin_srcs, twobody_pairs, stage_id=stages["ctrl"], max_workers=max_workers,
        )
        t_det = time.perf_counter() - t_det0
        det_sha = write_json_canonical(odir / "deterministic.json", det)

        evaluation = evaluate_cb008(blocks_sorted, det, lean_info)
        summary = {
            "experiment": "CB-008",
            "run_mode": run_mode,
            "n_blocks": int(n_blocks),
            "evaluation": evaluation,
        }
        summary_sha = write_json_canonical(odir / "summary.json", summary)
        write_manifest(
            odir, run_mode, n_blocks, stages, git_head, git_dirty,
            bundle_sha, file_digests, lean_info, hashes_sorted, det_sha, summary_sha,
        )

    timings = {
        "prep_s": float(t_prep),
        "blocks_wall_s": float(t_blocks),
        "per_block_s": {f"block_{b:02d}": float(block_results[b][2]) for b in range(1, n_blocks + 1)},
        "deterministic_s": float(t_det),
        "total_wall_s": float(time.perf_counter() - t_start),
    }
    write_json_canonical(odir / "timings.json", timings)

    audit = audit_cb008_archive(odir, require_clean_git=require_clean_git)
    if not audit["ok"]:
        raise RuntimeError(f"CB-008 internal archive audit FAILED: {audit}")

    print(
        f"CB008_DONE mode={run_mode} n_blocks={n_blocks} all_gates={evaluation['all_gates']} "
        f"all_verdicts={evaluation['all_verdicts_pass']} all_secondary={evaluation['all_secondary_pass']} "
        f"wall={timings['total_wall_s']:.1f}s",
        flush=True,
    )
    return {"summary": summary, "audit": audit, "timings": timings}


def main() -> None:
    ap = argparse.ArgumentParser(description="Run locked N=16 CB-008 confirmatory study on a clean Git tree.")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--max-workers", type=int, default=8)
    ap.add_argument("--allow-dirty", action="store_true", help="Non-confirmatory debug opt-out only.")
    args = ap.parse_args()
    run_cb008_study(
        args.out_dir,
        run_mode="confirmatory",
        n_blocks=N_BLOCKS,
        stage_ids=CONFIRMATORY_STAGES,
        require_clean_git=(not args.allow_dirty),
        max_workers=args.max_workers,
    )


if __name__ == "__main__":
    main()
