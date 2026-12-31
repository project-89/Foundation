"""CB-005: Unpinned living sources, active-mass universality, two-body recoil, wake drag, and closed Hamiltonian closure."""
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
from recoil_calib import (
    CALIB_FAR_SUBCHAINS,
    CALIB_NEAR_SUBCHAINS,
    L_BOX,
    N_BLOCKS,
    calibrate_all_blocks,
    validate_uclr_weak_static_source,
)
from recoil_controls import (
    P1_PROBE_E,
    P1_PROBE_MU,
    P1_PROBE_SIGMA,
    P1_PROBE_Y,
    TB_E_A,
    TB_E_B,
    TB_MU_A,
    TB_MU_B,
    TB_SIGMA,
    TB_Y_A,
    TB_Y_B,
    WAKE_E,
    WAKE_ETA_GRID,
    WAKE_KX,
    WAKE_MU,
    WAKE_SIGMA,
    build_active_clocks,
    build_free_packet_pair,
    compute_packet_overlap,
    run_deterministic_controls,
    run_pillar1_block,
    run_pillar2_twobody_block,
    run_pillar2_wake_block,
    run_pillar3_closed_block,
)
from recoil_engine import (
    C99_SHA256,
    PHILOX_NAMESPACE,
    check_engine_primitives,
    compile_engine,
    make_philox_key,
)
from recoil_ledger import check_block_ledger
from recoil_score import compute_block_metrics, summarize_study
from thickness_study import clean, encode

HERE = Path(__file__).resolve().parent
BUNDLE = (
    "RecoilBalance.lean",
    "recoil_engine.py",
    "recoil_calib.py",
    "recoil_controls.py",
    "recoil_ledger.py",
    "recoil_score.py",
    "recoil_audit.py",
    "recoil_rehearse.py",
    "recoil_study.py",
    "cb-005.md",
    "review-005.md",
)


def bundle() -> str:
    return sha256(b"".join(f.encode() + b"\0" + (HERE / f).read_bytes() + b"\0" for f in BUNDLE)).hexdigest()


