"""d385 (DESIGN 11.189): whether the fresh-seed claims run goes with FCX (XPSR + family credit), from 11.184's and
11.185's development runs, by 11.164's lines unchanged (11.185), before any fresh-seed result exists. Writes
decision_d385.json.

STABLE (every run): no lock-in (no training trial whose presentations all went to three or fewer homes, where a trace
  exists) and no late fall (the last eighth of training within 0.10 of the best eighth).
HISTORY: the mean over seeds 105-108 at least 0.95 at DEPTH 2 and 0.90 at DEPTH 4; at least 0.85 on 4 of 4 at DEPTH 6 and
  on 3 of 4 at DEPTH 8 (noise tag 0: 11.184's runs on 105 and 106, 11.185's on 107 and 108).
DEPTH 16 (the long world, full training; 11.184): at least 0.80 on 4 of 4 (11.185: "here on 4 of 4").
K = 32 and K = 8 (d376's G2): targets at least 0.85 on 3 of 4, nulls at most 0.40, contexts at least 0.95, at most 16
  memories per target.
GATE (11.184): R1-R5 on 4 of 4.
go = all five. EXTENDS (DEPTH 8 claimed in Part H) = DEPTH 6 at least 0.85 on 4 of 4 and DEPTH 8 on 3 of 4.
usage: python3 choose_d385.py P1184_DIR P1185_DIR"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P84, P85 = sys.argv[1], sys.argv[2]
SEEDS = (105, 106, 107, 108)
missing = []


def load(path):
    if not os.path.exists(path):
        missing.append(os.path.basename(path))
        return None
    return json.load(open(path))


def eighths(r):
    c = np.asarray(r.get("train_curve", []), float)
    return [float(x.mean()) for x in np.array_split(c, 8)] if len(c) else [0.0]


def falls(r):
    e = eighths(r)
    return e[-1] < max(e) - 0.10


def locked(path):
    p = path + ".trace.npz"
    if not os.path.exists(p):
        return False
    pres = np.load(p)["pres"]
    tr = pres[:, 5] == 1
    t, h = pres[tr, 0].astype(int), pres[tr, 3].astype(int)
    return any(len(set(h[t == k])) <= 3 for k in np.unique(t))


def hist_path(d, s):
    if d == 8 and s in (105, 106):
        return os.path.join(P84, f"FC_H8_{s}_t0.json")
    return os.path.join(P85, f"FCX_H{d}_{s}.json")


reasons, stable_bad = [], []
hist = {d: [load(hist_path(d, s)) for s in SEEDS] for d in (2, 4, 6, 8)}
for d, rs in hist.items():
    for s, r in zip(SEEDS, rs):
        if r is not None and falls(r):
            stable_bad.append(f"H{d} {s} falls")
longs = {s: load(os.path.join(P84, f"FC_L16_{s}.json")) for s in SEEDS}
for s, r in longs.items():
    if r is not None and (falls(r) or locked(os.path.join(P84, f"FC_L16_{s}.json"))):
        stable_bad.append(f"L16 {s} {'locks in' if locked(os.path.join(P84, f'FC_L16_{s}.json')) else 'falls'}")
kw = {K: [load(os.path.join(P85, f"FCX_K{K}_{s}.json")) for s in SEEDS] for K in (32, 8)}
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
d16 = sum(t(r) >= 0.80 for r in longs.values()) == 4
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
gp = os.path.join(P84, "gate_score.txt")
if os.path.exists(gp):
    cur = None
    for line in open(gp):
        m = re.match(r"^== (\S+)", line)
        if m:
            cur = m.group(1)
            continue
        m = re.search(r"(R[1-5]): (\d+)/\d+ seeds pass", line)
        if m and cur == "FCX":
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
             write_gate="bells", gate_sharpness=4.0, recency_break="clip", drift_step="rate", family_credit="answer")
out = {"arm": "FCX", "go": bool(go), "depth8_claimed": bool(ext), "extra": extra, "reasons": reasons,
       "source": "choose_d385.py on 11.184's and 11.185's development runs (DESIGN 11.185, 11.189)"}
json.dump(out, open(os.path.join(HERE, "decision_d385.json"), "w"), indent=1)
print("\n".join(reasons))
print(f"-> go {go}, arm FCX, depth8_claimed {ext}")
