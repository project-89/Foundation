"""rung128 scratch (2026-11-12): judge_128.py on stand-ins, passively. No organism is run.
Layout: scratch/studies/{d1247_rung128 -> the deliverables, d1215_homeostasis and d1213_law -> the worktree's (read
only)}, so the judge finds judge_c6s.py as it will inside a snapshot. Every subprocess runs with PYTHONDONTWRITEBYTECODE.
1. lines --dry on the six C64d runs standing in for C128d (and C64d_{s}_t0 for the lever pair): the 64-back files read
   through every line; R-C3 must FAIL (they record 64 back); the band shares must reproduce bands.out's C64d line.
2. lines without --dry on the same: a control fails, no line is read, exit 0.
3. "re-recorded" stand-ins: C64d copies whose depth records say 128 (JSON, law, cert, meta, fillers): every control
   holds without --dry; then altered copies move M120 through every region of the outcome table, break V128,
   H-BOUND128, the band order, and remove a file.
4. smoke on a synthetic S128 built from C64d_105_t0's records, then one alteration per check.
usage: python3 -B test_judge.py [1] [3] [4] > test_judge_N.out   (parts 1+2, 3 and 4; part 1 builds the layout)
The folder scratch/tests/ it builds holds stand-ins named C128d_* and C128L_* (links to C64d files, and copies of them
re-recorded as 128 back). It was removed after the recorded run (test_judge_1.out, _3.out, _4.out) so that no search
for 128-back runs can mistake a stand-in for a run; remove it again after any rerun."""
import copy
import json
import os
import shutil
import subprocess
import sys

import numpy as np

S = os.path.dirname(os.path.abspath(__file__))
DELIV = os.path.dirname(S)
WT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies"
C64 = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
T = os.path.join(S, "tests")
STUD = os.path.join(T, "studies")
JUDGE = os.path.join(STUD, "d1247_rung128", "judge_128.py")
PY = sys.executable
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
SEEDS, PATHS = (105, 106), (0, 1, 2)
RESULTS = []


def run(*args):
    r = subprocess.run([PY, "-B", JUDGE] + list(args), capture_output=True, text=True, env=ENV)
    return r.returncode, r.stdout + r.stderr


def expect(label, cond, text=""):
    RESULTS.append((label, bool(cond)))
    print(f"[{'PASS' if cond else 'FAIL'}] {label}")
    if not cond and text:
        print("      " + text[-1200:].replace("\n", "\n      "))


def line_with(text, key):
    return [x for x in text.splitlines() if key in x]


def setup():
    if os.path.exists(T):
        shutil.rmtree(T)
    os.makedirs(STUD)
    os.makedirs(os.path.join(STUD, "d1247_rung128"))      # a real folder (".." must stay in studies), its files linked
    for f in ("judge_128.py", "fcxp0ks_r128.json", "run_probe.py", "run_128.sh"):
        os.symlink(os.path.join(DELIV, f), os.path.join(STUD, "d1247_rung128", f))
    os.symlink(os.path.join(WT, "d1215_homeostasis"), os.path.join(STUD, "d1215_homeostasis"))
    os.symlink(os.path.join(WT, "d1213_law"), os.path.join(STUD, "d1213_law"))


def control_files(d, rc2="R-C2 HOLDS"):
    os.makedirs(f"{d}/smoke", exist_ok=True)
    for f, t in (("rc0", "R-C0 HOLDS"), ("rc1c", "R-C1c HOLDS"), ("rc1", "K-C1 HOLDS"), ("rc2", rc2)):
        open(f"{d}/smoke/{f}.txt", "w").write("stand-in\n" + t + "\n")


EXTS = (".json", ".json.law.json", ".json.trace.npz", ".json.cert.json", ".final.pkl")


def link_standins(d):
    os.makedirs(f"{d}/runs")
    for s in SEEDS:
        for t in PATHS:
            for e in EXTS:
                os.symlink(f"{C64}/C64d_{s}_t{t}{e}", f"{d}/runs/C128d_{s}_t{t}{e}")
        for e in EXTS:
            os.symlink(f"{C64}/C64d_{s}_t0{e}", f"{d}/runs/C128L_{s}_t0{e}")
    control_files(d)


