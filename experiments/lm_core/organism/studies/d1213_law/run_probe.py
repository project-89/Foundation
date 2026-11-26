"""d1213 (DESIGN 11.213-11.214): THE DEPTH LAW'S PROBE. One run of the vocabulary world (d388, HISTORY_VOCAB) trained to
PER_COMBO trials per combination, with the whole training-budget curve read from it: at each CHECKPOINT P_k (trials
per combination, so after 16 P_k sequences) a deep copy of the organism is evaluated exactly as history_world.main
evaluates (normal, then the shuffled and frozen nulls, on the same evaluation set at every checkpoint), and the copy is
discarded. The organism being trained is never touched by a checkpoint, so the run's own JSON (OUT) is history_world's
for the same arguments, field for field but wall seconds (checked before the ladder: twin_1213.sh).

Read-only hooks on the trained organism's respond and learn_from_reward (probe_trace2.py's, studies/d378_long) record:
  every training presentation: (trial, position, cue, the race's winner, 1);
  every training target onset of every 4th trial: the rows' match vector (_gain_match), the slots' roles (0 other, 1 a
     filler home, 2 the context home, 3 the target home), the organism's own onset reading (_read_bells), the trial's
     context and target, and whether the target was rewarded;
  at each checkpoint's normal evaluation, every target onset: the match vector, the reading, the context, the target,
     the winner and the action produced; and the slots in use, the memories per target, the counters so far.
The copies are made with the hooks taken off the instance (a deep copy would keep them bound to the trained organism).

Named run_probe.py so the shared worker cap's pattern counts it (the runners' mine() lists run_probe.py).
usage (from a snapshot's studies/d388_vocab): python3 ../d1213_law/run_probe.py SEED K DEPTH OUT.json PER_COMBO
    EXTRA_JSON CHECKPOINTS   (CHECKPOINTS: comma-separated trials per combination, each below PER_COMBO, e.g. 24,48,96)
Writes OUT (history_world's JSON), OUT.law.json (the checkpoints) and OUT.trace.npz (the traces).
Optional (11.215), neither changes any output above: env PROBE_FINAL_PKL=PATH pickles the trained organism (hooks off)
before its evaluation; with it, env PROBE_CERT=1 then measures the read certificate on that pickle in this process
(studies/d1215_homeostasis/read_cert.py, OUT.cert.json)."""
import copy
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "d388_vocab"), os.path.join(HERE, "..", "d369_history"),
                os.path.join(HERE, "..", "d378_long")]
import history_world_vocab  # noqa: E402,F401  (installs the vocabulary world in history_world)
import history_world as hw  # noqa: E402
from lm_core.organism import dynamics, gate  # noqa: E402
from lm_core.organism.organism import validate_organism_config  # noqa: E402

HOOKS = ("respond", "learn_from_reward")


def cue_index(codes, cue, mask):
    c, m = np.ravel(cue), np.ravel(mask).astype(bool)
    return int(np.argmax(np.abs((np.exp(1j * (c[None, :] - codes)) * m[None, :]).sum(1))))


def onset_reading(org):
    """The organism's own reading of the bells now (as _gain_onset computes it, before the onset's own update)."""
    sub = org.substrate
    if getattr(sub, "bank_state", None) is None or not hasattr(org, "_read_bells"):
        return None
    reading = np.asarray(org._read_bells(np.abs(sub.bank_state[0])), float)
    n = float(np.linalg.norm(reading))
    return (reading / n if n > 0 else reading).astype(np.float32)


