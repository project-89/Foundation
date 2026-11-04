"""d387 / DESIGN 11.193: the phase bank, standalone (development). A model of the slot bank and an ideal reader, not the
organism: one row of 6 bells per item, struck when the item is presented; at each target onset the bank is read and a
reward-only learner (one row per (target, action), the delta rule with family credit's exact labels) picks an action.
The arms differ only in how a bell is struck, whether it turns, and how it is read:

  amp05  as built: a strike moves the bell a quarter of the way to the ceiling at the slot's phase (the soft ceiling);
         no rotation; the reading is the amplitude's deviation from its slow average in thermal units, floored at 3,
         pooled per band, times the read prior min(1, (w_b/w_2)^0.5), then normalized (organism.py _read_bells).
  amp0   the same with the prior off (11.191's lever).
  ph     the phase bank: an impulse strike adds a fixed phasor (the same deposit on a quiet bell); band b turns by a
         quarter turn per e-fold (omega_b = pi / (2 tau_b), world-agnostic); the reading is the complex state in thermal
         units, pooled per band, normalized; complex rows read Re(conj(w) . x).
  phi    the phase bank without rotation (isolates the strike and the complex read from the clock).
  pho    the phase bank with an oracle clock: every band a quarter turn per trial (omega = pi / (2 P), P the trial
         length), which puts the previous trial's items in quadrature (PhaseRead.quadrature_previous).

The world is d369/d378's history world in miniature: K = 8 contexts (classes k mod 4), T = 2 targets with their own
permutations of 4 actions, DEPTH - 1 fillers (the same items in the same order every trial; the write gate's leak lets
each strike at 0.1 of a full strike), PER_COMBO trials per (context, target) in shuffled order, then an evaluation (24
per combination, learning off) and a shuffled null (each target's reading taken from another evaluation trial). The
slot's strike phase is fixed per item (measured in the organism: its context home's slow bells repeat their phase
across trials at coherence 0.93-1.00; DESIGN 11.193). Heavy bells: stationary variance T per component at every rate.
usage: python3 probe.py ARM SEED DEPTH PER_COMBO OUT.json"""
import json
import sys
import time

import numpy as np

TAU = np.array([2.0, 6.0, 18.0, 54.0, 162.0, 486.0])     # effective e-folds per presentation (DESIGN 11.152 (1))
R_EFF = 1.0 / TAU
R_NOM = 3.0 ** -np.arange(6)                              # nominal rates: the loss-channel weights
LW = (1 - np.exp(-R_NOM)) / (1 - np.exp(-1))
TEMP, CEIL, FRAC, LEAK = 0.05, 16.0, 0.25, 0.1            # heat, ceiling, strike fraction, the write gate's leak
ADAPT, FLOOR, POOL, ETA, EPS = 100.0, 3.0, 2.0, 0.5, 0.1
K, T_TARGETS, A, EVAL_PER = 8, 2, 4, 24
TH_SD = np.sqrt((4 - np.pi) / 2) * np.sqrt(TEMP) * np.sqrt(ADAPT / (ADAPT + 1.0 / R_NOM))   # _thermal_sd, per band
QUIET = np.sqrt(np.pi / 2) * np.sqrt(TEMP)                # a quiet bell's mean amplitude (Rayleigh)
ARMS = {
    "amp05": dict(strike="relax", clock="none", read="amp", prior=0.5),
    "amp0": dict(strike="relax", clock="none", read="amp", prior=0.0),
    "ph": dict(strike="impulse", clock="band", read="complex", prior=0.0),
    "phi": dict(strike="impulse", clock="none", read="complex", prior=0.0),
    "pho": dict(strike="impulse", clock="trial", read="complex", prior=0.0),
}


