# Nursery multiwell five-module source qualification G1 software Review — PASS

Verdict: `PASS`  
Review kind: `software`  
Work: `lmw2-d47ae9d81c2c935f59e7629fc158e23f`  
WorkSpec: `d718fe7fc01b3f28b0b5d1c290a7add31f4592cda8326632810b5e6206a23b52` (generation 1)  
Candidate: `a70a22d3424a0abd77e9b137e149ed9d3592a30e86d7da266cb321f5cd079c3e`  
Reviewer: `fresh-lm-core-software-referee`  
Session: `20260826T095036Z-fresh-lm-core-software-referee-e1a042e3`

## Boundary

This was the fresh, terminal, FATAL-capable software Review for generation 1. I
performed a static and cryptographic audit at the closed producer branch tip
`e577754208a07251c6405aa21c5253649ac72a86` / tree
`4d9ffd79cabbea722d2088b55a98c6528405bdb8`. I did not run Lean, `lake`, a
build, a test, CI, a scientific executable, a scientific seed, or create a Lean
cache copy. The already-sealed focused and operational receipts are evidence;
they were not regenerated. Any later object check is limited to this Work and
is allowed to live for at most 15 seconds.

Generation 0 already consumed one FATAL software Review. This is the second and
last software Review slot across the Work, so every ambiguity below was treated
as fatal rather than deferred.

## Object and generation custody

- The generation-1 WorkSpec is exact Foundation stable JSON. Its canonical
  object digest recomputes as
  `d718fe7fc01b3f28b0b5d1c290a7add31f4592cda8326632810b5e6206a23b52`;
  its raw-file SHA-256 is
  `0251d85d9735d55071d237d350d1be846d7d9d2dcade81f3edf55d736da6fe58`.
  Its unique direct-child introduction is
  `a24fb78efcbeec5a56c488380296fc777a62f5d5`, immediately above bound
  prepublication commit `1c92e061a1a95827c972e91fc7bdf03305b80d76` /
  tree `34da6e8d14f9c4bb8930bb5d0e750f320b06ed18`.
- The WorkSpec names generation-0 WorkSpec
  `331be0ad641c5d0e0f4502cdd03e7f434c631efe7095269cc6e7ed7db2a9ed40`
  as its predecessor and corrected Decision
  `579587d84e652622563cc3ceeec6527069ad8eef46b60ef5d911734211f9c28d`
  as authorizer. Those objects, failed Candidate
  `d7f5ee9b6f3c1cc5b2c7faa1f3a13d593966535782fcf067a0f36a5e7c0e15ac`,
  and FATAL Review
  `4e9b562a3f1ed61f8088558b062d713facdef61849d2650af75fea6f7dfe41bc`
  all recompute from stable JSON. The Decision binds exactly those three
  causal inputs, denies generation-0 credit, and has one correction edge to
  generation 1.
- Apart from generation/author/publication metadata and the new authorizing
  bindings, the WorkSpec is unchanged. Within the executable source, the only
  repair is the one authorized replacement of nonexistent
  `v['candidate_sha256'] == PC` by the conjunction
  `v['target_type'] == 'candidate'` and `v['target_sha256'] == PC`.
  Substituting that conjunction back into the generation-0 command makes the
  complete executable source byte-identical. The command identity changes only
  from suffix `_V1` to `_G1`; cwd and environment digest are unchanged.
- The Candidate is exact Foundation stable JSON. Its canonical object digest
  recomputes as
  `a70a22d3424a0abd77e9b137e149ed9d3592a30e86d7da266cb321f5cd079c3e`;
  its raw-file SHA-256 is
  `7c43486787785161f668890c1a23ac54bb26f290a4260a6f5abb7cf7d8cb97e1`.
  Its unique direct-child introduction is
  `f7ea861ce07d147fbf3eae2fed06828433cb27a5`, immediately above Candidate
  commit `00da0a6ee32e6b42af0662b53b925f97d378341f` / tree
  `e6008bcfebd52fc7204dd73cd8fcbaf37c36e7e5`.
- The Candidate commit is a sole-parent child of clean authority commit
  `9bc036c97a2765427cf46f377302825417b71fc4` / tree
  `67f7735ac834e3393c70e60a323655e7cb6b63e6`. Its six changed paths, modes,
  blobs, byte counts, SHA-256s, and added status independently recompute exactly
  to the Candidate inventory. Publication adds only the Candidate object; the
  closed-producer commit adds only its immutable handoff event.

## Exact donor and source census

The four donor commits have the exact registered parents, trees, and path-only
diffs. The five Candidate source blobs equal the donor blobs byte for byte:

| Source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `SupportedStationarityGeometry.lean` | 5,069 | `f280686d8a4a8bb9078ee71579173c715aa86e95` | `201da8e94d2eb8083d6a13d2a3caa65e61ff0c2070efd362344139082466a386` |
| `EstimatorDescentMargin.lean` | 5,652 | `30c2c104c077515226716411b56fa92e15e1ea06` | `21c90b13e3722dd23189bb012283d12d6570f180472406822468b6d47a784c24` |
| `SupportedKuramotoStationarity.lean` | 7,121 | `387d51fe6e2300374e85fd5d8b6e9080c4241097` | `ab85bb87015d44cce93234ba1af8161b5d1f9de862ad3c64e7509df578e48f3a` |
| `MultiwellPhaseMemory.lean` | 12,252 | `4b3bdd58f44a4ea2b8dc35c09b70957b4242fffb` | `63f3a74c61450c6d6e298f7f1c87db5c6e794e119d5ca9cff2c787e8c6059c09` |
| `MultiwellPhaseMemoryCurvature.lean` | 16,241 | `f0b386e22c48c7e07d6d0bc61685709aa3fa22eb` | `0a335bfd9b9ea5329269da4dfbfd79d038cf6dbab8e1da1de1b8ddfd536e212c` |

