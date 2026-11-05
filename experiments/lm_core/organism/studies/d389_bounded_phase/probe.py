"""d389 / DESIGN 11.197: the bounded phase bank, standalone (development). d387's model of the slot bank and an ideal
reader (one row of 6 bells per item; at each target onset the bank is read and a reward-only learner, one row per
(target, action) trained by the delta rule with family credit's exact labels, picks an action), extended so that it can
show 11.195 (b)'s failure and test its repairs (BoundedPhaseBank.lean):

  WORLDS   "distinct": d387's history world in miniature: DEPTH - 1 distinct fillers in a fixed order, each striking
           at the write gate's leak 0.1; context and target strikes 1.0.
           "vocab": the vocabulary world (DESIGN 11.195): the DEPTH - 1 filler positions are the first DEPTH - 1 of one
           fixed sequence per seed over V = 16 recurring items with no immediate repeat. Strike strengths as measured on
           the organism's 64-back traces (DESIGN 11.197; the slot's resource after the presentation): fillers uniform on
           [0.4, 1.0] (mean 0.7: the write gate stays open), contexts uniform on [0.8, 1.0], targets on [0.9, 1.0].
  STRIKES  "relax": the soft ceiling, a fraction s F of the way to C u (as built for amplitude);
           "add": the phase organ as built, adds s F C u (the same deposit on a quiet bell);
           "cap": add, then a radial cap at C (any radial law keeps the phase: BoundedPhaseBank.radial_phasor).
  CLOCKS   "none"; "band" with k: band b turns k pi / (2 tau_b) per presentation (k = 1 as built: a quarter turn per
           e-fold; k = 3 the ladder rule, BoundedPhaseBank.ladder_clock_rule); "trial": an oracle quarter turn per trial.
  READS    "amp": the organism's amplitude reading (organism.py _read_bells: the deviation from the slow average in
           thermal units, floored at 3, pooled per band, prior off, normalized); "phase": the organism's read_phase,
           the same floored, pooled reading times each bell's unit phasor; complex rows read Re(conj(w) . x).

Each presentation: the slow average moves (onset), the presented item strikes, then one presentation of free time
(decay, heavy noise of stationary variance T per component, the clock's turn). The bank is read at the target's onset.
Reported per run: evaluation (24 per combination, learning off), a shuffled null, the training curve by eighths, the
previous trial's confusions (errors giving the previous trial's context's answer: share of confusable errors and per
evaluation trial), the largest bell at the evaluation reads, the context's share of the reading's power.
usage: python3 probe.py WORLD ARM SEED DEPTH PER_COMBO OUT.json"""
import json
import sys
import time

import numpy as np

TAU = np.array([2.0, 6.0, 18.0, 54.0, 162.0, 486.0])     # effective e-folds per presentation (DESIGN 11.152 (1))
R_EFF = 1.0 / TAU
R_NOM = 3.0 ** -np.arange(6)
TEMP, CEIL, FRAC = 0.05, 16.0, 0.25                        # heat, ceiling, strike fraction
ADAPT, FLOOR, POOL, ETA, EPS = 100.0, 3.0, 2.0, 0.5, 0.1
K, T_TARGETS, A, EVAL_PER, VOCAB = 8, 2, 4, 24, 16
TH_SD = np.sqrt((4 - np.pi) / 2) * np.sqrt(TEMP) * np.sqrt(ADAPT / (ADAPT + 1.0 / R_NOM))   # _thermal_sd, per band
STRENGTH = {"distinct": {"ctx": (1.0, 1.0), "tgt": (1.0, 1.0), "fill": (0.1, 0.1)},
            "vocab": {"ctx": (0.8, 1.0), "tgt": (0.9, 1.0), "fill": (0.4, 1.0)}}
