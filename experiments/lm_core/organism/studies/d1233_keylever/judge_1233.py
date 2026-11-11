"""11.233: THE KEY-WRITE LEVER'S LAUNCH GUARD AND LINES, as preregistered (written before any lever run exists).
Arm: FCXP0KS with write_keys "none" (the learning write leaves a home's couplings with the senses alone).

  judge_1233.py guard D1233_DIR [LADDER_RUNS_DIR]
      The launch guard, on the two guard runs KG16_{105,106}_t0 (the lever at 16 back to 48 per combination). Holds
      (exit status 0) if on each seed the lever's accuracy at 48 is at least the smallest of the as-built ladder's
      three paths at its checkpoint 48 (L16_{seed}_t0..t2) minus 0.10, and its contexts and fillers are recalled at
      0.95 or better. Anything else, a missing file included, is status 1: the batch is not launched.

  judge_1233.py lines D1233_DIR [LADDER_RUNS_DIR] [D1225_DIR]
      Nothing is judged on a part: with a file missing the script prints which and stops (status 1).
      Lever runs: KL32_{105,106}_t{3,4,5} (32 back to 512 per combination). As built: HZ32_{105,106}_t4 (this batch),
      HZ32_{105,106}_t3 and L32_{105,106}_t{0,1,2} (the ladder's folder).
      Controls (read first): K-C1, K-C1b, K-C2 (the driver's smoke files), K-C3 (key_step.py's pass on each lever
      organism: no key changed at a learning write or outside a tuning window; hooks read-only on the two compared).
      WEAR     filler homes with at least 2,000 hearings (key_wear.py, unchanged): the median of
               (r - 1.01 / n) / n is at most a quarter of the law's rate 2.572e-5 on at least 5 of the 6 organisms.
      ACCEPT   the share of searches that accept no memory over 384 to 512 is at most 0.02 on at least 5 of 6.
      LEARN    the six lever runs' mean accuracy is not below the ten as-built runs' mean by more than 0.08 at 96,
               0.03 at 160 and 0.03 at 256 (both arms hold the two seeds in equal numbers).
      HORIZON  at 512 the lever's mean is at least 0.97 on each seed and every lever run is at least 0.95.
      VALID    every lever run is valid at 512 (judge_1214.valid).
      H-BOUND  on each lever run the largest answer column is at most 2 at every checkpoint and in the certificate,
               and the bound acted.
      PHYSICS  judge_c6s.py's exit status on the six lever runs (it audits FCXP0KS's forms, not the lever itself).
      Described, no line: every run's curve, shares by stretch, slots, births, certified share, clean keys."""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
from judge_1214 import valid  # noqa: E402

LADDER = "/Users/parzival/workspace/foundation-runs/d1215/runs_ks"
D1225 = "/Users/parzival/workspace/foundation-runs/d1225"
A0, RHO, FLOOR, KAPPA, EPS = 1.01, 2.572e-5, 2000.0, 2.0, 1e-9
SEEDS = (105, 106)
LEVER = [f"KL32_{s}_t{t}" for s in SEEDS for t in (3, 4, 5)]
MARKS = [24, 48, 96, 160, 256, 384, 512]


def law(folder, name):
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{name}.json.law.json"))["checkpoints"]}


def acc(ck):
    return float(ck["eval"]["target"])


def guard(d, ladder):
    ok = True
    for s in SEEDS:
        f = f"{d}/runs/KG16_{s}_t0.json.law.json"
        refs = [f"{ladder}/L16_{s}_t{t}.json.law.json" for t in (0, 1, 2)]
        if not all(os.path.exists(x) for x in [f] + refs):
            print(f"seed {s}: a file is missing")
            ok = False
            continue
        end = law(f"{d}/runs", f"KG16_{s}_t0")[48]
        ref = [acc(law(ladder, f"L16_{s}_t{t}")[48]) for t in (0, 1, 2)]
        line = min(ref) - 0.10
        a, c, fl = acc(end), float(end["eval"]["context"]), float(end["eval"].get("filler", 1.0))
        good = a >= line and c >= 0.95 and fl >= 0.95
        ok &= good
        print(f"seed {s}: lever at 48 {a:.3f} (as built " + ", ".join(f"{x:.3f}" for x in ref) + f"; line {line:.3f});"
              f" contexts {c:.3f}, fillers {fl:.4f} (asked 0.95): {'ok' if good else 'FAIL'}")
    print("LAUNCH GUARD", "HOLDS" if ok else "DOES NOT HOLD")
    return 0 if ok else 1


def share(cks, lo, hi):
    a = cks[hi]["stats"]
    b = cks[lo]["stats"] if lo else {"no_accept": 0, "searches": 0}
    return (a["no_accept"] - b["no_accept"]) / max(a["searches"] - b["searches"], 1)


def wear(path):
    homes = [h for h in json.load(open(path))["homes"] if h["role"] == "filler" and h["n_eff"] >= FLOOR]
    rate = [(h["r"] - A0 / h["n_eff"]) / h["n_eff"] for h in homes]
    return homes, rate


