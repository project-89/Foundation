#!/usr/bin/env python3
"""POST-HOC ANALYSIS of the frozen stage-1 run (read-only). Not part of the preregistered runner.

Reads results/stage1_main/*.json, *_items.npz and results/stage1_kv_matched/* and applies the
decision rules of PREREG_STAGE1_RUN.md with PAIRED per-item statistics. Writes only
results/analysis/rules_stats.json. It imports negloop ONLY to rebuild the (deterministic) task
objects for the uniform-predictor reference (no training, no predict); bytecode writing is off so
negloop/ is not touched.

Unit of analysis (see rules.md): the test item. All arms at a given task share the SAME 600 test
items (task seed 0), so arm differences are paired per item. For each comparison:
  d_{s,i}   = bits_A[s,i] - bits_B[s,i]            (seed s, item i)
  dbar_i    = mean_s d_{s,i}
  D         = mean_i dbar_i                       (== difference of the 3-seed means)
  SE_item   = sd_i(dbar_i) / sqrt(600)            (test-item sampling, paired)
  SE_seed   = sd_s(mean_i d_{s,i}) / sqrt(3)       (learner-seed spread; 2 df)
  SE_comb   = sqrt(SE_item^2 + SE_seed^2)          PRIMARY
  SE_unp    = prereg-literal unpaired: sqrt(seA^2 + seB^2) where seX = sqrt(item_se_X^2 +
              sd_seed_X^2 / 3), item_se_X = sd_i(mean_s bits_X) / sqrt(600)
"""
from __future__ import annotations

import glob
import hashlib
import json
import math
import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import numpy as np  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RES = os.path.join(ROOT, "results")
OUT = os.path.join(RES, "analysis", "rules_stats.json")
TASKS = ("T1", "T2", "T3")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def verify_hashes():
    rows = []
    for line in open(os.path.join(RES, "prereg_hashes_stage1.txt")):
        if not line.strip():
            continue
        hx, rel = line.split()
        got = sha256(os.path.join(ROOT, rel))
        rows.append({"file": rel, "ok": got == hx})
    return {"n": len(rows), "n_ok": sum(r["ok"] for r in rows),
            "mismatches": [r["file"] for r in rows if not r["ok"]]}


def load(run):
    out = {}
    for t in TASKS:
        js = sorted(glob.glob(os.path.join(RES, run, f"stage1_{t}_*[0-9].json")))
        assert len(js) == 1, js
        d = json.load(open(js[0]))
        z = np.load(js[0].replace(".json", "_items.npz"))
        out[t] = {"json": d, "items": {k: z[k].astype(float) for k in z.files},
                  "json_path": os.path.relpath(js[0], ROOT)}
    return out


MAIN = load("stage1_main")
KV = load("stage1_kv_matched")


def items(task, arm, label, src="main"):
    """(3, 600) per-item test bits; label 'test' for T1/T3, eval-point label for T2."""
    if task == "T2" and label == "test":
        label = "Aprime_after_Aprime"
    store = (MAIN if src == "main" else KV)[task]["items"]
    X = np.stack([store[f"{arm}/seed{s}/{label}"] for s in range(3)])
    return X


def arm_stats(X):
    m_s = X.mean(1)
    xbar = X.mean(0)
    item_se = xbar.std(ddof=1) / math.sqrt(X.shape[1])
    sd_seed = m_s.std(ddof=1)
    return {"mean": float(m_s.mean()), "per_seed": [float(v) for v in m_s],
            "sd_seed": float(sd_seed), "item_se_seedavg": float(item_se),
            "item_se_per_seed_mean": float(np.mean([x.std(ddof=1) / math.sqrt(len(x)) for x in X])),
            "se_total": float(math.sqrt(item_se ** 2 + sd_seed ** 2 / X.shape[0]))}


