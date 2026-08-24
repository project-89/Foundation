# EP V4 envelope identity successor Decision — 2026-08-22

## Verdict

**COMPLETE**, confined to envelope custody for Work
`lmw2-314373eb5812fa43fab4a391089a453d` at WorkSpec
`a07fb79855246666a161ced0249f7115b92a29845943eaeb19b6d6754c324ba8`.

This Decision grants custody only for the focused receipt root and
`experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`.
It grants no execution authority and makes no scientific claim.

## Sealed basis

- Candidate `2feeba3a0720b05fa626dfea0c16950cf54bf63db958720ca2d5bfc4c52497a1`
  binds commit `74a0269a0aec1b288aabee91f60d0ff3d1504584`, tree
  `744c9ebdbf32c17e1750ad1624620b7415e254b5`, and exact clean parent
  `a8668f684dec372122e97938624dbf49efe189c6`.
- The Candidate changes exactly two paths: one focused operational receipt and
  the engineering envelope. The successor envelope is 6,662 bytes at SHA-256
  `03ca0e50eeeff195bf315d3ae6ab0ef2472888175e2292b05ab54720515fa924`,
  with `envelope_id=EP_V4_ENGINEERING_AUTHORITY_002` and derived self-seal
  `677f497af9ea666fe4ab67944ee3e41bb25c7f66bc0f1286a6987aa1e95acc36`.
- The sole semantic envelope change is identity `_001` to `_002`, plus its
  derived self-seal. Reverting those two fields reproduces the exact parent
  envelope, preserving every authority, binding, nonce, seed, environment,
  runtime, launcher, scar, schema, and claim field.
- The sealed producer receipt reports exact-ID/self-seal-only validation, 36
  hostile mutants, and 18 runner tests as passing, with no nonce reveal, seed
  instantiation, lease, output, result, or science. The Decision maker did not
  rerun it.
- Independent software Review
  `28ecdc79eb56f864dd05dd50db19cb6c1eee564b6bedd00fcf0a59fc34bcc00d`
  is **PASS** with no punches. Its seven attacks resist lineage, identity/seal,
  non-target drift, claim/dependency expansion, receipt/custody, no-science,
  and promotion from identity to authority or science.
- All three declared dependencies are complete and exact.
- WorkSpec, Candidate, and Review validate. The reviewed lineage is linear from
  current clean canonical `main`; the Work projection is clean, blocker-free,
  and `decision_pending`.

## Ruling and hard ceiling

The evidence is sufficient for the identity-only engineering-envelope
successor. No P0 defect can fabricate, replace, lose, or self-authorize evidence
within the claim, and no claim-invalidating defect remains. P1/P2 possibilities
are outside this Decision under the declared stopping rule.

The custody grant is exactly the receipt root plus the single envelope source.
The envelope remains credit-false and static: it alone authorizes no execution
or scientific seed use and may serve at most one later governed V4 scientific
WorkSpec.

This Decision does **not** authorize a scientific Work, execution, RunReceipt,
nonce reveal, seed use, lease, output creation, RNG consumption, scientific
Candidate, scientific run, result interpretation, EP or physical claim, device,
Nursery or Living Mind claim, capability, safety, architecture credit, or
scientific credit.

The reviewed Candidate commit is the integration commit. Settlement may advance
canonical `main` only by a guarded compare-and-swap from its exact reviewed
parent, after detaching the main worktree, and must reattach a clean canonical
worktree at the resulting tip. Work stops there, before scientific Work `_002`.
