"""development only: read the six short runs of dev_first.sh (no dynamics)."""
import json, subprocess, sys
import numpy as np
DEV = "/Users/parzival/workspace/foundation-scratch/first_dev"; O = DEV + "/out"
S = DEV + "/tree/experiments/lm_core/organism/studies"
PY = sys.executable
def same(da, a, db, b):
    r = subprocess.run([PY, "-B", S + "/d1233_keylever/same_run.py", S, da, a, db, b], capture_output=True, text=True)
    lines = [x for x in r.stdout.splitlines() if x.strip()]
    return (lines[-1] if lines else "(no output) " + r.stderr[-300:]), lines
last, lines = same("/Users/parzival/workspace/foundation-runs/d1256/smoke", "S_pm", O, "D")
print("1. the code at its defaults against the stored smoke of 11.256 (same_run.py):", last)
last, lines = same(O, "A0", O, "M0")
print("2. every answer rewarded: as built against measure_first (same_run.py):", last)
for ln in lines[:-1][-6:]:
    print("     ", ln[:200])
z = {n: np.load(f"{O}/{n}.json.first.npz") for n in ("A0", "M0", "A1", "M1", "T1")}
def first_diff(a, b):
    n = min(len(a), len(b)); d = np.flatnonzero(a[:n] != b[:n])
    return (int(d[0]) if len(d) else None), n
print("   items", len(z["A0"]["crc"]), "; rewarded in A0", int(z["A0"]["rewarded"].sum()), ", in M0", int(z["M0"]["rewarded"].sum()),
      "; first item whose state differs:", first_diff(z["A0"]["crc"], z["M0"]["crc"])[0],
      "; ages equal:", bool(np.array_equal(z["A0"]["elapsed"], z["M0"]["elapsed"])))
fd, n = first_diff(z["A1"]["crc"], z["M1"]["crc"])
fails = np.flatnonzero(~z["A1"]["rewarded"])
print(f"3. the ordinary life: as built against measure_first: first item whose state differs: {fd}; first failed item as built: "
      f"{int(fails[0]) if len(fails) else None}; failed items as built {len(fails)} of {n}, with the option {int((~z['M1']['rewarded']).sum())}")
def acc(n):
    j = json.load(open(f"{O}/{n}.json")); return j["eval"]["target"], j["training"]["target"], j["in_use"]
for n in ("D", "A0", "M0", "A1", "M1", "T1"):
    e, t, u = acc(n)
    st = json.load(open(f"{O}/{n}.json")).get("stats", {})
    print(f"   {n}: evaluation {e:.3f}, training targets {t:.3f}, homes {u}; idle learning items {st.get('cycle_idle_learns')}, searches {st.get('searches')}, "
          f"novelty races {st.get('novelty_races')}, sibling failures {st.get('sibling_failures')}")
print("   (4 back, 6 per combination, one seed: the accuracies are not a result)")
