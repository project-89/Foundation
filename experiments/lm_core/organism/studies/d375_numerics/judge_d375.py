"""d375 (DESIGN 11.145): the numerics options' validation, judged as committed before the runs.
usage: python3 judge_d375.py RESULTS_DIR
F1, the trap: fx_base768_d6_107 and fx_sr84_d6_105 each with at least 2 distinct homes, contexts and fillers >= 0.95.
F2, healthy runs: DEPTH 2 and 4 at 1x, seeds 105-108: contexts and fillers >= 0.95 on every run, and per depth the mean
    over seeds of |target - d369's stored target| <= 0.06.
F3, reported: DEPTH 6 at 1x against d369. Also: seconds against the stored runs."""
import json
import os
import sys

R = sys.argv[1]
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d369_history", "results")
SEEDS = (105, 106, 107, 108)


def load(path):
    return json.load(open(path)) if os.path.exists(path) else None


def homes(r):
    return len({h for v in r["registers"].values() for h in v})


def easy_ok(r):
    ev = r["eval"]
    return ev["context"] >= 0.95 and ev.get("filler", 1.0) >= 0.95


print("F1, the trap:")
f1 = True
for tag in ("fx_base768_d6_107", "fx_sr84_d6_105"):
    r = load(os.path.join(R, f"k_{tag}.json"))
    if r is None:
        print(f"  {tag}: not run"); f1 = False; continue
    ok = homes(r) >= 2 and easy_ok(r)
    f1 &= ok
    ev = r["eval"]
    print(f"  {tag}: homes {homes(r)}, contexts {ev['context']:.3f}, fillers {ev.get('filler', float('nan')):.3f}, "
          f"targets {ev['target']:.3f} -> {'holds' if ok else 'FAILS'}")
print("F1", "HOLDS" if f1 else "FAILS")

f2 = True
for depth in (2, 4, 6):
    diffs, rows = [], []
    for s in SEEDS:
        r, h = load(os.path.join(R, f"k_fx_d{depth}_{s}.json")), load(os.path.join(H, f"H_d{depth}_{s}.json"))
        if r is None or h is None:
            rows.append(f"    seed {s}: not run"); continue
        d = abs(r["eval"]["target"] - h["eval"]["target"])
        diffs.append(d)
        ok = easy_ok(r)
        if depth in (2, 4):
            f2 &= ok
        rows.append(f"    seed {s}: target {r['eval']['target']:.3f} (d369 {h['eval']['target']:.3f}, |d| {d:.3f}); contexts "
                    f"{r['eval']['context']:.3f} fillers {r['eval'].get('filler', float('nan')):.3f}; "
                    f"seconds {r['seconds']:.0f} (d369 {h['seconds']:.0f})")
    mean = sum(diffs) / len(diffs) if diffs else float("nan")
    head = "F2" if depth in (2, 4) else "F3 (reported)"
    if depth in (2, 4):
        f2 &= len(diffs) == 4 and mean <= 0.06
    print(f"{head}, DEPTH {depth}: mean |target - d369| {mean:.3f} over {len(diffs)} seeds")
    print("\n".join(rows))
print("F2", "HOLDS" if f2 else "FAILS")
