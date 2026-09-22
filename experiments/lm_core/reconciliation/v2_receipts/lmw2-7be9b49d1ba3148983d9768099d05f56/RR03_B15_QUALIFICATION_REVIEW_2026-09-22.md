# B15 independent software and saved-result review

Disposition: **PASS, finite engineering qualification only.** FATAL was available.
No compiler, reader, fixture generator, sampler, evaluator or owner module was
rerun/imported by this referee. `saved_audit.py` is an independent standard-library
checker over already saved bytes, not a simulation or replication.

## Exact bindings and custody

- Work: `lmw2-7be9b49d1ba3148983d9768099d05f56`, generation 0.
- WorkSpec: `a743d946b5bd8dd6765c3223cace87c53d99ddbdc8fa4cca681caecd96321d51`.
- Candidate: `73fb03c518ddd147f3b5c554295f7d5716ba8e039e03d1d707470c6b035e074b`.
- Candidate commit/tree: `2249636b45a7cd3417cd25044a887b73a39d1232` /
  `b5445ce6558461204329c9dc4762b0aa49c1ed03`.
- Clean authority: `e82219dbcace651a9bd934d3db58f0f5b3b142fa`.
- Closed producer: `0e3b80ed166800c11c9ca5074044cccf6fd29764`.
- Run: `20260922T070219Z-99d05f56-qualify-rr03-b15-phase-r-26e4da1a`.
- Producer: `codex-retention-builder-v1-4`, session
  `20260922T070223Z-codex-retention-builder-v1-4-a4898e53`.
- Independent referee: `fresh-lm-core-software-referee`, session
  `20260922T070452Z-fresh-lm-core-software-referee-462f0c26`.

The clean reviewer checkout fast-forwarded to the exact CLOSED producer BEFORE
the explicit write lease covering this receipt directory and this Work's native
`review` namespace. Native coordination is application custody, not proof of
host-level isolation. A sandbox-denied read of the coordination lock was retried
with authorized filesystem permission before acquiring custody; no experiment
was launched or retried.

Git ancestry verifies contract `621f5ba5032bf05df321b0fe0c144ab40658ff8f` and sole
clarification `1ab4b0e3d1c634c3cce16f241031c446ed3b4922` precede corrected source
`8d118baad3ae6ae495e165cc752df3c3faeee7ba`, which precedes authority and results.
The producer Candidate adds exactly six receipt/artifact paths, no source edits.
All six inventory sizes/hashes and artifact-manifest entries match saved bytes.
The 18 source pins and 61 external pins independently match; source-pin manifest
SHA256 is `3a0be8be67c2372cf07bbbbd56ef753fec8981f5a374ae66cc015da4c005c285`.
Static review independently compared all three imported modules byte-for-byte
with WAYFARING `89263b8c8d83cf097f1b59e36e46e863d7ac7d0f`.

## Preserved attacks and correction history

Initial design HOLD found ambiguous 48-signed versus 96-rail weight accounting
and omitted duplicate/type/trailing/oversize parser qualification. The sole
prospective clarification separated 48 signed coordinates, 96 rail plus three
anchor coefficients, and 198 directed incidences. It added four invalid lines
and one same-process recovery request without replacing any original bank.

Initial source HOLD found four instrument defects: phase-score claims were not
anchored to exact output bits; verification stopped before preserving all
per-request verdicts; runtime failure discarded partial trace/cost evidence;
scratch and transport accounting were incomplete. The sole corrected source
recheck inspected and accepted all four closures, preserving their history in
`SOURCE_CORRECTION.md`. Separately, the author replaced an incorrect assumption
about cached Cargo checksum manifests with locked-archive/source authentication.
No build or numerical fixture ran before the corrected source freeze.

## Independent saved-output checks

The checker verifies the actual 77 requests and responses, all 77 saved audit
rows, and the 16 exact numerical bank recipes directly against the contract.
There are 65 successful reader requests: 16 evolved512, 16 frozen, 16 severed,
16 evolved one-step, and one duplicate case1 evolved512 protocol recovery.
There are 12 typed input rejections. The oversized 16,385-space line is followed
in the same child process by recovery; its request and entire response exactly
match the earlier case1 request/response. Four saved evaluator rulers pass.
These are **16 planted banks, not 65 independent cases**.

For every valid request, the checker reconstructs all 198 directed couplings
from original signed integer weights and actual CSR endpoints, checks absence
of duplicate incidences, reciprocal equality, three anchor weights, 33 frozen
clamps, zero frequencies, amplitudes, configuration, and the exact output trace
schedule. Each final phase bit pattern agrees with serialized state and the
last trace. Promoted signed phases reconstruct the decoder independently; saved
scores agree within the frozen two-f64-ulp cross-language allowance. The exact
rational error gate is applied to reconstructed scores, not a shadow answer.
Every saved strict-threshold decision agrees with the actual reported score.
No key, expected label, target angle or reference score enters a reader request.

- All 51 evolved512 bit scores (17 requests including recovery) meet 1/64.
  Maximum error is `28623982563/17592186044416`, approximately
  `0.001627085030293074`, in case4 (all negative maximum weights).
- All 48 one-step bit phases meet 2^-19. Maximum error is `1/8589934592`.
- All 32 null requests have exactly zero scores and abstain. The five specified
  nonzero-bank evolved-versus-null error gaps are strictly positive.
