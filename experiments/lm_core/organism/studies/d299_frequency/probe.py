"""
d299: the pitch probe (v15/DESIGN.md 11.76). Development, no claim. One process, numpy.

Does frequency (pitch) help the organism, and do classical harmonic relations help or not?

  A. Pitch as an address: the organism's hidden units with a detuning (A1 one register's bandwidth; A2 the race with
     memories split across frequency bands, against the matched control of separate one-band organisms).
  B. Harmonics: B1 one receiver's response spectrum under three couplings; B2 two mutually coupled oscillators, the
     devil's staircase of mode-locking.
  C. A clock: elapsed time decoded from the phase pattern of a frequency bank (harmonic, just, equal-tempered,
     log-spaced, random).

Every register is integrated in its own rotating frame. A drive that rotates at detuning d in that frame is added with
its exact step integral, F e^{i d t} (e^{i d DT} - 1) / (i d), so large detunings integrate exactly.

    python3 probe.py [A1|A2cal|A2|B1|B2cal|B2|C|all]      results land in results/ (JSON + report.txt + figure)
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.special import i0e, iv

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")

# the organism's constants (organism/body.py, dynamics.py)
DT = 0.01
TEMP = 0.05
EXC_HIDDEN = -0.2              # hidden drift: (-0.2 + r^2 - r^4) w
LIT_UNIT = 0.5257              # unstable root: r^2 = (1 - sqrt(0.2)) / 2
LIT_THRESHOLD = 2 * LIT_UNIT ** 2   # a register (two units) is lit above this power
LATERAL = 4.0                  # lit-only lateral inhibition
KEY_NORM = 1.2                 # every key row has norm 1.2
SENS_AMP = 2.0                 # a clamped sensory unit's amplitude: r^3 - r - 6 = 0
AMP_MAX = 6.0
WIDTH = 16
NOISE = math.sqrt(2 * TEMP * DT)


def hidden_drift(w):
    a2 = (w * w.conj()).real
    return (EXC_HIDDEN + a2 - a2 * a2) * w


def step_integral(d):
    """The exact integral over one step of e^{i d s} ds, divided by e^{i d t}: (e^{i d DT} - 1) / (i d)."""
    d = np.asarray(d, dtype=float)
    safe = np.where(np.abs(d) < 1e-12, 1.0, d)
    return np.where(np.abs(d) < 1e-12, DT, (np.exp(1j * safe * DT) - 1) / (1j * safe))


def cnoise(rng, shape):
    return NOISE * (rng.standard_normal(shape) + 1j * rng.standard_normal(shape))


# ---------------------------------------------------------------------------------------------------- A. pitch as address

def part_a1(seed=0, trials=32, steps=600, window=300):
    """One register's two units, driven at match m and detuning d. An isolated register is above the lit threshold
    from noise alone (barrier 0.012 against TEMP 0.05; DESIGN 11.76 outcome), so the read is the COHERENT response:
    the part of the state locked to the drive, |mean over trials, units and the last `window` steps of w e^{-i d t}|."""
    rng = np.random.default_rng(seed)
    matches = np.array([1.0, 0.6, 0.5, 0.22])
    dets = np.arange(0.0, 30.01, 0.5)
    F = (KEY_NORM * SENS_AMP * math.sqrt(WIDTH) * matches)[:, None, None, None]   # 9.6 m
    d = dets[None, :, None, None]
    integ = step_integral(d)
    w = cnoise(rng, (len(matches), len(dets), trials, 2))
    coh = np.zeros((len(matches), len(dets)), complex)
    pw = np.zeros((len(matches), len(dets)))
    for s in range(steps):
        t = s * DT
        w = w + DT * hidden_drift(w) + F * np.exp(1j * d * t) * integ + cnoise(rng, w.shape)
        a = np.abs(w)
        w = np.where(a > AMP_MAX, w * AMP_MAX / np.maximum(a, 1e-12), w)
        if s >= steps - window:
            coh += (w * np.exp(-1j * d * t)).mean((-1, -2))
            pw += (np.abs(w) ** 2).sum(-1).mean(-1)
    coh = np.abs(coh / window)
    pw = pw / window
    out = {"matches": matches.tolist(), "detunings": dets.tolist(), "coherent": coh.tolist(), "power": pw.tolist(),
           "rows": []}
    for i, m in enumerate(matches):
        Fm = KEY_NORM * SENS_AMP * math.sqrt(WIDTH) * m
        idx = np.where(coh[i] >= LIT_UNIT)[0]
        cut = float(dets[idx.max()]) if len(idx) else 0.0
        fit = float(np.median((coh[i] * dets)[(dets >= 5) & (coh[i] < 0.45)] / Fm)) if np.any((dets >= 5) & (coh[i] < 0.45)) else float("nan")
        out["rows"].append({"match": float(m), "drive": Fm, "predicted_cutoff": Fm / LIT_UNIT, "measured_cutoff": cut,
                            "ratio": cut / (Fm / LIT_UNIT), "coherent_times_detuning_over_F": fit})
    return out


def make_memories(rng, n):
    return rng.uniform(0, 2 * np.pi, (n, WIDTH))


def race(rng, patterns, bands, band_gap, jitter, shown=11, steps=300, batch=64):
    """N memories in N registers (register r holds memory r, in band r % bands). Each cue is presented once, at its
    memory's band frequency: `shown` of 16 sites clamped (amplitude 2, phase jittered), the rest free (amplitude 1,
    random phase, frame frequency). Returns per-cue (correct, registers that entered the race)."""
    n = len(patterns)
    keys = KEY_NORM * np.exp(-1j * patterns) / math.sqrt(WIDTH)                  # (R, W): row norm 1.2
    omega_reg = (np.arange(n) % bands) * band_gap                               # (R,)
    correct = np.zeros(n, bool)
    entered = np.zeros(n, int)
    own_match = np.zeros(n)
    for start in range(0, n, batch):
        cues = np.arange(start, min(n, start + batch))
        b = len(cues)
        mask = np.zeros((b, WIDTH), bool)
        for i in range(b):
            mask[i, rng.choice(WIDTH, shown, replace=False)] = True
        phase = patterns[cues] + jitter * rng.standard_normal((b, WIDTH))
        clamped = np.where(mask, SENS_AMP * np.exp(1j * phase), 0)                # rotates at the cue's band frequency
        free = np.where(mask, 0, np.exp(1j * rng.uniform(0, 2 * np.pi, (b, WIDTH))))   # frame frequency
        A = clamped @ keys.T                                                     # (b, R) drive amplitudes
        B = free @ keys.T
        u = clamped
        own_match[cues] = np.abs((u * keys[cues]).sum(1)) / (np.linalg.norm(u, axis=1) * KEY_NORM)
        omega_cue = omega_reg[cues][:, None]
        dA = omega_cue - omega_reg[None, :]                                      # detuning of the cue part
        dB = -omega_reg[None, :] + 0 * omega_cue
        iA, iB = step_integral(dA), step_integral(dB)
        w = cnoise(rng, (b, n, 2))
        peak = np.zeros((b, n))
        for s in range(steps):
            t = s * DT
            drive = (A * np.exp(1j * dA * t) * iA + B * np.exp(1j * dB * t) * iB)[..., None]
            power = (np.abs(w) ** 2).sum(-1)
            over = np.maximum(power - LIT_THRESHOLD, 0.0)
            inhib = 2 * LATERAL * (over.sum(1, keepdims=True) - over)
            w = (w + DT * hidden_drift(w) + drive) * np.exp(-DT * inhib)[..., None] + cnoise(rng, w.shape)
            a = np.abs(w)
            w = np.where(a > AMP_MAX, w * AMP_MAX / np.maximum(a, 1e-12), w)
            peak = np.maximum(peak, power)
        power = (np.abs(w) ** 2).sum(-1)
        correct[cues] = power.argmax(1) == cues
        entered[cues] = (peak > LIT_THRESHOLD).sum(1)
    return correct, entered, own_match


def part_a2_calibrate(seed=0):
    rng = np.random.default_rng(seed)
    pats = make_memories(rng, 128)
    rows = []
    for jit in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0):
        c, e, m = race(np.random.default_rng(seed + 1000), pats, 1, 12.0, jit)
        rows.append({"jitter": jit, "recall": float(c.mean()), "entered": float(e.mean()), "own_match": float(np.median(m))})
    best = min((r for r in rows if 0.6 <= r["recall"] <= 0.9), key=lambda r: abs(r["recall"] - 0.75), default=None)
    return {"rows": rows, "chosen": best}


def part_a2(jitter, seeds=(1, 2, 3, 4), gap=12.0):
    out = []
    for seed in seeds:
        for n in (64, 128):
            pats = make_memories(np.random.default_rng(seed), n)
            for bands in (1, 2, 4, 8):
                c, e, m = race(np.random.default_rng(seed * 100 + bands), pats, bands, gap, jitter)
                # matched control: one band holding n / bands memories (separate organisms), every block of them
                cc, ee = [], []
                if bands > 1:
                    per = n // bands
                    for blk in range(bands):
                        sub = pats[blk::bands][:per]
                        c2, e2, _ = race(np.random.default_rng(seed * 1000 + bands * 10 + blk), sub, 1, gap, jitter)
                        cc.append(c2.mean()); ee.append(e2.mean())
                row = {"seed": seed, "memories": n, "bands": bands, "recall": float(c.mean()), "entered": float(e.mean()),
                       "own_match": float(np.median(m)),
                       "control_recall": float(np.mean(cc)) if cc else float(c.mean()),
                       "control_entered": float(np.mean(ee)) if ee else float(e.mean())}
                out.append(row)
                print(f"  A2 seed {seed} N {n} M {bands}: recall {row['recall']:.3f} (control {row['control_recall']:.3f})"
                      f" entered {row['entered']:.2f} (control {row['control_entered']:.2f})", flush=True)
    return out


# ------------------------------------------------------------------------------------------------------------ B. harmonics

def pulse_coeffs(kappa, nmax):
    """Fourier coefficients c_n (n = 1..nmax) of the von Mises pulse exp(kappa (cos th - 1)), relative to c_1."""
    return np.array([iv(n, kappa) / iv(1, kappa) for n in range(1, nmax + 1)])


def part_b1(seed=0, trials=16, steps=600, K=1.0, emitter=10.0, kappa=4.0, window=300):
    rng = np.random.default_rng(seed)
    omegas = np.arange(2.0, 42.01, 0.25)
    rel = pulse_coeffs(kappa, 8)
    couplings = {
        "complex": [(1, K)],
        "real_wire": [(1, K), (-1, K)],
        "pulse_wire": [(n, K * c) for n, c in zip(range(1, 9), rel)] + [(-n, K * c) for n, c in zip(range(1, 9), rel)],
    }
    out = {"omegas": omegas.tolist(), "emitter": emitter, "pulse_harmonics": rel.tolist(), "lit": {}}
    for name, comps in couplings.items():
        w = cnoise(rng, (len(omegas), trials))
        ds = [(c, n * emitter - omegas[:, None]) for n, c in comps]
        ints = [step_integral(d) for _, d in ds]
        coh = np.zeros((len(ds), len(omegas)), complex)
        for s in range(steps):
            t = s * DT
            drive = sum(c * np.exp(1j * d * t) * I for (c, d), I in zip(ds, ints))
            w = w + DT * hidden_drift(w) + drive + cnoise(rng, w.shape)
            a = np.abs(w)
            w = np.where(a > AMP_MAX, w * AMP_MAX / np.maximum(a, 1e-12), w)
            if s >= steps - window:
                for j, (c, d) in enumerate(ds):
                    coh[j] += (w * np.exp(-1j * d * t)).mean(1)
        coh = np.abs(coh / window)                       # coherent response locked to each drive component
        out["lit"][name] = coh.max(0).tolist()           # (kept under "lit": the strongest locked response)
        out.setdefault("locked_to", {})[name] = [int(comps[j][0]) for j in coh.argmax(0)]
    probes = {"5 (octave below)": 5.0, "10 (unison)": 10.0, "12.5 (major third)": 12.5, "13.33 (fourth)": 40 / 3,
              "15 (fifth)": 15.0, "20 (octave)": 20.0, "30 (octave + fifth)": 30.0, "40 (two octaves)": 40.0}
    out["at"] = {k: {name: float(np.interp(v, omegas, out["lit"][name])) for name in couplings} for k, v in probes.items()}
    out["read"] = "coherent response, max over drive components; responds when >= 0.526"
    return out


def b2_functions(case, kappa):
    if case == "sine":
        return (lambda th: -np.sin(th)), (lambda th: np.cos(th))
    grid = np.linspace(0, 2 * np.pi, 8192, endpoint=False)
    s0 = np.exp(kappa * (np.cos(grid) - 1))
    mean = s0.mean()
    a1 = 2 * np.mean((s0 - mean) * np.cos(grid))           # the cos coefficient
    z0 = -np.sin(grid) * np.exp(kappa * (np.cos(grid) - 1))
    b1 = 2 * np.mean(z0 * -np.sin(grid))                   # the -sin coefficient
    S = lambda th: (np.exp(kappa * (np.cos(th) - 1)) - mean) / a1
    Z = lambda th: -np.sin(th) * np.exp(kappa * (np.cos(th) - 1)) / b1
    return Z, S


def staircase(case, K, rhos, kappa=6.0, D=1e-5, T=2500.0, dt=0.02, burn=500.0, seed=0):
    rng = np.random.default_rng(seed)
    Z, S = b2_functions(case, kappa)
    n = len(rhos)
    w1, w2 = 1.0, np.asarray(rhos, float)
    th1 = np.zeros(n)                       # both set off together by one event (in phase)
    th2 = np.zeros(n)
    sq = math.sqrt(2 * D * dt)
    nb, steps = int(burn / dt), int(T / dt)
    for s in range(steps):
        if s == nb:
            a1, a2 = th1.copy(), th2.copy()
        d1 = w1 + K * Z(th1) * S(th2)
        d2 = w2 + K * Z(th2) * S(th1)
        th1 = th1 + dt * d1 + sq * rng.standard_normal(n)
        th2 = th2 + dt * d2 + sq * rng.standard_normal(n)
    return (th2 - a2) / (th1 - a1)


RATIOS = [(1, 1), (2, 1), (3, 2), (4, 3), (5, 3), (5, 4), (6, 5), (7, 4), (7, 5), (8, 5), (9, 5), (9, 8), (15, 8)]


def plateaus(rhos, W, tol=4e-4, reach=0.03):
    """For each p:q, the longest contiguous run of natural ratios within `reach` of p/q whose observed ratio is p/q."""
    rhos = np.asarray(rhos); W = np.asarray(W)
    step = rhos[1] - rhos[0]
    res = {}
    for p, q in RATIOS:
        r = p / q
        ok = (np.abs(W - r) < tol) & (np.abs(rhos - r) <= reach)
        best = run = 0
        for x in ok:
            run = run + 1 if x else 0
            best = max(best, run)
        res[f"{p}:{q}"] = float(best * step)
    return res


def part_b2_calibrate():
    rhos = np.arange(0.95, 1.05, 0.0005)
    rows = []
    for K in (0.0025, 0.005, 0.01, 0.02):
        W = staircase("pulse", K, rhos, T=1500.0)
        rows.append({"K": K, "unison_width": plateaus(rhos, W)["1:1"]})
        print("  B2 calibration", rows[-1], flush=True)
    good = [r for r in rows if 0.02 <= r["unison_width"] <= 0.04]
    chosen = min(good, key=lambda r: abs(r["unison_width"] - 0.03)) if good else min(rows, key=lambda r: abs(r["unison_width"] - 0.03))
    return {"rows": rows, "chosen": chosen}


def part_b2(K):
    rhos = np.arange(0.97, 2.03, 0.0005)
    out = {"K": K, "rhos": rhos.tolist()}
    for case in ("sine", "pulse"):
        W = staircase(case, K, rhos)
        out[case] = {"W": W.tolist(), "plateaus": plateaus(rhos, W)}
        checks = {"golden 1.618": (1 + 5 ** 0.5) / 2, "sqrt2 1.414": 2 ** 0.5,
                  "ET fifth 2^(7/12)": 2 ** (7 / 12), "ET fourth 2^(5/12)": 2 ** (5 / 12),
                  "ET major third 2^(4/12)": 2 ** (4 / 12), "ET major sixth 2^(9/12)": 2 ** (9 / 12)}
        out[case]["at"] = {k: float(np.interp(v, rhos, W)) for k, v in checks.items()}
        print(f"  B2 {case}: {out[case]['plateaus']}", flush=True)
    return out


# ---------------------------------------------------------------------------------------------------------------- C. clock

CLOCK_SETS = {
    "H harmonic": [1, 2, 3, 4, 5, 6],
    "J just": [1, 1.25, 1.5, 2, 3.75, 6],
    "E equal-tempered": [1, 2 ** (4 / 12), 2 ** (7 / 12), 2, 2 ** (23 / 12), 2 ** (31 / 12)],
    "G log-spaced": [6 ** (k / 5) for k in range(6)],
    "R random": sorted(np.random.default_rng(99).uniform(1, 6, 6).tolist()),
}
CLOCK_TIMES = [1, 2, 3, 5, 7, 9, 12, 15, 20, 25, 30, 40, 50, 60, 80]


def part_c(trials=200, pop=16, seed=0, tmax_grid=100.0, couple=0.0):
    rng = np.random.default_rng(seed)
    names = list(CLOCK_SETS)
    om = np.array([[0.0] + CLOCK_SETS[k] for k in names])                       # (sets, 7): reference first
    z = np.ones((len(names), trials, 7, pop), complex)
    rot = np.exp(1j * om * DT)[:, None, :, None]
    rec_steps = {int(round(t / DT)): t for t in CLOCK_TIMES}
    phases = {}
    for s in range(1, int(round(max(CLOCK_TIMES) / DT)) + 1):
        a2 = (z * z.conj()).real
        push = (1 - a2) * z
        if couple:
            push = push + couple * (z.mean(-1, keepdims=True) - z)              # a locked population
        z = (z + DT * push) * rot + cnoise(rng, z.shape)
        if s in rec_steps:
            t = rec_steps[s]
            phases[t] = (np.angle(z.mean(-1)), np.angle(z[..., 0]))             # population, single unit
    grid = np.arange(0.05, tmax_grid, 0.01)
    out = {"sets": {k: CLOCK_SETS[k] for k in names}, "times": CLOCK_TIMES, "results": {}}
    for which, D in (("population", TEMP / pop), ("single", TEMP)):
        kappa = 1.0 / (4 * D * grid)                                            # relative phase: two diffusing units
        logz = np.log(i0e(kappa)) + kappa
        for si, name in enumerate(names):
            rows = []
            for t in CLOCK_TIMES:
                ph = phases[t][0 if which == "population" else 1][si]          # (trials, 7)
                rel = ph[:, 1:] - ph[:, :1]                                     # (trials, 6)
                ll = np.zeros((trials, len(grid)))
                for k in range(6):
                    ll += kappa[None, :] * np.cos(rel[:, k:k + 1] - om[si, k + 1] * grid[None, :]) - logz[None, :]
                that = grid[ll.argmax(1)]
                err = np.abs(that - t)
                rows.append({"t": t, "median_error": float(np.median(err)),
                             "catastrophic": float((err > max(1.5, 0.15 * t)).mean())})
            out["results"][f"{which} / {name}"] = rows
    return out


# ------------------------------------------------------------------------------------------------------------------ main

def save(name, obj):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{name}.json"), "w") as f:
        json.dump(obj, f)


def load(name):
    with open(os.path.join(OUT, f"{name}.json")) as f:
        return json.load(f)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    if what in ("A1", "all"):
        r = part_a1(); save("A1", r)
        for row in r["rows"]:
            print(f"A1 m {row['match']:.2f}: drive {row['drive']:.2f}  coherent cutoff measured {row['measured_cutoff']:.1f}"
                  f"  predicted {row['predicted_cutoff']:.1f}  ratio {row['ratio']:.2f}  (coherent x detuning / F,"
                  f" off-resonance: {row['coherent_times_detuning_over_F']:.2f}; predicted 1)", flush=True)
    if what in ("A2cal", "all"):
        r = part_a2_calibrate(); save("A2cal", r); print("A2 calibration", json.dumps(r), flush=True)
    if what in ("A2", "all"):
        jit = load("A2cal")["chosen"]["jitter"]
        save("A2", {"jitter": jit, "rows": part_a2(jit)})
    if what in ("B1", "all"):
        r = part_b1(); save("B1", r)
        for k, v in r["at"].items():
            print(f"B1 receiver at {k}: coherent " + "  ".join(f"{n} {x:.2f}" for n, x in v.items()), flush=True)
    if what in ("B2cal", "all"):
        r = part_b2_calibrate(); save("B2cal", r); print("B2 calibration chosen", r["chosen"], flush=True)
    if what in ("B2", "all"):
        save("B2", part_b2(load("B2cal")["chosen"]["K"]))
    if what in ("C2",):
        r = part_c(couple=2.0); save("C2", r)
        for key, rows in r["results"].items():
            if key.startswith("population"):
                print(f"C2 {key:28s} " + " ".join(f"{row['t']}:{row['catastrophic']:.2f}" for row in rows), flush=True)
    if what in ("C", "all"):
        r = part_c(); save("C", r)
        for key, rows in r["results"].items():
            print(f"C {key:28s} " + " ".join(f"{row['t']}:{row['catastrophic']:.2f}" for row in rows), flush=True)
    print(f"done in {time.time() - t0:.0f}s", flush=True)
