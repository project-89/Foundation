"""
THE GATE
========

The Gate is the test battery the organism is judged on. This file is the whole of it: how an organism is taught,
how it is tested, the parts (one organism living through a sequence of tests, fresh organisms on single tests), and
the frozen scoring rules that turn the numbers into pass/fail rungs.

It is the port of the v15 research code's `v15/gate_life.py` (plus the helpers it borrowed from
`test_minimal_scaffold.py`), rewritten to drive the clean `Organism` through its public API directly. Nothing here
imports the v15 folder. `tests/test_harness_twin.py` proves the port exact: for the same organism configuration and
seeds it returns, record for record, what v15's harness returns.


AN ORGANISM IS A CONFIG
-----------------------

Every function that makes an organism takes `config`, a plain dict of `Organism` keyword arguments, for example

    {"selection": "screen", "beat": True}                       the unified organism (16 registers, width 16)
    {"selection": "screen", "registers": 64}                    the screen at 64 registers
    {"selection": "physical", "registers": 64, "width": 64}     physical selection at width 64

(`width` defaults to 16; the worlds are built at the config's width.) Which organism a published result belongs to is
then simply which dict it was made with; there are no arm names.


WHAT THE ORGANISM IS TAUGHT WITH: REWARD ALONE
----------------------------------------------

One trial is one noisy presentation of one cue and one action; the world says right or wrong, nothing else. That is
exactly `Organism.learn_from_reward`, so `train` just calls it. (v15's harness also had a "supervised" protocol in
which the correct action code was the target; it is not ported. The Gate is reward-only.)

Two other kinds of presentation exist:
    observe     the chain world's phase A' reveals an outcome pattern on the mouth: the organism sees the cue, then
                the pattern is written as the target (no action, no reward)
    evaluate    a frozen, label-free test: fresh noisy presentations, nothing written, nothing filed. The noise comes
                from generators seeded by EVAL_SEED and a key, so the same key always tests with the same cues.


THE LIFE (part_life): ONE ORGANISM, ONE CONTINUOUS TRAJECTORY PER SEED
----------------------------------------------------------------------

    R1  after learning set A, the register the competition picks identifies the cue (a majority map is fitted on
        half the evaluation presentations and scored on the other half, against the same fit with shuffled labels)
    R2  learn A (6 cues)
    R3  an idle delay (2000 free steps of the organism's own trajectory), then KILL AND RESTART: the organism is
        serialized to bytes and rebuilt with a fresh dynamical state. Its couplings and its filing records are its
        memory; the trajectory is not. Retest A. Control: the organism saved before it learned, restarted the same way
    R4  learn a second set B and keep A
    R5  one cue of A has its rule changed; 10 trials of it; evaluate everything; then delay + restart and look at the
        changed cue on its new and its old rule
    R6  later in the same life: a chain world's cues (the life's own action codes), phase A' then B', scored on x -> a(o(x))

and the PARTS that use fresh organisms: part_controls (frozen = never trained, shuffled = rewards that carry no
information), part_ladder (learn 12 / 24 cues), part_ladder_n (the scaling study's ladder at any size), part_factor
(G1, G2: generalization to held-out combinations), part_chain (the chain, with its A-only and B-only controls),
part_similar (near copies of known cues).


WHERE THE V15 HARNESS REACHED INTO INTERNALS, AND WHAT IT IS HERE
-----------------------------------------------------------------

    v15 harness                                      here
    -----------------------------------------------  -----------------------------------------------------------
    sc.sub.run(DELAY_STEPS)                          organism.substrate.run(DELAY_STEPS)
    restart: sc2.sub.w = init_state(rng, 1, N)       restart: substrate.state = body.random_start_state(rng, 1,
                                                     body.n_units); v05.init_state and random_start_state are the
                                                     same arithmetic (0.5 * complex standard normal)
    sc._beat_log (exists only after the first        organism.beat_log (an empty list until the first check); the
      beat check)                                    beat's records are reported whenever the beat is on
    sc.extra_routing()                               organism.filing_report()
    sc.leak_summary()                                organism.leak_summary()
    sc.next_register                                 the number of registers in use: filing.in_use.sum()
    sc.engaged                                       organism.reads_on_given_register (empty here: only supervised
                                                     teaching reads on a given register)
    sc.screen_k = ...                                organism.race_size = ...
    sc._true_cue, sc._trial_target                   not needed: v15 set these as instrumentation for retired
                                                     oracle experiments; the organism never reads them
    "recycled", "prototypes", "splits" in routing    dropped: bookkeeping of older arms (always 0 in v15's adapter)

THE SCORING (seed_rungs, score)
-------------------------------

The criteria are the frozen ones (v15 w1/PREREG_W1.md). They are reproduced unchanged; change them only by
registering a new criterion. See seed_rungs.
"""

