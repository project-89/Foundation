# Phase47 finite marked jump censor — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260901T144528Z-fresh-lm-core-software-referee-20defef0`

Method: fresh hostile static review in an isolated clean successor worktree rooted exactly at the producer's final Candidate-lineage handoff. I authenticated Git topology, canonical v2 objects, source bytes, theorem statements and proofs, committed and external receipt bindings, preserved streams, session custody, and the registered claim ceiling. I read the complete source but did not mutate it or the Candidate. I did not invoke Lean or Lake, rerun the registered qualification command, publish a Decision, update `main`, or render generated views.

## Exact target, independence, and initial stage

- Work: `lmw2-7d8b61526e3808976ada124f227061c3`.
- Display: `LMFORMAL_PHASE47_FINITE_MARKED_JUMP_CENSOR_001`.
- WorkSpec: `58d7284e23dccdf1537f12a6353ace82c44dbc165a0fc22f94ee2d074b0498a6`; its canonical object digest recomputes exactly.
- Candidate: `bd3866499dea244c2a060a10f1d9c321113a6bd8e4a60b110b9105cd777688d1`; its canonical object digest recomputes exactly.
- Review base commit/tree: `9a428ae993048ba3d6260be29939e7301bc7d4f4` / `7182c5bd9d2d023073439ea825350a16edea83f6`.
- Review branch: `codex/phase47-finite-marked-censor-v2-software-review-20260901`.
- Author actor/session: `codex-retention-sensitivity-v12-author` / `20260901T141729Z-codex-retention-sensitivity-v12-author-e027fa28`.
- Producer actor/session: `codex-retention-builder-v1-4` / `20260901T143407Z-codex-retention-builder-v1-4-1e451038`.
- Producer context: `0f2d8494cefdf3862cfd9ea4a6a443b31845a00de2f55aa0a1dea7ff7bed19dd`.

The reviewer actor and session are distinct from both author and producer. The fresh `LM-CORE-RIG` WRITE session has base `9a428ae993048ba3d6260be29939e7301bc7d4f4` and leases only this report path. Before publication, `researchctl review-budget --kind software --check` reported `allowed: true`, `used: 0`, `remaining: 2`, and no prior verdicts.

The initial `foundationctl lm-work-object-check` passed with stage `candidate_submitted`, next role `software_reviewer`, next action `review_software`, sole blocker `missing_review:software`, exact Candidate launch context, `Decision: null`, immutable RunReceipt list `[]`, merge state `clean`, object count six, and projection SHA-256 `5894dd2c413ca98b6b02249c618a3b135ef3607f2ca218d6cea6575fc6430374`.

## Hostile attack 1 — work-object or successor substitution

The review pins the exact Work, generation-zero WorkSpec, and Candidate above. The review worktree was created as a fresh successor from the clean final producer tip, not from the Candidate source commit or an alternate closure. Before report creation, its porcelain output was empty, its HEAD/tree were exactly the registered close tip/tree, and its reviewer session was active with the narrow report-only lease.

No source, focused receipt, Candidate object, or predecessor object was written during review. No Lean or Lake process was invoked. A substituted Work, WorkSpec, Candidate, base, reviewer identity, or write scope therefore fails an exact identity or custody check.

Outcome: resisted.

## Hostile attack 2 — lineage topology or Git-state substitution

The authenticated producer topology is linear and sole-parent:

1. Authority `4211c3faff3ee26e0df09ea19213eaee9755d234` / tree `b419a9187961e9a0880f5e54583c9c73a5ffb845`.
2. Candidate source commit `ad941c2388169e58463ed792e2858bfebc0b61e8` / tree `3d91f9165fbff905465f1a90d71eeb9780f25e05` has sole parent authority and adds exactly the source and compact focused receipt.
3. Candidate publication commit `ba8356607e3ca087608f3ebcfb822e3b91d69b4e` / tree `55ff2ae23aae221c73019a6f47005751dd686026` has sole parent the source commit and adds exactly the canonical Candidate JSON.
4. Producer close commit `9a428ae993048ba3d6260be29939e7301bc7d4f4` / tree `7182c5bd9d2d023073439ea825350a16edea83f6` has sole parent the publication commit and adds exactly `program/events/20260901T143535Z-LM-CORE-RIG-handoff-6704271a6f5d.json`.

