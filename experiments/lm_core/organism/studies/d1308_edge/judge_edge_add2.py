# 11.308 addendum judge, second part (run by judge_edge_add.py in its own namespace).
e24, e96 = box[(24, 1.00)], box[(96, 1.00)]
say("E-EDGE24a", "HOLDS" if e24[0] == PRED["E-EDGE24"] else ("NOT SEPARATED" if e24[0] == "not separated" else "FAILS"),
    f"side 24 at exact 1.00: {e24[0]}" + (f"; at the map of nominal 1.00 ({MAPF[1.00]}): {box[(24, MAPF[1.00])][0]}" if MAPF else ""))
say("E-EDGE96a", "HOLDS" if e96[0] == PRED["E-EDGE96"] else ("NOT SEPARATED" if e96[0] == "not separated" else "FAILS"),
    f"side 96 at exact 1.00: {e96[0]}, {e96[1]} rows, {e96[2]:+.2f} +- {e96[3]:.2f}; at 0.9775: {box[(96, 0.9775)][0]}"
    + (f"; at the map of nominal 1.00 ({MAPF[1.00]}): {box[(96, MAPF[1.00])][0]}, {box[(96, MAPF[1.00])][2]:+.2f} +- {box[(96, MAPF[1.00])][3]:.2f}" if MAPF else ""))
if MAPF:
    hi, lo = box[(24, MAPF[1.08])], box[(24, MAPF[0.84])]
    st = "HOLDS" if hi[0] == "gathered" and lo[0] == "whole" else ("NOT SEPARATED" if "not separated" in (hi[0], lo[0]) else "FAILS")
    say("E-CAL-IDEALa", st, f"side 24 at the map of nominal 1.08 ({MAPF[1.08]}): {hi[0]}, {hi[2]:+.2f} +- {hi[3]:.2f}; of 0.84 ({MAPF[0.84]}): {lo[0]}")
    ok, txt = True, []
    for f in (0.92, 1.00, 1.04, 1.08):
        a, b = PRED["E-WIDTH"][f"{f:.2f}"]
        rows, rows2 = box[(24, MAPF[f])][1], box[(24, MAPF[f])][4]
        ok &= a - 2 <= rows <= b + 2
        txt.append(f"{f}: {rows} rows (two free rows or more: {rows2}) against the stored {a} to {b}")
    say("E-WIDTHa", "HOLDS" if ok else "FAILS", "at the mapped fractions, scored whatever the box's state; " + "; ".join(txt))
else:
    say("E-CAL-IDEALa", "NOT ASSESSABLE", "no map")
    say("E-WIDTHa", "NOT ASSESSABLE", "no map")
b, fsn = NUM["b_star"], NUM["f_spin"]
f128 = fac.get(128, 1.0)
say("E-BULKa", three(b[0] - 3 * b[1] * f128, b[0] + 3 * b[1] * f128, PRED["E-BULK"]), f"{b[0]:.4f} +- {b[1] * f128:.4f} against {PRED['E-BULK']}")
say("E-SPINa", three(fsn[0] - 3 * fsn[1] * f128, fsn[0] + 3 * fsn[1] * f128, PRED["E-SPIN"]), f"{fsn[0]:.4f} +- {fsn[1] * f128:.4f} against {PRED['E-SPIN']}")

# ---- the model's crossing side with its resampled range, the model against the direct boxes, the periodic term
xg = np.linspace(0.05, 1.9, 75)
w96 = [m for m in keep[96][1] if 8 <= m <= 48]


def g_curve(k):
    gs = [(keep[96][1][m][k][1](xg) - (2 * (96 - m) - 1) * 96 * dU[k][1](xg)) / 192.0 for m in w96]
    return CubicSpline(xg, np.mean(gs, axis=0))


c100 = [model_cross(dU[k][1], g_curve(k), 1.00) for k in range(0, 41)]
say("E-CROSSa", three(min(c100), max(c100), PRED["E-CROSS"]) if np.isfinite(max(c100)) else ("FAILS" if not np.isfinite(min(c100)) else "NOT SEPARATED"),
    f"model value {c100[0]}, over 40 resamplings {min(c100)} to {max(c100)}, against {PRED['E-CROSS']} (an upper estimate: ideal bands with unrelaxed edges)")
g0, agree, tot = g_curve(0), 0, 0
for L in (24, 48, 96):
    for fr in FRS:
        x = XE / fr
        dm = max(2.0 * L * L * ((1 - (2 * m + 1) / (2.0 * L)) * dU[0][1](x / np.sqrt(1 - (2 * m + 1) / (2.0 * L))) - dU[0][1](x))
                 + 2.0 * L * g0(x / np.sqrt(1 - (2 * m + 1) / (2.0 * L))) for m in keep[L][1] if x / np.sqrt(1 - (2 * m + 1) / (2.0 * L)) <= 1.9)
        if box[(L, fr)][0] != "not separated":
            tot += 1
            agree += (dm > 0) == (box[(L, fr)][0] == "gathered")
print(f"model against the direct boxes: the same state in {agree} of {tot} separated cells; the periodic lattice's own term "
      + "; ".join(f"side {L}: {float(keep[L][0][0][1](XE) - 2.0 * L * L * dU[0][1](XE)):+.2f}" for L in (24, 48, 96)) + " (log Z of the whole lattice at the edge minus the bulk value)")

