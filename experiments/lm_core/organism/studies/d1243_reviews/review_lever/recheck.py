"""Independent recheck of judge_1233 numbers from saved files (passive; reads only)."""
import json
import numpy as np

D = "/Users/parzival/workspace/foundation-runs/d1233"
LAD = "/Users/parzival/workspace/foundation-runs/d1215/runs_ks"
D1225 = "/Users/parzival/workspace/foundation-runs/d1225"
LEVER = [f"KL32_{s}_t{t}" for s in (105, 106) for t in (3, 4, 5)]
NEW = [f"HZ32_{s}_t4" for s in (105, 106)]
OLDHZ = [f"HZ32_{s}_t3" for s in (105, 106)]
OLDL = [f"L32_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
MARKS = [24, 48, 96, 160, 256, 384, 512]


def law(n):
    folder = f"{D}/runs" if n in LEVER + NEW else LAD
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{n}.json.law.json"))["checkpoints"]}


L = {n: law(n) for n in LEVER + NEW + OLDHZ + OLDL}
acc = lambda n, P: float(L[n][P]["eval"]["target"])
print("== LEARN recomputed")
asb = NEW + OLDHZ + OLDL
for P in (96, 160, 256):
    lv = [acc(n, P) for n in LEVER]
    ab = [acc(n, P) for n in asb]
    # within-seed pooled sd of as built (4 runs a seed: 3 ladder + HZ t3), as 11.233 describes; plus with t4 (5 a seed)
    def pooled(names_by_seed):
        ss, dof = 0.0, 0
        for names in names_by_seed:
            x = np.array([acc(n, P) for n in names])
            ss += ((x - x.mean()) ** 2).sum()
            dof += len(x) - 1
        return np.sqrt(ss / dof)
    p4 = pooled([[f"L32_{s}_t{t}" for t in (0, 1, 2)] + [f"HZ32_{s}_t3"] for s in (105, 106)])
    p5 = pooled([[f"L32_{s}_t{t}" for t in (0, 1, 2)] + [f"HZ32_{s}_t3", f"HZ32_{s}_t4"] for s in (105, 106)])
    pl = pooled([[f"KL32_{s}_t{t}" for t in (3, 4, 5)] for s in (105, 106)])
    se = p4 * np.sqrt(1 / 6 + 1 / 10)
    print(f"P{P}: lever mean {np.mean(lv):.4f} (sd {np.std(lv, ddof=1):.4f}), as built mean {np.mean(ab):.4f} "
          f"(sd {np.std(ab, ddof=1):.4f}); diff {np.mean(lv) - np.mean(ab):+.4f}; pooled within-seed sd as built "
          f"(4/seed) {p4:.4f}, (5/seed) {p5:.4f}, lever {pl:.4f}; se {se:.4f}; diff/se {(np.mean(lv) - np.mean(ab)) / se:+.2f}")
    for s in (105, 106):
        lvs = [acc(f"KL32_{s}_t{t}", P) for t in (3, 4, 5)]
        abs_ = [acc(n, P) for n in asb if f"_{s}_" in n]
        print(f"   seed {s}: lever {np.mean(lvs):.4f} {['%.3f' % x for x in lvs]}; as built {np.mean(abs_):.4f} "
              f"{['%.3f' % x for x in abs_]}")
print("== early checkpoints (not lined)")
for P in (24, 48):
    lv = [acc(n, P) for n in LEVER]
    ab = [acc(n, P) for n in asb]
    print(f"P{P}: lever {np.mean(lv):.4f}, as built {np.mean(ab):.4f}, diff {np.mean(lv) - np.mean(ab):+.4f}")
print("== HORIZON recomputed")
for s in (105, 106):
    v = [acc(f"KL32_{s}_t{t}", 512) for t in (3, 4, 5)]
    print(s, np.mean(v), v, [acc(f"HZ32_{s}_t{t}", 512) for t in (3, 4)])
print("== ACCEPT shares recomputed (stretch)")


def share(n, lo, hi):
    a = L[n][hi]["stats"]
    b = L[n][lo]["stats"] if lo else {"no_accept": 0, "searches": 0}
    return (a["no_accept"] - b["no_accept"]) / max(a["searches"] - b["searches"], 1)


for n in LEVER + NEW + OLDHZ:
    print(n, " ".join(f"{share(n, lo, hi):.4f}" for lo, hi in zip([0] + MARKS, MARKS)),
          " raw no_accept by stretch:",
          [int(L[n][hi]["stats"]["no_accept"] - (L[n][lo]["stats"]["no_accept"] if lo else 0)) for lo, hi in zip([0] + MARKS, MARKS)])
print("== WEAR recomputed")
for n in LEVER + NEW + OLDHZ:
    f = f"{D}/wear/W_{n}.json" if n in LEVER + NEW else f"{D1225}/W_{n}.json"
    W = json.load(open(f))
    homes = [h for h in W["homes"] if h["role"] == "filler" and h["n_eff"] >= 2000]
    rate = np.array([(h["r"] - 1.01 / h["n_eff"]) / h["n_eff"] for h in homes]) / 2.572e-5
    r = np.array([h["r"] for h in homes]); ne = np.array([h["n_eff"] for h in homes])
    print(f"{n}: homes {len(homes)} rate median {np.median(rate):+.4f} (min {rate.min():+.4f} max {rate.max():+.4f});"
          f" r*n median {np.median(r * ne):.3f} (min {np.min(r * ne):.3f}, max {np.max(r * ne):.3f});"
          f" all-role homes {len(W['homes'])}; roles {sorted(set(h['role'] for h in W['homes']))}")
    for role in ("context", "target"):
        hh = [h for h in W["homes"] if h["role"] == role]
        if hh:
            print(f"     {role}: n {len(hh)} clean median {np.median([h['clean'] for h in hh]):.4f} least "
                  f"{min(h['clean'] for h in hh):.4f} n_eff {min(h['n_eff'] for h in hh):.0f}-{max(h['n_eff'] for h in hh):.0f}")
