#!/usr/bin/env python3
"""Dev tuning of the strong trained baselines (seeds 101-104; favouring the baselines): every configuration is trained
exactly as the organism (W1 train(): 96 presentations per training cue, shuffled, reward-only) on G2 and G1 and scored on
held-out cues with W1's evaluate(). The best G2 configuration per baseline family is carried into the v0.9.1
pre-registration; the full grid is reported."""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v09 as GV  # noqa: E402
import baselines_v091 as BL  # noqa: E402
G = GV.G


def run(make, seed, rule_name):
    world = G.make_factor_world(seed, rule_name)
    lr = make(seed)
    G.train(lr, None, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 50]), np.random.default_rng([seed, 8, 50]), False)
    return G.evaluate(lr, None, world, "test", 1)[0], G.evaluate(lr, None, world, "train", 0)[0]


if __name__ == "__main__":
    grid = []
    for rule, lr_, temp in itertools.product(("qreg", "reinforce"), (0.03, 0.1, 0.3, 1.0), (0.1, 0.25)):
        if rule == "reinforce" and temp != 0.1:
            continue
        grid.append(("pair", dict(rule=rule, lr=lr_, temp=temp)))
        for hid in (32, 128):
            grid.append(("mlp", dict(rule=rule, lr=lr_ / 10, temp=temp, hidden=hid)))
    res = []
    for fam, cfg in grid:
        mk = (lambda s, c=cfg: BL.PairPolicy(seed=s, **c)) if fam == "pair" else (lambda s, c=cfg: BL.MLPPolicy(seed=s, **c))
        g2 = [run(mk, s, "G2") for s in (101, 102, 103, 104)]
        g1 = [run(mk, s, "G1") for s in (101, 102, 103, 104)]
        row = {"family": fam, "cfg": cfg, "G2_test": float(np.mean([a for a, _ in g2])), "G2_train": float(np.mean([b for _, b in g2])),
               "G1_test": float(np.mean([a for a, _ in g1])), "G2_test_seeds": [round(a, 3) for a, _ in g2],
               "params": mk(0).n_params()}
        res.append(row)
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}), flush=True)
    json.dump(res, open(os.path.join(HERE, "artifacts", "dev", "tune_baselines_v091.json"), "w"), indent=1)
    for fam in ("pair", "mlp"):
        best = max((r for r in res if r["family"] == fam), key=lambda r: r["G2_test"])
        print(f"BEST {fam}: G2 test {best['G2_test']:.3f} (seeds {best['G2_test_seeds']}) train {best['G2_train']:.3f} G1 {best['G1_test']:.3f} cfg {best['cfg']} params {best['params']}")
    print("organism v0.9.1 dev (D14 gated, same seeds): G2 0.679 (0.785, 0.514, 0.694, 0.722); G1 0.996; plastic bytes",
          GV.G2.plastic_bytes_2s())
