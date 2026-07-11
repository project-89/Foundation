# Semantic ear–mouth preregistration v1.4 fresh referee — 2026-07-11

**Verdict:** **PASS**

**Review kind:** preregistration, narrowly bounded to the v1.3 built-rig FATAL F1/F2 and conservation

**Exact clean integration tip attacked:**
`160b0de7f88c9bb0f903a1f67ecba38c704a89a4`

**Exact scientific author commit:**
`ae13f42086d535d2f4704967f00a41be01702467`

**Preregistration receipt:**
`20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614`

**Fixture receipt:**
`20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8`

**Referee:** `fresh-ear-mouth-referee`, session
`20260711T222257Z-fresh-ear-mouth-referee-072f3db8`

**Independence:** fresh-context procedural separation in a new isolated worktree. I independently
recomputed the finite F1 geometry objects, F2 boundary objects, and the v1.3/v1.4 conservation
projection from the registered bytes. I did not edit a rig, execute smoke, calibration, verdict,
training, a physical campaign, or any outcome-seeking scientific mode.

## Decision

v1.4 closes the two exact contract defects that blocked the immutable v1.3 rig. The geometry contract now
has one binary64 meaning: the registered `wS`, `wX`, and `layout` arrays are inputs to one frozen
multiply-and-`np.sum` production reduction, with executable nonuniform consumption probes for all three
objects. Complete checkpoint size now has one non-self-referential meaning: the least fixed point of the
final embedded record's canonical bytes plus its directly referenced raw blobs, with exact reference
maps and an enclosing metadata receipt.

The amendment did not bend a threshold or alter a seed, split, arm, candidate, control, settle-manifest
row/count, budget cap, router, branch token, or unrelated mutation. This is permission to rebuild the
exact v1.4 rig and obtain a new built-rig review. It is not a scientific result and does not authorize
calibration or verdict.

## Exact artifact identity

Both receipt payloads name committed blobs at the exact author commit, and those blobs are byte-identical
at the attacked integration tip.

| artifact | Git blob | bytes | SHA-256 |
|---|---|---:|---|
| `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md` | `21d00b1bda369ab24e1f4a5fb47e2af28ed2213e` | 83,175 | `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` |
| `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json` | `3424f0c07676660000010fe32f7445be8713db66` | 79,520 | `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` |

The fixture is exactly its specified compact, sorted, ASCII-safe canonical JSON plus one trailing LF.
The v1.4 design commits add only the two design documents plus append-only control records; no v1.4 rig,
schema, config, requirements, adjudicator, calibration artifact, or verdict artifact exists.

## Conservation attack

I recursively compared the parsed v1.3 and v1.4 fixtures. The complete difference set is confined to the
disclosed paths:

- `schema_version` and `prereg_path`;
- `geometry_fixtures.gap_reduction`, the positive/null expected-bit fields, and the new
  `binary64_weight_consumption_probe`;
- the new `checkpoint_bundle_accounting` object; and
- only the `replacement` and `arguments.replacement_utf8` strings for M087 and M132.

Deleting exactly those fields from each object, canonically encoding, and hashing independently produced
identical 72,086-byte projections with SHA-256
`58c53172398694c0e8384702e5b399cb619c3ca02406d94b52106a40b6df5174`.
No undisclosed fixture field changed.

## F1 — weighted geometry recomputation

Under CPython 3.11.7, NumPy 2.3.4, float64, and the frozen single-thread environment, I regenerated the
ordered pair arrays and obtained all six registered hashes: S0/S1
`c0c9239a…0731` / `d7c68273…0104`, X0/X1 `bf8d6b1a…7646` / `38bce3cd…ad26`, and M0/M1
`ef50243d…a9eb` / `b075eff5…01b4`. The pristine weight hashes also matched: wS
`15eafdea…32a4`, wX `e10c380e…ea4`, and layout `606e5166…0251`.

The ordinary weighted reduction reproduced the registered exact results:

| object | layout gaps | final gap |
|---|---|---|
| positive planted state | `[0x1.0000000000000p+1, 0x1.0000000000000p+1]` | `0x1.0000000000000p+1` |
| component-10 null | `[-0x1.3eadbd134e94dp-10, -0x1.50d7e243d074cp-9]` | `-0x1.f02ec0cd77bf2p-10` |
| PCG64(123456789) weighted probe | `[0x1.c17bf22e6e8fep-9, -0x1.f461b293af8aep-8]` | `-0x1.13a3b97c7842fp-9` |

The old mean path independently yielded the adjacent `-0x1.13a3b97c78430p-9`; mean minus weighted was
exactly `-0x1.0000000000000p-61`. The planted theta/raw/normalized hashes, null raw/normalized hashes, and
probe raw/normalized hashes all matched the fixture.

All three isolated consumption attacks also matched, and none returned the pristine result:

| sole counterfactual | replacement hash | layout gaps | final |
|---|---|---|---|
| double `wS[0]` | `8d4e2626…fe78` | `[0x1.c178ab4de76c2p-9, -0x1.f5fac6a583f6ap-8]` | `-0x1.153e70fe90409p-9` |
| double `wX[0]` | `1964c854…a50a` | `[0x1.cee210e196a39p-9, -0x1.f27320fa1a30ap-8]` | `-0x1.0b0218894edeep-9` |
| layout `[0.75,0.25]` | `611f6964…bfa7` | `[0x1.c17bf22e6e8fep-9, -0x1.f461b293af8aep-8]` | `0x1.5bb07163ec99cp-11` |

Thus hard-coded denominators or layout constants cannot satisfy the self-test, and M057/M087 now name
mutations of the production-consumed path rather than detached policy sentinels.

## F2 — final-record fixed points and M132

The three family maps are closed and non-overlapping at the named record surface:

- settle: `raw_arrays` with exactly `energies, endpoint_norms, theta, theta_start, P, J`, total
  `bundle_bytes`;
- parameter: `raw_arrays` with exactly `P, J`, total `bundle_bytes`; and
- baseline: `checkpoint_raw_arrays` with keys exactly equal to sorted `final_hashes.keys()`, total
  `checkpoint_bundle_bytes`.

Every family uses the same iteration from zero over its exact final record, charges each distinct direct
blob's actual file length, verifies dtype/shape/path/length/SHA, rejects missing/extra/duplicate/indirect/
unregistered references and global orphans, and emits an external metadata row. There is no recursive
metadata hash inside the accounted record.

I regenerated M132's zero-filled blobs and canonical records. At the cap, iteration was
`0 -> 16,777,209 -> 16,777,216 -> 16,777,216`; above it was
`0 -> 16,777,210 -> 16,777,217 -> 16,777,217`. Enumerating the decimal-length strata found no alternate
fixed point. Both final records are exactly 232 bytes.

| case | raw bytes / SHA-256 | final-record SHA-256 | fixed point | cap result |
|---|---|---|---:|---|
| at cap | 16,776,984 / `f1685de0…548b` | `b2670da7e81795d5f091e035bcdf2f3bb888f87b5587b32ed73f205b920b4a4f` | 16,777,216 | pass |
| one byte above | 16,776,985 / `3c9bd082…f563` | `7436edf57db6261156152136a7358ccb87d5e8245416f8f02f9ca5f45a8bc664` | 16,777,217 | `RIG-INVALID-PROVENANCE` |

M132 therefore crosses the real ordinary bundle accountant by one raw byte; it is no longer a shadow
scalar mutation.

## Disposition

Record this review as `PASS`, bound to both v1.4 artifact receipts. Supersede the two v1.3
`freeze_candidate` artifacts, mark the two v1.4 candidates `frozen`, and transition
`LM-SEMANTIC-EAR-MOUTH` from `proposed` to `frozen`. The next legal action is a byte-exact v1.4 rig
rebuild followed by a new fresh built-rig referee. Calibration and verdict remain forbidden.

## Validation

- exact author/integration blob, byte, SHA-256, and canonical-fixture identity — PASS;
- exhaustive disclosed-path conservation projection — PASS;
- F1 pair/weight/planted/null/probe/counterfactual recomputation — PASS;
- F2 reference-map, least-fixed-point, final-record-hash, and M132 recomputation — PASS;
- no rig edit or scientific execution — PASS;
- `git diff --check` before disposition — PASS.
