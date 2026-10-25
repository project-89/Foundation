#!/usr/bin/env python3
"""
d280: WHY DOES PHYSICAL SELECTION FAIL AT SIZE? THE QUICK MEASUREMENT (dev seeds, no claim)
==========================================================================================

THE QUESTION
------------
With physical selection (organism.py, selection="physical"), the organism picks the register that answers a cue by
physics alone: every register competes, and FEEDFORWARD INHIBITION (dynamics.py) holds every hidden unit back by

    inhibition = gain * crowd,      crowd = sum over ALL registers m of  max(match_m - floor, 0)

where match_m is how well register m's key matches the live sensory state (0 to 1). At width 64 with 64 registers it
works almost as well as the computed screen (0.96 against 0.99, DESIGN 11.58). At 448 registers it collapses once
many memories are stored: 24 cues give 0.79, 96 cues give chance (0.26), and nine searches in ten accept nobody
(11.58 addendum, run d279).

The suspected cause: the crowd grows with the number of stored memories until the inhibition exceeds what even the
right register's drive can overcome, so nothing lights and the "winner" is noise. That is the crowd condition of
FeedforwardScreen.lean (admitted_eq_empty_of_crowd), and the ridge window (rect_admitted_eq_singleton_iff_window)
closing as the crowd's total grows. It is untested. This script measures it.

WHAT IT MEASURES
----------------
1. `train`: grow an organism (448 registers, width 64) and teach it A_K (K cues, 96 presentations each, reward only),
   with the scale study's exact random streams (v15 scale_study.ladder). Every competition is logged:
       the crowd, split into the cue's home register, the other registers in use, and the spares;
       how many registers are lit; the winner, and whether it is the cue's home;
       the home register's live match and amplitude.
   "Home" is an oracle used only for measurement: the in-use register whose key best matches the cue's clean code.
   The organism never sees it. Checkpoints of the whole organism are saved (pickle) for the reads below.
2. `read`: take a trained organism (normally trained with the SCREEN, which files cleanly at this size: 0.97-0.99 on
   96 cues, 11.53) and read the same memory with PHYSICAL selection, logging the same quantities. This separates
   "can the physics find the right memory in a well-filed bank?" from "does physical filing make a mess while
   learning?". It also reads the arithmetic crowd (cue-pattern key matches, no dynamics) as the number of stored
   memories grows, by returning the registers of all but the first k cues to their birth keys (k = 6 ... K).

Results go to results/ as JSON. Bodies go to ~/workspace/foundation-runs/d280_bodies/ (large, not committed).
usage:
  measure.py train --seed 101 --cues 96 --selection screen [--trials N] [--checkpoints 500,1000] [--log]
  measure.py read --body PATH --seed 101 --cues 96 [--reps 4]
"""

from __future__ import annotations

import os

os.environ.setdefault("NURSERY_WIDTH", "64")            # world1 reads its width at import
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import pickle  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path[:0] = [EXPERIMENTS, os.path.join(EXPERIMENTS, "lm_core", "nursery_gate_v0")]

import numpy as np  # noqa: E402

from lm_core.organism import Organism  # noqa: E402
from lm_core.organism import keys as K  # noqa: E402
from lm_core.organism import organism as O  # noqa: E402
from lm_core.organism.substrate import LIT_THRESHOLD  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

RESULTS = os.path.join(HERE, "results")
BODIES = os.path.expanduser("~/workspace/foundation-runs/d280_bodies")
REGISTERS, WIDTH, PER_CUE, POOL = 448, 64, 96, 96
EVAL_SEED = 424242                                       # v15 test_minimal_scaffold.EVAL_SEED
FLOOR, GAIN = O.FEEDFORWARD_FLOOR, O.FEEDFORWARD_GAIN    # 0.2, 0.6: the law as built


# =====================================================================================================================
# THE QUANTITIES
# =====================================================================================================================
def live_matches(body, samples):
    """Every register's live match, exactly as the kernel computes it for the feedforward inhibition: per hidden unit
    |key row . sensory state| / (|key row| |sensory state|), averaged over the register's two units, then averaged over
    the recorded samples. samples: (time, copies, n_units). Returns one number per register."""
    keys = body.C[body.first_hidden:, :body.width]                       # (n_hidden, width)
    norms = np.linalg.norm(keys, axis=1)
    sensory = samples[:, 0, :body.width]                                 # (time, width)
    size = np.linalg.norm(sensory, axis=1)                               # (time,)
    per_unit = np.abs(sensory @ keys.T) / (norms[None, :] * size[:, None] + 1e-12)
    return per_unit.reshape(len(sensory), body.registers, -1).mean(axis=2).mean(axis=0)


