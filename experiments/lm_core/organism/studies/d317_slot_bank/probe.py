"""d317 in the living organism (DESIGN 11.96): does the lit-gated slot bank keep the key's record where d315's banks
lost it? Development, no claim.

d315's protocol (seed 105; trained on sets A and B by reward, 96 presentations per cue; noisy presentations; keys = two
B cues; prefix and fillers from the other ten trained cues; each event draws its own fillers), with lags to 128 and the
events split into shards: every shard trains the same organism (same seed) and draws its own events (rng [seed, 317,
shard]). The bank's state after each lag is saved, so decode.py pools the shards. The bank pushes nothing back, on
its own noise generator, so the body's life is the same in every arm.
arms:
  slots6   384 units: a row of 6 bells per memory slot, through the lit-gated channel (bank_source "slots")
  slots10  640 units: the same with 10 bells (slowest time constant about 9,800 presentations)
usage: python3 probe.py SEED N_EVENTS SHARD OUT.npz ARM
"""
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

LAGS = [1, 2, 4, 8, 16, 32, 64, 128]
CFG = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
       "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit",
       "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap"}
ARMS = {"slots6": {"bank": 384, "bank_source": "slots"},
        "slots10": {"bank": 640, "bank_source": "slots", "bank_bells": 10}}


def main(seed, n_events, shard, out_path, arm):
    world = gate.make_bandit_world(seed, width=64)
    org = gate.make_organism(dict(CFG, **ARMS[arm]), world, seed)
    trng = np.random.default_rng([seed, 7])
    trained = {"A": gate.train(org, world, world.cues("A"), gate.PER_CUE, trng),
               "B": gate.train(org, world, world.cues("B"), gate.PER_CUE, trng)}
    print("trained", trained, flush=True)
    rng = np.random.default_rng([seed, 317, shard])
    X_cue, Y_cue = world.cues("B")[0], world.cues("B")[1]
    vocab = world.cues("A") + world.cues("B")[2:]
    bank = {j: [] for j in LAGS}
    keys = []
    t0 = time.time()
    k = 0

    def show(cue):
        nonlocal k
        noisy, mask = world.present(cue, rng, 1)
        org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 1317, shard, k]))
        k += 1

    for e in range(n_events):
        for _ in range(4):
            show(int(rng.choice(vocab)))
        key = int(rng.integers(2))
        keys.append(key)
        show(X_cue if key == 0 else Y_cue)
        for j in range(1, max(LAGS) + 1):
            show(int(rng.choice(vocab)))
            if j in LAGS:
                bank[j].append(org.substrate.bank_state[0].copy())
        if (e + 1) % 10 == 0:
            print(f"{e + 1}/{n_events} events, {time.time() - t0:.0f}s", flush=True)
    np.savez_compressed(out_path, keys=np.array(keys), lags=np.array(LAGS),
                        bank=np.array([bank[j] for j in LAGS]), bells=len(org.bank_rates),
                        registers=org.body.registers)


if __name__ == "__main__":
    s, n, sh, out, arm = sys.argv[1:6]
    main(int(s), int(n), int(sh), out, arm)
