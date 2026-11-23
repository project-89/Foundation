"""Post hoc (continued): checks of the reviewers' further counts. No line.
(6) contexts whose training targets are below 0.90 over the last two blocks (512 sequences), with their last six blocks.
(7) the idle count under FK: is it the items whose search accepted nothing plus the accepted items with no home lit?
(8) homes, outcomes with more than one home lit, failure row writes, exemptions for the six earlier lives as built and F.
(9) the law files' checkpoints: outcomes that reach one home other than the routed one, by checkpoint.
usage: posthoc_355c.py D1354 D1352 D1256"""
import glob, json, os, sys
import numpy as np
r54, r52, r56 = (a + "/runs" for a in sys.argv[1:4])
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
L |= {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
arm = lambda n: n.split("107")[0] if "107" in n else "PM32"
order = sorted(L, key=lambda n: (["B", "PM32", "F", "FK", "PK"].index(arm(n)), n))
J = {n: json.load(open(f"{L[n]}/{n}.json")) for n in L}
print("(6) contexts below 0.90 over the last 512 training sequences: context, mean, its last six blocks of 256")
for n in order:
    pres = np.load(f"{L[n]}/{n}.json.trace.npz")["pres"]; ctx = pres[pres[:, 1] == 0]; tc = np.array(J[n]["train_curve"])
    c = ctx[:, 2]; blk = np.arange(4096) // 256
    out = []
    for k in range(8):
        last = tc[(blk >= 14) & (c == k)].mean()
        if last < 0.90:
            out.append(f"context {k}: {last:.2f} [" + " ".join(f"{tc[(blk == b) & (c == k)].mean():.2f}" for b in range(10, 16)) + "]")
    print(f"   {n}: " + ("; ".join(out) or "none"))
print("(7) FK: cycle_idle_learns; cycle_idle_tunes; outcome_lit_none; no_accept; sibling_none")
for n in order:
    s = J[n]["stats"]
    if arm(n) in ("FK", "PK", "B"):
        a, b, c0 = s.get("cycle_idle_learns", 0), s.get("cycle_idle_tunes", 0), s.get("outcome_lit_none", 0)
        print(f"   {n}: {a}; {b}; {c0}; {s.get('no_accept', 0)}; {s.get('sibling_none', 0)}; idle == tunes + none lit: {a == b + c0}")
print("(8) homes; more than one lit; failure row writes; exemptions")
for n in order:
    s = J[n]["stats"]
    print(f"   {n}: {J[n]['in_use']}; {s.get('outcome_lit_multi', 0)}; {s.get('context_depressions', 0)}; {s.get('sibling_failures', 0)}")
print("(9) law checkpoints: per combination -> outcomes to one home other than the routed one")
for n in order:
    law = json.load(open(f"{L[n]}/{n}.json.law.json"))
    cks = law["checkpoints"] if isinstance(law, dict) and "checkpoints" in law else law
    row = []
    for ck in (cks if isinstance(cks, list) else list(cks.values())):
        if isinstance(ck, dict) and "stats" in ck:
            key = next((ck[k] for k in ("per_combo", "p", "P", "checkpoint", "at") if k in ck), "?")
            row.append(f"{key}: {ck['stats'].get('outcome_lit_other', 0)}")
    print(f"   {n}: " + ", ".join(row) + (f"   (keys of a checkpoint: {sorted(k for k in cks[0] if k != 'stats')[:8]})" if n == order[0] and isinstance(cks, list) else ""))
