#!/usr/bin/env python3
"""Pre-registered analysis of the QC-1 thesis replay (criteria frozen in PREREG.md before the registered run).

Contrast per run: dC = capital at the after-A checkpoint (label A_96) minus capital before learning (v0.3 label
`pre`, v0.5 label `A_0`), on cue-driven states (the primary family); dA = A_after_A - A_pre (registered accuracies,
replay-verified).
  T1  control specificity. Per learning body/arm (native mean dA >= 0.10) with same-seed shuffled and frozen
      controls, per seed: dC_native > dC_shuffled and dC_native > dC_frozen. A body passes with >= 4 of 5 seeds;
      the version passes when >= 2/3 of its learning bodies pass.
  T2  tracks capability. Spearman rank correlation between dC and dA over every oscillator run of the version
      (natives and controls): rho_s >= 0.5 and one-sided permutation p <= 0.01 (10,000 permutations, seed 20260927).
Token (primary instrument Q_C only): QC1_TRACKS_LEARNING when T1 and T2 pass in both versions; QC1_DOES_NOT_TRACK
when all four fail; QC1_PARTIAL otherwise; INVALID if any replayed job fails fidelity. Every other panel quantity is
reported under the same criteria as description only.
"""

from __future__ import annotations

import argparse
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PRIMARY = "Q_C"
SECONDARY = ["full_C", "C_EQ", "C_E_full", "I_E", "I_E_amp", "full_I_phase", "Q_I_phase", "full_rho", "Q_rho",
             "full_N_active", "Q_N_active", "full_K_bar", "Q_K_bar", "full_B_fb", "Q_B_fb", "full_NPD", "Q_NPD",
             "Q_clusters0", "hidden_block_lock", "hidden_block_s", "hidden_blocks_locked", "hidden_amp_mean"]
STRUCT = ["full_effective_rank", "Q_effective_rank", "full_NPD_spec", "Q_NPD_spec", "coupling_absmean"]
LEARNING_DA = 0.10
PERMS = 10000
PERM_SEED = 20260927


def rank(x):
    x = np.asarray(x, dtype=float)
    order = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    r[order] = np.arange(len(x), dtype=float)
    for v in np.unique(x):          # average ranks for ties
        idx = x == v
        r[idx] = r[idx].mean()
    return r


def spearman(x, y):
    rx, ry = rank(x), rank(y)
    rx, ry = rx - rx.mean(), ry - ry.mean()
    d = np.sqrt((rx ** 2).sum() * (ry ** 2).sum())
    return float((rx * ry).sum() / d) if d > 0 else 0.0


def perm_p(x, y, rho):
    rng = np.random.default_rng(PERM_SEED)
    y = np.asarray(y, dtype=float)
    hits = sum(spearman(x, rng.permutation(y)) >= rho for _ in range(PERMS))
    return (hits + 1) / (PERMS + 1)


def value(row, label, fam, key):
    q = row["qc1"][label]
    return q["struct"][key] if fam == "struct" else q[fam][key]


def contrasts(rows, unit, pre, post, fam, key):
    out = []
    for r in rows:
        a, b = value(r, pre, fam, key), value(r, post, fam, key)
        if a is None or b is None:
            continue
        out.append({"unit": r[unit], "role": r["role"], "seed": r["seed"], "dC": b - a,
                    "dA": r["A_after_A"] - r["A_pre"]})
    return out


def t1(cs):
    by = {(c["unit"], c["role"], c["seed"]): c for c in cs}
    units = sorted({c["unit"] for c in cs})
    per = {}
    for u in units:
        seeds = sorted({c["seed"] for c in cs if c["unit"] == u and c["role"] == "native"})
        if not all((u, r, s) in by for r in ("shuffled", "frozen") for s in seeds):
            continue
        dA = np.mean([by[(u, "native", s)]["dA"] for s in seeds])
        wins = [by[(u, "native", s)]["dC"] > max(by[(u, "shuffled", s)]["dC"], by[(u, "frozen", s)]["dC"])
                for s in seeds]
        per[u] = {"learning": bool(dA >= LEARNING_DA), "native_mean_dA": round(float(dA), 4),
                  "seeds_won": int(sum(wins)), "of": len(seeds), "pass": bool(sum(wins) >= 4),
                  "native_mean_dC": float(np.mean([by[(u, "native", s)]["dC"] for s in seeds])),
                  "shuffled_mean_dC": float(np.mean([by[(u, "shuffled", s)]["dC"] for s in seeds])),
                  "frozen_mean_dC": float(np.mean([by[(u, "frozen", s)]["dC"] for s in seeds]))}
    learn = [u for u in per if per[u]["learning"]]
    passed = sum(per[u]["pass"] for u in learn)
    return {"per_unit": per, "learning_units": learn, "units_passed": passed,
            "pass": bool(learn) and passed * 3 >= 2 * len(learn)}


