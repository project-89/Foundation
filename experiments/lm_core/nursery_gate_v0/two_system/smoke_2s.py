#!/usr/bin/env python3
"""v0.7 smoke: the archive is never read at action time; a rejected sleep restores T exactly; organ_off is exception-safe;
the organ is never written while awake."""

from __future__ import annotations

import copy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "w1"), os.path.dirname(HERE)]

import numpy as np  # noqa: E402

import organism_w1 as ow  # noqa: E402
from learners_2s import TwoSystemEP, organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402


def check(name, ok):
    print(f"{'ok  ' if ok else 'FAIL'} {name}")
    if not ok:
        sys.exit(1)


BODY = dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)
world = make_bandit_world(103)
org = ow.Organism.grow(ow.Body(**BODY), [103, 101], [103, 1], triad=True)
lr = TwoSystemEP(s_replay=8, n_arch=32)
rng = np.random.default_rng(3)
T_trace = []
for k in range(24):
    c = world.cues("A")[k % 6]
    n, m = world.present(c, rng, 1)
    T_before = org.T.copy()
    lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    T_trace.append(np.array_equal(org.T, T_before))
check("the organ T is never written by a waking episode", all(T_trace))
check("successes were archived", len(lr.archive) > 0)

lr.sleep(org, world)
check("sleep ran and logged a cold-commit verdict", len(lr.sleep_log) == 1)

cue = np.concatenate([world.present(c, np.random.default_rng([9, c]), 4)[0] for c in world.cues("A")])
msk = np.concatenate([world.present(c, np.random.default_rng([9, c]), 4)[1] for c in world.cues("A")])
a1 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng(5))
saved = lr.archive
lr.archive = []
a2 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng(5))
lr.archive = saved
check("archive disconnected: emptying the archive leaves every answer byte-identical", np.array_equal(a1, a2))

T0 = org.T.copy()
bad = copy.deepcopy(lr)
bad.replay = "random"
bad.slow_accuracy = lambda o, codes, _c=[0]: (_c.__setitem__(0, _c[0] + 1) or (1.0 if _c[0] == 1 else 0.0))
bad.sleep(org, world)
check("a rejected sleep restores T exactly", bad.sleep_log[-1][0] is False and np.array_equal(org.T, T0))

try:
    with organ_off(org):
        raise RuntimeError("boom")
except RuntimeError:
    pass
check("organ_off restores the organ after an exception", org.T is not None and np.array_equal(org.T, T0))
print("smoke ok")
