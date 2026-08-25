# Nursery NPD Capacity Surface V1 negative-source software Review

Verdict: **PASS**

Review kind: `software`  
Work: `lmw2-305200a4e9659508d5ed477987eaf044`  
WorkSpec: `611105246f11d62411fcea822b7c648a713f31aa60ff75e8b9585485606aa5a1`  
Candidate: `4ee877f4c860292f4eefcb585650ac6679391bf1c601ded9781aa18ab57f8fce`  
Candidate commit: `9c55e13524c8d52c6eebca0e7c09a57e1ddd1afd`  
Candidate tree: `53f72085cc2219e273f3c2f1fcbdbb182eb171cd`

## Independence and scope

This review was performed by `fresh-npd-capacity-negative-software-referee`, which did not author,
register, produce, execute, or seal the Candidate. The target producer is
`codex-retention-builder-v1-4` session
`20260825T215253Z-codex-retention-builder-v1-4-18f12efe`.

The review is deliberately static and bounded. It inspected committed Git objects, source, JSON,
the focused command receipt, and the already-existing external calibration artifact bytes. It did
not rerun the calibration, focused tests, qualification seeds, Lean, CI, or any broad validator. It
does not adjudicate, merge, promote, or grant scientific credit.

## Exact custody checks

- The Candidate canonical self-digest recomputes exactly. Its publication object was introduced once
  by direct child `327fe15e2a55416f8500b116a5779f0c2a612a80` of the declared prepublication commit.
- Candidate commit `9c55e13524c8d52c6eebca0e7c09a57e1ddd1afd` is the direct child of clean-main authority
  `191085a1df8fc768da434271c02c6e44a7a0fb80`; its actual tree is the declared tree.
- The Git diff and Candidate inventory agree on exactly 12 added paths, 12 exact blobs, modes,
  SHA-256 digests, and byte counts. Their total payload is 57,888 bytes. No path existed in the
  Candidate parent.
- The focused receipt is exactly 2,749 bytes, SHA-256
  `329d915ad4452965332fb49e3ba93a6d95439abe9f8e9a9118cc1573737a3fe8`. It binds the exact Work,
  WorkSpec, command, and environment digest; records exit 0 and `passed=true`; and is itself one of
  the 12 inventoried Candidate paths. This review trusts that receipt as execution evidence and did
  not repeat its tests.
- All six Python files parse statically. The reviewed worktree was clean before this report was
  authored.

## Source audit

The code matches the bounded design at the reviewed source level:

- all arms have 32 nodes, 128 reciprocal edges, degree 8, the same three-high/three-mid/two-low
  per-node class degree, the same weight multiset and per-node strength, while the declared component
  traces are `1->1->1`, `2->2->1`, `8->2->1`, and scrambled `1->1->1`;
- one seed-derived physical permutation is shared across arms and codebooks are generated through a
  distinct purpose namespace;
- plastic residuals are symmetrized and masked to the original sparse support after every update;
- recall receives a brief source clamp and then a cue-free release, with the perturbed family adding
  the frozen independent `0.35 rad` displacement before release;
- decoding uses only terminal output phases against the target codebook; topology arm, component
  labels, and association ordinal are not passed to the decoder;
- prefix evaluation snapshots scaffold and residual bytes and refuses query mutation;
- the calibration uses create-exclusive output, mode `0444`, an internal 840-second alarm, and emits
  one JSON artifact rather than trajectories or matrices.

No software defect was found that would invalidate the Candidate's credit-false negative-source
contract.

## Static result/summary consistency

The already-existing external artifact is 954,389 bytes, mode `0444`, link count 1, SHA-256
`3bd70937fce78a4b0486e92dfc24e86cc665b47af1278c07324b2891ef1e60cc`, exactly as sealed by the
committed compact summary. A read-only parse, without dynamics execution, reproduced the compact
gain/capacity rows and first-prefix pooled-fidelity rows. It found:

- 8 of 8 recorded fairness rows passed;
- 320 stage records were present;
- 320 of 320 stages passed the phase-lock predicate;
- only 3 of 320 passed pooled target recall, and only 2 of 320 passed every gate;
- no gain was selected and the terminal status is `calibration_negative`;
- all recorded surface seeds are the two calibration seeds, while the four reserved qualification
  seeds remain absent from surfaces and are marked untouched.

This is coherent with the narrow interpretation: the sparse carrier settles, but generally not into
the addressed target pattern. Phase locking alone is therefore not being laundered into memory.

## Adversarial manifest

1. `CANDIDATE_OR_INTRODUCTION_SUBSTITUTION` — resisted by canonical self-digest, exact Git
   introduction, parent, commit, and tree checks.
2. `PATH_INVENTORY_DRIFT_OR_BULK_GIT_PAYLOAD` — resisted by exact 12-path Git/blob census and the
   57,888-byte Candidate payload. The 954,389-byte calibration artifact remains external to Git.
3. `RECEIPT_COMMAND_ENVIRONMENT_OR_WORK_SUBSTITUTION` — resisted by exact receipt bytes and bindings.
4. `TOPOLOGY_BUDGET_OR_LABEL_LEAKAGE` — resisted by static construction, fairness, sparse-support,
   purpose-namespace, decoder-input, and query-immutability inspection.
5. `NEGATIVE_SUMMARY_OR_EXTERNAL_ARTIFACT_SUBSTITUTION` — resisted by external byte seal and static
   aggregate reconciliation.
6. `CLAIM_CEILING_EXPANSION` — resisted. The Candidate earns only a credit-false, vehicle-specific
   negative calibration source contract. It does not establish generic NPD capacity, growth,
   Nursery, Living Mind, or capability credit.

## Disposition boundary

PASS is appropriate for this exact software Candidate with no punches. A distinct decision-maker may
consume this Review and decide the engineering Work. That later action must preserve the negative,
credit-false ceiling and must not treat this Review as a scientific result Review or as authority to
merge canonical `main`.