def manifest(out: Path) -> str:
    """SHA-256 manifest covering lock, checks, summary, and all raw block JSONs."""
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
    ov = setup_meta["two_body_overlap"]
    norm_errs = setup_meta["launch_norm_errors"]
    fc = det["flat_inertial_calib"]
    dw = det["det_wake_comparator"]
    y4 = det["yoshida4_integrity"]
    al = det["aliasing_positive_control"]
    cm = det["common_mu_single_field"]

    return {
        "G1_engine_and_primitives": bool(
            prim["max_bessel_err"] < 1e-13
            and prim["max_uloc_err"] < 1e-13
            and prim["slice_detailed_balance_err"] < 5e-3
            and prim["uclr_grad_rel_err"] < 1e-11
            and prim["spectral_D_fft_parity_err"] < 1e-13
            and prim["two_sheet_energy_rel_err"] < 1e-13
            and prim["two_sheet_antisymmetry_err"] < 1e-13
        ),
        "G2_operating_points_and_stability": bool(
            all(
                l["all_finite"]
                and l["m_0"] > 0.005
                and l["g_s"] >= 0.0
                and l["k_s"] >= 0.0
                and l["fixed_point_residual"] < 1e-12
                and l["p1_min_K"] > 0.25
                and l["p1_stress_counts_ok"]
                and l["p2a_min_K"] > 0.25
                and l["p2b_min_K"] > 0.25
                and l["p3_min_K"] > 0.25
                for l in block_ledgers
            )
        ),
        "G3_susceptibility_calibration_validation": bool(
            all(l["heldout_iso_rms"] < 0.10 and l["heldout_aniso_rms"] < 0.05 for l in block_ledgers)
            and float(static_val["exterior_r2_r5_rel_rms"]) < 0.12
        ),
        "G4_launch_norm_euler_and_jump_work": bool(
            max(float(v) for v in norm_errs.values()) < 1e-10
            and all(
                l["p1_max_euler_err"] < 1e-12
                and l["p1_max_jump_err"] < 1e-12
                and l["p2a_max_jump_err"] < 1e-12
                and l["p1_max_stationarity_mismatch"] < 0.25
                for l in block_ledgers
            )
        ),
        "G5_separation_reflection_and_nonrecip": bool(
            float(ov["energy_overlap"]) < 0.005
            and float(ov["amp_overlap"]) < 0.005
            and float(det["reflected_parity_rel_err"]) < 1e-10
            and all(l["p2a_nonrecip_imbal"] > 0.99 and l["p2a_nonrecip_retention"] > 0.50 for l in block_ledgers)
        ),
        "G6_box_convergence_and_inertial_calib": bool(
            float(det["enlarged_box_L32"]["max_rel_diff"]) < 0.05
            and abs(float(fc["body_A"]["dy_over_vgT_lat"]) - 1.0) < 0.02
            and abs(float(fc["body_B"]["dy_over_vgT_lat"]) - 1.0) < 0.02
            and abs(float(fc["inertial_ratio_B_over_A"]) - 2.0) < 0.05
            and math.isfinite(float(cm["mean_dPA_half_sub"]))
            and math.isfinite(float(cm["max_midplane_leak_frac"]))
        ),
        "G7_det_wake_comparator_and_substep": bool(
            float(dw["interior_mean_drag"]) > 1e-7
            and float(dw["turnover_ratio"]) > 1.20
            and float(dw["mean_interior_dipole"]) > 0.0
            and float(dw["max_substep_rel_err"]) < 0.02
        ),
        "G8_closed_yoshida4_energy_and_reversibility": bool(
            all(l["p3_max_H_rel_drift"] < 1e-6 and l["p3_max_H_over_HK"] < 0.01 for l in block_ledgers)
            and float(y4["order_ratio_2x_over_1x"]) > 10.0
            and float(y4["time_reversal_max_abs_err"]) < 1e-10
        ),
        "G9_spectral_kick_closure_and_aliasing_control": bool(
            all(
                l["p3_max_kick_closure_err"] < 1e-12
                and l["p3_max_nyquist_frac"] < 1e-5
                and l["p3_max_high_freq_frac"] < 1e-3
                and l["p3_max_mom_nyquist_frac"] < 5e-5
                and l["p3_max_mom_high_freq_frac"] < 1e-2
                for l in block_ledgers
            )
            and float(al["min_K"]) > 0.25
            and float(al["max_H_rel_drift"]) < 1e-6
            and float(al["abs_dP_umklapp"]) > 1e-3
            and float(al["kick_residual_rel_err"]) < 1e-12
        ),
    }


def _block_philox_keys(block_id: int, st_cal: int, st_p1: int, st_p2a: int, st_p2b: int) -> list[list[int]]:
    keys = []
    for sc in range(CALIB_NEAR_SUBCHAINS):
        keys.append(list(make_philox_key(st_cal, block_id, sub_id=sc)))
    for sc in range(CALIB_FAR_SUBCHAINS):
        keys.append(list(make_philox_key(st_cal, block_id, sub_id=100 + sc)))
    for sub in (0, 1):
        keys.append(list(make_philox_key(st_p1, block_id, sub_id=sub)))
    for p_idx in range(4):
        keys.append(list(make_philox_key(st_p2a, block_id, sub_id=p_idx)))
    for e_idx in range(len(WAKE_ETA_GRID)):
        keys.append(list(make_philox_key(st_p2b, block_id, sub_id=e_idx)))
    return keys