def attach_hooks(org, world, depth, n_train, rec, *, log_r0=False):
    """probe_trace2's read-only hooks, for the trained organism's training presentations only.
    When log_r0=True (E6), also records (trial, pos, home, |w0|^2, |w1|^2) on lit winners
    purely from substrate.state[0] after respond() without touching any RNG or organism state."""
    codes = np.asarray(world.cue_codes)
    R = org.body.registers
    first_hidden = org.body.first_hidden
    per_reg = (org.body.n_units - first_hidden) // R
    lit_thr = float(org.substrate.lit_threshold)
    L = depth + 1
    state = {"n": 0, "ctx_home": -1, "ctx": -1, "fill_homes": set(), "row": None}
    _respond, _learn = org.respond, org.learn_from_reward

    def respond(cue, mask, *a, **kw):
        n = state["n"]
        state["n"] += 1
        trial, pos = divmod(n, L)
        if trial >= n_train:                            # after training (the run's own evaluation): not traced
            return _respond(cue, mask, *a, **kw)
        q = cue_index(codes, cue, mask)
        reading = onset_reading(org) if (pos == depth and trial % 4 == 0) else None
        r = _respond(cue, mask, *a, **kw)
        home = int(r.register)
        rec["pres"].append((trial, pos, q, home, 1))
        if log_r0:
            w0 = org.substrate.state[0, first_hidden + home * per_reg]
            w1 = org.substrate.state[0, first_hidden + home * per_reg + 1] if per_reg >= 2 else 0j
            p0 = float(w0.real * w0.real + w0.imag * w0.imag)
            p1 = float(w1.real * w1.real + w1.imag * w1.imag)
            if p0 + p1 > lit_thr:
                rec["r0_rows"].append((trial, pos, home, p0, p1))
        if pos == 0:
            state["ctx_home"], state["ctx"], state["fill_homes"] = home, q, set()
        elif pos < depth:
            state["fill_homes"].add(home)
        else:
            state["row"] = None
            if trial % 4 == 0:
                match = np.asarray(getattr(org, "_gain_match", np.zeros(R)), float)
                role = np.zeros(R, np.int8)
                for fh in state["fill_homes"]:
                    role[fh] = 1
                if state["ctx_home"] >= 0:
                    role[state["ctx_home"]] = 2
                role[home] = 3
                row = {"trial": trial, "ctx": state["ctx"], "tgt": q, "home": home, "rewarded": -1}
                rec["train_tgt"].append(row)
                rec["train_match"].append(match.astype(np.float32))
                rec["train_roles"].append(role)
                rec["train_reading"].append(reading if reading is not None else np.zeros(0, np.float32))
                state["row"] = row
        return r

    def learn_from_reward(cue, mask, is_rewarded):
        before = state["n"]
        out = _learn(cue, mask, is_rewarded)
        if state["n"] > before and (state["n"] - 1) % L == depth and state["row"] is not None:
            state["row"]["rewarded"] = int(out[1])
        return out

    org.respond, org.learn_from_reward = respond, learn_from_reward


def max_answer_column(org):
    """The largest hidden unit's coupling column to the mouth, ||C[mouth, k]|| (11.215's H-BOUND, at every checkpoint)."""
    b = org.body
    mouth = np.asarray(org._mouth_units)
    return float(np.linalg.norm(b.C[np.ix_(mouth, np.arange(b.first_hidden, b.n_units))], axis=0).max())


def fresh_copy(org):
    """A deep copy of the organism with the instance hooks taken off (the copy uses the class's own methods)."""
    saved = {k: org.__dict__.pop(k) for k in HOOKS if k in org.__dict__}
    try:
        return copy.deepcopy(org)
    finally:
        org.__dict__.update(saved)