The sources total 46,335 bytes. The Candidate totals 57,311 changed bytes after
its single 10,976-byte focused receipt is included. All five destinations are
absent at the clean parent. There are exactly 34 `theorem` declarations
distributed 6/4/6/9/9 across the five files. Their names exactly equal the 34
distinct names passed to `#print axioms` by the registered command. An
independent whole-word scan found zero occurrences of `sorry`, `admit`,
`axiom`, `unsafe`, or `opaque`.

The registered command requires all 34 printed declarations, rejects `sorryAx`,
parses every printed axiom basis, permits only `propext`, `Classical.choice`, and
`Quot.sound`, and requires exactly 34 axiom/no-axiom output lines. The sealed
run reports axiom stdout SHA-256
`27017b4088adf598849c293317a8b2690c680606d22fe88d931ad72dda84f957`
and empty axiom stderr. Build stdout SHA-256 is
`ee4622846a3e5f8f4ed8e0192bbae80b1b8cce69863e52d0b0ed1d84600cff8e`
with empty build stderr. I verified these seals and the gate logic without
re-executing either command.

## Focused and operational receipts

- The tracked focused receipt is 10,976 bytes at SHA-256
  `459feed80be2892d01c4797b6fd726be66d403df13473157730b57b5cd049aed`.
  Its argv canonical digest is
  `aee8780f55fe37a56e4666e50bd027c4e3e9dfe9db68f4f1e89716f4116e7e85`.
  Its exact argv, command, environment, authority, producer, exit 0, stdout,
  stderr, WorkSpec, and Work all agree with the Candidate and WorkSpec.
- The separate operational wrapper is 13,952 bytes at raw SHA-256
  `00d30a2a6975a730ca9494de89c6fe2305c5789e90bb345a943a9f89bb48d07b`;
  its canonical self-digest recomputes as
  `d7a33bd88345d839d9974827091cdcd1591e78f2357a701657a161d9c095fbc9`.
  It independently binds the same argv, environment, clean authority
  commit/tree, producer session, Candidate commit/tree/object/publication,
  outcome, outputs, and handoff.
- Stdout is exactly 1,403 bytes at SHA-256
  `8569f17196827cbb1c3447db3924817dbdffb1add1c9c00c64ed10bb17b826b1`;
  stderr is empty at SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
  The parsed stdout is canonical sorted one-line JSON and reports `PASS`,
  `credit: false`, five sources, five targets, 34 declarations, the five
  forbidden tokens, the blessed three axioms, exact packet lineage, and no
  umbrella, registry, scientific execution, or scientific-seed access.
- The focused command elapsed 63.615788 seconds under its 240-second internal
  wall. The complete wrapper elapsed 185.887945 seconds under its 300-second
  wall. Both are below the 10–15 minute hard ceiling.
- The wrapper records `clone_method: clonefile`,
  `status: verified_copy_on_write`, and identical source/worktree verification
  of cache identity
  `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`
  with 8,113 Mathlib artifacts. The exact execution worktree and its `.lake`
  copy are absent. Only a zero-byte outer temporary directory and a 24 KiB
  control-record directory remain; no duplicate dependency payload or process
  is stranded.
- The attempt census contains exactly two immutable runs across the Work:
  generation-0 command `_V1` once and generation-1 command `_G1` once. No
  command identity repeats, so no same-command retry/override is present in the
  evidence and generation 1 consumed one shot only.

## Claim ceiling and attacks

The source statements and hypotheses match the WorkSpec ceiling. They prove
static affine range/nullspace/minimum-norm facts under explicit premises,
finite-step descent under a supplied quadratic upper model and error margin,
stationarity for a supplied finite product-of-wells carrier, exact pointwise
second directional derivatives, and strict nongauge positivity only under
strict stiffness, per-edge discrimination, and explicit gauge-detection.
They do not prove numerical pseudoinverse correctness, neighbourhood
coercivity, a basin, attraction, source capture, cue withdrawal, recall,
learned write, fixed-complexity or unbounded capacity, generic NPD, topology
growth/invariance, or empirical capability. No umbrella import, generated
registry dependency, or frozen scientific seed appears in the five blobs.

| Attack | Outcome |
|---|---|
| WorkSpec/Candidate digest, introduction, generation, or Git-seal substitution | resisted |
| Unauthorized repair beyond the exact schema-v2 Review-field correction | resisted |
| Donor commit, source blob, path, or compact-inventory drift | resisted |
| Focused/operational receipt, stdout, stderr, environment, or Candidate conflation | resisted |
| Forbidden-token or 34-declaration/axiom-census laundering | resisted |
| Physical-copy cache payload, stranded COW, duplicate attempt, or long validator smuggling | resisted |
| Claim expansion from pointwise stationarity/curvature into basin, recall, capacity, growth, NPD, or capability | resisted |

## Verdict

`PASS`, with no punches. The Candidate earns only the exact credit-false,
rung-0 formal source qualification stated by generation 1 and is ready for a
distinct Decision. It grants no umbrella integration or scientific, empirical,
capacity, NPD, topology, basin, recall, Nursery-wide, Living Mind, safety, or
architecture-rung credit.
