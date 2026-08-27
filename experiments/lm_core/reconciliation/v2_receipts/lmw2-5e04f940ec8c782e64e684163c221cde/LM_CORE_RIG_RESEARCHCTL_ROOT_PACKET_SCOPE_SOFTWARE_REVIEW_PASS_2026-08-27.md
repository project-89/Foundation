# LM-CORE-RIG researchctl root packet scope — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260827T154734Z-fresh-lm-core-software-referee-b95d8da7`

Method: fresh FATAL-capable static Git-object, byte, WorkSpec, Candidate, and committed-receipt audit only. I did not rerun the registered command, execute tests or a checker, inspect or execute science, publish or recover a result, modify `researchctl`, or mutate canonical `main`.

## Exact target and custody

- Work: `lmw2-5e04f940ec8c782e64e684163c221cde`.
- WorkSpec: `afe03dbd48624f7c7976afc277901a02720d2b4abafa7715e7f8286eb6c71681`; its canonical object digest recomputes exactly.
- Candidate: `aa71a45e960b2d8dcc676c2bb849302f2876400b6d6ba518ddeb5b543548e6f1`; its canonical object digest recomputes exactly.
- Registration base commit/tree: `32b66aa0d22d3db5fad32852ce264369f76724ec` / `f1d1233489a33d5ca909b3efc1fb280f647052fe`.
- WorkSpec publication commit/tree: `9ba177330ebce344df186a4e8f96541a7804f049` / `bbe70bc37bac4a8564979e7ce9106777e14eb20d`.
- Settled authority and Candidate parent commit/tree: `82fcf1bba7c2dd9b36a9ef656a1380d538fc7d1f` / `0ae6fcaf0cc2acf04d02a3914c24ae837af8b5e2`.
- Candidate commit/tree: `bf04416bec7cf0ece44e796b850626f38babed87` / `bfcda4da00d14b784c71fffe95f1750725459939`.
- Candidate publication commit/tree: `223a5ea7d466d0cd8f4e01a6d16ac66e6d6c3071` / `656c0f7b62bb11fcba25e1d5e71a4ab5a8682782`.
- Clean producer-closure tip/tree: `d790443ef8a9b1d20b6c1c5b3feabb539504fc69` / `4c3b00f18b0fc1a9ae688f6f677d855baac069f1`.
- Author actor/session: `codex-retention-sensitivity-v12-author` / `20260827T154022Z-codex-retention-sensitivity-v12-author-41e21ad2`.
- Producer actor/session: `codex-retention-builder-v1-4` / `20260827T154314Z-codex-retention-builder-v1-4-47e1267c`.

The reviewer actor and session are distinct from both author and producer. The WorkSpec permits `software_reviewer`, requires author/reviewer and producer/reviewer separation, has engineering gate, generation zero, no dependencies, exactly one required software Review, and no immutable RunReceipt or separate-executor requirement.

## Exact packet delta

The preimage of `program/packets/LM-CORE-RIG.json` is identical at the registration base and settled Candidate parent:

- mode `100644`;
- Git blob `8b901376d63841cb572a2fe1024f4a7c8145cb75`;
- 9,840 bytes; and
- SHA-256 `41976a891ada5e7d4fe1dee91db81340396a3c38c07643c3d5a26a10ff909820`.

Its `write_scope` has exactly 97 entries, all unique, with no `researchctl` entry. The Candidate postimage is:

- mode `100644`;
- Git blob `ec6346d1511e81ab0cf85044b354ad0d594b25df`;
- 9,859 bytes; and
- SHA-256 `87bab37f85c4424cb843ce94c5c62c001f31d37d846a7f7ccac9d2e96e2e95e7`.

The postimage `write_scope` is exactly the complete 97-entry preimage sequence followed by one terminal entry, `researchctl`. It has exactly 98 entries, all unique, and `researchctl` occurs exactly once. Every non-`write_scope` JSON field is equal. Both files are canonical stable JSON and lack `role_write_scope`.

The raw postimage is byte-for-byte the preimage with only this single literal tail replacement:

```text
    "Foundation/Rung0_Substrate/KuramotoTopologyTransport.lean"
  ]
}
```

becomes:

```text
    "Foundation/Rung0_Substrate/KuramotoTopologyTransport.lean",
    "researchctl"
  ]
}
```

No preceding entry, order, role assignment, packet stage, transition, claim, or other packet byte changes.

