# Phase51 publisher fixture repair — independent source review

2026-09-04 UTC. Referee: `fresh-phase51-final-integration-referee`.

## Verdict

**PASS for the bounded test-precondition repair at the exact candidate below. This is not a fused-gate PASS, storage clearance, cutover authorization or scientific result.**

The mandatory instruction was **“a review that finds nothing is a FAILED review.”** The review identified the original wrong-stage fixture failure, exercised a hostile early-storage refusal, verified that the repaired test rejects it before tampering, and confirmed the production protections remain unchanged. No fatal source defect survived this bounded review. No source correction or corrected recheck was needed.

Both prior release transactions remain **RED**. Their failures and unrun stages cannot be relabelled by this report.

## Exact binding and independence

| Binding | Value |
|---|---|
| Packet | `OPS-PHASE51-FINAL-INTEGRATION` |
| Reviewed commit | `a89dd0e87311cee398eeabf090a39bb7c4012f7b` |
| Reviewed tree | `af4007bcc5867131090bb2eafbafb9ad031546f3` |
| Repair comparison base | `6449a2236bd47be4baca84c34d12815c31a8c319` |
| Expected unchanged main | `12548631868946006267cf80f4605cb5f1dc00e8` |
| Foundation subtree | `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6` |

The reviewer did not design or implement this repair. Review was read-only with respect to Foundation: no repository edits, commits, native session mutations, cleanup, full gate, Lean/Lake/compiler invocation, scientific execution or cutover occurred. Focused tests used their normal disposable synthetic fixtures and process-local mocks.

The reviewer completely read AGENT.md, LIVING_MIND.md, program/README.md, docs/REVIEW_GATE_PROTOCOL.md and the dated handoff judgment. The packet, owner record, substantive diff, relevant publisher and fixture code, authenticated runtime wrappers, preceding fixture-repair report, native handoffs, readiness receipt and failed release records were inspected. Candidate identity and clean porcelain status were verified before and after review. Native session inspection returned no active sessions.

## Findings and attacks

### F1 — The original failure was an invalid recovery-stage precondition, not a reason to weaken publication

The preserved v2 log contains four publisher errors and seven direct assertion failures caused by:

```text
insufficient free disk for content-addressed corpus promotion
```

Its remaining inner failure is `test_recovery_refuses_tampered_evidence`. That test originally accepted any `PublicationError` during setup. The unchanged publisher assembles the manifest before checking storage, but commits evidence and writes the evidence journal only after the storage check succeeds.

Consequently, an early disk refusal could satisfy the old broad assertion while leaving a manifest without a committed-evidence journal. After the test modified that manifest, recovery correctly rejected unequal content-addressed bytes. It had not reached the journaled-recovery branch whose `mutable or partial` error the test expected.

The preserved traceback corroborates this distinction: the final failure comes from manifest publication at `_commit_evidence`, not from the journaled dirty-worktree check. This is not evidence of an independent production publisher defect.

### F2 — The new preconditions reject the wrong setup stage without weakening the final rejection

The only executable source change is in that test:

- Require the exact injected receipt-commit crash.
- Require exactly one commit after the execution source commit.
- Require `10-evidence-committed.json`.
- Require absence of `20-receipt-committed.json`.
- Require a clean execution worktree before tampering.

The final `mutable or partial` assertion, manifest mutation and final one-commit assertion remain unchanged. There is no skip, expected-failure decoration, broadened final regex, swallowed failure or altered production storage allowance.

The reviewer exercised the actual repaired test with `shutil.disk_usage` process-locally returning zero free bytes. It failed at the new exact-crash precondition with the expected mismatch between the injected crash and the actual storage refusal. The control additionally verified:

```text
HEAD still equals the execution source commit.
No 10-evidence journal exists.
No 20-receipt journal exists.
The assembled manifest exists but has not been tampered with.
```

Observed control output:

