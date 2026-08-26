# Nursery Multiwell V2 publisher-repair G1 source qualification terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent terminal static Review of Work
`lmw2-d9bce706b000f2281ea274239b13cb28`, generation-1 WorkSpec
`63d250e9c77db48c9727e57b3fbb2fa06f66715d46465c3938fdd527cbca9f28`,
and Candidate
`eadd5fa57150d831668b3c9cf3967b78126d012bc91d88c865bf8974d5fdb50f`.
The Candidate was published at commit
`c579362b2b7b51640b0532885f417bcaa2fd1cab`; the closed run branch
`codex/run-9b13cb28-20260826t170806z-965201bb` ends at
`73477cb2b84cdde9644c249eb2b9bf138a382128`, tree
`fae5f07157c4a4bd4898bf7e723fc1bcbc37bde4`.

The Review read only sealed governance objects, exact Git identities, the
committed focused operational receipt, and the immutable runtime receipt and
diagnostic streams. It did not run a test, checker, recovery path, publisher
operation, or scientific command, and it did not mutate `main`.

## Exact Candidate and clean parent

The generation-1 Candidate commit
`1e2b72e48ec3f28fa2c306f63acf7e161f331621`, tree
`8fbbc4e4bb8c57f23fb6132bbc505eb0d8007aea`, has exact clean parent
`97e7a44e7aaff14159ad162deed6e341c77087e9`, tree
`01d9c927a15016ab134a6ba08687a3f2fe778562`.

It changes exactly one path, its compact operational receipt:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-d9bce706b000f2281ea274239b13cb28/QUALIFY_NURSERY_MULTIWELL_V2_PUBLISHER_REPAIR_SOURCE_G1.operational.json`
— added, mode `100644`, 10303 bytes, blob
`fa0d39a66035c498518c510fd59225dde0ba50d4`, SHA-256
`316f9020a8e04b749631d0d1f646d3709fb4025fb2d1168e28d02301266710f9`.

The two donor source paths at the Candidate's clean parent and Candidate commit
already match donor `8a7dd94703b333e799c24fc56d036d79a21d763b` exactly:

- `scientific_result_publisher.py`: mode `100644`, 188390 bytes, blob
  `7112317fa15166676b654161b51d7313108bb673`, SHA-256
  `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`.
- `test_scientific_result_publisher.py`: mode `100644`, 87648 bytes, blob
  `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
  `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`.

Those are legitimate G0 failed-Candidate postimages retained on corrected
lineage through FATAL Review
`23e204a6495f46576edaf8d68623695b97870348d00ab1dd61c67a94c6e6d941`
and corrected Decision
`fb87bb4c9f20ea8f8b6e2114bc23cf837b95e2f9b7943d416638b363349fa55a`.

## Sealed failure evidence

The immutable runtime receipt carries sealed receipt digest
`c4c6fc4d1cab869cc445d3dfcad3d23d6cf8bb3e2bd973d7c1054747218a60f3`.
The complete 12854-byte receipt file has SHA-256
`4fe57e8d974fc179917b5fa48f2c29695487fc9fc41f47bd99dee9be886e284d`.
It binds exit code `1`, `command_outcome: failed`, duration `105.682911`
seconds, no timeout or signal, `credit: false`, the exact Candidate and
publication commit, clean activity/handoff cleanup with no lifecycle error,
zero-byte stdout, and a 129-byte stderr stream with SHA-256
`a5f5273b854ea6ac02320dd10ad06ed13529fce0f58611105cd3fa0aac8d904e`.

The entire stderr is a bare traceback ending in `AssertionError` at exact
concatenated command source line 36. Line 36 is:

`assert gout('diff','--name-only','--no-renames',AUTH,'HEAD','--',*PATHS)==b''`

Here `AUTH` is old authority commit
`5d221b6bea72de6dacb4180317595a3288f8409e`. The assertion requires no donor
path change anywhere between that old authority and current `HEAD`. Current
lineage legitimately contains G0 commit
`14a32f99225e1666af3d616bbd033501bc8131db`, which installed the exact donor
postimages. The historical no-change predicate therefore fails even though
current path identities are exactly the intended donor identities.

The failure precedes the command's donor `git restore`, both isolated unittest
suites, and the 17-test V2 source contract. No test result exists to qualify.

## P0 punch — `G1_STALE_AUTH_TO_HEAD_NO_CHANGE_PRECONDITION`

G1 preserved the corrected isolated suite routing, but its stale historical
precondition makes the qualification command reject the legitimate corrected
lineage before exercising any qualification test. Exact current donor identity
is the relevant safety predicate; absence of all path history since the old
authority is not. The donor source postimages remain **unqualified**.

No scientific, result, execution, recovery, publisher-operation, source
activation, capability, safety, Nursery, Living Mind, architecture-rung, or
positive credit is granted.

## Narrow successor boundary

This generation-1 attempt is terminally FATAL. A separate successor may change
**only this stale precondition**: replace the old `AUTH..HEAD` no-change/log
requirement with authentication that current source blobs exactly equal the
donor postimage hashes and modes, or an equivalent exact-current-identity
predicate. It must preserve G1's exact isolated suite routing through
`run_exact_python.sh`, the donor source/test postimages, authority and donor
identities, dependencies, compact inventory, exact 80-test composition,
240-second wall, environment binding, write boundary, credit ceiling, and every
no-science/no-recovery prohibition. This Review grants no successor authority
and stops before Decision.