def paired(XA, XB):
    Dm = XA - XB
    d_s = Dm.mean(1)
    dbar = Dm.mean(0)
    n = Dm.shape[1]
    D = float(dbar.mean())
    se_item = float(dbar.std(ddof=1) / math.sqrt(n))
    sd_seed = float(d_s.std(ddof=1))
    se_seed = sd_seed / math.sqrt(len(d_s))
    se_comb = math.sqrt(se_item ** 2 + se_seed ** 2)
    per_seed_se = [float(x.std(ddof=1) / math.sqrt(n)) for x in Dm]
    a, b = arm_stats(XA), arm_stats(XB)
    se_unp = math.sqrt(a["se_total"] ** 2 + b["se_total"] ** 2)

    def z(se):
        return D / se if se > 0 else (math.inf if D > 0 else (-math.inf if D < 0 else 0.0))

    return {"A_mean": a["mean"], "B_mean": b["mean"], "diff": D,
            "per_seed_diff": [float(v) for v in d_s], "per_seed_item_se": per_seed_se,
            "se_item": se_item, "se_seed": float(se_seed), "sd_seed": sd_seed,
            "se_comb": float(se_comb), "se_unpaired_literal": float(se_unp),
            "z_comb": z(se_comb), "z_item": z(se_item), "z_seed": z(se_seed),
            "z_unpaired": z(se_unp),
            "t_seed_df2": z(se_seed), "n_seeds_pos": int((d_s > 0).sum()),
            "frac_items_pos": float((dbar > 0).mean())}


def cmp(task, A, B, label="test", srcA="main", srcB="main"):
    return paired(items(task, A, label, srcA), items(task, B, label, srcB))


R = {"hashes": verify_hashes(), "sources": {t: {"main": MAIN[t]["json_path"],
                                                  "kv_matched": KV[t]["json_path"]} for t in TASKS}}

# ---------------------------------------------------------------- sanity: npz vs json
chk = []
for t in TASKS:
    for a, e in MAIN[t]["json"]["arms"].items():
        for r in e["per_seed"]:
            m = float(np.mean(items(t, a, "test")[r["seed"]]))
            chk.append(abs(m - r["test"]["bits"]))
R["npz_vs_json_max_abs"] = float(max(chk))
kvchk = []
for t in TASKS:
    for r in KV[t]["json"]["arms"]["F_kv"]["per_seed"]:
        kvchk.append(abs(float(np.mean(items(t, "F_kv", "test", "kv")[r["seed"]])) - r["test"]["bits"]))
R["kv_npz_vs_json_max_abs"] = float(max(kvchk))
R["bayes_test_same_both_runs"] = {t: [MAIN[t]["json"]["bayes"]["test"]["bits"],
                                      KV[t]["json"]["bayes"]["test"]["bits"]] for t in TASKS}

# ---------------------------------------------------------------- arm table
ARMS = list(MAIN["T1"]["json"]["arms"])
R["arms"] = {t: {a: arm_stats(items(t, a, "test")) for a in ARMS} for t in TASKS}
for t in TASKS:
    R["arms"][t]["F_kv_memmatched"] = arm_stats(items(t, "F_kv", "test", "kv"))
R["bayes_test"] = {t: MAIN[t]["json"]["bayes"]["test"]["bits"] for t in TASKS}

# ---------------------------------------------------------------- rule 1: instrument gate
OSC = ["A1_onebody", "A1_replica", "B_precise", "C_gaussian_twin", "E_reservoir_pos",
       "E_reservoir_signed", "G_heat_matched", "H_native_clr", "I_frozen", "I_shuffled"]
gate = {"finals": {}, "selection": {}}
for t in TASKS:
    for a in OSC:
        e = MAIN[t]["json"]["arms"][a]
        fin = [r["thermo"]["closure_rel"] for r in e["per_seed"]]
        sel = [c["thermo"]["closure_rel"] for c in e["selection"].get("candidates", [])
               if c.get("thermo")]
        gate["finals"][f"{t}/{a}"] = max(fin)
        if sel:
            gate["selection"][f"{t}/{a}"] = max(sel)
gate["max_final"] = max(gate["finals"].values())
gate["argmax_final"] = max(gate["finals"], key=gate["finals"].get)
gate["max_selection"] = max(gate["selection"].values())
gate["argmax_selection"] = max(gate["selection"], key=gate["selection"].get)
gate["n_final_ledgers"] = 3 * len(OSC) * 3
gate["errors"] = sum(1 for t in TASKS for a, e in MAIN[t]["json"]["arms"].items()
                     for r in e["per_seed"] if r.get("error"))
