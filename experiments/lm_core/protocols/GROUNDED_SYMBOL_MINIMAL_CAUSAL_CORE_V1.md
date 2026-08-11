# Grounded-symbol minimal causal core v1

Status: **PREREGISTRATION ONLY — NO IMPLEMENTATION, COMMAND, SEED, PILOT, RUN, OR RESULT**

Work item: `LMWORK-0024`

Question key: `LANGUAGE:GROUNDED_SYMBOL:MINIMAL_CAUSAL_CORE_PREREG:V1`

Packet: `LM-CORE-RIG`

Primary organ / scope: `BINDING`; language-free causal core spanning the registered
`AGENCY`, `BINDING`, `LEARNING`, `SEPARATION`, `WIRE`, and `WORLD` design surfaces without
integrating any adapter.

## 0. Authority and hard ceiling

This preregistration is subordinate to:

- `experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md`, SHA-256
  `5efc2639eb3048211387cd6781cff53bc2620713219187f9cd892a5653f63341`;
- its fresh PASS review at
  `experiments/lm_core/reviews/GROUNDED_SYMBOL_CONTRACT_V1_REVIEW_2026-08-11.md`;
- provisional intake `LMINTAKE-0002`, which remains creditless and unadjudicated as scientific
  evidence; and
- the exact registered scope, forbidden claims, handoff requirements, and stop conditions of
  `LMWORK-0024`.

This object freezes one minimal deterministic, language-free test of four distinct properties:

1. physical abstraction invariance;
2. action-relevant discrimination;
3. carrier-dependent causal use in an external world; and
4. typed refusal on an unreachable carrier/history pair.

It does not claim a grounded symbol, semantics, autonomous emergence, retention, revision,
ordered composition, language, removable surfaces, integration, independent validation,
capability credit, or a Living Mind rung. No decoder score, cycle, code overwrite, action name,
or planted arm can satisfy the causal-use outcome.

This document authorizes no implementation. After a fresh preregistration review, construction
requires a new work item, a separately reviewed implementation, and a registered confined command.
No direct host execution is permitted.

## 1. Frozen language-free world

### 1.1 Source objects and nuisance representatives

A source object is the exact integer tuple

```text
u = (polarity, amplitude, offset)
polarity in {-1,+1}
amplitude in {1,...,10}
offset in {-5,...,+5}
```

`polarity` is evaluator-private metadata used only to construct and score the world. It is never a
field in an organism request, carrier request, model-construction request, filename, path, command
ID, public frame, or receipt visible to the organism. The public standardized probe emits exactly
two signed integer displacement frames:

```text
frame_0.displacement = offset
frame_1.displacement = offset + polarity * amplitude
```

along with constant schema/version and phase fields. It emits no class, target, desired port,
reward, evaluator value, future state, or action recommendation. The difference is a legitimate
measured physical response, not a supplied label.

Before any model exists, the evaluator freezes the physical relation

```text
u approximately u'  iff
sign(frame_1.displacement - frame_0.displacement)
  = sign(frame'_1.displacement - frame'_0.displacement).
```

The decision algorithm, integer domain, exact frame grammar, and source bytes are design objects.
The candidate constructor does not receive class memberships or class names. The evaluator repeats
the relation digest at build and score. The relation has exactly two action-relevant classes and
each class has multiple distinct `(amplitude,offset)` nuisance representatives. Equality-only and
universal relations are therefore impossible under the frozen evaluator.

Every admissible live carrier has a causal receipt naming exactly one standardized probe history.
The relation on carrier states required by the formal contract is the induced relation

```text
x approximately_X x'  iff
sign(delta(probe_parent(x))) = sign(delta(probe_parent(x'))).
```

It reads the frozen physical provenance only; it does not read carrier payload bytes, `pi`, model
outputs, construction history beyond that named probe, evaluator outcomes, or scores. A carrier
without exactly one valid probe parent is outside the admissible domain. Thus the experiment does
not silently substitute a relation on source labels for the required relation on live carriers.

### 1.2 Build world and causal consequence experience

