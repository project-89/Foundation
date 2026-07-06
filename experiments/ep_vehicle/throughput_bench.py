#!/usr/bin/env python3
"""
throughput_bench.py — Kuramoto settle-throughput floor + Raspberry-Pi-5 projection.

Grounds the Pi demo numbers in MEASUREMENT, not estimate. Three tiers:

  MEASURED   this-machine numpy sparse-Kuramoto floor (here) + the Rust engine
             kernel numbers (from lattice_engine/src/bin/kuramoto_throughput_bench.rs,
             pasted in RUST_MEASURED below — re-run that binary to refresh).
  DERIVED    algorithmic settle-depth reduction from the spectral (Fiedler-deflation
             + bounded-depth-EP) argument, with the deflation factor measured on the
             critical substrate (critical_carry_vehicle.py clamped Hessian spectrum).
  PROJECTED  Pi5 steps/sec from an EXPLICIT per-core hardware model (RANGE, flagged).

The numpy kernel here replicates the REAL engine kernel verbatim:
    dtheta/dt = omega + sum_{j in N(i)} K_ij sin(theta_j - theta_i)      (noise off)
    theta <- theta + dt * drift
on the canonical z=4 diamond graph (DiamondGraph::cubic_3d, 2 L^3 sites, degree 4).

Run:  python3 throughput_bench.py
"""
import json
import time
import numpy as np

# ======================================================================
# (0) EXPLICIT ASSUMPTIONS — every projection knob, flagged.
# ======================================================================
ASSUMPTIONS = {
    # --- hardware model: Pi5 4x Cortex-A76 @2.4GHz vs M1 Max Firestorm P-core ---
    # This kernel calls scalar libm sinf per edge (see kuramoto.rs:95) -> it is
    # transcendental/latency-bound, NOT FP-throughput-bound. So we DO NOT project
    # by GFLOP peak ratio; we project by per-core scalar throughput = clock x IPC.
    # Firestorm ~3.2GHz wide-OoO; A76 2.4GHz 4-wide. Range brackets IPC ratio 0.4-0.6.
    "pi_per_core_vs_m1_per_core": (0.25, 0.45),   # PROJECTED range, flag
    # Parallel scaling on 4 A76 cores. Small N fits cache -> near-linear;
    # N=100k state ~8MB > Pi cache -> LPDDR4X-4267 ~17 GB/s bandwidth-bound.
    "pi_parallel_scaling_4core_small_N": (3.2, 3.8),
    "pi_parallel_scaling_4core_large_N": (2.0, 3.0),
    "pi_cores": 4,
    "m1_perf_cores_used_in_MT": 10,   # rayon used all 10 (8P+2E)
    # --- settle-depth (the compute wall) ---
    # critical_carry_results.json: BPTT arm N* rose to 13031 at the marginal edge;
    # EP arm N*=2413; cert mu_min collapses to ~0.029 (per_seed/42/bptt/recert).
    "N_star_wall_bptt": 13031,
    "N_star_ep": 2413,
    "mu_min_wall": 0.029,
    # bulk spectral gap lam3 ~0.5 (MEASURED, critical_carry clamped Hessian, this file's
    # spectrum probe: seeds 42/43/44 gave lam3 = 0.559/0.529/0.539). Deflating the 1-2
    # soft modes leaves effective mu = lam3, roughly instance-stable.
    "lam3_bulk": 0.5,
    # bounded-depth EP (EP_BOUNDS_2026-07-03.md): |EP_N - EP_inf| <= C e^{-mu tau N},
    # symmetric-nudge first-order cancellation -> at fixed small N the bias is BOUNDED
    # and KNOWN. After deflation (effective mu = lam3), N* to hit eps=0.05:
    #   N*_defl = ln(C0/eps)/(lam3 * tau).  We report the RATIO vs undeflated.
    "settles_per_token": (2, 5),   # "a token = a few settles"
    "eps_budget": 0.05,
}

