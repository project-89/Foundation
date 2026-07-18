# Semantic ear–mouth v1.6 — host-safe launch-control model

*Proposed recovery amendment, 2026-07-18. Packet
`LM-SEMANTIC-EAR-MOUTH`. This document is a preregistration object only. It
does not build or import the semantic rig, exercise a repository or filesystem
control surface, run a smoke test, create an execution manifest, authorize a
launch, begin calibration, or support a Living Mind capability claim.*

## 0. Recovery boundary and effective contract

The host-security recovery boundary is controlling. The revision-3
launch-control contract includes repository-reference, process-death, and
filesystem-mutation routes that may not be implemented, executed, reproduced,
or experimentally probed on this host. Host rejection means stop, amend, and
obtain fresh review; it never means route around a safeguard.

The proposed v1.6 contract is the ordered composition of these ten objects:

1. `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md`;
2. `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json`;
3. `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md`;
4. `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json`;
5. `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md`;
6. `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json`;
7. `docs/SEMANTIC_EAR_MOUTH_V1_5_R3_AMENDMENT.md`;
8. `docs/SEMANTIC_EAR_MOUTH_V1_5_R3_REF_CAS_FIXTURES.json`;
9. this amendment; and
10. `docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_FIXTURES.json`.

Items 1–8 remain byte-for-byte unchanged and are conserved as ancestry, not
silently edited. Items 9–10 override only:

- the v1.4 durable-I/O ritual and mutations M107–M114;
- the repository-introduction causality test M138;
- the R3 repository-reference, mirror, concurrency, crash, and mutation
  machinery and mutations M143–M161;
- every clause that would treat the resulting pure model as production launch
  authority; and
- lifecycle ordering where the current implementation constructs scientific
  state before authorization.

All other clauses remain controlling. Where an older clause conflicts with
this recovery boundary, v1.6 fails closed.

## 1. Scientific conservation

Revision 1.6 changes no graph, oscillator, body, observation, intervention,
dataset, generator, label, split, seed, RNG byte, arm, baseline, candidate,
optimizer, epoch, threshold, statistic, Holm family, geometry, settle rule,
checkpoint rule, compute cap, selection rule, scientific token, router token,
or capability boundary. M001–M106, M115–M137, and M139–M142 retain their exact
scientific meaning and expected first-false gate. M138 is a control-plane
provenance mutation, not a scientific mutation, and is explicitly overridden
in §5 and §7.

The historical accounting remains:

- one failed v1.4 operating-system invocation;
- zero scientific attempts begun;
- zero scientific attempts completed;
- zero calibration or result artifacts;
- zero raw stores;
- zero scientific tokens;
- zero verdict launches; and
- zero accepted production launches under v1.6.

No result from the pure model may be entered as EAR, SEPARATION, MOUTH, WIRE,
N2, LANGUAGE, or Living Mind rung evidence.

## 2. Pure authority automaton

The safe substitute is a deterministic in-memory transition system over
immutable values. It has exactly three state families:

```text
Vacant
Consumed(content_hash)
Incident(code, optional_content_hash)
```

The only acquisition transition is:

```text
acquire(h): Vacant -> Consumed(h), result = won
```

Every acquisition from `Consumed(h0)` returns `lost` without changing the
state, whether the contender supplies `h0` or another hash. Every operation
from an `Incident` state returns `blocked` without changing the state.
Validation may move `Vacant` or `Consumed` to an `Incident`, but there is no
transition from `Consumed` or `Incident` back to `Vacant`. There is no erase,
delete, reset, recovery, adoption, or retry-to-win transition.

Contenders are immutable records enumerated in fixed schedules. Schedule
evaluation is a left fold over pure transition values. It uses no thread,
process, signal, repository, worktree, lock, path, file descriptor, inode,
link, permission bit, wall clock, or environment variable. At most one
modeled contender can return `won`; all later contenders lose or block.

This is a theorem target about the model, not evidence that a production
system enforces at-most-once launch.

## 3. Injected-stop semantics

Former crash and kill schedules become typed `InjectedStop(boundary)` inputs
at named automaton boundaries. An injected stop returns the current immutable
state plus a stopped disposition. It cannot roll back `Consumed`, synthesize
`Vacant`, or run an operating-system action.

The exhaustive finite schedule family covers stops:

1. before validation;
2. after validation and before acquisition;
3. after successful acquisition and before virtual mirror construction;
4. after virtual mirror construction and before final comparison; and
5. after final comparison and before the modeled authorization flag.

Restart is another pure contender evaluated from the returned state. A stop
before acquisition may leave `Vacant`; a stop after acquisition must retain
`Consumed`. Ambiguous or malformed inputs enter an absorbing incident state.

Lost coverage is explicit: these schedules say nothing about real process
death, exit status, buffering, locks, signals, scheduler behavior, host power
loss, or durable storage.

