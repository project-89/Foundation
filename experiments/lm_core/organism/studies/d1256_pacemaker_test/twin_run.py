"""11.256 control P-C2: THE TWIN (passive; no dynamics is run here).
S_twin (PM64 with the noise off) and E_new (the exact arm) are the same run bit for bit.

This is d1233_keylever/same_run.py (frozen; imported and called unchanged, not copied) with two additions that are
only printing: the comparison's scope is named, and the last line is P-C2's. same_run.py compares
  - the trained organisms by replay.digest: the couplings C, the substrate's state, which slots are in use, the
    registers' presentation counts, the filing's event counts, the substrate's elapsed time, the bank's state and the
    key trace;
  - every array of NAME.json.trace.npz (the training traces and every checkpoint's readings and rows);
  - NAME.json.law.json (every checkpoint's evaluations and counts), with the timings left out.
Nothing in that list reads the pacemaker object, so its presence alone cannot make the comparison differ; this tool
exists to say so in its output (11.256: "the judge names what it left out") and to give the control its own last line.

LEFT OUT of the comparison (named in the output): the pacemaker object itself, that is its units, its phase, its
pointer, its counts (cycles, cut, floored, held), its realized lengths and its noise stream; the run's JSON (which
records the configuration, which differs by the two pacemaker keys by construction); and the organism's other
attributes that the digest does not hash (replay.digest's list above is all of it). The pacemaker's counts are
checked in P-C3 (pm_report.py, judge_1256.py), not here.

usage: twin_run.py SNAPSHOT_STUDIES RUN_DIR_TWIN NAME_TWIN RUN_DIR_EXACT NAME_EXACT   (exit status 0 only if P-C2 holds)"""
import contextlib
import importlib.util
import io
import os
import sys


def main():
    studies, da, na, db, nb = sys.argv[1:6]
    path = os.path.join(studies, "d1233_keylever", "same_run.py")
    spec = importlib.util.spec_from_file_location("same_run", path)
    same_run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(same_run)
    sys.argv = [path, studies, da, na, db, nb]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = same_run.main()
    text = buf.getvalue()
    print(text, end="")
    last = [x for x in text.splitlines() if x.strip()][-1] if text.strip() else ""
    ok = rc == 0 and last == "K-C1 HOLDS"
    print("left out of this comparison: the pacemaker object (units, phase, pointer, counts, realized lengths, noise "
          "stream); the run's JSON (the configuration, which differs by the two pacemaker keys by construction); "
          "every organism attribute replay.digest does not hash")
    print("compared: couplings, state, in-use flags, presentation counts, filing event counts, elapsed time, bank "
          "state, key trace; every trace array; every checkpoint's law file (timings left out)")
    print("P-C2", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
