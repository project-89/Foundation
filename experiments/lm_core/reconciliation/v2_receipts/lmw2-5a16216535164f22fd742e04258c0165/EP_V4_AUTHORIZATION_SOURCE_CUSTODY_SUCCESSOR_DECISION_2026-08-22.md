# EP V4 authorization-source custody successor Decision — 2026-08-22

## Verdict

**COMPLETE**, confined to receipt-only source custody for Work
`lmw2-5a16216535164f22fd742e04258c0165` at WorkSpec
`9668e0d19aeaeb2ab300b7907e693f2a159cf6e8d24472cddefd41241421f039`.

This Decision preserves custody for the focused receipt root plus exactly five
authorization-source paths: `README.md`, `common.py`,
`execution_authorization.schema.json`, `runner.py`, and
`tests/test_v4_runner.py`. It grants no custody for any additional source path.

## Sealed basis

- Candidate `cc7063060b77223b781618c7a25b04105d76393ae460102a5ff34e991b14f08e`
  binds commit `bbe795c52595aa3e3e731f8db57f990cbf165fbe`, tree
  `af3c5c261e3523d2470d31c41ccaf52dd2c11c53`, and exact clean parent
  `1b1e4b19e480df2761f832cd4fca9de887a33a5d`.
- The Candidate adds exactly one focused operational receipt. It changes zero
  source bytes. The five governed regular, non-symlink source postimages retain
  their sealed SHA-256 and byte counts.
- The receipt reports the sealed 36-hostile-mutant static validation and 18
  runner tests as passing, with no scientific seed instantiated, lease, output,
  RNG, result, or credit. The Decision maker did not rerun that command.
- Independent software Review
  `ffde23b62b81d789761e89c65e9955f5209409dbf9f6c6558f8650a5663a2914`
  is **PASS** with no punches. Its seven attacks resist hidden source mutation,
  byte/type substitution, predecessor substitution, receipt/custody
  substitution, rerun promotion, narrowing to runner-only, and promotion from
  engineering custody to science.
- The sole predecessor dependency is complete at Decision
  `e0c63b8f577f656244224c46cc6b9dbacff2bbde8273e204fcd15365dd1c0e82`.
- WorkSpec, Candidate, and Review validate. The reviewed lineage is linear from
  current clean canonical `main`; the Work projection is clean, blocker-free,
  and `decision_pending`.

## Ruling and hard ceiling

The evidence is sufficient for this exact receipt-only custody qualification.
No P0 defect can fabricate, replace, lose, or self-authorize evidence within the
claim, and no claim-invalidating defect remains. P1/P2 possibilities are outside
this Decision under the declared stopping rule.

Both the narrowed Decision scope and the granted claim scope must contain the
receipt root plus exactly these five source paths and no other source path:

1. `experiments/lm_core/two_slot_delay_covariance_v4/README.md`
2. `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
3. `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`
4. `experiments/lm_core/two_slot_delay_covariance_v4/runner.py`
5. `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

This Decision does **not** authorize an engineering-envelope successor,
integration authorization, a lease, output creation, RNG consumption, a
scientific Candidate, a scientific run, result interpretation, scientific
credit, capability, or architecture credit.

The reviewed Candidate commit is the integration commit. Settlement may advance
canonical `main` only by a guarded compare-and-swap from its exact reviewed
parent, after detaching the main worktree, and must reattach a clean canonical
worktree at the resulting tip. Work stops there, before any envelope successor.
