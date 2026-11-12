"""11.244: THE LEVER'S CONFIRMATION. Its smoke check, its control L-C3 and its lines, as preregistered (DESIGN 11.244;
written before any run of 11.244 exists). Arms: as built = FCXP0KS on its own cycle (d1215/fcxp0ks_r128.json); lever =
the same plus "write_keys": "none" (the learning write leaves a home's couplings with the senses alone; 11.233).
Every quantity is computed as judge_1233.py / judge_1235.py compute it (their functions are copied here unchanged:
law, acc, share, wear, last_line, the Gate's rung count and audit); judge_c6s.py and judge_pg.py are run unchanged.

  judge_1244.py smoke D1244_DIR
      On the driver's short runs (smoke/S_new, SL_new, S64_new, KS_b, KS_l, and the old snapshots' S_old, S64_old,
      SL_old): the lever runs (SL_new, SL_old, KS_l) record write_keys "none" and the as-built runs record no
      write_keys; the physics audit (judge_c6s.py) passes on the five runs of this snapshot; the traced K-world probe saw
      one respond per presentation on KS_b and KS_l and race_k32.py measured both; the largest answer column is at most
      2 on SL_new and KS_l. Exit status 0 only if all of that holds (last line SMOKE HOLDS). Prints no accuracy.

  judge_1244.py lc3 D1244_DIR
      L-C3, the switch is live in trained organisms: key_step.py's pass on A32l_1301 and B64l_1301 counts key changes
      at tuning windows (> 0), at learning writes (0) and outside both (0); on A32l_1301 the hooked pass equals the
      plain one (replay.py compare). A switch check, no evidence about wear. Exit status 0 only if it holds.

  judge_1244.py lines D1244_DIR [C64F_DIR] [K6_DIR] [--dry]
      Nothing is judged on a part: with a file (a run, a record, a control file or a judging tool) missing the script
      prints which and stops (status 1); with any file unreadable or malformed, or a judging tool that cannot run on its
      inputs, status 2 and no verdict is printed (every verdict is held back until every read has succeeded). Each run
      and Gate record must carry its name's identity (seed, depth or K, budget, noise path 0, last checkpoint; a Gate
      record's name, part and seed), or it is malformed. A line that fails never changes the status.
      Controls first: the driver's files (seeds, L-C0, L-C2, L-C1, L-C1D, L-C1L, L-C1b, the smoke check, the launch
      guard), then L-C3 and L-C5, recomputed here. If one fails, the lines are not read (status 3). L-C4 is judged with
      the lines: if it fails, A-WEAR and A-ACCEPT are reported NOT TESTABLE, which is not a pass, the other lines are
      still read, and the record says controls_hold false and lc4_holds false.
      Runs: A32b_s, A32l_s (runs32; 32 back to 256), B64l_s (runs64; 64 back to 120) and C64f_s (C64F_DIR, as built,
      reused) for s in 1301-1308; CKb_s, CKl_s (runs_k32; K = 32 to 512) for s in 1701-1704; the Gate: gate_l (the
      lever, 101-104), gate_lf (the lever, 1801-1808), gate_bf (as built, 1801-1808); wear tables wear/W_<run>.json.
      L-C4      as built, part A: median wear rate at least half the law's on at least 7 of 8, and the share of
                searches that accept nothing over 160 to 256 at least 0.01 on at least 7 of 8.
      L-C5      every lever output records write_keys "none" and no as-built output records write_keys.
      A-WEAR    lever: the median of (r - 1.01/n)/n over filler homes with at least 2,000 hearings is at most a
                quarter of the law's 2.572e-5, on at least 7 of 8.
      A-ACCEPT  lever: the share over 160 to 256 is at most 0.005 on at least 7 of 8.
      A-LEARN   the mean over the eight seeds of (lever - as built) is at least -0.08 at 96, -0.025 at 160 and -0.025
                at 256.
      A-VALID, A-H-BOUND, A-PHYSICS   as in 11.233, at 256, on every lever run.
      B-WEAR    as A-WEAR on the eight B64l runs, on at least 7 of 8.
      B-ACCEPT  lever: the share over 96 to 120 is at most 0.005 on at least 7 of 8.
      B-LEARN   the mean over the eight seeds of (B64l - C64f) is at least -0.06 at 120 and -0.10 at 96.
      B-VALID, B-H-BOUND, B-PHYSICS   at 120, on every lever run.
      C-PG      judge_pg.py, unchanged, holds on the lever's four (its --c6s status from judge_c6s.py on them).
      C-OUT     every lever run's target accuracy is at least 0.95, and the lever's mean is at least as built's - 0.02.
      D-GATE-DEV    the launch guard: R1-R5 pass on 20 of 20 on 101-104 (the lever).
      D-GATE-FRESH  on 1801-1808 the lever passes R1-R5 on at least (as built's total - 2) of the 40 rung-seeds, and R5
                    on at least (as built's R5 count - 1) seeds.
      PHYSICS-ALL   judge_c6s.py passes on every lever run of A, B and C, and its Gate audit on the lever's Gate lives.
      Described, no line: every curve; paired differences (24 and 48 included); per-seed differences; the spread late
      in a run; shares by stretch; slots, births, certified share; r*n of the keys; the race bound, memories per target
      and family price in part C; the Gate's rungs per seed and its similar part if it ran; the step in depth.
      Writes D1244_DIR/judge_lines.json, with the inputs' paths and sha256. --dry: controls are reported but stop
      nothing, missing control files and identity mismatches are reported, not fatal, and the record goes to
      D1244_DIR/judge_lines_dry.json (stand-ins only).
Environment: D1244_STUDIES overrides the studies folder (default: this file's parent's parent, the snapshot's)."""
import contextlib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.environ.get("D1244_STUDIES") or os.path.join(HERE, "..")
sys.path[:0] = [os.path.join(STUDIES, "d1213_law"), os.path.join(STUDIES, "d1215_homeostasis")]
from judge_1214 import valid  # noqa: E402

C64F = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
K6 = "/Users/parzival/workspace/foundation-runs/d1225/k6"
C6S = os.path.join(STUDIES, "d1215_homeostasis", "judge_c6s.py")
JPG = os.path.join(STUDIES, "d1215_k32", "judge_pg.py")
TOOLS = (C6S, JPG, os.path.join(STUDIES, "d1213_law", "judge_c6k.py"),     # judge_c6s imports judge_c6k, which reads
         os.path.join(STUDIES, "d385_fcx_claims", "decision_d385.json"))  # decision_d385.json
