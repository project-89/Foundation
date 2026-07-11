# Semantic ear–mouth v1.3 built-rig fresh referee — 2026-07-11

**Verdict:** **FATAL**

**Review kind:** built rig

**Exact integrated candidate tip attacked:**
`56446620dc13b255721fc8868321a65a5c442488`

**Exact five-blob source commit:**
`850ac697ca3143ac8d23b61fdf154388074d8e15`

**Referee:** `fresh-ear-mouth-built-referee`, session
`20260711T213557Z-fresh-ear-mouth-built-referee-10051a8e`

**Independence:** fresh-context procedural separation in an isolated worktree and branch. The builder and
its earlier static auditor supplied no edits to this review. I read the frozen v1.3 preregistration and
fixture, the v1/v1.1/v1.2 FATAL history, and the v1.3 preregistration PASS before attacking the exact
integrated five-blob rig. A separate hostile mathematical audit reported to this referee. No rig bytes
were repaired. No calibration seed, verdict seed, calibration mode, or verdict mode was executed.

## Decision

The rig is not authorized to fire. Its machinery-only smoke is impressively broad and passes, but two
ordinary scientific paths do not implement the frozen v1.3 contract:

1. the primary geometry score generates and hashes the exact weight arrays, then does not use them; and
2. every checkpoint-size guard omits the canonical JSON bytes which the frozen `2^24`-byte covenant
   explicitly includes.

The first defect changes the exact float64 result. The second makes the checkpoint-cap mutation a shadow
sentinel rather than a test of the real bundle accounting. Either is FATAL at built-rig review. The five
built artifacts remain preserved byte-for-byte and must not be marked verified. The packet returns from
`building` to `built_referee_blocked`; calibration and verdict remain unauthorized.

## Exact candidate and receipt identity

The integrated tree contains byte-identical copies of every source-commit blob. `git diff --exit-code`
between source commit `850ac697ca3143ac8d23b61fdf154388074d8e15` and attacked tip
`56446620dc13b255721fc8868321a65a5c442488` was empty for all five paths.

| artifact | Git blob | bytes | SHA-256 | built-candidate receipt |
|---|---|---:|---|---|
| `experiments/ep_kuramoto/semantic_ear_mouth.py` | `9f0331cf70929b4a536d95bdfce6618cfb48aea9` | 377,490 | `f654e3b24a9b06cd0b807eddc81020554800e32c7172632ee148360c5b9314fd` | `20260711T211715Z-LM-SEMANTIC-EAR-MOUTH-artifact-c361f9e281b4` |
| `experiments/ep_kuramoto/semantic_ear_mouth.schema.json` | `443aaa0242e742769956cb15363e1ed9d8093252` | 25,674 | `744d60160d6608035a8fd75e494f923a9d310d72eab1a1b8b169e2de965cf2b4` | `20260711T211719Z-LM-SEMANTIC-EAR-MOUTH-artifact-9ef979852674` |
| `experiments/ep_kuramoto/semantic_ear_mouth.requirements.txt` | `efc4838594daa7a66ced0d80dc4e0c3de428997b` | 32 | `e6a4eda44fde7ccef7e17633a36540f6818a964843859286e676b0cf490fb86f` | `20260711T211723Z-LM-SEMANTIC-EAR-MOUTH-artifact-9c4ead9d3e47` |
| `experiments/ep_kuramoto/semantic_ear_mouth_config.json` | `5ca0e513b630a9f026d25b743d8014779c9494b0` | 1,930 | `b14132157aa2c82c9422a4ac4f2f6668152949baf754cf7b038374946d95765d` | `20260711T211727Z-LM-SEMANTIC-EAR-MOUTH-artifact-b4c541d25744` |
| `experiments/ep_kuramoto/semantic_ear_mouth_adjudicator.py` | `88668125561b3308e1a8a06c76c885b489a3a12e` | 5,517 | `dcecb73d799e2e7362e344e17e05d12603db2fd7a18af41517443dc3dbc06476` | `20260711T211731Z-LM-SEMANTIC-EAR-MOUTH-artifact-1ee1c4e91cc1` |

The frozen scientific inputs also matched their existing receipts:

- preregistration: 73,679 bytes,
  `a52f00cfccd19e240613b56e4d3b9c607ba9f16a8a9d1967bd0e406ee5f21dd4`;
