"""Can the organism be saved and continued exactly? Build B8's organism, train 2 trials, pickle, then run 2 more trials
on the original and on the copy with the same inputs and compare every home and the final state."""
import json, os, pickle, sys
import numpy as np
studies = os.path.abspath(sys.argv[1]); cfg = json.loads(sys.argv[2])
sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))
sys.path.insert(0, os.path.join(studies, "d378_long")); sys.path.insert(0, os.path.join(studies, "d369_history"))
sys.path.insert(0, os.path.join(studies, "d326_context_scale"))
os.chdir(os.path.join(studies, "d378_long"))
import history_world_long  # noqa
import history_world as hw
from lm_core.organism import gate
from context_world_k import CORE
world, fillers = hw.make_history_world(107, 8, 16, 2, width=64)
org = gate.make_organism(dict(CORE, **cfg), world, 107, 0)
rng = np.random.default_rng([107, 326])
def trial(o, c, t, inputs=None):
    homes, seq = [], []
    for cue in [c] + fillers + [t]:
        o.oracle_class = (c % 4) if cue == t else None
        if inputs is None:
            noisy, mask = world.present(cue, rng, 1); seq.append((noisy, mask))
        else:
            noisy, mask = inputs.pop(0)
        fn = (lambda a, c=c, t=t: world.reward_after(c, t, a)) if cue == t else (lambda a, x=cue: world.reward(x, a))
        o.learn_from_reward(noisy[0], mask[0], fn); homes.append(int(o.current_register))
    return homes, seq
for c, t in [(0, 8), (3, 9)]:
    trial(org, c, t)
blob = pickle.dumps(org, protocol=5); print("pickled", len(blob) // 1024, "KB")
clone = pickle.loads(blob)
h1, s1 = trial(org, 5, 8); h1b, s1b = trial(org, 1, 9)
seq = list(s1) + list(s1b)
h2, _ = trial(clone, 5, 8, seq); h2b, _ = trial(clone, 1, 9, seq)
same_state = np.array_equal(org.substrate.state, clone.substrate.state) and np.array_equal(org.substrate.bank_state, clone.substrate.bank_state)
print("homes equal:", h1 + h1b == h2 + h2b, "| state equal:", same_state)