# ---- stored end states with pooled errors; a state is gathered when its weak share is 0.02 or more
Aw_side = {24: keep[24][0][0][1], 48: keep[48][0][0][1], 64: curve(load(OUT, "U64")["x"], load(OUT, "U64")["C"])[1]}
fl = {}
for n in names:
    if n.startswith("F_") or n.startswith("RA_"):
        run = n[2:] if n.startswith("F_") else n[3:]
        j, meta = load(OUT, n), json.load(open(os.path.join(RUNS, run + ".json")))
        L, T = meta["L"], meta["T"]
        dr = draws(j["x"], j["S"], j["Sse"] * fac.get("F" + str(L), 1.0), rng, 60)
        G = stat([A(1.0) for _, A in dr])
        zz = np.load(os.path.join(RUNS, run + ".npz"))
        weak = float(np.mean(np.concatenate([zz["Kx"].ravel(), zz["Ky"].ravel()]) < 0.75))
        fl[n] = dict(run=run, cell=re.sub(r"_s\d+$", "", run), L=L, T=T, weak=weak, D=G[0] - float(Aw_side[L](1.5 / T)), se=G[1],
                     Dmap=(float(dr[0][1](1.0 / smap)) - float(Aw_side[L](1.5 / (T * smap)))) if ok_map else float("nan"))
pool = {}
for L in (24, 48, 64):
    num = den = 0.0
    for cell in {f["cell"] for k, f in fl.items() if k.startswith("F_") and f["L"] == L}:
        for g in (False, True):
            d = [f["D"] for k, f in fl.items() if k.startswith("F_") and f["cell"] == cell and (f["weak"] >= 0.02) == g]
            if len(d) >= 2:
                num, den = num + (len(d) - 1) * np.var(d, ddof=1), den + len(d) - 1
    pool[L] = float(np.sqrt(num / den)) if den > 0 else float("nan")


def group(cells, gathered):
    v = [f for k, f in fl.items() if k.startswith("F_") and f["cell"] in cells and (f["weak"] >= 0.02) == gathered]
    if not v:
        return None
    return float(np.mean([f["D"] for f in v])), max(float(np.sqrt(np.mean([f["se"] ** 2 for f in v]) / len(v))), pool[v[0]["L"]] / np.sqrt(len(v))), len(v)


def versus(a, b):
    return (a[0] - b[0], float(np.hypot(a[1], b[1]))) if a and b else (float("nan"), float("nan"))


print(f"\nstored end states: pooled spread of one state within its cell, sides 24, 48, 64: {pool[24]:.2f}, {pool[48]:.2f}, {pool[64]:.2f}")
d1 = versus(group(["S_L24_f1.08", "S_L24_long8_f1.08"], True), group(["S_L24_f1.08", "S_L24_long8_f1.08"], False))
say("E-CAL1a", sep(*d1), f"side 24 at 1.08, gathered minus whole end states: {d1[0]:+.2f} +- {d1[1]:.2f}")
d2 = versus(group(["S_L48_f1.04", "S_L48_long4_f1.04"], True), group(["S_L48_f1.04", "S_L48_long4_f1.04"], False))
say("E-CAL2a", sep(*d2), f"side 48 at 1.04, gathered minus whole end states: {d2[0]:+.2f} +- {d2[1]:.2f}")
wh = group(["S_L24_f1.00", "S_L24_long8_f1.00"], False)
va, vb = versus(wh, group(["S_L24_coolfloor_p31_f1.00"], True)), versus(wh, group(["S_L24_coolfloor_p32_f1.00"], True))
st = "NOT ASSESSABLE" if "NOT ASSESSABLE" in (sep(*va), sep(*vb)) else ("HOLDS" if sep(*va) == sep(*vb) == "HOLDS" else ("FAILS" if "FAILS" in (sep(*va), sep(*vb)) else "NOT SEPARATED"))
say("E-THREEa", st, f"side 24 at 1.00: whole minus the holes state {va[0]:+.2f} +- {va[1]:.2f}; whole minus the band state {vb[0]:+.2f} +- {vb[1]:.2f}")
print("row-averaged stored bands (the band the rule made, without its jitter), log Z minus the ideal whole lattice's:")
for n in sorted(k for k in fl if k.startswith("RA_")):
    f, raw = fl[n], fl["F_" + fl[n]["run"]]
    rows = raw["weak"] * 48.0
    m = int(round((rows - 1) / 2))
    ideal = box_delta(keep[24][0][0][1], keep[24][1][m][0][1], 24, m, f["T"] / 1.3702) if 0 <= m <= 12 else float("nan")
    print(f"  {f['run']}: {rows:.2f} rows; stored state {raw['D']:+.2f}; row-averaged {f['D']:+.2f} +- {f['se']:.2f} (at the mapped temperature {f['Dmap']:+.2f}); "
          f"ideal band of {2 * m + 1} rows {ideal:+.2f}; jitter costs {f['D'] - raw['D']:+.2f}, the relaxed profile gains {f['D'] - ideal:+.2f}")
print("\namended verdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
gate = all(verd.get(k) == "HOLDS" for k in ("E-C7", "E-C5b", "E-CAL-IDEALa", "E-CAL1a", "E-CAL2a"))
print("calibration as amended (E-C7, E-C5b, E-CAL-IDEALa, E-CAL1a, E-CAL2a all hold): " + ("yes" if gate else "NO"))
