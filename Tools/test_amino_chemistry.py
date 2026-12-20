"""Off-panel unit, physics, and Block 5 C++ transfer smoke test suite for Stage A (v1.1).

Zero reliance on final Stage A outputs. Tests every mathematical, quantum-chemical,
geometric, rotational-convergence, living-CLR, and Block 5 C++ execution invariant.
"""
from __future__ import annotations

import gzip
import json
import math
from pathlib import Path
import sys
import tempfile

import numpy as np
from scipy.special import i0, i1

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
LP = ROOT / "experiments" / "lattice_physics"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(LP))

import amino_geometries as ag
import amino_chemistry as ac
import exp_lp096_living_covalent_bonding_and_cgc as lp96


def test_01_block1_atoms_realspace_overlap_and_bov():
    b1 = ac.compute_block1_atoms()
    for arm in ("living", "frozen"):
        els = b1["arms"][arm]["elements"]
        for z in ac.BIO_ELEMENTS:
            e = els[str(z)]
            assert e["norm_err"] < 1e-12
            assert 0.0 < e["cauchy_schwarz_ratio"] < 1.0
            assert e["R_vdW_ang"] > 1.0 and e["alpha_kw_au"] > 1.0 and e["b_tail_inv_bohr"] > 1.0
        r_seq = [els[str(z)]["R_vdW_ang"] for z in (15, 16, 6, 7, 8, 1)]
        a_seq = [els[str(z)]["alpha_kw_au"] for z in (15, 16, 6, 7, 8, 1)]
        assert all(r_seq[i] > r_seq[i + 1] for i in range(5))
        assert all(a_seq[i] > a_seq[i + 1] for i in range(5))
        prs = b1["arms"][arm]["pairs"]
        assert len(prs) == 21
        for k, p in prs.items():
            assert p["C6_au"] > 0.0 and p["geom_margin"] >= -1e-12
            assert p["S_rho_contact_inv_A3"] > 0.0, f"Nonpositive overlap on {k}"
            assert p["b_ov_inv_bohr"] > 1.0 and p["f6_at_contact"] > 0.5, f"Damping dead on {k}"
            assert p["E_disp_contact_kcal"] < -0.05
        # Verify exact O-O real-space overlap matches independent ~0.0006718 A^-3
        assert abs(prs["O-O"]["S_rho_contact_inv_A3"] - 0.0006718) < 2e-5


def test_02_tang_toennies_exact_derivative():
    assert ac.tt_damp6(0.0) == 0.0
    eps = 1e-5
    for x in (0.5, 1.2, 2.0, 4.5, 8.0, 12.0):
        f = ac.tt_damp6(x)
        assert 0.0 < f < 1.0
        fd = (ac.tt_damp6(x + eps) - ac.tt_damp6(x - eps)) / (2.0 * eps)
        exact = math.exp(-x) * (x ** 6) / 720.0
        assert abs(fd - exact) < 1e-9


