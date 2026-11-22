# Post hoc counts for the read of 11.343 (DESIGN 11.346). Passive: reads stored outputs only, runs no dynamics.
# Not an instrument of the test; nothing here is a verdict.
import json, sys
import numpy as np
R = "/Users/parzival/workspace/foundation-runs"
SEEDS = (2301, 2302, 2303, 2304)
KEYS = ("novelty_races", "no_accept", "cycle_idle_tunes", "cycle_idle_learns", "born_open", "born_race",
        "born_novelty", "born_recruit", "recruits_new", "recruits_existing", "recruit_none", "sibling_failures",
        "family_fail", "searches", "tune_runs")
def load(arm, seed):
    base = f"{R}/d1343/runs/RT64_{seed}" if arm == "RT" else f"{R}/d1331/runs/RP64_{seed}"
    out = json.load(open(base + ".json"))
    pm = json.load(open(base + ".pm.json"))
    return base, out, pm
print("1. Evaluation errors at each checkpoint (16 combinations x 24 = 384 evaluation items a run)")
N = 384
def ck(arm, seed):
    base = f"{R}/d1343/runs/RT64_{seed}" if arm == "RT" else f"{R}/d1331/runs/RP64_{seed}"
    return {int(c["P"]): c for c in json.load(open(base + ".json.law.json"))["checkpoints"]}
tot = {}
for seed in SEEDS:
    rp, rt = ck("RP", seed), ck("RT", seed)
    cells = []
    for P in (120, 192, 256):
        per = len(rp[P]["eval"]["by_combo"]) * 24
        assert per == N and len(rt[P]["eval"]["by_combo"]) * 24 == N
        wa = N - rp[P]["eval"]["target"] * N
        wb = N - rt[P]["eval"]["target"] * N
        assert abs(wa - round(wa)) < 1e-6 and abs(wb - round(wb)) < 1e-6
        wa, wb = int(round(wa)), int(round(wb))
        t = tot.setdefault(P, [0, 0])
        t[0] += wa
        t[1] += wb
        cells.append(f"{P}: stored {wa} wrong, one turn {wb} wrong ({wb - wa:+d})")
    print(f"   {seed}: " + "; ".join(cells))
for P in (120, 192, 256):
    a_, b_ = tot[P]
    print(f"   all four at {P}: stored {a_} wrong of {4*N} ({1e2*a_/(4*N):.2f}%), one turn {b_} wrong of {4*N} ({1e2*b_/(4*N):.2f}%)")
print("2. Counters, stored pacemaker run -> one-turn run")
for k in KEYS:
    cells = []
    for seed in SEEDS:
        a = load("RP", seed)[2]["counters"]["stats"].get(k, 0)
        b = load("RT", seed)[2]["counters"]["stats"].get(k, 0)
        cells.append(f"{a} -> {b}")
    print(f"   {k:20s} " + "   ".join(cells))
cells = []
for seed in SEEDS:
    cells.append(f"{load('RP', seed)[1]['in_use']} -> {load('RT', seed)[1]['in_use']}")
print(f"   {'in_use at the end':20s} " + "   ".join(cells))
print("3. Items with a held window on the one-turn runs (items record)")
for seed in SEEDS:
    z = np.load(f"{R}/d1343/runs/RT64_{seed}.json.items.npz")
    held, over, extra, nov = z["held"], z["over"], z["extra"], z["novelty"]
    n = len(held)
    dh = np.diff(np.concatenate([[0], held])) if held[-1] >= held.max() and np.all(np.diff(held) >= 0) else held
    do = np.diff(np.concatenate([[0], over])) if np.all(np.diff(over) >= 0) else over
    de = np.diff(np.concatenate([[0], extra])) if np.all(np.diff(extra) >= 0) else extra
    dn = np.diff(np.concatenate([[0], nov])) if np.all(np.diff(nov) >= 0) else nov
    idx = np.nonzero(do > 0)[0]
    q = [int(np.sum(idx < b)) for b in (64, 2080, 26624, 124800, 199680, n)]
    print(f"   {seed}: items {n}; items with a held window {len(idx)} ({1e2*len(idx)/n:.4f}%), windows {int(do.sum())}; "
          f"first on item {int(idx[0]) if len(idx) else None}, last on item {int(idx[-1]) if len(idx) else None}; "
          f"cumulative by item 64, 2080, 26624, 124800, 199680, end: {q}; "
          f"items with a further window {int(np.sum(de > 0))} ({1e2*np.sum(de > 0)/n:.2f}%); items with a novelty race {int(np.sum(dn > 0))}")
