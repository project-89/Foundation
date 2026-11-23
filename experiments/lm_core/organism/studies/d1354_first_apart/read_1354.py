"""11.354 reader (a development look, not a registered test; written before any of its runs exists).
usage: read_1354.py D54 D52        (foundation-runs/d1354 and foundation-runs/d1352); run once, after "11.354 done".
Seed 107, 32 back, 256 per combination. Four arms:
  B    as built (cycle "exact", pacemaker 64): 11.352's stored paths 0 to 2 and the new paths 3 and 4
  F    11.352's stored runs with `measure_first` alone (the fault of 11.353 in them): paths 0 to 2
  FK   `measure_first` with `keep_recall`: paths 0 to 5
  PK   the control, `measure_first` "peek" with `keep_recall`: paths 0 to 5
and the twin KT107_t2 (`keep_recall` alone, run as 11.352 ran B107_t2) against the stored B107_t2.
The helpers law, acc, valid and extra_of are the ladder's and the pacemaker test's own (judge_1256.py), imported unchanged.
Prints: the twin's two comparisons; each run's settings; for every life its evaluation at 256, validity, homes and
counters; training targets by blocks of 256 sequences; the counters after 384, 768, 1,536 and 2,560 sequences; the
arms' numbers at 256 and their differences. There is no line."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.dirname(HERE)
os.environ["D1256_STUDIES"] = STUDIES
sys.path.insert(0, os.path.join(STUDIES, "d1256_pacemaker_test"))
import judge_1256 as j56  # noqa: E402

SEED, DEPTH, PER, CKS = 107, 32, 256, [24, 48, 96, 160, 256]
SNAPS = [384, 768, 1536, 2560]                      # 24, 48, 96, 160 per combination


def arms(d54, d52):
    return {"B": [(d52, f"B107_t{t}") for t in (0, 1, 2)] + [(d54, f"B107_t{t}") for t in (3, 4)],
            "F": [(d52, f"F107_t{t}") for t in (0, 1, 2)],
            "FK": [(d54, f"FK107_t{t}") for t in range(6)],
            "PK": [(d54, f"PK107_t{t}") for t in range(6)]}


WANT = {"B": {}, "F": {"measure_first": True}, "FK": {"measure_first": True, "keep_recall": True},
        "PK": {"measure_first": "peek", "keep_recall": True}, "KT": {"keep_recall": True}}
LABEL = {"B": "as built", "F": "measure_first alone (11.352, the fault in it)", "FK": "measure_first with keep_recall",
         "PK": "the control (peek) with keep_recall"}


def settings_ok(runs, n, arm, t, cks):
    j, got = json.load(open(f"{runs}/{n}.json")), j56.extra_of(f"{runs}/{n}.json")
    lw = json.load(open(f"{runs}/{n}.json.law.json"))
    opts = {k: got[k] for k in ("measure_first", "keep_recall", "one_turn") if k in got}
    good = (j.get("depth") == DEPTH and int(j.get("per_combo", -1)) == PER and int(j.get("seed", -1)) == SEED
            and got.get("cycle") == "exact" and got.get("pacemaker") == 64 and opts == WANT[arm]
            and int(j.get("noise_tag", 0) or 0) == t and int(lw.get("noise_tag", 0) or 0) == t
            and sorted(j56.law(runs, n)) == cks)
    print(f"   {n}: depth {j.get('depth')}, per combination {j.get('per_combo')}, seed {j.get('seed')}, cycle {got.get('cycle')}, "
          f"pacemaker {got.get('pacemaker')}, options {opts or 'none'}, noise path {j.get('noise_tag', 0)}, "
          f"checkpoints {sorted(j56.law(runs, n))}: {'ok' if good else 'WRONG'}")
    return bool(good)


def tool(script, *args):
    r = subprocess.run([sys.executable, "-B", script, *args], capture_output=True, text=True)
    lines = [x for x in r.stdout.splitlines() if x.strip()]
    return (lines[-1] if lines else "(no output) " + r.stderr[-300:]), lines


def searches(st):
    return st.get("sibling_new", 0) + st.get("sibling_existing", 0) + st.get("sibling_none", 0)


def main(d54, d52):
    r54, r52 = f"{d54}/runs", f"{d52}/runs"
    A = arms(r54, r52)
    need = [f"{r}/{n}{e}" for a in A for r, n in A[a] for e in (".json", ".json.law.json", ".pm.json", ".final.pkl")]
    need += [f"{r54}/KT107_t2{e}" for e in (".json", ".json.law.json", ".pm.json", ".final.pkl", ".json.trace.npz")]
    need += [f"{r}/{n}.json.snaps.json" for a in ("FK", "PK") for r, n in A[a]] + [f"{r54}/B107_t{t}.json.snaps.json" for t in (3, 4)]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing[:12]))
        return 1
    print("settings as recorded:")
    ok = settings_ok(r54, "KT107_t2", "KT", 2, CKS)
    for a in A:
        for r, n in A[a]:
            ok &= settings_ok(r, n, a, int(n.rsplit("_t", 1)[1]), CKS if r == r52 else [PER])
    if not ok:
        print("a run does not record what was asked: nothing is read")
        return 1
    print("the twin of a whole life: KT107_t2 (keep_recall alone) against 11.352's stored B107_t2:")
    last, lines = tool(os.path.join(STUDIES, "d1233_keylever", "same_run.py"), STUDIES, r52, "B107_t2", r54, "KT107_t2")
    print("   same_run.py:", last, "; lines that say DIFFERENT:", [x for x in lines if "DIFFERENT" in x][:8] or "none")
    last, lines = tool(os.path.join(HERE, "slow_same.py"), STUDIES, f"{r52}/B107_t2.final.pkl", f"{r54}/KT107_t2.final.pkl")
    print("   slow_same.py:", last, ";", "; ".join(x for x in lines if x.startswith("different") or x.startswith("counters")))
    print("each life at 256 per combination: evaluation targets right of 384; valid by the ladder's rule (homes, the higher null); "
          "training targets; searches after a failure; exemptions of lit homes; outcomes with no home lit, more than one, another "
          "one (of the outcomes read); the lit set moved across the learning runs (to none, to more than one, otherwise); failure "
          "row writes; context splits; gate openings; nothing accepted; idle learning items; held windows; cycles cut; hours")
    acc, val = {}, {}
    for a in A:
        print(f"  {a}: {LABEL[a]}")
        for r, n in A[a]:
            ck, j = j56.law(r, n)[PER], json.load(open(f"{r}/{n}.json"))
            v, nl = j56.valid(ck)
            pm = json.load(open(f"{r}/{n}.pm.json"))
            st, rep = ck["stats"], pm["report"]          # the organism's counters after training (the law file's last entry)
            acc[(a, n)], val[(a, n)] = j56.acc(ck), bool(v)
            print(f"   {n}: {round(j56.acc(ck) * 384)} ({j56.acc(ck):.3f}); {'valid' if v else 'NOT VALID'} (homes {ck['in_use']}, nulls {nl:.3f}); "
                  f"training {j['training']['target']:.3f}; searches {searches(st)}; exemptions {st.get('sibling_failures', 0)}; "
                  f"none lit {st.get('outcome_lit_none', 0)}, more than one {st.get('outcome_lit_multi', 0)}, another {st.get('outcome_lit_other', 0)} "
                  f"(of {st.get('outcome_lit', 0)}); moved {st.get('address_moved', 0)} ({st.get('address_moved_none', 0)}, "
                  f"{st.get('address_moved_multi', 0)}, {st.get('address_moved_other', 0)}); row writes {st.get('context_depressions', 0)}; "
                  f"splits {st.get('context_splits', 0)}; gate {st.get('phys_gate_opened', 0)}; nothing accepted {st.get('no_accept', 0)}; "
                  f"idle {st.get('cycle_idle_learns', 0)}; held {sum(rep['held'].values())}; cut {rep['cut']}; {j['seconds'] / 3600:.1f} h")
    print("training targets right by blocks of 256 sequences (16 blocks):")
    for a in A:
        for r, n in A[a]:
            c = json.load(open(f"{r}/{n}.json"))["train_curve"]
            print(f"   {n} ({a}): " + " ".join(f"{sum(c[i:i + 256]) / 256:.2f}" for i in range(0, 4096, 256)))
    print("counters after 384, 768, 1,536 and 2,560 sequences (24, 48, 96, 160 per combination): homes; outcomes with no home lit; "
          "more than one; the lit set moved; searches after a failure; failure row writes")
    for a in A:
        for r, n in A[a]:
            if r == r52:                      # 11.352's runs: the checkpoints' copies (these counters are not touched by an evaluation)
                lw = j56.law(r, n)
                rows = [(lw[p]["in_use"], lw[p]["stats"]) for p in CKS[:4]]
            else:
                sn = {s["sequences"]: s for s in json.load(open(f"{r}/{n}.json.snaps.json"))["snaps"]}
                rows = [(sn[q]["in_use"], sn[q]["stats"]) if q in sn else (None, {}) for q in SNAPS]
            print(f"   {n} ({a}): " + "  ".join(
                f"[{u}; {s.get('outcome_lit_none', 0)}; {s.get('outcome_lit_multi', 0)}; {s.get('address_moved', 0)}; {searches(s)}; "
                f"{s.get('context_depressions', 0)}]" for u, s in rows))
    print("the arms at 256: lives, valid, mean of the evaluation, lowest and highest life:")
    mean = {}
    for a in A:
        xs = [acc[(a, n)] for _, n in A[a]]
        mean[a] = sum(xs) / len(xs)
        print(f"   {a} ({LABEL[a]}): {len(xs)} lives, {sum(val[(a, n)] for _, n in A[a])} valid, mean {mean[a]:.3f}, {min(xs):.3f} to {max(xs):.3f}")
    print(f"   differences of the means: FK less B {mean['FK'] - mean['B']:+.3f}; PK less B {mean['PK'] - mean['B']:+.3f}; "
          f"FK less PK {mean['FK'] - mean['PK']:+.3f}; F less B {mean['F'] - mean['B']:+.3f} (11.352 printed -0.243 with three B lives)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
