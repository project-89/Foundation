#!/usr/bin/env python3
"""Learning-to-learn test (theory scratch, 2026-09-29; creditless).
HYPOTHESIS (stated before running): stored structure makes capturing NEW structure faster or cheaper. Test: capture a
SEQUENCE of new items and compare each item's capture time/energy against the same item on a FRESH lattice.
FALSIFIER: no speedup (or slowdown from interference).
A. RHYTHM SEQUENCE: 24x24 open lattice, natural frequencies ~ N(0, 1.5), fixed couplings k = 1, frequency adaptation
   (eps 0.1, restoring gam); the left column is forced at OMEGA_n for each item n. Capture = >= 90% of sites with EMA
   frequency (tau 10) within 0.03 of OMEGA_n; time limit 400. Energy = integrated drive power.
B. PATTERN SEQUENCE: 16x16 open lattice, complex couplings learned by EP from a teacher nudging 50% of sites toward
   target pattern n (beta 1, eta_ep 0.5) with the spine CLR on |C|. Capture = free-phase fidelity >= 0.8 at the end of 3
   consecutive episodes; limit 200 episodes. Energy = integrated teacher power. Families: 'vortex' (single vortices at
   different positions; shared structure) and 'smooth' (random smooth phase fields; unrelated)."""
import json, os, sys
import numpy as np
from scipy.special import i0e, i1e

R0 = lambda k: i1e(k) / i0e(k)
OUT = {}
TOL, FRAC_LOCK = float(os.environ.get('TOL', '0.03')), float(os.environ.get('FRAC_LOCK', '0.9'))


# ---------------------------------------------------------------- A. rhythm sequence
def rhythm_setup(L=24):
    idx = lambda x, y: x * L + y
    E = [(idx(x, y), idx(x + 1, y)) for x in range(L - 1) for y in range(L)] + [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(L - 1)]
    return L, np.array([e[0] for e in E]), np.array([e[1] for e in E]), np.arange(0, L)


def rhythm_capture(state, omega, gam, rng, L, SRC, DST, SOURCE, F=3.0, DT=0.02, TMAX=400.0, TNOISE=0.05, EPS=0.1, TAU=10.0):
    th, w, w0 = state
    f_ema = w.copy(); t = 0.0; energy = 0.0; k = 1.0
    z = np.zeros(L * L, dtype=complex)                    # phase coherence relative to the source rhythm (EMA tau)
    while t < TMAX:
        d = th[SRC] - th[DST]; tq = k * np.sin(d)
        vel = w.copy(); np.add.at(vel, SRC, -tq); np.add.at(vel, DST, tq)
        f = F * np.sin(omega * t - th[SOURCE]); vel[SOURCE] += f; energy += float(np.sum(f * vel[SOURCE])) * DT
        th = th + DT * vel + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(L * L)
        w = w + DT * (EPS * (vel - w) - gam * (w - w0))
        f_ema += (vel - f_ema) * (DT / TAU); z += (np.exp(1j * (th - omega * t)) - z) * (DT / TAU); t += DT
        locked = np.mean(np.abs(z) > 0.8) if os.environ.get("CAPTURE", "freq") == "phase" else np.mean(np.abs(f_ema - omega) < TOL)
        if t > 2 * TAU and locked >= FRAC_LOCK:
            return (th, w, w0), round(t, 1), round(energy, 1), True
    return (th, w, w0), round(t, 1), round(energy, 1), False


def test_rhythm():
    L, SRC, DST, SOURCE = rhythm_setup()
    omegas = [0.3, -0.25, 0.45, -0.1]
    res = {}
    for gam in (0.0, 0.02):
        base_rng = np.random.default_rng([5151, 1])
        w0 = base_rng.normal(0, 1.5, L * L); th0 = base_rng.uniform(-np.pi, np.pi, L * L)
        seq, fresh = [], []
        state = (th0.copy(), w0.copy(), w0)
        for n, om in enumerate(omegas):
            state, t, e, ok = rhythm_capture(state, om, gam, np.random.default_rng([5151, 2, n]), L, SRC, DST, SOURCE)
            seq.append({"omega": om, "time": t, "energy": e, "captured": ok})
            _, tf, ef, okf = rhythm_capture((th0.copy(), w0.copy(), w0), om, gam, np.random.default_rng([5151, 2, n]), L, SRC, DST, SOURCE)
            fresh.append({"omega": om, "time": tf, "energy": ef, "captured": okf})
        res[f"gam{gam}"] = {"sequence": seq, "fresh": fresh}
        print(f"A rhythm gam={gam}")
        for s_, f_ in zip(seq, fresh):
            print(f"   omega {s_['omega']:+.2f}: sequence t={s_['time']:6.1f} E={s_['energy']:8.1f} {'ok' if s_['captured'] else 'NO'}  | fresh t={f_['time']:6.1f} E={f_['energy']:8.1f} {'ok' if f_['captured'] else 'NO'}", flush=True)
    return res