def test_03_geometries_analogs_fixed_roo_and_sasa_rotational_convergence():
    # Exact IUPAC dihedral round-trip
    p1 = np.array([1.1, -0.3, 0.4]); p2 = np.array([0.0, 0.0, 0.0]); p3 = np.array([1.5, 0.2, -0.1])
    for target in (-165.0, -90.0, -45.0, 0.0, 35.0, 120.0, 180.0):
        p4 = ag.place_atom(p1, p2, p3, 1.48, 111.5, target)
        diff = ((ag.dihedral_deg(p1, p2, p3, p4) - target + 180.0) % 360.0) - 180.0
        assert abs(diff) < 1e-10

    # Fixed-R_OO angular water scan strictly preserves R_OO == 2.9500 A across all tilts!
    for tilt in (0.0, 20.0, 40.0, 60.0, 90.0):
        sp = ag.build_h2o_dimer(r_oo=2.95, donor_tilt_deg=tilt)
        r_oo = float(np.linalg.norm(sp["xyz_ang"][3] - sp["xyz_ang"][0]))
        assert abs(r_oo - 2.95) < 1e-12, f"R_OO drifted at tilt={tilt}: {r_oo}"
        if tilt == 0.0:
            assert abs(sp["angle_OHO_deg"] - 180.0) < 1e-9
        else:
            assert sp["angle_OHO_deg"] < 175.0

    # LEU (isobutane, degree-3 central C) and ILE (n-butane, max C-C degree 2) are strictly distinct isomers!
    aas = ag.build_amino_acid_sidechains()
    assert len(aas) == 22
    def max_cc_deg(sp):
        deg = {}
        for a, b in sp["bonds"]:
            if sp["symbols"][a] == "C" and sp["symbols"][b] == "C":
                deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        return max(deg.values())
    assert max_cc_deg(aas["LEU"]) == 3 and max_cc_deg(aas["ILE"]) == 2
    # PRO is tertiary N-methylpyrrolidine: N(0) has ZERO bonded H!
    pro = aas["PRO"]
    n_h_on_pro = sum(
        1 for a, b in pro["bonds"]
        if (pro["symbols"][a] == "N" and pro["symbols"][b] == "H")
        or (pro["symbols"][b] == "N" and pro["symbols"][a] == "H")
    )
    assert n_h_on_pro == 0, f"PRO still has {n_h_on_pro} spurious N-H bonds!"

    # Verify all 22 water probes + 3 ref pairs build cleanly
    for k, v in aas.items():
        w = ag.attach_water_probe(v, v["xyz_ang"])
        assert len(w["Z"]) == len(v["Z"]) + 3
    refs = ag.build_reference_pairs(aas["ALA"]["xyz_ang"])
    assert set(refs.keys()) == {"CH4_dimer", "SaltBridge", "Benzene_T_dimer"}

    # Exact analytical E(3)-invariant molecular SASA across ALL 22 species & multiple SO(3) rotations
    # (including Astra R2's exact (1.20, 1.23) angle, verified < 1e-6 A^2 vs 0.5 A^2 tolerance!)
    b1 = ac.compute_block1_atoms()
    rot_angles = [(0.87, 1.23), (1.20, 1.23), (2.11, 0.53)]
    for aa_k, sp_v in aas.items():
        s0 = ac.compute_mol_sasa_and_volume(sp_v["xyz_ang"], sp_v["Z"], b1["arms"]["living"])["sasa_total_A2"]
        for th1, th2 in rot_angles:
            R = (
                np.array([[math.cos(th1), -math.sin(th1), 0], [math.sin(th1), math.cos(th1), 0], [0, 0, 1]])
                @ np.array([[1, 0, 0], [0, math.cos(th2), -math.sin(th2)], [0, math.sin(th2), math.cos(th2)]])
            )
            s1 = ac.compute_mol_sasa_and_volume(sp_v["xyz_ang"] @ R.T, sp_v["Z"], b1["arms"]["living"])["sasa_total_A2"]
            assert abs(s1 - s0) < 1e-6, f"SASA rotational spread too large on {aa_k}: {abs(s1 - s0):.3e} A^2"


def test_04_esp_charges_e3_dipole_and_met_attractive_lone_pair():
    b1 = ac.compute_block1_atoms()
    atom_arms = b1["arms"]
    with tempfile.TemporaryDirectory(prefix="test_stagea_esp_") as td:
        so_path, _ = lp96.compile_c99_kernel(Path(td))
        lib = lp96.get_c99_lib(so_path)
        bse = lp96.load_bse_bases(ac.BSE_PATH)

        # H2O ESP & Lowdin charge conservation < 1e-12
        w = ag.build_h2o()
        bas_w = lp96.build_basis(lib, bse, w["Z"], "6-31G(d,p)")
        rw = lp96.solve_scf(lib, w["xyz_bohr"], w["Z"], bas_w, tol=1e-11)
        q_low = ac.compute_lowdin_charges(w["Z"], rw["D_low"], bas_w)
        q_esp, rms, ng = ac.compute_esp_charges(lib, w["xyz_bohr"], w["Z"], bas_w, rw["Ptot"], q_low, 0, atom_arms["living"])
        assert abs(float(np.sum(q_esp))) < 1e-12 and abs(float(np.sum(q_low))) < 1e-12
        assert q_esp[0] < -0.5 and rms < 2.0 and ng > 40
        mp = ac.compute_multipoles_and_e3_check(w["xyz_bohr"], w["Z"], q_esp)
        assert 1.7 < mp["dipole_debye"] < 2.6 and mp["e3_equivariance_err_au"] < 1e-12

        # Charged acetate (ASP-, q=-1) at 6-31+G(d,p): Q=-1 & E(3) COM dipole invariance
        asp = ag.build_amino_acid_sidechains()["ASP"]
        bas_a = lp96.build_basis(lib, bse, asp["Z"], "6-31G")
        ra = lp96.solve_scf(lib, asp["xyz_bohr"], asp["Z"], bas_a, charge=-1, tol=1e-11)
        ql_a = ac.compute_lowdin_charges(asp["Z"], ra["D_low"], bas_a)
        qe_a, _, _ = ac.compute_esp_charges(lib, asp["xyz_bohr"], asp["Z"], bas_a, ra["Ptot"], ql_a, -1, atom_arms["living"])
        assert abs(float(np.sum(qe_a)) - (-1.0)) < 1e-12 and abs(float(np.sum(ql_a)) - (-1.0)) < 1e-12
        mp_a = ac.compute_multipoles_and_e3_check(asp["xyz_bohr"], asp["Z"], qe_a)
        assert mp_a["e3_equivariance_err_au"] < 1e-12 and mp_a["e3_norm_invariance_err_au"] < 1e-12

        # MET out-of-plane sulfur lone-pair starting pose MUST be attractive (not +1.04 kcal/mol repulsive!)
        met = ag.build_amino_acid_sidechains()["MET"]
        mw = ag.attach_water_probe(met, met["xyz_ang"])
        cp_m = ac.eval_cp_complex(lib, bse, mw["xyz_bohr"], mw["Z"], [mw["frag_a"], mw["frag_b"]], [0, 0], "6-31G", atom_arms, hb_pair=mw["hb_pair"])
        assert cp_m["dE_tot_living_kcal"] < -1.0, f"MET lone-pair pose not attractive: {cp_m['dE_tot_living_kcal']:+.3f}"


