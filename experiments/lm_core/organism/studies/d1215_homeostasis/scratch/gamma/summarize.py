"""summarize.py OUT.json [...]: the mouth-response probe's numbers per organism (post hoc, development, no line).
gamma at the most-coupled wrong action (x = the middle push) and at every wrong action; its linearity (x largest over
smallest); the loop gain g; FillerLoop's check per recall (rho = |df|/|dz| <= sum beta^2 / J, so g <= gamma sum beta^2
/ J); the bound gamma * sum beta^2 / J itself; and the phase model gamma_pm = r_m sqrt(W) / (2 |winner push along a|)."""
import json
import sys

import numpy as np


def q(v, ps=(5, 50, 95)):
    v = np.asarray(v, float)
    return " / ".join(f"{np.percentile(v, p):.3f}" for p in ps) + f" (max {v.max():.3f}, n {len(v)})"


for path in sys.argv[1:]:
    d = json.load(open(path))
    W, XS = d["W"], d["XS"]
    xm = XS[len(XS) // 2]
    rows = d["rows"]
    acc = np.mean([r[4] for r in rows])
    gam_top, gam_all, g_top, g_all, lin, ok_rho, bound, pm, ratio, b2, J, P = [], [], [], [], [], [], [], [], [], [], [], []
    flips = 0
    for rec in d["recs"]:
        top = rec["resp"][0]["b"]
        P.append(rec["P"]); J.append(rec["J"]); b2.append(max(rec["beta2"][b] for b in range(len(rec["beta2"])) if b != rec["a"]))
        g_pm = rec["r_m"] * np.sqrt(W) / (2 * rec["push_a"])
        for s in rec["resp"]:
            if s["read_after"] != rec["a"]:
                flips += 1
            if s["x"] != xm:
                continue
            gam_all.append(s["gamma"]); g_all.append(s["g"])
            lim = rec["beta2"][s["b"]] / rec["J"]
            ok_rho.append(s["rho"] <= lim)
            bound.append(s["gamma"] * lim)
            if s["b"] == top:
                gam_top.append(s["gamma"]); g_top.append(s["g"]); pm.append(g_pm); ratio.append(s["gamma"] / g_pm)
        tops = [s for s in rec["resp"] if s["b"] == top]
        lin.append(tops[-1]["gamma"] / tops[0]["gamma"])
    print(f"== {path.split('/')[-1]}: {len(d['recs'])} target recalls, accuracy {acc:.3f}, W {W}, pushes {XS}")
    print(f"  winner power P (5/50/95%): {q(P)};  J = 8 (P - LIT) - 1/20: {q(J)}")
    print(f"  sum beta^2 over every non-winner unit, largest wrong action: {q(b2)}")
    print(f"  gamma, most-coupled wrong action (x {xm}): {q(gam_top)}")
    print(f"  gamma, every wrong action (x {xm}): {q(gam_all)}")
    print(f"  linearity gamma(x {XS[-1]}) / gamma(x {XS[0]}): {q(lin)}")
    print(f"  loop gain g, most-coupled: {q(g_top)};  every wrong action: {q(g_all)}")
    print(f"  FillerLoop's check rho <= sum beta^2 / J: {sum(ok_rho)} of {len(ok_rho)};  its bound gamma sum beta^2 / J: {q(bound)}")
    print(f"  phase model gamma_pm: {q(pm)};  measured / model: {q(ratio)}")
    print(f"  replays whose read action changed under the push: {flips}")