def register_power(body, samples):
    """Every register's mean power (sum of |w|^2 over its units), averaged over the samples; lit = above
    LIT_THRESHOLD (both units at the switching threshold)."""
    hidden = samples[:, 0, body.first_hidden:]
    return (np.abs(hidden) ** 2).reshape(len(hidden), body.registers, -1).sum(axis=2).mean(axis=0)


def crowd_parts(match, home, in_use, floor=FLOOR):
    """The crowd (sum of max(match - floor, 0)) split into the home register, the other registers in use, and the
    spares. Also the number of registers above the floor in each group."""
    above = np.maximum(match - floor, 0.0)
    home_mask = np.zeros(len(match), dtype=bool)
    if home is not None:
        home_mask[home] = True
    used = in_use & ~home_mask
    spare = ~in_use & ~home_mask
    return {"home": float(above[home_mask].sum()), "used": float(above[used].sum()), "spare": float(above[spare].sum()),
            "n_used_above": int((above[used] > 0).sum()), "n_spare_above": int((above[spare] > 0).sum())}


def home_register(org, code):
    """Measurement oracle: the in-use register whose key best matches the cue's clean code (None if none in use)."""
    in_use = org.filing.in_use
    if not in_use.any():
        return None
    m = K.all_key_matches(org.body.C, org.body, K.cue_pattern(code, np.ones(len(code), dtype=bool)))
    m = np.where(in_use, m, -1.0)
    return int(np.argmax(m))


class Logger:
    """Wraps an organism's _compete so every competition is logged. `context` holds the current cue's clean code
    (set by the caller before each presentation)."""

    def __init__(self, org):
        self.org, self.rows, self.code, self.trial = org, [], None, -1
        original = org._compete

        def compete(cue, mask, quench, rng, first):
            state, samples = original(cue, mask, quench, rng, first)
            self.log(samples, first)
            return state, samples

        org._compete = compete

    def log(self, samples, first):
        org = self.org
        body = org.body
        match = live_matches(body, samples)
        power = register_power(body, samples)
        winner = int(np.argmax(np.abs(samples[:, 0, body.first_hidden:]).reshape(
            len(samples), body.registers, -1).mean(axis=(0, 2))))           # = Organism._winner
        home = home_register(org, self.code) if self.code is not None else None
        parts = crowd_parts(match, home, org.filing.in_use.copy())
        lit = power > LIT_THRESHOLD
        others = np.delete(match, home) if home is not None else match
        self.rows.append({
            "trial": self.trial, "first": bool(first), "in_use": int(org.filing.in_use.sum()),
            "winner": winner, "home": home, "winner_is_home": bool(home is not None and winner == home),
            "n_lit": int(lit.sum()), "home_lit": bool(home is not None and lit[home]),
            "winner_power": float(power[winner]), "home_power": None if home is None else float(power[home]),
            "home_match": None if home is None else float(match[home]),
            "best_other_match": float(others.max()), "crowd": parts,
            "inhibition": float(org.substrate.feedforward_gain * sum(parts[k] for k in ("home", "used", "spare"))),
        })


