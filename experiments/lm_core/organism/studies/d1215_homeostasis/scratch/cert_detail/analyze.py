"""analyze.py DETAIL.json ...: per owner recall, does a second lit slot explain the weak-winner tail?
Groups: a slot other than the winner lit at the winner's weakest moment ("at min"), or at the window's end ("at end").
Per group: count, the winner's smallest power P_rec (5/50%), the certified share, the smallest margin; the other lit
slots' training roles (context, filler, target, unused); and among the uncertified recalls, how many have a second slot
lit at the minimum."""
import collections
import json
import sys

import numpy as np

NAMES = {0: "context", 1: "filler", 2: "target", -1: "unused"}


def pct(a, q):
    return float(np.percentile(a, q)) if len(a) else float("nan")


for path in sys.argv[1:]:
    o = json.load(open(path))
    d = o["detail"]
    print(f"== {o['run']}: depth {o['depth']}, {len(d)} owner recalls, certified {o['share_certified']:.3f}, "
          f"replay identical {o['replay_identical']}, P_5 {o['winner_power_5pct']:.3f}")
    for key, label in (("lit_at_min_other", "second slot lit at the winner's weakest moment"),
                       ("end_lit_other", "second slot lit at the window's end")):
        for has in (True, False):
            g = [x for x in d if bool(x[key]) == has]
            P = np.array([x["P_rec"] for x in g])
            cert = np.mean([x["certified"] for x in g]) if g else float("nan")
            mm = min((x["margin"] for x in g), default=float("nan"))
            print(f"  {label}: {'yes' if has else 'no '} n {len(g):3d}  P_rec 5/50% {pct(P, 5):6.3f} / {pct(P, 50):6.3f}"
                  f"  certified {cert:.3f}  smallest margin {mm:8.2f}")
        rkey = {"lit_at_min_other": "lit_at_min_roles", "end_lit_other": "end_lit_other_roles"}[key]
        roles = collections.Counter(NAMES[r] for x in d for r in x[rkey])
        print(f"    roles of the other lit slots: {dict(roles)}")
    unc = [x for x in d if not x["certified"]]
    print(f"  uncertified recalls {len(unc)}: with a second slot lit at the minimum {sum(bool(x['lit_at_min_other']) for x in unc)},"
          f" at the end {sum(bool(x['end_lit_other']) for x in unc)}")
    for x in sorted(unc, key=lambda x: x["margin"])[:8]:
        print(f"    row {x['row']:3d} unit {x['unit']} winner {x['winner']:3d} P_rec {x['P_rec']:.3f} (start "
              f"{x['winner_power_start']:.3f}, end {x['winner_power_end']:.3f}) t_min {x['t_min']}/{x['n_samples']}"
              f" margin {x['margin']:.2f}; at min {list(zip(x['lit_at_min_other'], [NAMES[r] for r in x['lit_at_min_roles']]))};"
              f" other max power {x['other_max_power_pre']:.3f} (slot {x['other_max_slot_pre']}, "
              f"{NAMES[o['roles'].get(str(x['other_max_slot_pre']), -1)]})")
    # the strongest other slot before a filler lights, by role, in the bottom decile of P_rec
    P = np.array([x["P_rec"] for x in d])
    lo = [x for x in d if x["P_rec"] <= pct(P, 10)]
    r2 = collections.Counter(NAMES[o["roles"].get(str(x["other_max_slot_pre"]), -1)] for x in lo)
    print(f"  bottom decile of P_rec (n {len(lo)}): strongest other slot's role {dict(r2)}; its power 50% "
          f"{pct([x['other_max_power_pre'] for x in lo], 50):.3f}; with a second slot lit at the minimum "
          f"{sum(bool(x['lit_at_min_other']) for x in lo)}")