def evaluate_copy(ev, world, fillers, seed, combos, contexts, targets, codes, trace):
    """history_world.main's evaluation (normal, shuffled, frozen), verbatim, on the copy `ev`; the normal pass's target
    onsets are traced into `trace`. Returns (normal, shuffled, frozen, registers)."""
    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                      world.present(t, erng, 1)) for c, t in pairs]
    claims = getattr(ev, "claim_bells", 0.0) > 0.0
    claim_before = []
    R = ev.body.registers

    def evaluate(replace_bank=None, chord_class=lambda i: pairs[i][0] % 4, replace_claim=None, record=False):
        right = {"context": [], "target": [], "by_combo": {f"{c}_{t}": [] for c, t in combos}}
        filler_right = []
        registers = {cue: set() for cue in contexts + targets + fillers}
        before = []
        for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
            ev.oracle_class = None
            r = ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
            right["context"].append(world.reward(c, r.action))
            registers[c].add(int(r.register))
            ctx_home = int(r.register)
            for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
                r = ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 2 + j]))
                filler_right.append(world.reward(f, r.action))
                registers[f].add(int(r.register))
            before.append(ev.substrate.bank_state.copy())
            if claims:
                ev._claim_decay()
                claim_before.append(ev._claim.copy())
            if replace_bank is not None:
                ev.substrate.bank_state = replace_bank(i)
                if claims:
                    ev._claim = replace_claim(i)
            ev.oracle_class = chord_class(i)
            reading = onset_reading(ev) if record else None
            r = ev.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
            ok = world.reward_after(c, t, r.action)
            right["target"].append(ok)
            right["by_combo"][f"{c}_{t}"].append(ok)
            registers[t].add(int(r.register))
            if record:
                trace["match"].append(np.asarray(getattr(ev, "_gain_match", np.zeros(R)), np.float32))
                trace["reading"].append(reading if reading is not None else np.zeros(0, np.float32))
                trace["rows"].append((c, t, ctx_home, int(r.register), int(r.action), int(ok)))
        acc = {"context": float(np.mean(right["context"])), "target": float(np.mean(right["target"])),
               "by_combo": {k: float(np.mean(v)) for k, v in right["by_combo"].items()}}
        if fillers:
            acc["filler"] = float(np.mean(filler_right))
        return acc, {str(k): sorted(v) for k, v in registers.items()}, before

    normal, registers, before = evaluate(record=True)
    srng = np.random.default_rng([seed, 3326])
    shuffled_idx = srng.permutation(len(before))
    normal_claims = list(claim_before)
    shuffled, _, _ = evaluate(lambda i: before[shuffled_idx[i]].copy(), lambda i: pairs[shuffled_idx[i]][0] % 4,
                              (lambda i: normal_claims[shuffled_idx[i]].copy()) if claims else None)
    mean_state = np.mean(np.array(before), axis=0)
    mean_claim = np.mean(np.array(normal_claims), axis=0) if claims else None
    frozen, _, _ = evaluate(lambda i: mean_state.copy(), lambda i: None,
                            (lambda i: mean_claim.copy()) if claims else None)
    return normal, shuffled, frozen, registers


