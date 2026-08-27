# `researchctl` root packet-scope Decision

Disposition: **complete**

This Decision recognizes only the credit-false packet-authority amendment bound by:

- WorkSpec `afe03dbd48624f7c7976afc277901a02720d2b4abafa7715e7f8286eb6c71681`
- Candidate `aa71a45e960b2d8dcc676c2bb849302f2876400b6d6ba518ddeb5b543548e6f1`
- sole PASS software Review `e434040770ccd4e4f0bbf21835fe3ce275d7ea3b0df5f86f10555a39f7999298`
- Review report SHA-256 `6aa3624245f00f1ed55aefea7b17452d40e7e3f358a0d96a3ce516fbfcf29d52`

## Authenticated lineage

The Candidate content commit `bf04416bec7cf0ece44e796b850626f38babed87` is the sole-parent
child of clean canonical main `82fcf1bba7c2dd9b36a9ef656a1380d538fc7d1f`, with Candidate tree
`bfcda4da00d14b784c71fffe95f1750725459939`. Candidate publication is
`223a5ea7d466d0cd8f4e01a6d16ac66e6d6c3071`; producer closure is
`d790443ef8a9b1d20b6c1c5b3feabb539504fc69`. The independent Review report commit is
`4f2c50f1d1af359466316fb11a67cfc6b791dee2`; Review publication is
`a2d7ae8cc242f1e50b6500aa3cb1ad86c65af736`; closed Review custody is
`280d087fdc88218125e47e36318422c677d742e2`, tree
`35185c0017f7e8d81a3f019b15327caca882e72e`.

The Candidate inventory contains exactly two paths: its immutable focused operational receipt
and `program/packets/LM-CORE-RIG.json`. The receipt is 3,628 bytes with SHA-256
`af8e20c63ec5084e8f0cace3faf99662e763a0188b4da8b594a48d6db5c3398f`; it reports the
registered command passed with exit zero, empty stderr, and the frozen command and environment
identities.

## Exact packet effect

The packet preimage is 9,840 bytes with SHA-256
`41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`. The reviewed
postimage is 9,859 bytes with SHA-256
`87bab37f85c4424cb843ce94c5c62c001f31d37d846a7f7ccac9d2e96e2e95e7`.

Every packet field other than `write_scope` is unchanged. All 97 prior unique entries remain
the exact ordered prefix. The absent root path `researchctl` is appended once as the 98th and
final unique entry. `role_write_scope` remains absent.

This completion grants only future LM-CORE-RIG path eligibility for a separately registered,
reviewed, and adjudicated Work to propose a change at root `researchctl`. It does not recognize
or activate any `researchctl` source or test postimage. In particular, it does not activate the
unmerged source donor, modify `experiments/lm_core/tests/test_research_runtime.py`, or authorize
the exact-runtime bootstrap implementation.

## Denied authority and credit

This Decision authorizes no process invocation, including no `researchctl publish-result`
invocation. It does not publish or recover the Nursery V1.2 result, create a RunReceipt, launch
or retry science, inspect or change experimental data, review or adjudicate scientific evidence,
or activate any dependent Work.

It grants no source, test, CI, execution, result, publication, recovery, scientific, empirical,
learning, memory, capability, safety, integration, promotion, or architecture-rung credit.
Those are separate gates with separate causal objects. No test, checker, command rerun, science,
result publication, or recovery was performed during this adjudication.
