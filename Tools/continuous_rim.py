"""Post-run continuous-time sensitivity check. See collective-clock/continuous.md."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

import collective_clock as cc

STEPS = (1/8, 1/32, 1/128, 1/512, 1/2048)
TIMES = sorted({0., *STEPS, *(2*h for h in STEPS)})
GRIDS = (0., 1e-6)
SOURCES = (*cc.BUNDLE, "Tools/ContinuousRimResponse.lean", "Tools/continuous_rim.py",
           "docs/audits/collective-clock/continuous.md")


def rhs(t, state, ratio):
    u, rim, spoke, p = np.split(state, [4, 8, 12])
    delta = cc.ANGLE[:, None] - u
    corr = np.cos(delta)
    du = cc.rim_force(u, rim) + spoke*(p @ np.sin(delta))
    dl = .5*cc.drift(rim, np.cos(np.roll(u, -1)-u))
    dk = .5*cc.drift(spoke, p @ corr)
    field = corr @ spoke
    diff = .5*(np.roll(field, -1)-field)
    flux = ratio/cc.D**2 * (np.exp(diff)*p - np.exp(-diff)*np.roll(p, -1))
    return np.concatenate((du, dl, dk, np.roll(flux, 1)-flux))


def infer(u, rim, spoke, l_read):
    """Time is measured in samples. No actual interval or mobility is supplied."""
    v = 2*(u[1]-u[0]) - .5*(u[2]-u[0])
    acc = u[2]-2*u[1]+u[0]
    dL0 = 2*(l_read[0]-rim[0]) - .5*(l_read[1]-rim[0])
    unit = cc.geometry(u[0])
    tangent = np.column_stack([-unit[:, 1], unit[:, 0]])
    diff = np.roll(u[0], -1)-u[0]
    F = cc.rim_force(u[0], rim)
    alt = np.array([1., -1., 1., -1.])
    b = (alt @ v)/(alt @ F)
    a = -4*dL0/rim[0]
    m = np.linalg.lstsq(tangent, (v/b-F)/spoke, rcond=None)[0]
    w, r = tangent @ m, unit @ m
    dK = a*cc.drift(spoke, r)
    dL = a*cc.drift(rim, np.cos(diff))
    current_dot = dL*np.sin(diff) + rim*np.cos(diff)*(np.roll(v, -1)-v)
    dF = current_dot-np.roll(current_dot, 1)
    x = spoke*w
    y = dF + dK*w - spoke*v*r - acc/b
    factor = 2*(1-np.cos(cc.D))/cc.D**2
    return float((x @ y)/(x @ x)/(factor*b))


def calculate():
    raw = []
    for ratio, start in product(cc.RATIOS, cc.PROBES):
        state = np.concatenate(cc.initial(start))
        row = dict(start=start, ratio=ratio)
        for method in ("DOP853", "Radau"):
            sol = solve_ivp(rhs, (0., TIMES[-1]), state, method=method, args=(ratio,),
                            t_eval=TIMES, rtol=2e-12, atol=2e-14)
            cc.require(sol.success, sol.message)
            row[method] = sol.y.T.tolist()
        raw.append(row)
    return raw


def summary(raw):
    rows = []
    for ref in raw:
        for h, grid in product(STEPS, GRIDS):
            values = {}
            for method in ("DOP853", "Radau"):
                states = np.array(ref[method])
                u = states[[0, TIMES.index(h), TIMES.index(2*h)], :4].copy()
                rim, spoke = states[0, 4:8], states[0, 8:12]
                reading = states[[TIMES.index(h), TIMES.index(2*h)], 4].copy()
                if grid:
                    u[1:] = grid*np.rint(u[1:]/grid)
                    reading = grid*np.rint(reading/grid)
                values[method] = infer(u, rim, spoke, reading)
            rows.append(dict(start=ref["start"], ratio=ref["ratio"], h=h, grid=grid, **values))
    table = []
    for h, grid in product(STEPS, GRIDS):
        data = [t for t in rows if t["h"] == h and t["grid"] == grid]
        table.append(dict(h=h, grid=grid, max_error=max(abs(t["DOP853"]-t["ratio"]) for t in data),
                          nonpositive=sum(t["DOP853"] <= 0 for t in data),
                          solver_gap=max(abs(t["DOP853"]-t["Radau"]) for t in data)))
    return dict(rows=rows, table=table, state_gap=max(cc.distance(t["DOP853"], t["Radau"]) for t in raw))


def run(out):
    cc.require(not cc.git("status", "--porcelain", "--untracked-files=all"), "clean lock needed")
    commit = cc.git("rev-parse", "HEAD").decode().strip()
    hashes = {f: cc.digest((cc.ROOT/f).read_bytes()) for f in SOURCES}
    raw = calculate()
    rec = dict(source_commit=commit, inputs=hashes, pre_run_bundle_sha256=cc.digest(cc.encode(hashes)),
               times=TIMES, raw=raw, summary=summary(raw))
    out.mkdir(parents=True, exist_ok=False)
    path = out/"continuous.json"
    path.write_bytes(cc.encode(rec))
    Path(str(path)+".sha256").write_text(cc.sidecar(path))
    return path


def verify(path):
    cc.require(cc.sidecar(path) == Path(str(path)+".sha256").read_text(), "digest")
    rec = json.loads(path.read_bytes())
    hashes = {f: cc.digest(cc.git("show", rec["source_commit"]+":"+f)) for f in SOURCES}
    cc.require(hashes == rec["inputs"] and cc.digest(cc.encode(hashes)) == rec["pre_run_bundle_sha256"],
               "source mismatch")
    cc.require(rec["times"] == TIMES and len(rec["raw"]) == 6, "sampling")
    cc.require(rec["summary"] == summary(rec["raw"]), "summary mismatch")
    cc.encode(rec)
    print(cc.sidecar(path).strip())
    for t in rec["summary"]["table"]:
        print(t)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    opts = parser.parse_args()
    verify(opts.verify or run(opts.out))
