# IL‑01 contract and instrument — corrected static recheck

**Verdict: PASS, bounded to prospective preparation.**

Reviewed clean candidate:

- HEAD: `5736b7af4c6a876242a6e3bdba363ed04bc9cede`
- Tree: `64753b16a155e1937f672d9bcd1a6a7aced5514f`
- Inherited Foundation tree: `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`
- Reviewer: `/root/il01_instrument_review`
- Completed: 2026‑09‑04 10:09:47 UTC

This consumes the **one corrected recheck** following my initial FATAL review of `fa91059584ec0da7f017c942751e434e4daaecbb`. The initial findings remain evidence; this report does not erase them. “A review that finds nothing is a FAILED review” governed both examinations.

## Preserved FATAL findings and verified corrections

**F1 — candidate namespace capture of the literal contract.**

The original snippet used open namespaces and unqualified physical identities. Candidate-owned declarations could capture those names without violating the original axiom audit.

The correction root-qualifies inherited identities, standard named types, owner definitions and required theorem references. It removes the namespace opens and replaces vulnerable field notation in the contract with explicitly named projections. The audit now rejects every owner-module declaration whose normalized name is not a strict descendant of `Foundation.Rung0.SquareChainLearningLiveness`.

The normalization uses `Lean.privateToUserName name.eraseMacroScopes`. I checked the installed Lean source: this matches the normalization used by `Lean.Environment` for declaration-prefix checking. Original declaration names remain subject to the transitive axiom audit. Private/generated helper names do not receive an unrestricted namespace exception.

**F1 is repaired on static inspection.** The six mathematical obligation groups, process, law, domain, quantifiers, forcing word, event definitions and controls were not weakened. This is not a compiled namespace-exploit test or proof of Lean elaboration.

**F2 — output failure could abandon a running compiler group.**

The original broad `OSError` handler misclassified post-spawn output failures as spawn failures, stopped the watchdog and could leave an unreaped compiler group alive.

The correction distinguishes `spawn_failed` from `io_failed`; kills the started group after output failure; reaps its parent before disabling the watchdog; and preserves a charged failure where storage permits. Failure to seal a receipt leaves an unfinished charged invocation which subsequent calls refuse to reuse.

Two added fake regressions exercise raw-log ENOSPC and forwarded-stdout BrokenPipe. Each checks the failed status, single invocation charge, parent reaping and absence of a delayed descendant sentinel.

**F2 is repaired.**

## Independent verification

I ran the corrected fake-only suite **once**:

```text
python3 -P -B -S experiments/lm_core/formalization/il01_learning_liveness/test_runner.py
Ran 26 tests in 8.344s
OK
IL01_RUNNER_FAKE_TESTS_OK tests=26
```

All 26 cases passed. This independently reproduced the builder’s reported pass. The earlier revision’s 24 passing cases did not detect F1 or F2 and must not be represented as having certified those boundaries.

The final checkout remained clean at the exact reviewed HEAD. The new Lean owner, real attempt directory, start anchor and runner lock remained absent.

## Exact seven-file inventory

Paths below are relative to `experiments/lm_core/formalization/il01_learning_liveness/`.

| File | SHA‑256 |
|---|---|
| `PREREG.md` | `c8585cb580bbefd7a050dffd7dd0129880f05e5e0df1c790120795f8262d3e31` |
| `authoring_manifest.json` | `eeeb47a944d263f29106deee21901ae743f8ec1b7fd09fbda600875d6e43514a` |
| `expected_contract.lean` | `4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e` |
| `run_focused.py` | `d64507834ec0689cc1cb4ed2cfac4ec2f98acae7d4636760ea5975f3209aca20` |
| `check.sh` | `2df0e653a5914c152a5ffaa64c7dab8fb96fcd85bb902791ed60c8b9379bcb6c` |
| `axiom_audit.lean` | `0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70` |
| `test_runner.py` | `3608328ecefaf6cd79a58912774ed29a1907d888c1f43ab63f2d2426ea8cb9e6` |

The one-attempt 7,200-second/72-invocation ceiling, original dual clocks, fixed commands, two-call final check, source snapshots, input-drift checks and allowed transitive axiom basis remain intact.

## First static review of preparation dependencies

I read `preparation_manifest.json` and `prepare_source_aperture.py` completely. I did **not** execute the helper.

Their reviewed hashes are:

- Manifest: `20680df6457f61797fb5858d46dc614c2af8ee7484c0081a9b8d8d98fe3b5a17`
- Helper, with `INVENTORY_FROZEN = False`: `5fea3e43dd9b92cb89f5c7c0c754378a2c609c31ae61025500742384408d3f04`

Static inspection found no blocking defect in the proposed narrow operation. The helper’s native branch, run-state, HOME/TMPDIR and worktree checks match the current executor implementation. It binds the seven-file inventory, inherited Foundation tree, controls and HEAD-bound support files; rejects linked/nonregular/changed inputs; requires no real owner or attempt artifacts; and runs the exact fake suite once with bounded output and time.

The packet operation preserves the existing 114-entry scope prefix and all other fields, appending only the sole owner. I independently recomputed the proposed postimage hash without writing it:

- Before: `cf0a0f12c8d34ff493b536136d2d7130a8854d98bd84033a21f8169037b0400e`
- After: `4784bcd3ec025c075a70978f40945ede2c5d29221b30aced53237c8bcd0e9c8b`

These checks are local custody guardrails, not a hostile-host sandbox or a native authorization grant.

## Permitted narrow administrative descendant

This PASS may cover a descendant containing only:

1. The exact helper-line change `INVENTORY_FROZEN = False` → `INVENTORY_FROZEN = True`.
2. This report, preserved substantively verbatim.
3. The corresponding native handoff event.
4. Deterministically regenerated views.

The flag-only helper must hash to:

`76859ad27dec2061959d1029451d7d10376d1c2692ec6eaec879cb1910b777cf`

The seven inventory hashes, preparation manifest, packet preimage and inherited sources must remain unchanged. Any substantive departure is outside this review. This clause permits preparation sealing, **not helper execution or proof launch**.

## Remaining boundaries

No residual blocker was found within this corrected static review. Nevertheless:

- Neither Lean instrument has been elaborated, and no IL‑01 theorem is proved.
- Group 5’s actual-ring/finite-evaluation provenance remains an explicit future source-review obligation; its literal finite-write consequence alone does not establish that provenance.
- Phase51’s actual guarded cutover, canonical preparation placement, native engineering Work/Candidate, independent Review, distinct credit-false Decision and accepted aperture adoption remain required.
- Separate formal authoring Work, exact builder custody, native resource preflight and immutable pre-edit begin remain required.
- No Lean/Lake call, real attempt, proof edit, aperture application, registration or repository write occurred during this review.
- This is not a native Candidate PASS, formal acceptance, hypothesis support, architecture integration, infinite-learning capability or rung credit.
