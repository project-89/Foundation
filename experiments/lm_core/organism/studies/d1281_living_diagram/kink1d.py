"""11.284 (development): DRAG OR MASS? A kink coasting on a ring whose couplings are fixed, learn by the rule, or
learn with inertia. No noise, no friction on the phases; one dimension.

Ring of N phases with inertia, each held to a common rhythm (in the rotating frame, a pinning -h sin theta), one
2 pi twist on the ring. With fixed couplings K this is the sine-Gordon chain: the kink has width sqrt(K/h), moves
below the wave speed sqrt(K) without loss, and has a rest energy 8 sqrt(K h).
    theta_i'' = K_i sin(theta_{i+1} - theta_i) - K_{i-1} sin(theta_i - theta_{i-1}) - h sin(theta_i)
Arms for the couplings (bond i joins i and i+1, c_i = cos of its phase difference, U'(K) = 2K / (r R0(K))):
    fixed     K_i = K_b
    rule      K_i' = eta (R0(K_i) c_i - 2 K_i / r)            the plain rule: first order, it dissipates
    inertial  M K_i'' = c_i - U'(K_i)                          the same cost, second order: it conserves
Protocol: relax a still kink with friction until it rests (each arm with its own couplings settled round it), then
give it a velocity v0 (theta' = -v0 d theta/dx, and for the inertial arm K' = -v0 dK/dx), remove all friction, and
follow the kink's position, speed and the energy for TIME units.
numpy only. usage: kink1d.py ARM PARAM H V0 TIME OUT.json     PARAM = eta (rule) or M (inertial), ignored for fixed"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1277_form2d"))
import form2d  # noqa: E402

R, N, DT = 6.0, 800, 0.02
KG = np.linspace(1e-6, 8.0, 80001)
UG = np.concatenate([[0.0], np.cumsum(0.5 * (2 * KG[1:] / (R * form2d.R0_cf(KG[1:])) + 2 * KG[:-1] / (R * form2d.R0_cf(KG[:-1]))) * np.diff(KG))])


def Uprime(K):
    return 2.0 * K / (R * form2d.R0(K))


def U(K):
    return np.interp(K, KG, UG)


def bond_diff(th):
    d = np.roll(th, -1) - th
    d[-1] += 2 * np.pi  # the ring carries one twist: site N is site 0 advanced by 2 pi
    return d


def force(th, K, h):
    f = K * np.sin(bond_diff(th))
    return f - np.roll(f, 1) - h * np.sin(th)


def centre(th):
    w = 0.5 * (1 - np.cos(th))
    z = np.sum(w * np.exp(2j * np.pi * np.arange(N) / N))
    return (np.angle(z) % (2 * np.pi)) * N / (2 * np.pi)


def energy(th, v, K, Kv, h, Kb, M):
    c = np.cos(bond_diff(th))
    e_bond = float(np.sum(-K * c + U(K)) - N * (-Kb + U(Kb)))
    return dict(kin=float(0.5 * np.sum(v * v)), bond=e_bond, pin=float(h * np.sum(1 - np.cos(th))),
                kin_K=float(0.5 * M * np.sum(Kv * Kv)))


def main():
    arm, par, h, v0, T, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
    assert arm in ("fixed", "rule", "inertial")
    Kb = form2d.k_uniform(R)
    x = np.arange(N)
    th = 4 * np.arctan(np.exp((x - N / 4) / np.sqrt(Kb / h)))
    v, K, Kv = np.zeros(N), np.full(N, Kb), np.zeros(N)
    M = par if arm == "inertial" else 0.0
    # relax a still kink with friction; the couplings settle round it by a fast first-order flow of the same cost
    for _ in range(int(600 / DT)):
        v += DT * (force(th, K, h) - 1.0 * v)
        th += DT * v
        if arm != "fixed":
            K += DT * 1.0 * form2d.R0(K) * (np.cos(bond_diff(th)) - Uprime(K))
    rest = energy(th, 0 * v, K, Kv, h, Kb, M)
    width = float(1.0 / np.max(np.abs(bond_diff(th))) * 2)  # sine-Gordon: the steepest slope is 2 / width
    # the kick
    dth = bond_diff(th)
    v = -v0 * 0.5 * (dth + np.roll(dth, 1))
    if arm == "inertial":
        Kv = -v0 * 0.5 * (np.roll(K, -1) - np.roll(K, 1))
    rec, pos_prev, lap = [], centre(th), 0
    nsteps = int(T / DT)
    every = int(1.0 / DT)
    for step in range(nsteps + 1):
        if step % every == 0:
            p = centre(th)
            if p - pos_prev < -N / 2:
                lap += 1
            elif p - pos_prev > N / 2:
                lap -= 1
            pos_prev = p
            e = energy(th, v, K, Kv, h, Kb, M)
            rec.append(dict(t=step * DT, x=p + lap * N, K_min=float(K.min()), **e))
        # velocity Verlet for the phases; the couplings by their own law
        f = force(th, K, h)
        v += 0.5 * DT * f
        th += DT * v
        if arm == "rule":
            K = np.clip(K + DT * par * form2d.R0(K) * (np.cos(bond_diff(th)) - Uprime(K)), 0.0, 8.0)
        elif arm == "inertial":
            Kv += DT * (np.cos(bond_diff(th)) - Uprime(K)) / M
            K = np.clip(K + DT * Kv, 1e-6, 8.0)
        v += 0.5 * DT * force(th, K, h)
    ts, xs = np.array([q["t"] for q in rec]), np.array([q["x"] for q in rec])
    tot = np.array([q["kin"] + q["bond"] + q["pin"] + q["kin_K"] for q in rec])

    def speed(a, b):
        m = (ts >= a) & (ts <= b)
        return float(np.polyfit(ts[m], xs[m], 1)[0])

    res = dict(arm=arm, par=par, h=h, v0=v0, T=T, N=N, dt=DT, r=R, K_b=Kb, wave_speed=float(np.sqrt(Kb)),
               rest_energy=rest["bond"] + rest["pin"], rest_K_min=rec[0]["K_min"], width=width,
               speed_first=speed(0, min(50, T)), speed_last=speed(max(0, T - 50), T),
               speeds=[speed(a, a + 50) for a in np.arange(0, T - 49, 50)],
               energy_first=float(tot[0]), energy_last=float(tot[-1]), distance=float(xs[-1] - xs[0]), records=rec[::5])
    json.dump(res, open(out, "w"))
    print(f"{arm} {par:g} h {h} v0 {v0}: width {width:.2f} rest energy {res['rest_energy']:.4f} K_min {res['rest_K_min']:.3f} | "
          f"speed {res['speed_first']:.4f} -> {res['speed_last']:.4f} | energy {tot[0]:.4f} -> {tot[-1]:.4f} | distance {res['distance']:.1f}")


if __name__ == "__main__":
    main()
