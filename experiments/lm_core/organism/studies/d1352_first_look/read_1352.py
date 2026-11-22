"""11.352 reader (a development look, not a registered test; written before any of its runs exists).
usage: read_1352.py D        (D = foundation-runs/d1352); run once, after the driver's "11.352 done".
Two arms on seed 107 at 32 back, 256 per combination, noise paths 0, 1, 2: B107_t<p> (the standing configuration with
cycle "exact" and pacemaker 64) and F107_t<p> (the same plus measure_first). The helpers law, acc and valid are the
ladder's and the pacemaker test's own (judge_1256.py, judge_1214.py), imported unchanged.
Prints: each run's recorded settings; accuracy at 24, 48, 96, 160 and 256 for every run; the arms' means and their
difference at each checkpoint, with the spread over the three paths; validity at 256 by the ladder's rule; the largest
answer column; homes in use; items whose learning runs idled, held windows and wall time. There is no line."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.dirname(HERE)
os.environ["D1256_STUDIES"] = STUDIES
sys.path.insert(0, os.path.join(STUDIES, "d1256_pacemaker_test"))
import judge_1256 as j56  # noqa: E402

PATHS, CKS, SEED, DEPTH, PER = (0, 1, 2), [24, 48, 96, 160, 256], 107, 32, 256


def main(d):
    runs = f"{d}/runs"
    names = {a: [f"{a}{SEED}_t{t}" for t in PATHS] for a in ("B", "F")}
    need = [f"{runs}/{n}{e}" for a in names for n in names[a] for e in (".json", ".json.law.json", ".pm.json")]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing[:12]))
        return 1
    ok, laws = True, {}
    for a in ("B", "F"):
        for t, n in zip(PATHS, names[a]):
            j, got = json.load(open(f"{runs}/{n}.json")), j56.extra_of(f"{runs}/{n}.json")
            lw = json.load(open(f"{runs}/{n}.json.law.json"))
            laws[n] = j56.law(runs, n)
            good = (j.get("depth") == DEPTH and int(j.get("per_combo", -1)) == PER and int(j.get("seed", -1)) == SEED
                    and got.get("cycle") == "exact" and got.get("pacemaker") == 64 and "one_turn" not in got
                    and (got.get("measure_first") is True if a == "F" else "measure_first" not in got)
                    and int(j.get("noise_tag", 0) or 0) == t and int(lw.get("noise_tag", 0) or 0) == t
                    and sorted(laws[n]) == CKS)
            ok &= bool(good)
            print(f"   {n}: depth {j.get('depth')}, per combination {j.get('per_combo')}, seed {j.get('seed')}, cycle {got.get('cycle')}, pacemaker "
                  f"{got.get('pacemaker')}, measure_first {got.get('measure_first', 'absent')}, noise path {j.get('noise_tag', 0)}, "
                  f"checkpoints {sorted(laws[n])}: {'ok' if good else 'WRONG'}")
    if not ok:
        print("a run does not record what was asked: nothing is read")
        return 1
    print("accuracy by checkpoint (24, 48, 96, 160, 256):")
    mean = {}
    for a, label in (("B", "as built"), ("F", "measure first")):
        for n in names[a]:
            print(f"   {n}: " + "  ".join(f"{j56.acc(laws[n][P]):.3f}" for P in CKS))
        mean[a] = {P: sum(j56.acc(laws[n][P]) for n in names[a]) / len(PATHS) for P in CKS}
        spread = {P: (min(j56.acc(laws[n][P]) for n in names[a]), max(j56.acc(laws[n][P]) for n in names[a])) for P in CKS}
        print(f"   {label}, mean of three paths: " + "  ".join(f"{mean[a][P]:.3f}" for P in CKS)
              + "   (lowest and highest path: " + ", ".join(f"{spread[P][0]:.3f} to {spread[P][1]:.3f}" for P in CKS) + ")")
    print("   measure first less as built: " + "  ".join(f"{mean['F'][P] - mean['B'][P]:+.3f}" for P in CKS))
    print("   path by path at 256: " + ", ".join(f"t{t} {j56.acc(laws[f'F{SEED}_t{t}'][256]) - j56.acc(laws[f'B{SEED}_t{t}'][256]):+.3f}" for t in PATHS))
    print("at 256, by run: valid by the ladder's rule (homes in use, the higher null), training targets right, wall time:")
    for a in ("B", "F"):
        for n in names[a]:
            ck, j = laws[n][256], json.load(open(f"{runs}/{n}.json"))
            v, nl = j56.valid(ck)
            pm = json.load(open(f"{runs}/{n}.pm.json"))
            st, rep = pm["counters"]["stats"], pm["report"]
            print(f"   {n}: {'valid' if v else 'NOT VALID'} (homes {ck['in_use']}, nulls {nl:.3f}); training targets {j['training']['target']:.3f}; "
                  f"items whose learning runs idled {st.get('cycle_idle_learns', 0)} of {pm['counters']['trials']}; held windows {sum(rep['held'].values())} "
                  f"{rep['held']}; cycles cut {rep['cut']}; searches after a failure {st.get('sibling_failures', 0)}; {j['seconds'] / 3600:.1f} h")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
