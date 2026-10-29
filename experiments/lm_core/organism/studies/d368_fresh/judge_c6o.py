"""d368's C6 (DESIGN 11.138): d347's audit (judge_c6s.py) with the chosen arm's forms: FS4R's, plus the fixed
sibling search's (11.130: recruit_exclude "marked"), born_open, first_sure (11.134) and surprise_tau (11.137), read from decision_d367.json and required too.
d347's audit, unchanged otherwise: d330's physical audit (d329_hybrid/judge_c6h.py) with FS4R's forms. Every stage-2
mechanism of FS4R is in its physical form (11.118: the row is the slot's own coupling to the bank, written by a local delta
rule; "sure" is its confidence unit against a fixed line; "not proven" is its held onset match against a fixed bar; the
race is the recruitment race; 11.119: the recency is the slot's reward trace, a synaptic tag leaking in time), and the
filing's "in use" flag agreed with the slots' own key traces at every learning search. The rest of the original:
mechanism in its physical form, and the filing's "in use" flag (read by the novelty race) agreed with the slots' own key
traces at every learning search of every context-world run and every Gate life (in_use_checked > 0,
in_use_cache_mismatch absent). Also reports the outcome address counts.
usage: python3 judge_c6.py WORLD_DIR WORLD_ARM GATE_DIR GATE_ARM SEEDS"""
import json
import os
import sys

wdir, warm, gdir, garm, seeds = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], [int(s) for s in sys.argv[5].split(",")]
PHYSICAL = {"evidence_address": "lit", "split_recency": "unit", "split_records": False, "split_inherit": False,
            "merge": False, "context_learning": "eligibility", "context_mode": "gain", "gain_split": "sibling",
            "gain_rule": "bar", "imprint": "recruited", "row_rule": "delta", "row_fail": "sure", "sibling_recency": True}
chosen = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "decision_d367.json")))
PHYSICAL.update({k: chosen["extra"][k] for k in ("recruit_exclude", "deep_floor", "deep_bar", "deep_ramp", "born_open", "first_sure", "surprise_tau")
                 if k in chosen["extra"]})
print("required forms:", PHYSICAL)
ok, rows = True, []
for s in seeds:
    w = json.load(open(os.path.join(wdir, f"{warm}_{s}.json")))
    cfg = dict(w["extra"])
    bad_cfg = {k: cfg.get(k) for k, v in PHYSICAL.items() if cfg.get(k) != v}
    fs = w.get("filing_stats", {})
    life = json.load(open(os.path.join(gdir, f"{garm}_R64_W64_life_{s}.json")))
    gcfg, ga = life["config"], life["routing"]["address"]
    bad_g = {k: gcfg.get(k) for k, v in PHYSICAL.items() if gcfg.get(k) != v}
    if gcfg.get("context_consistency", 0.0) != 0.0:
        bad_g["context_consistency"] = gcfg.get("context_consistency")
    if w.get("consistency_power") != 0.0:
        bad_cfg["consistency_power"] = w.get("consistency_power")
    good = (not bad_cfg and not bad_g and fs.get("in_use_checked", 0) > 0 and "in_use_cache_mismatch" not in fs
            and ga.get("in_use_checked", 0) > 0 and "in_use_cache_mismatch" not in ga)
    ok &= good
    rows.append(f"| {s} | {fs.get('in_use_checked', 0)} / {fs.get('in_use_cache_mismatch', 0)} | "
                f"{ga.get('in_use_checked', 0)} / {ga.get('in_use_cache_mismatch', 0)} | "
                f"{fs.get('outcome_lit', 0)} ({sum(v for k, v in fs.items() if k.startswith('outcome_lit_'))} not exactly the routed) | "
                f"{'ok' if good else 'FAIL ' + str(bad_cfg) + str(bad_g)} |")
print("| seed | world: in-use checks / mismatches | Gate life: checks / mismatches | world outcomes lit | |")
print("|---|---|---|---|---|")
print("\n".join(rows))
print(f"C6 {'PASSES' if ok else 'FAILS'}: every stage-2 mechanism in its physical form, and the in-use flag equal to the "
      f"slots' own key traces at every learning search")
