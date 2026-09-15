# RR03-B1: continuing controller and persistent mission boundary

Prospective source contract, 2026-09-15, before implementation or tests.
User authorized the next RR03 stage. Architecture unassigned, LMHYP-0043
instrument/formalization only; no scientific or capability credit.

Base: `7185431ba5201ff2b512025c54642e08d34841e6`.
Predecessor: RR03-A Work `lmw2-96553658b6f6ea8e1fe3abb0553b886e`, Spec
`76b353eb65df2925b70a91110027d6ce9207141053c6d657f30575b7aefbfc23`, Decision
`049b8b493f504deab66492285fe551dc3dff11b484ba1c4d2e6689d710d5d5dd`.
The accepted A files and all SH/RR01/RR02 results stay unchanged.

## Controller contract

An atomic observation takes an unsigned atom in a public finite universe, a
Boolean observation, one own sampled-read tape, and eight rounds of per-active-
coordinate training tapes. It uses the unchanged A bank and inherited SH06
arithmetic. A deterministic public SHA256 cue map selects support 1 or 4 and
signs, independent of values, truth, arm and history. This map is not learned
semantics. No pilot, evaluation seed or model is accessed.

Exactly one persistent bit per atom records whether an observation was previously
accepted; it contains no values, timestamps or cue table. Its full byte cost and
configuration header join the bank checkpoint. An unseen atom is never answered
from accidental bank cross-talk. The bit is observed-before, not proof of recall.
The policy is frozen now: unseen -> two acquisition proposals; seen plus own
abstention -> eight reacquisition proposals; seen plus own mismatch -> eight
revision proposals; seen plus own agreement -> zero proposals. Each round uses
the preceding round's bank. All proposals use only the supplied observation.
No own query can itself write. Learning-disabled control computes proposals but
persists neither coordinates nor seen bits. Read samples, proposal/admission/
saturation counts, actual changed coordinates and provided/used training bytes
remain distinct. All inputs validate before any persistent result is returned.

This is a new finite controller, not an inheritance of RR02's fixed epoch
permission theorem. Acquisition and revision budgets are declared engineering
choices, not tuned performance parameters. The eventual fair-controls pilot
must count knownness bytes and allow competitors their own useful encodings.

## Persistent evaluator contract

One evaluator-owned agent position and carried item persist across missions.
Every attempted action advances one tick, including invalid actions and explicit
abstention. Valid moves carry an held item with the agent; valid delivery leaves
it at the destination. Pick ownership prevents another mission from duplicating
the held item. Stopped tails are padding, not executed actions. No automatic
teleport or mission-boundary reset occurs. Historical locations remain queried
at their effective times. External item moves while held are rejected unless
consistent with the agent's position.

Only actual calls to the inherited action ruler produce scored transitions.
Each immutable record binds mission identity, slot, action, before/after time,
position and held item, validity and completion. Verification replays the exact
mission actions from a supplied initial evaluator snapshot and compares complete
records; caller-supplied Boolean success is insufficient. Duplicate missions,
resumed tails, post-completion actions and malformed rows fail. Mission input
errors must leave the original evaluator unchanged. This is an in-process
evaluator boundary, not host-level confinement or authenticated external logs.

## Formal candidate and proof-search ceiling

State theorem statements and axiom budget here before authoring proof scripts.
Use only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`, added axioms or
native-decide trust. A focused candidate will define a pointwise finite bank
through the exact imported `ExecutableAssociationKernel.guardedTrain`, and prove:

1. all-coordinate bounds after a simultaneous signed-support proposal;
2. zero-support locality and disjoint-cue coordinate preservation;
3. exact one-hot positive write refinement to the imported primitive;
4. learning-disabled identity and bounded iteration preservation;
5. acquisition/reacquisition/revision/agreement policy cases and proposal bound;
6. an exact identical-cue/opposite-label readout obstruction.

The source qualification may carry this Lean file only as an uncompiled formal
candidate. A separate registered focused formal Work, after exact source
placement, must compile it and inspect transitive axioms before any kernel
claim. No full CI, registry edit, umbrella edit or unconditional learning claim.
The sample-average Lipschitz/margin theorem, collision capacity distribution,
Python-to-Lean whole-controller translation, semantics/time/value codec and full
process-isolated controls remain later B obligations. Identical-cue obstruction
is narrower than a general capacity theorem; say so explicitly.

## Execution and acceptance

One exact-donor source-only engineering Work runs the two new unittest modules
and inherited A fixtures once, through the existing qualification transaction.
Before that, freeze source and manifest. Tests are planted machinery examples,
not stochastic learning or model evidence. Independently review the exact
Candidate with FATAL available, then a distinct terminal Decision may accept
the exact source/custody inventory and separately registered focused formal
qualification. One expressly adjudicated correction/recheck maximum; preserve
failure and do not start another attempt automatically.

No B1 acceptance launches language inference. B2 must qualify the common
semantic interface, historical/unknown-value codec, all strong memory arms and
real restart boundaries. Then a new bounded development pilot freezes its own
disjoint census, model/prompt/budgets and stop rules. RR03-C science remains a
separate fresh preregistration after B. No automatic download, model search,
scientific retry, formal-registry/rung promotion or old result mutation.
