"""d336's claim S1 (DESIGN 11.114): eight contexts per cue on fresh seeds. K = 8 targets >= 0.85 on at least 6 of 8
seeds; SHUFFLED and FROZEN targets <= 0.40 on every seed; context cues >= 0.95 on every seed. Judged once.
usage: python3 judge_s1.py KWORLD_DIR ARM SEEDS"""
import json
import os
import sys

d, arm, seeds = sys.argv[1], sys.argv[2], [int(s) for s in sys.argv[3].split(",")]
print("| seed | targets | SHUFFLED | FROZEN | context cues | memories for the targets | splits | slots in use |")
print("|---|---|---|---|---|---|---|---|")
t, nul, ctx = [], [], []
for s in seeds:
    r = json.load(open(os.path.join(d, f"{arm}_K8_{s}.json")))
    t.append(r["eval"]["target"])
    nul.append(max(r["shuffled"]["target"], r["frozen"]["target"]))
    ctx.append(r["eval"]["context"])
    print(f"| {s} | {r['eval']['target']:.3f} | {r['shuffled']['target']:.3f} | {r['frozen']['target']:.3f} | "
          f"{r['eval']['context']:.3f} | {sum(r['memories_per_target'].values())} | "
          f"{r['stats'].get('context_splits', 0)} | {r['in_use']} |")
n85 = sum(x >= 0.85 for x in t)
ok = n85 >= 6 and max(nul) <= 0.40 and min(ctx) >= 0.95
print(f"S1 targets >= 0.85 on {n85}/{len(seeds)} (need 6; mean {sum(t) / len(t):.3f}); nulls max {max(nul):.3f} "
      f"(line 0.40); context cues min {min(ctx):.3f} (line 0.95) -> {'PASSES' if ok else 'FAILS'}")
