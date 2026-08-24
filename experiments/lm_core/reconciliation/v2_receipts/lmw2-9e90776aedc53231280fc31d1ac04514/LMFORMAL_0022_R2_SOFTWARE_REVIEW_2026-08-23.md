# LMFORMAL-0022 R2 software Review

Verdict: **PASS**, at the exact rung-0 formal claim ceiling.

This independent Review reused the sealed Candidate, receipt, and preserved logs. It
did not rerun Lake, Lean, any build, test, producer command, or proof computation.

## Authority and topology

- Work: `lmw2-9e90776aedc53231280fc31d1ac04514`
- WorkSpec: `c8f0ce1b1cd9fcdd80d6ee31df110c01b5badc0ede2bda8db7af4abe2b486b6f`
- Candidate: `3cd0a158b9d2f90f66bb937994c53decd42428d0578c71f408483fbf477f356d`
- Clean authority commit/tree: `f436e6b356edcce3707e25d6ba9326e9a09dae2c` / `a1ae0cd949451d2632181703b97d4679cd6a0f5b`
- Candidate commit/tree: `61b9b2495e277c4ea50fbf213e9f19d885ee21cc` / `b705688a16f9c4730db0e126c1104c4cabfe4daa`
- Candidate publication commit: `d7111a0f9fc35034e411d13f1bfdf518f74977b8`
- Preserved close tip/tree: `e6eb946f87c5939f11367e8a24a38732d67deebf` / `2da54cd4e7204b588e723502e90f912e67f2b023`

The WorkSpec and Candidate stable-JSON self-digests reproduce. The Candidate has the
recorded clean parent and introduces exactly one added, in-scope focused receipt; its
mode, Git blob, byte count, and SHA-256 match the Candidate inventory. The WorkSpec on
canonical `main` is byte-identical. The authority-bound source is
`Foundation/Rung0_Substrate/StuartLandauNoPotential.lean`, 9,435 bytes, Git blob
`2e1a649c47c0045a0901fbd073144bfd91412972`, SHA-256
`cfdf61f6087f87032c51c3184cf6caec2017c0ca2ca92e2ef3ccc89deadf26fd`.

The WorkSpec also binds the completed source dependency Decision
`7e3e2b3b70beb44bc1c32e2143db7f3edb5d8d617147266f3b8cdcf9e311b280`.

## Receipt and log seals

- Operational receipt self-digest: `7a2dbf31d9be9981f4fe318dc91fb354ef5e5f52718394f1bcd06b8f88add938`
- Focused receipt SHA-256: `e0e933d4d7bee4bf9fb2803d02cdd7679acf22a0318f6d36f6ba8f22064b6992`
- Exact argv SHA-256: `b1365c12035b296c0bda7f19437f22278ecd0f78d8d9838a53f8906925ec0ea1`
- Environment SHA-256: `b363bf7b1918d330aa0440211a618d3e570ada118566b6523b0514f968b1ed6f`
- stdout: 5,032 bytes, SHA-256 `d174065517d1efd730e589cf72e9edff62576f257794ecd0fbf97bd91d1690e2`
- stderr: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Handoff content SHA-256: `8276be728808c52c6883cecf859aa75d0a14d752812b4c4f4145ed4a3a36fcc4`

The exact command was `lake --no-cache build
Foundation.Rung0_Substrate.StuartLandauNoPotential`. The receipt records exit zero,
`passed`, empty lifecycle and cleanup error lists, a published matching Candidate, and
credit false. Preserved stdout ends with the named module built and `Build completed
successfully (8502 jobs).`; stderr is empty. The disclosed stdout also retains replayed
dependency and linter warnings. Those warnings do not falsify elaboration but prohibit
warning-clean credit.

## Claim ceiling and adversarial findings

This PASS supports only the registered statement: at this source tree and toolchain,
the module elaborates the named finite mixed-partial obstructions, excluding the
stated global C2 Euclidean scalar-gradient representations. It grants no broader
no-Lyapunov or no-local-potential result, stability, empirical, physical, capability,
integration, or higher-rung claim.

- Source/object/extra-path substitution: resisted by exact dependency, source,
  WorkSpec, Candidate, clean-parent, and one-path Git seals.
- Command/environment/receipt/log substitution: resisted by the matching registered
  argv, environment, focused/external receipt, stdout, stderr, and handoff seals.
- Focused-build inflation: resisted by naming exactly one module build and preserving
  all dependency and linter warnings; no full-project or warning-clean claim is made.
- Formal-to-scientific or capability inflation: resisted by the exact rung-0 ceiling.

No P0 punch or scientific-claim invalidity is present. Remaining style warnings are
backlog material under the declared stopping rule.
