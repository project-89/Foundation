"""Post hoc look at the six runs of 11.352, written AFTER the reader's output was seen (16:23, 2026-11-22).
usage: posthoc_353.py RUNS_ROOT      (RUNS_ROOT = foundation-runs). Reads stored JSON and npz only; runs no dynamics.
Parts: 1 raw counts behind the reader's accuracies; 2 the stored settings that decide where the outcome's address is
read; 3 the life's counters side by side; 4 the counters at each checkpoint; 5 training targets by blocks of 256
sequences and homes first winning by block; 6 every stored 32-back run with a law file (stand-ins and smokes left
out): splits, collapses, failures set aside."""
import collections
import glob
import json
import os
import sys

import numpy as np

R = sys.argv[1]
D = f"{R}/d1352/runs"
NAMES = [f"{a}107_t{t}" for a in "BF" for t in (0, 1, 2)]
CKS = [24, 48, 96, 160, 256]


def dct(x):
    return x if isinstance(x, dict) else {}


J = {n: json.load(open(f"{D}/{n}.json")) for n in NAMES}
LAW = {n: {int(c["P"]): c for c in json.load(open(f"{D}/{n}.json.law.json"))["checkpoints"]} for n in NAMES}
PM = {n: json.load(open(f"{D}/{n}.pm.json")) for n in NAMES}

print("PART 1. evaluation targets right, of 384, at each checkpoint (24, 48, 96, 160, 256)")
tot = {}
for n in NAMES:
    row = []
    for P in CKS:
        e = LAW[n][P]["eval"]
        a = e["target"] if isinstance(e, dict) else e
        row.append(int(round(a * 384)))
        assert abs(row[-1] / 384 - a) < 1e-9, (n, P, a)
    tot[n] = row
    print(f"   {n}: " + "  ".join(f"{c:3d} ({c / 384:.4f})" for c in row))
for a, lab in (("B", "as built"), ("F", "measure first")):
    s = [sum(tot[f"{a}107_t{t}"][i] for t in (0, 1, 2)) for i in range(5)]
    print(f"   {lab}: of 1152: " + "  ".join(f"{c:4d} ({c / 1152:.4f})" for c in s))
sb = [sum(tot[f"B107_t{t}"][i] for t in (0, 1, 2)) for i in range(5)]
sf = [sum(tot[f"F107_t{t}"][i] for t in (0, 1, 2)) for i in range(5)]
print("   measure first less as built: " + "  ".join(f"{(f - b) / 1152:+.4f}" for f, b in zip(sf, sb)))
print("   the same over paths 0 and 1 only: " + "  ".join(
    f"{(tot['F107_t0'][i] + tot['F107_t1'][i] - tot['B107_t0'][i] - tot['B107_t1'][i]) / 768:+.4f}" for i in range(5)))
print("   final evaluation, by kind of item:")
for n in NAMES:
    e = J[n]["eval"]
    print(f"      {n}: context {e['context']:.4f}, target {e['target']:.4f}, filler {e['filler']:.4f}; training: "
          + ", ".join(f"{k} {v:.4f}" for k, v in J[n]["training"].items()))

print("PART 2. stored settings that decide where the outcome's address and the failure's shares are read")
ex = dct(J["F107_t2"].get("extra"))
for k in ("evidence", "evidence_address", "failure_credit", "write_target", "failure_write", "protect", "failure_cut",
          "gain_split", "context_mode", "cycle", "pacemaker", "measure_first", "one_turn", "selection", "failure_home"):
    print(f"   {k}: {ex.get(k, 'absent (the class default)')}")
eb = dct(J["B107_t2"].get("extra"))
print("   keys in F's settings and not in B's:", sorted(set(ex) - set(eb)), "; in B's and not in F's:", sorted(set(eb) - set(ex)),
      "; differing values:", sorted(k for k in set(ex) & set(eb) if ex[k] != eb[k]))

print("PART 3. the life's counters (pm report), six runs")
keys = ["born_open", "born_novelty", "born_race", "born_recruit", "born_split", "context_splits", "no_accept", "novelty_races",
        "sibling_failures", "sibling_new", "sibling_existing", "sibling_none", "family_fail", "cycle_idle_learns",
        "cycle_idle_tunes", "tune_multi", "searches"]
print("   %-18s" % "counter" + "".join("%9s" % n[:7] for n in NAMES))
for k in keys:
    print("   %-18s" % k + "".join("%9s" % PM[n]["counters"]["stats"].get(k, 0) for n in NAMES))
print("   %-18s" % "trials" + "".join("%9s" % PM[n]["counters"]["trials"] for n in NAMES))
print("   %-18s" % "held windows" + "".join("%9s" % sum(PM[n]["report"]["held"].values()) for n in NAMES))

print("PART 4. cumulative counters at each checkpoint (24, 48, 96, 160, 256)")
for k in ("in_use", "outcome_lit", "outcome_lit_none", "outcome_lit_multi", "outcome_lit_other", "sibling_failures",
          "sibling_new", "context_splits", "phys_gate_opened", "context_depressions", "family_fail", "no_accept"):
    print("   " + k)
    for n in NAMES:
        vals = [LAW[n][P]["in_use"] if k == "in_use" else LAW[n][P]["stats"].get(k, 0) for P in CKS]
        print("      %s  %s" % (n, "  ".join("%7s" % v for v in vals)))
print("   training accuracy up to each checkpoint (context, target, filler):")
for n in NAMES:
    print("      %s  %s" % (n, "  ".join("(%.3f %.3f %.4f)" % (LAW[n][P]["training"]["context"], LAW[n][P]["training"]["target"],
                                                                LAW[n][P]["training"]["filler"]) for P in CKS)))

