# EP V4 scientific execution: software review

## Verdict

PASS, with no P0 punches.

This is the pre-execution software Review for Candidate
`fe141a771db8270c9c4d220081a9e6b87190030f322a726f61fd58f8f3c55b97`.
I inspected the byte-bound runner, launcher, validation order, authority
closure, WorkSpec, Candidate, and failed readiness receipt. I did not rerun the
18 tests, the 36 hostile mutations, the model, validator, RNG, or science.

## Exact software and Candidate custody

The WorkSpec and Candidate content-addresses recompute exactly. The clean
Candidate parent/tree is
`223ed04ae18a51cf1c8e05f3939d7cf30a403f37` /
`f5688f8bc496392c6b041d5b19dc645dac8ab904`; Candidate commit/tree is
`77b6c6b03c89360cdfb7097c2a93f10a2f88083f` /
`b2504169e3b373f119f642686f3a9a61ff5a21eb`; publication commit is
`1037019ec70845ba49d09a1af9621241fe250804`; and closed producer tip/tree is
`d5fd6d2b38c21d972452bd55509a554562adc695` /
`bb0becd5a59f4c763615c855a25ffdcde224d684`.

The Candidate adds exactly one 2,896-byte focused receipt with SHA-256
`7d8803fd5966b9f9da36f9bfacfbee6216c1271d10f431b970fab97b2cc19793`,
blob `2bdfd7df303da85b0ed6b202ccfdd08da7d9a10b`, and mode `100644`.
No software, envelope, freeze, preregistration, seed manifest, lease, output,
or result byte changes in the Candidate.

## Authority and implementation seals

Complete Decision
`67f12dc8d065ecb11a6bf3cdad687db52b4d5b55c28eb78bafc362af6f36468f`
and its ancestral integration bind the 6,662-byte
`EP_V4_ENGINEERING_AUTHORITY_002` envelope, file SHA-256
`03ca0e50eeeff195bf315d3ae6ab0ef2472888175e2292b05ab54720515fa924`
and recomputed self-seal
`677f497af9ea666fe4ab67944ee3e41bb25c7f66bc0f1286a6987aa1e95acc36`.

All nine implementation path hashes recompute exactly. In particular:

- `common.py`:
  `af6edcd7d804d9d923b86265b45fc8cd4608dd0e0b64d9635bc8b34785443e04`;
- `runner.py`:
  `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b`;
- authorization schema:
  `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e`;
- frozen runner tests:
  `0354b754abe7c4d77359d52044a6a82a5053f14835ddf1faf776827d2b19ccda`;
- result validator:
  `1594857be096f83d389a4f2e5c8915864e88de6fd0e31e7b8566d4d445d4d3c6`.

The exact runtime wrapper is 1,433 bytes with SHA-256
`1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`.
The envelope pins CPython 3.12.11, NumPy 2.2.6, IEEE-754 binary64, PCG64,
single-thread execution, and exact Python executable SHA-256
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`.

## Launcher and fail-closed order

The WorkSpec contains exactly one command. Its stable argv SHA-256 is
`7fa5109109576eab77c0f700ac454931d0e309bc40b5bf4e0ce70cf5c66d96b4`,
identical to the focused receipt. It binds:

- scientific display `LMEXP_TWO_SLOT_EP_V4_SCIENTIFIC_EXECUTION_002`;
- engineering Decision `67f12dc8...`;
- envelope file SHA-256 `03ca0e50...`;
- nonce-derived lease ID, lease path, and output directory;
- UTC not-before and expiry values within the 48-hour policy;
- all five BLAS/thread variables at one;
- exact wrapper, launcher body, cwd, and environment SHA-256
  `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.

The revealed nonce hashes exactly to the envelope commitment
`59ef9792edc1db99a11224b8851b2df3d68dad817165163c623d525c9f1a7369`.
The CLI exposes no scientific seed, retry, resume, overwrite, pilot, threshold,
or fitting-window override.

Static source inspection confirms the critical order. `execute_scientific`
first calls `validate_authorization`. That validation discovers the exact
scientific WorkSpec, validates command/scope/authority/nonce, and requires the
affected Work projection to be `execution_ready`. Only after it returns do
static hostile validation, scientific seed-plan validation, lease consumption,
output-store construction, or `ScientificSeedBank` construction occur.

## Honest readiness receipt

The sole focused receipt records exit 2, `passed=false`, zero stdout, and
163-byte stderr SHA-256
`62b1b8de75f2744c7247cc917003397a77f62ad7a32afa1b641dd72d04f6fdbd`.
The exact 163-byte compact JSON preimage reconstructs with reason
`scientific WorkSpec is not execution-ready`, status `REJECTED`, and
`scientific_credit=false`. This is expected readiness gating, not a scientific
failure or result.

The producer handoff is complete and clean. Exact lease and output paths remain
absent from Git and filesystem, no RunReceipt exists, and no RNG was
instantiated. The already-published contract and preregistration Reviews are
separate immutable objects; before this Review, object validation reports only
`missing_review:software`.

## Ceiling

This PASS satisfies only the pre-execution software gate. It grants no result
or claim credit and does not itself consume the lease or authorize any alternate
command. A distinct executor may proceed only if the combined object closure
becomes `execution_ready`; a distinct result reviewer remains mandatory after
any run. No empirical, EP, physical, device, Nursery, Living Mind, integration,
capability, safety, or architecture-rung credit is granted here.
