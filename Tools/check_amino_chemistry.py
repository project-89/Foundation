"""100% Standalone Read-Only Independent Verifier for Rung 31 Stage A (v1.2).

NEVER imports `amino_chemistry.py`. Independently recomputes:
  - Every SHA-256 sidecar and pre-run bundle manifest hash;
  - Block 1 atomic moments, Bader radii, Kirkwood alpha, Slater-Kirkwood C6,
    real-space S_rho(R) > 0, and Born-Mayer damping slope b_ov directly from
    the raw pinned LP096 form-factor JSON;
  - Block 2 CP subtraction, cooperativity, fixed-R_OO signed angular check, and
    CliffordCLR equilibrium & cavity tension gamma_chem;
  - Block 3 2-harmonic amide residuals (plus c1>=0, c2>=0) & H-bond exchange cycle;
  - Block 4 exact analytical E(3)-invariant SASA for all 22 species, charge conservation
    (<1e-12), CP subtraction, 14-neutral Wolfenden Spearman + p-value + SASA-null
    comparison + 4-ion separation;
  - Block 5 exact native protein SASA using locked Tools/tip_coarse.py:pose[:, CB],
    per-case static recognition, mean gaps, decoys<native, shuffled-h null permutations,
    and breathing P_R for ALL arms directly from raw rows;
  - ALL five preregistered gates A1-A5 independently at < 1e-11 tolerance!
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean
import sys
from typing import Any, Dict

import numpy as np
from scipy.special import i0, i1
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
LP = ROOT / "experiments" / "lattice_physics"
HYD_DOC = ROOT / "docs" / "audits" / "hydration-shell"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import amino_geometries as ag
from bend_model import properties as _bm_properties
import tip_coarse as _tip_coarse

Z_MAP = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}


def _chk_arc_int(a: float, b: float, rho: float, t1: float, t2: float) -> float:
    dt = t2 - t1
    if dt <= 1e-15:
        return 0.0
    c = math.hypot(a, b)
    A = 1.0 + c * c + rho * rho
    B = 2.0 * c * rho
    disc = math.sqrt(max((1.0 + (c - rho) ** 2) * (1.0 + (c + rho) ** 2), 1e-30))
    coef = (rho * rho - c * c - 1.0) / disc
    if dt >= 2.0 * math.pi - 1e-13:
        return 2.0 * math.pi * (1.0 + coef)
    if c < 1e-14:
        return dt * (1.0 + coef)
    phi0 = math.atan2(b, a)
    k = math.sqrt((A - B) / (A + B))

    def _F(s: float) -> float:
        turns = math.floor((s + math.pi) / (2.0 * math.pi))
        hw = 0.5 * (s - turns * 2.0 * math.pi)
        return 2.0 * (math.atan2(k * math.sin(hw), math.cos(hw)) + turns * math.pi)

    return dt + coef * (_F(t2 - phi0) - _F(t1 - phi0))


def _chk_solid_angle(ci: np.ndarray, Ri: float, c_nbr: np.ndarray, r_nbr: np.ndarray) -> float:
    if len(r_nbr) == 0:
        return 4.0 * math.pi
    dv = c_nbr - ci[None, :]
    d = np.sqrt(np.sum(dv * dv, axis=1))
    if np.any(d + Ri <= r_nbr + 1e-12):
        return 0.0
    keep = (d > 1e-12) & (d < Ri + r_nbr - 1e-12) & (d + r_nbr > Ri + 1e-12)
    if not np.any(keep):
        return 4.0 * math.pi
    dv, d, r_nbr = dv[keep], d[keep], r_nbr[keep]
    U = dv / d[:, None]
    CA = np.clip((Ri * Ri + d * d - r_nbr * r_nbr) / (2.0 * Ri * d), -1.0, 1.0)
    uniq = []
    for idx in range(len(CA)):
        if not any(float(np.dot(U[idx], U[u])) > 1.0 - 1e-12 and abs(float(CA[idx] - CA[u])) < 1e-11 for u in uniq):
            uniq.append(idx)
    U, CA = U[uniq], CA[uniq]
    SA = np.sqrt(np.maximum(0.0, 1.0 - CA * CA))
    m = len(CA)
    if m == 1:
        return 2.0 * math.pi * (1.0 + float(CA[0]))
    N_pole = U[0].copy()
    best_gap = float(np.min(np.abs(U @ N_pole - CA)))
    if best_gap < 1e-2:
        u0 = U[0]
        ref = np.array([1.0, 0.0, 0.0]) if abs(u0[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(u0, ref); e1 /= np.linalg.norm(e1)
        e2 = np.cross(u0, e1)
        a0 = math.acos(float(CA[0]))
        for step in range(1, 64):
            r_ang = min(0.5 * a0, 0.05 * (step / 8.0))
            phi = step * 2.399963229728653
            cand = math.cos(r_ang) * u0 + math.sin(r_ang) * (math.cos(phi) * e1 + math.sin(phi) * e2)
            cand /= np.linalg.norm(cand)
            if float(cand @ u0) <= float(CA[0]) + 1e-5:
                continue
            gap = float(np.min(np.abs(U @ cand - CA)))
            if gap > best_gap:
                best_gap, N_pole = gap, cand
            if best_gap > 5e-2:
                break
        if best_gap < 1e-4:
            golden = math.pi * (3.0 - math.sqrt(5.0))
            for k in range(256):
                z = 1.0 - 2.0 * (k + 0.5) / 256.0
                r = math.sqrt(max(0.0, 1.0 - z * z))
                cand = np.array([r * math.cos(golden * k), r * math.sin(golden * k), z])
                dots = U @ cand
                if np.any(dots > CA + 1e-5):
                    gap = float(np.min(np.abs(dots - CA)))
                    if gap > best_gap:
                        best_gap, N_pole = gap, cand
    ref = np.array([1.0, 0.0, 0.0]) if abs(N_pole[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
    ex = np.cross(N_pole, ref); ex /= np.linalg.norm(ex)
    ey = np.cross(N_pole, ex)
    ux, uy, uz = U @ ex, U @ ey, U @ N_pole
    Dj = CA - uz
    a, b, rho, is_outer = ux / Dj, uy / Dj, SA / np.abs(Dj), Dj < 0.0
    tot, TWO_PI = 0.0, 2.0 * math.pi
    for j in range(m):
        aj, bj, rj = float(a[j]), float(b[j]), float(rho[j])
        blocked, fb = [], False
        for k in range(m):
            if k == j:
                continue
            ak, bk, rk = float(a[k]), float(b[k]), float(rho[k])
            dist = math.hypot(ak - aj, bk - bj)
            if not is_outer[k]:
                if dist >= rj + rk - 1e-13: continue
                if dist + rj <= rk + 1e-13: fb = True; break
                if dist + rk <= rj + 1e-13: continue
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj)
                lo, hi = p - g, p + g
            else:
                if dist + rj <= rk - 1e-13: continue
                if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13: fb = True; break
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj)
                lo, hi = p + g, p - g + TWO_PI
            lo_m, span = lo % TWO_PI, hi - lo
            if span >= TWO_PI - 1e-13: fb = True; break
            if span <= 1e-13: continue
            if lo_m + span <= TWO_PI:
                blocked.append((lo_m, lo_m + span))
            else:
                blocked.append((lo_m, TWO_PI)); blocked.append((0.0, lo_m + span - TWO_PI))
        if fb: continue
        sgn = 1.0 if is_outer[j] else -1.0
        if not blocked:
            tot += sgn * _chk_arc_int(aj, bj, rj, 0.0, TWO_PI); continue
        blocked.sort()
        merged = [list(blocked[0])]
        for lo, hi in blocked[1:]:
            if lo <= merged[-1][1] + 1e-13:
                merged[-1][1] = max(merged[-1][1], hi)
            else:
                merged.append([lo, hi])
        cur = 0.0
        for lo, hi in merged:
            if lo > cur + 1e-13:
                tot += sgn * _chk_arc_int(aj, bj, rj, cur, lo)
            cur = max(cur, hi)
        if cur < TWO_PI - 1e-13:
            tot += sgn * _chk_arc_int(aj, bj, rj, cur, TWO_PI)
    return max(0.0, min(4.0 * math.pi, tot))

BOHR_TO_ANG = 0.529177210903
ANG_TO_BOHR = 1.0 / BOHR_TO_ANG
HA_TO_KCAL = 627.5094740631
KB_KCAL = 0.00198720425864083
T_PHYS = 310.0
BIO_ELEMENTS = (1, 6, 7, 8, 15, 16)
VALENCE_E = {1: 1, 6: 4, 7: 5, 8: 6, 15: 5, 16: 6}
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _solve_clr_eq(c: float, r: float = 6.0) -> float:
    if c * r <= 4.0:
        return 0.0
    lo, hi = 1e-9, max(1.0, c * r)
    while c * float(i1(hi) / i0(hi)) - 2.0 * hi / r > 0.0:
        hi *= 2.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if c * float(i1(mid) / i0(mid)) - 2.0 * mid / r > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _realspace_overlap(ru: np.ndarray, rho_a: np.ndarray, g_b: np.ndarray, r_b: float) -> float:
    g_hi = np.interp(r_b + ru, ru, g_b, right=float(g_b[-1]))
    g_lo = np.interp(np.abs(r_b - ru), ru, g_b, right=float(g_b[-1]))
    return (2.0 * math.pi / r_b) * float(np.trapezoid(ru * rho_a * (g_hi - g_lo), ru))


def verify_directory(out_dir: Path) -> Dict[str, Any]:
    out_dir = Path(out_dir)
    expected_files = [
        "source.json", "block1_atoms.json", "block2_water.json",
        "block3_peptide.json", "block4_amino_acids.json", "block5_transfer.json",
        "summary.json",
    ]
    payloads: Dict[str, Any] = {}
    for fname in expected_files:
        p = out_dir / fname
        sc = out_dir / f"{fname}.sha256"
        require(p.exists() and sc.exists(), f"Missing sealed file or sidecar: {fname}")
        raw = p.read_bytes()
        got = sha256_bytes(raw)
        want = sc.read_text(encoding="utf-8").strip().split()[0]
        require(got == want, f"SHA-256 mismatch for {fname}: {got} != {want}")
        payloads[fname] = json.loads(raw.decode("utf-8"))

    src = payloads["source.json"]
    b1 = payloads["block1_atoms.json"]
    b2 = payloads["block2_water.json"]
    b3 = payloads["block3_peptide.json"]
    b4 = payloads["block4_amino_acids.json"]
    b5 = payloads["block5_transfer.json"]
    summ = payloads["summary.json"]

    # 1. Verify bundle hash
    manifest_bytes = (json.dumps(src["manifest"], sort_keys=True, allow_nan=False, indent=2) + "\n").encode("utf-8")
    require(sha256_bytes(manifest_bytes) == src["pre_run_bundle_sha256"], "Bundle SHA-256 mismatch")
    require(summ["pre_run_bundle_sha256"] == src["pre_run_bundle_sha256"], "Summary bundle SHA mismatch")

    # 2. Independently recompute Block 1 from raw LP096 form-factor JSON
    ff = json.loads((LP / "results/exp_lp096_r3d_10elem_form_factors.json").read_bytes())
    ru = np.linspace(0.0, 25.0, 2501)
    max_b1_err = 0.0
    a1_ok = True
    for arm in ("living", "frozen"):
        rho_m, g_m = {}, {}
        els_re = {}
        for z in BIO_ELEMENTS:
            raw_b = ff["elements"][str(z)][arm]
            r = np.asarray(raw_b["r_q_bohr"], float)
            w = np.asarray(raw_b["w_q_bohr"], float)
            rho_rad = np.asarray(raw_b["rho_rad_per_bohr"], float)
            rho_3d = rho_rad / (4.0 * math.pi * np.maximum(r * r, 1e-30))
            z_int = float(np.sum(w * rho_rad))
            r2 = float(np.sum(w * rho_rad * r * r))
            r4 = float(np.sum(w * rho_rad * (r ** 4)))
            alpha = (4.0 / (9.0 * z)) * r2 * r2
            idx = int(np.where(rho_3d >= 0.002)[0][-1])
            y0, y1 = math.log(float(rho_3d[idx])), math.log(max(float(rho_3d[idx + 1]), 1e-300))
            rb = float(r[idx] + ((math.log(0.002) - y0) / (y1 - y0)) * (r[idx + 1] - r[idx]))
            rho_u = np.exp(np.interp(ru, r, np.log(np.maximum(rho_3d, 1e-300))))
            integ = ru * rho_u
            g_u = np.zeros_like(ru); g_u[1:] = np.cumsum(0.5 * (integ[:-1] + integ[1:]) * np.diff(ru))
            rho_m[z], g_m[z] = rho_u, g_u
            els_re[z] = (rb * BOHR_TO_ANG, rb, alpha, z_int, r2, r4)
            rec = b1["arms"][arm]["elements"][str(z)]
            max_b1_err = max(
                max_b1_err, abs(z_int - rec["Z_int"]), abs(r2 - rec["r2_bohr2"]),
                abs(r4 - rec["r4_bohr4"]), abs(alpha - rec["alpha_kw_au"]), abs(rb * BOHR_TO_ANG - rec["R_vdW_ang"]),
            )
            a1_ok = a1_ok and (abs(z_int - z) < 1e-12) and (0.0 < (r2 * r2) / (z_int * r4) < 1.0)
        ord_r = [els_re[z][0] for z in (15, 16, 6, 7, 8, 1)]
        ord_a = [els_re[z][2] for z in (15, 16, 6, 7, 8, 1)]
        a1_ok = a1_ok and all(ord_r[i] > ord_r[i + 1] for i in range(5)) and all(ord_a[i] > ord_a[i + 1] for i in range(5))
        for pk, pv in b1["arms"][arm]["pairs"].items():
            za, zb = pv["Za"], pv["Zb"]
            aa, ab = els_re[za][2], els_re[zb][2]
            na, nb = float(VALENCE_E[za]), float(VALENCE_E[zb])
            c6 = 1.5 * aa * ab / (math.sqrt(aa / na) + math.sqrt(ab / nb))
            gm = math.sqrt((0.75 * aa * math.sqrt(aa * na)) * (0.75 * ab * math.sqrt(ab * nb)))
            r0 = els_re[za][1] + els_re[zb][1]
            s0 = _realspace_overlap(ru, rho_m[za], g_m[zb], r0)
            sm = _realspace_overlap(ru, rho_m[za], g_m[zb], r0 - 0.05)
            sp = _realspace_overlap(ru, rho_m[za], g_m[zb], r0 + 0.05)
            bov = -(math.log(sp) - math.log(sm)) / 0.10
            max_b1_err = max(
                max_b1_err, abs(c6 - pv["C6_au"]), abs(gm - pv["C6_geom_bound_au"]),
                abs(s0 / (BOHR_TO_ANG ** 3) - pv["S_rho_contact_inv_A3"]), abs(bov - pv["b_ov_inv_bohr"]),
            )
            a1_ok = a1_ok and (c6 > 0.0) and (c6 <= gm + 1e-12) and (s0 > 0.0) and (bov > 0.0)
    require(max_b1_err < 1e-11, f"Block 1 discrepancy {max_b1_err}")

    # 3. Independently verify Block 2 (tolerance < 1e-11!)
    max_b2_err = 0.0
    for blk in (b2["dimer_matched_631Ggeom"], b2["dimer"], b2["clusters"]["H2O_3"], b2["clusters"]["H2O_4"]):
        cp_re = (blk["E_complex_Ha"] - sum(blk["E_ghosts_Ha"])) * HA_TO_KCAL
        max_b2_err = max(max_b2_err, abs(cp_re - blk["dE_CP_kcal"]))
    for arm in ("living", "frozen"):
        lw = b2["living_water_clr"][arm]
        u2 = abs(b2["dimer_matched_631Ggeom"][f"dE_tot_{arm}_kcal"])
        u4 = abs(b2["clusters"]["H2O_4"][f"dE_per_HB_tot_{arm}_kcal"])
        k_bulk = _solve_clr_eq(5.0 / 6.0, 6.0)
        v_bulk = (k_bulk * k_bulk) / 6.0 - (5.0 / 6.0) * math.log(float(i0(k_bulk)))
        df = 0.5 * max(0.0, u4 - u2) + KB_KCAL * T_PHYS * math.log(4.0 / 3.0)
        gamma_re = (df / (-v_bulk)) * (-v_bulk) / (b2["dimer"]["R_OO_ang"] ** 2)
        max_b2_err = max(max_b2_err, abs(k_bulk - lw["K_bulk"]), abs(gamma_re - lw["gamma_chem_kcal_per_A2"]))
    require(max_b2_err < 1e-11, f"Block 2 discrepancy {max_b2_err}")
    ang_map = {r["value"]: r["dE_tot_living_kcal"] for r in b2["angular_scan"]}
    lw_l = b2["living_water_clr"]["living"]
    a2_ok = bool(
        b2["monomer"]["opt_converged"]
        and b2["dimer_matched_631Ggeom"]["opt_converged_631G"]
        and b2["dimer"]["opt_converged_631pGdp"]
        and b2["clusters"]["H2O_3"]["opt_converged_631G"]
        and b2["clusters"]["H2O_4"]["opt_converged_631G"]
        and (3.0 <= -b2["dimer"]["dE_CP_kcal"] <= 7.5)
        and (4.0 <= -b2["dimer"]["dE_tot_living_kcal"] <= 8.5)
        and all(abs(r["r_oo_ang"] - 2.95) < 1e-10 for r in b2["angular_scan"])
        and (ang_map[0.0] < 0.0) and (ang_map[0.0] < ang_map[90.0])
        and (lw_l["u4_tetramer_per_HB_kcal"] > lw_l["u2_dimer_matched_631Ggeom_kcal"])
        and (lw_l["gamma_chem_kcal_per_A2"] > 0.0)
        and (lw_l["ode_bulk_to_wall"]["max_step_dF"] <= 1e-12)
        and (lw_l["ode_wall_to_bulk"]["max_step_dF"] <= 1e-12)
    )

    # 4. Independently verify Block 3
    max_b3_err = 0.0
    c1 = b3["amide_scan"]["fit_2harmonic"]["c1_kcal"]
    c2 = b3["amide_scan"]["fit_2harmonic"]["c2_kcal"]
    max_res_2h = 0.0
    for r in b3["amide_scan"]["rows"]:
        rad = math.radians(r["delta_deg"])
        fit = c1 * (math.sin(0.5 * rad) ** 2) + c2 * (math.sin(rad) ** 2)
        max_b3_err = max(max_b3_err, abs(fit - r["fit_2harmonic_kcal"]))
        max_res_2h = max(max_res_2h, abs(r["dE_kcal"] - fit))
    max_b3_err = max(max_b3_err, abs(max_res_2h - b3["amide_scan"]["fit_2harmonic"]["max_abs_err_kcal"]))
    hb = b3["hbond_exchange"]
    cyc = hb["cycle_matched_631Gdp"]
    exch_re = (
        hb["NMA_dimer_631Gdp"]["dE_tot_living_kcal"] + hb["H2O_dimer_631Gdp"]["dE_tot_living_kcal"]
        - hb["NMA_NH_H2O_631Gdp"]["dE_tot_living_kcal"] - hb["NMA_CO_H2O_631Gdp"]["dE_tot_living_kcal"]
    )
    rho_re = (
        abs(hb["NMA_NH_H2O_631Gdp"]["dE_tot_living_kcal"]) + abs(hb["NMA_CO_H2O_631Gdp"]["dE_tot_living_kcal"])
    ) / abs(hb["NMA_dimer_631Gdp"]["dE_tot_living_kcal"])
    max_b3_err = max(max_b3_err, abs(exch_re - cyc["dE_exch_kcal"]), abs(rho_re - cyc["rho_desolv"]))
    require(max_b3_err < 1e-11, f"Block 3 discrepancy {max_b3_err}")
    gly_sym = abs(b3["ramachandran_dipeptides"]["GLY"]["alphaL_minus_alphaR_kcal"])
    ala_chir = b3["ramachandran_dipeptides"]["ALA"]["alphaL_minus_alphaR_kcal"]
    a3_ok = bool(
        b3["nma"]["trans"]["opt_converged_631Gdp"] and b3["nma"]["cis"]["opt_converged_631Gdp"]
        and (b3["nma_cis_minus_trans_kcal"] > 0.0) and (c1 >= 0.0 and c2 >= 0.0) and (max_res_2h < 0.5)
        and (cyc["dE_PW_don_kcal"] < 0.0 and cyc["dE_PW_acc_kcal"] < 0.0 and cyc["dE_PP_kcal"] < 0.0)
        and (rho_re > 1.0) and (gly_sym < 1e-4) and (ala_chir > 0.0)
    )

    # 5. Independently verify Block 4
    max_b4_err = 0.0
    require(len(b4["species"]) == 22, f"Expected 22 species, found {len(b4['species'])}")
    all_conv = all_q = all_cov = all_e3 = True
    for aa, rec in b4["species"].items():
        q_esp_err = abs(float(np.sum(np.asarray(rec["q_esp"], float))) - rec["charge"])
        q_low_err = abs(float(np.sum(np.asarray(rec["q_lowdin"], float))) - rec["charge"])
        max_b4_err = max(max_b4_err, abs(q_esp_err - rec["q_esp_sum_err"]), abs(q_low_err - rec["q_lowdin_sum_err"]))
        all_q = all_q and (q_esp_err < 1e-12) and (q_low_err < 1e-12)
        all_conv = all_conv and rec["sp_primary"]["scf_converged"] and (rec["sp_primary"]["scf_err"] < 1e-9) and (rec["opt_631G"]["gmax_au"] < 1e-4) and rec["sp_primary"]["grad_finite"]
        all_cov = all_cov and all(b["c_AB"] > 2.0 / 3.0 and b["K_star"] > 0.0 for b in rec["bonds_clr"])
        all_e3 = all_e3 and (rec["multipoles_esp"]["e3_equivariance_err_au"] < 1e-11)
        wp = rec["water_probe"]["cp_primary"]
        cp_re = (wp["E_complex_Ha"] - sum(wp["E_ghosts_Ha"])) * HA_TO_KCAL
        max_b4_err = max(max_b4_err, abs(cp_re - wp["dE_CP_kcal"]))
        # Independently verify exact analytical molecular SASA (living arm)
        xyz_a = np.asarray(rec["xyz_ang"], float)
        z_a = np.array([Z_MAP[s] for s in rec["symbols"]], int)
        el_l = b1["arms"]["living"]["elements"]
        r_w = float(el_l["8"]["R_vdW_ang"])
        R_a = np.array([float(el_l[str(int(zz))]["R_vdW_ang"]) + r_w for zz in z_a], float)
        dmat_a = np.sqrt(np.sum((xyz_a[:, None, :] - xyz_a[None, :, :]) ** 2, axis=-1))
        pol_h = np.array([
            int(z_a[i]) == 1 and any(j != i and int(z_a[j]) in (7, 8) and dmat_a[i, j] < 1.25 for j in range(len(z_a)))
            for i in range(len(z_a))
        ], dtype=bool)
        s_tot_re = s_np_re = 0.0
        for i in range(len(z_a)):
            nbrs = np.flatnonzero((dmat_a[i] < (R_a[i] + R_a)) & (np.arange(len(z_a)) != i))
            area = (float(R_a[i]) ** 2) * _chk_solid_angle(xyz_a[i], float(R_a[i]), xyz_a[nbrs], R_a[nbrs])
            s_tot_re += area
            if not (int(z_a[i]) in (7, 8) or pol_h[i]):
                s_np_re += area
        max_b4_err = max(
            max_b4_err,
            abs(s_tot_re - rec["sasa_living"]["sasa_total_A2"]),
            abs(s_np_re - rec["sasa_living"]["sasa_nonpolar_A2"]),
        )
    for arm in ("living", "frozen"):
        hyd = b4["hydration_scale"][arm]
        gamma = b2["living_water_clr"][arm]["gamma_chem_kcal_per_A2"]
        n14_c, n14_s, n14_e = [], [], []
        for aa in AA_ORDER_20:
            rec = b4["species"][aa]
            dg = gamma * rec[f"sasa_{arm}"]["sasa_nonpolar_A2"] + rec["water_probe"]["cp_primary"][f"dE_tot_{arm}_kcal"]
            max_b4_err = max(max_b4_err, abs(dg - hyd["by_aa"][aa]["dG_hyd_chem_kcal"]))
        for aa in ag.NEUTRAL_14_ORDER:
            n14_c.append(hyd["by_aa"][aa]["dG_hyd_chem_kcal"])
            n14_s.append(hyd["by_aa"][aa]["sasa_nonpolar_A2"])
            n14_e.append(ag.WOLFENDEN_NEUTRAL_14_KCAL[aa])
        sp_c = spearmanr(n14_c, n14_e)
        sp_s = spearmanr(n14_s, n14_e)
        nb = hyd["neutral14_benchmark"]
        max_b4_err = max(
            max_b4_err, abs(float(sp_c.statistic) - nb["composite_spearman_rho"]),
            abs(float(sp_c.pvalue) - nb["composite_spearman_p"]),
            abs(float(sp_s.statistic) - nb["null_sasa_only_spearman_rho"]),
        )
    require(max_b4_err < 1e-11, f"Block 4 discrepancy {max_b4_err}")
    nb_l = b4["hydration_scale"]["living"]["neutral14_benchmark"]
    ion_max = max(b4["hydration_scale"]["living"]["by_aa"][aa]["dE_water_kcal"] for aa in ag.IONIC_4_ORDER)
    neut_min = min(b4["hydration_scale"]["living"]["by_aa"][aa]["dE_water_kcal"] for aa in ag.NEUTRAL_14_ORDER)
    a4_ok = bool(
        all_conv and all_q and all_cov and all_e3
        and (nb_l["composite_spearman_rho"] >= 0.80) and (nb_l["composite_spearman_p"] < 1e-3)
        and (nb_l["composite_spearman_rho"] > nb_l["null_sasa_only_spearman_rho"])
        and (ion_max < neut_min)
    )

    # 6. Independently recompute ALL Block 5 arms & shuffled null directly from sealed Phase 5 + raw rows!
    max_b5_err = 0.0
    inp_data = json.loads(gzip.decompress((HYD_DOC / "inputs.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((HYD_DOC / "graded.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((HYD_DOC / "labels.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    raw5 = b5["raw"]
    # Independently verify native SASA directly via locked Tools/tip_coarse.py:pose[:, CB]
    seq_by_pid = {}
    for it_i, lb_i in zip(inp_data["items"], labels["cases"]):
        pid_i = lb_i["target"].lower()
        if pid_i not in seq_by_pid:
            seq_by_pid[pid_i] = np.array(it_i["sequence"], np.int32)
    el_l = b1["arms"]["living"]["elements"]
    r_w5 = float(el_l["8"]["R_vdW_ang"])
    r_bb5 = [float(el_l[z]["R_vdW_ang"]) for z in ("7", "6", "6", "8")]
    h_l5 = np.array([max(0.0, float(b4["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"])) for aa in AA_ORDER_20], float)
    sc_r5 = np.array([((3.0 * float(b4["species"][aa]["sasa_living"]["vdw_volume_A3"])) / (4.0 * math.pi)) ** (1.0 / 3.0) for aa in AA_ORDER_20], float)
    for pid in ("1vii", "1crn", "1pgb"):
        aa_p = seq_by_pid[pid]
        bb_p = np.asarray(ntraj[pid]["neutral"]["bb"], float)
        _, _, hydro_p, prox_p = _bm_properties(aa_p)[:, [0, 1, 2, 5]].T
        n_sp = int(((hydro_p > 0.35) & (prox_p < 1.0)).sum())
        cbs_tc = _tip_coarse.pose(aa_p, {"bb": bb_p, "phase": np.zeros(n_sp, np.int32)})[:, _tip_coarse.CB, :]
        C5, R5, K5, RI5 = [], [], [], []
        for i in range(len(aa_p)):
            for j in range(4):
                C5.append(bb_p[i, j]); R5.append(r_bb5[j] + r_w5); K5.append(j); RI5.append(i)
            if int(aa_p[i]) != 5:
                C5.append(cbs_tc[i]); R5.append(float(sc_r5[int(aa_p[i])]) + r_w5); K5.append(4); RI5.append(i)
        C5, R5 = np.asarray(C5, float), np.asarray(R5, float)
        dm5 = np.sqrt(np.sum((C5[:, None, :] - C5[None, :, :]) ** 2, axis=-1))
        s_re5 = 0.0
        for a in range(len(C5)):
            if K5[a] != 4:
                continue
            hv = float(h_l5[int(aa_p[RI5[a]])])
            if hv <= 0.0:
                continue
            nbrs = np.flatnonzero((dm5[a] < (R5[a] + R5)) & (np.arange(len(C5)) != a))
            s_re5 += hv * (float(R5[a]) ** 2) * _chk_solid_angle(C5[a], float(R5[a]), C5[nbrs], R5[nbrs])
        max_b5_err = max(max_b5_err, abs(s_re5 - float(raw5["native_sasa_living"][pid])) / max(1.0, abs(s_re5)))
    dec_base = [float(c["neutral"]["score_common"]) for c in grd["cases"]]
    dec_bur = [float(c["neutral"]["burial"]) for c in grd["cases"]]
    nat_base = {pid: float(ntraj[pid]["neutral"]["score_common"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_bur = {pid: float(ntraj[pid]["initial"]["terms"]["burial"]) for pid in ("1vii", "1crn", "1pgb")}

    def _recheck_arm(arm_key: str, gamma: float, sub_b: bool, sn, sd, s_tag: str):
        nonlocal max_b5_err
        sub_f = 1.0 if sub_b else 0.0
        wc = we = 0; gaps = []
        for ck, pl in grd["pairs"].items():
            is_c = "compact" in ck
            for i_n, j_f in pl:
                en = dec_base[i_n] - sub_f * dec_bur[i_n] + gamma * sd[i_n]
                ef = dec_base[j_f] - sub_f * dec_bur[j_f] + gamma * sd[j_f]
                gaps.append(ef - en)
                if en < ef:
                    if is_c: wc += 1
                    else: we += 1
        below = {"1vii": 0, "1crn": 0, "1pgb": 0}
        for idx, lab in enumerate(labels["cases"]):
            pid = lab["target"]
            if (dec_base[idx] - sub_f * dec_bur[idx] + gamma * sd[idx]) < (nat_base[pid] - sub_f * nat_bur[pid] + gamma * sn[pid]):
                below[pid] += 1
        rec_a = b5["arms"][arm_key]["static_recognition"]
        require(wc + we == rec_a["wins_total"] and wc == rec_a["wins_compact"] and we == rec_a["wins_extended"], f"{arm_key} wins mismatch")
        require(below == rec_a["decoys_below_native"], f"{arm_key} below mismatch")
        max_b5_err = max(max_b5_err, abs(fmean(gaps) - rec_a["mean_gap"]))
        for grp in ("native", "compact", "extended"):
            prs = []
            for row in raw5["breathing_rows"]:
                if row["grp"] != grp: continue
                require(row["drg_o"] > 0.0 and row["drg_c"] < 0.0, "Breathing sign violation in raw rows")
                s0 = 0.0 if s_tag == "zero" else row[f"sasa0_{s_tag}"]
                so = 0.0 if s_tag == "zero" else row[f"sasa_o_{s_tag}"]
                sc = 0.0 if s_tag == "zero" else row[f"sasa_c_{s_tag}"]
                wo = row["wo_base"] - sub_f * row["d_bur_o"] + gamma * (so - s0)
                wc_v = row["wc_base"] - sub_f * row["d_bur_c"] + gamma * (sc - s0)
                prs.append(wo - wc_v)
            max_b5_err = max(max_b5_err, abs(fmean(prs) - b5["arms"][arm_key]["breathing_tug_of_war"][grp]["mean_P_R"]))

    g_l = b2["living_water_clr"]["living"]["gamma_chem_kcal_per_A2"]
    g_f = b2["living_water_clr"]["frozen"]["gamma_chem_kcal_per_A2"]
    _recheck_arm("baseline", 0.0, False, {"1vii": 0.0, "1crn": 0.0, "1pgb": 0.0}, [0.0] * len(dec_base), "zero")
    _recheck_arm("replace_burial_living", g_l, True, raw5["native_sasa_living"], raw5["decoy_sasa_living"], "living")
    _recheck_arm("replace_burial_frozen", g_f, True, raw5["native_sasa_frozen"], raw5["decoy_sasa_frozen"], "frozen")
    _recheck_arm("additive_living_diagnostic", g_l, False, raw5["native_sasa_living"], raw5["decoy_sasa_living"], "living")

    # Verify shuffled-h perms independently
    sh_wins = []
    for prm in b5["arms"]["shuffled_h_null"]["perms"]:
        sd_s = prm["sasa_decoys"]
        w_s = sum(
            1 for pl in grd["pairs"].values() for i_n, j_f in pl
            if (dec_base[i_n] - dec_bur[i_n] + g_l * sd_s[i_n]) < (dec_base[j_f] - dec_bur[j_f] + g_l * sd_s[j_f])
        )
        require(w_s == prm["wins_total"], f"Shuffled seed {prm['seed']} wins mismatch")
        sh_wins.append(w_s)
    max_b5_err = max(max_b5_err, abs(fmean(sh_wins) / 72.0 - b5["arms"]["shuffled_h_null"]["mean_accuracy"]))
    require(max_b5_err < 1e-11, f"Block 5 discrepancy {max_b5_err}")

    tr_p = b5["arms"]["replace_burial_living"]
    tr_b = b5["arms"]["baseline"]
    a5_ok = bool(
        tr_p["static_recognition"]["wins_total"] >= 58
        and all(v == 0 for v in tr_p["static_recognition"]["decoys_below_native"].values())
        and ((tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] - tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"]) > 0.5)
        and (tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] > tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"])
        and (tr_p["static_recognition"]["accuracy"] > fmean(sh_wins) / 72.0)
    )

    # 7. Exact independent gate match against summary.json
    re_gates = {
        "gate_A1_atoms": a1_ok,
        "gate_A2_water": a2_ok,
        "gate_A3_peptide": a3_ok,
        "gate_A4_amino_acids": a4_ok,
        "gate_A5_transfer": a5_ok,
    }
    for gk, gv in re_gates.items():
        require(gv == summ["gates"][gk], f"Independent gate mismatch on {gk}: {gv} != {summ['gates'][gk]}")

    report = {
        "ok": True,
        "n_files_verified": len(expected_files),
        "bundle_sha256": src["pre_run_bundle_sha256"],
        "max_b1_err": max_b1_err,
        "max_b2_err": max_b2_err,
        "max_b3_err": max_b3_err,
        "max_b4_err": max_b4_err,
        "max_b5_err": max_b5_err,
        "gates": re_gates,
    }
    print(f"CHECK PASS: {json.dumps(report, sort_keys=True)}")
    return report


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/audits/amino-chemistry"
    verify_directory(target)
