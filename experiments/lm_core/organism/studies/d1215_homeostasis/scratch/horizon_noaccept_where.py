"""Post hoc, passive: where do the late presentations go whose winner is not a home of the presented cue?
pres rows are (trial, pos, cue, winner, 1). A register's cue = the cue it won most often over the whole run.
Reported per training stretch and per position class (context pos 0, fillers, target pos = depth)."""
import json, sys
import numpy as np
R, name, depth = sys.argv[1], sys.argv[2], int(sys.argv[3])
z = np.load(f"{R}/{name}.json.trace.npz", allow_pickle=True)
p = np.asarray(z["pres"]).astype(np.int64)
trial, pos, cue, win = p[:, 0], p[:, 1], p[:, 2], p[:, 3]
ncue, nreg = int(cue.max()) + 1, int(win.max()) + 1
tab = np.zeros((nreg, ncue), np.int64)
np.add.at(tab, (win, cue), 1)
own = tab.argmax(1)
share_own = tab.max(1) / np.maximum(tab.sum(1), 1)
used = tab.sum(1) > 0
print(name, "presentations", len(p), "cues", ncue, "registers that ever won", int(used.sum()))
print("  registers whose top cue holds under 0.9 of their wins:", int((used & (share_own < 0.9)).sum()))
law = json.load(open(f"{R}/{name}.json.law.json"))
cps = [c["P"] for c in law["checkpoints"]]
ntr = int(trial.max()) + 1
per = ntr / cps[-1]                                   # trials per unit of P
foreign = own[win] != cue
edges = [0] + cps
prev = {"searches": 0, "no_accept": 0}
print("  stretch | no-accept rate (law.json) | foreign-winner share: all, context, fillers, target | n")
for a, b, c in zip(edges[:-1], edges[1:], law["checkpoints"]):
    m = (trial >= a * per) & (trial < b * per)
    s = c["stats"]
    rate = (s["no_accept"] - prev["no_accept"]) / max(s["searches"] - prev["searches"], 1)
    prev = {"searches": s["searches"], "no_accept": s["no_accept"]}
    def sh(mm):
        return float(foreign[mm].mean()) if mm.any() else float("nan")
    print(f"  P {a:>3}-{b:<3} | {rate:.4f} | {sh(m):.4f}, {sh(m & (pos == 0)):.4f}, "
          f"{sh(m & (pos > 0) & (pos < depth)):.4f}, {sh(m & (pos == depth)):.4f} | {int(m.sum())}")
# the last stretch: which cues, and which registers take the foreign wins
m = trial >= edges[-2] * per
fm = m & foreign
by_cue = np.bincount(cue[fm], minlength=ncue)
all_cue = np.bincount(cue[m], minlength=ncue)
order = np.argsort(-by_cue)[:8]
print("  last stretch, foreign wins by presented cue (cue: foreign / presented):",
      ", ".join(f"{int(q)}: {int(by_cue[q])}/{int(all_cue[q])}" for q in order))
by_reg = np.bincount(win[fm], minlength=nreg)
order = np.argsort(-by_reg)[:8]
print("  last stretch, foreign wins by winning register (register[its cue]: count):",
      ", ".join(f"{int(r)}[{int(own[r])}]: {int(by_reg[r])}" for r in order))
print("  last stretch, registers taking any foreign win:", int((by_reg > 0).sum()), "of", int(used.sum()))
