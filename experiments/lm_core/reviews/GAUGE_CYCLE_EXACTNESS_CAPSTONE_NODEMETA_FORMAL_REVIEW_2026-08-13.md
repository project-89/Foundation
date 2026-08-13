# Finite Gauge-Cycle Capstone NodeMeta — Fresh Formal/Software Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0019` at source commit
`fc08db455676818b719c1c1a4d48ed72204962b2`, submitted by event
`20260813T115823Z-LM-CORE-RIG-decision-c55d78777274` at introduction commit
`8f7657ff732fc0b35b92c9a828dfe5a330cc2652` and handed off at exact candidate tip
`da43b7c822664ad441916914f608456df2aa7273`.

The accepted change is exactly one `Foundation.Meta.NodeMeta` value pointing to the already
reviewed theorem
`Foundation.Rung0.finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles`, with rung
`0`, kind `proven`, and a title/paper field confined to the finite nonempty complete-directed
real-lift criterion. It is metadata registration only. This PASS grants no new theorem, proof,
import, generated-view integration, sparse-graph or circle-valued result, non-abelian result,
dynamics, routing, addressing, learning, memory, experiment, capability, promotion, or rung
credit.

## Independence and custody

- Author/integrator: `codex-sol`. Fresh referee:
  `fresh-lm-core-software-referee`, the packet-assigned `built_rig_referee`, distinct from the
  author and future adjudicator. Review began read-only at clean tip `da43b7c` before this report
  was written.
- Source `fc08db4` is a true ancestor of submission introduction `8f7657f`, which is a true
  ancestor of the handed-off candidate. The source commit changes only
  `Foundation/Rung0_Substrate/GaugeCycleExactness.lean`; `git diff --check` passes.
- The prior theorem source is frozen exactly: blob
  `6aa2bc151a99ad8f2b772954e80524f70a599626`, 6,121 bytes, SHA-256
  `76e5725b8b7dfddc219cda0adfe8198750ca58b886890433e51a2f312d04c737`. Byte comparison proves
  that it is the exact prefix of the successor.
- The successor is blob `a85bfea2c31e48f911b84c87067c3cba844e389d`, 6,823 bytes, SHA-256
  `17be4b857ed4ca4a4c1448907caf7a4a52cad7424878332fdb95f0830a58292a`. Its suffix is exactly
  702 bytes and contains exactly one added `def node_...`; the whole file contains exactly one
  `NodeMeta` definition. No `sorry`, `admit`, axiom, unsafe declaration, theorem, proof, import,
  namespace restructuring, or axiom-print line was added or changed.
- All-ref pickaxe history introduces the node declaration only at `fc08db4`. Current-tree search
  finds one node declaration and one name-literal link to the capstone, with no competing
  `NodeMeta` link.

## Sealed request and event

The copied request digest independently recomputes, after removing only `request_id` and
`request_sha256`, to
`dab6069f7180d412881b4b07afc2079896705b59cddd1a5fb002c10937dd0ae5`. Its candidate source
binding matches the committed blob, SHA-256, and byte count above; its sole declared output is the
new node declaration. The binding projections equal the copied request projections.

The event content digest independently recomputes to
`c55d7877727441cafc44e9ff6c53b8a95238a1f118d22185cfaa333d37df3764`. Event commit, payload
authority, and copied-request authority all equal `fc08db4`; the event has exactly one Git
introduction at `8f7657f`. The request explicitly leaves execution authorization, credit,
promotion, and theorem-status grant false. The checker image remains honestly uninstalled.

## Independent formal checks

- `lake env lean Foundation/Rung0_Substrate/GaugeCycleExactness.lean`: **PASS**.
- `lake build Foundation.Rung0_Substrate.GaugeCycleExactness`: **PASS**, 8,494/8,494 jobs.
- Independent evaluation reads the node as exactly the finite capstone declaration, rung `0`,
  kind `proven`; the full title and paper fields match the scoped source bytes.
- Independent `#print axioms` on the referenced capstone reports exactly `propext`,
  `Classical.choice`, and `Quot.sound`.
- `./foundationctl check --strict`: **PASS** at the submitted candidate, 30 claims, 19 packets,
  916 events, 18 organs, and 292 registered Lean nodes.

`./foundationctl render --check` reports the four program views stale. That is expected at this
pre-integration tip because the submission and handoff events have not been rendered. This lane is
explicitly forbidden to edit generated views or `Foundation.lean`; the separate reviewed
integration lane must perform that work. The stale-view result is disclosed, not repaired here.

## Hostile checks

Four independent attacks failed at the frozen boundaries:

1. An assertion replacing the node's declaration with
   `Foundation.Rung0.exactRealTwist_closedWalk_sum_zero` fails to compile by type mismatch.
2. An assertion replacing rung `0` with rung `1` fails to compile.
3. An assertion replacing kind `proven` with kind `frontier` fails to compile.
4. Replacing the first byte of the frozen prefix changes its SHA-256 to
   `dffbe38613dfbb857aa826dcf2cbdf037aa8ae67da1a1a3861ec78b3a7ab829a`, so the exact-prefix
   guard rejects it.

The positive readback assertions for the exact declaration, rung, and kind all compile. Thus the
checks distinguish the accepted metadata from the hostile variants rather than merely proving
that the module elaborates.

## Disposition

The metadata append is exact, source-bound, kernel-readable, non-duplicate, and scoped to the
previously reviewed finite complete-directed real-lift theorem. A distinct trusted adjudicator may
complete `LMFORMAL-0019` creditlessly from the exact review-event introduction commit. Only a
later separately scoped integration may import the module and regenerate views.
