"""A passive, post hoc look (DESIGN 11.262): which term of the certificate moved between 64 back and 128 back.

Reads only the stored certificate summaries (*.json.cert.json) of the judged development cells C64d
(foundation-runs/d1215/runs64_ks) and C128d (foundation-runs/d1247/runs). Runs no organism. The certificate of
read_cert.py asks, per owner recall and per filler unit k:  H_k + kappa_k M_rec <= r_th 8 (P_rec - LIT).
"""
import glob, json, os, sys
import numpy as np

R = sys.argv[1] if len(sys.argv) > 1 else "/Users/parzival/workspace/foundation-runs"
cells = {64: sorted(glob.glob(os.path.join(R, "d1215", "runs64_ks", "C64d_*.json.cert.json"))),
         128: sorted(glob.glob(os.path.join(R, "d1247", "runs", "C128d_*.json.cert.json")))}
names = ["certified", "P5", "Pmedian", "H_max", "M95", "P_needed", "accuracy", "owners_right"]
rows = []
print("%-14s %5s %9s %6s %7s %6s %6s %8s %8s %7s" % ("run", "n", "certified", "P5", "Pmedian", "H_max", "M95", "P_needed", "accuracy", "owners"))
for depth, fs in cells.items():
    for f in fs:
        c = json.load(open(f))
        need = c["lit_threshold"] + (c["H_filler_key_max"] + c["kappa_filler_max"] * c["mouth_norm_95pct"]) / (8.0 * c["r_th"])
        v = [c["share_certified"], c["winner_power_5pct"], c["winner_power_median"], c["H_filler_key_max"],
             c["mouth_norm_95pct"], need, c["target_accuracy_replay"], c["owner_right"]]
        rows.append((depth, v, c))
        print("%-14s %5d %9.3f %6.2f %7.2f %6.2f %6.2f %8.2f %8.3f %7.3f" % ((os.path.basename(f).split(".")[0], c["owner_recalls"]) + tuple(v)))
a = np.array([v for _, v, _ in rows]); d = np.array([k for k, _, _ in rows])
for depth in (64, 128):
    m, s = a[d == depth].mean(0), a[d == depth].std(0, ddof=1)
    print("cell %3d back, mean (sd): " % depth + ", ".join("%s %.3f (%.3f)" % (n, x, y) for n, x, y in zip(names, m, s)))
print("128 back minus 64 back: " + ", ".join("%s %+.3f" % (n, x) for n, x in zip(names, a[d == 128].mean(0) - a[d == 64].mean(0))))
print("correlation of the certified share with, over the %d runs: " % len(a) + ", ".join("%s %+.2f" % (n, np.corrcoef(a[:, 0], a[:, i])[0, 1]) for i, n in enumerate(names) if i))
print("share of the left side that is kappa M95 (mean): %.3f" % np.mean([c["kappa_filler_max"] * c["mouth_norm_95pct"] / (c["H_filler_key_max"] + c["kappa_filler_max"] * c["mouth_norm_95pct"]) for _, _, c in rows]))
print("filler units at the bound, by run: " + " ".join(str(c["bound"]["units_at_bound"]["filler"]) for _, _, c in rows))
