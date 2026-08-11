# Restricted Kuramoto Flow — Fresh Formal Review

Verdict: **PASS** (formal candidate only; credit remains false).

## Bound candidate

- Work: `LMFORMAL-0004`
- Question: `FORMAL:CLAMPED_KURAMOTO:GLOBAL_FLOW_CRITICAL_SETTLE:V1`
- Source commit: `cdaafbf8ad18243e5784b01ed5accd73ca62b5ab`
- Source tree: `e41b29b21c96d47c12fbcda033ab74ac46a393e4`
- Source path: `Foundation/Rung0_Substrate/RestrictedKuramotoFlow.lean`
- Git blob: `fbe8b7d7897684ef9c558d297997a04bab230987`
- SHA-256: `d28476b9f9d96918e4dea0838037195ca2467b739b1c970dd2c1011ac60f25a2`
- Size: 22,457 bytes / 429 lines
- Submission event: `20260811T221319Z-LM-CORE-RIG-decision-cf354bfa26d8`

## Independent checks

The exact committed source compiled with Lean `v4.31.0-rc1` against the preserved
Mathlib cache. The two registered capstones and the global-existence support theorem
use only `propext`, `Classical.choice`, and `Quot.sound`; no `sorryAx` occurs.

The proof constructs the restricted field as
`-L.adjoint (kuramotoGrad K (e0 + L y))`, proves it smooth, globally Lipschitz, and
globally bounded, obtains global integral curves, proves uniqueness, establishes joint
continuity, builds a genuine `Flow`, proves its exact initial velocity, and instantiates
the existing restricted LaSalle theorem.

Hostile mutations confirm that the adjoint, affine offset, and leading negative sign are
load-bearing: each corresponding mutation fails elaboration. A negative-coupling
instantiation compiles, so the construction does not silently assume nonnegative K.
The final source contains no use of `StrictMonoGradOn`,
`binding_unique_critical_of_strictMonoGrad`, `binding_omegaLimit_indep_of_init`, or
`nonempty_omegaLimit`; WTA/winner language appears only in explicit scope exclusions.

## Scope judgment

The earned theorem is exactly: for a finite Euclidean affine restriction, every
omega-limit point that exists is critical for the restricted Kuramoto energy. It does
not prove that the omega-limit is nonempty, that a trajectory converges to a point,
that a basin is entered, that a critical point is unique, that initial states share a
limit, or that WTA selects a winner. The finite-Euclidean specialization is consistent
with the registered finite-dimensional claim and avoids an unsupported arbitrary-Banach
generalization.

The content-addressed formal request
`bab179a3c7294fbe35449ca6a3cf53d0412999e84eca080cc864240c50ea9cdc`
correctly reports `checker_image_not_installed`. That infrastructure limitation grants
no theorem status, execution authority, integration, or promotion; it is not a defect in
the reviewed proof candidate and remains fail-closed.

## Disposition

PASS for adjudicating `LMFORMAL-0004` complete at zero capability credit. Integration
into `Foundation.lean` and the generated registry requires a later convergence step.
