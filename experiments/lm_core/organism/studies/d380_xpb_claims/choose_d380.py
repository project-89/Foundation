"""d380 (DESIGN 11.163): choose whether the fresh-seed claims run goes, and with which arm, from 11.159's guard screen
by the lines preregistered in 11.159 and 11.159 (b), before any fresh-seed result exists. Writes decision_d380.json.

KEEP (11.159): XPB within 0.05 of X1's d376 value on every development seed at DEPTH 2, 4 and 6 (history world, full
training); the K = 32 and K = 8 worlds pass d376's G2 lines (targets >= 0.85 on 3 of 4; nulls <= 0.40; context cues
>= 0.95; K = 32 also no collapse and at most 16 memories per target).
GATE (11.159 (b)): XPBC (XPB + recency_break "clip") passes R1-R5 on 4 of 4 (as X1 in d376) -> the arm is XPBC;
otherwise the run waits.
EXTENDS (11.159): DEPTH 6 >= 0.85 on 4 of 4 and DEPTH 8 on at least 3 of 4 -> DEPTH 8 is claimed (H4).
usage: python3 choose_d380.py GUARD_DIR  (the scratchpad's p1159, holding XPB_*.json, gate_score.txt, gate_clip_score.txt)"""
import json
import os
import re
import sys

G = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
X1 = {2: [0.958, 0.984, 0.992, 0.969], 4: [0.961, 0.943, 0.924, 0.901], 6: [0.880, 0.919, 0.862, 0.891],
      8: [0.714, 0.464, 0.435, 0.482]}
SEEDS = [105, 106, 107, 108]
reasons, go = [], True


def load(name):
    p = os.path.join(G, name)
    return json.load(open(p)) if os.path.exists(p) else None


h = {}
for d in (2, 4, 6, 8):
    h[d] = [load(f"XPB_H{d}_{s}.json") for s in SEEDS]
    if any(r is None for r in h[d]):
        go = False
        reasons.append(f"DEPTH {d}: missing runs")
keep_hist = all(r is not None and r["eval"]["target"] >= x - 0.05 for d in (2, 4, 6) for r, x in zip(h[d], X1[d]))
reasons.append(f"KEEP history (DEPTH 2, 4, 6 within 0.05 of X1 on every seed): {keep_hist}")


def kworld(K):
    rs = [load(f"XPB_K{K}_{s}.json") for s in SEEDS]
    if any(r is None for r in rs):
        return False, "missing runs"
    t = [r["eval"]["target"] for r in rs]
    nul = [max(r["shuffled"]["target"], r["frozen"]["target"]) for r in rs]
    ctx = [r["eval"]["context"] for r in rs]
    mem = [max(r["memories_per_target"].values()) for r in rs]
    col = []
    for r in rs:
        c = r.get("train_curve") or []
        e = [sum(c[k * len(c) // 8:(k + 1) * len(c) // 8]) / max(1, len(c[k * len(c) // 8:(k + 1) * len(c) // 8]))
             for k in range(8)] if c else [0.0]
        col.append(e[-1] < max(e) - 0.10)
    ok = (sum(x >= 0.85 for x in t) >= 3 and max(nul) <= 0.40 and min(ctx) >= 0.95
          and (K != 32 or (not any(col) and max(mem) <= 16)))
    return ok, f"targets {[round(x, 3) for x in t]}, nulls max {max(nul):.2f}, ctx min {min(ctx):.3f}, mem max {max(mem)}"


k32, k32s = kworld(32)
k8, k8s = kworld(8)
reasons.append(f"KEEP K = 32 (d376's G2): {k32} ({k32s})")
reasons.append(f"KEEP K = 8 (d376's G2): {k8} ({k8s})")


def rungs(path, arm):
    if not os.path.exists(path):
        return None
    counts, cur = {}, None
    for line in open(path):
        m = re.match(r"^== (\S+)", line)
        if m:
            cur = m.group(1)
            continue
        m = re.search(r"(R[1-5]): (\d+)/\d+ seeds pass", line)
        if m and cur == arm:
            counts[m.group(1)] = int(m.group(2))
    return counts if len(counts) == 5 else None


xpb = rungs(os.path.join(G, "gate_score.txt"), "XPB")
xpbc = rungs(os.path.join(G, "gate_clip_score.txt"), "XPBC")
reasons.append(f"Gate XPB: {xpb}; Gate XPBC: {xpbc}")
gate_ok = xpbc is not None and all(xpbc[k] == 4 for k in ("R1", "R2", "R3", "R4", "R5"))
reasons.append(f"GATE (XPBC R1-R5 on 4 of 4): {gate_ok}")
ext = (all(r is not None for r in h[6] + h[8]) and sum(r["eval"]["target"] >= 0.85 for r in h[6]) == 4
       and sum(r["eval"]["target"] >= 0.85 for r in h[8]) >= 3)
reasons.append(f"EXTENDS (DEPTH 6 4/4 and DEPTH 8 >= 3/4 at 0.85): {ext}")
go = go and keep_hist and k32 and k8 and gate_ok
extra = json.load(open(os.path.join(HERE, "..", "d377_exact_claims", "decision_d377.json")))["extra"]
extra = dict(extra, read_pool=2.0, read_floor=3.0, read_floor_source="thermal", read_value="hard", read_pool_prior=0.5,
             write_gate="bells", recency_break="clip")
out = {"arm": "XPBC", "go": bool(go), "depth8_claimed": bool(ext), "extra": extra, "reasons": reasons,
       "source": "choose_d380.py on 11.159's guards (DESIGN 11.159, 11.159 (b), 11.163)"}
json.dump(out, open(os.path.join(HERE, "decision_d380.json"), "w"), indent=1)
print("\n".join(reasons))
print(f"-> go {go}, arm XPBC, depth8_claimed {ext}")
