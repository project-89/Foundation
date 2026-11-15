"""dry_check.py: static dry checks of judge_256.py and share.py on STAND-INS (nothing here runs an organism).
usage: python3 -B dry_check.py   (writes only under /Users/parzival/workspace/foundation-scratch/d1270_standin/)
Stand-ins: stored 128-back runs (C128d_*, C128L_*) copied as S6_256_s / S7_256_s with their JSON/law/trace fields edited as far as
the judge's identity checks need (seed, arm configuration, checkpoints 96 and 120, meta), the judge's DEPTH set to 128 for the
dry run only (the CLI never does), the readings' between-context part rescaled to chosen band shares (so every line can hold),
and for the seven-band arm a seventh band synthesized as a noisy copy of band 5. A base tree is built where all nine lines hold;
then each line is made to fail by altering the stand-in data (never the thresholds)."""
import copy, io, json, os, shutil, sys, contextlib
import numpy as np

ST = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies"
os.environ["STUDIES_DIR"] = ST
os.environ.setdefault("HISTORY_VOCAB", "16")
BUILD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BUILD)
import judge_256 as J
import share as SH

RUNS = "/Users/parzival/workspace/foundation-runs"
SA = "/Users/parzival/workspace/foundation-scratch/d1270_standin"
SRC6 = [("d1247/runs", "C128L_105_t0"), ("d1247/runs", "C128L_106_t0"), ("d1247/runs", "C128d_105_t0"), ("d1247/runs", "C128d_106_t0")]
SRC7 = [("d1247/runs", "C128d_105_t1"), ("d1247/runs", "C128d_106_t1"), ("d1247/runs", "C128d_105_t2"), ("d1247/runs", "C128d_106_t2")]
J.DEPTH = 128                                           # dry run only: the sources are 128-back runs
X, X6, X7 = J.arms()
REG = 128
rng0 = np.random.default_rng(1270)


def load_src(rel, name):
    z = np.load(f"{RUNS}/{rel}/{name}.json.trace.npz", allow_pickle=True)
    return {P: (z[f"ck{P}_reading"].astype(float), np.asarray(z[f"ck{P}_rows"])) for P in (96, 120)}


SRC = {}
for arm, srcs in ((6, SRC6), (7, SRC7)):
    for s, (rel, name) in zip(J.SEEDS, srcs):
        d = {"rel": rel, "name": name, "tr": load_src(rel, name)}
        if arm == 7:                                       # the synthesized seventh band: a noisy copy of band 5
            d["extra"] = {}
            for P in (96, 120):
                X0, rows = d["tr"][P]
                b5 = X0[:, 5 * REG:6 * REG]
                noise = np.random.default_rng(1000 * s + P).normal(size=b5.shape) * 0.3 * b5.std()
                d["tr"][P] = (np.concatenate([X0, b5 + noise], axis=1), rows)
        SRC[(arm, s)] = d


def btw_split(X, ctx):
    return SH.split(X, ctx)


def tune(X, ctx, target, nb, iters=8):
    """Factors f_b on each band's between-context part (X_b -> X_b - (1 - f_b)(M_c - mu)) so that the band's between share is
    the target; returns the factors."""
    mu = X.mean(axis=0)
    M = np.zeros_like(X)
    for c in np.unique(ctx):
        M[ctx == c] = X[ctx == c].mean(axis=0) - mu
    f = np.ones(nb)
    for _ in range(iters):
        Y = X.copy()
        for b in range(nb):
            sl = slice(b * REG, (b + 1) * REG)
            Y[:, sl] = X[:, sl] - (1 - f[b]) * M[:, sl]
        btw, tot = btw_split(Y, ctx)
        cur = np.array([btw[b * REG:(b + 1) * REG].sum() / tot for b in range(nb)])
        f = f * np.sqrt(np.maximum(target, 1e-9) / np.maximum(cur, 1e-12))
    return f, M


def apply(X, M, f, nb):
    Y = X.copy()
    for b in range(nb):
        sl = slice(b * REG, (b + 1) * REG)
        Y[:, sl] = X[:, sl] - (1 - f[b]) * M[:, sl]
    return Y