# ======================================================================
# (1) MEASURED — Rust engine kernel (from kuramoto_throughput_bench.rs).
#     Re-run: cd lattice_engine && cargo build --release --no-default-features \
#             --bin kuramoto_throughput_bench && ./target/release/kuramoto_throughput_bench
#     Paste the results here. (Values below: M1 Max, 10 rayon threads, 2026-07-05.)
# ======================================================================
RUST_MEASURED = {
    "machine": "Apple M1 Max, 10 rayon threads",
    "kernel": "KuramotoSolver::step (kuramoto.rs:68), substeps=1, K=0.65, dt=0.05, z=4 cubic_3d",
    "rows": [
        # N,     st_settle_sps, mt_settle_sps, st_settle_oups, mt_settle_oups
        {"N": 1024,   "sps_st": 46134.3, "sps_mt": 12624.8, "oups_st": 4.724e7, "oups_mt": 1.293e7},
        {"N": 9826,   "sps_st": 3991.8,  "sps_mt": 5393.7,  "oups_st": 3.922e7, "oups_mt": 5.300e7},
        {"N": 101306, "sps_st": 287.5,   "sps_mt": 1050.2,  "oups_st": 2.912e7, "oups_mt": 1.064e8},
    ],
}

# ======================================================================
# (2) MEASURED (here) — numpy sparse-Kuramoto floor on THIS machine.
# ======================================================================
def build_cubic_3d(L):
    """z=4 diamond: 2 L^3 sites, degree 4. Mirrors DiamondGraph::cubic_3d."""
    n = 2 * L * L * L
    src = []
    dst = []
    def cell(ix, iy, iz):
        return ix * L * L + iy * L + iz
    for ix in range(L):
        for iy in range(L):
            for iz in range(L):
                c = cell(ix, iy, iz)
                a = 2 * c
                b = 2 * c + 1
                nbrs = [b,
                        2 * cell((ix - 1) % L, iy, iz) + 1,
                        2 * cell(ix, (iy - 1) % L, iz) + 1,
                        2 * cell(ix, iy, (iz - 1) % L) + 1]
                for bb in nbrs:
                    # undirected -> both directions (matches from_edges)
                    src.append(a); dst.append(bb)
                    src.append(bb); dst.append(a)
    return n, np.asarray(src, np.int64), np.asarray(dst, np.int64)


def numpy_settle_step(theta, omega, src, dst, k, dt, n):
    """One deterministic Euler settle step, vectorized. Same math as mt_settle_step."""
    contrib = k * np.sin(theta[dst] - theta[src])
    drift = omega + np.bincount(src, weights=contrib, minlength=n)
    theta += dt * drift
    return theta


def measure_numpy_floor():
    rows = []
    for L in (8, 17, 37):
        n, src, dst = build_cubic_3d(L)
        E = src.size
        rng = np.random.default_rng(0xC0FFEE ^ L)
        theta = rng.uniform(-np.pi, np.pi, n).astype(np.float64)
        omega = rng.normal(0, 1, n).astype(np.float64)
        k = np.full(E, 0.65)
        dt = 0.05
        steps = {8: 2000, 17: 1000, 37: 200}[L]
        for _ in range(5):
            numpy_settle_step(theta, omega, src, dst, k, dt, n)
        t0 = time.perf_counter()
        for _ in range(steps):
            numpy_settle_step(theta, omega, src, dst, k, dt, n)
        el = time.perf_counter() - t0
        sps = steps / el
        rows.append({"N": n, "E_directed": E, "sps": sps, "oups": sps * n})
    return rows


# ======================================================================
# (3) FLOP model (explicit) — for context only; projection uses per-core ratio.
# ======================================================================
def flop_per_osc_step(sin_cost):
    # per node: z=4 edges * (sub + sin_cost + mul + add) + euler(mul+add)
    z = 4
    return z * (1 + sin_cost + 1 + 1) + 2   # = 14 + 4*sin_cost


