"""d1215 (DESIGN 11.215, the soft rule's input): THE SIZE OF ONE LEARNING WRITE ON EACH UNIT'S ANSWER COLUMN.

SoftAnswerBound.lean: the soft write gain (1 - (|a| / kappa)^p)_+ keeps every answer column within kappa when each
learning write moves a column by at most kappa / p (sharp; p = 2, kappa = 2: at most 1). This measures that input. The
vocabulary world's training loop (d1213_law/run_probe.py's, line for line) runs with a read-only wrapper on the
organism's _write that records, for every write and every unit of the written register:
  d = ||change[mouth, k]||, the write's own move of the unit's answer column (before the coupling rules and the bound);
  b = ||C[mouth, k]|| just before the write; a = the same just after it (the coupling rules and, if on, the bound);
  the presentation's position (0 context, 1 filler, 2 target) and the register.
The wrapper calls the class's own _write with the same arguments, so the run is the organism's own.

Two legs in one process:
  A: from a trained organism (PKL, pickled by PROBE_FINAL_PKL), N more sequences (presentation stream [SEED, 326, 1]);
  B: from a fresh organism of the same config, the run's own first N sequences (stream [SEED, 326], PER_COMBO 256).
Named run_probe.py so the shared worker cap's pattern counts it (the runners' mine() lists run_probe.py).
usage (from studies/d388_vocab of a snapshot): python3 ../d1215_homeostasis/write_sizes/run_probe.py SEED K DEPTH
    EXTRA_JSON PKL N OUT.json      (PKL "-" skips leg A)
Writes OUT.json (the summary) and OUT.npz (every unit-write: leg, position, register, d, b, a)."""
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.join(HERE, "..", "..")
sys.path[:0] = [os.path.join(STUDIES, "d388_vocab"), os.path.join(STUDIES, "d369_history"),
                os.path.join(STUDIES, "d378_long")]
import history_world_vocab  # noqa: E402,F401  (installs the vocabulary world in history_world)
import history_world as hw  # noqa: E402
from lm_core.organism import gate  # noqa: E402

T = 2


def attach(org, rows, leg, state):
    """A read-only wrapper on org._write: records d, b, a for every unit of the written register, then writes as the
    class does."""
    cls_write = type(org)._write
    mouth = np.asarray(org._mouth_units)
    fh = org.body.first_hidden
    assert mouth.max() < fh, "the mouth must be visible units"

    def _write(register, change):
        units = org.body.register_units(register)
        own = np.arange(fh, fh + len(units))
        d = np.linalg.norm(change[np.ix_(mouth, own)], axis=0)
        b = np.linalg.norm(org.body.C[np.ix_(mouth, units)], axis=0)
        out = cls_write(org, register, change)
        a = np.linalg.norm(org.body.C[np.ix_(mouth, units)], axis=0)
        for i in range(len(units)):
            rows.append((leg, state["pos"], int(register), float(d[i]), float(b[i]), float(a[i])))
        return out

    org._write = _write


def train(org, world, fillers, combos_order, rng, state):
    for c, t in combos_order:
        org.oracle_class = None
        state["pos"] = 0
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        state["pos"] = 1
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))
        org.oracle_class = c % 4
        state["pos"] = 2
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))


def summary(R):
    out = {}
    if len(R) == 0:
        return out
    for leg in sorted(set(R[:, 0].astype(int))):
        L = R[R[:, 0] == leg]
        s = {}
        for name, sel in (("all", np.ones(len(L), bool)), ("context", L[:, 1] == 0), ("filler", L[:, 1] == 1),
                          ("target", L[:, 1] == 2), ("near_bound_b_ge_1.5", L[:, 4] >= 1.5)):
            d = L[sel, 3]
            if len(d) == 0:
                continue
            s[name] = {"unit_writes": int(len(d)), "nonzero": int(np.count_nonzero(d > 1e-12)),
                       "max": float(d.max()), "p999": float(np.quantile(d, 0.999)), "p99": float(np.quantile(d, 0.99)),
                       "median_nonzero": float(np.median(d[d > 1e-12])) if np.any(d > 1e-12) else 0.0,
                       "share_over_0.25": float(np.mean(d > 0.25)), "share_over_0.5": float(np.mean(d > 0.5)),
                       "share_over_1": float(np.mean(d > 1.0)), "max_column_before": float(L[sel, 4].max()),
                       "max_column_after": float(L[sel, 5].max())}
        out["leg_" + "AB"[leg]] = s
    return out


def main():
    seed, K, depth = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    extra = json.loads(sys.argv[4])
    pkl, N, out_path = sys.argv[5], int(sys.argv[6]), sys.argv[7]
    t0 = time.time()
    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    rows, state = [], {"pos": -1}
    meta = {"seed": seed, "K": K, "depth": depth, "N": N, "pkl": pkl, "extra": extra}
    if pkl != "-":
        with open(pkl, "rb") as f:
            org = pickle.load(f)
        attach(org, rows, 0, state)
        rng = np.random.default_rng([seed, 326, 1])
        order = [combos[int(i)] for i in rng.integers(0, len(combos), size=N)]
        train(org, world, fillers, order, rng, state)
        meta["leg_A_seconds"] = time.time() - t0
        print(f"leg A done ({time.time() - t0:.0f}s): {sum(1 for r in rows if r[0] == 0)} unit-writes", flush=True)
        del org
    ex = dict(extra)
    noise_tag = int(ex.pop("noise_tag", 0))
    org = gate.make_organism(dict(hw.CORE, **ex), world, seed, noise_tag)
    attach(org, rows, 1, state)
    rng = np.random.default_rng([seed, 326])
    order = [combo for combo in combos for _ in range(256)]
    rng.shuffle(order)
    t1 = time.time()
    train(org, world, fillers, order[:N], rng, state)
    meta["leg_B_seconds"] = time.time() - t1
    R = np.asarray(rows, float).reshape(-1, 6)
    np.savez_compressed(out_path[:-5] + ".npz" if out_path.endswith(".json") else out_path + ".npz", rows=R)
    res = {"meta": meta, "summary": summary(R), "seconds": time.time() - t0}
    with open(out_path, "w") as f:
        json.dump(res, f, indent=1)
    for leg, s in res["summary"].items():
        a = s.get("all", {})
        print(f"{leg}: unit-writes {a.get('unit_writes')}, max d {a.get('max', 0):.4f}, p99.9 {a.get('p999', 0):.4f}, "
              f"share > 0.5 {a.get('share_over_0.5', 0):.5f}, > 1 {a.get('share_over_1', 0):.5f}", flush=True)
    print(f"done ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
