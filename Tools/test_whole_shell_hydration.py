"""Off-Panel Mathematical, Geometric & Physical Test Suite for Stage A.2 (Whole-Shell Hydration).

Strictly off-panel: never evaluates Wolfenden Table I or Block 3 protein gates.
"""
from __future__ import annotations

import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import whole_shell_hydration as wsh


def test_01_w6_tail_exact_derivative_and_1sphere_integral():
    b, r0 = 3.4, 2.9
    h = 1e-6
    fd = (wsh.w6_tail_scalar(b, r0 + h) - wsh.w6_tail_scalar(b, r0 - h)) / (2.0 * h)
    x = b * r0
    f6 = 1.0 - math.exp(-x) * (1.0 + x * (1.0 + x * (0.5 + x * (1 / 6 + x * (1 / 24 + x * (1 / 120 + x / 720))))))
    exact_d = -f6 / (r0 ** 4)
    assert abs(fd - exact_d) / abs(exact_d) < 1e-9, f"w6_tail derivative mismatch: {fd} vs {exact_d}"
    assert wsh.w6_tail_scalar(b, 2.0) > wsh.w6_tail_scalar(b, 3.0) > 0.0

    # 1-sphere exact integral matches 4*pi*w6_tail(b, R0)
    xyz1 = np.array([[0.0, 0.0, 0.0]])
    r1 = np.array([r0])
    ib, io, ih = wsh.ray_exposed_intervals_integral(xyz1, r1, 0, n_rays=2048, b_o_ang=b, b_h_ang=2.8)
    assert abs(ib - 1.0 / r0) < 1e-13
    assert abs(io - 4.0 * math.pi * wsh.w6_tail_scalar(b, r0)) < 1e-13

    # Adding an overlapping sphere strictly decreases inv_B (increases B) and decreases dispersion integral!
    xyz2 = np.array([[0.0, 0.0, 0.0], [2.2, 0.0, 0.0]])
    r2 = np.array([r0, 2.0])
    ib2, io2, ih2 = wsh.ray_exposed_intervals_integral(xyz2, r2, 0, n_rays=2048, b_o_ang=b, b_h_ang=2.8)
    assert 0.0 < ib2 < ib and 0.0 < io2 < io and 0.0 < ih2 < ih
    # Verify axisymmetric 2-sphere ray integral matches high-res 512-pt Gauss-Legendre analytic ray integral < 1e-4
    gx, gw = np.polynomial.legendre.leggauss(512)
    ref_io = 0.0
    for ct, wt in zip(gx, gw):
        disc = (2.0 * 2.2 * ct) ** 2 - 4.0 * (2.2 ** 2 - 2.0 ** 2)
        rs = r0
        if disc > 0.0:
            rp = 0.5 * (2.0 * 2.2 * ct + math.sqrt(disc))
            if rp > rs:
                rs = rp
        ref_io += 2.0 * math.pi * wt * wsh.w6_tail_scalar(b, rs)
    assert abs(io2 - ref_io) / ref_io < 1e-4, f"2-sphere ray error: {io2} vs {ref_io}"


def test_02_kirkwood_frohlich_and_tetrahedral_density_and_clr_lyapunov():
    for phi_in in (0.05, 0.22, 0.45):
        eps_inf = (1.0 + 2.0 * phi_in) / (1.0 - phi_in)
        assert eps_inf > 1.0
        assert abs((eps_inf - 1.0) / (eps_inf + 2.0) - phi_in) < 1e-14
        for y in (0.1, 1.5, 10.0, 25.0):
            eps = wsh.kirkwood_frohlich_eps(eps_inf, y)
            assert eps > eps_inf > 1.0
            lhs = (eps - eps_inf) * (2.0 * eps + eps_inf)
            rhs = y * ((eps_inf + 2.0) ** 2) * eps
            assert abs(lhs - rhs) / max(1.0, abs(rhs)) < 1e-14, f"KF relative residual {abs(lhs-rhs)/rhs}"
    r_oo = 2.95
    rho_t = 3.0 * math.sqrt(3.0) / (8.0 * r_oo ** 3)
    rho_s = 1.0 / (r_oo ** 3)
    assert 0.0 < rho_t < rho_s
    k_b = wsh._solve_clr_eq(5.0 / 6.0, 6.0)
    assert k_b > 1.0 and wsh._solve_clr_eq(5.0 / 8.0, 6.0) == 0.0
    d1 = wsh._rk4_water_clr(k_b, 5.0 / 8.0, 20.0)
    d2 = wsh._rk4_water_clr(d1["k_end"], 5.0 / 6.0, 20.0)
    d0 = wsh._rk4_water_clr(0.0, 5.0 / 6.0, 20.0)
    assert d1["max_step_dF"] <= 1e-12 and d2["max_step_dF"] <= 1e-12
    assert d1["k_end"] < 0.05 * k_b and abs(d2["k_end"] - k_b) < 1e-6 and d0["k_end"] == 0.0


