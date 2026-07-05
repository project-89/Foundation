#!/usr/bin/env python3
"""EDGE-MEMORY INSTRUMENT CERT — the G2 bidirectional calibration battery, machine-pinned.

This is the CERT face of the Edge-Memory V2 measured layer (EMPIRICAL tier, cert-enforced).
It re-runs the FROZEN G2 battery of the v2 rig (experiments/ep_kuramoto/edge_memory_v2.py) — the
same instrument that hard-gated the committed v2 verdict (docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md,
MEMORY CONFIRMED) — as a fast, deterministic standalone regression test.  The battery is DESIGNED to
lie in both directions, so the cert asserts the instrument is calibrated BOTH ways plus pins the v1
false-negative permanently:

  (a) POWER + exponent recovery : the UNBIASED /(N-t) estimator certifies ground-truth power laws at
      alpha in {0.04, 0.10, 0.25} (brackets the QLRO band eta/2 = 1/(4 pi beta), incl the hard shallow
      alpha=0.04) AND recovers the exponent within tol = CAL_ALPHA_TOL + CAL_ALPHA_RELTOL*alpha_true.
  (b) REJECT decoys            : exponential + stretched-exp + log-corrected phase decoys must NOT
      certify POWER (the false-positive guard — a marginal non-power-law must not read as scale-free).
  (c) SPIN-GLASS control clean : a short REAL generic-W (frustrated / spin-glass) Langevin run must
      NOT certify POWER (an ordinary point stays ordinary).
  (d) v1 FALSE-NEGATIVE pinned : the OLD biased (1-t/N) estimator FAILS the shallowest power law
      (alpha=0.04) — its LOG-LAG decade-drift exceeds ALPHA_DRIFT_MAX (0.25) and it does NOT certify
      POWER.  This is the estimator bias that manufactured v1's NULL, frozen as a regression test so
      the debias can never be silently reverted.

REUSE (not fork): every physics/estimator/fitter function is IMPORTED from edge_memory_v2 — the cert
exercises the exact frozen pipeline (synth_phase_acf -> phase_two_time_acf_unbiased/biased ->
fit_memory, and run_generic for the spin-glass leg).  Deterministic: all synths use the battery's
frozen seeds; the spin-glass run uses seed=101.  Runtime ~10s.

HONEST LABELS: the battery is a CALIBRATION of the INSTRUMENT (EMPIRICAL), not a claim about the
physics grid — the memory verdict itself is pinned separately by verdict_record_cert.py.  alpha=eta/2
is the spin-wave QLRO decay exponent; K_BKT=2/pi is imported only as the program constant, unused here.
"""
import math
import os
import sys

# --- reuse the frozen v2 rig (fast import; no module-level heavy compute) ---
_HERE = os.path.dirname(os.path.abspath(__file__))
_RIG_DIR = os.path.abspath(os.path.join(_HERE, "..", "..", "experiments", "ep_kuramoto"))
sys.path.insert(0, _RIG_DIR)
import edge_memory_v2 as R  # noqa: E402

ok = True
rows = []


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    rows.append(("OK" if cond else "FAIL", name, detail))
    return bool(cond)


print("=" * 88)
print("EDGE-MEMORY INSTRUMENT CERT — G2 bidirectional calibration battery (v2 rig, frozen)")
print("=" * 88)

# ============================================================================
# Run the frozen battery once (this IS the (a)/(b)/(c) instrument, verbose off).
# ============================================================================
passed, rep = R.calibration_battery(verbose=False)
sample_dt = R.SAMPLE_EVERY * R.DT

