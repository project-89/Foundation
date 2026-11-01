"""11.155 (d): continue B8 from a saved organism, optionally changed, and report whether it locks in.

Loads CKPT.pkl (probe_trace.py), applies the named change (CHANGES below; "none" continues exactly), and runs the
training inputs from the checkpoint's learning call for N_TRIALS trials (dissect.all_inputs regenerates them exactly).
Reports each trial's distinct homes and the target's reward, the first lock-in (a run of 10 or more presentations of
different cues in one register), and the target accuracy by blocks of 20 trials.
usage: python3 continue_from.py SNAPSHOT_STUDIES_DIR CKPT.pkl N_TRIALS CHANGE [OUT.json]"""
import json
import os
import pickle
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dissect  # noqa: E402

L = dissect.L


def change_none(org):
    return "unchanged"


def change_zero_state(org):
    """Probe: clear every unit's activity once at the checkpoint (a transient cause should then not recur at once)."""
    s = org.substrate
    st = np.array(s.state)
    st[:] = 0.0
    s.state = st
    return "every unit's state set to 0 once"


def change_reset_43(org):
    """Probe: clear register 43's units only, once."""
    s, b = org.substrate, org.body
    st = np.array(s.state)
    st[:, b.register_units(43)] = 0.0
    s.state = st
    return "register 43's units set to 0 once"


def change_scrub_nan(org):
    """Probe: replace every non-finite number in the state, the couplings and the bells with 0, once."""
    s, b = org.substrate, org.body
    n = 0
    for owner, name in ((s, "state"), (b, "C"), (s, "bank_state")):
        a = np.array(getattr(owner, name))
        bad = ~np.isfinite(a)
        n += int(bad.sum())
        a[bad] = 0.0
        setattr(owner, name, a)
    return f"{n} non-finite numbers set to 0 once"


def change_rate_step(org):
    """THE RATE STEP (11.145): the hidden units' own drift applied as exp(dt g) from the checkpoint on."""
    org.drift_step = org.substrate.drift_step = "rate"
    return "drift_step rate from the checkpoint"


def _reseed(org):
    tag = int(os.environ.get("RESEED", "1"))
    org.body.rng = np.random.default_rng([20261031, tag, 1])
    org.substrate.bank_rng = np.random.default_rng([20261031, tag, 2])
    return f"noise streams reseeded (tag {tag})"


def change_reseed(org):
    """Another noise stream from the same state (units and bells), the explicit step."""
    return _reseed(org)


def change_rate_reseed(org):
    """Another noise stream from the same state, with the rate step."""
    return _reseed(org) + "; " + change_rate_step(org)


CHANGES = {"none": change_none, "zero_state": change_zero_state, "reset_43": change_reset_43,
           "scrub_nan": change_scrub_nan, "rate_step": change_rate_step, "reseed": change_reseed,
           "rate_reseed": change_rate_reseed}


def main():
    studies, ckpt, n_trials, change = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    out = sys.argv[5] if len(sys.argv) > 5 else None
    hw = dissect.setup(studies)
    blob = pickle.load(open(ckpt, "rb"))
    org, world, k0 = blob["org"], blob["world"], blob["k"]
    _, fillers = hw.make_history_world(dissect.SEED, dissect.K, dissect.DEPTH, dissect.T, width=64)
    t0 = k0 // L
    ins = dissect.all_inputs(world, fillers, t0 + n_trials + 1)
    note = CHANGES[change](org)
    homes, cues, rewards = [], [], []
    _respond = org.respond

    def respond(c, m, *a, **kw):
        r = _respond(c, m, *a, **kw)
        homes.append(int(r.register))
        return r
    org.respond = respond
    k_end = (t0 + n_trials) * L
    save_at = int(os.environ.get("SAVE_AT", "-1"))       # save the organism at this learning call and stop
    for k in range(k0, k_end):
        if k == save_at:
            del org.respond
            path = ckpt.replace(".pkl", f".k{k}.pkl")
            with open(path, "wb") as fh:
                pickle.dump({"org": org, "world": world, "k": k}, fh, protocol=5)
            print(f"saved {path} at learning call {k}", flush=True)
            return
        _, cue, noisy, mask, kind, args, oc = ins[k]
        org.oracle_class = oc
        before = len(homes)
        _, rewarded = org.learn_from_reward(noisy, mask, dissect.reward_fn(world, kind, args))
        if len(homes) == before:
            homes.append(-1)
        homes[before + 1:] = []                          # one home per presentation (the first respond's)
        cues.append(cue)
        if kind == "reward_after":
            rewards.append(int(rewarded))
    del org.respond
    h, q = np.array(homes), np.array(cues)
    run, best, lock = 1, 1, None
    for i in range(1, len(h)):
        if h[i] == h[i - 1] and q[i] != q[i - 1]:
            run += 1
            if run >= 10 and lock is None:
                lock = k0 + i - run + 1
        else:
            run = 1
        best = max(best, run)
    acc = [round(float(np.mean(rewards[i:i + 20])), 2) for i in range(0, len(rewards), 20)]
    first_diff = None
    if os.environ.get("REF_CURVE"):                  # the original run's training curve: where does this run differ?
        ref = json.load(open(os.environ["REF_CURVE"]))["train_curve"]
        for j, r in enumerate(rewards):
            if t0 + j < len(ref) and int(ref[t0 + j]) != r:
                first_diff = t0 + j
                break
    res = {"ckpt": os.path.basename(ckpt), "change": change, "note": note, "from_call": k0, "trials": n_trials,
           "lock_in_at_call": lock, "longest_same_home_run": int(best), "target_acc_by_20": acc,
           "target_acc": round(float(np.mean(rewards)), 3) if rewards else None,
           "no_accept": int(org.filing.stats.get("no_accept", 0)), "first_diff_from_ref_trial": first_diff}
    print(json.dumps(res))
    if os.environ.get("DUMP_HOMES"):                 # every presentation's call, cue, home; each target's reward
        np.savez_compressed(os.environ["DUMP_HOMES"], calls=np.arange(k0, k0 + len(h)), cues=q, homes=h,
                            rewards=np.array(rewards))
    if out:
        json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