print("4. Elapsed and steps")
for seed in SEEDS:
    t = json.load(open(f"{R}/d1343/runs/RT64_{seed}.turn.json"))
    steps = round(t["elapsed"] / t["dt"])
    heldw = t["report"]["held"]
    ab = t["as_built"]
    hs = sum(v * ab[k.split(",")[0]] for k, v in heldw.items())
    cyc = t["report"]["lengths"]["cycle"]
    print(f"   {seed}: steps {steps}, timed {t['timed_steps']}, held windows {heldw} = {hs} steps "
          f"(timed + held = {t['timed_steps'] + hs}; share {1e2*hs/steps:.4f}%); steps per item {steps/t['trials']:.2f}; "
          f"cycle mean {cyc['mean']:.2f} cv {cyc['cv']:.4f}")
for seed in SEEDS:
    base, out, pm = load("RP", seed)
    rep = pm["report"]
    print(f"   stored {seed}: held {rep.get('held')}; cycles {rep.get('cycles')}; lengths keys {sorted(rep.get('lengths', {}).keys())[:12]}")
print("5. Added after the review of the draft (the reviewer's counts, made again here)")
EDGES = [0, 2080, 124800, 199680, 266240]
def by_stretch(idx):
    return [int(np.sum((idx >= a) & (idx < b))) for a, b in zip(EDGES, EDGES[1:])]
for seed in SEEDS:
    base, out, pm = load("RT", seed)
    st = pm["counters"]["stats"]
    held = pm["report"]["held"]
    ident = st["novelty_races"] - st["cycle_idle_tunes"] - st["born_novelty"]
    z = np.load(base + ".json.items.npz")
    over = np.diff(np.concatenate([[0], z["over"]]))
    hi = np.flatnonzero(over > 0)
    pres = np.load(base + ".json.trace.npz")["pres"]
    assert len(pres) == len(over)
    home = pres[:, 3]
    _, first = np.unique(home, return_index=True)
    first = np.sort(first)
    two = hi[over[hi] == 2]
    one = hi[over[hi] == 1]
    print(f"   {seed}: novelty races - items with nothing accepted - homes born through a novelty race = "
          f"{st['novelty_races']} - {st['cycle_idle_tunes']} - {st['born_novelty']} = {ident}; held 'race, extra' {held.get('race, extra', 0)}; "
          f"held 'learn' {held.get('learn', 0)}")
    print(f"      items with a held window by stretch (first 2,080; to 120; 120 to 192; 192 to 256): {by_stretch(hi)} of {len(hi)}; "
          f"items with one held window {len(one)}, with two {len(two)}; held items whose home register appears there for the first time: "
          f"{int(np.sum(np.isin(hi, first)))} (of them with two held windows: {int(np.sum(np.isin(two, first)))})")
    print(f"      registers that serve as a home at least once: {len(first)}; first appearances by stretch: {by_stretch(first)}")
for seed in SEEDS:
    base, out, pm = load("RP", seed)
    h = pm["report"]["held"]
    steps = 266240 * 3500
    print(f"   stored {seed}: held windows {h} = {h['gap']*100 + h['race']*800 + h.get('tune', 0)*200} steps at their as-built lengths "
          f"({(h['gap']*100 + h['race']*800 + h.get('tune', 0)*200)/266240:.1f} per item)")
print("6. The paired differences at 192 and 256, in items of 384, and their statistics")
import math
def stats(d):
    n = len(d); m = sum(d) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1))
    return m, sd / math.sqrt(n)
for P in (192, 256):
    d = []
    for seed in SEEDS:
        rp, rt = ck("RP", seed), ck("RT", seed)
        d.append(round((rt[P]["eval"]["target"] - rp[P]["eval"]["target"]) * 384))
    m, se = stats([x / 384 for x in d])
    print(f"   at {P}: differences in items {d}; mean {m:+.5f}, standard error {se:.5f}; mean/se {m/se:+.2f}; "
          f"mean + 2.3534 se {m + 2.3534*se:+.5f}; mean - 2.3534 se {m - 2.3534*se:+.5f}")
m256 = -10 / 1536
print(f"   the mean at 256 over the standard error at 192: {m256 / stats([4/384, 4/384, -5/384, -1/384])[1]:+.2f}")
from math import comb
p = sum(comb(72, k) for k in range(41, 73)) / 2 ** 72
print(f"   41 or more of 72 errors on one side by chance: {p:.3f}")
