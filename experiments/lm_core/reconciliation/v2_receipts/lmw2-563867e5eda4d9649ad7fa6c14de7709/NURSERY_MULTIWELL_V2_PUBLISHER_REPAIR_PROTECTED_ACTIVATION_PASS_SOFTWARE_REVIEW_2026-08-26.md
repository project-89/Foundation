# Nursery Multiwell V2 publisher-repair protected activation software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent static Review of Work
`lmw2-563867e5eda4d9649ad7fa6c14de7709`, WorkSpec
`6ddc466eb0e24a28df8fdd63adf859044b24d819350d4367b2631272cd776081`,
and Candidate
`cbfea888fa690c1c7a7cb12b74c6f7cca7ccb40c53c29f85b96c9dc4ef099fc4`.
The Candidate was published at commit
`2da16d05192aa3faefb33ede0811722daafb78f8`; the closed run branch
`codex/run-14de7709-20260826t185123z-21287275` ends at
`cf7d21a6539d15d426601b7c7fdc0e6018c94d14`, tree
`f2ba73775036ccd793f62da69809c5b0882150ee`.

The Review read only sealed governance objects, exact Git/source/cache
identities, the focused operational receipt, and the immutable runtime receipt
and streams. It did not rerun a test, checker, recovery path, publisher
operation, or scientific command, and it did not mutate `main`.

## Receipt-only Candidate and zero source delta

The Candidate commit
`cc5ffdf457e3890c4facc106dbb0fc0cdd1c76de`, tree
`21f00a5739f41a9ecaaffcf74c435f1298a7ad65`, has exact clean main parent
`934df8d09a365ef7c9a97db99407db9ffe2617e9`, tree
`dcbf190e0675b53d83efde52cf14fb2966cc2a8c`.

It changes exactly one path, its compact operational receipt:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-563867e5eda4d9649ad7fa6c14de7709/ACTIVATE_NURSERY_MULTIWELL_V2_PUBLISHER_REPAIR_PROTECTED_SOURCE.operational.json`
— added, mode `100644`, 12733 bytes, blob
`113c0a63d15ffd6f22464f810037e52d42500c05`, SHA-256
`b7beeebf95f9210faa8189803af9a40b7acb42411b333aafaa19f769506c58d9`.

No source path is in the Candidate. Both exact identities are unchanged across
the source integration, activation clean parent, and activation Candidate:

- `scientific_result_publisher.py`: mode `100644`, 188390 bytes, blob
  `7112317fa15166676b654161b51d7313108bb673`, SHA-256
  `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`;
- `test_scientific_result_publisher.py`: mode `100644`, 87648 bytes, blob
  `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
  `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`.

The terminal attestation binds `source_bytes_changed: 0`, two attested
postimages, `candidate_source_paths: []`, and `receipt_only_candidate: true`.

## Exact source qualification authority

This Work depends only on source Decision
`33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`.
That content-addressed Decision is COMPLETE for generation-3 WorkSpec
`f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24`;
it binds receipt-only Candidate
`71d976c9bb0eb9d8d954a896887627cbb7e3da03d819659898bff58950fb3146`,
PASS software Review
`2f0a0b62f4eb33b606e33daffc8929306ead1c9dba180c5da26c292a1bbf38b2`,
and integration commit/tree
`0b9bfb1a1b816b80fa107f2337d78f8a4d375adf` /
`3421bcbc2e4b4cf562aef5583598f120ae4802f0`.

The integration commit is an ancestor of the activation Candidate's clean main
parent. The Decision grants only rung-0, credit-false source qualification and
expressly withholds source activation and operational publication/recovery.
This activation Work therefore consumes the right authority without pretending
that the dependency already granted activation.

## Sealed receipt and 80-case regression PASS