from __future__ import annotations

import pickle
import time
from collections import Counter
from dataclasses import replace

import numpy as np

from . import dynamics
from .body import random_start_state
from .organism import Organism
from .worlds import World1, make_bandit_world, make_chain_world, make_factor_world, similar_world

EVAL_SEED = 424242        # the evaluation noise: [EVAL_SEED, key] for the cues, [EVAL_SEED, 2, key] for the body
DELAY_STEPS = 2000        # the idle delay before a kill and restart
PER_CUE = 96              # presentations per cue while learning (the W1 budget)
REVISE_EPISODES = 10      # trials the revised cue gets in R5
EVAL_REPS = 24            # evaluation presentations per cue (the Gate's value; the scaling study uses 12)
LADDER_POOL = 96          # the scaling study's ladders draw from a pool of at least this many cues
SHUFFLED_REWARD_RATE = 0.25    # the shuffled control: reward at chance, whatever the answer

PARTS = ("life", "controls", "ladder", "G1", "G2", "chain", "similar")


# ---------------------------------------------------------------------------------------------------------------------
# MAKING ORGANISMS
# ---------------------------------------------------------------------------------------------------------------------
def width_of(config: dict) -> int:
    """The config's width (units per sensory layer and mouth); the worlds are built at the same width."""
    return int(config.get("width", 16))


def make_organism(config: dict, world: World1, seed: int, tag: int = 0) -> Organism:
    """A fresh organism for `world`: the config's Organism arguments, the world's action codes, grown from `seed`.
    `tag` picks the organism's noise stream (Organism: noise from [seed, 202, tag]) so that the several organisms of
    one seed (a native one, a frozen control, a shuffled control) are different individuals with the same couplings."""
    expected_bt = config.get("bank_target", "monopole")
    dynamics.enforce_exact_kernel_if_required()
    org = Organism(world.action_codes, seed=seed, tag=tag, **{"width": world.width, **config})
    dynamics.enforce_exact_kernel_if_required(org.substrate)
    if not (org.bank_target == org.substrate.bank_target == expected_bt):
        raise RuntimeError(
            f"bank_target mismatch on construction: {org.bank_target!r} vs {org.substrate.bank_target!r} vs {expected_bt!r}"
        )
    return org


# ---------------------------------------------------------------------------------------------------------------------
# TEACHING
# ---------------------------------------------------------------------------------------------------------------------
def train(org: Organism, world: World1, cues, per_cue: int, rng, shuffled_rng=None) -> float:
    """Reward-only learning: each cue presented `per_cue` times in shuffled order, one noisy presentation and one
    action per trial. Returns the share of trials that were rewarded.

    shuffled_rng (the "shuffled" control): the reward ignores the action and comes with probability 0.25. The world's
    draw happens after the organism has answered, as in the real thing."""
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        if shuffled_rng is not None:
            is_rewarded = lambda action: shuffled_rng.random() < SHUFFLED_REWARD_RATE
        else:
            is_rewarded = lambda action, c=c: world.reward(c, action)
        wins += int(org.learn_from_reward(noisy[0], mask[0], is_rewarded)[1])
    return wins / max(len(order), 1)


def observe(org: Organism, world: World1, cues, per_cue: int, rng) -> None:
    """The chain's phase A': show each cue, then reveal its outcome pattern on the mouth (written as the target
    after a presentation that learns; nothing is rewarded or answered)."""
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        org.respond(noisy[0], mask[0])
        org.learn_toward(noisy[0], mask[0], world.consequence(c), after_success=True)


