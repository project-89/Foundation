# Fresh Referee Report — Semantic Ear → Body → Mouth Preregistration v1.4

**Date:** 2026-07-11  
**Packet:** `LM-SEMANTIC-EAR-MOUTH`  
**Review kind:** preregistration  
**Reviewed scientific commit:** `ae13f42086d535d2f4704967f00a41be01702467`  
**Verdict:** **PASS**

## Scope and independence

This was a fresh, bounded review in an isolated worktree. I reviewed only the v1.4 preregistration,
its canonical fixture, and their two content-addressed packet receipts. I did not inspect or modify a
rig and ran no smoke, calibration, verdict, or other scientific experiment.

## Receipt and conservation checks

- `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md`: 83,175 bytes, SHA-256
  `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109`, bound by receipt
  `20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614`.
- `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json`: 79,520 bytes, SHA-256
  `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4`, bound by receipt
  `20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8`.
- Both receipts name the reviewed commit, and both paths at that commit resolve to the reviewed blobs.
- The fixture is byte-exact canonical JSON. Removing exactly the declared v1.4-only surfaces from v1.3
  and v1.4 yields identical 72,086-byte projections with SHA-256
  `58c53172398694c0e8384702e5b399cb619c3ca02406d94b52106a40b6df5174`.

## Independent executable checks

Under CPython 3.11.7 and NumPy 2.3.4 I independently regenerated the pair arrays and weighted production
reduction. All frozen hashes and binary64 bits matched for the positive fixture, null fixture, base
weight-consumption probe, and the isolated `wS`, `wX`, and layout counterfactuals. Thus the ordinary
weighted path distinguishes the forbidden old mean value and demonstrably consumes all three registered
weight objects.

I also independently regenerated M132's zero-blob hashes, canonical records, least fixed points, and
metadata hashes. The pristine bundle is exactly 16,777,216 bytes and passes; the one-byte mutation is
exactly 16,777,217 bytes and fails the unchanged cap through the ordinary accountant. The mutation
manifest is the complete ordered set `M001..M132`, with M132 routed first to provenance.

## Disposition

No fatal ambiguity or false frozen bit was found in the two repaired contract surfaces. v1.4 may
supersede the v1.3 freeze candidates and transition from `proposed` to `frozen`. This PASS authorizes only
the next lifecycle step: a new v1.4 rig must still be built, content-addressed, and independently reviewed
before calibration or verdict compute.
