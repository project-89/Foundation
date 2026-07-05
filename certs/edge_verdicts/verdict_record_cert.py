#!/usr/bin/env python3
"""EDGE-VERDICTS RECORD CERT — a drift-guard on the FROZEN verdict fields of the committed
results JSONs.  Canon (the docs) can no longer drift from the measured record: this cert reads
the committed JSONs and asserts the load-bearing verdict fields match the canon record exactly.

Cheap (<5s): pure JSON reads + field asserts, no compute.  Every asserted field is a FROZEN
token or number that a doc sentence quotes; if a rerun (or a hand-edit) changes it, this fails.

FROZEN RECORDS (file -> canon):
  (1) experiments/ep_kuramoto/edge_memory_results.json          [v1, EMPIRICAL]
        verdict.VERDICT starts "NULL"  ·  lattice.n_power_marginal_beta == 0
        (v1's NULL — later demonstrated an ESTIMATOR-BIAS artifact; frozen as the pre-debias record.)
  (2) experiments/ep_kuramoto/edge_memory_v2_results.json       [v2, EMPIRICAL — the CONFIRMED layer]
        memory_verdict.MEMORY_VERDICT starts "CONFIRMED"
        per-beta labels: 0.20-0.80 BULK · 1.00 MARGINAL-UNRESOLVED · 1.12/1.30/1.60(/2.00/3.00) POWER-MARGINAL
        n_power_marginal_beta == 5 · low_beta_is_bulk == True
        jump_verdict.JUMP_VERDICT == "JUMP-ELSEWHERE" · beta_star_per_L (32/48/64/96) · g_cross · beta_c_inf
        (docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md: MEMORY CONFIRMED [EMPIRICAL], JUMP-ELSEWHERE frozen,
         per-L NK observation beta*(L) -> 1.08-1.12 recorded as SUGGESTED — pinned as the raw numbers.)
  (3) experiments/ep_vehicle/bridge_test_results.json           [EMPIRICAL]
        per_seed[*].reverse_vs_explicit_transport_cos == 1.0 (reverse costate == explicit transport).
  (4) experiments/ep_vehicle/basin_credit_results_full.json     [EMPIRICAL]
        verdict.verdict_token == "NULL"  ·  verdict.verdict starts "NULL-noresurrect".
  (5) experiments/ep_vehicle/ep_vehicle_results_verdict.json    [EMPIRICAL]
        verdict.branch == "4_EP_UNDERPERFORMS" (branch 4) · gate_v_pass == True.

HONEST LABELS: these are MEASURED verdicts (EMPIRICAL tier).  This cert enforces the RECORD, it does
NOT promote a tier — a NULL stays a NULL, a SUGGESTED observation stays SUGGESTED.  The values here
are the exact committed cells; the cert is the machine guard that the prose can never round them up.
"""
import json
import math
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", ".."))   # foundation/

ok = True
rows = []


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    rows.append(("OK" if cond else "FAIL", name, detail))
    return bool(cond)


def load(rel):
    with open(os.path.join(_ROOT, rel)) as f:
        return json.load(f)


def approx(a, b, tol):
    return (a is not None) and math.isfinite(a) and abs(a - b) <= tol


print("=" * 88)
print("EDGE-VERDICTS RECORD CERT — frozen verdict fields of the committed JSONs (drift-guard)")
print("=" * 88)

# ============================================================================
# (1) v1 edge_memory_results.json — NULL, n_power=0
# ============================================================================
v1 = load("experiments/ep_kuramoto/edge_memory_results.json")
v1v = v1["verdict"]
check("(1) v1 VERDICT starts 'NULL'", str(v1v.get("VERDICT", "")).startswith("NULL"),
      f"VERDICT={v1v.get('VERDICT')!r}")
check("(1) v1 lattice.n_power_marginal_beta == 0",
      v1v["lattice"].get("n_power_marginal_beta") == 0,
      f"n_power_marginal_beta={v1v['lattice'].get('n_power_marginal_beta')}")

# ============================================================================
# (2) v2 edge_memory_v2_results.json — CONFIRMED + per-beta labels + JUMP-ELSEWHERE + beta_star_per_L
# ============================================================================
v2 = load("experiments/ep_kuramoto/edge_memory_v2_results.json")
mv = v2["memory_verdict"]
check("(2) v2 MEMORY_VERDICT starts 'CONFIRMED'",
      str(mv.get("MEMORY_VERDICT", "")).startswith("CONFIRMED"),
      f"MEMORY_VERDICT={mv.get('MEMORY_VERDICT')!r}")

