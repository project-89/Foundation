# Nursery Multiwell Append Recall V2 — Negative Result Decision

Disposition: **COMPLETE**, granting only the exact Rung-0 credit-false negative/control localization.

## Sealed causal chain

- Work: `lmw2-0f845171e9ed11b4153ac7a9d373ae79`
- WorkSpec: `6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c`
- Candidate: `84ddb8cee639a3aff097ad06e5044cdabae08e00f4c0499a6d80b88b9b63eeeb`
- Contract Review: `bcbd4bfb76018e0e0b8c1b722d432085834eb9211e48c3cef3f37d9432cd7630`, PASS
- Prereg Review: `a3abcf619968dd6ab04a0a66351828d6dcb514cbb08ae96f4e1dbdc8c61db17c`, PASS
- Software Review: `2729ddda4573fcf3da303b38497809aba154c3028d52bec5f3ecb15e0ffed437`, PASS
- RunReceipt: `8c9af60676ee9279b07e2f145a9410ca39d4b5ba13ca60826ccc1908b5ed7a91`
- Result Review: `f31666f6bf38e0800bffaf1ba19a022931a807a2dba3a27d6551d372d5cd0ef2`, PASS with no punches
- Closed reviewed tip/tree: `1e8ee407a65a5f406380d318403fee6750e390bf` / `053ce5922e7d5ec7ef58f285a8e2c5685d2d77b9`

All required reviewers and the executor are distinct where the WorkSpec requires separation. The governed execution exited zero without signal or timeout. The Work projection is `decision_pending`, clean, and blocker-free with exactly the named RunReceipt.

## Exact accepted result

The preregistered terminal is `MULTIWELL_OVERWRITE_CONTROL_FAILED`, a valid credit-false negative result rather than a successful append/recall result.

For frozen seeds `2026082801`, `2026082802`, `2026082803`, and `2026082804`, the destructive overwrite carrier recovers new address 5 with direct, cue, and withdrawal fidelity `1.0`, but residual old-mode direct fidelity is respectively `0.328125`, `0.34375`, `0.265625`, and `0.265625`. Every value exceeds the frozen `0.25` ceiling. Thus overwrite fails in all four units. The scramble control passes its preregistered negative direction in all four units; the joint-failure predicate is always false, so OVERWRITE has terminal priority.

The primary shared carrier has exact direct return, transverse margin, specificity, and nonerasure diagnostics, including zero old direct/cue/withdrawal fidelity drop through append. Yet final cue fidelity and withdrawal fidelity are both `0.0` for all five addresses in all four seeds. Target-specific controls can enter and recover the new address. This localizes the observed failure to cue-entry/selection/addressability in the shared multiwell product carrier, rather than establishing autonomous recall or storage capacity. Direct return, curvature, specificity, and nonerasure remain diagnostic only under hard-control precedence.

## Corpus binding

The governed result root contains exactly four files and 380,934 bytes. Their committed SHA-256 values are:

- `result.json`: `5971d248384456ece96c46ed50ef571d00aba6effef8edc9ce5a12c2366c6e2e`
- `EXPERIMENT_JOURNAL.md`: `1518bb99bb1328cd67e18c5b278523c71126053701f627a2222c7ecde5ba3274`
- `output-manifest.json`: `cf759eb7a7912185d4eb3b3525968376a41e8290f2f9354affca1e7ae5589d27`
- `COMPLETE.json`: `a3b1fbbd9be01082ef4d59d33e451442258be57eb654a9b5841c081c10d519a2`

The publisher manifest is 9,755 bytes with SHA-256 `1b67bcab11d687ec002d2461161a4074ad49a470252fe6b3bbb254f39f846e4e`. The completion seal binds the exact result, manifest, terminal, and `credit=false`. Static inspection reproduced these byte hashes and the four-file census.

## Denials and stopping rule

This Decision grants no positive recall, append retention, source-cued memory, multiwell storage, capacity, learned write law, generic NPD, growth, biological memory, Nursery, Living Mind, architecture, safety, or capability credit. It creates no correction or supersession edge.

No checker, tests, dynamics, scientific RNG, seed access or reuse, fence, recovery, or execution was performed during adjudication. The immutable evidence already satisfies the bounded P0 and claim-validity exit rule. Remaining improvements do not expand this Decision. Settlement may only fast-forward canonical `main` from the exact closed Review tip; stop afterward.