```text
HOSTILE EARLY DISK REFUSAL: rejected at exact-crash precondition
CONTROL PASS: no evidence commit/journal; tampering not reached; production disk guard retained
```

This hostile control makes the new assertion non-vacuous. It changes only the test process’s simulated environment; no repository or production code was modified.

**Coverage limit:** this repair improves setup validity and diagnostic precision. It does not supply missing disk capacity or make the full release suite independent of host storage.

### F3 — Production protections and authority boundaries are unchanged

The production requirement remains:

```text
D + max(2 * 1024**3, D // 5)
```

where D includes the durable corpus, lease claim, stream snapshots, runtime receipt and manifest. The minimum free space across execution-worktree and common-Git storage must meet that requirement.

The substantive repair delta contains no changes to production publisher code, authenticated runtime wrappers, `foundationctl`, CI, Tools, Foundation sources, compiled registry, architecture, claims, hypotheses, Living Mind work objects, the historical projection repair or IL-01 preparation.

The packet remains `proposed`. Its amendment adds only the publisher test and reserved new report to write scope, and updates the disclosed next action. Existing owner-record scope already covers the new owner document. Roles, claims, lifecycle history and success criteria are unchanged. No new Lean source aperture is granted.

Both held tips remain ancestors:

```text
343e3e6a51dde20a93ea32148e9befd4999a4c35
aae2f0ee144a77e8d118d462e12c425adee97a18
```

The reviewed candidate contains neither the prospective `SquareChainLearningLiveness.lean` owner nor the separate IL-01 instrument directory. The inherited IL-01 preparation remains expressly non-executing and unproved. This review does not review, adopt or authorize the separately prepared off-main instrument.

### F4 — The large generated diff is administrative and fully accounted for

Recursive JSON comparison against the repair base found:

- Formal declaration map: 723 source-commit substitutions and one source-tree substitution; no other leaf changes.
- Living Mind inventory: 1,379 corresponding commit substitutions, one tree substitution, and the publisher test’s changed byte count, Git blob and SHA-256.
- Program graph: event count `1835 → 1837`.
- Program status: the same event-count update and the packet’s disclosed next action.

The new source anchor is the terminal owner handoff commit:

```text
2f2809fad74888ebb2c57a7a04733602aeda07c1
```

with tree:

```text
63ec4aa6ae4fa47165d2f88941db589d755f0950
```

The final owner seal changes exactly four generated files.

Both added events are native handoffs, not promotions. Their canonical content digests recompute exactly, and their recorded commits are ancestors:

```text
ff9423bc37d50882105b9bf8babde41c9c3ba988e71447af49dc3924e1c618a1
59c62a769106997a35f6e5c732db4ec69c191af3411daa7fe85a4ed9ebb6e3dc
```

### F5 — Failed-release custody survives; present storage remains a release blocker

For both v1 and v2, the reviewer verified the attestation, review fuse, matching candidate fuse, preflight log and positive-suite log. Recorded byte counts and SHA-256 values match the actual files.

Both attestations remain red and cutover-ineligible, with invocation counts:

```text
positive: 1, exit 1
negative: 0, unrun
rung-negative: 0, unrun
```

Positive log SHA-256 values:

```text
v1 112a27e56e2977d4d623a9c7c35ca3c46315e748b6a470db2f555dd46439fde9
v2 215511143f11961f73f1c49a9f25108b301ce07548cd556a2d271adda676da79
```

The v2 log reports Foundation’s 219 tests with one skip and no failure, followed by Living Mind’s 715 tests with one failing wrapper. That wrapper reports 38 publisher tests with eight failures and four errors. The new focused pass does not retrospectively replace any of those results.

The owner’s cache-removal record is historical, not a promise of permanent absence. During this review, the Jest cache path existed again with inode `607559988`. No cleanup was performed by the reviewer.

