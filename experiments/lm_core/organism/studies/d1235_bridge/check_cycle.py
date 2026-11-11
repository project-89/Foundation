"""11.235 control B-C2: WHAT `cycle` "exact" SETS ON THE STAGE-2 ARM (static; no dynamics is run).
Two organisms are built the way run_probe.py builds them (same seed, noise tag 0): FCXP0KS as built (no `cycle` key)
and FCXP0KSE = FCXP0KS + "cycle": "exact". Holds if
  A  as built: cycle None, a presentation is 33 time units, the bells' held factor is 2 (the calibrated constants);
  B  exact: cycle "exact", a presentation is the cycle's own 35 time units ((100 + 800 + 200 + 800 + 2 x 800) x 0.01)
     and the held factor is 35/19 (11.209);
  C  both use v15's timing (gap 100, race 800, tune 200, recall 800, learn 800 steps);
  D  the two organisms' couplings are identical at birth (the cycle changes no coupling by itself);
  E  the bank's slow-average rate, set per presentation, differs by the ratio 33/35.
usage: check_cycle.py SNAPSHOT_STUDIES CONFIG_JSON   (exit status 0 only if A-E hold)"""
import json
import os
import sys

import numpy as np


def main():
    studies, config_path = sys.argv[1:3]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    config = json.load(open(config_path))
    config.pop("noise_tag", None)
    if "cycle" in config:
        print("the configuration already holds a cycle key")
        print("B-C2 FAILS")
        return 1
    world, _ = rp.hw.make_history_world(105, 8, 16, 2, width=64)
    built = rp.gate.make_organism(dict(rp.hw.CORE, **config), world, 105, 0)
    world, _ = rp.hw.make_history_world(105, 8, 16, 2, width=64)
    exact = rp.gate.make_organism(dict(rp.hw.CORE, **dict(config, cycle="exact")), world, 105, 0)
    t = exact.timing
    steps = (t.gap, t.race, t.tune, t.recall, t.learn)
    rb, re_ = built.substrate.bank_adapt_rate, exact.substrate.bank_adapt_rate
    res = {
        "A": built.cycle is None and built._p_tu == 33.0 and built._adapt_held == 2.0,
        "B": exact.cycle == "exact" and abs(exact._p_tu - 35.0) < 1e-12 and abs(exact._adapt_held - 35.0 / 19.0) < 1e-12,
        "C": steps == (100, 800, 200, 800, 800) and tuple(built.timing) == tuple(exact.timing),
        "D": bool(np.array_equal(built.body.C, exact.body.C)),
        "E": abs(re_ / rb - 33.0 / 35.0) < 1e-12,
    }
    print(f"as built: cycle {built.cycle}, presentation {built._p_tu} TU, held factor {built._adapt_held}")
    print(f"exact: cycle {exact.cycle}, presentation {exact._p_tu} TU, held factor {exact._adapt_held:.6f}")
    print(f"steps (gap, race, tune, recall, learn) {steps}; slow-average rates {rb:.8f} and {re_:.8f}")
    print(", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items()))
    ok = all(res.values())
    print("B-C2", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
