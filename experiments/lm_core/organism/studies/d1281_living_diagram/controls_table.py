"""11.281: the fixed-lattice table's own controls (S-C1 .. S-C4) and the look at how the time step acts."""
import numpy as np

TWO_PI = 2 / np.pi


def run(cells, ctrl, tab):
    ok_all = True
    # S-C1: the scaling pairs (K = 2, T = 2/beta, dt = x/2) against their table twins (K = 1, T = 1/beta, dt = x)
    print("S-C1  a fixed lattice depends only on beta = K/T and x = K dt")
    for (b, x), c in sorted(ctrl.items()):
        t = cells[(b, x, 1)]
        same = all(f"{c[k]:.10g}" == f"{t[k]:.10g}" for k in ("u", "yT", "v"))
        ok_all &= same
        print(f"   beta {b} x {x}: control {c['u']:.10f} {c['yT']:.8f} {c['v']:.8f} | table {t['u']:.10f} {t['yT']:.8f} "
              f"{t['v']:.8f}  {'same' if same else 'DIFFER'}")
    print("   S-C1", "HOLDS" if all(True for _ in ctrl) and ok_all else "FAILS")
    # S-C2: spin waves at beta >= 5, extrapolated to x = 0
    worst = 0.0
    print("S-C2  alignment at x -> 0 against 1 - 1/(4 beta) - 1/(32 beta^2), beta >= 5")
    for b in [q for q in tab.betas if q >= 5]:
        u0, sw = tab.get("u", b, 0.0), 1 - 1 / (4 * b) - 1 / (32 * b * b)
        worst = max(worst, abs(u0 - sw))
        print(f"   beta {b:5.1f}: table {u0:.5f}  spin wave {sw:.5f}  difference {u0 - sw:+.5f}")
    c2 = worst < 0.003
    print("   S-C2", "HOLDS" if c2 else "FAILS", f"(largest {worst:.5f}, line 0.003)")
    # S-C3: two seeds at x = 0.04
    d = [abs(cells[(b, 0.04, 1)]["u"] - cells[(b, 0.04, 2)]["u"]) for b in tab.betas]
    print(f"S-C3  (first form, seeds 1 and 2 at x = 0.04) largest difference in alignment {max(d):.5f} at beta "
          f"{tab.betas[int(np.argmax(d))]}, mean {np.mean(d):.5f}", "HOLDS" if max(d) < 0.004 else "FAILS")
    band = [(b, x) for b in tab.betas if 0.7 <= b <= 1.4 for x in (0.02, 0.04, 0.08)]
    sems = {q: tab.sem[("u",) + q] for q in band}
    worst = max(sems, key=lambda q: sems[q] if sems[q] == sems[q] else 9.0)
    c3 = all(v == v and v < 0.0015 for v in sems.values())
    print(f"S-C3' standard error of the cell means, beta 0.7 to 1.4, x 0.02 to 0.08: largest {sems[worst]:.5f} at "
          f"beta {worst[0]} x {worst[1]} (seeds {tab.n[worst]}), median {np.median(list(sems.values())):.5f}",
          "HOLDS" if c3 else "FAILS")
    ysem = max(tab.sem[("yT",) + q] for q in band)
    print(f"      largest standard error of stiffness/T in that band: {ysem:.4f}")
    # S-C4: where stiffness / T crosses 2/pi at x = 0.01
    bs = np.linspace(0.8, 1.6, 1601)
    for x in (0.0, 0.01, 0.02, 0.04, 0.08):
        y = np.array([tab.get("yT", b, x) for b in bs])
        i = int(np.argmax(y >= TWO_PI))
        print(f"      stiffness/T = 2/pi at beta {bs[i]:.4f} for x = {x}")
        if x == 0.01:
            c4 = 1.05 <= bs[i] <= 1.13
    print("   S-C4", "HOLDS" if c4 else "FAILS", "(line: between 1.05 and 1.13 at x = 0.01)")
    # expectation (b): the time step as a hotter lattice, u(beta, x) ~ u(beta (1 - a x), 0); fit a per column
    print("how the time step acts: the a for which alignment(beta, x) = alignment(beta (1 - a x), 0), by beta")
    for b in (0.8, 1.1, 1.5, 2.0, 3.0, 5.0):
        row = []
        for x in (0.02, 0.04, 0.08):
            target = tab.get("u", b, x)
            qs = np.linspace(0.5 * b, b, 4001)
            us = np.array([tab.get("u", q, 0.0) for q in qs])
            q = qs[int(np.argmin(np.abs(us - target)))]
            row.append((1 - q / b) / x)
        print(f"   beta {b:4.1f}: a = " + "  ".join(f"{a:5.2f}" for a in row) + "   (x = 0.02, 0.04, 0.08)")
    print("alignment table (x -> 0, 0.01, 0.02, 0.04, 0.08) and stiffness/T at x = 0.02")
    for b in tab.betas:
        print(f"   beta {b:5.2f}: " + " ".join(f"{tab.get('u', b, x):.4f}" for x in (0.0, 0.01, 0.02, 0.04, 0.08))
              + f"   {tab.get('yT', b, 0.02):8.4f}")
    print("ALL CONTROLS", "HOLD" if (ok_all and c2 and c3 and c4) else "DO NOT ALL HOLD")
