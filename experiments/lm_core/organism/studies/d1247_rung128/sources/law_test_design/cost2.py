import numpy as np
ns = {}; exec(open("cost.py").read().split("rows = [")[0], ns); run_h = ns["run_h"]
def table(title, rows):
    tot = 0; print(f"\n{title}\n| item | role | runs | h/run | worker-h |\n|---|---|---|---|---|")
    for name, role, d, P, cp, nl, n in rows:
        h = run_h(d, P, cp, nl) if d else P; tot += h * n
        print(f"| {name} | {role} | {n} | {h:.1f} | {h*n:.0f} |")
    print(f"| TOTAL | | | | {tot:.0f} (about {tot/8:.0f} h on 8 lanes) |")
    return tot
rec = [
 ("lever, 32 back to 512; cp 24,48,72,96,160,256,384 (full)", "lever test + law rung 32", 32, 512, 7, True, 8),
 ("as built, 32 back to 256; cp 24,48,72,96,160 (full)", "lever LEARN comparator; fallback rung", 32, 256, 5, True, 8),
 ("lever, 64 back to 160; cp 48,72,108 (full)", "lever other depth + law rung 64", 64, 160, 3, True, 8),
 ("as built, 64 back to 160; cp 48,72,108 (full)", "paired comparator; fallback rung", 64, 160, 3, True, 8),
 ("lever, 16 back to 128; cp 24,48,72,96 (normal only)", "law rung 16", 16, 128, 4, False, 8),
 ("as built, 16 back to 128; cp 24,48,72,96 (normal only)", "fallback rung 16", 16, 128, 4, False, 8),
 ("lever, V16-perm world, 16 back to 128 (normal only)", "THE CONTROL (vocabulary)", 16, 128, 4, False, 8),
 ("K = 32 world, lever, 4 fresh seeds", "lever guard (PG lines)", None, 3.1, 0, True, 4),
 ("the Gate, lever, seeds 101-104", "lever guard", None, 0.1, 0, True, 4),
 ("C96d: 96 back to P_c~128; cp ~64, ~96 (normal only)", "law: dev confirmation (F seeds)", 96, 128, 2, False, 8),
 ("C96f: 96 back to P_c~128; cp ~64, ~96 (normal only)", "law: fresh confirmation (C seeds)", 96, 128, 2, False, 8),
]
t1 = table("RECOMMENDED", rec)
lever_only = sum(run_h(d, P, cp, nl) * n for name, role, d, P, cp, nl, n in rec[:4]) + 4*3.1 + 0.4
print("of which the lever confirmation as shaped here (first four rows + guards):", round(lever_only))
mn = [r for r in rec if not r[0].startswith("as built, 16")]
mn = [r for r in mn if not r[0].startswith("as built, 64")]
mn = [(r[0], r[1], r[2], r[3], r[4], r[5], 4) if r[0].startswith("C96d") else r for r in mn]
t2 = table("MINIMUM (no as-built 64 or 16 comparators: C64f as unpaired 64-back reference; dev confirmation on 4 F seeds)", mn)
print("\nlaw-only marginal cost (16-back rung, control, C96d, C96f):",
      round(sum(run_h(d, P, cp, nl) * n for name, role, d, P, cp, nl, n in rec if role.startswith(("law", "THE")))))
print("cycle 'exact' multiplier if the arm adopts it: x1.25-1.30 (DESIGN 11.235 line ~27315)")