- canonical fixture: 73,066 bytes,
  `add1c4a47835a9d9f4f8c3951b1001e3f3df7e57af0818f15052cf37bde2330d`.

## F1 — frozen geometry weights are decorative

The preregistration defines the seedwise primary score with the literal arrays `wS`, `wX`, and
`layout=[0.5,0.5]`:

```text
G_cut = sum_l layout[l] *
        (sum_i wS[i] * same_cosine[i] - sum_i wX[i] * cross_cosine[i]).
```

`geometry_pair_arrays` correctly constructs and hashes all three weight objects. The production
`geometry_gap` path instead computes

```python
np.mean(same, dtype=np.float64) - np.mean(cross, dtype=np.float64)
```

and then combines the layouts with two hard-coded `np.float64(0.5)` values. It never reads
`arrays["wS"]`, `arrays["wX"]`, or `arrays["layout"]`.

This is not merely a different spelling of the same frozen float64 operation. On an independent
deterministic normalized `256 x 24` probe generated from `PCG64(123456789)`, the implemented path and the
literal weighted path gave different binary64 values:

```text
implemented mean path:  -0x1.13a3b97c78430p-9
frozen weighted path:   -0x1.13a3b97c7842fp-9
difference:             -4.336808689942018e-19
```

The generated weight bytes therefore cannot govern a scientific score even though their hashes appear
in provenance. Mutation M057 changes a declarative denominator and a fixture weight, and the G0A
validator rejects the declarative mismatch; it does not demonstrate that changing the frozen weight
bytes changes or invalidates the production score which emits `G_cut`. This reopens the exact-reduction
part of v1.1 F5/v1.2 F1.

**Required repair:** make the ordinary production geometry computation consume the exact registered
`wS`, `wX`, and layout arrays under one frozen float64 reduction. The mutation battery must attack that
same production-consumed object/path. Regenerate the built source receipt and obtain a new fresh built-rig
review; do not change the preregistered weights, thresholds, fixtures, or result to accommodate the rig.

## F2 — the 16 MiB checkpoint covenant excludes its JSON

The frozen GB contract says every complete individual checkpoint bundle is **canonical JSON plus every
raw-array blob it references**, with a total on-disk size at most `2^24` bytes. The implemented checks in
all three checkpoint families count only raw arrays:

- settle receipts: `persist_settle_arrays` sums the six raw-array `bytes` fields;
- parameter checkpoints: `persist_parameter_checkpoint` sums raw `P` and `J` bytes;
- baseline checkpoints: `train_baseline` sums final parameter-array bytes; and
- `validate_checkpoint_bundles` recomputes those same raw-only sums.

No canonical JSON byte count is added in the producer or independent validator. A concrete parameter
checkpoint probe reported `bundle_bytes=4,736`, exactly the `P+J` raw bytes, while the canonical record
encoding was another 699 bytes; the contract total for that materialized record was 5,435 bytes. The
guard therefore certifies a different object from the one named by the preregistration.

M132 does not attack this real accounting. It changes `PRISTINE_CONTRACT["P"]["checkpoint_bytes"]` from
`16,777,216` to `16,777,217`, after which `validate_p_state` rejects the scalar. It does not add JSON bytes
to a real checkpoint, change the real bundle-accounting function, or prove that an over-cap complete
bundle is rejected. The mutation is shadow-only at the precise edge it claims to test.

**Required repair:** materialize an unambiguous canonical checkpoint metadata object and count its actual
canonical bytes together with every directly referenced raw blob in both production and validation.
Exercise the real boundary at `2^24` and `2^24+1` through the ordinary bundle accountant. If the existing
frozen text does not uniquely determine the non-self-referential metadata object, amend and rereview the
preregistration before rebuilding; do not silently choose a new accounting object in code.

## What survived hostile review

The FATAL disposition should not erase the substantial machinery that worked:

- CPython 3.11.7, NumPy 2.3.4, jsonschema 4.25.1, single-thread variables, float64 and `np.seterr` guards
  passed in the exact environment.
- The five artifact receipts identify committed Git blobs and the adjudicator binds all seven local
  prereg/fixture/built blobs under a clean worktree.
- The fixture regenerated 30 boundary rows, four block-comparator vectors, 19 ten-seed recipes and all
  scientific routers.
