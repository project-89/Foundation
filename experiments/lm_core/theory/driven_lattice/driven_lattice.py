#!/usr/bin/env python3
"""Quick driven-lattice test (theory scratch, 2026-09-29; creditless).
QUESTION (stated before running): does a sustained flux maintain structure that disappears without it, and does the CLR
store the drive's work as structure?
Lattice: L x L XY phases, periodic in y, open in x; bonds carry couplings k with the spine bulk CLR
k' = eta[R0(k) cos dphi - 2k/r] (eta 0.5, r 6.92); overdamped Langevin phases dtheta = -dH/dtheta dt + sqrt(2 T dt) xi.
Arms (drive ON for t in [0, T_ON], then OFF for T_OFF; OFF = uniform T_COLD, no forcing):
  equilibrium   uniform T_COLD, no drive (reference)
  current_clr   left column forced to rotate at +W/2, right column at -W/2 (a phase current, like current through a
                Josephson array), CLR on
  current_fixed same drive, couplings frozen at their start value (CLR off)
  twotemp_clr   left quarter of the columns at T_HOT, the rest at T_COLD, CLR on
Recorded: free capital C = sum k cos dphi - sum U(k); vortex count (plaquette windings); mean k; pruned fraction
(k < 0.05); drive power for the current arms (torque the forced columns exert x their angular speed).
"""
import json, os, sys
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

L, ETA, R = 24, 0.5, 6.92
MU = float(os.environ.get('MU', '0.1'))
TAU = 5.0
T_COLD, T_HOT, W = 0.2, 1.5, 0.6
DT, T_ON, T_OFF, EVERY = 0.02, 200.0, 200.0, 250
R0 = lambda k: i1e(k) / i0e(k)
idx = lambda x, y: x * L + y
H_SRC = np.array([idx(x, y) for x in range(L - 1) for y in range(L)]); H_DST = H_SRC + L          # x-bonds (open)
V_SRC = np.array([idx(x, y) for x in range(L) for y in range(L)]); V_DST = np.array([idx(x, (y + 1) % L) for x in range(L) for y in range(L)])
SRC, DST = np.concatenate([H_SRC, V_SRC]), np.concatenate([H_DST, V_DST])
LEFT, RIGHT = np.arange(0, L), np.arange((L - 1) * L, L * L)
KSTAR = 2.7
_U = {}
def U(k):
    kk = round(float(k), 3)
    if kk not in _U:
        _U[kk] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(kk, 1e-6))[0]
    return _U[kk]
Uv = np.vectorize(U)


def vortices(th):
    t = th.reshape(L, L)
    w = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
    d1 = w(t[1:, :] - t[:-1, :])                       # x-direction differences (L-1, L)
    d2 = w(np.roll(t, -1, axis=1) - t)                   # y-direction (periodic) (L, L)
    circ = d1[:, :] + d2[1:, :] - d1[:, :] * 0 - 0       # placeholder replaced below
    # plaquette (x,y): (x,y)->(x+1,y)->(x+1,y+1)->(x,y+1)->(x,y)
    a = w(t[1:, :] - t[:-1, :])                          # (x,y)->(x+1,y)
    b = w(np.roll(t[1:, :], -1, axis=1) - t[1:, :])      # (x+1,y)->(x+1,y+1)
    c = w(np.roll(t[:-1, :], -1, axis=1) - np.roll(t[1:, :], -1, axis=1))   # (x+1,y+1)->(x,y+1)
    d = w(t[:-1, :] - np.roll(t[:-1, :], -1, axis=1))    # (x,y+1)->(x,y)
    return int(np.sum(np.abs(np.round((a + b + c + d) / (2 * np.pi)))))


def run(arm, seed=0):
    rng = np.random.default_rng([2029, seed])
    th = rng.normal(0, 0.3, L * L)
    k = np.full(len(SRC), KSTAR)
    Tvec = np.full(L * L, T_COLD)
    log = []
    steps_on, steps_off = int(T_ON / DT), int(T_OFF / DT)
    phase_left = phase_right = 0.0
    Jbar = np.zeros(len(SRC))
    for step in range(steps_on + steps_off):
        on = step < steps_on
        if arm.startswith("twotemp") and on:
            Tvec = np.where(np.arange(L * L) < (L // 4) * L, T_HOT, T_COLD)
        else:
            Tvec = np.full(L * L, T_COLD)
        d = th[SRC] - th[DST]
        s = k * np.sin(d)
        force = np.zeros(L * L)
        np.add.at(force, SRC, -s); np.add.at(force, DST, s)
        power = 0.0
        if arm.startswith("current") and on:
            phase_left += (W / 2) * DT; phase_right -= (W / 2) * DT
            # torque the forced columns would feel = -force on them; power delivered = sum torque * angular speed
            power = float(np.sum(-force[LEFT]) * (W / 2) + np.sum(-force[RIGHT]) * (-W / 2))
            th = th + DT * force + np.sqrt(2 * Tvec * DT) * rng.standard_normal(L * L)
            th[LEFT] = phase_left; th[RIGHT] = phase_right
        else:
            th = th + DT * force + np.sqrt(2 * Tvec * DT) * rng.standard_normal(L * L)
        if arm != "current_fixed":
            if "flux" in arm:                                   # throughput term: bonds grow with the NET current they carry
                Jbar += (k * np.sin(d) - Jbar) * (DT / TAU)       # slow average of the signed current (noise averages out)
                flux = MU * np.abs(Jbar)
            else:
                flux = 0.0
            k = np.clip(k + DT * (ETA * (R0(k) * np.cos(d) - 2 * k / R) + flux), 0.0, 30.0)
        if step % EVERY == 0:
            cosd = np.cos(th[SRC] - th[DST])
            log.append({"t": round(step * DT, 1), "on": on, "capital": round(float(np.sum(k * cosd) - np.sum(Uv(k))), 2),
                        "vortices": vortices(th), "mean_k": round(float(k.mean()), 3),
                        "pruned": round(float(np.mean(k < 0.05)), 3), "power": round(power, 3),
                        "k_x": round(float(k[:len(H_SRC)].mean()), 3), "k_y": round(float(k[len(H_SRC):].mean()), 3),
                        "k_max": round(float(k.max()), 3)})
    return log


def summary(log):
    on = [r for r in log if r["on"]]; off = [r for r in log if not r["on"]]
    late_on = on[len(on) // 2:]; late_off = off[len(off) // 2:]
    f = lambda rs, key: round(float(np.mean([r[key] for r in rs])), 3)
    return {"on": {k: f(late_on, k) for k in ("capital", "vortices", "mean_k", "pruned", "power")},
            "off": {k: f(late_off, k) for k in ("capital", "vortices", "mean_k", "pruned")}}


if __name__ == "__main__":
    out = {}
    arms = os.environ.get("ARMS", "equilibrium,current_clr,current_fixed,twotemp_clr").split(",")
    for arm in arms:
        log = run(arm)
        out[arm] = {"summary": summary(log), "log": log}
        print(arm, json.dumps(out[arm]["summary"]), flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("OUT", "driven_lattice.json")), "w"), indent=1)
