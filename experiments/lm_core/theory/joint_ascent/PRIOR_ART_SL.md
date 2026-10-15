# Prior art: amplitude (Stuart–Landau) joint ascent and the driven capital balance (theory scratch, 2026-09-28)

Covers `Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean`. It is not registered. This is the builder's
canon check, done before any Lean was written. Scope searched:
- `Foundation/Rung0_Substrate/*` for `StuartLandau*`, Hermitian, Wirtinger, amplitude, Landau and capital-growth
  modules;
- `CoherenceCapitalThermodynamics.lean`;
- `experiments/lm_core/formalization/STUART_LANDAU_CLR_SEAM_PREREG_V1.md` and LMHYP-0016;
- `docs/COHERENCE_FIRST_FOUNDATION.md` §3–4;
- the nursery organism physics in `experiments/lm_core/nursery_gate_v0/v05/organism.py`.

The parent repository was not searched for this item.

## Verdict

No duplicate exists. The canon explicitly leaves this open:
- `StuartLandauReciprocalCLR.lean` (LMFORMAL-0020) says it proves "no … joint state/parameter potential".
- The seam prereg (§3) forbids substituting amplitude-weighted coherence into the CLR. It says "Such a learning law
  requires a new preregistration and theorem family".
- It lists "a joint state/parameter potential not actually proved" among the forbidden claims.

This file proves one such joint potential, for real symmetric couplings with no rotation, as unregistered theory.
Claiming it formally needs its own hypothesis and preregistration.

## What is related, and how it limits this file

| Source | What it shows | Consequence here |
|---|---|---|
| `StuartLandauReciprocalCLR.lean` (LMFORMAL-0020) | exact diffusive potential `¼ Σ K |z_i − z_j|²` and the gradient/current split | uses diffusive (Laplacian) coupling; this file instantiates the organisms' bilinear coupling instead, and the abstract theorem covers both |
| `StuartLandauEnergyRate.lean` (LMFORMAL-0021) | instantaneous residual energy rate; no descent claimed | complementary |
| `StuartLandauNoPotential.lean` (LMFORMAL-0022) | antisymmetric coupling and rotation/nonisochrony admit no global scalar potential | the instance is restricted to real symmetric couplings with `ω = c = 0`, which is exactly the potential case |
| `JointCoherenceAscent.lean` (LMHYP-0044, Decision 73082ce6) | phase-only joint ascent | this file's `|w| ≡ 1` special case |
| `OscillatoryCoherenceCapitalGrowth.lean` | fixed-structure capital `C′ = richness·‖∇H‖²` | no plasticity; the joint balance here adds the couplings and a drive |
| `EnergyAccountedLearningStep.lean` | exact ledger arithmetic of externally measured step energies | the balance here is the continuous-time identity for the joint flow |
| `CoherenceCapitalThermodynamics.lean` (`noInput_capitalChange_nonpositive`) | negentropy-calibrated capital cannot rise without imported resource | a different object: `𝒞 = −(E + ΣU)` is minus a free energy, so its undriven rise is relaxation, not stored negentropy |
| canon A_a (`ȧ = γ(r ā − a)`) | the axiomatic amplitude law | non-gradient; not covered |

## New finding from the numerical companion (`check_amplitude_joint.py`, `.log`)

- **Quartic-only Landau potential (`s = 0`):** the amplitude-weighted CLR runs away, with k rising to about 37–74 by
  t ≈ 5–6. The capital still never decreases, as proved, but it grows without bound. The cause is Hebbian positive
  feedback: coupling raises amplitude, which raises alignment, which raises coupling.
- **Sextic confinement (`s = 1`, as in the organisms' hidden units):** everything stays bounded (k ≤ about 15). The rate
  identity holds to about 1e-8, and the integrated balance to at most 3e-4 relative (1e-9 on non-stiff seeds).
- **Consequence:** boundedness and convergence of the phase-only theory do not transfer to amplitude units without
  confinement or amplitude normalization. Oja/BCM-type normalization is classical prior art here (cited from knowledge,
  not re-verified).
