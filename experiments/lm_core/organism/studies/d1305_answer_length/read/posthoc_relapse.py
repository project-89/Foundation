"""11.307, POST HOC (written after both judges' outputs and the prepared reading were read; no line, nothing claimed).
usage: posthoc_relapse.py READ_REVISION_A.txt READ_REVISION_B.txt
A relapse is an unrewarded practice trial after the first rewarded one. Per arm, on the development seeds, the fresh
seeds and all twelve: seeds with at least one relapse, relapses in all, mean trial of first reward, mean rewarded of
ten."""
import sys, collections
def read(p):
    out = collections.defaultdict(list)
    for ln in open(p):
        q = ln.split()
        if len(q) > 12 and q[0].startswith("FCXP0K") and q[1].isdigit():
            c = q[2]
            f = c.find("1")
            rel = c[f:].count("0") if f >= 0 else 0
            out[q[0]].append((int(q[1]), c, (f + 1) if f >= 0 else len(c) + 1, c.count("1"), rel))
    return out
A, B = read(sys.argv[1]), read(sys.argv[2])
print(f"{'arm':13s} | dev: seeds with a relapse, relapses, first, of 10 | fresh: the same | all twelve: seeds with a relapse, relapses")
for a in ("FCXP0KSE", "FCXP0KSE_C0", "FCXP0KOE", "FCXP0KOE_C0", "FCXP0KOEW", "FCXP0KOEW_C0"):
    def s(rows):
        n = len(rows)
        return f"{sum(r[4] > 0 for r in rows)} of {n}, {sum(r[4] for r in rows):2d}, {sum(r[2] for r in rows) / n:4.2f}, {sum(r[3] for r in rows) / n:4.2f}"
    allr = A[a] + B[a]
    print(f"{a:13s} | {s(A[a])} | {s(B[a])} | {sum(r[4] > 0 for r in allr)} of {len(allr)}, {sum(r[4] for r in allr)}")
