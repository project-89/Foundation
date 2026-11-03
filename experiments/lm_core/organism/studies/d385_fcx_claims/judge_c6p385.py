"""d385's C6 (DESIGN 11.189: d381's, with family credit among the physical forms). d377's C6 (DESIGN 11.148): d368's C6 (judge_c6o.py) with d377's chosen arm: FS4R's forms, plus the fixed
sibling search's (11.130: recruit_exclude "marked"), born_open, first_sure (11.134), surprise_tau (11.137) and
recency_period (11.146), read from decision_d385.json and required too. The write gate (write_gate "successor",
11.146-11.147), when the arm carries it, is SCAFFOLD (a computed pointer to the last presentation's home) and not a
stage-2 mechanism: it is reported, not required and not counted as physical.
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
chosen = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "decision_d385.json")))
PHYSICAL.update({k: chosen["extra"][k] for k in ("recruit_exclude", "deep_floor", "deep_bar", "deep_ramp", "born_open", "first_sure", "surprise_tau", "recency_period")
                 if k in chosen["extra"]})
print("required forms:", PHYSICAL)
PHYSICAL.update({k: chosen["extra"][k] for k in ("read_pool", "read_floor", "read_floor_source", "read_value", "read_pool_prior", "recency_break")
                 if k in chosen["extra"]})
if chosen["extra"].get("write_gate") == "bells":   # 11.155: the physical write gate (a plastic bell-to-channel coupling) is physics
    PHYSICAL["write_gate"] = "bells"
    if "gate_sharpness" in chosen["extra"]:            # 11.158: the gate's sharpened pattern is part of the same physics
        PHYSICAL["gate_sharpness"] = chosen["extra"]["gate_sharpness"]
if chosen["extra"].get("family_credit") == "answer":   # 11.181-11.189: family credit is physics: a local three-factor
    PHYSICAL["family_credit"] = "answer"                # rule (the cue's drive through the slot's key x the produced
                                                        # action's back-drive through its answer couplings; the broadcast
                                                        # outcome sets the sign of its own row's write)
NUMERICS = {k: chosen["extra"][k] for k in ("drift_step",) if k in chosen["extra"]}   # 11.145/11.164: how the
if NUMERICS:                                       # trajectory is computed, not a mechanism: required, not audited
    PHYSICAL.update(NUMERICS)
    print("numerics (required, not a mechanism):", NUMERICS)
SCAFFOLD = {k: chosen["extra"][k] for k in ("write_gate",) if chosen["extra"].get(k) not in (None, "bells")}
if SCAFFOLD:
    print("scaffold present (reported, not a stage-2 mechanism, not counted as physical):", SCAFFOLD)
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
      f"slots' own key traces at every learning search"
      + (f" (present and SCAFFOLD, not among them: {SCAFFOLD})" if SCAFFOLD else ""))
