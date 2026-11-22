"""development only (DESIGN 11.350, step L0; not an instrument of any test): the depth law's probe, imported and run
unchanged, with a passive record of every training item (the trajectory's age, a CRC of the fast state, whether the
item was rewarded). With env FIRST_ALWAYS=1 the world's answer is replaced by "rewarded" on every training item: the
life in which every answer is rewarded, for the twin of `measure_first`.
usage (from studies/d388_vocab): python3 ../dev_first/run_first.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON"""
import os
import sys
import zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import run_probe as rp  # noqa: E402

ALWAYS = os.environ.get("FIRST_ALWAYS") == "1"
REC = {"elapsed": [], "crc": [], "rewarded": []}
_attach = rp.attach_hooks


def attach_hooks(org, world, depth, n_train, rec):
    _attach(org, world, depth, n_train, rec)
    inner, total = org.learn_from_reward, (depth + 1) * n_train

    def learn_from_reward(cue, mask, is_rewarded):
        out = inner(cue, mask, (lambda a: True) if ALWAYS else is_rewarded)
        if len(REC["elapsed"]) < total:
            REC["elapsed"].append(float(org.substrate.elapsed))
            REC["crc"].append(zlib.crc32(np.ascontiguousarray(org.substrate.state).tobytes()))
            REC["rewarded"].append(bool(out[1]))
        return out

    org.learn_from_reward = learn_from_reward


rp.attach_hooks = attach_hooks

if __name__ == "__main__":
    try:
        rp.main()
    finally:
        np.savez_compressed(sys.argv[4] + ".first.npz", elapsed=np.asarray(REC["elapsed"], np.float64),
                            crc=np.asarray(REC["crc"], np.uint32), rewarded=np.asarray(REC["rewarded"], bool))