Observed available storage fell from approximately 2.57 GiB to 2.49 GiB during review; the latter sample was **2,610,724 KiB**. This is a thin, fluctuating reserve above the publisher’s fixed margin even before other release demands. **Do not consume a new full-gate fuse on the strength of this source PASS. Meaningful storage headroom must first be restored and checked.** No exact safe transaction-wide threshold was established by this review.

## Actual focused verification

The unchanged authenticated command was run once:

```text
./experiments/lm_core/run_exact_python.sh ci/run_exact_publisher_unittest.py

Ran 38 tests in 23.255s
OK
```

The wrapper authenticated isolated CPython 3.12.11 and NumPy 2.2.6; the runner also checks executable identity and isolation flags.

One additional bounded hostile early-disk-refusal control passed as described above. No full suite, readiness rerun or fused review was invoked by this reviewer.

`git diff --check` passed. Final HEAD/tree remained exactly the reviewed pair, and porcelain status remained empty. Canonical main was independently observed clean at the expected unchanged commit.

## Owner readiness authentication

The green receipt for the exact reviewed candidate and reserved report path has SHA-256:

```text
2ee6de55162ec45f61a7409ece0e1684aa16385df12fa774dfad9f020bc1ddb4
```

All seven recorded checks exited zero. The reviewer independently verified every log’s byte count and hash, plus the bound controller and runtime executable hashes:

1. Strict program validation.
2. Program-view currentness.
3. Formal-map currentness.
4. Research hypotheses.
5. Research backlog.
6. Living Mind status.
7. Research-intake tests.

The receipt records 31 claims, 21 packets, 1,837 events, 18 organs and 537 Lean nodes. Readiness is compatibility evidence, not full release certification or storage reservation.

## Principal reviewed byte hashes

| File | SHA-256 |
|---|---|
| Publisher test | `ef87b534da4f789cc21a83366ec8bfd7a71f02cf857bbfffb9c97f8a4bbe525b` |
| Production publisher | `5e952a5d34d9cb13819c8dd503808b88d565a80bb943e84f505cbea35994574c` |
| Owner repair record | `c25e44e6b7d12e7691a5cb1c65742bc8532e091a9216c86ae8d09fad04c5225c` |
| Integration packet | `eba726d429b233c95aa58f77a80b73ee63febefa883c909dcd51df2b79b56198` |
| `foundationctl` | `67bc0da24610ac7a498f7350c45a46c9529eedd653b2bfc66eb19511862c7233` |
| `ci/review_gate.py` | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| Original integration report | `b30bdc7fa5c94b5824b923b185164bcb99cedd1d7da0bc805c1342050581081c` |
| Previous fixture-repair report | `eb366a552fbe41376fece942a6b6606c0031567aa668f5a7982258905c8e1a09` |

## Bounded administrative descendant and release boundary

Publishing this exact finalized report at `docs/referee_transcripts/PHASE51_PUBLISHER_FIXTURE_REPAIR_2026-09-04.md` under the native referee lease, creating one terminal native referee handoff, and then producing a deterministic generated-only seal is acceptable administrative completion without another source-review cycle, provided exact diff/hash checks establish:

1. The only added substantive document is this exact report.
2. Reviewed test bytes, production code, owner record, packet, previous reports, previous events, scientific sources and IL-01 preparation remain unchanged.
3. The new event is a role-correct, ancestor-bound native referee handoff, not a lifecycle promotion.
4. All remaining changes are deterministic generated projections of that report/handoff, including necessary source-anchor and event-count updates, with no scientific status or credit change.
5. No extra event is added merely to describe the generated-only seal.

This report does not claim to have observed that future descendant. Its exact identity, clean state, allowed diff and preserved hashes must be checked. Fresh owner readiness must bind the final descendant; the `a89dd0e8` receipt cannot authenticate different report/handoff bytes.

After storage is responsibly resolved, only a fresh, properly bound single-use review transaction can determine release. Neither prior red transaction may be restarted or altered. Only an actual sealed green three-suite attestation can authorize the guarded main cutover.