# ---------------------------------------------------------------- B. pattern sequence
def pattern_setup(L=16):
    idx = lambda x, y: x * L + y
    E = [(idx(x, y), idx(x + 1, y)) for x in range(L - 1) for y in range(L)] + [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(L - 1)]
    xs, ys = np.divmod(np.arange(L * L), L)
    return L, np.array([e[0] for e in E]), np.array([e[1] for e in E]), xs, ys


def patterns(family, L, xs, ys, rng):
    if family == "vortex":
        cs = [(7.5, 7.5), (4.5, 10.5), (10.5, 4.5), (10.5, 10.5)]
        return [np.arctan2(ys - cy, xs - cx) for cx, cy in cs]
    out = []
    for _ in range(4):
        ph = np.zeros(L * L)
        for _ in range(4):
            kx, ky = rng.integers(-2, 3, size=2)
            ph += rng.uniform(0.5, 1.5) * np.cos(2 * np.pi * (kx * xs + ky * ys) / L + rng.uniform(0, 2 * np.pi))
        out.append(ph)
    return out


def pattern_capture(state, phi, rng, L, SRC, DST, BETA=1.0, ETA_EP=0.5, FRAC=0.5, S=100, DT=0.05, TNOISE=0.05, ETA=0.5, R=6.92, MAXEP=200):
    th, k, psi = state
    mask = (rng.random(L * L) < FRAC).astype(float)
    energy = 0.0; streak = 0
    def step(th, k, psi, nudge):
        d = th[SRC] - th[DST]; s = k * np.sin(d - psi)
        vel = np.zeros(L * L); np.add.at(vel, SRC, -s); np.add.at(vel, DST, s)
        pw = 0.0
        if nudge:
            push = BETA * np.sin(phi - th) * mask; vel = vel + push; pw = float(np.sum(push * vel)) * DT
        th = th + DT * vel + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(L * L)
        k = np.maximum(k + DT * ETA * (R0(k) * np.cos(d - psi) - 2 * k / R), 0.0)
        return th, k, d, pw
    for ep in range(1, MAXEP + 1):
        cf = np.zeros(len(SRC)); sf = np.zeros(len(SRC)); cn = np.zeros(len(SRC)); sn = np.zeros(len(SRC))
        for _ in range(S):
            th, k, d, _ = step(th, k, psi, False); cf += np.cos(d); sf += np.sin(d)
        fid = float(np.abs(np.mean(np.exp(1j * (th - phi)))))
        streak = streak + 1 if fid >= 0.8 else 0
        if streak >= 3:
            return (th, k, psi), ep, round(energy, 1), True
        for _ in range(S):
            th, k, d, pw = step(th, k, psi, True); cn += np.cos(d); sn += np.sin(d); energy += pw
        a, b = k * np.cos(psi), k * np.sin(psi)
        a += ETA_EP * (cn - cf) / S / BETA; b += ETA_EP * (sn - sf) / S / BETA
        k, psi = np.hypot(a, b), np.arctan2(b, a)
    return (th, k, psi), MAXEP, round(energy, 1), False


def test_patterns():
    L, SRC, DST, xs, ys = pattern_setup()
    res = {}
    for family in ("vortex", "smooth"):
        pats = patterns(family, L, xs, ys, np.random.default_rng([6161, 7]))
        base = np.random.default_rng([6161, 1])
        th0 = base.uniform(-np.pi, np.pi, L * L); k0 = np.ones(len(SRC)); psi0 = np.zeros(len(SRC))
        seq, fresh, recall = [], [], []
        state = (th0.copy(), k0.copy(), psi0.copy())
        for n, phi in enumerate(pats):
            state, ep, e, ok = pattern_capture(state, phi, np.random.default_rng([6161, 2, n]), L, SRC, DST)
            seq.append({"item": n, "episodes": ep, "energy": e, "captured": ok})
            _, epf, ef, okf = pattern_capture((th0.copy(), k0.copy(), psi0.copy()), phi, np.random.default_rng([6161, 2, n]), L, SRC, DST)
            fresh.append({"item": n, "episodes": epf, "energy": ef, "captured": okf})
        res[family] = {"sequence": seq, "fresh": fresh}
        print(f"B patterns family={family}")
        for s_, f_ in zip(seq, fresh):
            print(f"   item {s_['item']}: sequence ep={s_['episodes']:4d} E={s_['energy']:8.1f} {'ok' if s_['captured'] else 'NO'}  | fresh ep={f_['episodes']:4d} E={f_['energy']:8.1f} {'ok' if f_['captured'] else 'NO'}", flush=True)
    return res


if __name__ == "__main__":
    which = os.environ.get("WHICH", "AB")
    if "A" in which:
        OUT["rhythm"] = test_rhythm()
    if "B" in which:
        OUT["patterns"] = test_patterns()
    json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("OUT", "learning_to_learn.json")), "w"), indent=1)
