# Result Review — NURSERY_MULTIWELL_APPEND_RECALL_V2_SCIENTIFIC_001

Verdict: **PASS** for the integrity and exact negative scientific interpretation
of the sealed RunReceipt. This is not a PASS for the preregistered positive
mechanism endpoint.

Review kind: `result`

Work: `lmw2-0f845171e9ed11b4153ac7a9d373ae79`

WorkSpec: `6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c`

Candidate: `84ddb8cee639a3aff097ad06e5044cdabae08e00f4c0499a6d80b88b9b63eeeb`

RunReceipt: `8c9af60676ee9279b07e2f145a9410ca39d4b5ba13ca60826ccc1908b5ed7a91`

Reviewed RunReceipt commit/tree: `fe7be68b161b956bc21663eeb360c246d88c06f7` /
`cfca8d0d69bb1d8b653019c36ceadd8b72fce632`

## Terminal finding

The exact preregistered terminal is
`MULTIWELL_OVERWRITE_CONTROL_FAILED`. The terminal is valid, publishable,
credit-false negative evidence. It is not `INVALID_ASSAY`, and it must not be
relabelled as a successful five-mode append/recall result.

All four frozen units reproduce the same overwrite-control disposition:

| Seed | overwrite address-5 direct/cue/withdrawal | old pooled direct fidelity | frozen old-mode ceiling | overwrite control | scramble control |
|---:|---|---:|---:|---|---|
| `2026082801` | pass / pass / pass | `0.328125` | `<= 0.25` | fail | pass |
| `2026082802` | pass / pass / pass | `0.34375` | `<= 0.25` | fail | pass |
| `2026082803` | pass / pass / pass | `0.265625` | `<= 0.25` | fail | pass |
| `2026082804` | pass / pass / pass | `0.265625` | `<= 0.25` | fail | pass |

The overwrite carrier's new address 5 is recovered exactly in all 16 direct
replicates and all four cue and withdrawal comparisons for every seed. Its old
address cue fidelity is at most `0.1875`, and old withdrawal fidelity is zero.
The sole failing subgate is residual old-address **direct** classification,
which exceeds the frozen `0.25` ceiling in every seed. Therefore the result
does not establish that the destructive address-5-only contrast actually
erases the old direct-return signal under this assay.

The edge-label scramble behaves in the preregistered negative direction in all
four seeds: `scramble_full_stack_passed=false` and `scramble_passed=true`.
Although its pooled direct fidelity is `1.0`, it fails stationarity, transverse
margin, cue, and withdrawal, so it never passes the required full stack. The
joint-failure predicate is false in every seed. The terminal classifier must
therefore choose OVERWRITE, not BOTH or SCRAMBLE; it does.

## Primary-carrier evidence under hard-control precedence

The finite supplied-factor carrier has several exact positive diagnostics:

- every stored address has exact target stationarity and clears the frozen
  `0.15` transverse-curvature floor;
- every stored address reaches direct fidelity `1.0` in every seed;
- prefix/paired perturbation bytes are preserved through append, and all old
  direct, cue, and withdrawal fidelity drops are `0.0`;
- the unwritten-address specificity gate passes.

It also has a complete and repeated readout failure: for each of the five
stored addresses in every seed, final-prefix cue fidelity and withdrawal
fidelity are both `0.0`. Thus `source_capture=false`, `cue_withdrawal=false`,
and `append_retention=false` in every seed, while `direct_return=true`,
`transverse_margin=true`, `nonerasure=true`, and `specificity=true`.

The target-specific supported oracle and overwrite address-5 carrier do pass
the same cue/withdrawal endpoints. This localizes the observed primary failure
to selection/capture in the shared multiwell product carrier rather than to a
generic inability of the integrator, cue schedule, or scorer to recover an
isolated target-specific well. That is a diagnostic localization only. The
overwrite hard-control failure has terminal precedence, so neither these
primary positives nor the localization acquire positive mechanism or storage
credit from this Work.

## Independent recomputation and sealed corpus

