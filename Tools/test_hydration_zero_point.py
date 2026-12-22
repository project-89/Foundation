"""Off-Panel Mathematical, Geometric & Physical Test Suite for Stage A.3 (Hydration Zero-Point).

Strictly off-panel: never evaluates Wolfenden Table I amino-acid rankings or Block 3 protein gates.
"""
from __future__ import annotations

import gzip
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import hydration_zero_point as hzp
import check_hydration_zero_point as chk


def test_01_minkowski_2sphere_analytic_and_4sphere_e3_invariance():
    # Exact unequal 2-sphere analytic check
    R2 = np.array([1.8, 2.3])
    d12 = 2.7
    C2 = np.array([[0.0, 0.0, 0.0], [d12, 0.0, 0.0]])
    A2, H2, _, _, chi2 = hzp.exact_union_minkowski_A_H(C2, R2)
    ca1 = (R2[0] ** 2 + d12 ** 2 - R2[1] ** 2) / (2.0 * R2[0] * d12)
    ca2 = (R2[1] ** 2 + d12 ** 2 - R2[0] ** 2) / (2.0 * R2[1] * d12)
    om1, om2 = 2.0 * math.pi * (1.0 + ca1), 2.0 * math.pi * (1.0 + ca2)
    A2_ex = R2[0] ** 2 * om1 + R2[1] ** 2 * om2
    beta12 = math.acos((R2[0] ** 2 + R2[1] ** 2 - d12 ** 2) / (2.0 * R2[0] * R2[1]))
    L12 = 2.0 * math.pi * R2[0] * math.sqrt(1.0 - ca1 ** 2)
    H2_ex = R2[0] * om1 + R2[1] * om2 - 0.5 * beta12 * L12
    assert chi2 == 1 and abs(A2 - A2_ex) < 1e-13 and abs(H2 - H2_ex) < 1e-13

    # 4-sphere triple-overlap full E(3) invariance + independent 3D circle arc-length check!
    C4 = np.array([[0.0, 0.0, 0.0], [1.7, 0.1, -0.2], [0.6, 1.5, 0.3], [0.9, 0.5, 1.4]])
    R4 = np.array([1.7, 1.5, 1.6, 1.4])
    A0, H0, Hs0, Hse0, chi0 = hzp.exact_union_minkowski_A_H(C4, R4)
    Ac, Hc, chic = chk._chk_minkowski(C4, R4)
    assert chi0 == 1 and chic == 1 and abs(A0 - Ac) < 1e-13 and abs(H0 - Hc) < 1e-13

    # Independent direct 3D intersection-circle sampling check on H_seam (verifies partial arcs & branch unwrapping!)
    H_seam_3d = 0.0
    n_ang = 4096
    phis = (2.0 * math.pi / n_ang) * (np.arange(n_ang) + 0.5)
    for i in range(4):
        for j in range(i + 1, 4):
            dv = C4[j] - C4[i]; d = float(np.linalg.norm(dv))
            if d >= R4[i] + R4[j]: continue
            u = dv / d
            ca = (R4[i] ** 2 + d ** 2 - R4[j] ** 2) / (2.0 * R4[i] * d)
            sa = math.sqrt(max(0.0, 1.0 - ca * ca))
            ctr = C4[i] + (R4[i] * ca) * u
            r_circ = R4[i] * sa
            rf = np.array([1.0, 0.0, 0.0]) if abs(u[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
            e1 = np.cross(u, rf); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
            pts = ctr[None, :] + r_circ * (np.cos(phis)[:, None] * e1[None, :] + np.sin(phis)[:, None] * e2[None, :])
            exposed = np.ones(n_ang, dtype=bool)
            for k in range(4):
                if k == i or k == j: continue
                exposed &= (np.sum((pts - C4[k][None, :]) ** 2, axis=1) >= R4[k] ** 2)
            L_ij = (2.0 * math.pi * r_circ) * float(np.mean(exposed))
            beta_ij = math.acos((R4[i] ** 2 + R4[j] ** 2 - d ** 2) / (2.0 * R4[i] * R4[j]))
            H_seam_3d -= 0.5 * beta_ij * L_ij
    assert abs(Hse0 - H_seam_3d) / abs(H_seam_3d) < 1e-3, f"3D seam check mismatch: {Hse0} vs {H_seam_3d}"

    for det_s in (1.0, -1.0):
        for ang in (0.41, 1.37, 2.29):
            Rx = np.array([[1, 0, 0], [0, math.cos(ang), -math.sin(ang)], [0, math.sin(ang), math.cos(ang)]])
            Ry = np.array([[math.cos(1.3 * ang), 0, math.sin(1.3 * ang)], [0, 1, 0], [-math.sin(1.3 * ang), 0, math.cos(1.3 * ang)]])
            M = Rx @ Ry @ np.diag([1.0, det_s, 1.0])
            Ai, Hi, _, _, chii = hzp.exact_union_minkowski_A_H(C4 @ M.T + np.array([3.1, -2.4, 1.9]), R4)
            assert chii == 1 and abs(Ai - A0) < 1e-12 and abs(Hi - H0) < 1e-12

    # Regression tests from Astra R1: (a) 3-ball tunnel chi=0, (b) hollow octahedron void chi=2,
    # (c) 4-ball conditioning reflection test, (d) coincident equal balls!
    C_tri = np.array([[0.0, 0.0, 0.0], [1.8, 0.0, 0.0], [0.9, 0.9 * math.sqrt(3.0), 0.0]])
    assert hzp.exact_ball_union_euler_char(C_tri, np.ones(3)) == 0
    assert chk._chk_euler_char(C_tri, np.ones(3)) == 0
    C_oct = 1.15 * np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
    assert hzp.exact_ball_union_euler_char(C_oct, np.ones(6)) == 2
    assert chk._chk_euler_char(C_oct, np.ones(6)) == 2
    C_a = np.array([[0.14847, 0.32999, -0.32405], [0.72448, 0.19665, 2.93094], [0.06673, 0.37562, -1.05514], [0.51324, 1.70042, 0.46896]])
    R_a = np.array([2.08547, 1.71530, 1.77425, 1.94821])
    Aa0, Ha0, _, _, ca0 = hzp.exact_union_minkowski_A_H(C_a, R_a)
    Aa1, Ha1, _, _, ca1 = hzp.exact_union_minkowski_A_H(C_a * np.array([1.0, -1.0, 1.0]) + np.array([3.7, -2.4, 5.1]), R_a)
    assert ca0 == 1 and ca1 == 1 and abs(Aa0 - Aa1) < 1e-12 and abs(Ha0 - Ha1) < 1e-12
    A_dup, H_dup, _, _, c_dup = hzp.exact_union_minkowski_A_H(np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]), np.array([1.5, 1.5]))
    assert c_dup == 1 and abs(A_dup - 4.0 * math.pi * 1.5 ** 2) < 1e-13 and abs(H_dup - 4.0 * math.pi * 1.5) < 1e-13


