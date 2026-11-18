"""11.305: the arms. Writes gate_configs.json (six Gate arms) and depth_KS.json, depth_KO.json, depth_KOW.json (the
depth-16 probe).
usage: make_configs.py [STORED_FCXP0KSE_LIFE.json]   (if given, the reference arm must equal that run's config)
The Gate arms are built as run_1235.sh's gate_cj built FCXP0KSE (the snapshot's own files):
  FCXP0KSE     the standing arm: answer_bound 2.0 in its gain form with power 2, the exact cycle (11.235's Gate arm)
  FCXP0KSE_C0  the standing arm with failure_cut 0 (no graded failure cut; the clearing at the gate's opening stays)
  FCXP0KOE     answer_bound 2.0 in the form "length": write, then rescale to the fixed length 2.0
  FCXP0KOE_C0  the same with failure_cut 0
  FCXP0KOEW    the form "length" with clear_form "whole": the gate's opening sets the opened slot's whole column to zero
  FCXP0KOEW_C0 the same with failure_cut 0: the answers are held by the length and the gate's clearing alone
The depth-16 probe's arms are d1244_confirm/fcxp0ks_r128.json (KS: smoke 3's arm, 11.215), the same with the form
"length" (KO), and that with clear_form "whole" (KOW)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def base_config():
    line = [l for l in open(os.path.join(HERE, "..", "d381_xpsr_claims", "run_d381.sh")) if l.startswith("CORE=")]
    assert len(line) == 1
    core = line[0].strip()[len("CORE='"):-1]
    cfg = json.loads("{" + core + "}")
    cfg.update({"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0})
    cfg.update({"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit",
                "split_recency": "unit", "split_records": False, "split_inherit": False, "merge": False})
    cfg.update(json.load(open(os.path.join(HERE, "..", "d385_fcx_claims", "decision_d385.json")))["extra"])
    cfg.update({"read_pool_prior": 0.0, "adapt_clock": 0.3333333333333333, "count_births": True, "in_use_source": "trace"})
    return cfg


def main():
    gain = {"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2, "cycle": "exact"}
    length = {"answer_bound": 2.0, "answer_bound_form": "length", "cycle": "exact"}
    arms = {
        "FCXP0KSE": {**base_config(), **gain},
        "FCXP0KSE_C0": {**base_config(), **gain, "failure_cut": 0.0},
        "FCXP0KOE": {**base_config(), **length},
        "FCXP0KOE_C0": {**base_config(), **length, "failure_cut": 0.0},
        "FCXP0KOEW": {**base_config(), **length, "clear_form": "whole"},
        "FCXP0KOEW_C0": {**base_config(), **length, "clear_form": "whole", "failure_cut": 0.0},
    }
    if len(sys.argv) > 1:
        stored = json.load(open(sys.argv[1]))["config"]
        assert stored == arms["FCXP0KSE"], sorted(set(stored.items()) ^ set(arms["FCXP0KSE"].items()))
        print("the reference arm equals the stored run's config")
    json.dump(arms, open(os.path.join(HERE, "gate_configs.json"), "w"), indent=1, sort_keys=True)
    ks = json.load(open(os.path.join(HERE, "..", "d1244_confirm", "fcxp0ks_r128.json")))
    assert ks["answer_bound"] == 2.0 and ks["answer_bound_form"] == "gain" and ks["answer_bound_power"] == 2
    ko = {**ks, "answer_bound_form": "length"}
    kow = {**ko, "clear_form": "whole"}
    json.dump(ks, open(os.path.join(HERE, "depth_KS.json"), "w"))
    json.dump(ko, open(os.path.join(HERE, "depth_KO.json"), "w"))
    json.dump(kow, open(os.path.join(HERE, "depth_KOW.json"), "w"))
    for n, c in arms.items():
        d = {k: v for k, v in c.items() if arms["FCXP0KSE"].get(k, "<absent>") != v}
        gone = [k for k in arms["FCXP0KSE"] if k not in c]
        print(f"{n}: {len(c)} keys; against FCXP0KSE: {d or 'the same'}" + (f"; without {gone}" if gone else ""))
    print("depth KO against KS:", {k: v for k, v in ko.items() if ks.get(k) != v})
    print("depth KOW against KS:", {k: v for k, v in kow.items() if ks.get(k) != v})


if __name__ == "__main__":
    main()