def last_line(path):
    lines = [x for x in open(path).read().splitlines() if x.strip()]
    return lines[-1] if lines else ""


def controls(d):
    out, ok = [], True
    c1 = last_line(f"{d}/smoke/kc1.txt") == "K-C1 HOLDS"
    t = open(f"{d}/smoke/kc1b.txt").read()
    c1b = last_line(f"{d}/smoke/kc1b.txt") == "K-C1 FAILS" and "organism C: DIFFERENT" in t
    c2 = last_line(f"{d}/smoke/kc2.txt") == "K-C2 HOLDS"
    out.append(f"K-C1 (the switch at its default is the ladder's code, bit for bit): {'holds' if c1 else 'FAILS'}")
    out.append(f"K-C1b (the lever run is not the as-built run): {'holds' if c1b else 'FAILS'}")
    out.append(f"K-C2 (one write under 'none': key rows untouched, the rest as under 'all'): {'holds' if c2 else 'FAILS'}")
    ok &= c1 and c1b and c2
    for n in LEVER:
        kind = np.load(f"{d}/ks/{n}.steps.npz")["ints"][:, 1]
        k0, k1, k2 = (int((kind == k).sum()) for k in (0, 1, 2))
        good = k0 > 0 and k1 == 0 and k2 == 0
        ok &= good
        out.append(f"K-C3 {n}: key changes at a tuning window {k0}, at a learning write {k1}, outside both {k2}:"
                   f" {'holds' if good else 'FAILS'}")
    for s in SEEDS:
        ro = bool(json.load(open(f"{d}/ks/KL32_{s}_t3.compare.json"))["hooks_read_only"])
        ok &= ro
        out.append(f"K-C3 KL32_{s}_t3: the hooks only read: {'holds' if ro else 'FAILS'}")
    return ok, out


