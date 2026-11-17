"""11.296: the job lists of the cost arm, on the ladder, seeds, size, rate, step and length of 11.295 (read from its
pred.json, which is not changed). usage: make_jobs_cost.py NLISTS"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
pj = json.load(open(os.path.join(HERE, "..", "d1295_budget", "pred.json")))
n = int(sys.argv[1])
steps = int(round(pj["units"] / pj["dt"]))
jobs = [f"cost ordered {pj['L']} {r['T']} {pj['eta']} kb {pj['dt']} {steps} {s} C_cost_f{r['fraction']:.2f}_s{s}"
        for r in pj["rows"] for s in pj["seeds"]]
for i in range(n):
    with open(os.path.join(HERE, f"jobs_{chr(97 + i)}.txt"), "w") as fh:
        fh.write("\n".join(jobs[i::n]) + "\n")
print(len(jobs), "jobs in", n, "lists")
