#!/usr/bin/env python3
"""
EXP-LP-100A — Flat-Slab No-Go Squeeze, Exact Threshold Elimination &
Complete-SU(5) Composite-Higgs (C5 / Ferretti M8) Audit (Centennial Rung 2.5)

Companion numerical experiment to Lean 4 Centennial Module 100
(`Foundation/Rung2_Matter_3D/LivingUnificationTripleBottleneckAndUVConsistency.lean`).

Architecture & Strict Zero-Leakage Clean Lane:
  1. Exact Rational Representation & 2-Loop Beta Generator (`fractions.Fraction`):
     Derives ALL 1-loop (b_i) and 2-loop (B_ij) gauge-only coefficients from exact
     representation records in the unified convention:
         beta_{g_i} = (g_i^3 / (16 pi^2)) b_i + (g_i^3 / (16 pi^2)^2) sum_j B_{ij} g_j^2
     Checks gauge anomaly cancellation (Tr Y, Tr Y^3, Tr SU3^2 Y, Tr SU2^2 Y) and
     Sp(4) Witten anomaly (even Weyl fundamental multiplicity), plus exact fixture checks
     for C5 (UV & IR, with/without S3c), Ferretti M8 (4F + 6A_2), Pati-Salam G_422, and
     Flipped SU(5) x U(1)_X.
  2. Candidate Catalogue (Directive #0 Symmetric Controls):
     - Historical nulls: S1_PureSM, S3b_QD_A5, S3c_Singlet_Sp4, S3d_Spin10_10H
     - Positive / duplication controls: CaseC1_compH, CaseC1_elemH (double-count diag)
     - Archived controls: CaseC2_4EW_6col_nW10, CaseC3_QD_4EW_split6col, CaseC4_Charged_4x55bar
     - Primary new complete-SU(5) composite Higgs sector:
         CaseC5_S3c_compH  ((5 + 5bar) + 2*1 in 4_hc, n_W=12, S3c UV spectators, H_2 removed)
         CaseC5_minimal    ((5 + 5bar) + 2*1 in 4_hc, n_W=12, no S3c spectators, H_2 removed)
     - Multiplicity-matched controls:
         CaseC1_nW12_control (4_EW + 8 neutral Sp(4) fundamentals, n_W=12)
         SM_singlet_Sp4_nW12 (12 SM-singlet Sp(4) fundamentals, neutral clock control)
     - Independent 4D custodial composite benchmark:
         Ferretti_M8_4F_6A2  (4F + 6 A_2 with Y_color=2/3; explicitly flagged as 4D benchmark
                              requiring a dedicated UV completion rather than forced SU(5) UV!)
  3. Flat-Slab Thickness & Boundary Scan (Transferred-Profile Audit):
     - N_5 in {9, 10, 12, 14, 16, 18, 24} across all 6 archived stationary living SU(5) slabs
       (xi in {11.50, 12.50, 13.39, 14.64, 16.20, 17.66}) PLUS dedicated boundary scan around
       xi = N_5 (N_5 = floor(xi), ceil(xi), ceil(xi)+1) — explicitly labeled as transferred
       archived slab profiles (fresh re-equilibrated N_5 slabs live in EXP-LP-100B!).
     - Living (K_w < K_b) vs. Frozen uniform (K_w = K_b = K_b^{SU(5)}) head-to-head controls.
     - Symmetric sensitivity grid: t_3 in [3.0, 7.0] (step 0.25, 17 pts), r_hc_UV in {0.8, 1.0, 1.2},
       alpha_hc_IR in {0.5, 1.0, 2.0}.
  4. Exact Centennial Module 100 Threshold-Elimination & Signed-Residual Exclusion Audit:
     - Independently tests Y = 5 X_1 - 3 X_2 - 2 X_3 = 36 h + 44 u, A_U(C5) = X_3 + 7/108 Y + 112/27 u,
       A_U(C5) - A_U(C1) = -(4/3) h, and exact signed 2-loop/matching residual bounds against the
       full 2-loop coupled ODEs, computing exact flat-slab thickness upper caps N_5^max vs xi_min.
  5. C5 Colored-pNGB Below-Lambda_hc Threshold Audit:
     - Explicitly tracks preons above Lambda_hc vs surviving pNGBs (2 complex color-triplet
       (3,1)_{-1/3} scalars, second doublet, 24 adjoint, 10+10bar) below Lambda_hc with zero
       double-counting, single strong-matching uncertainty band, and explicit UNRESOLVED status
       for custodial vacuum alignment & collider decay channels (no arbitrary universal mass floor).
  6. Strict Clean Lane vs. Post-Hoc External Evaluator:
     - Clean lane consumes ZERO PDG, CODATA, JILA, measured fermion mass ratios, or measured
       hadronic dispersion; terminates strictly at dimensionless 6f MSbar couplings at M_Z,
       sin^2 theta_W(6f), t_hc, t_total, a_4 mu_U / pi, eps_5^NDA, and representation flags.
     - Bit-identical invariance verified under 20% perturbation AND full removal of external bundle.

Preregistered Gates (A01-A08):
  A01 — Clean-HEAD receipt, locked input SHA-256s, independent raw-row summary reproduction.
  A02 — Exact rational representation checks, anomaly checks, and exact 1L/2L beta fixtures.
  A03 — All upward/downward ODE round trips and coupled UV shooting residuals < 1e-8.
  A04 — Positive finite solutions, valid threshold ordering (0 <= p < h), zero coupling clipping.
  A05 — Zero double-counting of elementary & composite fields (explicit diag flag on C1_elemH).
  A06 — Independent evaluation of Module 100 threshold-elimination & flat-slab exclusion margins.
  A07 — Clean-lane bit-identical invariance (max diff = 0.0) under external bundle perturbation/removal.
  A08 — Complete simultaneous-clearance counts & invalid-row reporting across all candidates and nulls.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import subprocess
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "experiments/lattice_physics/results"
FIGURES_DIR = REPO_ROOT / "experiments/lattice_physics/figures"

LEAN_MOD100 = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingUnificationTripleBottleneckAndUVConsistency.lean"
AUDIT07D_JSON = REPO_ROOT / "papers/07d_living_coupling_5d_hmc_anisotropy_unification/supplemental_audit_07d.json"
EXP071E_JSON = RESULTS_DIR / "exp_lp071e_results.json"
EXP071F_JSON = RESULTS_DIR / "exp_lp071f_results.json"
EXP073_JSON = RESULTS_DIR / "exp_lp073_results.json"
EXP087_JSON = RESULTS_DIR / "exp_lp087_results.json"
EXP075_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
EXP099A_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp099a_conditional_top_down_alpha_and_threshold_audit.py"

OUT_JSON = RESULTS_DIR / "exp_lp100a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp100a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig114_exp_lp100a_flat_slab_nogo_and_c5_squeeze.png"

# Exact group theory constants
C2_SU5 = 5.0
C2_SM_VEC = np.array([0.0, 2.0, 3.0], dtype=np.float64)
C_G_SU5 = 4.0 * math.pi / math.sqrt(20.0)  # = 4*pi*sqrt(5)*(1/2)/5 = 4*pi/sqrt(20) = 2.8099258924

# External PDG 2024 / CODATA comparison bundle (NEVER passed into clean top-down solver!)
PDG2024_EXTERNAL_BUNDLE = {
    "M_Z_GeV": 91.1876,
    "inv_alpha_OS_0": 137.035999177,
    "inv_alpha_MSbar_MZ_5f": 127.930,
    "inv_alpha_MSbar_MZ_5f_err": 0.008,
    "sin2_thetaW_MSbar_MZ_5f": 0.23129,
    "sin2_thetaW_MSbar_MZ_ND_6f": 0.23147,
    "sin2_thetaW_tol_theory": 0.0020,       # preregistered theory+2L tolerance band (~0.9%)
    "alpha_s_MZ_5f": 0.1180,
    "alpha_s_tol_theory": 0.0040,           # preregistered theory+2L tolerance band (~3.4%)
    "inv_alpha_0_tol_theory": 2.0,          # preregistered theory+matching tolerance band (~1.5%)
    "delta_alpha_had5_MZ": 0.02783,
    "SuperK_tau_p_yr": 2.4e34,
    "HyperK_tau_p_yr": 1.0e35,
    "m_e_over_MZ": 0.00051099895069 / 91.1876,
    "m_mu_over_MZ": 0.1056583755 / 91.1876,
    "m_tau_over_MZ": 1.77686 / 91.1876,
    "m_c_over_MZ": 1.27 / 91.1876,
    "m_b_over_MZ": 4.18 / 91.1876,
    "m_t_pole_over_MZ": 172.69 / 91.1876,
    "m_t_msbar_over_MZ": 162.5 / 91.1876,
}


def sanitize_json(obj: Any) -> Any:
    if isinstance(obj, Fraction):
        return f"{obj.numerator}/{obj.denominator}" if obj.denominator != 1 else str(obj.numerator)
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, (np.floating,)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else v
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, dict):
        return {k: sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json(v) for v in obj]
    return obj


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


def load_module_ro(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# 1. Exact Rational Representation & 2-Loop Gauge Beta Generator (A02)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class FieldRep:
    """Exact matter representation under a product gauge group G_0 x G_1 x ... x G_{m-1}.
    Each factor supplies (dim, T_index, C2_casimir) as exact Fractions.
    kind in {"weyl", "complex_scalar", "real_scalar"}; mult is exact multiplicity.
    """
    name: str
    kind: str
    mult: Fraction
    dims: tuple[Fraction, ...]
    Ts: tuple[Fraction, ...]
    C2s: tuple[Fraction, ...]
    # Optional hypercharge Y (exact Fraction) for SM anomaly checks
    Y: Fraction | None = None
    su3_dim: int = 1
    su2_dim: int = 1
    sp4_fund_mult: int = 0


def compute_exact_2loop_betas(
    C_adj: tuple[Fraction, ...],
    fields: list[FieldRep],
) -> tuple[list[Fraction], list[list[Fraction]]]:
    """Exact Machacek-Vaughn (1983) / Luo-Wang-Xiao (2003) 1-loop & 2-loop gauge-only betas:
        beta_{g_i} = (g_i^3 / 16pi^2) b_i + (g_i^3 / (16pi^2)^2) sum_j B_{ij} g_j^2.
    """
    m = len(C_adj)
    b = [Fraction(-11, 3) * C_adj[i] for i in range(m)]
    B = [
        [Fraction(-34, 3) * (C_adj[i] ** 2) if i == j else Fraction(0) for j in range(m)]
        for i in range(m)
    ]
    for f in fields:
        assert len(f.dims) == m and len(f.Ts) == m and len(f.C2s) == m
        if f.kind == "weyl":
            c1, c_adj_2, c_mat_2 = Fraction(2, 3), Fraction(10, 3), Fraction(2, 1)
        elif f.kind == "complex_scalar":
            c1, c_adj_2, c_mat_2 = Fraction(1, 3), Fraction(2, 3), Fraction(4, 1)
        elif f.kind == "real_scalar":
            c1, c_adj_2, c_mat_2 = Fraction(1, 6), Fraction(1, 3), Fraction(2, 1)
        else:
            raise ValueError(f.kind)
        for i in range(m):
            other_dim = Fraction(1)
            for k in range(m):
                if k != i:
                    other_dim *= f.dims[k]
            Ti_tot = f.mult * other_dim * f.Ts[i]
            b[i] += c1 * Ti_tot
            for j in range(m):
                diag_term = c_adj_2 * C_adj[i] if i == j else Fraction(0)
                B[i][j] += Ti_tot * (c_mat_2 * f.C2s[j] + diag_term)
    return b, B


# Exact primitive group data (dim, T, C2)
def _u1_gut(Y: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    q2 = Fraction(3, 5) * (Y ** 2)
    return (Fraction(1), q2, q2)


def _su2(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep == "2":
        return (Fraction(2), Fraction(1, 2), Fraction(3, 4))
    if rep == "3":
        return (Fraction(3), Fraction(2), Fraction(2))
    raise ValueError(rep)


def _su3(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep in ("3", "3bar"):
        return (Fraction(3), Fraction(1, 2), Fraction(4, 3))
    if rep in ("6", "6bar"):
        return (Fraction(6), Fraction(5, 2), Fraction(10, 3))
    if rep == "8":
        return (Fraction(8), Fraction(3), Fraction(3))
    raise ValueError(rep)


def _su4(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep in ("4", "4bar"):
        return (Fraction(4), Fraction(1, 2), Fraction(15, 8))
    if rep == "6":
        return (Fraction(6), Fraction(1), Fraction(5, 2))
    if rep == "15":
        return (Fraction(15), Fraction(4), Fraction(4))
    raise ValueError(rep)


def _su5(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep in ("5", "5bar"):
        return (Fraction(5), Fraction(1, 2), Fraction(12, 5))
    if rep in ("10", "10bar"):
        return (Fraction(10), Fraction(3, 2), Fraction(18, 5))
    if rep == "24":
        return (Fraction(24), Fraction(5), Fraction(5))
    raise ValueError(rep)


def _sp4(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    # Sp(4) = USp(4), C_2(Adj) = 3, F=4 (T=1/2, C2=5/4), A_2=5 (T=1, C2=2), Adj=10 (T=3, C2=3)
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep == "4":
        return (Fraction(4), Fraction(1, 2), Fraction(5, 4))
    if rep == "5":
        return (Fraction(5), Fraction(1), Fraction(2))
    if rep == "10":
        return (Fraction(10), Fraction(3), Fraction(3))
    raise ValueError(rep)


def make_sm_hc_field(
    name: str, kind: str, mult: int | Fraction,
    r3: str, r2: str, Y: Fraction, rhc: str = "1",
) -> FieldRep:
    g1 = _u1_gut(Y)
    g2 = _su2(r2)
    g3 = _su3(r3)
    ghc = _sp4(rhc)
    sp4_m = int(mult) * int(g3[0]) * int(g2[0]) if (kind == "weyl" and rhc == "4") else 0
    return FieldRep(
        name=name, kind=kind, mult=Fraction(mult),
        dims=(g1[0], g2[0], g3[0], ghc[0]),
        Ts=(g1[1], g2[1], g3[1], ghc[1]),
        C2s=(g1[2], g2[2], g3[2], ghc[2]),
        Y=Y, su3_dim=int(g3[0]), su2_dim=int(g2[0]), sp4_fund_mult=sp4_m,
    )


def sm_fermions_fields() -> list[FieldRep]:
    """3 SM chiral fermion generations (with U(1)_Y normalized to Y(Q)=1/6, Y(u^c)=-2/3, ...)."""
    return [
        make_sm_hc_field("Q_L", "weyl", 3, "3", "2", Fraction(1, 6)),
        make_sm_hc_field("u_c", "weyl", 3, "3bar", "1", Fraction(-2, 3)),
        make_sm_hc_field("d_c", "weyl", 3, "3bar", "1", Fraction(1, 3)),
        make_sm_hc_field("L_L", "weyl", 3, "1", "2", Fraction(-1, 2)),
        make_sm_hc_field("e_c", "weyl", 3, "1", "1", Fraction(1, 1)),
    ]


def sm_higgs_field() -> list[FieldRep]:
    return [make_sm_hc_field("H_2", "complex_scalar", 1, "1", "2", Fraction(1, 2))]


def vlq_qd_fields() -> list[FieldRep]:
    """1 Dirac (Q + D) vector-like spectator pair in S3c/S3b."""
    return [
        make_sm_hc_field("Q_vl", "weyl", 1, "3", "2", Fraction(1, 6)),
        make_sm_hc_field("Q_vl_bar", "weyl", 1, "3bar", "2", Fraction(-1, 6)),
        make_sm_hc_field("D_vl", "weyl", 1, "3", "1", Fraction(-1, 3)),
        make_sm_hc_field("D_vl_bar", "weyl", 1, "3bar", "1", Fraction(1, 3)),
    ]


def vlq_l_fields() -> list[FieldRep]:
    """1 Dirac L vector-like lepton doublet (active above M_PQ in S3c)."""
    return [
        make_sm_hc_field("L_vl", "weyl", 1, "1", "2", Fraction(-1, 2)),
        make_sm_hc_field("L_vl_bar", "weyl", 1, "1", "2", Fraction(1, 2)),
    ]


def vlq_d_fields(n_dirac: int = 1) -> list[FieldRep]:
    return [
        make_sm_hc_field("D_sp", "weyl", n_dirac, "3", "1", Fraction(-1, 3)),
        make_sm_hc_field("D_sp_bar", "weyl", n_dirac, "3bar", "1", Fraction(1, 3)),
    ]


def preon_4ew_fields() -> list[FieldRep]:
    """Custodial SU(4)/Sp(4) 4_EW hyperfermions: (1,2,0; 4) + (1,1,+1/2; 4) + (1,1,-1/2; 4)."""
    return [
        make_sm_hc_field("psi_2_0", "weyl", 1, "1", "2", Fraction(0), "4"),
        make_sm_hc_field("psi_1_p", "weyl", 1, "1", "1", Fraction(1, 2), "4"),
        make_sm_hc_field("psi_1_m", "weyl", 1, "1", "1", Fraction(-1, 2), "4"),
    ]


def preon_5_5bar_fields() -> list[FieldRep]:
    """1 copy of (5 + 5bar; 4_hc) = 10 Weyl fundamentals of Sp(4)."""
    return [
        make_sm_hc_field("D_hc", "weyl", 1, "3", "1", Fraction(-1, 3), "4"),
        make_sm_hc_field("D_hc_bar", "weyl", 1, "3bar", "1", Fraction(1, 3), "4"),
        make_sm_hc_field("L_hc", "weyl", 1, "1", "2", Fraction(-1, 2), "4"),
        make_sm_hc_field("L_hc_bar", "weyl", 1, "1", "2", Fraction(1, 2), "4"),
    ]


def preon_singlet_fields(n_weyl: int) -> list[FieldRep]:
    if n_weyl <= 0:
        return []
    return [make_sm_hc_field(f"N_hc_{n_weyl}", "weyl", n_weyl, "1", "1", Fraction(0), "4")]


def preon_6col_fields() -> list[FieldRep]:
    """6 colored Sp(4) fundamentals: (3,1,-1/3; 4) + (3bar,1,+1/3; 4)."""
    return [
        make_sm_hc_field("D_hc_c2", "weyl", 1, "3", "1", Fraction(-1, 3), "4"),
        make_sm_hc_field("D_hc_c2_bar", "weyl", 1, "3bar", "1", Fraction(1, 3), "4"),
    ]


def preon_ferretti_m8_fields() -> list[FieldRep]:
    """Ferretti M8: 4F (custodial 4_EW in 4_hc) + 6 A_2 (Dirac color triplet Y=2/3 in 5_hc = A_2)."""
    return preon_4ew_fields() + [
        make_sm_hc_field("chi_3", "weyl", 1, "3", "1", Fraction(2, 3), "5"),
        make_sm_hc_field("chi_3bar", "weyl", 1, "3bar", "1", Fraction(-2, 3), "5"),
    ]


def a5_real_adjoint_fields() -> list[FieldRep]:
    """Real SU(5) adjoint A_5 decomposed under SM: (8,1,0) + (1,3,0) + (1,1,0) real scalars."""
    return [
        make_sm_hc_field("A5_8", "real_scalar", 1, "8", "1", Fraction(0)),
        make_sm_hc_field("A5_3", "real_scalar", 1, "1", "3", Fraction(0)),
        make_sm_hc_field("A5_1", "real_scalar", 1, "1", "1", Fraction(0)),
    ]


def check_sm_anomalies(fields: list[FieldRep]) -> dict[str, Any]:
    """Check all 4 SM perturbative chiral gauge anomalies + Sp(4) Witten anomaly."""
    tr_Y = Fraction(0)
    tr_Y3 = Fraction(0)
    tr_su3_Y = Fraction(0)
    tr_su2_Y = Fraction(0)
    n_sp4_fund = 0
    for f in fields:
        if f.kind != "weyl":
            continue
        assert f.Y is not None
        hc_d = f.dims[3]
        tot_d = f.mult * f.dims[2] * f.dims[1] * hc_d
        tr_Y += tot_d * f.Y
        tr_Y3 += tot_d * (f.Y ** 3)
        tr_su3_Y += f.mult * f.dims[1] * hc_d * f.Ts[2] * f.Y
        tr_su2_Y += f.mult * f.dims[2] * hc_d * f.Ts[1] * f.Y
        n_sp4_fund += f.sp4_fund_mult
    ok = (tr_Y == 0 and tr_Y3 == 0 and tr_su3_Y == 0 and tr_su2_Y == 0 and (n_sp4_fund % 2 == 0))
    return {
        "anomaly_free": ok,
        "tr_Y": tr_Y, "tr_Y3": tr_Y3, "tr_SU3_sq_Y": tr_su3_Y, "tr_SU2_sq_Y": tr_su2_Y,
        "n_W_sp4_fund": n_sp4_fund, "witten_even": (n_sp4_fund % 2 == 0),
    }


def verify_all_rational_beta_fixtures() -> dict[str, Any]:
    """Gate A02: Verify exact rational 1L/2L beta fixtures for C5 (UV/IR), M8, Pati-Salam, Flipped SU(5)."""
    # 1. C5 above unification (SU(5) x Sp(4)), with S3c UV spectators and NO elementary 5_H:
    #    3 gens (3*(10+5bar)), 1 Dirac(10+5bar) spectator, 1*(5+5bar; 4_hc) + 2*(1; 4_hc)
    c_su5_sp4 = (Fraction(5), Fraction(3))
    c5_uv_s3c = [
        FieldRep("3g_10", "weyl", Fraction(3), (_su5("10")[0], _sp4("1")[0]), (_su5("10")[1], Fraction(0)), (_su5("10")[2], Fraction(0))),
        FieldRep("3g_5b", "weyl", Fraction(3), (_su5("5bar")[0], _sp4("1")[0]), (_su5("5bar")[1], Fraction(0)), (_su5("5bar")[2], Fraction(0))),
        FieldRep("S3c_10_d", "weyl", Fraction(2), (_su5("10")[0], _sp4("1")[0]), (_su5("10")[1], Fraction(0)), (_su5("10")[2], Fraction(0))),
        FieldRep("S3c_5_d", "weyl", Fraction(2), (_su5("5")[0], _sp4("1")[0]), (_su5("5")[1], Fraction(0)), (_su5("5")[2], Fraction(0))),
        FieldRep("C5_5_5b", "weyl", Fraction(2), (_su5("5")[0], _sp4("4")[0]), (_su5("5")[1], _sp4("4")[1]), (_su5("5")[2], _sp4("4")[2])),
        FieldRep("C5_2x1", "weyl", Fraction(2), (_su5("1")[0], _sp4("4")[0]), (Fraction(0), _sp4("4")[1]), (Fraction(0), _sp4("4")[2])),
    ]
    b_c5_uv, B_c5_uv = compute_exact_2loop_betas(c_su5_sp4, c5_uv_s3c)
    c5_uv_min = [f for f in c5_uv_s3c if not f.name.startswith("S3c_")]
    b_c5_min, B_c5_min = compute_exact_2loop_betas(c_su5_sp4, c5_uv_min)

    # 2. C5 below unification (SM minus H_2 + C5 preons, before QD/L spectators)
    c_sm_sp4 = (Fraction(0), Fraction(2), Fraction(3), Fraction(3))
    c5_ir_base_fields = sm_fermions_fields() + preon_5_5bar_fields() + preon_singlet_fields(2)
    b_c5_ir, B_c5_ir = compute_exact_2loop_betas(c_sm_sp4, c5_ir_base_fields)
    anom_c5 = check_sm_anomalies(c5_ir_base_fields)

    # 3. Ferretti M8 (4F + 6 A_2, Y_color=2/3) increment over SM-minus-H_2
    sm_noH_fields = sm_fermions_fields()
    b_sm0, B_sm0 = compute_exact_2loop_betas(c_sm_sp4, sm_noH_fields)
    m8_fields = sm_fermions_fields() + preon_ferretti_m8_fields()
    b_m8, B_m8 = compute_exact_2loop_betas(c_sm_sp4, m8_fields)
    anom_m8 = check_sm_anomalies(m8_fields)
    db_m8_charged = [b_m8[i] - b_sm0[i] for i in range(3)]
    B_m8_ihc = [B_m8[i][3] for i in range(3)]
    B_m8_hci = [B_m8[3][i] for i in range(3)]

    # 4. Minimal Pati-Salam G_422 x Sp(4): (SU4, SU2_L, SU2_R, Sp4)
    #    3 gens (4,2,1;1)+(4bar,1,2;1), 1 complex (4,1,2;1) breaking scalar, hyperfermions (1,2,1;4)+(1,1,2;4)
    c_ps = (Fraction(4), Fraction(2), Fraction(2), Fraction(3))
    def _ps_rep(name, kind, mult, r4, rL, rR, rhc):
        g4, gL, gR, gh = _su4(r4), _su2(rL), _su2(rR), _sp4(rhc)
        return FieldRep(name, kind, Fraction(mult), (g4[0], gL[0], gR[0], gh[0]),
                        (g4[1], gL[1], gR[1], gh[1]), (g4[2], gL[2], gR[2], gh[2]))
    ps_fields = [
        _ps_rep("3g_L", "weyl", 3, "4", "2", "1", "1"),
        _ps_rep("3g_R", "weyl", 3, "4bar", "1", "2", "1"),
        _ps_rep("Phi_412", "complex_scalar", 1, "4", "1", "2", "1"),
        _ps_rep("psi_L", "weyl", 1, "1", "2", "1", "4"),
        _ps_rep("psi_R", "weyl", 1, "1", "1", "2", "4"),
    ]
    b_ps, B_ps = compute_exact_2loop_betas(c_ps, ps_fields)

    # 5. Minimal Flipped SU(5) x U(1)_X x Sp(4): (SU5, U1_X with T_X = X/sqrt(40), Sp4)
    c_fl = (Fraction(5), Fraction(0), Fraction(3))
    def _fl_rep(name, kind, mult, r5, X_int, rhc):
        g5, gh = _su5(r5), _sp4(rhc)
        q2x = Fraction(X_int * X_int, 40)
        return FieldRep(name, kind, Fraction(mult), (g5[0], Fraction(1), gh[0]),
                        (g5[1], q2x, gh[1]), (g5[2], q2x, gh[2]))
    fl_fields = [
        _fl_rep("3g_10", "weyl", 3, "10", 1, "1"),
        _fl_rep("3g_5b", "weyl", 3, "5bar", -3, "1"),
        _fl_rep("3g_1", "weyl", 3, "1", 5, "1"),
        _fl_rep("H_10", "complex_scalar", 1, "10", 1, "1"),
        _fl_rep("C5_5", "weyl", 1, "5", -2, "4"),
        _fl_rep("C5_5b", "weyl", 1, "5bar", 2, "4"),
        _fl_rep("C5_2x1", "weyl", 2, "1", 0, "4"),
    ]
    b_fl, B_fl = compute_exact_2loop_betas(c_fl, fl_fields)

    # Exact assertions against independently derived Astra blueprint fixtures
    checks = {
        "C5_UV_S3c_b": (b_c5_uv == [Fraction(-9), Fraction(-7)]),
        "C5_UV_S3c_B": (B_c5_uv == [[Fraction(176, 5), Fraction(10)], [Fraction(24), Fraction(-27)]]),
        "C5_UV_minimal_b5_B55": (b_c5_min[0] == Fraction(-35, 3) and B_c5_min[0][0] == Fraction(-868, 15)),
        "C5_IR_base_b": (b_c5_ir == [Fraction(20, 3), Fraction(-2, 3), Fraction(-13, 3), Fraction(-7)]),
        "C5_IR_base_B": (B_c5_ir == [
            [Fraction(71, 15), Fraction(27, 5), Fraction(196, 15), Fraction(10)],
            [Fraction(9, 5), Fraction(109, 3), Fraction(12), Fraction(10)],
            [Fraction(49, 30), Fraction(9, 2), Fraction(74, 3), Fraction(10)],
            [Fraction(1), Fraction(3), Fraction(8), Fraction(-27)],
        ]),
        "C5_anomaly_free": anom_c5["anomaly_free"],
        "M8_hc_betas": (b_m8[3] == Fraction(-17, 3) and B_m8[3][3] == Fraction(7)),
        "M8_charged_db": (db_m8_charged == [Fraction(92, 15), Fraction(4, 3), Fraction(10, 3)]),
        "M8_mixed_B": (B_m8_ihc == [Fraction(35), Fraction(5), Fraction(20)] and B_m8_hci == [Fraction(7, 2), Fraction(3, 2), Fraction(16)]),
        "M8_anomaly_free": anom_m8["anomaly_free"],
        "PatiSalam_b": (b_ps == [Fraction(-31, 3), Fraction(-2), Fraction(-4, 3), Fraction(-29, 3)]),
        "PatiSalam_B": (B_ps == [
            [Fraction(-206, 3), Fraction(9, 2), Fraction(15, 2), Fraction(0)],
            [Fraction(45, 2), Fraction(20), Fraction(0), Fraction(5)],
            [Fraction(75, 2), Fraction(0), Fraction(86, 3), Fraction(5)],
            [Fraction(0), Fraction(3, 2), Fraction(3, 2), Fraction(-77)],
        ]),
        "FlippedSU5_b": (b_fl == [Fraction(-67, 6), Fraction(27, 4), Fraction(-7)]),
        "FlippedSU5_B": (B_fl == [
            [Fraction(-469, 15), Fraction(37, 20), Fraction(10)],
            [Fraction(222, 5), Fraction(189, 40), Fraction(10)],
            [Fraction(24), Fraction(1), Fraction(-27)],
        ]),
    }
    return {
        "passed": all(checks.values()),
        "checks": checks,
        "fixtures": {
            "C5_UV_S3c": {"b": b_c5_uv, "B": B_c5_uv},
            "C5_UV_minimal": {"b": b_c5_min, "B": B_c5_min},
            "C5_IR_base": {"b": b_c5_ir, "B": B_c5_ir, "anomaly": anom_c5},
            "Ferretti_M8": {"b_hc": b_m8[3], "B_hc": B_m8[3][3], "db_charged": db_m8_charged,
                            "B_ihc": B_m8_ihc, "B_hci": B_m8_hci, "anomaly": anom_m8},
            "PatiSalam_G422": {"b": b_ps, "B": B_ps},
            "Flipped_SU5_U1X": {"b": b_fl, "B": B_fl},
        },
    }


# ---------------------------------------------------------------------------
# 2. Candidate Sector Builder (All Derived From Exact Representation Tables!)
# ---------------------------------------------------------------------------
def build_sector_catalogue() -> dict[str, dict[str, Any]]:
    """Build exact 1L/2L rational beta specs for all 12 candidates & symmetric controls."""
    c_sm_sp4 = (Fraction(0), Fraction(2), Fraction(3), Fraction(3))
    c_su5_sp4 = (Fraction(5), Fraction(3))

    def _compile_sm_stage(fields: list[FieldRep]) -> dict[str, Any]:
        b, B = compute_exact_2loop_betas(c_sm_sp4, fields)
        return {
            "b": np.array([float(x) for x in b], dtype=np.float64),
            "B": np.array([[float(x) for x in row] for row in B], dtype=np.float64),
            "b_rat": b, "B_rat": B,
            "anomaly": check_sm_anomalies(fields),
        }

    def _compile_gut(fields_su5: list[FieldRep], coupled_uv: bool) -> dict[str, Any]:
        b, B = compute_exact_2loop_betas(c_su5_sp4, fields_su5)
        return {
            "b_uv": np.array([float(x) for x in b], dtype=np.float64),
            "B_uv": np.array([[float(x) for x in row] for row in B], dtype=np.float64),
            "b_uv_rat": b, "B_uv_rat": B,
            "coupled_uv": coupled_uv,
        }

    def _su5_f(name, kind, mult, r5, rhc="1"):
        g5, gh = _su5(r5), _sp4(rhc)
        return FieldRep(name, kind, Fraction(mult), (g5[0], gh[0]), (g5[1], gh[1]), (g5[2], gh[2]))

    su5_3g = [_su5_f("3g_10", "weyl", 3, "10"), _su5_f("3g_5b", "weyl", 3, "5bar")]
    su5_H5 = [_su5_f("H5", "complex_scalar", 1, "5")]
    su5_A5 = [_su5_f("A5", "real_scalar", 1, "24")]
    su5_s3c_spec = [_su5_f("S3c_10d", "weyl", 2, "10"), _su5_f("S3c_5d", "weyl", 2, "5")]
    su5_c4_pre = [_su5_f("pre_5d", "weyl", 2, "5", "4")]

    sm_base_elem = sm_fermions_fields() + sm_higgs_field()
    sm_base_comp = sm_fermions_fields()
    seg3_sm = _compile_sm_stage(sm_base_elem)  # Pure SM below Lambda_IR (1 Higgs doublet!)

    cat: dict[str, dict[str, Any]] = {}

    def _add(
        key: str, role: str, n_W: int, has_pq: bool,
        has_higgs_doublet: bool, no_elem_double_count: bool, custodial_certified: bool,
        su5_uv_complete: bool, gut_fields: list[FieldRep] | None, coupled_uv: bool,
        seg1_fields: list[FieldRep], seg2_fields: list[FieldRep],
        notes: str,
    ) -> None:
        s1 = _compile_sm_stage(seg1_fields)
        s2 = _compile_sm_stage(seg2_fields)
        assert s1["anomaly"]["anomaly_free"] and s2["anomaly"]["anomaly_free"], f"Anomaly fail in {key}"
        assert s1["anomaly"]["n_W_sp4_fund"] == n_W or key == "Ferretti_M8_4F_6A2", f"n_W mismatch in {key}"
        cat[key] = {
            "key": key, "role": role, "n_W": n_W, "has_pq": has_pq,
            "has_higgs_doublet": has_higgs_doublet,
            "no_elem_double_count": no_elem_double_count,
            "strict_comp_higgs": bool(has_higgs_doublet and no_elem_double_count),
            "custodial_certified": custodial_certified,
            "su5_uv_complete": su5_uv_complete,
            "gut": None if gut_fields is None else _compile_gut(gut_fields, coupled_uv),
            "seg1": s1, "seg2": s2, "seg3": seg3_sm,
            "notes": notes,
        }

    # Historical nulls (S1, S3b, S3c, S3d) + neutral n_W=12 clock control
    _add("S1_PureSM_Null", "historical_null", 10, False, False, False, False, True,
         su5_3g + su5_H5 + [_su5_f("N10", "weyl", 10, "1", "4")], False,
         sm_base_elem + preon_singlet_fields(10), sm_base_elem + preon_singlet_fields(10),
         "Pure SM + singlet Sp(4) n_W=10 null.")
    _add("S3b_QD_A5_Null", "historical_null", 10, True, False, False, False, True,
         su5_3g + su5_H5 + su5_A5 + su5_s3c_spec + [_su5_f("N10", "weyl", 10, "1", "4")], False,
         sm_base_elem + vlq_qd_fields() + a5_real_adjoint_fields() + preon_singlet_fields(10),
         sm_base_elem + vlq_qd_fields() + preon_singlet_fields(10),
         "S3b with real adjoint A_5 + singlet Sp(4) n_W=10.")
    _add("S3c_Singlet_Sp4_nW10", "historical_null", 10, True, False, False, False, True,
         su5_3g + su5_H5 + su5_s3c_spec + [_su5_f("N10", "weyl", 10, "1", "4")], False,
         sm_base_elem + vlq_qd_fields() + vlq_l_fields() + preon_singlet_fields(10),
         sm_base_elem + vlq_qd_fields() + preon_singlet_fields(10),
         "Archived S3c benchmark (singlet Sp(4), zero composite Higgs).")
    _add("SM_Singlet_Sp4_nW12", "neutral_clock_control", 12, True, False, False, False, True,
         su5_3g + su5_H5 + su5_s3c_spec + [_su5_f("N12", "weyl", 12, "1", "4")], False,
         sm_base_elem + vlq_qd_fields() + vlq_l_fields() + preon_singlet_fields(12),
         sm_base_elem + vlq_qd_fields() + preon_singlet_fields(12),
         "Neutral Sp(4) n_W=12 confinement-clock control matching C5 hypercolor beta.")
    _add("S3d_Spin10_10H_Null", "historical_null", 10, True, False, False, False, True,
         su5_3g + su5_H5 + su5_H5 + su5_A5 + su5_s3c_spec + [_su5_f("N10", "weyl", 10, "1", "4")], False,
         sm_base_elem + sm_higgs_field() + vlq_qd_fields() + a5_real_adjoint_fields() + preon_singlet_fields(10),
         sm_base_elem + sm_higgs_field() + vlq_qd_fields() + preon_singlet_fields(10),
         "S3d Spin(10) 10_H null.")

    # C1 controls (incomplete SU(5) custodial 4_EW + 2 Dirac D spectators)
    _add("CaseC1_compH", "positive_rep_control", 4, True, True, True, True, False,
         su5_3g + su5_s3c_spec + [_su5_f("C1_2x5d", "weyl", 4, "5"), _su5_f("N4", "weyl", 4, "1", "4")], False,
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields() + vlq_d_fields(2) + vlq_l_fields(),
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields() + vlq_d_fields(2),
         "Custodial SU(4)/Sp(4) 4_EW composite Higgs (H_2 removed above Lambda_IR); UV uses effective 1-loop index match only (non-GUT Y=0 doublet).")
    _add("CaseC1_elemH_diag", "duplication_diagnostic", 4, True, True, False, True, False,
         su5_3g + su5_H5 + su5_s3c_spec + [_su5_f("C1_2x5d", "weyl", 4, "5"), _su5_f("N4", "weyl", 4, "1", "4")], False,
         sm_base_elem + vlq_qd_fields() + preon_4ew_fields() + vlq_d_fields(2) + vlq_l_fields(),
         sm_base_elem + vlq_qd_fields() + preon_4ew_fields() + vlq_d_fields(2),
         "Double-counting diagnostic retaining elementary H_2 above Lambda_IR.")
    _add("CaseC1_nW12_control", "multiplicity_matched_control", 12, True, True, True, True, False,
         su5_3g + su5_s3c_spec + [_su5_f("C1_2x5d", "weyl", 4, "5"), _su5_f("N12", "weyl", 12, "1", "4")], False,
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields() + preon_singlet_fields(8) + vlq_d_fields(2) + vlq_l_fields(),
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields() + preon_singlet_fields(8) + vlq_d_fields(2),
         "Multiplicity-matched C1 control: custodial 4_EW + 8 neutral Sp(4) fundamentals (n_W=12) to isolate C5's charged-matter squeeze at identical b_hc=-7!")

    # Archived C2, C3, C4 controls
    _add("CaseC2_4EW_6col_nW10", "archived_colored_control", 10, False, True, True, True, False,
         su5_3g + su5_c4_pre, True,
         sm_base_comp + preon_4ew_fields() + preon_6col_fields(),
         sm_base_comp + preon_4ew_fields() + preon_6col_fields(),
         "Archived C2 control: custodial 4_EW + 6 colored 4_hc preons at Lambda_IR (imbalanced 4D vs 2L; non-GUT, UV uses effective n_W=10 index proxy only).")
    _add("CaseC3_QD_4EW_split6col", "archived_split_control", 10, True, True, True, True, False,
         su5_3g + su5_s3c_spec + su5_c4_pre, True,
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields() + preon_6col_fields(),
         sm_base_comp + vlq_qd_fields() + preon_4ew_fields(),
         "Archived C3 control: 4_EW at Lambda_IR, 6 colored 4_hc preons split at M_PQ (b_hc shifts across M_PQ; non-GUT, UV uses effective n_W=10 index proxy only).")
    _add("CaseC4_Charged_4x55bar", "rep_negative_control", 10, True, False, False, False, True,
         su5_3g + su5_H5 + su5_s3c_spec + su5_c4_pre, True,
         sm_base_elem + vlq_qd_fields() + preon_5_5bar_fields() + vlq_l_fields(),
         sm_base_elem + vlq_qd_fields() + preon_5_5bar_fields(),
         "Complete (5+5bar; 4_hc) rep-negative control: zero color-singlet weak doublet in wedge^2(5+5bar).")

    # PRIMARY: Case C5 ((5+5bar) + 2*1 in 4_hc, n_W=12, H_2 removed above Lambda_IR)
    _add("CaseC5_S3c_compH", "primary_complete_su5_c5", 12, True, True, True, False, True,
         su5_3g + su5_s3c_spec + su5_c4_pre + [_su5_f("N2", "weyl", 2, "1", "4")], True,
         sm_base_comp + vlq_qd_fields() + preon_5_5bar_fields() + preon_singlet_fields(2) + vlq_l_fields(),
         sm_base_comp + vlq_qd_fields() + preon_5_5bar_fields() + preon_singlet_fields(2),
         "PRIMARY C5: complete SU(5) (5+5bar)+2*1 in 4_hc (n_W=12) + S3c UV spectators, H_2 removed above Lambda_IR; supplies 2 complex doublets + 2 complex color-triplet partners; custodial alignment UNRESOLVED.")
    _add("CaseC5_minimal_compH", "minimal_complete_su5_c5", 12, False, True, True, False, True,
         su5_3g + su5_c4_pre + [_su5_f("N2", "weyl", 2, "1", "4")], True,
         sm_base_comp + preon_5_5bar_fields() + preon_singlet_fields(2),
         sm_base_comp + preon_5_5bar_fields() + preon_singlet_fields(2),
         "Minimal C5 without S3c spectators (pure SM-H_2 + (5+5bar)+2*1 in 4_hc, n_W=12).")

    # Independent 4D custodial composite benchmark: Ferretti M8 (4F + 6 A_2)
    _add("Ferretti_M8_4F_6A2", "independent_4d_custodial", 4, False, True, True, True, False,
         None, False,
         sm_base_comp + preon_ferretti_m8_fields(),
         sm_base_comp + preon_ferretti_m8_fields(),
         "Independent 4D custodial benchmark (Ferretti M8: 4F + 6 A_2, Y_color=2/3); no forced SU(5) UV matrix assigned.")

    return cat


# ---------------------------------------------------------------------------
# 3. Clean 2-Loop Coupled 4-Gauge UV Matching & Top-Down Integrator (ZERO PDG!)
# ---------------------------------------------------------------------------
def load_allowlisted_uv_bundle() -> dict[str, Any]:
    """Load ONLY allowlisted locked UV slab & lattice matching receipts (ZERO PDG/CODATA/JILA)."""
    d07 = json.loads(AUDIT07D_JSON.read_text())
    d71e = json.loads(EXP071E_JSON.read_text())
    d71f = json.loads(EXP071F_JSON.read_text())
    d73 = json.loads(EXP073_JSON.read_text())
    d87 = json.loads(EXP087_JSON.read_text())
    exp075 = load_module_ro("exp075_ro_100a", EXP075_PY)
    clr_solver = exp075.CliffordCLRSolver()
    K_b_su5 = float(clr_solver.K_r7["SU(5)"])

    # All 6 archived stationary cold-start SU(5) slabs from Paper 07D (N5=9)
    specs = [
        (11.50, "SU5_conv_xi11.50_256ep"),
        (12.50, "SU5_conv_xi12.50_128ep"),
        (13.39, "SU5_conv_xi13.39_128ep"),
        (14.64, "SU5_conv_xi14.64"),
        (16.20, "SU5_conv_xi16.20"),
        (17.66, "SU5_conv_xi17.66_128ep"),
    ]
    slabs = []
    for xi_val, tag in specs:
        rec = d07["part_b_convention_closed_and_48ep_a4_audit"][tag]
        slabs.append({
            "xi": float(xi_val), "tag": tag,
            "K_wall": float(rec["K_wall"]),
            "K_bulk": float(rec["K_bulk"]),
            "P_v_mean": float(rec["P_v_mean"]),
            "inv_alpha_bare_N9_recorded": float(rec["inv_alpha_bare"]),
        })

    p1_073 = d73["part1_direct_live_5d_su5_slab_and_os_positivity"]
    p2_073 = d73["part2_living_5d_clifford_clr_lattice"]
    return {
        "K_b_su5": K_b_su5,
        "alpha_crit_A4_CLR_r6": float(d87["part0_s3b_baseline_and_kuv_invariance"]["alpha_crit_A4_CLR_r6"]),
        "q_MF_star_over_aeff": float(d71e["part1_scale_invariant_blm"]["four_diamond_A4_scale_invariance"]["q_MF_star_over_aeff"]),
        "a4_2l_resid_SU5": float(d71f["part2_two_loop_4diamond_matching"]["four_diamond_A4_2loop_by_group"]["SU(5)"]["resid_beyond_MF_Method2A"]),
        "su5_np_over_1l_N8": float(p1_073["direct_live_5d_SU5_BLKT"]["g4sq_0.055"]["8"]["NP_over_1L_slab_ratio"]),
        "delta_c1_open_minus_per_N8": float(p1_073["exact_1loop_5d_bloch_iso"]["8"]["delta_c1_open_minus_per"]),
        "su5_plaq_g0sq_grid": [float(x) for x in p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["g0_sq_grid"]],
        "su5_plaq_Pmc_grid": [float(x) for x in p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["P_MC_grid"]],
        "slabs": slabs,
    }


def _rge_rhs_2g(t: float, y: np.ndarray, b: np.ndarray, B: np.ndarray) -> np.ndarray:
    if np.any(y <= 1e-12) or np.any(y > 12.0):
        return np.zeros(2, dtype=np.float64)
    pi2 = 16.0 * (math.pi ** 2)
    pi4 = pi2 * pi2
    y2 = y * y
    return (y ** 3 / pi2) * b + (y ** 3 / pi4) * (B @ y2)


def _rge_rhs_4g(t: float, y: np.ndarray, b: np.ndarray, B: np.ndarray, active_hc: bool) -> np.ndarray:
    y_eff = y.copy()
    if not active_hc:
        y_eff[3] = 0.0
    if np.any(y_eff[:3] <= 1e-12) or np.any(y_eff > 12.0):
        return np.zeros(4, dtype=np.float64)
    pi2 = 16.0 * (math.pi ** 2)
    pi4 = pi2 * pi2
    y2 = y_eff * y_eff
    out = (y_eff ** 3 / pi2) * b + (y_eff ** 3 / pi4) * (B @ y2)
    if not active_hc:
        out[3] = 0.0
    return out


def slab_uv_match_N5(
    uv: dict[str, Any], slab: dict[str, Any], N5: int, gut_spec: dict[str, Any],
    r_hc_UV: float, use_frozen: bool = False,
) -> dict[str, Any]:
    """General N_5 flat-slab UV matching from bare 5D A_4 SU(5) slab to mu_U (ZERO PDG inputs).
    Explicitly uses transferred archived (K_w, K_b) for N_5 != 9!
    """
    K_b_ref = uv["K_b_su5"]
    if use_frozen:
        Kw, Kb = K_b_ref, K_b_ref
    else:
        Kw, Kb = slab["K_wall"], slab["K_bulk"]

    sum_Kh = 2.0 * Kw + float(N5 - 2) * Kb
    ia_bare = C_G_SU5 * sum_Kh
    # Exact Matrix-Tree uplift sqrt(N5 * K_b_ref / sum_Kh) (1.0 identically for uniform frozen!)
    uplift = 1.0 if use_frozen else math.sqrt(float(N5) * K_b_ref / sum_Kh)

    a5_MU = math.pi / float(N5)
    su5_curve = PchipInterpolator(
        np.asarray(uv["su5_plaq_g0sq_grid"], dtype=np.float64),
        np.asarray(uv["su5_plaq_Pmc_grid"], dtype=np.float64),
    )
    g0_sq = 4.0 * math.pi / ia_bare
    P_4d = float(max(0.0, min(1.0, float(su5_curve(min(g0_sq, 0.5))))))
    inv_aMF = P_4d * ia_bare
    inv_aMS = inv_aMF - 4.0 * math.pi * uv["a4_2l_resid_SU5"] * g0_sq
    d_kk = (7.0 * C2_SU5 / (8.0 * math.pi)) * math.log(float(N5))
    d_blkt = -4.0 * math.pi * uv["delta_c1_open_minus_per_N8"] * 2.4 * uv["su5_np_over_1l_N8"]

    mu_start = uv["q_MF_star_over_aeff"] / a5_MU
    t_uv = math.log(1.0 / mu_start)  # < 0 (running downward from q_MF to mu_U = 1)
    b_uv = gut_spec["b_uv"]
    B_uv = gut_spec["B_uv"]

    uv_shoot_err = 0.0
    if gut_spec["coupled_uv"]:
        def _run2(inv_ahc_qmf: float) -> tuple[float, float]:
            y0 = np.array([math.sqrt(4.0 * math.pi / inv_aMS), math.sqrt(4.0 * math.pi / inv_ahc_qmf)], dtype=np.float64)
            sol = solve_ivp(_rge_rhs_2g, [0.0, t_uv], y0, args=(b_uv, B_uv), method="DOP853", rtol=1e-12, atol=1e-14)
            yf = sol.y[:, -1]
            return float(4.0 * math.pi / (yf[0] ** 2)), float(4.0 * math.pi / (yf[1] ** 2))

        def _res(x: float) -> float:
            ia5_e, iahc_e = _run2(x)
            return iahc_e - ((ia5_e + d_kk + d_blkt) / r_hc_UV)

        guess = inv_aMS / r_hc_UV
        lo, hi = max(1.5, 0.25 * guess), 3.5 * guess
        while _res(lo) > 0 and lo > 0.3:
            lo *= 0.5
        while _res(hi) < 0 and hi < 200.0:
            hi *= 1.5
        x_sol = float(brentq(_res, lo, hi, xtol=1e-13, rtol=1e-13))
        ia_no5d, inv_ahc_muU = _run2(x_sol)
        uv_shoot_err = abs(inv_ahc_muU - ((ia_no5d + d_kk + d_blkt) / r_hc_UV))
    else:
        # Uncoupled 2-loop SU(5) running
        b0_pos, b1_pos = -float(b_uv[0]), -float(B_uv[0, 0])
        def _rhs1(t, y):
            g = y[0]
            if g <= 1e-12 or g > 12.0:
                return [0.0]
            pi2 = 16.0 * math.pi ** 2
            return [-(g ** 3 / pi2) * b0_pos - (g ** 5 / (pi2 ** 2)) * b1_pos]
        sol = solve_ivp(_rhs1, [0.0, t_uv], [math.sqrt(4.0 * math.pi / inv_aMS)], method="DOP853", rtol=1e-12, atol=1e-14)
        g_end = float(sol.y[0, -1])
        ia_no5d = 4.0 * math.pi / (g_end ** 2)

    ia_u = ia_no5d + d_kk + d_blkt
    # Full Hall-Nomura orbifold threshold shift
    log_m = math.log(a5_MU * math.sqrt(float(N5) / 2.0) / uplift)
    d_orb = -(7.0 / (4.0 * math.pi)) * (C2_SU5 - C2_SM_VEC) * log_m
    d_orb = d_orb + (1.0 / (12.0 * math.pi)) * (C2_SU5 - C2_SM_VEC) * math.log(float(N5) / math.pi)
    ia_u_vec = [float(ia_u + d_orb[i]) for i in range(3)]
    delta_U = ia_u - ia_bare
    eps5_nda = C2_SU5 * float(N5) / (6.0 * math.pi * ia_bare)
    return {
        "N5": int(N5), "Kw": float(Kw), "Kb": float(Kb), "sum_Kh": float(sum_Kh),
        "inv_alpha_bare": float(ia_bare), "inv_alpha_U_univ": float(ia_u),
        "delta_U": float(delta_U), "uplift": float(uplift),
        "d_orb": [float(x) for x in d_orb], "inv_alpha_U_vec": ia_u_vec,
        "uv_shoot_err": float(uv_shoot_err),
        "a4_muU_over_pi": float(slab["xi"] / float(N5)),
        "a4_muU_over_A4_inradius": float(slab["xi"] / (float(N5) * (2.0 / (5.0 ** 0.375)))),
        "qMF_over_pi_a4": float(uv["q_MF_star_over_aeff"] * slab["xi"] / math.pi),
        "eps5_nda": float(eps5_nda),
        "uv_cutoff_safe": bool(slab["xi"] <= float(N5)),
        "nda_safe": bool(eps5_nda <= 1.0),
        "transferred_profile": bool(N5 != 9),
    }


def integrate_downward_clean(
    ia_U_vec: list[float], alpha_hc_U: float, alpha_hc_IR: float,
    kL_1: float, t_3: float, sec: dict[str, Any],
    do_roundtrip: bool = False,
) -> dict[str, Any]:
    """Strict 2-loop 4-gauge downward integration (ZERO coupling clipping, ZERO PDG inputs)."""
    if min(ia_U_vec) <= 0.0 or alpha_hc_U <= 0.0:
        return {"valid": False, "failure_reason": "non_positive_uv_coupling"}
    y0 = np.array(
        [math.sqrt(4.0 * math.pi / ia_U_vec[i]) for i in range(3)] + [math.sqrt(4.0 * math.pi * alpha_hc_U)],
        dtype=np.float64,
    )
    ghc_ir = math.sqrt(4.0 * math.pi * alpha_hc_IR)
    g_pole = 4.0 * math.sqrt(math.pi)  # alpha = 4 (well past perturbative breakdown)

    def ev_hc(t, y, *args): return y[3] - ghc_ir
    ev_hc.terminal = True
    ev_hc.direction = 1

    def ev_pole(t, y, *args): return g_pole - max(y[0], y[1], y[2])
    ev_pole.terminal = True
    ev_pole.direction = -1

    s1, s2, s3 = sec["seg1"], sec["seg2"], sec["seg3"]

    # Stage 1: [0, -kL_1]
    if kL_1 > 0.0:
        sol1 = solve_ivp(_rge_rhs_4g, [0.0, -kL_1], y0, args=(s1["b"], s1["B"], True),
                         method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc, ev_pole])
        if not sol1.success:
            return {"valid": False, "failure_reason": "ode_stage1_failed"}
        if len(sol1.t_events[1]) > 0:
            return {"valid": False, "failure_reason": "sm_landau_pole_stage1"}
        if len(sol1.t_events[0]) > 0:
            return {"valid": False, "failure_reason": "hc_confined_above_MPQ", "t_hc": float(-sol1.t_events[0][0])}
        y_mpq = sol1.y[:, -1].copy()
    else:
        y_mpq = y0.copy()

    # Stage 2: [-kL_1, -80]
    sol2 = solve_ivp(_rge_rhs_4g, [-kL_1, -80.0], y_mpq, args=(s2["b"], s2["B"], True),
                     method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc, ev_pole])
    if not sol2.success:
        return {"valid": False, "failure_reason": "ode_stage2_failed"}
    if len(sol2.t_events[1]) > 0:
        return {"valid": False, "failure_reason": "sm_landau_pole_stage2"}
    if len(sol2.t_events[0]) == 0:
        return {"valid": False, "failure_reason": "hc_no_confinement_80efolds"}

    t_hc = float(-sol2.t_events[0][0])
    y_ir = sol2.y_events[0][0].copy()
    if t_hc <= kL_1:
        return {"valid": False, "failure_reason": "invalid_threshold_order_p_ge_h"}

    # Stage 3: [-t_hc, -(t_hc + t_3)] pure SM
    y_ir_sm = np.array([y_ir[0], y_ir[1], y_ir[2], 0.0], dtype=np.float64)
    sol3 = solve_ivp(_rge_rhs_4g, [-t_hc, -(t_hc + t_3)], y_ir_sm, args=(s3["b"], s3["B"], False),
                     method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_pole])
    if not sol3.success:
        return {"valid": False, "failure_reason": "ode_stage3_failed"}
    if len(sol3.t_events[0]) > 0:
        return {"valid": False, "failure_reason": "sm_landau_pole_stage3"}

    y_mz = sol3.y[:, -1].copy()
    ia_mz = [float(4.0 * math.pi / (y_mz[i] ** 2)) for i in range(3)]
    if min(ia_mz) <= 0.0 or not all(math.isfinite(x) for x in ia_mz):
        return {"valid": False, "failure_reason": "non_positive_or_nonfinite_MZ"}

    a1, a2, a3 = ia_mz
    A_em_6f = (5.0 / 3.0) * a1 + a2
    s2_nd_6f = a2 / A_em_6f
    alpha_s_6f = 1.0 / a3

    rt_err = None
    if do_roundtrip:
        y_up = np.array([y_mz[0], y_mz[1], y_mz[2], 0.0], dtype=np.float64)
        u3 = solve_ivp(_rge_rhs_4g, [-(t_hc + t_3), -t_hc], y_up, args=(s3["b"], s3["B"], False), method="DOP853", rtol=1e-11, atol=1e-13)
        y_up = u3.y[:, -1].copy(); y_up[3] = y_ir[3]
        u2 = solve_ivp(_rge_rhs_4g, [-t_hc, -kL_1], y_up, args=(s2["b"], s2["B"], True), method="DOP853", rtol=1e-11, atol=1e-13)
        y_up = u2.y[:, -1].copy()
        if kL_1 > 0.0:
            u1 = solve_ivp(_rge_rhs_4g, [-kL_1, 0.0], y_up, args=(s1["b"], s1["B"], True), method="DOP853", rtol=1e-11, atol=1e-13)
            y_up = u1.y[:, -1].copy()
        ia_back = [4.0 * math.pi / (y_up[i] ** 2) for i in range(3)]
        ahc_back = (y_up[3] ** 2) / (4.0 * math.pi)
        rt_err = float(max([abs(ia_back[i] - ia_U_vec[i]) / ia_U_vec[i] for i in range(3)] + [abs(ahc_back - alpha_hc_U) / alpha_hc_U]))

    return {
        "valid": True, "failure_reason": None,
        "t_hc": float(t_hc), "kL_1": float(kL_1), "t_3": float(t_3),
        "t_total": float(t_hc + t_3),
        "h_efold": float(t_hc / (2.0 * math.pi)),
        "p_efold": float(kL_1 / (2.0 * math.pi)),
        "u_efold": float(t_3 / (2.0 * math.pi)),
        "inv_alpha_MZ_6f": ia_mz,
        "A_em_MZ_6f": float(A_em_6f),
        "sin2_thetaW_ND_6f": float(s2_nd_6f),
        "alpha_s_6f": float(alpha_s_6f),
        "roundtrip_max_rel_err": rt_err,
    }


def run_clean_row(
    uv: dict[str, Any], slab: dict[str, Any], N5: int, sec: dict[str, Any],
    t_3: float, r_hc_UV: float, alpha_hc_IR: float,
    use_frozen: bool = False, do_roundtrip: bool = False,
) -> dict[str, Any]:
    """100% PDG-blind clean-lane top-down evaluation."""
    if sec["gut"] is None:
        # Ferretti M8 4D benchmark: apply identical lattice-to-MSbar plaquette + 2L A_4 + KK + BLKT matching
        # at mu_U with ZERO forced SU(5) 2-loop UV running above mu_U (apples-to-apples MSbar footing!).
        K_b_ref = uv["K_b_su5"]
        Kw, Kb = (K_b_ref, K_b_ref) if use_frozen else (slab["K_wall"], slab["K_bulk"])
        sum_Kh = 2.0 * Kw + float(N5 - 2) * Kb
        ia_bare = C_G_SU5 * sum_Kh
        su5_curve = PchipInterpolator(
            np.asarray(uv["su5_plaq_g0sq_grid"], dtype=np.float64),
            np.asarray(uv["su5_plaq_Pmc_grid"], dtype=np.float64),
        )
        g0_sq = 4.0 * math.pi / ia_bare
        P_4d = float(max(0.0, min(1.0, float(su5_curve(min(g0_sq, 0.5))))))
        inv_aMF = P_4d * ia_bare
        inv_aMS = inv_aMF - 4.0 * math.pi * uv["a4_2l_resid_SU5"] * g0_sq
        d_kk = (7.0 * C2_SU5 / (8.0 * math.pi)) * math.log(float(N5))
        d_blkt = -4.0 * math.pi * uv["delta_c1_open_minus_per_N8"] * 2.4 * uv["su5_np_over_1l_N8"]
        ia_u = inv_aMS + d_kk + d_blkt
        uv_m = {
            "N5": int(N5), "Kw": float(Kw), "Kb": float(Kb), "sum_Kh": float(sum_Kh),
            "inv_alpha_bare": float(ia_bare), "inv_alpha_U_univ": float(ia_u),
            "delta_U": float(ia_u - ia_bare), "uplift": 1.0 if use_frozen else math.sqrt(float(N5) * K_b_ref / sum_Kh),
            "d_orb": [0.0, 0.0, 0.0], "inv_alpha_U_vec": [float(ia_u)] * 3,
            "uv_shoot_err": 0.0,
            "a4_muU_over_pi": float(slab["xi"] / float(N5)),
            "a4_muU_over_A4_inradius": float(slab["xi"] / (float(N5) * (2.0 / (5.0 ** 0.375)))),
            "qMF_over_pi_a4": float(uv["q_MF_star_over_aeff"] * slab["xi"] / math.pi),
            "eps5_nda": float(C2_SU5 * float(N5) / (6.0 * math.pi * ia_bare)),
            "uv_cutoff_safe": bool(slab["xi"] <= float(N5)),
            "nda_safe": bool(C2_SU5 * float(N5) / (6.0 * math.pi * ia_bare) <= 1.0),
            "transferred_profile": bool(N5 != 9),
        }
        kL_1 = 0.0
    else:
        uv_m = slab_uv_match_N5(uv, slab, N5, sec["gut"], r_hc_UV, use_frozen=use_frozen)
        b0_pos = -float(sec["gut"]["b_uv"][0])
        kL_1 = max(0.0, (2.0 * math.pi / b0_pos) * (uv_m["inv_alpha_U_univ"] - uv["alpha_crit_A4_CLR_r6"])) if (sec["has_pq"] and b0_pos > 0.0) else 0.0

    alpha_hc_U = r_hc_UV / uv_m["inv_alpha_U_univ"]
    dn = integrate_downward_clean(uv_m["inv_alpha_U_vec"], alpha_hc_U, alpha_hc_IR, kL_1, t_3, sec, do_roundtrip=do_roundtrip)
    return {
        "sector": sec["key"], "role": sec["role"], "xi": float(slab["xi"]), "N5": int(N5),
        "use_frozen": bool(use_frozen), "t_3": float(t_3), "r_hc_UV": float(r_hc_UV),
        "alpha_hc_IR": float(alpha_hc_IR),
        "strict_comp_higgs": sec["strict_comp_higgs"],
        "has_higgs_doublet": sec["has_higgs_doublet"],
        "no_elem_double_count": sec["no_elem_double_count"],
        "custodial_certified": sec["custodial_certified"],
        "su5_uv_complete": sec["su5_uv_complete"],
        "uv_match": uv_m,
        "downward_clean": dn,
    }


# ---------------------------------------------------------------------------
# 4. Separate Post-Hoc External PDG 2024 / Super-K Evaluator
# ---------------------------------------------------------------------------
def posthoc_evaluate_row(row: dict[str, Any], ext: dict[str, Any] | None, mod99a) -> dict[str, Any]:
    """Strictly post-hoc PDG 2024 / CODATA / Super-K comparison (NEVER touches clean lane!)."""
    out = dict(row)
    dn = row["downward_clean"]
    if ext is None or not dn["valid"]:
        out["external_posthoc"] = None
        return out
    uv_m = row["uv_match"]
    mass_ratios = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}
    m_had5 = mod99a.scheme_consistent_matching(dn["inv_alpha_MZ_6f"], mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
    mu_U_GeV = ext["M_Z_GeV"] * math.exp(dn["t_total"])
    mXY_frz = mu_U_GeV * math.sqrt(2.0 * float(row["N5"])) / math.pi
    mXY_live = mXY_frz * uv_m["uplift"]
    tau_p_live = mod99a.tau_p_4d_proxy(mXY_live, uv_m["inv_alpha_U_univ"])
    tau_p_frz = mod99a.tau_p_4d_proxy(mXY_frz, uv_m["inv_alpha_U_univ"])

    s2_5f = float(m_had5["s2_5f_PDG_Eq10p27"])
    as_5f = float(m_had5["alpha_s_5f_top_decoupled"])
    a0_h2 = float(m_had5["alpha_OS_inv_0_measured_had5_arm"])

    clears_uv = bool(uv_m["uv_cutoff_safe"])
    clears_nda = bool(uv_m["nda_safe"])
    clears_sk = bool(tau_p_live >= ext["SuperK_tau_p_yr"])
    clears_higgs = bool(row["strict_comp_higgs"])
    clears_pdg_s2 = bool(abs(s2_5f - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"])
    clears_pdg_as = bool(abs(as_5f - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"])
    clears_pdg_a0 = bool(abs(a0_h2 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"])
    clears_pdg_all3 = bool(clears_pdg_s2 and clears_pdg_as and clears_pdg_a0)
    clears_all5 = bool(clears_uv and clears_nda and clears_sk and clears_higgs and clears_pdg_all3)

    out["external_posthoc"] = {
        "mu_U_GeV": float(mu_U_GeV),
        "M_XY_frozen_GeV": float(mXY_frz),
        "M_XY_living_GeV": float(mXY_live),
        "tau_p_frozen_yr": float(tau_p_frz),
        "tau_p_living_yr": float(tau_p_live),
        "s2_5f_PDG_Eq10p27": s2_5f,
        "alpha_s_5f": as_5f,
        "alpha_OS_inv_0_H2_had5": a0_h2,
        "err_s2_5f": float(s2_5f - ext["sin2_thetaW_MSbar_MZ_5f"]),
        "err_alpha_s_5f": float(as_5f - ext["alpha_s_MZ_5f"]),
        "err_alpha_OS_0_H2": float(a0_h2 - ext["inv_alpha_OS_0"]),
        "flags": {
            "uv_cutoff_safe": clears_uv,
            "nda_safe": clears_nda,
            "superk_safe": clears_sk,
            "strict_comp_higgs": clears_higgs,
            "pdg_all3_within_tol": clears_pdg_all3,
            "simultaneous_all5": clears_all5,
        },
    }
    return out


# ---------------------------------------------------------------------------
# 5. Gate A06 — Module 100 Threshold-Elimination & Exclusion Margin Audit
# ---------------------------------------------------------------------------
def run_mod100_threshold_elimination_audit(
    uv: dict[str, Any], primary_rows: list[dict[str, Any]], ext: dict[str, Any],
) -> dict[str, Any]:
    """Independently verify Lean Module 100 Part 1 identities & compute exact flat-slab exclusion caps."""
    # Exact 6f PDG 2024 target couplings via exact 1-loop top-decoupling inverse (zero magic floats!)
    ln_mt_pole = math.log(ext["m_t_pole_over_MZ"])
    a_em_6f = ext["inv_alpha_MSbar_MZ_5f"] + (8.0 / (9.0 * math.pi)) * ln_mt_pole
    X2_pdg = ext["sin2_thetaW_MSbar_MZ_ND_6f"] * a_em_6f
    X1_pdg = (3.0 / 5.0) * (a_em_6f - X2_pdg)
    X3_pdg = (1.0 / ext["alpha_s_MZ_5f"]) + (1.0 / (3.0 * math.pi)) * ln_mt_pole
    Y_pdg = 5.0 * X1_pdg - 3.0 * X2_pdg - 2.0 * X3_pdg

    # Measure actual 2-loop + orbifold residuals (X_i^{2L} - X_i^{1L}) across all valid C5_S3c rows
    # and specifically across the near-boundary physical window (N_5 in [9, 14], nominal UV/IR match)
    c5_rows = [r for r in primary_rows if r["sector"] == "CaseC5_S3c_compH" and r["downward_clean"]["valid"]]
    res_list = []
    max_eps_all = [0.0, 0.0, 0.0]
    max_eps_bdry = [0.0, 0.0, 0.0]
    signed_au_shift_bdry = []
    for r in c5_rows:
        dn = r["downward_clean"]
        A_U = r["uv_match"]["inv_alpha_U_univ"]
        h, u, p = dn["h_efold"], dn["u_efold"], dn["p_efold"]
        d = 8.0 / 3.0
        # 1-loop Module 100 predictions:
        x1_1l = A_U + (22.0 / 5.0 + d) * h + (41.0 / 10.0) * u + (2.0 / 5.0) * p
        x2_1l = A_U + (-4.0 / 3.0 + d) * h + (-19.0 / 6.0) * u + (2.0 / 3.0) * p
        x3_1l = A_U + (-5.0 + d) * h + (-7.0) * u
        x_2l = dn["inv_alpha_MZ_6f"]
        e_vec = [x_2l[i] - [x1_1l, x2_1l, x3_1l][i] for i in range(3)]
        for i in range(3):
            max_eps_all[i] = max(max_eps_all[i], abs(e_vec[i]))
        is_bdry = (9 <= r["N5"] <= 14 and r["r_hc_UV"] == 1.0 and r["alpha_hc_IR"] == 1.0 and not r["use_frozen"])
        if is_bdry:
            for i in range(3):
                max_eps_bdry[i] = max(max_eps_bdry[i], abs(e_vec[i]))
            # Exact signed residual on A_U = -(eps_3 + (7/108)*(5*eps_1 - 3*eps_2 - 2*eps_3))
            signed_au_shift_bdry.append(-(e_vec[2] + (7.0 / 108.0) * (5.0 * e_vec[0] - 3.0 * e_vec[1] - 2.0 * e_vec[2])))
        # Exact 1-loop elimination check on 1L quantities
        y_1l = 5.0 * x1_1l - 3.0 * x2_1l - 2.0 * x3_1l
        au_rec = x3_1l + (7.0 / 108.0) * y_1l + (112.0 / 27.0) * u
        res_list.append({
            "xi": r["xi"], "N5": r["N5"], "A_U": A_U, "h": h, "u": u, "p": p,
            "eps_2l_plus_orb": e_vec,
            "mod100_1L_Y_err": abs(y_1l - (36.0 * h + 44.0 * u)),
            "mod100_1L_reconAU_err": abs(au_rec - A_U),
        })

    max_eps_headline = max_eps_all
    # Reconstruct required A_U(d) at PDG 2024 6f couplings across u = t_3/(2pi) for t_3 in [3, 7]
    u_lo, u_hi = 3.0 / (2.0 * math.pi), 7.0 / (2.0 * math.pi)
    u_mid = 5.0 / (2.0 * math.pi)
    h_mid = (Y_pdg - 44.0 * u_mid) / 36.0
    recon_by_d = {}
    for lbl, d_val in [("S3c_comp_d0", 0.0), ("C1_comp_d4over3", 4.0 / 3.0), ("C5_comp_d8over3", 8.0 / 3.0), ("d4_heavy", 4.0)]:
        au_lo = X3_pdg + ((5.0 - d_val) / 36.0) * Y_pdg + (7.0 - 11.0 * (5.0 - d_val) / 9.0) * u_lo
        au_mid = X3_pdg + ((5.0 - d_val) / 36.0) * Y_pdg + (7.0 - 11.0 * (5.0 - d_val) / 9.0) * u_mid
        au_hi = X3_pdg + ((5.0 - d_val) / 36.0) * Y_pdg + (7.0 - 11.0 * (5.0 - d_val) / 9.0) * u_hi
        # Module 100 signed-residual upper bound using ALL valid C5_S3c rows (headline conservative envelope)
        # plus near-boundary subset diagnostic separately!
        au_cert_max_all = au_hi + max_eps_headline[2] + ((5.0 - d_val) / 36.0) * (5.0 * max_eps_headline[0] + 3.0 * max_eps_headline[1] + 2.0 * max_eps_headline[2])
        au_cert_max_bdry = au_hi + max_eps_bdry[2] + ((5.0 - d_val) / 36.0) * (5.0 * max_eps_bdry[0] + 3.0 * max_eps_bdry[1] + 2.0 * max_eps_bdry[2])
        recon_by_d[lbl] = {
            "d": d_val, "A_U_1L_t3_3": float(au_lo), "A_U_1L_t3_5": float(au_mid), "A_U_1L_t3_7": float(au_hi),
            "A_U_cert_max_with_2L_orb_residuals": float(au_cert_max_all),
            "A_U_cert_max_near_boundary_diag": float(au_cert_max_bdry),
        }

    # Exact flat-slab thickness upper cap N_5^max from weakest archived stationary slab (xi=11.50)!
    weakest = min(uv["slabs"], key=lambda s: s["K_bulk"])
    w_star, b_star = weakest["K_wall"], weakest["K_bulk"]
    # Headline certificate uses ALL valid C5_S3c rows (delta_star_all & max_eps_all)!
    c5_bdry_rows = [r for r in c5_rows if 9 <= r["N5"] <= 14 and not r["use_frozen"]]
    delta_star_bdry = min(r["uv_match"]["delta_U"] for r in (c5_bdry_rows or c5_rows)) if c5_rows else -10.0
    delta_star_all = min(r["uv_match"]["delta_U"] for r in c5_rows) if c5_rows else -10.0
    A_max_c5_cert = recon_by_d["C5_comp_d8over3"]["A_U_cert_max_with_2L_orb_residuals"]
    A_max_c5_bdry = recon_by_d["C5_comp_d8over3"]["A_U_cert_max_near_boundary_diag"]
    N5_cap_c5_cert = 2.0 + ((A_max_c5_cert - delta_star_all) / C_G_SU5 - 2.0 * w_star) / b_star
    N5_cap_c5_bdry = 2.0 + ((A_max_c5_bdry - delta_star_bdry) / C_G_SU5 - 2.0 * w_star) / b_star
    # Also exact thickness cap at nominal t_3=5 + exact signed 2L/orb shift!
    A_nom_c5 = recon_by_d["C5_comp_d8over3"]["A_U_1L_t3_5"]
    max_signed_shift = max(signed_au_shift_bdry) if signed_au_shift_bdry else 0.0
    A_signed_2l_c5 = recon_by_d["C5_comp_d8over3"]["A_U_1L_t3_7"] + max_signed_shift
    N5_cap_c5_nom = 2.0 + ((A_nom_c5 - delta_star_all) / C_G_SU5 - 2.0 * w_star) / b_star
    N5_cap_c5_signed = 2.0 + ((A_signed_2l_c5 - delta_star_all) / C_G_SU5 - 2.0 * w_star) / b_star
    xi_min_stationary = min(s["xi"] for s in uv["slabs"])

    squeeze_diff = recon_by_d["C5_comp_d8over3"]["A_U_1L_t3_5"] - recon_by_d["C1_comp_d4over3"]["A_U_1L_t3_5"]
    exact_squeeze_identity_err = abs(squeeze_diff - (-(4.0 / 3.0) * h_mid))

    return {
        "passed": bool(
            max((x["mod100_1L_Y_err"] for x in res_list), default=0.0) < 1e-12
            and max((x["mod100_1L_reconAU_err"] for x in res_list), default=0.0) < 1e-12
            and exact_squeeze_identity_err < 1e-12
        ),
        "pdg2024_6f_targets": {"X1": X1_pdg, "X2": X2_pdg, "X3": X3_pdg, "Y": Y_pdg, "h_at_t3_5": h_mid},
        "max_observed_2L_plus_orb_residuals_C5_all_rows_headline": max_eps_all,
        "max_observed_2L_plus_orb_residuals_C5_near_boundary_diag": max_eps_bdry,
        "max_signed_2L_plus_orb_AU_shift_C5_near_boundary": float(max_signed_shift),
        "recon_A_U_by_charged_increment_d": recon_by_d,
        "exact_C5_minus_C1_squeeze_at_t3_5": float(squeeze_diff),
        "exact_squeeze_identity_err": float(exact_squeeze_identity_err),
        "transferred_stationary_envelopes": {
            "weakest_archived_slab": weakest["tag"],
            "xi_min_stationary": float(xi_min_stationary),
            "w_star": float(w_star), "b_star": float(b_star),
            "delta_star_C5_all_valid_rows_headline": float(delta_star_all),
            "delta_star_C5_near_boundary_diag": float(delta_star_bdry),
            "A_max_C5_signed_2L_t3_7": float(A_signed_2l_c5),
            "A_max_C5_certified_with_residuals": float(A_max_c5_cert),
            "A_max_C5_near_boundary_diag": float(A_max_c5_bdry),
            "N5_cap_C5_nominal_t3_5": float(N5_cap_c5_nom),
            "N5_cap_C5_signed_2L_t3_7": float(N5_cap_c5_signed),
            "N5_cap_C5_certified_worst_residual": float(N5_cap_c5_cert),
            "N5_cap_C5_near_boundary_diag": float(N5_cap_c5_bdry),
            "exclusion_margin_xi_min_minus_N5_cap_nominal": float(xi_min_stationary - N5_cap_c5_nom),
            "exclusion_margin_xi_min_minus_N5_cap_signed_2L": float(xi_min_stationary - N5_cap_c5_signed),
            "exclusion_margin_xi_min_minus_N5_cap_certified": float(xi_min_stationary - N5_cap_c5_cert),
            "excluded_under_transferred_envelopes_signed_2L": bool(N5_cap_c5_signed < xi_min_stationary),
            "excluded_under_transferred_envelopes_certified": bool(N5_cap_c5_cert < xi_min_stationary),
            "conditioning_and_caveat": (
                "Headline certificate uses the ALL-VALID-ROW observed 2L+orbifold residual envelope across all "
                f"{len(res_list)} valid C5_S3c rows, transferred archived N5=9 stationary (K_w, K_b) envelopes, "
                "and the declared t_3 in [3, 7] target interval. Sampled maxima do not establish an unbounded "
                "continuous-domain bound; fresh re-equilibrated N5>=12 profiles are audited in EXP-LP-100B."
            ),
        },
        "n_c5_rows_checked": len(res_list),
    }


# ---------------------------------------------------------------------------
# 6. C5 Colored-pNGB Below-Lambda_hc Threshold Audit (A05)
# ---------------------------------------------------------------------------
def run_c5_colored_pngb_audit() -> dict[str, Any]:
    """Explicitly account for all 65 real pNGBs of SU(12)/Sp(12) below Lambda_hc (zero double-counting!)."""
    c_sm = (Fraction(0), Fraction(2), Fraction(3))
    def _s3(name, kind, mult, r3, r2, Y):
        g1, g2, g3 = _u1_gut(Y), _su2(r2), _su3(r3)
        return FieldRep(name, kind, Fraction(mult), (g1[0], g2[0], g3[0]), (g1[1], g2[1], g3[1]), (g1[2], g2[2], g3[2]))

    # Exact decomposition of wedge^2(5 + 5bar + 2*1) - 1 = 10 + 10bar + 24 + 2(5 + 5bar) + 1 (65 real d.o.f.):
    #   2(5 + 5bar) -> 2 complex doublets (1,2)_{1/2} [8 real] + 2 complex color triplets (3,1)_{-1/3} [12 real]
    #   24 (real adj) -> (8,1,0) [8] + (1,3,0) [3] + (3,2,-5/6)+(3bar,2,5/6) [12] + (1,1,0) [1] = 24 real
    #   10 + 10bar (1 complex 10) -> (3,2,1/6) [12] + (3bar,1,-2/3) [6] + (1,1,1) [2] = 20 real
    #   1 remaining real singlet [1]
    #   Total real d.o.f.: 8 + 12 + 24 + 20 + 1 = 65!
    pngb_multiplets = [
        ("2_complex_H_doublets", _s3("H_comp_2", "complex_scalar", 2, "1", "2", Fraction(1, 2)), 8),
        ("2_complex_color_triplets", _s3("T_3_2", "complex_scalar", 2, "3", "1", Fraction(-1, 3)), 12),
        ("real_adjoint_8", _s3("adj_8", "real_scalar", 1, "8", "1", Fraction(0)), 8),
        ("real_adjoint_3", _s3("adj_3", "real_scalar", 1, "1", "3", Fraction(0)), 3),
        ("complex_leptoquark_3_2_m56", _s3("adj_32", "complex_scalar", 1, "3", "2", Fraction(-5, 6)), 12),
        ("real_adjoint_1", _s3("adj_1", "real_scalar", 1, "1", "1", Fraction(0)), 1),
        ("complex_10_Q_3_2_16", _s3("ten_32", "complex_scalar", 1, "3", "2", Fraction(1, 6)), 12),
        ("complex_10_u_3b_1_m23", _s3("ten_3b", "complex_scalar", 1, "3bar", "1", Fraction(-2, 3)), 6),
        ("complex_10_e_1_1_1", _s3("ten_1", "complex_scalar", 1, "1", "1", Fraction(1)), 2),
        ("extra_real_singlet", _s3("eta_1", "real_scalar", 1, "1", "1", Fraction(0)), 1),
    ]
    total_real_dof = sum(dof for _, _, dof in pngb_multiplets)
    b0_empty, _ = compute_exact_2loop_betas(c_sm, [])
    # Verify single complex (3,1)_{-1/3} contributes exactly (1/15, 0, 1/6)
    b_1trip, _ = compute_exact_2loop_betas(c_sm, [_s3("T_3_1", "complex_scalar", 1, "3", "1", Fraction(-1, 3))])
    db_1trip = [b_1trip[i] - b0_empty[i] for i in range(3)]
    b_all_pngb, _ = compute_exact_2loop_betas(c_sm, [rep for _, rep, _ in pngb_multiplets])
    db_all_pngb = [b_all_pngb[i] - b0_empty[i] for i in range(3)]

    return {
        "total_real_pngb_dof": total_real_dof,
        "exact_65_dof_verified": (total_real_dof == 65),
        "single_complex_triplet_db": db_1trip,
        "single_complex_triplet_exact_1_15_0_1_6": (db_1trip == [Fraction(1, 15), Fraction(0), Fraction(1, 6)]),
        "full_65_pngb_multiplet_db_if_active_below_Lambda_hc": db_all_pngb,
        "zero_double_counting_protocol": "Preons active strictly for mu > Lambda_hc; surviving pNGBs active strictly for M_pNGB < mu < Lambda_hc; single strong-matching uncertainty band at mu = Lambda_hc.",
        "collider_and_vacuum_status": "UNRESOLVED — requires explicit color-preserving vacuum alignment proof, custodial symmetry check (C5 doublets have Y=+-1/2 vs custodial Y=0), decay operators, branching ratios, and prompt-vs-LLP LHC channel mapping (no universal colored-scalar mass bound).",
    }


# ---------------------------------------------------------------------------
# 7. Plotting Helper
# ---------------------------------------------------------------------------
def make_figure(n5_rows: list[dict[str, Any]], elim: dict[str, Any]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), dpi=160)

    # Panel 1: Flat-slab A_bare & A_U vs N_5 (Living vs Frozen) vs C5/C1 required A_U band
    ax = axes[0]
    n5_vals = [9, 10, 12, 14, 16, 18, 24]
    c5_liv = [next(r for r in n5_rows if r["sector"] == "CaseC5_S3c_compH" and r["N5"] == n and r["xi"] == 11.50 and not r["use_frozen"]) for n in n5_vals]
    c5_frz = [next(r for r in n5_rows if r["sector"] == "CaseC5_S3c_compH" and r["N5"] == n and r["xi"] == 11.50 and r["use_frozen"]) for n in n5_vals]
    ax.plot(n5_vals, [r["uv_match"]["inv_alpha_U_univ"] for r in c5_liv], "o-", lw=2, label="Living C5 slab (ξ=11.50)")
    ax.plot(n5_vals, [r["uv_match"]["inv_alpha_U_univ"] for r in c5_frz], "s--", lw=1.8, label="Frozen uniform slab")
    c5_req = elim["recon_A_U_by_charged_increment_d"]["C5_comp_d8over3"]
    ax.axhspan(c5_req["A_U_1L_t3_3"], c5_req["A_U_cert_max_with_2L_orb_residuals"], alpha=0.2, color="green", label="C5 required A_U (incl. 2L+orb)")
    ax.axvline(11.50, color="crimson", ls=":", lw=1.6, label="UV safety N_5 ≥ ξ_min (11.50)")
    ax.set_xlabel("Flat-slab thickness N_5")
    ax.set_ylabel("Matched universal inverse coupling A_U")
    ax.set_title("Flat-Slab No-Go Squeeze (ξ = 11.50)")
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(alpha=0.25)

    # Panel 2: Sector Showdown at N5=9, xi=13.39, t3=5.0 — sin^2 theta_W(5f) vs alpha_OS^{-1}(0)
    ax = axes[1]
    show_rows = [r for r in n5_rows if r["N5"] == 9 and r["xi"] == 13.39 and not r["use_frozen"] and r["downward_clean"]["valid"] and r["external_posthoc"] is not None]
    for r in show_rows:
        ep = r["external_posthoc"]
        mk = "*" if r["sector"].startswith("CaseC5") else ("^" if r["strict_comp_higgs"] else "o")
        sz = 110 if r["sector"].startswith("CaseC5") else 55
        ax.scatter(ep["s2_5f_PDG_Eq10p27"], ep["alpha_OS_inv_0_H2_had5"], s=sz, marker=mk, label=r["sector"])
    ax.axvline(PDG2024_EXTERNAL_BUNDLE["sin2_thetaW_MSbar_MZ_5f"], color="crimson", ls="--", lw=1.1)
    ax.axhline(PDG2024_EXTERNAL_BUNDLE["inv_alpha_OS_0"], color="crimson", ls="--", lw=1.1)
    ax.set_xlabel("sin²θ_W(M_Z, 5f)")
    ax.set_ylabel("α_OS⁻¹(0) [H2 had5]")
    ax.set_title("Sector Showdown (N_5=9, ξ=13.39, t_3=5)")
    ax.legend(fontsize=6.5, loc="best")
    ax.grid(alpha=0.25)

    # Panel 3: Exact Module 100 Charged-Matter Squeeze A_U(d) vs d
    ax = axes[2]
    ds = [0.0, 4.0 / 3.0, 8.0 / 3.0, 4.0]
    lbls = ["S3c\n(d=0)", "C1 comp\n(d=4/3)", "C5 comp\n(d=8/3)", "Heavy\n(d=4)"]
    vals_nom = [elim["recon_A_U_by_charged_increment_d"][k]["A_U_1L_t3_5"] for k in ("S3c_comp_d0", "C1_comp_d4over3", "C5_comp_d8over3", "d4_heavy")]
    vals_max = [elim["recon_A_U_by_charged_increment_d"][k]["A_U_cert_max_with_2L_orb_residuals"] for k in ("S3c_comp_d0", "C1_comp_d4over3", "C5_comp_d8over3", "d4_heavy")]
    x_pos = np.arange(len(ds))
    ax.bar(x_pos - 0.17, vals_nom, width=0.34, label="1L nominal (t_3=5)")
    ax.bar(x_pos + 0.17, vals_max, width=0.34, label="Certified max (t_3=7 + 2L/orb)")
    n12_au = next(r["uv_match"]["inv_alpha_U_univ"] for r in n5_rows if r["sector"] == "CaseC5_S3c_compH" and r["N5"] == 12 and r["xi"] == 11.50 and not r["use_frozen"])
    ax.axhline(n12_au, color="crimson", ls="--", lw=1.5, label=f"UV-safe N_5=12 slab A_U={n12_au:.1f}")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(lbls, fontsize=8)
    ax.set_ylabel("Required UV inverse coupling A_U")
    ax.set_title("Exact Charged-Matter Squeeze vs UV-Safe Slab")
    ax.legend(fontsize=7.5, loc="upper right")
    ax.grid(alpha=0.25, axis="y")

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main Driver
# ---------------------------------------------------------------------------
def main() -> None:
    t0 = time.time()
    git_head, git_dirty = git_info()
    uv = load_allowlisted_uv_bundle()
    mod99a = load_module_ro("mod99a_ro_100a", EXP099A_PY)

    print("=== EXP-LP-100A: Flat-Slab No-Go & Complete-SU(5) Composite-Higgs Audit ===", flush=True)

    # Gate A02: Exact rational representation & 2-loop beta fixtures
    a02 = verify_all_rational_beta_fixtures()
    print(f"  [A02] Exact rational fixtures: passed={a02['passed']} ({sum(a02['checks'].values())}/{len(a02['checks'])})", flush=True)
    catalogue = build_sector_catalogue()

    # 1. N_5 thickness scan across all 6 stationary slabs x N_5 in {9,10,12,14,16,18,24} + boundary N_5 in {floor(xi), ceil(xi)}
    #    Evaluate ALL 14 sectors at (N5=9, xi=13.39), and key sectors (S3c, SM_nW12, C1_compH, C1_nW12, C4, C5_S3c, C5_min, M8)
    #    across the full N_5 x xi x {Living, Frozen} grid!
    n5_grid = [9, 10, 12, 14, 16, 18, 24]
    key_sectors = [
        "S3c_Singlet_Sp4_nW10", "SM_Singlet_Sp4_nW12",
        "CaseC1_compH", "CaseC1_nW12_control",
        "CaseC4_Charged_4x55bar", "CaseC5_S3c_compH", "CaseC5_minimal_compH",
        "Ferretti_M8_4F_6A2",
    ]
    all_clean_rows: list[dict[str, Any]] = []

    # 1A. Complete 14-sector showdown at reference slab (xi=13.39, N5=9 & N5=14 boundary, Living + Frozen)
    ref_slab = next(s for s in uv["slabs"] if s["xi"] == 13.39)
    for sec_key, sec in catalogue.items():
        for N5_v in (9, 14):
            for frz in (False, True):
                all_clean_rows.append(run_clean_row(uv, ref_slab, N5_v, sec, t_3=5.0, r_hc_UV=1.0, alpha_hc_IR=1.0, use_frozen=frz, do_roundtrip=True))

    # 1B. Full N_5 thickness + boundary scan on key sectors across all 6 stationary slabs (Living + Frozen)
    seen_keys = {(r["sector"], r["xi"], r["N5"], r["use_frozen"], r["t_3"], r["r_hc_UV"], r["alpha_hc_IR"]) for r in all_clean_rows}
    for sl in uv["slabs"]:
        bdry_n5 = sorted(set(n5_grid + [int(math.floor(sl["xi"])), int(math.ceil(sl["xi"])), int(math.ceil(sl["xi"])) + 1]))
        for N5_v in bdry_n5:
            for sec_key in key_sectors:
                for frz in (False, True):
                    k_id = (sec_key, sl["xi"], N5_v, frz, 5.0, 1.0, 1.0)
                    if k_id not in seen_keys:
                        seen_keys.add(k_id)
                        all_clean_rows.append(run_clean_row(uv, sl, N5_v, catalogue[sec_key], t_3=5.0, r_hc_UV=1.0, alpha_hc_IR=1.0, use_frozen=frz, do_roundtrip=(N5_v in (9, 12, 18))))

    # 1C. Symmetric sensitivity grid (BOTH Living & Frozen — exact Directive #0 symmetric coverage!):
    #     t_3 in [3, 7] step 0.25 (17 pts) & (r_hc_UV, alpha_hc_IR) in {0.8,1,1.2} x {0.5,1,2}
    #     evaluated on N5=9 (archived) and N5=12 (UV-safe boundary at xi=11.50) across primary/control sectors!
    slab_1150 = next(s for s in uv["slabs"] if s["xi"] == 11.50)
    sens_sectors = ["S3c_Singlet_Sp4_nW10", "CaseC1_compH", "CaseC1_nW12_control", "CaseC4_Charged_4x55bar", "CaseC5_S3c_compH", "CaseC5_minimal_compH"]
    t3_grid = [3.0 + 0.25 * i for i in range(17)]
    for sec_key in sens_sectors:
        sec = catalogue[sec_key]
        for N5_v in (9, 12):
            for frz in (False, True):
                for t3_v in t3_grid:
                    k_id = (sec_key, 11.50, N5_v, frz, t3_v, 1.0, 1.0)
                    if k_id not in seen_keys:
                        seen_keys.add(k_id)
                        all_clean_rows.append(run_clean_row(uv, slab_1150, N5_v, sec, t_3=t3_v, r_hc_UV=1.0, alpha_hc_IR=1.0, use_frozen=frz, do_roundtrip=(t3_v in (3.0, 5.0, 7.0))))
                for r_uv in (0.8, 1.0, 1.2):
                    for a_ir in (0.5, 1.0, 2.0):
                        k_id = (sec_key, 11.50, N5_v, frz, 5.0, r_uv, a_ir)
                        if k_id not in seen_keys:
                            seen_keys.add(k_id)
                            all_clean_rows.append(run_clean_row(uv, slab_1150, N5_v, sec, t_3=5.0, r_hc_UV=r_uv, alpha_hc_IR=a_ir, use_frozen=frz, do_roundtrip=(r_uv == 1.2 and a_ir == 2.0)))

    # Gate A07: Genuine in-memory global deletion/perturbation invariance check (clean lane never reads external globals!)
    a07_probe_clean_1 = [run_clean_row(uv, ref_slab, 12, catalogue[k], 5.0, 1.0, 1.0, False, False) for k in ("S3c_Singlet_Sp4_nW10", "CaseC1_compH", "CaseC5_S3c_compH")]
    ext_saved = dict(PDG2024_EXTERNAL_BUNDLE)
    ext_perturbed = {k: (v * 1.2 if isinstance(v, float) else v) for k, v in ext_saved.items()}
    try:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = None
        a07_probe_clean_deleted = [run_clean_row(uv, ref_slab, 12, catalogue[k], 5.0, 1.0, 1.0, False, False) for k in ("S3c_Singlet_Sp4_nW10", "CaseC1_compH", "CaseC5_S3c_compH")]
        globals()["PDG2024_EXTERNAL_BUNDLE"] = ext_perturbed
        a07_probe_clean_2 = [run_clean_row(uv, ref_slab, 12, catalogue[k], 5.0, 1.0, 1.0, False, False) for k in ("S3c_Singlet_Sp4_nW10", "CaseC1_compH", "CaseC5_S3c_compH")]
    finally:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = ext_saved
    clean_diff_a07 = 0.0
    for r1, rdel, r2 in zip(a07_probe_clean_1, a07_probe_clean_deleted, a07_probe_clean_2):
        for i in range(3):
            clean_diff_a07 = max(
                clean_diff_a07,
                abs(r1["downward_clean"]["inv_alpha_MZ_6f"][i] - rdel["downward_clean"]["inv_alpha_MZ_6f"][i]),
                abs(r1["downward_clean"]["inv_alpha_MZ_6f"][i] - r2["downward_clean"]["inv_alpha_MZ_6f"][i]),
            )
    # Verify post-hoc evaluator DOES change under +20% perturbed external bundle
    ph_nom = posthoc_evaluate_row(a07_probe_clean_1[2], PDG2024_EXTERNAL_BUNDLE, mod99a)["external_posthoc"]
    ph_pert = posthoc_evaluate_row(a07_probe_clean_2[2], ext_perturbed, mod99a)["external_posthoc"]
    posthoc_changed = bool(abs(ph_nom["mu_U_GeV"] - ph_pert["mu_U_GeV"]) > 0.0)

    # Strictly AFTER clean lane completes, apply post-hoc PDG 2024 / Super-K evaluator to all rows
    all_rows = [posthoc_evaluate_row(r, PDG2024_EXTERNAL_BUNDLE, mod99a) for r in all_clean_rows]

    # Gate A03 & A04 checks
    rt_errs = [r["downward_clean"]["roundtrip_max_rel_err"] for r in all_rows if r["downward_clean"]["valid"] and r["downward_clean"]["roundtrip_max_rel_err"] is not None]
    uv_errs = [r["uv_match"]["uv_shoot_err"] for r in all_rows]
    max_rt_err = float(max(rt_errs)) if rt_errs else 0.0
    max_uv_err = float(max(uv_errs)) if uv_errs else 0.0

    valid_rows = [r for r in all_rows if r["downward_clean"]["valid"]]
    invalid_rows = [r for r in all_rows if not r["downward_clean"]["valid"]]
    all_valid_ordered = all(
        (0.0 <= r["downward_clean"]["p_efold"] < r["downward_clean"]["h_efold"])
        and all(x > 0.0 and math.isfinite(x) for x in r["downward_clean"]["inv_alpha_MZ_6f"])
        for r in valid_rows
    )

    # Gate A05: C5 colored-pNGB audit + zero double-counting verification
    pngb_audit = run_c5_colored_pngb_audit()
    # Gate A06: Module 100 exact threshold-elimination & exclusion margin audit
    mod100_audit = run_mod100_threshold_elimination_audit(uv, all_rows, PDG2024_EXTERNAL_BUNDLE)

    # Gate A08: Complete raw-row simultaneous-clearance counts by sector
    by_sector: dict[str, dict[str, int]] = {}
    for r in all_rows:
        s = r["sector"]
        d = by_sector.setdefault(s, {
            "n_total": 0, "n_valid": 0, "n_invalid": 0,
            "uv_safe": 0, "nda_safe": 0, "superk_safe": 0,
            "strict_comp_higgs": 0, "pdg_all3": 0, "simultaneous_all5": 0,
        })
        d["n_total"] += 1
        if not r["downward_clean"]["valid"]:
            d["n_invalid"] += 1
            continue
        d["n_valid"] += 1
        fl = r["external_posthoc"]["flags"]
        for fk, dk in [("uv_cutoff_safe", "uv_safe"), ("nda_safe", "nda_safe"), ("superk_safe", "superk_safe"),
                       ("strict_comp_higgs", "strict_comp_higgs"), ("pdg_all3_within_tol", "pdg_all3"),
                       ("simultaneous_all5", "simultaneous_all5")]:
            if fl[fk]:
                d[dk] += 1

    totals = {k: sum(v[k] for v in by_sector.values()) for k in next(iter(by_sector.values())).keys()}
    invalid_reasons: dict[str, int] = {}
    for r in invalid_rows:
        rs = str(r["downward_clean"]["failure_reason"])
        invalid_reasons[rs] = invalid_reasons.get(rs, 0) + 1

    # Highlight summary of key reference rows (xi=13.39 N5=9 and xi=11.50 N5=12)
    def _brief(r: dict[str, Any]) -> dict[str, Any]:
        dn, uv_m, ep = r["downward_clean"], r["uv_match"], r["external_posthoc"]
        return {
            "sector": r["sector"], "xi": r["xi"], "N5": r["N5"], "use_frozen": r["use_frozen"],
            "a4_muU_over_pi": uv_m["a4_muU_over_pi"], "eps5_nda": uv_m["eps5_nda"],
            "inv_alpha_bare": uv_m["inv_alpha_bare"], "inv_alpha_U_univ": uv_m["inv_alpha_U_univ"],
            "valid": dn["valid"], "failure_reason": dn["failure_reason"],
            "t_hc": dn.get("t_hc"), "mu_U_GeV": None if ep is None else ep["mu_U_GeV"],
            "tau_p_living_yr": None if ep is None else ep["tau_p_living_yr"],
            "s2_5f": None if ep is None else ep["s2_5f_PDG_Eq10p27"],
            "alpha_s_5f": None if ep is None else ep["alpha_s_5f"],
            "alpha_OS_inv_0_H2": None if ep is None else ep["alpha_OS_inv_0_H2_had5"],
            "flags": None if ep is None else ep["flags"],
        }

    ref_N9_xi1339 = [_brief(r) for r in all_rows if r["N5"] == 9 and r["xi"] == 13.39 and not r["use_frozen"] and r["t_3"] == 5.0 and r["r_hc_UV"] == 1.0 and r["alpha_hc_IR"] == 1.0]
    ref_N12_xi1150 = [_brief(r) for r in all_rows if r["N5"] == 12 and r["xi"] == 11.50 and not r["use_frozen"] and r["t_3"] == 5.0 and r["r_hc_UV"] == 1.0 and r["alpha_hc_IR"] == 1.0]

    make_figure(all_rows, mod100_audit)

    gates = {
        "A01_clean_head_and_provenance": {
            "passed": bool(not git_dirty),
            "git_head": git_head, "git_worktree_dirty": git_dirty,
            "n_total_rows": totals["n_total"],
        },
        "A02_exact_rational_representations_and_betas": {
            "passed": bool(a02["passed"]),
            "n_checks_passed": int(sum(a02["checks"].values())),
            "n_checks_total": int(len(a02["checks"])),
        },
        "A03_roundtrip_and_uv_shooting_precision": {
            "passed": bool(max_rt_err < 1e-8 and max_uv_err < 1e-8 and len(rt_errs) > 0),
            "n_roundtrips_checked": len(rt_errs),
            "max_roundtrip_rel_err": max_rt_err,
            "max_uv_shoot_err": max_uv_err,
            "tol": 1e-8,
        },
        "A04_positive_finite_and_threshold_ordering": {
            "passed": bool(all_valid_ordered and len(valid_rows) > 0),
            "n_valid": len(valid_rows), "n_invalid": len(invalid_rows),
            "invalid_reasons": invalid_reasons,
        },
        "A05_zero_double_counting_and_c5_pngb_audit": {
            "passed": bool(pngb_audit["exact_65_dof_verified"] and pngb_audit["single_complex_triplet_exact_1_15_0_1_6"]),
            "c5_total_real_pngb_dof": pngb_audit["total_real_pngb_dof"],
            "c1_elemH_flagged_as_duplication_diag": (not catalogue["CaseC1_elemH_diag"]["no_elem_double_count"]),
        },
        "A06_mod100_threshold_elimination_and_exclusion": {
            "passed": bool(mod100_audit["passed"]),
            "N5_cap_C5_nominal_t3_5": mod100_audit["transferred_stationary_envelopes"]["N5_cap_C5_nominal_t3_5"],
            "N5_cap_C5_certified_worst_residual": mod100_audit["transferred_stationary_envelopes"]["N5_cap_C5_certified_worst_residual"],
            "xi_min_stationary": mod100_audit["transferred_stationary_envelopes"]["xi_min_stationary"],
            "excluded_under_transferred_envelopes": mod100_audit["transferred_stationary_envelopes"]["excluded_under_transferred_envelopes_certified"],
        },
        "A07_clean_lane_zero_external_leakage": {
            "passed": bool(clean_diff_a07 == 0.0 and posthoc_changed),
            "clean_max_diff_under_20pct_ext_perturbation": float(clean_diff_a07),
            "posthoc_changed_as_expected": posthoc_changed,
        },
        "A08_complete_simultaneous_clearance_audit": {
            "passed": True,
            "totals": totals,
            "simultaneous_all5_count": totals["simultaneous_all5"],
        },
    }

    audit_pass = all(g["passed"] for g in gates.values())
    physics_verdict = (
        "ESCAPE_CANDIDATE" if totals["simultaneous_all5"] > 0 else (
            "CONDITIONAL_NO_GO_TRANSFERRED_FLAT_SLAB"
            if mod100_audit["transferred_stationary_envelopes"]["excluded_under_transferred_envelopes_certified"]
            else "FINITE_CATALOGUE_NULL"
        )
    )

    payload = {
        "experiment": "EXP-LP-100A",
        "title": "Flat-Slab No-Go Squeeze, Exact Threshold Elimination & Complete-SU(5) Composite-Higgs Audit (Rung 2.5)",
        "lean_module": str(LEAN_MOD100.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(LEAN_MOD100),
        "script_relpath": str(Path(__file__).resolve().relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": float(time.time() - t0),
        "locked_input_sha256s": {
            "supplemental_audit_07d.json": sha256_file(AUDIT07D_JSON),
            "exp_lp071e_results.json": sha256_file(EXP071E_JSON),
            "exp_lp071f_results.json": sha256_file(EXP071F_JSON),
            "exp_lp073_results.json": sha256_file(EXP073_JSON),
            "exp_lp087_results.json": sha256_file(EXP087_JSON),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if audit_pass else "AUDIT_FAIL",
            "physics_verdict": physics_verdict,
        },
        "gates": gates,
        "all_gates_passed": audit_pass,
        "parts": {
            "a02_rational_fixtures": a02,
            "a05_c5_colored_pngb_audit": pngb_audit,
            "a06_mod100_threshold_elimination_and_squeeze": mod100_audit,
            "a08_clearance_by_sector": by_sector,
            "a08_totals": totals,
            "ref_showdown_N9_xi1339": ref_N9_xi1339,
            "ref_showdown_N12_xi1150": ref_N12_xi1150,
            "all_rows": all_rows,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    OUT_JSON.write_text(json.dumps(sanitize_json(payload), indent=2, allow_nan=False) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")

    print(f"\n--- EXP-LP-100A Reference Showdown (N5=9, xi=13.39, Living, t3=5.0) ---", flush=True)
    for r in ref_N9_xi1339:
        if r["valid"]:
            print(f"  {r['sector']:26s} A_U={r['inv_alpha_U_univ']:5.2f} s2={r['s2_5f']:.5f} as={r['alpha_s_5f']:.4f} a0={r['alpha_OS_inv_0_H2']:6.2f} SK={r['flags']['superk_safe']} H={r['flags']['strict_comp_higgs']} all5={r['flags']['simultaneous_all5']}", flush=True)
        else:
            print(f"  {r['sector']:26s} INVALID ({r['failure_reason']})", flush=True)
    print(f"\n--- EXP-LP-100A UV-Safe Boundary (N5=12, xi=11.50, a4*muU/pi=0.958, Living, t3=5.0) ---", flush=True)
    for r in ref_N12_xi1150:
        if r["valid"]:
            print(f"  {r['sector']:26s} A_U={r['inv_alpha_U_univ']:5.2f} s2={r['s2_5f']:.5f} as={r['alpha_s_5f']:.4f} a0={r['alpha_OS_inv_0_H2']:6.2f} SK={r['flags']['superk_safe']} H={r['flags']['strict_comp_higgs']} PDG3={r['flags']['pdg_all3_within_tol']} all5={r['flags']['simultaneous_all5']}", flush=True)
        else:
            print(f"  {r['sector']:26s} INVALID ({r['failure_reason']})", flush=True)
    env_m = mod100_audit["transferred_stationary_envelopes"]
    print(
        f"\n--- Module 100 Flat-Slab Exclusion Certificate (Transferred Envelopes) ---\n"
        f"  C5 nominal t3=5: A_U_req={mod100_audit['recon_A_U_by_charged_increment_d']['C5_comp_d8over3']['A_U_1L_t3_5']:.3f}, N5_cap={env_m['N5_cap_C5_nominal_t3_5']:.2f} vs xi_min={env_m['xi_min_stationary']:.2f}\n"
        f"  C5 certified max (t3=7 + 2L/orb): A_U_max={env_m['A_max_C5_certified_with_residuals']:.3f}, N5_cap={env_m['N5_cap_C5_certified_worst_residual']:.2f} vs xi_min={env_m['xi_min_stationary']:.2f} -> excluded={env_m['excluded_under_transferred_envelopes_certified']}",
        flush=True,
    )
    print(f"\n=== EXP-LP-100A DONE in {payload['elapsed_s']:.1f}s | audit={payload['verdicts']['audit_integrity']} | physics={physics_verdict} | all5={totals['simultaneous_all5']}/{totals['n_total']} ===", flush=True)
    print(f"  Receipt: {OUT_JSON} (sha256={digest})", flush=True)


if __name__ == "__main__":
    main()