A0, RHO, FLOOR, KAPPA, EPS = 1.01, 2.572e-5, 2000.0, 2.0, 1e-9
SEEDS = tuple(range(1301, 1309))
KSEEDS = (1701, 1702, 1703, 1704)
DEV, FRESH = (101, 102, 103, 104), tuple(range(1801, 1809))
AB, AL = [f"A32b_{s}" for s in SEEDS], [f"A32l_{s}" for s in SEEDS]
BL, BB = [f"B64l_{s}" for s in SEEDS], [f"C64f_{s}" for s in SEEDS]
CB, CL = [f"CKb_{s}" for s in KSEEDS], [f"CKl_{s}" for s in KSEEDS]
MARKS_A, MARKS_B = (24, 48, 96, 160, 256), (48, 96, 120)
GB, GL = "FCXP0KS", "FCXP0KSL"                              # the Gate's names of the two arms
GATES = {"gate_l": (GL, DEV), "gate_lf": (GL, FRESH), "gate_bf": (GB, FRESH)}
SIMILAR = {"gate_sim_b": (GB, DEV + FRESH), "gate_sim_l": (GL, DEV + FRESH)}
L3 = ("A32l_1301", "B64l_1301")
RUN_EXT = (".json", ".json.law.json", ".json.cert.json")
K_EXT = (".json", ".json.pg.json", ".json.probe.json")
CONTROL_FILES = {"seeds.txt": "SEEDS UNUSED", "lc0.txt": "L-C0 HOLDS", "lc2.txt": "L-C2 HOLDS",
                 "lc1.txt": "K-C1 HOLDS", "lc1d.txt": "K-C1 HOLDS", "lc1l.txt": "K-C1 HOLDS",
                 "lc1b.txt": "K-C1 FAILS", "smoke.txt": "SMOKE HOLDS", "guard.txt": "LAUNCH GUARD HOLDS"}
CONTROL_NAMES = {"seeds.txt": "the seeds: 1701-1704 and 1801-1808 unused, 1301-1308 only in C64f's files",
                 "lc0.txt": "L-C0 (configurations: lever = as built + write_keys none; the ladder's file byte for byte)",
                 "lc2.txt": "L-C2 (static: one write under none leaves the key rows; one tuning call the same under both)",
                 "lc1.txt": "L-C1 (as built, this snapshot is the ladder's code, bit for bit)",
                 "lc1d.txt": "L-C1D (the same at 64 back, against the snapshot that ran C64f)",
                 "lc1l.txt": "L-C1L (the lever is 11.233's lever, bit for bit)",
                 "lc1b.txt": "L-C1b (the switch does something: the lever's short run differs in its couplings)",
                 "smoke.txt": "the smoke check (records, audit, K-world probe and measures, answer bound on the short runs)",
                 "guard.txt": "the launch guard (the lever on the Gate, 101-104: R1-R5 on 20 of 20)"}


# --- judge_1233.py's and judge_1235.py's own functions, unchanged ------------------------------------------------------
def law(folder, name):
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{name}.json.law.json"))["checkpoints"]}


def acc(ck):
    return float(ck["eval"]["target"])


def share(cks, lo, hi):
    a = cks[hi]["stats"]
    b = cks[lo]["stats"] if lo else {"no_accept": 0, "searches": 0}
    return (a["no_accept"] - b["no_accept"]) / max(a["searches"] - b["searches"], 1)


def wear(path):
    homes = [h for h in json.load(open(path))["homes"] if h["role"] == "filler" and h["n_eff"] >= FLOOR]
    rate = [(h["r"] - A0 / h["n_eff"]) / h["n_eff"] for h in homes]
    return homes, rate


def last_line(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()] if os.path.exists(path) else []
    return lines[-1] if lines else ""


# --- helpers ---------------------------------------------------------------------------------------------------------
class Malformed(Exception):
    pass


def run_tool(args):
    """A judging tool run unchanged. Its verdict is its status, 0 or 1; a traceback or any other status (2: the tool
    itself could not be opened) means it could not run on its inputs: malformed, not a failed line."""
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    if "Traceback" in r.stderr or r.returncode not in (0, 1):
        raise Malformed(f"{os.path.basename(args[0])} could not run on its inputs (status {r.returncode}):\n"
                        f"{r.stderr[-1500:]}")
    return r.returncode, r.stdout


def c6s(paths):
    return run_tool([C6S] + list(paths))


def wear_info(path):
    """judge_1233.wear on one table, with the described numbers: the rate's median over the law's, r*n's median."""
    homes, rate = wear(path)
    if not homes:
        return {"homes": 0, "rate": None}
    rn = [h["r"] * h["n_eff"] for h in homes]
    return {"homes": len(homes), "n_min": float(min(h["n_eff"] for h in homes)),
            "n_max": float(max(h["n_eff"] for h in homes)), "clean_median": float(np.median([h["clean"] for h in homes])),
            "clean_least": float(min(h["clean"] for h in homes)), "rate": float(np.median(rate)) / RHO,
            "rn_median": float(np.median(rn))}


def rungs(path, name):
    """R1-R5 per seed from a score file as the drivers write it ("== NAME SEED", then gate.score's lines for that
    seed alone, so each rung reads "k/1 seeds pass"). The count is judge_1235's: a rung passes on "1/1 seeds pass".
    A block of another arm's name, a seed's block given twice, a rung given twice in a block, a rung line before any
    block or a count over other than one seed is malformed."""
    out, seed = {}, None
    for ln in open(path).read().splitlines():
        m = re.match(r"== (\S+) (\d+)$", ln.strip())
        if m:
            if m.group(1) != name:
                raise Malformed(f"{path}: a block of {m.group(1)}, not {name}")
            seed = int(m.group(2))
            if seed in out:
                raise Malformed(f"{path}: seed {seed}'s block is given twice")
            out[seed] = {}
            continue
        m = re.match(r"(R[1-6]): (\d+)/(\d+) seeds pass", ln.strip())
        if m:
            if seed is None or m.group(1) in out[seed] or m.group(3) != "1":
                raise Malformed(f"{path}: rung line out of place, repeated or not over one seed: {ln.strip()!r}")
            out[seed][m.group(1)] = (m.group(2), m.group(3)) == ("1", "1")
    return out


