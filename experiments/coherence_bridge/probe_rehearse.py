"""CB-004 disjoint stage-9 pre-lock rehearsal: admission checks, negative controls, box sensitivity, and timing benchmark."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
from tempfile import TemporaryDirectory
import time

import numpy as np

from probe_bowls import (
    BOWL_SCHEDULE,
    calibrate_uniform_operating_points,
    generate_living_bowl_block,
)
from probe_controls import (
    AMP_PRIM,
    CLK_FAR_OFFSET_Y,
    CLK_OFFSET_Y,
    DT_FLY,
    N_COMP,
    NX_FLY,
    NY_FLY,
    NZ_FLY,
    PLANES_REL,
    R_CUT,
    build_flying_packet,
    build_identical_eigenvector_clocks,
    build_resting_freefall_packets,
    calibrate_flying_species,
    run_flying_probe,
)
from probe_engine import check_engine_primitives, compile_engine, embed_bowl, make_philox_key
from probe_ledger import check_block_ledger
from probe_score import compute_block_metrics
from probe_study import (
    _evaluate_deterministic_controls,
    _evaluate_one_block,
    _flat_pack,
    _run_flat_references,
    evaluate_gates,
)


def run_rehearsal() -> dict[str, object]:
    """Run full disjoint stage-9 rehearsal (zero overlap with confirmatory stages 1..5)."""
    t0 = time.perf_counter()
    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        prim = check_engine_primitives(lib)
        print("[R1] Engine primitives:", prim, flush=True)

        # Disjoint stage_id = 9 calibration (sub_id 0/1) + 1 near & 1 far bowl (stage_id = 9, block_id = 900/901)
        t_cal = time.perf_counter()
        ops = calibrate_uniform_operating_points(lib, stage_id=9, n_chains=8, n_therm=150, n_meas=120)
        dt_cal = time.perf_counter() - t_cal
        print(f"[R2] Disjoint calibration ({dt_cal:.1f}s):", {k: round(v["K_eq"], 6) for k, v in ops.items()}, flush=True)

        species = calibrate_flying_species()
        print("[R3] Species calibration:", {k: (round(v["kx"], 5), round(v["vg_eff"], 5), round(v["slow_tail_frac_lt_0p2"], 5)) for k, v in species.items()}, flush=True)

        fly_pkts = {sp: build_flying_packet(species[sp]["kx"], species[sp]["mu"], species[sp]["t0"]) for sp in species}
        ff_pkts = build_resting_freefall_packets()
        clk_near = build_identical_eigenvector_clocks(N_COMP, CLK_OFFSET_Y)
        clk_far = build_identical_eigenvector_clocks(N_COMP, CLK_FAR_OFFSET_Y)
        flat_ref = _run_flat_references(lib, species, fly_pkts, ff_pkts, clk_near)

        # Generate 1 near + 1 far bowl on disjoint stage_id = 9
        t_bowl = time.perf_counter()
        with ThreadPoolExecutor(max_workers=2) as pool:
            f_n = pool.submit(generate_living_bowl_block, lib, "near", ops["near"], 900, 9, BOWL_SCHEDULE["near"])
            f_f = pool.submit(generate_living_bowl_block, lib, "far", ops["far"], 901, 9, BOWL_SCHEDULE["far"])
            b_near, b_far = f_n.result(), f_f.result()
        dt_bowl = time.perf_counter() - t_bowl
        print(f"[R4] 1 near + 1 far L=24 living bowl ({dt_bowl:.1f}s) | near Q_res={b_near['stress_sym']['Q_aniso_residual']:+.5f}", flush=True)

        # Evaluate 1 complete confirmatory block (using stage 9 keys for live CLR? Note: _evaluate_one_block uses stage 4,
        # so we only call it in memory and never save confirmatory outputs; wait: keep rehearsal 100% disjoint from stage 4!)
        # We run the exact block evaluation on b_near/b_far, then verify live-CLR & deterministic controls too!
        t_blk = time.perf_counter()
        row, _ = _evaluate_one_block(lib, 99, b_near, b_far, ops, species, fly_pkts, ff_pkts, clk_near, stage_live=9)
        dt_blk = time.perf_counter() - t_blk
        ledger = check_block_ledger(row)
        metrics = compute_block_metrics(row, flat_ref, species)
        print(f"[R5] 1 complete block evaluation ({dt_blk:.1f}s)", flush=True)
        print("     Ledger:", json.dumps(ledger, indent=2), flush=True)
        print("     Margins H1..H10:", json.dumps(metrics["margins"], indent=2), flush=True)
        print("     daP:", {k: f"{v:+.3e}" for k, v in metrics["daP"].items()}, flush=True)
        print("     dT :", {k: f"{v:+.3e}" for k, v in metrics["dT"].items()}, flush=True)
        print("     R_P vs Born(0) vs Born(1):", metrics["R_P"], metrics["R_born_scalar"], metrics["R_born_gr"], flush=True)
        print("     gamma_cont / gamma_disc:", metrics["gamma_cont"], metrics["gamma_disc"], flush=True)
        print("     ff_nat_mis / ff_fix_mis:", round(metrics["ff_nat_mismatch"], 4), round(metrics["ff_fix_mismatch"], 4), flush=True)
        print("     clk_nat_mis / clk_fix_mis / fix_ratio:", round(metrics["clock_nat_mismatch"], 4), round(metrics["clock_fix_mismatch"], 4), round(metrics["clock_fix_ratio_A_over_B"], 5), flush=True)
        print("     live ratios vs snapshot:", metrics["live_subtracted"]["ratios_vs_snapshot"], flush=True)

        # Deterministic controls on b_near["K_sym"] (core, anti, proj, dt/2, CB-002 hom, A^2 scan)
        t_det = time.perf_counter()
        det = _evaluate_deterministic_controls(lib, ops, b_near["K_sym"], species, fly_pkts, clk_near, clk_far, flat_ref, stage_amp=9)
        dt_det = time.perf_counter() - t_det
        fly_m = det["flying_mean_bowl"]
        core_fracs = {sp: abs(fly_m[sp]["core"]["daP"]) / max(abs(fly_m[sp]["real"]["daP"]), 1e-30) for sp in ("null", "mass_light", "mass_heavy")}
        print(f"[R6] Deterministic controls ({dt_det:.1f}s) | core_fracs={core_fracs}", flush=True)
        print("     dt/2 check:", json.dumps(det["dt_halving"], indent=2), flush=True)
        print("     CB-002 hom local speed:", det["homogeneous_local_speed_cb002"], flush=True)
        print("     A^2 amp scan:", det["live_clr_amplitude_scan"], flush=True)
        gates, max_core = evaluate_gates(ops, prim, det, [ledger])
        print(f"     Production 9 gates (max_core={max_core:.4f}):", json.dumps(gates, indent=2), flush=True)

        # Larger box (128 x 72 x 72) sensitivity check on null and mass_heavy
        Nx_b, Ny_b, Nz_b = 128, 72, 72
        K_big_real = embed_bowl(lib, b_near["K_sym"], ops["near"]["K_eq"], Nx_b, Ny_b, Nz_b, R_CUT, core_only=False)
        K_big_flat = _flat_pack(Nx_b, Ny_b, Nz_b)
        th_nb, p_nb = build_flying_packet(species["null"]["kx"], 0.0, species["null"]["t0"], DT_FLY, AMP_PRIM, Nx_b, Ny_b, Nz_b)
        th_mb, p_mb = build_flying_packet(species["mass_heavy"]["kx"], species["mass_heavy"]["mu"], species["mass_heavy"]["t0"], DT_FLY, AMP_PRIM, Nx_b, Ny_b, Nz_b)
        with ThreadPoolExecutor(max_workers=4) as pool:
            b_runs = list(pool.map(
                lambda args: run_flying_probe(*args),
                [
                    (lib, th_nb, p_nb, K_big_flat, 0.0, True, species["null"]["t0"], species["null"]["t1"], DT_FLY, PLANES_REL, False),
                    (lib, th_nb, p_nb, K_big_real, 0.0, True, species["null"]["t0"], species["null"]["t1"], DT_FLY, PLANES_REL, False),
                    (lib, th_mb, p_mb, K_big_flat, species["mass_heavy"]["mu"], True, species["mass_heavy"]["t0"], species["mass_heavy"]["t1"], DT_FLY, PLANES_REL, False),
                    (lib, th_mb, p_mb, K_big_real, species["mass_heavy"]["mu"], True, species["mass_heavy"]["t0"], species["mass_heavy"]["t1"], DT_FLY, PLANES_REL, False),
                ],
            ))
        box_sens = {
            "null_daP_rel_diff": abs((b_runs[1]["daP"] - b_runs[0]["daP"]) - fly_m["null"]["real"]["daP"]) / max(abs(fly_m["null"]["real"]["daP"]), 1e-30),
            "mass_heavy_daP_rel_diff": abs((b_runs[3]["daP"] - b_runs[2]["daP"]) - fly_m["mass_heavy"]["real"]["daP"]) / max(abs(fly_m["mass_heavy"]["real"]["daP"]), 1e-30),
            "mass_heavy_dT_rel_diff": abs((b_runs[3]["transit_T"] - b_runs[2]["transit_T"]) - fly_m["mass_heavy"]["real"]["dT"]) / max(abs(fly_m["mass_heavy"]["real"]["dT"]), 1e-30),
        }
        print("[R7] Box-enlargement (128x72x72) sensitivity:", box_sens, flush=True)

        est_16 = dt_cal * 2 + (dt_bowl * 4) + dt_det + 16 * dt_blk
        print(f"[R8] Total rehearsal wall time: {time.perf_counter() - t0:.1f}s | Estimated 16-block confirmatory runtime: {est_16 / 60.0:.2f} min", flush=True)
        return {
            "prim": prim,
            "core_fracs": core_fracs,
            "box_sens": box_sens,
            "ledger": ledger,
            "gates": gates,
            "margins": metrics["margins"],
            "est_16_block_min": est_16 / 60.0,
        }


if __name__ == "__main__":
    run_rehearsal()