The repository is not shallow, `refs/replace` is empty, none of the three reviewed producer commits is a merge, and the review base was clean. An extra path, merge parent, dirty byte, alternate object, replacement object, or shallow-history concealment breaks this anatomy.

Outcome: resisted.

## Hostile attack 3 — donor, source, or declaration substitution

The frozen donor `63c656663001407f319b1fb1b9195e8a181e76d5` has sole parent `58d0e0304832d9b77268f789915555b9987de2b7`, tree `724d83455ac15a775f96dbb297afa1347b8e7bee`, and adds exactly `Foundation/Rung0_Substrate/FiniteMarkedJumpCensor.lean`. Its binary delta from that parent has SHA-256 `6309f43385ce2c1515f0f943ac717be1edaa0d2f29a03760a90e4eeb909d7e73`.

The Candidate source is mode `100644`, Git blob `3c967ea7e18b2ca7611f9aa0b3f187cf8e2ec6c7`, SHA-256 `3fe58454c589a51247dd938dfa016b5610827495d479f480b1739b6c5a83b8ee`, 55,482 bytes, and exactly 1,208 newline-terminated lines. These identities equal the donor blob exactly. The imports are exactly, in order:

1. `Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock`
2. `Mathlib.MeasureTheory.Integral.Lebesgue.Add`
3. `Mathlib.Probability.Process.HittingTime`

The exact WorkSpec-registered sequence of 80 public declarations was reproduced with no duplicate or extra declaration:

```text
TransitionMark rawTransitionPMF rawTransitionPMF_apply
rawTransitionPMF_map_fst rawTransitionPMF_map_snd markedRowMass markedFlow
markedFlow_eq_sum markedRowMass_eq_zero_of_no_marked_next
markedFlow_eq_zero_of_no_marked_next markedRowMass_add_complement
markedFlow_add_complement markedRowMass_eq_zero_of_marked_atom_zero
markedFlow_eq_zero_of_marked_atom_zero rawTransition RawMarked
markedIndicator markedNatIndicator markedPrefixCount unmarkedPrefixCount
markedPrefixOccupation markedPrefixCount_zero markedPrefixCount_succ
markedPrefixCount_mono markedPrefixCount_le markedPrefixOccupation_zero
markedPrefixOccupation_succ markedPrefixOccupation_eq_count
markedPrefixCount_add_complement measurable_rawTransition
measurableSet_rawMarked measurable_markedIndicator
measurable_markedNatIndicator measurable_markedPrefixCount
measurable_markedPrefixOccupation markedObservation markedObservationTarget
markedObservation_mem_target_iff measurable_markedObservation markedRawIndex
measurable_markedRawIndex markedRawIndex_le_iff markedRawIndex_eq_coe_iff
markedRawIndex_mono markedRawIndex_strict_of_lt_of_ne_top
skeletonMeasure_map_rawTransition skeletonMeasure_rawMarked_exact
skeleton_jumpRow_positive_ae skeleton_jumpRow_positive_all_ae
markedIndicator_lintegral markedPrefixOccupation_lintegral markedOccupation
expectedMarkedOccupation measurable_markedOccupation markedOccupation_lintegral
stoppedMismatch stoppedMismatch_markedRowMass_zero
stoppedMismatch_markedFlow_zero skeleton_stopped_step_eq_ae
skeleton_stopped_step_eq_all_ae stopped_freezes_of_step_eq
skeleton_stopped_freezes_ae firstStoppedIndex measurable_firstStoppedIndex
measurable_firstStoppedIndex_toENNReal lt_firstStoppedIndex_implies_active
lt_firstStoppedIndex_iff_active_of_freezes lt_firstStoppedIndex_iff_active_ae
firstStoppedIndicator measurable_firstStoppedIndicator
enat_toENNReal_eq_tsum_lt firstStoppedIndex_toENNReal_eq_tsum
firstStoppedIndex_lintegral_eq_tailSum expectedActiveOccupation
firstStoppedIndex_lintegral_eq_expectedActiveOccupation markedFlow_lower
markedFlow_upper expectedMarkedOccupation_bounds
markedOccupation_lintegral_bounds_firstStopped finiteMarkedJumpCensorScope
```