The immutable runtime receipt carries sealed digest
`a74d0a9b1c166246073c70ac63142c88da6af5e27d13dc35ee6405261ca44028`.
The complete 15285-byte receipt file has SHA-256
`d8184cf01f40cfcfb9baa6ebbe820c2770658ca29d3e3477bb2a5d40d615493b`.
It binds exit code `0`, passed outcome, duration `143.418551` seconds, no
signal or timeout, `credit: false`, exact Candidate/publication seals, clean
activity/handoff cleanup with no lifecycle error, and complete streams.

The 197-byte stderr, SHA-256
`cb898451441e4decc5a95ddf95b48b08e9988e6b8334c8d151044d6a880eaa13`,
records publisher `34` tests `OK` and work-object `29` tests `OK`. The
2831-byte stdout, SHA-256
`474f4f9dc19808c452467ba9760076008f75d7b3149b765c2708788e074da3d8`,
contains the nested G3 qualification PASS and the terminal activation PASS.
They bind the V2 source contract's `17` focused tests, total `80`, exact current
postimages, and internal activation elapsed time `27.679951` seconds within the
285-second wall.

The expected and actual environment digests both equal
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
The activation command authenticates exact isolated CPython 3.12.11, its
binary SHA-256, `-I -B` flags, no-user-site/no-bytecode state, NumPy 2.2.6, and
the exact `run_exact_python.sh` identity before invoking the frozen G3 command.

## Two inert publish/recover parity probes

Static AST checks establish that `recover_result` consists of a single
delegation to `publish_result(..., recover=True)` and that publisher runtime
authentication occurs before the guarded mutation block.

The command then runs exactly two dispatch probes:

1. `publish-result` with `runtime.scientific_result_publisher.publish_result`
   replaced by an inert mock;
2. `recover-result` with `runtime.scientific_result_publisher.recover_result`
   replaced by an inert mock.

Each mock is installed before `research_runtime.main` dispatch, records one
keyword-only call, and returns credit false. The probe requires the same five
forwarded fields for both routes: `coord_home`, `publisher_actor`, `repo_root`,
`run_id`, and `work_id`. The terminal PASS binds
`operational_parity_probes: 2`, future route
`run_exact_python.sh isolated research_runtime dispatch`, and both
`actual_publish_result: false` and `actual_recover_result: false`.

Thus parity is demonstrated without opening preserved evidence, invoking real
publication/recovery, or reaching fence or journal mutation.

## Unchanged cache census

The command records and validates the inherited four-entry CPython 3.14 cache
baseline before pinned execution and requires exact post-execution equality.
The terminal activation PASS binds `cache_census_unchanged: true` and digest
`9f354b164f250ecbaf6b22b5fd9d2aca2065d329c783c4e17dded00ca1141f6d`.
Independent reconstruction from the exact run worktree yields the same one
directory plus three-file census and digest. No CPython 3.12 or other cache was
added or changed.

## No preserved or scientific access

The two nested PASS records and receipt bind all relevant operational facts:

- preserved run/corpus access: false;
- actual publication and actual recovery: false;
- recovery: false;
- fence mutation and journal mutation: false;
- scientific execution and scientific seed access: false;
- scientific-result publication: false;
- source transplant: false;
- credit: false.

## Future operational activation ceiling

This Work may attest protected activation only for the two exact source
identities above and only for future publish/recover dispatch through the
authenticated isolated route. The Candidate performs no activation by itself;
the terminal record binds `source_activation_decision_pending: true`.

Neither this Review nor a later narrow activation Decision may grant an actual
publication, recovery, preserved-run access, fence/journal mutation, science,
seed access, RunReceipt, result reinterpretation, empirical finding,
capability, safety, Nursery/Living Mind capability, architecture rung, or
empirical credit. Any source-byte change or wider operational action requires
separate authority and evidence.

## Disposition

**PASS.** The exact receipt-only Candidate satisfies the WorkSpec's narrow,
credit-false protected-byte activation attestation. This Review grants no
present operational action; a distinct Decision remains required. Stop before
Decision.