ARMS = {
    "amp0": dict(strike="relax", clock="none", k=0, read="amp"),      # FCXP0
    "ph1": dict(strike="add", clock="band", k=1, read="phase"),       # FCXPH as built
    "pha3": dict(strike="add", clock="band", k=3, read="phase"),      # the fast clock alone
    "phr1": dict(strike="relax", clock="band", k=1, read="phase"),    # the bound alone
    "phr2": dict(strike="relax", clock="band", k=2, read="phase"),
    "phr3": dict(strike="relax", clock="band", k=3, read="phase"),    # the bound and the ladder clock
    "phc3": dict(strike="cap", clock="band", k=3, read="phase"),      # a radial cap instead of the soft ceiling
    "phro": dict(strike="relax", clock="trial", k=0, read="phase"),   # the bound and an oracle trial clock
    # 11.197 (b): the reading's horizon and the crowding. adapt k_a: each band's slow average on its own clock
    # (organism.py adapt_clock: alpha_b = min(1/ADAPT, k_a / tau_b), a running mean at first; the thermal spread
    # follows); read "raw": d387's read of the complex state itself (no slow average); clock "step": an oracle event
    # clock, every band a quarter turn at each trial's start and never within a trial.
    "ampK": dict(strike="relax", clock="none", k=0, read="amp", adapt=1 / 3),
    "phr1K": dict(strike="relax", clock="band", k=1, read="phase", adapt=1 / 3),
    "phr3K": dict(strike="relax", clock="band", k=3, read="phase", adapt=1 / 3),
    "phx1": dict(strike="relax", clock="band", k=1, read="raw"),
    "phix": dict(strike="add", clock="band", k=1, read="raw"),        # d387's ph
    "phrs": dict(strike="relax", clock="step", k=0, read="phase"),
    "phrsK": dict(strike="relax", clock="step", k=0, read="phase", adapt=1 / 3),
    # 11.197 (d): PHASE BELLS BESIDE AMPLITUDE BELLS. The amplitude bells as in ampK or amp0 (still, relaxing, the
    # deviation read); each slot also has a second row of 6 bells (pb), struck by the same strikes at the same strength
    # with the relaxing strike, turned by the band clock k, read by their own read and averages, on their own noise.
    # Each channel's reading is normalized on its own and the two are concatenated (equal weight).
    "dK1": dict(strike="relax", clock="none", k=0, read="amp", adapt=1 / 3, pb=dict(k=1, read="phase", adapt=1 / 3)),
    "dK3": dict(strike="relax", clock="none", k=0, read="amp", adapt=1 / 3, pb=dict(k=3, read="phase", adapt=1 / 3)),
    "d03": dict(strike="relax", clock="none", k=0, read="amp", pb=dict(k=3, read="phase", adapt=0.0)),
    "dKx1": dict(strike="relax", clock="none", k=0, read="amp", adapt=1 / 3, pb=dict(k=1, read="raw", adapt=0.0)),
}
QUIET = np.sqrt(np.pi / 2) * np.sqrt(TEMP)                # a quiet bell's mean amplitude (Rayleigh; d387's raw read)


def vocab_sequence(seed, length):
    """One fixed filler sequence per seed over VOCAB items, no immediate repeat (history_world_vocab's rule)."""
    rng = np.random.default_rng([20261105, 389, seed])
    seq = [int(rng.integers(VOCAB))]
    while len(seq) < length:
        nxt = int(rng.integers(VOCAB - 1))
        seq.append(nxt if nxt < seq[-1] else nxt + 1)
    return seq


