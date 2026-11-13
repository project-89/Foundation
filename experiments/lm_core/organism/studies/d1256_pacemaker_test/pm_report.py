"""11.256: THE PACEMAKER'S REPORT ON A TRAINED ORGANISM (passive; no dynamics is run, nothing is changed).
Loads a trained organism's pickle (RUN.final.pkl, written by the probe before the run's own evaluation, so the counts
below are the training's) and writes, as JSON:
  report        the pacemaker's own report(): units, noise, cycles completed, cycles cut, floored windows, held
                windows by name, and each window's realized number, mean and coefficient of variation (steps)
  open          whether a cycle is open at the end: the pointer is between 1 and 5 (the cycle has timed its gap and has not
                finished). A cycle opened (position 0) whose gap is not yet timed is not counted open; the report alone cannot
                tell it, or a cycle cut before its gap was timed, from the no-cycle state (see `untimed_open`)
  position      the pointer's position (0 to 5: the next window the open cycle expects; 6: no cycle open)
  begins        cycles completed + cut + 1 if a cycle is open: how many presentations opened a cycle
  gap_timed     how many gap windows the pacemaker timed (report.lengths.gap.n)
  p_c3          the identity of P-C3: gap windows timed == cycles completed + cut + (1 if a cycle is open)
  as_built      the schedule's as-built lengths, per report label, and (noise off) whether every realized length
                equals its as-built length exactly (mean equal, coefficient of variation 0)
  formula_cv    11.236's coefficient of variation per label, sqrt(2 D / (omega^2 tau)) with D = TEMP / (r^2 N), r = 1
  counters      the organism's own counters that bear on P-C3 (read from the organism, as found; see BUILDER_REPORT):
                  trials          org._trials, the learning presentations the organism has run
                  stats           the filing's event counts (the ones that count extra races, tunes and searches,
                                  and no-accept) as found in org.filing.stats
                  trace_pres      the number of training presentations the run's trace file holds (if beside the
                                  pickle); each is one respond, so one cycle opened
usage: pm_report.py STUDIES FINAL_PKL OUT_JSON [TRACE_NPZ]
  STUDIES is the snapshot's studies folder (it puts the package on the path as the probe does). A pickle without a
  pacemaker gets {"has_pacemaker": false} and exit status 0. Exit status 1 only if the file cannot be read."""
import json
import math
import os
import pickle
import re
import sys

import numpy as np

COUNTERS = re.compile(r"race|sibling|refile|idle|tune|search|no_accept|recruit|born|family|split|merge|eviction|reset")


def as_built_lengths(t):
    """The report's labels and what each is in the organism as built (11.236's table; steps)."""
    return {"gap": t.gap, "race": t.race, "race, recorded end": t.record, "tune": t.tune, "recall": t.recall,
            "recall, recorded end": t.record, "learn": t.learn, "learn, recorded end": t.record,
            "cycle": t.gap + t.race + t.tune + t.recall + 2 * t.learn}


def main(argv):
    studies, pkl, out = argv[:3]
    trace = argv[3] if len(argv) > 3 else None
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe  # noqa: F401  (its imports put the organism package on the path, as the runs have it)
    with open(pkl, "rb") as f:
        org = pickle.load(f)
    pm = getattr(org, "_pacemaker", None)
    res = {"file": os.path.abspath(pkl), "has_pacemaker": pm is not None, "cycle": getattr(org, "cycle", None),
           "pacemaker": getattr(org, "pacemaker", None), "pacemaker_noise": getattr(org, "pacemaker_noise", None)}
    stats = dict(org.filing.stats)
    res["counters"] = {"trials": int(getattr(org, "_trials", -1)),
                       "stats": {k: int(v) for k, v in sorted(stats.items()) if COUNTERS.search(k)}}
    if trace is None:
        guess = pkl[:-len(".final.pkl")] + ".json.trace.npz" if pkl.endswith(".final.pkl") else None
        trace = guess if guess and os.path.exists(guess) else None
    if trace is not None and os.path.exists(trace):
        z = np.load(trace, allow_pickle=True)
        res["counters"]["trace_pres"] = int(len(z["pres"])) if "pres" in z.files else None
    if pm is not None:
        rep = pm.report()
        n_windows = 6
        is_open = 1 <= pm.position < n_windows
        begins = rep["cycles"] + rep["cut"] + int(is_open)
        gap_n = rep["lengths"].get("gap", {}).get("n", 0)
        res.update({"report": rep, "position": int(pm.position), "open": bool(is_open), "begins": int(begins),
                    "gap_timed": int(gap_n), "untimed_open": bool(pm.position == 0),
                    "p_c3": {"gap_timed": int(gap_n), "cycles": rep["cycles"], "cut": rep["cut"],
                             "open": int(is_open), "expected": int(begins), "holds": bool(gap_n == begins)}})
        ab = as_built_lengths(org.timing)
        eq = {}
        for label, want in ab.items():
            got = rep["lengths"].get(label)
            eq[label] = None if got is None else bool(abs(got["mean"] - want) < 1e-9 and got["cv"] < 1e-9)
        res["as_built"] = {"lengths": ab, "equal_to_as_built": eq,
                           "all_equal": bool(all(v for v in eq.values() if v is not None) and any(v is not None for v in eq.values()))}
        from_mod = next((m for n, m in sys.modules.items() if n.endswith("organism.pacemaker")), None)
        if from_mod is not None:
            dt, temp, omega = from_mod.DT, from_mod.TEMP, pm.omega
            d_phase = temp / pm.units
            res["formula_cv"] = {label: math.sqrt(2.0 * d_phase / (omega ** 2 * steps * dt))
                                 for label, steps in ab.items()}
            res["formula_cv"]["learn, before recording"] = math.sqrt(
                2.0 * d_phase / (omega ** 2 * (ab["learn"] - ab["learn, recorded end"]) * dt))
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=str)
    print(f"{os.path.basename(pkl)}: pacemaker {res['pacemaker']} (noise {res['pacemaker_noise']}); "
          + (f"cycles {res['report']['cycles']}, cut {res['report']['cut']}, open {res['open']}, "
             f"gap windows {res['gap_timed']}, P-C3 identity {'holds' if res['p_c3']['holds'] else 'FAILS'}"
             if pm is not None else "no pacemaker"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
