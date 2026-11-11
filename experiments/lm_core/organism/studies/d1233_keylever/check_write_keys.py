"""11.233 control K-C2: WHAT `write_keys` "none" DOES TO ONE LEARNING WRITE (no dynamics is run).
Two organisms are built the way run_probe.py builds them (same seed, same noise tag, the arm's configuration), one
with write_keys "all" (as built) and one with "none"; a fresh pair for every register tried. Both first take the same
preparatory write as built, so the register's key rows and answers are not zero. Then each takes the same test write
under its own setting. Holds if
  A  the two organisms' couplings are identical before the test write;
  B  under "none" the register's couplings with the senses (rows and columns) are unchanged bit for bit;
  C  under "none" its couplings with the mouth and inside itself equal those under "all" bit for bit;
  D  under "all" its couplings with the senses do change;
  E  under both, no coupling outside the register's rows and columns changes.
usage: check_write_keys.py SNAPSHOT_STUDIES CONFIG_JSON   (exit status 0 only if A-E hold on every register tried)"""
import json
import os
import sys

import numpy as np


def build(rp, config, seed, write_keys):
    world, _ = rp.hw.make_history_world(seed, 8, 16, 2, width=64)
    extra = dict(config, write_keys=write_keys)
    return rp.gate.make_organism(dict(rp.hw.CORE, **extra), world, seed, 0)


def random_change(rng, n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return 0.01 * (a + a.conj().T)


def main():
    studies, config_path = sys.argv[1:3]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    config = json.load(open(config_path))
    config.pop("noise_tag", None)
    rng = np.random.default_rng([1233, 2])
    ok_all = True
    for register in (0, 7, 127):
        orgs = {k: build(rp, config, 105, k) for k in ("all", "none")}   # a fresh pair for every register tried
        width, first = orgs["all"].body.width, orgs["all"].body.first_hidden
        senses, mouth = np.arange(width), np.arange(width, 2 * width)
        units = orgs["all"].body.register_units(register)
        n = first + len(units)
        prep, test = random_change(rng, n), random_change(rng, n)
        for org in orgs.values():
            keep, org.write_keys = org.write_keys, "all"
            org._write(register, prep)
            org.write_keys = keep
        before = {k: o.body.C.copy() for k, o in orgs.items()}
        for org in orgs.values():
            org._write(register, test)
        after = {k: o.body.C for k, o in orgs.items()}
        rest = np.ones(before["all"].shape, bool)
        rest[units, :] = False
        rest[:, units] = False
        key = lambda C: np.concatenate([C[np.ix_(units, senses)].ravel(), C[np.ix_(senses, units)].ravel()])
        ans = lambda C: np.concatenate([C[np.ix_(units, mouth)].ravel(), C[np.ix_(mouth, units)].ravel(),
                                        C[np.ix_(units, units)].ravel()])
        res = {
            "A": bool(np.array_equal(before["all"], before["none"])),
            "B": bool(np.array_equal(key(after["none"]), key(before["none"]))),
            "C": bool(np.array_equal(ans(after["none"]), ans(after["all"]))),
            "D": bool(np.abs(key(after["all"]) - key(before["all"])).max() > 0.0),
            "E": bool(all(np.array_equal(after[k][rest], before[k][rest]) for k in orgs)),
        }
        moved = float(np.abs(ans(after["none"]) - ans(before["none"])).max())
        print(f"register {register}: " + ", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items())
              + f"; key rows nonzero before {bool(np.abs(key(before['none'])).max() > 0)};"
              f" largest change of an answer or own coupling under none {moved:.4f};"
              f" largest key change under all {float(np.abs(key(after['all']) - key(before['all'])).max()):.4f}")
        ok_all &= all(res.values()) and moved > 0.0
    print("K-C2", "HOLDS" if ok_all else "FAILS")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