def t2(cs, with_p=True):
    x, y = [c["dC"] for c in cs], [c["dA"] for c in cs]
    rho = spearman(x, y)
    p = perm_p(x, y, rho) if with_p else None
    return {"n": len(cs), "rho_s": round(rho, 4), "p_one_sided": p,
            "pass": bool(rho >= 0.5 and (p is not None and p <= 0.01))}


def analyze_version(rep, unit, pre, post, with_p_secondary=False):
    rows = rep["rows"]
    res = {"fidelity_all": rep["summary"]["fidelity_all"], "jobs": len(rows)}
    cs = contrasts(rows, unit, pre, post, "cue", PRIMARY)
    res["primary"] = {"instrument": PRIMARY, "family": "cue", "T1": t1(cs), "T2": t2(cs)}
    sec = {}
    for fam, keys in (("cue", SECONDARY), ("rest", [PRIMARY] + SECONDARY), ("struct", STRUCT)):
        for k in keys:
            c = contrasts(rows, unit, pre, post, fam, k)
            if not c:
                continue
            a, b = t1(c), t2(c, with_p=with_p_secondary)
            sec[f"{fam}:{k}"] = {"T1_units_passed": f"{a['units_passed']}/{len(a['learning_units'])}",
                                 "T1_pass": a["pass"], "T2_rho_s": b["rho_s"],
                                 "native_mean_dC": {u: v["native_mean_dC"] for u, v in a["per_unit"].items()},
                                 "shuffled_mean_dC": {u: v["shuffled_mean_dC"] for u, v in a["per_unit"].items()}}
    res["secondary"] = sec
    return res


def trajectory(rep, unit, key="Q_C", fam="cue"):
    """Seed-mean trajectory per unit x role for the report."""
    out = {}
    rows = rep["rows"]
    for u in sorted({r[unit] for r in rows}):
        for role in ("native", "shuffled", "frozen"):
            rs = [r for r in rows if r[unit] == u and r["role"] == role]
            if not rs:
                continue
            labels = list(rs[0]["qc1"].keys())
            out[f"{u}/{role}"] = {lab: round(float(np.mean([value(r, lab, fam, key) for r in rs])), 6) for lab in labels}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v03", required=True)
    ap.add_argument("--v05", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    v03, v05 = json.load(open(a.v03)), json.load(open(a.v05))
    res = {"v0.3": analyze_version(v03, "body", "pre", "A_96"),
           "v0.5": analyze_version(v05, "arm", "A_0", "A_96")}
    if not (res["v0.3"]["fidelity_all"] and res["v0.5"]["fidelity_all"]):
        token = "INVALID"
    else:
        passes = [res[v]["primary"][t]["pass"] for v in ("v0.3", "v0.5") for t in ("T1", "T2")]
        token = "QC1_TRACKS_LEARNING" if all(passes) else ("QC1_DOES_NOT_TRACK" if not any(passes) else "QC1_PARTIAL")
    res["token"] = token
    res["trajectories"] = {"v0.3": {k: trajectory(v03, "body", k) for k in ("Q_C", "full_C", "C_EQ", "I_E", "Q_I_phase", "Q_NPD")},
                           "v0.5": {k: trajectory(v05, "arm", k) for k in ("Q_C", "full_C", "C_EQ", "I_E", "Q_I_phase", "Q_NPD")}}
    print(json.dumps({"token": token,
                      **{v: {"T1": {"pass": res[v]["primary"]["T1"]["pass"],
                                    "units_passed": res[v]["primary"]["T1"]["units_passed"],
                                    "learning_units": res[v]["primary"]["T1"]["learning_units"]},
                             "T2": res[v]["primary"]["T2"]} for v in ("v0.3", "v0.5")}}, indent=1))
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(res, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