def main():
    seed, K, depth, out_path, per_combo = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                                           int(sys.argv[5]))
    extra_in = json.loads(sys.argv[6])
    checkpoints = sorted({int(x) for x in sys.argv[7].split(",") if x.strip()}) if len(sys.argv) > 7 else []
    if any(p <= 0 or p >= per_combo for p in checkpoints):
        raise ValueError("every checkpoint must be above 0 and below PER_COMBO")
    T = 2
    t0 = time.time()
    log_r0 = dynamics.env_bool("PROBE_LOG_R0", False)
    quiet = dynamics.env_bool("PROBE_QUIET", False)
    require_exact = dynamics.env_bool("PROBE_REQUIRE_EXACT_KERNEL", False)
    run_cert = dynamics.env_bool("PROBE_CERT", False)
    cert_strict = dynamics.env_bool("PROBE_CERT_STRICT", False)
    law_trace = dynamics.env_bool("PROBE_LAW_TRACE", False)
    final_pkl = os.environ.get("PROBE_FINAL_PKL")
    if final_pkl and final_pkl.strip().lower() in ("0", "1", "true", "false", "yes", "no", "on", "off"):
        raise ValueError(
            f"PROBE_FINAL_PKL must be a destination file path (e.g. OUT.final.pkl), not boolean flag {final_pkl!r}"
        )
    expected_pkl_path = out_path[:-len(".json")] + ".final.pkl" if out_path.endswith(".json") else out_path + ".final.pkl"
    if run_cert:
        if not final_pkl:
            final_pkl = expected_pkl_path
        elif os.path.abspath(final_pkl) != os.path.abspath(expected_pkl_path):
            raise ValueError(
                f"N3: PROBE_CERT=1 requires PROBE_FINAL_PKL ({final_pkl!r}) == expected cert pickle path ({expected_pkl_path!r})"
            )
    if require_exact:
        dynamics.enforce_exact_kernel_if_required()
    law_trace_counts: dict[str, int] = {}
    _orig_dyn_run = dynamics._run
    if law_trace:
        def _traced_dyn_run(substrate, *a, **kw):
            c = str(dynamics.substrate_bank_target(substrate))
            law_trace_counts[c] = law_trace_counts.get(c, 0) + 1
            return _orig_dyn_run(substrate, *a, **kw)
        dynamics._run = _traced_dyn_run
    rec = {"pres": [], "train_tgt": [], "train_match": [], "train_roles": [], "train_reading": [], "r0_rows": []}
    law = {"seed": seed, "K": K, "T": T, "depth": depth, "per_combo": per_combo, "checkpoints": []}
    ck_trace = {}
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    n_train = len(combos) * per_combo
    at = {len(combos) * p: p for p in checkpoints}
    holder = {}

    _make = gate.make_organism

    def make(config, world, s, tag):
        org = _make(config, world, s, tag)
        if require_exact:
            dynamics.enforce_exact_kernel_if_required(org.substrate)
        attach_hooks(org, world, depth, n_train, rec, log_r0=log_r0)
        holder["org"], holder["world"] = org, world
        return org

    gate.make_organism = make
    # history_world.main, with a checkpoint after each listed sequence count. The training loop below is main's own,
    # line for line, so the organism, its random streams and the run's JSON are main's.
    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    extra = dict(extra_in)
    validate_organism_config(extra, allow_extra_keys=("noise_tag",))
    expected_bt = extra.get("bank_target", "monopole")
    noise_tag = int(extra.pop("noise_tag", 0))
    org = gate.make_organism(dict(hw.CORE, **extra), world, seed, noise_tag)
    if not (org.bank_target == org.substrate.bank_target == expected_bt):
        raise RuntimeError(f"E2 bank_target mismatch: {org.bank_target!r} vs {expected_bt!r}")
    rng = np.random.default_rng([seed, 326])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    filler_wins = 0
    curve, split_trials = [], []
    codes = np.asarray(world.cue_codes)
    for i, (c, t) in enumerate(order):
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            filler_wins += int(org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))[1])
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        splits_before = org.filing.stats.get("context_splits", 0)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        wins["target"] += ok
        curve.append(ok)
        if org.filing.stats.get("context_splits", 0) > splits_before:
            split_trials.append(i)
        if (i + 1) in at:                                   # THE CHECKPOINT: a copy is evaluated; org is not touched
            p = at[i + 1]
            tc = time.time()
            ev = fresh_copy(org)
            tr = {"match": [], "reading": [], "rows": []}
            normal, shuffled, frozen, registers = evaluate_copy(ev, world, fillers, seed, combos, contexts, targets,
                                                                codes, tr)
            n = i + 1
            training = {k: v / n for k, v in wins.items()}
            if fillers:
                training["filler"] = filler_wins / (n * len(fillers))
            homes = sorted({int(x[3]) for x in rec["pres"]})
            law["checkpoints"].append({
                "P": p, "sequences": n, "training": training, "eval": normal, "shuffled": shuffled, "frozen": frozen,
                "memories_per_target": {str(tg): len(registers[str(tg)]) for tg in targets},
                "in_use": int(ev.filing.in_use.sum()), "homes_used": len(homes),
                "stats": dict(ev.filing.stats), "max_answer_column": max_answer_column(ev),
                "seconds": time.time() - tc, "elapsed_run": time.time() - t0})
            ck_trace[p] = tr
            if not quiet:
                print(f"checkpoint P {p}: eval {normal['target']:.4f} shuffled {shuffled['target']:.4f} frozen "
                      f"{frozen['target']:.4f} in_use {law['checkpoints'][-1]['in_use']} ({time.time() - tc:.0f}s)",
                      flush=True)
            del ev
    training = {k: v / len(order) for k, v in wins.items()}
    if fillers:
        training["filler"] = filler_wins / (len(order) * len(fillers))
    if not quiet:
        print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    stats_after_training = dict(org.filing.stats)
    if final_pkl:                                         # before its evaluation (a deep copy: org is not touched)
        import pickle
        fc = fresh_copy(org)
        if not (fc.bank_target == fc.substrate.bank_target == expected_bt):
            raise RuntimeError(f"E2 bank_target mismatch before pickle: {fc.bank_target!r} vs {expected_bt!r}")
        with open(final_pkl, "wb") as f:
            pickle.dump(fc, f, protocol=pickle.HIGHEST_PROTOCOL)
    # the run's own evaluation: main's, on the trained organism itself (as main does), traced like a checkpoint
    tr = {"match": [], "reading": [], "rows": []}
    for k in HOOKS:                                         # main's evaluation calls the class's methods (no hooks)
        org.__dict__.pop(k, None)
    if not (org.bank_target == org.substrate.bank_target == expected_bt):
        raise RuntimeError(f"E2 bank_target mismatch before eval: {org.bank_target!r} vs {expected_bt!r}")
    normal, shuffled, frozen, registers = evaluate_copy(org, world, fillers, seed, combos, contexts, targets, codes, tr)
    ck_trace[per_combo] = tr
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
    if not quiet:
        print("eval", normal["target"], "shuffled", shuffled["target"], "frozen", frozen["target"], flush=True)
    if noise_tag:
        out["noise_tag"] = noise_tag
    if law_trace or require_exact:
        import platform
        import subprocess as _sp
        try:
            import numba as _nb
            nb_ver = _nb.__version__
        except Exception:
            nb_ver = None
        try:
            import llvmlite as _ll
            ll_ver = _ll.__version__
        except Exception:
            ll_ver = None
        try:
            git_head = _sp.check_output(["git", "-C", HERE, "rev-parse", "HEAD"], text=True, stderr=_sp.DEVNULL).strip()
        except Exception:
            git_head = None
        out["runtime_record"] = {
            "resolved_kernel": dynamics.KERNEL,
            "sparse": bool(dynamics.SPARSE),
            "noise_thread": bool(dynamics.NOISE_THREAD),
            "history_vocab": os.environ.get("HISTORY_VOCAB"),
            "optimize": int(sys.flags.optimize),
            "numpy_version": np.__version__,
            "numba_version": nb_ver,
            "llvmlite_version": ll_ver,
            "machine": platform.machine(),
            "git_head": git_head,
            "law_trace_codes": dict(law_trace_counts) if law_trace else None,
        }
    with open(out_path, "w") as f:
        json.dump(out, f)
    homes = sorted({int(x[3]) for x in rec["pres"]})
    law["checkpoints"].append({
        "P": per_combo, "sequences": n_train, "training": training, "eval": normal, "shuffled": shuffled,
        "frozen": frozen, "memories_per_target": out["memories_per_target"], "in_use": out["in_use"],
        "homes_used": len(homes), "stats": stats_after_training, "max_answer_column": max_answer_column(org),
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
    if log_r0:
        r0_arr = np.array(rec["r0_rows"], dtype=np.float64) if rec["r0_rows"] else np.zeros((0, 5), dtype=np.float64)
        np.savez_compressed(out_path + ".r0.npz", r0_rows=r0_arr)
    if not quiet:
        print("law", out_path + ".law.json", "checkpoints", [c["P"] for c in law["checkpoints"]], flush=True)
    if final_pkl and run_cert:                       # optional (11.215): the read certificate measured in this process,
        try:                                         # after every output above is written (nothing above can change)
            sys.path.insert(0, os.path.join(HERE, "..", "d1215_homeostasis"))
            import read_cert
            c = read_cert.certify(out_path, rp=sys.modules[__name__])
            if law_trace and "runtime_record" in out:
                out["runtime_record"]["law_trace_codes_incl_cert"] = dict(law_trace_counts)
                with open(out_path + ".tmp", "w") as f:
                    json.dump(out, f)
                os.replace(out_path + ".tmp", out_path)
            if not quiet:
                print(f"cert: replay identical {c['replay_identical']}, bound holds {c['bound']['holds']} (max column "
                      f"{c['bound']['max_column']:.4f}), no filler lit {c['share_no_filler_lit']}, certified "
                      f"{c['share_certified']} ({c['seconds']:.0f}s)", flush=True)
        except Exception as e:                       # record cert_error explicitly (R11); raise if strict
            out["cert_error"] = repr(e)
            with open(out_path + ".tmp", "w") as f:
                json.dump(out, f)
            os.replace(out_path + ".tmp", out_path)
            print(f"cert not measured: {e!r}", flush=True)
            if cert_strict:
                raise
    if law_trace:
        dynamics._run = _orig_dyn_run


if __name__ == "__main__":
    main()
