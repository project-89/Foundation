# Nursery cue-association P2 rule probe V1 — independent software Review

Verdict: **PASS**, only within the WorkSpec's credit-false Rung-0 engineering
ceiling. This is a static Review of Candidate
`a10b89001efdd7240ce0c39f72de1b139636249196634b885b0119204efb1432`
for Work `lmw2-3d02b7649019dfd1213d951c8cdad5c0` / WorkSpec
`4d080fc4b2f01e5ec4d7eb351d18f4275c1d3809955424facb4ab388849670f6`.
No test, checker, result computation, dynamics, RNG, scientific seed,
preserved run, publisher, recovery path, main mutation, or Decision was invoked
by this Review.

## Exact custody

The closed producer tip is
`03955dbf817f4f04e4c3db491c84b5afccd27eb3`, tree
`64ed5a115fcc71def53a8c5f17778f5fc6aa6160`. The WorkSpec and Candidate
objects independently recompute to their named digests. Candidate commit
`f88a1360c4a6d5ec357b1a3e87163e865d268c25`, tree
`4df1da1b1e8c763d579e256afcac819ecc2b4cb4`, has exact registered parent
`76b7a015560221f534a4e5f8fcba304e9aec3eb4` and adds only the eight reviewed
postimages plus the focused operational receipt.

The eight additions byte-match donor
`ea8b2a7c6deafba7bc9d5bcc0a10e3cdc8387993`, tree
`6e04784d7b396b7a830d2de68f8ea96f3c271b79`, relative to authority
`af1837b07e741b7bbcc4d6c9c4edcf9f8e44815e`, tree
`7a919dcf94bedaba12d24d914928fb70965613b8`. Their independently rebuilt
preimage/postimage inventory is
`73fcd00f659652805bbe2bbbde3f85c161241a47eab8af6dba87cb2be7d96cc4`.
The postimage SHA-256 identities are:

- `README.md`: `0a13736035ce2f11c389256e15388fd1d312be5840b2f6d2e711579cba6f1bec`;
- `__init__.py`: `a9e87c2beb3bc14d01a787ed0c7518c6ea4ac016c8ade95a471b4a91c845cef1`;
- compact result: `43fe4ad8d23869080b62b7a6ad342ca776fedae3fce31a80c6fdbed9a9c41ac1`;
- `model.py`: `0397f397a7a25f385eb37725ed9ec1debf0705fe6410b3dd28546750518ef56a`;
- `runner.py`: `2e42cca6a3fcff9e4c3691088ead15b6b3cc588245e6eae1f57a96ca586baefb`;
- source contract: `35c97f4aee6de7fccbfb842521a38530ecc552260cc5d5b4a0ff641e0311b94d`;
- frozen design: `2d3b52fb658e313e320d7629c2780a56c5887f9e19161922aa3510eb9ef5aa3d`;
- six-test module: `3911ebf1719b43dda476fce74e624cdd9fcbd10b05a051ecc7b3e0ad920bcce8`.

Runtime receipt
`10c5ea9b714f67ae0e916e9205cdd5b5e1c03c24fe260e7432418b02e6169ee9`
recomputes after removing its self-digest. It binds the exact Work, WorkSpec,
Candidate, closed tip/tree, authenticated environment, exit zero, complete
1,015-byte stdout, and empty stderr. The stdout receipts one six-test focused
suite and one exact summary recomputation, with zero perturbation, zero RNG
calls, no scientific seed instantiation or execution, and no credit. These are
authenticated receipt facts, not reruns by this referee.

The sole dependency Decision
`3992c6df7825b3c3dbec3437827f638db9bbbe51ea15eb8758a034ed4d9a926a`
also recomputes, binds predecessor WorkSpec
`fad25881b48840b251c523f70a256d21cb87ffe2e0cf5f3ea93a978737587319`,
and has disposition `complete`.

## Rule and control audit

The implementation matches the frozen two-by-two design. TRM and CRM use the
same literal global running mean, differing only in transient versus completed
labels. TNLMS and CNLMS use the same source-local normalized prediction-error
update with denominator seven and learning rate one, again differing only in
label timing. All four consume the same eight replayed samples without
feedback into the dataset. Static inspection finds no random namespace, RNG
helper, perturbation generator, or scientific-seed conversion in the model.

The sealed result gives exactly:

- `TRM`: fail; target leakages `0.6968`, `0.8367`, transport fails;
- `TNLMS`: fail; target leakages `1.2615`, `1.5615`, transport fails;
- `CRM`: pass; leakages `0.0080`, `0.0033`, clean map and transport;
- `CNLMS`: pass; leakages `0.0054`, `0.0293`, clean map and transport.

All eight completed-label endpoints pass. The zero-A transport, exact ideal
algebra, ideal shared map, and ideal transport controls pass. The transient
running-mean baseline failure is reproduced. Hence the first-true classifier
reaches exactly `P2_RULE_TRANSIENT_LABEL_CHOICE_DOMINANT`: changing label timing
repairs both aggregation arms, while changing aggregation alone under transient
labels does not. This exonerates running-mean aggregation as the dominant cause
on this exact seedless P2 vehicle; it does not establish generalized learning
or recall.

## Authority ceiling

No punch remains within the registered scope. One distinct COMPLETE Decision
may recognize only this deterministic P2 rule localization, qualify the exact
seven source postimages, and make their protected activation effective. The
result and operational receipt remain evidence, not activated source. PASS
grants no scientific result or seed access, retry, recovery, RunReceipt, result
publication, lease, journal, incident, preserved-run or publication-fence
authority, learned-recall or frontier credit, P3--P5 generalization, capacity,
growth, Nursery, Living Mind, architecture, safety, biological-memory, or
capability claim.
