"""11.269 T-C1: two K-world probe runs are the same run, bit for bit (static; no dynamics).
For each pair of path prefixes (REF NEW, without ".json"): every array of the trace files is equal, the trained
organisms' couplings and in-use flags are equal, and the result files agree on everything but clock times.
usage: same_k.py ORGANISM_PARENT REF_A NEW_A [REF_B NEW_B ...]   last line: T-C1 HOLDS or T-C1 FAILS"""
import json
import pickle
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
SKIP = ("seconds",)          # clock time: the one key that may differ


def same(ref, new):
    bad = []
    a, b = np.load(ref + ".json.trace.npz", allow_pickle=True), np.load(new + ".json.trace.npz", allow_pickle=True)
    if sorted(a.files) != sorted(b.files):
        bad.append(f"trace arrays {sorted(a.files)} against {sorted(b.files)}")
    else:
        bad += [f"trace array {k}" for k in a.files if not np.array_equal(a[k], b[k])]
    with open(ref + ".final.pkl", "rb") as f:
        oa = pickle.load(f)
    with open(new + ".final.pkl", "rb") as f:
        ob = pickle.load(f)
    if not np.array_equal(oa.body.C, ob.body.C):
        bad.append("organism C: DIFFERENT")
    if not np.array_equal(oa.filing.in_use, ob.filing.in_use):
        bad.append("slots in use")
    ja, jb = json.load(open(ref + ".json")), json.load(open(new + ".json"))
    bad += [f"result key {k}" for k in sorted(set(ja) | set(jb)) if k not in SKIP and ja.get(k) != jb.get(k)]
    return bad


ok = True
pairs = sys.argv[2:]
for ref_, new_ in zip(pairs[0::2], pairs[1::2]):
    wrong = same(ref_, new_)
    print(f"{new_.split('/')[-1]} against {ref_}: " + ("identical" if not wrong else "; ".join(wrong)))
    ok &= not wrong
print("T-C1 HOLDS" if ok and pairs else "T-C1 FAILS")