def rerecord(src_name, dst_dir, dst_name, lever=False, acc_set=None, slots=None, col=None, swap_bands=False):
    """A C64d run's files re-recorded as a 128-back run (records only; the dynamics' numbers are the 64-back run's)."""
    j = json.load(open(f"{C64}/{src_name}.json"))
    lw = json.load(open(f"{C64}/{src_name}.json.law.json"))
    cert = json.load(open(f"{C64}/{src_name}.json.cert.json"))
    z = np.load(f"{C64}/{src_name}.json.trace.npz")
    tr = {k: np.asarray(z[k]) for k in z.files}
    j["depth"] = lw["depth"] = cert["depth"] = 128
    j["fillers"] = (j["fillers"] * 3)[:127]
    if lever:
        j["extra"] = dict(j["extra"], write_keys="none")
    meta = tr["meta"].copy()
    meta[2] = 128
    tr["meta"] = meta
    for c in lw["checkpoints"]:
        if acc_set is not None and int(c["P"]) in acc_set:
            c["eval"]["target"] = acc_set[int(c["P"])]
        if slots is not None and int(c["P"]) == slots[0]:
            c["in_use"] = slots[1]
        if col is not None and int(c["P"]) == col[0]:
            c["max_answer_column"] = col[1]
    if swap_bands:
        for P in (48, 96, 120):
            X = tr[f"ck{P}_reading"].copy()
            b4, b5 = X[:, 4 * 128:5 * 128].copy(), X[:, 5 * 128:6 * 128].copy()
            X[:, 4 * 128:5 * 128], X[:, 5 * 128:6 * 128] = b5, b4
            tr[f"ck{P}_reading"] = X
    json.dump(j, open(f"{dst_dir}/{dst_name}.json", "w"))
    json.dump(lw, open(f"{dst_dir}/{dst_name}.json.law.json", "w"))
    json.dump(cert, open(f"{dst_dir}/{dst_name}.json.cert.json", "w"))
    np.savez_compressed(f"{dst_dir}/{dst_name}.json.trace.npz", **tr)
    open(f"{dst_dir}/{dst_name}.final.pkl", "wb").write(b"stand-in")


def build_rerecorded(d, accs=None, **kw):
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(f"{d}/runs")
    for s in SEEDS:
        for t in PATHS:
            a = None if accs is None else accs[(s, t)]
            extra = {k: v for k, v in kw.items() if not (k in ("slots", "col") and (s, t) != (105, 0))}
            rerecord(f"C64d_{s}_t{t}", f"{d}/runs", f"C128d_{s}_t{t}", acc_set=a, **extra)
        rerecord(f"C64d_{s}_t0", f"{d}/runs", f"C128L_{s}_t0", lever=True)
    control_files(d)


def c64_acc120():
    return {(s, t): json.load(open(f"{C64}/C64d_{s}_t{t}.json.law.json"))["checkpoints"][-1]["eval"]["target"]
            for s in SEEDS for t in PATHS}


def shifted(target_mean):
    """Every run's accuracies at 48, 96 and 120 moved along the ladder's curve (A 1, k 3.252): each run keeps its
    residual about the curve fitted to C64d (shift 6.022), and the curve's shift is chosen so the cell mean at 120 is
    target_mean. A realistic stand-in for a cell that is the 64-back cell moved in depth."""
    def curve(c, P):
        return 0.25 + 0.75 / (1.0 + 2.0 ** (-3.252 * (np.log2(P) - c)))
    acc = {(s, t): {int(c["P"]): c["eval"]["target"]
                    for c in json.load(open(f"{C64}/C64d_{s}_t{t}.json.law.json"))["checkpoints"]}
           for s in SEEDS for t in PATHS}
    res = {k: {P: v[P] - curve(6.022, P) for P in v} for k, v in acc.items()}
    grid = np.arange(4.0, 9.0, 0.0005)
    m120 = np.array([np.mean([np.clip(curve(c, 120) + res[k][120], 0, 1) for k in res]) for c in grid])
    c = float(grid[int(np.argmin(np.abs(m120 - target_mean)))])
    return {k: {P: float(np.clip(curve(c, P) + res[k][P], 0.0, 1.0)) for P in (48, 96, 120)} for k in res}