# ---------------------------------------------------------------------------------------------------------------------
# EVALUATING (frozen, label-free: nothing is written or filed)
# ---------------------------------------------------------------------------------------------------------------------
def _evaluation_streams(key: int):
    return np.random.default_rng([EVAL_SEED, key]), np.random.default_rng([EVAL_SEED, 2, key])


def evaluate(org: Organism, world: World1, which: str, key: int, eval_reps: int = EVAL_REPS):
    """Fresh noisy presentations of each cue in set `which`, `eval_reps` each, read with learning off. Returns
    (mean accuracy over cues, accuracy per cue). `key` selects the evaluation's random streams."""
    rng, dynamics_rng = _evaluation_streams(key)
    per_cue = {}
    for c in world.cues(which):
        noisy, mask = world.present(c, rng, eval_reps)
        hits = sum(int(org.respond(noisy[k], mask[k], learn=False, rng=dynamics_rng).action == world.rule[c])
                   for k in range(eval_reps))
        per_cue[int(c)] = hits / eval_reps
    return float(np.mean(list(per_cue.values()))), per_cue


def evaluate_routes(org: Organism, world: World1, which: str, key: int, eval_reps: int = EVAL_REPS):
    """evaluate(), but record each presentation as (cue, register the search picked, answered correctly)."""
    rng, dynamics_rng = _evaluation_streams(key)
    rows = []
    for c in world.cues(which):
        noisy, mask = world.present(c, rng, eval_reps)
        for k in range(eval_reps):
            response = org.respond(noisy[k], mask[k], learn=False, rng=dynamics_rng)
            rows.append((int(c), int(response.register), int(response.action == world.rule[c])))
    return rows


def evaluate_chain(org: Organism, world: World1, key: int, eval_reps: int = EVAL_REPS):
    """The chain test: present x and score the action a(o(x)) = rule[x]. Two scores:
        direct   the action read from x's own settle (the Gate's R6; needs the organism's beat to carry x -> o -> a)
        hop      the harness reads the pattern x left on the mouth, presents it back as a full cue, reads that settle
    Returns (mean direct, mean hop, direct per cue, hop per cue)."""
    rng, dynamics_rng = _evaluation_streams(key)
    full_mask = np.ones(world.width, dtype=bool)
    direct, hop = {}, {}
    for c in world.cues("x"):
        noisy, mask = world.present(c, rng, eval_reps)
        d = h = 0
        for k in range(eval_reps):
            first = org.respond(noisy[k], mask[k], learn=False, rng=dynamics_rng)
            d += int(first.action == world.rule[c])
            mouth_phases = np.angle(first.state[0, org.body.mouth])
            h += int(org.respond(mouth_phases, full_mask, learn=False, rng=dynamics_rng).action == world.rule[c])
        direct[int(c)], hop[int(c)] = d / eval_reps, h / eval_reps
    return float(np.mean(list(direct.values()))), float(np.mean(list(hop.values()))), direct, hop


# ---------------------------------------------------------------------------------------------------------------------
# REPORTS
# ---------------------------------------------------------------------------------------------------------------------
def beat_summary(entries):
    """The beat's checks, split into learning and evaluation presentations: how many, how many fired, and the
    quantiles (10/50/90%) of the best key match of the mouth's pattern (and, for the routed beat's logs, of the
    re-entry match). `entries` are Organism.beat_log items (learning?, fired?, own match, re-entry match)."""
    out = {}
    for tag, learning in (("learn", True), ("eval", False)):
        e = [x for x in entries if x[0] == learning]
        q = lambda i: [round(float(v), 3) for v in np.quantile([x[i] for x in e], [0.1, 0.5, 0.9])] if e else None
        out[tag] = {"checks": len(e), "fired": int(sum(1 for x in e if x[1])), "match_q10_50_90": q(2)}
        if e and len(e[0]) > 3:
            out[tag]["reentry_q10_50_90"] = q(3)
    return out


