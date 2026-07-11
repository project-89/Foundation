# Semantic ear–mouth preregistration v1.4 fresh referee — 2026-07-11

**Verdict:** **PASS**

**Review kind:** prereg

**Exact clean integration tip attacked:**
`160b0de7f88c9bb0f903a1f67ecba38c704a89a4`

**Exact author commit:**
`ae13f42086d535d2f4704967f00a41be01702467`

**Prereg receipt:**
`20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614`

**Fixture receipt:**
`20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8`

**Prereg SHA-256 / bytes:**
`c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` /
`83,175`

**Fixture SHA-256 / bytes:**
`052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` /
`79,520`

**Referee:** `fresh-ear-mouth-referee`, session
`20260711T222257Z-fresh-ear-mouth-referee-072f3db8`

**Independence:** fresh-context procedural separation in an isolated worktree. I read the complete v1,
v1.1, and v1.2 FATAL reports, the v1.3 preregistration PASS, the complete v1.3 built-rig FATAL, and the
complete v1.4 candidate and fixture. I independently regenerated the conservation projection, geometry
objects and binary64 results, and checkpoint-accounting boundary objects. I did not edit or execute the
rig and performed no smoke, calibration, verdict, training, or other scientific compute.

## Decision

v1.4 closes exactly the two contract defects exposed by the v1.3 built-rig review without moving an
unrelated scientific choice. The geometry contract now has one production operation order which consumes
all three registered weight objects, plus three nonuniform ordinary-path probes that make decorative or
hard-coded weights observable. The checkpoint covenant now counts the exact final canonical record and
all direct raw blobs through a least-fixed-point accountant, with exact reference maps, an external
non-self-referential metadata receipt, and a real at-cap/above-cap M132 boundary.

This PASS freezes only the exact preregistration and fixture receipts above. It authorizes a builder to
repair the scoped v1.4 rig and run machinery-only smoke, followed by a new independent built-rig review.
It does **not** authorize calibration or verdict compute and does not revive the blocked v1.3 rig.

## Exact identity and conservation

The two worktree files are byte-identical to the corresponding Git blobs at author commit `ae13f42`.
Canonical CPython 3.11.7 reserialization of the fixture reproduced all 79,520 bytes and its registered
SHA-256.

I recursively compared v1.3 and v1.4. Differences are confined to the disclosed version/path fields,
the geometry reduction and affected expected-bit fields, the binary64 consumption probe, the new
checkpoint-accounting object, and the M087/M132 replacement strings. Removing those exact paths from
both objects produced byte-identical canonical projections:

```text
bytes:   72,086
SHA-256: 58c53172398694c0e8384702e5b399cb619c3ca02406d94b52106a40b6df5174
```

The remaining fixture retains 30 boundary cases, 19 metric recipes, and exactly 132 unique ordered
mutations `M001..M132`. Thus thresholds, seeds, splits, arms, candidates, routers, branch tokens, budget
coefficients/cap, unrelated mutation oracles, and the S00–S43 call specification are conserved. The
unchanged call specification preserves the built rig's 5,126-call manifest contract.

## F1 — weighted geometry recomputation

Under CPython 3.11.7 and NumPy 2.3.4 I independently regenerated all pair arrays and weights. Counts and
all six pair hashes plus all four weight hashes matched. The planted positive, null, and PCG64(123456789)
probe raw/normalized hashes also matched.

The exact weighted operation order produced:

| object | layout gaps | final |
|---|---|---|
| positive | `0x1.0000000000000p+1`, `0x1.0000000000000p+1` | `0x1.0000000000000p+1` |
| null | `-0x1.3eadbd134e94dp-10`, `-0x1.50d7e243d074cp-9` | `-0x1.f02ec0cd77bf2p-10` |
| binary64 probe | `0x1.c17bf22e6e8fep-9`, `-0x1.f461b293af8aep-8` | `-0x1.13a3b97c7842fp-9` |

The forbidden v1.3 mean path produced `-0x1.13a3b97c78430p-9`; mean minus weighted was exactly
`-0x1p-61`. The three isolated nonuniform ordinary-path probes also matched exactly:

| replacement | replacement SHA-256 | final |
|---|---|---|
| double `wS[0]` | `8d4e2626c11b02930b42fe14963fe5f0041f34ad73a411398d8581f872c0fe78` | `-0x1.153e70fe90409p-9` |
| double `wX[0]` | `1964c8548939091e4fa52bb7eeba6aa983d9ef24db0226bd7688318f1a16a50a` | `-0x1.0b0218894edeep-9` |
| layout `[0.75,0.25]` | `611f69649af5aab4d466503d4908d2964da385785091609cf56c66cc16c3bfa7` | `0x1.5bb07163ec99cp-11` |

