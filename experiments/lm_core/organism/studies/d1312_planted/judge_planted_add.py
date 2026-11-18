"""11.312 ADDENDUM judge (prepared after two reviewers' reports and BEFORE any run of this study; run once, right
after judge_planted.py, which is unchanged). usage: judge_planted_add.py OUT PARENTS RUNS1304 [LISTDIR]
Amended measures, all from the stored records and final couplings:
  width at the end / at three quarters   means over the last ten records / the ten records round three quarters
  closed    fewer than one row of weak bonds at the end
  one band  the rows that are a quarter weak or more form one unbroken band holding nine in ten of the weak bonds
  moving    the two window means differ by more than one row
  class     closed | still moving | widened (4 rows or more above the plant) | narrowed and stopped (2 rows or more
            below the plant) | sat (within 2 rows of the plant in every record) | other
  2 lam x 2T   the rule's decay rate at the end in units of 1 / 2T (mean of the last ten records)
Lines:
  P-ONE48a, P-ONE96a, P-ONE24a  as registered, with the amended measures. NOT FINISHED only if the spread of the
            widths fell by 2 rows or more between the two windows. A failure is named: closed (a band closed), pinned
            (every band within 2 rows of its plant), one-way (no band widened, some narrowed and stopped, the rest sat),
            or mixed.
  P-WIDEN   some band planted at 9 rows or more at side 48 or 96 widened by 4 rows or more
  P-SIT     every band planted below a weak share of 0.26 at sides 48 and 96 sat (9, 15, 23; 25, 49 rows)
  P-STALL   every band planted above a weak share of 0.30 (17; 33, 41; 73 rows) narrowed and stopped with a weak share
            of 0.25 to 0.29 and 2 lam x 2T of 1.12 to 1.19 (twelve stored runs of 11.304: 1.136 to 1.172)
  P-NARROW48a  both bands of 3 rows closed.   P-WHOLE48a, P-WHOLE96a  whole starts: fewer than one row of weak bonds
            on average over the last quarter (the largest share seen is printed beside it)
The seed is the unit: every width of one seed shares its noise. Final widths are printed by seed."""
import json
import os
import re
import sys

import numpy as np

OUT, PARENTS, RUNS = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = sys.argv[4] if len(sys.argv) > 4 else HERE
PRED = json.load(open(os.path.join(HERE, "pred_planted.json")))
SMALL, MID, LARGE = (8, 12, 16) if os.environ.get("PLANTED_TOY") == "1" else (24, 48, 96)
K0 = 1.5
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def unbroken(flags):
    n = int(np.sum(flags))
    return n == 0 or n == len(flags) or int(np.sum(flags & ~np.roll(flags, 1))) == 1


