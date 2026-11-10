"""famlaw: what each birth into a target's family was, from the birth trace (run_probe.py's OUT.npz).
For every slot taken into use during a target presentation:
  path      : born_recruit (the sibling search's race), born_novelty, born_race (the counters' changes);
  intent    : the birth context's class k and the answer it wants a* = want[c, q];
  the family at the onset (members: in use, key at or above its acceptance bar; the newborn is not yet in use):
     M0  no member holds a* (the class is UNSERVED);
     M1  members hold a*, every one of them marked here (row match below -bar: it sits out the recruitment race);
     M3  some member holding a* is unmarked here (a RACE MISS: a spare won although a right sibling could answer);
     (each member's answer: the action with the largest share of its mouth-coupling power, as _family_credit reads it)
  landing   : the class whose answer the newborn holds when it is first sure (confidence at least the sure line, 0.4),
              and at the trace's end; "home" if that is the birth class.
usage: birth_analysis.py BIRTH.npz [bar]"""
import sys

import numpy as np

z = np.load(sys.argv[1])
bar = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
SURE = 0.4
tgt, d, born = z["tgt"], z["d"], z["born"]
counters = [str(c) for c in z["counters"]]
ci = {c: i for i, c in enumerate(counters)}
in_use, conf, match, member, ans = z["in_use"], z["conf"], z["match"], z["member"], z["ans"]
want = z["want"]
seed, K, depth, per_combo, tag, stop, R = z["meta"].tolist()
n = len(tgt)
P = 16.0  # target presentations per P (16 combinations)
print(f"birth trace seed {seed} D{depth} tag {tag}: {n} target presentations (to P{n / P:.0f}); bar {bar}")

# slot -> its target family (the target whose presentations it is a member of most, once in use)
rows_by_q = {q: np.flatnonzero(tgt[:, 2] == q) for q in sorted(set(tgt[:, 2].tolist()))}
events = []
for i in range(n):
    for b in born[i]:
        if b < 0:
            continue
        trial, c, q, w, act, rew, act_out = tgt[i].tolist()
        k, astar = c % 4, int(want[c, q - K])
        path = [p for p in ("born_recruit", "born_novelty", "born_race", "born_split") if d[i, ci[p]] > 0]
        mem = np.array([m for m in np.flatnonzero(member[i] & in_use[i]) if m != b], int)
        right = [m for m in mem if ans[i, m] == astar]
        marked = [m for m in right if match[i, m] < -bar]
        kind = "M0" if not right else ("M1" if len(marked) == len(right) else "M3")
        sure_right = [m for m in right if conf[i, m] >= SURE]
        # landing: the newborn's answer when first sure, in its target's later presentations
        later = [j for j in rows_by_q[q] if j > i]
        first_sure = next((j for j in later if conf[j, b] >= SURE), None)
        a_land = int(ans[first_sure, b]) if first_sure is not None else -1
        a_end = int(ans[later[-1], b]) if later and in_use[later[-1], b] else -1
        cls = {int(want[cc, q - K]): cc % 4 for cc in range(K)}
        events.append(dict(i=i, trial=trial, P=trial / P, c=c, k=k, q=q, astar=astar, path="+".join(path) or "?",
                           parent=w, parent_ans=int(ans[i, w]), parent_conf=float(conf[i, w]),
                           parent_match=float(match[i, w]), members=len(mem), right=len(right),
                           right_sure=len(sure_right), right_marked=len(marked), kind=kind, newborn=int(b),
                           land=cls.get(a_land, -1), land_P=(tgt[first_sure, 0] / P if first_sure is not None else -1),
                           end=cls.get(a_end, -1),
                           right_matches=[round(float(match[i, m]), 2) for m in right]))
print(f"{len(events)} births during target presentations")
print(" P     ctx k q  a* path          parent(ans,conf,match)   members right(sure,marked) kind  newborn -> "
      "landed class (P) / end class   right matches")
for e in events:
    print(f"{e['P']:5.1f}  {e['c']}  {e['k']} {e['q']}  {e['astar']}  {e['path']:13s} {e['parent']:3d}({e['parent_ans']},"
          f"{e['parent_conf']:.2f},{e['parent_match']:+.2f})  {e['members']:3d}    {e['right']}({e['right_sure']},"
          f"{e['right_marked']})      {e['kind']}   {e['newborn']:3d} -> {e['land']:2d} ({e['land_P']:5.1f}) / {e['end']:2d}"
          f"   {e['right_matches']}")
ev = [e for e in events if e["q"] in (K, K + 1)]
for kind in ("M0", "M1", "M3"):
    sub = [e for e in ev if e["kind"] == kind]
    home = sum(e["land"] == e["k"] for e in sub)
    landed = sum(e["land"] >= 0 for e in sub)
    print(f"{kind}: {len(sub)} births; landed {landed}, in the birth class {home}")
landed = [e for e in ev if e["land"] >= 0]
print(f"landing in the birth class: {sum(e['land'] == e['k'] for e in landed)}/{len(landed)}; "
      f"never sure in the trace: {sum(e['land'] < 0 for e in ev)}")
paths = {}
for e in ev:
    paths[e["path"]] = paths.get(e["path"], 0) + 1
print("paths:", paths)