def band_targets(arm, w5=0.22, w4=0.004, w6=0.20, pw=None):
    """target between shares: weight w_b * power share * 7/8 (power share ~ 1/nb)."""
    nb = 6 if arm == 6 else 7
    t = np.full(nb, 0.0001)
    t[4] = w4 * (1.0 / nb) * 7 / 8
    t[5] = w5 * (1.0 / nb) * 7 / 8
    if nb == 7:
        t[6] = w6 * (1.0 / nb) * 7 / 8
    return t


def default_spec():
    spec = {}
    for arm in (6, 7):
        for i, s in enumerate(J.SEEDS):
            n = f"S{arm}_256_{s}"
            spec[n] = {"arm": arm, "seed": s, "targets": band_targets(arm), "acc96": (0.40 if arm == 6 else 0.60) + 0.01 * i,
                       "acc120": (0.50 if arm == 6 else 0.74) + 0.01 * i, "wear": 0.0005, "mods": {}}
    return spec


def write_tree(dst, spec, log_ok=True, verdicts=None, snap="run-e26a50dc3"):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(f"{dst}/runs"); os.makedirs(f"{dst}/smoke")
    gone = [n for n, sp in spec.items() if sp.get("gone")]
    if gone:
        open(f"{dst}/failed_runs.txt", "w").write("\n".join(gone) + "\n")
    for n, sp in spec.items():
        if sp.get("gone"):
            continue
        arm, s = sp["arm"], sp["seed"]
        d = SRC[(arm, s)]
        rel, name = d["rel"], d["name"]
        src = f"{RUNS}/{rel}/{name}"
        o = f"{dst}/runs/{n}"
        j = json.load(open(src + ".json"))
        j["seed"] = s
        j["noise_tag"] = 0
        j["extra"] = copy.deepcopy(X6 if arm == 6 else X7)
        for k, v in sp["mods"].get("json", {}).items():
            j[k] = v
        json.dump(j, open(o + ".json", "w"))
        lw = json.load(open(src + ".json.law.json"))
        lw["seed"] = s
        lw["noise_tag"] = 0
        lw["checkpoints"] = [c for c in lw["checkpoints"] if int(c["P"]) in (96, 120)]
        for c in lw["checkpoints"]:
            P = int(c["P"])
            c["eval"]["target"] = sp["acc96"] if P == 96 else sp["acc120"]
        c96 = [c for c in lw["checkpoints"] if int(c["P"]) == 96][0]
        c120 = [c for c in lw["checkpoints"] if int(c["P"]) == 120][0]
        c120["stats"]["no_accept"] = c96["stats"]["no_accept"] + int(sp["wear"] * (c120["stats"]["searches"] - c96["stats"]["searches"]))
        for P, k, v in sp["mods"].get("law", []):
            [c for c in lw["checkpoints"] if int(c["P"]) == P][0][k] = v
        for P, k, kk, v in sp["mods"].get("lawstat", []):
            [c for c in lw["checkpoints"] if int(c["P"]) == P][0][k][kk] = v
        json.dump(lw, open(o + ".json.law.json", "w"))
        cert = json.load(open(src + ".json.cert.json"))
        for k, v in sp["mods"].get("cert", {}).items():
            cert[k] = v
        json.dump(cert, open(o + ".json.cert.json", "w"))
        nb = 6 if arm == 6 else 7
        arrays = {"meta": np.array([s, 8, J.DEPTH, 120, 0])}
        for P in (96, 120):
            X0, rows = d["tr"][P]
            f, M = tune(d["tr"][96][0], d["tr"][96][1][:, 0], sp["targets"], nb)
            arrays[f"ck{P}_reading"] = apply(X0, M if P == 96 else tune(X0, rows[:, 0], sp["targets"], nb)[1], f if P == 96 else f, nb).astype(np.float32)
            arrays[f"ck{P}_rows"] = rows
        for k, v in sp["mods"].get("trace", {}).items():
            arrays[k] = v
        np.savez(o + ".json.trace.npz", **arrays)
        if not os.path.exists(o + ".final.pkl"):
            os.symlink(src + ".final.pkl", o + ".final.pkl")
    v = {"rc0": "R-C0 HOLDS", "rc1c": "R-C1c HOLDS", "shc1": "SH-C1 HOLDS", "rc1": "K-C1 HOLDS", "lc2": "L-C2 HOLDS", "rc2": "R-C2 and B-C0 HOLD"}
    v.update(verdicts or {})
    for k, t in v.items():
        open(f"{dst}/smoke/{k}.txt", "w").write("x\n" + t + "\n")
    open(f"{dst}/snapshot.txt", "w").write(snap + "\n")
    if log_ok:
        open(f"{dst}/run_256.log", "w").write(f"2026-11-15 00:00:00 {J.START}\n2026-11-15 00:00:00 driver x\n2026-11-15 99:00:00 {J.DONE}\n")