def run(world, arm, seed, depth, per_combo):
    cfg = ARMS[arm]
    rng = np.random.default_rng([20261104, 387, seed, depth])
    srng = np.random.default_rng([20261105, 390, seed, depth])       # strike strengths (the same for every arm)
    targets = [K + t for t in range(T_TARGETS)]
    if world == "vocab":
        n_items = K + T_TARGETS + VOCAB
        fillers = [K + T_TARGETS + i for i in vocab_sequence(seed, 255)[: depth - 1]]
    else:
        n_items = K + T_TARGETS + (depth - 1)
        fillers = list(range(K + T_TARGETS, n_items))
    lo = STRENGTH[world]
    perm = [rng.permutation(A) for _ in range(T_TARGETS)]
    answer = lambda t, k: int(perm[t][k % 4])
    slot_phase = rng.uniform(-np.pi, np.pi, size=n_items)    # each item's strike phase (fixed per item)
    P = depth + 1                                            # presentations per trial
    if cfg["clock"] == "band":
        omega = cfg["k"] * np.pi / (2 * TAU)
    elif cfg["clock"] == "trial":
        omega = np.full(6, np.pi / (2 * P))
    else:
        omega = np.zeros(6)
    step = np.exp(-R_EFF + 1j * omega)
    noise_sd = np.sqrt(TEMP * (1 - np.exp(-2 * R_EFF)))
    z = np.zeros((n_items, 6), complex)
    m = np.zeros((n_items, 6))
    ka = cfg.get("adapt", 0.0)
    alpha = np.minimum(1.0 / ADAPT, ka / TAU) if ka > 0 else None      # per-band slow averages (adapt_clock)
    th_sd = (np.sqrt((4 - np.pi) / 2) * np.sqrt(TEMP) * np.sqrt((1 / alpha) / ((1 / alpha) + 1.0 / R_NOM))
             if alpha is not None else TH_SD)
    n_onsets = [0]
    pb = cfg.get("pb")                                        # 11.197 (d): the phase bells, if any
    dim = n_items * 6 * (2 if pb else 1)
    W = np.zeros((T_TARGETS, A, dim), complex if (cfg["read"] in ("phase", "raw") or pb) else float)
    nrng = np.random.default_rng([20261104, 388, seed, depth])
    probe = {"zmax": [], "share": []}
    if pb:
        zp = np.zeros((n_items, 6), complex)
        mp = np.zeros((n_items, 6))
        step_p = np.exp(-R_EFF + 1j * (pb["k"] * np.pi / (2 * TAU)))
        alpha_p = np.minimum(1.0 / ADAPT, pb["adapt"] / TAU) if pb["adapt"] > 0 else None
        th_sd_p = (np.sqrt((4 - np.pi) / 2) * np.sqrt(TEMP) * np.sqrt((1 / alpha_p) / ((1 / alpha_p) + 1.0 / R_NOM))
                   if alpha_p is not None else TH_SD)
        n_onsets_p = [0]
        nrng_p = np.random.default_rng([20261105, 391, seed, depth])   # the phase bells' own noise

    def evolve():
        nonlocal z, zp
        z = z * step + noise_sd * (nrng.standard_normal(z.shape) + 1j * nrng.standard_normal(z.shape))
        if pb:
            zp = zp * step_p + noise_sd * (nrng_p.standard_normal(zp.shape) + 1j * nrng_p.standard_normal(zp.shape))

    def strike(i, kind):
        a, b = lo[kind]
        s = a if a == b else float(srng.uniform(a, b))
        v = np.exp(1j * slot_phase[i])
        if pb:                                                # the same strike on the phase bells (relaxing)
            zp[i] = zp[i] + s * FRAC * (CEIL * v - zp[i])
        if cfg["strike"] == "relax":
            z[i] = z[i] + s * FRAC * (CEIL * v - z[i])
        else:
            z[i] = z[i] + s * FRAC * CEIL * v
            if cfg["strike"] == "cap":
                mag = np.abs(z[i])
                z[i] = np.where(mag > CEIL, z[i] * (CEIL / np.maximum(mag, 1e-300)), z[i])

    def onset():
        nonlocal m, mp
        if alpha is None:
            m = m + (np.abs(z) - m) / ADAPT
        else:
            n_onsets[0] += 1
            m = m + (np.abs(z) - m) * np.maximum(alpha, 1.0 / n_onsets[0])[None, :]
        if pb:
            if alpha_p is None:
                mp = mp + (np.abs(zp) - mp) / ADAPT
            else:
                n_onsets_p[0] += 1
                mp = mp + (np.abs(zp) - mp) * np.maximum(alpha_p, 1.0 / n_onsets_p[0])[None, :]

    def read_bank(zz, mm, ths, mode):
        if mode == "raw":                                     # d387's complex read: the state itself, floored
            U = np.where(np.abs(zz) > QUIET + FLOOR * ths[None, :], zz / ths[None, :], 0.0)
            R = U / (POOL + np.linalg.norm(U, axis=0, keepdims=True))
        else:
            d = (np.abs(zz) - mm) / ths
            E = np.where(d > FLOOR, d, 0.0)
            R = E / (POOL + np.linalg.norm(E, axis=0, keepdims=True))
        if mode == "phase":
            mag = np.abs(zz)
            R = R * np.where(mag > 0, zz / np.where(mag > 0, mag, 1.0), 1.0)
        x = R.T.ravel()                                       # band-major, as the organism
        n = np.linalg.norm(x)
        return x / n if n > 0 else x

    def read():
        x = read_bank(z, m, th_sd, cfg["read"])
        if pb:                                                # each channel normalized on its own, equal weight
            x = np.concatenate([x, read_bank(zp, mp, th_sd_p, pb["read"])]) / np.sqrt(2.0)
        return x

    def q(t, x):
        return np.real(np.conj(W[t]) @ x) if np.iscomplexobj(W) else W[t] @ x

    def learn(t, a, x, rewarded):
        for b in ([a] if not rewarded else range(A)):
            target = 1.0 if (rewarded and b == a) else 0.0
            W[t, b] = W[t, b] + ETA * (target - q(t, x)[b]) * x

    def trial(k, t, learn_on, eps, record=False):
        nonlocal z
        if cfg["clock"] == "step":                            # the oracle event clock: a quarter turn per trial
            z = z * 1j
        onset(); strike(k, "ctx"); evolve()
        for f in fillers:
            onset(); strike(f, "fill"); evolve()
        x = read()
        if record:
            probe["zmax"].append(float(max(np.abs(z).max(), np.abs(zp).max() if pb else 0.0)))
            idx = np.arange(6) * n_items + k
            if pb:
                idx = np.concatenate([idx, idx + 6 * n_items])
            probe["share"].append(float(np.sum(np.abs(x[idx]) ** 2)))
        onset()
        a = int(np.argmax(q(t, x))) if rng.random() >= eps else int(rng.integers(A))
        right = a == answer(t, k)
        if learn_on:
            learn(t, a, x, right)
        strike(targets[t], "tgt"); evolve()
        return right, a, x

    order = [(k, t) for k in range(K) for t in range(T_TARGETS) for _ in range(per_combo)]
    rng.shuffle(order)
    curve = []
    for k, t in order:
        right, _, _ = trial(k, t, True, EPS)
        curve.append(int(right))
    ev = [(k, t) for k in range(K) for t in range(T_TARGETS) for _ in range(EVAL_PER)]
    rng.shuffle(ev)
    rights, acts, xs, prevs = [], [], [], []
    prev = order[-1][0]
    for k, t in ev:
        right, a, x = trial(k, t, False, 0.0, record=True)
        rights.append(right); acts.append(a); xs.append(x); prevs.append(prev)
        prev = k
    confusable = [i for i in range(len(ev)) if answer(ev[i][1], prevs[i]) != answer(ev[i][1], ev[i][0])]
    prev_err = [i for i in confusable if not rights[i] and acts[i] == answer(ev[i][1], prevs[i])]
    wrong_conf = [i for i in confusable if not rights[i]]
    perm_idx = rng.permutation(len(ev))
    shuffled = np.mean([int(np.argmax(q(ev[i][1], xs[perm_idx[i]])) == answer(ev[i][1], ev[i][0]))
                        for i in range(len(ev))])
    n8 = len(curve) // 8
    return {"world": world, "arm": arm, "seed": seed, "depth": depth, "per_combo": per_combo, **cfg,
            "eval": float(np.mean(rights)), "shuffled": float(shuffled),
            "previous_share_of_errors": float(len(prev_err) / len(wrong_conf)) if wrong_conf else None,
            "previous_errors_per_trial": float(len(prev_err) / len(ev)),
            "zmax": float(np.max(probe["zmax"])), "context_share": float(np.mean(probe["share"])),
            "eighths": [float(np.mean(curve[i * n8:(i + 1) * n8])) for i in range(8)]}


if __name__ == "__main__":
    world, arm, seed, depth, per_combo, out = (sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]),
                                               int(sys.argv[5]), sys.argv[6])
    t0 = time.time()
    res = run(world, arm, seed, depth, per_combo)
    res["seconds"] = time.time() - t0
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("world", "arm", "seed", "depth", "eval", "shuffled", "zmax",
                                          "context_share", "previous_errors_per_trial", "seconds")}))
