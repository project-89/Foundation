# DYNAMICAL-K MULTISTABILITY — preregistration (2026-07-17)

**STATUS: PREREGISTRATION, filed before `dynk_multistability.py` is run.** Packet
`LM-N2-DYNK-MULTISTABILITY` (development probe, NOT a frozen verdict — same disclosure regime as
`continue_c9.py` / `substrate_search.py`, which this file's instrument reuses read-only).

## The question

`docs/SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md` established (development-tier, MEASURED):
a single C9(w=2) ring embedded in the full N1 torus collapses to **<=2 certified distinct basins**
under a **static, uniform K_int medium**, and basin count does not improve — it gets noisier and, if
anything, worse — as K_int is swept, ring size is varied, winding number is varied, or an explicit
symmetry-breaking field is added. Only **topology** (multiple independent rings sharing one
substrate) clears the >=4 bar (7-8 basins, robust, at two K_int values).

The open question this file preregisters: is that ceiling a property of the *static, state-blind*
medium specifically, or of the single-ring topology itself? The synthesis being tested — that a
content-addressed / adaptive medium coupling could protect distinctness by **gating** (coupling
that depends on the local phase configuration) rather than by **distance** (spatially separating
rings so their bands don't interact) — has not been tested anywhere in the N2 thread. All prior
work fixed K_int as a constant scalar for the entire medium.

**Prediction (pre-registered before any run):** a SINGLE C9(w=2) ring embedded in the full torus,
with an adaptive-K medium (K_ij evolving under a local, phase-dependent rule instead of held fixed),
sustains >=4 distinct, perturb-stable joint (theta,K) configurations — where the identical topology
under static K gave <=2. If the swept dynamical-K grid still tops out at <=2 (or does not
robustly clear 4), the multiplicity really is topological/spatial in this substrate family and the
"separation is a static-K crutch" framing is WRONG for this vehicle; report plainly either way.

## Instrument-change disclosure (read this before reading any result)

`continue_c9.py`'s certificate (strict-min = converged + free-Hessian lambda_min > EIG_TOL via
`numpy.eigvalsh`, cross-checked by Gershgorin) is **only defined for a static energy** — it assumes
K is a fixed parameter of a single scalar potential H(theta), so H's Hessian in theta is a
well-posed second-order stability object. Once K_ij is itself a dynamical variable coupled to theta,
"the Hessian of H at fixed K" is no longer the right stability object for the *joint* flow: a
configuration can be a strict local min of H(theta; K*) at the instantaneous K* and still not be a
fixed point of the coupled (theta,K) system, or could be a fixed point that is unstable under the
joint dynamics in directions the frozen-K Hessian cannot see (K perturbations, or theta+K coupled
perturbations).

This file's stability certificate is therefore **NOT** the free-Hessian eigenvalue check. It
substitutes **perturb-and-return** (a practical/numerical Lyapunov proxy, standard in dynamical
systems when an analytic stability matrix for the full coupled system is not in scope): from a
joint-stationary point, apply several independent small random kicks (theta and, where the K-rule is
stateful, K) and re-run the full coupled relaxation; a configuration is called *perturb-stable* if
it decodes back to the **same value tuple** and its wrapped-phase distance to the pre-kick
configuration falls back under `DISTINCT_PHASE_TOL` (same threshold as `continue_c9.py`, so basin
identity is comparable) for all kick trials. This is weaker than an eigenvalue proof: it can miss a
slow instability outside the perturbation amplitude and kick-trial budget tested, and a
"perturb-stable" verdict here is not a claim of Lyapunov stability in the analytic sense. This
substitution is disclosed prominently in the results doc, not just here.

## K-dynamics rules (both bounded, both normalized against `K_CONS`=2.0 so `K_max <= K_CONS`,
justified from the repo's own written K-dynamics program, `AGENT.md` §2.1: "K is DYNAMICAL, not
static" — LT-21/LT-38/LT-60/LT-78 name the general program without pinning one concrete
medium-adaptation ODE for this exact torus+ring substrate; the two forms below are therefore
labeled as the two standard forms from the coupled-oscillator/Hopfield adaptive-coupling literature
(Hebbian coupling plasticity and a gated/anti-Hebbian variant), not as a direct citation of a
specific repo equation.)

