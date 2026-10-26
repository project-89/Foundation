"""d307 (DESIGN 11.85): does the slow bank, built into the organism, separate histories as the standalone probe
predicted? One organism (today's stack, untrained, bank of 96: 16 at each of 6 log-spaced rates), one continuous
trajectory of frozen presentations (the organism's own gap, race and recall; nothing written). Each EVENT: 4 random
cues, then a KEY (cue X or cue Y, at random), then the same 32 filler cues every time. After filler j the state is
recorded: the bank, the senses, the hidden units. A ridge readout (2-fold, alternating events) says from each record
whether the key was X or Y. The senses and hidden units are the organism's own memory without the bank (the control).

usage: python3 probe.py SEED N_EVENTS OUT.json [clean] [hidden]
  hidden: d307c. The organism first learns sets A and B by reward (the Gate's protocol, 96 presentations per cue); the
  bank listens to the hidden units (bank_source "hidden": what was recognized); the keys are two B cues and the prefix
  and fillers come from the other ten trained cues.
  clean: every presentation is the cue's exact code with every sensory unit visible (d307b: is the world's presentation
  noise, a third of the units masked and kappa-4 phase jitter, what limits the bank in situ?)
"""
import json, sys, time
import numpy as np
sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate

LAGS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
CFG = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
       "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit",
       "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "bank": 96}


def decode(X, y):
    """2-fold (alternating events) ridge readout accuracy, best of three ridge strengths."""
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


def main(seed, n_events, out_path, clean=False, hidden=False):
    world = gate.make_bandit_world(seed, width=64)
    cfg = dict(CFG, bank_source="hidden") if hidden else CFG
    org = gate.make_organism(cfg, world, seed)
    rng = np.random.default_rng([seed, 307])
    vocab = list(range(24))                      # the A24 pool
    X_cue, Y_cue = 24, 25                        # two B cues as the keys
    trained = None
    if hidden:
        trained = {}
        trng = np.random.default_rng([seed, 7])
        trained["A"] = gate.train(org, world, world.cues("A"), gate.PER_CUE, trng)
        trained["B"] = gate.train(org, world, world.cues("B"), gate.PER_CUE, trng)
        trained["A_after_B"], _ = gate.evaluate(org, world, "A", 0, gate.EVAL_REPS)
        trained["B_after_B"], _ = gate.evaluate(org, world, "B", 1, gate.EVAL_REPS)
        print("trained", trained, flush=True)
        X_cue, Y_cue = world.cues("B")[0], world.cues("B")[1]
        vocab = world.cues("A") + world.cues("B")[2:]
    fillers = [int(c) for c in rng.choice(vocab, size=max(LAGS))]
    first_hidden = org.body.first_hidden
    rec = {k: {j: [] for j in LAGS} for k in ("bank", "senses", "hidden")}
    keys = []
    t0 = time.time()
    k = 0

    def show(cue):
        nonlocal k
        noisy, mask = world.present(cue, rng, 1)
        if clean:
            noisy, mask = world.cue_codes[cue][None, :].copy(), np.ones_like(mask)
        org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 1307, k]))
        k += 1

    for e in range(n_events):
        for _ in range(4):
            show(int(rng.choice(vocab)))
        key = int(rng.integers(2))
        keys.append(key)
        show(X_cue if key == 0 else Y_cue)
        for j in range(1, max(LAGS) + 1):
            show(fillers[j - 1])
            if j in LAGS:
                s = org.substrate.state[0]
                rec["bank"][j].append(org.substrate.bank_state[0].copy())
                rec["senses"][j].append(s[:64].copy())
                rec["hidden"][j].append(s[first_hidden:].copy())
        if (e + 1) % 20 == 0:
            print(f"{e + 1}/{n_events} events, {time.time() - t0:.0f}s", flush=True)
    y = np.array(keys, float)
    out = {"seed": seed, "events": n_events, "lags": LAGS, "clean": clean, "hidden": hidden, "trained": trained,
           "acc": {}}
    for name in rec:
        out["acc"][name] = [decode(np.array(rec[name][j]), y) for j in LAGS]
        print(name.ljust(7), " ".join(f"{j}:{a:.2f}" for j, a in zip(LAGS, out["acc"][name])), flush=True)
    bank = np.array(rec["bank"][LAGS[-1]])
    out["bank_amplitude_by_rate"] = np.abs(bank).reshape(len(bank), 6, 16).mean((0, 2)).tolist()
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], clean="clean" in sys.argv[4:], hidden="hidden" in sys.argv[4:])
