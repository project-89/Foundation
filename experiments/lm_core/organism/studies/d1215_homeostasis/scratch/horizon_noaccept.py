"""Post hoc, passive: learning searches that accept no memory, per stretch of training, from a run's checkpoint
counters (RUN.json.law.json). usage: python3 horizon_noaccept.py RUNS_DIR NAME [NAME ...]"""
import json, sys
R = sys.argv[1]
KEYS = ("searches", "no_accept", "novelty_races", "carved_events", "familiar", "lit_writes", "tune_runs")
for name in sys.argv[2:]:
    d = json.load(open(f"{R}/{name}.json.law.json"))
    prev = {k: 0 for k in KEYS}
    lastP = 0
    print(name)
    print("  stretch     searches  no accept     rate  novelty races  born  accepted familiar  outcome writes  key tunings  in use")
    for c in d["checkpoints"]:
        s = c["stats"]
        cur = {k: s.get(k, 0) for k in KEYS}
        dd = {k: cur[k] - prev[k] for k in KEYS}
        print(f"  P {lastP:>3}-{c['P']:<3}  {dd['searches']:>8}  {dd['no_accept']:>9}  {dd['no_accept'] / max(dd['searches'], 1):.4f}"
              f"  {dd['novelty_races']:>13}  {dd['carved_events']:>4}  {dd['familiar']:>17}  {dd['lit_writes']:>14}"
              f"  {dd['tune_runs']:>11}  {c.get('in_use')}")
        prev, lastP = cur, c["P"]