R["rule1_gate"] = gate

# ---------------------------------------------------------------- rule 5: A1 vs G at matched heat
r5 = {}
for t in TASKS:
    c = cmp(t, "A1_replica", "G_heat_matched")
    q = MAIN[t]["json"]["checks"]["G_shadow_equals_A1_replica_heat"]
    c["Q_ratio"] = [row["Q_G_over_Q_A1"] for row in q]
    c["max_abs_Q_ratio_minus_1"] = max(abs(x - 1) for x in c["Q_ratio"])
    c["shadow_abs_diff"] = [row["abs_diff"] for row in q]
    c["heat_matched"] = c["max_abs_Q_ratio_minus_1"] < 0.05
    c["pass"] = bool(c["heat_matched"] and c["diff"] > 2 * c["se_comb"])
    c["pass_all_se"] = bool(c["heat_matched"] and all(
        c["diff"] > 2 * c[k] for k in ("se_comb", "se_item", "se_seed", "se_unpaired_literal")))
    # context: A1 vs I_shuffled / I_frozen / untrained
    c["ctx_A1_minus_Ishuffled"] = cmp(t, "A1_replica", "I_shuffled")
    c["ctx_A1_minus_Ifrozen"] = cmp(t, "A1_replica", "I_frozen")
    c["ctx_G_minus_Ishuffled"] = cmp(t, "G_heat_matched", "I_shuffled")
    r5[t] = c
R["rule5"] = r5

# ---------------------------------------------------------------- rule 7: H <= 0
# uniform-predictor reference (no training): log2(1/16) - log2(prior(true bin)), floored as metrics
sys.path.insert(0, ROOT)
from negloop.metrics import predictive_info_items  # noqa: E402
from negloop.world import make_task  # noqa: E402

uni = {}
for t in TASKS:
    task = make_task(t, {"n_train": 3000}, 0)
    if t == "T2":
        cue, mask, tg = task["test_sets"]["Aprime"]
        prior = task["priors"]["Aprime"]
    else:
        cue, mask, tg = task["test"]
        prior = task["prior"]
    nt = int((~np.asarray(mask)).sum())
    probs = np.full((len(cue), nt, 16), 1.0 / 16)
    uni[t] = predictive_info_items(probs, tg, prior).mean(1)
R["uniform_predictor_test_bits"] = {t: float(uni[t].mean()) for t in TASKS}
r7 = {}
for t in TASKS:
    X = items(t, "H_native_clr", "test")
    s = arm_stats(X)
    s["upper_2se_comb"] = s["mean"] + 2 * s["se_total"]
    s["max_seed"] = max(s["per_seed"])
    s["pass_mean_le_0"] = s["mean"] <= 0
    s["pass_upper_le_0"] = s["upper_2se_comb"] <= 0
    U = np.stack([uni[t]] * 3)
    s["H_minus_uniform"] = paired(X, U)
    s["H_minus_Ifrozen"] = cmp(t, "H_native_clr", "I_frozen")
    s["H_trained_minus_untrained"] = None
    e = MAIN[t]["json"]["arms"]["H_native_clr"]
    s["untrained_per_seed"] = [r["untrained_test"]["bits"] for r in e["per_seed"]]
    s["selected_hp"] = e["selection"]["selected_hp"]
    r7[t] = s
R["rule7"] = r7

# ---------------------------------------------------------------- rule 2: A1 vs C per task
r2 = {}
for t in TASKS:
    c = cmp(t, "A1_replica", "C_gaussian_twin")
    for k in ("se_comb", "se_item", "se_seed", "se_unpaired_literal"):
        c[f"decorative_{k}"] = bool(c["diff"] <= 2 * c[k])
    c["decorative"] = c["decorative_se_comb"]
    c["C_hp"] = MAIN[t]["json"]["arms"]["C_gaussian_twin"]["selection"]["selected_hp"]
    c["A1_hp"] = MAIN[t]["json"]["arms"]["A1_replica"]["selection"]["selected_hp"]
    r2[t] = c
R["rule2"] = r2