Every untouched weight hash remained pristine in each row, and restoring fresh copies recovered all
three pristine hashes. A hard-coded `1/4032`, `1/4096`, or `0.5` returns a pristine result under at least
one counterfactual and therefore fails G0A. M057 is explicitly a mutation of the production-consumed
`wX` bytes, not a denominator sentinel; M087 replaces the same production weighted `np.sum` reduction
with a scalar fold. The preregistration requires both to fail through the ordinary geometry validator.

## F2 — final-record checkpoint accountant

The family maps are exact and distinct:

- settle: `raw_arrays`, total `bundle_bytes`, keys exactly
  `{energies,endpoint_norms,theta,theta_start,P,J}`;
- parameter: `raw_arrays`, total `bundle_bytes`, keys exactly `{P,J}`;
- baseline: `checkpoint_raw_arrays`, total `checkpoint_bundle_bytes`, keys exactly
  `final_hashes.keys()`.

The final embedded record is not field-stripped for accounting. Direct registered references must have
unique paths and exact dtype/shape/file-length/SHA identity; missing, extra, duplicate, indirect,
unregistered, malformed, and globally orphaned rows fail. A raw blob shared across bundles is fully
charged to each bundle. The enclosing row contains only the exact JSON pointer, metadata byte count,
metadata SHA-256, and bundle total; it is outside the checkpoint record, so the metadata hash does not
hash itself.

Starting at `b_0=0`, the two canonical M132 records converged as follows:

```text
at cap:    0 -> 16,777,209 -> 16,777,216 -> 16,777,216
above cap: 0 -> 16,777,210 -> 16,777,217 -> 16,777,217
```

An independent search over every possible decimal digit width found no alternate fixed point for either
record. Both final canonical records are exactly 232 bytes. Their metadata SHA-256 values are respectively
`b2670da7e81795d5f091e035bcdf2f3bb888f87b5587b32ed73f205b920b4a4f` and
`7436edf57db6261156152136a7358ccb87d5e8245416f8f02f9ca5f45a8bc664`.

Streaming independent hashes over the exact zero-filled blobs reproduced
`f1685de03b56bdc9a14c26ffb62ebdd6639404a1c1660e7bf0282de9b499548b` for 16,776,984 bytes and
`3c9bd082b0674456bbdff627429f877e61982fd78c129ba028744e145bd3f563` for 16,776,985 bytes. Therefore
the first complete bundle is exactly `2^24` and passes; the atomic one-byte mutation yields
`2^24+1` and fails only the real ordinary accountant. A raw-only sum, field-stripped projection, stale
metadata row, detached scalar sentinel, or omitted canonical JSON cannot satisfy this contract.

## Prior history and bounded scope

The v1–v1.2 FATALs, v1.3 preregistration PASS, v1.3 built-rig FATAL, and later explicit v1.3
specification contradiction remain causally present and immutable. The two v1.4 receipt events were
committed before this review and identify author commit `ae13f42`. The packet is still `proposed`; no
v1.4 rig artifact or v1.4 compute receipt exists.

The unchanged negative scope remains load-bearing: a future positive result concerns only a finite,
synthetic, simultaneous three-token, one-step sensorimotor vehicle. It does not establish language,
continual learning, thought, consciousness, scale invariance, or resource advantage.

## Required disposition

Bind this PASS to both v1.4 artifact receipts. Supersede the two v1.3 freeze candidates, freeze the two
v1.4 candidates, and transition `LM-SEMANTIC-EAR-MOUTH` from `proposed` to `frozen`. The next legal action
is exactly the scoped v1.4 rig repair, machinery-only smoke, and a genuinely fresh built-rig review before
any calibration.

## Validation

- Exact author Git blobs, SHA-256 values, byte counts, and both artifact receipts — PASS.
- Canonical fixture reserialization and exact 72,086-byte conservation projection — PASS.
- Pair/weight arrays, planted positive/null, binary64 probe, forbidden mean separation, and all three
  weight-consumption counterfactuals — PASS.
- Final-record fixed points, uniqueness, metadata bytes/SHA, zero-blob hashes, cap boundary, family maps,
  and non-self-referential enclosing receipts — PASS.
- Mutation rows M057, M087, and M132 bind to ordinary production/accounting objects — PASS at the
  preregistration level; live handlers remain mandatory built-rig-review work.
- No rig edit or execution, smoke, calibration, verdict, training, or outcome-seeking scientific compute.
