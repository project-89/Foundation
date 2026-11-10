"""Post hoc, passive (no organism is run): on a saved trained organism, each home's key match with its own cue against
its acceptance bar, and the share of the last stretch's presentations whose recorded winner sits below its bar.
usage: python3 noaccept_keys.py RUNS_DIR NAME STUDIES"""
import collections, json, os, pickle, sys
import numpy as np
R_, name, studies = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path[:0] = [os.path.join(studies, "d1213_law")]
import run_probe as rp                                    # installs the vocabulary world
from lm_core.organism import keys
hw = rp.hw
run_json = f"{R_}/{name}.json"
r = json.load(open(run_json))
seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
world, fillers = hw.make_history_world(seed, K, depth, 2, width=64)
codes = np.asarray(world.cue_codes)
ev = pickle.load(open(f"{R_}/{name}.final.pkl", "rb"))
body, filing = ev.body, ev.filing
W = body.width
mask = np.ones(codes.shape[1], bool)
for attr in ("cue_mask", "mask", "masks", "cue_masks"):
    if hasattr(world, attr):
        print("world has", attr, np.asarray(getattr(world, attr)).shape)
print(name, "codes", codes.shape, "width", W, "registers", body.registers, "in use", int(filing.in_use.sum()),
      "maturity mode", filing.maturity, "familiarity", ev.familiarity, "selection", ev.selection)
z = np.load(run_json + ".trace.npz", allow_pickle=True)
p = np.asarray(z["pres"]).astype(np.int64)
ncue = codes.shape[0]
tab = np.zeros((body.registers, ncue), np.int64)
np.add.at(tab, (p[:, 3], p[:, 2]), 1)
own = tab.argmax(1)
rolec = collections.defaultdict(collections.Counter)
for cls, sel in ((0, p[:, 1] == 0), (1, (p[:, 1] > 0) & (p[:, 1] < depth)), (2, p[:, 1] == depth)):
    for h, n in zip(*np.unique(p[sel, 3], return_counts=True)):
        rolec[int(h)][cls] += int(n)
role = {h: c.most_common(1)[0][0] for h, c in rolec.items()}
M = np.zeros((body.registers, ncue))
for m in range(body.registers):
    u = body.register_units(m)
    for q in range(ncue):
        M[m, q] = keys.key_match(body.C, u, W, codes[q], mask)
bars = np.array([filing.acceptance_bar(m) for m in range(body.registers)])
mature = np.array([filing.is_mature(m) for m in range(body.registers)])
used = np.flatnonzero(filing.in_use)
ownm = M[np.arange(body.registers), own]
names = {0: "context", 1: "filler", 2: "target"}
print("  bars in use:", sorted(set(np.round(bars[used], 3).tolist())), "mature in use:", int(mature[used].sum()), "of", len(used))
for k in (0, 1, 2):
    hs = [h for h in used if role.get(int(h), -1) == k]
    if not hs:
        continue
    v = ownm[hs]
    below = int((v < bars[hs]).sum())
    print(f"  {names[k]} homes {len(hs)}: own-cue key match min {v.min():.3f}, 5% {np.quantile(v, 0.05):.3f}, "
          f"median {np.median(v):.3f}, max {v.max():.3f}; below their bar {below}")
never = [int(h) for h in used if int(h) not in role]
print("  in use but never a recorded winner:", len(never))
# the best foreign match a home has (another cue), against its bar
foreign = M.copy()
foreign[np.arange(body.registers), own] = -1
won = np.array([h for h in used if int(h) in role])
fw = foreign[won]
i, j = np.unravel_index(int(fw.argmax()), fw.shape)
print(f"  largest key match of a home that ever won with a cue not its own: {fw.max():.3f} "
      f"(register {int(won[i])}, its cue {int(own[won[i]])}, the other cue {int(j)}, its bar {bars[won[i]]:.3f}); "
      f"homes that ever won with any such match at or above their bar: {int((fw >= bars[won][:, None]).any(1).sum())}")
law = json.load(open(run_json + ".law.json"))
cps = [c["P"] for c in law["checkpoints"]]
per = (int(p[:, 0].max()) + 1) / cps[-1]
last = p[:, 0] >= cps[-2] * per
w = p[last, 3]
print(f"  last stretch: share of presentations whose recorded winner is below its bar on its own cue (final keys): "
      f"{float((ownm[w] < bars[w]).mean()):.4f}; on the presented cue: {float((M[w, p[last, 2]] < bars[w]).mean()):.4f}")
s2, s1 = law["checkpoints"][-1]["stats"], law["checkpoints"][-2]["stats"]
print(f"  last stretch no-accept rate (law.json): {(s2['no_accept'] - s1['no_accept']) / (s2['searches'] - s1['searches']):.4f}")
# by position class, the share below the bar, and the worst homes
for k, sel in ((0, p[:, 1] == 0), (1, (p[:, 1] > 0) & (p[:, 1] < depth)), (2, p[:, 1] == depth)):
    mm = last & sel
    ww = p[mm, 3]
    print(f"    {names[k]} presentations {int(mm.sum())}: below-bar share {float((M[ww, p[mm, 2]] < bars[ww]).mean()):.4f}")
order = np.argsort(ownm[used])[:10]
print("  ten lowest own-cue matches (register[cue] role match bar wins in last stretch):")
cnt = np.bincount(w, minlength=body.registers)
for h in used[order]:
    print(f"    {int(h)}[{int(own[h])}] {names.get(role.get(int(h), -1), 'none')} {ownm[h]:.3f} {bars[h]:.3f} {int(cnt[h])}")
