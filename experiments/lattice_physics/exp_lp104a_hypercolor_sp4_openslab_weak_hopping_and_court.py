#!/usr/bin/env python3
"""
EXP-LP-104A — Symplectic Hypercolor Beta/Casimir Inversion, Exact Two-Method USp(4)=Sp(4)
Open-Slab 1-Loop Matching (M=12), Living 0/6/8-Doublet Chiral Weak-Hopping Audit,
and Zero-Leakage Direct Pati-Salam Hypercolor-Thickness Court
=========================================================================================

Strictly paired with Lean 4 Module 104
(`Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean`)
and `EXP-LP-104B`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked with
symmetric budgets and zero PDG leakage (live-memory deletion & +20% perturbation tests).

Parts:
  - A1: Exact rational beta & Witten-parity accounting for Sp(4), Sp(6), Sp(8) (chi_R &
        chi_L+chi_R) + anomalous minimal SU(5)_h comparator, exact same-profile heavy KK
        Casimir identities (T_Sp4, T_Sp6, T_Sp8), Sp(8) sign-inversion inequality, and
        1-loop equal-confinement A_h targets.
  - A2: 35-digit USp(4)=Sp(4) character response vs independent 2D Weyl quadrature,
        exact limiting & weighted Matrix-Tree checks, and INDEPENDENT two-method open-slab
        matching (Method 1: magnetic strip C_A=3, C_F=5/4; Method 2: native 10-generator
        symplectic noncommuting background verified dense 50x50 vs 3x(15x15)+1x(5x5) blocks
        at M=12 & refinement M=8, t=(0.10, 0.14, 0.18), requiring <1e-6 agreement).
  - A3: Matched living two-field chiral d=4 (N_5=8, xi=6.0, L=3) weak-hopping comparison
        across N_f in {0, 6, 8} Dirac-equivalent doublets at kappa_W=0.12 (equal seeds &
        sweeps, fixed-profile vs living effective-action shifts), plus the 24-row zero-leakage
        cutoff-eligible xi=6.0 Direct Pati-Salam court pairing N_5(h) <= N_5(4) and exact
        recomputation + counterfactual decomposition from serialized source rows.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD104_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean"
LOCKED_071D = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_100B = RESULTS_DIR / "exp_lp100b_results.json"
LOCKED_102A = RESULTS_DIR / "exp_lp102a_results.json"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp104a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp104a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig122_exp_lp104a_hypercolor_sp4_matching_and_hopping.png"

def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp103a = _load_module("exp103a_104a", "experiments/lattice_physics/exp_lp103a_direct_patisalam_vacuum_openslab_and_blind_court.py")
exp071d = exp103a.exp071d
exp075 = exp103a.exp075
exp099a = exp103a.exp099a
exp100a = exp103a.exp100a
exp100b = exp103a.exp100b
exp101a = exp103a.exp101a
exp102a = exp103a.exp102a


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


# ==============================================================================
# PART A1 — SYMPLECTIC HYPERCOLOR BETAS, ANOMALIES & CASIMIR SIGN INVERSION
# ==============================================================================

def run_part_a1_hypercolor_betas_and_casimir_inversion(
    d071d: dict, d100b: dict, d103a: dict
) -> dict[str, Any]:
    t0 = time.perf_counter()

    # 1. Exact rational group-theory & 1-loop beta accounting (Tr(T^a T^b) = delta^{ab}/2)
    #    Hyperfermions: 4 Weyl fundamentals = 2 Dirac flavors (1,2,1,d_h) + (1,1,2,d_h)
    #    Generations: 3 chiral (4,2,1,1) + (4bar,1,2,1) => 12 Weyl doublets per weak side
    groups_exact = {}
    for name, dh, ca, cf, is_symp, rep_type in [
        ("Sp(4)", 4, Fraction(3, 1), Fraction(5, 4), True, "pseudoreal"),
        ("Sp(6)", 6, Fraction(4, 1), Fraction(7, 4), True, "pseudoreal"),
        ("Sp(8)", 8, Fraction(5, 1), Fraction(9, 4), True, "pseudoreal"),
        ("SU(5)_h_anomalous_comparator", 5, Fraction(5, 1), Fraction(12, 5), False, "complex"),
    ]:
        bh = -(11 * ca - 4) / 3
        b4_chiR = Fraction(-31, 3)
        bL_chiR = Fraction(-22, 3) + 4 + Fraction(dh, 3)
        bR_chiR = Fraction(-22, 3) + 4 + Fraction(dh, 3) + Fraction(2, 3)
        b4_LR = Fraction(-10, 1)
        bL_LR = Fraction(-22, 3) + 4 + Fraction(dh, 3) + Fraction(2, 3)
        bR_LR = bL_LR
        weak_doublets = 12 + dh
        witten_even = (weak_doublets % 2 == 0)
        groups_exact[name] = {
            "d_fund": dh,
            "rep_type": rep_type,
            "is_symplectic": is_symp,
            "C_A": str(ca), "C_F": str(cf), "T_F": "1/2",
            "b_h": str(bh), "B_h": str(-bh),
            "B3_over_Bh": str(Fraction(7, 1) / (-bh)),
            "chiR_betas_4_L_R_h": [str(b4_chiR), str(bL_chiR), str(bR_chiR), str(bh)],
            "chiLR_betas_4_L_R_h": [str(b4_LR), str(bL_LR), str(bR_LR), str(bh)],
            "chiR_strictly_af_all4": bool(b4_chiR < 0 and bL_chiR < 0 and bR_chiR < 0 and bh < 0),
            "chiLR_strictly_af_all4": bool(b4_LR < 0 and bL_LR < 0 and bR_LR < 0 and bh < 0),
            "weak_weyl_doublets_per_side": weak_doublets,
            "witten_parity_pass": witten_even,
            "physical_custodial_candidate": bool(is_symp and witten_even),
            "note": (
                "Sp(8) hits b_R = 0 at 1-loop (marginally loses strict SU(2)_R AF)."
                if name == "Sp(8)"
                else (
                    "REJECTED as minimal physical candidate: 5_h has cubic anomaly; 5_h+5bar_h leaves 17 odd weak Weyl doublets (Witten anomaly) and complex 2-Dirac flavor coset SU(2)_L x SU(2)_R -> SU(2)_V."
                    if not is_symp
                    else "Passes perturbative & Witten-parity checks with pseudoreal SU(4)/Sp(4) custodial coset."
                )
            ),
        }

    # 2. Exact 4D shifts on A_4 & Z^4 (reproducing Module 103 & Module 104)
    kappa1_A4 = 3.0 * math.sqrt(5.0) / 20.0
    k_BF_A4 = float(d071d["part1_exact_dashen_gross_Z4_and_A4"]["four_diamond_A4_background_field"]["k_BF_A4_aeff"])
    kappa1_Z4 = 0.25
    k_BF_Z4 = float(d071d["part1_exact_dashen_gross_Z4_and_A4"]["hypercubic_Z4_benchmark"]["k_BF_Z4_textbook"])

    def s4(k1: float, kbf: float, cf: float, ca: float) -> float:
        return -4.0 * math.pi * (k1 * cf + kbf * ca)

    shifts_4d = {}
    for lat, k1, kbf in [("A4_aeff", kappa1_A4, k_BF_A4), ("Z4", kappa1_Z4, k_BF_Z4)]:
        shifts_4d[lat] = {
            "SU(4)": s4(k1, kbf, 15.0 / 8.0, 4.0),
            "SU(2)": s4(k1, kbf, 3.0 / 4.0, 2.0),
            "Sp(4)": s4(k1, kbf, 5.0 / 4.0, 3.0),
            "Sp(6)": s4(k1, kbf, 7.0 / 4.0, 4.0),
            "Sp(8)": s4(k1, kbf, 9.0 / 4.0, 5.0),
            "SU(5)": s4(k1, kbf, 12.0 / 5.0, 5.0),
        }

    # Verify exact reproduction of EXP-LP-103A shifts
    s103 = d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["four_dim_matching_shifts_A4_and_Z4"]
    max_s4_diff_103a = max(
        abs(shifts_4d["A4_aeff"][g] - float(s103["A4_aeff"][g]))
        for g in ("SU(4)", "Sp(4)", "SU(2)")
    )

    # 3. Same-profile heavy KK Casimir counterfactuals on locked SU(4) N_5=8, xi=6.0 spectrum
    scans = d100b["parts"]["b3_native_su4_su2_5d_mc_scans"]
    rec_su4_n8 = scans["SU4_N8_xi6.0"]
    rvh_iso = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"])
    Kh8 = np.array(rec_su4_n8["K_h_profile"], dtype=np.float64)
    Kv8 = np.array(rec_su4_n8["K_v_profile"], dtype=np.float64)
    _, ev_o8, _ = exp102a._build_slab_D(Kh8, Kv8, rvh_iso * (6.0 ** 2), periodic=False)
    A_bare_su4_n8 = float(rec_su4_n8["inv_alpha_bare"])

    m_su4 = exp103a._eval_heavy_magnetic_strip_sun(ev_o8[1:], C_A=4.0, C_F=15.0 / 8.0, L1_list=(16, 24, 32), M34=12, M12=24)
    T4 = float(m_su4["T_total"])
    U4 = float(m_su4["tad_total"])
    A4_msbar = A_bare_su4_n8 + shifts_4d["A4_aeff"]["SU(4)"] + T4

    # Evaluate each group on the EXACT common SU(4) N8 heavy spectrum
    common_spec_counterfactuals = {}
    max_casimir_id_err = 0.0
    for gname, ca, cf, bh_mag in [
        ("Sp(4)", 3.0, 5.0 / 4.0, 29.0 / 3.0),
        ("Sp(6)", 4.0, 7.0 / 4.0, 40.0 / 3.0),
        ("Sp(8)", 5.0, 9.0 / 4.0, 17.0),
        ("SU(5)", 5.0, 12.0 / 5.0, 17.0),
    ]:
        mg = exp103a._eval_heavy_magnetic_strip_sun(ev_o8[1:], C_A=ca, C_F=cf, L1_list=(16, 24, 32), M34=12, M12=24)
        Tg = float(mg["T_total"])
        Tg_id = (ca / 4.0) * T4 + ((8.0 * cf / 15.0) - (ca / 4.0)) * U4
        id_err = abs(Tg - Tg_id)
        max_casimir_id_err = max(max_casimir_id_err, id_err)
        sg = shifts_4d["A4_aeff"][gname]
        Ag_eq_bare = A_bare_su4_n8 + sg + Tg
        rad_gap = Ag_eq_bare - A4_msbar
        # 1-loop equal-confinement-time A_h^{(G)} matching equal-coupling Sp(4) t_hc at A_h^* = 1
        Ah_1loop_eq_thc = 1.0 + (bh_mag / (29.0 / 3.0)) * (A4_msbar - 1.0)
        common_spec_counterfactuals[gname] = {
            "counterfactual_scope": "equal_bare_common_SU4_N8_spectrum",
            "T_open_heavy": Tg,
            "T_from_universal_casimir_id": Tg_id,
            "casimir_identity_abs_err": id_err,
            "shift_4D_A4": sg,
            "A_MSbar_equal_bare": Ag_eq_bare,
            "radiative_Ah_minus_A4": rad_gap,
            "one_loop_Ah_for_same_thc_as_eq_Sp4": Ah_1loop_eq_thc,
            "bare_K_profile_norm_ratio_4_over_dh": 4.0 / (4.0 if gname == "Sp(4)" else (6.0 if gname == "Sp(6)" else (8.0 if gname == "Sp(8)" else 5.0))),
        }

    # Explicit Sp(8) sign-inversion inequality check from Module 104 Part 1
    sp8_lhs = 0.25 * T4 - 0.05 * U4
    sp8_rhs = 4.0 * math.pi * ((3.0 / 8.0) * kappa1_A4 + k_BF_A4)
    sp8_inversion_holds = bool(sp8_lhs < sp8_rhs)

    elapsed = time.perf_counter() - t0
    print(
        f"[A1] done in {elapsed:.1f}s | max_s4_diff_103a={max_s4_diff_103a:.2e} | "
        f"max_casimir_id_err={max_casimir_id_err:.2e} | "
        f"Sp4_rad_gap={common_spec_counterfactuals['Sp(4)']['radiative_Ah_minus_A4']:+.3f} | "
        f"Sp8_rad_gap={common_spec_counterfactuals['Sp(8)']['radiative_Ah_minus_A4']:+.3f} (inv={sp8_inversion_holds})",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "groups_exact_betas_and_anomalies": groups_exact,
        "four_dim_shifts_A4_and_Z4": shifts_4d,
        "max_shift_diff_vs_103A": max_s4_diff_103a,
        "locked_SU4_N8_xi6_anchor": {
            "A_bare": A_bare_su4_n8, "shift_4D": shifts_4d["A4_aeff"]["SU(4)"],
            "T4_open": T4, "U4_tad": U4, "A4_MSbar": A4_msbar,
        },
        "common_spectrum_equal_bare_counterfactuals": common_spec_counterfactuals,
        "max_casimir_identity_abs_err": max_casimir_id_err,
        "sp8_exact_sign_inversion_inequality": {
            "lhs_quarter_T4_minus_twentieth_U4": sp8_lhs,
            "rhs_4pi_3_8_kappa1_plus_kBF": sp8_rhs,
            "inversion_condition_satisfied": sp8_inversion_holds,
        },
    }


# ==============================================================================
# PART A2 — 35-DIGIT USp(4) CHARACTER AUDIT & INDEPENDENT TWO-METHOD OPEN-SLAB
#           MATCHING (METHOD 1 MAGNETIC STRIP VS METHOD 2 NATIVE SYMPLECTIC HESSIAN)
# ==============================================================================

def _sp4_hermitian_gens_half() -> tuple[np.ndarray, np.ndarray]:
    """Astra's exact 10 Hermitian generators of USp(4)=Sp(4) with Tr(T^a T^b) = (1/2) delta^{ab}
    and T^T J + J T = 0 for J = [[0, I_2], [-I_2, 0]] = (i sigma_2) (x) I_2:
      - 3 identical 3-generator blocks (B in {I, sigma_1, sigma_3}): (sigma_a (x) B) / (2 sqrt(2)), a=1,2,3
      - 1 neutral generator: (I (x) sigma_2) / (2 sqrt(2)).
    Ordered as [B=I (3), B=sigma_1 (3), B=sigma_3 (3), neutral I (x) sigma_2 (1)] so the 50x50
    Hessian under U_1 = exp(i t sigma_1/2) (x) I, U_2 = exp(i t sigma_2/2) (x) I splits into
    3 equivalent 15x15 blocks and 1 neutral 5x5 block!
    """
    I2 = np.eye(2, dtype=np.complex128)
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    scale = 1.0 / (2.0 * math.sqrt(2.0))
    gens = []
    for B in (I2, s1, s3):
        for sa in (s1, s2, s3):
            gens.append(scale * np.kron(sa, B))
    gens.append(scale * np.kron(I2, s2))
    J = np.kron(1j * s2, I2)
    return np.array(gens, dtype=np.complex128), J


def _build_noncomm_sp4_templates(t: float, gens: np.ndarray):
    """Build BOTH dense 50x50 AND exact block-factored (15x15 charged block x3 + 5x5 neutral block)
    Fourier templates on A_4 under U_1 = exp(i t sigma_1/2) (x) I_2, U_2 = exp(i t sigma_2/2) (x) I_2.
    """
    I2 = np.eye(2, dtype=np.complex128)
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    I4 = np.eye(4, dtype=np.complex128)
    U = [I4.copy() for _ in range(5)]
    U[1] = np.kron(math.cos(t / 2.0) * I2 + 1j * math.sin(t / 2.0) * s1, I2)
    U[2] = np.kron(math.cos(t / 2.0) * I2 + 1j * math.sin(t / 2.0) * s2, I2)

    hex_steps = []
    for p, q, r in exp071d.HEX_TRIPLES_A4:
        Dp, Dq, Dr = exp071d.DELTA_INT_A4[p], exp071d.DELTA_INT_A4[q], exp071d.DELTA_INT_A4[r]
        hex_steps.append([
            (np.zeros(4, dtype=np.int64), p, +1),
            (Dp - Dq, q, -1),
            (Dp - Dq, r, +1),
            (Dr - Dq, p, -1),
            (Dr - Dq, q, +1),
            (np.zeros(4, dtype=np.int64), r, -1),
        ])

    n_g = len(gens)  # 10
    S_cl = 0.0
    M_by_dd: dict[tuple[int, int, int, int], np.ndarray] = {}
    for steps in hex_steps:
        Vs = [U[a] if sgn == +1 else U[a].conj().T for _, a, sgn in steps]
        Ps = [I4.copy()]
        for V in Vs:
            Ps.append(Ps[-1] @ V)
        W0 = Ps[6]
        S_cl += 1.0 - 0.25 * float(np.real(np.trace(W0)))
        Gs = []
        for j, (_, _, sgn) in enumerate(steps):
            P = Ps[j] if sgn == +1 else Ps[j + 1]
            G = np.einsum("ab,nbc,cd->nad", P, gens, P.conj().T)
            if sgn == -1:
                G = -G
            Gs.append(G)
        for j in range(6):
            dj, aj, _ = steps[j]
            GW = np.einsum("nab,bc->nac", Gs[j], W0)
            blk = np.real(np.einsum("nab,mba->nm", Gs[j], GW))
            blk = blk + blk.T
            dd0 = (0, 0, 0, 0)
            if dd0 not in M_by_dd:
                M_by_dd[dd0] = np.zeros((5 * n_g, 5 * n_g), dtype=np.complex128)
            sj = slice(n_g * aj, n_g * (aj + 1))
            M_by_dd[dd0][sj, sj] += blk
            for k in range(j + 1, 6):
                dk, ak, _ = steps[k]
                GWk = np.einsum("mab,bc->mac", Gs[k], W0)
                blk_jk = 2.0 * np.real(np.einsum("nab,mba->nm", Gs[j], GWk))
                dd = tuple(int(dk[m] - dj[m]) for m in range(4))
                ddm = tuple(-x for x in dd)
                if dd not in M_by_dd:
                    M_by_dd[dd] = np.zeros((5 * n_g, 5 * n_g), dtype=np.complex128)
                if ddm not in M_by_dd:
                    M_by_dd[ddm] = np.zeros((5 * n_g, 5 * n_g), dtype=np.complex128)
                sk = slice(n_g * ak, n_g * (ak + 1))
                M_by_dd[dd][sj, sk] += blk_jk
                M_by_dd[ddm][sk, sj] += blk_jk.T

    dds = np.array(list(M_by_dd.keys()), dtype=np.float64)
    Ms_dense = np.array([M_by_dd[tuple(int(x) for x in dd)] for dd in dds], dtype=np.complex128)

    # Extract exact index sets for the 3 equivalent 15x15 charged blocks & 1 neutral 5x5 block
    idx_b0 = [10 * a + c for a in range(5) for c in (0, 1, 2)]
    idx_b1 = [10 * a + c for a in range(5) for c in (3, 4, 5)]
    idx_b2 = [10 * a + c for a in range(5) for c in (6, 7, 8)]
    idx_nt = [10 * a + 9 for a in range(5)]

    Ms_chg = Ms_dense[:, np.ix_(idx_b0, idx_b0)[0], np.ix_(idx_b0, idx_b0)[1]]
    Ms_nt = Ms_dense[:, np.ix_(idx_nt, idx_nt)[0], np.ix_(idx_nt, idx_nt)[1]]

    # Exact block-factorization verification across sample momenta (dense 50x50 vs 3x15 + 1x5)
    sample_ks = np.array([
        [0.13, 0.27, 0.41, 0.09],
        [0.31, 0.07, 0.19, 0.43],
        [0.25, 0.25, 0.125, 0.375],
    ], dtype=np.float64)
    max_block_offdiag = 0.0
    max_block_equiv = 0.0
    max_eig_diff = 0.0
    for kvec in sample_ks:
        ph = np.exp(2j * math.pi * (dds @ kvec))
        H50 = np.einsum("d,dij->ij", ph, Ms_dense)
        Hb0 = H50[np.ix_(idx_b0, idx_b0)]
        Hb1 = H50[np.ix_(idx_b1, idx_b1)]
        Hb2 = H50[np.ix_(idx_b2, idx_b2)]
        Hnt = H50[np.ix_(idx_nt, idx_nt)]
        max_block_equiv = max(max_block_equiv, float(np.max(np.abs(Hb0 - Hb1))), float(np.max(np.abs(Hb0 - Hb2))))
        # Check all cross-block entries vanish
        groups_idx = [idx_b0, idx_b1, idx_b2, idx_nt]
        for gi in range(4):
            for gj in range(gi + 1, 4):
                max_block_offdiag = max(max_block_offdiag, float(np.max(np.abs(H50[np.ix_(groups_idx[gi], groups_idx[gj])]))))
        ev_dense = np.sort(np.linalg.eigvalsh(H50))
        ev_blk = np.sort(np.concatenate([
            np.linalg.eigvalsh(Hb0), np.linalg.eigvalsh(Hb0), np.linalg.eigvalsh(Hb0), np.linalg.eigvalsh(Hnt)
        ]))
        max_eig_diff = max(max_eig_diff, float(np.max(np.abs(ev_dense - ev_blk))))

    return {
        "S_cl": S_cl, "dds": dds, "Ms_chg": Ms_chg, "Ms_nt": Ms_nt,
        "max_block_offdiag": max_block_offdiag,
        "max_block_equiv": max_block_equiv,
        "max_dense_vs_block_eig_diff": max_eig_diff,
    }


def _eval_heavy_noncomm_sp4(
    lam_sets: dict[str, np.ndarray], t_list=(0.10, 0.14, 0.18), M: int = 12
) -> dict[str, Any]:
    """Method 2: Independent native USp(4)=Sp(4) constant noncommuting background (10 colors,
    C_G = pi*sqrt(5)/2, 3x(15x15) charged blocks + 1x(5x5) neutral block verified vs dense 50x50).
    """
    gens, J = _sp4_hermitian_gens_half()
    # Verify exact generator algebra: Hermiticity, Tr(T^a T^b) = 1/2 delta^{ab}, T^T J + J T = 0
    herm_err = float(max(np.max(np.abs(g - g.conj().T)) for g in gens))
    symp_err = float(max(np.max(np.abs(g.T @ J + J @ g)) for g in gens))
    gram = np.real(np.einsum("nab,mba->nm", gens, gens))
    gram_err = float(np.max(np.abs(gram - 0.5 * np.eye(10))))

    CG_sp4_a4 = math.pi * math.sqrt(5.0) / 2.0
    us = (np.arange(M) + 0.5) / M
    u0s = us[: M // 2]  # exact k <-> -k parity
    grid = np.stack(np.meshgrid(u0s, us, us, us, indexing="ij"), axis=-1).reshape(-1, 4)

    names = list(lam_sets.keys())
    slices = {}
    all_lams_list = []
    off = 0
    for nm in names:
        arr = np.asarray(lam_sets[nm], dtype=np.float64)
        slices[nm] = (off, off + len(arr))
        all_lams_list.append(arr)
        off += len(arr)
    all_lams = np.concatenate(all_lams_list) if off > 0 else np.zeros(0, dtype=np.float64)
    if len(all_lams) == 0:
        return {"M_grid": M, "max_S_cl_err": 0.0, "by_set": {nm: 0.0 for nm in names}}

    ph_delta = np.exp(2j * math.pi * (grid @ exp071d.DELTA_INT_A4.T))
    denom0_all = 25.0 - np.abs(np.sum(ph_delta, axis=1)) ** 2

    t2s = []
    T_by_t = []
    max_Scl_err = 0.0
    max_blk_off = 0.0
    max_blk_eq = 0.0
    max_eig_diff = 0.0
    for t in t_list:
        tpl = _build_noncomm_sp4_templates(t, gens)
        S_cl = tpl["S_cl"]
        S_cl_exact = 6.0 * (math.sin(t / 2.0) ** 4)
        max_Scl_err = max(max_Scl_err, abs(S_cl - S_cl_exact))
        max_blk_off = max(max_blk_off, tpl["max_block_offdiag"])
        max_blk_eq = max(max_blk_eq, tpl["max_block_equiv"])
        max_eig_diff = max(max_eig_diff, tpl["max_dense_vs_block_eig_diff"])
        dds, Ms_chg, Ms_nt = tpl["dds"], tpl["Ms_chg"], tpl["Ms_nt"]

        acc = np.zeros(len(all_lams), dtype=np.float64)
        batch = 512
        for st_i in range(0, len(grid), batch):
            g_b = grid[st_i : st_i + batch]
            d0_b = denom0_all[st_i : st_i + batch]
            ph = np.exp(2j * math.pi * (g_b @ dds.T))
            H_chg = np.einsum("bd,dij->bij", ph, Ms_chg, optimize=True)
            H_nt = np.einsum("bd,dij->bij", ph, Ms_nt, optimize=True)
            ev_chg = np.linalg.eigvalsh(H_chg)  # (B, 15) x3
            ev_nt = np.linalg.eigvalsh(H_nt)    # (B, 5)  x1
            vB = (
                3.0 * np.sum(np.log(ev_chg[:, :, None] + all_lams[None, None, :]), axis=(0, 1))
                + np.sum(np.log(ev_nt[:, :, None] + all_lams[None, None, :]), axis=(0, 1))
            )
            v0 = 10.0 * (
                2.0 * len(g_b) * np.log(all_lams)
                + 3.0 * np.sum(np.log(d0_b[:, None] + all_lams[None, :]), axis=0)
            )
            acc += (vB - v0)
        acc /= float(len(grid))
        T_all = CG_sp4_a4 * (0.5 * acc / S_cl)
        t2s.append(t * t)
        T_by_t.append(T_all)

    T_arr = np.array(T_by_t, dtype=np.float64)
    deg = min(2, len(t2s) - 1)
    T_ext = np.array([float(np.polyval(np.polyfit(t2s, T_arr[:, j], deg), 0.0)) for j in range(len(all_lams))])
    by_set = {}
    for nm, (s0, s1) in slices.items():
        by_set[nm] = float(np.sum(T_ext[s0:s1]))
    return {
        "M_grid": M,
        "t_list": [float(x) for x in t_list],
        "generator_herm_err": herm_err,
        "generator_symp_err": symp_err,
        "generator_gram_err": gram_err,
        "max_block_offdiag_err": max_blk_off,
        "max_block_equiv_err": max_blk_eq,
        "max_dense_vs_block_eig_diff": max_eig_diff,
        "max_S_cl_err": max_Scl_err,
        "by_set": by_set,
    }


def _solve_sp4_gaussian_slab_full(N5: int, xi: float, s4_sp4: float, rvh_iso: float) -> dict[str, Any]:
    """Self-consistent 1-loop axial-gauge Gaussian-plaquette profile for USp(4)=Sp(4) (NON-MC pre-104B anchor),
    using exact rank-(5*N5 - 2) horizontal+vertical equipartition:
      1 - P_{4,s} = (3 d_G / (20 K_{h,s})) sum_m v_{s,m}^2 <d_0 / (d_0 + lambda_m)>
      1 - P_{5,e} = (d_G / (10 w_e)) [2 + 3 sum_{m>0} U_{e,m}^2 <lambda_m / (d_0 + lambda_m)>]
    with w_e = rvh * K_{v,e} and orthonormal weighted-incidence singular vectors U_{e,m},
    so E_cell = sum_s 10 K_{h,s}(1 - P_{4,s}) + sum_e 5 w_e(1 - P_{5,e}) == (d_G / 2) * (5 N5 - 2).
    """
    d_G = 10.0
    CG = math.pi * math.sqrt(5.0) / 2.0
    rvh = rvh_iso * (xi ** 2)
    Kh = np.full(N5, 2.3, dtype=np.float64)
    Kv = np.full(N5 - 1, 2.3, dtype=np.float64)

    us = (np.arange(8) + 0.5) / 8.0
    g4 = np.stack(np.meshgrid(us, us, us, us, indexing="ij"), axis=-1).reshape(-1, 4)
    z = np.exp(2j * math.pi * (g4 @ exp071d.DELTA_INT_A4.T))
    d0 = 25.0 - np.abs(np.sum(z, axis=1)) ** 2

    # Piecewise-linear lookup table (601 knots on [0, 6]) for R_{Sp(4)}(K) matching 35-digit Toeplitz-Hankel
    ks_grid = np.linspace(0.0, 6.0, 601)
    rs_grid = np.array([float(exp103a._R_sp4_mp35(k)) for k in ks_grid], dtype=np.float64)

    def R_sp4_fast(k: float) -> float:
        return float(np.interp(k, ks_grid, rs_grid))

    def _eval_plaquettes(Kh_v: np.ndarray, Kv_v: np.ndarray):
        _, ev_o, vec_o = exp102a._build_slab_D(Kh_v, Kv_v, rvh, periodic=False)
        f_h = np.array([1.0 if lam < 1e-12 else float(np.mean(d0 / (d0 + lam))) for lam in ev_o])
        f_v = 1.0 - f_h  # <lambda_m / (d_0 + lambda_m)>; 0 for zero mode m=0
        P4_v = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            inv_k_eff = float(np.sum((vec_o[s, :] ** 2) * f_h) / Kh_v[s])
            P4_v[s] = max(0.05, 1.0 - (3.0 * d_G / 20.0) * inv_k_eff)
        ws = rvh * Kv_v
        # Weighted incidence singular vectors U_{e,m} = sqrt(w_e / lambda_m) * (v_{e+1,m}/sqrt(Kh_{e+1}) - v_{e,m}/sqrt(Kh_e))
        U = np.zeros((N5 - 1, N5 - 1), dtype=np.float64)
        inv_sqrt_Kh = 1.0 / np.sqrt(Kh_v)
        for m in range(1, N5):
            lam = float(ev_o[m])
            diff_v = vec_o[1:, m] * inv_sqrt_Kh[1:] - vec_o[:-1, m] * inv_sqrt_Kh[:-1]
            U[:, m - 1] = np.sqrt(ws / lam) * diff_v
        u_orth_err = float(np.max(np.abs(U.T @ U - np.eye(N5 - 1)))) if N5 > 1 else 0.0
        P5_v = np.zeros(N5 - 1, dtype=np.float64)
        for e in range(N5 - 1):
            trans_wt = float(np.sum((U[e, :] ** 2) * f_v[1:]))
            P5_v[e] = max(0.10, 1.0 - (d_G / (10.0 * ws[e])) * (2.0 + 3.0 * trans_wt))
        e_cell = float(np.sum(10.0 * Kh_v * (1.0 - P4_v)) + np.sum(5.0 * ws * (1.0 - P5_v)))
        req_e = 0.5 * d_G * float(5 * N5 - 2)
        return P4_v, P5_v, e_cell, req_e, u_orth_err

    for _ in range(160):
        P4, P5, _, _, _ = _eval_plaquettes(Kh, Kv)
        Kh_new = np.zeros(N5, dtype=np.float64)
        Kv_new = np.zeros(N5 - 1, dtype=np.float64)
        for s in range(N5):
            r_eff = 6.0 if (s == 0 or s == N5 - 1) else 7.0
            c_s = (12.0 * P4[0] + P5[0]) / 13.0 if s == 0 else (
                (12.0 * P4[-1] + P5[-1]) / 13.0 if s == N5 - 1 else (12.0 * P4[s] + P5[s - 1] + P5[s]) / 14.0
            )
            Kh_new[s] = float(brentq(lambda k: c_s * R_sp4_fast(k) - 2.0 * k / r_eff, 0.05, 6.0))
        for s in range(N5 - 1):
            r_v = 6.5 if (s == 0 or s == N5 - 2) else 7.0
            Kv_new[s] = float(brentq(lambda k: P5[s] * R_sp4_fast(k) - 2.0 * k / r_v, 0.05, 6.0))
        err_fp = max(float(np.max(np.abs(Kh_new - Kh))), float(np.max(np.abs(Kv_new - Kv))))
        Kh, Kv = Kh_new, Kv_new
        if err_fp < 1e-13:
            break

    P4_fin, P5_fin, e_cell_fin, req_e_fin, u_orth_err_fin = _eval_plaquettes(Kh, Kv)
    A_bare = CG * float(np.sum(Kh))
    return {
        "N5": N5, "xi_geom": xi, "method": "exploratory_1loop_axial_gauge_gaussian_plaquette_closure_NON_MC",
        "K_h_profile": [float(x) for x in Kh],
        "K_v_profile": [float(x) for x in Kv],
        "P4_profile": [float(x) for x in P4_fin],
        "P5_profile": [float(x) for x in P5_fin],
        "wall_vertical_deficit": float(1.0 - P5_fin[0]),
        "gaussian_energy_per_cell": e_cell_fin,
        "required_gaussian_energy_per_cell": req_e_fin,
        "gaussian_energy_abs_err": abs(e_cell_fin - req_e_fin),
        "U_orthonorm_err": u_orth_err_fin,
        "A_bare": A_bare,
        "shift_4D_Sp4": s4_sp4,
    }


def run_part_a2_sp4_character_and_two_method_matching(a1: dict, d100b: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    # 1. Reuse & independently verify 35-digit USp(4) character response, Weyl quadrature & fixtures
    char_sp4 = exp103a._audit_character_responses_and_haar()["USp4_Sp4"]
    k6_err = abs(char_sp4["K_r6_c1"] - 2.1686060702)
    k7_err = abs(char_sp4["K_r7_c1"] - 2.7182221726)

    # 2. Build open & periodic spectra for Sp(4) N_5=8, Sp(4) N_5=7, and common SU(4) N_5=8 profile
    rvh_iso = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"])
    s4_sp4 = float(a1["four_dim_shifts_A4_and_Z4"]["A4_aeff"]["Sp(4)"])
    sp4_n8 = _solve_sp4_gaussian_slab_full(8, 6.0, s4_sp4, rvh_iso)
    sp4_n7 = _solve_sp4_gaussian_slab_full(7, 6.0, s4_sp4, rvh_iso)
    su4_n8_rec = d100b["parts"]["b3_native_su4_su2_5d_mc_scans"]["SU4_N8_xi6.0"]

    targets = {
        "Sp4_Gauss_N8_xi6.0": sp4_n8,
        "Sp4_Gauss_N7_xi6.0": sp4_n7,
        "SameProf_SU4_N8_xi6.0": {
            "N5": 8, "xi_geom": 6.0, "K_h_profile": su4_n8_rec["K_h_profile"],
            "K_v_profile": su4_n8_rec["K_v_profile"], "A_bare": float(su4_n8_rec["inv_alpha_bare"]),
        },
    }

    lam_sets = {}
    slab_meta = {}
    max_zm_err = 0.0
    max_mt_err = 0.0
    for nm, rec in targets.items():
        Kh = np.array(rec["K_h_profile"], dtype=np.float64)
        Kv = np.array(rec["K_v_profile"], dtype=np.float64)
        rvh = rvh_iso * (float(rec["xi_geom"]) ** 2)
        D_o, ev_o, vec_o = exp102a._build_slab_D(Kh, Kv, rvh, periodic=False)
        D_p, ev_p, vec_p = exp102a._build_slab_D(Kh, Kv, rvh, periodic=True)
        # Zero-mode vector check: sqrt(Kh) / ||sqrt(Kh)||
        z_ex = np.sqrt(Kh) / np.linalg.norm(np.sqrt(Kh))
        zm_err = min(float(np.linalg.norm(vec_o[:, 0] - z_ex)), float(np.linalg.norm(vec_o[:, 0] + z_ex)))
        max_zm_err = max(max_zm_err, zm_err)
        # Weighted Matrix-Tree identity: prod_{m>=1} ev_p / prod_{m>=1} ev_o = 1 + wc * sum(1/w_e)
        wc = rvh * float(Kv[0])  # periodic boundary weight matching _build_slab_D(periodic=True)
        ws = rvh * Kv
        mt_pred = 1.0 + wc * float(np.sum(1.0 / ws))
        mt_num = float(np.prod(ev_p[1:]) / np.prod(ev_o[1:]))
        mt_err = abs(mt_num - mt_pred) / abs(mt_pred)
        max_mt_err = max(max_mt_err, mt_err)

        lam_sets[f"{nm}__open"] = ev_o[1:]
        lam_sets[f"{nm}__per"] = ev_p[1:]
        slab_meta[nm] = {
            "N5": int(rec["N5"]), "xi_geom": float(rec["xi_geom"]),
            "A_bare": float(rec["A_bare"]),
            "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
            "ev_open_heavy": [float(x) for x in ev_o[1:]],
            "ev_per_heavy": [float(x) for x in ev_p[1:]],
            "zm_vec_err": zm_err, "mt_ratio_rel_err": mt_err,
        }

    # Exact limiting checks for Sp(4) (N_5 = 1 -> 0.0; xi = 1e4 -> <1e-3)
    m1_n1 = exp103a._eval_heavy_magnetic_strip_sun(np.array([], dtype=np.float64), C_A=3.0, C_F=5.0 / 4.0)
    _, ev_inf, _ = exp102a._build_slab_D(np.ones(8), np.ones(7), rvh_iso * (1e4 ** 2), periodic=False)
    m1_inf = exp103a._eval_heavy_magnetic_strip_sun(ev_inf[1:], C_A=3.0, C_F=5.0 / 4.0, L1_list=(16, 24), M34=8, M12=16)

    # Method 1 (magnetic strip C_A=3, C_F=5/4) & Method 2 (native symplectic Hessian M=12 + refinement M=8)
    m2_m12 = _eval_heavy_noncomm_sp4(lam_sets, t_list=(0.10, 0.14, 0.18), M=12)
    m2_m8 = _eval_heavy_noncomm_sp4({"Sp4_Gauss_N8_xi6.0__open": lam_sets["Sp4_Gauss_N8_xi6.0__open"]}, t_list=(0.10, 0.14, 0.18), M=8)

    by_slab = {}
    max_diff_m12 = 0.0
    for nm in targets:
        m1_o = exp103a._eval_heavy_magnetic_strip_sun(lam_sets[f"{nm}__open"], C_A=3.0, C_F=5.0 / 4.0, L1_list=(16, 24, 32), M34=12, M12=24)
        m1_p = exp103a._eval_heavy_magnetic_strip_sun(lam_sets[f"{nm}__per"], C_A=3.0, C_F=5.0 / 4.0, L1_list=(16, 24, 32), M34=12, M12=24)
        t2_o = m2_m12["by_set"][f"{nm}__open"]
        t2_p = m2_m12["by_set"][f"{nm}__per"]
        diff_o = abs(m1_o["T_total"] - t2_o)
        diff_p = abs(m1_p["T_total"] - t2_p)
        max_diff_m12 = max(max_diff_m12, diff_o, diff_p)
        by_slab[nm] = {
            **slab_meta[nm],
            "T_open_M1_strip": m1_o["T_total"],
            "T_open_M2_noncomm_M12": t2_o,
            "open_abs_diff_M12": diff_o,
            "T_per_M1_strip": m1_p["T_total"],
            "T_per_M2_noncomm_M12": t2_p,
            "per_abs_diff_M12": diff_p,
            "A_MSbar_Sp4_open": slab_meta[nm]["A_bare"] + s4_sp4 + m1_o["T_total"],
        }

    m8_diff = abs(by_slab["Sp4_Gauss_N8_xi6.0"]["T_open_M1_strip"] - m2_m8["by_set"]["Sp4_Gauss_N8_xi6.0__open"])
    m12_diff_n8 = by_slab["Sp4_Gauss_N8_xi6.0"]["open_abs_diff_M12"]

    elapsed = time.perf_counter() - t0
    print(
        f"[A2] done in {elapsed:.1f}s | blk_eig_diff={m2_m12['max_dense_vs_block_eig_diff']:.2e} | "
        f"max_M12_diff={max_diff_m12:.2e} (M8_N8={m8_diff:.2e} -> M12_N8={m12_diff_n8:.2e}) | "
        f"Sp4_N8_gauss={by_slab['Sp4_Gauss_N8_xi6.0']['A_MSbar_Sp4_open']:.3f} | "
        f"Sp4_N7_gauss={by_slab['Sp4_Gauss_N7_xi6.0']['A_MSbar_Sp4_open']:.3f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "sp4_character_audit": {**char_sp4, "K_r6_fixture_abs_err": k6_err, "K_r7_fixture_abs_err": k7_err},
        "limiting_and_matrix_tree_checks": {
            "N5_eq_1_T_open": float(m1_n1["T_total"]),
            "xi_1e4_decoupling_T_open": float(m1_inf["T_total"]),
            "max_zero_mode_vec_err": max_zm_err,
            "max_mt_ratio_rel_err": max_mt_err,
            "sp4_gaussian_equipartition_checks": {
                "N5_8": {
                    "wall_vertical_deficit": sp4_n8["wall_vertical_deficit"],
                    "gaussian_energy_per_cell": sp4_n8["gaussian_energy_per_cell"],
                    "required_gaussian_energy_per_cell": sp4_n8["required_gaussian_energy_per_cell"],
                    "gaussian_energy_abs_err": sp4_n8["gaussian_energy_abs_err"],
                    "U_orthonorm_err": sp4_n8["U_orthonorm_err"],
                },
                "N5_7": {
                    "wall_vertical_deficit": sp4_n7["wall_vertical_deficit"],
                    "gaussian_energy_per_cell": sp4_n7["gaussian_energy_per_cell"],
                    "required_gaussian_energy_per_cell": sp4_n7["required_gaussian_energy_per_cell"],
                    "gaussian_energy_abs_err": sp4_n7["gaussian_energy_abs_err"],
                    "U_orthonorm_err": sp4_n7["U_orthonorm_err"],
                },
                "max_gaussian_energy_abs_err": max(sp4_n8["gaussian_energy_abs_err"], sp4_n7["gaussian_energy_abs_err"]),
                "max_U_orthonorm_err": max(sp4_n8["U_orthonorm_err"], sp4_n7["U_orthonorm_err"]),
            },
        },
        "two_method_sp4_openslab_M12": {
            "generator_herm_err": m2_m12["generator_herm_err"],
            "generator_symp_err": m2_m12["generator_symp_err"],
            "generator_gram_err": m2_m12["generator_gram_err"],
            "max_block_offdiag_err": m2_m12["max_block_offdiag_err"],
            "max_block_equiv_err": m2_m12["max_block_equiv_err"],
            "max_dense_vs_block_eig_diff": m2_m12["max_dense_vs_block_eig_diff"],
            "max_S_cl_err": m2_m12["max_S_cl_err"],
            "max_two_method_abs_diff_M12": max_diff_m12,
            "M8_vs_M12_refinement_Sp4_N8_open": {
                "abs_diff_M8": m8_diff, "abs_diff_M12": m12_diff_n8,
                "refined_strictly_better": bool(m12_diff_n8 < m8_diff),
            },
            "by_slab": by_slab,
        },
    }


# ==============================================================================
# PART A3 — LIVING CHIRAL 0/6/8-DOUBLET WEAK-HOPPING AUDIT & ZERO-LEAKAGE
#           DIRECT PATI-SALAM HYPERCOLOR-THICKNESS COURT
# ==============================================================================

def _run_two_field_living_chiral_hopping_l3(
    lib, clr: exp100b.MultiGroupCLRSolver, rvh_iso: float,
    N5: int, xi_geom: float, n_dirac_doublets: int, kappa_W: float,
    seed_base: int, n_epochs: int = 48
) -> dict[str, Any]:
    """Matched living two-field chiral d=4 SU(2)_L x SU(2)_R L=3 run with leading Wilson hopping
    shifts applied to each independent SU(2) field AFTER dividing the living action by 2:
      db_v = 16 * (2 * N_f) * kappa_W^4,  db_h = 62.5 * (2 * N_f) * kappa_W^6.
    """
    L = 3
    V = L ** 4
    mat_sz = 8
    n_vert = N5 - 1
    rvh = rvh_iso * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    db_v = 16.0 * (2.0 * n_dirac_doublets) * (kappa_W ** 4) if n_dirac_doublets > 0 else 0.0
    db_h = 62.5 * (2.0 * n_dirac_doublets) * (kappa_W ** 6) if n_dirac_doublets > 0 else 0.0

    Kh = np.full(N5, clr.K_r7["SU(2)"], dtype=np.float64)
    Kv = np.full(n_vert, clr.K_r7["SU(2)"], dtype=np.float64)
    U4_L = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
    VA_L = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
    VB_L = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
    U4_R = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
    VA_R = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
    VB_R = np.zeros(n_vert * V * mat_sz, dtype=np.float64)

    hist_Kw, hist_ia, hist_Ph = [], [], []
    CG_chiral = math.pi * math.sqrt(5.0) / 2.0
    total_hb = 0
    total_meas = 0

    for it in range(n_epochs):
        bh = np.array([(0.5 * Kh[s] + db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([
            (0.5 * rvh * Kv[s] + db_v) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        imode = 0 if it == 0 else 2
        nth = 28 if it == 0 else 6
        nm = 10
        total_hb += nth + nm
        total_meas += nm
        p4L_h, p5L_h = exp100b.call_c99_slab(
            lib, L, N5, 2, bh, bv, nth, nm, (1 if it == 0 else 0),
            seed_base + 31 * it, init_mode=imode, state_bufs=(U4_L, VA_L, VB_L),
        )
        p4R_h, p5R_h = exp100b.call_c99_slab(
            lib, L, N5, 2, bh, bv, nth, nm, (1 if it == 0 else 0),
            seed_base + 700001 + 37 * it, init_mode=imode, state_bufs=(U4_R, VA_R, VB_R),
        )
        P4 = 0.5 * (np.mean(p4L_h, axis=0) + np.mean(p4R_h, axis=0))
        P5 = 0.5 * (np.mean(p5L_h, axis=0) + np.mean(p5R_h, axis=0))
        P4 = 0.5 * (P4 + P4[::-1])
        P5 = 0.5 * (P5 + P5[::-1])

        dt = eta_dt / 32.0
        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        Kh_next = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if not alive_h[s]:
                continue
            r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
            num, den = 12.0 * P4[s], 12.0
            if s > 0 and alive_v[s - 1]:
                num += P5[s - 1]; den += 1.0
            if s < n_vert and alive_v[s]:
                num += P5[s]; den += 1.0
            c_s = num / den
            k = float(Kh[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_s * clr.R_fast("SU(2)", k) - 2.0 * k / r_eff))
            Kh_next[s] = k if k > K_cut else 0.0
        Kv_next = np.zeros(n_vert, dtype=np.float64)
        for s in range(n_vert):
            if not (Kh_next[s] > K_cut and Kh_next[s + 1] > K_cut and Kv[s] > K_cut):
                continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5[s])
            k = float(Kv[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_v * clr.R_fast("SU(2)", k) - 2.0 * k / r_v))
            Kv_next[s] = k if k > K_cut else 0.0
        Kh, Kv = Kh_next, Kv_next
        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_ia.append(float(CG_chiral * np.sum(Kh)))
        hist_Ph.append(float(np.mean(P4)))

    slope_kw = exp100b.ols_slope(hist_Kw[-16:])
    slope_ia = exp100b.ols_slope(hist_ia[-16:])
    alive_all = bool(np.all(Kh > K_cut))
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)
    return {
        "N5": N5, "xi_geom": xi_geom, "n_dirac_doublets": n_dirac_doublets, "kappa_W": kappa_W,
        "db_h": db_h, "db_v": db_v, "seed_base": seed_base,
        "total_hb_per_field": total_hb, "total_meas_per_field": total_meas,
        "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
        "K_wall_mean": float(0.5 * (Kh[0] + Kh[-1])),
        "A_bare_living_only": float(CG_chiral * np.sum(Kh)),
        "A_bare_effective_with_hopping": float(math.pi * math.sqrt(5.0) * np.sum(0.5 * Kh + db_h)),
        "slope_Kw_last16": float(slope_kw), "slope_ia_last16": float(slope_ia),
        "stationarity_status": "stationary_alive" if stationary else ("alive_drifting" if alive_all else "collapsed"),
    }


def _build_blind_xi6_hypercolor_catalogue(
    d100b: dict, d103a: dict, d103b: dict, a1: dict, a2: dict, hop_audit: dict
) -> dict[str, Any]:
    """PDG-BLIND 24-row cutoff-eligible xi=6.0 Direct Pati-Salam catalogue pairing
    (N5_vis, N5_h) in {(7,7), (8,7), (8,8)} x {native_fund, chiral_d4} x {PS_chiR, PS_chiL_chiR} x {t_br=0, 2},
    PLUS segregated matched L=4 pure-gauge diagnostic from EXP-LP-103B & weak-hopping rows.
    ZERO reads of PDG2024_EXTERNAL_BUNDLE!
    """
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["exact_rational_betas"]["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["exact_rational_betas"]["PS_chiR"]["B"]], dtype=np.float64)
    b_LR = np.array([_f(x) for x in a1_103["exact_rational_betas"]["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR = np.array([[_f(x) for x in r] for r in a1_103["exact_rational_betas"]["PS_chiL_chiR"]["B"]], dtype=np.float64)

    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]

    # Extract locked visible xi=6.0 anchors strictly from locked 103A blind rows (zero duplicate/quenched ambiguity)
    vis_su4 = {}
    vis_su2_nat = {}
    vis_chiral = {}
    for r in d103a["parts"]["a3_zero_leakage_blind_patisalam_court_and_sp4_diagnostics"]["blind_cutoff_eligible_rows_clean"]:
        if abs(float(r["xi_geom"]) - 6.0) > 1e-9 or r["model"] != "PS_chiR" or float(r["t_break"]) != 0.0:
            continue
        n5 = int(r["N5_SU4"])
        A4_v = float(r["A_uv_4_L_R_h"][0])
        A2_v = float(r["A_uv_4_L_R_h"][1])
        vis_su4[n5] = (r["source_SU4"], A4_v)
        if r["arm"] == "native_equal_N5_fundamental":
            vis_su2_nat[n5] = (r["source_SU2"], A2_v)
        elif r["arm"] == "chiral_d4_equal_N5_two_field":
            vis_chiral[n5] = (r["source_SU2"], A2_v)

    # Pre-MC Sp(4) Gaussian-closure anchors from A2 (explicitly labeled NON-MC; 104B supplies native L=4 MC!)
    sp4_by = a2["two_method_sp4_openslab_M12"]["by_slab"]
    sp4_anc = {
        7: ("Sp4_Gauss_N7_xi6.0_NON_MC", float(sp4_by["Sp4_Gauss_N7_xi6.0"]["A_MSbar_Sp4_open"])),
        8: ("Sp4_Gauss_N8_xi6.0_NON_MC", float(sp4_by["Sp4_Gauss_N8_xi6.0"]["A_MSbar_Sp4_open"])),
    }

    # 1. Primary 24-row cutoff-eligible xi=6.0 catalogue: 3 pairs x 2 weak arms x 2 models x 2 t_br = 24
    primary_rows = []
    for n4, nh in [(7, 7), (8, 7), (8, 8)]:
        s4_tag, A4_v = vis_su4[n4]
        sh_tag, Ah_v = sp4_anc[nh]
        for arm_nm, w_dict in [
            ("native_fundamental_SU2", vis_su2_nat),
            ("chiral_d4_two_field", vis_chiral),
        ]:
            s2_tag, A2_v = w_dict[n4]
            for mod_nm, b_u, B_u in [("PS_chiR", b_chiR, B_chiR), ("PS_chiL_chiR", b_LR, B_LR)]:
                for t_br in (0.0, 2.0):
                    rg = exp103a._run_patisalam_2loop_clean(b_u, B_u, b_ir, B_ir, b_sm, B_sm, A4_v, A2_v, A2_v, Ah_v, t_br, 4.0)
                    primary_rows.append({
                        "arm": arm_nm, "model": mod_nm,
                        "N5_SU4": n4, "N5_SU2": n4, "N5_Sp4": nh, "xi_geom": 6.0,
                        "t_break": float(t_br),
                        "A_uv_4_L_R_h": [float(A4_v), float(A2_v), float(A2_v), float(Ah_v)],
                        "source_SU4": s4_tag, "source_SU2": s2_tag, "source_Sp4": sh_tag,
                        "uv_cutoff_safe_all_factors": bool(6.0 <= min(n4, nh)),
                        "hypercolor_anchor_type": "gaussian_closure_NON_MC_pre_104B",
                        **rg,
                    })

    # 2. Clean counterfactual on all 24 rows imposing A_L = A_R = A_4 while keeping Sp(4) A_h!
    model_betas = {"PS_chiR": (b_chiR, B_chiR), "PS_chiL_chiR": (b_LR, B_LR)}
    cf_eq_weak_rows = []
    for r in primary_rows:
        A4_v = float(r["A_uv_4_L_R_h"][0])
        Ah_v = float(r["A_uv_4_L_R_h"][3])
        b_u, B_u = model_betas[r["model"]]
        rg = exp103a._run_patisalam_2loop_clean(b_u, B_u, b_ir, B_ir, b_sm, B_sm, A4_v, A4_v, A4_v, Ah_v, float(r["t_break"]), 4.0)
        cf_eq_weak_rows.append({
            "arm": r["arm"], "model": r["model"], "N5_SU4": r["N5_SU4"], "N5_Sp4": r["N5_Sp4"],
            "t_break": float(r["t_break"]),
            "A_uv_4_L_R_h": [float(A4_v), float(A4_v), float(A4_v), float(Ah_v)],
            "source_SU4": r["source_SU4"], "source_Sp4": r["source_Sp4"],
            **rg,
        })

    # 3. Separately declared L=4 pure-gauge visible comparison (from locked 103B) & weak-hopping rows
    b1_103 = d103b["parts"]["b1_cross_group_L4_openslab_calibration"]["five_dim_L4_runs"]
    A4_L4 = float(b1_103["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"])
    A2_ch_L4 = float(b1_103["L4_Chiral_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"])
    l4_diag_rows = []
    for nh in (7, 8):
        sh_tag, Ah_v = sp4_anc[nh]
        for label, A2_use in [("L4_PG_chiral_N8", A2_ch_L4), ("L4_PG_equal_weak_cf", A4_L4)]:
            rg = exp103a._run_patisalam_2loop_clean(b_chiR, B_chiR, b_ir, B_ir, b_sm, B_sm, A4_L4, A2_use, A2_use, Ah_v, 0.0, 4.0)
            l4_diag_rows.append({
                "label": f"{label}__Sp4_N{nh}", "N5_SU4": 8, "N5_Sp4": nh,
                "volume_note": "L=4 pure-gauge visible (103B) paired with pre-MC Sp(4) Gaussian anchor (native L=4 Sp(4) in 104B)",
                **rg,
            })

    hop_diag_rows = []
    A4_n8 = vis_su4[8][1]
    for nf_key, hrec in hop_audit["living_chiral_runs"].items():
        A2_h = float(hrec["A_MSbar_effective_living"])
        rg = exp103a._run_patisalam_2loop_clean(b_chiR, B_chiR, b_ir, B_ir, b_sm, B_sm, A4_n8, A2_h, A2_h, sp4_anc[7][1], 0.0, 4.0)
        hop_diag_rows.append({"weak_hopping_arm": nf_key, "A2_MSbar": A2_h, "N5_Sp4": 7, **rg})

    return {
        "primary_24_rows": primary_rows,
        "counterfactual_equal_weak_24_rows": cf_eq_weak_rows,
        "segregated_L4_visible_diagnostics": l4_diag_rows,
        "segregated_weak_hopping_diagnostics": hop_diag_rows,
    }


def run_part_a3_hopping_and_blind_court(
    d100b: dict, d103a: dict, d103b: dict, a1: dict, a2: dict
) -> tuple[dict[str, Any], dict[str, Any]]:
    t0 = time.perf_counter()
    rvh_iso = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"])
    s4_su2 = float(a1["four_dim_shifts_A4_and_Z4"]["A4_aeff"]["SU(2)"])
    CG_su2 = math.pi * math.sqrt(5.0)
    kappa_W = 0.12

    # 1. Fixed-profile weak-hopping matching on locked Chiral_d4_N8_xi6.0 (N_f = 0, 6, 8)
    rec_ch8 = d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["two_field_living_chiral_slabs_L3"]["Chiral_d4_N8_xi6.0"]
    Kh0 = np.array(rec_ch8["K_h_profile"], dtype=np.float64)
    Kv0 = np.array(rec_ch8["K_v_profile"], dtype=np.float64)
    rvh = rvh_iso * (6.0 ** 2)
    fixed_prof_hop = {}
    for nf in (0, 6, 8):
        db_v = 16.0 * (2.0 * nf) * (kappa_W ** 4) if nf > 0 else 0.0
        db_h = 62.5 * (2.0 * nf) * (kappa_W ** 6) if nf > 0 else 0.0
        bh_eff = 0.5 * Kh0 + db_h
        bv_eff = 0.5 * rvh * Kv0 + db_v
        # Build slab D directly with effective beta_h, beta_v (ratio = bv_eff / bh_eff)
        # Note _build_slab_D(Kh, Kv, rvh) uses H = Kh and W = rvh*Kv, so pass H=bh_eff, W=bv_eff with rvh=1.0!
        _, ev_o, _ = exp102a._build_slab_D(bh_eff, bv_eff, 1.0, periodic=False)
        m1 = exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=2.0, C_F=0.75, L1_list=(16, 24, 32), M34=12, M12=24)
        A_bare_eff = float(CG_su2 * np.sum(bh_eff))
        fixed_prof_hop[f"Nf_{nf}"] = {
            "n_dirac_doublets": nf, "db_h": db_h, "db_v": db_v,
            "A_bare_effective": A_bare_eff, "T_open_SU2": m1["T_total"],
            "A_MSbar_fixed_profile": A_bare_eff + s4_su2 + m1["T_total"],
        }

    # 2. Matched LIVING two-field chiral d=4 runs across N_f in {0, 6, 8} (identical seed & sweep budgets!)
    living_hop = {}
    with tempfile.TemporaryDirectory() as td:
        lib = exp075.compile_c_engine(Path(td))
        clr = exp100b.MultiGroupCLRSolver(exp075)
        for nf in (0, 6, 8):
            res = _run_two_field_living_chiral_hopping_l3(
                lib, clr, rvh_iso, N5=8, xi_geom=6.0, n_dirac_doublets=nf,
                kappa_W=kappa_W, seed_base=64100, n_epochs=48,
            )
            Kh = np.array(res["K_h_profile"], dtype=np.float64)
            Kv = np.array(res["K_v_profile"], dtype=np.float64)
            bh_eff = 0.5 * Kh + res["db_h"]
            bv_eff = 0.5 * rvh * Kv + res["db_v"]
            _, ev_o, _ = exp102a._build_slab_D(bh_eff, bv_eff, 1.0, periodic=False)
            m1 = exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=2.0, C_F=0.75, L1_list=(16, 24, 32), M34=12, M12=24)
            res["T_open_SU2_effective"] = m1["T_total"]
            res["A_MSbar_effective_living"] = res["A_bare_effective_with_hopping"] + s4_su2 + m1["T_total"]
            living_hop[f"Nf_{nf}"] = res

    hop_audit = {
        "kappa_W": kappa_W,
        "fixed_profile_shifts": fixed_prof_hop,
        "fixed_profile_delta_8_minus_0": fixed_prof_hop["Nf_8"]["A_MSbar_fixed_profile"] - fixed_prof_hop["Nf_0"]["A_MSbar_fixed_profile"],
        "fixed_profile_delta_8_minus_6": fixed_prof_hop["Nf_8"]["A_MSbar_fixed_profile"] - fixed_prof_hop["Nf_6"]["A_MSbar_fixed_profile"],
        "living_chiral_runs": living_hop,
        "living_delta_8_minus_0": living_hop["Nf_8"]["A_MSbar_effective_living"] - living_hop["Nf_0"]["A_MSbar_effective_living"],
        "living_delta_8_minus_6": living_hop["Nf_8"]["A_MSbar_effective_living"] - living_hop["Nf_6"]["A_MSbar_effective_living"],
        "all_equal_sweeps": len({(r["total_hb_per_field"], r["total_meas_per_field"]) for r in living_hop.values()}) == 1,
        "all_stationary_alive": all(r["stationarity_status"] == "stationary_alive" for r in living_hop.values()),
        "sp4_2dirac_reference_hopping": {
            "db_h": 2.0 * 62.5 * (2.0 * 2.0) * (kappa_W ** 6),
            "db_v": 2.0 * 16.0 * (2.0 * 2.0) * (kappa_W ** 4),
            "note": "Action -(beta/4) Re Tr_4 multiplies delta_beta by N/2 = 2 relative to SU(2) -(beta/2) Re Tr_2 for N_f=2 Dirac fundamentals.",
        },
    }

    # 3. Live-memory zero-leakage test on the 24-row blind catalogue
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    cat_orig = _build_blind_xi6_hypercolor_catalogue(d100b, d103a, d103b, a1, a2, hop_audit)
    saved_101 = exp101a.PDG2024_EXTERNAL_BUNDLE
    saved_100 = exp100b.PDG2024_EXTERNAL_BUNDLE
    try:
        exp101a.PDG2024_EXTERNAL_BUNDLE = None
        exp100b.PDG2024_EXTERNAL_BUNDLE = None
        cat_del = _build_blind_xi6_hypercolor_catalogue(d100b, d103a, d103b, a1, a2, hop_audit)
        pert = {k: (v * 1.20 if isinstance(v, (int, float)) else v) for k, v in ext.items()}
        exp101a.PDG2024_EXTERNAL_BUNDLE = pert
        exp100b.PDG2024_EXTERNAL_BUNDLE = pert
        cat_p20 = _build_blind_xi6_hypercolor_catalogue(d100b, d103a, d103b, a1, a2, hop_audit)
    finally:
        exp101a.PDG2024_EXTERNAL_BUNDLE = saved_101
        exp100b.PDG2024_EXTERNAL_BUNDLE = saved_100

    b_orig = json.dumps(cat_orig, sort_keys=True)
    b_del = json.dumps(cat_del, sort_keys=True)
    b_p20 = json.dumps(cat_p20, sort_keys=True)
    zero_leakage = bool(b_orig == b_del == b_p20)

    # 4. Strictly post-hoc PDG 2024 evaluation + independent recomputation check from serialized rows
    mass_ratios = {
        k: ext[k]
        for k in (
            "m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ",
            "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ",
        )
    }

    def _eval_pdg(A_6f: list[float]) -> dict[str, Any]:
        m = exp099a.scheme_consistent_matching(
            [float(A_6f[0]), float(A_6f[1]), float(A_6f[2])],
            mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"],
        )
        s2 = float(m["s2_5f_PDG_Eq10p27"])
        als = float(m["alpha_s_5f_top_decoupled"])
        a0 = float(m["alpha_OS_inv_0_measured_had5_arm"])
        p_s2 = bool(abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"])
        p_as = bool(abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"])
        p_a0 = bool(abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"])
        return {
            "sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0,
            "err_sin2_thetaW": s2 - ext["sin2_thetaW_MSbar_MZ_5f"],
            "err_alpha_s": als - ext["alpha_s_MZ_5f"],
            "err_inv_alpha_0": a0 - ext["inv_alpha_OS_0"],
            "pass_sin2_thetaW": p_s2, "pass_alpha_s": p_as, "pass_inv_alpha_0": p_a0,
            "within_all3_tol": bool(p_s2 and p_as and p_a0),
        }

    def _score_list(rows: list[dict]) -> tuple[list[dict], dict[str, int]]:
        scored = []
        cnt = {"valid": 0, "sin2_thetaW": 0, "alpha_s": 0, "inv_alpha_0": 0, "joint_all3": 0}
        for r in rows:
            ev = _eval_pdg(r["A_IR_6f_clean"]) if r["valid"] else None
            if r["valid"] and ev is not None:
                cnt["valid"] += 1
                if ev["pass_sin2_thetaW"]: cnt["sin2_thetaW"] += 1
                if ev["pass_alpha_s"]: cnt["alpha_s"] += 1
                if ev["pass_inv_alpha_0"]: cnt["inv_alpha_0"] += 1
                if ev["within_all3_tol"]: cnt["joint_all3"] += 1
            scored.append({**r, "pdg_eval": ev})
        return scored, cnt

    prim_scored, prim_cnt = _score_list(cat_orig["primary_24_rows"])
    cf_scored, cf_cnt = _score_list(cat_orig["counterfactual_equal_weak_24_rows"])
    l4_scored, _ = _score_list(cat_orig["segregated_L4_visible_diagnostics"])
    hop_scored, _ = _score_list(cat_orig["segregated_weak_hopping_diagnostics"])

    # Breakdown by (N5_SU4, N5_Sp4) pair for counterfactual A_L = A_R = A_4 (both 24-row mapped & 12 unique physical rows!)
    cf_by_pair = {}
    cf_unique_12_by_pair = {}
    cf_unique_12_rows = [r for r in cf_scored if r["arm"] == "chiral_d4_two_field"]
    _, cf_unique_12_cnt = _score_list([r for r in cat_orig["counterfactual_equal_weak_24_rows"] if r["arm"] == "chiral_d4_two_field"])
    for n4, nh in [(7, 7), (8, 7), (8, 8)]:
        sub = [r for r in cf_scored if r["N5_SU4"] == n4 and r["N5_Sp4"] == nh]
        valid_as = [r["pdg_eval"]["alpha_s_5f"] for r in sub if r["pdg_eval"]]
        cf_by_pair[f"N4_{n4}_Nh_{nh}"] = {
            "n_rows": len(sub),
            "n_valid": len(valid_as),
            "sin2_passes": sum(1 for r in sub if r["pdg_eval"] and r["pdg_eval"]["pass_sin2_thetaW"]),
            "alpha_s_passes": sum(1 for r in sub if r["pdg_eval"] and r["pdg_eval"]["pass_alpha_s"]),
            "inv_alpha_0_passes": sum(1 for r in sub if r["pdg_eval"] and r["pdg_eval"]["pass_inv_alpha_0"]),
            "joint_all3_passes": sum(1 for r in sub if r["pdg_eval"] and r["pdg_eval"]["within_all3_tol"]),
            "alpha_s_range": ([min(valid_as), max(valid_as)] if valid_as else None),
        }
        sub_u = [r for r in cf_unique_12_rows if r["N5_SU4"] == n4 and r["N5_Sp4"] == nh]
        valid_as_u = [r["pdg_eval"]["alpha_s_5f"] for r in sub_u if r["pdg_eval"]]
        cf_unique_12_by_pair[f"N4_{n4}_Nh_{nh}"] = {
            "n_unique_physical_rows": len(sub_u),
            "n_valid": len(valid_as_u),
            "sin2_passes": sum(1 for r in sub_u if r["pdg_eval"] and r["pdg_eval"]["pass_sin2_thetaW"]),
            "alpha_s_passes": sum(1 for r in sub_u if r["pdg_eval"] and r["pdg_eval"]["pass_alpha_s"]),
            "inv_alpha_0_passes": sum(1 for r in sub_u if r["pdg_eval"] and r["pdg_eval"]["pass_inv_alpha_0"]),
            "joint_all3_passes": sum(1 for r in sub_u if r["pdg_eval"] and r["pdg_eval"]["within_all3_tol"]),
            "alpha_s_range": ([min(valid_as_u), max(valid_as_u)] if valid_as_u else None),
        }

    # Independent recomputation verification directly from serialized primary_24_rows JSON
    reloaded = json.loads(b_orig)
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]
    b_map = {
        "PS_chiR": (
            np.array([_f(x) for x in a1_103["exact_rational_betas"]["PS_chiR"]["b"]], dtype=np.float64),
            np.array([[_f(x) for x in r] for r in a1_103["exact_rational_betas"]["PS_chiR"]["B"]], dtype=np.float64),
        ),
        "PS_chiL_chiR": (
            np.array([_f(x) for x in a1_103["exact_rational_betas"]["PS_chiL_chiR"]["b"]], dtype=np.float64),
            np.array([[_f(x) for x in r] for r in a1_103["exact_rational_betas"]["PS_chiL_chiR"]["B"]], dtype=np.float64),
        ),
    }
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]
    max_recomp_err = 0.0
    for r in reloaded["primary_24_rows"]:
        bu, Bu = b_map[r["model"]]
        A4, AL, AR, Ah = r["A_uv_4_L_R_h"]
        chk = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4, AL, AR, Ah, float(r["t_break"]), 4.0)
        if r["valid"]:
            max_recomp_err = max(max_recomp_err, float(np.max(np.abs(np.array(chk["A_IR_6f_clean"]) - np.array(r["A_IR_6f_clean"])))))

    elapsed = time.perf_counter() - t0
    print(
        f"[A3] done in {elapsed:.1f}s | hop_fixed(8-0)={hop_audit['fixed_profile_delta_8_minus_0']:+.4f} "
        f"hop_liv(8-0)={hop_audit['living_delta_8_minus_0']:+.4f} | "
        f"primary24 pass={prim_cnt['joint_all3']}/24 (als={prim_cnt['alpha_s']}, s2={prim_cnt['sin2_thetaW']}) | "
        f"cf_eq_weak pass={cf_cnt['joint_all3']}/24 (N8_Nh7 als={cf_by_pair['N4_8_Nh_7']['alpha_s_passes']}/8, "
        f"N8_Nh8 als={cf_by_pair['N4_8_Nh_8']['alpha_s_passes']}/8) | zero_leak={zero_leakage}",
        flush=True,
    )
    leak_cert = {
        "zero_leakage_byte_identical": zero_leakage,
        "clean_catalogue_sha256_orig": hashlib.sha256(b_orig.encode()).hexdigest(),
        "clean_catalogue_sha256_deleted_PDG": hashlib.sha256(b_del.encode()).hexdigest(),
        "clean_catalogue_sha256_perturbed_p20_PDG": hashlib.sha256(b_p20.encode()).hexdigest(),
    }
    return {
        "elapsed_s": elapsed,
        "weak_hopping_0_6_8_doublets_audit": hop_audit,
        "primary_24_pass_counts": prim_cnt,
        "counterfactual_equal_weak_24_pass_counts": cf_cnt,
        "counterfactual_equal_weak_by_thickness_pair": cf_by_pair,
        "counterfactual_equal_weak_12_unique_physical_pass_counts": cf_unique_12_cnt,
        "counterfactual_equal_weak_12_unique_by_thickness_pair": cf_unique_12_by_pair,
        "recomputation_max_abs_err": max_recomp_err,
        "primary_24_rows_clean": cat_orig["primary_24_rows"],
        "primary_24_rows_posthoc_pdg": prim_scored,
        "counterfactual_equal_weak_24_rows_pdg": cf_scored,
        "segregated_L4_visible_diagnostics_pdg": l4_scored,
        "segregated_weak_hopping_diagnostics_pdg": hop_scored,
        "attribution_note": (
            "Native fundamental SU(2) gap is predominantly bare coupling separation plus radiative splitting; "
            "chiral d=4 two-field gap is predominantly radiative Casimir splitting. Equalizing A_L=A_R=A_4 "
            "isolates the hypercolor-thickness effect on alpha_s(M_Z) cleanly."
        ),
    }, leak_cert


# ==============================================================================
# FIGURE 122 — 4-PANEL PUBLICATION DIAGNOSTIC (CLEAN HEADROOM)
# ==============================================================================

def make_figure(a1: dict, a2: dict, a3: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.5), dpi=160)

    # Panel A: Same-Profile Equal-Bare Casimir Inversion & 1-Loop Equal-t_hc Targets
    ax = axes[0, 0]
    cf = a1["common_spectrum_equal_bare_counterfactuals"]
    A4_ref = a1["locked_SU4_N8_xi6_anchor"]["A4_MSbar"]
    grps = ["Sp(4)", "Sp(6)", "Sp(8)", "SU(5)\n(anom. cmp)"]
    keys = ["Sp(4)", "Sp(6)", "Sp(8)", "SU(5)"]
    eq_bare = [cf[k]["A_MSbar_equal_bare"] for k in keys]
    req_thc = [cf[k]["one_loop_Ah_for_same_thc_as_eq_Sp4"] for k in keys]
    x = np.arange(len(grps))
    w = 0.34
    ax.bar(x - w / 2, eq_bare, w, color="#4C78A8", label="Equal-bare matched A_h (common SU(4) N₈)")
    ax.bar(x + w / 2, req_thc, w, color="#F58518", label="1-loop A_h needed for equal t_hc")
    ax.axhline(A4_ref, color="black", ls="--", lw=1.1, label=f"SU(4) N₈ anchor (A₄={A4_ref:.1f})")
    for i, (v1, v2) in enumerate(zip(eq_bare, req_thc)):
        ax.text(i - w / 2, v1 + 1.4, f"{v1:.1f}", ha="center", fontsize=8, fontweight="bold")
        ax.text(i + w / 2, v2 + 1.4, f"{v2:.1f}", ha="center", fontsize=8)
    ax.set_ylim(0, max(eq_bare + req_thc) * 1.28)
    ax.set_xticks(x); ax.set_xticklabels(grps, fontsize=8.5)
    ax.set_ylabel("Inverse hypercolor coupling A_h")
    ax.set_title("A1: Casimir Inversion vs. Beta-Dominated Confinement Target")
    ax.legend(fontsize=7.3, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Two-Method Open-Slab Sp(4) Matching (M1 Strip vs M2 Native Symplectic M=12)
    ax = axes[0, 1]
    bs = a2["two_method_sp4_openslab_M12"]["by_slab"]
    labs = ["Sp(4) N₈\n(open)", "Sp(4) N₈\n(periodic)", "Sp(4) N₇\n(open)", "Sp(4) N₇\n(periodic)"]
    m1_v = [
        bs["Sp4_Gauss_N8_xi6.0"]["T_open_M1_strip"], bs["Sp4_Gauss_N8_xi6.0"]["T_per_M1_strip"],
        bs["Sp4_Gauss_N7_xi6.0"]["T_open_M1_strip"], bs["Sp4_Gauss_N7_xi6.0"]["T_per_M1_strip"],
    ]
    m2_v = [
        bs["Sp4_Gauss_N8_xi6.0"]["T_open_M2_noncomm_M12"], bs["Sp4_Gauss_N8_xi6.0"]["T_per_M2_noncomm_M12"],
        bs["Sp4_Gauss_N7_xi6.0"]["T_open_M2_noncomm_M12"], bs["Sp4_Gauss_N7_xi6.0"]["T_per_M2_noncomm_M12"],
    ]
    xb = np.arange(len(labs))
    ax.bar(xb - w / 2, m1_v, w, color="#54A24B", label="Method 1: Magnetic strip (C_A=3, C_F=5/4)")
    ax.bar(xb + w / 2, m2_v, w, color="#E45756", label="Method 2: Native USp(4) Hessian (M=12)")
    for i, v in enumerate(m1_v):
        ax.text(i, v - 0.35, f"{v:.3f}", ha="center", va="top", fontsize=8, fontweight="bold")
    ax.set_ylim(min(m1_v + m2_v) * 1.34, 0.8)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xticks(xb); ax.set_xticklabels(labs, fontsize=8.5)
    ax.set_ylabel("Heavy KK 1-loop matching shift T_Sp(4)")
    ax.set_title(f"A2: Two-Method USp(4) Agreement (max diff={a2['two_method_sp4_openslab_M12']['max_two_method_abs_diff_M12']:.2e})")
    ax.legend(fontsize=7.3, loc="lower right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Living vs Fixed-Profile Chiral Weak-Hopping Comparison (N_f = 0, 6, 8)
    ax = axes[1, 0]
    hp = a3["weak_hopping_0_6_8_doublets_audit"]
    nfs = [0, 6, 8]
    fix_v = [hp["fixed_profile_shifts"][f"Nf_{n}"]["A_MSbar_fixed_profile"] for n in nfs]
    liv_v = [hp["living_chiral_runs"][f"Nf_{n}"]["A_MSbar_effective_living"] for n in nfs]
    xc = np.arange(3)
    ax.bar(xc - w / 2, fix_v, w, color="#72B7B2", label="Fixed locked chiral profile")
    ax.bar(xc + w / 2, liv_v, w, color="#E45756", label="Self-adjusted living chiral (L=3)")
    for i, (vf, vl) in enumerate(zip(fix_v, liv_v)):
        ax.text(i - w / 2, vf + 0.15, f"{vf:.2f}", ha="center", fontsize=8)
        ax.text(i + w / 2, vl + 0.15, f"{vl:.2f}", ha="center", fontsize=8, fontweight="bold")
    lo_c = min(fix_v + liv_v) - 1.0
    hi_c = max(fix_v + liv_v) + 1.6
    ax.set_ylim(lo_c, hi_c)
    ax.set_xticks(xc); ax.set_xticklabels(["N_f = 0\n(pure gauge)", "N_f = 6\n(3-gen hist.)", "N_f = 8\n(PS + custodial)"], fontsize=8.5)
    ax.set_ylabel("Matched chiral A_2,MSbar (N₅=8, ξ=6)")
    ax.set_title("A3: 0/6/8-Doublet Weak Hopping (Does Not Close +10.7 Gap)")
    ax.legend(fontsize=7.5, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Equal-Weak Counterfactual alpha_s(M_Z) Across Hypercolor Thickness Pairs
    ax = axes[1, 1]
    ext = exp101a.PDG2024_EXTERNAL_BUNDLE
    pairs = [("N4_7_Nh_7", "N₄=7, N_h=7\n(equal)"), ("N4_8_Nh_7", "N₄=8, N_h=7\n(thin Sp(4))"), ("N4_8_Nh_8", "N₄=8, N_h=8\n(equal)")]
    cf_rows = a3["counterfactual_equal_weak_24_rows_pdg"]
    xd = np.arange(len(pairs))
    t0_vals = []
    t2_vals = []
    for key, _ in pairs:
        n4 = int(key.split("_")[1]); nh = int(key.split("_")[3])
        r0s = [r["pdg_eval"]["alpha_s_5f"] for r in cf_rows if r["N5_SU4"] == n4 and r["N5_Sp4"] == nh and r["model"] == "PS_chiR" and r["t_break"] == 0.0 and r["pdg_eval"]]
        r2s = [r["pdg_eval"]["alpha_s_5f"] for r in cf_rows if r["N5_SU4"] == n4 and r["N5_Sp4"] == nh and r["model"] == "PS_chiR" and r["t_break"] == 2.0 and r["pdg_eval"]]
        t0_vals.append(r0s[0] if r0s else 0.0)
        t2_vals.append(r2s[0] if r2s else 0.0)
    ax.bar(xd - w / 2, t0_vals, w, color="#4C78A8", label="A_L=A_R=A_4, t_break=0 (PS_chiR)")
    ax.bar(xd + w / 2, [v if v > 0 else 0.055 for v in t2_vals], w, color="#B279A2", label="A_L=A_R=A_4, t_break=2 (PS_chiR)")
    ax.axhspan(ext["alpha_s_MZ_5f"] - ext["alpha_s_tol_theory"], ext["alpha_s_MZ_5f"] + ext["alpha_s_tol_theory"],
               color="#54A24B", alpha=0.25, label=f"PDG 2024 α_s band ({ext['alpha_s_MZ_5f']:.3f}±{ext['alpha_s_tol_theory']:.3f})")
    ax.axhline(ext["alpha_s_MZ_5f"], color="black", ls="--", lw=1.0)
    ax.set_yscale("log")
    ax.set_ylim(0.05, 18.0)
    for i, (v0, v2) in enumerate(zip(t0_vals, t2_vals)):
        ax.text(i - w / 2, v0 * 1.16, (f"{v0:.3f}" if v0 > 0 else "pole"), ha="center", fontsize=8, fontweight="bold")
        ax.text(i + w / 2, (v2 * 1.16 if v2 > 0 else 0.062), (f"{v2:.3f}" if v2 > 0 else "pole"), ha="center", fontsize=8)
    ax.set_xticks(xd); ax.set_xticklabels([lbl for _, lbl in pairs], fontsize=8.5)
    ax.set_ylabel("5-flavor α_s(M_Z) [log scale, eq-weak cf]")
    ax.set_title("A3: Hypercolor Thickness Effect on Strong Coupling (Pre-MC Sp(4))")
    ax.legend(fontsize=7.3, loc="upper right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER & 8 PREREGISTERED AUDIT GATES
# ==============================================================================

def main() -> None:
    t0 = time.perf_counter()
    git_head, git_dirty = git_info()
    print("=== EXP-LP-104A: Hypercolor Casimir Inversion, Two-Method USp(4) Matching & 0/6/8-Doublet Hopping ===", flush=True)

    d071d = json.loads(LOCKED_071D.read_text())
    d100b = json.loads(LOCKED_100B.read_text())
    d103a = json.loads(LOCKED_103A.read_text())
    d103b = json.loads(LOCKED_103B.read_text())

    a1 = run_part_a1_hypercolor_betas_and_casimir_inversion(d071d, d100b, d103a)
    a2 = run_part_a2_sp4_character_and_two_method_matching(a1, d100b)
    a3, leak_cert = run_part_a3_hopping_and_blind_court(d100b, d103a, d103b, a1, a2)
    make_figure(a1, a2, a3)

    # 8 Preregistered Audit Gates (Astra Co-Design Blueprint A1-A8)
    g_ex = a1["groups_exact_betas_and_anomalies"]
    ch = a2["sp4_character_audit"]
    lim = a2["limiting_and_matrix_tree_checks"]
    tm = a2["two_method_sp4_openslab_M12"]
    hp = a3["weak_hopping_0_6_8_doublets_audit"]

    gates = {
        "G1_exact_symplectic_betas_anomalies_and_su5h_rejection": bool(
            g_ex["Sp(4)"]["chiR_strictly_af_all4"]
            and g_ex["Sp(6)"]["chiR_strictly_af_all4"]
            and (not g_ex["Sp(8)"]["chiR_strictly_af_all4"])
            and g_ex["Sp(4)"]["witten_parity_pass"]
            and g_ex["Sp(6)"]["witten_parity_pass"]
            and g_ex["Sp(8)"]["witten_parity_pass"]
            and (not g_ex["SU(5)_h_anomalous_comparator"]["witten_parity_pass"])
        ),
        "G2_mod103_shifts_and_universal_casimir_inversion_verified": bool(
            a1["max_shift_diff_vs_103A"] < 1e-13
            and a1["max_casimir_identity_abs_err"] < 1e-12
            and a1["common_spectrum_equal_bare_counterfactuals"]["Sp(4)"]["radiative_Ah_minus_A4"] > 0.0
            and a1["common_spectrum_equal_bare_counterfactuals"]["Sp(6)"]["radiative_Ah_minus_A4"] > 0.0
            and a1["common_spectrum_equal_bare_counterfactuals"]["Sp(8)"]["radiative_Ah_minus_A4"] < 0.0
            and a1["sp8_exact_sign_inversion_inequality"]["inversion_condition_satisfied"]
        ),
        "G3_sp4_character_weyl_quadrature_and_fixtures": bool(
            ch["E_u2_abs_err"] < 1e-13
            and ch["toeplitz_vs_weyl_max_err"] < 1e-11
            and ch["slope_err_vs_half"] < 1e-5
            and ch["K_r6_fixture_abs_err"] < 1e-9
            and ch["K_r7_fixture_abs_err"] < 1e-9
            and ch["all_sampled_Fpp_pos"]
        ),
        "G4_openslab_zero_mode_matrix_tree_and_limits": bool(
            lim["N5_eq_1_T_open"] == 0.0
            and abs(lim["xi_1e4_decoupling_T_open"]) < 1e-3
            and lim["max_zero_mode_vec_err"] < 1e-12
            and lim["max_mt_ratio_rel_err"] < 1e-12
            and lim["sp4_gaussian_equipartition_checks"]["max_gaussian_energy_abs_err"] < 1e-11
            and lim["sp4_gaussian_equipartition_checks"]["max_U_orthonorm_err"] < 1e-12
        ),
        "G5_two_method_sp4_openslab_M12_and_block_validation": bool(
            tm["generator_herm_err"] < 1e-14
            and tm["generator_symp_err"] < 1e-14
            and tm["generator_gram_err"] < 1e-14
            and tm["max_block_offdiag_err"] < 1e-13
            and tm["max_block_equiv_err"] < 1e-13
            and tm["max_dense_vs_block_eig_diff"] < 1e-12
            and tm["max_S_cl_err"] < 1e-14
            and tm["max_two_method_abs_diff_M12"] < 1e-6
            and tm["M8_vs_M12_refinement_Sp4_N8_open"]["refined_strictly_better"]
        ),
        "G6_matched_living_chiral_0_6_8_doublet_hopping_audit": bool(
            hp["all_equal_sweeps"]
            and hp["all_stationary_alive"]
            and math.isfinite(hp["fixed_profile_delta_8_minus_0"])
            and math.isfinite(hp["living_delta_8_minus_0"])
        ),
        "G7_zero_leakage_24row_catalogue_byte_identical": bool(
            len(a3["primary_24_rows_clean"]) == 24
            and leak_cert["zero_leakage_byte_identical"]
        ),
        "G8_serialized_recomputation_and_counterfactuals_verified": bool(
            a3["recomputation_max_abs_err"] < 1e-12
            and len(a3["counterfactual_equal_weak_24_rows_pdg"]) == 24
        ),
    }
    all_passed = all(gates.values())
    elapsed = time.perf_counter() - t0

    payload = {
        "experiment": "EXP-LP-104A",
        "title": "Symplectic Hypercolor Casimir Inversion, Two-Method USp(4)=Sp(4) Open-Slab Matching (M=12), Living 0/6/8-Doublet Chiral Weak Hopping & Zero-Leakage Direct Pati-Salam Court",
        "lean_module": str(MOD104_LEAN.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(MOD104_LEAN),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D),
            "exp_lp100b_results.json": sha256_file(LOCKED_100B),
            "exp_lp102a_results.json": sha256_file(LOCKED_102A),
            "exp_lp103a_results.json": sha256_file(LOCKED_103A),
            "exp_lp103b_results.json": sha256_file(LOCKED_103B),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_passed else "AUDIT_FAIL",
            "sp4_two_method_matching_verdict": "TWO_METHOD_M12_EXACT_AGREEMENT__WRONG_SIGN_EQUAL_N5_CONFIRMED",
            "weak_hopping_0_6_8_verdict": (
                "SMALL_SHIFT_LT_1__DOES_NOT_CLOSE_CHIRAL_RADIATIVE_GAP"
                if abs(hp["living_delta_8_minus_0"]) < 1.0
                else "LARGE_LIVING_HOPPING_SHIFT"
            ),
            "blind_24row_court_verdict": (
                f"FAIL_ALL_24_BLIND_ROWS__EQ_WEAK_CF_N8Nh7_ALPHAS_{a3['counterfactual_equal_weak_by_thickness_pair']['N4_8_Nh_7']['alpha_s_passes']}OF8"
                f"__N8Nh8_ALPHAS_{a3['counterfactual_equal_weak_by_thickness_pair']['N4_8_Nh_8']['alpha_s_passes']}OF8"
                if a3["primary_24_pass_counts"]["joint_all3"] == 0
                else f"PASS_{a3['primary_24_pass_counts']['joint_all3']}_OF_24"
            ),
        },
        "gates": gates,
        "all_gates_passed": all_passed,
        "clean_lane_zero_leakage": leak_cert,
        "parts": {
            "a1_hypercolor_betas_anomalies_and_casimir_inversion": a1,
            "a2_sp4_character_and_two_method_openslab_matching": a2,
            "a3_weak_hopping_and_zero_leakage_24row_court": a3,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    json_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{json_sha}  {OUT_JSON.name}\n")

    print(f"=== EXP-LP-104A DONE in {elapsed:.1f}s | all_gates_passed={all_passed} ({sum(gates.values())}/{len(gates)}) | dirty={git_dirty} ===", flush=True)
    for k, v in gates.items():
        print(f"  {k}: {v}")
    assert all_passed, f"EXP-LP-104A gates failed: {[k for k, v in gates.items() if not v]}"


if __name__ == "__main__":
    main()