def run_lines(dst):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = J.lines(dst)
    return rc, buf.getvalue()


def show(label, rc, text, grep=None, n=0):
    ls = text.splitlines()
    pick = [x for x in ls if any(x.startswith(g) for g in (grep or []))]
    print(f"--- {label}: exit {rc}; last line: {ls[-1] if ls else ''}")
    for x in pick:
        print("    " + x[:330])


def verdict_of(text, key):
    for x in text.splitlines():
        if x.startswith(key + " (") and (x.rstrip().endswith("HOLDS") or x.rstrip().endswith("PASSES") or "FAILS" in x or "HOLDS" in x.split(":")[-1]):
            return x
    for x in text.splitlines():
        if x.startswith(key):
            return x
    return None


def short(text, key):
    x = verdict_of(text, key)
    if x is None:
        return f"{key}: (absent)"
    tail = x[-260:] if len(x) > 260 else x
    return f"{key}: ..." + tail if len(x) > 260 else f"{key}: " + x[:400]


# ---------------------------------------------------------------- the cases
cases = []


def case(label, mut, expect, verdicts=None, log_ok=True):
    spec = default_spec()
    mut(spec)
    dst = f"{SA}/d1270_{label}"
    write_tree(dst, spec, verdicts=verdicts, log_ok=log_ok)
    rc, text = run_lines(dst)
    print(f"=== {label}: exit {rc}; expected: {expect}")
    ls = text.splitlines()
    for key in ("V256", "H-BOUND", "PHYSICS", "WEAR", "SHARE-6", "SHARE-7", "BAND-6", "BAND-7", "ARM-ACC"):
        hits = [x for x in ls if x.startswith(key)]
        if hits:
            x = hits[-1] if key == "V256" else hits[0]
            print("    " + (x if len(x) < 300 else x[:150] + " ... " + x[-110:]))
    print("    last line: " + (ls[-1] if ls else ""))
    return rc, text


def mset(spec, fn, arms=(6, 7)):
    for n, sp in spec.items():
        if sp["arm"] in arms:
            fn(n, sp)


