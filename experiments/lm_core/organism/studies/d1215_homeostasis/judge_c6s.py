"""11.215's physical audit for FCXP0KS = FCXP0K + answer_bound 2.0 held by the soft write gain (DESIGN 11.215;
organism.py ANSWER HOMEOSTASIS, answer_bound_form "gain", answer_bound_power 2; SoftAnswerBound.lean).

judge_c6k.py's audit (studies/d1213_law: d385's stage-2 forms, FCXP0K's four keys and the in-use clause) with one more
required forms: answer_bound 2.0 with answer_bound_form "gain" and answer_bound_power 2, each hidden unit making the
mouth part of every learning write at its own gain max(0, 1 - (|C[mouth, k]| / 2)^2), with no rescale after it. Gate
lives are read from FCXP0KS_R64_W64_life_{seed}.json.
usage: python3 judge_c6h.py [--gate GATE_DIR SEEDS] RUN.json ...   (exit status 0 iff every audited run passes)"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import judge_c6k as K  # noqa: E402

K.PHYSICAL["answer_bound"] = 2.0          # FCXP0KS's three keys over FCXP0K
K.PHYSICAL["answer_bound_form"] = "gain"
K.PHYSICAL["answer_bound_power"] = 2


def audit_gate(gdir, seed):
    life = json.load(open(os.path.join(gdir, f"FCXP0KS_R64_W64_life_{seed}.json")))
    cfg, ga = life["config"], life["routing"]["address"]
    bad = {k: cfg.get(k) for k, v in K.PHYSICAL.items() if not K.same(cfg.get(k), v)}
    if cfg.get("context_consistency", 0.0) != 0.0:
        bad["context_consistency"] = cfg.get("context_consistency")
    ok_in, why = K.in_use_ok(cfg, ga)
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
    print("required forms:", K.PHYSICAL)
    print("| run | forms | in use | |")
    print("|---|---|---|---|")
    all_ok = True
    for p in runs:
        ok, bad, why = K.audit_run(p)
        all_ok &= ok
        print(f"| {os.path.basename(p)} | {'ok' if not bad else 'WRONG ' + str(bad)} | {why} | {'ok' if ok else 'FAIL'} |")
    if gate is not None:
        for s in gate[1]:
            ok, bad, why = audit_gate(gate[0], s)
            all_ok &= ok
            print(f"| Gate life {s} | {'ok' if not bad else 'WRONG ' + str(bad)} | {why} | {'ok' if ok else 'FAIL'} |")
    print(f"C6S {'PASSES' if all_ok else 'FAILS'}: every audited run has FCXP0KS's physical forms (FCXP0K's, and "
          f"answer_bound 2.0 held by the soft write gain, p = 2), and the race read 'in use' as the slots' own key traces "
          f"at every learning search")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
