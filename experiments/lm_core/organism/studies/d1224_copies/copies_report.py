"""11.224: the report and the judgment of C1-C6, from the table copies_count.py wrote.
usage: python3 copies_report.py COUNT_JSON ONSETS_NPZ      (the second file is the link table's, for the identity control)"""
import json
import sys

import numpy as np

T = json.load(open(sys.argv[1]))
depths = sorted({c["depth"] for c in T})
cks = sorted({c["P"] for c in T})
KEYS = ("family", "live", "dark", "mixed", "no class", "foreign", "extra_live", "serving", "units", "units_live")


def cell(D, P, k):
    return [c["summary"][k] for c in T if c["depth"] == D and c["P"] == P]


def m(D, P, k):
    return float(np.mean(cell(D, P, k)))


Z = np.load(sys.argv[2])
agree = total = 0
for c in T:
    a = Z[f"{c['name']}_P{c['P']}"]
    for t in sorted({h["t"] for h in c["homes"]}):
        mine = sum(1 for h in c["homes"] if h["t"] == t and h["cls"] is not None)
        theirs = set(a[a[:, 7] == t, 3].tolist())
        if theirs:
            total += 1
            agree += theirs == {mine}
print(f"identity control: family homes with a class agree with the link table on {agree} of {total} (run, checkpoint, target)")
if agree != total:
    raise SystemExit("identity control failed: the count is not read")
print("per target, mean of the six runs of a depth (family = without foreign; extra_live = working copies)")
for P in cks:
    print(f" checkpoint {P}")
    for D in depths:
        acc = np.mean([c["acc"] for c in T if c["depth"] == D and c["P"] == P])
        print(f"  {D} back: accuracy {acc:.3f} | " + " | ".join(f"{k} {m(D, P, k):.2f}" for k in KEYS))
print("per run at 256: live / dark / mixed / no class / foreign per target")
for c in T:
    if c["P"] == cks[-1]:
        s = c["summary"]
        print(f"  {c['name']}: {s['live']:.1f} / {s['dark']:.1f} / {s['mixed']:.1f} / {s['no class']:.1f} / {s['foreign']:.1f}")
own = {k: [h["own"] for c in T if c["P"] == cks[-1] for h in c["homes"] if h["kind"] == k] for k in ("live", "dark", "mixed")}
for k, v in own.items():
    if v:
        print(f"own-class match of {k} homes at {cks[-1]}: n {len(v)}, min {min(v):+.2f}, median {np.median(v):+.2f}, max {max(v):+.2f}")
for k in ("dark", "live"):
    v = [h["last"] for c in T if c["P"] == cks[-1] for h in c["homes"] if h["kind"] == k]
    if v:
        print(f"last training win of {k} homes (share of training): median {np.median(v):.3f}, max {max(v):.3f}")

L = cks[-1]
lo, hi = depths[0], depths[-1]
fam = [m(D, L, "family") for D in depths]
print("\nC1 family size ordered with depth at", L, ":", [round(x, 2) for x in fam], "HIT" if all(a < b for a, b in zip(fam, fam[1:])) else "MISS")
d_dark, d_live = m(hi, L, "dark") - m(lo, L, "dark"), m(hi, L, "live") - m(lo, L, "live")


def share(D):
    dk = sum(c["summary"]["dark"] for c in T if c["depth"] == D and c["P"] == L)
    al = sum(c["summary"]["dark"] + c["summary"]["live"] + c["summary"]["mixed"] for c in T if c["depth"] == D and c["P"] == L)
    return dk / al if al else float("nan")


print(f"C2 rise {lo}->{hi} back: dark {d_dark:+.2f}, live {d_live:+.2f}; dark share {share(lo):.3f} -> {share(hi):.3f} "
      f"(by depth {[round(share(D), 3) for D in depths]}):", "HIT" if d_dark > d_live and share(hi) > share(lo) else "MISS")
u = sum(c["summary"]["units"] for c in T if c["P"] == L)
ul = sum(c["summary"]["units_live"] for c in T if c["P"] == L)
print(f"C3 units with a live home at {L}: {ul / u:.3f} (asked 0.95):", "HIT" if ul / u >= 0.95 else "MISS")
mx = sum(c["summary"]["mixed"] for c in T if c["P"] == L)
al = sum(c["summary"]["dark"] + c["summary"]["live"] + c["summary"]["mixed"] for c in T if c["P"] == L)
print(f"C4 mixed share of classed homes at {L}: {mx / al:.3f} (asked at most 0.05):", "HIT" if mx / al <= 0.05 else "MISS")
ok5 = all(m(24, P, "foreign") > max(m(D, P, "foreign") for D in depths if D != 24) for P in (160, 256))
print("C5 foreign homes per target:", {P: [round(m(D, P, "foreign"), 2) for D in depths] for P in cks}, "HIT" if ok5 else "MISS")


def resid(P, k, acc=False):
    out = []
    for D in depths:
        v = [(c["acc"] if acc else c["summary"][k]) for c in T if c["depth"] == D and c["P"] == P]
        out += list(np.array(v) - np.mean(v))
    return np.array(out)


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else float("nan")


ra = resid(96, None, acc=True)
r_copy, r_dark = corr(ra, resid(96, "extra_live")), corr(ra, resid(96, "dark"))
print(f"C6 at 96, accuracy against working copies r {r_copy:+.2f}, against dark homes r {r_dark:+.2f}:",
      "NOT JUDGED (no spread)" if np.isnan(r_copy) or np.isnan(r_dark) else "HIT" if r_copy < 0 and r_copy < r_dark else "MISS")
