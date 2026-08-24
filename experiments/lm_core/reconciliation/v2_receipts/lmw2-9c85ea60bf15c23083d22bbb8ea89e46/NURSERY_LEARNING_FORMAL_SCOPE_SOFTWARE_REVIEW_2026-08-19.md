# Nursery learning formal scope software review — 2026-08-19

Verdict: **PASS** for the exact Candidate
`bd01702a7a9f89604c8b15f089609387929f0ba6a8e02bc5d79db2c2b7d6aac5`
under WorkSpec
`bce27395ae2f2c2a15b3af8d9ce74ec71e44b2e198fc170d06f12cd0d9bb6dba`.

This is one independent, creditless software review. The reviewer did not
author or produce the WorkSpec or Candidate and does not integrate, execute
Lean, edit source, or grant theorem or scientific credit.

## Exact custody audit

The authority parent is canonical commit
`beaa8fa93720526934686ef4a7ae19bab9f688fb`, tree
`c0c148bb3dffdb6d9b5ea5b4c8194856a803a5c5`. Its exact
`program/packets/LM-CORE-RIG.json` blob is 6,723 bytes with SHA-256
`1cc6ff2a66f78459b01d3f5dc2e3587b2afde6f5f5edd6d29e8776b5411fc276`.

Candidate source commit `be6d712aa55e7384f2d32009512a9727d4768ad6`
changes only the packet and its focused operational receipt. Every packet field
other than `write_scope` is equal to the authority parent. `write_scope` is the
old ordered list followed by exactly these three paths, each occurring once:

1. `Foundation/Rung0_Substrate/OnlineAddressedLearning.lean`
2. `Foundation/Rung0_Substrate/AddressedBankInterference.lean`
3. `Foundation/Rung0_Substrate/NurseryTransactionLifecycle.lean`

The amended packet is 6,918 bytes with SHA-256
`e72a28fd0c6fdfcc085f321393d2c3a33b0db00a0b0475d4202e479afd378b31`.
The receipt is passing, has empty stdout and stderr, and binds the exact parent
commit/tree, registered command, environment digest, WorkSpec, and producer.
The Candidate inventory binds that receipt and only those two source-commit
paths. Commit `122d328c` adds only the Candidate object; commit `6ae55c5c`
adds only the closed handoff. The topology is a strict linear descendant of
the recorded authority.

## Adversarial result

- Packet-field drift: resisted.
- Path injection, duplication, omission, or reorder: resisted.
- Receipt, Candidate, or ancestry substitution: resisted.
- Lean/source, generated-view, experiment, authority, capability, theorem, or
  scientific-credit smuggling: resisted.

This PASS permits only a distinct adjudicator to settle the exact packet-scope
amendment. It proves no Lean theorem and authorizes no claim beyond the
WorkSpec's Rung-0 scope-only ceiling.
