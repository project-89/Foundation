# The organism

A small artificial organism made of oscillators. It is shown cues, answers with actions, and learns which action
goes with which cue **from reward alone**: the world only ever says "right" or "wrong", never what the right answer
was. Its memories are stored in the couplings between oscillators, and it runs as one continuous physical process
that is never reset.

This package is the clean version of the Project 89 nursery organism. It is written to be read by someone who has
never seen it before: the comments explain what each part does and why, and there are more comments than code.

It produces exactly the same results as the research code it came from (v15), down to the last bit. A test checks
this (see "Checking it" below).


## How to read it

Read the files in this order. Each one starts with an explanation written for a newcomer.

| order | file | what it teaches you |
|---|---|---|
| 1 | `body.py` | What the organism is made of: oscillators (amplitude and phase), the three layers (senses, mouth, memory registers), the couplings that hold memories, and the rules couplings obey. |
| 2 | `dynamics.py` | How the body moves in time: the equation of motion, the cue's clamp, inhibition (how memories compete). |
| 3 | `substrate.py` | The body in motion: one trajectory that is never reset, and the switches the organism flips to shape it. |
| 4 | `keys.py` | How a memory register recognizes a cue (the key match), and how its key learns. |
| 5 | `organism.py` | **The organism itself**: one trial from start to finish, the search for the right memory, the answer, the extra step of thought, and learning, with a table of exactly what each kind of trial writes. It opens with the filing words in brief, so it can be read before `filing.py`. Start here if you only read one file. |
| 6 | `filing.py` | The bookkeeping that keeps memories in the right registers, in full: when to trust a winner, merging duplicates, freeing stale registers, the evidence gate, and their known weaknesses. |
| 7 | `measurements.py` | Instruments for the reports. They change nothing. |
| 8 | `worlds.py` | The worlds the organism is tested in: cues, actions and the hidden rules (a bandit world, factor worlds, a chain world, a similar-cues world). |
| 9 | `gate.py` | The Gate: how an organism is taught and tested, the parts of the battery (a life, controls, ladders, generalization, the chain) and the frozen scoring of the rungs. |
| 10 | `run_experiments.py` | The runner: many seeds and parts in a few worker processes, one result file per job, resumable. |
| - | `v15_adapter.py` | Only renames: lets the frozen v15 test harnesses drive this organism. |
| - | `tests/test_twin.py` | The check that this organism is bit-for-bit the v15 research code. |
| - | `tests/test_harness_twin.py` | The check that `worlds.py` and `gate.py` give exactly the results of v15's own harness. |

Then `LEDGER.md` (which mechanisms are physics and which are still computed bookkeeping) and `RESULTS.md` (what the
organism has been shown to do, with the evidence).


## The picture

```
            the world shows a cue                           the world reads an action
                     |                                                  ^
                     v                                                  |
   SENSORY LAYER  o o o o o o o o o o o o o o o o        MOUTH LAYER  o o o o o o o o o o o o o o o o
   (width units)   \  |  /    \  |  /                    (width units)   ^  ^  ^       ^  ^  ^
                    keys       keys                                     answers       answers
                      \         \                                          |             |
   REGISTERS        [o o]     [o o]     [o o]     [o o]   ...   (each register: two hidden oscillators)
                   register 0  register 1  ...
```

- Every `o` is an oscillator: something that swings, described by how strongly (its **amplitude**) and where in its
  swing it is (its **phase**). Information is carried by phase patterns.
- A **cue** is a pattern of phases pushed onto the sensory units. An **action** is a phase pattern on the mouth.
- A **register** is one memory slot. Its **key** (couplings from the senses) decides which cue lights it up. Its
  **answer** (couplings to the mouth) decides what it says when lit.
- Registers **compete**: a lit register suppresses the others, so one memory answers at a time.


## One trial

1. **Gap.** A moment of quiet erases whatever the last cue lit up.
2. **Search.** Is the cue familiar (some memory already matches it) or new? The cue is held on the senses and the
   candidate registers compete; one wins. For a familiar cue, a winner whose key doesn't match well enough to be
   trusted is set aside and the competition runs again. A new cue goes to whichever free register wins.
