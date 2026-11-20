"""d1338 (DESIGN 11.338): THE DEPTH LAW'S PROBE WITH THE LIFE FED AS A STREAM. This is studies/d1213_law/run_probe.py
with one change: the training loop does not call the organism once per item. It is a generator, `life`, that yields one
Turn each time the organism asks (Organism.live) and is sent that turn's result. Everything else is run_probe's own,
imported and not copied: the hooks, the checkpoint copies, the evaluation with its nulls, the outputs. The body of
`life` is run_probe.main's loop line for line, each call of learn_from_reward turned into a yield.
The evaluations (checkpoints and the run's own) stay calls from outside: the evaluation fork is not part of this step.

usage (from a snapshot's studies/d388_vocab): python3 ../d1338_stream/run_stream.py SEED K DEPTH OUT.json PER_COMBO
    EXTRA_JSON [CHECKPOINTS]        (run_probe.py's arguments)
env PROBE_FINAL_PKL=PATH   pickles the trained organism before its evaluation, as run_probe does
env STREAM_FLIP=N          the negative control: the world's answer on turn N (counted from 0) is inverted, so the life
                           must differ from the unflipped one (twin_stream.py must then say FAILS)
Writes OUT, OUT.law.json and OUT.trace.npz exactly as run_probe.py does (no certificate)."""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import run_probe as rp  # noqa: E402  (its imports install the vocabulary world)
from lm_core.organism.organism import Turn  # noqa: E402

gate, hw = rp.gate, rp.hw


