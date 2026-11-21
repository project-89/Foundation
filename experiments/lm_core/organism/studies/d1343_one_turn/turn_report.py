"""d1343 (DESIGN 11.343): THE TURN'S COUNTS ON A TRAINED ORGANISM (passive; no dynamics is run, nothing is changed).
Loads RUN.final.pkl (written by the probe before the run's own evaluation, so the counts are the training's) and
writes, as JSON: whether the organism has `one_turn`, its cycle and pacemaker settings, the turn's four counters
(turn_extra, turn_over, turn_fills, turn_cut), the filing's counts the identities use, the turn's length in steps,
and, with a pacemaker, its report (cycles, cut, floored, held by label, the realized lengths by label). Also the
trajectory's age (`elapsed`, time units), the step DT, the as-built lengths of the windows, and the steps the pacemaker
timed in completed cycles (`timed_steps`, an exact count), for the identity elapsed / DT = timed steps + held windows
x their as-built lengths (11.345).
usage: turn_report.py STUDIES FINAL_PKL OUT_JSON      (STUDIES: the snapshot's studies folder)"""
import json
import os
import pickle
import sys


def main(argv):
    studies, pkl, out = argv[:3]
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe  # noqa: F401  (its imports put the organism package on the path, as the runs have it)
    with open(pkl, "rb") as f:
        org = pickle.load(f)
    st, pm = dict(org.filing.stats), getattr(org, "_pacemaker", None)
    t = org.timing
    body = next(m for n, m in sys.modules.items() if n.endswith("organism.body"))
    need = ("searches", "novelty_races", "resets", "tune_runs", "cycle_idle_tunes", "cycle_idle_learns", "no_accept")
    res = {"one_turn": bool(getattr(org, "one_turn", False)), "cycle": getattr(org, "cycle", None),
           "pacemaker": getattr(org, "pacemaker", None), "pacemaker_noise": getattr(org, "pacemaker_noise", None),
           "trials": int(getattr(org, "_trials", -1)), "turn_steps": int(getattr(org, "_turn_steps", 0)),
           "turn": {k: int(st.get(k, 0)) for k in ("turn_extra", "turn_over", "turn_fills", "turn_cut")},
           "stats": {k: int(st.get(k, 0)) for k in need},
           "elapsed": float(org.substrate.elapsed), "dt": float(body.DT),
           "as_built": {"gap": int(t.gap), "race": int(t.race), "tune": int(t.tune), "recall": int(t.recall), "learn": int(t.learn)},
           "timed_steps": None if pm is None else int(pm._lengths.get("cycle", [0, 0, 0])[1]),
           "report": None if pm is None else pm.report(),
           "position": None if pm is None else int(pm.position)}
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=str)
    print(f"{os.path.basename(pkl)}: one_turn {res['one_turn']}, trials {res['trials']}, turn {res['turn']}"
          + ("" if pm is None else f", cycles {res['report']['cycles']}, cut {res['report']['cut']}, held {res['report']['held']}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
