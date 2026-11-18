"""11.307, a reading PREPARED BEFORE judge B's output was read (written after judge A; no line, nothing claimed).
usage: read_revision.py GATE_FOLDER SEED[,SEED...]
For every arm and seed of the Gate: the revision's practice curve (one mark per practice trial of the changed rule:
1 rewarded, 0 not), the trial of the first reward, the number rewarded of the ten, the new rule after practice,
after restart and after more practice, the worst drop among the other cues, and the routing counters that the three
options of 11.305 touch. Then per arm: means over the seeds."""
import json, os, sys
import numpy as np
ARMS = ("FCXP0KSE", "FCXP0KSE_C0", "FCXP0KOE", "FCXP0KOE_C0", "FCXP0KOEW", "FCXP0KOEW_C0")
folder, seeds = sys.argv[1], [int(s) for s in sys.argv[2].split(",")]
print(f"{'arm':13s} {'seed':>5s}  curve       first  of 10  new   restart  +20   +40  worst drop  cut(sum 1-g)  stops  opened cleared  born raised")
agg = {}
for a in ARMS:
    for s in seeds:
        p = os.path.join(folder, f"{a}_R64_W64_life_{s}.json")
        if not os.path.exists(p):
            continue
        L = json.load(open(p))
        rv, ad = L["revision"], L["routing"]["address"]
        cv = rv.get("curve", [])
        first = next((i + 1 for i, v in enumerate(cv) if v), None)
        more = rv.get("new_rule_after_more_practice", {})
        row = dict(first=first if first is not None else len(cv) + 1, n=sum(cv), new=rv["new_rule"], rs=rv["new_rule_after_restart"],
                   m20=more.get("20", float("nan")), m40=more.get("40", float("nan")), wd=rv.get("worst_drop", float("nan")))
        agg.setdefault(a, []).append(row)
        print(f"{a:13s} {s:5d}  {''.join(str(int(v)) for v in cv):10s}  {str(first):>5s}  {sum(cv):5d}  {row['new']:5.3f}  {row['rs']:5.3f}  "
              f"{row['m20']:5.3f} {row['m40']:5.3f}  {row['wd']:9.3f}  {ad.get('answer_gain_cut', 0):12.2f}  {ad.get('answer_gain_stops', 0):5d}  "
              f"{ad.get('phys_gate_opened', 0):6d} {ad.get('answers_cleared_whole', 0):7d} {ad.get('answer_length_born', 0):5d} {ad.get('answer_length_raised', 0):6d}")
print()
print(f"{'arm':13s} seeds  first reward (mean, max)  rewarded of 10 (mean, min)  new rule (mean, min)  after restart (mean, min)  +20 (min)  +40 (min)")
for a in ARMS:
    r = agg.get(a)
    if not r:
        continue
    f = lambda k: np.array([x[k] for x in r], dtype=float)
    print(f"{a:13s} {len(r):5d}  {f('first').mean():10.2f} {f('first').max():6.0f}        {f('n').mean():8.2f} {f('n').min():5.0f}          "
          f"{f('new').mean():6.3f} {f('new').min():6.3f}       {f('rs').mean():6.3f} {f('rs').min():6.3f}          {np.nanmin(f('m20')):6.3f}     {np.nanmin(f('m40')):6.3f}")
