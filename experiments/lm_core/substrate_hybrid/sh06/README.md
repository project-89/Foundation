# SH06 actual hybrid — engineering preparation

2026-09-11. Current checkpoint: **27 development source tests PASS**, independent
static source recheck complete; see `RESULT.md` and `SOURCE_RECHECK.md`.
This is a **source candidate**, not a registered experiment, verified
Python translation, working model demonstration, or completion of SH06. No
historical attempt is reopened. Architecture assignment: explicitly unassigned.

## Current contents

- `runtime.py`: exact-integer candidate for the existing SH01/SH05 sampler and
  SH06 controller. Adds observed acquisition at either cell; uses full
  16384-trial branches and six raw innovations per trial. Admission retains the
  old state on saturation; no clipping or replacement update. Own sampled
  predictions grant cell-0 revision; eight writes consume permission.
- `port.py`: restricted input parser and actual substrate-read-to-model port.
  No evaluation truth or target table is accepted by the prediction interface.
- `adapter.py`, `model_lock.json`: one proposed public checkpoint, immutable
  revision and closed file identities, local-only CPU/float32 inference,
  disabled gradients/cache, and parameter/buffer digest checks. No download
  or model inference has occurred in this preparation.
- `test_source.py`: adversarial engineering fixtures, not sampled learning
  evidence, probability validation, or a Lean-versus-Python comparison.
- `NEXT_RUN_CONTRACT.md`: unresolved scientific design/launch requirements.

The first adapter candidate supplies an explicit external-memory message to a
frozen transformer and scores LEFT/RIGHT continuation likelihoods. This makes
the first composition test inspectable. It is **not** an oscillator layer inside
the transformer, a validated semantic encoder, or the final intended living
architecture. A transformer-bypassed control must show whether the transformer
contributes anything beyond repeating the memory. Selecting this candidate is
not permission to replace it after observing unfavorable scores.

## Same-object binding still to qualify

Reference sources (unchanged):

- `Foundation/Rung0_Substrate/ExecutableAssociationKernel.lean`, SHA256
  `57b928fdf7b8aa691bab67a4447b659ccdc0e5376ca0496676c7853ad22a5c6b`.
- `Foundation/Rung0_Substrate/ExecutableAssociationController.lean`, SHA256
  `6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085`.
- Acquisition job semantics: `ContinualAssociationLineage.execute` and
  `ContinualAssociationControls.physical_observed_acquisition`.

The Python port hoists the constant cutoff outside the trial loop and keeps
coordinates in a tuple. Its intended semantic equality is not a new theorem.
It requires a reviewed translation-validation protocol, actual same-tape Lean
oracle comparisons (including full acquisition/controller lineages), and
explicit limitations. Unit tests alone cannot establish that link.
The Python control is a six-active-field projection of Lean's sixteen-field
control. Qualification must explicitly embed the omitted fields at their
defaults and prove/test the reachable-state restriction; no universal equality
for arbitrary complete Lean control states is claimed.

The tape uses 3 bytes per innovation (canonical Boolean byte plus little-endian
uint16); a full proposal therefore accepts 589824 bytes. This is larger than the
reference's bit-packed representation. Peak interpreter/model memory, parsing
copies and latency must be measured; five checkpoint bytes are not a total
resource claim. No PRNG or physical sensor is implemented. No probability law
from Lean transfers to a future deterministic PRNG by naming it random.

`acquire` is low-level: the scientific process must prohibit it outside its
declared acquisition epoch. Public Python objects are not unforgeable custody.
The byte codec clears transient state on logical restore, but supplies no
filesystem atomicity, crash recovery, scheduler isolation, or phase-reset proof.

## Launch remains closed

The independent readiness review found no native SH01–06 WorkSpec/Decision
bindings on authoring HEAD `56dbf5483c36d0519db381d30d829e23b4834654` or main
`4f35598782a9d91ab7cc6c374d45631b6955b3a1`. The SH series is still creditless
intake; prior formal integrations are not silently empirical acceptance.
Prospective exact-evidence qualification must bind the serial predecessors at
their real tier. No historical proof attempt needs to be rerun merely to invent
new history.

The native scientific result publisher also lacks an SH06 adapter. Extending
that activation-bound surface is separate engineering scope, not a repair to
hide in this learner. No scientific command/runner or self-asserted launch
permission is supplied here.
