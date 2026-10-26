"""d315 diagnostic (DESIGN 11.94; no claim): why the rows fill. Does every hidden unit answer every cue below threshold,
so that a row of slow units per hidden unit still hears a little of everything?

The rows768 organism of probe.py (seed 105), trained the same way (sets A and B by reward), then 400 noisy presentations
from the same 12 cues (the keys and the ten fillers), learning off. After each presentation: the hidden units' state
and the bank's state.
usage: python3 row_diag.py [SEED] [N]
"""
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import BANK_RATES  # noqa: E402
from probe import ARMS, CFG  # noqa: E402

LIT = 0.526        # the hidden unit's threshold between quiet and lit


def main(seed=105, n=400):
    world = gate.make_bandit_world(seed, width=64)
    org = gate.make_organism(dict(CFG, **ARMS["rows768"]), world, seed)
    trng = np.random.default_rng([seed, 7])
    gate.train(org, world, world.cues("A"), gate.PER_CUE, trng)
    gate.train(org, world, world.cues("B"), gate.PER_CUE, trng)
    cues = world.cues("A") + world.cues("B")
    rng = np.random.default_rng([seed, 9315])
    fh = org.body.first_hidden
    H, C, B = [], [], []
    for k in range(n):
        cue = int(rng.choice(cues))
        noisy, mask = world.present(cue, rng, 1)
        org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2315, k]))
        H.append(org.substrate.state[0, fh:].copy())
        B.append(org.substrate.bank_state[0].copy())
        C.append(cue)
    H, B, C = np.array(H), np.array(B), np.array(C)
    n_hidden = H.shape[1]
    lit = np.abs(H) > LIT
    ever = lit.any(0)
    print(f"hidden units {n_hidden}; ever lit {ever.sum()}; mean lit per presentation {lit.sum(1).mean():.2f}")
    q = np.where(lit, np.nan, np.abs(H))
    print(f"mean |h| when quiet: {np.nanmean(q):.3f} (ever-lit units {np.nanmean(q[:, ever]):.3f}, "
          f"never-lit {np.nanmean(q[:, ~ever]):.3f})")
    coh = []
    for c in np.unique(C):
        Hc = np.where(lit[C == c], np.nan, H[C == c])
        m = np.nanmean(Hc, 0)
        a = np.nanmean(np.abs(Hc), 0)
        coh.append(np.abs(m) / np.maximum(a, 1e-12))
    coh = np.array(coh)
    print(f"quiet-response coherence per cue (|mean h| / mean |h|): median {np.nanmedian(coh):.2f}, "
          f"never-lit units {np.nanmedian(coh[:, ~ever]):.2f}")
    slow = np.abs(B[-100:]).reshape(100, len(BANK_RATES), n_hidden)
    for r in range(len(BANK_RATES)):
        print(f"rate {BANK_RATES[r]:.4f}: row amplitude ever-lit {slow[:, r, ever].mean():.2f}  "
              f"never-lit {slow[:, r, ~ever].mean():.2f}  (cap 16)")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]) if a else 105, int(a[1]) if len(a) > 1 else 400)
