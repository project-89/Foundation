# EP V4 lease-v2 model repair Decision — 2026-08-22

## Verdict

**COMPLETE**, confined to credit-false source custody for Work
`lmw2-aeb5ffdf97a44b0a5a9d802ece92fe19` at WorkSpec
`fbcb2ac483acb792c39a02203347db19e05a7104607610fe1ff509147266f58b`.

Both the narrowed scope and claim-grant write scope preserve exactly the receipt
root plus `README.md`, `common.py`, `execution_authorization.schema.json`,
`model.py`, and `tests/test_v4_runner.py`. `runner.py` is excluded.

## Sealed basis

- Candidate `654bf446c20c5c07e44651c25056d6af761a25d5c9f404f280e3dda90ef1d06c`
  binds commit `99c92609479068315540eaaca981cd898fc01a0a`, tree
  `f0c9b81541f984cb574c45010df0aa476ce2629d`, and exact clean parent
  `0988347b28236c3d350b167a33d0c49d9d290b08`.
- The Candidate contains exactly two governed source postimages and ten receipt
  or failed-run-scar files. The source postimages are `model.py` at SHA-256
  `2d40605bc551b1b9b21b68dfe1f80eb06aa5b58c5523630773239b1a1b6ae0a8`
  / 24,910 bytes and `tests/test_v4_runner.py` at SHA-256
  `0bb5a6e83bba41752772084f9de2edc1eb1ad78d2d5633e9ead352bcc28878e7`
  / 31,210 bytes.
- The exact failed scientific run is preserved as a credit-false scar. It
  failed at the obsolete ScientificSeedBank lease-key gate before manifest
  loading, draw, or PCG64 construction; no corpus, publisher journal, evidence
  commit, or RunReceipt exists.
- The repair derives the lease-v2 preimage from `common._lease_claim` and rejects
  obsolete, missing, extra, and authorization-mismatched receipt fields.
- The sealed producer receipt reports 36 hostile mutants, one focused no-RNG
  hostile test, and the 19-test synthetic suite as passing. The Decision maker
  did not rerun them.
- Independent software Review
  `688300508b9401b5398956b3090495458f02f3c503f0a1e0bb518060854f6075`
  is **PASS** with no punches. Its seven attacks resist path-scope, donor/source,
  lease-v2 mutant, failed-scar boundary, rerun promotion, incomplete loader
  grant, and engineering-to-science promotion.
- The sole declared dependency is complete and exact.
- WorkSpec, Candidate, and Review validate. The reviewed lineage is linear from
  current clean canonical `main`; the Work projection is clean, blocker-free,
  and `decision_pending`.

## Ruling and hard ceiling

The evidence is sufficient for this narrow lease-v2 source repair. No P0 defect
can fabricate, replace, lose, or self-authorize evidence within the claim, and
no claim-invalidating defect remains. P1/P2 possibilities are outside this
Decision under the declared stopping rule.

The complete custody write scope is exactly:

1. `experiments/lm_core/reconciliation/v2_receipts/lmw2-aeb5ffdf97a44b0a5a9d802ece92fe19`
2. `experiments/lm_core/two_slot_delay_covariance_v4/README.md`
3. `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
4. `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`
5. `experiments/lm_core/two_slot_delay_covariance_v4/model.py`
6. `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

`runner.py` is not granted custody. This Decision does **not** authorize a new
envelope, nonce reveal, lease, retry, scientific execution, corpus, publisher,
result, evidence, EP or physical finding, capability, integration, Nursery,
device, architecture, or scientific credit.

The reviewed Candidate commit is the integration commit. Settlement may advance
canonical `main` only by a guarded compare-and-swap from its exact reviewed
parent, after detaching the main worktree, and must reattach a clean canonical
worktree at the resulting tip. Work stops there, before any new envelope, nonce,
or science.