latt = mv["lattice"]
labels = {round(a["beta"], 5): a["label"] for a in latt["per_beta"]}
EXPECT_LABELS = {
    0.20: "BULK", 0.35: "BULK", 0.50: "BULK", 0.63662: "BULK", 0.80: "BULK",
    1.00: "MARGINAL-UNRESOLVED",
    1.12: "POWER-MARGINAL", 1.30: "POWER-MARGINAL", 1.60: "POWER-MARGINAL",
    2.00: "POWER-MARGINAL", 3.00: "POWER-MARGINAL",
}
for beta, lab in EXPECT_LABELS.items():
    got = labels.get(round(beta, 5))
    check(f"(2) v2 per-beta label beta={beta:.5g} == {lab}", got == lab, f"got={got!r}")
check("(2) v2 lattice.n_power_marginal_beta == 5", latt.get("n_power_marginal_beta") == 5,
      f"n_power_marginal_beta={latt.get('n_power_marginal_beta')}")
check("(2) v2 lattice.low_beta_is_bulk == True", latt.get("low_beta_is_bulk") is True,
      f"low_beta_is_bulk={latt.get('low_beta_is_bulk')}")

jv = v2["jump_verdict"]
check("(2) v2 JUMP_VERDICT == 'JUMP-ELSEWHERE'", jv.get("JUMP_VERDICT") == "JUMP-ELSEWHERE",
      f"JUMP_VERDICT={jv.get('JUMP_VERDICT')!r}")
EXPECT_BETA_STAR = {"32": 1.08014, "48": 1.09801, "64": 1.11745, "96": 1.20925}
bstar = jv.get("beta_star_per_L", {})
for L, want in EXPECT_BETA_STAR.items():
    got = bstar.get(L)
    check(f"(2) v2 beta_star_per_L[{L}] ~ {want}", approx(got, want, 1e-3),
          f"got={got}")
check("(2) v2 g_cross_largest_pair ~ 0.2399", approx(jv.get("g_cross_largest_pair"), 0.23991, 1e-3),
      f"g_cross={jv.get('g_cross_largest_pair')}")
check("(2) v2 beta_c_inf ~ 1.5625", approx(jv.get("beta_c_inf"), 1.56253, 1e-3),
      f"beta_c_inf={jv.get('beta_c_inf')}")

# ============================================================================
# (3) bridge_test_results.json — reverse == explicit transport, cos = 1.0 (all seeds)
# ============================================================================
br = load("experiments/ep_vehicle/bridge_test_results.json")
for seed, cell in br["per_seed"].items():
    cos = cell.get("reverse_vs_explicit_transport_cos")
    check(f"(3) bridge seed{seed} reverse_vs_explicit_transport_cos == 1.0",
          approx(cos, 1.0, 1e-6), f"cos={cos}")

# ============================================================================
# (4) basin_credit_results_full.json — NULL-noresurrect
# ============================================================================
bc = load("experiments/ep_vehicle/basin_credit_results_full.json")
bcv = bc["verdict"]
check("(4) basin_credit verdict_token == 'NULL'", bcv.get("verdict_token") == "NULL",
      f"verdict_token={bcv.get('verdict_token')!r}")
check("(4) basin_credit verdict starts 'NULL-noresurrect'",
      str(bcv.get("verdict", "")).startswith("NULL-noresurrect"),
      f"verdict={bcv.get('verdict')!r}")

# ============================================================================
# (5) ep_vehicle_results_verdict.json — branch 4 (EP underperforms)
# ============================================================================
ev = load("experiments/ep_vehicle/ep_vehicle_results_verdict.json")
evv = ev["verdict"]
check("(5) ep_vehicle verdict.branch == '4_EP_UNDERPERFORMS'",
      evv.get("branch") == "4_EP_UNDERPERFORMS", f"branch={evv.get('branch')!r}")
check("(5) ep_vehicle verdict.gate_v_pass == True", evv.get("gate_v_pass") is True,
      f"gate_v_pass={evv.get('gate_v_pass')}")

# ============================================================================
print()
for v, name, detail in rows:
    print(f"  [{v:4s}] {name}" + (f"  ::  {detail}" if detail else ""))
print()
if ok:
    print("PASS: the committed edge-arc verdict records match canon — v1 NULL (n_power=0), v2 MEMORY")
    print("CONFIRMED with its per-beta power-marginal plateau + JUMP-ELSEWHERE(beta_star_per_L), bridge")
    print("reverse==transport cos=1.0, basin NULL-noresurrect, ep_vehicle branch 4. Prose cannot drift")
    print("from the measured cells. [EMPIRICAL, cert-enforced]")
    sys.exit(0)
else:
    print("CERT FAILED — a committed verdict field no longer matches canon. See FAIL rows above.")
    sys.exit(1)