# =====================================================================================================================
# THE STATIC CROWD: cue-pattern key matches, no dynamics
# =====================================================================================================================
def static_crowd(org, world, cues):
    """For each cue: the arithmetic crowd from its clean code (full mask), split as above, with the home register
    taken as the in-use register best matching it. Also the cross-match distributions: trained keys against cues they
    do not hold, and birth (random) keys against cues."""
    body, C = org.body, org.body.C
    birth = org.filing.birth_couplings
    in_use = org.filing.in_use.copy()
    full = np.ones(body.width, dtype=bool)
    rows, cross_trained, cross_birth = [], [], []
    birth_body = copy.copy(body)
    for c in cues:
        pattern = K.cue_pattern(world.cue_codes[c], full)
        m = K.all_key_matches(C, body, pattern)
        mb = K.all_key_matches(birth, birth_body, pattern)
        home = int(np.argmax(np.where(in_use, m, -1.0))) if in_use.any() else None
        rows.append({"cue": int(c), "home": home, "home_match": None if home is None else float(m[home]),
                     **crowd_parts(m, home, in_use)})
        others = np.where(in_use)[0]
        others = others[others != home]
        cross_trained.extend(m[others].tolist())
        cross_birth.extend(mb.tolist())
    q = lambda xs: {"mean": float(np.mean(xs)), "p90": float(np.quantile(xs, 0.9)), "p99": float(np.quantile(xs, 0.99)),
                    "frac_above_floor": float(np.mean(np.asarray(xs) > FLOOR)),
                    "mean_above_floor": float(np.mean(np.maximum(np.asarray(xs) - FLOOR, 0)))} if xs else None
    return rows, {"trained_vs_other_cues": q(cross_trained), "birth_vs_cues": q(cross_birth)}


def crowd_vs_stored(org, world, cues, sizes):
    """The arithmetic crowd as the number of stored memories grows: keep the registers that hold the first k cues,
    return every other register to its birth couplings, and recompute the static crowd for those k cues."""
    out = {}
    full = np.ones(org.body.width, dtype=bool)
    homes = {}
    for c in cues:
        m = K.all_key_matches(org.body.C, org.body, K.cue_pattern(world.cue_codes[c], full))
        homes[c] = int(np.argmax(np.where(org.filing.in_use, m, -1.0)))
    for k in sizes:
        kept = {homes[c] for c in cues[:k]}
        C = org.filing.birth_couplings.copy()
        for r in kept:
            u = org.body.register_units(r)
            C[u, :] = org.body.C[u, :]
            C[:, u] = org.body.C[:, u]
        body = copy.copy(org.body)
        body.C = C
        in_use = np.zeros(org.body.registers, dtype=bool)
        in_use[list(kept)] = True
        totals = []
        for c in cues[:k]:
            m = K.all_key_matches(C, body, K.cue_pattern(world.cue_codes[c], full))
            p = crowd_parts(m, homes[c], in_use)
            totals.append([p["home"], p["used"], p["spare"]])
        t = np.asarray(totals)
        out[k] = {"home": float(t[:, 0].mean()), "used": float(t[:, 1].mean()), "spare": float(t[:, 2].mean()),
                  "registers_kept": len(kept)}
    return out


# =====================================================================================================================
# TRAIN
# =====================================================================================================================
def timing_of(args):
    """The trial's phase lengths from the command line (organism.Timing; unset = v15's)."""
    t = O.V15_TIMING
    return O.Timing(gap=args.gap_steps or t.gap, race=args.race or t.race, recall=args.recall or t.recall,
                    learn=args.learn or t.learn, record=args.record or t.record,
                    record_every=args.record_every or t.record_every, tune=args.tune or t.tune)


