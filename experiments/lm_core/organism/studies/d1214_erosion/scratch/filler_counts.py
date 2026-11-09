"""Per seed and depth: how often each filler item is presented per trial in the vocabulary world (post hoc)."""
import os, sys
from collections import Counter
ST = os.path.expanduser("~/workspace/foundation-organism/experiments/lm_core/organism/studies")
sys.path[:0] = [os.path.join(ST, "d388_vocab"), os.path.join(ST, "d369_history"), os.path.join(ST, "d378_long"),
                os.path.expanduser("~/workspace/foundation-organism/experiments")]
import history_world_vocab  # noqa
import history_world as hw  # noqa
for seed in (105, 106):
    for depth in (16, 24, 32, 64):
        world, fillers = hw.make_history_world(seed, 8, depth, 2, width=64)
        cnt = Counter(fillers)
        top = cnt.most_common(4)
        acts = Counter(world.rule[f] for f in fillers)
        print(f"seed {seed} D{depth}: positions {len(fillers)}, distinct {len(cnt)}, mean per item {len(fillers)/16:.2f}, "
              f"top items {[(f, n) for f, n in top]}, last filler {fillers[-1]} (x{cnt[fillers[-1]]}), "
              f"rewarded actions over positions {dict(sorted(acts.items()))}")