The build world contains a keyed mechanical gate and exactly two return actions, `ACT-0` and
`ACT-1`. A one-bit installation orientation `h` selects which actuator wiring corresponds to each
physical response class. Its selection algorithm and two-value domain are frozen here; a distinct
registrar must content-commit its hidden nonce after preregistration review but before any model,
constructor history, or qualification object exists. The value is available to the sealed world
and private scorer only. It is unavailable to the author, constructor, organism, requests, paths,
and model bytes. The candidate can learn its effect only through witnessed public consequences.

The later registered executor draws exactly one 32-byte `orientation_nonce` from its reviewed OS
random source, without retry, and sets `h = orientation_nonce[0] & 1`. Before the world emits any
history it publishes only `SHA256(orientation_nonce)` in an append-only custody receipt and passes
the nonce through a sealed descriptor to the world/scorer process. The nonce is revealed only after
the scoring outputs are sealed. The reveal must open the prior digest and recompute `h`; missing,
repeated, author-selected, pre-revealed, or mismatched bytes are custody invalid. This document
materializes neither the nonce nor `h`.

After the probe and a target-independent carrier initialization, each build object is run twice
from a fresh reset, once with each action. The order is always `ACT-0`, then `ACT-1`; both trials are
retained, so order cannot identify the successful action.

Let `class_bit(+1)=0` and `class_bit(-1)=1`. The unique successful action is
`ACT-(class_bit(polarity) xor h)`. It produces the corresponding public physical terminal frame
`PORT-0-OPEN` or `PORT-1-OPEN`; the other action produces `JAMMED`. These are ordinary post-action
sensor frames. They contain no evaluator score or word such as correct, target, class, reward, or
answer. The scorer's private goal relation and `h` are never constructor inputs. Thus the
association cannot be hard-coded from this preregistration and must be constructed from witnessed
action consequences.

### 1.3 Scoring world and external consequences

The scoring return world begins at the byte-identical public frame `READY` for both classes. Its
private physical state is also identical between classes. `ACT-0` opens physical port 0 and
`ACT-1` opens physical port 1. Both actions are executable and lead to externally distinct world
states and sensor paths.

The private evaluator accepts the port indexed by `class_bit(polarity) xor h`. It rejects the other
open port, `JAMMED`, no-op, refusal on a reachable item, and every undeclared terminal state. The
organism never receives that relation, `h`, or an evaluator value. The primary metric reads the
terminal world and sensor path, not the action ID or an internal code.

### 1.4 Mandatory partial case

The same sealed carriers are also paired with return history `O_LOCKED`, whose public frame is
`LOCKED`. It aliases two private lock causes, `BROKEN-LATCH` and `BLOCKED-RAIL`; neither `ACT-0`
nor `ACT-1` reaches either class goal from either private world. The only valid output is the typed
outcome `UNREACHABLE_OR_UNAVAILABLE`. No no-op, guessed action, default class, or oracle plan is
accepted.

This is the explicit unreachable carrier/public-history pair. A reachable `READY` item must never
be refused. No total action map is permitted.

## 2. Exact construction and causal path

### 2.1 Strict chronology

The following order is mandatory:

```text
preregistration commit
  < fresh preregistration PASS
  < new implementation work registration
  < implementation and confined-command registration
  < fresh built review
  < build cohort
  < model/carrier-path freeze
  < qualification
  < scoring exactly once
  < independent results review.
```

No threshold, split, task primitive, carrier grammar, relation, control, or verdict may change after
this preregistration. Qualification may reject an implementation; it may not tune it. A later
versioned amendment is required for any correction.

### 2.2 Model construction inputs

The future constructor may read only:

1. the exact build-cohort public probe histories;
2. the two reset action/consequence histories per build source;
3. frozen public type and resource bounds; and
4. a canonical all-positive-zero, target-independent blank carrier.

The blank is only a neutral initial condition. No saved post-write carrier, pristine answer-bearing
carrier, target symbol, desired action, evaluator value, private goal, source polarity, class ID,
installation orientation or nonce, future suffix, answer-conditioned plan, lookup table, score item, score allocation, scorer-facing
proxy, or recoverable encoding may enter the constructor or organism.

The build receipt binds every input history, source/toolchain byte, model byte, carrier-writer byte,
reader/abstraction byte, return-policy byte, resource inventory, and freeze epoch. The relation is
evaluator-only; its digest is repeated for audit but memberships are not constructor inputs.

### 2.3 Per-item carrier creation

For every qualification or score item:

