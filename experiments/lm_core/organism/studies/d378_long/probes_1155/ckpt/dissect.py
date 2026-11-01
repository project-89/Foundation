"""11.155 (d): dissect B8's lock-in from the saved organism.

Loads a checkpoint written by probe_trace.py (the organism and the world at the start of a learning call), regenerates
the training inputs exactly as history_world.main draws them (the training generator default_rng([seed, 326]) is used
only by the shuffle and world.present, so the inputs do not depend on the organism), checks them against the recorded
inputs, and steps the organism one presentation at a time with every race, gap and filing decision recorded.

usage: python3 dissect.py SNAPSHOT_STUDIES_DIR CKPT.pkl INPUTS.pkl N_PRESENTATIONS"""
import os
import pickle
import sys

import numpy as np

# The world: B8's by default; DISSECT_SEED, DISSECT_DEPTH and DISSECT_LONG=0 (d369's short filler pool) select another.
SEED = int(os.environ.get("DISSECT_SEED", 107))
DEPTH = int(os.environ.get("DISSECT_DEPTH", 16))
LONG = os.environ.get("DISSECT_LONG", "1") == "1"
KWORLD = os.environ.get("DISSECT_KWORLD", "0") == "1"           # d326's context world (no fillers): DISSECT_K contexts
K = int(os.environ.get("DISSECT_K", 8))
T = 2
PER_COMBO = int(os.environ.get("DISSECT_PER_COMBO", 384))
L = 2 if KWORLD else DEPTH + 1


class _KWorldMaker:
    """make_history_world's signature for d326's context world: (world, no fillers)."""
    def make_history_world(self, seed, k, depth, t, width=64):
        from lm_core.organism.worlds import make_context_world_k
        return make_context_world_k(seed, k, t, width=width), []


def setup(studies):
    sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))
    for d in ("d378_long", "d369_history", "d326_context_scale"):
        sys.path.insert(0, os.path.join(studies, d))
    if KWORLD:
        os.chdir(os.path.join(studies, "d326_context_scale"))
        return _KWorldMaker()
    os.chdir(os.path.join(studies, "d378_long" if LONG else "d369_history"))
    if LONG:
        import history_world_long  # noqa: F401  (installs the long world)
    import history_world as hw
    return hw


