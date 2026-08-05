# SUBSTRATE seam — development-lane preregistration

Written **before** any run that produces a number. Development lane only: this
note and everything it authorises grant **no** claim, capability credit, packet
promotion, rung credit, or evidence-ledger entry. The organ record may reach
`development_demonstration` at most; `independent_validation` stays
`not_reviewed` (the author of this note is the builder and cannot validate his
own work) and `integration_status` stays `not_integrated`.

Session `20260805T175254Z-claude-fable-1bed05d6`, packet `LM-CORE-RIG`,
branch `fable/lm-core-substrate-seam-2026-08-05`.

## 0. Naming

The task names a "SUBSTRATE organ". `program/architecture/living_mind.json`
(`LM-ARCH-V3`) has **no organ with id `SUBSTRATE`**. The substrate organ of this
architecture is `BODY` (`LM-BODY-RECIPROCAL`, clocks C0/C1/C2/C4), whose adapter
`adapters/u1_body.py` is bound to `Foundation/Rung0_Substrate/*`. Everything
below therefore wires **BODY**. No new organ is invented.

## 1. What is being built

1. `adapters/u1_substrate_seam.py` — a finite-step deterministic integrator over
   the Foundation-canonical reciprocal drift. The step rule is exactly
   `phase_{k+1} = phase_k + h · runtime_drift(phase_k, K_runtime)` with
   `runtime_drift` imported unchanged from the verified `u1_body` adapter. No
   drift formula is re-derived here.
2. `rig.py` — BODY runs this seam on clock C0 behind `body_backend =
   "u1_reciprocal_drift"`, in **isolated-unit mode** (BODY is the only enabled
   organ; the rig refuses otherwise), with organ-owned state and the existing
   C0–C5 event trace.

## 2. Foundation basis and the step bound

- Energy: `Foundation.Rung0.kuramotoEnergy` = `−Σ_ij K_ij cos(φ_i − φ_j)`.
- Gradient: `Foundation.Rung0.kuramotoGrad`.
- Drift: `Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt`, with
  `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` and the mandatory normalisation
  `K_energy = K_runtime / 2`.
- Lipschitz bound: `Foundation/Rung0_Substrate/KuramotoFlow.lean`,
  `kuramotoGrad_lipschitz`, declares the explicit **non-sharp** constant
  `C = Σ_ij 2·|K_energy(i,j)|·‖e_i − e_j‖`. With `‖e_i − e_j‖ = √2` for `i ≠ j`
  and `0` for `i = j`, and `K_energy = K_runtime/2`, this is
  `L = √2 · Σ_{i≠j} |K_runtime(i,j)|`.
  The seam computes `L` explicitly per run, records it, and takes the stability
  bound as `h_max = 1/L` (the standard descent-lemma bound for an `L`-Lipschitz
  gradient; `h ≤ 1/L` gives `E(x − h∇E) ≤ E(x) − (h/2)‖∇E‖²`).
  `L` is Foundation's declared non-sharp constant, so `h_max` is conservative,
  possibly by orders of magnitude. That is stated, not hidden.

## 3. Preregistered runs

Instance (identical construction for every seed, all from keyed rig streams):

- `n = 8` oscillators.
- `K_runtime`: `A ~ U[0,1)^{8×8}` from stream
  `operation="substrate_runtime_coupling"`; `K = (A + Aᵀ)/2`; diagonal set to
  `0.0`. Exactly reciprocal and non-negative by construction (checked by
  `u1_body.validate_runtime_coupling`).
- `phase_0 ~ U[−π, π)^8` from stream `operation="substrate_initial_phase"`.
- `steps` (episodes) `= 1`, `replicate = 0`, `arm = "substrate_seam"`.

### A — settling runs (the acceptance runs)

| id | root_seed | step_size | step_count | direction | allow_unstable_step |
|---|---|---|---|---|---|
| A1 | 1729 | 0.01 | 1200 | descend | false |
| A2 | 20260805 | 0.01 | 1200 | descend | false |
| A3 | 104729 | 0.01 | 1200 | descend | false |

`step_size = 0.01` is an absolute preregistered float, not a multiple of a
measured quantity. The expected `L` for this instance is ≈ `√2 · 28 ≈ 40`, so
`h_max ≈ 0.025` and `0.01` should sit under it. **If it does not, the rig
refuses to run and that refusal is the reported outcome** — the step size will
not be retuned.

### B — negative controls