def train(args):
    world = make_bandit_world(args.seed, n_ladder_max=max(POOL, args.cues))
    org = Organism(world.action_codes, seed=args.seed, tag=args.cues, registers=args.registers, width=WIDTH,
                   selection=args.selection, gap=args.gap, gap_every_competition=args.gap_every,
                   feedforward_gain=args.gain, encoding_feedback=args.feedback, tuning=args.tuning,
                   timing=timing_of(args), familiarity=args.familiarity, maturity=args.maturity,
                   learning_rate=args.learning_rate or O.LEARNING_RATE, write_target=args.write_target,
                   mouth_gap=args.mouth_gap, failure_rule=args.failure_rule, collision_test=args.collision_test,
                   evidence=args.evidence)
    # the shuffled null (v15 scale_study.ladder, shuffled=True): rewards that carry no information, p 0.25 whatever
    # the answer, from their own stream
    shuffled = np.random.default_rng([args.seed, 8, args.cues]) if args.shuffled else None
    logger = Logger(org) if args.log else None
    rng = np.random.default_rng([args.seed, 7, args.cues])              # scale_study.ladder's stream
    cues = world.cues(f"A{args.cues}")
    order = [c for c in cues for _ in range(PER_CUE)]
    rng.shuffle(order)
    if args.trials:
        order_run = order[:args.trials]
    else:
        order_run = order
    checkpoints = {int(x) for x in args.checkpoints.split(",") if x} if args.checkpoints else set()
    tag = (f"{args.selection}" + ("" if args.gap == "as_built" else f"-{args.gap}") + ("-every" if args.gap_every else "")
           + ("" if args.gain == GAIN else f"-g{args.gain:g}") + ("" if args.feedback == 1.0 else f"-fb{args.feedback:g}")
           + {"computed": "", "hebbian": "-hebb", "hebbian_always": "-hebbA"}[args.tuning]
           + ("" if timing_of(args) == O.V15_TIMING else "-t" + ".".join(str(x) for x in timing_of(args)))
           + ("" if args.familiarity == "computed" else f"-f{args.familiarity}")
           + ("" if args.maturity == "count" else f"-m{args.maturity}")
           + ("" if not args.learning_rate or args.learning_rate == O.LEARNING_RATE else f"-lr{args.learning_rate:g}")
           + ("" if args.write_target == "routed" else f"-w{args.write_target}")
           + ("" if args.mouth_gap == "off" else f"-mg{args.mouth_gap}")
           + ("" if args.failure_rule == "halve" else f"-fr{args.failure_rule}")
           + ("" if args.collision_test == "median" else f"-ct{args.collision_test}")
           + ("" if args.evidence == "cusum" else f"-ev{args.evidence}")
           + ("" if args.registers == REGISTERS else f"_R{args.registers}") + ("_shuffled" if args.shuffled else "")
           + f"_A{args.cues}_{args.seed}")
    os.makedirs(BODIES, exist_ok=True)
    os.makedirs(RESULTS, exist_ok=True)
    trials, t0 = [], time.time()
    for t, c in enumerate(order_run):
        noisy, mask = world.present(c, rng, 1)
        if logger:
            logger.trial, logger.code = t, world.cue_codes[c]
        before = dict(org.filing.stats)
        reward = ((lambda a: shuffled.random() < 0.25) if shuffled is not None
                  else (lambda a, c=c: world.reward(c, a)))
        _, ok = org.learn_from_reward(noisy[0], mask[0], reward)
        st = org.filing.stats
        trials.append([int(c), int(ok), st["resets"] - before["resets"], st["no_accept"] - before["no_accept"],
                       int(org.filing.in_use.sum())])
        if t + 1 in checkpoints:
            pickle.dump(org_for_pickle(org), open(os.path.join(BODIES, f"{tag}_t{t + 1}.pkl"), "wb"))
            print(f"{tag}: checkpoint {t + 1} ({time.time() - t0:.0f}s)", flush=True)
    seconds = time.time() - t0
    out = {"seed": args.seed, "cues": args.cues, "selection": args.selection, "registers": args.registers,
           "gap": args.gap, "gap_every_competition": args.gap_every, "shuffled": args.shuffled,
           "feedforward_gain": args.gain, "encoding_feedback": args.feedback, "tuning": args.tuning,
           "timing": dict(timing_of(args)._asdict()), "familiarity": args.familiarity, "maturity": args.maturity,
           "learning_rate": args.learning_rate or O.LEARNING_RATE, "write_target": args.write_target,
           "mouth_gap": args.mouth_gap, "failure_rule": args.failure_rule, "collision_test": args.collision_test,
           "trials_run": len(order_run),
           "trials_total": len(order), "train_seconds": round(seconds, 1),
           "train_success": float(np.mean([r[1] for r in trials])),
           "trial_columns": ["cue", "rewarded", "resets", "no_accept", "in_use"], "trials": trials,
           "stats": dict(org.filing.stats), "in_use": int(org.filing.in_use.sum())}
    if len(order_run) == len(order):
        out["acc"], out["acc_per_cue"] = evaluate(org, world, cues, args.cues, reps=12)
        pickle.dump(org_for_pickle(org), open(os.path.join(BODIES, f"{tag}_final.pkl"), "wb"))
    if logger:
        out["competitions"] = logger.rows
        del org._compete                                  # back to the class method
    out["static"], out["cross_match"] = static_crowd(org, world, cues)
    name = f"train_{tag}" + (f"_t{len(order_run)}" if args.trials else "") + ".json"
    json.dump(out, open(os.path.join(RESULTS, name), "w"), indent=0)
    print(f"{tag}: done {len(order_run)} trials in {seconds:.0f}s, success {out['train_success']:.3f}, "
          f"acc {out.get('acc')}", flush=True)


