# LMHYP-0013 Nursery transaction lifecycle source-stage software review

Verdict: **PASS**, bounded to exact source custody. This grants no Lean theorem credit and no serializer, filesystem, scheduler, database, or concurrent-executor refinement claim.

## Evidence audited

- WorkSpec: `aaac1880438d5061057d52bb9c26b100c407d1e2e4230d9b4f69cebdd0dc61ca`.
- Candidate: `9ad077692a67744241661c52974d4d8d7aba7ef06cdbe47bf9f0e4d0d5d07d31`.
- Candidate commit/tree: `ee871e74fbc5fbdfc92adf11fba20c4f3b9079fa` / `9eb7f0983c97788bde53a6efc193e094994c9b18`.
- Clean parent: `d15663d8b225bc9ca320f293f7e44b5b86321f45`, exactly matching the Candidate's sole parent and clean-main seal.
- Source identity: `Foundation/Rung0_Substrate/NurseryTransactionLifecycle.lean`, 10743 bytes, SHA-256 `043ff87b417df87c7e24366ddcba507f6cba2f5beb1bde2b1ae8b4eddf1bd4fb`.
- Source-stage operational receipt: 5147 bytes, SHA-256 `335c05bd0e6b28673c46759876ddac960244eab4430852da3e1e508aacda371b`, exit 0, empty stdout/stderr, with argv and environment digests matching the Candidate.
- The Candidate object check returned PASS. Its candidate commit adds exactly the frozen source and work-local operational receipt; the later lineage adds only the Candidate object and handoff event.

## Adversarial findings

1. **Abort is pure and exact.** It clears ownership while preserving immutable identity, learned state, causal metadata, and version. Begin followed by abort is an exact round trip from an unowned state.
2. **Commit has a narrow lifecycle.** A supplied current-owner witness authorizes installing the proposed learned state, clearing ownership, preserving identity and metadata, and incrementing the natural-number version exactly once.
3. **CAS rejection is explicit.** `tryCommit` rejects stale versions and wrong owners and returns the exact committed reference state only when both checks match. Learned state is never compared.
4. **No concurrency laundering.** The source is a pure typed reference machine. It does not claim atomicity or durability for any concrete serializer, database, filesystem, scheduler, or concurrent executor; those remain separate refinement obligations.
5. **No proof escape.** The source contains no `sorry`, `admit`, `axiom`, `unsafe`, or `IO`. This review did not run Lean; formal qualification remains a separate gate.

The frozen source is fit to enter formal qualification. Any theorem credit requires a separate focused Lake receipt, independent review, and Decision.
