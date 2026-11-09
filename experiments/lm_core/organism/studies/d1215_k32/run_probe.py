"""11.215 PG (DESIGN 11.215, the physics gate at K = 32): THE K = 32 PROBE.

One run of the K-context world exactly as studies/d326_context_scale/context_world_k.py runs it (the script of the
K = 32 guards). Its JSON (OUT) is that script's for the same arguments, field for field but wall seconds (checked on a
smoke before any gate run). Read-only records besides:
  - every training presentation: (trial, position (0 the context, 1 the target), cue, the race's winner, rewarded,
    slots in use after the presentation's learning, respond calls in the presentation);
  - the normal evaluation's every target onset: the rows' match vector (_gain_match) and (context, target, context
    home, winner, action, ok), as the depth law's probe records them (studies/d1213_law/run_probe.py).
A hook on the instance's respond reads the winner (learn_from_reward calls self.respond once per presentation). It is
taken off before the evaluation, which calls the class's own methods as the script does. Reading filing.in_use (a plain
array) changes nothing.
Optional: env PROBE_FINAL_PKL=PATH pickles a deep copy of the trained organism (hooks off) before its evaluation.
Named run_probe.py so the shared worker cap's pattern counts it.
usage (from a snapshot's studies/d385_fcx_claims, where the guards ran):
    python3 ../d1215_k32/run_probe.py SEED K OUT.json PER_COMBO EXTRA_JSON [TARGETS]
Writes OUT (context_world_k's JSON), OUT.trace.npz and OUT.probe.json (the probe's own summary)."""
import copy
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")), os.path.join(HERE, "..", "d326_context_scale")]
import context_world_k as cwk  # noqa: E402  (CORE and EVAL_PER_COMBO, the script's own)
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

CORE, EVAL_PER_COMBO = cwk.CORE, cwk.EVAL_PER_COMBO


def max_answer_column(org):
    """The largest hidden unit's coupling column to the mouth, ||C[mouth, k]|| (11.215's H-BOUND)."""
    b = org.body
    mouth = np.asarray(org._mouth_units)
    return float(np.linalg.norm(b.C[np.ix_(mouth, np.arange(b.first_hidden, b.n_units))], axis=0).max())


