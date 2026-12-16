"""Post-seal scalar reconstruction of the full toy grid, independent of the worker."""
from math import cos, fsum, sin

import numpy as np
from scipy.special import iv


def _arm(d, first, pin, law):
    k = start = [first] + [2.] * (d - 1)
    phase = [0.] * (d + 1)
    if law != "load":
        phase[-1 if law == "one_way" else 0] = .25
    trace = [phase[0]]
    for _ in range(400 if law == "load" else 200):
        angle = [phase[j+1] - phase[j] for j in range(d)]
        flux = [b * sin(a) for b, a in zip(k, angle, strict=True)]
        flux.append(-pin * sin(phase[-1]))
        incoming = [-.18 if law == "load" else 0.] + flux[:-1]
        phase = [x + (r-l)/10 for x, l, r in zip(phase, incoming, flux, strict=True)]
        if law == "clamp":
            phase[2:] = [0.] * (d - 1)
        if law != "fixed":
            k = [b + ((1. if law == "replay" else cos(a))*iv(1,b)/iv(0,b) - b/3)/40
                 for a, b in zip(angle, k, strict=True)]
        trace.append(phase[0])
    power = fsum(x*x for x in phase)
    participation = power**2/max(1e-100, fsum(x**4 for x in phase))
    far = fsum(x*x for x in phase[2:])/max(1e-100, power)
    change = max(abs(a-b) for a, b in zip(k, start, strict=True))
    return trace, k[0], change, participation, far


def _latch(pair):
    z = 0.
    for x, y in zip(*pair, strict=True):
        z += (x-y)*cos(z)/10
    return z


def audit(toy, loaded):
    cases = [dict(d=d, first=first, pins=pins)
             for d in range(1, 5) for a,b in ((.125,2.), (.75,1.25), (.97,1.03))
             for first in ([2.4,1.6],[1.6,2.4]) for pins in ([a,b],[b,a])]
    if toy["cases"] != cases:
        raise ValueError("Incomplete or reordered paired grid")
    errors = {}

    def check(key, actual, expected):
        a, b = np.asarray(actual), np.asarray(expected)
        if a.shape != b.shape:
            raise ValueError(f"{key} shape")
        err = float(np.max(abs(a-b)))
        if not np.isfinite(err) or err > 1e-10:
            raise ValueError(f"{key} error {err}")
        errors[key] = max(errors.get(key, 0.), err)

    traces = {}
    mirror = np.arange(len(cases)) ^ 3
    laws = ("living", "fixed", "replay", "clamp")
    for law in (*laws, "one_way", "load"):
        arms = [_arm(c["d"], k, p, law)
                for c in cases for k,p in zip(c["first"], c["pins"], strict=True)]
        history, bonds, changes, participation, far = zip(*arms, strict=True)
        traces[law] = np.array(history).reshape(len(cases), 2, -1)
        raw = np.array(loaded["history"] if law == "load" else toy["history"][law])
        check(law, raw, traces[law])
        check("mirror", raw, raw[mirror, ::-1])
        if law != "one_way":
            fields = loaded["fields"] if law == "load" else toy["fields"][law]
            check("participation", fields["participation"], participation)
            check("far_fraction", fields["far_fraction"], far)
            check("incident_K", fields["final_port_adjacent"], bonds)
            check("max_bond_change", fields["max_bond_change"], max(changes))

    live = traces["living"]
    scores = {law: [_latch(row) for row in traces[law]] for law in laws}
    # In a series chain the static compliance is the sum of edge and pin compliances.
    scores["local"] = [c["first"][1]-c["first"][0] for c in cases]
    scores["elastic"] = [fsum(1/pair[0] - 1/pair[1] for pair in (c["first"], c["pins"]))
                         for c in cases]
    scores["early"] = [_latch(row[:,:2]) for row in live]
    scores["reversed"] = [_latch(row[::-1]) for row in live]
    expected_onsets = {"round_trip": 0, "one_way": 0}
    for i,c in enumerate(cases):
        d = c["d"]
        n = 2*d+1
        a, b = live[i], live[i^1]
        for key, row in (("swap", np.hstack((a[:,:n], b[:,n:]))),
                         ("sham", np.hstack((b[:,:n], a[:,n:]))),
                         ("cut", a[:,:n])):
            scores.setdefault(key, []).append(_latch(row))
        # A cancelled first possible term is an outcome, not a replay error.
        differences = np.array(toy["history"]["living"][i]) - toy["history"]["living"][i^1]
        remote = np.array(toy["history"]["one_way"][i])
        for key, seq, t in (("round_trip", differences, n), ("one_way", remote, d)):
            check(key+"_prefix", seq[:,:t], np.zeros((2,t)))
            expected_onsets[key] += int((np.abs(seq[:,t]) > 1e-12).sum())

    if scores.keys() != toy["scores"].keys():
        raise ValueError("Incomplete score controls")
    for name, values in scores.items():
        raw = np.array(toy["scores"][name])
        check("score", raw, values)
        check("choice", np.sign(raw), np.sign(values))
        check("mirror", raw, -raw[mirror])

    compliance = [[fsum(row[-80:]) / 80 / .18 for row in pair] for pair in traces["load"]]
    check("compliance", loaded["compliance"], compliance)
    check("max_port", loaded["max_port"], np.max(abs(traces["load"])))
    return dict(max_abs=errors, cases=len(cases), first_possible_hits=expected_onsets,
                onset_channels_per_test=2*len(cases))