3. **Recall.** The winner, still lit, pushes its answer onto the mouth. The mouth is read: that is the action.
4. **Beat** (optional). If what's on the mouth, minus the action, is itself a cue the organism knows, it is fed back
   into the senses for a second step of thought.
5. **Outcome.** If rewarded, the winner's couplings are adjusted to make that answer more likely (equilibrium
   propagation). If not, its answer is weakened. An "evidence gate" first protects established memories from being
   rewritten after a single unlucky trial.

`organism.py` explains each step in full.


## Words used throughout

| word | meaning |
|---|---|
| oscillator, unit | one swinging element; its state is a complex number (amplitude and phase) |
| phase | where an oscillator is in its swing: an angle. Only phase *differences* carry information |
| amplitude | how strongly an oscillator swings. A memory register left alone is a switch, quiet (0) or lit (0.85); under a cue the winner swings at about 1.7 and the others are held near 0.1 |
| coupling | how strongly, and at what phase offset, one unit pushes another. All couplings: the matrix `C`, the long-term memory |
| width | units per sensory layer (and per mouth). More width = finer patterns = fewer accidental resemblances |
| register | a memory slot: two hidden oscillators with their key and answer couplings |
| key | a register's couplings from the senses; **key match**: how well a key lines up with a cue (0 to 1) |
| lit | a register whose oscillators are switched on: that memory is active |
| clamp | pushing the sensory units hard toward a cue's phases |
| trajectory | the organism's state through time: one continuous trajectory, never restarted (with the screen, registers left out of a competition are set to zero) |
| competition, winner | registers racing to light under a cue; the most strongly lit one wins |
| screen | `selection="screen"`: the computer ranks registers by key match and only the best 2 compete |
| physical selection | `selection="physical"`: all registers compete; feedforward inhibition lets only the best match light |
| acceptance bar | the key match a familiar cue's winner must reach to be trusted with it ("vigilance" in the design record). A new cue has none |
| familiar / new | does some register in use already match this cue well enough? |
| in use / spare | a register holding a memory / one still free ("carved" / uncarved in the design record) |
| mature | a register that has accepted 8 or more presentations (accepted, not necessarily answered correctly): an established memory |
| encoding mode | the mouth disconnected from the registers while they compete, so only the cue decides |
| equilibrium propagation | the learning rule: compare two runs with the mouth nudged toward and away from the answer |
| evidence gate | the rule that decides whether a wrong answer from a mature register gets written, held, or refiled |
| beat | the optional second step of thought (the answer, minus the action, re-entered as a cue) |
| the Gate, rungs | the test battery the organism is judged on, one organism living through it: R1 the routed register identifies the cue; R2 learn a first set of 6 cues (A); R3 keep A through an idle delay and a kill-and-restart; R4 learn a second set (B) and keep A; R5 revise one cue whose rule changed, within 10 trials; R6 a two-step chain x -> o -> a; R6_life the chain later in the same life. Fresh organisms: A12 and A24 learn 12 and 24 cues; G1 and G2 generalize to held-out combinations in two factor worlds |
| seed | the number a random generator starts from. The same seed grows the same organism, exactly |


## Using it

Run from the repository root:

```python
import sys; sys.path[:0] = ["experiments", "experiments/lm_core/nursery_gate_v0"]
import numpy as np
from lm_core.organism import Organism
from world1 import make_bandit_world

world = make_bandit_world(241)                 # 6 cues in set "A", each with a correct action out of 4
organism = Organism(world.action_codes, seed=241, selection="screen", beat=True)

# Learning: 48 noisy presentations of each cue, shuffled, reward only.
noise = np.random.default_rng(7)
order = [c for c in world.cues("A") for _ in range(48)]
noise.shuffle(order)
for c in order:
    cue, mask = world.present(c, noise, 1)
    organism.learn_from_reward(cue[0], mask[0], lambda action: world.reward(c, action))

# Evaluation: fresh noisy cues, nothing learned, its own noise generator.
evaluation = np.random.default_rng(8)
for c in world.cues("A"):
    cue, mask = world.present(c, evaluation, 1)
    response = organism.respond(cue[0], mask[0], learn=False, rng=evaluation)
    print(f"cue {c}: answered {response.action}, correct {world.rule[c]}, register {response.register}")
```