def main(seed, K, out_path, per_combo, extra, T=2):
    t0 = time.time()
    world = make_context_world_k(seed, K, T, width=64)
    extra = dict(extra)
    noise_tag = int(extra.pop("noise_tag", 0))          # d343: another noise stream for the same body (0: as before)
    org = gate.make_organism(dict(CORE, **extra), world, seed, noise_tag)
    R = org.body.registers
    rng = np.random.default_rng([seed, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    curve, split_trials = [], []          # output only (d333): each training target's outcome; the trials that split
    # probe: the race's winner of each training presentation, read by a hook on the instance's respond
    rec = {"pres": [], "calls": 0, "winner": -1}
    _respond = org.respond

    def respond(cue, mask, *a, **kw):
        r = _respond(cue, mask, *a, **kw)
        if rec["calls"] == 0:
            rec["winner"] = int(r.register)
        rec["calls"] += 1
        return r

    org.respond = respond
    for i, (c, t) in enumerate(order):
        org.oracle_class = None                       # class_chord (11.121, oracle scaffold): no chord at a context
        noisy, mask = world.present(c, rng, 1)
        rec["calls"], rec["winner"] = 0, -1
        okc = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        wins["context"] += okc
        rec["pres"].append((i, 0, c, rec["winner"], okc, int(org.filing.in_use.sum()), rec["calls"]))
        org.oracle_class = c % 4                      # the class of this pair's context (read only with class_chord)
        noisy, mask = world.present(t, rng, 1)
        splits_before = org.filing.stats.get("context_splits", 0)
        rec["calls"], rec["winner"] = 0, -1
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        rec["pres"].append((i, 1, t, rec["winner"], ok, int(org.filing.in_use.sum()), rec["calls"]))
        wins["target"] += ok
        curve.append(ok)
        if org.filing.stats.get("context_splits", 0) > splits_before:
            split_trials.append(i)
    training = {k: v / len(order) for k, v in wins.items()}
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    stats_after_training = dict(org.filing.stats)
    org.__dict__.pop("respond", None)                 # probe: hook off; the evaluation calls the class's method
    final_pkl = os.environ.get("PROBE_FINAL_PKL")     # probe: the trained organism, pickled before its evaluation
    if final_pkl:                                     # (a deep copy: org is not touched)
        with open(final_pkl, "wb") as f:
            pickle.dump(copy.deepcopy(org), f, protocol=pickle.HIGHEST_PROTOCOL)
    max_col = max_answer_column(org)

    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]

    claims = getattr(org, "claim_bells", 0.0) > 0.0
    claim_before = []
    tr = {"match": [], "rows": []}                    # probe: the normal evaluation's target onsets

    def evaluate(replace_bank=None, chord_class=lambda i: pairs[i][0] % 4, replace_claim=None, trace=None):
        right = {"context": [], "target": [], "by_combo": {f"{c}_{t}": [] for c, t in combos}}
        registers = {cue: set() for cue in contexts + targets}
        before = []
        for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
            org.oracle_class = None
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
            right["context"].append(world.reward(c, r.action))
            registers[c].add(int(r.register))
            ctx_home = int(r.register)
            before.append(org.substrate.bank_state.copy())
            if claims:                                    # claim_bells (11.123): the claim bells are bells too
                org._claim_decay()
                claim_before.append(org._claim.copy())
            if replace_bank is not None:
                org.substrate.bank_state = replace_bank(i)
                if claims:
                    org._claim = replace_claim(i)
            org.oracle_class = chord_class(i)
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
            ok = world.reward_after(c, t, r.action)
            if trace is not None:                         # probe: read only
                trace["match"].append(np.array(getattr(org, "_gain_match", np.zeros(R)), np.float32))
                trace["rows"].append((c, t, ctx_home, int(r.register), int(r.action), int(ok)))
            right["target"].append(ok)
            right["by_combo"][f"{c}_{t}"].append(ok)
            registers[t].add(int(r.register))
        acc = {"context": float(np.mean(right["context"])), "target": float(np.mean(right["target"])),
               "by_combo": {k: float(np.mean(v)) for k, v in right["by_combo"].items()}}
        return acc, {str(k): sorted(v) for k, v in registers.items()}, before

    normal, registers, before = evaluate(trace=tr)
    srng = np.random.default_rng([seed, 3326])
    shuffled_idx = srng.permutation(len(before))
    normal_claims = list(claim_before)
    shuffled, _, _ = evaluate(lambda i: before[shuffled_idx[i]].copy(), lambda i: pairs[shuffled_idx[i]][0] % 4,
                              (lambda i: normal_claims[shuffled_idx[i]].copy()) if claims else None)
    mean_state = np.mean(np.array(before), axis=0)
    mean_claim = np.mean(np.array(normal_claims), axis=0) if claims else None
    frozen, _, _ = evaluate(lambda i: mean_state.copy(), lambda i: None,
                            (lambda i: mean_claim.copy()) if claims else None)
    keep = ("context_splits", "context_mismatches", "recruits_new", "recruits_existing", "recruit_none",
            "context_depressions", "phys_gate_opened", "in_use_checked", "in_use_cache_mismatch", "outcome_lit",
            "outcome_lit_other", "outcome_lit_multi", "outcome_lit_none", "merges",
            "in_use_from_trace", "split_no_room", "split_kept_cut", "evictions")
    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra, "training": training,
           "eval": normal, "shuffled": shuffled, "frozen": frozen, "registers": registers,
           "memories_per_target": {str(t): len(registers[str(t)]) for t in targets},
           "in_use": int(org.filing.in_use.sum()),
           "stats": {k: v for k, v in stats_after_training.items() if k in keep},
           "train_curve": curve, "split_trials": split_trials,
           "seconds": time.time() - t0}
    print("eval", normal, "shuffled", shuffled["target"], "frozen", frozen["target"], flush=True)
    if noise_tag:
        out["noise_tag"] = noise_tag
    with open(out_path, "w") as f:
        json.dump(out, f)
    # probe: the records and a summary, written after the script's own output
    pres = np.array(rec["pres"], np.int32)
    np.savez_compressed(out_path + ".trace.npz", pres=pres, rows=np.array(tr["rows"], np.int32),
                        match=np.array(tr["match"], np.float32),
                        meta=np.array([seed, K, T, per_combo, noise_tag, R], np.int64))
    summary = {"run": os.path.basename(out_path), "registers": int(R), "presentations": int(len(pres)),
               "one_respond_each": bool(len(pres) and (pres[:, 6] == 1).all()),
               "max_in_use_training": int(pres[:, 5].max()) if len(pres) else None,
               "in_use_end_training": int(pres[-1, 5]) if len(pres) else None,
               "in_use_end": out["in_use"], "max_answer_column": max_col,
               "final_pkl": final_pkl or None, "seconds": time.time() - t0}
    with open(out_path + ".probe.json", "w") as f:
        json.dump(summary, f, indent=1)
    print("probe", json.dumps(summary), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]),
         int(sys.argv[6]) if len(sys.argv) > 6 else 2)