## 4. Virtual mirror and metadata

The former mirror is an immutable byte array paired with a virtual metadata
record. Mutation fixtures transform those values in memory. Virtual metadata
may describe regular/nonregular kind, link count, mode class, identity label,
or publication phase, but it is not read from or applied to a host object.

Omission, byte mutation, identity replacement, and metadata mutation must
cause final comparison to fail closed. A byte-identical replacement with a
different virtual identity also fails. No fixture creates, opens, renames,
links, changes the mode of, replaces, or removes a filesystem object.

The former authority-deletion counterexample is retained only as a
mathematical trace over a deliberately invalid extended transition relation:
if an erasure edge `Consumed -> Vacant` were added, a second winner would
become reachable. The trace is evidence for excluding erasure from the model;
it is never executable and never authorizes a host experiment.

## 5. Declarative manifest and causal snapshot

Executable command templates, binary discovery, hooks, aliases, alternates,
replacement objects, repository configuration, reference storage formats,
packing, garbage collection, and native object portability are removed from
the effective contract.

The safe model receives only a declarative manifest dictionary containing
typed identities and expected content digests. Reject-list fixtures mutate the
dictionary as data. They contain no executable argument vector, command line,
script, shell fragment, path to a host binary, or instruction for modifying a
repository.

M138 introduction causality is checked against a frozen in-memory directed
acyclic graph of event identifiers and parent edges. Actual repository
causality remains the Foundation control plane's responsibility and is not
reimplemented by the semantic model.

## 6. M107–M114: transcript and charge accounting

The v1.4 I/O ritual is not run. M107–M114 are redefined as mutations of a pure
typed transcript:

| ID | Pure mutation | First-false gate |
|---|---|---|
| M107 | declared payload length differs from the frozen payload length | GB |
| M108 | write-complete transcript token is absent | GB |
| M109 | payload-seal transcript token is absent | GB |
| M110 | publication-transition transcript token is absent | GB |
| M111 | declared chunk accounting differs from the frozen accounting | GB |
| M112 | transcript digest/count comparison is absent or false | GB |
| M113 | retirement transcript token is absent | GB |
| M114 | accounting-finalization transcript token is absent | GB |

These tokens describe a synthetic transcript only. Their presence does not
prove real I/O, durability, atomic publication, or timing.

The future safe model must expose a pure diagnostic component named
`safe_transcript_valid`. The frozen positive transcript returns true. Each
M107–M114 mutation returns false for that component, independently of GB. This
component is not a scientific gate, does not authorize an attempt, and emits
no scientific token. It exists so the absent host charge receipt cannot mask
whether the transcript validator kills each mutation.

GB additionally requires a separately preregistered, host-approved,
conservative I/O charge receipt. The receipt must be produced outside this
packet by a reviewed adapter whose host surface is explicitly approved. In
the absence of that receipt, GB is false with
`VEHICLE-INFEASIBLE-BUDGET`, even if the synthetic transcript validates.
Revision 1.6 creates no such receipt and authorizes no measurement.
A synthetic, modeled, empty, self-declared, or fixture-only receipt may never
satisfy this requirement.

## 7. M138 and M143–M161 override table

Every route is an in-memory falsifier with expected first false gate `P` and
token `RIG-INVALID-PROVENANCE`:

| ID | v1.6 interpretation |
|---|---|
| M138 | frozen in-memory event DAG lacks one unique introduction for the named bytes |
| M143 | initial authority state is already `Consumed`; contender cannot adopt it |
| M144 | virtual mirror is partial or zero while the authority state is `Vacant` |
| M145 | declarative claim schema or fixed identity field differs |
| M146 | declarative manifest identity or allowed capability set differs |
| M147 | frozen lifecycle or manifest identity differs |
| M148 | virtual mirror kind, link-count class, or mode class differs |
| M149 | virtual namespace identity differs |
| M150 | a sequential second contender attempts acquisition |
| M151 | two same-cohort contender orderings are enumerated |
| M152 | two distinct virtual-worktree labels are enumerated |
| M153 | injected stop after acquisition, then a retry contender |
| M154 | virtual mirror omission after acquisition before final comparison, then retry |
| M155 | immutable authority-evidence bytes or digest metadata differ |
| M156 | scientific-state sentinel is nonzero before both authorization flags |
| M157 | one virtual mirror byte differs |
| M158 | byte-identical virtual mirror has a different virtual identity |
| M159 | virtual mirror omission plus injected stop, then retry |
| M160 | initial virtual authority has forbidden symbolic-kind metadata |
| M161 | one synthetic carrier echo field differs |

M151 and M152 enumerate both contender orders. They do not create concurrency.
M153 and M159 inject data constructors. They do not terminate a process.

## 8. Static safe-surface gate for a future build

No build is authorized by this amendment. If a fresh referee freezes v1.6, a
distinct builder may propose only these new implementation artifacts:

