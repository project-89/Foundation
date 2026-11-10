"""11.225 part P: read noisy_keys.py's outputs against the lines P1-P4 as written in DESIGN 11.225.
usage: noisy_keys_report.py HORIZON_105.json HORIZON_106.json [LADDER.json ...]"""
import json
import sys


def main():
    res = [json.load(open(p)) for p in sys.argv[1:]]
    for r in res:
        ratio = r["predicted"] / r["measured"]
        print(f"{r['name']}: predicted {r['predicted']:.4f}  measured {r['measured']:.4f}  ratio {ratio:.3f}"
              f"  predicted with clean cues {r['predicted_clean']:.5f}  ({r['presentations']} presentations)")
        for role, v in r["roles"].items():
            print(f"   {role:8s} presentations {v['presentations']:6d}  pairs {v['pairs']:3d}  predicted {v['predicted']:.4f}"
                  f"  share of predicted failures {v['share_of_predicted_failures']:.3f}"
                  f"  clean {v['clean_weighted_mean']:.3f}  noisy {v['noisy_weighted_mean']:.3f}"
                  f" (sd {v['noisy_sd_mean']:.3f})  mature {v['mature_weighted']:.3f}")
        per_cue = {}
        for v in r["pairs"]:
            if v["cue"] >= r["K"] + 2:
                per_cue.setdefault(v["cue"], []).append(v["n"])
        homes = [sum(1 for n in ns if n >= 0.01 * sum(ns)) for ns in per_cue.values()]
        top = [max(ns) / sum(ns) for ns in per_cue.values()]
        print(f"   described, no line: {len(per_cue)} filler cues; homes per filler cue (each with at least 1% of the"
              f" cue's presentations) mean {sum(homes) / len(homes):.2f}, range {min(homes)}-{max(homes)};"
              f" the largest home's share, mean {sum(top) / len(top):.3f}, least {min(top):.3f}")
        K, seq = r["K"], r["fillers"]
        main = {}                                              # each cue's home with the most presentations
        for v in r["pairs"]:
            if v["cue"] not in main or v["n"] > main[v["cue"]]["n"]:
                main[v["cue"]] = v
        hit = tot = 0
        chance = []
        big = {"context": [], "filler": [], "target": []}
        for q, v in sorted(main.items()):
            m = list(v["clean_every_cue"])
            m[q] = -1.0
            f = max(range(len(m)), key=m.__getitem__)
            big["context" if q < K else ("target" if q < K + 2 else "filler")].append(m[f])
            if q < K + 2:
                continue
            before = set()
            for i, x in enumerate(seq):
                if x == q:
                    before |= set(range(K)) if i == 0 else {seq[i - 1]}
            before.discard(q)
            tot += 1
            hit += int(f in before)
            chance.append(len(before) / (len(m) - 1))
            print(f"      filler cue {q:2d} home {v['home']:3d}: own {v['clean']:.3f}  largest other {m[f]:.3f} (cue {f:2d},"
                  f" {'comes directly before it' if f in before else 'not directly before it'})  fail {v['fail']:.3f}")
        for ro, xs in big.items():
            if xs:
                print(f"   largest match with another cue, {ro} cues' main homes: mean {sum(xs) / len(xs):.3f}, most {max(xs):.3f}")
        print(f"   P6 the largest other match is with a cue directly before it: {hit} of {tot} filler cues"
              f" (chance about {sum(chance) / max(len(chance), 1):.2f}): {'HIT' if 2 * hit >= tot else 'MISS'}")
        print(f"   P1 ratio in [0.5, 2.0]: {'HIT' if 0.5 <= ratio <= 2.0 else 'MISS'}"
              f"   P2 fillers >= 0.90 of predicted failures: "
              f"{'HIT' if r['roles']['filler']['share_of_predicted_failures'] >= 0.90 else 'MISS'}"
              f"   P3 clean prediction <= 0.001: {'HIT' if r['predicted_clean'] <= 0.001 else 'MISS'}")
    if len(res) >= 2:
        a, b = res[:2]
        print(f"P4 predicted({a['name']}) > predicted({b['name']}): {'HIT' if a['predicted'] > b['predicted'] else 'MISS'}")
    if len(res) > 2:                                           # the ladder organisms (saved at 256), after the horizon pair
        hz = {r["seed"]: r["predicted"] for r in res[:2]}
        below = sum(1 for r in res[2:] if r["predicted"] < hz[r["seed"]])
        inband = sum(1 for r in res[2:] if 0.5 <= r["predicted"] / r["measured"] <= 2.0)
        n = len(res) - 2
        print(f"P5a ladder prediction below its seed's horizon prediction: {below} of {n}: {'HIT' if below == n else 'MISS'}")
        print(f"P5b ladder ratio in [0.5, 2.0]: {inband} of {n}: {'HIT' if inband >= 4 else 'MISS'}")


if __name__ == "__main__":
    main()
