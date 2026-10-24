# organism

A clean, self-contained package for the v0.15 research organism, flattened from the v15 mixin stack so that its
results are **bit-for-bit** those of the v15 arms (checked by `tests/test_twin.py`).

## What it is

A network of coupled Stuart-Landau oscillators, run as one continuous trajectory that is never reset: a sensory layer
P (`width` sites) that a cue clamps, an output layer L ("the mouth", `width` sites) whose phases MOUTH decodes into one
of 4 actions, and `registers` memory registers of 2 hidden bistable oscillators each, whose couplings to P (keys) and
to L (answers) hold the memories. A presentation is a free gap with a between-item clear, a search in which registers
compete under the cue clamp and a winner that fails vigilance is passed over, and a recall window whose output is the
answer. The organism learns cue -> action rules by reward alone: equilibrium-propagation writes on the routed
register's bonds, output-bond depression on failure, and a controller's filing records (CRM keys, maturity
vigilance, duplicate merging, stale eviction, evidence-gated revision). With `beat=True` the read's output, minus the
issued command, re-enters the senses as a routed, screened input when it is recognized (one internal hop: R6).

## Use

```python
import sys; sys.path[:0] = ["experiments", "experiments/lm_core/nursery_gate_v0"]   # run from the repository root
import numpy as np
from lm_core.organism import Organism                   # the package is lm_core.organism (see the note below)
from world1 import make_bandit_world                    # a W1 world (cue codes, action codes, rules, cue noise)

world = make_bandit_world(241)
org = Organism(world.action_codes, seed=241, registers=16, width=16, selection="screen", beat=True)
noisy, masks = world.present(0, np.random.default_rng(7), 1)
cue, mask = noisy[0], masks[0]
w, action, register = org.present(cue, mask)            # one learning presentation (rng: the body's)
ok = world.reward(0, action)
reg = org.after_trial(register, cue, mask, ok)          # the evidence gate may hold or refile the trial
org._current_register = reg
if ok:
    org.reward(cue, mask, org.codes[action], True)      # EP write toward the action taken
elif reg == register:
    org.depress()                                       # the W1 failure rule
w, action, register = org.present(cue, mask, learn=False, rng=np.random.default_rng(0))   # frozen read
```

The interface is v15's, so the v15 harnesses drive it unchanged (`gate_life.part_life`, `scale_study.ladder`,
`test_minimal_scaffold.episode` / `evaluate`): see `tests/test_twin.py`, which patches `test_minimal_scaffold.make`.
The package must be imported as `lm_core.organism` (or from inside `experiments/lm_core`) when the nursery's
directories are on `sys.path`: `nursery_gate_v0/organism.py` owns the top-level name `organism` there.

## Parameters

| parameter | default | meaning |
|---|---|---|
| `codes` | | the world's action codes on L, shape (4, width) |
| `seed`, `tag` | | the body grows as v15's `test_minimal_scaffold.make`: couplings from `[seed, 101]`, dynamics rng `[seed, 202, tag]` (or pass `body=Body.grow(...)`) |
| `registers` | 16 | memory registers (2 hidden oscillators each) |
| `width` | 16 | sites per sensory / output layer (v15 read it from `NURSERY_WIDTH`; results equal v15's at the same width) |
| `selection` | `"screen"` | `"screen"`: every race is run by the `screen_k` registers the cue drives hardest, the rest silent (DESIGN 11.52; a scaffold ranking). `"physical"`: every register races under feedforward inhibition (11.58) |
| `beat` | False | the routed re-entrant beat (11.49, 11.54); screen only |
| `screen_k` | 2 | contestants per screened race (11.53) |
| `ffi_gain`, `ffi_floor` | 0.6, 0.2 | feedforward inhibition (physical only; 11.58) |
| `clear_q` | 4 screen, 8 physical | between-item clear depth (11.36; 11.52 section 2) |

The calibrated constants (vigilance 0.401, V_OWN 0.583, N_MATURE 8, THETA_MERGE 0.80, OWN_P50, ALPHA_REVISE,
STALE_FLOOR, LAM_STAR, eta, rho, fail_scale, nu, window / record / gap, ...) are named module constants in
`organism.py`, `substrate.py` and `body.py`, with values exactly as in v15.

| configuration | v15 twin |
|---|---|
| `selection="screen", beat=True` | `lv-resC-cal-L4-MV583-FEMSGIWSR3`, the unified organism (11.54-11.57) |
| `selection="screen", beat=False` | `lv-resC-cal-L4-MV583-FEMSGIWS` (= `FEMSGIWSR3off`) |
| `selection="physical"` | `lv-resC-cal-L4-MV583-FEMSGIWF` (11.58) |

## Files

- `body.py` — body constants, coupling growth (`Body.grow`), projection, MOUTH (`decode`), local pair moments.
- `kernel.py` — the compiled (numba) step loop: lit-only inhibition, frozen EP field, feedforward inhibition, active
  sets, encoding mode's L <-> H scale.
- `substrate.py` — the living substrate (`Substrate.run`, the inhibition fields).
- `organism.py` — the `Organism` class; each method's docstring names its v15 origin and DESIGN section.
- `tests/test_twin.py` — the bit-for-bit twin against v15:
  `python3 -m pytest experiments/lm_core/organism/tests -x`, or `python3 experiments/lm_core/organism/tests/test_twin.py`
  (about 12 minutes, most of it the width-64 physical case; `ORGANISM_TWIN_PER_CUE=8` for a quick smoke).

## Where the history lives

v15, frozen as the historical record: `experiments/lm_core/nursery_gate_v0/v15/` (`physical_filing.py` holds the arms
as mixins; `living_substrate.py`, `fast_kernel.py`, `minimal_scaffold.py`, `living_scaffold.py`, `../w1/organism_w1.py`
the rest). The design record and every result: `v15/DESIGN.md`, sections 11.19-11.36 (filing), 11.49 (the routed
beat), 11.51-11.53 (scaling, the screen, the fast organism), 11.54-11.57 (the unified organism on the Gate), 11.58
(physical selection).
