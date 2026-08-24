# EP V4 envelope identity successor: software review

## Verdict

PASS, with no P0 punches.

This is an identity-only, credit-false review. Candidate
`2feeba3a0720b05fa626dfea0c16950cf54bf63db958720ca2d5bfc4c52497a1`
changes the static engineering envelope identity from `_001` to `_002`, updates
the self-seal derived from that identity, and adds its focused receipt. It does
not authorize execution, reveal a nonce, instantiate a scientific seed, create
a lease or result, or establish science. Under the frozen stopping rule, I
inspected sealed evidence only and did not rerun the checker, 18-test suite,
CI, Lean, or any scientific command.

## Exact lineage and scope

- Work: `lmw2-314373eb5812fa43fab4a391089a453d`.
- WorkSpec: `a07fb79855246666a161ced0249f7115b92a29845943eaeb19b6d6754c324ba8`.
- Clean canonical parent/tree:
  `a8668f684dec372122e97938624dbf49efe189c6` /
  `15ee625cf1714bd19a4cc3073f7017416578b045`.
- Candidate commit/tree:
  `74a0269a0aec1b288aabee91f60d0ff3d1504584` /
  `744c9ebdbf32c17e1750ad1624620b7415e254b5`.
- Candidate publication: `e76dd0f91c86a9133bf7c61e86df99b5203f9dc8`.
- Closed producer tip/tree:
  `def0bb30d999b0df9b71e720086b9f2d164d67bc` /
  `0518d8364781bfd44a8eace18273499c9a9199ff`.

The WorkSpec and Candidate content-addressed digests recompute exactly. The
lineage is linear, and the Candidate commit changes exactly two paths:

1. Added focused receipt
   `experiments/lm_core/reconciliation/v2_receipts/lmw2-314373eb5812fa43fab4a391089a453d/MINT_EP_V4_ENVELOPE_IDENTITY_SUCCESSOR_EXACT.operational.json`:
   4,916 bytes, SHA-256
   `827241094e395b86b738268db1e8bb878d68333d5097ebefdc139d0a250a8368`,
   blob `60d7ec9d35bbca524a22d9a0f6e1c0a5490fd1c3`, mode `100644`.
2. Modified
   `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`:
   6,662 bytes, SHA-256
   `03ca0e50eeeff195bf315d3ae6ab0ef2472888175e2292b05ab54720515fa924`,
   blob `039e13ac66bc35446fd48e18275667eb8e3e4965`, mode `100644`.

No source, launcher, preregistration, seed-manifest, lease, result, or
scientific-output path enters the Candidate inventory.

## Identity-only envelope delta

The parent envelope is 6,662 bytes with file SHA-256
`41c71eff19017f1d30320f024ae32689aba0ace385bbe73f0d8599727c47c221`,
identity `EP_V4_ENGINEERING_AUTHORITY_001`, and embedded self-seal
`94cc696c3cdaf964babe65d22a985d37583c999cd145ac2f9dedc99744645f78`.

The Candidate envelope is the same length with the file seal above, identity
`EP_V4_ENGINEERING_AUTHORITY_002`, and embedded self-seal
`677f497af9ea666fe4ab67944ee3e41bb25c7f66bc0f1286a6987aa1e95acc36`.
Removing `envelope_sha256` and applying the implementation's JCS
canonicalization recomputes that new self-seal exactly.

Reverting only the new identity and self-seal reconstructs the parent envelope
exactly, including the complete key set. Therefore the sole semantic change is
`EP_V4_ENGINEERING_AUTHORITY_001` to
`EP_V4_ENGINEERING_AUTHORITY_002`; the second textual change is only its derived
self-seal.

Every authority, source binding, implementation binding, environment, exact
runtime, launch policy, failed-predecessor scar, required claim, schema, nonce
commitment, seed manifest and frozen unit definition remains unchanged. The
launch nonce commitment remains
`59ef9792edc1db99a11224b8851b2df3d68dad817165163c623d525c9f1a7369`.

The exact frozen engineering ceiling remains:

> A credit-false static engineering envelope for at most one later governed V4
> scientific WorkSpec; this envelope alone authorizes no execution or
> scientific seed use.

The fail-closed flags are unchanged:

- `engineering_authority_only = true`;
- `execution_authorized = false`;
- `scientific_seed_use_authorized = false`;
- `credit = false`;
- `one_shot = true`.

## Authority closure

The three required authority tuples are unchanged and equal the WorkSpec
dependencies exactly:

1. `eeb1bf89cd5f357b345782b853494b7460f8281f7a280276a53e4a88a29b17ac`
   for Work `lmw2-5a16216535164f22fd742e04258c0165`, WorkSpec
   `9668e0d19aeaeb2ab300b7907e693f2a159cf6e8d24472cddefd41241421f039`;
2. `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592`
   for Work `lmw2-932e54ed8357e50f44547afe454726fc`, WorkSpec
   `db853daf71f0d08572f412a1eb65c10663a55f1f9817216a43ff6947ef4fd9ac`;
3. `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de`
   for Work `lmw2-c53d99e0e8e3e94ed47cc920ea3461c1`, WorkSpec
   `c5842e1bdd642cae1fa32d97a4897d623d0bcfcc5d5cbfa9edf4fb7ff77eec4e`.

Each Decision digest recomputes, has the exact WorkSpec binding and disposition
`complete`, and its integration commit is ancestral to the Candidate parent.

## Sealed evidence and no-science boundary

The focused receipt binds command
`MINT_EP_V4_ENVELOPE_IDENTITY_SUCCESSOR_EXACT`, argv SHA-256
`93f83962f7ec65fce8152076561879d26234618d79830ce44c4a3195cbff1578`,
environment
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exit zero, PASS, 93-byte stdout SHA-256
`c3a92287638ec2b579146c483da56e8eed1a1b9c1c016edea74cd65ceb3dc16a`,
and empty stderr.

The retained operational receipt's semantic digest recomputes exactly as
`46f4689e1c0f0a4ae4ee143095eb22f796bd010cc3310a8d7cbaea9351febbac`.
Its raw receipt/state seals are respectively
`fb1dc5819445466ff46da91e998caf3b9f2ad51618f8e2f345e3016473b9f7af`
and `fdacdf8e6f8450d29b0ebb3a96d0090ce7a74f6422b0f146eb62cbfa4dbc3d69`.
Streams are complete and untruncated, lifecycle and cleanup are clean, producer
handoff is committed, and credit is false. Sealed stdout is exactly:

`EP_V4_ENVELOPE_IDENTITY_SUCCESSOR_OK: exact ID+self-seal only; 36+18 PASS; no science/credit`

That is retained evidence, not a reviewer rerun. The output root, execution
lease root, and temporary identity-successor file are absent from both the
reviewed tree and worktree.

## Claim ceiling

This PASS supports only the identity-only, static Rung-0 envelope claim. It
does not grant a Decision, execution authority, nonce disclosure, scientific
seed use, a lease, RunReceipt, result, empirical finding, EP refinement,
convergence, protected-rank growth, physical or device refinement, Nursery or
Living Mind capability, integration, safety, or architecture-rung credit.
