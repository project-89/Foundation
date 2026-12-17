"""Supplemental active contacts. Holding strength and transmitting torque are different operations."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import i0e, i1e

from free_latch import initial, smooth
from latch_outcomes import EPS, evaluate
from port_study import digest, encode, get, git, put
from reversible_swivel import SAMPLES, advance, measure, motor, seat
from standby_power import allocate, inject, name, PRIMARY, WINDOW
from standby_results import charge, scores
from standby_study import PREV
from swivel_results import history
from swivel_study import unpack

POLICIES = ("passive", "rivals", "incumbent")
SHARE = .25


def coupled(x, par, share=SHARE):
    b, v, p = par
    d, y, w, z = x[:, :3], x[:, 3:4], x[:, 4:5], x[:, 5:8]
    k, m = x[:, 8:16], x[:, 16:]
    s, load = measure(x, par)
    original = smooth(d)
    g = (1-share)*original+.5*share*(original.sum(axis=1, keepdims=True)-original)
    base = i0e(k)
    weight = np.log(base)+k
    brace = (4/3)*weight[:, 5:]*np.sin(y-z)
    align = np.column_stack((np.zeros(len(x)), np.sin(y), g*s, np.cos(y-z)))
    out = np.empty_like(x)
    out[:, :3] = motor(d, s, m)
    out[:, 3:4] = w
    out[:, 4:5] = .8*weight[:, 1:2]*np.cos(y)-brace.sum(axis=1, keepdims=True)+(.25-2*w*w)*w
    out[:, 5:8] = v*(g*b[:, None]*weight[:, 2:5]*np.cos(z)+brace-p*s)
    out[:, 8:16] = .5*(align*i1e(k)/base-k/3)
    out[:, 16:] = .5*(load-m)
    return out


def run(start, par, policy, ticks):
    power = allocate(start, par[0], policy, PRIMARY)
    delta = 3*power/(ticks*par[0][:, None])
    x = start.copy()
    frames, events = [x.copy()], []
    previous = seat(x[:, :3])
    saves = {round(t*ticks) for t in SAMPLES}
    for j in range(48*ticks):
        if j < WINDOW*ticks:
            if policy != "passive":
                inject(x, delta)
            mid = x+coupled(x, par)/(2*ticks)
            x = x+coupled(mid, par)/ticks
            if policy != "passive":
                inject(x, delta)
        else:
            x = advance(x, par, "memory", 1/ticks)
        nxt = seat(x[:, :3])
        events.extend((j+1, i, nxt[i]) for i in np.flatnonzero(nxt != previous))
        previous = nxt
        if j+1 in saves:
            frames.append(x.copy())
    states = np.stack(frames, axis=1)
    if not np.isfinite(states).all() or (states[:, :, 8:16] <= 0).any():
        raise ValueError("state domain")
    return dict(states=states, ticks=ticks, events=events, spent=WINDOW*power.sum(axis=1))


def compare(data, root):
    anchor = get(PREV/"alternatives.json.gz")
    base = get(root/"results.json")
    seed, par, _ = unpack(data["rows"])
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    n = len(c0)
    output = {}
    for key in ("primary", "fine"):
        cap, f = evaluate(np.asarray(anchor[key])[:, :1, -1], par)
        first = seat(np.asarray(data[key]["passive"]["states"])[:, 0, :3])
        report = {}
        for policy, arm in data[key].items():
            final, _, events = history(arm, first)
            tag = policy if policy == "passive" else name(policy, PRIMARY)
            spend = np.array(arm["spent"])
            np.testing.assert_allclose(spend, base[key]["records"][tag]["spent"], atol=1.e-12)
            path = np.array(arm["states"])[:, [SAMPLES.index(24.), -1], :16]
            limit, gap, ratio = scores(path, par, (cap[:, 0, 0], f[:, 0]), c0)
            gross = charge(limit, gap, spend, 0.)
            paid = charge(limit, gap, spend)
            switched = (final > 0) & (final != first)
            report[policy] = dict(n=n, codes=final, stable=(final > 0).sum(),
                changed=(np.array(base[key]["codes"][tag]) != final).sum(),
                switches=switched.sum(), gross=((gross>EPS) & (final>0)).sum(),
                paid=((paid>EPS) & (final>0)).sum(), paid_switches=((paid>EPS) & switched).sum(),
                mean=paid.mean(), gross_mean=gross.mean(), mean_C=ratio.mean(), **events)
        output[key] = report
    output["step_changes"] = {k:(output["primary"][k]["codes"] != output["fine"][k]["codes"]).sum()
                               for k in POLICIES}
    return output


def experiment(root, folder):
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("clean supplementary checkout required")
    folder.mkdir(parents=True, exist_ok=False)
    lock = git("rev-parse", "HEAD")
    manifest = dict(head=lock, code=digest(Path(__file__).read_bytes()),
                    source=get(root/"source.json")["pre_run_bundle_sha256"])
    put(folder/"shared-source.json", manifest)
    inputs = get(root/"motions.json.gz")
    rows = inputs["rows"]
    _, par, _ = unpack(rows)
    data = dict(rows=rows)
    for key, ticks in (("primary", 40), ("fine", 80)):
        start = np.asarray(inputs[key]["start"])
        data[key] = {k:run(start, par, k, ticks) for k in POLICIES}
    stamp = put(folder/"shared-motions.json.gz", data)
    put(folder/"shared-results.json", compare(get(folder/"shared-motions.json.gz", stamp), root))
    if git("rev-parse", "HEAD") != lock or git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("changed checkout")


if __name__ == "__main__":
    folder = Path(sys.argv[3]).resolve()
    root = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        experiment(root, folder)
    elif sys.argv[1] == "check":
        data = get(folder/"shared-motions.json.gz")
        if encode(compare(data, root)) != encode(get(folder/"shared-results.json")):
            raise ValueError("shared replay")
        print("Active gate scores verified")
    else:
        raise SystemExit("usage: python Tools/shared_swivel.py run|check ORIGINAL_DIR DIR")
