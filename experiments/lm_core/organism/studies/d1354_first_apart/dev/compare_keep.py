"""development only: read the seven short runs of dev_keep.sh (no dynamics). DESIGN 11.353, step K0."""
import json, subprocess, sys
import numpy as np
DEV = "/Users/parzival/workspace/foundation-scratch/keep_dev"; O = DEV + "/out"
OLD = "/Users/parzival/workspace/foundation-scratch/first_dev/out"          # the same lives made before the patch (11.351)
S = DEV + "/tree/experiments/lm_core/organism/studies"
PY = sys.executable
def same(da, a, db, b):
    r = subprocess.run([PY, "-B", S + "/d1233_keylever/same_run.py", S, da, a, db, b], capture_output=True, text=True)
    lines = [x for x in r.stdout.splitlines() if x.strip()]
    return (lines[-1] if lines else "(no output) " + r.stderr[-300:])
def z(d, n): return np.load(f"{d}/{n}.json.first.npz")
def crc_same(d1, a, d2, b):
    x, y = z(d1, a), z(d2, b)
    n = min(len(x["crc"]), len(y["crc"])); d = np.flatnonzero(x["crc"][:n] != y["crc"][:n])
    return (f"{n} items, every state equal, ages equal {bool(np.array_equal(x['elapsed'], y['elapsed']))}, outcomes equal {bool(np.array_equal(x['rewarded'], y['rewarded']))}"
            if not len(d) and len(x["crc"]) == len(y["crc"]) else f"{n} items, FIRST DIFFERENCE at item {int(d[0]) if len(d) else 'length'}")
SLOW = DEV + "/slow_compare.py"
def slow(a, b):
    r = subprocess.run([PY, "-B", SLOW, f"{O}/{a}.final.pkl", f"{O}/{b}.final.pkl"], capture_output=True, text=True)
    out = [x for x in r.stdout.splitlines() if x.startswith("DIFFERENT") or x.startswith("counters")]
    return " | ".join(out) if out else "(no output) " + r.stderr[-300:]
print("1. the patched code at its defaults against the stored smoke of 11.256 (same_run.py):", same("/Users/parzival/workspace/foundation-runs/d1256/smoke", "S_pm", O, "D"))
print("2. as built, ordinary life: the patched code against the code before the patch:", same(OLD, "A1", O, "A1"), "|", crc_same(OLD, "A1", O, "A1"))
print("3. keep_recall alone against as built, ordinary life:", same(O, "A1", O, "K1"), "|", crc_same(O, "A1", O, "K1"), "| slow:", slow("A1", "K1"))
print("4. every answer rewarded: measure_first with keep_recall against as built:", same(O, "A0", O, "MK0"), "|", crc_same(O, "A0", O, "MK0"), "| slow:", slow("A0", "MK0"))
print("5. every answer rewarded: the control with keep_recall against as built:", same(O, "A0", O, "PK0"), "|", crc_same(O, "A0", O, "PK0"), "| slow:", slow("A0", "PK0"))
print("6. measure_first alone, ordinary life: the patched code against the code before the patch:", same(OLD, "M1", O, "M1"), "|", crc_same(OLD, "M1", O, "M1"))
print("7. ordinary life: measure_first with keep_recall against measure_first alone (they should differ in the stamps):", same(O, "M1", O, "MK1"), "|", crc_same(O, "M1", O, "MK1"), "| slow:", slow("M1", "MK1"))
a1 = z(O, "A1"); fails = np.flatnonzero(~a1["rewarded"])
print(f"   the ordinary life as built: {len(a1['crc'])} items, {len(fails)} failed, first failed item {int(fails[0]) if len(fails) else None}")
keys = ("outcome_lit", "outcome_lit_none", "outcome_lit_multi", "outcome_lit_other", "address_moved", "address_moved_none", "address_moved_multi",
        "address_moved_other", "sibling_failures", "sibling_new", "no_accept", "cycle_idle_learns", "searches")
for n in ("D", "A1", "K1", "A0", "MK0", "PK0", "M1", "MK1"):
    j = json.load(open(f"{O}/{n}.json")); st = j.get("stats", {})
    print(f"   {n}: evaluation {j['eval']['target']:.3f}, training targets {j['training']['target']:.3f}, homes {j['in_use']}; " + ", ".join(f"{k} {st.get(k, 0)}" for k in keys))
print("   (4 back, 6 per combination, one seed: the accuracies are not a result)")