def smoke_files(d, mutate=None):
    if os.path.exists(d):
        shutil.rmtree(d)
    sm = f"{d}/smoke"
    os.makedirs(sm, exist_ok=True)
    j = json.load(open(f"{C64}/C64d_105_t0.json"))
    lw0 = json.load(open(f"{C64}/C64d_105_t0.json.law.json"))
    j.update(depth=128, per_combo=2, fillers=(j["fillers"] * 3)[:127])
    j.pop("noise_tag", None)
    cks = []
    for P in (1, 2):
        c = copy.deepcopy(lw0["checkpoints"][0])
        c["P"] = P
        cks.append(c)
    lw = {"seed": 105, "K": 8, "T": 2, "depth": 128, "per_combo": 2, "checkpoints": cks, "noise_tag": 0}
    pres = np.array([(t, p, 0, 0, 1) for t in range(32) for p in range(129)], np.int32)
    rng = np.random.default_rng(0)
    tr = {"pres": pres, "meta": np.array([105, 8, 128, 2, 0], np.int64), "checkpoints": np.array([1, 2], np.int64)}
    for P in (1, 2):
        tr[f"ck{P}_reading"] = rng.random((16, 768)).astype(np.float32)
        tr[f"ck{P}_rows"] = np.zeros((16, 6), np.int32)
        tr[f"ck{P}_match"] = np.zeros((16, 128), np.float32)
    cert = {"depth": 128, "replay_identical": True, "bound": {"holds": True}}
    if mutate:
        mutate(j, lw, tr, cert)
    json.dump(j, open(f"{sm}/S128.json", "w"))
    json.dump(lw, open(f"{sm}/S128.json.law.json", "w"))
    np.savez_compressed(f"{sm}/S128.json.trace.npz", **tr)
    json.dump(cert, open(f"{sm}/S128.json.cert.json", "w"))
    open(f"{sm}/S128.final.pkl", "wb").write(b"stand-in")


def main():
    parts = set(sys.argv[1:]) or {"1", "3", "4"}
    if "1" in parts:
        setup()
    if "1" in parts:
        part1()
    if "3" in parts:
        part3()
    if "4" in parts:
        part4()
    n_ok = sum(ok for _, ok in RESULTS)
    print(f"\n{n_ok} of {len(RESULTS)} test expectations met")


def part1():
    # 1. --dry on the 64-back files
    d = os.path.join(T, "dry64")
    link_standins(d)
    rc, out = run("lines", d, "--dry")
    print("=" * 30, "1. lines --dry on the six C64d runs as stand-ins (full output)")
    print(out)
    expect("1 exit 0", rc == 0, out)
    expect("1 R-C3 fails on the 64-back records", any("R-C3" in x and "FAILS" in x for x in out.splitlines()), out)
    expect("1 lines are read under --dry", "TIER:" in out, out)
    expect("1 judge_lines.json not written under --dry", not os.path.exists(f"{d}/judge_lines.json"))
    expect("1 M120 is C64d's 0.916", "M120 = 0.916" in out, out)
    bl = line_with(out, "BAND-SIG")
    expect("1 band shares reproduce bands.out's C64d P96 (b4 0.0426, b5 0.0239)",
           bl and "band 4 0.0426" in bl[0] and "band 5 0.0239" in bl[0], out)
    expect("1 BAND-SIG fails at 64 back (band 4 above band 5 there)", bl and "FAILS" in bl[0], out)
    expect("1 c(64) reproduces 6.022", "c(64) 6.022" in out, out)
    expect("1 paired differences are zero (stand-ins pair with themselves)",
           all(x.strip().endswith("+0.000 +0.000 +0.000") for x in line_with(out, "path ") if "difference" in x), out)
    # 2. without --dry
    rc, out = run("lines", d)
    print("=" * 30, "2. lines without --dry on the 64-back stand-ins")
    print(out)
    expect("2 a control fails, no line is read, exit 0", rc == 0 and "the lines are not read" in out
           and "TIER:" not in out, out)