def lines(d, ladder, d1225):
    runs = f"{d}/runs"
    new_asb = [f"HZ32_{s}_t4" for s in SEEDS]
    old_hz = [f"HZ32_{s}_t3" for s in SEEDS]
    old_l = [f"L32_{s}_t{t}" for s in SEEDS for t in (0, 1, 2)]
    need = [f"{runs}/{n}{e}" for n in LEVER + new_asb for e in (".json", ".json.law.json", ".json.cert.json")]
    need += [f"{d}/wear/W_{n}.json" for n in LEVER + new_asb] + [f"{d1225}/W_{n}.json" for n in old_hz]
    need += [f"{d}/ks/{n}.steps.npz" for n in LEVER] + [f"{d}/ks/KL32_{s}_t3.compare.json" for s in SEEDS]
    need += [f"{d}/smoke/{x}.txt" for x in ("kc1", "kc1b", "kc2")]
    need += [f"{ladder}/{n}{e}" for n in old_hz + old_l for e in (".json.law.json", ".json.cert.json")]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(missing[:12]), f"({len(missing)} files)")
        return 1
    ok_c, text = controls(d)
    print("\n".join(text))
    if not ok_c:
        print("A control fails: the lines are not read.")
        return 1
    L = {n: law(runs, n) for n in LEVER}
    A = {n: law(runs, n) for n in new_asb}
    A.update({n: law(ladder, n) for n in old_hz + old_l})
    res = {}
    # WEAR
    print("WEAR (filler homes with at least 2,000 hearings; rate = (r - 1.01 / n) / n over the law's 2.572e-5)")
    good = 0
    for n in LEVER + new_asb + old_hz:
        homes, rate = wear(f"{d}/wear/W_{n}.json" if n in LEVER + new_asb else f"{d1225}/W_{n}.json")
        if not homes:
            print(f"   {n}: no such home")
            continue
        med = float(np.median(rate)) / RHO
        if n in LEVER:
            good += int(med <= 0.25)
        print(f"   {n}: homes {len(homes):3d}  hearings {min(h['n_eff'] for h in homes):6.0f}-"
              f"{max(h['n_eff'] for h in homes):6.0f}  clean median {np.median([h['clean'] for h in homes]):.4f}"
              f" (least {min(h['clean'] for h in homes):.4f})  rate median {med:+.3f} of the law's"
              + ("" if n not in LEVER else f"  {'ok' if med <= 0.25 else 'over'}"))
    res["WEAR"] = bool(good >= 5)
    print(f"   at most a quarter of the law's rate on {good} of 6 lever organisms (asked 5): {'HOLDS' if res['WEAR'] else 'FAILS'}")
    # ACCEPT
    print("ACCEPT (share of searches that accept no memory, by stretch)")
    good = 0
    for n in LEVER + new_asb + old_hz:
        cks = L.get(n) or A[n]
        sh = [share(cks, lo, hi) for lo, hi in zip([0] + MARKS, MARKS)]
        if n in LEVER:
            good += int(sh[-1] <= 0.02)
        print(f"   {n}: " + "  ".join(f"{hi} {x:.4f}" for hi, x in zip(MARKS, sh))
              + ("" if n not in LEVER else f"  {'ok' if sh[-1] <= 0.02 else 'over'}"))
    res["ACCEPT"] = bool(good >= 5)
    print(f"   at most 0.02 over 384 to 512 on {good} of 6 lever runs (asked 5): {'HOLDS' if res['ACCEPT'] else 'FAILS'}")
    # LEARN
    print("LEARN (accuracy by checkpoint; lever's six against the as-built ten)")
    for n in LEVER + new_asb + old_hz + old_l:
        cks = L.get(n) or A[n]
        print(f"   {n}: " + "  ".join(f"{P} {acc(cks[P]):.3f}" for P in MARKS if P in cks))
    parts = []
    for P, tol in ((96, 0.08), (160, 0.03), (256, 0.03)):
        lm = float(np.mean([acc(L[n][P]) for n in LEVER]))
        am = float(np.mean([acc(A[n][P]) for n in new_asb + old_hz + old_l]))
        parts.append(lm >= am - tol)
        print(f"   at {P}: lever {lm:.3f}, as built {am:.3f}, difference {lm - am:+.3f} (asked at least {-tol:+.2f}):"
              f" {'ok' if parts[-1] else 'FAIL'}")
    res["LEARN"] = bool(all(parts))
    print(f"   LEARN {'HOLDS' if res['LEARN'] else 'FAILS'}")
    # HORIZON
    ends = {n: acc(L[n][512]) for n in LEVER}
    by_seed = {s: float(np.mean([ends[f'KL32_{s}_t{t}'] for t in (3, 4, 5)])) for s in SEEDS}
    asb_end = {s: [acc(A[f'HZ32_{s}_t{t}'][512]) for t in (3, 4)] for s in SEEDS}
    res["HORIZON"] = bool(all(v >= 0.97 for v in by_seed.values()) and all(v >= 0.95 for v in ends.values()))
    print("HORIZON (accuracy at 512): " + "; ".join(
        f"seed {s} lever mean {by_seed[s]:.3f} (as built " + ", ".join(f"{x:.3f}" for x in asb_end[s]) + ")"
        for s in SEEDS) + f"; least lever run {min(ends.values()):.3f} (asked 0.97 a seed, 0.95 a run):"
        f" {'HOLDS' if res['HORIZON'] else 'FAILS'}")
    # VALID, H-BOUND, PHYSICS
    val = {n: valid(L[n][512]) for n in LEVER}
    res["VALID"] = bool(all(v[0] for v in val.values()))
    print("VALID at 512: " + ", ".join(f"{n} {'ok' if v[0] else 'INVALID'} (slots {L[n][512]['in_use']}, nulls {v[1]:.3f})"
                                        for n, v in val.items()) + f": {'HOLDS' if res['VALID'] else 'FAILS'}")
    bad = []
    for n in LEVER:
        cols = [c.get("max_answer_column") for c in L[n].values()]
        cert = json.load(open(f"{runs}/{n}.json.cert.json"))
        if any(c is None or c > KAPPA + EPS for c in cols) or not cert["bound"]["holds"] \
                or not L[n][512]["stats"].get("answer_gain_cut", 0) > 0:
            bad.append(n)
    res["H-BOUND"] = not bad
    print(f"H-BOUND: {'HOLDS' if not bad else 'FAILS on ' + ', '.join(bad)}")
    rc = subprocess.run([sys.executable, os.path.join(HERE, "..", "d1215_homeostasis", "judge_c6s.py")]
                        + [f"{runs}/{n}.json" for n in LEVER], capture_output=True, text=True)
    res["PHYSICS"] = rc.returncode == 0
    print(f"PHYSICS (judge_c6s on the six lever runs; it audits FCXP0KS's forms, not the lever):"
          f" {'PASSES' if res['PHYSICS'] else 'FAILS'}")
    if rc.returncode:
        print(rc.stdout[-1500:])
    # described
    print("Described, no line")
    for n in LEVER + new_asb + old_hz:
        cks = L.get(n) or A[n]
        folder = runs if n in LEVER + new_asb else ladder
        cert = json.load(open(f"{folder}/{n}.json.cert.json"))
        st = cks[512]["stats"]
        born = sum(int(st.get(k, 0)) for k in ("born_novelty", "born_open", "born_race", "born_recruit"))
        print(f"   {n}: slots in use {cks[512]['in_use']}, births {born}, certified share {cert['share_certified']:.3f},"
              f" no filler lit {cert['share_no_filler_lit']:.3f}, owners right {cert['owner_right']:.3f},"
              f" searches {st['searches']}, tuning runs {st.get('tune_runs', 0)}, writes to lit homes {st.get('lit_writes', 0)}")
    print("SUMMARY: " + ", ".join(f"{k} {'holds' if v else 'FAILS'}" for k, v in res.items()))
    json.dump(res, open(f"{d}/judge_lines.json", "w"), indent=1)
    return 0


def main():
    mode, d = sys.argv[1:3]
    ladder = sys.argv[3] if len(sys.argv) > 3 else LADDER
    d1225 = sys.argv[4] if len(sys.argv) > 4 else D1225
    if mode == "guard":
        return guard(d, ladder)
    if mode == "lines":
        return lines(d, ladder, d1225)
    raise SystemExit("mode must be guard or lines")


if __name__ == "__main__":
    sys.exit(main())