def rung_count(path, seeds, name):
    r = rungs(path, name)
    if set(r) != set(seeds):
        raise Malformed(f"{path}: blocks for seeds {sorted(r)}, not {sorted(seeds)}")
    lack = [s for s in seeds if not all(k in r.get(s, {}) for k in ("R1", "R2", "R3", "R4", "R5"))]
    if lack:
        raise Malformed(f"{path}: no R1-R5 lines for seeds {lack}")
    total = sum(int(r[s][k]) for s in seeds for k in ("R1", "R2", "R3", "R4", "R5"))
    r5 = sum(int(r[s]["R5"]) for s in seeds)
    return total, r5, r


def gate_file(d, g, name, part, s):
    return f"{d}/{g}/{name}_R64_W64_{part}_{s}.json"


def gate_audit(d, g, name, seeds):
    """judge_c6s.audit_gate (as judge_1235.gate_audit adapts it) with this arm's file names: the forms,
    context_consistency 0.0 and the in-use clause, on each Gate life."""
    import judge_c6s as C  # sets FCXP0KS's three extra forms on judge_c6k.PHYSICAL
    K, bad_all, text = C.K, [], []
    for s in seeds:
        life = json.load(open(gate_file(d, g, name, "life", s)))
        cfg, ga = life["config"], life["routing"]["address"]
        bad = {k: cfg.get(k) for k, v in K.PHYSICAL.items() if not K.same(cfg.get(k), v)}
        if cfg.get("context_consistency", 0.0) != 0.0:
            bad["context_consistency"] = cfg.get("context_consistency")
        ok_in, why = K.in_use_ok(cfg, ga)
        text.append(f"   Gate life {g} {s}: forms {'ok' if not bad else 'WRONG ' + str(bad)}; in use: {why}")
        if bad or not ok_in:
            bad_all.append(f"{g} {s}")
    return bad_all, text


def keystep(d, n):
    kind = np.load(f"{d}/ks/{n}.steps.npz")["ints"][:, 1]
    return tuple(int((kind == k).sum()) for k in (0, 1, 2))


def lc3_text(d):
    out, ok = [], True
    for n in L3:
        k0, k1, k2 = keystep(d, n)
        good = k0 > 0 and k1 == 0 and k2 == 0
        ok &= good
        out.append(f"L-C3 {n}: key changes at a tuning window {k0}, at a learning write {k1}, outside both {k2}:"
                   f" {'holds' if good else 'FAILS'}")
    ro = bool(json.load(open(f"{d}/ks/A32l_1301.compare.json"))["hooks_read_only"])
    ok &= ro
    out.append(f"L-C3 A32l_1301: the hooks only read (replay.py compare): {'holds' if ro else 'FAILS'}")
    return ok, out


def records(path, gate=False):
    """(holds write_keys at all, its value) as an output records it: a run's 'extra', a Gate record's 'config'."""
    r = json.load(open(path))
    cfg = r.get("config", {}) if gate else (r.get("extra") or {})
    return "write_keys" in cfg, cfg.get("write_keys")


def mean(xs):
    return float(np.mean(xs)) if len(xs) else float("nan")


def sd(xs):
    return float(np.std(xs, ddof=1)) if len(xs) > 1 else float("nan")


