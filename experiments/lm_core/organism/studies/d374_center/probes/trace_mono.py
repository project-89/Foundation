"""Development trace (11.144, after the 2x probe on seed 107 collapsed): a bit-identical replay of one knob.sh run with
read-only hooks on every presentation (learning and evaluation): the routed register, the action, the cue's kind, the
reward, and the bank's state after the presentation (in-use flags, each register's key-trace size, context-row norm,
confidence). Purpose: find when one register became the home of every cue (k_base768_d6_107: 1 distinct home,
63 registers in use, 229 recruitments with no room) and what made it win.
usage: python3 trace_mono.py SEED DEPTH PREFIX EXTRA_JSON [PER_COMBO]"""
import json
import sys

import numpy as np

sys.path[:0] = ["/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"]
import history_world as hw  # noqa: E402
from lm_core.organism import keys  # noqa: E402  (the same module history_world's organism uses)

K = 8
REC = {"pres": [], "rew": [], "ids": []}


def hooked(make):
    def make_organism(*args, **kwargs):
        org = make(*args, **kwargs)
        REC["org"] = org
        respond, lfr = org.respond, org.learn_from_reward
        body = org.body

        def respond_hooked(cue, mask, learn=True, rng=None):
            r = respond(cue, mask, learn=learn, rng=rng)
            f = org.filing
            kt = body.key_weight.reshape(body.registers, -1).max(axis=1) if body.key_weight is not None else None
            row = np.linalg.norm(body.ctx_w, axis=1) if getattr(body, "ctx_w", None) is not None else None
            conf = f.confidence if f.confidence is not None else None
            REC["pres"].append((bool(learn), int(r.register), int(r.action),
                                np.array(f.in_use, dtype=bool),
                                None if kt is None else np.asarray(kt, dtype=np.float32),
                                None if row is None else np.asarray(row, dtype=np.float32),
                                None if conf is None else np.asarray(conf, dtype=np.float32)))
            return r

        def lfr_hooked(cue, mask, is_rewarded):
            out = lfr(cue, mask, is_rewarded)
            REC["rew"].append(bool(out[1]))
            d = getattr(is_rewarded, "__defaults__", None) or ()     # (c,) context, (f,) filler, (c, t) target
            REC["ids"].append(int(d[0]) if len(d) == 1 else 1000 + 100 * int(d[1]) + int(d[0]))
            return out

        org.respond, org.learn_from_reward = respond_hooked, lfr_hooked
        return org
    return make_organism


def main(seed, depth, prefix, extra, per_combo=384):
    hw.gate.make_organism = hooked(hw.gate.make_organism)
    hw.main(seed, K, depth, prefix + ".json", per_combo, extra)
    org = REC["org"]
    pres = REC["pres"]
    R = org.body.registers

    def stack(i):
        return np.array([p[i] if p[i] is not None else np.full(R, np.nan, np.float32) for p in pres])

    np.savez_compressed(prefix + ".npz",
                        learn=np.array([p[0] for p in pres]), reg=np.array([p[1] for p in pres]),
                        act=np.array([p[2] for p in pres]), in_use=stack(3), key_trace=stack(4),
                        row_norm=stack(5), conf=stack(6),
                        rew=np.array(REC["rew"]), ids=np.array(REC["ids"]), birth_trace=float(keys.birth_trace(org.body.width)),
                        seed=seed, depth=depth, per_combo=per_combo)
    print(f"saved {prefix}.npz: {len(pres)} presentations ({sum(p[0] for p in pres)} learning)", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 384)
