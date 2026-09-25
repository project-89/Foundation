#!/usr/bin/env python3
"""POST-HOC thermodynamic extraction from the FROZEN stage-1 run (read-only).

Reads results/stage1_main/*.json and *_items.npz; writes nothing outside results/analysis.
Every number printed is either copied from those files or computed here from them.
No learner is run by this script.

Output: results/analysis/thermo_extract.json (+ stdout tables).
"""
from __future__ import annotations

import glob
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # results/
MAIN = os.path.join(ROOT, "stage1_main")
LN2 = math.log(2.0)

ENERGY_ARMS = ["A1_onebody", "A1_replica", "B_precise", "C_gaussian_twin", "E_reservoir_pos",
               "E_reservoir_signed", "G_heat_matched", "H_native_clr", "I_frozen", "I_shuffled"]


def load(task):
    f = sorted(glob.glob(os.path.join(MAIN, f"stage1_{task}_*_[0-9][0-9][0-9][0-9][0-9][0-9].json")))
    assert len(f) == 1, f
    npz = f[0].replace(".json", "_items.npz")
    return f[0], json.load(open(f[0])), np.load(npz)


def ms(v):
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1)) if len(v) > 1 else float("nan"))


def per_seed_rows(d, arm):
    rows = []
    for r in d["arms"][arm]["per_seed"]:
        if r.get("error"):
            continue
        th = r.get("thermo_full") or {}
        n = r.get("n_stream", 3000)
        row = {
            "seed": r["seed"], "bits": r["test"]["bits"], "se": r["test"]["se"],
            "untrained": (r.get("untrained_test") or {}).get("bits"),
            "Q": th.get("Q_bath"), "W_param": th.get("W_param"), "W_clamp": th.get("W_clamp"),
            "dU": th.get("dU_total"), "closure_rel": th.get("closure_rel"),
            "W_param_abs": th.get("W_param_abs"), "W_clamp_abs": th.get("W_clamp_abs"),
            "n_chains": th.get("n_chains"), "sim_time": th.get("sim_time"),
            "chain_steps": th.get("chain_steps"), "Q_by_tag": th.get("Q_by_tag"),
            "n_stream": n, "eff": (r.get("efficiency") or {}),
            "Q_ratio_to_ref": th.get("Q_ratio_to_ref"), "log_scale_total": th.get("log_scale_total"),
            "update_norm_rms": th.get("update_norm_rms"),
            "segment_ledger": r.get("segment_ledger"), "eval_points": r.get("eval_points"),
        }
        rows.append(row)
    return rows


def arm_table(d, arm):
    rows = per_seed_rows(d, arm)
    if not rows or rows[0]["Q"] is None:
        return None
    out = {"arm": arm, "n_seeds": len(rows), "n_chains": rows[0]["n_chains"],
           "hp": d["arms"][arm]["selection"].get("selected_hp")}
    for k in ("bits", "untrained", "Q", "W_param", "W_clamp", "dU", "closure_rel",
              "W_param_abs", "W_clamp_abs"):
        vals = [r[k] for r in rows if r[k] is not None]
        out[k] = ms(vals) if vals else (None, None)
    Q = np.array([r["Q"] for r in rows])
    Wp = np.array([r["W_param"] for r in rows])
    Wc = np.array([r["W_clamp"] for r in rows])
    dU = np.array([r["dU"] for r in rows])
    b = np.array([r["bits"] for r in rows])
    u = np.array([r["untrained"] for r in rows], float)
    nch = rows[0]["n_chains"]
    n = rows[0]["n_stream"]
    out["frac_Wclamp_of_Q"] = ms(Wc / Q)
    out["frac_Wparam_of_Q"] = ms(Wp / Q)
    out["frac_negdU_of_Q"] = ms(-dU / Q)
    out["dS_per_sample"] = ms(Q / n)
    out["dS_per_chain_sample"] = ms(Q / n / nch)
    out["eff"] = ms(b * LN2 / (Q / n))                          # == runner 'efficiency'
    out["eff_per_chain"] = ms(b * LN2 / (Q / n / nch))
    out["eff_gain"] = ms((b - u) * LN2 / (Q / n))
    out["gain_bits"] = ms(b - u)
    out["kB_per_bit_total"] = ms(Q / np.where(b > 0, b, np.nan)) if np.all(b > 0) else None
    out["landauer_bits_exported"] = ms(Q / LN2)
    # runner-reported efficiencies (cross-check)
    out["eff_runner"] = ms([r["eff"].get("efficiency") for r in rows if r["eff"].get("efficiency") is not None]) \
        if any(r["eff"].get("efficiency") is not None for r in rows) else None
    tags = {}
    for r in rows:
        for t, q in (r["Q_by_tag"] or {}).items():
            tags.setdefault(t, []).append(q / r["Q"])
    out["Q_tag_frac"] = {t: ms(v) for t, v in tags.items()}
    tagq = {}
    for r in rows:
        for t, q in (r["Q_by_tag"] or {}).items():
            tagq.setdefault(t, []).append(q)
    out["Q_tag"] = {t: ms(v) for t, v in tagq.items()}
    if rows[0]["Q_ratio_to_ref"] is not None:
        out["Q_ratio_to_ref"] = ms([r["Q_ratio_to_ref"] for r in rows])
        out["log_scale_total"] = ms([r["log_scale_total"] for r in rows])
        out["update_norm_rms"] = ms([r["update_norm_rms"] for r in rows])
    return out