# ---------------------------------------------------------------- rule 3: B vs A1
r3 = {}
for t in TASKS:
    c = cmp(t, "B_precise", "A1_replica")
    bay = R["bayes_test"][t]
    c["A1_gap_to_bayes"] = bay - c["B_mean"]
    c["frac_gap_closed_by_B"] = c["diff"] / (bay - c["B_mean"])
    ja = MAIN[t]["json"]["arms"]
    c["hp_B"] = ja["B_precise"]["selection"]["selected_hp"]
    c["hp_A1"] = ja["A1_replica"]["selection"]["selected_hp"]
    c["Q_B_over_Q_A1"] = (ja["B_precise"]["summary"]["Q_bath"]["mean"]
                          / ja["A1_replica"]["summary"]["Q_bath"]["mean"])
    r3[t] = c
R["rule3"] = r3

# ---------------------------------------------------------------- rule 4: substrate value, T2/T3
COMP = [("D_backprop", "main"), ("E_reservoir_signed", "main"), ("E_reservoir_pos", "main"),
        ("F_kv", "main"), ("F_kv", "kv")]
r4 = {}
for t in ("T2", "T3"):
    rows = {}
    for arm, src in COMP:
        name = arm if src == "main" else "F_kv_memmatched"
        c = paired(items(t, "A1_replica", "test"), items(t, arm, "test", src))
        c["A1_wins"] = bool(c["diff"] > 2 * c["se_comb"])      # A1 > X
        c["A1_loses"] = bool(c["diff"] < -2 * c["se_comb"])    # X > A1
        c["A1_ge"] = not c["A1_loses"]                          # A1 >= X (non-inferior)
        rows[name] = c
    ok_D = rows["D_backprop"]["A1_ge"]
    ok_EF = all(rows[k]["A1_wins"] for k in ("E_reservoir_signed", "E_reservoir_pos", "F_kv",
                                             "F_kv_memmatched"))
    rows["claim_met"] = bool(ok_D and ok_EF)
    rows["loses_to_all"] = bool(all(rows[k]["A1_loses"] for k in
                                    ("D_backprop", "E_reservoir_signed", "E_reservoir_pos",
                                     "F_kv", "F_kv_memmatched")))
    rows["loses_to_D_E_and_some_F"] = bool(
        rows["D_backprop"]["A1_loses"] and rows["E_reservoir_signed"]["A1_loses"]
        and rows["E_reservoir_pos"]["A1_loses"]
        and (rows["F_kv"]["A1_loses"] or rows["F_kv_memmatched"]["A1_loses"]))
    r4[t] = rows
# T2 secondary: mean over the 4 eval points (the T2 selection criterion) on test
LABELS = ["A_after_A", "A_after_B", "B_after_B", "Aprime_after_Aprime"]


def t2_mean(arm, src="main"):
    return np.mean([items("T2", arm, lab, src) for lab in LABELS], axis=0)


sec = {}
for arm, src in COMP:
    name = arm if src == "main" else "F_kv_memmatched"
    sec[name] = paired(t2_mean("A1_replica"), t2_mean(arm, src))
R["rule4"] = r4
R["rule4_T2_mean4_secondary"] = sec
mem = {}
for t in TASKS:
    mem[t] = {a: MAIN[t]["json"]["arms"][a]["summary"]["memory_bytes"]["mean"]
              for a in ("A1_replica", "D_backprop", "E_reservoir_signed", "E_reservoir_pos", "F_kv")}
    mem[t]["F_kv_memmatched"] = KV[t]["json"]["arms"]["F_kv"]["summary"]["memory_bytes"]["mean"]
    mem[t]["F_kv_memmatched_hp"] = KV[t]["json"]["arms"]["F_kv"]["selection"]["selected_hp"]
R["memory_bytes"] = mem

# ---------------------------------------------------------------- rule 6: continual (T2)
r6 = {"eval_points": {}, "forgetting": {}}
for arm in ARMS + ["F_kv_memmatched"]:
    src = "kv" if arm == "F_kv_memmatched" else "main"
    a = "F_kv" if arm == "F_kv_memmatched" else arm
    r6["eval_points"][arm] = {lab: arm_stats(items("T2", a, lab, src))["mean"] for lab in LABELS}
    fa = items("T2", a, "A_after_A", src) - items("T2", a, "A_after_B", src)
    r6["forgetting"][arm] = arm_stats(fa)