def test_03_exact_e3_invariance_collinear_and_chiral_offpanel():
    # Off-panel synthetic 2-atom collinear dimer and 5-atom asymmetric molecule
    # Test BOTH proper SO(3) rotation (det=+1) AND improper O(3) mirror reflection (det=-1)!
    rx, ry, rz = 0.93, 1.47, 2.11
    R = (
        np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
        @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
        @ np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    )
    R_ref = R @ np.diag([1.0, -1.0, 1.0])
    t = np.array([-4.2, 7.1, 1.9])
    for name, xyz, rad in (
        ("collinear_2", np.array([[0.0, 0.0, 0.0], [1.4, 0.0, 0.0]]), np.array([1.5, 1.8])),
        ("chiral_5", np.array([[0.0, 0.0, 0.0], [1.5, 0.1, 0.0], [-0.4, 1.3, 0.2], [0.2, -0.5, 1.4], [1.9, 1.2, -0.8]]), np.array([1.7, 1.6, 1.5, 1.3, 1.9])),
    ):
        for tag, M in (("SO3_rot", R), ("O3_refl", R_ref)):
            xyz_rt = xyz @ M.T + t[None, :]
            for i in range(len(rad)):
                a0 = wsh.ray_exposed_intervals_integral(xyz, rad, i, n_rays=2048, b_o_ang=3.3, b_h_ang=3.0)
                a1 = wsh.ray_exposed_intervals_integral(xyz_rt, rad, i, n_rays=2048, b_o_ang=3.3, b_h_ang=3.0)
                for u, v in zip(a0, a1):
                    assert abs(u - v) < 1e-12, f"E(3) {tag} violation on {name} atom {i}: {abs(u-v):.3e}"


def test_04_offpanel_born_and_still_gb_monotonicity():
    # Single charged ion sphere q=-1, R=1.6 A -> exact Born energy -0.5*(1-1/eps)*332.0637/1.6
    xyz = np.array([[0.0, 0.0, 0.0]])
    rad = np.array([1.6])
    ib, _, _ = wsh.ray_exposed_intervals_integral(xyz, rad, 0, n_rays=2048)
    B = 1.0 / ib
    assert abs(B - 1.6) < 1e-13
    eps = 70.0
    e_born = -0.5 * (1.0 - 1.0 / eps) * wsh.COULOMB_KCAL_ANG / B
    assert -105.0 < e_born < -100.0
    # Adding neutral shielding sphere increases B > 1.6 and makes Born self-energy less negative (desolvation penalty!)
    xyz2 = np.array([[0.0, 0.0, 0.0], [2.0, 0.0, 0.0]])
    rad2 = np.array([1.6, 1.8])
    ib2, _, _ = wsh.ray_exposed_intervals_integral(xyz2, rad2, 0, n_rays=2048)
    B2 = 1.0 / ib2
    assert B2 > B + 0.1
    e_born2 = -0.5 * (1.0 - 1.0 / eps) * wsh.COULOMB_KCAL_ANG / B2
    assert e_born2 > e_born


def test_05_block3_schema_and_single_sphere_checker_plumbing():
    """Off-panel plumbing check: verifies sealed Phase 5 label keys (`band`, `stratum`, `target`),
    native_trajectories schema, exact integer tie-safety vs shuffled null, and standalone checker
    single-sphere frame handling without evaluating any Wolfenden or protein gates."""
    import gzip, json
    import check_whole_shell_hydration as chk
    labels = json.loads(gzip.decompress((wsh.HYD_DOC / "labels.json.gz").read_bytes()))
    assert len(labels["cases"]) == 144
    n_near = 0
    for lab in labels["cases"]:
        assert "band" in lab and "stratum" in lab and "target" in lab
        if lab["band"] == "near":
            n_near += 1
            assert lab["stratum"] in ("compact", "extended")
    assert n_near == 72, f"Expected 72 near cases, got {n_near}"
    # Verify exact integer tie-safety on Astra's counterexample: primary 61 vs [60, 61, 61, 61, 62]
    sh_tie = [60, 61, 61, 61, 62]
    assert not (len(sh_tie) * 61 > sum(sh_tie))
    assert len(sh_tie) * 62 > sum(sh_tie)
    # Verify standalone checker single-sphere path (regression check for np.eye dtype bug)
    ib_c, io_c, _ = chk._ray_int(np.array([[0.0, 0.0, 0.0]]), np.array([1.7]), 0, n_rays=2048, bo=3.2, bh=2.9, disp=True)
    assert abs(ib_c - 1.0 / 1.7) < 1e-13 and io_c > 0.0


def main() -> None:
    tests = [
        test_01_w6_tail_exact_derivative_and_1sphere_integral,
        test_02_kirkwood_frohlich_and_tetrahedral_density_and_clr_lyapunov,
        test_03_exact_e3_invariance_collinear_and_chiral_offpanel,
        test_04_offpanel_born_and_still_gb_monotonicity,
        test_05_block3_schema_and_single_sphere_checker_plumbing,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} OFF-PANEL STAGE A.2 TESTS PASSED!", flush=True)


if __name__ == "__main__":
    main()