def all_inputs(world, fillers, upto_trial):
    """Every learning presentation's (k, cue, noisy, mask, reward kind, reward args, oracle class) up to upto_trial."""
    rng = np.random.default_rng([SEED, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(PER_COMBO)]
    rng.shuffle(order)
    out, k = [], 0
    for i, (c, t) in enumerate(order[:upto_trial]):
        for cue in [c] + list(fillers) + [t]:
            noisy, mask = world.present(cue, rng, 1)
            if cue == t:
                out.append((k, cue, noisy[0], mask[0], "reward_after", (c, t), c % 4))
            else:
                out.append((k, cue, noisy[0], mask[0], "reward", (cue,), None))
            k += 1
    return out


def reward_fn(world, kind, args):
    if kind == "reward_after":
        c, t = args
        return lambda a: world.reward_after(c, t, a)
    (x,) = args
    return lambda a: world.reward(x, a)


def register_amp(org):
    """Mean |z| of each register's hidden units, and the largest |z| anywhere in it."""
    b, z = org.body, org.substrate.state[0]
    first, R = b.first_hidden, b.registers
    h = np.abs(z[first:]).reshape(R, -1)
    return h.mean(axis=1), h.max(axis=1)


def health(org):
    """Non-finite values anywhere that matters."""
    b, s = org.body, org.substrate
    rep = {}
    for name, arr in (("state", s.state), ("C", b.C), ("ctx_w", getattr(b, "ctx_w", None)),
                      ("sup", getattr(b, "sup", None)), ("bank_state", getattr(s, "bank_state", None)),
                      ("amp_mean", getattr(s, "amp_mean", None))):
        if arr is None:
            continue
        a = np.asarray(arr)
        bad = ~np.isfinite(a)
        rep[name] = (int(bad.sum()), float(np.nanmax(np.abs(a))) if a.size and np.isfinite(a).any() else float("nan"))
    return rep


def instrument(org, log):
    """Record every competition (winner, each register's mean amplitude in the window) and gap."""
    _compete, _gap = org._compete, org._run_gap

    def compete(cue, mask, quench, rng, first):
        before = register_amp(org)[0]
        st, samples = _compete(cue, mask, quench, rng, first)
        b = org.body
        amp = np.abs(samples[..., b.first_hidden:]).reshape(-1, b.registers, (b.n_units - b.first_hidden) // b.registers)
        mean = amp.mean(axis=(0, 2))
        q = np.asarray(quench).reshape(-1)[b.first_hidden:].reshape(b.registers, -1).mean(axis=1) if np.size(quench) == b.n_units else None
        log.append({"event": "race", "first": bool(first), "winner": int(np.argmax(mean)), "mean": mean,
                    "before": before, "quench": q})
        return st, samples

    def gap(rng):
        before = register_amp(org)[0]
        r = _gap(rng)
        log.append({"event": "gap", "before": before, "after": register_amp(org)[0]})
        return r

    org._compete, org._run_gap = compete, gap


def main():
    studies, ckpt, recorded, n = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    hw = setup(studies)
    with open(ckpt, "rb") as fh:
        blob = pickle.load(fh)
    org, world, k0 = blob["org"], blob["world"], blob["k"]
    _, fillers = hw.make_history_world(SEED, K, DEPTH, T, width=64)
    ins = all_inputs(world, fillers, k0 // L + n // L + 2)
    rec = pickle.load(open(recorded, "rb")) if recorded != "none" else []
    same = all(np.array_equal(ins[r[0]][2], r[1]) and np.array_equal(ins[r[0]][3], r[2]) for r in rec)
    print(f"checkpoint at learning call {k0} (trial {k0 // L}, position {k0 % L}); regenerated inputs match the "
          f"recorded ones: {same} ({len(rec)} compared)")
    print("health at the checkpoint:", health(org))
    log = []
    instrument(org, log)
    for k in range(k0, k0 + n):
        _, cue, noisy, mask, kind, args, oc = ins[k]
        log.clear()
        mean0, max0 = register_amp(org)
        org.oracle_class = oc
        homes = []
        _respond = org.respond

        def respond(c, m, *a, **kw):
            r = _respond(c, m, *a, **kw)
            homes.append(int(r.register))
            return r
        org.respond = respond
        action, rewarded = org.learn_from_reward(noisy, mask, reward_fn(world, kind, args))
        del org.respond
        mean1, max1 = register_amp(org)
        races = [e for e in log if e["event"] == "race"]
        print(f"\n== call {k} (trial {k // L}, pos {k % L}) cue {cue}: home {homes[-1] if homes else None}, "
              f"accepted {org.last_search_accepted}, rewarded {rewarded}")
        top = np.argsort(-mean0)[:3]
        print("   before: top registers by mean |z|", [(int(m), round(float(mean0[m]), 3), round(float(max0[m]), 3)) for m in top])
        for e in log:
            if e["event"] == "gap":
                tb, ta = np.argsort(-e["before"])[:2], np.argsort(-e["after"])[:2]
                print("   gap: before", [(int(m), round(float(e["before"][m]), 3)) for m in tb], "after",
                      [(int(m), round(float(e["after"][m]), 3)) for m in ta])
            else:
                tw = np.argsort(-e["mean"])[:3]
                qs = "" if e["quench"] is None else f" quench on winner {e['quench'][e['winner']]:.1f}"
                print(f"   race (first {e['first']}): winner {e['winner']}, top", [(int(m), round(float(e['mean'][m]), 3)) for m in tw], qs)
        top1 = np.argsort(-mean1)[:3]
        print("   after: top registers", [(int(m), round(float(mean1[m]), 3), round(float(max1[m]), 3)) for m in top1])
        print("   health:", health(org))
    with open(ckpt.replace(".pkl", ".after.pkl"), "wb") as fh:
        pickle.dump({"org": org, "world": world, "k": k0 + n}, fh, protocol=5)


if __name__ == "__main__":
    main()