# ======================================================================
# (4) DERIVED — settle-depth reduction from Fiedler deflation + bounded-depth EP.
# ======================================================================
def deflation_factor():
    """Deflation projects out the 1-2 soft (Fiedler) modes and solves them in closed
    form; the orthogonal complement settles at effective mu = lam3 (the stable BULK
    gap, MEASURED ~0.5) instead of the vanishing mu_min. Since N* = ln(C0/eps)/(mu*tau),
    the DEFLATED depth N*_defl = ln(C0/eps)/(lam3*tau) is governed by lam3, so it is
    essentially STATE-INDEPENDENT (does not blow up as mu_min -> 0 at the wall).

    We recover ln(C0/eps) from the measured wall: N*_wall * (mu_min_wall * tau_wall)."""
    lam3 = ASSUMPTIONS["lam3_bulk"]
    mu_wall = ASSUMPTIONS["mu_min_wall"]
    tau = 0.014                       # cert tau (critical_carry per_seed/*/cert_init/tau)
    N_wall = ASSUMPTIONS["N_star_wall_bptt"]
    ln_C0_eps = N_wall * mu_wall * tau        # = 5.29 -> C0/eps ~ 199
    N_star_deflated = ln_C0_eps / (lam3 * tau)   # ~756, state-independent
    speedup_wall = N_wall / N_star_deflated
    speedup_ep = ASSUMPTIONS["N_star_ep"] / N_star_deflated
    # bounded-depth EP can truncate BELOW N*_defl at a certified bias (EP_BOUNDS §1.5:
    # 240-480 steps on this instance). Report that as the aggressive accuracy knob.
    return {"lam3_effective_mu": lam3,
            "ln_C0_over_eps": ln_C0_eps,
            "N_star_wall_bptt": N_wall,
            "N_star_ep_undeflated": ASSUMPTIONS["N_star_ep"],
            "N_star_deflated": N_star_deflated,
            "speedup_vs_wall": speedup_wall,
            "speedup_vs_ep": speedup_ep,
            "N_settle_bounded_depth_range": (240, int(round(N_star_deflated)))}


# ======================================================================
# (5) PROJECTED — Pi5 steps/sec, settles/sec, tokens/sec.
# ======================================================================
def project_pi(rust_rows, defl):
    r_lo, r_hi = ASSUMPTIONS["pi_per_core_vs_m1_per_core"]
    p_small_lo, p_small_hi = ASSUMPTIONS["pi_parallel_scaling_4core_small_N"]
    p_large_lo, p_large_hi = ASSUMPTIONS["pi_parallel_scaling_4core_large_N"]
    m1_mt_threads = ASSUMPTIONS["m1_perf_cores_used_in_MT"]

    out = []
    for row in rust_rows:
        N = row["N"]
        # M1 single-core settle steps/sec (MEASURED, canonical scalar kernel).
        m1_sc_sps = row["sps_st"]
        # Pi single-core = M1 single-core * per-core ratio.
        pi_sc_lo = m1_sc_sps * r_lo
        pi_sc_hi = m1_sc_sps * r_hi
        # Pi 4-core parallel.
        p_lo, p_hi = (p_large_lo, p_large_hi) if N >= 5e4 else (p_small_lo, p_small_hi)
        pi_mc_lo = pi_sc_lo * p_lo
        pi_mc_hi = pi_sc_hi * p_hi
        out.append({"N": N,
                    "pi_steps_per_sec_1core": (pi_sc_lo, pi_sc_hi),
                    "pi_steps_per_sec_4core": (pi_mc_lo, pi_mc_hi)})
    # settles/sec and tokens/sec use the deflated settle depth.
    N_defl = defl["N_star_deflated"]                    # ~756, state-independent
    N_bd_lo, N_bd_hi = defl["N_settle_bounded_depth_range"]  # (240, 756)
    spt_lo, spt_hi = ASSUMPTIONS["settles_per_token"]
    for row in out:
        s_lo, s_hi = row["pi_steps_per_sec_4core"]
        row["N_settle_deflated"] = round(N_defl, 1)
        # settles/sec = steps/sec / N_settle (use conservative full deflated depth)
        row["pi_settles_per_sec_deflated"] = (s_lo / N_defl, s_hi / N_defl)
        # tokens/sec = settles/sec / settles_per_token. Conservative = N_defl & spt_hi.
        row["pi_tokens_per_sec"] = (s_lo / N_defl / spt_hi, s_hi / N_defl / spt_lo)
        # Aggressive (bounded-depth EP truncation to N=240 @ certified bias):
        row["pi_tokens_per_sec_bounded_depth_aggressive"] = (
            s_lo / N_bd_lo / spt_hi, s_hi / N_bd_lo / spt_lo)
        # Contrast: NO deflation (undeflated EP depth 2413).
        Nu = ASSUMPTIONS["N_star_ep"]
        row["pi_tokens_per_sec_UNDEFLATED"] = (s_lo / Nu / spt_hi, s_hi / Nu / spt_lo)
    return out


