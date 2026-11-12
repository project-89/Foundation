"""11.244 control L-C2: 11.233's K-C2 (studies/d1233_keylever/check_write_keys.py, clauses A-E unchanged) with the
clause 11.233 listed and did not test (F): WHAT `write_keys` "none" DOES TO ONE LEARNING WRITE, AND THAT IT DOES
NOTHING TO A TUNING WINDOW.

A-E (no dynamics: _write is a sum on the couplings). Two organisms are built the way run_probe.py builds them (same
seed, same noise tag, the arm's configuration), one with write_keys "all" (as built) and one with "none"; a fresh pair
for every register tried. Both first take the same preparatory write as built, so the register's key rows and answers
are not zero. Then each takes the same test write under its own setting. Holds if
  A  the two organisms' couplings are identical before the test write;
  B  under "none" the register's couplings with the senses (rows and columns) are unchanged bit for bit;
  C  under "none" its couplings with the mouth and inside itself equal those under "all" bit for bit;
  D  under "all" its couplings with the senses do change;
  E  under both, no coupling outside the register's rows and columns changes.

F (added for 11.244; RUNS ORGANISM DYNAMICS: N_PREP learning presentations and one tuning window on each of two
organisms, a few seconds in all; the driver runs it under the worker cap). On identical states, one tuning call gives
the same key rows under both settings. A fresh pair, built as above. Both take the same N_PREP learning presentations
of one cue (run_probe.py's training call, Organism.learn_from_reward, from the same stated stream) with the write set to
"all", so that their states are identical and the cue's home has a key; then each is given back its own setting and
takes one tuning call (Organism._tune, the tuning window: the last competition's cue and quench, plasticity on).
Holds if
  F1 the two organisms are identical before the call (couplings, state, bells, key trace sizes, filing records and
     counters, the last competition);
  F2 after the call all of these are identical again; in particular every hidden unit's key rows (its couplings with
     the senses, both directions) are the same bit for bit under both settings;
  F3 the call changed some key row (otherwise F2 would hold for no reason: the clause would be vacuous).
usage: check_write_keys.py SNAPSHOT_STUDIES CONFIG_JSON   (exit status 0 only if A-F hold; last line L-C2 HOLDS/FAILS)"""
import json
import os
import sys

import numpy as np

N_PREP, CUE, SEED = 4, 0, 105        # F: presentations before the tuning call, the cue presented (a context), the seed


def build(rp, config, seed, write_keys):
    world, _ = rp.hw.make_history_world(seed, 8, 16, 2, width=64)
    extra = dict(config, write_keys=write_keys)
    return rp.gate.make_organism(dict(rp.hw.CORE, **extra), world, seed, 0)


def random_change(rng, n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return 0.01 * (a + a.conj().T)


def state_of(org):
    """Everything F compares: couplings, state, bells, key trace sizes, filing records and counters, last competition."""
    body, sub, filing = org.body, org.substrate, org.filing
    out = {"C": body.C.copy(), "state": np.array(sub.state, copy=True),
           "in_use": np.array(filing.in_use, copy=True), "presentations": np.array(filing.presentations, copy=True),
           "stats": np.frombuffer(repr(sorted(filing.stats.items())).encode(), dtype=np.uint8).copy()}
    if getattr(sub, "bank_state", None) is not None:
        out["bank_state"] = np.array(sub.bank_state, copy=True)
    if getattr(body, "key_weight", None) is not None:
        out["key_weight"] = np.array(body.key_weight, copy=True)
    last = getattr(org, "_last_competition", None)
    if last is not None:
        out.update({f"last_competition_{i}": np.array(x, copy=True) for i, x in enumerate(last)})
    return out


def differ(a, b):
    """The names of the parts in which two state_of() records differ (empty: identical bit for bit)."""
    return sorted(k for k in set(a) | set(b)
                  if k not in a or k not in b or a[k].shape != b[k].shape or not np.array_equal(a[k], b[k]))


def tuning_clause(rp, config):
    """F1-F3 above. Returns (holds, the line to print)."""
    orgs = {k: build(rp, config, SEED, k) for k in ("all", "none")}
    for org in orgs.values():
        world, _ = rp.hw.make_history_world(SEED, 8, 16, 2, width=64)
        rng = np.random.default_rng([1244, 2])                  # the same stated stream for both organisms
        keep, org.write_keys = org.write_keys, "all"
        for _ in range(N_PREP):                                 # run_probe.py's training call, one cue
            org.oracle_class = None
            noisy, mask = world.present(CUE, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, w=world: w.reward(CUE, a))
        org.write_keys = keep
    if getattr(orgs["all"], "_last_competition", None) is None:
        return False, "F: no competition ran in the preparation (nothing to continue): FAILS"
    before = {k: state_of(o) for k, o in orgs.items()}
    for org in orgs.values():
        org._tune(0)                                           # the argument is used only for the counters
    after = {k: state_of(o) for k, o in orgs.items()}
    body = orgs["none"].body
    senses, hidden = np.arange(body.width), np.arange(body.first_hidden, body.n_units)
    key = lambda C: np.concatenate([C[np.ix_(hidden, senses)].ravel(), C[np.ix_(senses, hidden)].ravel()])
    d1, d2 = differ(before["all"], before["none"]), differ(after["all"], after["none"])
    same_keys = bool(np.array_equal(key(after["all"]["C"]), key(after["none"]["C"])))
    changed = int(np.count_nonzero(key(after["none"]["C"]) != key(before["none"]["C"])))
    res = {"F1": not d1, "F2": not d2 and same_keys, "F3": changed > 0}
    line = ("tuning call: " + ", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items())
            + f"; identical before the call {not d1}" + (f" (differ in {d1})" if d1 else "")
            + f"; identical after it {not d2}" + (f" (differ in {d2})" if d2 else "")
            + f"; key entries the call changed {changed} of {key(before['none']['C']).size};"
            f" the tune_runs counter after it {orgs['none'].filing.stats.get('tune_runs', 0)}")
    return all(res.values()), line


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
              f" largest key change under all {float(np.abs(key(after['all']) - key(before['all'])).max()):.4f}",
              flush=True)
        ok_all &= all(res.values()) and moved > 0.0
    ok_f, line = tuning_clause(rp, config)
    print(line, flush=True)
    ok_all &= ok_f
    print("L-C2", "HOLDS" if ok_all else "FAILS")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
