# Restricted Kuramoto flow v2 correction fresh software review

Verdict: **PASS**

Work item: `LMFORMAL-0006`

Question key: `FORMAL:CLAMPED_KURAMOTO:GLOBAL_FLOW_CRITICAL_SETTLE:V2_CORRECTION`

Source commit: `26b5ce1638d56fda333413e522c7436b806a9af8`

Submission event: `20260811T230001Z-LM-CORE-RIG-decision-069542069cce`

Source SHA-256: `0958ccdd4ade41bbac57131089c6f29d1201d5e30266aaad84e122dba33b5517`

## Contract completion

The candidate supplies a reusable finite-Euclidean autonomous-flow helper.
`FiniteBoundedAutonomousField` contains only an arbitrary vector field plus
proved smoothness, global Lipschitzness, and global boundedness. It does not
assume a Flow, solution operator, cocycle, joint continuity, or global
existence. The source constructs global integral curves, uniqueness, joint
continuity, the group law, the `Flow`, and exact initial velocity.

The restricted Kuramoto field is definitionally

```text
-L.adjoint (kuramotoGrad K (e0 + L y)).
```

The candidate proves the required smoothness, global Lipschitzness, and global
boundedness, packages them in `restrictedKuramotoData`, and defines
`restrictedKuramotoFlow` from the generic helper rather than substituting the
unrestricted historical flow.

Exactly three `NodeMeta` records exist:

1. exact restricted-flow velocity;
2. omega-limit critical-set inclusion; and
3. conditional cross-initial omega-limit equality.

Generic and support plumbing remains unregistered. The cross-initial theorem
keeps `StrictMonoGradOn`, `hC1 : y1 in C`, and `hC2 : y2 in C` explicit. No
theorem asserts omega-limit nonemptiness, whole-trajectory point convergence,
basin entry, global uniqueness, clamp injectivity, or WTA winner selection.

## Independent Lean verification

Using Lean `v4.31.0-rc1` and the preserved warm dependency tree:

- exact source direct compile: PASS;
- helper velocity plus all three capstones each print exactly
  `[propext, Classical.choice, Quot.sound]`;
- a finite `K i j = -1` velocity and omega-limit control: PASS; and
- no `sorry`, `admit`, extra axiom, or unsafe declaration exists.

Seven independently applied one-line mutations all fail at the intended seam:

- remove the negative sign;
- replace affine offset `e0` by zero;
- replace the adjoint projection by a zero map;
- add a hidden omega-limit nonemptiness conclusion;
- replace strict monotonicity by `True`;
- replace the first into-`C` premise by `True`; and
- replace the second into-`C` premise by `True`.

## Custody and history

The source commit has the exact registered base as sole parent and changes only
`Foundation/Rung0_Substrate/RestrictedKuramotoFlow.lean`. Submission changes
only the decision event and `ready` to `submitted` queue transition; final
author handoff adds only its event.

The incomplete LMFORMAL-0004 candidate, original PASS report/event,
adjudication, post-adjudication FATAL audit, and merge ancestry remain preserved
and byte-identical. No `Foundation.lean` import or generated-registry entry
exists at the reviewed head.

## Disposition and limits

The exact successor satisfies `LMFORMAL-0006`; a trusted adjudicator may mark
it complete. This PASS grants no claim, adapter, empirical evidence,
integration, capability, or Living Mind rung credit. Integration into
`Foundation.lean` and the generated registry remains a later convergence
action, after adjudication, with the three-node scope unchanged.

The first unqualified Lake probe attempted dependency resolution and was
immediately interrupted; it changed no candidate bytes. All actual validation
used explicit preserved warm paths.
