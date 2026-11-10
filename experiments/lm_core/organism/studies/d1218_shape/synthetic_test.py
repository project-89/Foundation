"""Synthetic check of shape_probe's match-space measures on two made-up organisms (no organism data is read):
A, a class separator (every family home reads +a on its class's contexts and -a on the others);
B, a lookup table (a home reads +a on the contexts it serves and 0 elsewhere)."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import shape_probe as sp

rng = np.random.default_rng(7)
contexts, targets, reps = list(range(32)), [32, 33], 24
R = 128
fam = {32: list(range(0, 12)), 33: list(range(12, 26))}
cls = {}
for t in targets:
    for i, h in enumerate(fam[t]):
        cls[(t, h)] = i % 4
rows, M_A, M_B = [], [], []
for c in contexts:
    for t in targets:
        unit = [h for h in fam[t] if cls[(t, h)] == c % 4]
        w = unit[(c // 4) % len(unit)]
        for r in range(reps):
            rows.append([c, t, 0, w, 0, 1])
            a = np.zeros(R)
            b = np.zeros(R)
            for tt in targets:
                for h in fam[tt]:
                    a[h] = 0.6 if cls[(tt, h)] == c % 4 else -0.6
            b[w] = 0.6
            M_A.append(a + 0.1 * rng.standard_normal(R))
            M_B.append(b + 0.1 * rng.standard_normal(R))
rows = np.array(rows)
in_use = np.zeros(R, bool)
in_use[:40] = True
for name, M in (("A class separator", np.array(M_A)), ("B lookup table", np.array(M_B))):
    tables = sp.eval_tables(rows, M, targets, contexts, fam, cls)
    res = sp.match_space(rows, M, tables, targets, contexts, cls, in_use, np.random.default_rng(1))
    r = res[32]
    print(name)
    print("  serving homes", r["serving_homes"], "contexts per home", r["contexts_per_serving_home"])
    tr = r["triple"]["all"]
    print("  triple win/sib/stranger: %.3f %.3f %.3f  lift %.3f" % (tr["win"], tr["sib_mean"], tr["oth_mean"], tr["sibling_lift"]))
    print("  class share measured %.3f split-half %.3f winners %.3f" % (r["class_share"]["measured"], r["class_share"]["split_half"], r["class_share"]["winners_reference"]))
    s = r["spectrum_split_half"]
    print("  split-half: n above noise", s["n_above_noise"], "pr %.2f" % s["pr"], "n_above", s["n_above"], "top5", np.round(s["fractions"][:5], 3))
    print("  plain spectrum pr %.2f n_above" % r["spectrum"]["pr"], r["spectrum"]["n_above"])
    print("  winners ref pr %.2f" % r["spectrum_winners_reference"]["pr"], r["spectrum_winners_reference"]["n_above"])
    print("  distance", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r["distance"].items()})
    sx = r["simplex"]
    print("  simplex d2 per home", np.round(sx["d2_per_home"], 3), "cv %.3f" % sx["d2_per_home_cv"], "within-class d2 %.3f" % sx["within_class_d2_mean"])
    print("  shares", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r["shares"].items()})
    print("  tilings", {k: (np.round(v, 3).tolist() if not isinstance(v, int) else v) for k, v in res["tilings"].items()})
    print("  condition corr", {k: round(v, 3) for k, v in res["condition_correlation"].items()})
    print("  whole split-half n above noise", res["whole"]["spectrum_split_half"]["n_above_noise"], "pr %.2f" % res["whole"]["spectrum_split_half"]["pr"])
