"""d315 (DESIGN 11.94): the slow bank in the living organism, in a CHANGING world: does a row of slow units per
hidden unit (no mixing) keep the record that a random mix loses? Development, no claim.

d307c's protocol (seed 105; the organism first learns sets A and B by reward, the Gate's protocol, 96 presentations
per cue; noisy presentations; keys = two B cues; prefix and fillers from the other ten trained cues), except that each
event draws its OWN fillers (d307c: the same 32 every event), and the lags run to 64. Each EVENT: 4 random cues, a KEY
(cue X or Y at random), then 64 fillers. After filler j the bank, the senses and the hidden units are recorded; a ridge
readout (2-fold, alternating events) says whether the key was X or Y. The bank listens to the hidden units and pushes
nothing back, on its own noise generator, so the body's life is the same in every arm (paired).

arms (the bank):
  mix96    96 units, each driven by a random unit-norm pattern over the 128 hidden units, gain 0.2 (d307c's bank)
  mix768   768 units, the same wiring (as many units as rows768)
  rows768  768 units: each hidden unit drives its own row of 6 (one per rate), gain 1/8, nothing else
           (bank_source "registers"; the gain gives a deposit of about 4 per presentation, the standalone's)
usage: python3 probe.py SEED N_EVENTS OUT.json ARM
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import BANK_RATES  # noqa: E402

LAGS = [1, 2, 4, 8, 16, 24, 32, 48, 64]
CFG = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
       "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit",
       "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap"}
ARMS = {"mix96": {"bank": 96, "bank_source": "hidden"},
        "mix768": {"bank": 768, "bank_source": "hidden"},
        "rows768": {"bank": 768, "bank_source": "registers", "bank_gain": 1.0 / 8.0}}


def decode(X, y):
    """2-fold (alternating events) ridge readout accuracy, best of three ridge strengths (d307's readout)."""
    X = np.concatenate([X.real, X.imag, np.ones((len(X), 1))], 1)
    best = 0.0
    for alpha in (1.0, 10.0, 100.0):
        acc = []
        for fold in (0, 1):
            tr, te = np.arange(len(X)) % 2 != fold, np.arange(len(X)) % 2 == fold
            mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-12
            mu[-1], sd[-1] = 0.0, 1.0
            Xs = (X - mu) / sd
            w = np.linalg.solve(Xs[tr].T @ Xs[tr] + alpha * np.eye(X.shape[1]), Xs[tr].T @ (2.0 * y[tr] - 1))
            acc.append(float(((Xs[te] @ w > 0) == (y[te] > 0.5)).mean()))
        best = max(best, float(np.mean(acc)))
    return best


def main(seed, n_events, out_path, arm):
    world = gate.make_bandit_world(seed, width=64)
    org = gate.make_organism(dict(CFG, **ARMS[arm]), world, seed)
    rng = np.random.default_rng([seed, 315])
    trng = np.random.default_rng([seed, 7])
    trained = {"A": gate.train(org, world, world.cues("A"), gate.PER_CUE, trng),
               "B": gate.train(org, world, world.cues("B"), gate.PER_CUE, trng)}
    trained["A_after_B"], _ = gate.evaluate(org, world, "A", 0, gate.EVAL_REPS)
    trained["B_after_B"], _ = gate.evaluate(org, world, "B", 1, gate.EVAL_REPS)
    print("trained", trained, flush=True)
    X_cue, Y_cue = world.cues("B")[0], world.cues("B")[1]
    vocab = world.cues("A") + world.cues("B")[2:]
    first_hidden = org.body.first_hidden
    rec = {k: {j: [] for j in LAGS} for k in ("bank", "senses", "hidden")}
    keys = []
    t0 = time.time()
    k = 0

    def show(cue):
        nonlocal k
        noisy, mask = world.present(cue, rng, 1)
        org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 1315, k]))
        k += 1

    for e in range(n_events):
        for _ in range(4):
            show(int(rng.choice(vocab)))
        key = int(rng.integers(2))
        keys.append(key)
        show(X_cue if key == 0 else Y_cue)
        for j in range(1, max(LAGS) + 1):
            show(int(rng.choice(vocab)))                       # the changing world: this event's own filler
            if j in LAGS:
                s = org.substrate.state[0]
                rec["bank"][j].append(org.substrate.bank_state[0].copy())
                rec["senses"][j].append(s[:64].copy())
                rec["hidden"][j].append(s[first_hidden:].copy())
        if (e + 1) % 20 == 0:
            print(f"{e + 1}/{n_events} events, {time.time() - t0:.0f}s", flush=True)
    y = np.array(keys, float)
    out = {"seed": seed, "events": n_events, "lags": LAGS, "arm": arm, "bank": ARMS[arm], "trained": trained,
           "acc": {}}
    for name in rec:
        out["acc"][name] = [decode(np.array(rec[name][j]), y) for j in LAGS]
        print(name.ljust(7), " ".join(f"{j}:{a:.2f}" for j, a in zip(LAGS, out["acc"][name])), flush=True)
    bank = np.array(rec["bank"][LAGS[-1]])
    out["bank_amplitude_by_rate"] = np.abs(bank).reshape(len(bank), len(BANK_RATES), -1).mean((0, 2)).tolist()
    out["bank_amplitude_max_by_rate"] = np.abs(bank).reshape(len(bank), len(BANK_RATES), -1).max(2).mean(0).tolist()
    print("bank amplitude by rate (mean, mean of max):", np.round(out["bank_amplitude_by_rate"], 2).tolist(),
          np.round(out["bank_amplitude_max_by_rate"], 2).tolist(), flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4])
