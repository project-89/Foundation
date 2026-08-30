# Phase39 prepared CLR transaction v1

This directory contains a deliberately narrow runtime construction.  It binds
a canonical task/controller packet, derives two exact operator-split CLR
steps, and emits a deterministic `status: "prepared"` candidate.  It does not
claim that a stochastic event occurred, that the bath selected the learning
orientation, or that a joint adaptive path law executed.  It does not inhabit
Foundation's `runtimeReceipt` interface.

## Custody split

The task packet and its precommit are committed separately from the producer.
The precommit binds the task's raw byte length and SHA-256.  This establishes
prospectivity for a later preparation run on this branch; it does not prove
that the scientific constants were historically untuned or supply an external
timestamp.  Strong chronology would require an independently witnessed
commitment or transparency service.

The implementation manifest binds the producer, independent verifier, tests,
this specification, and both input artifacts.  A later repository authority
record pins that manifest to one strict descendant implementation commit.  The
authoritative commands require the task-precommit commit to be a strict
ancestor of the implementation commit, require the authority to postdate it,
require every implementation path to have been absent at the task precommit,
and compare current bytes with both the implementation commit and committed
HEAD.  A complete git history is therefore required; shallow custody fails
closed rather than guessing.

The commands also require the supplied task and precommit bytes to equal the
two authority-bound fixtures exactly.  A freshly hashed post-hoc task cannot
borrow the canonical manifest's halo.  Prepared receipts carry the manifest,
authority, implementation-commit, and repository-HEAD identities.  The
verifier reconstructs the entire receipt without importing or calling the
producer.

## Canonical input

Input and precommit files are ASCII-subset UTF-8, strict one-line canonical
JSON, with exactly one final LF.  Objects use sorted keys and no insignificant
whitespace.  Duplicate or unknown keys, floats, exponentials, non-finite
numbers, a BOM, missing/extra fields, repeated edges, and noncanonical rational
spellings fail closed.

Exact rationals have the shape `{"d":"4","n":"29"}`: canonical decimal
strings, positive reduced denominator, and zero only as `{"d":"1","n":"0"}`.
The task contains only prospective data:

- the four-site Z4 carrier and complete upper-triangle coupling field;
- two ordered masks and desired readouts;
- the address-to-phase-action controller table;
- the max-absolute-residual selector and declared tie order; and
- CLR eta, Euler step, and the fixed radius-rule identifier.

Selected addresses, residuals, alignments, gains, drifts, expected phases,
post-fields, success flags, and expected receipt hashes are forbidden inputs.
The `desired_readout` numbers and phase-action table are committed controller
data.  The engine does not discover or semantically decode them from an
external task.

## Exact engine

For each stage the engine performs, in order:

1. derive reciprocal-cue readouts and target errors from the pre-field;
2. select the maximal absolute residual using the committed tie order;
3. apply the selected absolute phase action;
4. require exactly one cyclic nearest-neighbor Z4 site change;
5. derive each selected bond's exact Z4 cosine from the destination phase;
6. fold the bare scalar `selectedReciprocalCLREuler` formula in canonical mask
   order; and
7. recompute the next selector from the resulting field.

Arithmetic is polynomial arithmetic over exact rationals in one opaque atom
`rho2`, interpreted only later as `Foundation.Rung0.Bessel.R0 2`.  The engine
knows the reciprocal-radius identity `(2*rho2-1)/8`.  A nonzero
`c * R0(K)` request is supported only for the exact scalar `K=2`; all other
such requests reject rather than invoke a floating-point Bessel approximation.
Zero-alignment damping remains exact for every representable polynomial K.

Uniformization clocks, RNG state, accept/reject scheduling, self-loop semantics,
event occurrence, Markov/cylinder probabilities, adaptive detailed balance,
and an all-time real-coupling process are outside this artifact.  Those belong
to the separately formalized finite-horizon joint adaptive law.

## Verification

The raw library routine emits only `candidate_unsealed`; its matching raw
verification result is `candidate_recomputed_noncertifying`.  Only the
custody-aware command-line wrapper may promote the canonical fixture to
`prepared`, and only the custody-aware verifier command may print
`verified_prepared_candidate`.

`prepare.py` derives the candidate.  `verify.py` is a separate implementation:
it reparses the raw task and precommit, validates their canonical schemas,
recomputes every field transition and trace row, and compares the whole
receipt.  It never trusts receipt booleans or calls producer code.  Recomputing
the receipt's self-hash after tampering does not make it valid.

Custody is deliberately local and source-bound.  Both commands require the
exact repository root, a complete non-shallow history, strict
precommit-before-implementation-before-authority ancestry, and Git reads with
replacement objects and ambient `GIT_*` overrides disabled.  A missing path is
distinguished from an unreadable or corrupt object.  This is not a signed
external timestamp, transparency-log inclusion, or protection against a
colluding party that controls the repository, Git executable, interpreter,
and reviewed authority bytes.  External consumers must pin the reported
authority hash and repository head in their own trust system.

The producer requires a separate rejection-output path.  Any task, custody,
guard, or arithmetic failure writes only a `rejected_noncertifying` artifact
containing byte identities and a reason; it contains no phase or coupling
field and can never be fed to the success verifier as a prepared receipt.
Success and rejection outputs must be distinct from each other and every
bound input/source.  Both stale outputs are cleared before validation, and the
chosen result is written atomically, so a failed rerun cannot leave an old
success artifact wearing fresh clothes.  Executing a copied producer or
verifier also fails: the running `__file__` must be the manifest-bound source.

Example commands (the tools hash and validate the committed implementation
manifest themselves):

```text
python3 experiments/lm_core/runtime_prepared_transaction/prepare.py \
  --root . \
  --implementation-manifest .../implementation_manifest.json \
  --authority .../authority.json \
  --task .../fixtures/phase39_task_v1.json \
  --precommit .../fixtures/phase39_task_v1.precommit.json \
  --out /tmp/phase39-prepared.json \
  --rejection-out /tmp/phase39-rejected.json

python3 experiments/lm_core/runtime_prepared_transaction/verify.py \
  --root . \
  --implementation-manifest .../implementation_manifest.json \
  --authority .../authority.json \
  --task .../fixtures/phase39_task_v1.json \
  --precommit .../fixtures/phase39_task_v1.precommit.json \
  --receipt /tmp/phase39-prepared.json
```

The committed hostile suite covers byte replay, task mutation after commitment,
target swapping, shared-coordinate deletion, a norm-matched orthogonal arm,
zero eta/step, zero represented error with a still-active physical CLR write,
reverse/no-op/non-neighbor actions, malformed JSON/rationals/edges, receipt
tampering with a recomputed self-hash, manifest mismatch, unsupported Bessel
arguments, and an alternate valid protected-bond input.
