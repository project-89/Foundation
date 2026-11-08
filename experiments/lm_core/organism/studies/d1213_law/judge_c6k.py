"""11.214's physical audit for FCXP0K (DESIGN 11.214, as amended before any run): d385's C6 (judge_c6p385.py) with
FCXP0K's forms, extended to every run the law uses.

Required forms: d385's (studies/d385_fcx_claims/judge_c6p385.py: the stage-2 mechanisms in their physical forms, from
decision_d385.json), except the read prior, plus FCXP0K's four keys:
  read_pool_prior 0.0 (the read synapses' band weights equal), adapt_clock 1/3 (each band's own slow average),
  count_births (counters only), in_use_source "trace" (the race reads "in use" from the slots' own key traces).
The in-use clause, on every run (history-world ladder and confirmation runs, the K = 32 guards, the Gate lives):
  in_use_checked > 0, and either no mismatch at all, or in_use_source "trace" with every mismatch corrected before the
  race read the flag (in_use_from_trace = in_use_cache_mismatch).
d385's C6 audited the K-world runs and the Gate lives only; this audit covers the long-world runs as well (11.214's
amendment: the in-use cache disagreed with the traces on some d385 long-world runs).
usage: python3 judge_c6k.py [--gate GATE_DIR SEEDS] RUN.json ...   (exit status 0 iff every audited run passes)"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
chosen = json.load(open(os.path.join(HERE, "..", "d385_fcx_claims", "decision_d385.json")))
PHYSICAL = {"evidence_address": "lit", "split_recency": "unit", "split_records": False, "split_inherit": False,
            "merge": False, "context_learning": "eligibility", "context_mode": "gain", "gain_split": "sibling",
            "gain_rule": "bar", "imprint": "recruited", "row_rule": "delta", "row_fail": "sure", "sibling_recency": True}
PHYSICAL.update({k: chosen["extra"][k] for k in ("recruit_exclude", "deep_floor", "deep_bar", "deep_ramp", "born_open",
                                                 "first_sure", "surprise_tau", "recency_period")
                 if k in chosen["extra"]})
PHYSICAL.update({k: chosen["extra"][k] for k in ("read_pool", "read_floor", "read_floor_source", "read_value",
                                                 "recency_break") if k in chosen["extra"]})
if chosen["extra"].get("write_gate") == "bells":
    PHYSICAL["write_gate"] = "bells"
    if "gate_sharpness" in chosen["extra"]:
        PHYSICAL["gate_sharpness"] = chosen["extra"]["gate_sharpness"]
if chosen["extra"].get("family_credit") == "answer":
    PHYSICAL["family_credit"] = "answer"
PHYSICAL.update({k: chosen["extra"][k] for k in ("drift_step",) if k in chosen["extra"]})     # numerics, required
PHYSICAL.update({"read_pool_prior": 0.0, "adapt_clock": 1.0 / 3.0, "in_use_source": "trace"})   # FCXP0K's forms


def same(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(float(a) - float(b)) < 1e-12
        except (TypeError, ValueError):
            return False
    return a == b


def in_use_ok(cfg, st):
    checked, mism = st.get("in_use_checked", 0), st.get("in_use_cache_mismatch", 0)
    if checked <= 0:
        return False, f"no in-use checks ({checked})"
    if mism == 0:
        return True, f"{checked} checks, no mismatch"
    if cfg.get("in_use_source") == "trace" and st.get("in_use_from_trace", 0) == mism:
        return True, f"{checked} checks, {mism} mismatches all corrected from the traces before the race"
    return False, f"{checked} checks, {mism} mismatches, {st.get('in_use_from_trace', 0)} corrected"


def audit_run(path):
    r = json.load(open(path))
    cfg = dict(r.get("extra") or r.get("config") or {})
    st = r.get("stats") or r.get("filing_stats") or {}
    bad = {k: cfg.get(k) for k, v in PHYSICAL.items() if not same(cfg.get(k), v)}
    ok_in, why = in_use_ok(cfg, st)
    return (not bad and ok_in), bad, why


def audit_gate(gdir, seed):
    life = json.load(open(os.path.join(gdir, f"FCXP0K_R64_W64_life_{seed}.json")))
    cfg, ga = life["config"], life["routing"]["address"]
    bad = {k: cfg.get(k) for k, v in PHYSICAL.items() if not same(cfg.get(k), v)}
    if cfg.get("context_consistency", 0.0) != 0.0:
        bad["context_consistency"] = cfg.get("context_consistency")
    ok_in, why = in_use_ok(cfg, ga)
    return (not bad and ok_in), bad, why


def main(argv):
    runs, gate = [], None
    i = 0
    while i < len(argv):
        if argv[i] == "--gate":
            gate = (argv[i + 1], [int(s) for s in argv[i + 2].split(",")])
            i += 3
        else:
            runs.append(argv[i])
            i += 1
    print("required forms:", PHYSICAL)
    print("| run | forms | in use | |")
    print("|---|---|---|---|")
    all_ok = True
    for p in runs:
        ok, bad, why = audit_run(p)
        all_ok &= ok
        print(f"| {os.path.basename(p)} | {'ok' if not bad else 'WRONG ' + str(bad)} | {why} | {'ok' if ok else 'FAIL'} |")
    if gate is not None:
        for s in gate[1]:
            ok, bad, why = audit_gate(gate[0], s)
            all_ok &= ok
            print(f"| Gate life {s} | {'ok' if not bad else 'WRONG ' + str(bad)} | {why} | {'ok' if ok else 'FAIL'} |")
    print(f"C6K {'PASSES' if all_ok else 'FAILS'}: every audited run has FCXP0K's physical forms, and the race read "
          f"'in use' as the slots' own key traces at every learning search")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
