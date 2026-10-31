"""11.159: XPB's guard results beside X1's d376 values, with the preregistered keep/extend lines (history world)."""
import json
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
X1 = {6: [0.880, 0.919, 0.862, 0.891], 8: [0.714, 0.464, 0.435, 0.482],
      2: [0.958, 0.984, 0.992, 0.969], 4: [0.961, 0.943, 0.924, 0.901]}
SEEDS = [105, 106, 107, 108]
keep_ok, rows = True, {}
for d in (6, 8, 2, 4):
    vals = []
    for s, x in zip(SEEDS, X1[d]):
        fn = os.path.join(OUT, f"XPB_H{d}_{s}.json")
        if not os.path.exists(fn):
            vals.append(None)
            continue
        r = json.load(open(fn))
        t, sh, fr = r["eval"]["target"], r["shuffled"]["target"], r["frozen"]["target"]
        vals.append((t, x, sh, fr, r["eval"].get("context"), r["eval"].get("filler")))
    rows[d] = vals
    done = [v for v in vals if v is not None]
    line = " | ".join(f"{s} {v[0]:.3f} (X1 {v[1]:.3f}; nulls {v[2]:.2f}/{v[3]:.2f})" if v else f"{s} -" for s, v in zip(SEEDS, vals))
    print(f"DEPTH {d}: {line}")
    if done:
        print(f"   mean XPB {sum(v[0] for v in done) / len(done):.3f} vs X1 {sum(v[1] for v in done) / len(done):.3f} over {len(done)}"
              f"; >= 0.85 on {sum(v[0] >= 0.85 for v in done)}/{len(done)}; worst drop vs X1 {max(v[1] - v[0] for v in done):+.3f}")
        if d in (2, 4, 6) and any(v[1] - v[0] > 0.05 for v in done):
            keep_ok = False
complete = all(v is not None for d in rows for v in rows[d])
print("KEEP (DEPTH 2, 4, 6 within 0.05 of X1 on every seed):", keep_ok, "(complete)" if complete else "(so far)")
if all(v is not None for v in rows.get(6, [])) and all(v is not None for v in rows.get(8, [])):
    ext = sum(v[0] >= 0.85 for v in rows[6]) == 4 and sum(v[0] >= 0.85 for v in rows[8]) >= 3
    print("EXTEND (DEPTH 6 >= 0.85 on 4/4 and DEPTH 8 on >= 3/4):", ext)
