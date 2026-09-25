#!/usr/bin/env python3
"""ADVERSARIAL REVIEW of results/analysis/rules.md -- independent recomputation (POST-HOC, read-only).

Does NOT import rules_analysis.py or negloop. Reads frozen npz/json directly with its own code.
Writes only results/analysis/review/review_recompute.json.
Adds: seed-level paired t (df=2) with exact two-sided p, a two-way (seed x item) bootstrap, and a
per-seed item-level check, so that verdicts can be tested against alternative SE conventions.
"""
import glob, json, math, os, sys
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RES = os.path.join(ROOT, "results")

def load(run):
    out = {}
    for t in ("T1", "T2", "T3"):
        js = sorted(glob.glob(os.path.join(RES, run, f"stage1_{t}_*[0-9].json")))
        assert len(js) == 1
        z = np.load(js[0].replace(".json", "_items.npz"))
        out[t] = (json.load(open(js[0])), {k: z[k].astype(np.float64) for k in z.files}, js[0])
    return out

M, KV = load("stage1_main"), load("stage1_kv_matched")

def X(t, arm, lab="test", src="main"):
    if t == "T2" and lab == "test":
        lab = "Aprime_after_Aprime"
    d = (M if src == "main" else KV)[t][1]
    return np.stack([d[f"{arm}/seed{s}/{lab}"] for s in range(3)])

rng = np.random.default_rng(12345)

def compare(A, B, nboot=4000):
    d = A - B                      # (3, 600)
    D = d.mean()
    ds = d.mean(1)
    dbar = d.mean(0)
    se_item = dbar.std(ddof=1) / math.sqrt(d.shape[1])
    se_seed = ds.std(ddof=1) / math.sqrt(3)
    se_comb = math.hypot(se_item, se_seed)
    t2 = D / se_seed if se_seed > 0 else float("inf")
    p_t2 = 2 * stats.t.sf(abs(t2), 2) if np.isfinite(t2) else 0.0
    # two-way bootstrap: resample seeds and items independently (crossed design)
    bs = np.empty(nboot)
    for b in range(nboot):
        si = rng.integers(0, 3, 3); ii = rng.integers(0, d.shape[1], d.shape[1])
        bs[b] = d[np.ix_(si, ii)].mean()
    lo, hi = np.percentile(bs, [2.5, 97.5])
    # per-seed item-level z
    zs = [float(x.mean() / (x.std(ddof=1) / math.sqrt(len(x)))) for x in d]
    return dict(D=float(D), per_seed=[float(v) for v in ds], se_item=float(se_item),
                se_seed=float(se_seed), se_comb=float(se_comb), z_comb=float(D / se_comb),
                t_seed_df2=float(t2), p_t_seed_df2=float(p_t2), boot95=[float(lo), float(hi)],
                boot_sd=float(bs.std(ddof=1)), per_seed_item_z=zs)

def fmt(n, c):
    return (f"{n:34s} D={c['D']:+.4f} seeds={[round(v,3) for v in c['per_seed']]} SEi={c['se_item']:.4f} "
            f"SEs={c['se_seed']:.4f} SEc={c['se_comb']:.4f} z={c['z_comb']:+.2f} t2={c['t_seed_df2']:+.2f} "
            f"p_t2={c['p_t_seed_df2']:.3f} boot95=[{c['boot95'][0]:+.3f},{c['boot95'][1]:+.3f}] "
            f"perseed_z={[round(v,1) for v in c['per_seed_item_z']]}")

R = {}
# headline means
R["headline"] = {t: {a: float(X(t, a).mean()) for a in M[t][0]["arms"]} for t in ("T1","T2","T3")}
for t in ("T1","T2","T3"):
    R["headline"][t]["F_kv_memmatched"] = float(X(t, "F_kv", src="kv").mean())
    R["headline"][t]["Bayes"] = M[t][0]["bayes"]["test"]["bits"]
print("HEADLINE", json.dumps({t: {k: round(v, 3) for k, v in d.items()} for t, d in R["headline"].items()}))

# Rule 5
R["rule5"] = {}
for t in ("T1","T2","T3"):
    c = compare(X(t, "A1_replica"), X(t, "G_heat_matched"))
    q = M[t][0]["checks"]["G_shadow_equals_A1_replica_heat"]
    # independent heat ratio from per_seed thermo of the two arms (not the checks block)
    qa = [r["thermo"]["Q_bath"] for r in M[t][0]["arms"]["A1_replica"]["per_seed"]]
    qg = [r["thermo"]["Q_bath"] for r in M[t][0]["arms"]["G_heat_matched"]["per_seed"]]
    c["Q_ratio_checks"] = [r["Q_G_over_Q_A1"] for r in q]
    c["Q_ratio_perseed_thermo"] = [g / a for g, a in zip(qg, qa)]
    R["rule5"][t] = c
    print(fmt(f"R5 {t} A1-G", c), "Qratio(thermo)", [round(v, 4) for v in c["Q_ratio_perseed_thermo"]])