Whole-word `sorry`, `admit`, `axiom`, `unsafe`, and `opaque` are absent. Unicode `∑'` occurs exactly ten times and the literal word `tsum` exactly three times. `NodeMeta` occurs once only inside the terminal negative scope string; there is no `NodeMeta` declaration, import, value, or integration.

Outcome: resisted.

## Hostile attack 4 — semantic or claim-ceiling inflation

The complete source was reviewed against every requested seam.

- `rawTransition n path` is exactly `(path n, path (n + 1))`. `rawTransitionPMF` retains both states, its first projection is the supplied source distribution, its second projection is `distribution.bind row`, and `skeletonMeasure_map_rawTransition` uses the actual source marginal `iteratePMF system.jumpRow initial n`, not `n + 1` or a projected state.
- `markedRowMass_add_complement` and `markedFlow_add_complement` partition the actual row and full-edge joint law. The zero-mass lemmas require either no marked successor or zero mass at every marked atom; they do not infer support that was not supplied.
- `markedPrefixCount mark h` counts exactly raw indices below `h`; `markedPrefixOccupation` sums over `Finset.range h`. The zero-based search theorem is exactly `markedRawIndex ... ≤ horizon ↔ rank < markedPrefixCount ... (horizon + 1)`, and its finite-value theorem is exactly equality to `n` iff the prefix count at `n` is `rank` and edge `n` is marked. There is no off-by-one drift.
- `markedRawIndex_mono` is non-strict globally. Strict ordering is exposed only by `markedRawIndex_strict_of_lt_of_ne_top`, conditional on the later rank being finite, because exhausted ranks all equal top.
- The marked observation at `n` reads `path (n + 1)`. The source explicitly labels the rank search anticipative and proves only ambient measurability through a constant filtration; it does not assert a natural-filtration stopping-time theorem.
- The adjacent-edge law is derived from the exact `skeleton_prefix_next_factorization`, `prefixJumpKernel_apply`, and the coordinate marginal. It retains the source/destination pair and the source-selected direct jump row.
- Finite occupation uses the exact finite sum. Infinite occupation uses literal nonnegative `tsum`, `Measurable.tsum`, and `lintegral_tsum`; both sides of the Tonelli identity may equal infinity.
- Stopped-row persistence is established first as zero mismatch flow, then as fixed-index almost-sure step equality, then simultaneously almost surely, and finally as pathwise freezing under that simultaneous premise. The pointwise implication before the first stopped index is one-way. Its converse appears only under an explicit freeze hypothesis, and the skeleton-wide equivalence is only almost sure.
- `enat_toENNReal_eq_tsum_lt` handles the top case with an infinite constant-one sum and the finite case by an exact range. The first-stop integral equals the all-time active-coordinate mass sum in `ENNReal`; no finiteness is assumed.
- The final inequalities are exactly `lower * expectedActiveOccupation ≤ expectedMarkedOccupation ≤ upper * expectedActiveOccupation`. They require zero marked mass on stopped rows and statewise active lower/upper bounds. They use monotonicity and sum distribution only—no division, cancellation, positivity, finiteness, or extraction of constants.

The module does not define a projected or censored kernel or homogeneous marked chain. It proves no iid, geometric, or renewal gap law; no strong Markov property; no continuous-time theorem; no finite/positive expectation; no asymptotic or Theta bound; no selected-star/controller result; no cross-volume or infinite-volume result; and no umbrella, registry, runtime, device, capability, safety, empirical, scientific, integration, or higher-rung result.