def routing(org: Organism) -> dict:
    """Where the organism's memories ended up: registers in use, registers read on request, the filing counters, the
    leak (how much the losing registers' answers reach the mouth)."""
    return {"allocated": int(org.filing.in_use.sum()), "engaged_registers": len(org.reads_on_given_register),
            "address": org.filing_report(), "leak": org.leak_summary()}


# ---------------------------------------------------------------------------------------------------------------------
# DELAY, KILL AND RESTART
# ---------------------------------------------------------------------------------------------------------------------
def delay(org: Organism) -> None:
    """Let the organism run on its own: the trajectory moves, nothing else does."""
    org.substrate.run(DELAY_STEPS)


def restart(org: Organism, seed_key) -> Organism:
    """Kill and restart: serialize the organism to bytes (its couplings and filing records: its memory) and rebuild
    it with a fresh dynamical state drawn from `seed_key` (the trajectory is not memory). Returns the new organism;
    the old one is untouched."""
    reborn = pickle.loads(pickle.dumps(org))
    if "bank_target" not in reborn.substrate.__dict__:
        raise RuntimeError("restarted substrate missing explicit bank_target (E2/E5)")
    if not (reborn.bank_target == reborn.substrate.bank_target == org.substrate.bank_target):
        raise RuntimeError(
            f"bank_target changed across restart: {reborn.substrate.bank_target!r} vs {org.substrate.bank_target!r}"
        )
    reborn.substrate.state = random_start_state(np.random.default_rng(seed_key), 1, reborn.body.n_units)
    return reborn


# ---------------------------------------------------------------------------------------------------------------------
# R1
# ---------------------------------------------------------------------------------------------------------------------
def r1_decode(org: Organism, world: World1, eval_reps: int = EVAL_REPS) -> dict:
    """Does the register the search picks identify the cue? Evaluate set A, recording (cue, register). Fit a majority
    map register -> cue on the even-numbered presentations of each cue and score it on the odd-numbered ones; the
    null is the same fit with the cue labels shuffled. R1 passes when decode minus null is at least 0.30."""
    rows = evaluate_routes(org, world, "A", 0, eval_reps)
    fit = [(c, r) for i, (c, r, _) in enumerate(rows) if (i % eval_reps) % 2 == 0]
    test = [(c, r) for i, (c, r, _) in enumerate(rows) if (i % eval_reps) % 2 == 1]

    def accuracy(fit_rows):
        majority = {}
        for reg in {r for _, r in fit_rows}:
            majority[reg] = Counter(c for c, r in fit_rows if r == reg).most_common(1)[0][0]
        return float(np.mean([majority.get(r, -1) == c for c, r in test]))

    perm = np.random.default_rng(424).permutation(len(fit))
    null = accuracy([(fit[perm[i]][0], fit[i][1]) for i in range(len(fit))])
    return {"decode": accuracy(fit), "null": null}


# ---------------------------------------------------------------------------------------------------------------------
# THE PARTS
# ---------------------------------------------------------------------------------------------------------------------
def _revision_draw(world: World1, seed: int):
    """The W1 revision draw: which cue of A changes, and to which other action."""
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_action = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    return c_star, new_action


