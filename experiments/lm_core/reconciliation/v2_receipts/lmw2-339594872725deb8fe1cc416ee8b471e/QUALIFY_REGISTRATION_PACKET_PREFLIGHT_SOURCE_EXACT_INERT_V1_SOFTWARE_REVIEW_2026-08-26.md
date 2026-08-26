# Software Review — registration packet preflight exact inert source

Verdict: **PASS**, bounded to inert source qualification only.

## Reviewed authority

- Work `lmw2-339594872725deb8fe1cc416ee8b471e`; WorkSpec `317a171276b912cee8da9b3f96195cd2fe4cb12689c51a467c5f47e4ad0da859`; Candidate `e5c132b8b58597fb5a564a23b014625f6d0bd31c1241afa3e32aa67a2de7101d`.
- Candidate clean-main parent `7831b9a1999277fde71182e247b5b1e137017a64` / tree `b5743dd3917ef9c0cc62ebcb57aa96078c834a40`; receipt commit `b9447a021a115d714498d2819bc5bdc959a3a0d3` / tree `0821bbce995977281d5ddd6e4ff9d9a245ecfd9a`; Candidate publication `bc1b217549427ee763d1276cb6487e8769e3fd2e`; closed producer tip `98fd00c49af8f284be7cf5b7b76fe8ae3478543d`.
- The WorkSpec and Candidate content-addresses independently recompute exactly. The Candidate delta from its clean-main parent is one added operational receipt and no source file.
- Receipt postimage SHA-256 `42ee203e09e0ea66ef46d37d12a1539535c23f330490b5bf660fbd5ab32b6bcf`, 8,598 bytes. Bound stdout is 1,388 bytes, SHA-256 `b2a01c564f651b8f8a1255600d792f7c901bc44f92fd9c2f69bed0a7e434408c`; stderr is empty, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The immutable operational run records exit 0, no truncation, 83.362049 seconds total wall custody, and a 360-second outer timeout.

## Exact donor and mechanism audit

- Donor `6bc25604b0c4ac16494f489306b43a088c6dcb17` / tree `b751fddeb6238991bfc973763341c3adcebf0079` has the sole parent `29f5995d4d3df44180ec8d7df71efa72aa4e8abc` / tree `85bc276f645543fdf72e318e07dadc819c168652`.
- The donor modifies exactly seven existing paths: runtime documentation, Hermes launch preparation, research runtime, two LM-core test modules, `foundationctl`, and its focused test module. No rename, addition, deletion, or whitespace error is hidden in the donor delta.
- Independent reconstruction of every preimage/postimage Git blob, byte count, and SHA-256 yields compact inventory SHA-256 `8066b2938b0a5b1556c9f7f68c3df3310f4e832cc68b8f1efd6663cb9b5be7ee`.
- Static review confirms the implemented boundary: WorkSpec publication checks current packet/launch-role leaseability before object publication; `lm-run-preflight` accepts an exact HEAD-bound WorkSpec digest and performs the cheap packet/role check before full causal replay; derived Candidate scope participates in engineering admission and collision checks; role-local scope uses the same exact-membership rule as session acquisition; engineering retry capability is explicit and digest-bound while scientific retry remains rejected; `researchctl run` requires and validates the commit/tree/WorkSpec/command/actor/flag-bound preflight before context construction and isolated execution preparation; Hermes includes the active WorkSpec digest in its required preflight invocation.

## Bounded evidence and preserved scars

- The bound stdout reports PASS in 11.7462 seconds: six focused tests, all 29 work-object tests, all 15 Hermes-adapter tests, and all 12 research-executor tests. This is 62 invocations / 61 unique tests. Suite counts, labels, elapsed times, source commit/tree, inventory digest, zero canonical source writes, and zero activation/integration/scientific/result/credit claims all match the WorkSpec.
- I did not rerun those tests. I independently checked their immutable receipt, output, source, inventory, and custody bindings and inspected the complete donor diff.
- I deliberately did not rerun the research-runtime module. Its prior result remains 29/31 with two errors caused by the two pre-existing WorkSpecs `7c1bf5ba818fa82e5744080ba148c6bc5f7c3d5a8976f385ac9ec2d0e808d217` and `ac3ae6d835363e323a3b9603a255b7e187d533616420722f9b2419fcd0de3d96` under `lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b`.
- I deliberately did not rerun broad `tests/test_foundationctl.py`. Its prior 600-second hard timeout, exit 124, and absence of a terminal summary remain an explicit non-pass and non-gating limitation.

## Adversarial disposition

- Source substitution resisted: exact parent, donor, trees, path set, blobs, byte counts, and inventory digest agree.
- Candidate/receipt substitution resisted: the self-hashes, clean-main seal, one-path Candidate inventory, receipt bytes, environment, argv, stdout, stderr, exit, and producer identities agree.
- Authority escape resisted within the claim: the Work is dependency-bound to the completed packet-amendment Decision, and the run wrote no canonical source or activated bytes.
- Retry laundering resisted: the new-attempt bit is included in the preflight capability; direct scientific retry remains categorically invalid.
- Overclaim resisted: this PASS grants no activation, import, integration, policy, theorem, formal, scientific, empirical, safety, Nursery, Living Mind, architecture-rung, or capability credit.

## Limitation carried forward

The publication-time role check intentionally covers the WorkSpec's ordinary launch role. A scientific `--readiness-candidate` launch instead uses the builder plus a derived Candidate namespace. Under a future packet with exact per-role scopes, publication could therefore succeed while that optional readiness route later fails its (correctly fail-closed) launch preflight. The current `LM-CORE-RIG` has no role-local scope and this inert Work executes no scientific route, so this does not defeat the exact claim. Activation or a follow-up repair should add a combined scientific-readiness publication test and decide whether registration must prove both routes leaseable.

## Conclusion

The exact donor is truthfully qualified as a bounded, scar-preserving, inert packet-scope admission repair source. It is not active merely because this Review passes. Importing the seven postimages still requires a distinct activation-aware Foundation Work, independent Review, and Decision.