def evaluate_one_block(
    lib,
    block_id: int,
    cal: dict[str, Any],
    clocks: dict[str, Any],
    probe_pair: list[tuple[np.ndarray, np.ndarray]],
    pairA: list[tuple[np.ndarray, np.ndarray]],
    pairB: list[tuple[np.ndarray, np.ndarray]],
    wake_pos: tuple[np.ndarray, np.ndarray],
    wake_neg: tuple[np.ndarray, np.ndarray],
    stage_cal: int = 1,
    stage_p1: int = 2,
    stage_p2a: int = 3,
    stage_p2b: int = 4,
) -> dict[str, Any]:
    """Run all three CB-005 pillars for one independent living block using its own disjoint calibration."""
    p1 = run_pillar1_block(lib, block_id, cal, clocks, probe_pair, stage_id=stage_p1)
    p2a = run_pillar2_twobody_block(lib, block_id, cal, pairA, pairB, stage_id=stage_p2a)
    p2b = run_pillar2_wake_block(lib, block_id, cal, wake_pos, wake_neg, stage_id=stage_p2b)
    p3 = run_pillar3_closed_block(lib, cal, pairA, pairB, L=L_BOX)
    return {
        "block": int(block_id),
        "philox_keys": _block_philox_keys(block_id, stage_cal, stage_p1, stage_p2a, stage_p2b),
        "calib": cal,
        "pillar1": p1,
        "pillar2_twobody": p2a,
        "pillar2_wake": p2b,
        "pillar3_closed": p3,
    }


def rebuild(out: Path) -> dict[str, Any]:
    """Deterministically reconstruct full summary, gates, ledgers, Holm tests, and verdicts from raw files."""
    checks = json.loads((out / "checks.json").read_bytes())
    prim = checks["engine_primitives"]
    setup_meta = checks["setup_meta"]
    static_val = checks["static_calibration_validation"]
    det = checks["deterministic_controls"]

    json_files = sorted(out.glob("block-*.json"))
    assert len(json_files) == N_BLOCKS, f"Expected {N_BLOCKS} block JSONs, got {len(json_files)}"

    block_ledgers, block_metrics = [], []
    philox_keys_seen: set[tuple[int, int]] = set()
    for b in range(N_BLOCKS):
        row = json.loads((out / f"block-{b:02d}.json").read_bytes())
        assert row["block"] == b
        for kp in row["philox_keys"]:
            kpair = (int(kp[0]), int(kp[1]))
            assert kpair not in philox_keys_seen, f"Duplicate Philox key {kpair}"
            philox_keys_seen.add(kpair)
        block_ledgers.append(check_block_ledger(row))
        block_metrics.append(compute_block_metrics(row))

    gates = evaluate_gates(prim, setup_meta, static_val, det, block_ledgers)
    summary = summarize_study(block_metrics, gates)
    summary["block_ledgers"] = block_ledgers
    summary["block_metrics"] = block_metrics
    summary["philox_namespace"] = hex(PHILOX_NAMESPACE)
    summary["n_unique_philox_keys"] = len(philox_keys_seen)
    return summary


