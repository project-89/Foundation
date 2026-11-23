"""11.354 (a development look; not an instrument of a registered test): the depth law's probe, imported and run
unchanged, with a passive record of the organism's counters after given numbers of training sequences. No evaluation
is made at those points and nothing of the organism is touched: its counters and the number of homes in use are copied.
usage (cwd: studies/d388_vocab): run_look.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON [CHECKPOINTS]
env LOOK_SNAPS (default "384,768,1536,2560"): the sequence counts; the record goes to OUT.json.snaps.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import run_probe as rp  # noqa: E402

SNAPS = sorted({int(x) for x in os.environ.get("LOOK_SNAPS", "384,768,1536,2560").split(",") if x.strip()})
REC = {"snaps": [], "items": 0}
_attach = rp.attach_hooks


def attach_hooks(org, world, depth, n_train, rec):
    _attach(org, world, depth, n_train, rec)
    inner, per_sequence = org.learn_from_reward, depth + 1
    at = {n * per_sequence: n for n in SNAPS if n <= n_train}

    def learn_from_reward(cue, mask, is_rewarded):
        out = inner(cue, mask, is_rewarded)
        REC["items"] += 1
        if REC["items"] in at:
            REC["snaps"].append({"sequences": at[REC["items"]], "items": REC["items"],
                                 "in_use": int(org.filing.in_use.sum()), "stats": dict(org.filing.stats)})
        return out

    org.learn_from_reward = learn_from_reward


rp.attach_hooks = attach_hooks

if __name__ == "__main__":
    try:
        rp.main()
    finally:
        with open(sys.argv[4] + ".snaps.json", "w") as f:
            json.dump({"asked": SNAPS, "items": REC["items"], "snaps": REC["snaps"]}, f)
