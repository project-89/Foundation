"""d390 / DESIGN 11.198: a functional smoke of `phase_bells` (organism.py) on the vocabulary world, with its
invariants checked: at an onset only the phase row turns, by its band's angle exactly; the reading's two rows are each
of length 0 or 1/sqrt(2) and the amplitude row is real; the write gate's echo comes from the still row alone; the
context rows are complex and as wide as the bank. Arm: FCXP0K + phase_bells 3 pi/(4 3^b) (11.197 (d)'s dK3).
usage: python3 smoke_phase_bells.py SEED DEPTH TRIALS"""
import json
import math
import os
import sys
import time

import numpy as np

ST = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies"
sys.path[:0] = [os.path.join(ST, "d388_vocab"), os.path.join(ST, "d378_long"), os.path.join(ST, "d369_history"),
                os.path.abspath(ST + "/../../..")]
import history_world_vocab as hwv  # noqa: E402
from context_world_k import CORE  # noqa: E402
from lm_core.organism import gate  # noqa: E402

seed, depth, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
D377 = "/Users/parzival/workspace/foundation-runs/run-90de1d67e/experiments/lm_core/organism/studies/d377_exact_claims"
extra = json.load(open(D377 + "/decision_d377.json"))["extra"]
BASE = {"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit",
        "split_records": False, "split_inherit": False, "merge": False}
POOL = {"read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.0}
XPSR0 = dict(BASE, **extra, **POOL, write_gate="bells", gate_sharpness=4.0, recency_break="clip", drift_step="rate")
ANGLES = [3 * math.pi / (4 * 3 ** b) for b in range(6)]
cfg = dict(CORE, **XPSR0, family_credit="answer", count_births=True, adapt_clock=1 / 3, registers=64, bank=768,
           phase_bells=ANGLES)
world, fillers = hwv.make_history_world_vocab(seed, 8, depth, 2, width=64)
org = gate.make_organism(cfg, world, seed, 0)
R = org.body.registers
assert org.phase_bells is not None and org._complex_rows
assert org.body.ctx_w.shape[1] == 768 and np.iscomplexobj(org.body.ctx_w), org.body.ctx_w.shape
rng = np.random.default_rng([seed, 390])
combos = [(c, t) for c in range(8) for t in range(8, 10)]
order = [combos[i] for i in rng.integers(len(combos), size=n)]
checks = {"turn": 0, "read": 0, "gate": 0}


def check_onset():
    """Call the onset's read path on a copy of the state and check the invariants."""
    sub = org.substrate
    z0 = np.array(sub.bank_state[0]).reshape(6, 2, R)
    amp_mean0 = np.array(sub.amp_mean)
    tag0 = getattr(org, "_gain_tag", None)
    onsets0 = getattr(org, "_amp_onsets", None)
    org._gain_onset(False)
    z1 = np.array(sub.bank_state[0]).reshape(6, 2, R)
    assert np.array_equal(z1[:, 0, :], z0[:, 0, :]), "the still row turned"
    want = z0[:, 1, :] * np.exp(1j * np.asarray(ANGLES))[:, None]
    assert np.allclose(z1[:, 1, :], want, rtol=0, atol=1e-12), "the phase row did not turn by its band's angle"
    checks["turn"] += 1
    a = org._read_bells(np.abs(sub.bank_state[0])).reshape(6, 2, R)
    for c in (0, 1):
        nc = float(np.linalg.norm(a[:, c, :]))
        assert abs(nc) < 1e-12 or abs(nc - 1 / math.sqrt(2)) < 1e-9, (c, nc)
    assert np.allclose(a[:, 0, :].imag, 0.0), "the amplitude row is not real"
    checks["read"] += 1
    amp = np.abs(sub.bank_state[0])
    u = (amp[:R] - sub.amp_mean[:R]) / float(org._thermal_sd()[0])
    e = np.maximum(u - 3.0, 0.0)
    f = np.zeros(R)
    np.maximum.at(f, np.asarray(sub.bank_slot)[:R], e)
    f = f / f.max() if f.max() > 0 else f
    assert np.allclose(org._fast_strikes(), f), "the gate's echo is not the still row's"
    checks["gate"] += 1
    sub.bank_state[0] = z0.ravel()                 # undo: the check must not change the run
    sub.amp_mean = amp_mean0
    org._gain_tag = tag0
    if onsets0 is not None:
        org._amp_onsets = onsets0


t0, right = time.time(), []
for i, (c, t) in enumerate(order):
    org.oracle_class = None
    x, m = world.present(c, rng, 1)
    org.learn_from_reward(x[0], m[0], lambda a, c=c: world.reward(c, a))
    for f in fillers:
        x, m = world.present(f, rng, 1)
        org.learn_from_reward(x[0], m[0], lambda a, f=f: world.reward(f, a))
    check_onset()
    org.oracle_class = c % 4
    x, m = world.present(t, rng, 1)
    right.append(int(org.learn_from_reward(x[0], m[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]))
print(f"{n} trials at depth {depth}: targets {np.mean(right):.2f}, in use {int(org.filing.in_use.sum())}, "
      f"checks {checks}, |ctx_w| imaginary part {float(np.abs(org.body.ctx_w.imag).max()):.3f}, {time.time() - t0:.0f} s")
