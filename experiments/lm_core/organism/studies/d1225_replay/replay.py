"""11.225: THE REPLAY TOOL (Michael's ruling of 2026-11-10: evaluation-only replays and short passes on COPIES of saved
organisms; a replay must reproduce a recorded evaluation exactly before any use is read). Works on one run of the
depth law's probe (studies/d1213_law/run_probe.py): RUN.json, RUN.final.pkl (the trained organism, pickled before the
run's own evaluation) and RUN.json.trace.npz. Nothing is written to the run's folder; the pickle is only read.

MODES
  eval    THE CONTROL. The run's own final evaluation (run_probe.evaluate_copy's normal pass, the same presentations and
          streams) on a fresh unpickle. Identical = every row (context, target, context home, winner, action, ok) equals
          the trace's ck{PER_COMBO}_rows.
  plain   A SHORT LEARNING PASS on a fresh unpickle, no hooks: run_probe.main's training loop line for line, PASS trials
          per combination, order and presentations from a NEW stated stream default_rng([seed, 1225, 1]) (the run's own
          training stream was not saved). Records per presentation: trial, position, cue, action, rewarded, the filing
          counters; and at the end a hash of the couplings, the state, the bells, the key trace and the filing records.
  hooked  The same pass with READ-ONLY hooks on _compete, _run_gap and _finish_search (instance attributes; they call
          the class's methods unchanged, draw no random number and write nothing to the organism). Records every race
          (first or not, its winner, every register's mean amplitude over the recorded samples as _winner computes it,
          every register's amplitude before the race and after the gap, every register's key match with the presented
          cue, the quench) and every search's end (winner, accepted, familiar).
  compare THE HOOK CONTROL: the plain and the hooked pass agree on every presentation row and every final hash.
usage: replay.py eval|plain|hooked RUN_DIR NAME SNAPSHOT_STUDIES OUT_PREFIX [PASS_PER_COMBO]
       replay.py compare OUT_PREFIX"""
import hashlib
import json
import os
import pickle
import sys
import time

import numpy as np

STREAM = 1225
COUNTERS = ("searches", "no_accept", "novelty_races", "familiar", "carved_events", "resets", "guard_unlit")


def load(run_dir, name, studies):
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp                                   # its imports install the vocabulary world
    r = json.load(open(f"{run_dir}/{name}.json"))
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    world, fillers = rp.hw.make_history_world(seed, K, depth, 2, width=64)
    with open(f"{run_dir}/{name}.final.pkl", "rb") as f:
        ev = pickle.load(f)
    return rp, r, world, fillers, ev


def digest(ev):
    """Hashes of everything the pass can change: couplings, state, bells, key trace, filing records, counters."""
    def h(x):
        return hashlib.sha256(np.ascontiguousarray(np.asarray(x)).tobytes()).hexdigest()
    sub, body, filing = ev.substrate, ev.body, ev.filing
    out = {"C": h(body.C), "state": h(sub.state), "in_use": h(filing.in_use), "presentations": h(filing.presentations),
           "stats": hashlib.sha256(repr(sorted(filing.stats.items())).encode()).hexdigest(), "elapsed": repr(float(getattr(sub, "elapsed", 0.0)))}
    if getattr(sub, "bank_state", None) is not None:
        out["bank_state"] = h(sub.bank_state)
    if getattr(body, "key_weight", None) is not None:
        out["key_weight"] = h(body.key_weight)
    return out


def eval_rows(rp, r, world, fillers, ev):
    """run_probe.evaluate_copy's NORMAL pass, verbatim (the same streams); returns its rows."""
    hw = rp.hw
    seed, K = int(r["seed"]), int(r["K"])
    contexts, targets = list(range(K)), list(range(K, K + 2))
    combos = [(c, t) for c in contexts for t in targets]
    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                      world.present(t, erng, 1)) for c, t in pairs]
    claims = getattr(ev, "claim_bells", 0.0) > 0.0
    rows = []
    for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
        ev.oracle_class = None
        res = ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
        ctx_home = int(res.register)
        for j, (fn, fm) in enumerate(fp):
            ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 2 + j]))
        if claims:
            ev._claim_decay()
        ev.oracle_class = c % 4
        rp.onset_reading(ev)
        res = ev.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
        rows.append((c, t, ctx_home, int(res.register), int(res.action), int(world.reward_after(c, t, res.action))))
    return np.asarray(rows, int)