Only the `len(PI)` medium bonds built by `bb.build_scaffold` (the uniform torus nearest-neighbour
bonds, initial weight `K_int`, `dphase=0`) are made dynamical. The constraint bonds (`K_CONS=2.0`,
fixed `dphase`) that encode the ring/tree identity are held FIXED throughout — evolving those would
literally rewire the constraint graph, which is a different (and out of scope) experiment.

**(a) Hebbian/coherence plasticity ("distance-blind cohesion"):**
`K_ij <- K_ij + eta*(K_max*cos(theta_i - theta_j) - K_ij)`, clipped to `[0, K_max]`. Aligned pairs
pull K toward `K_max`; anti-aligned pairs pull K toward 0. This is the standard bounded
Hebbian-coupling-plasticity form (relaxational, first-order, `K_max` = saturation).

**(b) Gated/anti-Hebbian variant ("cluster-local, global-mean-suppressed"):** let
`R*e^{i*psi} = mean_k(e^{i*theta_k})` (the medium's global Kuramoto order parameter over all free
sites) and `g_ij = clip(cos(theta_i - psi), 0, 1) * clip(cos(theta_j - psi), 0, 1)` (near 1 exactly
when BOTH endpoints already agree with the *global* mean phase — i.e. this edge is redundant,
homogenizing wiring; near 0 when at least one endpoint disagrees with the global mean, i.e. this
edge sits on a local/cluster boundary). Update:
`K_ij <- K_ij + eta*(K_max*cos(theta_i - theta_j)*(1 - g_ij) - K_ij)`, clipped to `[0, K_max]`.
This preserves coupling between locally-aligned pairs UNLESS that alignment is also
globally-redundant, in which case it is suppressed — content-gating instead of distance-gating,
concretely: an edge only earns strong coupling by being locally coherent *and* not merely
reproducing the bulk consensus.

## Grid (pre-registered)

- K-rule: {a, b}
- eta: {0.05, 0.2}
- K_int baseline (initial/K_max scale): {0.3, 0.9} (both from the static-K sweep's own tested
  points, so counts are comparable to the static ceiling at the same nominal coupling scale)
- Seeds per cell: the 4 Lean-proven C9(w=2) winding branches (`q in {-1,0,1,2}`, `seed_winding_root`
  from `continue_c9.py`, read-only reused) + 4 random inits (pinned RNG stream disjoint from
  `continue_c9.py`'s and `substrate_search.py`'s streams) = 8 continuations per cell.
- Perturb-and-return: 3 independent kick trials per joint-stationary configuration
  (theta kick ~ N(0, 0.05 rad) on free sites; K perturbed by +-10% multiplicatively per medium
  edge), re-run to joint stationarity, check same decode + phase-return.
- Cells: 2 x 2 x 2 = 8 single-ring cells; PLUS, if cheap (reuses `merge_instances`/two-ring product
  from `substrate_search.py` read-only), ONE two-ring product cell at the single best single-ring
  (rule, eta, K) combo, to see whether dynamical K raises the already-passing two-ring count further.

## Success bar (pre-registered)

`>=4` distinct perturb-stable joint configurations in a SINGLE-ring cell, under SOME (rule, eta,
K_int) combination, robust across the seed set (a majority of the 8 seeds per cell converge to one
of the >=4 distinct basins, and each of the >=4 basins is independently perturb-stable, i.e. not a
1-seed fluke). Anything short of that is reported as "prediction not supported" — plainly, not
softened.

## Deviations

Recorded in the results doc if any occur (budget-driven iteration caps, cell drops, etc.), following
the same disclosure norm as `SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md`.
