# 11.308 judge, second part (run by judge_edge.py in its own namespace): the stored end states of 11.304 as fixed
# patterns, the time-stepped lattice, and the summary.
Aw_side = {24: keep[24][0][0][1], 48: keep[48][0][0][1], 64: curve(U[64]["x"], U[64]["C"])[1]}
fl = {}
for n in names:
    if not n.startswith("F_"):
        continue
    run = n[2:]
    j, meta, zz = load(OUT, n), json.load(open(os.path.join(RUNS, run + ".json"))), np.load(os.path.join(RUNS, run + ".npz"))
    L, T = meta["L"], meta["T"]
    allk = np.concatenate([zz["Kx"].ravel(), zz["Ky"].ravel()])
    G, Gse = stat([A(1.0) for _, A in draws(j["x"], j["S"], j["Sse"], rng, 60)])
    fl[run] = dict(cell=re.sub(r"_s\d+$", "", run), L=L, fr=round(T / 1.3702, 4), weak=float(np.mean(allk < 0.75)),
                   D=G - float(Aw_side[L](1.5 / T)), se=Gse,
                   budget_ok=abs(j["d"]["sum_K2"] * T * T / (2 * L * L * 2.25) - 1.0) < 1e-6)


def group(cells, gathered):
    v = [f for f in fl.values() if f["cell"] in cells and (f["weak"] >= 0.02) == gathered]
    if not v:
        return None
    d = np.array([f["D"] for f in v])
    se = max(float(np.sqrt(np.mean([f["se"] ** 2 for f in v]) / len(v))), float(d.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else 0.0)
    return float(d.mean()), se, len(v), float(np.mean([f["weak"] for f in v]))


def versus(a, b):
    return (a[0] - b[0], float(np.hypot(a[1], b[1]))) if a and b else (float("nan"), float("nan"))


print(f"\nstored end states as fixed patterns: log Z minus the ideal whole lattice's, same side and temperature "
      f"(total held as registered in {sum(f['budget_ok'] for f in fl.values())} of {len(fl)})")
for cell in sorted({f["cell"] for f in fl.values()}):
    for gath in (False, True):
        g = group([cell], gath)
        if g:
            print(f"  {cell} {'gathered' if gath else 'whole'}: {g[0]:+.2f} +- {g[1]:.2f} ({g[2]} states, weak share {g[3]:.3f})")
pen24 = group(["S_L24_f1.00", "S_L24_long8_f1.00"], False)
c1g, c1w = group(["S_L24_f1.08", "S_L24_long8_f1.08"], True), group(["S_L24_f1.08", "S_L24_long8_f1.08"], False)
d1 = versus(c1g, c1w or pen24)
say("E-CAL1", d1[0] > 3 * d1[1], f"side 24 at 1.08, gathered end states minus whole ones"
    f"{'' if c1w else ' (none whole there: the whole end states at 1.00 stand in)'}: {d1[0]:+.2f} +- {d1[1]:.2f}")
c2g, c2w = group(["S_L48_f1.04", "S_L48_long4_f1.04"], True), group(["S_L48_f1.04", "S_L48_long4_f1.04"], False)
d2 = versus(c2g, c2w or group(["S_L48_f1.00"], False))
say("E-CAL2", d2[0] > 3 * d2[1], f"side 48 at 1.04, gathered end states minus whole ones: {d2[0]:+.2f} +- {d2[1]:.2f}")
d3 = versus(group(["S_L64_f1.04"], True), group(["S_L64_f1.00"], False))
print(f"  (not a line) side 64: gathered end states at 1.04 against the ideal whole lattice, minus the same for whole "
      f"end states at 1.00: {d3[0]:+.2f} +- {d3[1]:.2f}")
three = {"whole": pen24, "p31": group(["S_L24_coolfloor_p31_f1.00"], True), "p32": group(["S_L24_coolfloor_p32_f1.00"], True)}
txt = "; ".join(f"{k}: {v[0]:+.2f} +- {v[1]:.2f} (weak {v[3]:.3f})" if v else f"{k}: none" for k, v in three.items())
va, vb = versus(three["whole"], three["p31"]), versus(three["whole"], three["p32"])
say("E-THREE", va[0] > 3 * va[1] and vb[0] > 3 * vb[1], "side 24 at 1.00, three kinds of end state: " + txt)

# ---- the time-stepped lattice (dt 0.02, the learning runs' step): the same construction along its own coupling
ok, txt = True, []
for f in ("0.92", "1.00", "1.08"):
    j = load(OUT, f"D64_f{f}")
    dr = draws(j["x"], j["C"] / 8192.0, j["Cse"] / 8192.0, rng)
    ks = stat([root(lambda k, sp=sp, A=A: k * sp(k) - 2.0 * A(k), 0.9, 2.55) for sp, A in dr])
    kp = stat([root(lambda k, sp=sp: k * sp(k, 1) - sp(k), 0.6, 2.4) for sp, _ in dr])
    b = float(f) * 1.5 / ks[0]
    ok &= inside(b, PRED["E-DT"])
    txt.append(f"at {f}: body at {b:.4f} of its own edge (+- {b * ks[1] / ks[0]:.4f}); the whole lattice at coupling 1.5 "
               f"loses stability when 1.5 < {kp[0]:.3f} +- {kp[1]:.3f}")
say("E-DT", ok, "; ".join(txt) + f"; allowed {PRED['E-DT']}")

ctl = [k for k in verd if k.startswith("E-C") and not k.startswith("E-CAL") and not k.startswith("E-CROSS")]
lines = [k for k in verd if k not in ctl]
print(f"\ncontrols: {sum(verd[k] for k in ctl)} of {len(ctl)} hold. lines: {sum(verd[k] for k in lines)} of {len(lines)} hold; "
      f"failing: {[k for k in lines if not verd[k]] or 'none'}")
if not all(verd[k] for k in ctl) or not (verd["E-CAL1"] and verd["E-CAL-IDEAL"]):
    print("A control or a calibration line fails: by the registration this comparison says nothing about the edge.")
else:
    e24, e48, e96 = box[(24, 1.00)][0], box[(48, 1.00)][0], box[(96, 1.00)][0]
    print(f"At the edge (1.00): side 24 {e24}, side 48 {e48}, side 96 {e96}; in the bulk the gathered state is the higher "
          f"one above {bs[128][0]:.3f} of the edge.")
