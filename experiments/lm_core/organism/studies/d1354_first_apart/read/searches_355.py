"""Post hoc, stored files only (no run): the searches after a failure, by what they ended in, in every stored life
with these settings (the law file's last checkpoint): a new home; an existing home; nothing. And homes in use.
usage: searches_355.py D1354 D1352 D1256"""
import glob, json, os, sys
import numpy as np
r54, r52, r56 = (a + "/runs" for a in sys.argv[1:4])
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
L |= {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
arm = lambda n: n.split("107")[0] if "107" in n else "PM32"
order = sorted(L, key=lambda n: (["B", "PM32", "F", "FK", "PK"].index(arm(n)), n))
A = {}
for n in order:
    law = json.load(open(f"{L[n]}/{n}.json.law.json")); ck = law["checkpoints"][-1]; s = ck["stats"]
    new, old, none = s.get("sibling_new", 0), s.get("sibling_existing", 0), s.get("sibling_none", 0)
    tot = new + old + none
    A.setdefault(arm(n), []).append((new, old, none, ck["in_use"], s.get("recruits", s.get("recruited", -1))))
    print(f"   {n}: searches {tot}: new home {new} ({new / tot:.2f}), existing {old} ({old / tot:.2f}), nothing {none} ({none / tot:.2f}); homes {ck['in_use']}")
for a, v in A.items():
    v = np.array(v, float); t = v[:, :3].sum(axis=1)
    print(f"   {a}: mean searches {t.mean():.1f}; new {v[:, 0].mean():.1f} ({(v[:, 0] / t).mean():.3f}); existing {v[:, 1].mean():.1f} "
          f"({(v[:, 1] / t).mean():.3f}); nothing {v[:, 2].mean():.1f} ({(v[:, 2] / t).mean():.3f}); homes {v[:, 3].mean():.1f}")
keys = sorted(k for k in json.load(open(f"{L[order[0]]}/{order[0]}.json.law.json"))["checkpoints"][-1]["stats"])
print("counters in a checkpoint:", ", ".join(keys))
