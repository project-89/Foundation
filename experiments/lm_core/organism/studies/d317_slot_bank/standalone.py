"""d317 standalone (DESIGN 11.96; diagnostic, no claim): does the lit-gated channel with a soft ceiling keep the long
reach once memories recur and quiet slots whisper, as they do in the organism (d315)?

64 slots; 12 cues (fillers 0-9, keys 10 and 11), each lighting its own slot at amplitude AMP with phase jitter 0.3 rad;
every quiet slot whispers each cue at WHISPER of a lit slot's amplitude with coherence 0.56 (d315 diagnostic). N lives
in parallel, each two events of [4 fillers, KEY, fillers to lag max(LAGS)]; the second event's key is decoded (ridge,
trained on NTR lives, tested on the rest). Bells per row: log-spaced rates 3^0 ... 3^-(bells-1) per time unit, P time
units per item (d314's convention: time constants 0.5 x 3^k items).
Read-ins:
  ADD   a row per slot, additive, ungated, hard cap (d315's rows)
  MIX   a random unit-norm mix over the 64 slots, as many units, additive, hard cap (d315's mix768 form)
  CHAN  a row per slot through the lit-gated channel: only the lit slot strikes, moving its bells a fraction F of the
        way to its phase at the ceiling B; no cap
usage: python3 standalone.py ARM BELLS [BELLS ...]   (prints one line per bell count)
"""
import sys

import numpy as np

S, N_CUES, KEYS, FILLERS = 64, 12, (10, 11), np.arange(10)
AMP, P, T = 2.0, 2.0, 0.05
WHISPER, COHERENCE, JITTER = 0.026, 0.56, 0.3
CAP = B = 16.0
F = 0.25
LAGS = [1, 4, 16, 64, 256, 1024, 2048]
N, NTR = 3000, 2000


def run(arm, bells, seed=1):
    rng = np.random.default_rng([seed, bells, ("ADD", "MIX", "CHAN").index(arm)])
    rates = np.repeat(3.0 ** -np.arange(bells), S)                     # rate-major: unit (r, s) = r * S + s
    a = np.exp(-rates * P).astype(np.float32)
    gain = ((1 - a) / rates).astype(np.float32)
    sd = np.sqrt(T * (1 - a * a) / 2).astype(np.float32)               # per real component: stationary var T
    cue_phase = rng.uniform(0, 2 * np.pi, N_CUES)
    whisper_phase = rng.uniform(0, 2 * np.pi, (N_CUES, S))
    if arm == "MIX":
        pat = rng.standard_normal((len(rates), S)) + 1j * rng.standard_normal((len(rates), S))
        pat /= np.linalg.norm(pat, axis=1, keepdims=True)
        mixT = (np.sqrt(S) * pat.conj()).T.astype(np.complex64)       # rms projection of one slot ~ 1
    z = np.zeros((N, len(rates)), np.complex64)
    rows = np.arange(N)

    def show(cues):
        nonlocal z
        lit = AMP * np.exp(1j * (cue_phase[cues] + JITTER * rng.standard_normal(N)))
        z = a * z
        if arm == "CHAN":
            for r in range(bells):
                q = r * S + cues
                zq = z[rows, q]
                z[rows, q] = zq + F * (B * np.exp(1j * np.angle(lit)) - zq)
        else:
            inc = np.exp(1j * rng.uniform(0, 2 * np.pi, (N, S)))
            slots = WHISPER * AMP * (COHERENCE * np.exp(1j * whisper_phase[cues]) + np.sqrt(1 - COHERENCE ** 2) * inc)
            slots[rows, cues] = lit
            drive = np.tile(slots, (1, bells)) if arm == "ADD" else slots.astype(np.complex64) @ mixT
            z = z + gain * drive
        z = z + sd * (rng.standard_normal(z.shape, np.float32) + 1j * rng.standard_normal(z.shape, np.float32))
        if arm != "CHAN":
            r_ = np.abs(z)
            z = np.where(r_ > CAP, z * (CAP / np.maximum(r_, 1e-30)), z).astype(np.complex64)

    out, key = {}, None
    for event in range(2):
        for _ in range(4):
            show(rng.choice(FILLERS, N))
        key = rng.integers(0, 2, N)
        show(np.array(KEYS)[key])
        for j in range(1, max(LAGS) + 1):
            show(rng.choice(FILLERS, N))
            if event == 1 and j in LAGS:
                out[j] = decode(z, key)
    amp = np.abs(z).reshape(N, bells, S)[:, -1, :]
    return [out[j] for j in LAGS], float(amp[:, N_CUES:].mean()), float(amp[:, list(KEYS)].mean())


def decode(z, key):
    X = np.concatenate([z.real, z.imag], 1).astype(np.float64)
    mu, s = X[:NTR].mean(0), X[:NTR].std(0) + 1e-12
    Xs = np.concatenate([(X - mu) / s, np.ones((len(X), 1))], 1)
    y = 2.0 * key - 1
    best = 0.0
    for alpha in (1e-3, 1.0, 10.0, 100.0):
        w = np.linalg.solve(Xs[:NTR].T @ Xs[:NTR] + alpha * np.eye(Xs.shape[1]), Xs[:NTR].T @ y[:NTR])
        best = max(best, float(((Xs[NTR:] @ w > 0) == (y[NTR:] > 0)).mean()))
    return best


def horizon(acc, level=0.75):
    h = 0
    for j, x in zip(LAGS, acc):
        if x < level:
            break
        h = j
    return h


if __name__ == "__main__":
    arm = sys.argv[1]
    for bells in map(int, sys.argv[2:]):
        acc, never, keyrow = run(arm, bells)
        print(f"{arm:4s} bells {bells:2d} horizon(0.75) {horizon(acc):5d}  "
              + " ".join(f"{j}:{x:.2f}" for j, x in zip(LAGS, acc))
              + f"  slowest bell: never-lit rows {never:.2f}, key rows {keyrow:.2f}", flush=True)
