# IL-01 — unchanged-law square-chain learning liveness

2026-09-04 UTC. Prospective contract/instrument draft. **Unproved and not
execution-authorized.** The new Lean owner remains absent. No IL-01 proof
edit, compiler invocation, attempt clock, executable registration or source
aperture grant has occurred. The Phase51 v2 integration gate runs separately.

## Object, authority and ceiling

Hypothesis: LMHYP-0040, definition
`151df97ad683d771f9f4279c9ea3c5a5f2651b436950693a58deb47aaf5282e2`.
Architecture assignment is explicitly unassigned; maximum rung is zero.

Keep the Phase51 Foundation subtree
`960c426324c2e8c8c9bcbf074d962ac88ef1a4f6` as the inherited base. Use the
actual `SquareChainInfiniteVolume.infinitePhysicalProcess`, probability law
`clockMeasure columnClockRate clockSlabWidth`, q=4 half-line geometry,
quarter-grid phases, binary physical couplings, thermal rates and observed-mask
CLR update unchanged. The owning namespace of `PhysicalState` is
`SquareChainLocalLearning`; the earlier hypothesis's Lean-shaped namespace
shorthand is not an elaborated type declaration or a different process.

The sole substantive initial-state premise is a fixed deterministic
`s0 : PhysicalState` satisfying `GoodAt 0 s0`. Retain a=2, rho=R0 2,
b=(rho+sqrt(rho^2+16))/2, d=b-a, even alignment cosine 1 and odd alignment
cosine 0. There is no new parameter selection or calibration.

Define `Reached 0 s := True` and `Reached (n+1) s := physicalField s
(3*n+1) = taskBaseNat (n+1)`. The headline is:

```text
for each fixed s0 with GoodAt 0 s0:
  almost surely under the unchanged clock law,
  for every n : Nat there exists k : Nat such that
  Reached n (infinitePhysicalProcess sample s0 (k * clockSlabWidth)).
```

One almost-sure event covers all finite prefixes for each fixed initial state.
Do not exchange the initial-state and almost-sure quantifiers. This is
qualitative progress through a prescribed curriculum, not useful autonomous
acquisition, retention, transfer or discovery.

## Exact executable assertions

`expected_contract.lean` is the literal, import-free instrument snippet.
It pins the process/law aliases, readout, word, finite cell event, trial times,
event indices and quiet-event definitions by definitional equalities. Its six
typed `example` applications demand the complete expected statement of each
owned theorem. An author-controlled `Obligations` alias alone cannot satisfy
the instrument.

Every named identity in that snippet is rooted with `_root_`, including the
standard types, inherited physical definitions and six owned theorem names;
there are no namespace opens or local aliases for an author to capture. The
all-owned audit additionally requires every declaration from the new module
to be a strict descendant of `Foundation.Rung0.SquareChainLearningLiveness`.
It removes macro scopes and Lean's generated private-name wrapper with
`Lean.privateToUserName name.eraseMacroScopes` before that namespace check,
then audits the original declaration name. Thus private/generated helpers are
permitted only when their normalized user name stays inside the same owner;
root-level declarations, checker-namespace captures and inherited-namespace
additions are forbidden. This is a verifier namespace restriction, not a new
mathematical premise or a weakening of any literal obligation.

The six required names under
`Foundation.Rung0.SquareChainLearningLiveness` are:

1. `reached_iff_front`: physical front equivalence and uniqueness,
   whole-prefix rail equivalence, measurable state/slab/arrival/all-prefix events.
2. `actual_progress_monotone`: arbitrary-time almost-sure actual-path
   monotonicity and an exact thinning-accepted, selected observed-mask CLR write
   criterion. Phase motion alone does not count.
3. `local_forcing_word_progress`: exact 84-move word length, all three-phase
   targets reached while the fourth vertex is held, actual-update progress,
   and complete same-clock prefix replay at trial end.
4. `forcing_events_recur_ae`: measurable positive events, equal trial masses,
   disjoint cell sets, independence of complete marked events and simultaneous
   recurrence for every fixed front index.
5. `every_finite_prefix_reached_ae`: exact headline, whole-prefix physical
   observation, bounded front on finite horizons, and finite actual write-time
   certificates. Retain `infiniteFront_finiteWrites` and its actual-ring/finite-
   evaluation crosswalk in source review; do not substitute a counter process.
6. `liveness_boundary_controls`: frozen coupling nonprogress, the native
   finite learner's terminal count bound, positive finite-deadline nonarrival
   and inherited distant-hot/outside-support obstructions.

Every helper and owned constant is included in the transitive axiom audit,
not just these six theorem names. No theorem may assume successful words,
recurrence, inevitable alignment, eventual progress or the required positive
conditional bound. Exact signatures/coercions are prospectively specified
but remain uncompiled; a failed elaboration is a real attempt cost after launch.

## Concrete forcing event

Use `(((A^4 B)^4) C)^4`, 84 actual forward quarter-turn updates. A acts on
vertex 2*k (center k, label 1); B on vertex 2*k+1 (center k, label 3); C on
vertex 2*k+2 (center k+1, label 1). Vertex 2*k+3 is held. For r from 0 to 83:

```text
forcingAddress k r =
  (k+1,1) when r % 21 = 20;
  (k,3)   when (r % 21) % 5 = 4;
  (k,1)   otherwise.
```

Finite `wordState` folds the existing `actualPhysicalUpdate`; it does not
clamp phases or prescribe a replacement stochastic front. Coverage and
progress are obligations, not measured or proved facts. An early lawful write
is success; it must not be suppressed to complete the word.

