"""An outside evaluator. It cannot act on the swivel or choose a funding channel."""
import numpy as np

from free_latch import step
from latch_outcomes import evaluate, EPS
from partner_physics import FSCALE
from reversible_swivel import SAMPLES, seat
from standby_power import allocate, arms, name, FRACTIONS, PRIMARY, WINDOW, POLICIES
from swivel_results import history

DELAYS = (4, 16)


def scores(paths, par, anchor, c0):
    """Four hurdles, with contact margin still in the original F units."""
    cap, f = evaluate(paths, par)
    prev, end = cap[..., 0, 0], cap[..., 1, 0]
    base = c0.reshape((len(c0),)+(1,)*(end.ndim-1))
    hc, hf = (np.asarray(x).reshape(base.shape) for x in anchor)
    limiting = np.minimum.reduce(((end-base)/base, (end-hc)/base, (end-prev)/base))
    return limiting, f[..., 1]-hf, end/base


def charge(limiting, headroom, work, price=1.):
    return np.minimum(limiting, (headroom-price*work)/FSCALE)


def forced(stay, par, t, fraction, ticks):
    """Exact propagation of dormant bonds on a fixed first contact. Clamp only after support ends."""
    states = np.asarray(stay["states"])
    start = states[:, 0]
    first = seat(start[:, :3])-1
    idx = np.arange(len(start))
    d = states[:, SAMPLES.index(t), :16].copy()
    keep = np.eye(3)[first].astype(bool)
    # No torque or alignment back onto the hub from either dormant link.
    factor = np.sqrt(fraction+(1-fraction)*np.exp(-t/3))
    d[:, 10:13] = np.where(keep, d[:, 10:13], start[:, 10:13]*factor)
    power = allocate(start, par[0], "rivals", fraction)
    # Candidate order: stay with incumbent, turn clockwise, turn counterclockwise.
    tips = (first[:, None]+np.arange(3)) % 3
    s = np.repeat(d, 3, axis=0)
    s[:, :3] = (1.5*np.eye(3)-.5)[tips.ravel()]
    batch = tuple(np.repeat(x, 3, axis=0) for x in par)
    frames = [s.reshape(len(idx), 3, 16)]
    for i in range(t*ticks, 48*ticks):
        s = step(s, batch, 1/ticks, clamp=True)
        if i+1 in (24*ticks, 48*ticks):
            frames.append(s.reshape(len(idx), 3, 16))
    return dict(states=np.stack(frames, axis=2), work=t*power.sum(axis=1), retained=factor)


def forced_summary(probes, par, anchor, c0, first_value):
    results = {}
    for k, row in probes.items():
        x = np.asarray(row["states"])
        work = np.asarray(row["work"])[:, None]
        ceiling, f, _ = scores(x[:, :, 1:], par, anchor, c0)
        def count(price):
            margin = charge(ceiling, f, work, price)
            # Must beat both the supported stay and the original free-to-keep seat.
            test = np.maximum.reduce([np.zeros(len(x)), margin[:, 0], first_value])
            viable = margin[:, 1:] > test[:, None]+EPS
            return dict(positive=int((margin[:, 1:].max(axis=1) > EPS).sum()),
                        useful=int(viable.any(axis=1).sum()), both=int(viable.all(axis=1).sum()),
                        best_mean=float(margin[:, 1:].max(axis=1).mean()))
        results[k] = dict(power_cost=work.mean(), strength=row["retained"], free=count(0.),
                          quarter_price=count(.25), paid=count(1.))
    return results


def summarize(bundle, rows, par, start, anchor, c0, fine):
    first = seat(start[:, :3])
    constant = np.array([r["unchanged"] for r in rows])
    entry = start[:, 10:13]
    rivals = np.eye(3)[first-1] == 0
    records, stats, codes = {}, {}, {}
    for policy, f in arms(fine):
        k = name(policy, f)
        arm = bundle[k]
        path, work = np.asarray(arm["states"]), np.asarray(arm["spent"])
        np.testing.assert_array_equal(path[:, 0], start)
        expected = 0. if f is None else WINDOW*f*(par[0][:, None]*rivals*entry**2).sum(axis=1)/18
        np.testing.assert_allclose(work, expected, rtol=1.e-12, atol=1.e-12)
        action, _, events = history(arm, first)
        stable = action > 0
        switch = stable & (action != first)
        c, force, ratio = scores(path[:, [SAMPLES.index(24.), -1], :16], par, anchor, c0)
        price = charge(c, force, work)
        gross = charge(c, force, work, 0.)
        useful = stable & (price > EPS)
        passed = stable & (gross > EPS)
        # Sensitivity to subtracting the bill even if another margin already binds.
        strict = gross-work/FSCALE
        codes[k] = action
        alt = path[:, SAMPLES.index(16.), 10:13]/entry
        records[k] = dict(margin=price, force=force, limiting=c, gross=gross, spent=work, good=useful)
        stats[k] = dict(stable=stable.sum(), switches=switch.sum(), gross_recovery=passed.sum(),
            net_recovery=useful.sum(), quarter_price=(stable & (charge(c, force, work, .25)>EPS)).sum(),
            strict_recovery=(stable & (strict>EPS)).sum(), strict_mean=strict.mean(),
            paid_switch=(useful & switch).sum(), gross_switch=(passed & switch).sum(),
            mean=price.mean(), gross=gross.mean(), work=work.mean(), mean_C=ratio.mean(),
            initial_rival_median_at16=np.median(alt[rivals]),
            unshifted=useful[constant].sum(), shifted=useful[~constant].sum(), **events)
    def compare(a, b):
        trial, ctrl = records[a], records[b]
        diff = trial["margin"]-ctrl["margin"]
        better = trial["good"] & ~ctrl["good"]
        worse = ctrl["good"] & ~trial["good"]
        return dict(margin_gain=diff.mean(), rescued=better.sum(), lost=worse.sum(),
            improved=(diff>EPS).sum(), worsened=(diff < -EPS).sum(),
            changed=(codes[a]!=codes[b]).sum(),
            win=bool(diff.mean()>1.e-6 and better.sum()>worse.sum()))
    primary = name("rivals", PRIMARY)
    contrast = {k:compare(primary, k) for k in stats if k != primary}
    tiers = {}
    for f in ((PRIMARY,) if fine else FRACTIONS):
        a = name("rivals", f)
        tiers[a] = {k:compare(a, k) for k in ("stay", "passive", "delayed_motion",
                    *(name(j, f) for j in POLICIES if j != "rivals"))}
    r = tiers[primary]
    gates = dict(net_benefit=all(r[k]["win"] for k in ("stay", "passive", "delayed_motion")),
                 allocation=all(r[name(k, PRIMARY)]["win"] for k in POLICIES if k != "rivals"),
                 historical=contrast[name("instant", PRIMARY)]["win"],
                 used=bool(stats[primary]["paid_switch"] >= .05*len(start)))
    return dict(stats=stats, compare=contrast, tiers=tiers, gates=gates, codes=codes, records=records)
