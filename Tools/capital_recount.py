"""Independent joint-event recount from raw states and the canonical metric."""
import gzip
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"experiments/lm_core/nursery_gate_v0/v03"))
from canon_metrics import compute_all_canon_metrics


def capital(row, b):
    x, y, z, old, main, side, brace, _ = row
    m, s, d = .75*b*main, .25*b*side, 4*brace
    w = np.array([[0,old,0,0], [old,0,m,s], [0,m,0,d], [0,s,d,0]])
    phi = np.array([0,x,np.pi/2+y,np.pi/2+z])
    return compute_all_canon_metrics(phi, np.ones(4), w, w>0).C


def tally(worlds, states):
    eps = 1e-9
    events = {k:set() for k in ("joint","early","trend")}
    for i, world in enumerate(worlds):
        hold, release = states[:, i]
        h, r = ([capital(row, world["b"]) for row in seq] for seq in (hold, release))
        f = release[:, 7] - hold[:, 7]
        line = lambda v: 3*v[3]-2*v[2]
        for k, gain, stay, new, prev in (
            ("joint", f[4], h[4], r[4], r[3]),
            ("early", f[3], h[3], r[3], r[2]),
            ("trend", line(f), line(h), line(r), r[3])):
            if r[1] < h[0]-eps and gain > eps and new > max(h[0], stay, prev)+eps:
                events[k].add(i)
    return events


def check(folder):
    def load(name):
        with gzip.open(folder/(name + ".json.gz")) as f:
            return json.load(f)

    a, p = load("paths"), load("forecast")["living"]
    grades = json.loads((folder/"results.json").read_text())
    worlds = a["worlds"]
    actual = tally(worlds, np.asarray(a["states"])[:, :, [0,2,12,24,48], :])
    forecast = tally(worlds, np.asarray(p["states"]))
    yes, early = actual["joint"], actual["early"]
    ids = lambda s: sorted((worlds[i]["pair"], worlds[i]["speed"]) for i in s)
    print("48", ids(yes), "24", ids(early), "new at 48", ids(yes-early), "lost", ids(early-yes))
    pairs = {}
    for i, w in enumerate(worlds):
        pairs.setdefault(w["pair"], set()).add(i)
    split = [s for s in pairs.values() if len(s & yes)==1]
    for k, pos in forecast.items():
        record = grades["joint_forecasts"]["living" if k == "joint" else k]
        counts = [len(pos&yes), len(pos-yes), len(yes-pos),
                  sum((s&pos)==(s&yes) for s in split), len(split)]
        if (counts != [record[t] for t in ("hit", "false", "missed", "both", "opposite")]
                or pos != set(np.flatnonzero(p["choice"][k]))):
            raise ValueError(k)
        print(k, "TP FP FN both split", counts, "false", ids(pos-yes), "missed", ids(yes-pos))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
