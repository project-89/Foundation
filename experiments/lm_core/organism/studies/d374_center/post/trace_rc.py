"""Development trace (11.143, after d374's first DEPTH 8 runs): one history-world run with row_center, read-only hooks
recording every presentation (learning and evaluation): the routed register, the action, the reward (learning), and
the slots' matches at the onset. Saves PREFIX.npz and PREFIX.json.
usage: python3 trace_rc.py SEED DEPTH PREFIX EXTRA_JSON [PER_COMBO]"""
import json
import os
import sys

import numpy as np

sys.path[:0] = ["/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"]
import history_world as hw  # noqa: E402

K, T = 8, 2
REC = {"pres": [], "rew": []}


def hooked(make):
    def make_organism(*args, **kwargs):
        org = make(*args, **kwargs)
        REC["org"] = org
        respond, lfr = org.respond, org.learn_from_reward

        def respond_hooked(cue, mask, learn=True, rng=None):
            r = respond(cue, mask, learn=learn, rng=rng)
            m = org._gain_match
            REC["pres"].append((bool(learn), int(r.register), int(r.action),
                                None if m is None else np.array(m, dtype=np.float32)))
            return r

        def lfr_hooked(cue, mask, is_rewarded):
            out = lfr(cue, mask, is_rewarded)
            REC["rew"].append(bool(out[1]))
            return out

        org.respond, org.learn_from_reward = respond_hooked, lfr_hooked
        return org
    return make_organism


def main(seed, depth, prefix, extra, per_combo=384):
    hw.gate.make_organism = hooked(hw.gate.make_organism)
    hw.main(seed, K, depth, prefix + ".json", per_combo, extra)
    org = REC["org"]
    pres = REC["pres"]
    learn = np.array([p[0] for p in pres]); reg = np.array([p[1] for p in pres]); act = np.array([p[2] for p in pres])
    R = org.body.registers
    match = np.array([p[3] if p[3] is not None else np.full(R, np.nan, np.float32) for p in pres])
    np.savez_compressed(prefix + ".npz", learn=learn, reg=reg, act=act, match=match, rew=np.array(REC["rew"]),
                        ctx_w=np.array(org.body.ctx_w, dtype=float), in_use=np.array(org.filing.in_use, dtype=bool),
                        row_mean=(np.array(org._row_mean) if getattr(org, "_row_mean", None) is not None else np.zeros(1)),
                        seed=seed, depth=depth, per_combo=per_combo)
    print(f"saved {prefix}.npz: {len(pres)} presentations ({int(learn.sum())} learning)", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 384)
