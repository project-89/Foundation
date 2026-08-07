# Foundation Living Mind all-ref audit — 2026-08-06

## Verdict

The remembered all-ref archaeology was real, but there is no accepted "all-in"
Foundation ref or canonical evidence ledger.

The chain was:

1. A read-only all-ref Foundation archaeology was generated externally in
   WAYFARING at `cddf69c50850a5928bf0d90f4fd2a6b92cf268f1`.
2. A curated 101-row Living Mind proposal was built at WAYFARING
   `c01ef9bd3b22f964db8ef00e94fbdd29f51051b0`.
3. Foundation reviewed that proposal at `39a3f40b19ddd0de9daf442d7fe85236ab1c3db4`
   and returned **FATAL FOR FOUNDATION IMPORT OR CANONICAL AUTHORITY**.
4. No repaired v0.3 was imported. The roots resolver/checker did not ship. The
   current `lm_core` v1 ledger still contains zero records.

So the user's memory is correct about the work having been done, and correct
that it led to the registry/protocol work. The missing operation was the final
reconciliation into Foundation authority.

## Exact census boundary

- Canonical `main`: `4c5ffba2dd886064c66329527fb1626fc8ae0be3`.
- Named refs: 130 = 121 local heads + 5 Codex snapshots + 3 transient turn-diff
  refs + 1 stash. No remotes or tags.
- Branch tips not ancestral to `main`: 47.
- Commits reachable across named refs: 1,139.
- Commits on `main`: 748.
- Commits reachable from refs but not `main`: 391 (388 non-merge).
- Additional dangling commits inspected with `git fsck --no-reflogs`: 9; none
  introduces a new Living Mind mechanism beyond the inventoried cohorts.
- Current `main` tree: 3,526 paths.
- Paths ever present on `main`: 3,533.
- Paths touched by off-main history: 1,111.
- Paths with no on-main counterpart: 930.
- Refreshed legacy evidence-index rows: 1,110; 929 off-main-only and 181 with an
  on-main counterpart.
- Decision-bearing rows (excluding raw DATA and LEDGER volume): 237; 159 are
  off-main-only.
- Evidence-like `.md/.json/.log` objects currently on `main`: 3,309. This count
  includes large raw certificate/result cohorts and is an object inventory, not
  a count of independent scientific claims.

The old July-27 census had only 113 branches, 1,056 commits and 902 rows. It was
therefore stale by 8 branches, 83 commits and 208 indexed artifacts before this
audit.

## Canonical Living Mind spine

`program/architecture/living_mind.json` on `main` remains the only authoritative
architecture namespace:

- North star: "A grounded, persistent, continually learning resonant mind that
  uses language as a removable interface rather than as the state space of
  thought."
- 18 organs.
- 54 experiment rungs.
- 54/54 rungs open.
- Only 7/54 rungs name a packet, spanning only 6/18 organs.

`main` carries 255 Lean nodes: 254 proven and one assumed (`K_BKT = 2/pi`). The
unified U(1), mother-primitive, SU(2)/Lohe network-composition and conditional
z=4 theorem work is genuinely on `main`. It does not by itself demonstrate the
runtime capabilities below.

## Mechanism truth matrix

| Organ | What Foundation actually holds | Honest status |
|---|---|---|
| WORLD | Architecture boundary and frontier claim; no imported causal world/action experiment. | Open. |
| BODY | Kernel-proven reciprocal U(1) energy/flow and genuine SU(2)/Lohe composition on `main`. Off-main `lm_core` has a preregistered causal float64 U(1) seam and independent PASS-WITH-NARROWING. | Formal core proven; one development demonstration; not integrated. |
| LEARNING | Exact finite-Gibbs EP identity on `main`. A five-node runtime bridge and v3.3 evidence cohort are off-main and evidence-only; production conformance is not closed. LM-HELLO's certified learner failed on the feasible ring task. | Formal gradient relation proven; useful runtime learning open. |
| EAR | Formal drive/trainability ingredients. Semantic ear/mouth packet is built-referee-blocked and has never produced a valid result. | Open. |
| BINDING | One clean toy-scale empirical positive plus kernel binding/contraction nodes. | Empirical, narrow; not in the core rig. |
| RETENTION | Power-marginal correlation retention is empirical. Winding/barrier and retention/plasticity theorems are on `main`, but they do not prove task-readable memory. The current RETENTION v1 prereg has not run. | Correlation demonstrated; task carry/read open. |
| SEPARATION | Fixed-map evidence and formal ingredients; learned held-out semantic separation is absent. | Open. |
| MOUTH | Formal derivative/trainability ingredients; behavioral vehicles are void/blocked and the ring-task learner did not reach the feasible solution. | Open. |
| WIRE | Cancellation and twist/current-channel structure are kernel-proven. `ContentAddressedWire.lean` is off-main in a proposed/FATAL-history cohort; no accepted execution exists. | Formal slot identified; routing behavior open. |
| N2 | Large formal constraint/no-go skeleton and several development probes. v2.4 is VOID; no validated predictive steering organ exists. | Open with strong negatives. |
| TEMPORAL | Within-equilibrium EP is proven; delayed cross-settle credit to the correct earlier event is not. | Open. |
| ARCHIVE | Parent-engine/Flash history exists, but Foundation has no validated substrate write/retrieve/replay-efficacy chain. | Open. |
| HOMEOSTAT | A phase map and critical-window evidence exist; an endogenous controller preserving learned function does not. | Open. |
| THOUGHT | Foundation has settling theorems and negative/partial development history, but no bounded, non-settling, useful, content-sensitive internal stream. | Open. |
| AGENCY | No canonical self-generated sense/choose/act/learn loop is imported. External dev demonstrations are outside the Foundation ledger. | Open. |
| LANGUAGE | LM-HELLO ring encoding made the task feasible (BPTT about 0.907), while the certified learner stayed near chance. Semantic execution remains blocked. | Encoding insight demonstrated; language learning/speaking open. |
| PI | No end-to-end Pi Living Mind result. | Open. |
| ANALOG | No physical oscillator-array result. | Open. |

