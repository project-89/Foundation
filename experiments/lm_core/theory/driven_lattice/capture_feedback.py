#!/usr/bin/env python3
"""Capture-feedback test (theory scratch, 2026-09-29; creditless).
HYPOTHESIS (stated before running): in a driven system with world-coupled plasticity and a growth law, the surfaces
coupled to the drive (fraction locked to its rhythm), the absorbed drive power, and the stored structure GROW TOGETHER
and saturate; the same plasticity without a drive does nothing.
FALSIFIERS: no co-growth; growth without more absorbed power (would contradict the driven balance); the no-drive control
grows; or growth requires a hand-picked target (there is none here: the only world input is the drive itself).
Lattice 24x24, open boundaries, natural frequencies ~ N(0, SIGMA) (incoherent on its own), noise T_NOISE. Complex
couplings (a, b) = k (cos psi, sin psi); torque from H = -sum k cos(dtheta - psi). Drive: left column forced
F sin(OMEGA t - theta). Each episode: an ON window (drive on) then an OFF window (drive off), S steps each.
Plasticity (by arm):
  clr        spine CLR on k: k' = eta [R0(k) cos(d - psi) - 2k/r]
  fa         frequency adaptation w' = eps (vel - w) - gam (w - w0)
  world      contrast with the DRIVE as the nudge: (a, b) += eta_c (<cos d, sin d>_ON - <cos d, sin d>_OFF) / F
  growth     a pruned bond (k < 0.05) re-nucleates at k = 0.1 with phase arg<e^{i d}>_ON when |<e^{i d}>_ON| > 4/r
Protocol: N_TRAIN episodes of ON/OFF, then N_TEST episodes with the drive OFF for good.
Per episode: locked_on / locked_off (fraction of sites whose MEAN FREQUENCY over the window is within 0.03 of OMEGA;
  v1 used a phase-coherence test over windows too short to discriminate frequencies and is invalid),
power_on (mean drive power), capital sum k cos(d - psi) - sum U(k), mean k, pruned fraction, psi_rms, n_nucleated."""
import json, os
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

L, R, ETA = 24, 6.92, 0.5
SIGMA, F, OMEGA, T_NOISE = 1.5, 3.0, 0.3, 0.05
EPS, GAM, ETA_C = 0.1, 0.02, float(os.environ.get("ETA_C", "0.1"))
DT, S = 0.02, int(os.environ.get('S', '2500'))
N_TRAIN, N_TEST = int(os.environ.get("N_TRAIN", "40")), int(os.environ.get("N_TEST", "10"))
R0 = lambda k: i1e(k) / i0e(k)
idx = lambda x, y: x * L + y
E = [(idx(x, y), idx(x + 1, y)) for x in range(L - 1) for y in range(L)] + [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(L - 1)]
SRC, DST = np.array([e[0] for e in E]), np.array([e[1] for e in E])
SOURCE = np.arange(0, L)
_U = {}
def U(k):
    kk = round(float(k), 3)
    if kk not in _U:
        _U[kk] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(kk, 1e-6))[0]
    return _U[kk]

ARMS = {"clr": dict(fa=False, world=False, growth=False, drive=True),
        "clr_fa": dict(fa=True, world=False, growth=False, drive=True),
        "world_growth": dict(fa=True, world=True, growth=True, drive=True),
        "world_nogrowth": dict(fa=True, world=True, growth=False, drive=True),
        "world_growth_nodrive": dict(fa=True, world=True, growth=True, drive=False)}


def window(th, w, a, b, w0, t, rng, drive_on, cfg):
    k, psi = np.hypot(a, b), np.arctan2(b, a)
    cs = np.zeros(len(E)); sn = np.zeros(len(E)); phase_adv = np.zeros(L * L); power = 0.0
    for _ in range(S):
        d = th[SRC] - th[DST]
        tq = k * np.sin(d - psi)
        vel = w.copy()
        np.add.at(vel, SRC, -tq); np.add.at(vel, DST, tq)
        if drive_on:
            f = F * np.sin(OMEGA * t - th[SOURCE]); vel[SOURCE] += f; power += float(np.sum(f * vel[SOURCE]))
        th = th + DT * vel + np.sqrt(2 * T_NOISE * DT) * rng.standard_normal(L * L)
        if cfg["fa"]:
            w = w + DT * (EPS * (vel - w) - GAM * (w - w0))
        k = np.maximum(k + DT * ETA * (R0(k) * np.cos(d - psi) - 2 * k / R), 0.0)
        cs += np.cos(d); sn += np.sin(d); phase_adv += vel * DT; t += DT
    a, b = k * np.cos(psi), k * np.sin(psi)
    freq = phase_adv / (S * DT)                                    # mean frequency per oscillator over the window
    return th, w, a, b, t, cs / S, sn / S, float(np.mean(np.abs(freq - OMEGA) < 0.03)), power / S


def run(arm, seed=0):
    cfg = ARMS[arm]
    rng = np.random.default_rng([4141, seed])
    w0 = rng.normal(0.0, SIGMA, L * L); w = w0.copy()
    th = rng.uniform(-np.pi, np.pi, L * L)
    a = np.ones(len(E)); b = np.zeros(len(E)); t = 0.0
    log = []
    for ep in range(N_TRAIN + N_TEST):
        train = ep < N_TRAIN
        on = train and cfg["drive"]
        th, w, a, b, t, c_on, s_on, locked_on, p_on = window(th, w, a, b, w0, t, rng, on, cfg)
        th, w, a, b, t, c_off, s_off, locked_off, _ = window(th, w, a, b, w0, t, rng, False, cfg)
        nuc = 0
        if train and cfg["world"]:
            a = a + ETA_C * (c_on - c_off) / F; b = b + ETA_C * (s_on - s_off) / F
        if train and cfg["growth"]:
            k = np.hypot(a, b); m = np.hypot(c_on, s_on)
            grow = (k < 0.05) & (m > 4 / R)
            nuc = int(grow.sum())
            ang = np.arctan2(s_on, c_on)
            a = np.where(grow, 0.1 * np.cos(ang), a); b = np.where(grow, 0.1 * np.sin(ang), b)
        k, psi = np.hypot(a, b), np.arctan2(b, a)
        if ep % 2 == 0 or ep in (N_TRAIN - 1, N_TRAIN + N_TEST - 1):
            d = th[SRC] - th[DST]
            log.append({"ep": ep, "train": train, "locked_on": round(locked_on, 3), "locked_off": round(locked_off, 3),
                        "power_on": round(p_on, 3), "capital": round(float(np.sum(k * np.cos(d - psi)) - sum(U(x) for x in k)), 1),
                        "mean_k": round(float(k.mean()), 3), "pruned": round(float(np.mean(k < 0.05)), 3),
                        "psi_rms": round(float(np.sqrt(np.mean(psi ** 2))), 3), "nucleated": nuc})
    return log


if __name__ == "__main__":
    out = {}
    for arm in os.environ.get("ARMS", ",".join(ARMS)).split(","):
        log = run(arm); out[arm] = log
        tr = [r for r in log if r["train"]]; te = [r for r in log if not r["train"]]
        g = lambda r: {k: r[k] for k in ("ep", "locked_on", "locked_off", "power_on", "capital", "mean_k", "pruned", "psi_rms")}
        print(f"{arm}\n  early : {g(tr[1])}\n  mid   : {g(tr[len(tr)//2])}\n  late  : {g(tr[-1])}\n  test  : {g(te[-1])}", flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("OUT", "capture_feedback.json")), "w"), indent=1)