## Command, receipt, and Candidate inventory

The WorkSpec contains exactly one command, `AMEND_RESEARCHCTL_ROOT_PACKET_SCOPE`. Its stable argv SHA-256 is `dc2e6cb2d5a9a2b2c9a55fdb11d1a2ce0fb8986351dfa99416df874171b8326f`; its expected environment SHA-256 is `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

The committed focused receipt is:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-5e04f940ec8c782e64e684163c221cde/AMEND_RESEARCHCTL_ROOT_PACKET_SCOPE.g0.afe03dbd48624f7c7976afc277901a02720d2b4abafa7715e7f8286eb6c71681.operational.json`

It is 3,628 bytes with SHA-256 `af8e20c63ec5084e8f0cace3faf99662e763a0188b4da8b594a48d6db5c3398f` and Git blob `7defe03643cc0a2ec5d953337056b363cf722c1f`. It binds the exact Work, WorkSpec, command argv, authority commit/tree, producer actor/session, and matching expected/actual environment. It reports exit code zero and `passed: true`; stdout is 260 bytes / SHA-256 `ec35c19bf590834406ac96e828fbfc8f7d10b39046b1a70afb5a8bef50db571f`, and stderr is empty / SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. This Review authenticated those committed bytes and did not rerun the command.

The Candidate changes exactly two paths: the added receipt above and the modified packet. Its `changed_paths`, two-row `content_inventory`, modes, changes, byte counts, Git blobs, and SHA-256 values agree with the Candidate tree. The Candidate's sole focused-receipt row agrees with the committed receipt.

## Sole-parent publication topology

The complete custody chain is linear:

1. `9ba177330ebce344df186a4e8f96541a7804f049` has sole parent `32b66aa0d22d3db5fad32852ce264369f76724ec` and adds only the research manifest and WorkSpec.
2. `82fcf1bba7c2dd9b36a9ef656a1380d538fc7d1f` has sole parent `9ba177330ebce344df186a4e8f96541a7804f049` and settles the three generated projections plus the registration handoff.
3. `bf04416bec7cf0ece44e796b850626f38babed87` has sole parent `82fcf1bba7c2dd9b36a9ef656a1380d538fc7d1f` and changes only the packet and focused receipt.
4. `223a5ea7d466d0cd8f4e01a6d16ac66e6d6c3071` has sole parent `bf04416bec7cf0ece44e796b850626f38babed87` and adds only the exact Candidate object.
5. `d790443ef8a9b1d20b6c1c5b3feabb539504fc69` has sole parent `223a5ea7d466d0cd8f4e01a6d16ac66e6d6c3071` and adds only the producer handoff event.

There is no competing Candidate, Review, Decision, RunReceipt, result publication, recovery journal, or science object in this Work's closed Candidate lineage.

## Authority-escalation attack

The amendment changes packet write-scope eligibility only. It does not change the root executable. At both the Candidate parent and Candidate commit, `researchctl` remains mode `100755`, Git blob `c0261c5eb51537f866a5650502d607979fa2301b`, 945 bytes, SHA-256 `6147d9d40c684d9f5ba8d727a00b2df7725605462fa054fd42e9126c857145b0`.

Packet `write_scope` is only a boundary within which a later, separately registered WorkSpec and assigned role may request a write lease. This Candidate supplies no source postimage, command grant, future-process nonce, execution lease, publication fence, result corpus, review of `researchctl`, or Decision. The WorkSpec's own write scope is only the packet and its generated focused-receipt directory.

The source/process/science escalation attack is therefore resisted: the exact Candidate grants future packet path eligibility for a separately governed source Work and nothing more.

## Punches and ceiling

Punches: none.

This PASS is limited to the exact credit-false rung-0 claim: the LM-CORE-RIG packet may append the absent root path `researchctl` exactly once after all 97 prior entries while preserving their order and every other packet byte. A distinct Decision may activate only that packet postimage.

This Review does not activate, modify, validate, test, inspect, review, execute, publish, or recover `researchctl`; does not authorize any process invocation; and grants no source, test, CI, scientific, empirical, learning, memory, result, publication, recovery, integration, capability, safety, or architecture-rung credit.

## Verdict

`PASS` — the exact packet delta, command receipt, Candidate inventory, actor separation, and sole-parent custody resist substitution and authority-escalation attacks at the narrow claim ceiling. The amendment is fit only for a separate credit-false Decision that activates the one reviewed packet-scope append.
