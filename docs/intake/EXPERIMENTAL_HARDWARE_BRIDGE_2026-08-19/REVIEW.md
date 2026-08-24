# Experimental hardware bridge intake — distinct review

Verdict: **PASS for creditless backlog adoption**

Reviewed commit: `7686ac42c970af7137d8704fa317fa456bffde51`

Authority preimage: `8b46993fec925e832cddf303dacf4e641c8bac42`

This verdict accepts one parent and eight child proposals into the unadjudicated scoping queue. It grants no execution authority, theorem credit, empirical credit, hardware-law claim, energy claim, Nursery capability, or architecture-rung credit.

## Exact custody and dependency audit

- `researchctl backlog check --json` validates the complete 16-record queue. `foundationctl check --strict` passes with 31 claims, 20 packets, 1,247 events, 18 organs, and 377 Lean nodes.
- The parent proposal is `RSCH-9942a6758e56c60ff598` at full content digest `9942a6758e56c60ff5987c04bd9e8431b1c3b51023f91a7a94feb610e8e6d3fc`.
- `TRACEABILITY.json` binds exactly eight distinct child proposals. Their declared order is a valid topological order: every dependency points backward, all referenced proposal/content digests match the immutable backlog records, and no child is missing or duplicated.
- Every hypothesis link binds the exact current `definition_sha256`: state/observation → `LMHYP-0002,0007`; control/write → `0001,0004,0007`; coupling/current → `0003,0017,0027`; protected update → `0009,0010`; relaxation → `0020,0027`; energy → `0007,0013`; drift → `0009,0013`; rollback → `0010,0013`; parent → `0013`.
- All nine backlog records retain `authority: unadjudicated_agent_proposal`, `credit: false`, `execution_authorized: false`, and `status: queued_for_scoping`.

## Hostile claim-boundary audit

- State closure requires a frozen causal observation map, held-out intervention prediction, uncertainty, and explicit non-identifiability. A convenient coordinate transform is not treated as physical-state identity.
- Control closure distinguishes commanded from delivered actuation and requires held-out amplitude/timing/direction and repeated-write bounds plus permuted-control failure.
- Current closure uses perturbations and prospective rotate/damp/disconnect/redirect predictions. Passive phase order is rejected, and value current remains only conditionally bridged to harmful residual power.
- Protected learning is finite-probe preservation only. It requires frozen cues/readouts/tolerances, uncertainty-adjusted retention, a changed novel-cue target, and an expanded sentinel bank; it does not claim universal no-forgetting.
- Relaxation uses the decoder-grounded operator, never the full-graph Fiedler value as a substitute, and separates coercivity, observed decay, nonlinear departure, and forcing.
- Energy closure uses synchronized end-to-end measurements including sensing, compute, conversion loss, actuation, rollback, recovery, and wall-plug cost. Static topology, nominal ratings, and simulated work receive no credit.
- Drift closure freezes calibration validity and recalibration triggers, uses blind holdouts across environment/device changes, and fails closed on expiry.
- Rollback closure distinguishes logical abort from measured physical restoration, injects faults at every phase, and requires bounded restoration or quarantine with no silent retry after indeterminate commit.

These are executable and falsifiable scoping gates: each lane freezes its map or system boundary before evaluation, names held-out or injected interventions, requires uncertainty/error receipts, and contains a reject, fail-closed, or quarantine outcome. Numerical tolerances and device-specific safety limits remain obligations for descendant preregistrations, not facts invented by intake.

## Nonblocking scoping correction

The state/observation proposal contains the advisory read path `Foundation/Rung0_Substrate/Readout.lean`, which does not exist at this commit. `EngineRuntimeBridge.lean` exists and is the actual bridge dependency; `RetentionPlasticity.lean` and `AddressedBank.lean` contain the relevant readout definitions. Because suggested paths grant no authority and the record is content-addressed, this review does not silently rewrite it. A descendant WorkSpec must bind only existing exact paths.

The review therefore resists topology-by-analogy, nominal-energy laundering, passive-correlation identification, post-hoc calibration, universal-no-forgetting expansion, logical/physical rollback conflation, and execution-by-intake. Adoption preserves the proposals as useful questions with teeth—not answers wearing stolen crowns.
