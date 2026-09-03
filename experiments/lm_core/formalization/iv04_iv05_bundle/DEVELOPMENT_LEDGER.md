# IV04 / IV05 bounded source-authoring ledger

- Source-authoring start: 2026-09-03 06:07:44 UTC.
- Hard deadline (150 minutes): 2026-09-03T08:37:44.000Z.
- Maximum individual Lean/Lake invocations: 50 across both passes, including final combined build and audit.
- Source author: delegated `phase49_v2_software_review` context, acting as author (not independent reviewer), under root builder session `20260903T060526Z-codex-retention-builder-v1-4-bd924e68`.
- Pre-authoring HEAD: `627aeadd776a0e10a873ceca0dc42acb716d5542`; Work `lmw2-cecaa8af07cf2a6066a2c740b228758f`; WorkSpec `3ac56f69d9974cf5200c7a99e16f9074efac242646d67757d46558897594282f`.
- Read before source edits: complete PREREG, authoring manifest, checker and audit; AGENT.md, Research agent guide, LIVING_MIND doorway, relevant source definitions and controls. No new session or canonical run was opened.
- Infrastructure preparation by root: native `research_executor.prepare_lean_cache`, clonefile COW; source and worktree official checks PASS, 8,492 existing jobs; cache `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`, 8,113 artifacts. This preceded new-source compilation and does not consume the focused invocation budget.
- No stochastic support, infinite-volume, or credit claim is authorized by this development ledger. An elaboration failure is not a mathematical refutation.

## Invocation ledger

Every invocation is numbered, with its exact command, exit status and preserved diagnostic hash.

1. `lake -f lakefile.toml -R --rehash --no-cache build Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood` — first IV04 core draft; exit 0, 8,599 jobs; log `dev-01-iv04-core.log`, SHA-256 `8e4f68350f582ea0cf61337798934ae0bb3b6fa49887ef63e8c39dd851f51bf7`.
2. Same target build, now with every IV04 mandatory control; exit 1 (two elaboration failures: function-update simplification and a free-variable `decide`); log `dev-02-iv04-controls.log`, SHA-256 `f67ff7d720f384e37c756ed95f61d44cc13079eec75bdb9c2d80c3e806ef24d1`.
3. Same target build after these two local elaboration corrections; exit 0, 8,599 jobs; log `dev-03-iv04-controls.log`, SHA-256 `0c8034cdca3de0737147d9c3d1df9e94b66ddf1d5af655ec35e490ec250bd602`. All IV04 mandatory controls now elaborate. IV05 source authoring starts only after this result.
4. `lake -f lakefile.toml -R --rehash --no-cache build Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility` — IV05 operator, reindexing, conditional/reachable compatibility and phase/terminal core; exit 1 (one local projection unfolding needed before rewriting); log `dev-04-iv05-core.log`, SHA-256 `8f1de609fa7bcdf5e40998a3ee3b480d411bda01902f2f4a33e13f8430fbe750`.
5. Same IV05 build target after that unfolding correction and the full mandatory control draft; exit 0, 8,600 jobs; log `dev-05-iv05-controls.log`, SHA-256 `7192931036dc3a5a4b1061c05c5c077e1f097647f61072ce3f015f9ad6cc05d6`. All IV05 mandatory statements and controls now elaborate.
6. Final frozen `check.sh` first command: `lake -f lakefile.toml -R --rehash --no-cache build Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility`; exit 0, 8,600 jobs; combined log `dev-06-07-final-check.log`, SHA-256 `311068003573285be862d290cd4f1a173b94309dc2c69f090c1efa7452eabed8`.
7. Final frozen `check.sh` second command: `lake -f lakefile.toml -R --rehash --no-cache env lean --run experiments/lm_core/formalization/iv04_iv05_bundle/axiom_audit.lean`; exit 0; same combined log and hash. Markers: `IV04_AUTHORING_AXIOM_AUDIT_OK theorems=29 forbidden=0 required=8`; `IV05_AUTHORING_AXIOM_AUDIT_OK theorems=19 forbidden=0 required=7`; `IV04_IV05_BUNDLE_AUTHORING_CHECK_OK passes=2`.

## Completed developer check

Completion was observed at 2026-09-03 06:31:21 UTC, 23 minutes 37 seconds after the recorded source-authoring start, before the 08:37:44 deadline. Exactly seven individual Lean/Lake commands ran: five target/build commands and the final combined build plus audit. Invocations 2 and 4 failed with the preserved local elaboration diagnostics; all other commands exited 0. There was no canonical qualification, outer gate, hidden helper module, source-budget reset, second Lake user, or retry of an operational run.

Final source bytes (unchanged during invocations 6 and 7):

- IV04 `SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood.lean`: SHA-256 `46b0a0f34d2bf5b548bbdc8d5a1515e557fc7cc28d10bd75b6c4a0ad863f1ec5`, 21,351 bytes, 395 LF.
- IV05 `SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility.lean`: SHA-256 `32d9f0df753068aff8a1e51bf4fbd4f29c03a76eb9b64614daf891dcdd865252`, 17,075 bytes, 308 LF.
- Frozen checker: SHA-256 `ffcc6427ab51277408ab623dd23f07559d2e904759ee2733cd879f58f802d614`.
- Frozen all-owned-constant audit: SHA-256 `1770a3b5dea8c9594b145efa6fa852b45c38513bac58311c35b76ab942d83957`.

IV04 proves actual-field replay closure, canonical initial sharp goodness, genuine-neighbor/self closure, deterministic finite-addressed-path closure, and reachable outside-core preservation. Its B2/r3/V4-or-V5 control proves two positive-rate accepted updates (addresses 0/reverse then 3/forward), intermediate count 1 with active nonalignment, count 2 terminal, and intermediate site7 exact-history/core preservation. B0/B1 boundaries and the unsupported zero-rate uniform-quarter replacement are explicit.

IV05 defines the actual stopped all-phase-proposal joint-update pushforward and proves its addressed sum binding. Count/core generator compatibility uses B<r<inner<=outer, actual-field adaptedness and active nonalignment, equal counts, and equal full halos. The finite-address-path corollary discharges only sharp goodness, retaining count/halo matching. Controls prove equality and strict positivity of the FULL B1/r2/V3-V4 count-observable sum, exact phase-only specialization, B0 stopping despite task selection, and positive individual ambient B=r site3 / aligned-outside site7 count terms with unchanged cores.

These are source-authoring results, not canonical Candidate, Review, Decision, source adoption, or completed qualification. The module-owned axiom inventory includes generated auxiliary declarations; it is an ordinary trusted compiled-environment audit, not hermetic cache reconstruction. Count remains global bookkeeping. No stochastic path-probability/support theorem, cross-volume coupling, normalized kernel, full-history/field transport, semigroup/path law, local clocks/Harris construction, nonexplosion, infinite-volume existence/convergence, original Phase50/51 closure, or empirical/runtime/device/capability/integration/architecture/rung credit is claimed. Root's builder session remains open; this source author does not perform its handoff.

Raw diagnostic logs intentionally retain Lean's emitted trailing whitespace and warning formatting, so an all-path staged whitespace check reports those log lines. The two Lean sources and this ledger pass the scoped whitespace check. No diagnostic bytes were normalized or discarded.
