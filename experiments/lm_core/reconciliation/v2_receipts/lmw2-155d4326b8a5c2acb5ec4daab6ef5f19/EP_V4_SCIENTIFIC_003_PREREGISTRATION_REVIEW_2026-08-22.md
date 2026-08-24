# EP V4 scientific `_003` — independent preregistration Review

Verdict: **PASS**

- Work: `lmw2-155d4326b8a5c2acb5ec4daab6ef5f19`
- WorkSpec: `ef2d26d23eed50bdc91b10e8eb3b4d7c5cc7d8c3e7c5a92361e0b93e14c8861f`
- Candidate: `7ca51c8afbfdc98d39dddc14df7c7141f5ceb653003b0324a091c7a1f9425759`
- Contract Review: `04917362bd895a5f4a861058f152d325428e3c0b976508c6a9a93c6263b33a08`
- Reviewer: `fresh-lm-core-contract-referee`, session `20260822T163301Z-fresh-lm-core-contract-referee-d168ea57`

## Preregistration ruling

Scientific `_003` preserves the exact frozen scientific question, rung-0 claim ceiling, protocol evidence identity, preregistration bytes, seed corpus, deterministic runtime contract, and no-execution boundary of scientific `_002`. Only the authority/display/lease identities required for the fresh one-shot launch advance. No P0 preregistration or evidence-integrity defect was found.

The frozen artifacts resolve exactly:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Freeze JSON | 60,592 | `53a4f73c3dc5acbdd248be981d0ac9ec8274e0771c72cac4da8209f1fcbc4d7e` |
| Preregistration Markdown | 16,231 | `dbd1fd540b82713f59fc0a3b49ebb4017364ab7cc54240838faaa0d2710a15ae` |
| Seed manifest JSONL | 10,524,425 | `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3` |
| Science lock | 146 | `5b3bc030f9324578bdec68908e193a32bd654680e3b016b0b20837257282705f` |

The envelope binds exactly 28,824 seed rows, the same seed namespace and unit IDs, the same freeze and preregistration digests, the same raw-phase tolerance, and the same maximum-output bound as `_002`. Claim ceiling and required four-Review policy are byte-semantic equals to `_002`. There is no newly selected hypothesis, endpoint, threshold, exclusion, arm, seed, label, or evaluation rule.

## Authority, opening, and historical scar

Envelope Decision `4732a2816ccbfbd8df6a54b88f0addb3c9cd1cfc1560e9324919c88067fd0e06` is complete and binds exact `_003` envelope file SHA-256 `62a4adc5a3648f97c5210056262008894c7671d4ce97ac5fff84ed4cd3853f63`. The public launch commitment is `2881d7088b19b5c9a10d727be4c9f0dd1184c2dee25815c13050c2ae3f5db43d`. The WorkSpec opening is well-formed, hashes to that commitment, and consistently derives the lease identity and bounded output. This Review compared it in memory only and does not disclose or reproduce it.

The WorkSpec explicitly reads the preserved failed `_002` scientific scar installed by completed source Decision `b7ec47c51873e6919c6ff81b9361d913640a29c26f29be1b3c28529aab617110`. Exact seals remain:

- consumed lease `9d87e3ec9fc9a985b540ffc1af98f5e374f0b86bc2d679252c0d6a44166d30f2` / 1,077 bytes;
- execution start `2c9aa3fe94a8c5b65823db4905c2a415ad9c2614c3331ee4236bbf139f41c12e` / 630 bytes;
- empty chunk index and empty stdout at the empty SHA-256;
- failed-run scar `9fce12c99d2e27e1583150fd4ed9b030dc235b15ff76cf14f991ac133d847a9d`;
- failed runtime receipt `602851778e69833c4f659a4440821ad31064da39480584bd5cf6a3cd8a397353`;
- failed runtime state `91339e2a15da81b3395f24f0e81a040f808251b1897e424a7adb46189741771f`;
- failed stderr `34f855ecf96f953325fd91416e0ebeb808096f2e4f0faa520f53073c1baf8ba8`;
- failed handoff `0c53888a1b8941f8bee48c59f4f6c191b6e1b1959ab1bc86112fbb0006ce4d9e`.

That scar remains credit-false and records no corpus, publisher, RunReceipt, or scientific result. It is historical evidence of the lease-v2 validation defect, not a result and not permission to reuse the consumed `_002` opening.

## Candidate and no-RNG boundary

The Candidate adds only the 2,896-byte readiness receipt (`bac09616ff587395d822cc36f11136dbe75602a0971d90316bf325fbb4994ef1`) and changes no preregistration or seed byte. The receipt's empty stdout and 163-byte stderr seal reconstruct the expected `scientific WorkSpec is not execution-ready` rejection. At that point the closure lacked these Reviews.

Static inspection of the sealed runner order shows affected-work projection must be `execution_ready` inside `validate_authorization` before static hostile validation, scientific seed-plan loading, lease consumption, append-only output construction, or `ScientificSeedBank`/PCG64 construction. The exact lease and output targets remain absent, the Candidate tree contains neither root, and the handoff records no lease or output.

The affected closure now passes with contract Review present and only preregistration/software blockers. No new readiness command was invoked: the honest sole failure remains the only Candidate receipt.

## Attack ledger

1. **Protocol or claim drift:** resisted by exact freeze/preregistration/claim identities and equality with `_002`.
2. **Seed substitution or post-selection:** resisted by exact 28,824-row manifest digest, unchanged namespace/units, and unchanged seed bindings.
3. **Fresh opening leaks or reuses `_002`:** resisted by commitment-only verification and the distinct one-shot authority; no opening is reproduced.
4. **Failed `_002` scar becomes evidence or permission:** resisted by its exact credit-false seals and explicit historical-only role.
5. **Readiness probing consumes seeds:** resisted by the validated call order and absent lease/output/RNG.
6. **Preregistration Review promoted to a result:** resisted by the required later software and result Reviews plus separate execution.

Punches: none.

This is preregistration qualification only. It grants no software Review, lease, execution, seed draw, result, empirical finding, or capability credit. The reviewer did not rerun the freeze checker, seed validation, tests, launcher, RNG, publisher, or science.
