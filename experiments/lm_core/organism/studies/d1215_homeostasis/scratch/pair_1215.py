"""pair_1215.py RUN: one ladder run's soft arm (d1215/runs_ks, FCXP0KS) beside the as-built run with the same name
(d1213/runs, FCXP0K), checkpoint by checkpoint. Development reading; no line."""
import json, sys
n = sys.argv[1]
A = f"/Users/parzival/workspace/foundation-runs/d1213/runs/{n}.json"
S = f"/Users/parzival/workspace/foundation-runs/d1215/runs_ks/{n}.json"
a, s = json.load(open(A)), json.load(open(S))
tg = lambda e: e["target"] if isinstance(e, dict) else e
la, ls = json.load(open(A + ".law.json")), json.load(open(S + ".law.json"))
print(f"{n}: final eval as built {tg(a['eval']):.3f} -> soft {tg(s['eval']):.3f}; shuffled {tg(a['shuffled']):.3f} -> {tg(s['shuffled']):.3f}; "
      f"frozen {tg(a['frozen']):.3f} -> {tg(s['frozen']):.3f}; in use {a['in_use']} -> {s['in_use']}")
keys = ("no_accept", "sibling_failures", "recruits_new", "recruits_existing", "context_depressions", "lit_writes")
print("| P | eval (built -> soft) | in use | homes used | " + " | ".join(keys) + " | gain cut |")
print("|" + "---|" * (5 + len(keys)))
ca = {c["P"]: c for c in la["checkpoints"]}
for c in ls["checkpoints"]:
    P = c["P"]; b = ca.get(P)
    if b is None:
        continue
    row = [str(P), f"{tg(b['eval']):.3f} -> {tg(c['eval']):.3f}", f"{b['in_use']} -> {c['in_use']}",
           f"{b.get('homes_used')} -> {c.get('homes_used')}"]
    row += [f"{b['stats'].get(k)} -> {c['stats'].get(k)}" for k in keys]
    row.append(f"{c['stats'].get('answer_gain_cut', 0):.0f}")
    print("| " + " | ".join(row) + " |")
