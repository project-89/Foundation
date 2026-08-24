# EP V4 engineering-authority envelope runner successor: software review

## Verdict

PASS, with no P0 punches.

This review is deliberately narrow. Candidate
`bbbd3c3ffc8e4bebd1f52eb022b556485f09a61f76f8f689ba34abb5731781d0`
updates one credit-false static engineering envelope to bind the qualified
runner-source custody successor and adds its focused operational receipt. It
does not authorize EP V4 execution, reveal a nonce, instantiate a scientific
seed, create a lease or result, or establish a scientific claim. Under the
frozen stopping rule I inspected sealed evidence only; I did not rerun the
checker, its tests, CI, Lean, or any scientific command.

## Reviewed lineage and exact scope

- Work: `lmw2-c941112bafbaf9be380c8a530c5292e3`.
- WorkSpec: `df93098ecae08d71b844ea3d52cf3c530a1516a6cc0efc3e448c0c34c2a42e86`.
- Clean canonical parent/tree:
  `8f05421d057324b995027610c2c1d78dfe544c5d` /
  `2572e5a72be51ebcef620edeef198a68d6553078`.
- Candidate commit/tree:
  `ba5ed879a2a3c98b36322f84b123fa1c9581f4ad` /
  `32e92bfc9e4ce65872dbf1f5c625ef9743647d9d`.
- Candidate publication: `fdd62cf15327f15f092054a07c5b1d051572e2cf`.
- Closed producer tip/tree:
  `334d1607d0d1e54e661f31bb75edf15d524f37c3` /
  `e0f9afad10103cc4c571b22b3ffcd3c67de1384a`.

The Candidate and WorkSpec content-addressed digests recompute exactly. The
lineage is linear and the Candidate commit changes exactly two paths:

1. Added focused receipt
   `experiments/lm_core/reconciliation/v2_receipts/lmw2-c941112bafbaf9be380c8a530c5292e3/MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_RUNNER_SUCCESSOR_EXACT.operational.json`.
2. Modified static envelope
   `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`.

No source, launcher, preregistration, seed manifest, lease, result, or
scientific-output path enters the Candidate inventory.

## Envelope integrity and bounded delta

The new envelope is 6,662 bytes with raw SHA-256
`41c71eff19017f1d30320f024ae32689aba0ace385bbe73f0d8599727c47c221`
and Git blob `278ccc3522b3b0ef65004d0b453481d071443e9c` at mode `100644`.
Removing only `envelope_sha256` and applying the implementation's JCS
canonicalization recomputes its embedded self-seal exactly:
`94cc696c3cdaf964babe65d22a985d37583c999cd145ac2f9dedc99744645f78`.

Against the prior envelope, the semantic delta is exactly three fields:

1. the runner implementation binding changes from the superseded runner hash
   to `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b`;
2. the embedded self-seal changes to the value above; and
3. the first required source-authority tuple changes to the qualified
   source-custody successor.

After removing those three fields, the old and new documents are identical.
Thus every other claim, nonce commitment, seed-manifest binding, unit range,
launcher/runtime/environment policy, failed-predecessor scar, formal authority,
base authority, and implementation binding remains unchanged. In particular:

- `engineering_authority_only = true`;
- `execution_authorized = false`;
- `scientific_seed_use_authorized = false`;
- `credit = false`;
- `one_shot = true`;
- launch nonce commitment remains
  `59ef9792edc1db99a11224b8851b2df3d68dad817165163c623d525c9f1a7369`;
- seed-manifest binding remains 28,824 rows with SHA-256
  `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`.

## Source-authority closure

The envelope's required source-authority list equals the WorkSpec dependency
list exactly and in order:

1. Work `lmw2-5a16216535164f22fd742e04258c0165`, WorkSpec
   `9668e0d19aeaeb2ab300b7907e693f2a159cf6e8d24472cddefd41241421f039`,
   Decision `eeb1bf89cd5f357b345782b853494b7460f8281f7a280276a53e4a88a29b17ac`;
2. Work `lmw2-932e54ed8357e50f44547afe454726fc`, WorkSpec
   `db853daf71f0d08572f412a1eb65c10663a55f1f9817216a43ff6947ef4fd9ac`,
   Decision `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592`;
3. Work `lmw2-c53d99e0e8e3e94ed47cc920ea3461c1`, WorkSpec
   `c5842e1bdd642cae1fa32d97a4897d623d0bcfcc5d5cbfa9edf4fb7ff77eec4e`,
   Decision `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de`.

All three Decision object digests recompute, each has the exact declared
Work/WorkSpec tuple and disposition `complete`, and each integration commit is
ancestral to the Candidate parent. The first Decision's grant is receipt-only
custody of exactly `README.md`, `common.py`,
`execution_authorization.schema.json`, `runner.py`, and
`tests/test_v4_runner.py`; it supplies no scientific credit.

## Sealed execution evidence and absence checks

The focused operational receipt is 5,351 bytes with SHA-256
`ec0b454ccba89781ff9b48779299e5b4a78b2c816fd76f114e679fec6ea64edd`.
It binds command `MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_RUNNER_SUCCESSOR_EXACT`,
argv SHA-256
`f276ab45c103d651af576417f5217c7aba34255cf5715937abf99e43e751f0b9`,
environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exit zero, PASS, 59-byte stdout SHA-256
`4ca012efa00578bb0809256fdfe6736e1779fed4de4a0fac890aefa24a5f31ad`,
and empty stderr.

The retained runtime receipt self-digest
`8cb009425b060e4a1b0909f44987989b987ba96da7884b0d1a3d6dc9ad72b935`
recomputes. Its receipt/state/streams are sealed, untruncated, lifecycle-clean,
and credit-false. Sealed stdout is exactly:
`EP_V4_ENVELOPE_SUCCESSOR_OK: 36+18 PASS; no science/credit`.
This is recorded evidence, not a reviewer rerun.

The results root and execution-lease root remain absent from both the Candidate
tree and reviewed worktree. The temporary successor file is absent. The
scientific Work still has no Candidate. The producer handoff is complete with
an empty dirty-path set.

## Claim ceiling

This PASS supports only the WorkSpec's static, credit-false engineering-envelope
claim. It does not grant a later Decision, a scientific WorkSpec, a live lease,
nonce disclosure, seed use, execution authorization, RunReceipt, result,
empirical finding, EP refinement, convergence, protected-rank growth, device or
physical refinement, Nursery/Living Mind capability, integration, safety, or
architecture-rung credit. Those gates remain outside this Candidate.
