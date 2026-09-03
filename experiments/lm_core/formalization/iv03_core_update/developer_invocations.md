# IV-03 authoring diagnostics

Work: `lmw2-1244cc85ea34f80e3080ed1f8af8d641`.
Builder session: `20260903T025127Z-codex-retention-builder-v1-4-c85ee927`.
Authoring began 2026-09-03 02:51 UTC; hard stop 04:21 UTC.
Maximum 30 focused Lean compiler/checker invocations. These are developer
diagnostics, not a canonical qualification attempt. Failed logs are preserved.

Cache-ready signal received before invocation 1.

1. `lake -f lakefile.toml -R --rehash --no-cache env lean Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility.lean`; output `dev-01.log`. Main statements and helpers, before controls.
   Result: exit 1. Missing classical decidability in a statement and an over-eager congruence step in profile transport. Diagnostic failure preserved; no mathematical counterexample found.
2. Same focused command; output `dev-02.log`. Correct the two elaboration issues, retaining all statement premises and update definitions.
   Result: exit 1. One missing explicit budget-to-volume argument in count rewriting. Outside-core theorem and profile transport checked.
3. Same focused command; output `dev-03.log`. Supply the bound and add concrete-control support plus the terminal control.
   Result: exit 1. Both general clauses compiled. Control-helper errors: duplicate helper name, an uninferred resolution argument, and an unavailable simp lemma name.
4. Same focused command; output `dev-04.log`. Correct those API details and add all mandatory concrete controls.
   Result: exit 0 at 03:01:40 UTC. Both general clauses and all controls compiled; one nonfatal unnecessary-simpa style warning.
5. Frozen `check.sh` first subprocess: `lake -f lakefile.toml -R --rehash --no-cache build Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility`.
6. Frozen `check.sh` second subprocess: `lake -f lakefile.toml -R --rehash --no-cache env lean --run experiments/lm_core/formalization/iv03_core_update/axiom_audit.lean`.
   Combined output: `dev-05-06-final-check.log`. Corrected audit SHA-256 `d3124397f5aa661d742f366cea1e76eb82c2a5b2d9af46e9ed15162b30db13fe`; unchanged driver SHA-256 `01ef40ee9c2ee1eac94d649bef3f3853cc920cf991e60ebccf018eb06423fb5d`. This remains a developer check, not the separate canonical qualification.
   Result: combined exit 0. `Build completed successfully (8598 jobs).` The new module built in 20 seconds. `IV03_AUTHORING_AXIOM_AUDIT_OK theorems=44 forbidden=0 required=6`.

## Frozen authoring result

Six of the thirty allowed compiler/checker invocations were used. Invocations
1–3 are preserved failed development diagnostics; invocation 4 compiled all
obligations; invocations 5–6 built and audited the frozen source successfully.
No canonical qualification, full CI, commit, handoff, session/ref mutation, or
prior-source edit was performed by the source author.

Source: `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility.lean`.
SHA-256: `267e71ad366902327e9cde9cd7d2b1e9a4da20efe2d86e7c37a5b8846a51e84b`.
Size: 29,340 bytes; 535 LF-terminated lines.
The remaining new-source warning at line 385 is an unnecessary-simpa style
suggestion, not a failed proof. Source and diagnostics are now held for the
coordinator's commit and independent exact-source review. No further Lean
invocation is planned in this authoring handoff.