def run(head: str, foundation: Path, out: Path) -> None:
    t_wall = time.perf_counter()
    clean(HERE, head)
    clean(foundation, PIN)
    meta = dict(
        head=head,
        pre_run_bundle_sha256=bundle(),
        foundation=PIN,
        c99_sha256=C99_SHA256,
        philox_namespace=hex(PHILOX_NAMESPACE),
        python=sys.version.split()[0],
        clang=subprocess.check_output(["clang", "--version"], text=True).splitlines()[0],
        numpy=np.__version__,
        scipy=scipy.__version__,
        mpmath=mpmath.__version__,
    )
    out.mkdir(parents=True, exist_ok=False)
    (out / "lock.json").write_bytes(encode(meta))
    print("CB-005 lock:", meta, flush=True)

    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        prim = check_engine_primitives(lib)
        print("Engine primitives:", prim, flush=True)

        clocks = build_active_clocks(L_BOX)
        probe_pair, perr_pr = build_free_packet_pair(L_BOX, P1_PROBE_Y, P1_PROBE_MU, P1_PROBE_SIGMA, P1_PROBE_E)
        pairA, perr_A = build_free_packet_pair(L_BOX, TB_Y_A, TB_MU_A, TB_SIGMA, TB_E_A)
        pairB, perr_B = build_free_packet_pair(L_BOX, TB_Y_B, TB_MU_B, TB_SIGMA, TB_E_B)
        wpos_pair, perr_wp = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=+WAKE_KX)
        wneg_pair, perr_wm = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=-WAKE_KX)
        ov = compute_packet_overlap(pairA, pairB, TB_MU_A, TB_MU_B)

        setup_meta = {
            "L_box": L_BOX,
            "n_blocks": N_BLOCKS,
            "clock_spec": {
                "lamA": clocks["lamA"], "lamB": clocks["lamB"],
                "wA": clocks["wA"], "wB": clocks["wB"],
                "bond_frac_A": clocks["bond_frac_A"], "bond_frac_B": clocks["bond_frac_B"],
                "exact_fixed_ratio": clocks["exact_fixed_ratio"],
                "bnd_leak": clocks["bnd_leak"],
            },
            "two_body_overlap": ov,
            "launch_norm_errors": {
                "clock_A": clocks["norm_err_A"],
                "clock_B": clocks["norm_err_B"],
                "probe": perr_pr,
                "body_A": perr_A,
                "body_B": perr_B,
                "wake_pos": perr_wp,
                "wake_neg": perr_wm,
            },
        }

        # Stage 1: Independent per-block 3D XY operating points & 3x3 susceptibility spectra
        cals = calibrate_all_blocks(lib, n_blocks=N_BLOCKS, stage_id=1, max_workers=8)
        print(f"Stage 1 calibration done for {N_BLOCKS} blocks ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        mean_near = {
            k: float(np.mean([c["near"][k] for c in cals]))
            for k in ("K_eq", "c_mean", "beta_eq", "Fp_eq", "g_b", "g_s", "k_s", "m_0", "kappa_eff", "m_K")
        }
        static_val = validate_uclr_weak_static_source(lib, mean_near, stage_id=5, n_runs=4, max_workers=4)
        print(f"G3 weak static MC-vs-U_CLR rel_rms={static_val['exterior_r2_r5_rel_rms']:.4f} ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        det = run_deterministic_controls(lib, mean_near, pairA, pairB, wpos_pair[0], wneg_pair[0])
        print(f"Deterministic controls done ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        checks_payload = {
            "engine_primitives": prim,
            "setup_meta": setup_meta,
            "mean_near_calibration": mean_near,
            "static_calibration_validation": static_val,
            "deterministic_controls": det,
        }
        (out / "checks.json").write_bytes(encode(checks_payload))

        # Run all 16 independent living blocks in parallel across 8 workers
        def _run_blk(b: int) -> dict[str, Any]:
            return evaluate_one_block(
                lib, b, cals[b], clocks, probe_pair, pairA, pairB, wpos_pair[0], wneg_pair[0],
                stage_cal=1, stage_p1=2, stage_p2a=3, stage_p2b=4,
            )

        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(_run_blk, range(N_BLOCKS)))
        for b, row in enumerate(rows):
            (out / f"block-{b:02d}.json").write_bytes(encode(row))
            print(f"Recorded block-{b:02d} ({time.perf_counter() - t_wall:.1f}s)", flush=True)

    summary = rebuild(out)
    (out / "summary.json").write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out / "SHA256SUMS").write_text(manifest(out))
    print("CB-005 gates:", summary["gates"], flush=True)
    print("CB-005 verdicts:", summary["verdicts"], flush=True)
    print(f"Total elapsed: {time.perf_counter() - t_wall:.1f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "verify":
        out = Path(sys.argv[2])
        meta = json.loads((out / "lock.json").read_bytes())
        assert meta["pre_run_bundle_sha256"] == bundle() and meta["foundation"] == PIN
        assert meta["c99_sha256"] == C99_SHA256
        assert manifest(out) == (out / "SHA256SUMS").read_text()
        assert encode(rebuild(out)) == (out / "summary.json").read_bytes()
        print("Verified CB-005 bundle digest, SHA256SUMS, all 16 blocks, 9 gates, 10 Holm tests, and 3 verdicts.")
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
