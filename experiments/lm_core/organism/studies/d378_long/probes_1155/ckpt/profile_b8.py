"""Where does an XPB learning trial spend its time? Fresh B8 organism, 20 training trials with the exact inputs,
under cProfile (the first trial warms the compiled kernels and is not profiled)."""
import cProfile, json, os, pstats, sys, time
import numpy as np
studies, cfg = os.path.abspath(sys.argv[1]), json.loads(sys.argv[2])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dissect
hw = dissect.setup(studies)
from lm_core.organism import gate
from context_world_k import CORE
world, fillers = hw.make_history_world(107, 8, 16, 2, width=64)
org = gate.make_organism(dict(CORE, **cfg), world, 107, 0)
ins = dissect.all_inputs(world, fillers, 21)
def run(a, b):
    for k in range(a, b):
        _, cue, noisy, mask, kind, args, oc = ins[k]
        org.oracle_class = oc
        org.learn_from_reward(noisy, mask, dissect.reward_fn(world, kind, args))
run(0, 17)
t0 = time.time(); pr = cProfile.Profile(); pr.enable(); run(17, 21 * 17); pr.disable()
print(f"{(time.time() - t0) / (20 * 17) * 1000:.1f} ms per presentation (profiled)")
st = pstats.Stats(pr); st.sort_stats("tottime").print_stats(18)