- `experiments/ep_kuramoto/semantic_ear_mouth_safe_model.py`; and
- `experiments/ep_kuramoto/semantic_ear_mouth_safe_surface_static.py`.

The static checker must inspect source text and syntax trees without importing
the candidate or the historical rig. Before any model test, it must reject:

- every import in the candidate safe model; its import allowlist is empty;
- subprocess or shell execution;
- process creation, termination, signaling, or scheduler control;
- every candidate filesystem read, write, create, open, truncate, rename,
  replacement, deletion, link, metadata, or directory operation;
- network, socket, name-service, or interprocess communication;
- environment, clock, timer, randomness, entropy, or host-identity reads;
- native extension, foreign-function, dynamic-library, or system-call access;
- dynamic evaluation, execution, compilation, or import;
- repository-reference or repository-configuration mutation;
- hooks, aliases, alternates, or replacement-object manipulation;
- native reference packing or garbage collection;
- dynamic import or reflective loading of the scientific rig; and
- construction of scientific arrays, RNGs, datasets, candidates, or
  checkpoints before lifecycle authorization.

The future model must be import-free with respect to the scientific rig and
must expose zero external side effects under every fixture. The current
`verify_lifecycle` ordering is expressly nonconforming because it constructs
scientific validation state before actor/stage authorization. A future build
must validate actor, role, packet stage, exact frozen artifact identities, and
safe-surface status before any scientific constructor is reachable.

The checker itself may read only the exact declared candidate source bytes and
the frozen v1.6 fixture bytes. Its standard-library import allowlist is
`ast`, `hashlib`, `json`, and `pathlib`. It may not write, import or execute the
candidate, inspect arbitrary paths, use network/IPC, consult environment,
clock, entropy, or host identity, load native code, or dynamically evaluate
source. Reading the exact declared bytes is checker inspection, not a model
capability.

## 9. Gates and attempt law

The only v1.6 build claim available after a future frozen/build/review cycle is
that the pure model satisfies its enumerated invariants and the static checker
finds no forbidden capability in the exact candidate bytes. It is not a
launch-authority claim.

Accordingly:

```text
accepted_production_launches = 0
production_execution_authorized = false
calibration_authorized = false
science_authorized = false
```

A pure-model PASS cannot move this packet to `ready_to_fire`. Production use
would require a new, separately reviewed amendment binding a host-approved
one-shot authority adapter and a conservative I/O charge carrier. That future
amendment must disclose its exact capability surface and receive fresh review
before implementation. This amendment cannot be cited as approval for it.

## 10. Lost-coverage ledger

Revision 1.6 deliberately gives up claims about:

- actual repository-introduction ancestry or unique introduction;
- real repository reference atomicity or persistence;
- linked-worktree exclusion;
- independent-clone behavior;
- real same-process or cross-process races;
- operating-system death, signal, exit, or retry behavior;
- real scheduler and buffered-write behavior;
- stale locks and ambiguous native failures;
- real mirror durability, inode identity, links, modes, replacement, or
  deletion;
- hooks, aliases, alternates, replacement objects, object databases, or
  repository configuration;
- native object identifiers, reference formats, packing, garbage collection,
  or storage-format portability;
- executable, binary-byte, launcher, or environment identity;
- host power-loss durability and hostile-administrator behavior; and
- real I/O throughput, flush, publication, retirement, or charge timing.

These are not hidden assumptions. They are absent premises. Any future claim
that needs one of them requires a new host-approved contract and evidence.

## 11. Required fresh preregistration review

The fresh referee must independently verify:

1. exact byte conservation of all eight parent objects;
2. conservation of every scientific choice and
   M001–M106/M115–M137/M139–M142 meaning;
3. completeness and exclusivity of the M107–M114/M138/M143–M161 overrides;
4. absence of executable hostile commands or argument templates in the two
   v1.6 objects;
5. monotonicity, at-most-one modeled winner, loser non-adoption, and absorbing
   incident states;
6. exhaustive finite injected-stop schedules;
7. virtual-only mirror and metadata transformations;
8. the complete lost-coverage ledger;
9. fail-closed GB behavior without a separate charge receipt;
10. static inspection before import or test in any future build;
11. zero scientific state before authorization; and
12. zero production launch, calibration, science, or `ready_to_fire`
    authority from a pure-model PASS.

The referee may freeze only the safe-model preregistration. A FATAL or host
rejection returns the packet to amendment. No implementation, smoke,
calibration, or scientific state may be created during this author/referee
cycle.

## 12. Evidence classification

This amendment is a **preregistered design proposal**. Its automaton invariant
is a future formal/executable obligation, not a proved theorem here. The
scientific hypotheses remain hypotheses. No rung closes. The little machine
under the floor has had its dangerous claws removed, but it has not yet been
built, tested, or taught to hear.
