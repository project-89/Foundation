# N2 C9(w=2) FULL-TORUS CONTINUATION — preregistration + disclosed development readout

**Date:** 2026-07-17 · **Packet:** `LM-N2-C9-CONTINUATION` (NEW; opened per the
`LM-N2-C9-THEORY` scout note that *"Any concrete Fin 9/full-N1 evaluator or continuation must be
opened, preregistered and fresh-context-reviewed in a new packet"*). · **Spine:**
`N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md` (the fail-closed certificate + prereg-safe sequence)
and `Foundation/Rung0_Substrate/CycleWinding.lean` (the kernel-proven analytic skeleton).

**STATUS OF THIS DOCUMENT:** preregistration of the continuation instrument PLUS the disclosed
**development readout** it produced (memo prereg-safe **STEP 4**: *"Run one disclosed development
continuation of the four analytic C9 roots into the full torus. Do not compare candidates as an
outcome tournament."*). It emits **NO frozen feasibility token.** The frozen
`C9-FEASIBLE` / `VEHICLE-INFEASIBLE-MULTISTABILITY(v3)` verdict is memo steps 6–7 and requires a
separately-frozen integrated v3 prereg, a fresh prereg referee, a builder, a built-rig referee, one
clean fire, and separate adjudication — **none of which this fresh-context session supplies or is
authorized to supply.** A single fresh context is procedural separation, never independent
replication (STATE scar tissue).

---

## §0 THE QUESTION (frozen before the run)

`CycleWinding.lean` proves, kernel-checked, that the anchored C9(w=2) **constraint subsystem** has
exactly four strict winding branches `q ∈ {−1,0,1,2}`, each with positive uniform curvature
`cos ρ_q > 0` (residuals −14π/45, −4π/45, 2π/15, 16π/45). Its scope note is explicit that this says
**nothing** about persistence once the full N1 torus is restored:

> "Nothing here proves that any of the four roots persists after the unconstrained sites, band
> channels, or full N1 energy are restored. ... no decoder margin, basin occupancy, or steerability."

**Q (development):** when the four analytic winding branches are seeded into the **full** twisted-XY
N1 torus (100 sites, `B_BAND=3` replicated band channels, `K_int` nearest-neighbour medium, E band
hard-clamped) and relaxed to stationarity, how many persist as **strict, decoder-distinct, isolated**
minima? The N2 organ needs **≥ 4** distinct certified basins; two analytic roots that relax to the
same full-torus minimum or decode to the same value tuple **do not supply two N2 states** (memo
certificate point 6).

## §1 SUBSTRATE + INSTANCE (reuse, frozen)

- N1 = `binding_by_relaxation.py` twisted-XY torus, `L=10`, energy
  `H = −Σ_e w_e cos(θ_i − θ_j − δ_e)` (bond convention :437–456); medium `K_int` EQUAL bonds on the
  L² lattice; constraint bonds `K_CONS=2.0`; `M_VALUES=5`; `B_BAND=3`; `ANCHOR_BIND=0.0`.
- Instance = anchored frustrated C9: `vars=[E,V1..V9]`, `clamp={E:0}` (the v2.4 hard reference that
  breaks the global U(1) and kills the net-torque slide), `cons = (E,V1,0) + ring(V1..V9) +
  (V9,V1,2)`; loop-sum `w=2 (mod 5)` ⇒ twist `Δ = 4π/5 = c9Twist`.
- `K_int ∈ {0.3, 0.9, 1.5, 3.0}` (the census-pilot / scout grid). This is a development sweep across
  the whole grid, **not** a selection — no metric picks a winner; every cell is reported.

## §2 THE SEED (analytic, deterministic)

Branch `q` is seeded by the **uniform-residual rigid band rotation**
`θ(V_k band) = PSI_BASE − k·ρ_q`, `ρ_q = (2πq − Δ)/9` (`CycleWinding.lean` `windingResidual`), E band
at `codeword(0)`, unconstrained sites from the pinned stream `424251` (disjoint from all pinned
streams 424242–424250). This places the state in the winding-`q` basin of the constraint subgraph;
the settle then relaxes it in the **full** torus. No `hash()`; numpy `default_rng` only.

## §3 THE CERTIFICATE (per converged root — DEVELOPMENT-LEVEL, float, disclosed ceiling)

1. **Converge, do not stop at a fixed depth.** Gradient descent to `‖g_free‖∞ < GRAD_TOL = 1e-7`,
   budget `MAX_ITERS = 4e5`, step `0.9/Lipschitz` (bb `_lipschitz`). A max-iter endpoint is
   `converged=False` and cannot be a strict min.
2. **Strict min:** dense symmetric free-free Hessian (graph Laplacian with edge weight
   `c_e = w_e cos d_e`, clamped rows/cols removed); `λ_min` via `numpy.eigvalsh`; strict iff
   `λ_min > EIG_TOL = 1e-6`. **Gershgorin lower bound** on `λ_min` reported as a direction-safe
   cross-check.
3. **Decoder-clean:** every free band decodes to a nearest ring codeword with
   `(2nd-nearest − nearest) cost gap > DECODE_MARGIN_TOL = 0.10`.
4. **Distinctness:** roots cluster by wrapped-phase L2 distance `< DISTINCT_PHASE_TOL = 0.30 rad`
   **and** by decoded value tuple. A **certified distinct basin** = strict-min ∧ decoder-clean ∧ a
   distinct phase cluster ∧ a distinct value tuple. `n_certified_distinct_basins =
   min(distinct_certified_tuples, certified_phase_clusters)`.
5. **Isolation:** `λ_min` supplies the local quadratic lower bound `m = λ_min`; the isolation barrier
   at radius `r` is `m r²/2` (exactly the `CycleWinding.lean` `isolationBarrier_of_quadraticLower`
   implication). Reported; a **global** enclosure / path-crossing barrier is a memo step-6 obligation,
   NOT done here.

**HONEST CEILING (disclosed).** This is a floating-point certificate, not the interval-Newton /
Krawczyk / exact-LDLᵀ enclosure the memo's 8-point fail-closed certificate ultimately demands
(`certs/n2_strict_minima/check.py` is the exact-rational instrument and fails-closed on
`full-n1-continuation` by design). A float certificate can miss a marginal near-zero eigenvalue.
This is a development readout, not a proof; it can only make the ≥4 question look *promising* or
*doomed*, never *closed*.

## §4 THE DECISIVE MECHANISM ABLATION (memo disqualifier, frozen)

The memo names as a disqualifier: *"cutting one cycle edge fails to collapse the winding mechanism."*
The rig therefore runs, at every `K_int`, a **cut-edge ablation**: remove the closing edge
`(V9,V1,2)` → the ring becomes a tree → re-seed all four winding branches. A genuine winding vehicle
**must collapse** here (the tree has no frustration; every branch should relax to one satisfying
tuple). If the cut instance still shows multiple distinct basins, the intact-ring multistability was a
band/medium artifact, not winding, and the vehicle is disqualified.

## §5 WHAT A "PASS-LOOKING" vs "FAIL-LOOKING" DEVELOPMENT READOUT IS (stated before the run)

- **Promising** (would motivate the frozen v3 prereg): the intact C9 ring yields
  `n_certified_distinct_basins ≥ 4` at ≥ 1 `K_int`, AND the cut ablation collapses to ≤ 1 basin.
- **Doomed** (would send the vehicle question back to Michael for a new family, per memo step 5): the
  intact ring yields `< 4` certified distinct basins at every `K_int` even though curvature persists
  — i.e. the four analytic branches collapse (in phase and/or decoder) to fewer than four full-torus
  states. This is the memo's own suspicion: the scout's B=5–7 dynamical count was inflated by
  transients/negative-Hessian; the true strict count is bounded by the four analytic branches and may
  be **fewer** after decoder quantisation.

No threshold here is a selection knob; both readouts are pre-named and both are reportable.

## §6 RESULT (disclosed development readout — filled from `continue_c9_results.json`)

Artifact: `experiments/n2_strict_minima/continue_c9_results.json` (checkpoint/resume-safe;
`continue_c9.py --run`, wall < 2 s). Every one of the 32 continuations converged to
`‖g_free‖∞ < 1e-7`.

**Development verdict: DOOMED-LOOKING. C9(w=2) does not supply ≥ 4 distinct certified basins in the
full N1 torus.** The maximum certified-distinct-basin count observed is **2** (at `K_int=0.3`); every
stronger medium yields 0 or 1.

| K_int | intact C9: certified distinct basins | strict-min (λ_min>0) | decoder-clean | cut-edge ablation |
|------:|:---:|:---:|:---:|:---:|
| 0.3 | **2** (q=−1,0 → tuple `00001111 1`; q=+1,2 → `00444 4333`) | 4/4 (λ_min≈+0.024, +0.021) | 4/4 | **1** (all → all-zeros) |
| 0.9 | **0** (all 4 → one tuple, margin 0.064 < 0.10) | 4/4 (λ_min≈+0.051) | 0/4 | 1 |
| 1.5 | **1** (all 4 → one tuple) | 4/4 (λ_min≈+0.078) | 4/4 | 1 |
| 3.0 | **1** (all 4 → one tuple) | 4/4 (λ_min≈+0.144) | 4/4 | 1 |

**Three honest sub-findings:**

1. **Positive: the Lean curvature prediction persists.** All four analytic branches remain
   strict local minima (`λ_min > 0` by `eigvalsh`) after the full torus, unconstrained sites, and
   band channels are restored. `CycleWinding.lean`'s `cos ρ_q > 0` skeleton survives continuation —
   the constraint-subsystem analysis was not destroyed by the medium.
2. **Doomed: the four branches MERGE.** In the full torus the winding index *pairs* collapse —
   `q∈{−1,0}` relax to one basin and `q∈{+1,+2}` to another (phase-cluster count = 2, at K=0.3), and
   at K ≥ 1.5 all four merge to a single basin. After decoder quantisation the certified-distinct
   count is **≤ 2 everywhere**. This is exactly the memo's suspicion (the scout's dynamical B=5–7 was
   inflated by transients; the true strict count is bounded by 4 analytic branches and is *fewer*
   after full-torus continuation). Two roots that relax to the same minimum do not supply two N2
   states.
3. **The mechanism is genuine (not an artifact).** The cut-edge (tree) ablation collapses to exactly
   **one** basin at every K_int (all four seeds → the trivial all-satisfied tuple, decode margin
   ≈ 1.7). So the intact-ring's 2 basins ARE the winding mechanism, not a band/medium artifact — the
   winding is real, it is simply too low-multiplicity (≤2) to be a ≥4 vehicle.

**Disclosed instrument caveat (reinforces development-only status):** the Gershgorin lower bound on
`λ_min` is *negative* for the intact ring (−0.19 to −0.30), so the crude direction-safe bound does
**not** independently certify strict positivity — only the (non-interval) `eigvalsh` does. A
rigorous interval-Newton / exact-LDLᵀ certificate is not established here. Even the promising
sub-finding (1) is float-level, not proof.

**Consequence (per memo prereg-safe step 5):** a `< 4` development readout on C9(w=2) sends the
vehicle question back to Michael for a design review; **C4∨C5 does not auto-activate.** No frozen
`VEHICLE-INFEASIBLE-MULTISTABILITY(v3)` token is emitted here — that requires the integrated v3
prereg with fresh separately-assigned roles. This readout is the evidence such a prereg (or a
new-family decision) would consume.


## §7 SCOPE — WHAT THIS DOES NOT DO

No frozen feasibility token; no packet stage transition; no steering, predictability, reachability,
or occupancy claim; no interval-certified enclosure; no global escape barrier; no ear/mouth/readout;
no living-K (quenched); no arm/null sweep. The four analytic roots are continued as a disclosed
development probe **only**. The frozen verdict is memo steps 6–7 with separately-assigned fresh roles.
