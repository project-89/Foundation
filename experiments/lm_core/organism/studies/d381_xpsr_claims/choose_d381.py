"""d381 (DESIGN 11.165): whether the fresh-seed claims run goes with XPSR, from 11.164's re-screen by the lines
preregistered there, before any fresh-seed result exists. Writes decision_d381.json.

STABLE (every run): no lock-in (no training trial whose presentations all went to three or fewer homes, read from the
  long world's traces) and no late fall (the last eighth of training within 0.10 of the best eighth).
HISTORY: the mean over seeds at least 0.95 at DEPTH 2 and 0.90 at DEPTH 4; at least 0.85 on 4 of 4 at DEPTH 6 and on
  3 of 4 at DEPTH 8.
DEPTH 16 (the long world, full training): at least 0.80 on 3 of 3.
K = 32 and K = 8 (d376's G2): targets at least 0.85 on 3 of 4, nulls at most 0.40, contexts at least 0.95, at most 16
  memories per target.
GATE: R1-R5 on 4 of 4.
go = all five. EXTENDS (DEPTH 8 claimed in Part H) = DEPTH 6 at least 0.85 on 4 of 4 and DEPTH 8 on 3 of 4.
usage: python3 choose_d381.py SCREEN_DIR  (the scratchpad's p1164, holding XPSR_*.json, gate_score.txt)"""
import json
import os
import re
import sys

import numpy as np

G = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = [105, 106, 107, 108]
reasons, missing = [], []


def load(name):
    p = os.path.join(G, name)
    if not os.path.exists(p):
        missing.append(name)
        return None
    return json.load(open(p))


def eighths(r):
    c = np.asarray(r.get("train_curve") or [], float)
    return [float(c[k * len(c) // 8:(k + 1) * len(c) // 8].mean()) for k in range(8)] if len(c) >= 8 else [0.0] * 8


def falls(r):
    e = eighths(r)
    return e[-1] < max(e) - 0.10


def locked(name):
    p = os.path.join(G, name + ".trace.npz")
    if not os.path.exists(p):
        return False
    z = np.load(p)
    pres = z["pres"]
    tr = pres[:, 5] == 1
    t, h = pres[tr, 0].astype(int), pres[tr, 3].astype(int)
    return any(len(set(h[t == k])) <= 3 for k in np.unique(t))


stable_bad = []
hist = {d: [load(f"XPSR_H{d}_{s}.json") for s in SEEDS] for d in (2, 4, 6, 8)}
for d, rs in hist.items():
    for s, r in zip(SEEDS, rs):
        if r is not None and falls(r):
            stable_bad.append(f"H{d} {s} falls")
longs = {s: load(f"XPSR_L16_{s}.json") for s in (105, 106, 107)}
for s, r in longs.items():
    if r is not None and (falls(r) or locked(f"XPSR_L16_{s}.json")):
        stable_bad.append(f"L16 {s} {'locks in' if locked(f'XPSR_L16_{s}.json') else 'falls'}")
kw = {K: [load(f"XPSR_K{K}_{s}.json") for s in SEEDS] for K in (32, 8)}
for K, rs in kw.items():
    for s, r in zip(SEEDS, rs):
        if r is not None and falls(r):
            stable_bad.append(f"K{K} {s} falls")
stable = not stable_bad
reasons.append(f"STABLE: {stable}" + (f" ({'; '.join(stable_bad)})" if stable_bad else ""))


def t(r):
    return r["eval"]["target"] if r is not None else 0.0


h2 = float(np.mean([t(r) for r in hist[2]])) >= 0.95
h4 = float(np.mean([t(r) for r in hist[4]])) >= 0.90
h6 = sum(t(r) >= 0.85 for r in hist[6]) == 4
h8 = sum(t(r) >= 0.85 for r in hist[8]) >= 3
history = h2 and h4 and h6 and h8
reasons.append(f"HISTORY: {history} (DEPTH 2 mean {np.mean([t(r) for r in hist[2]]):.3f}, DEPTH 4 mean "
               f"{np.mean([t(r) for r in hist[4]]):.3f}, DEPTH 6 {[round(t(r), 3) for r in hist[6]]}, "
               f"DEPTH 8 {[round(t(r), 3) for r in hist[8]]})")
d16 = sum(t(r) >= 0.80 for r in longs.values()) == 3
reasons.append(f"DEPTH 16: {d16} ({[round(t(r), 3) for r in longs.values()]})")


def g2(K):
    rs = kw[K]
    if any(r is None for r in rs):
        return False, "missing runs"
    tt = [t(r) for r in rs]
    nul = max(max(r["shuffled"]["target"], r["frozen"]["target"]) for r in rs)
    ctx = min(r["eval"]["context"] for r in rs)
    mem = max(max(r["memories_per_target"].values()) for r in rs)
    ok = sum(x >= 0.85 for x in tt) >= 3 and nul <= 0.40 and ctx >= 0.95 and mem <= 16
    return ok, f"targets {[round(x, 3) for x in tt]}, nulls max {nul:.2f}, contexts min {ctx:.3f}, memories max {mem}"


k32, k32s = g2(32)
k8, k8s = g2(8)
reasons.append(f"K = 32: {k32} ({k32s})")
reasons.append(f"K = 8: {k8} ({k8s})")
gate_ok, counts = False, {}
gp = os.path.join(G, "gate_score.txt")
if os.path.exists(gp):
    cur = None
    for line in open(gp):
        m = re.match(r"^== (\S+)", line)
        if m:
            cur = m.group(1)
            continue
        m = re.search(r"(R[1-5]): (\d+)/\d+ seeds pass", line)
        if m and cur == "XPSR":
            counts[m.group(1)] = int(m.group(2))
    gate_ok = len(counts) == 5 and all(v == 4 for v in counts.values())
else:
    missing.append("gate_score.txt")
reasons.append(f"GATE: {gate_ok} ({counts})")
go = stable and history and d16 and k32 and k8 and gate_ok and not missing
ext = h6 and h8
if missing:
    reasons.append(f"missing: {missing}")
extra = json.load(open(os.path.join(HERE, "..", "d377_exact_claims", "decision_d377.json")))["extra"]
extra = dict(extra, read_pool=2.0, read_floor=3.0, read_floor_source="thermal", read_value="hard", read_pool_prior=0.5,
             write_gate="bells", gate_sharpness=4.0, recency_break="clip", drift_step="rate")
out = {"arm": "XPSR", "go": bool(go), "depth8_claimed": bool(ext), "extra": extra, "reasons": reasons,
       "source": "choose_d381.py on 11.164's re-screen (DESIGN 11.164, 11.165)"}
json.dump(out, open(os.path.join(HERE, "decision_d381.json"), "w"), indent=1)
print("\n".join(reasons))
print(f"-> go {go}, arm XPSR, depth8_claimed {ext}")
