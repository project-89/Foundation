# Researchctl exact-publication bootstrap G2 — Decision identity correction

Date: 2026-08-27 (America/Vancouver)

Disposition: **IDENTITY CORRECTION ONLY**. This report preserves the complete
substantive G2 adjudication recorded in
`RESEARCHCTL_EXACT_PUBLICATION_BOOTSTRAP_G2_COMPLETE_DECISION_2026-08-27.md`
while refusing one malformed Decision publication and rebuilding that same
Decision from the last valid prepublication ancestor. It grants nothing by
itself.

## Defect and exact bad identity

The rejected object was introduced on the side lineage at commit/tree
`1761fcb24b5d1550e466732e7516c076545d0b3e` /
`2c5b030363cad51371d661545d2efcab12d1f170` and that lineage was closed at
tip/tree `5edefaedddbadf175d870236f0189cd0c44f9c13` /
`724afb5ccf853daaa4ef0da9377bbe0831849ac8`. Its declared identity and
filename were
`6d5e234a65629ff87fa6da1fb037cb504d5e700c2eefc78cd1dac07d637f76a1`.
The file is 8,802 bytes, Git blob
`3f229a70451667f2f5f59ae5dd13c1ca3a2d35ee`, and raw-file SHA-256
`6d520aa3432f5c541311e16965a361cb2a50eaad13648b3ac7daa971f20d126b`.

The declared digest is exactly the SHA-256 of an 8,089-byte compact,
sorted-key JSON preimage with no terminal newline. That is not Foundation's
active object-identity domain. Active `work_objects.stable_json` produces an
8,715-byte indented, sorted-key preimage with a terminal newline; for the
otherwise unchanged record it computes
`5b46679032523f30f0354d81a63dafcc56fb97ee808a0afec55ac149d7546bf5`.
Read-only `validate_record` therefore raised exactly:

```text
object_sha256 mismatch: expected 5b46679032523f30f0354d81a63dafcc56fb97ee808a0afec55ac149d7546bf5, found '6d5e234a65629ff87fa6da1fb037cb504d5e700c2eefc78cd1dac07d637f76a1'
```

There is a second independent defect: `causal_inputs` was not in canonical
lexicographic order. It was `[70379a3e..., 3e1d11dd..., f5b8f04a...]`; the
schema-valid sorted unique order is `[3e1d11dd..., 70379a3e..., f5b8f04a...]`.
Merely substituting the stable-JSON digest would therefore still fail closure.

The `6d5e...` file is not a valid Foundation object and never authorized any
process or credit. Its introduction and closure commits remain immutable
forensic scars on their existing side lineage. This correction does not
delete, rewrite, revert, merge, or treat them as causal authority.

## Rejected publisher preflight and unconsumed fuse

The delegated publisher task `/root/v1_2_result_publisher` performed a
read-only preflight against clean canonical `main` at the bad closed tip/tree
`5edefaed...` / `724afb5c...`. It authenticated the corrected `researchctl`
source identity, loaded the `6d5e...` file, and stopped on the exact active
`validate_record` mismatch above.

No top-level `./researchctl publish-result` process was started. Consequently
there is no process exit, stdout, stderr, publisher session, or new run
identity to manufacture. No `scientific-result-publication-v1` directory,
publication lock, `00/10/15/20/30` journal, incident, evidence commit, or
scientific Work `run_receipt` object was created. The exact one-entry grant
described by the substantive G2 report remains unconsumed.

## Correct reconstruction boundary

The corrected sibling begins at exact valid prepublication commit/tree
`5f4b2ff4ccb2c8c9006c8bf55676de8fe142484a` /
`f99685c2deef6e5cd18143d986ccd9c244efbca1`. This report is committed alone
on top of that boundary. A fresh packet-native adjudicator may then construct
exactly one Decision by:

1. retaining the G2 WorkSpec, Candidate, PASS Review, disposition,
   integration identity, narrowed scope, and exact grant/denial statement;
2. sorting and deduplicating `causal_inputs`;
3. binding the fresh decision-maker session, this report's exact byte seal,
   and this report commit/tree as the new prepublication boundary; and
4. using only active `work_objects.seal_object` and `stable_json`, followed by
   normal immutable publication and closure validation.

This is a hash-domain and canonical-order repair, not a scientific result,
review, reinterpretation, recovery, retry, rerun, or broadened authority.
