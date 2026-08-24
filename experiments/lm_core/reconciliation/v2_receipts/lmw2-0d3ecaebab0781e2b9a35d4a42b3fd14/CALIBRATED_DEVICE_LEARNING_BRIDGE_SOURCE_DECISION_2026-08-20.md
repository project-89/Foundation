# Calibrated Device Learning Bridge Source — Decision

Date: 2026-08-20  
Work: `lmw2-0d3ecaebab0781e2b9a35d4a42b3fd14`  
Display ID: `LMFORMAL_CALIBRATED_DEVICE_LEARNING_BRIDGE_SOURCE_001`  
Disposition: **COMPLETE — exact source custody only**

## Bound authority

- WorkSpec: `5b671be95efc036aa9af066843ae8b7c64bc8bd44f37cb227d0af1a53bcc31ff`
- Candidate: `d0bcbe22eb921a1c4370fde4776a50b285ff17f311550688501054a69c50564a`
- Sole required software Review: `33dc550b5c7c49f8ec4d59c42584f51698b1830e421cae6dc4da5ce47a82548a` — `PASS`, zero punches
- Review report: `f368c43ff59547f512b51fc783dadc7c94d7802336b3b5566e34c7f8be12362b` / 7,586 bytes
- Completed scope dependency: Work `lmw2-89e57e170cfec5ce13caa6f5ac7af38d`, WorkSpec `85f8189a6c86d5a886cd76e28f23bb1db9d8386bca4fde231cc1938b707f9f66`, Decision `832dc1aefb2601e704243cf07aa2eb4077772fbf749bec6ab120efd5f7f96bd0`

The author, producer, software reviewer, and decision maker have distinct actor and session identities as required. The decision-maker session is packet-native under an `adjudicator` lease; the immutable Decision actor role is `decision_maker`.

## Independent source-closure findings

The Candidate content commit `149cb194a080402bf84cc71faa64fc1165f70770` (tree `4bf4e306b3bc55f4341ea9c5a150a6285b07bac5`) is the sole-parent child of clean authority commit `0906d703ca9b68c249126946acfa10c09c35e969` (tree `dc962dc58ba7c86f50c467dcbba40163d851da4a`). Candidate publication and producer closeout continue by sole-parent commits. The completed scope Decision is ancestral to the authority.

The Candidate delta contains exactly two added paths and no modification, removal, rename, umbrella import, registry change, or unrelated path:

1. `Foundation/Rung0_Substrate/CalibratedDeviceLearningBridge.lean` — SHA-256 `d32fb7a41ccbb2a2a1a3d73839bcf319629867542f3ff678b94dceb85ec5b2b8`, 22,901 bytes, git blob `f58f769a14c6a0d93ecbd57a6172248b7515aa16`.
2. `PROMOTE_CALIBRATED_DEVICE_LEARNING_BRIDGE_SOURCE_EXACT.operational.json` — SHA-256 `9759b447b9ed75dd3b6d3cd4e3e55b8acba8295dee5a284d8f524d35b8f54c44`, 2,520 bytes, git blob `70cfb0fa23768ba94e7345395ba39c986a8afb6a`.

The source bytes and size recompute to the WorkSpec seal at the reviewed tip. The focused receipt binds the exact WorkSpec, clean authority, environment, producer, command, exit zero, empty stderr, and sealed 136-byte success stdout. The sole PASS Review also binds the external execution receipt self-digest `330b92f49c0fe66b7ab195da1e08ed1a04e341d73cfde04fd981869b77f61dd5`, with untruncated streams, matching seals, clean status, no formal credit, committed closeout, and no lifecycle errors.

## Claim-boundary audit

The source makes calibration admission executable only for its rational time and sentinel-drift fields. A valid header does not establish sensor accuracy, actuator accuracy, model accuracy, energy interpretation, or device truth. Those enclosures remain supplied experimental premises.

The derived transformations stay within those premises:

- scalar sensor and drift errors combine by the triangle inequality;
- ordered calibrated endpoint intervals imply only nondecrease of the supplied capital function;
- residual-sign preservation requires a strict supplied margin;
- delivered-control and decoder errors add into the canonical update-refinement receipt;
- sensor and model score errors add into the uniform score-perturbation premise;
- componentwise energy upper bounds sum into a conservative ledger and supplied budget;
- decoded restore equality becomes physical equality only under explicit decoder injectivity;
- an invalid calibration header discards nominal restore evidence and routes settlement to quarantine.

The single capstone `calibratedDeviceBridge_closesCanonicalLeaves` is a conditional assembler over separately supplied write, score, residual, meter, budget, and endpoint-capital receipts. It does not prove that those channels arise from one deployed transaction or from any actual skyrmion device. The source exposes one matching `NodeMeta`; source custody does not qualify either declaration. Bounded textual inspection found no `sorry`, `admit`, `axiom`, `unsafe`, `opaque`, `extern`, or `implemented_by` escape, but no Lean parser, elaborator, build, CI, kernel, or axiom audit was run or credited here.

The Review's eight hostile attacks are resisted with no punches: source and lineage substitution, inventory escape, stale calibration release, decoded-to-physical equality laundering, primitive-bound manufacture, duplicate capstone facade, assembler-to-device-transaction promotion, and source-to-formal-or-empirical credit escalation.

## Decision and ceiling

I grant exactly the WorkSpec claim `calibrated-device-learning-bridge-source-custody-only` at Rung 0 and close this Work complete. This certifies custody of the one exact, hash-bound source artifact and its focused operational receipt under the reviewed lineage.

It grants **no** Lean parse, elaboration, compilation, theorem, proof, `NodeMeta`, `Foundation.lean` import, generated registry, calibration validity beyond the supplied rational header witness, measurement truth, device or skyrmion conformance, energy or thermodynamic interpretation, exact restoration in a deployed system, Nursery capability, physical coherence, empirical validation, integration, safety, or architecture-rung credit. Every primitive enclosure remains an external experimental obligation.

No further review layer is required for this source-custody WorkSpec. Formal qualification, umbrella/registry integration, calibration and measurement validation, device realization, empirical testing, and capability promotion remain separate future gates that must cite this exact WorkSpec and Decision.