Trial j uses slabs [84*j,84*(j+1)) and the finite cell set
`range (k+4) × Ico (84*j) (84*(j+1))`. At each designated center use the
existing `firstMarkCell (Ioc 0 Delta) label witnessAcceptance`, with
`witnessAcceptance = rateLower/rateUpper`; all other cells in this finite set
use `zeroMarkCell`. All remote cells remain unrestricted.

The proposed replay boundary is k+2. Prove completeness for every ring whose
radius-one footprint touches that prefix, using the silence range c < k+4.
Prove time ordering, rank-zero completeness, acceptance, and the actual
`LocalClockSolution.replay_of_complete_word` transfer. Reuse
`markedPhysicalUpdate_low` without changing its law.

Distinct trials for each fixed k have disjoint complete cell coordinates.
Derive their event independence from `clock_cells_independent`, including
count, local time, label and thinning mark. Count independence alone is
insufficient. No independence across different k or uniform-in-k probability
bound is required. `shiftClockSample` is spatial, not a temporal restart.

## Controls and result classification

A positive-probability permanently unreached finite prefix from an admissible
deterministic initial state refutes the headline. A single measure-zero path
does not. A failed 84-move route or replay bridge is route failure; compiler
failure or budget exhaustion is incomplete authoring, not a refutation.

Frozen coupling paths must fail Reached 1. The native finite learner cannot
exceed its terminal budget; do not observe a rail outside its finite carrier
without the established lift. The quiet event silences centers c < 4 in
slabs < K and must imply no Reached 1 throughout [0,K*Delta], with positive
probability for every finite K. This rules out a deterministic deadline, not
almost-sure eventual arrival. Preserve the inherited initial-state exclusions.

No finite expected time, quantitative speed, resource advantage, new graph or
domain, continuous-oscillator/device realization, runtime competence,
architecture edge, hypothesis support or rung closure follows here.
IL-02/IL-03 and original Phases52-54 remain outside this attempt.

## Single attempt, source scope and verifier

Prospective budget: **one attempt, 7,200 wall-clock seconds or 72 individual
compiler/build/audit invocations, whichever comes first**. Begin the immutable
attempt record immediately before the first proof-source edit or invocation,
whichever would occur first. Do not prepare source earlier. Child Lake calls
count individually; the final combined build and literal-contract/all-owned
audit consume two calls inside the same deadline. One Lake user at a time.

Sole proof owner:
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`.
All inherited Foundation files, `Foundation.lean`, build configuration,
hypotheses and frozen instruments are read-only during authoring. No umbrella
import or NodeMeta/registry promotion is authorized by this contract.

The fixed-mode `run_focused.py` retains the original start/deadline, per-call
argv and UTC times, input HEAD, source snapshots, instrument/inherited hashes,
raw combined output and terminal status. It rejects overlapping calls and
over-budget work. It kills the process group at the original deadline and
fails source/instrument mutation during a call. No arbitrary argv or caller
invocation-cost override is part of the production interface. This is a
local guardrail, not an adversarial host-level attestation.

After any post-spawn output I/O failure, including a full raw-log disk or
broken forwarded stdout, the runner kills the entire started process group
and reaps its parent before disabling its watchdog. Such a call is charged
once and classified `io_failed`, never `spawn_failed`. A failed receipt is
retained when storage permits; otherwise its already-created unfinished call
cannot be reused or silently retried. Raw-log ENOSPC and forwarded-stdout
BrokenPipe fake tests each include a delayed descendant-sentinel check.

`check.sh` invokes the same fixed combined mode. Build only the sole owner;
then concatenate the frozen audit and import-free expected-contract snippet
into one retained audit artifact and run it once. The allowed transitive
basis is exactly propext, Classical.choice and Quot.sound. No sorry, admit,
new axiom, unsafe proof escape, instrument editing or restarted clock.

One independent source attack and at most one corrected recheck are allowed.
All supporting lemmas form one result and one shared source-adoption boundary.
A later canonical exact-source qualification is distinct from this builder
attempt and cannot be used as an interactive proof loop.

## Preparation custody and launch order

Drafting these files does not grant the source aperture or start the attempt.
After Phase51's actual guarded cutover:

1. Finish and freeze this contract, literal assertion snippet, authoring
   manifest, shell checker, all-owned audit and fixed-mode runner inventory.
2. Use one combined credit-false engineering preparation Work to statically
   qualify that exact inventory and append only the sole new owner path to
   LM-CORE-RIG's scope. Preserve the packet preimage, field values, scope
   prefix and mode; keep the Lean file absent. No Lean invocation in this step.
3. Obtain independent contract/software Review and a distinct COMPLETE
   Decision for that Candidate; preserve all findings and reviewed hashes.
   Do not introduce a separate receipt-only permission Work.
4. Adopt the accepted preparation, publish the separate bounded formal
   authoring Work, acquire its exact builder lease, and only then begin the
   immutable attempt and proof edits.

The source-aperture engineering grant is future path authority only.
The schema-v2 formal manifest has exactly one primary formalize link to
LMHYP-0040 and binds the completed Phase51 qualification as a dependency.

## Discovery scope

Read-only searches of the current central evidence ledger, the 2026-08-06
all-ref audit and its manifest for infinite learning/liveness/square-chain/
eventual progress found no matching rows. A `git log --all` search of the exact
new owner and proposed instrument directory found no prior history. These
are scoped negative searches, not a global novelty claim. Existing Phase51
clock, replay, physical update and finite-budget source APIs are the inherited
mechanism; their theorem status is not borrowed as IL-01 proof.
