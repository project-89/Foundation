"""development only: tabulate the continuation runs (no dynamics) and compare the twins in the slow variables."""
import json, subprocess, sys
K = "/Users/parzival/workspace/foundation-scratch/keep_dev"; O = K + "/cont"
names = ["B0_asbuilt", "B0_keep", "B0A_asbuilt", "B0A_both", "B0A_peek", "B0_both", "B0_peek", "F0_both"]
ks = ["outcome_lit", "outcome_lit_none", "outcome_lit_multi", "outcome_lit_other", "address_moved", "address_moved_none", "address_moved_multi",
      "address_moved_other", "lit_writes", "lit_writes_none", "lit_writes_multi", "no_accept", "cycle_idle_learns", "sibling_failures",
      "sibling_new", "sibling_existing", "sibling_none", "context_depressions", "context_splits", "phys_gate_opened", "born_open"]
J = {n: json.load(open(f"{O}/{n}.json")) for n in names}
print("256 more sequences (8,448 items) from the stored grown organisms of 11.352; counters are the change over the continuation")
print("%-22s" % "" + "".join("%13s" % n for n in names))
print("%-22s" % "options" + "".join("%13s" % (",".join(f"{k[:4]}={str(v)[:4]}" for k, v in J[n]["options"].items()) or "none")[:12] for n in names))
for kind in ("context", "target", "filler"):
    print("%-22s" % ("right: " + kind) + "".join("%13.4f" % J[n]["right"][kind] for n in names))
print("%-22s" % "homes before/after" + "".join("%13s" % f"{J[n]['homes_before']}/{J[n]['homes_after']}" for n in names))
for k in ks:
    print("%-22s" % k + "".join("%13s" % J[n]["delta"].get(k, 0) for n in names))
def slow(a, b):
    r = subprocess.run([sys.executable, "-B", K + "/slow_compare.py", f"{O}/{a}.final.pkl", f"{O}/{b}.final.pkl"], capture_output=True, text=True)
    out = [x for x in r.stdout.splitlines() if x.startswith("DIFFERENT") or x.startswith("counters")]
    return " | ".join(out)[:700] if out else "(no output) " + r.stderr[-300:]
def js(a, b):
    return f"curve equal {J[a]['curve'] == J[b]['curve']}, right equal {J[a]['right'] == J[b]['right']}"
print("TWIN 1. ordinary world: as built against keep_recall alone:", js("B0_asbuilt", "B0_keep"), "|", slow("B0_asbuilt", "B0_keep"))
print("TWIN 2. every answer rewarded: as built against measure_first with keep_recall:", js("B0A_asbuilt", "B0A_both"), "|", slow("B0A_asbuilt", "B0A_both"))
print("TWIN 3. every answer rewarded: as built against the control with keep_recall:", js("B0A_asbuilt", "B0A_peek"), "|", slow("B0A_asbuilt", "B0A_peek"))