# --- smoke and lc3 modes -----------------------------------------------------------------------------------------------
def smoke(d):
    sm, ok = f"{d}/smoke", True
    names = ("S_new", "SL_new", "S64_new", "KS_b", "KS_l", "S_old", "S64_old", "SL_old")   # L-C5 on all eight
    lever = ("SL_new", "SL_old", "KS_l")
    missing = [n for n in names if not os.path.exists(f"{sm}/{n}.json")]
    missing += [f"{n}.json.law.json" for n in ("SL_new",) if not os.path.exists(f"{sm}/{n}.json.law.json")]
    if missing:
        print("missing:", ", ".join(missing))
        print("SMOKE FAILS")
        return 1
    for n in names:
        has, val = records(f"{sm}/{n}.json")
        good = (val == "none") if n in lever else not has
        ok &= good
        print(f"{n}: records write_keys {val if has else '(none recorded)'} (expected "
              f"{'none' if n in lever else 'no key'}): {'ok' if good else 'FAIL'}")
    rc, text = c6s([f"{sm}/{n}.json" for n in names[:5]])             # the audit on this snapshot's five
    ok &= rc == 0
    print(f"the physics audit on the five short runs of this snapshot: {'passes' if rc == 0 else 'FAILS'}")
    if rc:
        print(text[-1500:])
    for n in ("KS_b", "KS_l"):
        pj, pg = f"{sm}/{n}.json.probe.json", f"{sm}/{n}.json.pg.json"
        one = os.path.exists(pj) and bool(json.load(open(pj))["one_respond_each"])
        good = one and os.path.exists(pg)
        ok &= good
        print(f"{n}: one respond per presentation {one}; measured by race_k32.py {os.path.exists(pg)}:"
              f" {'ok' if good else 'FAIL'}")
    cols = [c.get("max_answer_column") for c in law(sm, "SL_new").values()]
    good = all(c is not None and c <= KAPPA + EPS for c in cols)
    ok &= good
    print(f"SL_new: largest answer column {max(c for c in cols if c is not None):.3f} (bound 2): {'ok' if good else 'FAIL'}")
    pj = f"{sm}/KS_l.json.probe.json"
    col = json.load(open(pj)).get("max_answer_column") if os.path.exists(pj) else None
    good = col is not None and col <= KAPPA + EPS
    ok &= good
    print(f"KS_l: largest answer column {col if col is None else round(col, 3)} (bound 2): {'ok' if good else 'FAIL'}")
    print("SMOKE", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


def lc3(d):
    need = [f"{d}/ks/{n}.steps.npz" for n in L3] + [f"{d}/ks/A32l_1301.compare.json"]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("missing:", ", ".join(missing))
        print("L-C3 FAILS")
        return 1
    ok, text = lc3_text(d)
    print("\n".join(text))
    print("L-C3", "HOLDS" if ok else "FAILS")
    return 0 if ok else 1


# --- lines -------------------------------------------------------------------------------------------------------------
def needed(d, c64f):
    runs = [f"{d}/runs32/{n}{e}" for n in AB + AL for e in RUN_EXT]
    runs += [f"{d}/runs64/{n}{e}" for n in BL for e in RUN_EXT] + [f"{c64f}/{n}{e}" for n in BB for e in RUN_EXT]
    runs += [f"{d}/runs_k32/{n}{e}" for n in CB + CL for e in K_EXT]
    runs += [f"{d}/wear/W_{n}.json" for n in AB + AL + BL]
    for g, (name, seeds) in GATES.items():
        runs += [gate_file(d, g, name, p, s) for s in seeds for p in ("life", "controls")] + [f"{d}/{g}_score.txt"]
    runs += [f"{d}/ks/{n}.steps.npz" for n in L3] + [f"{d}/ks/A32l_1301.compare.json"]
    runs += list(TOOLS)                                     # a missing judging tool is a missing file, not a FAILS
    ctl = [f"{d}/smoke/{x}" for x in CONTROL_FILES]
    return [f for f in runs if not os.path.exists(f)], [f for f in ctl if not os.path.exists(f)]


def check_pg(path):
    """The fields judge_pg.py reads, so that a malformed file is not taken for a failed line."""
    o = json.load(open(path))
    for k in ("run", "eval_target", "nulls", "eval_context", "registers"):
        o[k]
    o["probe"]["one_respond_each"], o["probe"]["max_answer_column"], o["cap"]["never_full"]
    o["cap"]["max_in_use_training"], o["race"]["bound_at_gamma"], o["race"]["q"], o["race"]["n_W"]
    o["race"]["p_lead"]["0.15"], o["race"]["family_price"]
    o["families"]["memories_per_target"], o["families"]["homes_per_unit"]
    return o


def line(res, name, asked, found, verdict):
    v = verdict if isinstance(verdict, str) else ("HOLDS" if verdict else "FAILS")
    res[name] = {"asked": asked, "found": found, "verdict": v}
    print(f"LINE {name}: {v}\n   asked: {asked}\n   found: {found}")


def controls(d, dry, missing_ctl, c64f):
    """The driver's control files, then L-C3 and L-C5 recomputed. Returns (all hold, {control: holds}, text)."""
    out, ctl = [], {}
    for f, want in CONTROL_FILES.items():
        p = f"{d}/smoke/{f}"
        if p in missing_ctl:
            ctl[f] = False
            out.append(f"{CONTROL_NAMES[f]}: MISSING ({p})")
            continue
        good = last_line(p) == want
        if f == "lc1b.txt":
            good = good and "organism C: DIFFERENT" in open(p).read()
        ctl[f] = good
        out.append(f"{CONTROL_NAMES[f]}: {'holds' if good else 'FAILS'}")
    ok3, text3 = lc3_text(d)
    ctl["L-C3"] = ok3
    out += text3
    out.append(f"L-C3 (the switch is live in two trained lever organisms; a switch check, not evidence about wear):"
               f" {'holds' if ok3 else 'FAILS'}")
    bad = []
    for n in AL:
        has, val = records(f"{d}/runs32/{n}.json")
        bad += [] if val == "none" else [n]
    for n in BL:
        has, val = records(f"{d}/runs64/{n}.json")
        bad += [] if val == "none" else [n]
    for n in CL:
        has, val = records(f"{d}/runs_k32/{n}.json")
        bad += [] if val == "none" else [n]
    for n in AB:
        bad += [n] if records(f"{d}/runs32/{n}.json")[0] else []
    for n in CB:
        bad += [n] if records(f"{d}/runs_k32/{n}.json")[0] else []
    for n in BB:                                            # the reused as-built runs at 64 back
        bad += [n] if records(f"{c64f}/{n}.json")[0] else []
    for g, (name, seeds) in list(GATES.items()) + list(SIMILAR.items()):
        parts = ("similar",) if g in SIMILAR else ("life", "controls")
        for s in seeds:
            for p in parts:
                f = gate_file(d, g, name, p, s)
                if g in SIMILAR and not os.path.exists(f):
                    continue
                has, val = records(f, gate=True)
                good = (val == "none") if name == GL else not has
                bad += [] if good else [f"{g}/{os.path.basename(f)}"]
    ctl["L-C5"] = not bad
    out.append("L-C5 (every lever output records write_keys none; no as-built output records write_keys, the reused"
               " C64f included): " + ("holds" if not bad else f"FAILS on {len(bad)}: " + ", ".join(bad[:10])
                                                 + (" ..." if len(bad) > 10 else "")))
    ok = all(ctl.values())
    return ok, ctl, out


def lines(d, c64f, k6, dry):
    missing_runs, missing_ctl = needed(d, c64f)
    if missing_runs or (missing_ctl and not dry):
        miss = missing_runs + ([] if dry else missing_ctl)
        print("not complete; missing:", ", ".join(miss[:12]), f"({len(miss)} files)")
        return 1
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):               # no verdict is shown unless every read succeeds
            rc = judge(d, c64f, k6, dry, missing_ctl)
    except Exception as e:                                  # any read failure: nothing judge() printed is shown
        traceback.print_exc()
        print(f"MALFORMED: a file could not be read as expected ({e!r}); nothing is judged.")
        return 2
    sys.stdout.write(buf.getvalue())
    return rc


