# EP V4 scientific execution: contract review

## Verdict

PASS, with no P0 punches.

This is a pre-execution contract Review of Candidate
`fe141a771db8270c9c4d220081a9e6b87190030f322a726f61fd58f8f3c55b97`.
It authorizes no execution by itself. I inspected immutable objects, frozen
source bytes, Git topology, and the failed readiness receipt only; I did not
rerun science, tests, static mutants, or instantiate RNG.

## Object and custody contract

- Work: `lmw2-86f0f1d9bbc51ed68b7799f1794272df`.
- WorkSpec: `df4c8b260e7935adc95777a638d5823449a38b43c3a4432af5a2803ddd7ecc6b`.
- Clean Candidate parent/tree:
  `223ed04ae18a51cf1c8e05f3939d7cf30a403f37` /
  `f5688f8bc496392c6b041d5b19dc645dac8ab904`.
- Candidate commit/tree:
  `77b6c6b03c89360cdfb7097c2a93f10a2f88083f` /
  `b2504169e3b373f119f642686f3a9a61ff5a21eb`.
- Candidate publication: `1037019ec70845ba49d09a1af9621241fe250804`.
- Closed producer tip/tree:
  `d5fd6d2b38c21d972452bd55509a554562adc695` /
  `bb0becd5a59f4c763615c855a25ffdcde224d684`.

The WorkSpec and Candidate object digests recompute exactly. The Candidate is a
direct clean-parent child and adds exactly one regular file: the 2,896-byte
focused readiness receipt
`experiments/lm_core/reconciliation/v2_receipts/lmw2-86f0f1d9bbc51ed68b7799f1794272df/RUN_EP_V4_SCIENTIFIC_EXACT.operational.json`,
SHA-256 `7d8803fd5966b9f9da36f9bfacfbee6216c1271d10f431b970fab97b2cc19793`,
blob `2bdfd7df303da85b0ed6b202ccfdd08da7d9a10b`, mode `100644`.
It adds no lease, output, source, envelope, seed, preregistration, or result.
The producer handoff is complete with empty dirty paths and states that the
command stopped at the pre-review gate before lease consumption.

## Frozen contract

The display identity is exactly
`LMEXP_TWO_SLOT_EP_V4_SCIENTIFIC_EXECUTION_002`. The sole Rung-0 claim ceiling
is exactly:

> One governed execution of the frozen finite five-label reciprocal two-slot
> toy.

The WorkSpec requires clean-main custody, an immutable RunReceipt, a distinct
executor, and contract, preregistration, software, and later result Reviews. It
is scheduler-classed `experiment_heavy`. Its write scope is exactly the one
nonce-derived lease claim, one nonce-derived output directory, and this Work's
focused receipt root. Its single exact command has no seed, retry, resume,
overwrite, pilot, threshold, or analysis override.

The sole dependency is complete engineering-envelope Decision
`67f12dc8d065ecb11a6bf3cdad687db52b4d5b55c28eb78bafc362af6f36468f`
for WorkSpec
`a07fb79855246666a161ced0249f7115b92a29845943eaeb19b6d6754c324ba8`.
The Decision digest recomputes, its identity-only scope remains credit-false,
and integration commit `74a0269a0aec1b288aabee91f60d0ff3d1504584`
is ancestral to the Candidate parent.

The tracked envelope is exactly
`EP_V4_ENGINEERING_AUTHORITY_002`, 6,662 bytes, file SHA-256
`03ca0e50eeeff195bf315d3ae6ab0ef2472888175e2292b05ab54720515fa924`,
and recomputed embedded self-seal
`677f497af9ea666fe4ab67944ee3e41bb25c7f66bc0f1286a6987aa1e95acc36`.
Its engineering ceiling remains credit-false and authorizes no execution or
scientific seed use without this separately governed Work.

## Exact launch boundary

The one command binds the exact envelope path and file SHA above, engineering
Decision, scientific display ID, nonce-derived lease and output identities,
48-hour-or-less UTC window, single-thread variables, pinned wrapper, and
environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
Its stable argv SHA-256 recomputes as
`7fa5109109576eab77c0f700ac454931d0e309bc40b5bf4e0ce70cf5c66d96b4`
and equals the focused receipt.

The revealed nonce
`e8f7cea57d0fff8c62610a0c8233662667299d77c8550592c87774fd280d84f4`
opens the envelope commitment exactly as
`59ef9792edc1db99a11224b8851b2df3d68dad817165163c623d525c9f1a7369`.
Its lease ID and output path are derived from the same nonce.

## Honest readiness failure

The sole focused receipt has exit 2 and `passed = false`, zero stdout, and
163-byte stderr SHA-256
`62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd`.
That seal reconstructs exactly the fail-closed JSON reason
`scientific WorkSpec is not execution-ready`, with `scientific_credit=false`.
At Candidate closure, object validation passes with exactly the three expected
missing pre-execution Reviews and no other blocker.

Source inspection establishes ordering: execution authority validation checks
the Work projection is `execution_ready` before static-contract execution,
scientific seed-plan materialization, lease consumption, output-store creation,
or construction of `ScientificSeedBank`. The exact lease path and exact output
directory are absent from both Git and the worktree, and no RunReceipt exists.

## Ceiling

This PASS satisfies only the contract-review gate. It grants no execution,
lease, RNG or seed use, RunReceipt, result, empirical finding, EP refinement,
physical or device claim, Nursery/Living Mind capability, integration, safety,
or architecture-rung credit. Preregistration and software Reviews remain
independent gates; result Review remains post-execution.