| id | root_seed | step_size | step_count | direction | allow_unstable_step | must |
|---|---|---|---|---|---|---|
| NC-A | 1729 | 0.01 | 1200 | **ascend** | false | violate monotonicity |
| NC-B | 1729 | **2.5** | 200 | descend | **true** | expected to violate monotonicity |

`2.5` is chosen a priori as ≈100× the expected `h_max`; it is an absolute
number fixed here, not read off a run.

NC-A is the **must-fail** control: `phase_{k+1} = phase_k − h·drift` ascends the
energy, so if the acceptance test cannot flag NC-A the test is worthless and the
whole result is void.

NC-B is a secondary control. Foundation's `L` is explicitly non-sharp, so a step
merely above `1/L` need not diverge. If NC-B does not violate monotonicity that
is a reported non-result about the bound's slack, **not** a failure of the seam
and **not** grounds for changing NC-B.

### C — fail-closed refusals (unit tests, no numbers)

Every one of these must raise before any state is written:
non-finite phase or coupling; boolean / >float64-width / non-representable-int
inputs; `step_size` ≤ 0, non-finite, boolean, or non-real; `step_count` ≤ 0 or
non-int; `step_size > h_max` without the explicit `allow_unstable_step` flag;
all-zero coupling (`L = 0`, bound undefined); asymmetric or negative runtime
coupling; seam enabled with any organ other than BODY enabled; seam parameters
set while `body_backend` is `unimplemented`, and vice versa.

## 4. Acceptance test (fixed here)

The theorem being leaned on is
`Foundation.Rung0.kuramoto_converges_to_PLMs`: for the **continuous** gradient
flow `φ̇ = −∇H`, every ω-limit point satisfies `∇H = 0`. It says nothing about a
discrete step, so the discrete test below is a *consistency* test with the
theorem's content, not a test of the theorem.

- **T1 (monotonicity).** For every acceptance run and every `k`,
  `E_{k+1} − E_k ≤ tol_k` with `tol_k = 1e-12 · max(1, |E_k|, |E_{k+1}|)`.
  Justification of the tolerance: `E` is a float64 sum of `n² = 64` terms with
  `|K_energy| ≤ 0.5`, so `|E| ≲ 32`; pairwise summation error is bounded by
  roughly `log2(64)·eps·Σ|term| ≈ 6 · 2.2e-16 · 32 ≈ 4e-14`. `1e-12` is ~25×
  that headroom and still ~10 orders below the physical energy drop expected in
  the first steps.
- **T2 (criticality).** For every acceptance run, the gradient norm at the final
  step satisfies `‖∇H(φ_final)‖₂ ≤ 1e-8`. Justification: `1e-8` is far above the
  float64 evaluation floor (~1e-15 at this scale) and far below the initial
  gradient norm (expected O(1)–O(10)).
- **T3 (determinism).** Re-running each acceptance config in a fresh process
  reproduces the record `record_sha256` bit-for-bit, and all three seeds produce
  distinct `run_id`s.
- **T4 (control discrimination).** T1 evaluated on NC-A must **fail**.

The seam is reported as a development-lane demonstration only if T1, T2, T3 all
pass on all three seeds **and** T4 holds. Any other outcome is reported as it
came out.

## 5. What would falsify this

- Energy increases beyond `tol_k` on a preregistered descent run → the seam is
  not a descent on the Foundation energy; report and stop, do not retune.
- Final gradient norm stays above `1e-8` on any seed → no observed settling to
  the critical set at this budget; report the number.
- NC-A does **not** violate T1 → the acceptance test cannot fail and the entire
  result is void.
- Any run whose `record_sha256` is not reproducible → the harness is not
  deterministic and no number from it may be quoted.

## 6. Declared limits, in advance

- Float64 conformance is not a real-number theorem and not a proof about the
  discrete map. Nothing here proves a discrete descent lemma.
- Reaching the **critical set** is not reaching a **stable phase-locked mode**;
  `kuramoto_converges_to_PLMs` gives the critical set only, and this seam does
  not check second-order conditions.
- `n = 8`, one random reciprocal instance family, one step size. This is not a
  parameter study and not a convergence-rate result.
- Cross-machine bit reproducibility is not claimed: `cos`/`sin` are libm-
  dependent. The record binds platform, numpy version and bit generator so drift
  is at least detectable.
- Nothing here touches learning, EAR/MOUTH, N2, or any cross-organ wiring; no
  read grants are declared and the rig continues to refuse them.
