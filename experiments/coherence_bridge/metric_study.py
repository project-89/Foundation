"""CB-006: Emergent spatial curvature (gamma), constitutive living site inertia,
independent physical Yukawa-screening ruler, Tolman-like active coupling, and
autonomous closed 3-flow symplectic momentum closure."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

import mpmath
import numpy as np
import scipy

from extract_slab import PIN
from metric_calib import (
    L_BOX,
    N_BLOCKS,
    T_FAR,
    T_HI,
    T_LO,
    T_NEAR,
    calibrate_all_blocks,
    validate_uclr_weak_static_source,
)
from metric_controls import (
    build_active_sources,
    build_bound_clock_eigenvector,
    build_closed_twobody_pairs,
    build_flat_flying_baselines,
    build_resting_freefall_packets,
    calibrate_flying_species,
    generate_living_bowl_block,
    run_active_tolman_block,
    run_clocks_block,
    run_closed_recoil_block,
    run_deterministic_controls,
    run_flying_block,
    run_freefall_block,
    run_physical_ruler_block,
)
from metric_engine import (
    C99_SHA256,
    PHILOX_NAMESPACE,
    check_engine_primitives,
    compile_engine,
)
from metric_ledger import check_block_ledger
from metric_score import SCOPE_LABELS, compute_block_metrics, summarize_study
from thickness_study import encode

HERE = Path(__file__).resolve().parent
BUNDLE = (
    "SpatialMetric.lean",
    "metric_engine.py",
    "metric_calib.py",
    "metric_controls.py",
    "metric_ledger.py",
    "metric_score.py",
    "metric_audit.py",
    "metric_rehearse.py",
    "metric_study.py",
    "cb-006.md",
    "review-006.md",
)


def bundle() -> str:
    return sha256(b"".join(f.encode() + b"\0" + (HERE / f).read_bytes() + b"\0" for f in BUNDLE)).hexdigest()


def manifest(out: Path) -> str:
    """SHA-256 manifest covering lock, checks, summary, and all raw block JSON/NPZ files."""
    files = (
        ["lock.json", "checks.json", "summary.json"]
        + sorted(p.name for p in out.glob("block-*.json"))
        + sorted(p.name for p in out.glob("block-*.npz"))
    )
    return "".join(sha256((out / f).read_bytes()).hexdigest() + "  " + f + "\n" for f in files)


def evaluate_gates(
    prim: dict[str, float],
    setup_meta: dict[str, Any],
    static_val: dict[str, Any],
    det: dict[str, Any],
    block_ledgers: list[dict[str, Any]],
) -> dict[str, bool]:
    """Single shared production evaluator for all 9 pre-admission integrity gates G1-G9."""
    fc = det["flying_controls"]
    rc = det["ruler_box_conv"]
    aa = det["active_ablation"]
    y4 = det["yoshida4_integrity"]
    ka = det["kinetic_aliasing_positive_control"]

    return {
        "G1_engine_and_primitives": bool(
            prim["max_bessel_err"] < 1e-13
            and prim["max_uloc_err"] < 1e-13
            and prim["slice_detailed_balance_err"] < 5e-3
            and prim["embedding_adjoint_rel_err"] < 1e-13
            and prim["uclr_grad_rel_err"] < 1e-9
            and prim["spectral_D_fft_parity_err"] < 1e-13
            and prim["dual_kinetic_grad_rel_err"] < 1e-8
            and prim["tangent_dual_lin_fd_rel_err"] < 1e-7
            and prim["tangent_lapse_lin_fd_rel_err"] < 1e-7
            and prim["tangent_dual_nl_fd_rel_err"] < 1e-7
            and prim["tangent_lapse_nl_fd_rel_err"] < 1e-7
            and prim["dual_poynting_continuity_rel_err"] < 1e-13
        ),
        "G2_living_fixed_points_and_stability": bool(
            all(b["all_finite"] for b in block_ledgers)
            and all(b["fp_ok"] for b in block_ledgers)
            and all(not b["any_collapse_lt_1p25"] for b in block_ledgers)
            and not static_val["any_collapse_lt_1p25"]
            and all(b["bowl_site_mean_err"] < 1e-12 for b in block_ledgers)
            and all(b["bowl_stationarity_mis"] < 0.25 for b in block_ledgers)
        ),
        "G3_calibration_and_helicity": bool(
            all(b["val_iso_rel_rms"] < 0.10 for b in block_ledgers)
            and all(b["val_aniso_rel_rms"] < 0.10 for b in block_ledgers)
            and all(b["m_0"] > 0.005 for b in block_ledgers)
            and all(b["max_helicity_isotropy_err"] < 0.03 for b in block_ledgers)
            and static_val["core_rel_err"] < 0.15
            and static_val["shell_1_rel_err"] < 0.15
        ),
        "G4_active_euler_and_jump_work": bool(
            setup_meta["active_launch_norm_err"] < 1e-12
            and all(b["max_active_euler_err"] < 1e-12 for b in block_ledgers)
            and all(b["max_active_jump_err"] < 1e-12 for b in block_ledgers)
            and all(b["max_active_stationarity_mis"] < 0.25 for b in block_ledgers)
        ),
        "G5_flying_probe_controls": bool(
            all(b["max_fly_H_drift"] < 1e-4 for b in block_ledgers)
            and all(b["max_fly_Hmod_drift"] < 1e-7 for b in block_ledgers)
            and all(0.985 <= b["min_fly_flux"] and b["max_fly_flux"] <= 1.015 for b in block_ledgers)
            and fc["anti_bowl_null_err"] < 0.03
            and fc["anti_bowl_heavy_err"] < 0.03
            and fc["dt_half_heavy_daP_err"] < 0.03
            and fc["dt_half_heavy_signs_ok"]
            and fc["ext_window_heavy_signs_ok"]
            and fc["live_passage"]["null"]["jump_err_max"] < 1e-12
            and fc["live_passage"]["mass_heavy"]["jump_err_max"] < 1e-12
            and fc["live_passage"]["null"]["W_abs"] > 0.0
            and fc["live_passage"]["mass_heavy"]["W_abs"] > 0.0
            and fc["live_passage"]["null"]["min_K_live"] > 1.25
            and fc["live_passage"]["mass_heavy"]["min_K_live"] > 1.25
        ),
        "G6_clock_and_ruler_controls": bool(
            all(b["max_clock_rayleigh_err"] < 0.03 for b in block_ledgers)
            and all(b["max_ruler_cg_res"] < 1e-12 for b in block_ledgers)
            and abs(rc["L32_dual_ruler_slope"] - setup_meta["block0_L24_ruler_slope"]) < 1e-3
        ),
        "G7_active_ablation_and_scaling": bool(
            aa["fb_on_dK_total"] > 0.0
            and abs(aa["fb_off_dK_total"]) < 0.15 * aa["fb_on_dK_total"]
            and 1.75 <= aa["amp_scaling_1x_over_0p5x"] <= 2.25
        ),
        "G8_closed_yoshida4_integrity": bool(
            setup_meta["twobody_launch_norm_err"] < 1e-12
            and setup_meta["twobody_overlap_eq"] < 1e-3
            and setup_meta["twobody_overlap_mix"] < 1e-3
            and all(b["max_y4_rel_dH"] < 1e-6 for b in block_ledgers)
            and y4["order4_improvement"] > 10.0
            and y4["time_reversal_err"] < 1e-10
            and y4["reflection_parity_err"] < 1e-8
        ),
        "G9_kinetic_and_potential_momentum_closure": bool(
            all(b["max_stage_momentum_res_err"] < 1e-12 for b in block_ledgers)
            and all(b["max_nyq_occ"] < 1e-6 for b in block_ledgers)
            and all(b["max_q_hi_occ"] < 5e-3 for b in block_ledgers)
            and all(b["max_p_hi_occ"] < 5e-3 for b in block_ledgers)
            and all(b["max_dK_hi_occ"] < 0.05 for b in block_ledgers)
            and all(b["max_Pi_hi_occ"] < 0.05 for b in block_ledgers)
            and ka["abs_RB"] > 1e-6
            and ka["exact_residual_err"] < 1e-12
            and ka["occ_p_hi"] > 0.50
        ),
    }


def _git_head() -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip()


def run_study(
    out_dir: Path,
    block_ids: list[int] | None = None,
    stage_ids: dict[str, int] | None = None,
    max_workers: int = 8,
    require_clean: bool = True,
) -> dict[str, Any]:
    """Execute full CB-006 confirmatory run (or disjoint rehearsal when block_ids/stage_ids supplied)."""
    if require_clean:
        dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=HERE, text=True).strip()
        if dirty:
            raise RuntimeError(f"Refusing confirmatory run on dirty Git working tree:\n{dirty}")

    bids = block_ids if block_ids is not None else list(range(N_BLOCKS))
    st = stage_ids or {"calib": 1, "bowl": 2, "act_near": 3, "act_far": 4, "ctrl": 5, "static_val": 6}
    out_dir.mkdir(parents=True, exist_ok=True)
    t_start = time.time()

    with TemporaryDirectory() as td:
        lib = compile_engine(td)

        # Stage 0: Deterministic primitives
        t0 = time.time()
        prim = check_engine_primitives(lib)
        t_prim = time.time() - t0

        # Pre-build shared deterministic species, flat baselines, clocks, active sources, and two-body pairs
        species = calibrate_flying_species()
        packets, flats = build_flat_flying_baselines(lib, species)
        ff_packets = build_resting_freefall_packets()
        clk_meta = build_bound_clock_eigenvector()
        sources = build_active_sources(clk_meta, L=L_BOX)
        tb_pairs = build_closed_twobody_pairs(L=L_BOX)
        t_setup = time.time() - t0 - t_prim

        # Stage 1: Disjoint per-block 3D XY calibration + helicity modulus + 3x3 susceptibility
        t1 = time.time()
        calibs = calibrate_all_blocks(lib, bids, stage_id=st["calib"], max_workers=max_workers)
        t_calib = time.time() - t1

        # Stage 2: Disjoint per-block collapse-free t_near=1.04 living bowls
        t2 = time.time()
        with ThreadPoolExecutor(max_workers=min(max_workers, len(bids))) as pool:
            bowls = list(pool.map(
                lambda pair: generate_living_bowl_block(lib, pair[1]["near"], pair[0], stage_id=st["bowl"]),
                zip(bids, calibs),
            ))
        t_bowls = time.time() - t2

        # Stage 3: Per-block physical pillars (flying probes, freefall, clocks, physical ruler, active Tolman, closed Yoshida-4)
        t3 = time.time()
        def _run_block(idx: int) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
            b_id = bids[idx]
            cal = calibs[idx]
            bw = bowls[idx]
            fly = run_flying_block(lib, bw, species, packets, flats)
            ff = run_freefall_block(lib, bw, ff_packets)
            clk = run_clocks_block(lib, bw, clk_meta)
            rul = run_physical_ruler_block(lib, cal, bw, L=L_BOX)
            act = run_active_tolman_block(lib, cal, sources, b_id, stage_near=st["act_near"], stage_far=st["act_far"])
            cl = run_closed_recoil_block(lib, cal, tb_pairs)

            bowl_meta = {k: v for k, v in bw.items() if k not in ("K_raw", "K_sym", "K_sc_phys", "K_final")}
            raw_block = {
                "block": int(b_id),
                "calib": cal,
                "bowl_meta": bowl_meta,
                "flying": fly,
                "freefall": ff,
                "clocks": clk,
                "ruler": rul,
                "active_tolman": act,
                "closed_recoil": cl,
            }
            ledger = check_block_ledger(raw_block)
            score = compute_block_metrics(raw_block, clk_meta["exact_dual_split_ratio"])
            raw_block["ledger"] = ledger
            raw_block["score"] = score
            return raw_block, ledger, score

        with ThreadPoolExecutor(max_workers=min(max_workers, len(bids))) as pool:
            block_tuples = list(pool.map(_run_block, range(len(bids))))
        t_blocks = time.time() - t3

        raw_blocks = [t[0] for t in block_tuples]
        block_ledgers = [t[1] for t in block_tuples]
        block_scores = [t[2] for t in block_tuples]

        # Stage 4: Weak static-source U_CLR validation + deterministic controls
        t4 = time.time()
        static_val = validate_uclr_weak_static_source(lib, calibs, stage_id=st["static_val"], max_workers=max_workers)
        det = run_deterministic_controls(
            lib, calibs[0], bowls[0], species, packets, flats, clk_meta, sources, tb_pairs,
            stage_ctrl=st["ctrl"], max_workers=max_workers,
        )
        t_ctrl = time.time() - t4

        setup_meta = {
            "active_launch_norm_err": float(sources["max_launch_norm_err"]),
            "twobody_launch_norm_err": float(tb_pairs["max_norm_err"]),
            "twobody_overlap_eq": float(tb_pairs["equal_comp"]["overlap"]),
            "twobody_overlap_mix": float(tb_pairs["mixed_comp"]["overlap"]),
            "block0_L24_ruler_slope": float(raw_blocks[0]["ruler"]["dual"]["slope_ruler"]),
            "clock_exact_dual_split_ratio": float(clk_meta["exact_dual_split_ratio"]),
            "wf_pred_tolman_ratio": float(sources["wf_pred_tolman_ratio"]),
        }

        gates = evaluate_gates(prim, setup_meta, static_val, det, block_ledgers)
        summary = summarize_study(block_scores, gates)
        elapsed = time.time() - t_start

        # Write archive files deterministically (clean + encode!)
        lean_log_path = HERE / "receipts" / "lean-006.log"
        lean_log_sha = sha256(lean_log_path.read_bytes()).hexdigest() if lean_log_path.exists() else ""
        lock_doc = {
            "study": "CB-006",
            "git_head": _git_head(),
            "foundation_pin": PIN,
            "philox_namespace": hex(PHILOX_NAMESPACE),
            "stage_ids": st,
            "block_ids": bids,
            "regimes": {"t_lo": T_LO, "t_near": T_NEAR, "t_hi": T_HI, "t_far": T_FAR},
            "c99_sha256": C99_SHA256,
            "lean_log_sha256": lean_log_sha,
            "pre_run_bundle_sha256": bundle() if all((HERE / f).exists() for f in BUNDLE) else "REHEARSAL_PRE_DOC",
            "versions": {"python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__, "mpmath": mpmath.__version__},
            "species": species,
            "setup_meta": setup_meta,
            "scope_labels": SCOPE_LABELS,
        }
        checks_doc = {
            "primitives": prim,
            "setup_meta": setup_meta,
            "static_uclr_validation": static_val,
            "deterministic_controls": det,
            "block_ledgers": block_ledgers,
            "gates": gates,
        }
        timings_doc = {
            "primitives": round(t_prim, 2),
            "setup_and_flats": round(t_setup, 2),
            "calibration": round(t_calib, 2),
            "living_bowls": round(t_bowls, 2),
            "blocks_pillars": round(t_blocks, 2),
            "controls_and_static": round(t_ctrl, 2),
            "total": round(elapsed, 2),
        }

        (out_dir / "lock.json").write_bytes(encode(lock_doc))
        (out_dir / "checks.json").write_bytes(encode(checks_doc))
        (out_dir / "summary.json").write_bytes(encode(summary))
        for idx, rb in enumerate(raw_blocks):
            b_id = bids[idx]
            bw = bowls[idx]
            (out_dir / f"block-{b_id:02d}.json").write_bytes(encode(rb))
            np.savez(
                out_dir / f"block-{b_id:02d}.npz",
                K_raw=bw["K_raw"],
                K_sym=bw["K_sym"],
                K_sc_phys=bw["K_sc_phys"],
            )
        (out_dir / "MANIFEST.sha256").write_text(manifest(out_dir), encoding="utf-8")
        # Non-manifest runtime telemetry sidecar (excluded from MANIFEST.sha256 for bit-exact replay)
        (out_dir / "timings.json").write_bytes(encode(timings_doc))
        return {"lock": lock_doc, "checks": checks_doc, "summary": summary, "timings_sec": timings_doc}


def verify_receipts(out_dir: Path) -> None:
    """Verify SHA-256 manifest, exact gate recomputation, and exact Holm summary recomputation."""
    man = (out_dir / "MANIFEST.sha256").read_text(encoding="utf-8").strip().splitlines()
    for line in man:
        digest, fname = line.split("  ", 1)
        actual = sha256((out_dir / fname).read_bytes()).hexdigest()
        if actual != digest:
            raise AssertionError(f"SHA-256 mismatch on {fname}: {actual} != {digest}")

    lock = json.loads((out_dir / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((out_dir / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))

    clk_ratio = float(lock["setup_meta"]["clock_exact_dual_split_ratio"])
    ledgers, scores = [], []
    for b_id in lock["block_ids"]:
        blk = json.loads((out_dir / f"block-{b_id:02d}.json").read_text(encoding="utf-8"))
        ledgers.append(check_block_ledger(blk))
        scores.append(compute_block_metrics(blk, clk_ratio))

    re_gates = evaluate_gates(
        checks["primitives"],
        checks["setup_meta"],
        checks["static_uclr_validation"],
        checks["deterministic_controls"],
        ledgers,
    )
    if re_gates != checks["gates"]:
        raise AssertionError(f"Gate mismatch: {re_gates} != {checks['gates']}")
    re_sum = summarize_study(scores, re_gates)
    if re_sum["wins"] != summary["wins"] or re_sum["verdicts"] != summary["verdicts"]:
        raise AssertionError("Summary wins/verdicts mismatch!")
    for k in re_sum["holm_p"]:
        if abs(re_sum["holm_p"][k] - summary["holm_p"][k]) > 1e-12:
            raise AssertionError(f"Holm p mismatch on {k}")
    print(f"VERIFIED OK: {len(man)} manifest files, gates={sum(re_gates.values())}/9, holm={re_sum['n_holm_pass']}/10, verdicts={re_sum['verdicts']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "bundle":
        print(bundle())
    elif cmd == "verify":
        target = Path(sys.argv[2]) if len(sys.argv) > 2 else (HERE / "receipts" / "cb-006")
        verify_receipts(target)
    elif cmd == "run":
        target = Path(sys.argv[2]) if len(sys.argv) > 2 else (HERE / "receipts" / "cb-006")
        res = run_study(target, require_clean=True)
        print(json.dumps(res["summary"]["verdicts"], indent=2))
    else:
        raise SystemExit(f"Unknown command: {cmd}")
