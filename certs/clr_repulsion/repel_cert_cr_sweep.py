#!/usr/bin/env python3
"""
N-CLR-REPEL — ALIGNMENT-RESOLVED (c, r) SWEEP  (companion to repel_cert.py; that file is UNCHANGED).

WHY THIS EXISTS (2026-07-09 adversarial audit; kernel-brief CLAIM 1, kernel-verify CONFIRMED-AND-
NOVEL). `repel_cert.py` certifies repulsion from K_BKT = 2/pi ONLY at the frozen slice c = cos(Delta
phi) = 1, r* = 6.92 (`repel_cert.py:46`, `drive = lambda K: R0(K) - 2.0*K/r_star` — c is hard-coded to
1 and omitted from the docstring's claim entirely). But `Foundation/Rung0_Substrate/CLR.lean:25-31`
carries alignment `c` as a FREE variable in the bulk drift, and `CLR.lean:13` / `ERRATA_2026-07-09.md`
E11 say the flow "provably repels" from 2/pi WITHOUT that qualifier. Sweeping (c, r) shows the c=1
statement is a single slice of a THREE-regime family: a whole band of bonds (c near c*(r)) has a
STABLE fixed point sitting exactly AT 2/pi — pinned, not repelled, and with no wall required. This
script is the numeric evidence for that finding. It does NOT change repel_cert.py's verdict (the c=1,
r=6.92 slice still repels, exactly as certified there) and it does NOT certify "the mind sits at
2/pi" — c*-alignment is measure-zero absent an independent selection mechanism (see
docs/ADVERSARIAL_AUDIT_2026-07-09.md, the c=cos(Delta phi) caveat: c is dynamical, this is a
quenched-c slice picture).

PHYSICS. Bulk/Shannon CLR bond drift (the object CLR.lean:36 `clrDrift_eq_neg_grad_vonMisesPotential`
proves is -V' for V = eta*[-c*log I0 + K^2/r]):

    K-dot(K) / eta  =  c * R0(K) - 2*K/r,        R0(K) = I1(K) / I0(K)   (von Mises mean resultant)

Small-K expansion R0(K) ~ K/2 gives K-dot(K) ~ K*(c/2 - 2/r) near the origin, so the ORIGIN's own
stability already splits the (c, r) plane in two:

  * c <= 4/r   : origin is stable, R0's concave saturation (R0 -> 1) never catches the line 2K/r
                  again once it falls behind at K=0+ -> NO positive fixed point -> COLLAPSE (K -> 0).
  * c >  4/r   : origin is UNSTABLE and R0 saturates while 2K/r diverges -> exactly ONE positive
                  crossing, from above to below -> a single STABLE well K*(c, r).

`4/r` is therefore the SCHA-EXISTENCE boundary: the self-consistent-harmonic-approximation prefactor
condition is `(r/2)*c > 2  <=>  c > 4/r`, matching the UNCONDITIONAL uniqueness theorem's hypothesis
`hc : 2 < c` at `Foundation/Rung0_Substrate/BesselTuran.lean:349`
(`scha_fixed_point_existsUnique_uncond`) once that node's `c` is read as the prefactor `(r/2)*c_align`
— confirmed by direct read of BesselTuran.lean:349 this session (read-only; no .lean file touched or
edited by this script or session).

Where the well sits relative to K_BKT is decided by comparing `c` to the EXACT alignment at which the
fixed point sits AT K_BKT: `K-dot(K_BKT) = 0` requires `c*R0(K_BKT) = 2*K_BKT/r`, i.e.

    c*(r) = 2 * K_BKT / (r * R0(K_BKT))                      (analytic, closed form)

giving the three regimes swept below:

    COLLAPSE            :  c <= c_scha(r) = 4/r        — no positive fixed point, K decays to 0
    PINNED-BELOW-2PI     :  c_scha(r) < c < c_star(r)    — stable fixed point strictly BELOW K_BKT
    REPELLED-TO-WELL      :  c >= c_star(r)                — stable fixed point strictly ABOVE K_BKT
                                                              (c == c_star(r): fixed point AT K_BKT)

Run:  python3 repel_cert_cr_sweep.py            (default: full sweep + verification, ~seconds)
      python3 repel_cert_cr_sweep.py --fresh    (ignore any existing checkpoint, recompute all cells)

Writes repel_cert_cr_sweep_results.json next to itself, cell-by-cell as each (c, r) pair is computed
(checkpoint/resume-safe — a killed run can be re-launched and will skip already-written cells). Pure
numpy + scipy.special/scipy.optimize; deterministic (closed-form + bracketed root-finding only, no
sampling, no seed dependence, no PYTHONHASHSEED sensitivity — nothing here hashes). EXITS 0 iff every
verification check below PASSES. NOT wired into ci/ (standalone, run manually).
"""
import argparse
import json
import os
import sys

