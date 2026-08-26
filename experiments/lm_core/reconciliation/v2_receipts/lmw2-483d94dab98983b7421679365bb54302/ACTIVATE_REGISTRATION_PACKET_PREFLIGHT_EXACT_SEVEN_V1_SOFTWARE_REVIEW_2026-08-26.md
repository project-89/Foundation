# Software Review — registration packet preflight exact-seven activation

Verdict: **PASS**, bounded to the exact activation source-integration Candidate only.

## Reviewed authority

- Work `lmw2-483d94dab98983b7421679365bb54302`; WorkSpec `054b55e1dcda6cc93c3a5a90354bed8352aeae189eaf2c8262ea3ce7cff0004c`; Candidate `6eedeedd52f8e0e7add142a6603c53ff75d706c0a9e0c76d39456c5cf3e51ba3`.
- Candidate clean-main parent `72b663e901b37d424cd84522149e0b6dbd489198` / tree `795a51ea948daeef3eb75d4b0282bbffb06eaffa`; Candidate commit `2ff990321e76d86ebec0dac96899de43f0258988` / tree `e3bf7912e8d1f54757a0041d67f25fabd47f910f`; publication commit `6aaf79201f111ef410a4d4ba64b1d00c8bb5ae1d`; closed producer tip `3964bd242639b1da69f09efda7b6be989c99e54c` / tree `f7e9c6d5c3898343d525e7979d056af399479a06`.
- The WorkSpec and Candidate content-addresses independently recompute exactly using Foundation stable JSON. Their sole-parent ancestry is linear and exact.
- Canonical `main` remained clean and unchanged at the Candidate parent during this Review.

## Dependency and exact-postimage audit

- The sole dependency is COMPLETE source-qualification Decision `a101f7b31ff4a25f4ea3906e1008fb0c39d83bc049e3ff39e88977cb42a98f60` for Work `lmw2-339594872725deb8fe1cc416ee8b471e` / WorkSpec `317a171276b912cee8da9b3f96195cd2fe4cb12689c51a467c5f47e4ad0da859`. Its Candidate `e5c132b8b58597fb5a564a23b014625f6d0bd31c1241afa3e32aa67a2de7101d` and sole software PASS Review `142a155b5e80a937af8ebea3d616e13908a390c0c9262d06881879b2d858405a` are the Decision's exact causal inputs. All four dependency objects rehash and bind correctly.
- Donor `6bc25604b0c4ac16494f489306b43a088c6dcb17` / tree `b751fddeb6238991bfc973763341c3adcebf0079` has sole parent `29f5995d4d3df44180ec8d7df71efa72aa4e8abc`. The Candidate's seven canonical preimages equal that parent byte-for-byte, and its seven installed postimages equal the donor byte-for-byte, including executable mode on `foundationctl`.
- Independent reconstruction of all seven preimage/postimage Git blobs, modes, byte counts, and SHA-256 values yields the registered inventory SHA-256 `8066b2938b0a5b1556c9f7f68c3df3310f4e832cc68b8f1efd6663cb9b5be7ee`.
- The Candidate has exactly eight paths: seven modified reviewed source/test/documentation postimages and one added immutable focused receipt. There is no rename, deletion, extra untracked file, packet change, policy change, generated-view change, or scientific artifact.

## Receipt and bounded evidence

- Focused receipt `ACTIVATE_REGISTRATION_PACKET_PREFLIGHT_EXACT_SEVEN_V1.operational.json` is 8,722 bytes with SHA-256 `669dba7b66e74afb6085e2f4a8488b449bc1eef198c19e5611432845a1a9656e`. Its exact argv equals the registered command; expected and actual environment both bind `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`; authority commit/tree equal the clean Candidate parent; exit is zero and stderr is empty.
- Captured stdout is 1,858 bytes / SHA-256 `e13b2565da58e8f2e41739c89595506c6f0cd9fda499b45c134c654de864bedc`; stderr is 0 bytes / SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Both streams are untruncated.
- The bound stdout reports exact source activation and PASS in 8.677938 seconds: six focused tests, 29 work-object tests, 15 Hermes-adapter tests, and 12 research-executor tests. That is 62 invocations / 61 unique tests. The operational executor records 78.065933 seconds of total custody inside the 360-second wall.
- I did not rerun any test, broad suite, experiment, scientific seed, or Lean build. I independently verified the immutable receipt/output bindings, object identities, ancestry, inventories, exact postimages, dependency closure, and complete production diff.

## Preserved scars and reviewer checks

- The research-runtime suite remains an explicit 29/31 non-pass with two pre-existing duplicate-WorkSpec errors for `lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b`, digests `7c1bf5ba818fa82e5744080ba148c6bc5f7c3d5a8976f385ac9ec2d0e808d217` and `ac3ae6d835363e323a3b9603a255b7e187d533616420722f9b2419fcd0de3d96`. It was not rerun and is not converted into green evidence.
- Broad `tests/test_foundationctl.py` remains an explicit prior timeout at 600 seconds / exit 124 / no terminal summary. It was not rerun and is not represented as passing.
- The sole actual `lm-work-object-check --object-sha <Candidate>` invocation was hard-stopped at 15 seconds with no output and was not retried. A separate bounded read-only hash/ancestry/inventory verifier passed. An initial version of that local verifier used compact rather than Foundation pretty stable JSON for object identities and failed before correction; a one-line timeout wrapper also produced a syntax error before it invoked the official checker. Neither event mutated authority or product bytes, and neither is hidden as a pass.

## Adversarial disposition

- **Postimage or preimage substitution resisted:** all seven paths, modes, blobs, byte counts, SHA-256 values, donor ancestry, and compact inventory digest agree.
- **Candidate or receipt substitution resisted:** the WorkSpec and Candidate self-hashes, clean-main seal, exact eight-path inventory, argv, environment, output hashes, exit, producer identity, and publication ancestry agree.
- **Dependency laundering resisted:** the exact source-qualification WorkSpec, Candidate, PASS Review, and COMPLETE Decision all rehash and form the registered sole dependency chain.
- **Test-scar laundering resisted:** neither known broad non-pass was rerun or promoted; the bounded passing surface is named and counted exactly.
- **Authority and credit escape resisted:** the Candidate installs only the seven previously reviewed postimages and grants no science, result, policy, packet, theorem, formal, empirical, safety, Nursery, Living Mind, architecture-rung, promotion, or capability credit.

## Limitation carried forward

This Candidate intentionally does not repair publication-time parity for the optional scientific `--readiness-candidate` route. That route selects builder custody and a derived Candidate namespace, whereas ordinary scientific execution selects executor custody. A future packet with exact role-local scopes can therefore reject readiness at launch even if ordinary scientific registration passed. Current `LM-CORE-RIG` has no role-local scope, and the activation claim explicitly excludes this follow-up. The seam remains fail-closed and must be handled by separate work rather than laundered into this PASS.

## Conclusion

The Candidate truthfully installs exactly the seven independently qualified registration/preflight repair postimages on their exact canonical preimages, binds a compact green test surface, and preserves every known scar. **PASS** is warranted for this exact activation source-integration Candidate. A distinct Decision remains mandatory before canonical settlement.
