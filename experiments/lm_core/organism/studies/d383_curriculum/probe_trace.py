"""d383 / DESIGN 11.170: a curriculum, traced. The same organism first learns at shallower depths, stage by stage, then
d378's probe_trace2.py runs history_world.main's training and evaluation at the final DEPTH on it unchanged, with its
read-only trace (the target onsets' row matches by role, the bells at the evaluation targets).

STAGES is a comma list of DEPTH:PER pairs, or DEPTH:uACC:PER:MAXROUNDS (11.179: rounds of PER pairs per combination
until a round's targets are right at least ACC, at most MAXROUNDS rounds; each round's shuffle and cue noise from
default_rng([seed, 382, DEPTH, round])), e.g. "8:48" (11.168's CURR: the DEPTH 32 world's first seven fillers, which
are DEPTH 8's own, PER pairs per combination, shuffle and cue noise from default_rng([seed, 382]), exactly as
d382/curriculum_world.py) or "8:48,16:48" (a stepped curriculum: each later stage d uses the first d - 1 fillers and
default_rng([seed, 382, d])). STAGES "" runs no curriculum (probe_trace2 alone, the from-scratch baseline).
Named probe_trace.py so every lane counter sees it.
usage (from anywhere): python3 -u probe_trace.py SEED DEPTH OUT PER_COMBO EXTRA_JSON STAGES"""
import os
import runpy
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LONG = os.path.abspath(os.path.join(HERE, "..", "d378_long"))
for d in ("d378_long", "d369_history", "d326_context_scale"):
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", d)))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../../../..")))
os.chdir(LONG)
import history_world_long  # noqa: E402,F401  (installs the long world in history_world)
from lm_core.organism import gate  # noqa: E402

seed, depth, out, per_combo, extra_json, stages_arg = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]),
                                                        sys.argv[5], sys.argv[6])
STAGES = []
for spec in (x for x in stages_arg.split(",") if x):
    f = spec.split(":")
    STAGES.append((int(f[0]), int(f[1])) if len(f) == 2 else (int(f[0]), ("until", float(f[1][1:]), int(f[2]), int(f[3]))))
_make = gate.make_organism
made = []


def train_until(org, world, d, acc, per, max_rounds, s):
    """11.179: rounds of `per` pairs per combination at DEPTH d until a round's targets are right at least `acc`."""
    for rnd in range(max_rounds):
        right = train_stage(org, world, d, per, np.random.default_rng([s, 382, d, rnd]), quiet=True)
        print(f"curriculum stage: DEPTH {d}, round {rnd + 1}, targets {right:.3f}", flush=True)
        if right >= acc:
            break
    print(f"curriculum stage: DEPTH {d} until {acc}: {rnd + 1} rounds", flush=True)


def train_stage(org, world, d, per, rng, quiet=False):
    K, T = 8, 2
    fillers = sorted(world.sets["filler"])[:d - 1]
    combos = [(c, t) for c in range(K) for t in range(K, K + T)]
    order = [x for x in combos for _ in range(per)]
    rng.shuffle(order)
    wins = 0
    for c, t in order:
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        wins += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
    if not quiet:
        print(f"curriculum stage: DEPTH {d}, {len(order)} trials, targets {wins / len(order):.3f}", flush=True)
    return wins / len(order)


def make(config, world, s, tag):
    org = _make(config, world, s, tag)
    made.append(org)
    if len(made) > 1:                                   # evaluation copies: as built
        return org
    for i, (d, per) in enumerate(STAGES):
        if isinstance(per, tuple):
            _, acc, n, rounds = per
            train_until(org, world, d, acc, n, rounds, s)
            continue
        rng = np.random.default_rng([s, 382] if i == 0 else [s, 382, d])
        train_stage(org, world, d, per, rng)
    return org


gate.make_organism = make
sys.argv = [os.path.join(LONG, "probe_trace2.py"), str(seed), str(depth), out, str(per_combo), extra_json]
runpy.run_path(os.path.join(LONG, "probe_trace2.py"), run_name="__main__")