def identity(d, c64f, dry):
    """Each run and Gate record carries its name's identity (S1 of the judge's review): the seed, the depth or K, the
    budget, noise path 0 and the last checkpoint of a run; the name, part and seed of a Gate record. Returns the
    mismatches; outside --dry any mismatch is malformed."""
    bad = []
    seed = lambda n: int(n.rsplit("_", 1)[1])
    for folder, names, depth, budget in ((f"{d}/runs32", AB + AL, 32, 256), (f"{d}/runs64", BL, 64, 120),
                                         (c64f, BB, 64, 120)):
        for n in names:
            lj = json.load(open(f"{folder}/{n}.json.law.json"))
            rj, cj = json.load(open(f"{folder}/{n}.json")), json.load(open(f"{folder}/{n}.json.cert.json"))
            got = (lj["seed"], lj["depth"], lj["per_combo"], lj.get("noise_tag", 0),
                   max(int(c["P"]) for c in lj["checkpoints"]), rj["seed"], rj["depth"], rj["per_combo"],
                   rj.get("noise_tag", 0), cj["seed"], cj["depth"], cj["per_combo"])
            want = (seed(n), depth, budget, 0, budget, seed(n), depth, budget, 0, seed(n), depth, budget)
            if got != want:
                bad.append(f"{n}: recorded (seed, depth, budget, noise path, last checkpoint; run; certificate) {got},"
                           f" its name's {want}")
    for n in CB + CL:
        rj = json.load(open(f"{d}/runs_k32/{n}.json"))
        got = (rj["seed"], rj["K"], rj["per_combo"], rj.get("noise_tag", 0))
        if got != (seed(n), 32, 512, 0):
            bad.append(f"{n}: recorded (seed, K, budget, noise path) {got}, its name's {(seed(n), 32, 512, 0)}")
    for g, (name, seeds) in list(GATES.items()) + list(SIMILAR.items()):
        for s in seeds:
            for p in (("similar",) if g in SIMILAR else ("life", "controls")):
                f = gate_file(d, g, name, p, s)
                if g in SIMILAR and not os.path.exists(f):
                    continue
                r = json.load(open(f))
                if (r.get("name"), r.get("part"), r.get("seed")) != (name, p, s):
                    bad.append(f"{g}/{os.path.basename(f)}: records {(r.get('name'), r.get('part'), r.get('seed'))}")
    if bad and not dry:
        raise Malformed(f"{len(bad)} files do not carry their name's identity: " + "; ".join(bad[:6]))
    return bad


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def judge(d, c64f, k6, dry, missing_ctl):
    runs32, runs64, kdir = f"{d}/runs32", f"{d}/runs64", f"{d}/runs_k32"
    record = f"{d}/judge_lines{'_dry' if dry else ''}.json"
    # every file read first, so that a malformed one stops the judge before any verdict (and lines() shows no verdict
    # printed before a later read fails)
    bad_id = identity(d, c64f, dry)
    if bad_id:
        print(f"IDENTITY (dry: stand-ins, not stopped): {len(bad_id)} files do not carry their name's identity, e.g. "
              + "; ".join(bad_id[:3]))
    A = {n: law(runs32, n) for n in AB + AL}
    B = {n: law(runs64, n) for n in BL}
    B.update({n: law(c64f, n) for n in BB})
    for n, cks in list(A.items()) + list(B.items()):
        want = MARKS_A if n in A else MARKS_B
        lack = [P for P in want if P not in cks]
        if lack:
            raise Malformed(f"{n}: no checkpoint at {lack}")
    cert = {n: json.load(open(f"{runs32}/{n}.json.cert.json")) for n in AB + AL}
    cert.update({n: json.load(open(f"{runs64}/{n}.json.cert.json")) for n in BL})
    cert.update({n: json.load(open(f"{c64f}/{n}.json.cert.json")) for n in BB})
    Wt = {n: wear_info(f"{d}/wear/W_{n}.json") for n in AB + AL + BL}
    W64 = {n: wear_info(f"{k6}/W_{n}.json") for n in BB if os.path.exists(f"{k6}/W_{n}.json")}
    pg = {n: check_pg(f"{kdir}/{n}.json.pg.json") for n in CB + CL}
    out = {"entry": "11.244", "dry": bool(dry), "controls": {}, "lines": {}, "described": {}}
    out["inputs"] = {"d1244": os.path.abspath(d), "c64f": os.path.abspath(c64f), "k6": os.path.abspath(k6),
                     "studies": os.path.abspath(STUDIES), "identity_mismatches": bad_id,
                     "sha256": {p: sha(p) for p in [os.path.abspath(__file__)] + list(TOOLS)
                                + [f"{c64f}/{n}{e}" for n in BB for e in RUN_EXT]}}
    # controls
    ok_c, ctl, text = controls(d, dry, missing_ctl, c64f)
    print("CONTROLS")
    print("\n".join("   " + x for x in text))
    out["controls"] = ctl
    if not ok_c:
        if dry:
            print("A control fails (dry: stand-ins; the lines are read anyway and mean nothing).")
        else:
            print("A control fails: the lines are not read.")
            out["controls_hold"], out["lines_read"] = False, False
            json.dump(out, open(record, "w"), indent=1)
            return 3
    out["controls_hold"], out["lines_read"] = bool(ok_c), True
    res = out["lines"]
    # L-C4, judged with the lines
    rate_b = {n: Wt[n]["rate"] for n in AB}
    sh_b = {n: share(A[n], 160, 256) for n in AB}
    n_rate = sum(int(v is not None and v >= 0.5) for v in rate_b.values())
    n_sh = sum(int(v >= 0.01) for v in sh_b.values())
    lc4 = n_rate >= 7 and n_sh >= 7
    line(res, "L-C4", "as built in part A: median wear rate >= 0.5 of the law's on >= 7 of 8, and share accepting "
         "nothing over 160-256 >= 0.01 on >= 7 of 8",
         f"rate >= 0.5 on {n_rate} of 8 (" + ", ".join("none" if v is None else f"{v:+.3f}" for v in rate_b.values())
         + f"); share >= 0.01 on {n_sh} of 8 (" + ", ".join(f"{v:.4f}" for v in sh_b.values()) + ")", lc4)
    ctl["L-C4"] = bool(lc4)
    out["controls_hold"], out["lc4_holds"] = bool(ok_c and lc4), bool(lc4)   # lines still read: L-C4's own clause
    if not lc4:
        print("   L-C4 fails: A-WEAR and A-ACCEPT are NOT TESTABLE on these seeds (not passes).")
    # A-WEAR
    rate_l = {n: Wt[n]["rate"] for n in AL}
    n_w = sum(int(v is not None and v <= 0.25) for v in rate_l.values())
    line(res, "A-WEAR", "lever: median (r - 1.01/n)/n over filler homes with >= 2,000 hearings <= 0.25 x 2.572e-5, "
         "on >= 7 of 8", f"<= 0.25 of the law's on {n_w} of 8 ("
         + ", ".join("no such home" if v is None else f"{v:+.4f}" for v in rate_l.values()) + ")",
         (n_w >= 7) if lc4 else "NOT TESTABLE")
    # A-ACCEPT
    sh_l = {n: share(A[n], 160, 256) for n in AL}
    n_a = sum(int(v <= 0.005) for v in sh_l.values())
    line(res, "A-ACCEPT", "lever: share of searches accepting nothing over 160-256 <= 0.005 on >= 7 of 8",
         f"<= 0.005 on {n_a} of 8 (" + ", ".join(f"{v:.4f}" for v in sh_l.values()) + ")",
         (n_a >= 7) if lc4 else "NOT TESTABLE")
    # A-LEARN
    dA = {P: [acc(A[f"A32l_{s}"][P]) - acc(A[f"A32b_{s}"][P]) for s in SEEDS] for P in MARKS_A}
    parts = [(P, tol, mean(dA[P])) for P, tol in ((96, 0.08), (160, 0.025), (256, 0.025))]
    line(res, "A-LEARN", "mean over the eight seeds of (lever - as built) >= -0.08 at 96, >= -0.025 at 160, >= -0.025 at 256",
         "; ".join(f"at {P}: {m:+.4f} (asked >= {-t:+.3f}: {'ok' if m >= -t else 'FAIL'}; lever {mean([acc(A[n][P]) for n in AL]):.4f},"
                   f" as built {mean([acc(A[n][P]) for n in AB]):.4f})" for P, t, m in parts),
         all(m >= -t for P, t, m in parts))
    # A-VALID, A-H-BOUND, A-PHYSICS
    val = {n: valid(A[n][256]) for n in AL}
    line(res, "A-VALID", "every lever run valid at 256 (judge_1214.valid: slots <= 120, nulls <= 0.35, contexts and "
         "fillers >= 0.95)", ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {A[n][256]['in_use']}, nulls {v[1]:.3f})"
                                       for n, v in val.items()), all(v[0] for v in val.values()))
    bad = []
    for n in AL:
        cols = [c.get("max_answer_column") for c in A[n].values() if c["P"] <= 256]
        if any(c is None or c > KAPPA + EPS for c in cols) or not cert[n]["bound"]["holds"] \
                or not A[n][256]["stats"].get("answer_gain_cut", 0) > 0:
            bad.append(n)
    line(res, "A-H-BOUND", "on every lever run the largest answer column <= 2 at every checkpoint and in the "
         "certificate, and the bound acted (answer_gain_cut > 0 at 256)",
         "every run" if not bad else "fails on " + ", ".join(bad), not bad)
    rc_a, text_a = c6s([f"{runs32}/{n}.json" for n in AL])
    line(res, "A-PHYSICS", "judge_c6s.py passes on the eight lever runs of A", "passes" if rc_a == 0 else "fails", rc_a == 0)
    if rc_a:
        print(text_a[-1500:])
    # B-WEAR
    rate_bl = {n: Wt[n]["rate"] for n in BL}
    n_bw = sum(int(v is not None and v <= 0.25) for v in rate_bl.values())
    line(res, "B-WEAR", "as A-WEAR on the eight B64l runs, on >= 7 of 8", f"<= 0.25 of the law's on {n_bw} of 8 ("
         + ", ".join("no such home" if v is None else f"{v:+.4f}" for v in rate_bl.values()) + ")", n_bw >= 7)
    # B-ACCEPT
    sh_bl = {n: share(B[n], 96, 120) for n in BL}
    n_ba = sum(int(v <= 0.005) for v in sh_bl.values())
    line(res, "B-ACCEPT", "lever: share over 96-120 <= 0.005 on >= 7 of 8",
         f"<= 0.005 on {n_ba} of 8 (" + ", ".join(f"{v:.4f}" for v in sh_bl.values()) + "); as built (C64f) "
         + ", ".join(f"{share(B[n], 96, 120):.4f}" for n in BB), n_ba >= 7)
    # B-LEARN
    dB = {P: [acc(B[f"B64l_{s}"][P]) - acc(B[f"C64f_{s}"][P]) for s in SEEDS] for P in MARKS_B}
    parts = [(P, tol, mean(dB[P])) for P, tol in ((120, 0.06), (96, 0.10))]
    line(res, "B-LEARN", "mean over 1301-1308 of (lever - C64f) >= -0.06 at 120 and >= -0.10 at 96",
         "; ".join(f"at {P}: {m:+.4f} (asked >= {-t:+.2f}: {'ok' if m >= -t else 'FAIL'}; lever {mean([acc(B[n][P]) for n in BL]):.4f},"
                   f" as built {mean([acc(B[n][P]) for n in BB]):.4f})" for P, t, m in parts),
         all(m >= -t for P, t, m in parts))
    # B-VALID, B-H-BOUND, B-PHYSICS
    val = {n: valid(B[n][120]) for n in BL}
    line(res, "B-VALID", "every lever run valid at 120 (judge_1214.valid)",
         ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {B[n][120]['in_use']}, nulls {v[1]:.3f})"
                   for n, v in val.items()), all(v[0] for v in val.values()))
    bad = []
    for n in BL:
        cols = [c.get("max_answer_column") for c in B[n].values()]
        if any(c is None or c > KAPPA + EPS for c in cols) or not cert[n]["bound"]["holds"] \
                or not B[n][120]["stats"].get("answer_gain_cut", 0) > 0:
            bad.append(n)
    line(res, "B-H-BOUND", "as A-H-BOUND, at 120, on every lever run", "every run" if not bad else "fails on " + ", ".join(bad),
         not bad)
    rc_b, text_b = c6s([f"{runs64}/{n}.json" for n in BL])
    line(res, "B-PHYSICS", "judge_c6s.py passes on the eight B64l runs", "passes" if rc_b == 0 else "fails", rc_b == 0)
    if rc_b:
        print(text_b[-1500:])
    # C-PG
    kl = [f"{kdir}/{n}.json" for n in CL]
    rc_c, text_c = c6s(kl)
    rc_pg, text_pg = run_tool([JPG, "--c6s", str(rc_c)] + kl)
    line(res, "C-PG", "judge_pg.py unchanged holds on the lever's four (VALID, PG-OUT, PG-CAP on 4 of 4, PG-RACE on >= 3 "
         "of 4)", (text_pg.strip().splitlines() or ["(no output)"])[-1] + f" (judge_c6s status {rc_c})", rc_pg == 0)
    print("\n".join("   " + x for x in text_pg.splitlines()))
    if rc_c:
        print(text_c[-1500:])
    # C-OUT
    tl, tb = {n: float(pg[n]["eval_target"]) for n in CL}, {n: float(pg[n]["eval_target"]) for n in CB}
    each, ml, mb = all(v >= 0.95 for v in tl.values()), mean(list(tl.values())), mean(list(tb.values()))
    line(res, "C-OUT", "every lever run's target accuracy >= 0.95, and the lever's mean >= as built's mean - 0.02",
         "lever " + ", ".join(f"{v:.3f}" for v in tl.values()) + f" (each >= 0.95: {each}); means lever {ml:.4f},"
         f" as built {mb:.4f} (difference {ml - mb:+.4f}, asked >= -0.02)", each and ml >= mb - 0.02)
    # D-GATE-DEV, D-GATE-FRESH
    n_dev, r5_dev, r_dev = rung_count(f"{d}/gate_l_score.txt", DEV, GL)
    line(res, "D-GATE-DEV", "the launch guard: the lever passes R1-R5 on 20 of 20 on 101-104", f"{n_dev} of 20", n_dev == 20)
    tot_b, r5_b, r_b = rung_count(f"{d}/gate_bf_score.txt", FRESH, GB)
    tot_l, r5_l, r_l = rung_count(f"{d}/gate_lf_score.txt", FRESH, GL)
    line(res, "D-GATE-FRESH", "on 1801-1808 the lever passes R1-R5 on >= (as built's total - 2) of 40 rung-seeds, and R5 on"
         " >= (as built's R5 count - 1) seeds", f"lever {tot_l} of 40 (asked >= {tot_b - 2}; as built {tot_b}); R5 lever "
         f"{r5_l} of 8 (asked >= {r5_b - 1}; as built {r5_b})", tot_l >= tot_b - 2 and r5_l >= r5_b - 1)
    # PHYSICS-ALL
    bad_g, text_g = gate_audit(d, "gate_l", GL, DEV)
    bad_g2, text_g2 = gate_audit(d, "gate_lf", GL, FRESH)
    line(res, "PHYSICS-ALL", "the forms audit passes on every lever run of A, B and C and on the lever's Gate lives "
         "(101-104 and 1801-1808)", f"A {'pass' if rc_a == 0 else 'FAIL'}, B {'pass' if rc_b == 0 else 'FAIL'}, C "
         f"{'pass' if rc_c == 0 else 'FAIL'}, Gate lives " + ("pass" if not bad_g + bad_g2 else "FAIL on " + ", ".join(bad_g + bad_g2)),
         rc_a == 0 and rc_b == 0 and rc_c == 0 and not bad_g + bad_g2)
    print("\n".join(text_g + text_g2))
    # described
    out["described"] = describe(d, c64f, A, B, cert, Wt, W64, pg, kdir, (r_dev, r_b, r_l))
    print("SUMMARY: controls " + ("hold" if ok_c and lc4 else "hold except L-C4" if ok_c else "FAIL") + "; "
          + ", ".join(f"{k} {v['verdict']}" for k, v in res.items()))
    json.dump(out, open(record, "w"), indent=1)
    return 0