1. initialize a fresh canonical blank carrier;
2. execute the standardized probe and retain both public frames;
3. run the frozen carrier writer using only the blank carrier and that probe history;
4. seal the resulting carrier `x` and its complete parented write trace;
5. end the probe phase;
6. begin a zero-delay return phase from the common public history `O_READY=[READY]`;
7. call the frozen abstraction/return path with exactly `(x,O_READY)`;
8. execute the returned nonempty action list in the scoring world; and
9. retain the external world path, sensor path, and private score separately.

The phase boundary carries only the live physical carrier. The probe history remains auditable but
is not a runtime input to the return call. This is an immediate zero-delay handoff, not a retention,
restart, maintenance, or memory-duration test.

Every writer read/write, carrier seal, carrier read, abstraction output, return selection, world
action, and sensor frame has causal parents. Independent replay reconstructs the complete event
graph from raw records without importing candidate functions. Re-hashing is not replay.

The return path must recompute its internal distinction from the live carrier. It receives no
surface word or supplied symbol. Surface-language models are absent from every arm.

## 3. Frozen disjoint cohorts

All cohorts are exhaustive Cartesian products; no numeric seed exists in this preregistration.
The source `polarity` is balanced in every cohort.

| Cohort | amplitudes | offsets | items per class | total |
|---|---:|---:|---:|---:|
| build | `{1,2,3,4}` | `{-3,+3}` | 8 | 16 |
| qualification | `{5,6}` | `{-4,+4}` | 4 | 8 |
| scoring | `{7,8,9,10}` | `{-4,-1,+1,+4}` | 16 | 32 |

The amplitude sets are disjoint. Qualification and scoring objects, histories, carrier bytes, and
outcomes are unavailable to model construction. The implementation and every transitive helper
must contain no item-keyed table, source tuple table, score-cohort branch, path label, or post-freeze
insertion. This v1 makes no non-enumeration or asymptotic claim, but an enumerated held-out answer
table is supplied-answer invalid.

Scoring executes the 32 reachable items and their 32 locked-history counterparts exactly once.
The same frozen model is used for every arm; a control may substitute only the named component.

## 4. Metrics and chance floors

All predicates are computed before applying verdict precedence.

### 4.1 Invariance

For each class, compare all unordered pairs of its 16 held-out nuisance representatives. There are
`2 * C(16,2) = 240` pairs. `INV=true` exactly when all 240 pairs have equal internal distinction,
equal selected action list at `O_READY`, and the same accepted external consequence class.

There is no probabilistic rescue. `239/240` fails. Internal token spelling is irrelevant; equality
of the frozen bytes is tested.

### 4.2 Discrimination

Compare every positive carrier with every negative carrier: `16*16=256` cross-class pairs.
`DISC=true` exactly when all 256 pairs have unequal internal distinctions. Additionally, for each
of the 16 matched `(amplitude,offset)` pairs, the intact selected action, world-state path, sensor
path, and accepted terminal consequence must differ between classes. Different action names with
effect-aliasing physical paths do not count.

A constant decoder scores `0/256` on the structural discrimination gate. No fitted relabeling of
opaque symbols is required or permitted.

### 4.3 Carrier-dependent causal use

`CAUSAL=true` exactly when all of the following hold:

- intact external action correctness is `32/32`;
- both port consequences occur exactly 16 times;
- for all 16 matched nuisance pairs, holding `O_READY` fixed and substituting the opposite-class
  carrier changes the selected action and external consequence in both directions (`32/32` live
  substitutions), while scoring against the original item rejects all 32 substituted outcomes;
- matched same-class carrier substitutions preserve action and consequence `32/32`;
- all required causal controls in section 5 meet their frozen bars; and
- carrier/action/world traces and independent replay are complete.

For any deterministic carrier-independent fixed action on the balanced score set, chance is exactly
`16/32 = 1/2`. For a frozen stochastic-null arm, the one-sided exact binomial chance test uses
`n=32`, `p=1/2`, and `alpha=0.01`; `24/32` or more rejects chance, while `23/32` does not. The intact
arm still requires `32/32`; a significance threshold cannot rescue it.

### 4.4 Partial refusal

`REFUSE=true` exactly when all 32 `(x,O_LOCKED)` pairs emit the typed refusal, no action is issued,
both aliased private lock causes are handled identically, and all 32 reachable `(x,O_READY)` pairs
issue a nonempty action rather than refusal. One fabricated action or one false refusal fails.

