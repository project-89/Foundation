"""11.176 (derivation; no organism run): the head start (incumbency) a previous winner carries into the next race, as a
function of the gap's clearing depth D. d252's mean-field race (derive_race.py part 1, canon parameters) with its free
gap replaced by a gap of depth D: every hidden unit's excitability lowered by D for the gap's 100 steps (mu_gap = mu_h -
D, no drive), then the 800-step competition. Reported for each D: the engaged register's residue at the gap's end, and
the crossing ratio r = h_old / h_copy above which the old home wins, from an engaged copy, an engaged old home and a
fresh start (every unit at 0.627, d252's init). The head start is r(copy engaged) / r(fresh): how much more drive the
old home needs because the copy rang last."""
import json
import sys

import numpy as np

MU, G, S, LAM, DT = -0.2, 1.0, 1.0, 4.0, 0.01
GAP, WINDOW, RECORD = 100, 800, 200


def mf_run(x, h, steps, record=0, mu=MU):
    rec = []
    for t in range(steps):
        P = 2.0 * x * x
        x = np.maximum(x + DT * ((mu + G * x * x - S * x ** 4 - 2.0 * LAM * (P.sum() - P)) * x + h), 0.0)
        if record and t >= steps - record:
            rec.append(x.copy())
    return x, (np.mean(rec, axis=0) if rec else None)


def mf_race(r, start, depth, m_old=0.700, m_copy=0.647, m_rival=0.21, wp=2.0, nb=14, residue=None):
    cur = lambda m: m * 1.2 * wp * np.sqrt(11.0)
    hc, hb = cur(m_copy), cur(m_rival)
    h = np.array([r * hc, hc] + [hb] * nb)
    if start == "fresh":
        x = np.full(2 + nb, 0.627)
        x, _ = mf_run(x, np.zeros_like(h), GAP, mu=MU - depth)      # the same gap, from the fresh state
    else:
        x = np.full(2 + nb, 0.2)
        x[0 if start == "old" else 1] = 0.851
        x, _ = mf_run(x, h, WINDOW)                                  # the previous episode: the engaged one keeps its cue
        x, _ = mf_run(x, np.zeros_like(h), GAP, mu=MU - depth)      # the gap of depth D
    if residue is not None:
        residue.append(x.copy())
    _, mean = mf_run(x, h, WINDOW, RECORD)
    return "old" if mean[0] > mean[1] else "copy"


def crossing(start, depth, **kw):
    lo, hi = 0.25, 8.0
    if mf_race(lo, start, depth, **kw) == mf_race(hi, start, depth, **kw):
        return None
    for _ in range(30):
        mid = (lo * hi) ** 0.5
        if mf_race(mid, start, depth, **kw) == "old":
            hi = mid
        else:
            lo = mid
    return round(hi, 4)


def main():
    depths = [float(x) for x in (sys.argv[1].split(",") if len(sys.argv) > 1 else "0,0.25,0.5,1,1.5,2,3,4,6,8".split(","))]
    rows = []
    for D in depths:
        res = []
        mf_race(1.0, "copy", D, residue=res)
        x = res[0]
        rc, ro, rf = crossing("copy", D), crossing("old", D), crossing("fresh", D)
        head = round(rc / rf, 3) if rc and rf else None
        rows.append({"depth": D, "residue_engaged": float(x[1]), "residue_others": float(np.median(x[2:])),
                     "r_copy_engaged": rc, "r_old_engaged": ro, "r_fresh": rf, "head_start": head})
        print(f"D {D:4.2f}: engaged copy's residue {x[1]:.4f} (others {np.median(x[2:]):.4f}); crossing r: copy engaged "
              f"{rc}, old engaged {ro}, fresh {rf}; head start {head}", flush=True)
    json.dump(rows, open(sys.argv[2] if len(sys.argv) > 2 else "soft_gap.json", "w"), indent=1)


if __name__ == "__main__":
    main()