def main():
    seed, K, depth, out_path, per_combo = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                                           int(sys.argv[5]))
    extra_in = json.loads(sys.argv[6])
    checkpoints = sorted({int(x) for x in sys.argv[7].split(",") if x.strip()}) if len(sys.argv) > 7 else []
    if any(p <= 0 or p >= per_combo for p in checkpoints):
        raise ValueError("every checkpoint must be above 0 and below PER_COMBO")
    flip = int(os.environ["STREAM_FLIP"]) if os.environ.get("STREAM_FLIP") else None
    T = 2
    t0 = time.time()
    rec = {"pres": [], "train_tgt": [], "train_match": [], "train_roles": [], "train_reading": []}
    law = {"seed": seed, "K": K, "T": T, "depth": depth, "per_combo": per_combo, "checkpoints": []}
    ck_trace = {}
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    n_train = len(combos) * per_combo
    at = {len(combos) * p: p for p in checkpoints}

    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    extra = dict(extra_in)
    noise_tag = int(extra.pop("noise_tag", 0))
    org = gate.make_organism(dict(hw.CORE, **extra), world, seed, noise_tag)
    rp.attach_hooks(org, world, depth, n_train, rec)
    rng = np.random.default_rng([seed, 326])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0, "filler": 0}
    curve, split_trials = [], []
    codes = np.asarray(world.cue_codes)
    asked = {"n": 0}

    def answer(f):                                          # the world's answer; STREAM_FLIP inverts one turn's
        n = asked["n"]
        asked["n"] += 1
        return (lambda a: not f(a)) if n == flip else f

    def life():                                             # run_probe.main's loop; each learn_from_reward is a yield
        for i, (c, t) in enumerate(order):
            org.oracle_class = None
            noisy, mask = world.present(c, rng, 1)
            wins["context"] += int((yield Turn(noisy[0], mask[0], answer(lambda a, c=c: world.reward(c, a))))[1])
            for f in fillers:
                noisy, mask = world.present(f, rng, 1)
                wins["filler"] += int((yield Turn(noisy[0], mask[0], answer(lambda a, f=f: world.reward(f, a))))[1])
            org.oracle_class = c % 4
            noisy, mask = world.present(t, rng, 1)
            splits_before = org.filing.stats.get("context_splits", 0)
            ok = int((yield Turn(noisy[0], mask[0], answer(lambda a, c=c, t=t: world.reward_after(c, t, a))))[1])
            wins["target"] += ok
            curve.append(ok)
            if org.filing.stats.get("context_splits", 0) > splits_before:
                split_trials.append(i)
            if (i + 1) in at:                               # THE CHECKPOINT: a copy is evaluated; org is not touched
                p = at[i + 1]
                tc = time.time()
                ev = rp.fresh_copy(org)
                tr = {"match": [], "reading": [], "rows": []}
                normal, shuffled, frozen, registers = rp.evaluate_copy(ev, world, fillers, seed, combos, contexts,
                                                                       targets, codes, tr)
                n = i + 1
                training = {k: wins[k] / n for k in ("context", "target")}
                if fillers:
                    training["filler"] = wins["filler"] / (n * len(fillers))
                homes = sorted({int(x[3]) for x in rec["pres"]})
                law["checkpoints"].append({
                    "P": p, "sequences": n, "training": training, "eval": normal, "shuffled": shuffled,
                    "frozen": frozen,
                    "memories_per_target": {str(tg): len(registers[str(tg)]) for tg in targets},
                    "in_use": int(ev.filing.in_use.sum()), "homes_used": len(homes),
                    "stats": dict(ev.filing.stats), "max_answer_column": rp.max_answer_column(ev),
                    "seconds": time.time() - tc, "elapsed_run": time.time() - t0})
                ck_trace[p] = tr
                print(f"checkpoint P {p}: eval {normal['target']:.4f} ({time.time() - tc:.0f}s)", flush=True)
                del ev

    turns = org.live(life())                                # THE ONE CHANGE: the organism asks; nothing calls it per item
    assert turns == len(order) * (len(fillers) + 2), (turns, len(order), len(fillers))
    training = {k: wins[k] / len(order) for k in ("context", "target")}
    if fillers:
        training["filler"] = wins["filler"] / (len(order) * len(fillers))
    print(f"trained {training} in {turns} turns ({time.time() - t0:.0f}s)", flush=True)
    stats_after_training = dict(org.filing.stats)
    final_pkl = os.environ.get("PROBE_FINAL_PKL")
    if final_pkl:
        import pickle
        with open(final_pkl, "wb") as f:
            pickle.dump(rp.fresh_copy(org), f, protocol=pickle.HIGHEST_PROTOCOL)
    tr = {"match": [], "reading": [], "rows": []}
    for k in rp.HOOKS:                                      # the run's own evaluation calls the class's methods
        org.__dict__.pop(k, None)
    normal, shuffled, frozen, registers = rp.evaluate_copy(org, world, fillers, seed, combos, contexts, targets, codes,
                                                           tr)
    ck_trace[per_combo] = tr
    # from here to the end: run_probe.main's own lines (the outputs), copied by a script and not retyped
    keep = ("context_splits", "context_mismatches", "recruits_new", "recruits_existing", "recruit_none",
            "context_depressions", "phys_gate_opened", "in_use_checked", "in_use_cache_mismatch", "outcome_lit",
            "outcome_lit_other", "outcome_lit_multi", "outcome_lit_none", "merges",
            "in_use_from_trace", "split_no_room", "split_kept_cut", "evictions",
            "carved_events", "no_accept", "novelty_races", "sibling_failures", "sibling_new", "sibling_existing",
            "sibling_none", "born_race", "born_novelty", "born_recruit", "born_split", "guard_family", "guard_spare",
            "guard_waits", "guard_unlit", "family_up", "family_down", "family_fail", "family_unsure")
    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra, "training": training,
           "eval": normal, "shuffled": shuffled, "frozen": frozen, "registers": registers,
           "memories_per_target": {str(tg): len(registers[str(tg)]) for tg in targets},
           "in_use": int(org.filing.in_use.sum()),
           "stats": {k: v for k, v in stats_after_training.items() if k in keep},
           "train_curve": curve, "split_trials": split_trials,
           "seconds": time.time() - t0, "depth": depth, "fillers": fillers,
           "filler_actions": [int(world.rule[f]) for f in fillers]}
    print("eval", normal["target"], "shuffled", shuffled["target"], "frozen", frozen["target"], flush=True)
    if noise_tag:
        out["noise_tag"] = noise_tag
    with open(out_path, "w") as f:
        json.dump(out, f)
    homes = sorted({int(x[3]) for x in rec["pres"]})
    law["checkpoints"].append({
        "P": per_combo, "sequences": n_train, "training": training, "eval": normal, "shuffled": shuffled,
        "frozen": frozen, "memories_per_target": out["memories_per_target"], "in_use": out["in_use"],
        "homes_used": len(homes), "stats": stats_after_training, "max_answer_column": rp.max_answer_column(org),
        "seconds": None, "elapsed_run": time.time() - t0})
    law["noise_tag"] = noise_tag
    with open(out_path + ".law.json", "w") as f:
        json.dump(law, f)
    def stack(rows):                                        # rows of one length (a missing reading is NaN-padded)
        if not rows:
            return np.zeros((0, 0), np.float32)
        n = max(len(r) for r in rows)
        out_ = np.full((len(rows), n), np.nan, np.float32)
        for k, r in enumerate(rows):
            out_[k, :len(r)] = r
        return out_

    arrays = {"pres": np.array(rec["pres"], np.int32),
              "train_tgt": np.array([[r["trial"], r["ctx"], r["tgt"], r["home"], r["rewarded"]] for r in rec["train_tgt"]],
                                    np.int32),
              "train_match": stack(rec["train_match"]),
              "train_roles": np.array(rec["train_roles"], np.int8),
              "train_reading": stack(rec["train_reading"]),
              "meta": np.array([seed, K, depth, per_combo, noise_tag], np.int64),
              "checkpoints": np.array(sorted(ck_trace), np.int64)}
    for p, tr in ck_trace.items():
        arrays[f"ck{p}_match"] = stack(tr["match"])
        arrays[f"ck{p}_reading"] = stack(tr["reading"])
        arrays[f"ck{p}_rows"] = np.array(tr["rows"], np.int32)     # (context, target, context home, winner, action, ok)
    np.savez_compressed(out_path + ".trace.npz", **arrays)
    print("law", out_path + ".law.json", "checkpoints", [c["P"] for c in law["checkpoints"]], flush=True)


if __name__ == "__main__":
    main()