FA1 = items("T2", "A1_replica", "A_after_A") - items("T2", "A1_replica", "A_after_B")
FD = items("T2", "D_backprop", "A_after_A") - items("T2", "D_backprop", "A_after_B")
r6["A1_minus_D_forgetting"] = paired(FA1, FD)
r6["A1_minus_D_A_after_B"] = cmp("T2", "A1_replica", "D_backprop", "A_after_B")
r6["A1_minus_D_A_after_A"] = cmp("T2", "A1_replica", "D_backprop", "A_after_A")
# relative forgetting (fraction of acquired A-information lost) per seed, descriptive
rel = {}
for arm in ("A1_replica", "D_backprop", "B_precise", "C_gaussian_twin"):
    aa = items("T2", arm, "A_after_A").mean(1)
    ab = items("T2", arm, "A_after_B").mean(1)
    rel[arm] = [float((x - y) / x) if x > 0 else None for x, y in zip(aa, ab)]
r6["relative_forgetting_per_seed"] = rel
seg = {}
for arm in ("A1_replica", "A1_onebody", "B_precise", "C_gaussian_twin", "G_heat_matched",
            "I_frozen", "I_shuffled", "H_native_clr", "E_reservoir_pos", "E_reservoir_signed"):
    rows = [r.get("segment_ledger") for r in MAIN["T2"]["json"]["arms"][arm]["per_seed"]]
    if rows and rows[0]:
        seg[arm] = {s: {k: float(np.mean([r[s][k] for r in rows]))
                        for k in ("Q_bath", "W_param", "W_clamp")} for s in rows[0]}
        seg[arm]["Q_B_over_Q_A_per_seed"] = [r["B"]["Q_bath"] / r["A"]["Q_bath"] for r in rows]
r6["segment_ledger_mean"] = seg
R["rule6"] = r6

# ---------------------------------------------------------------- intervention nulls
nulls = {}
for t in TASKS:
    e = MAIN[t]["json"]["arms"]["A1_replica"]
    out = {"trained_bits_same_rng": [r["nulls"]["trained_bits_same_rng"] for r in e["per_seed"]],
           "test_bits": [r["test"]["bits"] for r in e["per_seed"]]}
    for kind in ("spectrum", "timeconstant"):
        rows = [(r["seed"], d) for r in e["per_seed"] for d in r["nulls"][kind]]
        ok = [(s, d) for s, d in rows if "error" not in d]
        out[kind] = {
            "n": len(rows), "n_err": len(rows) - len(ok),
            "null_bits_mean": float(np.mean([d["bits"] for _, d in ok])),
            "null_bits_min": float(np.min([d["bits"] for _, d in ok])),
            "null_bits_max": float(np.max([d["bits"] for _, d in ok])),
            "diff_mean": float(np.mean([d["trained_minus_null"] for _, d in ok])),
            "diff_sd_draws": float(np.std([d["trained_minus_null"] for _, d in ok], ddof=1)),
            "diff_min": float(np.min([d["trained_minus_null"] for _, d in ok])),
            "z_min": float(np.min([d["trained_minus_null"] / d["trained_minus_null_se"]
                                   for _, d in ok])),
            "item_se_range": [float(np.min([d["trained_minus_null_se"] for _, d in ok])),
                              float(np.max([d["trained_minus_null_se"] for _, d in ok]))],
            "n_null_above_prior": int(sum(d["bits"] > 0 for _, d in ok)),
            "info_checks": ({"spectrum_max_abs_err": float(max(d["info"]["spectrum_max_abs_err"]
                                                               for _, d in ok))}
                            if kind == "spectrum" else
                            {"rel_mismatch_max": float(max(d["info"]["rel_mismatch"] for _, d in ok)),
                             "min_eig_null_min": float(min(d["info"]["min_eig_null"] for _, d in ok))}),
        }
    nulls[t] = out
R["nulls"] = nulls

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=float)