# --- (a) UNBIASED certifies POWER + recovers exponent at the mandated alphas ---
NEEDED_ALPHAS = [0.04, 0.10, 0.25]
by_alpha = {round(p["alpha_true"], 5): p for p in rep["power_pass"]}
for al in NEEDED_ALPHAS:
    p = by_alpha.get(round(al, 5))
    if p is None:
        check(f"(a) alpha={al:.2f} present in battery", False, "MISSING from CAL_ALPHAS")
        continue
    tol = R.CAL_ALPHA_TOL + R.CAL_ALPHA_RELTOL * al
    a_fit = p.get("alpha_fit")
    rec = (a_fit is not None) and math.isfinite(a_fit) and abs(a_fit - al) <= tol
    is_power = p["unbiased_token"] == "POWER"
    check(f"(a) unbiased certifies POWER at alpha={al:.2f}", is_power,
          f"token={p['unbiased_token']}")
    check(f"(a) unbiased recovers exponent alpha={al:.2f} (|fit-true|<= {tol:.3f})", rec,
          f"fit={a_fit:.4f} true={al:.2f}" if a_fit is not None else "fit=None")

check("(a) battery power-pass leg overall", rep["power_pass_ok"])

# --- (b) REJECT the exp / stretched-exp / log-corrected decoys (false-positive guard) ---
by_kind = {r["kind"]: r for r in rep["reject"]}
for kind in ("exp", "stretched", "logcorr"):
    r = by_kind.get(kind)
    if r is None:
        check(f"(b) decoy {kind} present", False, "MISSING")
        continue
    check(f"(b) decoy {kind} NOT certified POWER", r["unbiased_token"] != "POWER",
          f"token={r['unbiased_token']}")
check("(b) battery reject leg overall (all 4 decoys)", rep["reject_ok"])

# --- (c) spin-glass (generic-W) control stays clean ---
sg = rep["spinglass"]
check("(c) spin-glass control NOT certified POWER", sg["token"] != "POWER",
      f"token={sg['token']} r_mean={sg['r_mean']:.3f}")
check("(c) battery spin-glass leg overall", rep["spinglass_ok"])

check("battery passed as a whole (verdict WOULD proceed)", passed)

# ============================================================================
# (d) v1 FALSE-NEGATIVE pinned — the OLD biased estimator FAILS alpha=0.04.
#     Re-synth the shallowest power law with the battery's OWN frozen seed
#     (seed = 1000 + int(alpha*1000)), fit the BIASED ACF, and assert the
#     LOG-LAG decade-drift blows past ALPHA_DRIFT_MAX and it does NOT read POWER.
# ============================================================================
AL04 = 0.04
seed04 = 1000 + int(AL04 * 1000)
_Cu, Cb = R.synth_phase_acf("power", alpha=AL04, seed=seed04)
fb = R.fit_memory(Cb, sample_dt)
drift_b = fb.get("alpha_drift", float("nan"))
check("(d) BIASED estimator decade-drift > ALPHA_DRIFT_MAX at alpha=0.04",
      math.isfinite(drift_b) and drift_b > R.ALPHA_DRIFT_MAX,
      f"biased drift={drift_b:.3f} > {R.ALPHA_DRIFT_MAX} (unbiased debias is load-bearing)")
check("(d) BIASED estimator does NOT certify POWER at alpha=0.04 (v1 false-negative)",
      fb["token"] != "POWER", f"biased token={fb['token']}")

# ============================================================================
print()
for v, name, detail in rows:
    print(f"  [{v:4s}] {name}" + (f"  ::  {detail}" if detail else ""))
print()
if ok:
    print("PASS: the G2 instrument is calibrated BOTH ways (POWER incl alpha=0.04 recovered; exp/")
    print("stretched/logcorr + spin-glass rejected) AND the v1 biased-estimator false-negative is")
    print("pinned (drift > 0.25 at alpha=0.04). The debias that turned v1's NULL into v2's CONFIRMED")
    print("cannot be silently reverted. [EMPIRICAL, cert-enforced]")
    sys.exit(0)
else:
    print("CERT FAILED — the instrument is no longer calibrated as frozen. See FAIL rows above.")
    sys.exit(1)