import numpy as np
from scipy.special import iv
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "repel_cert_cr_sweep_results.json")

# ---- canon constants (verify against disk before trusting; grep any cert for 0.7/0.2975 == stale) ----
K_BKT = 2.0 / np.pi                 # 0.6366197723675814 (STATE.md / AGENT.md canon)
TAU_PLM_CANON = 0.30320246          # canon R0(K_BKT) == tau* (spectral.rs:38; NOT 0.2975, NOT 0.7)

R_VALUES = [4.0, 6.92, 10.0]                                   # required sweep grid
C_VALUES = [round(0.30 + 0.005 * i, 3) for i in range(141)]    # [0.30, 1.00] step 0.005, 141 points


def R0(K):
    """von Mises mean resultant length I1(K)/I0(K)."""
    return iv(1, K) / iv(0, K)


def drift(K, c, r):
    """clrDrift(K) / eta = c*R0(K) - 2K/r  (CLR.lean:30-31, c held free)."""
    return c * R0(K) - 2.0 * K / r


def dslope(K, c, r, h=1e-6):
    """d(drift)/dK by central difference (stability: slope<0 at a fixed point => stable well)."""
    return (drift(K + h, c, r) - drift(K - h, c, r)) / (2 * h)


def c_scha_boundary(r):
    """SCHA-existence boundary: (r/2)*c > 2  <=>  c > 4/r (BesselTuran.lean:349, hc : 2 < c)."""
    return 4.0 / r


def c_star(r, r0_bkt):
    """Alignment at which the fixed point sits exactly at K_BKT (analytic, closed form)."""
    return 2.0 * K_BKT / (r * r0_bkt)


def find_positive_fixed_point(c, r, k_max=60.0, n_scan=6000):
    """Scan (0, k_max] for a stable (+ -> -) crossing of drift(K); refine with brentq.
    Returns None if none exists in range (COLLAPSE regime, or the well lies outside k_max —
    k_max=60 comfortably exceeds every well reachable at c<=1, r<=10: drift(K)<0 once
    K > r/2 (R0<=1), so wells are bounded above by r/2 <= 5)."""
    Ks = np.linspace(k_max / n_scan, k_max, n_scan)
    vals = c * R0(Ks) - 2.0 * Ks / r
    sign = np.sign(vals)
    cross = np.where(np.diff(sign) < 0)[0]      # + -> - only: the stable crossing
    if cross.size == 0:
        return None
    i = int(cross[0])
    lo, hi = float(Ks[i]), float(Ks[i + 1])
    flo, fhi = drift(lo, c, r), drift(hi, c, r)
    if flo * fhi > 0:
        return None          # scan-resolution guard; not expected to fire at n_scan=6000
    return float(brentq(lambda K: drift(K, c, r), lo, hi, xtol=1e-13, rtol=1e-14))


def classify(c, r, r0_bkt):
    cs = c_scha_boundary(r)
    cst = c_star(r, r0_bkt)
    kfix = find_positive_fixed_point(c, r)
    if kfix is None:
        regime = "COLLAPSE"
        slope = None
    else:
        slope = dslope(kfix, c, r)
        regime = "PINNED-BELOW-2PI" if kfix < K_BKT else "REPELLED-TO-WELL"
    return {
        "c": float(c),
        "r": float(r),
        "c_scha_boundary": float(cs),
        "c_star": float(cst),
        "prefactor_r_over_2_times_c": float((r / 2.0) * c),
        "scha_exists": bool((r / 2.0) * c > 2.0),
        "K_fixed": kfix,
        "stability_slope": slope,
        "stable": bool(slope is not None and slope < 0),
        "regime": regime,
        "drift_at_K_BKT": float(drift(K_BKT, c, r)),
        "slope_at_K_BKT": float(dslope(K_BKT, c, r)),
    }