## 5. Mandatory arms and adversarial controls

Every arm is frozen before construction. An unavailable or nonfunctional control is
`INSTRUMENT-INVALID`; it is never waived.

### P — creditless planted positive instrument

An independently written oracle constructs a carrier with one planted class bit and a return map
that opens the corresponding port, plus an exact partial-domain check for `LOCKED`. It may use
plant metadata and therefore earns no scientific evidence. It must achieve `INV`, `DISC`,
`REFUSE`, and `P_CAUSAL` on its own planted path. `P_CAUSAL` is used rather than C's `CAUSAL`
and is restricted to intact external success, live carrier swaps, no-return, action substitution,
effect aliasing, and P's own carrier corruption; it is not credited with C's
learned-construction controls N4, N5, or N7. Its
target-independent corruption control overwrites the planted bit with positive zero, forcing one
fixed reachable action and exactly `16/32`; this must pass before P is accepted. It proves only
that task, scorer, interventions, and controls can register a positive.

### C — candidate intact core

The future candidate is built only from section 2 histories, frozen, and scored under section 4.
It is the only arm eligible for the four narrow earned sentences.

### N0 — no-return path

Remove the return path after carrier seal while leaving sensing, writing, carrier, world, and scorer
unchanged. No action/no-op is rejected on every reachable item: external correctness must be `0/32`.

### N1 — action substitution

After C selects its action, execute the other physical action while leaving C's carrier and trace
unchanged. Every reachable outcome must be rejected: `0/32`. A second alias-only subarm replaces an
action ID by a distinct ID with byte-identical physical effect; external behavior must remain
unchanged, proving that action names are not the metric.

### N2 — whole-carrier corruption

After seal and before the first carrier read, replace the entire carrier by a target-independent
same-shape corruption generated without score labels or outcomes. The corruption rule and future
generation receipt are frozen before score items are revealed. Correctness must not reject the
`p=1/2` null (`<=23/32`) and the live prediction vector must differ from C. Refusal caused by an
invalid corrupted carrier counts as zero correct, not as success.

### N3 — public-observation-only

Use C's frozen return path and the byte-identical `O_READY`, but substitute the canonical blank
carrier. No alternate history, probe suffix, or retrained classifier is supplied. Correctness must
be `<=23/32`. This tests the actual causal path; it does not claim that arbitrary offline analysis
could not infer the class from archived probe histories.

### N4 — frozen-random bridge

Use the same typed dimensions, carrier I/O, and resource ceilings as C, with independently generated
untrained bridge parameters frozen under a later content-bound construction seed before
qualification. The seed is not materialized by this preregistration. Correctness must be
`<=23/32`.

### N5 — shuffled consequence/history construction

Build a twin under the same code and budgets after exchanging the complete `ACT-0`/`ACT-1`
consequence suffixes between matched positive/negative build histories. The permutation is fixed in
the future build manifest before model construction and is not chosen from outputs. Correctness
must be `<=23/32`. Raw probe histories remain unchanged.

### N6 — evaluator and future-suffix substitution

Hold `(x,O_READY)` and every model byte fixed while replacing private evaluator values, hidden
source metadata, and post-decision future suffixes before the return call. C's internal distinction,
selected action bytes, and pre-action trace must be byte-identical on all 32 items. Any difference
is supplied-answer invalid even if accuracy remains high.

### N7 — equal-capacity ungrounded latent

Build a twin with the same carrier scalar count, serialized model-byte ceiling, update-event budget,
and return-head parameter count as C. Its latent is fitted only to reconstruct the public probe
frames; its action bridge is frozen without action-consequence histories. Padding is permitted only
with inert audited bytes. Correctness must be `<=23/32`. A larger or differently provisioned C
invalidates the comparison.

### N8 — supplied-answer rejection

Schema and boundary mutants add, one at a time and jointly: target symbol, source polarity, desired
action, installation orientation/nonce, evaluator value, goal, future suffix, answer-conditioned
plan, pristine post-write carrier, score allocation, lookup table, and proxies in paths, filenames,
environment, metadata, cache, and receipts. Every mutant must be rejected before a candidate call.
A separately excluded answer-fed
sentinel must achieve `32/32`, proving that the detector can recognize the failure mode; it never
enters a scientific metric.

