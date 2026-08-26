# Nursery Multiwell V2 publisher-repair source qualification terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

## Exact target and static method

This is an independent terminal static Review of Work
`lmw2-d9bce706b000f2281ea274239b13cb28`, WorkSpec
`3adc634d61c75cda60fd8cef19ea6d7092dd620222c5ffc5683abcb366221184`,
and Candidate
`46f701e9f87a6518a9aa479a3240b4b33312b7d40494f3b36169ac7e4b942725`.
The Candidate was published at commit
`2c20533ebc8208253fc33a0da00c45d89856aceb`; the closed run branch
`codex/run-9b13cb28-20260826t160553z-cf6b9903` ends at
`8cea7837a726aa27364c4dc322cdf077854fdf57`, tree
`8c5b9bbbd8ec4747e8bdd998b2d388506de307e6`.

The Review read only sealed governance objects, Git identities, the committed
focused operational receipt, and the immutable runtime receipt and diagnostic
streams. It did not run a test, checker, recovery path, publisher operation, or
scientific command, and it did not mutate `main`.

## Exact three-path Candidate

The Candidate changed exactly the three WorkSpec-authorized paths:

1. `experiments/lm_core/command_center/scientific_result_publisher.py` —
   modified, mode `100644`, 188390 bytes, blob
   `7112317fa15166676b654161b51d7313108bb673`, SHA-256
   `8d2cd70b8042d22b97357acb1f26654d9c5f9b8745abdf8893fbee7bf1e75fd0`.
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-d9bce706b000f2281ea274239b13cb28/QUALIFY_NURSERY_MULTIWELL_V2_PUBLISHER_REPAIR_SOURCE.operational.json`
   — added, mode `100644`, 9872 bytes, blob
   `bfd6c438070b431d7802057590e4a553d973c691`, SHA-256
   `bb0ec8f6cc21f6689411f57a869386416d531404cc564857653961f1d33494df`.
3. `experiments/lm_core/tests/test_scientific_result_publisher.py` —
   modified, mode `100644`, 87648 bytes, blob
   `31fa71e53b972181feddbb03d022b710615da1de`, SHA-256
   `b7b4ba6393f5ed0de82223c264b1c8904a9c2540f35808529380dc37500de5d3`.

The Candidate commit is
`14a32f99225e1666af3d616bbd033501bc8131db`, tree
`26567bbf6f6650377122a6f7db9c43c5bb24375a`, with exact clean parent
`4df32d6de4c3b5be13ff4174d033790f89506878`, tree
`d3d99f5e507f9d6af3a8ec96feee2b9e04e8ad90`.

## Immutable failure evidence

The immutable runtime receipt
`research-runtime-v1/runs/lmw2-d9bce706b000f2281ea274239b13cb28/20260826T160553Z-9b13cb28-qualify-nursery-multiwel-cf6b9903/receipt.json`
is 12423 bytes with SHA-256
`a27a455efbb3508dc8c80ef6e81fc384f0d37ce08b00433b52b381185f8da4b4`.
It binds exit code `1`, `command_outcome: failed`, the exact Candidate and
publication commit, zero-byte stdout, and a 24025-byte stderr stream with
SHA-256
`8818760335d52f4c92b9cb26a2ebcae03dacd1bfd7af021a682651ae16cf6ff3`.
The committed focused operational receipt independently binds the same failure
and stream identities.

The diagnostic stream records only the first required suite:

- `Ran 34 tests in 8.866s`
- `FAILED (failures=12, errors=5)`
- repeated fail-closed `PublicationError`: the Multiwell V2 publisher requires
  exact isolated CPython 3.12.11 and must be launched through
  `experiments/lm_core/run_exact_python.sh`.

The WorkSpec's outer command begins through `run_exact_python.sh`, but its
internal `unit` helper launches each unittest child as
`[sys.executable, '-B', '-m', 'unittest', ...]`. That child invocation drops the
required `-I`. The patched publisher therefore correctly rejects the
non-isolated process. The helper raises immediately on the 34-test suite's
nonzero return, so the required 29-test work-object suite and 17-test V2 source
contract were not run.

## P0 punch — `QUALIFICATION_CHILD_DROPS_ISOLATION_FLAG`

The exact qualification command cannot establish its own claim. It asks the
source under review to require isolated CPython, then routes the publisher test
child without `-I`. The observed failure is the intended guard biting the bad
wire, not evidence that the guard or donor source bytes are correct in all
other respects. Because only 34 of the required 80 tests were attempted and the
first suite failed, the source donor postimages are **not qualified**.

No scientific, result, execution, recovery, publisher-operation, source
activation, capability, safety, Nursery, Living Mind, architecture-rung, or
positive credit is granted.

## Narrow successor boundary

This Work is terminally FATAL. A separate successor may change **only command
routing** so the unittest children use the exact authenticated isolated path —
`experiments/lm_core/run_exact_python.sh` / Python flags `-I -B`. It must keep
both donor source postimages (`scientific_result_publisher.py` and
`test_scientific_result_publisher.py`) byte-, blob-, mode-, and size-identical,
and preserve the same authority milestone, donor identity, dependencies,
preimage/overlap checks, 80-test composition, 240-second wall, environment
binding, exact write boundary, credit ceiling, and every no-science/no-recovery
prohibition. This Review itself grants no successor authority.