def run_sweep(fresh: bool):
    r0_bkt = float(R0(K_BKT))

    checkpoint = {}
    if not fresh and os.path.exists(OUT_PATH):
        try:
            with open(OUT_PATH) as f:
                prior = json.load(f)
            if prior.get("K_BKT") == K_BKT and prior.get("R0_K_BKT") == r0_bkt:
                checkpoint = prior.get("results", {})
                print(f"[resume] loaded checkpoint with {sum(len(v) for v in checkpoint.values())} "
                      f"prior cells from {OUT_PATH}")
        except Exception as e:
            print(f"[resume] could not load existing checkpoint ({e}); starting fresh")
            checkpoint = {}

    out = {
        "K_BKT": K_BKT,
        "R0_K_BKT": r0_bkt,
        "tau_PLM_canon_check": abs(r0_bkt - TAU_PLM_CANON) < 1e-7,
        "c_values": C_VALUES,
        "r_values": R_VALUES,
        "results": checkpoint,
    }

    for r in R_VALUES:
        key = f"r={r}"
        cells = checkpoint.get(key, [])
        done_c = {round(cell["c"], 6) for cell in cells}
        for c in C_VALUES:
            if round(c, 6) in done_c:
                continue
            cells.append(classify(c, r, r0_bkt))
            out["results"][key] = cells
            with open(OUT_PATH, "w") as f:
                json.dump(out, f, indent=2)
        out["results"][key] = cells

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    return out, r0_bkt


def print_summary_table(out):
    print(f"\nR0(K_BKT) = {out['R0_K_BKT']:.8f}   (canon check tau_PLM==0.30320246: "
          f"{out['tau_PLM_canon_check']})")
    print(f"K_BKT     = {out['K_BKT']:.16f}\n")
    for r in R_VALUES:
        key = f"r={r}"
        cells = sorted(out["results"][key], key=lambda x: x["c"])
        cs = cells[0]["c_scha_boundary"]
        cst = cells[0]["c_star"]
        print(f"--- r = {r} ---   c_scha_boundary(r) = 4/r = {cs:.6f}   "
              f"c_star(r) = {cst:.6f}"
              + ("  (OUTSIDE sweep range [0.30,1.00])" if cst > 1.0 or cst < 0.30 else ""))
        print(f"{'c':>7} | {'regime':>18} | {'K_fixed':>10} | {'stable':>6} | "
              f"{'drift@K_BKT':>12} | {'slope@K_BKT':>12}")
        counts = {}
        for cell in cells:
            counts[cell["regime"]] = counts.get(cell["regime"], 0) + 1
            if round(cell["c"] * 200) % 10 == 0:   # print every ~0.05
                kf = f"{cell['K_fixed']:.4f}" if cell["K_fixed"] is not None else "   --"
                st = "yes" if cell["stable"] else ("--" if cell["K_fixed"] is None else "NO")
                print(f"{cell['c']:7.3f} | {cell['regime']:>18} | {kf:>10} | {st:>6} | "
                      f"{cell['drift_at_K_BKT']:12.6f} | {cell['slope_at_K_BKT']:12.6f}")
        print(f"  regime counts over {len(cells)} c-values: {counts}\n")