This matrix distinguishes `formal`, `development`, `independently reviewed`,
`integrated`, and `rung closed`; a single boolean must not carry all five.

## Unique off-main cohorts requiring explicit disposition

1. `fable/lm-core-substrate-seam-2026-08-05` at `f243ad5623ddddf3174065cae0b024777518d34a`:
   canonical rig scaffold, BODY causal seam/results/review, chassis split, and a
   RETENTION prereg. Only BODY is wired; RETENTION has not run.
2. `fable/lm-core-evidence-ledger-v2-2026-08-05` at
   `40750048a6ab3a644df2ca927e106d6af7e8cdd2`: v2.1/v2.2 design-only ledger
   repairs. Inert and not joined to the rig branch.
3. `codex/living-mind-grounded-operator` at
   `b358778807d220845860abd93229f5bff5c53d54`: five unique EP/runtime Lean nodes
   plus patches, raw logs, certificates and reviews. Evidence-only; no runtime
   integration or capability credit.
4. `codex/content-addressed-wire-formalization` at
   `512818ebb071d3e70e0293f18e54b3e65008c9bd`: unique wire theorem and complete
   prereg/FATAL history; proposed, not run.
5. `codex/z4-resource-selection-2026-07-22` at
   `5a9c794f28a8fe238650535026f6e00969b2b568`: conditional resource-selector
   theorem; not a BKT derivation.
6. `docs/fable-triage-brief-2026-07-21` at
   `487c1754ee67429d974311f4e9dde0b7ee43b1b6`: proposed 36-result triage
   (30 survive, 3 void, 3 remeasure), but no evidence was imported.
7. Unique N2 review/terminal-stop artifacts at `f0718f18` and `45110fb0`.

Exactly seven Living-Mind/resource-relevant Lean files exist in some Foundation
ref but not `main`: ContentAddressedWire, FiniteGibbsEPReference,
ProjectedReciprocalUpdate, EngineProjectedUpdateRejection,
EngineProjectedPairAdapter, EngineProjectedPairAdapterV2, and
CoherenceResourceSelection. They are candidates with differing review status,
not a seven-file auto-merge set.

## Concrete contradictions found

- `STATE.md` still says 189 Lean nodes, 26 claims and 9 packets, while the
  generated `main` view says 255 nodes, 30 claims and 16 packets.
- The current `lm_core/STATUS.md`, `mechanisms.json`, and review record disagree:
  BODY is described as post-hoc/not-reviewed in one place, as a development
  demonstration in another, and the same defect list says both that review has
  not happened and that PASS-WITH-NARROWING was recorded.
- `lm_core/evidence_ledger.json` still has zero records.
- The repaired ledger designs live on a sibling branch rather than the current
  rig lineage.
- The refreshed heuristic index reports 29 status collisions. Living-Mind hard
  examples include semantic v1.3 artifacts marked both frozen and superseded,
  an N2 scout result marked present and superseded, and the architecture object
  participating in V2/V3 present/superseded records. These require semantic
  adjudication; the heuristic must not decide them automatically.
- The legacy generator selected a deleting revert as the newest snapshot for one
  event path. The path exists on `main` via another lineage. A repaired reader
  must model tombstones/parallel ancestry instead of assuming "newest touch"
  means "current object."

## Reconciliation decision

Do not create another ladder and do not rerun prior science.

Use the existing 18-organ/54-rung architecture as the spine. Create one
inventory-only descendant of current `main` that:

1. Binds the 130 refs, 9 dangling commits, current `main` tree and refreshed
   off-main index.
2. Maps every unique cohort to an existing rung or marks it explicitly
   unassigned.
3. Uses typed evidence edges (`supports`, `refutes`, `limits`, `instrument-only`,
   `supersedes`) and exact repository/commit/blob/size identities.
4. Keeps development, independent review, integration and rung closure as
   separate fields.
5. Imports the external 101 rows only as historical discovered/unadjudicated
   material.
6. Generates the status board from these bindings and preserves every negative,
   retraction and instrument scar.

Until that map is joined, keep the RETENTION prereg as design-only and do not
build/run its adapter. Its exact carrier choice should be amended only after the
historical phase/K/winding/SU2 evidence is reconciled, otherwise the new rig will
repeat experiments the archive already contains.

## Read-only audit artifacts

- `all-refs.tsv`: 130 exact refs.
- `main-tree.tsv`: 3,526 current `main` paths with Git object identities.
- `main-evidence-tree.tsv`: 3,309 evidence-like current-main objects.
- `allref-index-objects.tsv`: 1,110 refreshed selected artifact snapshots with
  exact commit/blob/size resolution; 1,109 resolve at the selected commit and one
  exposes the deleting-revert defect above.
- `living-mind-rungs.tsv`: all 54 canonical rungs.
- `dangling-commit-details.tsv`: all 9 unreachable commits inspected.

No repository file, ref, packet, claim, experiment, build, or test was changed or
run by this audit. The current worktree's two pre-existing dirty test files were
left untouched.
