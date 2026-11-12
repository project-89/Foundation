"""Worker scratch (read-only on saved files). Per-run implied half-way shift, variance components, refits with 64 back."""
import glob, json, math, os, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1215_homeostasis/scratch/fable_review")
import refit as R
RUNS = "/Users/parzival/workspace/foundation-runs"

def load_any(pattern, tag):
    rows = []
    for f in sorted(glob.glob(pattern)):
        L = json.load(open(f))
        name = os.path.basename(f).replace(".json.law.json", "")
        for ck in L["checkpoints"]:
            rows.append(dict(name=name, grp=tag, D=L["depth"], s=L["seed"], t=L.get("noise_tag"), P=int(ck["P"]),
                             acc=ck["eval"]["target"], in_use=ck["in_use"], ok=R.valid(ck)))
    return rows

lad = load_any(f"{RUNS}/d1215/runs_ks/L*_t*.json.law.json", "ladder")
hz3 = load_any(f"{RUNS}/d1215/runs_ks/HZ32_*_t3.json.law.json", "HZ_ab")
c64 = load_any(f"{RUNS}/d1215/runs64_ks/C64*.json.law.json", "C64")
kl = load_any(f"{RUNS}/d1233/runs/KL32_*.json.law.json", "lever")
hz4 = load_any(f"{RUNS}/d1233/runs/HZ32_*_t4.json.law.json", "HZ_ab")
for r in c64: r["grp"] = "C64d" if r["name"].startswith("C64d") else "C64f"
allr = lad + hz3 + c64 + kl + hz4
print("invalid checkpoints:", [(r["name"], r["P"]) for r in allr if not r["ok"]])

cells = R.cells_of([r for r in lad if r["ok"]])
p, chi2, dof = R.fit(cells)
A, k, c, b = p
print(f"ladder power fit: A {A:.3f} k {k:.2f} c {c:.3f} beta {b:.3f} chi2/dof {chi2/dof:.2f}")

def sh(acc, P, A=A, k=k):
    if acc <= 0.26 or acc >= A - 0.005: return None
    return math.log2(P) + (1.0 / k) * math.log2((A - 0.25) / (acc - 0.25) - 1.0)

# cell means by group/depth/seed/P
print("\nCELL MEANS (accuracy) by group, depth, P")
g = defaultdict(list)
for r in allr:
    g[(r["grp"], r["D"], r["P"])].append(r["acc"])
for key in sorted(g):
    v = g[key]
    print(f"  {key[0]:6s} D{key[1]:3d} P{key[2]:4d} n{len(v):2d} mean {np.mean(v):.3f} sd {np.std(v, ddof=1) if len(v)>1 else 0:.3f}")

print("\nIMPLIED SHIFT (log2 P50 under the ladder's A, k) from the CELL MEAN; power-form prediction c+beta*log2(D/16)")
for key in sorted(g):
    grp, D, P = key
    if P > 120: continue
    m = np.mean(g[key]); s = sh(m, P)
    pred = c + b * math.log2(D / 16)
    print(f"  {grp:6s} D{D:3d} P{P:4d} mean {m:.3f} shift {s if s is None else round(s,3)} power-pred {pred:.3f}")

print("\nPER-RUN SHIFT at steep checkpoints (P 48, 96; and 120 for C64), mean over checkpoints with 0.30<acc<0.97")
perrun = defaultdict(list)
for r in allr:
    if r["P"] in (48, 96, 120) and 0.30 < r["acc"] < 0.97:
        perrun[(r["grp"], r["D"], r["s"], r["t"], r["name"])].append(sh(r["acc"], r["P"]))
pr = {kk: np.mean([x for x in v if x is not None]) for kk, v in perrun.items()}
for kk in sorted(pr): print(f"  {kk[4]:14s} {kk[0]:6s} D{kk[1]} seed {kk[2]} shift {pr[kk]:.3f}")

def comp(sel, label):
    # variance components: within seed (paths) vs between seed
    byseed = defaultdict(list)
    for kk, v in pr.items():
        if sel(kk): byseed[kk[2]].append(v)
    within = [np.var(v, ddof=1) for v in byseed.values() if len(v) > 1]
    means = [np.mean(v) for v in byseed.values()]
    print(f"  {label}: seeds {len(byseed)}, runs {sum(len(v) for v in byseed.values())}; seed means {[round(x,3) for x in means]}; "
          f"within-seed sd {math.sqrt(np.mean(within)) if within else float('nan'):.3f}; sd of seed means {np.std(means, ddof=1) if len(means)>1 else float('nan'):.3f}")
