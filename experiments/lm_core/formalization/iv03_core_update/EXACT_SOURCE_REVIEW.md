# IV-03 independent exact-source developer review

Reviewer: independent `phase49_v2_software_review` context, 2026-09-03.
Archived by the coordinator from the reviewer's returned report. The reviewer
read the source and upstream definitions without editing or executing Lean.
This is not a canonical Work Review, Decision, qualification, or replication.

Verdict: **PASS for the bounded developer exact-source review.** No FATAL,
blocking, or corrective source finding was identified. The prompt included
"a review that finds nothing is a FAILED review" and explicitly required honest
findings, never manufactured defects. FATAL was an available outcome.

## Exact identity

- Reviewed commit: `12459f000eaf4662f703a341ad442b8a8be1c66d`.
- Reviewed tree: `68054091e3b5adb60b9276d4bc2316887ce32e9b`.
- Source: `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility.lean`.
- Source SHA-256: `267e71ad366902327e9cde9cd7d2b1e9a4da20efe2d86e7c37a5b8846a51e84b`.
- Source blob: `9bfe712064d2d0e74e1ca6e857872837bfe8e818`; 29,340 bytes, 535 lines.
- Authoring Work: `lmw2-1244cc85ea34f80e3080ed1f8af8d641`.
- WorkSpec: `5e40b4824b9b48a1847af11eeedda55256b168a5dae0b7c3a50abeca9425b97d`.
- Recorded final log SHA-256: `f66916b9c367a87d563be7cfcc7519e51fb21d6fa211c83368c0f8d4a0362f38`.

The reviewer verified the log hash and read its successful 8,598-job build and
`IV03_AUTHORING_AXIOM_AUDIT_OK theorems=44 forbidden=0 required=6` output, but did
not rerun it. The later diagnostics commit left the reviewed source, upstream
substrate, manifest, hypothesis, and plan unchanged.

## Coverage and attempted failures

1. Core compatibility (source line 213) is substantive successor count/core
   equality, not `True`, a restated premise, or assumed update compatibility.
   One site-and-Bool address is embedded into both volumes. Terminal status
   follows from equal counts and the common budget. Active selector identity
   is derived from actual-field adaptedness and `actual_selection`.
2. Outside-core preservation (line 151) proves exact within-volume history
   equality and core-phase equality. The predicate `2*r+1 <= site` includes
   the halo endpoint. Strict budget slack puts every current-star role inside
   the core; explicit source nonalignment defeats destination alignment with
   the unchanged gate.
3. The positive control (line 390) exhibits active, adapted, nonaligned roots
   at B=1, r=2, volumes 3/4. Core reversal changes phase and increments both
   counts. Halo-site-5 proposals have positive raw rates but preserve history
   and core. This defeats terminal-only or inconsistent-premise vacuity.
4. The strict-buffer control (line 459), B=r=1, volume 2, site 3, repairs
   alignment and increments count without changing the core.
5. The nonalignment control (line 490) admits an outside-site-7 write from an
   already-aligned ambient source despite strict slack. This is the strongest
   attempted counterexample to unconditional outside-core inertness; the
   positive theorem correctly excludes it.
6. Terminal controls (line 518) show that every zero-budget update equals the
   entire input state, including where the policy still selects task zero.

## Retained limits

Nonalignment is unused in the matched-core clause but explicitly retained for
the common contract; it is genuinely used outside-core. This is not a defect.

These are pointwise conditional results. They do not establish preservation of
the admissible state class, reachable-law results, full-history transport
across volumes, aggregate generator compatibility, or infinite-volume
construction. Raw proposal positivity is not executed terminal intensity.
Both obstruction controls remain explicitly ambient.

The reviewer inspected the complete source and made no Lean invocation, edit,
commit, or session/ref mutation. There is no corrective source round to run.
