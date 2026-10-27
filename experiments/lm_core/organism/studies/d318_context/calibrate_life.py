"""d318 calibration (DESIGN 11.98; development, no claim): the split test's cosine at every surprise crossing of a Gate
life with the context on, and the splits made, across the whole life (logged at the class level, so the organism
rebuilt by R3's kill-and-restart is followed too). Trials 1-576 learn A, 577-1152 learn B, 1153-1162 are the
revision's 10 trials (then the chain's).
usage: python3 calibrate_life.py SEED W OUT.json [SPLIT_BAR]"""
import json
import sys

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from context_world import CORE  # noqa: E402

seed, w, out_path = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
split_bar = float(sys.argv[4]) if len(sys.argv) > 4 else None
TRIAL = [0]
CROSSINGS, SPLITS = [], []
_learn, _cos, _split = Organism.learn_from_reward, Organism._outcome_cosine, Organism._split_search


def learn(self, *a, **k):
    TRIAL[0] += 1
    return _learn(self, *a, **k)


_should = Organism._should_split


def should_split(self, m):
    CROSSINGS.append((TRIAL[0], int(m), _cos(self, m), self._trials - self._last_rewarded.get(int(m), -10 ** 9)))
    return _should(self, m)


def split(self, *a, **k):
    new = _split(self, *a, **k)
    SPLITS.append((TRIAL[0], None if new is None else int(new)))
    return new


Organism.learn_from_reward, Organism._should_split, Organism._split_search = learn, should_split, split
life = gate.part_life(seed, dict(CORE, context_weight=w, context_split_bar=split_bar))
rv = life["revision"]
print("R5 pieces: new rule", rv["new_rule"], "others", rv["others_mean_abs_change"], "after restart",
      rv["new_rule_after_restart"], "A after B", life["A_after_B"], "splits", SPLITS, flush=True)
with open(out_path, "w") as f:
    json.dump({"seed": seed, "w": w, "split_bar": split_bar, "revision": rv, "A_after_B": life["A_after_B"],
               "B_after_B": life["B_after_B"], "train_success_A": life["train_success_A"],
               "train_success_B": life["train_success_B"], "chain_in_life": life.get("chain_in_life"),
               "crossings": CROSSINGS, "splits": SPLITS}, f)
