#!/usr/bin/env python3
"""
Standalone R2 Referee Controls for Paper 07B:
  Part A (R2-M2): Exact 8-trajectory matched quenched control fixed at the living
                  attractor (kappa_0 = 2.990, Delta = 0.515) across the identical
                  4 pre-thermalized initial states, RNG seeds, and 85-epoch budget
                  as exp_lp077.
  Part B (R2-M1): Exact per-replica thermalization, 1st- vs 2nd-half stationarity,
                  within-replica vs pooled centered kurtosis K_4^cent audit (32k P2,
                  32k P3, 64k P3, 128k P3), plus unbiased hot-uniform vs droplet-seeded
                  convergence checks at 32k P2/P3 and 64k P3.

Imports the compiled C99 engines read-only from experiments/lattice_physics/ and
writes all outputs strictly inside papers/07b_living_4d_simplicial_gravity/.
"""
import ctypes
import importlib.util
import json
import math
import pathlib
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np

PAPER_DIR = pathlib.Path(__file__).resolve().parent
ROOT = PAPER_DIR.parents[1]
EXP_DIR = ROOT / "experiments" / "lattice_physics"
RES_DIR = EXP_DIR / "results"


def load_module(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def centered_kurt_bc(arr: np.ndarray) -> dict:
    x = np.asarray(arr, dtype=np.float64)
    mu = float(np.mean(x))
    sd = float(np.std(x, ddof=0))
    if sd < 1e-15:
        return {"mean": mu, "std": sd, "skew": 0.0, "kurt": float("nan"), "bc": float("nan")}
    z = (x - mu) / sd
    sk = float(np.mean(z ** 3))
    ku = float(np.mean(z ** 4))
    bc = float((sk * sk + 1.0) / ku) if ku > 1e-15 else float("nan")
    h = len(x) // 2
    m1, m2 = float(np.mean(x[:h])), float(np.mean(x[h:]))
    return {"mean": mu, "std": sd, "skew": sk, "kurt": ku, "bc": bc, "half1": m1, "half2": m2}


def partA_quenched_attractor_worker(cfg: dict) -> dict:
    m77 = load_module("m77_ctrl", EXP_DIR / "exp_lp077_living_4d_cdt_vs_quenched_and_peak_slice_ds.py")
    t0 = time.time()
    lib = m77.load_c_lib(cfg["so_path"])
    start_id = cfg["start_id"]
    T = int(cfg["T"])
    k0_init, delta_init = float(cfg["kappa0_init"]), float(cfg["delta_init"])
    k0_fix, delta_fix = float(cfg["kappa0_fix"]), float(cfg["delta_fix"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    n_epochs = int(cfg["n_epochs"])
    steps_per_epoch = int(cfg["steps_per_epoch"])

    # Identical pre-thermalization IN THE INITIAL PHASE as exp_lp077!
    use_droplet_seed = (start_id == "Coh57")
    m, K4_cur, _ = m77.grow_and_center_manifold(
        lib, T, k0_init, delta_init, target_N41, int(cfg["seed"]), eps_vol,
        float(cfg["K4_init"]), use_droplet_seed=use_droplet_seed, quick_mode=False
    )
    pre_therm = int(target_N41 * 160)
    lib.cdt_step_n(m, max(pre_therm, 400000))
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    min_N4, max_N4 = 20 * T, 315000

    # Immediate jump to fixed attractor couplings (2.990, 0.515) at its measured critical K4 = 0.982
    K4_cur = 0.982

    tail_start = max(1, (2 * n_epochs) // 3)
    tail_profiles, tail_omax, tail_prt, tail_r32, tail_n0n4, tail_vmax, tail_n4 = [], [], [], [], [], [], []
    omax_ep20 = None
    melt_epoch_lt008 = None

    for ep in range(n_epochs):
        lib.cdt_set_params(m, k0_fix, K4_cur, delta_fix, eps_vol, target_N41, 0, 0.0, min_N4, max_N4)
        n_sub = 4
        sub_steps = steps_per_epoch // n_sub
        n41_sub, n32_sub = [], []
        for _ in range(n_sub):
            lib.cdt_step_n(m, sub_steps)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n41_sub.append(st_buf[4]); n32_sub.append(st_buf[5])
        m41, m32 = float(np.mean(n41_sub)), float(np.mean(n32_sub))
        mu_cur = 2.0 * eps_vol * (m41 - target_N41)
        if (ep % 10) == 9:
            assert lib.cdt_verify_mod50(m) == 0

        omax_now = float(st_buf[12])
        if ep == 20:
            omax_ep20 = omax_now
        if melt_epoch_lt008 is None and omax_now < 0.08:
            melt_epoch_lt008 = ep

        if ep >= tail_start:
            tail_profiles.append(sv3_buf.copy())
            tail_omax.append(omax_now)
            tail_vmax.append(float(st_buf[9]))
            tail_prt.append(float(st_buf[8]))
            tail_r32.append(float(st_buf[5] / max(st_buf[4], 1.0)))
            tail_n0n4.append(float(st_buf[0] / max(st_buf[6], 1.0)))
            tail_n4.append(float(st_buf[6]))

        r32_now = m32 / max(m41, 1.0)
        dK4 = 0.65 * mu_cur / (1.0 + r32_now)
        K4_cur += max(-0.12, min(0.12, dK4))

    profs_arr = np.array(tail_profiles, dtype=np.int32)
    aligned = m77.com_align_profiles(profs_arr)
    mean_prof = np.mean(aligned, axis=0)
    fit = m77.fit_cos3_profile(mean_prof, float(np.mean(tail_n4)))
    # Measure dH_geo on final configuration (exact match to exp_lp077 L2721-2733)
    lib.cdt_get_stats(m, st_p, sv3_p, None, None)
    N_cur = int(st_buf[6])
    nbr5 = np.zeros((N_cur, 5), dtype=np.int32)
    v5 = np.zeros((N_cur, 5), dtype=np.int32)
    t_simp = np.zeros(N_cur, dtype=np.int32)
    stype = np.zeros(N_cur, dtype=np.int32)
    lib.cdt_export_dual(
        m,
        nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    dH_geo = m77.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(cfg["seed"]) + 99)
    lib.cdt_destroy(m)

    return {
        "start_id": start_id, "rep": int(cfg["rep"]), "seed": int(cfg["seed"]),
        "N4_tail": float(np.mean(tail_n4)),
        "O_max_over_N4": float(np.mean(tail_omax)),
        "O_max_ep20": omax_ep20,
        "melt_epoch_lt008": melt_epoch_lt008,
        "PR_t": float(np.mean(tail_prt)),
        "N32_over_N41": float(np.mean(tail_r32)),
        "N0_over_N4": float(np.mean(tail_n0n4)),
        "v_max_frac": float(np.mean(tail_vmax)),
        "R2_cos3": float(fit["R2"]),
        "dH_geo": float(dH_geo),
        "phase": m77.classify_cdt_phase(float(fit["R2"]), float(np.mean(tail_omax)),
                                        float(np.mean(tail_r32)), float(np.mean(tail_n0n4)),
                                        float(np.mean(tail_vmax))),
        "elapsed_s": round(time.time() - t0, 2),
    }


def partB_replica_audit_worker(cfg: dict) -> dict:
    m78 = load_module("m78_ctrl", EXP_DIR / "exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.py")
    t0 = time.time()
    lib = m78.load_c_lib(cfg["so_path"])
    T = int(cfg["T"])
    k0, delta = float(cfg["kappa0"]), float(cfg["delta"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    K4_init = float(cfg["K4_init"])
    n_meas = int(cfg["n_meas"])
    steps_per_meas = int(cfg["steps_per_meas"])
    therm_steps = int(cfg["therm_steps"])
    use_droplet_seed = bool(cfg["use_droplet_seed"])

    m, K4_c, _ = m78.grow_and_center_manifold(
        lib, T, k0, delta, target_N41, int(cfg["seed"]), eps_vol,
        K4_init, use_droplet_seed=use_droplet_seed, quick_mode=False
    )
    lib.cdt_step_n(m, therm_steps)
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    profs = np.zeros((n_meas, T), dtype=np.int32)
    omax_s = np.zeros(n_meas, dtype=np.float64)
    r32_s = np.zeros(n_meas, dtype=np.float64)
    prt_s = np.zeros(n_meas, dtype=np.float64)
    n4_s = np.zeros(n_meas, dtype=np.float64)
    n41_s = np.zeros(n_meas, dtype=np.float64)

    for mi in range(n_meas):
        lib.cdt_step_n(m, steps_per_meas)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        profs[mi] = sv3_buf
        n41_s[mi] = st_buf[4]
        n4_s[mi] = st_buf[6]
        prt_s[mi] = st_buf[8]
        omax_s[mi] = st_buf[12]
        r32_s[mi] = st_buf[5] / max(st_buf[4], 1.0)
    assert lib.cdt_verify_mod50(m) == 0
    lib.cdt_destroy(m)

    aligned = m78.com_align_profiles(profs)
    fit = m78.fit_cos3_profile(np.mean(aligned, axis=0), float(np.mean(n4_s)))

    return {
        "group": cfg["group"], "init_mode": "droplet_seed" if use_droplet_seed else "hot_uniform",
        "rep": int(cfg["rep"]), "seed": int(cfg["seed"]),
        "K4_crit": float(K4_c),
        "N4_mean": float(np.mean(n4_s)),
        "R2_cos3": float(fit["R2"]),
        "s0_N4": float(fit["s0_N4"]),
        "PR_t": float(np.mean(prt_s)),
        "Omax_stats": centered_kurt_bc(omax_s),
        "r32_stats": centered_kurt_bc(r32_s),
        "omax_series": omax_s.tolist(),
        "r32_series": r32_s.tolist(),
        "elapsed_s": round(time.time() - t0, 2),
    }


def main():
    t_all = time.time()
    m77 = load_module("m77_main", EXP_DIR / "exp_lp077_living_4d_cdt_vs_quenched_and_peak_slice_ds.py")
    m78 = load_module("m78_main", EXP_DIR / "exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.py")

    tmp_dir = pathlib.Path(tempfile.mkdtemp(prefix="r2_ctrl_07b_"))
    so77 = m77.compile_c_engine(tmp_dir)
    if isinstance(so77, tuple):
        so77 = so77[0]
    so78 = m78.compile_c_engine(tmp_dir)
    if isinstance(so78, tuple):
        so78 = so78[0]
    so77, so78 = pathlib.Path(so77), pathlib.Path(so78)
    print(f"Compiled C99 engines: {so77.name}, {so78.name}", flush=True)

    # ---- PART A: R2-M2 Matched Quenched Control at (2.990, 0.515) ----
    start_specs = [
        ("Phase_B", 2.2, -0.20, 0.40),
        ("Phase_A", 5.0, 0.60, 1.35),
        ("Uniform", 5.4, 0.00, 1.25),
        ("Coh57", float(m77.KAPPA0_COH_EXACT), float(m77.DELTA_COH_EXACT), 0.99),
    ]
    jobs_A = []
    for ist, (sid, k0i, di, k4i) in enumerate(start_specs):
        for rep in range(2):
            jobs_A.append({
                "so_path": str(so77), "start_id": sid, "rep": rep,
                "T": 40, "kappa0_init": k0i, "delta_init": di, "K4_init": k4i,
                "kappa0_fix": 2.990, "delta_fix": 0.515,
                "target_N41": 8000.0, "eps_vol": 0.00005,
                "n_epochs": 85, "steps_per_epoch": 400000,
                "seed": 77100 + ist * 10 + rep,
            })

    # ---- PART B: R2-M1 Per-Replica & Hot-vs-Seed Audit ----
    d78 = json.loads((RES_DIR / "exp_lp078_results.json").read_text())
    p64_map = {p["pt_id"]: p for p in d78["part1_route2_fss"]["tiers"]["64k"]}
    jobs_B = []
    # 32k P2: 3 seeded (exact 078 seeds) + 2 hot-uniform
    t41_32_p2 = float(round(32000.0 / (1.0 + 0.50)))
    for ri in range(3):
        jobs_B.append({
            "so_path": str(so78), "group": "32k_P2", "use_droplet_seed": True, "rep": ri,
            "T": 80, "kappa0": 3.72, "delta": 0.18, "target_N41": t41_32_p2,
            "eps_vol": 0.05 / t41_32_p2, "K4_init": 1.057, "n_meas": 130,
            "steps_per_meas": 55000, "therm_steps": 3500000, "seed": 78100 + 2 * 100 + ri * 17,
        })
    for ri in range(2):
        jobs_B.append({
            "so_path": str(so78), "group": "32k_P2", "use_droplet_seed": False, "rep": ri,
            "T": 80, "kappa0": 3.72, "delta": 0.18, "target_N41": t41_32_p2,
            "eps_vol": 0.05 / t41_32_p2, "K4_init": 1.057, "n_meas": 130,
            "steps_per_meas": 55000, "therm_steps": 3500000, "seed": 88100 + 2 * 100 + ri * 17,
        })
    # 32k P3: 3 seeded + 2 hot-uniform
    t41_32_p3 = float(round(32000.0 / (1.0 + 0.43)))
    for ri in range(3):
        jobs_B.append({
            "so_path": str(so78), "group": "32k_P3", "use_droplet_seed": True, "rep": ri,
            "T": 80, "kappa0": 3.85, "delta": 0.15, "target_N41": t41_32_p3,
            "eps_vol": 0.05 / t41_32_p3, "K4_init": 1.071, "n_meas": 130,
            "steps_per_meas": 55000, "therm_steps": 3500000, "seed": 78100 + 3 * 100 + ri * 17,
        })
    for ri in range(2):
        jobs_B.append({
            "so_path": str(so78), "group": "32k_P3", "use_droplet_seed": False, "rep": ri,
            "T": 80, "kappa0": 3.85, "delta": 0.15, "target_N41": t41_32_p3,
            "eps_vol": 0.05 / t41_32_p3, "K4_init": 1.071, "n_meas": 130,
            "steps_per_meas": 55000, "therm_steps": 3500000, "seed": 88100 + 3 * 100 + ri * 17,
        })
    # 64k P3: 3 seeded + 2 hot-uniform
    t41_64_p3 = float(round(64000.0 / (1.0 + 0.43)))
    for ri in range(3):
        jobs_B.append({
            "so_path": str(so78), "group": "64k_P3", "use_droplet_seed": True, "rep": ri,
            "T": 100, "kappa0": 3.85, "delta": 0.15, "target_N41": t41_64_p3,
            "eps_vol": 0.05 / t41_64_p3, "K4_init": 1.071, "n_meas": 120,
            "steps_per_meas": 85000, "therm_steps": 6000000, "seed": 78200 + 3 * 100 + ri * 17,
        })
    for ri in range(2):
        jobs_B.append({
            "so_path": str(so78), "group": "64k_P3", "use_droplet_seed": False, "rep": ri,
            "T": 100, "kappa0": 3.85, "delta": 0.15, "target_N41": t41_64_p3,
            "eps_vol": 0.05 / t41_64_p3, "K4_init": 1.071, "n_meas": 120,
            "steps_per_meas": 85000, "therm_steps": 6000000, "seed": 88200 + 3 * 100 + ri * 17,
        })
    # 128k P3: exact 3 seeded replicas (identical to exp_lp078!)
    p64_p3 = p64_map["P3_385_015"]
    t41_128_p3 = float(round(128000.0 / (1.0 + float(p64_p3["N32_over_N41"]))))
    for ri in range(3):
        jobs_B.append({
            "so_path": str(so78), "group": "128k_P3", "use_droplet_seed": True, "rep": ri,
            "T": 120, "kappa0": 3.85, "delta": 0.15, "target_N41": t41_128_p3,
            "eps_vol": 0.05 / t41_128_p3, "K4_init": float(p64_p3["K4_crit"]), "n_meas": 110,
            "steps_per_meas": 135000, "therm_steps": 10000000, "seed": 78300 + 3 * 100 + ri * 17,
        })

    print(f"Launching Part A ({len(jobs_A)} jobs) then Part B ({len(jobs_B)} jobs) across 6 workers...", flush=True)
    res_A, res_B = [], []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs_A = {ex.submit(partA_quenched_attractor_worker, c): c for c in jobs_A}
        for fut in as_completed(futs_A):
            r = fut.result()
            res_A.append(r)
            print(f"  [Part A] {r['start_id']:8s} rep{r['rep']}: Omax={r['O_max_over_N4']:.4f} melt_ep={r['melt_epoch_lt008']} R2={r['R2_cos3']:.3f} dH={r['dH_geo']:.2f} ({r['elapsed_s']}s)", flush=True)
        futs_B = {ex.submit(partB_replica_audit_worker, c): c for c in jobs_B}
        for fut in as_completed(futs_B):
            r = fut.result()
            res_B.append(r)
            os_ = r["Omax_stats"]; rs_ = r["r32_stats"]
            print(f"  [Part B] {r['group']:7s} {r['init_mode']:12s} rep{r['rep']}: Omax={os_['mean']:.4f}({os_['half1']:.4f}->{os_['half2']:.4f}) K4={os_['kurt']:.2f} BC={os_['bc']:.3f} | r32={rs_['mean']:.4f}({rs_['half1']:.4f}->{rs_['half2']:.4f}) K4={rs_['kurt']:.2f} R2={r['R2_cos3']:.3f} ({r['elapsed_s']}s)", flush=True)

    # Summarize Part A by start_id
    res_A.sort(key=lambda r: (r["start_id"], r["rep"]))
    sum_A = {}
    for sid, _, _, _ in start_specs:
        sub = [r for r in res_A if r["start_id"] == sid]
        sum_A[sid] = {
            "O_max_over_N4": float(np.mean([r["O_max_over_N4"] for r in sub])),
            "R2_cos3": float(np.mean([r["R2_cos3"] for r in sub])),
            "dH_geo": float(np.mean([r["dH_geo"] for r in sub])),
            "PR_t": float(np.mean([r["PR_t"] for r in sub])),
            "melt_epochs": [r["melt_epoch_lt008"] for r in sub],
            "phases": [r["phase"] for r in sub],
        }

    # Summarize Part B pooled vs within-replica kurtosis
    sum_B = {}
    for grp in ["32k_P2", "32k_P3", "64k_P3", "128k_P3"]:
        sum_B[grp] = {}
        for mode in ["droplet_seed", "hot_uniform"]:
            sub = sorted([r for r in res_B if r["group"] == grp and r["init_mode"] == mode], key=lambda x: x["rep"])
            if not sub:
                continue
            po_o = np.concatenate([r["omax_series"] for r in sub])
            po_r = np.concatenate([r["r32_series"] for r in sub])
            sum_B[grp][mode] = {
                "n_rep": len(sub),
                "per_rep_Omax": [round(r["Omax_stats"]["mean"], 5) for r in sub],
                "per_rep_Omax_halves": [(round(r["Omax_stats"]["half1"], 5), round(r["Omax_stats"]["half2"], 5)) for r in sub],
                "per_rep_Omax_K4": [round(r["Omax_stats"]["kurt"], 2) for r in sub],
                "per_rep_Omax_BC": [round(r["Omax_stats"]["bc"], 3) for r in sub],
                "pooled_Omax": centered_kurt_bc(po_o),
                "per_rep_r32": [round(r["r32_stats"]["mean"], 4) for r in sub],
                "per_rep_r32_K4": [round(r["r32_stats"]["kurt"], 2) for r in sub],
                "pooled_r32": centered_kurt_bc(po_r),
                "per_rep_R2": [round(r["R2_cos3"], 3) for r in sub],
                "per_rep_s0_N4": [round(r["s0_N4"], 3) for r in sub],
            }

    out = {
        "elapsed_s": round(time.time() - t_all, 2),
        "partA_quenched_attractor_2990_0515": {"summary": sum_A, "runs": res_A},
        "partB_per_replica_and_hot_seed_audit": {
            "summary": sum_B,
            "runs": [{k: v for k, v in r.items() if not k.endswith("_series")} for r in res_B],
        },
    }
    out_path = PAPER_DIR / "supplemental_controls_07b.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"\nWrote {out_path} in {out['elapsed_s']}s", flush=True)
    print("\n=== PART A SUMMARY (QUENCHED AT (2.990, 0.515)) ===")
    print(json.dumps(sum_A, indent=2))
    print("\n=== PART B SUMMARY (PER-REPLICA & HOT vs SEEDED) ===")
    print(json.dumps(sum_B, indent=2))


if __name__ == "__main__":
    main()
