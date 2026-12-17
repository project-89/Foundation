"""The selector sees the design and the noisy, in-place local angle record only."""
import numpy as np
from scipy.special import i0, i1

from partner_physics import branches, capital, params, pick, probe, start, summary


def infer(readings):
    """Estimate v and v*p with cumulative torque balance and all 80 time differences."""
    hub = readings[:, :-1, :1]
    tips = readings[:, :-1, 1:]
    gap = hub-tips
    k = np.full_like(tips[:, 0], 2.2)
    force = np.empty_like(tips)
    for t in range(80):
        force[:, t] = (4/3)*np.log(i0(k))*np.sin(gap[:, t])
        k = k+.0125*(np.cos(gap[:, t])*i1(k)/i0(k)-k/3)
    x = np.cumsum(force, axis=1)/40
    y = -np.cumsum(np.sin(tips), axis=1)/40
    z = readings[:, 1:, 1:]  # probe starts with all tip angles exactly zero
    design = np.stack((x, y), axis=-1).transpose(0, 2, 1, 3)
    coef = (np.linalg.pinv(design, rcond=1e-10) @ z.transpose(0, 2, 1)[..., None])[..., 0]
    v = np.clip(coef[:, :, 0], .05, 1.8)
    return v, np.clip(coef[:, :, 1]/v, 0., .8)


def predict(b, seed, readings, mode):
    if mode == "blind":
        v, p = np.full_like(b, .7), np.full_like(b, .10)
    else:
        v, p = infer(readings)
    par = params(b, v, p)
    baseline = capital(start(seed, False)[:, None], par[0])[:, 0, 0]
    # Estimate today's state by replaying the known kick, with the inferred dynamics.
    initial = probe(seed, par)[0][:, -1, :13]
    states, _ = branches(initial, par, 20, frozen=(mode == "frozen"))
    info = summary(states, par, baseline)
    return dict(v=v, p=p, states=states, metric=info, action=pick(info["values"]))


def simple(record, b):
    """Additional controls share the primary data, budget-free analytical inputs or outputs."""
    info = record["metric"]
    result = {k: pick(np.asarray(info[k])) for k in ("short", "trend", "force")}
    v, p = np.asarray(record["v"]), np.asarray(record["p"])
    result["strong"] = b.argmax(axis=1)+1
    result["fast"] = v.argmax(axis=1)+1
    result["drive"] = (b*v/(1+p)).argmax(axis=1)+1
    result["stay"] = np.zeros(len(b), int)
    values = np.asarray(info["values"])
    result["buffer"] = pick(values - np.array([0., .02, .02, .02]))
    c = np.asarray(info["capital"])[:, :, -1, 0]
    result["capital"] = pick(c)
    return result


def forecasts(b, seed, observed):
    primary = observed["primary"]
    swap = primary.copy()
    swap[:, :, 1:] = np.roll(primary[:, :, 1:], 1, axis=2)
    inputs = dict(**observed, blind=primary, frozen=primary, shifted=swap)
    arms = {k: predict(b, seed, sensor, k) for k, sensor in inputs.items()}
    return dict(arms=arms, simple=simple(arms["primary"], b))