- All margin-separated exact-reference decisions agree. Near-threshold fixtures
  retain the contract's lack of an exact-reference decision guarantee; a small
  score error does not establish universal classification parity.

The graph and fixed initial phases actually passed through the pinned Rust
Kuramoto step. The readout is not a digital dot fallback. Nevertheless the
encoder, external clamps and tan decoder are digital, and only three free
outputs evolve against frozen couplings. The result is an engineered driven
phase-readout primitive, not an autonomous learning oscillator network.

## Build, resources and preserved evidence

Actual stderr has one completed offline release build, exactly the 23 declared
active cached dependencies plus `b15-phase-reader`, no compiler warnings/errors.
All active archive hashes match Cargo.lock; inactive `wasi` and
`zerocopy-derive` remain explicitly locked but not compiled. Build source archive
authentication is part of the frozen producer and its receipts; this reviewer
does not claim to have rebuilt dependencies. Rust identity is
`rustc 1.90.0 (1159e78c4 2025-09-14)`. The reported binary is 586,880 bytes, SHA256
`8d78675a6f42e70a7f88c4c2b65f7d48c506c99084d4a307b06765812e734840`.
The build target is 90,211,891 bytes, below 512 MiB.

All valid-request operation counts independently match shapes and executed-step
counts: 16,912 solver calls, 608,832 node updates and Normal samples, 3,348,576
edge-sine evaluations, 1,217,664 phase remainders, 1,118,337 clamp assignments,
9,408 weight conversions, and 195 decoder tan calls. Zero noise still consumed
620,745 RNG u64 draws. Each one-step request used 36 draws; each 512-step
request used 18,793; frozen used zero. This verifies saved counts and exact
code paths, not an independent regeneration of the random stream.

Per-request trace/state serialized-byte counts match their exact raw JSON
substrings. Scratch arrays are separately disclosed; JSON/allocator overhead
is not represented as logical scalar storage. Transport was 39,581 input bytes
and 391,849 response bytes. All 77 actual native child responses equal the
artifact responses. All three child groups (build, version, reader) have leader
exit0, two separated empty censuses, and no termination/kill action. Five
resource samples are preserved. Native exit0 has no truncation, lifecycle or
cleanup errors and a closed committed producer handoff.

Internal duration is 21.458493124926463 seconds and observed checker/group RSS
744,964,096 bytes. Native duration field is 53.499252 seconds; its distinct
resource wall field is 53.499286 seconds, with native peak RSS 662,863,872 bytes.
Different observers account for the differing RSS peaks; neither is a hard
host-containment proof. Both observed peaks remain below 2 GiB. No timeout,
disk/build ceiling or stream limit was crossed. These are bounded engineering
observations, not speed/energy/storage superiority over digital dot or KV.

Byte-identical evidence copies in this receipt directory:

| File | Bytes | SHA256 |
|---|---:|---|
| qualification.stdout.txt | 398444 | 1698749553c126e71e29ae623f66fc75d607e35d040f03679366b54e421a9114 |
| qualification.stderr.txt | 1007 | 4a4b9ca5d888fc1980d30b943ca8901acff2f8b8d3c3f3f69b65b382db2fded1 |
| qualification.native_receipt.json | 4971 | 64e1330a19c85b19833e000b04bf027a0936cf0fc3ab24f3c6f0e9929acef568 |

Original requests SHA256:
`225ba048f9edb916753e7cae4e497809ffc1123513c95275871838a42b786d25`.
Original responses SHA256:
`bd9e0ce989e4710a04326121b9e14cfc8092fc585fd16922092c7606e8e32a46`.

## Findings that limit the positive result

1. **P1 — No learned-state result yet.** Planted banks plus duplicate recovery
   do not test the 128 B14 learned checkpoints or 1,936 chronological queries.
   Those remain a separately frozen later test after focused formal acceptance.
2. **P1 — Numerical generality unavailable.** This finite 16-bank census cannot
   guarantee all representable banks, all platforms/libm implementations, all
   initial conditions or robustness to K drift/noise. The formal stage must keep
   numerical-error premises explicit; real equilibrium algebra alone cannot
   prove the actual f32 trajectory's error.
3. **P1 — No learning/engine/physical credit.** Frozen-K, externally clamped
   extracted modules with digital writes/decoder do not establish native
   plasticity, CLR, EP, fullengine, hardware, transformer, general/infinite
   learning or milestone closure. No claim/rung/hypothesis status is promoted.
4. **P2 — Causal nulls are not competitive memory baselines.** Frozen/severed
   failures establish a required role for steps and learned rail couplings in
   this readout, not an advantage over direct digital retrieval. The inherited
   B14 KV history/storage advantage is untouched, not defeated by this census.
5. **P2 — Failure/resource limits remain.** This successful run does not exercise
   numerical execution-failure recovery, arbitrary malicious protocol input,
   RNG adversariality, allocator containment or universal checkpoint recovery.
   Logical work counts, actual sampled RSS and finite parser cases have their
   separate scopes. No fresh third source correction is requested.

Recommendation: accept only this frozen engineering qualification; allow a
distinct Decision to authorize the separately registered focused formal stage.
Do not treat this Review as approval of a learned-state outcome or any broader
scientific/milestone claim. Initial HOLD findings remain immutable history.