def describe(d, c64f, A, B, cert, Wt, W64, pg, kdir, gates):
    D = {}
    print("DESCRIBED, NO LINE")
    print("   curves (accuracy by checkpoint), 32 back:")
    for n in AB + AL:
        print(f"      {n}: " + "  ".join(f"{P} {acc(A[n][P]):.3f}" for P in MARKS_A))
    print("   curves, 64 back (B64l: lever; C64f: as built, reused):")
    for n in BL + BB:
        print(f"      {n}: " + "  ".join(f"{P} {acc(B[n][P]):.3f}" for P in MARKS_B))
    D["curves"] = {n: {P: acc(A[n][P]) for P in MARKS_A} for n in AB + AL}
    D["curves"].update({n: {P: acc(B[n][P]) for P in MARKS_B} for n in BL + BB})
    print("   paired differences, lever - as built, by seed (32 back), with their mean and sd:")
    pa = {P: {s: acc(A[f"A32l_{s}"][P]) - acc(A[f"A32b_{s}"][P]) for s in SEEDS} for P in MARKS_A}
    for s in SEEDS:
        print(f"      {s}: " + "  ".join(f"{P} {pa[P][s]:+.3f}" for P in MARKS_A))
    print("      mean: " + "  ".join(f"{P} {mean(list(pa[P].values())):+.4f}" for P in MARKS_A))
    print("      sd:   " + "  ".join(f"{P} {sd(list(pa[P].values())):.4f}" for P in MARKS_A))
    pb = {P: {s: acc(B[f"B64l_{s}"][P]) - acc(B[f"C64f_{s}"][P]) for s in SEEDS} for P in MARKS_B}
    print("   paired differences, B64l - C64f, by seed (64 back):")
    for s in SEEDS:
        print(f"      {s}: " + "  ".join(f"{P} {pb[P][s]:+.3f}" for P in MARKS_B))
    print("      mean: " + "  ".join(f"{P} {mean(list(pb[P].values())):+.4f}" for P in MARKS_B))
    print("      sd:   " + "  ".join(f"{P} {sd(list(pb[P].values())):.4f}" for P in MARKS_B))
    D["paired_32"], D["paired_64"] = pa, pb
    print("   the spread late in a run: each run's last checkpoint less the one before it, and each arm's sd over the"
          " eight seeds:")
    late = {n: acc(A[n][256]) - acc(A[n][160]) for n in AB + AL}
    late.update({n: acc(B[n][120]) - acc(B[n][96]) for n in BL + BB})
    for arm, names, (p, q) in (("32 back as built", AB, (160, 256)), ("32 back lever", AL, (160, 256)),
                               ("64 back lever", BL, (96, 120)), ("64 back as built (C64f)", BB, (96, 120))):
        src = A if names[0] in A else B
        print(f"      {arm}: {q} - {p}: " + ", ".join(f"{late[n]:+.3f}" for n in names)
              + f"; sd over seeds at {p} {sd([acc(src[n][p]) for n in names]):.4f}, at {q} {sd([acc(src[n][q]) for n in names]):.4f}")
    D["late_change"] = late
    print("   share of searches that accept nothing, by stretch:")
    shares = {}
    for n in AB + AL:
        shares[n] = {f"{lo}-{hi}": share(A[n], lo, hi) for lo, hi in zip((0,) + MARKS_A[:-1], MARKS_A)}
    for n in BL + BB:
        shares[n] = {f"{lo}-{hi}": share(B[n], lo, hi) for lo, hi in zip((0,) + MARKS_B[:-1], MARKS_B)}
    for n, v in shares.items():
        print(f"      {n}: " + "  ".join(f"{k} {x:.4f}" for k, x in v.items()))
    D["shares"] = shares
    print("   slots, births, certificate (at the end of each run: 256 at 32 back, 120 at 64 back). Births = carved_events"
          " (= born_race + born_novelty + born_recruit); judge_1233's sum, which adds born_open too, is given beside it:")
    rows = {}
    for n in AB + AL + BL + BB:
        ck = A[n][256] if n in A else B[n][120]
        st = ck["stats"]
        rows[n] = {"slots": int(ck["in_use"]), "births": int(st.get("carved_events", 0)),
                   "births_judge_1233": sum(int(st.get(k, 0)) for k in ("born_novelty", "born_open", "born_race", "born_recruit")),
                   "certified_share": float(cert[n]["share_certified"]), "no_filler_lit": float(cert[n]["share_no_filler_lit"]),
                   "owners_right": float(cert[n]["owner_right"]), "searches": int(st["searches"]),
                   "tune_runs": int(st.get("tune_runs", 0)), "lit_writes": int(st.get("lit_writes", 0)),
                   "memories_per_target": ck.get("memories_per_target")}
        r = rows[n]
        print(f"      {n}: slots {r['slots']}, births {r['births']} (judge_1233's sum {r['births_judge_1233']}), certified"
              f" share {r['certified_share']:.3f}, no filler lit {r['no_filler_lit']:.3f}, owners right {r['owners_right']:.3f},"
              f" searches {r['searches']}, tuning runs {r['tune_runs']}, writes to lit homes {r['lit_writes']},"
              f" memories per target {r['memories_per_target']}")
    D["runs"] = rows
    print("   keys (filler homes with at least 2,000 hearings): homes, hearings, clean median (least), wear rate median"
          " of the law's, r*n median:")
    for n, w in list(Wt.items()) + list(W64.items()):
        if not w["homes"]:
            print(f"      {n}: no such home")
            continue
        print(f"      {n}: homes {w['homes']}, hearings {w['n_min']:.0f}-{w['n_max']:.0f}, clean {w['clean_median']:.4f}"
              f" ({w['clean_least']:.4f}), rate {w['rate']:+.4f}, r*n {w['rn_median']:.3f}")
    if not W64:
        print("      (C64f's tables were not found in the K6 folder: not described)")
    D["keys"] = dict(Wt, **W64)
    print("   part C (K = 32, 512 per combination; race_k32.py's measures):")
    for n in CB + CL:
        o = pg[n]
        print(f"      {n}: target {o['eval_target']:.3f}, race bound {o['race']['bound_at_gamma']:.3f}, family price"
              f" {o['race']['family_price']:.4f}, memories per target {o['families']['memories_per_target']},"
              f" largest in use {o['cap']['max_in_use_training']} of {o['registers']}")
    D["part_c"] = {n: {"target": pg[n]["eval_target"], "race_bound": pg[n]["race"]["bound_at_gamma"],
                       "family_price": pg[n]["race"]["family_price"],
                       "memories_per_target": pg[n]["families"]["memories_per_target"]} for n in CB + CL}
    print("      training curves (the share of training targets rewarded, by quarter of training; the JSON's train_curve):")
    for n in CB + CL:
        tc = np.asarray(json.load(open(f"{kdir}/{n}.json"))["train_curve"], float)
        q = [float(x.mean()) for x in np.array_split(tc, 4)] if len(tc) >= 4 else []
        D["part_c"][n]["train_by_quarter"] = q
        print(f"         {n}: " + "  ".join(f"{x:.3f}" for x in q))
    kb = [f"{kdir}/{n}.json" for n in CB]
    rc_cb, _ = c6s(kb)
    rc_pgb, text_pgb = run_tool([JPG, "--c6s", str(rc_cb)] + kb)
    print("      judge_pg.py on the as-built four (described; for the clause 'both arms fail PG-RACE'):")
    print("\n".join("         " + x for x in text_pgb.splitlines()))
    D["part_c_as_built_pg_holds"] = rc_pgb == 0
    r_dev, r_b, r_l = gates
    print("   the Gate's rungs by seed (1 = pass):")
    for label, r, seeds in (("lever 101-104", r_dev, DEV), ("as built 1801-1808", r_b, FRESH), ("lever 1801-1808", r_l, FRESH)):
        print(f"      {label}: " + "; ".join(f"{s} " + "".join(str(int(r[s].get(k, False))) for k in ("R1", "R2", "R3", "R4", "R5"))
                                          for s in seeds))
    D["gate"] = {"lever_dev": {str(s): r_dev[s] for s in DEV}, "as_built_fresh": {str(s): r_b[s] for s in FRESH},
                 "lever_fresh": {str(s): r_l[s] for s in FRESH}}
    sim = {}
    for g, (name, seeds) in SIMILAR.items():
        for s in seeds:
            f = gate_file(d, g, name, "similar", s)
            if os.path.exists(f):
                o = json.load(open(f))
                sim.setdefault(g, {})[str(s)] = {"A_kept": o.get("A_kept"), "S_after_S": o.get("S_after_S")}
    if sim:
        print("   the Gate's similar part (A_kept, S_after_S by seed):")
        for g, v in sim.items():
            ss = [x["S_after_S"] for x in v.values() if x["S_after_S"] is not None]
            print(f"      {g}: " + "; ".join(f"{s} {x['A_kept'] if x['A_kept'] is None else round(x['A_kept'], 3)}"
                                          f" {x['S_after_S'] if x['S_after_S'] is None else round(x['S_after_S'], 3)}"
                                          for s, x in v.items()) + f"; mean S_after_S {mean(ss):.3f} over {len(ss)} seeds")
    else:
        print("   the Gate's similar part: not run")
    D["similar"] = sim
    print("   the step in depth: accuracy at 64 back less accuracy at 32 back, by seed, at 48 and 96 per combination:")
    step = {}
    for arm, deep, shallow in (("as built", "C64f", "A32b"), ("lever", "B64l", "A32l")):
        step[arm] = {P: {s: acc(B[f"{deep}_{s}"][P]) - acc(A[f"{shallow}_{s}"][P]) for s in SEEDS} for P in (48, 96)}
        for P in (48, 96):
            v = step[arm][P]
            print(f"      {arm} at {P}: " + ", ".join(f"{s} {x:+.3f}" for s, x in v.items())
                  + f"; mean {mean(list(v.values())):+.4f}, sd {sd(list(v.values())):.4f}")
    D["step_in_depth"] = step
    return json.loads(json.dumps(D, default=lambda x: x.item() if hasattr(x, "item") else str(x)))


def main():
    args = [a for a in sys.argv[1:] if a != "--dry"]
    dry = "--dry" in sys.argv
    if len(args) < 2:
        raise SystemExit("usage: judge_1244.py smoke|lc3|lines D1244_DIR [C64F_DIR] [K6_DIR] [--dry]")
    mode, d = args[:2]
    if mode == "smoke":
        return smoke(d)
    if mode == "lc3":
        return lc3(d)
    if mode == "lines":
        rest = args[2:] + [None] * 2
        return lines(d, rest[0] or C64F, rest[1] or K6, dry)
    raise SystemExit("mode must be smoke, lc3 or lines")


if __name__ == "__main__":
    sys.exit(main())