def info(name):
    j, z = json.load(open(os.path.join(OUT, name + ".json"))), np.load(os.path.join(OUT, name + ".npz"))
    L, rec = j["L"], j["records"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    lam = np.array([r["lam"] if r["lam"] is not None else np.nan for r in rec])
    q = (3 * len(w)) // 4
    end, mid = float(w[-10:].mean()), float(w[q - 5:q + 5].mean())
    wx, wy = z["Kx"] < 0.5 * K0, z["Ky"] < 0.5 * K0
    ok, tot = False, max(int(wx.sum() + wy.sum()), 1)
    for ax in (1, 0):
        a, b = (wx, wy) if ax == 1 else (wy, wx)
        ra, rb = a.mean(axis=ax) >= 0.25, b.mean(axis=ax) >= 0.25
        inside = (a[ra, :].sum() + b[rb, :].sum()) if ax == 1 else (a[:, ra].sum() + b[:, rb].sum())
        ok |= bool(unbroken(ra) and unbroken(rb) and ra.sum() + rb.sum() > 0 and inside / tot >= 0.9)
    m = re.match(r"P_L\d+_w(\d+)_s(\d+)", name)
    planted, seed = (int(m.group(1)), int(m.group(2))) if m else (0, int(name.split("_s")[-1]))
    closed, moving = end < 1.0, abs(end - mid) > 1.0
    if closed:
        cls = "closed"
    elif moving:
        cls = "still moving"
    elif end - planted >= 4.0:
        cls = "widened"
    elif planted - end >= 2.0:
        cls = "narrowed and stopped"
    else:
        cls = "sat" if np.abs(w - planted).max() <= 2.0 else "other"
    return dict(name=name, L=L, planted=planted, seed=seed, share=planted / (2.0 * L), end=end, mid=mid, closed=closed,
                moving=moving, cls=cls, one_band=ok or closed, lam2T=float(np.nanmean(lam[-10:]) * 4.0 * j["T"]),
                end_share=end / (2.0 * L), lastq=j["last_quarter"]["weak_frac"] * 2 * L, peak=float(w.max()) / (2 * L))


jobs = [ln.split()[0] for k in range(1, 9) for ln in open(os.path.join(LISTS, f"jobs_{k}.txt")) if ln.strip()]
R = {n: info(n) for n in jobs if n.startswith("P_") or n.startswith("W_")}
P = [r for r in R.values() if r["planted"]]
print("planted bands with the amended measures: plant; width at three quarters and at the end; class; 2 lam x 2T at the end")
for r in sorted(P, key=lambda r: (r["L"], r["planted"], r["seed"])):
    print(f"  {r['name']}: {r['planted']:2d}; {r['mid']:.2f}, {r['end']:.2f}; {r['cls']}{'' if r['one_band'] else ', NOT one band'}; {r['lam2T']:.3f}")
print("final widths by seed (plant: end)")
for L in (SMALL, MID, LARGE):
    for s in sorted({r["seed"] for r in P}):
        print(f"  side {L}, seed {s}: " + ", ".join(f"{r['planted']}: {r['end']:.1f}" for r in sorted(P, key=lambda r: r["planted"]) if r["L"] == L and r["seed"] == s))


def one_width(line, side, least_rows, limit):
    g = [r for r in P if r["L"] == side and r["planted"] >= least_rows]
    if not g:
        return say(line, "NOT ASSESSABLE", f"no band of side {side}")
    e, mid = np.array([r["end"] for r in g]), np.array([r["mid"] for r in g])
    spread, before = float(e.max() - e.min()), float(mid.max() - mid.min())
    cl = [r["cls"] for r in g]
    if all(not r["closed"] and r["one_band"] for r in g) and spread <= limit:
        st, kind = "HOLDS", ""
    elif before - spread >= 2.0 and not any(r["closed"] for r in g):
        st, kind = "NOT FINISHED", ""
    else:
        st = "FAILS"
        if "closed" in cl:
            kind = "closed"
        elif all(abs(r["end"] - r["planted"]) <= 2.0 for r in g):
            kind = "pinned"
        elif "widened" not in cl and "narrowed and stopped" in cl and all(c in ("narrowed and stopped", "sat") for c in cl):
            kind = "one-way"
        else:
            kind = "mixed"
    say(line, st, f"side {side}: spread of the widths {before:.1f} at three quarters, {spread:.1f} at the end, limit {limit}; classes: "
        + ", ".join(f"{c} {cl.count(c)}" for c in sorted(set(cl))) + (f"; kind of failure: {kind}" if kind else ""))


print()
one_width("P-ONE48a", MID, 9 if MID == 48 else 5, PRED["P-ONE48"])
one_width("P-ONE96a", LARGE, 1, PRED["P-ONE96"])
one_width("P-ONE24a", SMALL, 1, PRED["P-ONE24"])
big = [r for r in P if r["L"] in (MID, LARGE) and r["planted"] >= (9 if MID == 48 else 5)]
wd = [r for r in big if r["end"] - r["planted"] >= 4.0]
say("P-WIDEN", "HOLDS" if wd else "FAILS", f"{len(wd)} of {len(big)} bands widened by 4 rows or more" + (": " + ", ".join(f"{r['name']} {r['planted']} to {r['end']:.1f}" for r in wd[:6]) if wd else "")
    + (f"; largest gain {max(r['end'] - r['planted'] for r in big):+.1f} rows" if big else ""))
low = [r for r in big if r["share"] < 0.26]
say("P-SIT", "HOLDS" if low and all(r["cls"] == "sat" for r in low) else ("NOT FINISHED" if any(r["moving"] for r in low) else "FAILS"),
    f"{sum(r['cls'] == 'sat' for r in low)} of {len(low)} bands planted below a share of 0.26 sat; the others: " + (", ".join(f"{r['name']} {r['cls']} ({r['end']:.1f})" for r in low if r["cls"] != "sat") or "none"))
hi = [r for r in P if r["share"] > 0.30]
good = [r for r in hi if r["cls"] == "narrowed and stopped" and 0.25 <= r["end_share"] <= 0.29 and 1.12 <= r["lam2T"] <= 1.19]
say("P-STALL", "HOLDS" if hi and len(good) == len(hi) else ("NOT FINISHED" if any(r["moving"] for r in hi) else "FAILS"),
    f"{len(good)} of {len(hi)} bands planted above a share of 0.30 narrowed and stopped inside both windows; each: "
    + "; ".join(f"side {r['L']} from {r['planted']}: {r['cls']}, share {r['end_share']:.3f}, 2 lam x 2T {r['lam2T']:.3f}" for r in sorted(hi, key=lambda r: (r["L"], r["planted"], r["seed"]))))
nar = [r for r in P if r["L"] == MID and r["planted"] == 3]
say("P-NARROW48a", "HOLDS" if nar and all(r["closed"] for r in nar) else "FAILS", "bands of 3 rows: " + "; ".join(f"{r['cls']}, {r['end']:.2f} rows at the end" for r in nar))
for line, side in (("P-WHOLE48a", MID), ("P-WHOLE96a", LARGE)):
    g = [r for n, r in R.items() if n.startswith(f"W_L{side}_")]
    say(line, "HOLDS" if g and all(r["lastq"] < 1.0 for r in g) else "FAILS", "rows of weak bonds over the last quarter: " + ", ".join(f"{r['lastq']:.3f}" for r in g)
        + "; largest weak share seen: " + ", ".join(f"{r['peak']:.4f}" for r in g))
print("\namended verdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
