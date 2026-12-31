"""CB-005B disjoint stage-90..95 pre-lock rehearsal: invokes production evaluate_gates and benchmarks 16-block runtime."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
from tempfile import TemporaryDirectory
import time

import numpy as np

from recoil_calib import L_BOX
from recoil_confirm_study import (
    CONF_STATIC_VAL_RUNS,
    calibrate_block_confirm,
    check_engine_primitives_confirm,
    evaluate_gates_confirm,
    evaluate_one_block_confirm,
    validate_uclr_weak_static_confirm,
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
    WAKE_KX,
    WAKE_MU,
    WAKE_SIGMA,
    build_active_clocks,
    build_free_packet_pair,
    compute_packet_overlap,
    run_deterministic_controls,
)
from recoil_engine import compile_engine
from recoil_ledger import check_block_ledger
from recoil_score import compute_block_metrics


def run_rehearsal(n_blocks: int = 2) -> dict[str, object]:
    """Run disjoint 0xCB5B rehearsal (stages 90..95, zero overlap with confirmatory stages 0..5)."""
    t0 = time.perf_counter()
    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        prim = check_engine_primitives_confirm(lib, stage_id=95)
        print("[R1] Engine primitives (0xCB5B stage 95):", prim, flush=True)

        clocks = build_active_clocks(L_BOX)
        probe_pair, perr_pr = build_free_packet_pair(L_BOX, P1_PROBE_Y, P1_PROBE_MU, P1_PROBE_SIGMA, P1_PROBE_E)
        pairA, perr_A = build_free_packet_pair(L_BOX, TB_Y_A, TB_MU_A, TB_SIGMA, TB_E_A)
        pairB, perr_B = build_free_packet_pair(L_BOX, TB_Y_B, TB_MU_B, TB_SIGMA, TB_E_B)
        wpos_pair, perr_wp = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=+WAKE_KX)
        wneg_pair, perr_wm = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=-WAKE_KX)
        ov = compute_packet_overlap(pairA, pairB, TB_MU_A, TB_MU_B)

        setup_meta = {
            "L_box": L_BOX,
            "n_blocks": n_blocks,
            "two_body_overlap": ov,
            "launch_norm_errors": {
                "clock_A": clocks["norm_err_A"], "clock_B": clocks["norm_err_B"],
                "probe": perr_pr, "body_A": perr_A, "body_B": perr_B,
                "wake_pos": perr_wp, "wake_neg": perr_wm,
            },
        }

        t_cal = time.perf_counter()
        with ThreadPoolExecutor(max_workers=min(8, n_blocks)) as pool:
            cals = list(pool.map(lambda b: calibrate_block_confirm(lib, b, stage_id=90), range(n_blocks)))
        dt_cal = time.perf_counter() - t_cal
        print(f"[R2] Disjoint stage-90 calibration ({n_blocks} blocks x 1,440 snaps, {dt_cal:.1f}s)", flush=True)
        for c in cals:
            n = c["near"]
            print(
                f"     blk {c['block_id']}: K_eq={n['K_eq']:.4f} m0={n['m_0']:.5f} "
                f"val_iso={n['heldout_band_stats']['iso_rel_rms']:.4f} "
                f"val_ani={n['heldout_band_stats']['aniso_rel_rms']:.4f}",
                flush=True,
            )

        mean_near = {
            k: float(np.mean([c["near"][k] for c in cals]))
            for k in ("K_eq", "c_mean", "beta_eq", "Fp_eq", "g_b", "g_s", "k_s", "m_0", "kappa_eff", "m_K")
        }
        t_st = time.perf_counter()
        static_val = validate_uclr_weak_static_confirm(lib, mean_near, stage_id=94, n_runs=CONF_STATIC_VAL_RUNS, max_workers=8)
        dt_st = time.perf_counter() - t_st
        print(f"[R3] Weak static MC-vs-U_CLR (8 runs, {dt_st:.1f}s): rel_rms={static_val['exterior_r2_r5_rel_rms']:.4f}", flush=True)

        t_det = time.perf_counter()
        det = run_deterministic_controls(lib, mean_near, pairA, pairB, wpos_pair[0], wneg_pair[0])
        dt_det = time.perf_counter() - t_det
        print(f"[R4] Deterministic controls ({dt_det:.1f}s): refl={det['reflected_parity_rel_err']:.2e}, "
              f"L32={det['enlarged_box_L32']['max_rel_diff']:.4f}, "
              f"Y4={det['yoshida4_integrity']['order_ratio_2x_over_1x']:.2f}, "
              f"alias_minK={det['aliasing_positive_control']['min_K']:.4f}", flush=True)

        t_blk = time.perf_counter()
        with ThreadPoolExecutor(max_workers=min(8, n_blocks)) as pool:
            rows = list(pool.map(
                lambda b: evaluate_one_block_confirm(
                    lib, b, cals[b], clocks, probe_pair, pairA, pairB, wpos_pair[0], wneg_pair[0],
                    stage_cal=90, stage_p1=91, stage_p2a=92, stage_p2b=93,
                ),
                range(n_blocks),
            ))
        dt_blk = time.perf_counter() - t_blk
        ledgers = [check_block_ledger(r) for r in rows]
        metrics = [compute_block_metrics(r) for r in rows]
        gates = evaluate_gates_confirm(prim, setup_meta, static_val, det, ledgers)

        print(f"[R5] {n_blocks} full CB-005B blocks evaluated in parallel ({dt_blk:.1f}s)", flush=True)
        for b, (lg, bm) in enumerate(zip(ledgers, metrics)):
            print(f"  -- Block {b} --", flush=True)
            print(f"     G3/G4: val_iso={lg['heldout_iso_rms']:.4f} val_ani={lg['heldout_aniso_rms']:.4f} "
                  f"stat_mis={lg['p1_max_stationarity_mismatch']:.4f} euler={lg['p1_max_euler_err']:.2e} "
                  f"jump={lg['p1_max_jump_err']:.2e} minK_p1={lg['p1_min_K']:.4f}", flush=True)
            print("     P1 nat/fix/near_far & probe nat/fix:",
                  round(bm["p1_nat_ratio"], 4), round(bm["p1_fix_ratio"], 4), round(bm["p1_near_far_ratio"], 2),
                  round(bm["p1_probe_nat_ratio"], 4), round(bm["p1_probe_fix_ratio"], 4), flush=True)
            print("     P2 open dyA/dyB, time_int, imbal, fixB:",
                  round(bm["p2_open"]["abs_dyA_over_dyB"], 4), round(bm["p2_open"]["time_int_inertia_ratio"], 4),
                  round(bm["p2_open"]["imbal_open"], 4), round(bm["p2_open"]["fixB_dPA_ratio"], 4), flush=True)
            print("     P2 wake turnover/peak/dip & P3 ratio/tot:",
                  round(bm["p2_wake"]["turnover_ratio"], 3), bm["p2_wake"]["peak_eta"], round(bm["p2_wake"]["interior_dipole"], 3),
                  round(bm["p3_closed"]["abs_dyA_over_dyB"], 4), f"{bm['p3_closed']['norm_total_imbal']:.2e}", flush=True)
            print("     Margins H1..H10:", {k.split("_")[0]: f"{v:+.2e}" for k, v in bm["margins"].items()}, flush=True)
        print("[R6] Production 9 gates (evaluate_gates_confirm):", json.dumps(gates, indent=2), flush=True)
        est_16 = (dt_cal * 2.0) + dt_st + dt_det + (dt_blk * 2.0)
        print(f"[R7] Total rehearsal wall time: {time.perf_counter() - t0:.1f}s | Est. 16-block runtime (8 workers): ~{est_16 / 60.0:.1f} min", flush=True)
        return {"gates": gates, "ledgers": ledgers, "metrics": metrics}


if __name__ == "__main__":
    run_rehearsal(n_blocks=2)
