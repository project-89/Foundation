"""11.339: THE STREAM TWIN'S COMPARISON, CORRECTED (passive; no dynamics is run; written and committed before it is run).
twin_stream.py's third comparison set two pacemaker reports side by side as whole records. pm_report.py writes the
path of the pickle it read into each report ("file"), and that path holds the run's name, so the third comparison
says DIFFERENT for any two runs. A reviewer found this in the code before the runs had ended.
usage: twin_stream_add.py STUDIES DIR                       (exit status 0 only if every line below comes out as asked)
It reads what the registered tool already wrote (DIR/twin_A_B.txt: comparisons 1 and 2, as printed) and compares the
pacemaker reports again with the one field "file" left out, as the wall seconds are left out of the run's JSON.
  S-C1 add, S-TWIN-PM add: comparisons 1 and 2 as the registered tool printed them, and the corrected 3, all "same"
  S-TWIN-AB: as registered (those runs have no pacemaker report; nothing is corrected)
  S-C3 add: the registered tool's comparisons 1 and 2 on B_pm against C_pm: the tool sees the inverted answer only if
            at least one of them says DIFFERENT (the third comparison could not tell, and is not used)
  S-LINK (described, no line): O_pm, the code before the change at 11.256's configuration, against the stored smoke of
            the pacemaker test's own snapshot (DIR/../d1331/smoke/S_pm, shown bit for bit 11.256's by 11.331's D-C1):
            the trained organisms' digests and the five training arrays. O_pm has a checkpoint at 3 and S_pm has none,
            so the checkpoint arrays and the law file are not compared."""
import json
import os
import sys

import numpy as np


def registered(d, a, b):
    """Comparisons 1 and 2 as the registered tool printed them: (same_run holds, run JSON same, last line)."""
    lines = open(f"{d}/twin_{a}_{b}.txt").read().strip().split("\n")
    one = [x for x in lines if x.startswith("1. same_run.py:")]
    two = [x for x in lines if x.startswith("2. the run's JSON:")]
    assert len(one) == 1 and len(two) == 1, (a, b, lines)
    return "K-C1 HOLDS" in one[0], two[0].endswith("same"), lines[-1], one[0], two[0]


def reports_same(d, a, b):
    ra, rb = (json.load(open(f"{d}/{n}.pm.json")) for n in (a, b))
    assert "file" in ra and "file" in rb
    ra.pop("file"), rb.pop("file")
    return ra == rb, sorted(k for k in set(ra) | set(rb) if ra.get(k) != rb.get(k))


def main():
    studies, d = sys.argv[1:3]
    ok = True
    for label, a, b in (("S-C1 add", "O_pm", "A_pm"), ("S-TWIN-PM add", "A_pm", "B_pm")):
        one, two, last, l1, l2 = registered(d, a, b)
        three, diff = reports_same(d, a, b)
        holds = one and two and three
        ok &= holds
        print(f"{label} ({a}, {b}): as registered \"{last}\"; {l1}; {l2}; 3 corrected (the report without \"file\"): "
              f"{'same' if three else 'DIFFERENT in ' + ', '.join(diff)}: {'HOLDS' if holds else 'FAILS'}")
    last = open(f"{d}/twin_A_ab_B_ab.txt").read().strip().split("\n")[-1]
    ok &= last == "S-TWIN HOLDS"
    print(f"S-TWIN-AB (A_ab, B_ab): as registered \"{last}\" (no report; nothing corrected)")
    one, two, last, l1, l2 = registered(d, "B_pm", "C_pm")
    sees = (not one) or (not two)
    ok &= sees
    three, diff = reports_same(d, "B_pm", "C_pm")
    print(f"S-C3 add (B_pm, C_pm): {l1}; {l2}: the tool {'SEES' if sees else 'IS BLIND TO'} the inverted answer "
          f"(the corrected third comparison, not used: {'same' if three else 'DIFFERENT in ' + ', '.join(diff)})")
    print("corrected read:", "EVERY LINE AS ASKED" if ok else "NOT EVERY LINE AS ASKED")
    # S-LINK: described, no line
    sys.path[:0] = [os.path.join(studies, "d1225_replay")]
    import replay
    ref = os.path.join(d, "..", "d1331", "smoke")
    ha = replay.digest(replay.load(d, "O_pm", studies)[4])
    hb = replay.digest(replay.load(ref, "S_pm", studies)[4])
    dig = sorted(k for k in set(ha) | set(hb) if ha.get(k) != hb.get(k))
    ta, tb = np.load(f"{d}/O_pm.json.trace.npz", allow_pickle=True), np.load(f"{ref}/S_pm.json.trace.npz", allow_pickle=True)
    arrays = ("pres", "train_tgt", "train_match", "train_roles", "train_reading")
    arr = [k for k in arrays if not np.array_equal(np.asarray(ta[k]), np.asarray(tb[k]))]
    print(f"S-LINK (described): O_pm against 11.256's smoke S_pm: organism digest "
          f"{'same' if not dig else 'DIFFERENT in ' + ', '.join(dig)} ({len(ha)} parts); training arrays "
          f"{'same' if not arr else 'DIFFERENT in ' + ', '.join(arr)} ({len(arrays)} arrays)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
