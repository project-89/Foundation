# Formal Nursery transaction invariants software Review

Verdict: **PASS**, at the exact rung-0 formal reference-model ceiling.

This independent Review reused the sealed Candidate, receipt, and preserved logs. It
did not rerun Lake, Lean, any build, test, producer command, or proof computation.

## Authority and topology

- Work: `lmw2-b30f4e0d499b082e34c4666766181fdd`
- WorkSpec: `e5d2b2b0cb5f4c55b901f6f55c2029cf6f6607750f9330482eb2894b970284ec`
- Candidate: `662a63bb4e32153d74ef4f3125c79a884b8dab7c5c56344439a6b1d20e067479`
- Clean authority commit/tree: `27d9ebd822255dcb6507dfde12a5cc318e3c426e` / `09d700e3b6767a7c623b4c8e9693b42016d72881`
- Candidate commit/tree: `d648746a81ab829eb7ad0e4b6ac7e23b5ff0169b` / `08beaeed5382683bd77511523c7a7f01026d91bc`
- Candidate publication commit: `113e029b1ac722a70e9743a299f3178b68854948`
- Preserved close tip/tree: `42913614e0d827da05a9df7db32d3090b525d8c1` / `61d668ad8b36df52900f706431c1edc6add76ad8`

The WorkSpec and Candidate stable-JSON self-digests reproduce. The Candidate has the
recorded clean parent and introduces exactly one added, in-scope focused receipt; its
mode, Git blob, byte count, and SHA-256 match the Candidate inventory. The WorkSpec on
canonical `main` is byte-identical. The authority-bound source is
`Foundation/Rung0_Substrate/NurseryTransactionInvariants.lean`, 5,280 bytes, Git blob
`4e205f9c175956ebf142d40717948749e1785b25`, SHA-256
`cd2951f53934900c5e7b42ac6e55671ffb9f23c0cedd029568ab79ae4365031c`.

The WorkSpec also binds completed source dependency Decision
`bdc5064f3d7a14d327063d8b3c508e384c4eac06a6f4ba8c54ff0b4f05214a1b`.

## Receipt and log seals

- Operational receipt self-digest: `b0af7dd0c2de87a3402713f20f559de58c7350700181178c3ef4e2e0cf8c3403`
- Focused receipt SHA-256: `0a309ebdfeeb78674b05dee9fdfebfdbf2b43569c117afc34c02edbc2b49a3c7`
- Exact argv SHA-256: `fa4e8d2d610be47b92586f081f77886fd481d1f17678e58cfdcc140cc760fdec`
- Environment SHA-256: `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`
- stdout: 126 bytes, SHA-256 `9a81bc8c6cc0f55f03249b5f9aa166881a6bb7cb300706417d3bb1da6f37d402`
- stderr: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Handoff content SHA-256: `1f5f0ef40c4a9b101193c170f1256048465c03a8ffc95d56ac1ff90ef4d00f9b`

The exact command was `lake --no-cache build
Foundation.Rung0_Substrate.NurseryTransactionInvariants`. The receipt records exit
zero, `passed`, empty lifecycle and cleanup error lists, a published matching
Candidate, and credit false. Preserved stdout reports the named module built and
`Build completed successfully (8494 jobs).`; stderr is empty.

## Claim ceiling and adversarial findings

This PASS supports only the registered statement: at this source tree and pinned
toolchain, the typed Nursery checkpoint reference model elaborates its restart,
answer-learning separation, and unique consequence-owner invariants. It grants no
serializer equivalence, runtime atomicity, crash recovery, organism intelligence,
empirical behavior, capability, integration, safety, or higher-rung claim.

- Source/object/extra-path substitution: resisted by exact dependency, source,
  WorkSpec, Candidate, clean-parent, and one-path Git seals.
- Command/environment/receipt/log substitution: resisted by matching registered
  argv, environment, focused/external receipts, streams, and handoff seals.
- Focused-build inflation: resisted by naming exactly the qualified module build and
  denying full-project, runtime, serializer, or crash-recovery qualification.
- Formal-reference-model to living-system capability inflation: resisted by the
  explicit rung-0 reference-model ceiling.

No P0 punch or scientific-claim invalidity is present. Runtime implementation and
equivalence work remain separate backlog items under the declared stopping rule.
