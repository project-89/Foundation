"""11.338: TWO LIVES ARE THE SAME LIFE, BIT FOR BIT (passive; no dynamics is run here).
usage: twin_stream.py STUDIES DIR NAME_A NAME_B        (exit status 0 only if everything is equal)
Three comparisons of two finished runs in DIR:
  1. 11.233's same_run.py, unchanged: the trained organisms' digests (couplings, state, bells, key trace, filing
     records, counters), every array of the training trace, and the evaluations at every checkpoint;
  2. the run's own JSON, the wall seconds left out;
  3. the pacemaker's report (NAME.pm.json: cycles, cuts, floored and held windows, every window's realized mean and
     spread), which same_run.py does not read; compared when both runs have one, required when either has.
Last line: "S-TWIN HOLDS" or "S-TWIN FAILS"."""
import json
import os
import subprocess
import sys


def strip(x):
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if k not in ("seconds", "elapsed_run")}
    if isinstance(x, list):
        return [strip(v) for v in x]
    return x


def main():
    studies, d, na, nb = sys.argv[1:5]
    r = subprocess.run([sys.executable, "-B", os.path.join(studies, "d1233_keylever", "same_run.py"), studies, d, na,
                        d, nb], capture_output=True, text=True)
    lines = r.stdout.strip().split("\n")
    different = [x for x in lines if x.endswith("DIFFERENT")]
    same_run = r.returncode == 0 and lines[-1] == "K-C1 HOLDS"
    print(f"1. same_run.py: {lines[-1] if lines else 'no output'} ({len(lines) - 1} comparisons, {len(different)} different)")
    for x in different[:12]:
        print("      " + x)
    if r.returncode != 0 and not different:
        print("      " + (r.stderr.strip().split("\n")[-1] if r.stderr.strip() else "no message"))
    ja, jb = (strip(json.load(open(f"{d}/{n}.json"))) for n in (na, nb))
    run_json = ja == jb
    print(f"2. the run's JSON: {'same' if run_json else 'DIFFERENT'}")
    pa, pb = (f"{d}/{n}.pm.json" for n in (na, nb))
    if os.path.exists(pa) or os.path.exists(pb):
        pm = os.path.exists(pa) and os.path.exists(pb) and json.load(open(pa)) == json.load(open(pb))
        print(f"3. the pacemaker's report: {'same' if pm else 'DIFFERENT or missing'}")
    else:
        pm = True
        print("3. the pacemaker's report: neither run has a pacemaker")
    ok = same_run and run_json and pm
    print("S-TWIN", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
