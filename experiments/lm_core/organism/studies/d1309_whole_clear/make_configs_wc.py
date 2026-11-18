"""11.309: the arms of the whole-clear test. Writes gate_configs_wc.json.
  FCXP0KSE      the standing arm (11.235's Gate arm; 11.305's reference arm, key for key)
  FCXP0KSEW     the standing arm with clear_form "whole": the gate's opening sets the opened slot's whole column to
                the mouth, and its mirror row, to zero. Nothing else differs (soft cap, graded failure cut 0.5).
  FCXP0KSEW_C0  that with failure_cut 0: no graded failure cut; an answer is only ever cleared, when the gate opens.
The base configuration is 11.305's (d1305_answer_length/make_configs.py: base_config), imported, not copied."""
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("make_configs_1305", os.path.join(HERE, "..", "d1305_answer_length", "make_configs.py"))
m1305 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m1305)


def main():
    gain = {"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2, "cycle": "exact"}
    arms = {
        "FCXP0KSE": {**m1305.base_config(), **gain},
        "FCXP0KSEW": {**m1305.base_config(), **gain, "clear_form": "whole"},
        "FCXP0KSEW_C0": {**m1305.base_config(), **gain, "clear_form": "whole", "failure_cut": 0.0},
    }
    reg = json.load(open(os.path.join(HERE, "..", "d1305_answer_length", "gate_configs.json")))
    assert arms["FCXP0KSE"] == reg["FCXP0KSE"], "the standing arm is not 11.305's"
    print("the standing arm equals 11.305's registered FCXP0KSE")
    json.dump(arms, open(os.path.join(HERE, "gate_configs_wc.json"), "w"), indent=1, sort_keys=True)
    for n, c in arms.items():
        d = {k: v for k, v in c.items() if arms["FCXP0KSE"].get(k, "<absent>") != v}
        print(f"{n}: {len(c)} keys; against FCXP0KSE: {d or 'the same'}")


if __name__ == "__main__":
    main()