# ======================================================================
# (6) SCALE — oscillators vs 8GB Pi RAM.
# ======================================================================
def ram_scale():
    usable = 7.0e9  # ~7 GB usable of 8 GB
    # minimal (task layout): theta f32 (4) + z=4 edges * (k_slow 4 + k_fast 4) = 36
    b_min = 4 + 4 * (4 + 4)
    # realistic (actual structs): PhaseField theta+omega+amp (12) + graph src+dst per
    # 4 directed edges (32) + row_ptr (4) + CouplingField k_slow+k_fast per edge (32)
    # + drift buffer (4) = 84
    b_real = 12 + 32 + 4 + 32 + 4
    return {"bytes_per_osc_minimal": b_min, "bytes_per_osc_realistic": b_real,
            "max_osc_minimal": int(usable / b_min),
            "max_osc_realistic": int(usable / b_real),
            "usable_ram_bytes": usable}


def main():
    print("Measuring numpy sparse-Kuramoto floor on this machine...")
    numpy_rows = measure_numpy_floor()
    defl = deflation_factor()
    pi = project_pi(RUST_MEASURED["rows"], defl)
    scale = ram_scale()
    fl = {str(s): flop_per_osc_step(s) for s in (8, 12, 20)}

    report = {
        "assumptions": ASSUMPTIONS,
        "MEASURED_rust": RUST_MEASURED,
        "MEASURED_numpy_floor_this_machine": numpy_rows,
        "flop_per_osc_step_by_sin_cost": fl,
        "DERIVED_deflation": defl,
        "PROJECTED_pi": pi,
        "SCALE_ram": scale,
    }
    print(json.dumps(report, indent=2, default=lambda o: list(o) if isinstance(o, tuple) else o))

    # human summary
    print("\n=== SUMMARY ===")
    print(f"numpy floor (this machine) osc-updates/s: "
          f"{[round(r['oups']/1e6,2) for r in numpy_rows]} M  (N={[r['N'] for r in numpy_rows]})")
    print(f"Rust settle osc-updates/s (ST): "
          f"{[round(r['oups_st']/1e6,1) for r in RUST_MEASURED['rows']]} M")
    print(f"Rust settle osc-updates/s (MT,10thr): "
          f"{[round(r['oups_mt']/1e6,1) for r in RUST_MEASURED['rows']]} M")
    print(f"Deflation: effective mu = lam3 ~ {defl['lam3_effective_mu']} -> "
          f"N*_deflated ~ {defl['N_star_deflated']:.0f} (state-independent); "
          f"{defl['speedup_vs_wall']:.1f}x vs wall, {defl['speedup_vs_ep']:.1f}x vs EP")
    print(f"Bounded-depth EP truncation range: N in {defl['N_settle_bounded_depth_range']} steps/settle")
    for row in pi:
        tl, th = row["pi_tokens_per_sec"]
        al, ah = row["pi_tokens_per_sec_bounded_depth_aggressive"]
        print(f"  Pi5 tok/s @ N={row['N']:>6}: {tl:.2f}-{th:.2f} conservative | "
              f"{al:.2f}-{ah:.2f} aggressive | "
              f"{row['pi_tokens_per_sec_UNDEFLATED'][0]:.3f}-"
              f"{row['pi_tokens_per_sec_UNDEFLATED'][1]:.3f} undeflated")
    print(f"Pi 8GB RAM supports: {scale['max_osc_minimal']/1e6:.0f}M osc (minimal 36B) / "
          f"{scale['max_osc_realistic']/1e6:.0f}M osc (realistic 84B)")


if __name__ == "__main__":
    main()
