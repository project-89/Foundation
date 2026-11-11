"""11.236: THE PACEMAKER'S WIRING INTO THE ORGANISM, AT BIRTH (static; no dynamics is run).
Organisms are built the way run_probe.py builds them (seed 105, noise tag 0) from the stage-2 configuration:
  E   FCXP0KSE = FCXP0KS + "cycle": "exact"                          (no pacemaker)
  T   E + "pacemaker": 64, "pacemaker_noise": false                  (the twin)
  N   E + "pacemaker": 64                                            (the noisy pacemaker)
Holds if
  W-A  E has no pacemaker, and its _clocked returns None for every window name;
  W-B  T and N hold a pacemaker of 64 units on the organism's own timing (a cycle of 3,500 steps), T's without
       noise and N's with it;
  W-C  the three organisms are identical at birth: the couplings, the state, and the position of the body's and
       the bank's random streams (building a pacemaker draws nothing from the organism's streams);
  W-D  a pacemaker is refused without the cycle "exact" (as built, and "uniform"), with fewer than 2 units, and
       with a number of units that is not whole;
  W-E  T's _clocked gives one cycle its as-built lengths in order (gap 100; race 600 + 200; tune 200; recall
       600 + 200; learn 600 + 200 twice), and None for a further race;
  W-F  N survives a pickle round trip (gate.restart's way) with its pacemaker's units, phase and stream intact.
What this does NOT check: any window of a running organism. The twin (T equals E bit for bit on a run) and a noisy
run's counts need dynamics and are run only when workers are free.
usage: check_wiring.py SNAPSHOT_STUDIES CONFIG_JSON   (exit status 0 only if W-A to W-F hold)"""
import json
import os
import pickle
import sys

import numpy as np


def stream(generator):
    return json.dumps(generator.bit_generator.state, sort_keys=True, default=str)


def main():
    studies, config_path = sys.argv[1:3]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    config = json.load(open(config_path))
    config.pop("noise_tag", None)
    assert "cycle" not in config and "pacemaker" not in config

    def build(**more):
        world, _ = rp.hw.make_history_world(105, 8, 16, 2, width=64)
        return rp.gate.make_organism(dict(rp.hw.CORE, **dict(config, **more)), world, 105, 0)

    def refused(**more):
        try:
            build(**more)
        except ValueError:
            return True
        return False

    E = build(cycle="exact")
    T = build(cycle="exact", pacemaker=64, pacemaker_noise=False)
    N = build(cycle="exact", pacemaker=64)
    names = ("gap", "race", "tune", "recall", "learn")
    res = {"W-A": E.pacemaker is None and E._pacemaker is None and all(E._clocked(n) is None for n in names)}
    pt, pn = T._pacemaker, N._pacemaker
    res["W-B"] = (pt is not None and pn is not None and (T.pacemaker, N.pacemaker) == (64, 64)
                  and (pt.units, pn.units) == (64, 64) and (pt.noise, pn.noise) == (False, True)
                  and pt.cycle_steps == pn.cycle_steps == 3500 and tuple(T.timing) == tuple(E.timing))

    def same_birth(a, b):
        return (np.array_equal(a.body.C, b.body.C) and np.array_equal(a.substrate.state, b.substrate.state)
                and stream(a.body.rng) == stream(b.body.rng)
                and stream(a.substrate.bank_rng) == stream(b.substrate.bank_rng))

    res["W-C"] = bool(same_birth(E, T) and same_birth(E, N))
    res["W-D"] = (refused(pacemaker=64) and refused(cycle="uniform", pacemaker=64)
                  and refused(cycle="exact", pacemaker=1) and refused(cycle="exact", pacemaker=64.5))
    pt.begin()
    lengths = [T._clocked(n) for n in ("gap", "race", "tune", "recall", "learn", "learn")]
    extra = T._clocked("race")
    res["W-E"] = (lengths == [(100, 0), (600, 200), (200, 0), (600, 200), (600, 200), (600, 200)]
                  and extra is None and pt.cycles == 1 and pt.held == {"race": 1})
    pn.begin()
    first = N._clocked("gap")
    copy = pickle.loads(pickle.dumps(N))
    pc = copy._pacemaker
    res["W-F"] = bool(pc is not None and np.array_equal(pc.zr, pn.zr) and np.array_equal(pc.zi, pn.zi)
                      and pc.phase == pn.phase and pc.position == pn.position == 1
                      and copy._clocked("race") == N._clocked("race"))
    print(f"T's first cycle: {lengths}; a further race: {extra}")
    print(f"N's first gap: {first[0]} steps; the round trip's race and the original's agree: {res['W-F']}")
    print(", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items()))
    ok = all(res.values())
    print("the wiring's static check", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
