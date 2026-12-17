"""Exploratory inverse mechanics after seeing the pin control. Never an input to the latch."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import i0, i1

from free_latch import initial
from latch_grade import preference
from latch_outcomes import evaluate, judge_action, ordering, targets
from latch_trial import unpack
from port_study import get, put


def read_resistance(t, current, b, seed):
    """Given three raw currents, known geometry and initialization, infer speed and pin.
    On the pre-opening arc g=.04 and h=0. No trajectory or score labels are inputs.
    """
    wave = CubicSpline(t, current, axis=1)
    start = np.zeros((len(seed), 14))
    start[:, 1] = .6
    start[:, 2:5] = seed[:, None]
    start[:, 5:8] = 2.2

    def rates(time, x):
        row = x.reshape(start.shape)
        y, w = row[:, :1], row[:, 1:2]
        k, d = row[:, 2:5], row[:, 5:8]
        amp = b[:, None]*np.log(i0(k))
        sin = wave(time)/amp
        if np.max(abs(sin)) >= 1:
            raise ValueError("phase ambiguity")
        gap = y-np.arcsin(sin)
        pull = (4./3.)*np.log(i0(d))*np.sin(gap)
        force = .04*amp*np.sqrt(1.-sin*sin)+pull
        dk = .5*(.04*sin*i1(k)/i0(k)-k/3.)
        dd = .5*(np.cos(gap)*i1(d)/i0(d)-d/3.)
        dw = (.25-2*w*w)*w-pull.sum(axis=1, keepdims=True)
        return np.column_stack((w, dw, dk, dd, force, sin)).ravel()

    knots = np.array([t[-1]/2, t[-1]])
    sol = solve_ivp(rates, (0., t[-1]), start.ravel(), method="DOP853", t_eval=knots,
                    max_step=t[1], rtol=1.e-10, atol=1.e-12)
    if not sol.success:
        raise RuntimeError(sol.message)
    samples = sol.y.T.reshape(2, *start.shape)
    z = np.arcsin(wave(knots).transpose(1, 0, 2)/(b[None, :, None]*np.log(i0(samples[:, :, 2:5]))))
    # z = speed * integral(force) - speed * pin * integral(sin z)
    a, c = samples[:, :, 8:11]
    b1, d1 = samples[:, :, 11:14]
    det = a*d1-b1*c
    if not np.all(abs(det) > 1e-12):
        raise ValueError("singular response")
    speed = (z[0]*d1-z[1]*b1)/det
    pin = (c*z[0]-a*z[1])/(det*speed)
    return speed, pin, det


def observe(packet, t, b, seed):
    end = packet["times"].index(t)+1
    times = np.asarray(packet["times"][:end])
    s = np.asarray(packet["states"])[:, :end]
    if np.max(np.abs(s[:, :, 5:8])) >= np.pi/2 or np.max((s[:, :, :3]**2).sum(axis=2)*2/3) > .25:
        raise ValueError("outside pre-opening arc")
    inputs = b[:, None, None]*np.log(i0(s[:, :, 10:13]))*np.sin(s[:, :, 5:8])
    return read_resistance(times, inputs, b, seed)


def check(folder):
    base = get(folder/"decisions.json.gz")
    original = base["runs"]["living"]
    fine = get(folder/"halfstep.json.gz")["live"]
    seed, (b, v, p) = unpack(base["worlds"])
    readings = {name:observe(pkt, t, b, seed) for name, pkt, t in (
        ("early", original, .5), ("later", original, 1.5),
        ("fine_early", fine, .5), ("fine_later", fine, 1.5))}
    par = b, v, p
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    grades = {k:targets(np.asarray(q), par, c0)
              for k, q in get(folder/"continuations.json.gz").items()}
    result = dict(raw=readings)
    for k, (speed, pin, det) in readings.items():
        end = grades["0.5" if k.endswith("early") else "1.5"]["C"][:, 1:, 2]
        def report(x):
            return dict(order=ordering(x, end, np.array(original["choice"])),
                        decisions=judge_action(preference(x), grades["0.5"]["value"]))
        result[k] = dict(max_speed_error=np.max(abs(speed-v)), max_pin_error=np.max(abs(pin-p)),
                         median_pin_error=np.median(abs(pin-p)), min_abs_det=np.min(abs(det)),
                         wrong_pin_orders=np.any(pin.argsort(axis=1) != p.argsort(axis=1), axis=1).sum(),
                         reconstructed=report(pin), privileged=report(p))
    return result


if __name__ == "__main__":
    put(Path(sys.argv[2]), check(Path(sys.argv[1])))