def org_for_pickle(org):
    """A copy of the organism without the instance-level _compete wrapper (closures do not pickle)."""
    saved = org.__dict__.pop("_compete", None)
    try:
        return copy.deepcopy(org)
    finally:
        if saved is not None:
            org._compete = saved


def evaluate(org, world, cues, key, reps=12):
    """The frozen evaluation with v15 test_minimal_scaffold.evaluate's streams."""
    rng, dyn = np.random.default_rng([EVAL_SEED, key]), np.random.default_rng([EVAL_SEED, 2, key])
    per = {}
    for c in cues:
        noisy, mask = world.present(c, rng, reps)
        per[int(c)] = sum(int(org.respond(noisy[k], mask[k], learn=False, rng=dyn).action == world.rule[c])
                          for k in range(reps)) / reps
    return float(np.mean(list(per.values()))), per


# =====================================================================================================================
# READ: the same trained memory, read with physical selection
# =====================================================================================================================
def physical_view(org, gain=GAIN, floor=FLOOR, gap="as_built", gap_every=False):
    """A copy of a trained organism that searches with physical selection: same couplings, same filing records, same
    trajectory state; feedforward inhibition on, the clear at depth 8, every register simulated."""
    view = copy.deepcopy(org)
    view.selection = "physical"
    view.beat = False
    view.clear_depth = O.CLEAR_DEPTH["physical"]
    view.race_set = None
    view.substrate.active_registers = None
    view.substrate.feedforward_gain = gain
    view.substrate.feedforward_floor = floor
    view.search_quench = np.zeros(view.body.n_units)
    view.gap, view.gap_every_competition = gap, gap_every
    return view


def familiar_search(view, cue, mask, rng):
    """The learning-mode physical search (organism._physical_search, learn=True) WITHOUT its writes: decide familiar
    or new, quench the other side, compete, reject and re-compete up to MAX_RESETS. Returns (winner, accepted,
    resets, familiar)."""
    body, filing = view.body, view.filing
    cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
    familiar = any(filing.in_use[m] and K.key_match(body.C, body.register_units(m), body.width, cue, mask)
                   >= filing.acceptance_bar(m) for m in range(body.registers))
    branch = np.zeros(body.n_units)
    for m in range(body.registers):
        if bool(filing.in_use[m]) != familiar:
            branch[body.register_units(m)] -= O.BRANCH_QUENCH
    quench = np.zeros(body.n_units)
    _, samples = view._compete(cue[None], mask[None], quench + branch, rng, True)
    winner, resets = view._winner(samples), 0
    while True:
        if familiar:
            accepted = bool(filing.in_use[winner]) and (
                K.key_match(body.C, body.register_units(winner), body.width, cue, mask) >= filing.acceptance_bar(winner))
        else:
            accepted = not filing.in_use[winner]
        if accepted or resets >= O.MAX_RESETS:
            return winner, accepted, resets, familiar
        quench = quench.copy()
        quench[body.register_units(winner)] -= O.SEARCH_QUENCH
        resets += 1
        _, samples = view._compete(cue[None], mask[None], quench + branch, rng, False)
        winner = view._winner(samples)


