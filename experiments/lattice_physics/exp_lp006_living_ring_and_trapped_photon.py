#!/usr/bin/env python3
"""
Living Vortex-Ring Physics in an Open (γ=0 Interior + Absorbing Sponge Shell)
3D Diamond Relativistic Vacuum (EXP-LP-006).

Tests four fundamental "electron-as-trapped-torus" particle questions on L=12 3D diamond
(N=3,456 sites, E=6,912 bonds, F=6,912 chair hexagons), with EXACT γ_i = 0 inside the
interior sphere (r <= 11.5) and a smooth absorbing sponge shell (r > 11.5) so outgoing
c_◇ spin waves escape cleanly to infinity:

  Test A — Open-Vacuum γ=0 Survival (CLR OFF vs CLR ON at r=4.30):
    Does a CLR-dressed closed ring survive in an undamped (γ=0) relativistic interior
    while bare XY shrinks and explodes into outgoing c_◇ waves?

  Test B — Mobility / Peierls-Nabarro Pinning (Boosted Ring at v_0 = 0.3, 0.7, 1.2 c_◇):
    Does a Lorentz-kicked CLR-dressed ring glide through the 3D diamond crystal carrying
    its (111) cleavage well, or is it lattice-pinned below a critical momentum?

  Test C — The "Trapped Photon / Vorton" Bound-Wave Test (Ring vs Empty Vacuum):
    Excite an identical azimuthal m=1 phase-momentum wavepacket around the ring perimeter
    in the γ=0 interior vacuum, both WITH the locked ring and in EMPTY UNIFORM VACUUM.
    Measure trapped core kinetic energy E_core(t) and the discrete FFT oscillation spectrum!

  Test D — Ring-Ring Dipole Interaction (Coaxial Parallel vs Anti-Parallel Rings):
    Place two coaxial rings separated by Δz = 7.0 with parallel (A_1 || +A_2) vs
    anti-parallel (A_1 || -A_2) dipole area vectors and track ΔZ(t) and annihilation/repulsion.

All raw data saved to `results/kz_pilot_2026-12-01/exp_lp006_living_ring_physics.json`
and diagnostic plot saved to `figures/fig7_living_ring_mobility_trapped_photon_force.png`.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from diamond_lattice import build_diamond_lattice, DiamondLattice, min_image_vec
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    compute_tetrahedral_metrics,
    compute_total_energy,
    step_rk4,
    step_rk4_site_gamma,
    trace_vortex_loops,
)


def make_open_vacuum_gamma(lat: DiamondLattice, center: np.ndarray, r_free: float = 11.5, r_max: float = 17.5, gamma_max: float = 1.4) -> tuple[np.ndarray, np.ndarray]:
    """Return (gamma_site, dists_from_center) with EXACT γ=0 for dist <= r_free."""
    dists = np.array([float(np.linalg.norm(min_image_vec(lat.site_pos[i] - center, lat))) for i in range(lat.n_sites)])
    gamma = np.zeros(lat.n_sites, dtype=np.float64)
    mask = dists > r_free
    frac = np.clip((dists[mask] - r_free) / max(r_max - r_free, 1e-6), 0.0, 1.5)
    gamma[mask] = gamma_max * (frac ** 2)
    return gamma, dists


def build_relaxed_single_ring(lat: DiamondLattice, center: np.ndarray, R_ring: float = 4.2, r_clr: float = 4.30) -> tuple[np.ndarray, np.ndarray, np.ndarray, list]:
    """Create a single clean closed ring in the z=center plane and relax with CLR to equilibrium."""
    K_eq = bulk_clr_equilibrium(r_clr)
    th = np.zeros(lat.n_sites, dtype=np.float64)
    for i in range(lat.n_sites):
        d = min_image_vec(lat.site_pos[i] - center, lat)
        rho = math.sqrt(d[0] * d[0] + d[1] * d[1])
        th[i] = math.atan2(d[2], rho - R_ring)
    om = np.zeros(lat.n_sites, dtype=np.float64)
    K = np.full(lat.n_bonds, K_eq, dtype=np.float64)
    # Brief damped CLR relaxation so the ring carves its natural (111) core
    step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt=0.02, n_steps=2000, I0=1.0, gamma=0.40, eta_K=0.8, r_clr=r_clr, K_floor=1e-12)
    # Heal any transient bulk dip far from the ring back to K_eq so bulk is pristine
    om[:] = 0.0
    loops, _, _ = trace_vortex_loops(th, lat)
    return th, om, K, loops


def discrete_z_gradient(theta: np.ndarray, lat: DiamondLattice) -> np.ndarray:
    """Compute local wrapped ∂θ/∂z at every site using its 4 tetrahedral diamond bonds."""
    grad_z = np.zeros(lat.n_sites, dtype=np.float64)
    # Since ∑_a δ_{a,z} * δ_{a,μ} = 4 δ_{z,μ}, (1/4) ∑_a (δ_{a,z}/a_lat) * wrap(θ_nbr - θ_i) = a_lat * ∂θ/∂z!
    dth_bond = (theta[lat.bond_v] - theta[lat.bond_u] + np.pi) % (2.0 * np.pi) - np.pi
    for i in range(lat.n_sites):
        acc = 0.0
        for slot in range(4):
            b = int(lat.site_bonds[i, slot])
            sgn = int(lat.site_bond_sign[i, slot])  # +1 if i->nbr is bond_u->bond_v
            dz = float(lat.bond_vec[b, 2]) * sgn
            dth_dir = float(dth_bond[b]) * sgn
            acc += dz * dth_dir
        grad_z[i] = acc / (4.0 * lat.a_lat * lat.a_lat)
    return grad_z


def run_test_A_open_vacuum_survival(lat: DiamondLattice, center: np.ndarray, gamma_vac: np.ndarray, th_ring: np.ndarray, K_ring: np.ndarray, r_clr: float) -> dict:
    print("=== Test A: Open-Vacuum (γ=0 Interior) Survival — Bare XY vs CLR ON ===")
    K_eq = bulk_clr_equilibrium(r_clr)
    out = {}
    for name, eta_K, K_use in [
        ("bare_xy_open_vac", 0.0, np.full(lat.n_bonds, K_eq, dtype=np.float64)),
        ("clr_r4.30_open_vac", 0.8, K_ring.copy()),
    ]:
        th = th_ring.copy()
        om = np.zeros(lat.n_sites, dtype=np.float64)
        K = K_use.copy()
        hist = []
        for step in range(0, 6001, 150):
            t_val = step * 0.02
            loops, w, _ = trace_vortex_loops(th, lat)
            rings = [lp for lp in loops if lp.is_ring]
            e_tot, e_kin, e_pot = compute_total_energy(th, om, K, lat, 1.0)
            hist.append({
                "t": t_val,
                "n_rings": len(rings),
                "ring_len": sum(lp.length for lp in rings),
                "max_area": max((lp.area_mag for lp in rings), default=0.0),
                "E_kin": e_kin,
                "E_tot": e_tot,
            })
            if step < 6000:
                step_rk4_site_gamma(th, om, K, lat.bond_u, lat.bond_v, 0.02, 150, 1.0, gamma_vac, eta_K, r_clr, K_floor=1e-12)
        print(
            f"  [{name:20s}] t=0: rings={hist[0]['n_rings']} (len={hist[0]['ring_len']:2d}, |A|={hist[0]['max_area']:.1f}) -> "
            f"t=120: rings={hist[-1]['n_rings']} (len={hist[-1]['ring_len']:2d}, |A|={hist[-1]['max_area']:.1f}, E_kin={hist[-1]['E_kin']:.4f})"
        )
        out[name] = hist
    return out


def run_test_B_mobility(lat: DiamondLattice, center: np.ndarray, gamma_vac: np.ndarray, th_ring: np.ndarray, K_ring: np.ndarray, r_clr: float) -> dict:
    print("\n=== Test B: Relativistic Ring Mobility / Peierls-Nabarro Pinning (Boosted along z) ===")
    K_eq = bulk_clr_equilibrium(r_clr)
    c_diamond = lat.a_lat * math.sqrt(2.0 * K_eq / 1.0)
    grad_z = discrete_z_gradient(th_ring, lat)
    # Localize boost smoothly around the ring so outer boundary stays calm
    dists = np.array([float(np.linalg.norm(min_image_vec(lat.site_pos[i] - center, lat))) for i in range(lat.n_sites)])
    env = np.exp(-((dists / 9.0) ** 4))

    out = {}
    for v_frac in [0.3, 0.7, 1.2]:
        v0 = v_frac * c_diamond
        th = th_ring.copy()
        om = -v0 * grad_z * env
        K = K_ring.copy()
        hist = []
        z0 = None
        for step in range(0, 4001, 100):
            t_val = step * 0.02
            loops, _, _ = trace_vortex_loops(th, lat)
            rings = sorted([lp for lp in loops if lp.is_ring], key=lambda x: -x.length)
            if rings:
                rel_c = min_image_vec(rings[0].centroid - center, lat)
                zc = float(rel_c[2])
                if z0 is None:
                    z0 = zc
                dz = zc - z0
                rlen = rings[0].length
                rarea = rings[0].area_mag
            else:
                dz = float("nan")
                rlen = 0
                rarea = 0.0
            hist.append({"t": t_val, "n_rings": len(rings), "ring_len": rlen, "area": rarea, "dz": dz})
            if step < 4000:
                step_rk4_site_gamma(th, om, K, lat.bond_u, lat.bond_v, 0.02, 100, 1.0, gamma_vac, 0.8, r_clr, K_floor=1e-12)

        valid_dz = [h["dz"] for h in hist if not math.isnan(h["dz"])]
        max_disp = max((abs(x) for x in valid_dz), default=0.0)
        fin = hist[-1]
        print(
            f"  [boost v0={v_frac:.1f} c_◇ ({v0:.2f})] max |Δz| = {max_disp:.2f} (a_lat) | "
            f"t=80: rings={fin['n_rings']}, len={fin['ring_len']}, Δz={fin['dz']:.2f}"
        )
        out[f"v_{v_frac:.1f}c"] = {"v0": v0, "c_diamond": c_diamond, "max_abs_dz": max_disp, "history": hist}
    return out


def run_test_C_trapped_photon(lat: DiamondLattice, center: np.ndarray, gamma_vac: np.ndarray, th_ring: np.ndarray, K_ring: np.ndarray, r_clr: float) -> dict:
    print("\n=== Test C: Trapped Photon / Vorton Bound-Wave Test (Ring vs Empty Uniform Vacuum) ===")
    K_eq = bulk_clr_equilibrium(r_clr)

    # Identify torus tube around the ring (radius R=4.2 in z=0 plane)
    rel = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    rho = np.sqrt(rel[:, 0] ** 2 + rel[:, 1] ** 2)
    phi = np.arctan2(rel[:, 1], rel[:, 0])
    tube_dist = np.sqrt((rho - 4.2) ** 2 + rel[:, 2] ** 2)

    # Identical azimuthal m=1 wavepacket (zero mean, localized on torus tube!)
    om_wave = 0.85 * np.exp(-0.5 * (tube_dist / 1.8) ** 2) * np.cos(phi)
    core_mask = tube_dist <= 3.0
    probe_idx = int(np.argmin(np.abs(rho - 4.2) + np.abs(rel[:, 2]) + np.abs(phi)))  # site on torus at φ≈0

    results = {}
    for name, th_base, K_base, eta_K in [
        ("empty_vacuum_control", np.zeros(lat.n_sites, dtype=np.float64), np.full(lat.n_bonds, K_eq, dtype=np.float64), 0.8),
        ("locked_ring_torus",    th_ring.copy(), K_ring.copy(), 0.8),
    ]:
        th = th_base.copy()
        om = om_wave.copy()
        K = K_base.copy()

        e_core_0 = 0.5 * float(np.sum(om[core_mask] ** 2))
        n_samples = 2400  # dt_sample = 0.06 -> T = 144.0 (clean FFT resolution!)
        ts = []
        e_core_ts = []
        e_tot_kin_ts = []
        probe_om = []
        ring_len_ts = []

        for s in range(n_samples):
            t_val = s * 0.06
            ts.append(t_val)
            e_core_ts.append(0.5 * float(np.sum(om[core_mask] ** 2)))
            e_tot_kin_ts.append(0.5 * float(np.sum(om * om)))
            probe_om.append(float(om[probe_idx]))
            if s % 100 == 0 or s == n_samples - 1:
                loops, _, _ = trace_vortex_loops(th, lat)
                ring_len_ts.append({"t": t_val, "n_rings": sum(1 for lp in loops if lp.is_ring),
                                    "ring_len": sum(lp.length for lp in loops if lp.is_ring)})
            if s < n_samples - 1:
                step_rk4_site_gamma(th, om, K, lat.bond_u, lat.bond_v, 0.02, 3, 1.0, gamma_vac, eta_K, r_clr, K_floor=1e-12)

        # Measure late-time retained energy (t in [80, 144]) and FFT spectrum of late-time core oscillation!
        ts_arr = np.array(ts)
        ec_arr = np.array(e_core_ts)
        pr_arr = np.array(probe_om)
        late = ts_arr >= 80.0
        mean_late_frac = float(np.mean(ec_arr[late])) / max(e_core_0, 1e-12)

        sig = pr_arr[late] - np.mean(pr_arr[late])
        win = np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig * win))
        freqs = 2.0 * np.pi * np.fft.rfftfreq(len(sig), d=0.06)
        pk_idx = int(np.argmax(spec[1:])) + 1 if len(spec) > 2 else 0
        pk_freq = float(freqs[pk_idx]) if pk_idx > 0 else 0.0
        pk_power = float(spec[pk_idx]) if pk_idx > 0 else 0.0

        print(
            f"  [{name:22s}] E_core(0)={e_core_0:.3f} -> late mean(t∈[80,144])={np.mean(ec_arr[late]):.4f} "
            f"({mean_late_frac*100:5.2f}% trapped!) | FFT peak ω={pk_freq:.3f} (amp={pk_power:.3f}) | "
            f"end rings={ring_len_ts[-1]['n_rings']} (len={ring_len_ts[-1]['ring_len']})"
        )
        results[name] = {
            "E_core_0": e_core_0,
            "late_trapped_frac": mean_late_frac,
            "fft_peak_omega": pk_freq,
            "fft_peak_amp": pk_power,
            "t": ts[::10],
            "E_core": e_core_ts[::10],
            "E_kin_total": e_tot_kin_ts[::10],
            "fft_freqs": freqs[:120].tolist(),
            "fft_spec": spec[:120].tolist(),
            "ring_check": ring_len_ts,
        }
    return results


def run_test_D_dipole_force(lat: DiamondLattice, center: np.ndarray, gamma_vac: np.ndarray, r_clr: float) -> dict:
    print("\n=== Test D: Coaxial Ring-Ring Interaction (Parallel vs Anti-Parallel Dipoles) ===")
    K_eq = bulk_clr_equilibrium(r_clr)
    R_small = 3.3
    z_sep = 3.5  # rings at z = -3.5 and z = +3.5 (initial separation 7.0)
    out = {}

    for mode, sign2 in [("parallel_same_sign", +1.0), ("antiparallel_opp_sign", -1.0)]:
        th = np.zeros(lat.n_sites, dtype=np.float64)
        for i in range(lat.n_sites):
            d = min_image_vec(lat.site_pos[i] - center, lat)
            rho = math.sqrt(d[0] * d[0] + d[1] * d[1])
            th1 = math.atan2(d[2] + z_sep, rho - R_small)
            th2 = sign2 * math.atan2(d[2] - z_sep, rho - R_small)
            th[i] = th1 + th2
        om = np.zeros(lat.n_sites, dtype=np.float64)
        K = np.full(lat.n_bonds, K_eq, dtype=np.float64)
        # Brief CLR core carve (T=10) then open γ=0 vacuum evolution (T=100)
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, 0.02, 500, 1.0, 0.50, 0.8, r_clr, K_floor=1e-12)
        om[:] = 0.0

        hist = []
        for step in range(0, 5001, 200):
            t_val = step * 0.02
            loops, _, _ = trace_vortex_loops(th, lat)
            rings = sorted([lp for lp in loops if lp.is_ring], key=lambda x: -x.length)
            if len(rings) >= 2:
                c1 = min_image_vec(rings[0].centroid - center, lat)
                c2 = min_image_vec(rings[1].centroid - center, lat)
                sep = float(np.linalg.norm(min_image_vec(c1 - c2, lat)))
            else:
                sep = float("nan")
            _, e_kin, _ = compute_total_energy(th, om, K, lat, 1.0)
            hist.append({
                "t": t_val,
                "n_rings": len(rings),
                "ring_lens": [lp.length for lp in rings[:4]],
                "sep": sep,
                "E_kin": e_kin,
            })
            if step < 5000:
                step_rk4_site_gamma(th, om, K, lat.bond_u, lat.bond_v, 0.02, 200, 1.0, gamma_vac, 0.8, r_clr, K_floor=1e-12)
        print(
            f"  [{mode:22s}] t=0: rings={hist[0]['n_rings']} {hist[0]['ring_lens']} sep={hist[0]['sep']:.2f} -> "
            f"t=100: rings={hist[-1]['n_rings']} {hist[-1]['ring_lens']} sep={hist[-1]['sep']:.2f} (peak E_kin={max(h['E_kin'] for h in hist):.2f})"
        )
        out[mode] = hist
    return out


def make_figure(resA: dict, resB: dict, resC: dict, resD: dict, fig_dir: Path) -> str:
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "figure.facecolor": "#0d1117",
        "axes.facecolor": "#161b22",
        "axes.edgecolor": "#30363d",
        "axes.labelcolor": "#e6edf3",
        "text.color": "#e6edf3",
        "xtick.color": "#8b949e",
        "ytick.color": "#8b949e",
        "grid.color": "#21262d",
        "legend.facecolor": "#161b22",
        "legend.edgecolor": "#30363d",
        "font.size": 9.5,
    })

    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.2), dpi=160)

    # Panel 1 (Top-Left): Test A Open-Vacuum Survival
    ax = axes[0, 0]
    for key, col, ls, lab in [
        ("bare_xy_open_vac", "#ff7b72", "--", "Bare XY (CLR OFF, γ=0 interior)"),
        ("clr_r4.30_open_vac", "#3fb950", "-", "CLR r=4.30 (γ=0 interior)"),
    ]:
        h = resA[key]
        ax.plot([x["t"] for x in h], [x["ring_len"] for x in h], color=col, ls=ls, lw=2.3, label=lab)
    ax.set_xlabel("Time $t$")
    ax.set_ylabel("Closed vortex-ring length (hexagons)")
    ax.set_title("Test A: Open-Vacuum (γ=0) Survival — Bare XY vs CLR", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.5)

    # Panel 2 (Top-Right): Test B Mobility
    ax = axes[0, 1]
    for (key, col) in [("v_0.3c", "#58a6ff"), ("v_0.7c", "#f0883e"), ("v_1.2c", "#d2a8ff")]:
        h = resB[key]["history"]
        ax.plot([x["t"] for x in h], [x["dz"] for x in h], color=col, lw=2.2, label=f"Boost {key} (max |Δz|={resB[key]['max_abs_dz']:.2f})")
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Ring centroid displacement $\Delta z(t)$ ($a_{\mathrm{lat}}$)")
    ax.set_title("Test B: Boosted Ring Mobility vs Peierls–Nabarro Pinning", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.5)

    # Panel 3 (Bottom-Left): Test C Trapped Photon Energy Retention
    ax = axes[1, 0]
    c_vac = resC["empty_vacuum_control"]
    c_rng = resC["locked_ring_torus"]
    ax.plot(c_vac["t"], np.array(c_vac["E_core"]) / c_vac["E_core_0"], "--", color="#8b949e", lw=2.0,
            label=f"Empty vacuum control (late {c_vac['late_trapped_frac']*100:.2f}%)")
    ax.plot(c_rng["t"], np.array(c_rng["E_core"]) / c_rng["E_core_0"], "-", color="#3fb950", lw=2.3,
            label=f"CLR-dressed ring torus (late {c_rng['late_trapped_frac']*100:.2f}%)")
    ax.set_yscale("log")
    ax.set_ylim(1e-5, 2.0)
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Normalized Core Wave Energy $E_{\mathrm{core}}(t) / E_{\mathrm{core}}(0)$")
    ax.set_title("Test C: Bound 'Trapped Photon' Wave Retention (γ=0 Vacuum)", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.5)

    # Panel 4 (Bottom-Right): Test C Late-Time Oscillation Spectrum
    ax = axes[1, 1]
    ax.plot(c_vac["fft_freqs"], c_vac["fft_spec"], "--", color="#8b949e", lw=1.8, label="Empty vacuum spectrum")
    ax.plot(c_rng["fft_freqs"], c_rng["fft_spec"], "-", color="#58a6ff", lw=2.2,
            label=f"Ring torus bound spectrum (peak ω={c_rng['fft_peak_omega']:.2f})")
    ax.set_xlabel(r"Angular frequency $\omega$")
    ax.set_ylabel("Late-time FFT amplitude (t ∈ [80, 144])")
    ax.set_title("Test C: Bound Torus Resonance Spectrum vs Radiation Continuum", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.5)

    fig.tight_layout()
    p = fig_dir / "fig7_living_ring_mobility_trapped_photon_force.png"
    fig.savefig(p)
    plt.close(fig)
    return str(p)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    t0 = time.perf_counter()
    lat = build_diamond_lattice(L=12, a_lat=1.0)
    center = np.mean(lat.site_pos, axis=0)
    gamma_vac, dists = make_open_vacuum_gamma(lat, center)
    print(f"Open L=12 3D diamond vacuum: {lat.n_sites} sites ({int(np.sum(gamma_vac == 0))} strictly γ=0 interior, {int(np.sum(gamma_vac > 0))} absorbing shell)")

    r_clr = 4.30
    th_ring, om_ring, K_ring, loops0 = build_relaxed_single_ring(lat, center, R_ring=4.2, r_clr=r_clr)
    rings0 = [lp for lp in loops0 if lp.is_ring]
    print(f"Prepared relaxed single CLR ring (r={r_clr}): {len(rings0)} ring(s), lengths={[lp.length for lp in rings0]}, |A|={[round(lp.area_mag, 2) for lp in rings0]}\n")

    resA = run_test_A_open_vacuum_survival(lat, center, gamma_vac, th_ring, K_ring, r_clr)
    resB = run_test_B_mobility(lat, center, gamma_vac, th_ring, K_ring, r_clr)
    resC = run_test_C_trapped_photon(lat, center, gamma_vac, th_ring, K_ring, r_clr)
    resD = run_test_D_dipole_force(lat, center, gamma_vac, r_clr)

    out_json = res_dir / "exp_lp006_living_ring_physics.json"
    out_json.write_text(json.dumps({
        "L": 12, "r_clr": r_clr, "wall_s": time.perf_counter() - t0,
        "testA_open_vacuum_survival": resA,
        "testB_mobility": resB,
        "testC_trapped_photon": resC,
        "testD_dipole_force": resD,
    }, indent=2))
    fig_path = make_figure(resA, resB, resC, resD, fig_dir)
    print(f"\nEXP-LP-006 complete in {time.perf_counter() - t0:.1f}s! JSON: {out_json}\nFigure: {fig_path}")


if __name__ == "__main__":
    main()
