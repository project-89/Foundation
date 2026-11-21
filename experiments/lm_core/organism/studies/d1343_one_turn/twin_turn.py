"""d1343 (DESIGN 11.343): THE TWINS OF `one_turn`, on six short runs (passive; no dynamics is run here).
usage: twin_turn.py STUDIES DIR REF_DIR      (exit status 0 only if every line is as asked; last line "T-TWINS HOLD")
DIR holds six finished runs of one seed and one length, REF_DIR the stored smoke S_pm of 11.256:
  A   run_probe.py, the pacemaker arm as adopted          B   run_turn.py, the same arm
  T   run_turn.py, the pacemaker arm with one_turn        E   run_turn.py, cycle "exact" with no pacemaker
  N   run_turn.py, exact with one_turn, no pacemaker      Z   run_turn.py, exact with one_turn and a pacemaker without noise
Lines (the same-run comparisons are studies/d1233_keylever/same_run.py, run as a program):
  T-C0     the tools can say both things: same_run says "same" of B against B and "different" of B against T; the
           item records of B against B are equal and of B against T are not.
  T-C1     the code at its defaults is 11.256's organism: A is the stored S_pm bit for bit.
  T-C2     the item record is passive: B is A bit for bit.
  T-TWIN   the pacemaker's twin under one_turn: Z is N bit for bit (same_run), and their item records are equal
           (elapsed, state, further windows, searches, novelty races).
  T-PREFIX one_turn changes nothing before the first further window: with n* the first item on which a novelty race
           or a second search ran (from the filing's own counts), n* is the same item in B and in T, and in E and in N;
           before n* the state and the clock after every item are equal; at n* the clock differs; and in T and N the
           first further window timed or held falls on n*.
  T-TURN   every item is one turn: in N every item advances the clock by exactly the turn (steps x DT), except items
           on which a window did not fit, which advance it by more; N's count of such items equals its turn_over
           items; in E (as built) every item with a further window advances the clock by more than the turn.
  T-COUNT  the turn's counts on T (turn_report.py): cycles = trials = items recorded; cut 0; turn_cut 0; no cycle open;
           turn_extra = the further windows the pacemaker timed (gap, race, tune, learn ", extra"); turn_over = the
           windows it held; turn_fills = the "fill" windows; further gaps (timed + held) = further races (timed + held)
           and they lie in [searches - trials, searches - trials + novelty_races + resets]; further tuning windows
           (timed + held) = tune_runs + cycle_idle_tunes - trials; the races, tuning windows and recalls the
           pacemaker timed are one per item, and the whole learning runs two per item whose turn was not ended by a
           fill; the trajectory's age in steps = the steps the pacemaker timed + the held windows at their as-built
           lengths (11.345)."""
import json
import os
import subprocess
import sys

import numpy as np

STUDIES, D, REF = sys.argv[1:4]
SAME = os.path.join(STUDIES, "d1233_keylever", "same_run.py")
DT = 0.01
res = {}


def same(da, na, db, nb):
    r = subprocess.run([sys.executable, "-B", SAME, STUDIES, da, na, db, nb], capture_output=True, text=True)
    lines = [x for x in r.stdout.splitlines() if x.strip()]
    return (lines[-1] == "K-C1 HOLDS" and r.returncode == 0), sum("DIFFERENT" in x for x in lines), len(lines) - 1


def items(n):
    return dict(np.load(f"{D}/{n}.json.items.npz"))


def equal_items(a, b, keys):
    return all(len(a[k]) == len(b[k]) and np.array_equal(a[k], b[k]) for k in keys)


def first_further(z):
    """The first item on which a novelty race or a second search ran, from the filing's own counts (-1: none)."""
    nov, sea = np.diff(z["novelty"], prepend=0), np.diff(z["searches"], prepend=0)
    hit = np.flatnonzero((nov > 0) | (sea > 1))
    return int(hit[0]) if len(hit) else -1


def say(name, ok, text):
    res[name] = bool(ok)
    print(f"{name}: {text}: {'as asked' if ok else 'NOT AS ASKED'}")


I = {n: items(n) for n in "BTENZ"}
ALL = ("elapsed", "crc", "held", "extra", "over", "searches", "novelty")
sbb, sbt = same(D, "B", D, "B"), same(D, "B", D, "T")
say("T-C0", sbb[0] and not sbt[0] and equal_items(I["B"], I["B"], ALL) and not equal_items(I["B"], I["T"], ("elapsed", "crc")),
    f"B against B: {'same' if sbb[0] else 'different'} ({sbb[1]} of {sbb[2]} parts differ); B against T: "
    f"{'same' if sbt[0] else 'different'} ({sbt[1]} of {sbt[2]} parts differ)")
s = same(REF, "S_pm", D, "A")
say("T-C1", s[0], f"A against the stored S_pm: {s[1]} of {s[2]} parts differ")
s = same(D, "A", D, "B")
say("T-C2", s[0], f"B against A: {s[1]} of {s[2]} parts differ")
s = same(D, "N", D, "Z")
eq = equal_items(I["N"], I["Z"], ("elapsed", "crc", "extra", "over", "searches", "novelty"))
say("T-TWIN", s[0] and eq and np.array_equal(I["Z"]["held"], I["Z"]["over"]),
    f"Z against N: {s[1]} of {s[2]} parts differ; item records {'equal' if eq else 'DIFFERENT'}; Z's held windows "
    f"{int(I['Z']['held'][-1])}, its windows that did not fit {int(I['Z']['over'][-1])}")