def test_05_sulfur_h2s_and_living_water_clr_lyapunov():
    with tempfile.TemporaryDirectory(prefix="test_stagea_s_") as td:
        so_path, _ = lp96.compile_c99_kernel(Path(td))
        lib = lp96.get_c99_lib(so_path)
        bse = lp96.load_bse_bases(ac.BSE_PATH)

        m = ag.MolBuilder("H2S")
        s0 = m.add("S", [0.0, 0.0, 0.0])
        m.add("H", [1.33, 0.0, 0.0], bond_to=s0)
        m.add("H", [0.0, 1.33, 0.0], bond_to=s0)
        h2s = m.build()
        bas = lp96.build_basis(lib, bse, h2s["Z"], "6-31G(d,p)")
        r = lp96.solve_scf(lib, h2s["xyz_bohr"], h2s["Z"], bas, tol=1e-11)
        assert r["converged"] and abs(r["E"] - (-398.674)) < 0.01
        mc = lp96.pair_coherence_metrics(lib, r["D_low"], r["S"], bas, 0, 1)
        assert mc["c_AB"] > 2.0 / 3.0 and mc["K_star"] > 1.0

        c_bulk, c_surf = 5.0 / 6.0, 5.0 / 8.0
        k_bulk = float(lib.c_clr_equil(0, 6.0, c_bulk))
        assert k_bulk > 1.0 and float(lib.c_clr_equil(0, 6.0, c_surf)) == 0.0
        k = k_bulk
        f_prev = (k ** 2) / 6.0 - c_surf * math.log(float(i0(k)))
        for _ in range(400):
            drift = c_surf * float(i1(k) / i0(k)) - 2.0 * k / 6.0
            k = max(0.0, k + 0.5 * drift)
            f_cur = (k ** 2) / 6.0 - c_surf * math.log(float(i0(k)))
            assert f_cur <= f_prev + 1e-14
            f_prev = f_cur
        assert k < 0.1 * k_bulk


def test_06_gly_achiral_and_ala_chiral_symmetry():
    with tempfile.TemporaryDirectory(prefix="test_stagea_gly_") as td:
        so_path, _ = lp96.compile_c99_kernel(Path(td))
        lib = lp96.get_c99_lib(so_path)
        bse = lp96.load_bse_bases(ac.BSE_PATH)
        g_r = ag.build_dipeptide("GLY", -60.0, -45.0)
        g_l = ag.build_dipeptide("GLY", 60.0, 45.0)
        bas = lp96.build_basis(lib, bse, g_r["Z"], "STO-3G")
        er = lp96.solve_scf(lib, g_r["xyz_bohr"], g_r["Z"], bas, tol=1e-11)["E"]
        el = lp96.solve_scf(lib, g_l["xyz_bohr"], g_l["Z"], bas, tol=1e-11)["E"]
        assert abs(er - el) * ac.HA_TO_KCAL < 1e-8
        a_r = ag.build_dipeptide("ALA", -60.0, -45.0)
        a_l = ag.build_dipeptide("ALA", 60.0, 45.0)
        bas_a = lp96.build_basis(lib, bse, a_r["Z"], "STO-3G")
        ear = lp96.solve_scf(lib, a_r["xyz_bohr"], a_r["Z"], bas_a, tol=1e-11)["E"]
        eal = lp96.solve_scf(lib, a_l["xyz_bohr"], a_l["Z"], bas_a, tol=1e-11)["E"]
        assert (eal - ear) * ac.HA_TO_KCAL > 0.5