The authenticated frozen runtime (CPython `3.12.11`, executable SHA-256
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`,
NumPy `2.2.6`) ran only the reviewed result validator over the sealed persisted
scalars. It recomputed every numeric predicate, per-seed hard-control boolean,
aggregate predicate, terminal priority, source guard, output census, and hash
chain and returned:

`MULTIWELL_APPEND_RECALL_V2_RESULT_PASS: MULTIWELL_OVERWRITE_CONTROL_FAILED 5971d248384456ece96c46ed50ef571d00aba6effef8edc9ce5a12c2366c6e2e`

No dynamics, model experiment, scientific RNG, seed reuse, or rerun occurred.
The review worktree copies were made read-only only to satisfy the validator's
sealed-file guard; their bytes and Git modes were unchanged.

The governed result root contains exactly four regular files and `380934`
bytes:

- `result.json`: `379319` bytes, SHA-256
  `5971d248384456ece96c46ed50ef571d00aba6effef8edc9ce5a12c2366c6e2e`;
- `EXPERIMENT_JOURNAL.md`: `643` bytes, SHA-256
  `1518bb99bb1328cd67e18c5b278523c71126053701f627a2222c7ecde5ba3274`;
- `output-manifest.json`: `647` bytes, SHA-256
  `cf759eb7a7912185d4eb3b3525968376a41e8290f2f9354affca1e7ae5589d27`;
- `COMPLETE.json`: `325` bytes, SHA-256
  `a3b1fbbd9be01082ef4d59d33e451442258be57eb654a9b5841c081c10d519a2`.

The output manifest binds the journal and result; the completion seal binds the
manifest, result, and exact terminal. The publisher manifest binds the same
four-file census, the execution lease, operational receipt, streams, command,
candidate, activated dependency, executable modules, and preregistration. The
RunReceipt is stable JSON, recomputes to its filename/object digest, and all 32
of its sealed-manifest, input, and output artifact identities match committed
bytes. Its prepublication commit/tree are exactly
`e51adb4feb44871dac1fb30723d04346299b5a14` /
`3f6c4d9dd33882347c5b651043433e16c705942f`.

## Execution and custody

The distinct executor is `foundation-ci`, session
`20260826T150616Z-foundation-ci-ace1629e`, execution
`20260826T150614Z-d373ae79-run-nursery-multiwell-ap-af8d4712`. The exact
registered command ran in `scientific_execution` mode, exited zero without a
signal or timeout in `254.058295` wall seconds, emitted the exact 166-byte
terminal/result-digest line, and had empty stderr. Neither stream was
truncated. The actual and expected isolated environment digests match at
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
Candidate sealing was not attempted, lifecycle and cleanup error lists are
empty, activity stopped, and handoff committed. Execution and all publications
remain `credit=false` pending this Review and a distinct Decision.

## Attack disposition

- Corpus mutation, extra output, or completion-chain substitution: resisted.
- RunReceipt self-hash, artifact, prepublication, or custody substitution:
  resisted.
- Terminal laundering from OVERWRITE into a positive or INVALID terminal:
  resisted.
- BOTH/SCRAMBLE priority confusion: resisted by all four persisted diagnostic
  tuples and independent recomputation.
- Seed-local cherry-picking: resisted; overwrite residual-old-mode failure and
  scramble-control success occur in all four frozen units.
- Positive-claim inflation from direct return, curvature, nonerasure, or oracle
  diagnostics: resisted by the hard-control precedence and failed source-capture
  endpoints.

## Claim ceiling

This PASS accepts only the immutable corpus, RunReceipt, exact
`MULTIWELL_OVERWRITE_CONTROL_FAILED` terminal, and the evidence-bound
localization above. It grants no positive append-recall, source-cued memory,
multiwell storage, capacity, learned write law, fixed-complexity or unbounded
storage, generic NPD, topology invariance, growth, biological memory, Nursery,
Living Mind, architecture, safety, or capability claim. Even the positive
direct-return, curvature, specificity, and nonerasure observations remain
diagnostic and credit-false under the preregistered hard-control precedence.
Only a distinct Decision may accept the negative result into durable scope.