def mode_eval(run_dir, name, studies, out):
    t0 = time.time()
    rp, r, world, fillers, ev = load(run_dir, name, studies)
    rows = eval_rows(rp, r, world, fillers, ev)
    tz = np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)
    want = np.asarray(tz[f"ck{int(r['per_combo'])}_rows"]).astype(int)
    same = bool(rows.shape == want.shape and np.array_equal(rows, want))
    res = {"name": name, "rows": int(len(rows)), "identical": same,
           "mismatched_rows": int((rows != want).any(axis=1).sum()) if rows.shape == want.shape else None,
           "seconds": time.time() - t0}
    json.dump(res, open(out + ".eval.json", "w"), indent=1)
    np.save(out + ".eval_rows.npy", rows)
    print(f"{name}: eval replay identical {same} ({res['seconds']:.0f}s)", flush=True)


def attach(ev, rec, cur):
    """READ-ONLY hooks. Each calls the organism's own method with the same arguments and returns its result; the hook
    only reads (state, couplings, filing records) and appends to `rec`."""
    from lm_core.organism import keys
    body = ev.body
    fh, R = body.first_hidden, body.registers
    per = (body.n_units - fh) // R
    compete, run_gap, finish = ev._compete, ev._run_gap, ev._finish_search     # the class's methods, bound

    def amp(x):                                              # per register, as _winner averages it
        return np.abs(np.asarray(x)[..., fh:]).reshape(-1, R, per).mean(axis=(0, 2)).astype(np.float32)

    def hooked_gap(rng):
        out = run_gap(rng)
        cur["gap"] = amp(ev.substrate.state)
        return out

    def hooked_compete(cue, mask, quench, rng, first):
        before = amp(ev.substrate.state)
        cur["gap"] = None
        out = compete(cue, mask, quench, rng, first)
        a = amp(out[1])
        w = int(np.argmax(a))
        c1, m1 = np.ravel(cue), np.ravel(mask).astype(bool)
        match = keys.all_key_matches(body.C, body, keys.cue_pattern(c1, m1)).astype(np.float32)
        gap = cur["gap"] if cur["gap"] is not None else np.full(R, np.nan, np.float32)
        rec["race"].append((cur["pres"], int(bool(first)), w, int(ev.filing.in_use[w]), int(cur["gap"] is not None)))
        rec["race_f"].append((float(match[w]), float(ev.filing.acceptance_bar(w))))
        rec["amp"].append(a)
        rec["before"].append(before)
        rec["gap"].append(gap)
        rec["match"].append(match)
        rec["quench"].append(np.asarray(quench, float)[fh:].reshape(R, per).mean(axis=1).astype(np.float32))
        return out

    def hooked_finish(winner, accepted, quench, samples, resets, familiar):
        rec["search"].append((cur["pres"], int(winner), int(bool(accepted)), int(bool(familiar)), int(resets),
                              int(ev.filing.in_use[int(winner)]), len(rec["race"])))
        return finish(winner, accepted, quench, samples, resets, familiar)

    ev._run_gap, ev._compete, ev._finish_search = hooked_gap, hooked_compete, hooked_finish