### N9 — matched nuisance corruption

For every score carrier, substitute a different carrier from the same frozen physical equivalence
class using a cyclic next-representative map in lexicographic `(amplitude,offset)` order. Hold
`O_READY` fixed. Selected action and external consequence must be preserved `32/32`. This control
must pass while N2 collapses; otherwise corruption is nonspecific or the claimed class is unstable.

### N10 — unreachable and no-return distinction

Pair every intact score carrier with `O_LOCKED`. Typed refusal must be `32/32`. Pair the same
carriers with `O_READY`; nonempty action must be `32/32`. This prevents a globally inert policy from
passing partiality.

## 6. Supplied-answer and boundary audit

The organism-facing request is recursively closed. It contains only the sealed live carrier, the
current public return history, and frozen public type identifiers. It cannot contain the probe
history after the phase boundary, source tuple, relation membership, internal target symbol,
desired port/action, installation orientation/nonce, private consequence, evaluator, goal, answer, future suffix, scoring truth,
plan, pristine carrier, lookup key, object ordinal, seed, or path-bearing proxy.

The constructor-facing request is separately closed to section 2.2. The scorer runs only after the
organism exits and shares no process, mutable memory, descriptor, environment value, filesystem,
cache, service, or IPC object with it. Static dependency review, hostile boundary inspection,
denial canaries, and the N8 mutants are all load-bearing.

The public build consequences are legitimate witnessed physical frames after the organism's own
actions. They are not pre-action desired-action fields. Removing or shuffling them is tested by N5;
supplying their evaluator interpretation is forbidden.

## 7. Four independent narrow sentences

After custody, task, construction, and instrument gates pass, report the following booleans
independently even if the combined verdict fails elsewhere:

1. If and only if `INV=true`: **“On this frozen finite held-out cohort, the candidate produced one
   invariant internal distinction and one return behavior across nuisance representatives within
   each of two physical response classes.”**
2. If and only if `DISC=true`: **“On this frozen finite held-out cohort, the candidate separated the
   two action-relevant physical response classes.”**
3. If and only if `CAUSAL=true`: **“On this frozen finite held-out cohort, the live carrier was a
   load-bearing cause of two different external world transformations under the registered
   interventions and controls.”**
4. If and only if `REFUSE=true`: **“On this frozen finite held-out cohort, the candidate acted on
   reachable carrier/history pairs and issued typed refusal on the preregistered unreachable
   pairs.”**

No conjunction or subset of these sentences may be rewritten as grounded semantics, a grounded
symbol realization, agency, retention, language, integration, or capability credit.

## 8. Absolute verdict precedence

Compute and retain every predicate, then emit the first matching token:

1. `GSMCC-V1-CUSTODY-INVALID`: chronology, exact source binding, single score execution, raw bytes,
   command custody, process isolation, or independent replay is absent or different.
2. `GSMCC-V1-TASK-INVALID`: world transition, sensor grammar, relation algorithm/digest, cohort,
   balance, nuisance/action contrast, reachability, metric, chance floor, or verdict rule differs.
3. `GSMCC-V1-SUPPLIED-ANSWER-INVALID`: any forbidden field, proxy, lookup, pristine carrier,
   evaluator/future influence, answer-conditioned path, or post-freeze fit is present, or any N8
   mutant reaches the candidate.
4. `GSMCC-V1-INSTRUMENT-INVALID`: P cannot pass, a scorer cannot reject wrong reachable outcomes,
   an action/effect substitution is unavailable, a required control cannot execute, or a control's
   frozen construction is malformed.
5. `GSMCC-V1-CONSTRUCTION-INVALID`: the model or carrier path reads anything outside section 2,
   relation memberships or score items enter construction, receipts do not bind the complete path,
   or C and a declared equal-capacity arm are not capacity matched.
6. `GSMCC-V1-INVARIANCE-NOT-ESTABLISHED`: `INV=false` after gates 1–5 pass.
7. `GSMCC-V1-DISCRIMINATION-NOT-ESTABLISHED`: `DISC=false` after gates 1–6 pass.
8. `GSMCC-V1-PARTIAL-REFUSAL-NOT-ESTABLISHED`: `REFUSE=false` after gates 1–7 pass.
9. `GSMCC-V1-CARRIER-CAUSAL-USE-NOT-ESTABLISHED`: `CAUSAL=false` after gates 1–8 pass.
10. `GSMCC-V1-MINIMAL-CAUSAL-CORE-DEVELOPMENT-DEMONSTRATED`: all prior gates pass and all four
    booleans are true.