def selection_table(d, arm):
    sel = d["arms"][arm]["selection"]
    out = []
    for c in sel.get("candidates", []):
        th = c.get("thermo") or {}
        out.append({"cand_idx": c["cand_idx"], "hp": c["hp"], "val": c.get("val_score"),
                    "val_se": (c.get("val") or {}).get("se") if isinstance(c.get("val"), dict) and "se" in c.get("val", {}) else None,
                    "Q": th.get("Q_bath"), "W_param": th.get("W_param"), "W_clamp": th.get("W_clamp"),
                    "n_chains": th.get("n_chains"), "Q_by_tag": th.get("Q_by_tag"),
                    "selected": c["cand_idx"] == sel.get("selected_cand_idx")})
    return out


def paired(npz, a, b, label="test", seeds=(0, 1, 2)):
    """Per-seed paired item differences a - b (same predict rng per seed), pooled summary."""
    per = []
    diffs = []
    for s in seeds:
        ka, kb = f"{a}/seed{s}/{label}", f"{b}/seed{s}/{label}"
        if ka not in npz.files or kb not in npz.files:
            return None
        dlt = npz[ka].astype(float) - npz[kb].astype(float)
        per.append((float(dlt.mean()), float(dlt.std(ddof=1) / math.sqrt(len(dlt)))))
        diffs.append(dlt)
    m = float(np.mean([p[0] for p in per]))
    # SE of the 3-seed mean of per-seed paired means: item SE combined (sqrt(sum se^2)/3)
    se_items = float(math.sqrt(sum(p[1] ** 2 for p in per)) / len(per))
    sd_seeds = float(np.std([p[0] for p in per], ddof=1))
    return {"mean": m, "se_items": se_items, "sd_over_seeds": sd_seeds, "per_seed": per}