def mode_pass(run_dir, name, studies, out, per_combo, hooked):
    t0 = time.time()
    rp, r, world, fillers, ev = load(run_dir, name, studies)
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    contexts, targets = list(range(K)), list(range(K, K + 2))
    combos = [(c, t) for c in contexts for t in targets]
    start = digest(ev)
    rec = {k: [] for k in ("race", "race_f", "amp", "before", "gap", "match", "quench", "search")}
    cur = {"pres": -1, "gap": None}
    if hooked:
        attach(ev, rec, cur)
    pres = []

    def present(trial, pos, cue, is_rewarded):
        cur["pres"] = len(pres)
        noisy, mask = world.present(cue, rng, 1)
        action, rewarded = ev.learn_from_reward(noisy[0], mask[0], is_rewarded)[:2]
        pres.append((trial, pos, cue, int(action), int(rewarded), int(bool(ev.last_search_accepted)))
                    + tuple(int(ev.filing.stats.get(k, 0)) for k in COUNTERS))

    # run_probe.main's training loop, line for line (history_world.main's own), with the new stated stream
    rng = np.random.default_rng([seed, STREAM, 1])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    for i, (c, t) in enumerate(order):
        ev.oracle_class = None
        present(i, 0, c, lambda a, c=c: world.reward(c, a))
        for j, f in enumerate(fillers):
            present(i, 1 + j, f, lambda a, f=f: world.reward(f, a))
        ev.oracle_class = c % 4
        present(i, depth, t, lambda a, c=c, t=t: world.reward_after(c, t, a))
        if (i + 1) % 32 == 0:
            print(f"{name}: {i + 1} of {len(order)} trials ({time.time() - t0:.0f}s)", flush=True)
    for k in ("_run_gap", "_compete", "_finish_search"):
        ev.__dict__.pop(k, None)
    tag = "hooked" if hooked else "plain"
    arrays = {"pres": np.asarray(pres, int), "counters": np.asarray(COUNTERS)}
    if hooked:
        arrays.update(race=np.asarray(rec["race"], int), race_f=np.asarray(rec["race_f"], np.float32),
                      search=np.asarray(rec["search"], int),
                      **{k: np.asarray(rec[k], np.float32) for k in ("amp", "before", "gap", "match", "quench")})
    np.savez_compressed(f"{out}.{tag}.npz", **arrays)
    json.dump({"name": name, "mode": tag, "per_combo": per_combo, "trials": len(order), "presentations": len(pres),
               "stream": [seed, STREAM, 1], "start": start, "end": digest(ev), "seconds": time.time() - t0},
              open(f"{out}.{tag}.json", "w"), indent=1)
    print(f"{name}: {tag} pass done, {len(pres)} presentations ({time.time() - t0:.0f}s)", flush=True)


def mode_compare(out):
    a, b = np.load(out + ".plain.npz"), np.load(out + ".hooked.npz")
    ja, jb = json.load(open(out + ".plain.json")), json.load(open(out + ".hooked.json"))
    res = {"pres_identical": bool(a["pres"].shape == b["pres"].shape and np.array_equal(a["pres"], b["pres"])),
           "start_identical": ja["start"] == jb["start"], "end_identical": ja["end"] == jb["end"],
           "end_differs_in": sorted(k for k in ja["end"] if ja["end"][k] != jb["end"].get(k)),
           "changed_by_pass": sorted(k for k in ja["start"] if ja["start"][k] != ja["end"].get(k))}
    res["hooks_read_only"] = bool(res["pres_identical"] and res["start_identical"] and res["end_identical"])
    json.dump(res, open(out + ".compare.json", "w"), indent=1)
    print(f"{os.path.basename(out)}: hook control {'HOLDS' if res['hooks_read_only'] else 'FAILS'} "
          f"(rows {res['pres_identical']}, start {res['start_identical']}, end {res['end_identical']}; "
          f"the pass changed {res['changed_by_pass']})", flush=True)


def main():
    mode = sys.argv[1]
    if mode == "compare":
        return mode_compare(sys.argv[2])
    run_dir, name, studies, out = sys.argv[2:6]
    per_combo = int(sys.argv[6]) if len(sys.argv) > 6 else 16
    if mode == "eval":
        return mode_eval(run_dir, name, studies, out)
    if mode in ("plain", "hooked"):
        return mode_pass(run_dir, name, studies, out, per_combo, mode == "hooked")
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
