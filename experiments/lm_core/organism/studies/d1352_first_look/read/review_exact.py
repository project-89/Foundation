"""Read-only. Exact split of measure_first's 'none lit' outcomes into (a) none lit already at the recall's end and
(b) lit at the recall's end, none after the two learning runs (the moved address), at each checkpoint.
Basis (organism.py at d7c904a06, effective settings of the six organisms):
  - with measure_first, _idle_learn runs on a training item iff _ep_measure did not run, i.e. iff the trial's own search
    accepted nothing, or it accepted and no register was lit at the recall's end;
  - no_accept counts every learning search that accepted nothing: the trial's own, and the sibling recruit and split
    searches (recruit_none = a recruit that accepted nothing; a split search that ran and bore no home);
  - checkpoints 24..160 are read from the evaluated copy: their cycle_idle_learns include the evaluation's
    3 x 384 x 33 = 38016 idle runs (checked on arm B: trial idle = avoid_writes + no_accept at every checkpoint).
Also: recall-end 'more than one lit' >= lit_writes_multi - outcome_lit_multi (a weaken read sees the outcome's state)."""
import json

D = "/Users/parzival/workspace/foundation-runs/d1352/runs"
EVAL = 3 * 384 * 33
for n in [f"{a}107_t{t}" for a in "BF" for t in (0, 1, 2)]:
    L = json.load(open(f"{D}/{n}.json.law.json"))["checkpoints"]
    print(n)
    for c in L:
        s = c["stats"]
        g = lambda k: s.get(k, 0)
        idle = g("cycle_idle_learns") - (EVAL if c["P"] < 256 else 0)
        extra = g("searches") - 0
        splits, born_split = g("context_splits"), g("born_split")
        if n.startswith("B"):
            print(f"   P {c['P']:3d}: trial idle {idle}, avoid_writes + no_accept {g('avoid_writes') + g('no_accept')}, "
                  f"none lit (recall end = outcome) {g('outcome_lit_none')}, more than one {g('outcome_lit_multi')}")
            continue
        X = g("recruit_none") + (splits - born_split)
        n_rec = idle - (g("no_accept") - X)
        moved = g("outcome_lit_none") - n_rec
        rmulti = g("lit_writes_multi") - g("outcome_lit_multi")
        print(f"   P {c['P']:3d}: trial idle {idle}, no_accept {g('no_accept')}, recruit_none {g('recruit_none')}, splits {splits} (born {born_split}); "
              f"none lit at the recall's end {n_rec}; outcome none {g('outcome_lit_none')} -> moved to none {moved} (draft's bound "
              f"{g('outcome_lit_none') - g('lit_writes_none')}); recall-end more-than-one >= {rmulti}; outcome more-than-one {g('outcome_lit_multi')}")