This learns all six cues (288 trials, under two seconds on a laptop).

Import it as `lm_core.organism` (with `experiments` on the path): when the nursery's folders are also on the path,
the plain name `organism` belongs to an older file there.

### Choices you can make

| parameter | default | meaning |
|---|---|---|
| `registers` | 16 | memory slots |
| `width` | 16 | units in the sensory layer and in the mouth (16 or 64 in our experiments) |
| `selection` | `"screen"` | how competitors are chosen: `"screen"` (a computed ranking; the physics stays cheap at any size) or `"physical"` (feedforward inhibition, all registers compete) |
| `beat` | `False` | the second step of thought (screen only) |
| `race_size` | 2 | registers per competition with the screen |
| `feedforward_gain`, `feedforward_floor` | 0.6, 0.2 | feedforward inhibition (physical only) |
| `clear_depth` | 4 (screen), 8 (physical) | how deeply the gap quiets the body |
| `gap` | `"as_built"` | `"decoupled"`: the sensory <-> register couplings are switched off during the gap; `"spectral"`: the gap's depth is set from the couplings' strength. Both let the gap clear a large body (organism.py, the gap comment; DESIGN 11.60) |
| `gap_every_competition` | `False` | also run the gap before each re-competition of a search |
| `encoding_feedback` | `1.0` | scale of the register -> sensory coupling while registers compete; 0 stops the senses' free sites from echoing the registers (DESIGN 11.61) |
| `timing` | `Timing()` | the length of each phase of a trial in steps (gap 100, race 800, recall 800, learning runs 800, recorded end 200, tuning window 200: v15's); DESIGN 11.63 |
| `familiarity` | `"computed"` | who decides "familiar or new" in a learning search with physical selection: `"computed"` (scan every register, then race, test, re-race) or `"race"` (one race among all; the winner's bar decides; a novelty broadcast if new); DESIGN 11.64 |
| `maturity` | `"count"` | a register's maturity from its presentation count, or (`"trace"`, with Hebbian keys) from its trace's size; DESIGN 11.64 |
| `learning_rate` | `0.05` | the size of one equilibrium-propagation write |
| `write_target` | `"routed"` | where the learning write and the failure rule act: the routed register, or (`"lit"`) every register lit when they run; DESIGN 11.65 |
| `tuning` | `"computed"` | how a key gets its content: `"computed"` (v15 running average), `"hebbian"` (the Hebbian trace in a tuning window after acceptance) or `"hebbian_always"` (the trace during every learning competition); keys.py, DESIGN 11.62 |

The calibrated constants (acceptance bars, learning rate, window lengths, ...) are named at the top of the file that
uses them, each with the reason for its value.

### The configurations with published results

| configuration | what it is | v15 name (the twin test compares against it) |
|---|---|---|
| `selection="screen", beat=True` | the unified organism (DESIGN 11.54-11.57) | `lv-resC-cal-L4-MV583-FEMSGIWSR3` |
| `selection="screen", beat=False` | screen, no beat (11.52-11.53) | `lv-resC-cal-L4-MV583-FEMSGIWS` |
| `selection="physical"` | physical selection (11.58) | `lv-resC-cal-L4-MV583-FEMSGIWF` |
| `selection="physical", gap="decoupled", gap_every_competition=True, encoding_feedback=0.0` (`registers=448, width=64`) | physical selection at size: no screen, 96 cues at 0.942-0.990 on fresh seeds (DESIGN 11.61) | none (new; not in v15) |
| the same + `tuning="hebbian"` | keys learned by the Hebbian trace: 96 cues at 0.923-0.989 on fresh seeds, at parity with computed keys (mean difference -0.010; DESIGN 11.62) | none (new; not in v15) |


## Running experiments

New experiments need only this package (nothing from the v15 folder). Three files do the work:

- `worlds.py` builds the worlds. The width is an argument (`make_bandit_world(seed, width=64)`), not an environment
  variable.
- `gate.py` is the Gate. An organism is described by a plain dict of `Organism` arguments (its **config**), and each
  part of the battery takes `(seed, config, ...)` and returns a plain record of numbers:

```python
import sys; sys.path[:0] = ["experiments"]
from lm_core.organism import gate

config = {"selection": "screen", "beat": True}            # the unified organism
life = gate.part_life(241, config)                         # R1-R6 in one life (a few minutes)
chain = gate.part_chain(241, config)                       # the chain on fresh organisms
rungs = gate.seed_rungs({("life", 241): life, ("chain", 241): chain}, 241)   # rung -> passes (needs controls for R1-R5)
```

- `run_experiments.py` runs many of these at once. A **job** is (config, part, cues, seed); each job writes one JSON
  file, and a job whose file already exists is skipped, so a stopped run resumes by repeating the command.

```
python3 experiments/lm_core/organism/run_experiments.py --configs unified --parts life,controls,chain,ladder,G1,G2 \
    --seeds 241,242,243,244 --workers 2 --out runs/gate          # the Gate on four seeds, two processes at a time
python3 experiments/lm_core/organism/run_experiments.py --score --configs unified --seeds 241,242,243,244 --out runs/gate
python3 experiments/lm_core/organism/run_experiments.py --configs screen --registers 64 --parts ladder_n --cues 96 \
    --seeds 101,102 --eval-reps 12 --out runs/ladder96         # a scaling ladder: learn 96 cues in 64 registers
```

`--configs` takes `unified`, `screen`, `physical`, or your own (`--config-json '{"mine": {"selection": "screen",
"race_size": 3}}'`). Use `--per-cue 8 --eval-reps 6` for a quick smoke run (the numbers then mean nothing). The
worker cap is `--workers` (default 2): the machine is shared, so keep to your share.

Not ported: v15's "supervised" teaching protocol (the Gate is reward-only). The worlds and the Gate give exactly the
v15 results; `tests/test_harness_twin.py` checks it.


## Checking it

`tests/test_twin.py` runs this organism and the v15 research code through the **same** v15 experiment code, from
the same seeds, and requires everything to be identical: every output, every coupling, the oscillators' state, the
random number generator's state, and every filing record.

```
python3 -m pytest experiments/lm_core/organism/tests -x              # the whole suite, about 12 minutes
python3 experiments/lm_core/organism/tests/test_twin.py --case e     # one case
ORGANISM_TWIN_PER_CUE=8 python3 ...                                  # a quick smoke run
```

`tests/test_harness_twin.py` does the same for the experiment harness: it runs v15's own harness code and `gate.py`
on the same organism configuration and seeds and requires every result record to be identical (life, chain, factor,
controls, similar, the ladders at both selections, and width 64), and that `worlds.py` builds the same worlds as
v15's `world1.py` at widths 16 and 64.

```
python3 -m pytest experiments/lm_core/organism/tests/test_harness_twin.py -x
HARNESS_TWIN_PER_CUE=8 python3 experiments/lm_core/organism/tests/test_harness_twin.py --case life    # a quick smoke run
```

Cases of `test_twin.py`: (a) the unified organism's full Gate life and chain, (b) the screen at 64 registers, (c) physical selection
at width 64 (runs in a child process with `NURSERY_WIDTH=64`), (d) the supervised protocol, (e) the one-call
`learn_from_reward` against the Gate's own trial code.


## Where the history lives

The v15 research code is frozen as the historical record in `experiments/lm_core/nursery_gate_v0/v15/`. Its design
record, `v15/DESIGN.md`, holds the reasons and measurements behind every mechanism; the section numbers quoted in
the comments here (like "11.31") point into it.