def run(arm, seed, depth, per_combo):
    cfg = ARMS[arm]
    rng = np.random.default_rng([20261104, 387, seed, depth])
    n_items = K + T_TARGETS + (depth - 1)
    targets = [K + t for t in range(T_TARGETS)]
    fillers = list(range(K + T_TARGETS, n_items))
    perm = [rng.permutation(A) for _ in range(T_TARGETS)]
    answer = lambda t, k: int(perm[t][k % 4])
    slot_phase = rng.uniform(-np.pi, np.pi, size=n_items)    # each item's strike phase (fixed per item)
    P = depth + 1                                            # presentations per trial
    if cfg["clock"] == "band":
        omega = np.pi / (2 * TAU)
    elif cfg["clock"] == "trial":
        omega = np.full(6, np.pi / (2 * P))
    else:
        omega = np.zeros(6)
    step = np.exp(-R_EFF + 1j * omega)                       # one presentation of free evolution, per band
    noise_sd = np.sqrt(TEMP * (1 - np.exp(-2 * R_EFF)))      # keeps the stationary variance T per component
    z = np.zeros((n_items, 6), complex)
    m = np.zeros((n_items, 6))                               # slow average of |z| (the amplitude reading)
    prior = np.minimum(1.0, (LW / LW[2]) ** cfg["prior"]) if cfg["prior"] > 0 else np.ones(6)
    dim = n_items * 6
    W = np.zeros((T_TARGETS, A, dim), complex if cfg["read"] == "complex" else float)
    nrng = np.random.default_rng([20261104, 388, seed, depth])

    def evolve():
        nonlocal z
        z = z * step + noise_sd * (nrng.standard_normal(z.shape) + 1j * nrng.standard_normal(z.shape))

    def strike(i, s):
        nonlocal z
        v = np.exp(1j * slot_phase[i])
        if cfg["strike"] == "relax":
            z[i] = z[i] + s * FRAC * (CEIL * v - z[i])
        else:
            z[i] = z[i] + s * FRAC * CEIL * v                # the same deposit on a quiet bell, added

    def onset():
        """Every presentation's onset moves the slow average of the amplitudes (organism.py _gain_onset)."""
        nonlocal m
        m = m + (np.abs(z) - m) / ADAPT

    def read():
        if cfg["read"] == "amp":
            d = (np.abs(z) - m) / TH_SD                      # deviation in thermal units (read_floor_source thermal)
            E = np.where(d > FLOOR, d, 0.0)                  # hard floor
            R = E / (POOL + np.linalg.norm(E, axis=0, keepdims=True))
            R = R * prior[None, :]
        else:                                                # the same floor gates the bell; its phase passes
            U = np.where(np.abs(z) > QUIET + FLOOR * TH_SD[None, :], z / TH_SD[None, :], 0.0)
            R = U / (POOL + np.linalg.norm(U, axis=0, keepdims=True))
        x = R.T.ravel()                                       # band-major, as the organism
        n = np.linalg.norm(x)
        return x / n if n > 0 else x

    def q(t, x):
        return np.real(np.conj(W[t]) @ x) if np.iscomplexobj(W) else W[t] @ x

    def learn(t, a, x, rewarded):
        e_rows = [a] if not rewarded else list(range(A))
        for b in e_rows:
            target = 1.0 if (rewarded and b == a) else 0.0
            err = target - q(t, x)[b]
            W[t, b] = W[t, b] + ETA * err * x

    def trial(k, t, learn_on, eps):
        onset(); strike(k, 1.0); evolve()
        for f in fillers:
            onset(); strike(f, LEAK); evolve()
        x = read(); onset()
        a = int(np.argmax(q(t, x))) if rng.random() >= eps else int(rng.integers(A))
        right = a == answer(t, k)
        if learn_on:
            learn(t, a, x, right)
        strike(targets[t], 1.0); evolve()
        return right, a, x

    order = [(k, t) for k in range(K) for t in range(T_TARGETS) for _ in range(per_combo)]
    rng.shuffle(order)
    curve, prev_k = [], None
    for k, t in order:
        right, _, _ = trial(k, t, True, EPS)
        curve.append(int(right))
    ev = [(k, t) for k in range(K) for t in range(T_TARGETS) for _ in range(EVAL_PER)]
    rng.shuffle(ev)
    rights, acts, xs, prevs = [], [], [], []
    prev = order[-1][0]
    for k, t in ev:
        right, a, x = trial(k, t, False, 0.0)
        rights.append(right); acts.append(a); xs.append(x); prevs.append(prev)
        prev = k
    # proactive confusions: errors that give the previous trial's context's answer (when it differs)
    conf = [acts[i] == answer(ev[i][1], prevs[i]) for i in range(len(ev))
            if not rights[i] and answer(ev[i][1], prevs[i]) != answer(ev[i][1], ev[i][0])]
    perm_idx = rng.permutation(len(ev))
    shuffled = np.mean([int(np.argmax(q(ev[i][1], xs[perm_idx[i]])) == answer(ev[i][1], ev[i][0]))
                        for i in range(len(ev))])
    n8 = len(curve) // 8
    return {"arm": arm, "seed": seed, "depth": depth, "per_combo": per_combo, **cfg,
            "eval": float(np.mean(rights)), "shuffled": float(shuffled),
            "proactive_share_of_errors": float(np.mean(conf)) if conf else None, "n_confusable_errors": len(conf),
            "eighths": [float(np.mean(curve[i * n8:(i + 1) * n8])) for i in range(8)]}


if __name__ == "__main__":
    arm, seed, depth, per_combo, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    t0 = time.time()
    res = run(arm, seed, depth, per_combo)
    res["seconds"] = time.time() - t0
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("arm", "seed", "depth", "eval", "shuffled", "proactive_share_of_errors",
                                          "eighths", "seconds")}))