def main():
    out = {"source_files": {}, "tables": {}, "selection": {}, "paired": {}, "segments": {}}
    for task in ("T1", "T2", "T3"):
        f, d, npz = load(task)
        out["source_files"][task] = f
        out["tables"][task] = {a: arm_table(d, a) for a in ENERGY_ARMS if a in d["arms"]}
        out["selection"][task] = {a: selection_table(d, a) for a in
                                  ("A1_onebody", "A1_replica", "B_precise", "C_gaussian_twin",
                                   "H_native_clr", "I_frozen", "E_reservoir_pos", "E_reservoir_signed")
                                  if a in d["arms"]}
        lab = "test" if task != "T2" else "Aprime_after_Aprime"
        pr = {}
        for a, b in (("A1_replica", "A1_onebody"), ("B_precise", "A1_replica"),
                     ("B_precise", "A1_onebody"), ("A1_replica", "G_heat_matched"),
                     ("A1_replica", "I_shuffled"), ("A1_replica", "H_native_clr"),
                     ("I_shuffled", "G_heat_matched"), ("A1_onebody", "I_shuffled")):
            pr[f"{a}-{b}"] = paired(npz, a, b, lab)
        if task == "T2":
            for ep in ("A_after_A", "A_after_B", "B_after_B"):
                pr[f"A1_replica-G_heat_matched@{ep}"] = paired(npz, "A1_replica", "G_heat_matched", ep)
                pr[f"A1_replica-A1_onebody@{ep}"] = paired(npz, "A1_replica", "A1_onebody", ep)
        out["paired"][task] = pr
        if task == "T2":
            seg = {}
            for a in ENERGY_ARMS:
                rows = per_seed_rows(d, a)
                if rows and rows[0]["segment_ledger"]:
                    seg[a] = {}
                    for sname in rows[0]["segment_ledger"]:
                        seg[a][sname] = {k: ms([r["segment_ledger"][sname][k] for r in rows])
                                         for k in ("Q_bath", "W_param", "W_clamp")}
                    seg[a]["eval_points"] = {lab2: ms([r["eval_points"][lab2]["bits"] for r in rows])
                                             for lab2 in rows[0]["eval_points"]}
            out["segments"] = seg
        out.setdefault("G_checks", {})[task] = d["checks"].get("G_shadow_equals_A1_replica_heat")
        out.setdefault("bayes", {})[task] = {k: (v.get("bits") if isinstance(v, dict) else None)
                                            for k, v in d["bayes"].items() if isinstance(v, dict) and "bits" in v}

    with open(os.path.join(HERE, "thermo_extract.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=lambda o: None if (isinstance(o, float) and not math.isfinite(o)) else o)

    # ---- stdout tables -------------------------------------------------------------
    def f(x, p=3):
        if x is None:
            return "-"
        if isinstance(x, tuple):
            m, s = x
            if m is None:
                return "-"
            if abs(m) >= 1e4 or (abs(m) < 1e-3 and m != 0):
                return f"{m:.3g}" + ("" if s is None or not math.isfinite(s) else f" ± {s:.2g}")
            return f"{m:.{p}f}" + ("" if s is None or not math.isfinite(s) else f" ± {s:.{p}f}")
        return f"{x:.{p}g}"

    for task in ("T1", "T2", "T3"):
        print(f"\n=== {task} (source {out['source_files'][task]}) ===")
        print("arm | chains | bits | untrained | Q_bath | W_param | W_clamp | dU | closure_rel | "
              "Wc/Q | Wp/Q | dS/sample | dS/chain-sample | eff | eff/chain | eff_gain | kB per bit")
        for a, t in out["tables"][task].items():
            if t is None:
                continue
            print(f"{a} | {t['n_chains']} | {f(t['bits'])} | {f(t['untrained'])} | {f(t['Q'])} | "
                  f"{f(t['W_param'])} | {f(t['W_clamp'])} | {f(t['dU'])} | {f(t['closure_rel'])} | "
                  f"{f(t['frac_Wclamp_of_Q'])} | {f(t['frac_Wparam_of_Q'])} | {f(t['dS_per_sample'])} | "
                  f"{f(t['dS_per_chain_sample'])} | {f(t['eff'],4)} | {f(t['eff_per_chain'],4)} | "
                  f"{f(t['eff_gain'],4)} | {f(t['kB_per_bit_total']) if t['kB_per_bit_total'] else '-'}")
            print(f"    Q_tag: {json.dumps({k: [round(v[0]), round(v[1]) if v[1]==v[1] else None] for k, v in t['Q_tag'].items()})}"
                  f"  tag frac: {json.dumps({k: round(v[0], 4) for k, v in t['Q_tag_frac'].items()})}"
                  f"  eff_runner: {f(t['eff_runner'],4) if t['eff_runner'] else '-'}"
                  + (f"  Q/Qref {f(t['Q_ratio_to_ref'],4)} logscale {f(t['log_scale_total'])} upd_rms {f(t['update_norm_rms'])}" if 'Q_ratio_to_ref' in t else ""))
        print("paired (a - b, mean over 3 seeds of per-seed paired item means; se from items):")
        for k, v in out["paired"][task].items():
            if v:
                print(f"   {k}: {v['mean']:+.4f} ± {v['se_items']:.4f} (sd over seeds {v['sd_over_seeds']:.4f}); "
                      f"per seed {[(round(m, 4), round(s, 4)) for m, s in v['per_seed']]}")
        print("selection candidates (VAL, learner seed 1000):")
        for a, rows in out["selection"][task].items():
            for r in rows:
                print(f"   {a} cand {r['cand_idx']} hp {r['hp']} val {f(r['val'])} Q {f(r['Q'])} "
                      f"Wp {f(r['W_param'])} Wc {f(r['W_clamp'])} chains {r['n_chains']} tags "
                      f"{ {k: round(v) for k, v in (r['Q_by_tag'] or {}).items()} }{' *SELECTED*' if r['selected'] else ''}")
    print("\n=== T2 segment ledgers (mean over seeds) ===")
    for a, sg in out["segments"].items():
        print(a, {s: {k: round(v[0]) for k, v in dd.items()} for s, dd in sg.items() if s != 'eval_points'},
              {k: round(v[0], 3) for k, v in sg['eval_points'].items()})


if __name__ == "__main__":
    main()