print("PART 5. training targets right by blocks of 256 sequences (16 blocks); homes first winning, by block")
for n in NAMES:
    c = np.array(J[n]["train_curve"], float)
    assert len(c) == 4096
    print("   %s  %s" % (n, " ".join("%.2f" % c[i:i + 256].mean() for i in range(0, 4096, 256))))
for n in NAMES:
    p = np.load(f"{D}/{n}.json.trace.npz")["pres"]          # (sequence, position, cue, winning home, 1)
    first = {}
    for s, h in zip(p[:, 0], p[:, 3]):
        if int(h) not in first:
            first[int(h)] = int(s)
    b = np.bincount(np.array(list(first.values())) // 256, minlength=16)
    print("   %s  homes first winning: %s  (in all %d)" % (n, " ".join(str(x) for x in b), len(first)))
print("   split_trials recorded:", {n: J[n].get("split_trials") for n in NAMES})

print("PART 6. every stored 32-back run with a law file under foundation-runs (snapshots, this look, stand-ins, dry runs and smokes left out)")
rows, skipped = [], collections.Counter()
for law in glob.glob(f"{R}/**/*.json.law.json", recursive=True):
    rel = os.path.relpath(law, R)
    if rel.startswith("run-") or rel.startswith("d1352/"):
        continue
    if any(w in rel for w in ("standin", "dry", "smoke", "/dev", "stand_in")):
        skipped[rel.split("/")[0] + "/" + rel.split("/")[1]] += 1
        continue
    base = law[:-len(".law.json")]
    try:
        j = json.load(open(base))
    except Exception:
        continue
    if not isinstance(j, dict) or j.get("depth") != 32:
        continue
    st, x, ev = dct(j.get("stats")), dct(j.get("extra")), j.get("eval")
    rows.append(dict(run=os.path.relpath(base, R), seed=j.get("seed"), per=int(j.get("per_combo")), t=j.get("noise_tag", 0) or 0,
                     cycle=x.get("cycle"), pm=x.get("pacemaker"), ev=ev.get("target") if isinstance(ev, dict) else None,
                     use=j.get("in_use"), splits=st.get("context_splits", 0), sibf=st.get("sibling_failures", 0),
                     none=st.get("outcome_lit_none", 0), multi=st.get("outcome_lit_multi", 0), lit=st.get("outcome_lit", 0),
                     secs=j.get("seconds")))
print("   left out:", dict(skipped))
uniq = list({(r["seed"], r["per"], r["t"], r["ev"], r["use"], r["sibf"], r["secs"]): r for r in rows}.values())
print(f"   {len(rows)} files, {len(uniq)} distinct runs; by folder: {dict(collections.Counter(r['run'].split('/')[0] for r in uniq))}")
for per in sorted({r["per"] for r in uniq}):
    g = [r for r in uniq if r["per"] == per]
    print(f"   {per} per combination: {len(g)} runs; with a context split {sum(1 for r in g if r['splits'])}; evaluation under 0.5: "
          f"{sum(1 for r in g if r['ev'] is not None and r['ev'] < 0.5)}; lowest evaluation {min(r['ev'] for r in g):.3f}; failures set aside "
          f"{min(r['sibf'] for r in g)} to {max(r['sibf'] for r in g)}; homes {min(r['use'] for r in g)} to {max(r['use'] for r in g)}; "
          f"outcomes that found no home lit {min(r['none'] for r in g)} to {max(r['none'] for r in g)}; more than one lit "
          f"{min(r['multi'] for r in g)} to {max(r['multi'] for r in g)}; seeds {sorted({r['seed'] for r in g})}")
same = [r for r in uniq if r["cycle"] == "exact" and r["pm"] == 64]
print("   with cycle exact and pacemaker 64 (arm B's settings):")
for r in sorted(same, key=lambda r: r["run"]):
    print(f"      {r['run']}: {r['per']} per combination, evaluation {r['ev']:.3f}, homes {r['use']}, splits {r['splits']}, set aside {r['sibf']}, "
          f"none lit {r['none']}, more than one lit {r['multi']}, of {r['lit']}")
print("   runs with a context split:")
for r in uniq:
    if r["splits"]:
        print(f"      {r['run']}: evaluation {r['ev']:.3f}, homes {r['use']}, splits {r['splits']}, set aside {r['sibf']}, cycle {r['cycle']}")

print("PART 7. the nine lives with arm B's settings: outcomes that found no home lit, and more than one, up to each checkpoint")
for r in sorted(same, key=lambda r: r["run"]):
    lw = json.load(open(f"{R}/{r['run']}.law.json"))["checkpoints"]
    print("      %s  none lit: %s   more than one: %s   of: %s" % (
        r["run"].split("/")[-1], " ".join("%5s" % c["stats"].get("outcome_lit_none", 0) for c in lw),
        " ".join("%5s" % c["stats"].get("outcome_lit_multi", 0) for c in lw), " ".join("%7s" % c["stats"].get("outcome_lit", 0) for c in lw)))
for n in NAMES:
    print("      %s  none lit: %s   more than one: %s   of: %s" % (
        n, " ".join("%5s" % LAW[n][P]["stats"].get("outcome_lit_none", 0) for P in CKS),
        " ".join("%5s" % LAW[n][P]["stats"].get("outcome_lit_multi", 0) for P in CKS),
        " ".join("%7s" % LAW[n][P]["stats"].get("outcome_lit", 0) for P in CKS)))