def test_02_e2_tail_derivative_and_tt_force_balance():
    b, r0 = 3.55, 3.1
    h = 1e-6
    fd = (hzp.e2_tail_scalar(b, r0 + h) - hzp.e2_tail_scalar(b, r0 - h)) / (2.0 * h)
    ex = -math.exp(-b * r0) * r0 * r0
    assert abs(fd - ex) / abs(ex) < 1e-9
    assert hzp.e2_tail_scalar(b, 2.5) > hzp.e2_tail_scalar(b, 3.5) > 0.0

    # Synthetic pair force balance U'(Rc) == 0 verified numerically by FD
    pair = {"b_ov_inv_bohr": 1.90, "R_contact_ang": 3.25, "C6_au": 48.0}
    fb = hzp.tt_pair_force_balance(pair)
    assert abs(fb["U_prime_contact"]) < 1e-13 and fb["A_kcal"] > 0.0 and fb["U_contact_kcal"] < 0.0
    def _U(r: float) -> float:
        return fb["A_kcal"] * math.exp(-fb["b_ang_inv"] * r) - fb["C6_kcal_A6"] * hzp.tt_damp6(fb["b_ang_inv"] * r) / (r ** 6)
    rc = fb["R_contact_ang"]
    u_fd = (_U(rc + 1e-6) - _U(rc - 1e-6)) / 2e-6
    assert abs(u_fd) < 1e-9 and _U(rc) < _U(rc + 0.1) and _U(rc) < _U(rc - 0.1)


def test_03_grycuk_r6_vs_cfa_born_inequality_and_e3():
    # Off-panel 5-atom chiral molecule: R_vdW <= B_R6 <= B_CFA on every atom, strict < on off-center atoms, full E(3) < 1e-12
    xyz = np.array([[0.0, 0.0, 0.0], [1.5, 0.1, 0.0], [-0.4, 1.3, 0.2], [0.2, -0.5, 1.4], [1.9, 1.2, -0.8]])
    rad = np.array([1.7, 1.6, 1.5, 1.3, 1.8])
    rx, ry, rz = 0.87, 1.53, 2.04
    R = (
        np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
        @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
        @ np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    )
    R_ref = R @ np.diag([1.0, -1.0, 1.0])
    t = np.array([-3.2, 4.7, 1.3])
    for i in range(len(rad)):
        a4, a6 = hzp.ray_born_cfa_and_r6(xyz, rad, i, 2048)
        b_cfa, b_r6 = 1.0 / a4, a6 ** (-1.0 / 3.0)
        assert rad[i] - 1e-12 <= b_r6 <= b_cfa + 1e-12
        assert b_r6 < b_cfa - 1e-4  # strictly tighter on off-center multi-atom molecule
        for M in (R, R_ref):
            a4m, a6m = hzp.ray_born_cfa_and_r6(xyz @ M.T + t[None, :], rad, i, 2048)
            assert abs(a4m - a4) < 1e-12 and abs(a6m - a6) < 1e-12