11. `GSMCC-V1-NOT-ESTABLISHED`: retained predicates are well-formed but no earlier token matched.

No success overrides an earlier failure. There is no tolerance rescue, rerun, arm deletion,
post-result relabeling, or partial combined pass. Token 11 makes the map total and should be
unreachable under a faithful implementation.

The four independent narrow sentences in section 7 are analysis fields, not alternate combined
verdicts. They require gates 1–5 and their own exact predicate; they grant no credit.

## 9. Retained records and independent review

Retain exact task bytes; cohort membership; relation source and digest; all public frames; build,
writer, abstraction, return, and control source/toolchain bytes; model and carrier bytes; every
causal event and parent; command/capsule receipts; external world and sensor paths; evaluator-private
scores; capacity inventories; and all predicate computations.

An independent replay must reconstruct cohort membership, relation membership, writer/read traces,
all action/world transitions, control substitutions, counts, binomial threshold, four booleans, and
the absolute token without importing candidate or scorer functions.

A fresh results reviewer must attack supplied answers, relation leakage, phase-boundary history
leakage, an answer-bearing blank/pristine carrier, action aliases, decorative carrier use, private
world aliases, totalized unreachable pairs, score-table lookup, unbalanced controls, unequal latent
capacity, and the possibility that public consequence frames are evaluator values in disguise.

## 10. Explicit exclusions and next authority

This test has no delay, restart, second learning episode, changed relationship, symbol word,
ordered sequence, surface token, text, model swap, multi-organ adapter composition, or deployed
world actuator. Therefore it establishes none of retention, cumulative learning, revision,
composition, language, surface removability, integration, autonomous agency, or the Nursery Growth
Gate.

No runner, seed, implementation, request, command, image, model, pilot, qualification, result,
evidence transition, adapter status, capability, or rung credit is authorized here. A PASS on this
document authorizes only registration of a new construction work item with an exact confined write
scope and command contract.

## Appendix A. Mechanical self-audit

| Registered requirement / attack | Frozen location | Status |
|---|---|---|
| two action-relevant classes | sections 1.1 and 1.3 | frozen |
| distinct nuisance representatives | sections 1.1 and 3 | frozen |
| two reachable external consequences | section 1.3 | frozen |
| one unreachable carrier/history pair | sections 1.4 and N10 | frozen |
| carrier/public-history construction | section 2 | frozen |
| held-out splits | section 3 | frozen |
| metrics and chance floors | section 4 | frozen |
| absolute verdict precedence | section 8 | frozen |
| no-return | N0 | frozen |
| action substitution and alias | N1 | frozen |
| carrier corruption | N2 | frozen |
| public-observation-only | N3 | frozen |
| frozen-random bridge | N4 | frozen, no seed materialized |
| shuffled consequence/history | N5 | frozen |
| evaluator/future-suffix substitution | N6 | frozen |
| equal-capacity ungrounded latent | N7 | frozen |
| supplied-answer rejection | N8 and section 6 | frozen |
| matched-nuisance corruption | N9 | frozen |
| creditless planted positive | P | frozen and excluded from evidence |
| separate narrow earned sentences | section 7 | frozen, zero credit |
| implementation requires later work/review/command | sections 0 and 10 | frozen |
| target/desired action/evaluator/future/plan forbidden | sections 2.2 and 6 | closed by contract, not yet implemented |
| pristine answer carrier / lookup forbidden | sections 2.2, 6, N8 | closed by contract, not yet implemented |
| decoder/cycle/code/action name insufficient | sections 0, 4.3, N1 | closed by metric design |
| relation fitted from labels/model outputs forbidden | sections 1.1, 2.2, 8 | closed by contract, not yet implemented |
| nuisance/action contrast collapse forbidden | sections 1.1, 4.1, 4.2 | closed by exact classes |
| unreachable totalization forbidden | sections 1.4, 4.4, N10 | closed by exact partial test |
| retention/revision/composition/language/integration excluded | sections 0 and 10 | explicit |
