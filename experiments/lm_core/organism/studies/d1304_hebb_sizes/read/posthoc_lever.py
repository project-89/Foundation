"""11.306, POST HOC (written after the judge's output and the prepared reading were read; no line).
usage: posthoc_lever.py POSTHOC_SIZES.txt
From the prepared reading's rows: for every run that is not whole, the weak share the held total would leave if
every strong bond stood at the interior coupling and every weak bond at zero, 1 - (K / K_interior)^2, beside the
measured share (|K| below half the budget's coupling); the body's temperature as a fraction of its own edge, by
shape; and the mean stiffness / T beside the fixed twin's where a twin was run."""
import sys, collections
K = 1.5
rows = []
for ln in open(sys.argv[1]):
    p = ln.split()
    if len(p) < 21 or p[3] != '|' or p[0] == 'cell' or '_static' in p[0]:
        continue
    try:
        r = dict(cell=p[0], f=float(p[1]), seed=int(p[2]), first=p[4], end=float(p[9]), yx=float(p[11]), yy=float(p[12]),
                 twin=None if p[13] == '-' else float(p[13]), aw=float(p[15]), fr=float(p[16]), cl=float(p[17]),
                 wraps=p[18], shape=p[19], kin=float(p[20]), own=float(p[21]))
    except ValueError:
        continue
    rows.append(r)
print(f"{len(rows)} learning runs read; not whole (by |K|): {sum(r['shape'] != 'whole' for r in rows)}")
g = collections.defaultdict(list)
for r in rows:
    if r['shape'] != 'whole':
        g[(r['cell'], r['f'])].append(r)
print("cell               frac  n shape   weak(|K|)  lever   diff | own edge (min..max) | k_b/T  | Y/T mean  twin")
for (c, f), rs in sorted(g.items()):
    aw = sum(r['aw'] for r in rs) / len(rs)
    lv = sum(1 - (K / r['kin']) ** 2 for r in rs) / len(rs)
    own = [r['own'] for r in rs]
    kbT = sum(r['kin'] for r in rs) / len(rs) / (f * 1.3702259656182028)
    y = sum((r['yx'] + r['yy']) / 2 for r in rs) / len(rs)
    tw = rs[0]['twin']
    sh = '/'.join(sorted(set(r['shape'] for r in rs)))
    print(f"{c:18s} {f:4.2f} {len(rs):2d} {sh:11s} {aw:6.3f} {lv:6.3f} {aw - lv:+6.3f} | {min(own):5.3f}..{max(own):5.3f}      | {kbT:5.3f}  | {y:6.3f}  {'-' if tw is None else format(tw, '6.3f')}")
for sh in ('band', 'holes'):
    o = sorted(r['own'] for r in rows if r['shape'] == sh)
    if o:
        print(f"{sh}: {len(o)} runs, body at {o[0]:.3f} to {o[-1]:.3f} of its own edge, median {o[len(o) // 2]:.3f}")
ab = [r for r in rows if r['shape'] != 'whole' and r['twin'] is not None and not r['cell'].startswith('L24_cool')]
hi = sum((r['yx'] + r['yy']) / 2 > r['twin'] for r in ab)
print(f"ordered or random start, not whole, with a twin: {len(ab)} runs; mean of the two stiffnesses above the twin's in {hi}")
for f in (1.04, 1.08, 1.12):
    for L in ('L16', 'L24', 'L32', 'L48', 'L64'):
        s = [r for r in ab if r['f'] == f and r['cell'].split('_')[0] == L]
        if s:
            print(f"  {L} {f:4.2f}: {sum((r['yx'] + r['yy']) / 2 > r['twin'] for r in s)} of {len(s)} above the twin ({s[0]['twin']:.3f}); mean {sum((r['yx'] + r['yy']) / 2 for r in s) / len(s):.3f}")
