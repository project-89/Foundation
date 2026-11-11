"""11.227: the report of the key-step pass (passive: reads key_step.py's *.steps.npz, runs nothing).
usage: key_step_report.py OUT_JSON PREFIX [PREFIX ...]      (the organisms named are pooled)
A home QUALIFIES when its own cue is a filler, its trace size at the start of the pass is between N_LO and N_HI
hearings, and the pass gave it at least MIN_WINDOWS tuning windows on its own cue. For the qualifying homes, pooled:
  H     the hearings the pass added to their traces (sum of the trace sizes' changes, in hearings)
  G_w   the change of r at learning writes, per hearing            (the hypothesis: 3 rho)
  G_t   the change of r at tuning windows, per hearing             (a running mean: -2 r / n + a / n^2)
  G_o   the change of r found outside both, per hearing            (nothing else should move a key)
The lines W1 to W6 are DESIGN 11.227's, with RHO and A the wear law's (11.225 follow-up), fixed before the pass."""
import json
import os
import sys

import numpy as np

RHO, A = 2.572e-5, 1.01
# 11.227's values; the environment overrides serve the smoke (KS_MIN_WINDOWS=1) and the described group above the
# law's range (KS_N_LO, KS_N_HI). The judged report is run without them.
N_LO, N_HI = float(os.environ.get("KS_N_LO", 2000.0)), float(os.environ.get("KS_N_HI", 14000.0))
MIN_WINDOWS = int(os.environ.get("KS_MIN_WINDOWS", 100))


def one(prefix):
    z = np.load(prefix + ".steps.npz", allow_pickle=True)
    I = dict(zip([str(k) for k in z["int_names"]], z["ints"].T))
    F = dict(zip([str(k) for k in z["float_names"]], z["floats"].T))
    K, start, end = int(z["K"]), z["start"], z["end"]
    dr, dn = F["r1"] - F["r0"], F["n1"] - F["n0"]
    own_ev = I["cue"] == I["own"]
    # the running mean's prediction for one window: the trace takes an increment whose along-cue part is the measured
    # one and whose off-cue part has A times that power and no lasting product with the off-cue part already there
    with np.errstate(all="ignore"):
        pred = ((F["to0"] + A * F["ia2"]) / (F["ta0"] + F["ia2"] + 2.0 * F["align"] * np.sqrt(F["ta0"] * F["ia2"]))
                - F["to0"] / F["ta0"])
    homes = []
    for s, e in zip(start, end):
        h, q = int(s[0]), int(s[1])
        m = I["home"] == h
        t, w, o = m & (I["kind"] == 0), m & (I["kind"] == 1), m & (I["kind"] == 2)
        role = "context" if q < K else ("target" if q < K + 2 else "filler")
        row = {"prefix": prefix.split("/")[-1], "home": h, "own": q, "role": role, "n": float(s[2]), "r_start": float(s[5]),
               "r_end": float(e[5]), "book": float(s[5] + np.nansum(dr[m]) - e[5]), "dn": float(np.nansum(dn[m])),
               "windows_own": int((t & own_ev).sum()), "windows_foreign": int((t & ~own_ev).sum()),
               "writes_own": int((w & own_ev).sum()), "writes_foreign": int((w & ~own_ev).sum()), "others": int(o.sum()),
               "dr_tune_own": float(np.nansum(dr[t & own_ev])), "dr_tune_foreign": float(np.nansum(dr[t & ~own_ev])),
               "dr_write_own": float(np.nansum(dr[w & own_ev])), "dr_write_foreign": float(np.nansum(dr[w & ~own_ev])),
               "dr_other": float(np.nansum(dr[o])), "pred_tune_own": float(np.nansum(pred[t & own_ev])),
               "dn_tune_own": float(np.nansum(dn[t & own_ev])),
               "step_own": float(np.nansum((F["d2"] / F["a0"])[w & own_ev])),
               "step_foreign": float(np.nansum((F["d2"] / F["a0"])[w & ~own_ev]))}
        row["qualifies"] = bool(role == "filler" and N_LO <= row["n"] <= N_HI and row["windows_own"] >= MIN_WINDOWS)
        homes.append(row)
    return homes, I, F, own_ev