def part3():
    print("=" * 30, "3. re-recorded stand-ins (records say 128 back)")
    d = os.path.join(T, "rerec")
    build_rerecorded(d)
    rc, out = run("lines", d)
    print(out)
    expect("3a every control holds without --dry", rc == 0 and "A control fails" not in out and "TIER:" in out, out)
    expect("3a judge_lines.json written", os.path.exists(f"{d}/judge_lines.json"))
    res = json.load(open(f"{d}/judge_lines.json")) if os.path.exists(f"{d}/judge_lines.json") else {}
    print("   judge_lines.json:", res)
    cases = [(0.45, "none", dict(old=False, f1=False, bnd=False, bacc=False)),
             (0.60, "none", dict(old=True, f1=False, bnd=False, bacc=False)),
             (0.76, "LAW (development leg)", dict(old=True, f1=True, bnd=True, bacc=False)),
             (0.79, "LAW (development leg)", dict(old=True, f1=True, bnd=True, bacc=True)),
             (0.86, "LAW (development leg)", dict(old=False, f1=True, bnd=True, bacc=True)),
             (0.93, "BOUND", dict(old=False, f1=False, bnd=True, bacc=True)),
             (0.95, "BOUND", dict(old=False, f1=False, bnd=True, bacc=False))]
    for target, tier, want in cases:
        dd = os.path.join(T, f"region_{target:.2f}")
        build_rerecorded(dd, accs=shifted(target))
        rc, out = run("lines", dd)
        r = json.load(open(f"{dd}/judge_lines.json")) if os.path.exists(f"{dd}/judge_lines.json") else {}
        m = line_with(out, "M120 =")
        got = dict(old=r.get("C128-OLD"), f1=r.get("C128-F1"), bnd=r.get("C128-BOUND"), bacc=r.get("BAND-ACC"))
        shape = r.get("SHAPE128")
        ok = rc == 0 and got == want and (r.get("TIER") == tier or not shape)
        print(f"   M120 near {target}: {m[0] if m else '?'} | {got} | SHAPE128 {shape} | tier {r.get('TIER')}")
        expect(f"3b M120 {target}: lines {want}, tier {tier} (when SHAPE128 holds)", ok, out)
    dd = os.path.join(T, "invalid")
    build_rerecorded(dd, slots=(96, 121))
    rc, out = run("lines", dd)
    r = json.load(open(f"{dd}/judge_lines.json"))
    expect("3c slots 121 at 96 on one run: V128 fails, C128-F1 and C128-BOUND fail, tier none",
           r["V128"] is False and r["C128-F1"] is False and r["C128-BOUND"] is False and r["TIER"] == "none", out)
    dd = os.path.join(T, "bound")
    build_rerecorded(dd, col=(48, 2.1))
    rc, out = run("lines", dd)
    r = json.load(open(f"{dd}/judge_lines.json"))
    expect("3d answer column 2.1 at 48 on one run: H-BOUND128 fails, tier none",
           r["H-BOUND128"] is False and r["TIER"] == "none", out)
    dd = os.path.join(T, "swap")
    build_rerecorded(dd, swap_bands=True)
    rc, out = run("lines", dd)
    r = json.load(open(f"{dd}/judge_lines.json"))
    expect("3e bands 4 and 5 swapped: BAND-SIG holds", r["BAND-SIG"] is True, out)
    dd = os.path.join(T, "missing")
    build_rerecorded(dd)
    os.remove(f"{dd}/runs/C128L_106_t0.json.cert.json")
    rc, out = run("lines", dd)
    expect("3f a lever certificate missing: exit 1, nothing judged", rc == 1 and "missing" in out and "TIER" not in out, out)
    dd = os.path.join(T, "unreadable")
    build_rerecorded(dd)
    open(f"{dd}/runs/C128d_106_t2.json.law.json", "w").write("{not json")
    rc, out = run("lines", dd)
    expect("3g a malformed law file: exit 1 before any verdict", rc == 1 and "unreadable" in out and "V128" not in out, out)
    dd = os.path.join(T, "lever_record")
    build_rerecorded(dd)
    j = json.load(open(f"{dd}/runs/C128L_105_t0.json"))
    j["extra"].pop("write_keys")
    json.dump(j, open(f"{dd}/runs/C128L_105_t0.json", "w"))
    rc, out = run("lines", dd)
    expect("3h a lever run without write_keys none: R-C3 fails, the lines are not read", rc == 0
           and "the lines are not read" in out, out)
    dd = os.path.join(T, "rc2fails")
    build_rerecorded(dd)
    control_files(dd, rc2="R-C2 FAILS")
    rc, out = run("lines", dd)
    expect("3i R-C2 FAILS in its file: the lines are not read", "the lines are not read" in out, out)