if __name__ == "__main__":
    print("(1) share.py --check on the real stored runs")
    import subprocess
    r = subprocess.run([sys.executable, "-B", f"{BUILD}/share.py", "--check", RUNS, f"{ST}/d1266_handoff/handoff_look.out"], capture_output=True, text=True)
    print(r.stdout)
    case("BASE", lambda s: None, "every line holds")
    # V256
    def v_two(spec):
        spec["S6_256_1301"]["mods"]["law"] = [(96, "in_use", 125)]
        spec["S6_256_1302"]["mods"]["law"] = [(120, "in_use", 125)]
    case("V256_two_invalid", v_two, "V256 FAILS (2 of 4 valid)")
    def v_one(spec):
        spec["S7_256_1304"]["mods"]["law"] = [(96, "in_use", 125)]
    case("V256_one_invalid", v_one, "V256 holds, S7_256_1304 dropped, pairs 3, t 2.920")
    # H-BOUND
    case("HBOUND", lambda s: s["S6_256_1302"]["mods"].update(law=[(96, "max_answer_column", 2.4)]), "H-BOUND FAILS on S6_256_1302")
    case("HBOUND_cert", lambda s: s["S7_256_1303"]["mods"].update(cert={"bound": {"holds": False}}), "H-BOUND FAILS on S7_256_1303")
    # PHYSICS
    case("PHYSICS", lambda s: s["S7_256_1301"]["mods"].update(json={"stats": {"in_use_checked": 0}}), "PHYSICS FAILS (no in-use checks)")
    # WEAR
    def wear(spec):
        spec["S6_256_1303"]["wear"] = 0.05
    case("WEAR", wear, "WEAR FAILS on S6_256_1303")
    # SHARE-6
    def sh6lo(spec):
        mset(spec, lambda n, sp: sp.update(targets=sp["targets"] * 0.5), (6,))
    case("SHARE6_low", sh6lo, "SHARE-6 FAILS (below)")
    def sh6hi(spec):
        mset(spec, lambda n, sp: sp.update(targets=sp["targets"] * 1.8), (6,))
    case("SHARE6_high", sh6hi, "SHARE-6 FAILS (above)")
    # SHARE-7
    def sh7lo(spec):
        mset(spec, lambda n, sp: sp.update(targets=sp["targets"] * 0.6), (7,))
    case("SHARE7_low", sh7lo, "SHARE-7 FAILS (below), BAND-7 may fail with it")
    def sh7hi(spec):
        mset(spec, lambda n, sp: sp.update(targets=sp["targets"] * 1.6), (7,))
    case("SHARE7_high", sh7hi, "SHARE-7 FAILS (above)")
    # BAND-6
    def b6a(spec):
        mset(spec, lambda n, sp: sp.update(targets=band_targets(6, w5=0.06)), (6,))
    case("BAND6_band5_weak", b6a, "BAND-6 FAILS (band 5 weight)")
    def b6b(spec):
        mset(spec, lambda n, sp: sp.update(targets=band_targets(6, w4=0.12)), (6,))
    case("BAND6_band4_heavy", b6b, "BAND-6 FAILS (bands 0-4 sum)")
    # BAND-7
    def b7a(spec):
        mset(spec, lambda n, sp: sp.update(targets=band_targets(7, w6=0.05)), (7,))
    case("BAND7_band6_weak", b7a, "BAND-7 FAILS (band 6 weight)")
    def b7b(spec):
        spec["S7_256_1302"]["targets"] = spec["S7_256_1302"]["targets"] * 0.35
    case("BAND7_one_pair_not_above", b7b, "BAND-7 FAILS (s2(seven) not above on seed 1302)")
    def b7c(spec):
        mset(spec, lambda n, sp: sp.update(targets=band_targets(7, w5=0.12, w6=0.14)), (7,))
    case("BAND7_ratio_or_power", b7c, "BAND-7 FAILS or holds (s2 ratio near 1.25)")
    # ARM-ACC
    def acc_bad(spec):
        mset(spec, lambda n, sp: sp.update(acc120=0.45 + 0.01 * J.SEEDS.index(sp["seed"])), (7,))
    case("ARMACC_no_gain", acc_bad, "ARM-ACC FAILS (difference about 0)")
    def acc_noisy(spec):
        for s, v in zip(J.SEEDS, (0.52, 0.99, 0.55, 0.50)):
            spec[f"S7_256_{s}"]["acc120"] = v
    case("ARMACC_noisy", acc_noisy, "ARM-ACC FAILS (mean positive, lower limit below 0)")
    def acc_two_pairs(spec):
        spec["S6_256_1301"]["mods"]["law"] = [(96, "in_use", 125)]
        spec["S7_256_1302"]["mods"]["law"] = [(96, "in_use", 125)]
    case("ARMACC_two_pairs", acc_two_pairs, "ARM-ACC not judged (2 pairs); V256 holds with 3 and 3")
    case("FAILED_RUN_listed_files_absent", lambda s: s["S7_256_1303"].update(gone=True), "run named, V256 holds with 3 valid of 4 in that arm, final line reached")
    def two_failed(spec):
        spec["S6_256_1302"]["gone"] = True; spec["S6_256_1303"]["gone"] = True
    case("FAILED_RUNS_two_in_one_arm", two_failed, "V256 FAILS (2 valid of 4)")
    def no_pair(spec):
        for i in (0, 1):
            spec[f"S6_256_130{i+1}"]["mods"]["law"] = [(96, "in_use", 125)]
            spec[f"S7_256_130{i+3}"]["mods"]["law"] = [(96, "in_use", 125)]
    case("BAND7_no_valid_pair", no_pair, "V256 fails (2 valid per arm): not reached")
    # controls
    case("CTRL_lc2_fails", lambda s: None, "a control fails: lines not read", verdicts={"lc2": "L-C2 FAILS"})
    case("CTRL_records_depth", lambda s: s["S6_256_1301"]["mods"].update(json={"depth": 64}), "R-C3 FAILS: lines not read")
    # refusal
    spec = default_spec()
    write_tree(f"{SA}/d1270_nolog", spec, log_ok=False)
    open(f"{SA}/d1270_nolog/run_256.log", "w").write(f"x {J.START}\n")
    rc, text = run_lines(f"{SA}/d1270_nolog")
    print(f"=== refusal without '11.270 done': exit {rc}: {text.strip()}")