def test_04_rspt_c1_splice_and_living_vs_frozen_clr_curved():
    kbt, y, rw, g = 0.616, 0.378, 1.5476, 0.09635
    c0 = -kbt * math.log(1.0 - y)
    c1 = 3.0 * y * kbt / (4.0 * math.pi * (1.0 - y) * rw)
    def _W(rm: float) -> float:
        return c0 + c1 * (4.0 * math.pi * rm) + g * (4.0 * math.pi * rm * rm)
    assert abs(_W(0.0) - (-kbt * math.log(1.0 - y))) < 1e-15
    wp_fd = (_W(1e-7) - _W(0.0)) / 1e-7
    wp_ex = 3.0 * y * kbt / ((1.0 - y) * rw)
    assert abs(wp_fd - wp_ex) < 1e-5

    k_b = hzp._solve_clr_eq(5.0 / 6.0, 6.0)
    v_b = hzp._clr_V(k_b, 5.0 / 6.0, 6.0)
    for R_s in hzp.CURVED_RADII_TEST:
        fb = 0.5 * (1.0 - 2.988 / (2.0 * R_s))
        cl = (5.0 / 6.0) * (1.0 - 0.5 * fb)
        kl = hzp._solve_clr_eq(cl, 6.0)
        assert hzp._clr_V(kl, cl, 6.0) - v_b < hzp._clr_V(k_b, cl, 6.0) - v_b


def test_05_tt_shell_1sphere_and_e3():
    xyz1 = np.array([[0.0, 0.0, 0.0]])
    r1 = np.array([3.2])
    io, ih, eo, eh = hzp.ray_tt_shell_integrals(xyz1, r1, 0, 3.5, 3.1, 2048)
    assert abs(io - 4.0 * math.pi * hzp.w6_tail_scalar(3.5, 3.2)) < 1e-13
    assert abs(eo - 4.0 * math.pi * hzp.e2_tail_scalar(3.5, 3.2)) < 1e-13
    # 2-atom collinear E(3) mirror+rot check
    xyz2 = np.array([[0.0, 0.0, 0.0], [1.4, 0.0, 0.0]])
    r2 = np.array([3.0, 2.9])
    a0 = hzp.ray_tt_shell_integrals(xyz2, r2, 0, 3.5, 3.1, 2048)
    M = np.array([[0, -1, 0], [1, 0, 0], [0, 0, -1]], float)
    a1 = hzp.ray_tt_shell_integrals(xyz2 @ M.T + np.array([2.0, -5.0, 1.0]), r2, 0, 3.5, 3.1, 2048)
    assert all(abs(u - v) < 1e-12 for u, v in zip(a0, a1))


def test_06_block3_schema_and_checker_plumbing():
    labels = json.loads(gzip.decompress((hzp.HYD_DOC / "labels.json.gz").read_bytes()))
    assert len(labels["cases"]) == 144
    assert sum(1 for lab in labels["cases"] if lab["band"] == "near") == 72
    sh_tie = [60, 61, 61, 61, 62]
    assert not (len(sh_tie) * 61 > sum(sh_tie))
    assert len(sh_tie) * 62 > sum(sh_tie)
    # Single-sphere checker path
    A1, H1, c1 = chk._chk_minkowski(np.array([[0.0, 0.0, 0.0]]), np.array([1.7]))
    assert c1 == 1 and abs(A1 - 4.0 * math.pi * 1.7 ** 2) < 1e-13 and abs(H1 - 4.0 * math.pi * 1.7) < 1e-13


def main() -> None:
    tests = [
        test_01_minkowski_2sphere_analytic_and_4sphere_e3_invariance,
        test_02_e2_tail_derivative_and_tt_force_balance,
        test_03_grycuk_r6_vs_cfa_born_inequality_and_e3,
        test_04_rspt_c1_splice_and_living_vs_frozen_clr_curved,
        test_05_tt_shell_1sphere_and_e3,
        test_06_block3_schema_and_checker_plumbing,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} OFF-PANEL STAGE A.3 TESTS PASSED!", flush=True)


if __name__ == "__main__":
    main()