def part4():
    print("=" * 30, "4. smoke on a synthetic S128")
    dd = os.path.join(T, "smoke_ok")
    smoke_files(dd)
    rc, out = run("smoke", dd)
    print(out)
    expect("4a the synthetic S128: R-C2 HOLDS, exit 0", rc == 0 and out.strip().splitlines()[-1] == "R-C2 HOLDS", out)
    expect("4a no accuracy printed in smoke mode", "target" not in out, out)

    def m_meta(j, lw, tr, c):
        tr["meta"] = np.array([105, 8, 64, 2, 0])

    def m_depth(j, lw, tr, c):
        j["depth"] = 64

    def m_lawdepth(j, lw, tr, c):
        lw["depth"] = 64

    def m_certdepth(j, lw, tr, c):
        c["depth"] = 64

    def m_trial(j, lw, tr, c):
        p = tr["pres"]
        tr["pres"] = np.concatenate([p[:129 * 5 + 128], p[129 * 5 + 129:], p[-1:]])

    def m_pos(j, lw, tr, c):
        p = tr["pres"].copy()
        p[129 * 3 + 7, 1] = 3
        tr["pres"] = p

    def m_lever(j, lw, tr, c):
        j["extra"] = dict(j["extra"], write_keys="none")

    def m_replay(j, lw, tr, c):
        c["replay_identical"] = False

    def m_certbound(j, lw, tr, c):
        c["bound"]["holds"] = False

    def m_col(j, lw, tr, c):
        lw["checkpoints"][0]["max_answer_column"] = 2.5

    def m_cols(j, lw, tr, c):
        tr["ck2_reading"] = tr["ck2_reading"][:, :767]

    def m_nan(j, lw, tr, c):
        tr["ck1_reading"][3, 5] = np.nan

    def m_full(j, lw, tr, c):
        tr["ck2_rows"] = np.zeros((384, 6), np.int32)
        tr["ck2_reading"] = np.zeros((384, 768), np.float32)

    def m_tag(j, lw, tr, c):
        j["noise_tag"] = 1

    def m_fill(j, lw, tr, c):
        j["fillers"] = j["fillers"][:63]

    def m_per(j, lw, tr, c):
        j["per_combo"] = 3

    def m_cks(j, lw, tr, c):
        lw["checkpoints"] = lw["checkpoints"][1:]

    def m_inuse(j, lw, tr, c):
        st = j["stats"]
        st["in_use_cache_mismatch"] = st.get("in_use_from_trace", 0) + 5

    def m_form(j, lw, tr, c):
        j["extra"] = dict(j["extra"], answer_bound_form="rescale")
    for name, fn in (("meta depth 64", m_meta), ("JSON depth 64", m_depth), ("law depth 64", m_lawdepth),
                     ("certificate depth 64", m_certdepth), ("a trial with 128 presentations", m_trial),
                     ("a repeated position", m_pos), ("write_keys none recorded", m_lever),
                     ("replay not identical", m_replay), ("certificate bound broken", m_certbound),
                     ("answer column 2.5", m_col), ("767 reading columns", m_cols), ("a missing reading", m_nan),
                     ("a full-size evaluation", m_full), ("noise tag 1", m_tag), ("63 fillers", m_fill),
                     ("per combination 3", m_per), ("one checkpoint", m_cks), ("in-use mismatch uncorrected", m_inuse),
                     ("answer bound form rescale", m_form)):
        dd = os.path.join(T, "smoke_" + name.replace(" ", "_"))
        smoke_files(dd, fn)
        rc, out = run("smoke", dd)
        last = out.strip().splitlines()[-1] if out.strip() else ""
        expect(f"4b smoke altered ({name}): R-C2 FAILS, exit 0", rc == 0 and last == "R-C2 FAILS", out)
    dd = os.path.join(T, "smoke_missing")
    smoke_files(dd)
    os.remove(f"{dd}/smoke/S128.json.cert.json")
    rc, out = run("smoke", dd)
    expect("4c smoke without its certificate: exit 1 (missing)", rc == 1 and "missing" in out, out)
    dd = os.path.join(T, "smoke_garbage")
    smoke_files(dd)
    open(f"{dd}/smoke/S128.json", "w").write("garbage")
    rc, out = run("smoke", dd)
    expect("4d smoke with an unreadable JSON: exit 1", rc == 1 and "unreadable" in out, out)


if __name__ == "__main__":
    main()