Outcome: resisted.

## Hostile attack 5 — command, actor, or environment substitution

The WorkSpec, compact focused receipt, and external operational receipt carry byte-for-byte equal argv arrays and cwd `.` for command `QUALIFY_PHASE47_FINITE_MARKED_JUMP_CENSOR_EXACT_V1`. The Foundation stable-JSON SHA-256 of the argv is `653beac5588e19ca7eb1df35e0acd296bbf3c451764773acfa0f50f3f2c84031`.

Both receipts bind authority `4211c3faff3ee26e0df09ea19213eaee9755d234` / `b419a9187961e9a0880f5e54583c9c73a5ffb845`. Registered, expected, compact-actual, and external-actual environment SHA-256 are all exactly `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.

The author differs from the producer. Candidate, compact receipt, producer session, external receipt, and close event consistently bind producer actor `codex-retention-builder-v1-4`, session `20260901T143407Z-codex-retention-builder-v1-4-1e451038`, and context `0f2d8494cefdf3862cfd9ea4a6a443b31845a00de2f55aa0a1dea7ff7bed19dd` where context is represented.

Outcome: resisted.

## Hostile attack 6 — execution receipt or stream laundering

The external operational receipt's canonical self-digest is `1808e279b0df00a9e7c9531f398bfcc50b20793bbf06f315af0603293e5f0b52`; recomputation excludes only `receipt_sha256`. Its raw JSON file is 14,788 bytes with SHA-256 `743962eeac0625300d3a600166d63ca472ade25c9084be07c71279b1eed4d174`, correctly distinct from the canonical self-digest.

The preserved stdout is exactly 1,825 bytes with SHA-256 `bc579b09ec8bf6980c56d09434d7627dc27d00163a65c76b013b44e5ea749adb`. Stderr is empty with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Neither stream is truncated. The receipt reports command/outcome `passed`, exit zero, no signal, no lifecycle error, clean Git status, verified copy-on-write cache, and successful cleanup handoff.

The inner elapsed time is `76.359099 < 300` seconds. The operational wrapper duration is `148.649212 < 600` seconds. Parsed stdout binds the exact donor commit/parent/tree/delta, exact source blob/SHA/bytes/lines, dependency Work/WorkSpec/Candidate/Review/Decision, allowlist exactly `Classical.choice`, `Quot.sound`, and `propext`, exactly 80 public-declaration audits, empty build stderr, empty axiom-audit stderr, and `false` for every registered scope fence. Build stdout SHA-256 is `5fe0262575dcd559f6578a2905ee67c244d3b13008b33db665c3add6221beca6`; axiom stdout SHA-256 is `3ea8764ccfde9f53deb1bd26ae0470b85c6596a78ca0f773d0080016b2b792c4`.

The committed compact focused receipt is mode `100644`, Git blob `a8f62b5181b90146de9fe9ac5156e21076496fcd`, 11,812 bytes, and SHA-256 `9c499c4e7fe03166d2b846dec5bae3e30c66fb77e01382504b8f30ac638f91bc`. It agrees with the Candidate receipt row and external receipt on command, environment, authority, result, producer, and stream identities.

Outcome: resisted.

## Hostile attack 7 — Candidate scope or object substitution

The canonical Candidate changes exactly, and inventories exactly:

1. the added source, mode `100644`, blob `3c967ea7e18b2ca7611f9aa0b3f187cf8e2ec6c7`, 55,482 bytes, SHA-256 `3fe58454c589a51247dd938dfa016b5610827495d479f480b1739b6c5a83b8ee`; and
2. the added compact receipt, mode `100644`, blob `a8f62b5181b90146de9fe9ac5156e21076496fcd`, 11,812 bytes, SHA-256 `9c499c4e7fe03166d2b846dec5bae3e30c66fb77e01382504b8f30ac638f91bc`.

Its clean-main seal exactly binds authority as both main and Candidate parent, `is_clean: true`, porcelain byte count zero, and empty-byte SHA-256. Its prepublication and Candidate coordinates are exactly `ad941c2388169e58463ed792e2858bfebc0b61e8` / `3d91f9165fbff905465f1a90d71eeb9780f25e05`. Its sole predecessor is the exact WorkSpec. WorkSpec and Candidate are generation zero, the gate is engineering, the execution and stdout are creditless, and no RunReceipt is required or present.

Outcome: resisted.

## Hostile attack 8 — session, handoff, or close-tip substitution

The producer WRITE session is complete, based at authority, and its write scope is exactly the source, this Work's receipt root, and this Work's Candidate root. Its actor/session match the Candidate, compact receipt, and external receipt.

The producer handoff event's canonical content SHA-256 is `6704271a6f5d4d66c6a4ed12b166a1374783c8f0de2c8c1e3cbd64e38e554e25`, recomputed under the repository rule that excludes `id` and `content_sha256`. It binds Candidate publication commit `ba8356607e3ca087608f3ebcfb822e3b91d69b4e`, the same producer actor/session, role `builder`, status `complete`, passed-run summary, exact validation command, and `dirty_paths: []`.

The external final receipt binds the committed handoff event and records `source_commit_after` / `source_tree_after` as close tip `9a428ae993048ba3d6260be29939e7301bc7d4f4` / `7182c5bd9d2d023073439ea825350a16edea83f6`, while its Candidate seal separately and correctly binds source commit `ad941c2388169e58463ed792e2858bfebc0b61e8` and publication commit `ba8356607e3ca087608f3ebcfb822e3b91d69b4e`.

Outcome: resisted.

## Hostile attack 9 — review-stage or verdict laundering

The initial object check passed at `candidate_submitted` with exactly one missing software Review and no Decision or immutable RunReceipt. The predecessor dependency is independently canonical and COMPLETE: Work `lmw2-9053d54e3b9a110062ea30811e95b944`, WorkSpec `8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b`, Candidate `2fae2369c528377fb84643f95886b3455998c271d96c6d0e93975b322f3086e2`, Review `e9e28aa8e3af08b6d78cf7a0d806f9b1747d0bfb6d10c53d5a5fa235df0db38c`, Decision `1788a709477a5cf953d6f35ef0161a78942b6088d4520c239794df27948bcb17`, and integration commit/tree `e1d12b87fb2cfcffa2d05129935c70c724dd1de9` / `0a3f4e22d57ac34e085f3bf84f2e628284484a3b`.

Every prior attack resisted while the Candidate remained exact and the worktree remained clean. Therefore the exact punches are `[]`. Any failed identity, semantic seam, custody binding, ceiling fence, or final governance check would instead require a nonempty exact punch list and would forbid PASS.

Outcome: resisted.

## Punches and claim ceiling

Punches: none.

This PASS is limited to the exact creditless Rung-0 source qualification in the WorkSpec: the frozen generic full-state source provides raw-edge PMF and marked-flow bookkeeping, fail-closed zero-based anticipative marked-rank indices, exact finite and all-time nonnegative occupation identities, almost-sure direct-row support and stopped-state persistence, the exact first-stop active-occupation layer cake, and conditional `ENNReal` marked-mass comparisons that may remain infinite.

This Review does not grant a projected/censored kernel, a new homogeneous chain, a natural-filtration stopping theorem, iid/geometric/renewal gaps, finite or positive expectations or constants, strong Markov, continuous time, asymptotics, Theta bounds, selected-star or controller behavior, cross-volume projectivity, infinite volume, NodeMeta, umbrella/registry integration, runtime/device capability, empirical/scientific evidence, Living Mind capability, safety, integration, or architecture-rung credit.

## Verdict

`PASS` — all nine exact hostile attacks are resisted with punches `[]`. A distinct `decision_maker` may next adjudicate only Candidate `bd3866499dea244c2a060a10f1d9c321113a6bd8e4a60b110b9105cd777688d1` at this frozen creditless claim ceiling.
