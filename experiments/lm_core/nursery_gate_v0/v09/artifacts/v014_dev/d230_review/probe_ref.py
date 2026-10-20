"""d231 probe: does the 'H-only' feature's P-mean-field reference confound the H readout and the p_reset control?"""
import sys, os, time
V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15)]
import numpy as np
import probe_d231_overtones as PR
from living_substrate import features
t0 = time.time()
H = slice(32, 64)
def h_internal(w):
    ref = w[:, H].sum(1, keepdims=True); ref = ref / np.maximum(np.abs(ref), 1e-12)
    rel = w[:, H] * np.conj(ref)
    return np.concatenate([np.abs(w[:, H]), rel.real, rel.imag], 1)
rng = np.random.default_rng(0)
for seed in (101, 102):
    for control in ("native", "p_reset"):
        states, y, k = PR.simulate(seed, "W1", "T1", control, 96)
        row = []
        for d in (0, 100, 300):
            w = states[d]
            row.append("d%d: H(P-ref) %.2f H(H-ref) %.2f H_amp %.2f P %.2f" % (d,
                PR.cv_accuracy(features(w, H, "both"), y, k, rng), PR.cv_accuracy(h_internal(w), y, k, rng),
                PR.cv_accuracy(features(w, H, "amp"), y, k, rng), PR.cv_accuracy(features(w, slice(0, 16), "both"), y, k, rng)))
        print(seed, control, " | ".join(row), f"({time.time()-t0:.0f}s)", flush=True)
