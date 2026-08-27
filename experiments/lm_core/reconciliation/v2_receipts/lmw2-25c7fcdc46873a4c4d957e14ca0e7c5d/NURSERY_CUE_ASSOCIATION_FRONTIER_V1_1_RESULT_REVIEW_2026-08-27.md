# NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1 — independent RESULT review

**Verdict: PASS (valid negative scientific result).** This verdict authenticates the frozen execution, corpus, preregistered evaluation, and honest terminal interpretation. It does **not** say that the learned cue-association hypothesis passed. The learned mechanism failed every tested prefix; only the direct and supplied-oracle controls succeeded.

## Authority and corpus custody

- Work: `lmw2-25c7fcdc46873a4c4d957e14ca0e7c5d`, generation 0 WorkSpec `f3d9c0f43bec62ddf83207656c680374e92b0a80cf3a8e31fb8062e0f82dea04`, Candidate `045e96410146831534fdb8b16b4bba72b5dc0660b82577525b2d7f4d6ab37e9d`.
- Independent executor: `foundation-ci`, session `20260827T042218Z-foundation-ci-aa21aabf`; execution ran from `2026-08-27T04:22:15.810310Z` through `2026-08-27T04:27:21.164054Z`, exited 0, and did not time out.
- Evidence commit/tree: `b042a2e50dc6f2b28987bd522ed5e9f840c3999b` / `37684f9ac0ce8b2a43a2afbdda32b9bc27001788`. RunReceipt commit/tree: `647e2a4b9bcff6809c5255eb773cf545446994a2` / `d2abdfa0947326eced7b39375c59e2cfc1e38783`. Post-receipt join commit/tree: `e929ac5a8ede35acc9afd11ef97c414e4d5960bd` / `067765ac6623fd66b7322bc6be0dc3443b095c49`; its first parent is the RunReceipt commit and its second parent is then-current main.
- RunReceipt `e85f2bb26c95cb5885a9c874c7adfcfb8c67aa482731e1fa82288dd8f25ec579` is exact Foundation stable JSON; recomputing its content-addressed identity after removing `object_sha256` yields the same digest.
- The recovered publication journal reaches immutable `30-sealed`: evidence and receipt identities above, publisher-manifest SHA-256 `057d92a638107b866a1be1ac1b64e9cbfd5fb86a4e2fc7baf68d1cc195c86873`, `credit: false`, and `result_review_required: true`. The earlier wrapper incident remains preserved rather than laundered.
- Preregistration is 9,945 bytes, SHA-256 `2fe6db97f03ad36a2cb298383eef6bdd09732fa950e92625738844ea69716e38`. The lease is 575 bytes, SHA-256 `c402a7faaf2a17dd8395f5ad11026b24d2347abc1ba05ff40edc09bba7d1dfcc`, and binds the exact WorkSpec, preregistration, experiment, protocol, and output directory.
- Result is 3,937,333 bytes, SHA-256 `7b71a40e48d3cade0025823f812c36ebe9f73b20f2a8b218dd13d2bbaf53f13d`. Its two-file output manifest is 652 bytes, SHA-256 `80a5c893dff1653bdd0b59a5b6d6dfec0767eff94e235e2e57386e74a2aa1b9c`; it covers that result plus the 523-byte journal (`f887325dc700c00af6102b002064b0552e9c0a588b02a192fc157346aaf89674`). `COMPLETE.json` is 338 bytes, SHA-256 `d00d1032df0e106133305eb1dd58924d444f0d52f6182fe580c580b5dfe98da1`, and binds the same result/manifest and terminal token. Operational receipt, stdout, and empty stderr also match every RunReceipt byte count and digest.
- The result carries exactly the four frozen seeds and commitments from the WorkSpec/preregistration, prefixes P2–P5, all eight preregistered arms, the unchanged mechanics, and four seed units. Every prefix reports the required target/distractor census. Carrier bytes remain invariant across P1–P5 while the completion-gated association state obtains distinct prefix receipts.

## Frozen gates and observed frontier

The decisive gates were frozen before execution: correct-cue and released-cue target fraction at least 0.75; median output error at most 0.25; learned advantage over paired no-cue and untrained controls at least 0.30; release fidelity drop at most 0.05; wrong-cue requested-target fidelity at most 0.25. Direct control required at least 15/16 successes, terminal median error at most 0.03, and terminal/initial error ratio at most 0.10. No seed pooling or later-prefix rescue was allowed.

| Prefix | Direct | Oracle entry | Oracle retention | Learned entry | Learned retention | Wrong-cue specificity |
|---|---:|---:|---:|---:|---:|---:|
| P2 | 4/4 | 4/4 | 4/4 | 0/4 | 0/4 | 4/4 |
| P3 | 4/4 | 4/4 | 4/4 | 0/4 | 0/4 | 4/4 |
| P4 | 4/4 | 4/4 | 4/4 | 0/4 | 0/4 | 0/4 |
| P5 | 4/4 | 4/4 | 4/4 | 0/4 | 0/4 | 4/4 |

The pattern is seed-stable and scientifically sharp:

- At P2, learned correct-cue entry and release have target fidelity 1.0 and very small errors, and beat the untrained arm by roughly 0.894–0.960. But paired no-cue trials are almost equally successful: the learned advantage is only about 0.018–0.052, far below 0.30. Thus the apparent P2 recall is not evidence that the cue caused target selection.
- At P3, nominal target fractions remain 1.0, but cue errors are about 0.969–1.194 and release errors about 1.239–1.270, all far above 0.25; learned-vs-no-cue also fails. Fraction alone cannot launder these distant trajectories into entry.
- At P4, learned fidelity/error and control advantages fail, and wrong-cue specificity fails in every seed (the same target positions fail across seeds). The prefix-level specificity sequence is therefore true, true, false, true: nonmonotone as well as unsupported.
- At P5, correct-cue/release fidelity and error collapse and both causal advantages fail. Untrained, half-strength, and dropout retention are false throughout; they provide no hidden positive frontier.

The preregistered terminal precedence checks wrong-cue specificity before frontier monotonicity and before the general learned-entry/retention failure. The exact terminal token, `CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED`, is therefore correct.

## Interpretation and next rung

This rig was not globally hobbled. Direct near-target perturbation and a supplied target-specific oracle both enter and retain the intended carrier mode at every P2–P5 in every seed. The carrier can express the attractors, and an externally correct association can address them. What failed is the activated completion-gated running-mean learner as a **causal, cue-specific address writer**. P2 is especially diagnostic: the learned arm looks excellent until the paired no-cue arm reveals that almost the same settling occurs without the cue. A plausible inference is target information or basin bias already present in the trial state; the result establishes the confound, not its unique cause.

The justified next experiment is therefore not a larger capacity or growth sweep. First run a small P2 causal-localization assay with target-blind/counterbalanced initial states and paired identical initial conditions across learned-cue, no-cue, shuffled-label, wrong-cue, untrained, and oracle arms. Freeze the learned association, then remove it and swap labels to demonstrate that target selection follows the learned cue mapping rather than the starting basin. Only after every seed clears the 0.30 no-cue and untrained advantages, error/fidelity gates, and wrong-cue specificity should P3 or richer NPD be reopened. If the running mean still aliases targets, the next mechanism change should be localized or target-separated plasticity, preregistered as a successor—not a reinterpretation of this run.

The claim ceiling remains intact: this is finite Rung-0 simulated evidence about one supplied-mode carrier and one association rule. It grants no learned-memory-write, capacity, generic NPD, topology-invariance, growth, Nursery, Living Mind, architecture, safety, or capability credit.
