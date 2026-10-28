import sys, pickle, copy, time
import numpy as np
sys.path.insert(0, "/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/speed")
import kernels as K
from kernels import D
data = pickle.load(open(sys.argv[1], "rb")); names = data["names"]
R = int(sys.argv[2])
for key, calls in data["calls"].items():
    for a in calls:
        d0 = dict(zip(names, a))
        n_units = d0["state"].shape[1]
        if n_units == 128 + 2 * R:
            continue
        def t(mods):
            best = 1e9
            for _ in range(7):
                d = dict(zip(names, copy.deepcopy(a))); d.update(mods)
                ex = K.extra_args(d)
                s = time.perf_counter(); D._steps(*[d[n] for n in names], *ex); best = min(best, time.perf_counter() - s)
            return 1e6 * best / d["noise"].shape[0]
        flags = "+".join(n for n, v in zip(["sfh", "mfh", "hfs", "frozen", "ff", "plastic", "hold", "mm", "rec"], key) if v)
        print(f"{flags:32s} units {n_units:4d} bells {d0['bank_state'].shape[1]:5d} | full {t({}):6.2f} | no bank {t({'use_bank': False}):6.2f} "
              f"| no bank, no couplings {t({'use_bank': False, 'feedforward_gain': 0.0, 'use_hidden_from_sensory': False, 'use_sensory_from_hidden': False, 'use_mouth_from_hidden': False, 'use_hidden_from_mouth': False}):6.2f} us/step")
        break