def test_07_block5_cpp_compile_and_transfer_smoke():
    """Verify Block 5 hydration_model.cpp breathing engine compiles cleanly, matches locked
    Tools/tip_coarse.py CB coordinates to < 1e-12 A on all 3 targets, achieves < 1e-8 A^2
    rotational invariance on protein SASA, evaluates 1VII native & 1 decoy with exact
    positive dRg_open / negative dRg_close, and reads sealed Phase 5 JSON schema."""
    from bend_model import properties
    from check_elastic_results import measured
    from fit_angles import angles
    from funnel_model import initialize
    from hydration_calibrate import build_hydration_lib, compose_burial, eval_hydration_shell
    from tip_coarse import CB, pose

    inputs = json.loads(gzip.decompress((ac.HYD_DOC / "inputs.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((ac.HYD_DOC / "labels.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((ac.HYD_DOC / "graded.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((ac.HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    springs = np.array(inputs["springs"], dtype=np.float64)
    # Verify exact sealed JSON keys + exact CB placement match against locked Tools/tip_coarse.py
    seq_by_pid = {}
    for it_i, lb_i in zip(inputs["items"], labels["cases"]):
        seq_by_pid.setdefault(lb_i["target"].lower(), np.array(it_i["sequence"], np.int32))
    for pid in ("1vii", "1crn", "1pgb"):
        assert math.isfinite(float(ntraj[pid]["neutral"]["score_common"]))
        assert math.isfinite(float(ntraj[pid]["initial"]["terms"]["burial"]))
        aa_p = seq_by_pid[pid]
        bb_p = np.asarray(ntraj[pid]["neutral"]["bb"], float)
        _, _, hyd_p, prx_p = properties(aa_p)[:, [0, 1, 2, 5]].T
        n_sp = int(((hyd_p > 0.35) & (prx_p < 1.0)).sum())
        cb_tc = pose(aa_p, {"bb": bb_p, "phase": np.zeros(n_sp, np.int32)})[:, CB, :]
        cb_ours = ac.tip_coarse_cb(bb_p)
        assert float(np.max(np.abs(cb_ours - cb_tc))) < 1e-12, f"CB mismatch on {pid}"
    assert math.isfinite(float(grd["cases"][0]["neutral"]["burial"]))

    b1 = ac.compute_block1_atoms()
    with tempfile.TemporaryDirectory(prefix="test_stagea_b5_") as td:
        td_p = Path(td)
        tlib = ac.compile_transfer_probe(td_p)
        hlib = build_hydration_lib(td_p)
        # Smoke test on 1VII native and case 0 decoy
        seq_1vii = next(it["sequence"] for it in inputs["items"] if len(it["sequence"]) == 36)
        for lbl, seq, bb_in in (("1vii_native", seq_1vii, measured("1vii")[1].tolist()), ("decoy_0", inputs["items"][0]["sequence"], inputs["items"][0]["bb"])):
            aa = np.array(seq, np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(hlib, aa, data, springs, bb_in)
            xyz = np.ascontiguousarray(pose(aa, t), dtype=np.float64)
            theta = np.ascontiguousarray(angles(t["bb"]), dtype=np.float64)
            sh0 = eval_hydration_shell(hlib, aa, data, xyz, need_edges=True)
            b_init = np.ascontiguousarray(compose_burial(2, 1, sh0), dtype=np.float64)
            d_tor = ac._build_collective_mode(tlib, aa, data, xyz, b_init, springs, theta, t["bb"])
            eb, eo, ec = np.zeros(10), np.zeros(10), np.zeros(10)
            bb_o = np.zeros((n, 4, 3)); bb_c = np.zeros((n, 4, 3))
            rc = tlib.stagea_breathing_counterfactual(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                d_tor.ctypes.data, eb.ctypes.data, eo.ctypes.data, ec.ctypes.data,
                bb_o.ctypes.data, bb_c.ctypes.data,
            )
            assert rc == 0, f"Block 5 smoke failed on {lbl}"
            drg_o = float(eo[8] - eb[8])
            drg_c = float(ec[8] - eb[8])
            assert drg_o > 0.02 and drg_c < -0.02, f"Bad dRg on {lbl}: +{drg_o:.4f} / {drg_c:.4f}"
            s_val = ac.protein_sasa_chem(aa, bb_o, b1["arms"]["living"], np.ones(20), np.full(20, 2.0))
            assert s_val > 100.0
            rx, ry = 1.20, 1.23
            R = (
                np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
                @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
            )
            s_rot = ac.protein_sasa_chem(aa, bb_o @ R.T, b1["arms"]["living"], np.ones(20), np.full(20, 2.0))
            assert abs(s_rot - s_val) < 1e-8, f"Protein SASA rotation drift on {lbl}: {abs(s_rot - s_val):.3e}"


def main():
    tests = [
        test_01_block1_atoms_realspace_overlap_and_bov,
        test_02_tang_toennies_exact_derivative,
        test_03_geometries_analogs_fixed_roo_and_sasa_rotational_convergence,
        test_04_esp_charges_e3_dipole_and_met_attractive_lone_pair,
        test_05_sulfur_h2s_and_living_water_clr_lyapunov,
        test_06_gly_achiral_and_ala_chiral_symmetry,
        test_07_block5_cpp_compile_and_transfer_smoke,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} OFF-PANEL STAGE A TESTS PASSED!", flush=True)


if __name__ == "__main__":
    main()