def part_life(seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """One organism lives through R1-R6 (see the top of the file). Returns the record seed_rungs reads."""
    width = width_of(config)
    world = make_bandit_world(seed, width=width)
    org = make_organism(config, world, seed)
    rng = np.random.default_rng([seed, 7])
    ev = lambda o, w, which, key: evaluate(o, w, which, key, eval_reps)
    out = {}
    unborn = pickle.dumps(org)                                  # the organism before it learned anything
    out["A_pre"], _ = ev(org, world, "A", 0)
    out["train_success_A"] = train(org, world, world.cues("A"), per_cue, rng)
    out["A_after_A"], _ = ev(org, world, "A", 0)
    out["R1"] = r1_decode(org, world, eval_reps)
    delay(org)
    org = restart(org, [seed, 303, 1])
    out["A_after_restart"], _ = ev(org, world, "A", 0)
    reset = restart(pickle.loads(unborn), [seed, 303, 2])       # the memory-reset control
    out["A_reset_control"], _ = ev(reset, world, "A", 0)
    out["B_pre"], _ = ev(org, world, "B", 1)
    out["train_success_B"] = train(org, world, world.cues("B"), per_cue, rng)
    out["B_after_B"], per_b = ev(org, world, "B", 1)
    out["A_after_B"], per_a = ev(org, world, "A", 0)

    # R5: one rule of A changes. The organism is told only by reward; the others must not move.
    c_star, new_action = _revision_draw(world, seed)
    revised = world.revise(c_star, new_action)
    before = {**per_a, **per_b}
    curve = []
    for _ in range(REVISE_EPISODES):
        noisy, mask = revised.present(c_star, rng, 1)
        curve.append(int(org.learn_from_reward(noisy[0], mask[0], lambda a: revised.reward(c_star, a))[1]))
    _, per_a_new = ev(org, revised, "A", 0)
    _, per_b_new = ev(org, revised, "B", 1)
    after = {**per_a_new, **per_b_new}
    others = [c for c in before if c != c_star]
    # More practice on a COPY (the life itself is unchanged): 20 and 40 revision trials in all.
    longer = {}
    side = pickle.loads(pickle.dumps(org))
    side_rng = np.random.default_rng([seed, 404])
    for upto in (20, 40):
        for _ in range(upto - (10 if upto == 20 else 20)):
            noisy, mask = revised.present(c_star, side_rng, 1)
            side.learn_from_reward(noisy[0], mask[0], lambda a: revised.reward(c_star, a))
        longer[str(upto)] = ev(side, revised, "A", 0)[1][c_star]
    delay(org)
    org = restart(org, [seed, 303, 3])
    _, per_a_restart = ev(org, revised, "A", 0)
    _, per_a_old_rule = ev(org, world, "A", 0)
    out["revision"] = {
        "cue": c_star, "old_action": int(world.rule[c_star]), "new_action": new_action, "curve": curve,
        "new_rule": after[c_star],
        "others_mean_abs_change": float(np.mean([abs(after[c] - before[c]) for c in others])),
        "worst_drop": float(max(before[c] - after[c] for c in others)),
        "new_rule_after_restart": per_a_restart[c_star], "old_rule_after_restart": per_a_old_rule[c_star],
        "old_rule_before": per_a[c_star], "new_rule_after_more_practice": longer}

    # R6 in the same life: the chain world, with this organism's own action codes.
    chain = replace(make_chain_world(seed, width=width), action_codes=world.action_codes)
    observe(org, chain, chain.cues("x"), per_cue, rng)
    train(org, chain, chain.cues("o"), per_cue, rng)
    beats_before = len(org.beat_log)
    out["chain_in_life"], out["chain_in_life_hop"], _, _ = evaluate_chain(org, chain, 0, eval_reps)
    if org.beat:
        # Every read of evaluate_chain is checked once: x's own, then the harness hop's.
        out["beats_life"] = beat_summary(org.beat_log[:beats_before])
        out["beats_chain_in_life_x"] = beat_summary(org.beat_log[beats_before::2])
    out["chain_in_life_o"], _ = ev(org, chain, "o", 1)
    out["routing"] = routing(org)
    return out


def part_controls(seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """Separate organisms: FROZEN (never trained) and SHUFFLED (rewards at chance), the baselines R2/R4/R5 need."""
    world = make_bandit_world(seed, width=width_of(config))
    ev = lambda o, w, which, key: evaluate(o, w, which, key, eval_reps)
    out = {}
    frozen = make_organism(config, world, seed, 1)
    out["frozen_A"], _ = ev(frozen, world, "A", 0)
    out["frozen_B"], _ = ev(frozen, world, "B", 1)
    c_star, new_action = _revision_draw(world, seed)
    _, per_frozen = ev(frozen, world.revise(c_star, new_action), "A", 0)
    out["frozen_new_rule"] = per_frozen[c_star]
    shuffled = make_organism(config, world, seed, 2)
    rng, reward_rng = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    train(shuffled, world, world.cues("A"), per_cue, rng, reward_rng)
    out["shuffled_A"], _ = ev(shuffled, world, "A", 0)
    train(shuffled, world, world.cues("B"), per_cue, rng, reward_rng)
    out["shuffled_B"], _ = ev(shuffled, world, "B", 1)
    return out


def part_ladder(seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """The Gate's capacity ladder: a fresh organism learns 12 cues, another learns 24; frozen evaluation each."""
    world = make_bandit_world(seed, width=width_of(config))
    out = {}
    for n in (12, 24):
        org = make_organism(config, world, seed, n)
        out[f"train_success_A{n}"] = train(org, world, world.cues(f"A{n}"), per_cue,
                                           np.random.default_rng([seed, 7, n]))
        out[f"A{n}"], _ = evaluate(org, world, f"A{n}", n, eval_reps)
    return out


def part_ladder_n(seed: int, config: dict, n: int, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS,
                  reads: bool = False, shuffled: bool = False) -> dict:
    """The scaling study's ladder: a fresh organism learns the first n cues of a pool (at least 96 cues, so that
    the sizes nest), then a frozen evaluation. Returns accuracy, per-cue accuracy, registers in use and the filing
    counters.

    reads     also read the same trained memory twice more, on the same evaluation presentations and noise: with the
              screen off (every register races) and with the top key match alone (no race). Screen only.
    shuffled  train with rewards that carry no information (the null for the ladder's accuracy)."""
    world = make_bandit_world(seed, n_ladder_max=max(LADDER_POOL, n), width=width_of(config))
    org = make_organism(config, world, seed, n)
    rng = np.random.default_rng([seed, 7, n])
    t0 = time.time()
    reward_rng = np.random.default_rng([seed, 8, n]) if shuffled else None
    train_success = train(org, world, world.cues(f"A{n}"), per_cue, rng, reward_rng)
    acc, per = evaluate(org, world, f"A{n}", n, eval_reps)
    out = {"train_success": train_success, "acc": acc, "acc_per_cue": per, "carved": int(org.filing.in_use.sum()),
           "address": org.filing_report(), "train_seconds": round(time.time() - t0, 1)}
    if reads:
        race_size = org.race_size
        for tag, size in (("screen_off", org.body.registers), ("top1", 1)):
            org.race_size = size
            out[f"acc_{tag}"], out[f"acc_per_cue_{tag}"] = evaluate(org, world, f"A{n}", n, eval_reps)
        org.race_size = race_size
    return out


def part_factor(seed: int, config: dict, rule: str, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """Generalization (rule "G1" or "G2"): three organisms learn the 10 training combinations of the factor world
    (native; frozen = untrained; shuffled = rewards at chance); each is scored on the trained and the 6 held-out ones."""
    world = make_factor_world(seed, rule, width=width_of(config))
    tag = 50 if rule == "G1" else 60
    out = {}
    for k, role in enumerate(("native", "frozen", "shuffled")):
        org = make_organism(config, world, seed, tag + k)
        rng, reward_rng = np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag])
        if role != "frozen":
            train(org, world, world.cues("train"), per_cue, rng, reward_rng if role == "shuffled" else None)
        out[f"{role}_train"], _ = evaluate(org, world, "train", 0, eval_reps)
        out[f"{role}_test"], _ = evaluate(org, world, "test", 1, eval_reps)
    return out


def part_chain(seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """The chain on fresh organisms: CHAIN (phase A' then B'), A_ONLY (x -> o revealed, never rewarded), B_ONLY (o ->
    a rewarded, never shown x). Scored on x -> a(o(x)), directly and by the harness hop."""
    world = make_chain_world(seed, width=width_of(config))
    out = {}
    for tag, arm in enumerate(("chain", "a_only", "b_only")):
        org = make_organism(config, world, seed, 70 + tag)
        rng = np.random.default_rng([seed, 7, 70 + tag])
        if arm in ("chain", "a_only"):
            observe(org, world, world.cues("x"), per_cue, rng)
        if arm in ("chain", "b_only"):
            train(org, world, world.cues("o"), per_cue, rng)
        beats_before = len(org.beat_log)
        out[arm], out[f"{arm}_hop"], _, _ = evaluate_chain(org, world, 0, eval_reps)
        if org.beat:
            out[f"{arm}_beats_train"] = beat_summary(org.beat_log[:beats_before])
            out[f"{arm}_beats_x"] = beat_summary(org.beat_log[beats_before::2])
            out[f"{arm}_beats_hop"] = beat_summary(org.beat_log[beats_before + 1::2])
    return out


def part_similar(seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS) -> dict:
    """Near copies: learn A, then learn S (cues that resemble A's at 0.8 but want a different action); how much of
    A is kept? (reported, not a rung)"""
    world = similar_world(seed, width=width_of(config))
    org = make_organism(config, world, seed)
    rng = np.random.default_rng([seed, 7])
    out = {"A_pre": evaluate(org, world, "A", 0, eval_reps)[0]}
    train(org, world, world.cues("A"), per_cue, rng)
    out["A_after_A"], _ = evaluate(org, world, "A", 0, eval_reps)
    train(org, world, world.cues("S"), per_cue, rng)
    out["A_after_S"], _ = evaluate(org, world, "A", 0, eval_reps)
    out["S_after_S"], _ = evaluate(org, world, "S", 1, eval_reps)
    gain = out["A_after_A"] - out["A_pre"]
    out["A_kept"] = (out["A_after_S"] - out["A_pre"]) / gain if gain > 0 else None
    return out


def run_part(part: str, seed: int, config: dict, per_cue: int = PER_CUE, eval_reps: int = EVAL_REPS,
             cues: int = 0) -> dict:
    """Run one part by name and return its record. Parts: life, controls, ladder, G1, G2, chain, similar (the Gate's),
    and ladder_n, ladder_n_reads, ladder_n_shuffled (the scaling study's ladders, which need `cues` = n)."""
    if part in ("ladder_n", "ladder_n_reads", "ladder_n_shuffled"):
        if cues <= 0:
            raise ValueError(f"{part} needs cues = the number of cues to learn")
        return part_ladder_n(seed, config, cues, per_cue, eval_reps, reads=part == "ladder_n_reads",
                             shuffled=part == "ladder_n_shuffled")
    parts = {"life": part_life, "controls": part_controls, "ladder": part_ladder, "chain": part_chain,
             "similar": part_similar,
             "G1": lambda *a: part_factor(a[0], a[1], "G1", *a[2:]), "G2": lambda *a: part_factor(a[0], a[1], "G2", *a[2:])}
    if part not in parts:
        raise ValueError(f"unknown part {part!r}; choose from {sorted(parts) + ['ladder_n', 'ladder_n_reads', 'ladder_n_shuffled']}")
    return parts[part](seed, config, per_cue, eval_reps)


# ---------------------------------------------------------------------------------------------------------------------
# SCORING (the frozen criteria)
# ---------------------------------------------------------------------------------------------------------------------
def seed_rungs(R: dict, s: int) -> dict:
    """The frozen criteria for one seed, from the part records R keyed by (part, seed): rung -> passes.
    A rung is scored only when the parts it needs are present."""
    out = {}
    L, C = R.get(("life", s)), R.get(("controls", s))
    if L and C:
        out["R1"] = L["R1"]["decode"] - L["R1"]["null"] >= 0.30
        ctrl_a = max(C["frozen_A"], C["shuffled_A"])
        out["R2"] = L["A_after_A"] >= 0.70 and L["A_after_A"] - ctrl_a >= 0.20
        gain = L["A_after_A"] - L["A_pre"]
        out["R3"] = (gain > 0 and (L["A_after_restart"] - L["A_pre"]) >= 0.90 * gain
                     and L["A_reset_control"] <= L["A_pre"] + 0.10)
        ctrl_b = max(C["frozen_B"], C["shuffled_B"])
        out["R4"] = (L["B_after_B"] >= 0.70 and L["B_after_B"] - ctrl_b >= 0.20 and gain > 0
                     and L["A_after_B"] - L["A_pre"] >= 0.80 * gain)
        rv = L["revision"]
        out["R5"] = (rv["new_rule"] >= 0.70 and rv["others_mean_abs_change"] < 0.10
                     and rv["new_rule_after_restart"] >= 0.70 and C["frozen_new_rule"] < 0.70)
    ch = R.get(("chain", s))
    if ch:
        out["R6"] = ch["chain"] >= 0.50 and ch["chain"] - max(ch["a_only"], ch["b_only"]) >= 0.15
        if L:
            out["R6_life"] = L["chain_in_life"] >= 0.50 and L["chain_in_life"] - max(ch["a_only"], ch["b_only"]) >= 0.15
    ladder = R.get(("ladder", s))
    if ladder:
        out["A12"] = ladder["A12"] >= 0.70
    for g in ("G1", "G2"):
        gg = R.get((g, s))
        if gg:
            out[g] = gg["native_test"] >= 0.40 and gg["native_test"] - max(gg["frozen_test"], gg["shuffled_test"]) >= 0.15
    return out


def score(R: dict, seeds, printer=print) -> dict:
    """Print the Gate's rungs over `seeds` from the part records R keyed by (part, seed), with the supporting
    numbers; returns rung -> list of per-seed passes."""
    rows = {k: [] for k in ("R1", "R2", "R3", "R4", "R5", "R6", "R6_life", "A12", "G1", "G2")}
    for s in seeds:
        for k, v in seed_rungs(R, s).items():
            rows[k].append(v)
    for k, v in rows.items():
        if v:
            printer(f"  {k}: {sum(v)}/{len(v)} seeds pass -> {'PASSES (all seeds)' if all(v) else 'fails'}")
    g = lambda part, key: [R[(part, s)][key] for s in seeds if (part, s) in R]
    r2 = lambda xs: np.round(xs, 2).tolist()
    if g("life", "A_after_A"):
        rv = [R[("life", s)]["revision"] for s in seeds if ("life", s) in R]
        printer(f"  life: A {r2(g('life', 'A_after_A'))} after restart {r2(g('life', 'A_after_restart'))} "
                f"reset ctrl {r2(g('life', 'A_reset_control'))}")
        printer(f"        B {r2(g('life', 'B_after_B'))} A after B {r2(g('life', 'A_after_B'))}")
        printer(f"        revise new {[round(x['new_rule'], 2) for x in rv]} others "
                f"{[round(x['others_mean_abs_change'], 2) for x in rv]} after restart new "
                f"{[round(x['new_rule_after_restart'], 2) for x in rv]} old {[round(x['old_rule_after_restart'], 2) for x in rv]}")
        printer(f"        chain in life direct {r2(g('life', 'chain_in_life'))} hop {r2(g('life', 'chain_in_life_hop'))}")
    if g("controls", "frozen_A"):
        printer(f"  controls: frozen A {r2(g('controls', 'frozen_A'))} shuffled A {r2(g('controls', 'shuffled_A'))} "
                f"shuffled B {r2(g('controls', 'shuffled_B'))}")
    if g("ladder", "A12"):
        printer(f"  ladder: A12 {r2(g('ladder', 'A12'))} A24 {r2(g('ladder', 'A24'))}")
    for name in ("G1", "G2"):
        if g(name, "native_test"):
            printer(f"  {name}: trained {r2(g(name, 'native_train'))} held-out {r2(g(name, 'native_test'))} "
                    f"(frozen {r2(g(name, 'frozen_test'))}, shuffled {r2(g(name, 'shuffled_test'))})")
    if g("chain", "chain"):
        printer(f"  chain (fresh): direct {r2(g('chain', 'chain'))} hop {r2(g('chain', 'chain_hop'))} "
                f"A-only {r2(g('chain', 'a_only'))} B-only {r2(g('chain', 'b_only'))}")
    if g("similar", "A_after_S"):
        printer(f"  similar: A kept {[None if x is None else round(x, 2) for x in g('similar', 'A_kept')]} "
                f"S {r2(g('similar', 'S_after_S'))}")
    return rows