print("\nVARIANCE OF THE PER-RUN SHIFT")
for D in (16, 24, 32):
    comp(lambda kk, D=D: kk[0] == "ladder" and kk[1] == D, f"ladder D{D}")
comp(lambda kk: kk[0] == "C64d", "C64d")
comp(lambda kk: kk[0] == "C64f", "C64f (one path per seed)")
comp(lambda kk: kk[0] == "lever", "lever KL32")
comp(lambda kk: kk[0] == "HZ_ab", "as-built HZ32 t3,t4")
comp(lambda kk: kk[0] in ("ladder", "HZ_ab") and kk[1] == 32, "as-built D32 all (L32 t0-2 + HZ t3-4)")

# depth effect 32 -> 64 on the same seeds (dev): per seed
print("\nSAME-SEED DEPTH STEP 32 -> 64 (as-built D32 = ladder + HZ t3/t4; C64d)")
for s in (105, 106):
    d32 = [v for kk, v in pr.items() if kk[2] == s and kk[1] == 32 and kk[0] in ("ladder", "HZ_ab")]
    d64 = [v for kk, v in pr.items() if kk[2] == s and kk[0] == "C64d"]
    d16 = [v for kk, v in pr.items() if kk[2] == s and kk[1] == 16 and kk[0] == "ladder"]
    d24 = [v for kk, v in pr.items() if kk[2] == s and kk[1] == 24 and kk[0] == "ladder"]
    print(f"  seed {s}: shift D16 {np.mean(d16):.3f} (n{len(d16)}), D24 {np.mean(d24):.3f}, D32 {np.mean(d32):.3f} (n{len(d32)}), D64 {np.mean(d64):.3f} (n{len(d64)}); "
          f"local exponent 16->32 {np.mean(d32)-np.mean(d16):.3f}, 32->64 {np.mean(d64)-np.mean(d32):.3f}")

# refit power/log/linear on dev seeds incl. C64d (post hoc description)
print("\nPOST HOC REFITS on ladder + C64d (dev seeds 105/106, depths 16-64)")
rows2 = [dict(D=r["D"], s=r["s"], t=r["t"], P=r["P"], acc=r["acc"], in_use=r["in_use"]) for r in lad + c64 if r["ok"] and (r["grp"] in ("ladder", "C64d"))]
cells2 = R.cells_of(rows2)
for form in ("power", "log", "linear"):
    pf, ch, df = R.fit(cells2, form)
    print(f"  {form:6s}: chi2 {ch:.2f} on {df} dof; A {pf[0]:.3f} k {pf[1]:.2f} c {pf[2]:.3f} b {pf[3]:.3f}; P*(0.80) at 16/32/48/64/96: " +
          "/".join(f"{R.pstar(form, pf, D):.0f}" for D in (16, 32, 48, 64, 96)))
# saturating: shift = c + b*(1 - (16/D)^1)... a two-parameter form: c + b*log2(min(D, Dsat)/16) is 3-param; try fixed Dsat=32
from scipy.optimize import least_squares
keys = sorted(kk for kk, v in cells2.items() if len(v) >= 2)
y = np.array([np.mean(cells2[kk]) for kk in keys]); w = np.array([len(cells2[kk]) / max(np.var(cells2[kk], ddof=1), 0.03**2) for kk in keys])
Ds = np.array([kk[0] for kk in keys], float); Ps = np.array([kk[1] for kk in keys], float)
def msat(q, D, P):
    A_, k_, c_, b_ = q
    s = c_ + b_ * (1 - 16.0 / D)
    return 0.25 + (A_ - 0.25) / (1 + 2.0 ** (-k_ * (np.log2(P) - s)))
res = least_squares(lambda q: np.sqrt(w) * (msat(q, Ds, Ps) - y), [0.95, 3, 5.5, 1.0], bounds=([0.3, 0.2, 2, -3], [1, 20, 12, 8]))
ch = float(np.sum(w * (msat(res.x, Ds, Ps) - y) ** 2))
print(f"  sat(1-16/D): chi2 {ch:.2f} on {len(keys)-4} dof; params {np.round(res.x,3)}")
# the fresh seeds against each refit at 64 (P48/96/120)
f64 = {P: np.mean(g[("C64f", 64, P)]) for P in (48, 96, 120)}
print("  C64f cell means P48/96/120:", {P: round(v, 3) for P, v in f64.items()})
for form in ("power", "log", "linear"):
    pf, ch, df = R.fit(cells2, form)
    print(f"   {form} at 64 back P48/96/120: " + "/".join(f"{float(R.model(form, pf, 64.0, float(P))):.3f}" for P in (48, 96, 120)))