# Rule 2, 3
R["rule2"] = {t: compare(X(t, "A1_replica"), X(t, "C_gaussian_twin")) for t in ("T1","T2","T3")}
R["rule3"] = {t: compare(X(t, "B_precise"), X(t, "A1_replica")) for t in ("T1","T2","T3")}
for t in ("T1","T2","T3"):
    print(fmt(f"R2 {t} A1-C", R["rule2"][t]))
for t in ("T1","T2","T3"):
    print(fmt(f"R3 {t} B-A1", R["rule3"][t]))

# Rule 4 (T2, T3) + T1 for the draft's 'every task' refutation clause
R["rule4"] = {}
for t in ("T1","T2","T3"):
    R["rule4"][t] = {}
    for arm, src, nm in (("D_backprop","main","D"),("E_reservoir_signed","main","E_signed"),
                         ("E_reservoir_pos","main","E_pos"),("F_kv","main","F_full"),("F_kv","kv","F_memmatched")):
        c = compare(X(t, "A1_replica"), X(t, arm, src=src))
        R["rule4"][t][nm] = c
        print(fmt(f"R4 {t} A1-{nm}", c))

# Rule 6 clause 1
FA = X("T2","A1_replica","A_after_A") - X("T2","A1_replica","A_after_B")
FD = X("T2","D_backprop","A_after_A") - X("T2","D_backprop","A_after_B")
R["rule6_forget_A1_minus_D"] = compare(FA, FD)
R["rule6_AafterA_A1_minus_D"] = compare(X("T2","A1_replica","A_after_A"), X("T2","D_backprop","A_after_A"))
R["rule6_AafterB_A1_minus_D"] = compare(X("T2","A1_replica","A_after_B"), X("T2","D_backprop","A_after_B"))
print(fmt("R6 forget A1-D", R["rule6_forget_A1_minus_D"]))
print(fmt("R6 A_after_A A1-D", R["rule6_AafterA_A1_minus_D"]))
print(fmt("R6 A_after_B A1-D", R["rule6_AafterB_A1_minus_D"]))

# Rule 7: H per task with seed-level t interval
R["rule7"] = {}
for t in ("T1","T2","T3"):
    H = X(t, "H_native_clr"); ms = H.mean(1)
    se_seed = ms.std(ddof=1)/math.sqrt(3); se_item = H.mean(0).std(ddof=1)/math.sqrt(600)
    se = math.hypot(se_item, se_seed)
    R["rule7"][t] = dict(mean=float(H.mean()), per_seed=[float(v) for v in ms], se_tot=se,
                         upper_2se=float(H.mean()+2*se),
                         upper_t2_95=float(H.mean()+stats.t.ppf(0.975,2)*se_seed))
    print(f"R7 {t} H mean {H.mean():+.4f} seeds {[round(v,3) for v in ms]} upper2SE {H.mean()+2*se:+.3f} "
          f"upper t2(97.5%) {R['rule7'][t]['upper_t2_95']:+.3f}")

# Segment ledgers (T2): A1 vs G vs I_frozen vs I_shuffled per seed
R["segments"] = {}
for arm in ("A1_replica","G_heat_matched","I_shuffled","I_frozen","C_gaussian_twin","B_precise"):
    rows = [r["segment_ledger"] for r in M["T2"][0]["arms"][arm]["per_seed"]]
    R["segments"][arm] = {s: [float(r[s]["Q_bath"]) for r in rows] for s in ("A","B","Aprime")}
    rat = [r["B"]["Q_bath"]/r["A"]["Q_bath"] for r in rows]
    rat3 = [r["Aprime"]["Q_bath"]/r["B"]["Q_bath"] for r in rows]
    R["segments"][arm]["B_over_A"] = rat; R["segments"][arm]["Aprime_over_B"] = rat3
    print(f"SEG {arm:16s} Q_A {[round(v) for v in R['segments'][arm]['A']]} Q_B {[round(v) for v in R['segments'][arm]['B']]} "
          f"Q_A' {[round(v) for v in R['segments'][arm]['Aprime']]} B/A {[round(v,3) for v in rat]} A'/B {[round(v,3) for v in rat3]}")
g = np.array(R["segments"]["G_heat_matched"]["B_over_A"]); a = np.array(R["segments"]["A1_replica"]["B_over_A"])
print("G vs A1 B/A ratio per-seed abs diff", np.round(np.abs(g-a),4), "corr", np.corrcoef(g,a)[0,1])

json.dump(R, open(os.path.join(HERE, "review_recompute.json"), "w"), indent=1)
print("wrote", os.path.join(HERE, "review_recompute.json"))
