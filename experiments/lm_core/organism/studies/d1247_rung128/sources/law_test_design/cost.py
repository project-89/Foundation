"""Worker scratch: cost model from the saved run logs (timing.py output; 8-lane load). Linear in depth D."""
import numpy as np
D = np.array([16, 24, 32, 64.])
train = np.array([45.7, 56.0, 78.2, 162.4])      # s per presentation-per-combination (P); D32 = mean of ladder 77.0, lever 79.4
full = np.array([1310, 1940, 2668, 5705.])       # s per checkpoint, three passes (normal, shuffled, frozen)
cert = np.array([435, 640, 745, 1900.])          # s, read certificate at the end
fit = lambda y: np.polyfit(D, y, 1)
ft, ff, fc = fit(train), fit(full), fit(cert)
print("train s/P = %.2f D + %.1f; full eval s = %.1f D + %.0f; cert s = %.1f D + %.0f" % (ft[0], ft[1], ff[0], ff[1], fc[0], fc[1]))
for d in (16, 32, 48, 64, 96):
    print(f"  D{d}: train {np.polyval(ft, d):.0f} s/P, full eval {np.polyval(ff, d):.0f} s, normal-only eval ~{np.polyval(ff, d)/3:.0f} s, cert {np.polyval(fc, d):.0f} s")
def run_h(d, P_end, n_cp, nulls_at_cp=True, cert_on=True):
    ev = np.polyval(ff, d)
    s = P_end * np.polyval(ft, d) + n_cp * (ev if nulls_at_cp else ev / 3) + ev + (np.polyval(fc, d) if cert_on else 0)
    return s / 3600
print("\nchecks against measured totals: D32 P256 4 cp", round(run_h(32, 256, 4), 2), "(measured 8.7-9.6);",
      "D64 P120 2 cp", round(run_h(64, 120, 2), 2), "(measured 10.4-11.4);", "D32 P512 6 cp", round(run_h(32, 512, 6), 2),
      "(measured 16.4-18.4)")
rows = [
 ("lever 32 back to 512 (lever test; law rung 32)", 32, 512, 7, True, 8),
 ("as built 32 back to 256 (lever's LEARN comparator)", 32, 256, 5, False, 8),
 ("lever 64 back to 160 (lever's other depth; law rung 64)", 64, 160, 3, False, 8),
 ("as built 64 back to 160 (paired comparator; fallback law rung)", 64, 160, 3, False, 8),
 ("lever 16 back to 128 (law rung 16)", 16, 128, 4, False, 8),
 ("as built 16 back to 128 (fallback law rung 16)", 16, 128, 4, False, 8),
 ("control: V16-perm 16 back to 128, lever (vocabulary control)", 16, 128, 4, False, 8),
 ("C96d: 96 back to 128, fit seeds (dev confirmation)", 96, 128, 2, False, 8),
 ("C96f: 96 back to 128, new fresh seeds (fresh confirmation)", 96, 128, 2, False, 8),
]
tot = 0
print("\n| item | runs | hours per run | worker-hours |")
for name, d, P, cp, nl, n in rows:
    h = run_h(d, P, cp, nl); tot += h * n
    print(f"| {name} | {n} | {h:.1f} | {h*n:.0f} |")
k32 = 4 * 3.1; gate = 0.4
print(f"| K = 32 world, lever, 4 fresh seeds (PG lines) | 4 | 3.1 | {k32:.0f} |")
print(f"| the Gate, lever, seeds 101-104 | 4 | 0.1 | {gate:.1f} |")
tot += k32 + gate
print("TOTAL worker-hours", round(tot), "; wall on 8 lanes ~", round(tot / 8), "h")
# with full evals at every checkpoint (no change to the eval protocol)
tot2 = sum(run_h(d, P, cp, True) * n for _, d, P, cp, nl, n in rows) + k32 + gate
print("TOTAL with nulls at every checkpoint (protocol unchanged):", round(tot2), "; wall ~", round(tot2 / 8), "h")
