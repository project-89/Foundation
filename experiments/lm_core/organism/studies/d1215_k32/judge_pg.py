"""11.215 PG (DESIGN 11.215, the physics gate at K = 32): THE JUDGE, as preregistered (no line is set here).
For each run (OUT.json with OUT.json.pg.json from race_k32.py and OUT.json.probe.json from run_probe.py):
  VALID: the probe saw one respond per training presentation, every slot unit's answer column is at most 2 (the soft
         bound) and judge_c6s.py's physics audit passes (run by the driver; its exit status is passed in);
  PG-OUT: target >= 0.90; nulls (shuffled, frozen) <= 0.40; contexts >= 0.95 (the K = 32 guard's clauses);
  PG-CAP: the substrate never fills (slots in use at most registers - 1 after every training presentation and at the
          end);
  PG-RACE: RaceOrderCertificate's bound at a gain lead of 3/20 is at least 0.80.
THE GATE HOLDS iff every run is valid, PG-OUT and PG-CAP hold on every run, and PG-RACE holds on at least 3 of 4.
usage: judge_pg.py --c6s STATUS RUN.json ...   (STATUS 0 iff judge_c6s.py passed on every run)"""
import json
import sys


def main(argv):
    c6s = int(argv[argv.index("--c6s") + 1])
    runs = [a for a in argv if a.endswith(".json") and a != "--c6s"]
    n_race, ok_all = 0, True
    print("| run | valid | target | nulls | contexts | PG-OUT | max in use (of R) | PG-CAP | q | n_W | P(lead>=3/20) | "
          "bound | PG-RACE | family price | memories per target | homes per unit |")
    print("|---" * 16 + "|")
    for run in runs:
        o = json.load(open(run + ".pg.json"))
        valid = bool(o["probe"]["one_respond_each"] and o["probe"]["max_answer_column"] <= 2.0 + 1e-9 and c6s == 0)
        out_ok = bool(o["eval_target"] >= 0.90 and max(o["nulls"]) <= 0.40 and o["eval_context"] >= 0.95)
        cap_ok = bool(o["cap"]["never_full"])
        r = o["race"]
        race_ok = bool(r["bound_at_gamma"] >= 0.80)
        n_race += int(race_ok)
        ok_all &= valid and out_ok and cap_ok
        print(f"| {o['run']} | {valid} | {o['eval_target']:.3f} | {o['nulls'][0]:.3f}, {o['nulls'][1]:.3f} | "
              f"{o['eval_context']:.3f} | {out_ok} | {o['cap']['max_in_use_training']} ({o['registers']}) | {cap_ok} | "
              f"{r['q']:.3f} | {r['n_W']:.1f} | {r['p_lead']['0.15']:.3f} | {r['bound_at_gamma']:.3f} | {race_ok} | "
              f"{r['family_price']:.4f} | {o['families']['memories_per_target']} | {o['families']['homes_per_unit']} |")
    holds = ok_all and n_race >= 3 and len(runs) == 4
    print(f"PG-RACE on {n_race} of {len(runs)}; THE PHYSICS GATE {'HOLDS' if holds else 'FAILS'}")
    return 0 if holds else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