ok, text = True, []
for a, b in (("B", "T"), ("E", "N")):
    za, zb = I[a], I[b]
    na, nb = first_further(za), first_further(zb)
    fw = np.flatnonzero(np.diff(zb["extra"] + zb["over"], prepend=0) > 0)
    nw = int(fw[0]) if len(fw) else -1
    before = na > 0 and np.array_equal(za["crc"][:na], zb["crc"][:na]) and np.array_equal(za["elapsed"][:na], zb["elapsed"][:na])
    at = na >= 0 and za["elapsed"][na] != zb["elapsed"][na]
    good = na == nb == nw and na > 0 and before and at
    ok &= bool(good)
    text.append(f"{a} and {b}: first further window on item {na} and {nb} (first timed or held in {b}: {nw}); the {max(na, 0)} items "
                f"before it {'equal' if before else 'NOT equal'}; clock after it {za['elapsed'][na]:.2f} against {zb['elapsed'][na]:.2f}")
say("T-PREFIX", ok, "; ".join(text))
tr = json.load(open(f"{D}/N.turn.json"))
turn = tr["turn_steps"] * DT
dn, de = np.diff(I["N"]["elapsed"], prepend=0.0), np.diff(I["E"]["elapsed"], prepend=0.0)
over_items = np.diff(I["N"]["over"], prepend=0) > 0
one = np.abs(dn - turn) < 1e-6
fe = (np.diff(I["E"]["novelty"], prepend=0) > 0) | (np.diff(I["E"]["searches"], prepend=0) > 1)
good = bool(np.all(one[~over_items]) and np.all(dn[over_items] > turn + 1e-6) and np.all(de[fe] > turn + 1e-6)
            and np.all(np.abs(de[~fe] - turn) < 1e-6) and fe.sum() > 0)
say("T-TURN", good, f"the turn is {turn:g} time units; N: {int(one.sum())} of {len(dn)} items advance the clock by exactly the turn, "
    f"{int(over_items.sum())} items had a window that did not fit (each longer: {bool(np.all(dn[over_items] > turn + 1e-6))}); "
    f"E (as built): {int(fe.sum())} items with a further window, each longer than the turn "
    f"({', '.join(f'{v:g}' for v in sorted(set(np.round(de[fe], 6)))[:6])}), the other {int((~fe).sum())} exactly the turn")
j = json.load(open(f"{D}/T.turn.json"))
rep, st, tn, trials = j["report"], j["stats"], j["turn"], j["trials"]
ln = lambda k: int(rep["lengths"].get(k, {}).get("n", 0))          # noqa: E731
hd = lambda k: int(rep["held"].get(k, 0))                          # noqa: E731
timed = sum(ln(f"{w}, extra") for w in ("gap", "race", "tune", "learn"))
gaps, races, tunes = ln("gap, extra") + hd("gap, extra"), ln("race, extra") + hd("race, extra"), ln("tune, extra") + hd("tune, extra")
lo = st["searches"] - trials
hi = lo + st["novelty_races"] + st["resets"]
checks = [("cycles = trials = items", rep["cycles"] == trials == len(I["T"]["elapsed"])), ("cut 0", rep["cut"] == 0),
          ("turn_cut 0", tn["turn_cut"] == 0), ("no cycle open", j["position"] == 6), ("one_turn recorded", j["one_turn"] is True),
          ("turn_extra = timed further windows", tn["turn_extra"] == timed),
          ("turn_over = held windows", tn["turn_over"] == sum(rep["held"].values())),
          ("turn_fills = fill windows", tn["turn_fills"] == ln("fill")),
          ("further gaps = further races, in the searches' bounds", gaps == races and lo <= races <= hi),
          ("further tuning windows", tunes == st["tune_runs"] + st["cycle_idle_tunes"] - trials),
          ("races, tuning windows, recalls: one per item", ln("race") == ln("tune") == ln("recall") == trials),
          ("whole learning runs: two per item not ended by a fill", ln("learn") == 2 * (trials - tn["turn_fills"])),
          ("age in steps = timed + held", abs(j["elapsed"] / j["dt"] - (j["timed_steps"] + sum(
              v * j["as_built"][k.split(",")[0]] for k, v in rep["held"].items()))) < 0.5)]
say("T-COUNT", all(c[1] for c in checks), f"trials {trials}, cycles {rep['cycles']}, cut {rep['cut']}, turn {tn}, held {rep['held']}, "
    f"further gaps {gaps}, races {races} in [{lo}, {hi}], tuning windows {tunes}; "
    + "; ".join(f"{k} {'ok' if v else 'FAIL'}" for k, v in checks))
print("verdicts: " + "; ".join(f"{k} {'as asked' if v else 'NOT AS ASKED'}" for k, v in res.items()))
print("T-TWINS HOLD" if all(res.values()) else "T-TWINS FAIL")
sys.exit(0 if all(res.values()) else 1)