def read(args):
    world = make_bandit_world(args.seed, n_ladder_max=max(POOL, args.cues))
    org = pickle.load(open(args.body, "rb"))
    cues = world.cues(f"A{args.cues}")
    out = {"body": os.path.basename(args.body), "seed": args.seed, "cues": args.cues, "reps": args.reps}
    out["static"], out["cross_match"] = static_crowd(org, world, cues)
    sizes = [k for k in (6, 12, 24, 48, 96) if k <= len(cues)]
    out["crowd_vs_stored"] = crowd_vs_stored(org, world, cues, sizes)
    view = physical_view(org, args.gain, args.floor, args.gap, args.gap_every)
    logger = Logger(view)
    rng = np.random.default_rng([EVAL_SEED, args.cues])
    dyn = np.random.default_rng([EVAL_SEED, 2, args.cues])
    reads, t0 = [], time.time()
    for c in cues:
        noisy, mask = world.present(c, rng, args.reps)
        for k in range(args.reps):
            logger.code = world.cue_codes[c]
            logger.trial = len(reads)
            r = view.respond(noisy[k], mask[k], learn=False, rng=dyn)
            row = {"cue": int(c), "mode": "eval", "register": r.register, "correct": bool(r.action == world.rule[c])}
            if args.search:
                logger.trial = len(reads) + 0.5
                w, acc, resets, fam = familiar_search(view, noisy[k], mask[k], dyn)
                row.update({"search_winner": int(w), "search_accepted": bool(acc), "search_resets": int(resets),
                            "familiar": bool(fam)})
            reads.append(row)
    out["acc_physical"] = float(np.mean([r["correct"] for r in reads]))
    out["reads"], out["competitions"] = reads, logger.rows
    out["read_seconds"] = round(time.time() - t0, 1)
    variant = f"g{args.gain}_f{args.floor}" + ("" if args.gap == "as_built" else f"_{args.gap}") + (
        "_every" if args.gap_every else "")
    out["variant"] = variant
    first = [r["correct"] for i, r in enumerate(reads) if i % args.reps == 0]
    later = [r["correct"] for i, r in enumerate(reads) if i % args.reps != 0]
    out["acc_first_read"], out["acc_later_reads"] = float(np.mean(first)), float(np.mean(later)) if later else None
    name = f"read_{os.path.basename(args.body).replace('.pkl', '')}_{variant}.json"
    json.dump(out, open(os.path.join(RESULTS, name), "w"), indent=0)
    print(f"read {os.path.basename(args.body)} {variant}: physical acc {out['acc_physical']:.3f} (first reads "
          f"{out['acc_first_read']:.3f}, later {out['acc_later_reads']}) ({out['read_seconds']}s)", flush=True)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("train")
    t.add_argument("--seed", type=int, required=True)
    t.add_argument("--cues", type=int, required=True)
    t.add_argument("--selection", choices=("screen", "physical"), required=True)
    t.add_argument("--trials", type=int, default=0)
    t.add_argument("--checkpoints", default="")
    t.add_argument("--log", action="store_true")
    t.add_argument("--registers", type=int, default=REGISTERS)
    t.add_argument("--gap", choices=("as_built", "decoupled", "spectral"), default="as_built")
    t.add_argument("--gap-every", action="store_true")
    t.add_argument("--shuffled", action="store_true")
    t.add_argument("--gain", type=float, default=GAIN, help="feedforward gain (physical selection)")
    t.add_argument("--feedback", type=float, default=1.0, help="encoding feedback gate (register -> sensory scale)")
    t.add_argument("--tuning", choices=("computed", "hebbian", "hebbian_always"), default="computed",
                   help="how keys learn (organism.py, TUNINGS)")
    t.add_argument("--familiarity", choices=("computed", "race"), default="computed")
    t.add_argument("--maturity", choices=("count", "trace"), default="count")
    t.add_argument("--learning-rate", type=float, default=0.0, help="EP write size (0 = organism.LEARNING_RATE)")
    t.add_argument("--write-target", choices=("routed", "lit"), default="routed")
    t.add_argument("--mouth-gap", choices=("off", "gap", "gap_race"), default="off")
    t.add_argument("--failure-rule", choices=("halve", "clear_when_open"), default="halve")
    t.add_argument("--collision-test", choices=("median", "accept"), default="median")
    t.add_argument("--evidence", choices=("cusum", "physical"), default="cusum")
    for name in ("gap-steps", "race", "recall", "learn", "record", "record-every", "tune"):
        t.add_argument(f"--{name}", type=int, default=0, help="phase length in steps (organism.Timing; 0 = v15)")
    r = sub.add_parser("read")
    r.add_argument("--body", required=True)
    r.add_argument("--seed", type=int, required=True)
    r.add_argument("--cues", type=int, required=True)
    r.add_argument("--reps", type=int, default=4)
    r.add_argument("--gain", type=float, default=GAIN)
    r.add_argument("--floor", type=float, default=FLOOR)
    r.add_argument("--search", action="store_true")
    r.add_argument("--gap", choices=("as_built", "decoupled", "spectral"), default="as_built")
    r.add_argument("--gap-every", action="store_true")
    args = p.parse_args()
    {"train": train, "read": read}[args.cmd](args)


if __name__ == "__main__":
    main()