- All 132 handlers were unique; their mutated hashes were unique; every expected first-false predicate
  and token matched; pristine/restored state hash was
  `bb5431ac50b1e1b3ee658cbe533b859b05c6c0078d09275a9fa9ed1de7e00f0e`.
- The exact settle manifest had 5,126 unique global identities, SHA-256
  `c3770143c6a7ad6c2b5bef7110a1ac5053a46aed435d010c91fa6737724e479f`, the frozen S00–S43 counts, and
  an exact free predecessor for every plus/minus call.
- Independent finite-difference probes bounded theta-gradient error by `5.36e-9`, HVP error by
  `2.29e-10`, mixed-parameter VJP error by `9.43e-10`, sampled BPTT error by `3.11e-11`, and all four
  baseline analytic-gradient errors by `3.81e-11`.
- Centered EP sign, literal-zero BPTT/FD/EP, reset/no-carry semantics, selected-cell binding, intervention
  routing, D0/OFF no-call behavior, `G_joint` endpoint reuse, parameter cloning, optimizer equations,
  initial/terminal energy and endpoint-gradient recomputation, and the GB one-warmup/three-max/scalar/
  16 MiB durable-I/O ritual were coherent.
- Raw actions/rewards, physical and baseline metrics, global winners, transform winners, geometry values,
  sign numerators, Holm decisions, branch vectors, and scientific tokens are independently recomputed by
  the artifact validator rather than accepted from summary fields.
- Correct-actor `--calibrate` and `--run --confirm-verdict` commands both stopped at packet stage
  `building` with `RIG-INVALID-PROVENANCE`; neither created an output artifact or raw-array directory.

These passes show the vehicle is close to a valid fireable instrument. They do not cancel F1 or F2.

## Machinery smoke and adjudicator

Exactly one clean machinery smoke artifact was retained for this review:

```text
path:       /tmp/semantic-v13-hostile-smoke.json
bytes:      1,411,960
SHA-256:    6c9ec047b2f3931fb34c757dd629b21e6a913f0e805d069952224cd7029bc113
mode:       smoke
scientific: false
status:     machinery_only
token:      SMOKE-MACHINERY-PASS
checks:     14/14 true
mutations:  132
cursor:     0 / 5,126
claim tokens: all null
```

The read-only adjudicator returned:

```json
{"adjudicator":"semantic-ear-mouth-v1.3","artifact":"/tmp/semantic-v13-hostile-smoke.json","artifact_bytes":1411960,"artifact_sha256":"6c9ec047b2f3931fb34c757dd629b21e6a913f0e805d069952224cd7029bc113","mode":"smoke","scientific":false,"token":"SMOKE-MACHINERY-PASS","valid":true}
```

This is machinery evidence only. A smoke PASS cannot authorize calibration and cannot overrule a static
frozen-contract mismatch.

## Disposition and next legal action

Record this review as `FATAL`, bound to **all five** built-candidate receipt ids above. Transition
`LM-SEMANTIC-EAR-MOUTH` from `building` to `built_referee_blocked`. Do not mark the five artifacts
verified, do not transition to `ready_to_fire`, and do not run calibration or verdict.

The builder may return the packet to `building` and repair only the two frozen-contract mismatches. The
repaired candidate needs a new exact source commit, superseding content-addressed built receipts, a clean
machinery smoke, and another genuinely fresh built-rig referee. Any scientific-design change requires a
new preregistration amendment and prereg referee first.

## Validation

- Exact five-blob commit/byte/SHA/Git-blob identity — PASS.
- Frozen prereg/fixture identity and immutable FATAL history — PASS.
- Schema meta-validation, compile, canonical fixture and ordinary machinery validators — PASS.
- One clean machinery smoke and read-only adjudicator — PASS, non-scientific.
- `./foundationctl check --strict` at the attacked tip — PASS: 26 claims, 9 packets, 110 events,
  18 organs, 186 Lean nodes.
- `./foundationctl render --check` at the attacked tip — PASS.
- `python3 -m unittest tests.test_foundationctl -v` — PASS: 27 tests.
- `git diff --check` before disposition — PASS.
- Geometry production reduction and real checkpoint covenant — **FATAL**.
- Calibration runs — **none**.
- Verdict runs — **none**.