def verify(out, r0_bkt):
    """Both-way reachability + closed-form cross-checks, in the repel_cert.py fails[] style."""
    fails = []

    # 1. canon constant.
    if not out["tau_PLM_canon_check"]:
        fails.append(f"R0(K_BKT)={r0_bkt} != canon 0.30320246")

    # 2. repel_cert.py's own certified slice (c=1, r*=6.92) must reproduce IDENTICALLY here.
    r_star, c_ref = 6.92, 1.0
    drift_ref = drift(K_BKT, c_ref, r_star)
    slope_ref = dslope(K_BKT, c_ref, r_star)
    if abs(drift_ref - 0.119208) > 2e-5:
        fails.append(f"c=1,r=6.92 drift@K_BKT={drift_ref} != repel_cert.py's +0.119208")
    if abs(slope_ref - 0.142782) > 2e-4:
        fails.append(f"c=1,r=6.92 slope@K_BKT={slope_ref} != repel_cert.py's +0.142782")
    if not slope_ref > 0:
        fails.append("c=1 slice no longer repels at K_BKT -- contradicts repel_cert.py")

    for r in R_VALUES:
        cs = c_scha_boundary(r)
        cst = c_star(r, r0_bkt)

        # 3. SCHA boundary identity: prefactor at c=c_scha(r) is exactly 2.
        prefactor = (r / 2.0) * cs
        if abs(prefactor - 2.0) > 1e-9:
            fails.append(f"r={r}: (r/2)*c_scha={prefactor} != 2.0")

        # 4. BOTH-WAY reachability of collapse vs a positive fixed point across the boundary,
        #    tested OFF the coarse grid so the check does not depend on step size.
        eps = 1e-4
        below = classify(cs - eps, r, r0_bkt)
        above = classify(cs + eps, r, r0_bkt)
        if below["regime"] != "COLLAPSE":
            fails.append(f"r={r}: c=c_scha-eps={cs-eps:.6f} did not COLLAPSE "
                          f"(got {below['regime']}) -- negative token unreachable")
        if above["regime"] == "COLLAPSE":
            fails.append(f"r={r}: c=c_scha+eps={cs+eps:.6f} still COLLAPSE "
                          f"-- positive token unreachable")

        # 5. c_star closed form: the fixed point AT c=c_star(r) must sit at K_BKT (if in [0,1]).
        if 0.0 < cst <= 1.0:
            at_star = classify(cst, r, r0_bkt)
            if at_star["K_fixed"] is None or abs(at_star["K_fixed"] - K_BKT) > 1e-6:
                fails.append(f"r={r}: c=c_star={cst:.6f} fixed point "
                              f"{at_star['K_fixed']} != K_BKT={K_BKT:.6f}")

            # 6. BOTH-WAY reachability of pinned-below vs repelled-to-well across c_star.
            pin = classify(cst - eps, r, r0_bkt)
            rep = classify(cst + eps, r, r0_bkt)
            if pin["regime"] != "PINNED-BELOW-2PI":
                fails.append(f"r={r}: c=c_star-eps did not PIN-BELOW (got {pin['regime']})")
            if rep["regime"] != "REPELLED-TO-WELL":
                fails.append(f"r={r}: c=c_star+eps did not REPEL-TO-WELL (got {rep['regime']})")

        # 7. every found fixed point in the sweep grid must be stable (slope<0).
        for cell in out["results"][f"r={r}"]:
            if cell["K_fixed"] is not None and not cell["stable"]:
                fails.append(f"r={r}, c={cell['c']}: fixed point K={cell['K_fixed']} UNSTABLE "
                              f"(slope={cell['stability_slope']}) -- should not occur (+->- crossing)")

    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", action="store_true", help="ignore any existing checkpoint")
    args = ap.parse_args()

    out, r0_bkt = run_sweep(fresh=args.fresh)
    print_summary_table(out)

    fails = verify(out, r0_bkt)
    if fails:
        print("CERT FAILED:", *fails, sep="\n  ")
        sys.exit(1)

    print("VERDICT: PASS.")
    print("Three-regime structure confirmed at every r in", R_VALUES, ":")
    print("  COLLAPSE (c<=4/r) <-> PINNED-BELOW-2PI (4/r<c<c*(r)) <-> REPELLED-TO-WELL (c>=c*(r)).")
    print("repel_cert.py's c=1, r*=6.92 slice reproduced exactly (drift@K_BKT=+0.119208,")
    print("slope@K_BKT=+0.142782) -- still repels. But c*(6.92)=%.6f is a STABLE fixed point AT"
          % c_star(6.92, r0_bkt))
    print("K_BKT with NO wall required: repel_cert.py's 'provably repels' (and CLR.lean:13 / ERRATA")
    print("E11) is a c=1-slice statement, not a flow-wide one. See docs/ADVERSARIAL_AUDIT_2026-07-09.md.")


if __name__ == "__main__":
    main()
