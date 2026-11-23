"""Post hoc (after the one read of 11.354): arm means of the counters the reader printed, and of the training blocks.
usage: arm_means.py read_1354.txt   (reads the reader's own output; opens no run file)"""
import re, sys
from collections import defaultdict
txt = open(sys.argv[1]).read().splitlines()
life = {}
pat = re.compile(r"^\s+(\w+107_t\d): (\d+) \(([\d.]+)\); (valid|NOT VALID) \(homes (\d+), nulls ([\d.]+)\); training ([\d.]+); searches (\d+); exemptions (\d+); none lit (\d+), more than one (\d+), another (\d+) \(of (\d+)\); moved (\d+) \((\d+), (\d+), (\d+)\); row writes (\d+); splits (\d+); gate (\d+); nothing accepted (\d+); idle (\d+); held (\d+); cut (\d+); ([\d.]+) h")
keys = "right frac valid homes nulls training searches exemptions none multi other outcomes moved m_none m_multi m_other rowwrites splits gate noaccept idle held cut hours".split()
for l in txt:
    m = pat.match(l)
    if m:
        g = m.groups(); d = {}
        for k, v in zip(keys, g[1:]):
            d[k] = v if k == "valid" else float(v)
        life[g[0]] = d
arm = lambda n: re.match(r"([A-Z]+)107", n).group(1)
arms = defaultdict(list)
for n, d in life.items(): arms[arm(n)].append((n, d))
print("lives parsed:", len(life))
for a in ("B", "F", "FK", "PK"):
    L = arms[a]
    print(f"{a}: {len(L)} lives")
    for k in ("right", "homes", "training", "searches", "exemptions", "none", "multi", "other", "moved", "m_none", "m_multi", "m_other", "rowwrites", "noaccept", "idle", "held", "hours"):
        v = [d[k] for _, d in L]
        print(f"   {k:11s} mean {sum(v)/len(v):9.3f}  min {min(v):g}  max {max(v):g}")
    v = [d["moved"] / d["outcomes"] for _, d in L]
    if min(v) > 0:
        print(f"   moved share of outcomes read: {min(v):.5f} to {max(v):.5f}  (one in {1/max(v):.0f} to one in {1/min(v):.0f})")
# blocks
blk = {}
on = False
for l in txt:
    if l.startswith("training targets right by blocks"): on = True; continue
    if l.startswith("counters after"): on = False
    if on:
        m = re.match(r"^\s+(\w+107_t\d) \((\w+)\): (.*)$", l)
        if m: blk[m.group(1)] = [float(x) for x in m.group(3).split()]
print("training blocks, arm means (16 blocks of 256 sequences):")
for a in ("B", "F", "FK", "PK"):
    rows = [blk[n] for n, _ in arms[a]]
    print(f"   {a:2s}: " + " ".join(f"{sum(c)/len(c):.3f}" for c in zip(*rows)))
    print(f"   {a:2s} lowest: " + " ".join(f"{min(c):.2f}" for c in zip(*rows)))
# first block at which a life reaches 0.95
for n in sorted(blk):
    b = blk[n]; first = next((i + 1 for i, x in enumerate(b) if x >= 0.95), None)
    print(f"   {n}: first block at 0.95 or more: {first}")
tot = {a: sum(d["right"] for _, d in arms[a]) for a in arms}
for a in ("B", "F", "FK", "PK"):
    n = len(arms[a]); print(f"{a}: {int(tot[a])} of {384*n} = {tot[a]/(384*n):.5f}")
print(f"FK-B {tot['FK']/(384*6)-tot['B']/(384*5):+.5f}  PK-B {tot['PK']/(384*6)-tot['B']/(384*5):+.5f}  FK-PK {tot['FK']/(384*6)-tot['PK']/(384*6):+.5f}")
