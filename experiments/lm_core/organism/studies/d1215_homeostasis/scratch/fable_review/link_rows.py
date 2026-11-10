"""Dump judge_1214.py's own link rows for the soft ladder (the judge's links(), unchanged), so the failing link
lines can be read cell by cell. Development, no line. Single thread.
usage: python3 link_rows.py JUDGE_DIR RUNS_DIR OUT_JSON"""
import glob
import json
import math
import os
import sys

import numpy as np


def main(argv):
    judge_dir, runs_dir, out = argv
    sys.path.insert(0, judge_dir)
    import judge_1214 as J
    rng = np.random.default_rng(1214)                    # the judge's own seed and file order
    rows = []
    for f in sorted(g for g in glob.glob(os.path.join(runs_dir, "L*_*_t*.json")) if not g.endswith(".law.json")):
        if not (os.path.exists(f + ".law.json") and os.path.exists(f + ".trace.npz")):
            continue
        D, s, t = J.unit_of(f)
        law = json.load(open(f + ".law.json"))
        lk = {r["P"]: r for r in J.links(f, rng)}
        for ck in law["checkpoints"]:
            P = int(ck["P"])
            ok, _ = J.valid(ck)
            if ok and P in lk and math.isfinite(lk[P]["u"]):
                r = dict(D=D, s=s, t=t, acc=ck["eval"]["target"], in_use=ck["in_use"], **lk[P])
                r["q_bins"] = {str(k): v for k, v in r["q_bins"].items()}
                rows.append({k: (float(v) if isinstance(v, (np.floating, np.integer)) else v) for k, v in r.items()})
        print(os.path.basename(f), len(rows), flush=True)
    json.dump(rows, open(out, "w"))


if __name__ == "__main__":
    main(sys.argv[1:])
