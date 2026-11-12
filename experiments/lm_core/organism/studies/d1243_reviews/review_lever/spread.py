"""Passive: the as-built spreads that set the confirmation's tolerances, and two small tests on the early floor.
Reads saved law.json files only."""
import json
import math
import numpy as np

D = "/Users/parzival/workspace/foundation-runs/d1233/runs"
R = "/Users/parzival/workspace/foundation-runs/d1215"


def law(path):
    return {int(c["P"]): c for c in json.load(open(path))["checkpoints"]}


def acc(path, P):
    return float(law(path)[P]["eval"]["target"])


def pooled_sd(groups):
    ss, dof = 0.0, 0
    for g in groups:
        x = np.asarray(g, float)
        if len(x) > 1:
            ss += ((x - x.mean()) ** 2).sum()
            dof += len(x) - 1
    return math.sqrt(ss / dof), dof


print("== 32 back: within-seed sd (as built 5 a seed: L32 t0-2, HZ32 t3, t4) and lever (3 a seed)")
for P in (24, 48, 96, 160, 256):
    ab = [[acc(f"{R}/runs_ks/L32_{s}_t{t}.json.law.json", P) for t in (0, 1, 2)]
          + [acc(f"{R}/runs_ks/HZ32_{s}_t3.json.law.json", P), acc(f"{D}/HZ32_{s}_t4.json.law.json", P)] for s in (105, 106)]
    lv = [[acc(f"{D}/KL32_{s}_t{t}.json.law.json", P) for t in (3, 4, 5)] for s in (105, 106)]
    sa, da = pooled_sd(ab)
    sl, dl = pooled_sd(lv)
    sp, dp = pooled_sd(ab + lv)
    seedgap = abs(np.mean(ab[0]) - np.mean(ab[1]))
    print(f"P{P}: as built sd {sa:.4f} (dof {da}), lever sd {sl:.4f} (dof {dl}), both {sp:.4f}; seed means as built "
          f"{np.mean(ab[0]):.3f} / {np.mean(ab[1]):.3f} (gap {seedgap:.3f}); lever {np.mean(lv[0]):.3f} / {np.mean(lv[1]):.3f}")
    # paired-by-seed design on n fresh seeds, 1 run per arm per seed: sd of a seed's difference ~ sqrt(2) * path sd
    for n in (4, 6, 8):
        se = math.sqrt(2) * sp / math.sqrt(n)
        print(f"     n = {n} fresh seeds x 1 path x 2 arms: se of mean paired difference {se:.4f}")
print("\n== 32 back at 384/512 (as built HZ32 t3/t4 and lever)")
for P in (384, 512):
    ab = [[acc(f"{R}/runs_ks/HZ32_{s}_t3.json.law.json", P), acc(f"{D}/HZ32_{s}_t4.json.law.json", P)] for s in (105, 106)]
    lv = [[acc(f"{D}/KL32_{s}_t{t}.json.law.json", P) for t in (3, 4, 5)] for s in (105, 106)]
    print(P, "as built", ab, "lever", lv)
print("\n== 32 back: the four same-seed same-path pairs (lever minus as built)")
for s in (105, 106):
    for t in (3, 4):
        a = f"{D}/HZ32_{s}_t4.json.law.json" if t == 4 else f"{R}/runs_ks/HZ32_{s}_t3.json.law.json"
        b = f"{D}/KL32_{s}_t{t}.json.law.json"
        print(f"   {s} t{t}: " + " ".join(f"{P}:{acc(b, P) - acc(a, P):+.3f}" for P in (24, 48, 96, 160, 256, 384, 512)))
print("\n== 64 back (C64d: 105/106 x paths 0-2; C64f: 1301-1308 path 0), accuracy")
for P in (48, 96, 120):
    d = [[acc(f"{R}/runs64_ks/C64d_{s}_t{t}.json.law.json", P) for t in (0, 1, 2)] for s in (105, 106)]
    f = [acc(f"{R}/runs64_ks/C64f_{s}.json.law.json", P) for s in range(1301, 1309)]
    sd, _ = pooled_sd(d)
    print(f"P{P}: C64d {np.round(d, 3).tolist()} within-seed sd {sd:.4f}; C64f mean {np.mean(f):.3f} sd {np.std(f, ddof=1):.4f}"
          f" min {min(f):.3f}")
    print(f"     6 lever (3 paths x 2 dev seeds) vs C64d 6: se {sd * math.sqrt(1 / 6 + 1 / 6):.4f};"
          f" 8 lever on 1301-1308 paired by seed vs C64f: se ~ {math.sqrt(2) * sd / math.sqrt(8):.4f} (if path sd is the residual)")
print("\n== 16 back (L16, 105/106 x paths 0-2)")
for P in (24, 48, 96, 160, 256):
    d = [[acc(f"{R}/runs_ks/L16_{s}_t{t}.json.law.json", P) for t in (0, 1, 2)] for s in (105, 106)]
    sd, _ = pooled_sd(d)
    print(f"P{P}: {np.round(d, 3).tolist()} within-seed sd {sd:.4f}")
print("\n== early floor: main-path accept-nothing counts (no_accept - recruit_none), Poisson comparison by stretch")
LEVER = [f"{D}/KL32_{s}_t{t}.json.law.json" for s in (105, 106) for t in (3, 4, 5)]
ASB = ([f"{D}/HZ32_{s}_t4.json.law.json" for s in (105, 106)] + [f"{R}/runs_ks/HZ32_{s}_t3.json.law.json" for s in (105, 106)]
       + [f"{R}/runs_ks/L32_{s}_t{t}.json.law.json" for s in (105, 106) for t in (0, 1, 2)])


def main_counts(path, marks=(24, 48, 96)):
    L = law(path)
    out, prev = [], (0, 0)
    for P in marks:
        st = L[P]["stats"]
        na, rn = st["no_accept"], st.get("recruit_none", 0)
        out.append(((na - prev[0]) - (rn - prev[1]), rn - prev[1]))
        prev = (na, rn)
    return out


def pois_two_sided(x1, n1, x2, n2):
    """conditional binomial test: x1 ~ Bin(x1 + x2, n1 / (n1 + n2))."""
    N, p = x1 + x2, n1 / (n1 + n2)
    from math import comb
    pr = [comb(N, k) * p ** k * (1 - p) ** (N - k) for k in range(N + 1)]
    obs = pr[x1]
    return min(1.0, sum(q for q in pr if q <= obs + 1e-15))


for i, P in enumerate((24, 48, 96)):
    lm = [main_counts(f)[i] for f in LEVER]
    am = [main_counts(f)[i] for f in ASB]
    xl, xa = sum(m for m, _ in lm), sum(m for m, _ in am)
    rl, ra = sum(r for _, r in lm), sum(r for _, r in am)
    print(f"stretch to {P}: main path lever {xl} over 6 runs ({xl / 6:.2f} a run), as built {xa} over 10 ({xa / 10:.2f});"
          f" p = {pois_two_sided(xl, 6, xa, 10):.4f}; recruit path lever {rl} ({rl / 6:.2f}), as built {ra} ({ra / 10:.2f});"
          f" recruit share of all: lever {rl / max(rl + xl, 1):.2f}, as built {ra / max(ra + xa, 1):.2f}")
