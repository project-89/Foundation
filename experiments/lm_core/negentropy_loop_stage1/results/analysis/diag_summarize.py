#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC: summarise diag_thermo_posthoc.json (mean ± sd over learner seeds 0-2).
Pure arithmetic; writes diag_summary.json and prints tables."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "diag_thermo_posthoc.json")))
R = [r for r in D["results"] if not r.get("error")]
errs = [r for r in D["results"] if r.get("error")]
LN2 = np.log(2)


def ms(v):
    v = np.asarray(v, float)
    return [float(v.mean()), float(v.std(ddof=1)) if len(v) > 1 else float("nan")]


out = {"n_ok": len(R), "n_err": len(errs), "exp1": {}, "exp2": {}, "reproduction_check": D["reproduction_check"]}
print("errors:", [(e["arm"], e["R"], e["hp"], e["seed"], e["error"]) for e in errs])
print("\nEXP1 (T1 VAL, 3000 samples, learner seeds 0-2)")
print("config | chains | val bits | untrained val | Q | Q/chain | W_param | W_clamp | Wp/Q | "
      "clamped-heat frac | rms|M| vis-hid | eff (nats/(kB/sample)) | eff/chain")
for hp in ("cand50", "cand39"):
    for arm, Rr in (("A1_onebody", None), ("A1_replica", 1), ("A1_replica", 4), ("A1_replica", 32)):
        rows = [r for r in R if r["exp"] == 1 and r["arm"] == arm and r["R"] == Rr and r["hp"] == hp]
        if not rows:
            continue
        ch = rows[0]["ledger"]["n_chains"]
        Q = np.array([r["ledger"]["Q_bath"] for r in rows])
        b = np.array([r["val_bits"] for r in rows])
        s = {"chains": ch, "val_bits": ms(b), "val_untrained": ms([r["val_bits_untrained"] for r in rows]),
             "Q": ms(Q), "Q_per_chain": ms(Q / ch),
             "W_param": ms([r["ledger"]["W_param"] for r in rows]),
             "W_clamp": ms([r["ledger"]["W_clamp"] for r in rows]),
             "Wp_over_Q": ms([r["ledger"]["W_param"] / r["ledger"]["Q_bath"] for r in rows]),
             "clamped_frac": ms([r["ledger"]["Q_by_tag"].get("clamped", 0) / r["ledger"]["Q_bath"] for r in rows]),
             "rms_M_vishid": ms([r["couplings"]["rms_abs_M_vishid"] for r in rows]),
             "rms_M_all": ms([r["couplings"]["rms_abs_M_all"] for r in rows]),
             "eff": ms(b * LN2 / (Q / 3000)), "eff_per_chain": ms(b * LN2 / (Q / 3000 / ch)),
             "closure_rel_max": max(r["ledger"]["closure_rel"] for r in rows),
             "per_seed": [(r["seed"], r["val_bits"], r["ledger"]["Q_bath"]) for r in rows]}
        key = f"{arm}{'' if Rr is None else '_R' + str(Rr)}@{hp}"
        out["exp1"][key] = s
        f = lambda x, p=3: f"{x[0]:.{p}f} ± {x[1]:.{p}f}"
        g = lambda x: f"{x[0]:.3g} ± {x[1]:.2g}"
        print(f"{key} | {ch} | {f(s['val_bits'])} | {f(s['val_untrained'])} | {g(s['Q'])} | {g(s['Q_per_chain'])} | "
              f"{g(s['W_param'])} | {g(s['W_clamp'])} | {f(s['Wp_over_Q'])} | {f(s['clamped_frac'])} | "
              f"{f(s['rms_M_vishid'])} | {f(s['eff'], 4)} | {f(s['eff_per_chain'], 4)}")

print("\nEXP2 (learning on vs frozen, next 300 samples after checkpoint; T1)")
print("config | checkpoint | block | Q_on | Q_frozen | (Q_on-Q_frozen)/Q_on | Wp_on | Wc_on | Wc_frozen | Q_on per chain-sample")
for hp in ("cand39", "cand50"):
    for arm, Rr in (("A1_replica", 32), ("A1_onebody", None)):
        rows = [r for r in R if r["exp"] == 2 and r["arm"] == arm and r["R"] == Rr and r["hp"] == hp]
        if not rows:
            continue
        key = f"{arm}{'' if Rr is None else '_R' + str(Rr)}@{hp}"
        out["exp2"][key] = {}
        ch = rows[0]["ledger_after_stream"]["n_chains"]
        for ci, cp in enumerate(D["checkpoints"]):
            on = [r["rows"][ci]["on"] for r in rows]
            fr = [r["rows"][ci]["frozen"] for r in rows]
            qo = np.array([o["Q_bath"] for o in on])
            qf = np.array([o["Q_bath"] for o in fr])
            s = {"block": rows[0]["rows"][ci]["block"], "Q_on": ms(qo), "Q_frozen": ms(qf),
                 "frac_learning": ms((qo - qf) / qo), "Wp_on": ms([o["W_param"] for o in on]),
                 "Wc_on": ms([o["W_clamp"] for o in on]), "Wc_frozen": ms([o["W_clamp"] for o in fr]),
                 "Q_on_per_chain_sample": ms(qo / ch / D["M_extra"]),
                 "Q_frozen_per_chain_sample": ms(qf / ch / D["M_extra"]),
                 "rms_M_vishid_at_cp": ms([r["rows"][ci]["couplings_at_checkpoint"]["rms_abs_M_vishid"] for r in rows])}
            out["exp2"][key][str(cp)] = s
            print(f"{key} | {cp} | {s['block']} | {s['Q_on'][0]:.4g} ± {s['Q_on'][1]:.2g} | {s['Q_frozen'][0]:.4g} ± {s['Q_frozen'][1]:.2g} | "
                  f"{s['frac_learning'][0]:+.3f} ± {s['frac_learning'][1]:.3f} | {s['Wp_on'][0]:.4g} | {s['Wc_on'][0]:.4g} | {s['Wc_frozen'][0]:.4g} | "
                  f"{s['Q_on_per_chain_sample'][0]:.3f} (frozen {s['Q_frozen_per_chain_sample'][0]:.3f}) | rms|M|vh {s['rms_M_vishid_at_cp'][0]:.3f}")
print("\nreproduction check:")
for c in D["reproduction_check"]["rows"]:
    print("  ", c)
json.dump(out, open(os.path.join(HERE, "diag_summary.json"), "w"), indent=1)