def med(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return float(np.median(x)) if len(x) else float("nan")


def main():
    out, prefixes = sys.argv[1], sys.argv[2:]
    homes, desc = [], {k: [] for k in ("along_p", "hidden_own", "sizes_own", "span_own", "span_foreign", "cos12",
                                       "gain", "quad", "ia2", "io2", "dn_win", "align")}
    for p in prefixes:
        hs, I, F, own_ev = one(p)
        homes += hs
        q = np.isin(I["home"], [h["home"] for h in hs if h["qualifies"]])
        w, t = q & (I["kind"] == 1), q & (I["kind"] == 0)
        for key, sel, col in (("along_p", w & own_ev, "along_p"), ("hidden_own", w & own_ev, "hidden"),
                              ("sizes_own", w & own_ev, "sizes"), ("span_own", w & own_ev, "span"),
                              ("span_foreign", w & ~own_ev, "span"), ("cos12", w & own_ev, "cos12"),
                              ("gain", w & own_ev, "gain"), ("quad", w & own_ev, "quad"), ("ia2", t & own_ev, "ia2"),
                              ("io2", t & own_ev, "io2"), ("align", t & own_ev, "align")):
            desc[key] += list(F[col][sel])
        desc["dn_win"] += list((F["n1"] - F["n0"])[t & own_ev])
    Q = [h for h in homes if h["qualifies"]]
    book = max(abs(h["book"]) for h in homes)
    print(f"range {N_LO:.0f} to {N_HI:.0f} hearings, at least {MIN_WINDOWS} own-cue windows; books close within {book:.3g}")
    if not Q:
        json.dump({"prefixes": prefixes, "pooled": {"homes": 0, "book_max": book}, "homes": homes}, open(out, "w"), indent=1)
        print("no home qualifies")
        return
    S = lambda k, rows=None: float(sum(h[k] for h in (Q if rows is None else rows)))
    H = S("dn")
    G_w, G_t, G_o = (S("dr_write_own") + S("dr_write_foreign")) / H, (S("dr_tune_own") + S("dr_tune_foreign")) / H, S("dr_other") / H
    v = {"H": H, "homes": len(Q), "G_w": G_w, "G_t": G_t, "G_o": G_o, "rho": RHO, "a": A,
         "book_max": max(abs(h["book"]) for h in homes),
         "W1_ratio": S("dr_tune_own") / S("pred_tune_own"), "W2_ratio": G_w / (3 * RHO), "W3_ratio": abs(G_o) / (3 * RHO),
         "W4_ratio": (G_w + G_t + G_o) / RHO,
         "W5_ratio": (S("dr_write_own") + S("dr_write_foreign")) / (S("step_own") + S("step_foreign")),
         "W6_median_along_p": med(desc["along_p"])}
    v["lines"] = {"W-C2 bookkeeping (events add up to the pass's change, 1e-9)": v["book_max"] <= 1e-9,
                  "W1 window cleans as a running mean [0.7, 1.3]": 0.7 <= v["W1_ratio"] <= 1.3,
                  "W2 write wears by 3 rho per hearing [0.5, 2.0]": 0.5 <= v["W2_ratio"] <= 2.0,
                  "W3 nothing else moves the key (<= 0.1 of 3 rho)": v["W3_ratio"] <= 0.1,
                  "W4 each home's drift is rho [0.5, 2.0]": 0.5 <= v["W4_ratio"] <= 2.0,
                  "W5 a walk: change / step power [0.5, 1.5]": 0.5 <= v["W5_ratio"] <= 1.5,
                  "W6 step along the presented pattern (median >= 0.5)": v["W6_median_along_p"] >= 0.5}
    gain = S("step_own") + S("step_foreign")
    v["described"] = {"sizes share, own-cue writes (median)": med(desc["sizes_own"]),
                      "hidden senses' share, own-cue writes (median)": med(desc["hidden_own"]),
                      "span share, own-cue writes (median)": med(desc["span_own"]),
                      "span share, foreign-cue writes (median)": med(desc["span_foreign"]),
                      "share of the writes' step power from foreign-cue writes": S("step_foreign") / gain if gain else None,
                      "writes per own-cue window": (S("writes_own") + S("writes_foreign")) / max(S("windows_own"), 1),
                      "foreign-cue windows per own-cue window": S("windows_foreign") / max(S("windows_own"), 1),
                      "G_t from foreign-cue windows": S("dr_tune_foreign") / H,
                      "the windows' own off-cue share, sum io2 / sum ia2": float(np.nansum(desc["io2"]) / np.nansum(desc["ia2"])),
                      "hearings per window (mean)": float(np.nanmean(desc["dn_win"])) if desc["dn_win"] else None,
                      "the two rows' steps alike, cos12 (median)": med(desc["cos12"]),
                      "write's gain along the key: mean, sd": [float(np.nanmean(desc["gain"])), float(np.nanstd(desc["gain"]))],
                      "write's turn of the key (quadrature): mean, sd": [float(np.nanmean(desc["quad"])), float(np.nanstd(desc["quad"]))],
                      "step power per write, d2 / a0 (mean)": gain / max(S("writes_own") + S("writes_foreign"), 1)}
    json.dump({"prefixes": prefixes, "pooled": v, "homes": homes}, open(out, "w"), indent=1)
    print(f"qualifying homes {len(Q)} of {len(homes)}; hearings added H = {H:.1f}")
    print(f"per hearing: G_w {G_w:+.3e}  G_t {G_t:+.3e}  G_o {G_o:+.3e}  sum {G_w + G_t + G_o:+.3e}   (rho {RHO:.3e}, 3 rho {3 * RHO:.3e})")
    for k in ("book_max", "W1_ratio", "W2_ratio", "W3_ratio", "W4_ratio", "W5_ratio", "W6_median_along_p"):
        print(f"  {k:20s} {v[k]:.4g}")
    for k, ok in v["lines"].items():
        print(f"  {'HOLDS' if ok else 'FAILS'}  {k}")
    for k, x in v["described"].items():
        print(f"  described: {k}: {x}")
    print("home table (role filler): prefix home own n r_start r_end windows writes dr_write dr_tune dr_other qualifies")
    for h in sorted(homes, key=lambda h: (h["prefix"], h["n"])):
        if h["role"] == "filler":
            print(f"  {h['prefix']} {h['home']:4d} {h['own']:3d} {h['n']:9.0f} {h['r_start']:.4f} {h['r_end']:.4f} "
                  f"{h['windows_own']:5d}+{h['windows_foreign']:<4d} {h['writes_own']:5d}+{h['writes_foreign']:<4d} "
                  f"{h['dr_write_own'] + h['dr_write_foreign']:+.4f} {h['dr_tune_own'] + h['dr_tune_foreign']:+.4f} "
                  f"{h['dr_other']:+.5f} {h['qualifies']}")


if __name__ == "__main__":
    main()