# ---------------------------------------------------------------- print
def fmt(c):
    return (f"D={c['diff']:+.4f} seeds={['%+.3f' % v for v in c['per_seed_diff']]} "
            f"SEitem={c['se_item']:.4f} SEseed={c['se_seed']:.4f} SEcomb={c['se_comb']:.4f} "
            f"SEunp={c['se_unpaired_literal']:.4f} z_comb={c['z_comb']:+.2f} z_item={c['z_item']:+.2f} "
            f"z_seed={c['z_seed']:+.2f} z_unp={c['z_unpaired']:+.2f} npos={c['n_seeds_pos']}")


print("hashes", R["hashes"], "npz-json", R["npz_vs_json_max_abs"], R["kv_npz_vs_json_max_abs"])
print("bayes", R["bayes_test_same_both_runs"])
print("GATE max final", gate["max_final"], gate["argmax_final"], "max sel", gate["max_selection"],
      gate["argmax_selection"], "errors", gate["errors"])
for t in TASKS:
    print(f"== {t} arms")
    for a, s in R["arms"][t].items():
        print(f"   {a:20s} {s['mean']:+.4f} sd_seed {s['sd_seed']:.4f} itemSE {s['item_se_seedavg']:.4f}"
              f" seTot {s['se_total']:.4f}")
for t in TASKS:
    c = r5[t]
    print(f"R5 {t} A1-G {fmt(c)} Qratio {['%.4f' % x for x in c['Q_ratio']]} pass {c['pass']} "
          f"passall {c['pass_all_se']}")
    for k in ("ctx_A1_minus_Ishuffled", "ctx_A1_minus_Ifrozen", "ctx_G_minus_Ishuffled"):
        print(f"      {k} {fmt(c[k])}")
print("uniform", R["uniform_predictor_test_bits"])
for t in TASKS:
    s = r7[t]
    print(f"R7 {t} H mean {s['mean']:+.4f} seeds {s['per_seed']} seTot {s['se_total']:.4f} upper "
          f"{s['upper_2se_comb']:+.4f} | H-uniform {fmt(s['H_minus_uniform'])}")
    print(f"      H-Ifrozen {fmt(s['H_minus_Ifrozen'])} untrained {s['untrained_per_seed']}")
for t in TASKS:
    c = r2[t]
    print(f"R2 {t} A1-C {fmt(c)} decorative comb/item/seed/unp "
          f"{c['decorative_se_comb']}/{c['decorative_se_item']}/{c['decorative_se_seed']}/"
          f"{c['decorative_se_unpaired_literal']}")
for t in TASKS:
    c = r3[t]
    print(f"R3 {t} B-A1 {fmt(c)} gapA1 {c['A1_gap_to_bayes']:.4f} frac {c['frac_gap_closed_by_B']:.3f} "
          f"QB/QA1 {c['Q_B_over_Q_A1']:.2f} hp same {c['hp_B'] == c['hp_A1']}")
for t in ("T2", "T3"):
    for k, c in r4[t].items():
        if isinstance(c, dict):
            print(f"R4 {t} A1-{k:18s} {fmt(c)} win {c['A1_wins']} lose {c['A1_loses']}")
    print(f"R4 {t} claim_met {r4[t]['claim_met']} loses_to_all {r4[t]['loses_to_all']} "
          f"loses_D_E_someF {r4[t]['loses_to_D_E_and_some_F']}")
for k, c in sec.items():
    print(f"R4 T2mean4 A1-{k:18s} {fmt(c)}")
print("mem", mem)
for arm, ep in r6["eval_points"].items():
    f_ = r6["forgetting"][arm]
    print(f"R6 {arm:20s} " + " ".join(f"{k} {v:+.3f}" for k, v in ep.items())
          + f" | forget {f_['mean']:+.3f} (seTot {f_['se_total']:.3f})")
print("R6 A1-D forgetting", fmt(r6["A1_minus_D_forgetting"]))
print("R6 A1-D A_after_B", fmt(r6["A1_minus_D_A_after_B"]))
print("R6 A1-D A_after_A", fmt(r6["A1_minus_D_A_after_A"]))
print("R6 rel forgetting", rel)
for arm, s in seg.items():
    print("R6 seg", arm, {k: (v if not isinstance(v, dict) else {kk: round(vv) for kk, vv in v.items()})
                          for k, v in s.items()})
for t in TASKS:
    print("NULLS", t, json.dumps(nulls[t], default=float))
print("wrote", OUT)
