# THE BASIN-CREDIT (T>0) TEST — does finite-temperature Langevin settling resurrect a locally-readable cross-block carry gradient, and is the readable band inside or outside EP-viability? (2026-07-04)

*Executes the FROZEN Thread-1 pre-registration (T>0 basin-flip theory) on the recurrent vehicle.
Adds Langevin noise to the free settle (Euler–Maruyama, σ = √(2T), the
`ep_kuramoto/sigma_dot_instrument.py:192-229` convention) and sweeps T through and beyond the
EP-viable band. Vehicle physics / grammar / phase codes / certification / the EP free-nudge
contrast are REUSED from the FROZEN `experiments/ep_vehicle/ep_vehicle.py` (imported, never
mutated); `bridge_test.py` also untouched. Script:
`experiments/ep_vehicle/basin_credit_test.py`. Results:
`experiments/ep_vehicle/basin_credit_results_full.json` (3 seeds {42,43,44}, M=6 chain, settle
1200+400, n_noise 128, n_settle ≤ 128, β = 0.003, 4272.9 s). Companion prior results:
`BRIDGE_TEST_2026-07-04.md` (T=0 refutation), `BAND_INTERSECTION_2026-07-04.md` (EP dies hot).*

**Label discipline:** STANDARD / DERIVED / EMPIRICAL / DESIGN-CHOICE. Never round up. A null is a RESULT.

---

## VERDICT (verbatim from the frozen rule)

> **NULL — specifically NULL-noresurrect.** Turning on finite-T Langevin noise does **not** produce
> a **resolvable** smooth cross-block carry gradient on this deep-basin vehicle. The oracle cross
> point-estimate rises enormously above the T=0 E1-null floor (‖G_cross‖/‖G_diag‖ from **5–7×10⁻⁶**
> at T=0 to **10⁻³–10³** at T>0), so the *literal* metric-(a) 100× trigger fires — **but the mean is
> never resolved above its own sampling error: oracle `cross_snr ≈ 0.9–1.0`, FLAT across the whole
> T-grid AND across n_noise 128→512** (the mean fails to concentrate — heavy-tailed pathwise/Kramers
> variance). By the pre-registered resolution requirement (honest-gap #4: the T>0 oracle must be
> *resolved*, not merely FD-consistent) there is **nothing resolvably there to read** → NULL-noresurrect.
> The local free/nudge single-contrast read (metric c) confirms it from the other side: **cos(local B0,
> oracle) never ≥ 0.90 at any T, any seed** (median cos@n_settle=1 ∈ [−0.32, +0.17]; best over all
> (seed,T,budget) = **0.606**; n_settle\* = ∅), and an independent forward score-function/REINFORCE read
> agrees (cos ≈ 0). **T_read = ∅.** Neither both-way falsifier fires: not BRIDGE-RESURRECTS
> (no readable T inside the band), not TENSION-CONFIRMED-readable-only-hot (no readable T outside it either).

**Layered, per metric:**

- **PASS (STANDARD, machinery):** batched physics matches the frozen scalar `ep_vehicle` to **4×10⁻¹⁶**
  (grad / hess-vec / T=0 settle); the T=0 converged oracle reproduces the bridge E1-null floor
  **cross/diag = 5.19×10⁻⁶ (seed 42), settle-steps [1102,1929,1455,2609,3313,1552]** — bit-consistent with
  `bridge_test_results.json`. The reparam-BPTT oracle is FD-validated **matched-CRN cross_cos = 1.00000 /
  0.99996, relerr < 0.01** (T = 0.04 / 0.152): the estimator is *correct per-replica*.
- **RESULT (EMPIRICAL, the finding):** the same oracle's **mean is unresolvable** at T>0 (snr ≈ 1, flat) —
  correct estimator, un-concentrating mean. The two facts together are the whole story: the object exists
  per-sample but has no well-behaved expectation at feasible sampling.
- **RESULT (metric c):** the no-backprop local read (the FiniteTempEP free/nudge contrast, recurrent-EP
  form) is never locally readable (cos never ≥ 0.90).
- **BEYOND-PREREG (EMPIRICAL):** the barrier ΔH — the prereg's *single deciding unknown* — is now
  **MEASURED: ΔH ≈ 0.026** (Arrhenius fit of r_flip(T)), which is **BELOW** the prereg's ΔH ≲ 0.3
  "shallow-barrier rescue" threshold. The prereg predicted shallow barriers would flip the verdict to
  BRIDGE-RESURRECTS. They did **not**: shallow *and* still NULL. The barrier-Kramers reasoning is therefore
  incomplete — see §5.

---

## 1. What was built and compared (DESIGN, forward vs backprop)

The **cross** object is `bridge_test.oracle_gradients`' decomposition under finite-T Langevin dynamics
(consistent for oracle and local read):
`cross ≡ full(carry threaded) − diag(carry-in frozen)`, credit that flows to earlier windows for later
losses through the one-way carry.

- **ORACLE (ground-truth, BACKPROP).** Reparameterization / pathwise BPTT through the Langevin chain
  with noise increments FROZEN per replica (= common random numbers); full-carry (co-state threaded
  across window boundaries) minus carry-frozen diagonal; mean over n_noise CRN replicas. Noise is
  additive in Euler–Maruyama ⇒ it drops from the state-Jacobian, so the adjoint recursion is
  *identical* to `ep_vehicle.bptt_window` run along the noisy trajectory. FD-validated (central FD, CRN).
- **LOCAL READ (no backprop).** The FiniteTempEP free/nudge contrast — `ep_window`'s object with
  `settle_n` replaced by a Langevin settle — in the **recurrent-EP form**: the ±β nudge is PROPAGATED
  through the carry (nudged endpoints carried forward = "full") vs held per-window (free endpoint
  carried = "diag"); `cross_local = full − diag`, thermally time-averaged, averaged over n_settle
  replicas. Budget B0 = 1 free + 1 (±β) pair per window (= n_settle 1). *(DESIGN-CHOICE: propagated-nudge
  full; an independent forward **score-function / REINFORCE** cross — the same object per prereg §1's
  drift-score identity — is reported as a cross-check.)* Both legs are forward settle relaxations only;
  no reverse co-state is ever called in an EP estimator.

At T=0 both legs reduce to the bridge result: the local diagonal matches the oracle diagonal to
**cos = 1.00000** (converged depth), reproducing the FiniteTempEP win; the cross collapses to the
E1-null ~10⁻⁶.

## 2. Metric (a) — SMOOTH RESURRECTION: point-estimate yes, RESOLVED no (the crux)

Median over seeds, per T (full JSON has all 3 seeds):

| T | oracle cross/diag (pt-est) | oracle **cross_snr** | resolved (100× & snr≥3)? |
|---|---|---|---|
| 0 (converged floor) | **5–7×10⁻⁶** | — (deterministic) | reference |
| 0.01 | 1.2×10⁻¹ | 1.41 | ✗ |
| 0.013 | 1.5 | 0.97 | ✗ |
| 0.02 | 3.2×10⁻² | 0.90 | ✗ |
| 0.04 | 5.4×10⁻² | 0.89 | ✗ |
| 0.06 | 3.0×10⁻¹ | 1.01 | ✗ |
| 0.10 | 2.4×10⁻¹ | 1.00 | ✗ |
| 0.152 | 3.8×10⁻¹ | 0.95 | ✗ |
| 0.22 | 8.1×10⁻¹ | 1.00 | ✗ |
| 0.32 | 5.5 | 1.00 | ✗ |
| 0.39 | 1.0×10² | 1.00 | ✗ |
| 0.48 | 2.6×10³ | 0.99 | ✗ |

The point-estimate "resurrects" by up to 10⁸× the floor, but **cross_snr sits at ≈1 for every T**, i.e.
‖mean‖ ≈ its own standard error. The **n_noise-scaling test (seed 42, DECISIVE)** confirms the mean does
not concentrate:

| T | n_noise 128 → 512 : cross/diag | snr 128 → 512 |
|---|---|---|
| 0.04 | 0.925 → 0.508 | 0.90 → 0.88 |
| 0.152 | 1.453 → 7.078 | 0.98 → 1.02 |
| 0.32 | 0.365 → 62.06 | 0.89 → 0.92 |

A resolved signal would give snr growing ~√n and a stable ratio; instead the ratio jumps erratically
(0.36 → 62 at T=0.32) while snr stays pinned at ~1 — the signature of **heavy-tailed pathwise variance**
(near-separatrix trajectories give O(1)-probability, unbounded-magnitude ∂_K excursions). The
estimator is *correct* (matched-CRN cross_cos = 1.0) but its expectation is not sampleable at feasible
cost — exactly the Kramers-slow readability the prereg §3-4 predicted, now shown to bite even the
**backprop** oracle, not just the local read. **⇒ metric (a): NO RESOLVED RESURRECTION at any T.**

## 3. Metric (b)+(c) — LOCAL READ never readable, at any T, any seed

The no-backprop free/nudge cross, compared to the (best-available) oracle cross:

| statistic | value |
|---|---|
| median cos(local B0=n_settle1, oracle), over T | −0.32 … +0.17 (never > 0.5) |
| **best cos over ALL (seed, T, budget ≤ 128)** | **0.606** (seed 44, T=0.06, n_settle 4) |
| n_settle\* = min budget reaching cos ≥ 0.90 | **∅ (none), all T, all seeds** |
| independent score-function/REINFORCE cross cos | ≈ 0 (−0.21 … +0.23) |
| **T_read (min T with B0 cos ≥ 0.90, ≥ 2/3 seeds)** | **∅** |

Both forward no-backprop reads (propagated-nudge EP and drift-score REINFORCE) agree: the cross is not
locally readable. (This is unsurprising once §2 lands — the comparison *target* is itself unresolved —
but it is the pre-registered metric-c object and it fails on its own terms, independent of the oracle.)

## 4. r_flip(T) and the measured barrier ΔH (the prereg's deciding unknown, now measured)

Basin-flip rate (decode-transition per time-unit) along long free Langevin settles from the deployed
carried-in state, per seed:

| T | seed 42 | seed 43 | seed 44 |
|---|---|---|---|
| 0.00 | 0 | 0 | 0 |
| 0.02 | 0.121 | 2×10⁻⁴ | 0.203 |
| 0.04 | 0.179 | 0.017 | 0.234 |
| 0.10 | 0.098 | 0.187 | 0.196 |
| 0.152 | 0.138 | 0.358 | 0.256 |
| 0.32 | 0.335 | 0.500 | 0.449 |
| 0.48 | 0.511 | 0.564 | 0.570 |

r_flip rises smoothly from 0 and saturates ~0.5 hot; seed 43's delayed onset marks a deeper basin.
Arrhenius fit `r_flip = r₀·exp(−ΔH/T)` (median over seeds, 11 T) → **ΔH ≈ 0.026, ln r₀ ≈ −0.96**
(EMPIRICAL). This is a **shallow effective barrier** — well below the prereg's ΔH ≲ 0.3 rescue threshold.
*(Honest: r_flip is not purely Arrhenius — it saturates at high T and seeds differ; ΔH = 0.026 is the
single-slope summary, small either way. Distinct from T4's T=0 structural flip-rate 0.17-0.5, which is a
carry-vs-cold-init landscape quantity, NOT the thermal r_flip — the prereg's same-word caution honored.)*

## 5. Why shallow barriers did NOT rescue it — a sharpening beyond the prereg

The prereg's overlap arithmetic (ΔH/T ≲ ln(t_settle/τ₀)) predicts BRIDGE-RESURRECTS for ΔH ≲ 0.3. We
measured ΔH ≈ 0.026 and still got NULL. The resolution (DERIVED from the data): there is **no Goldilocks
barrier**, because the two failure modes are joined, not separated by a readable window:

- **Shallow / hot (high r_flip):** the settle *mixes across basins within the settle time* → approaches
  the multi-basin Gibbs state → carry is forgotten → the cross-block (carry-specific) piece folds into
  the equilibrium diagonal and **→ 0** (the prereg's equilibrium face, Δ_EP = 0). Shallow barriers
  *erase* the carry credit, they do not expose it.
- **Deep / cold (low r_flip):** carry is remembered (metastable) but flips are rare → the between-basin
  covariance is a **rare-event** estimate → Kramers-slow, unresolvable.
- **Everywhere in between:** the pathwise gradient is **heavy-tailed** (near-separatrix ∂_K blow-ups),
  so the mean is dominated by rare enormous terms and never concentrates (snr ≈ 1, §2).

So the discrete π₀ basin-selection that carries the memory (BRIDGE_TEST §T4) is **not regularized into a
smooth π₁ gradient by finite T** — hot enough to be readable is hot enough to forget; cold enough to
remember is cold enough to be Kramers-locked; and the transition region is pathologically heavy-tailed.
This is a *stronger* statement than the prereg's barrier-height contingency.

## 6. Viability (T_crit^vehicle, measured on the same axis) and the band placement

Finite-T EP training on the vehicle (descent-fraction 1 − loss_f/loss_0, the
`BAND_INTERSECTION`/`sigma_dot_instrument.py:586` criterion) never reaches the 0.5 bar at **any** T on
this harder 12-token streaming grammar (peak descent ≈ 0.19–0.23 cold, seeds 42/43/44) — so
**T_crit^vehicle is undefined by the literal 0.5-criterion** (per-seed all None; we fall back to the toy
xref T_crit = 0.152). The *trend* is the band evidence and matches `BAND_INTERSECTION`: descent is on its
cold plateau for T ≲ 0.06–0.10, degrades through 0.15–0.32, and **collapses hot** (T ≥ 0.39: descent
0.01–0.03). EP-viability lives cold; readability lives nowhere. Because T_read = ∅, the inside-vs-outside
comparison is moot — the NULL holds independent of the exact band edge. *(EMPIRICAL, honest scale caveat:
the vehicle's absolute EP descent is weaker than the toy's — the 0.5-criterion is a toy-calibrated bar the
vehicle does not clear; the descent-collapse hot is nonetheless a clean on-axis viability signal.)*

## 7. Unifying-hypothesis verdict (robustness vs differentiability)

The tension is **upheld and sharpened** on the T>0 axis — but through the NULL branch, not the
readable-only-hot branch the prereg pre-committed as most likely. Robust carry memory (discrete basin
selection) is anti-correlated with local credit-assignability so strongly that finite-T noise produces
**no** resolvable smooth cross gradient at any temperature — the smooth object is either equilibrated-away
(hot), Kramers-locked (cold), or heavy-tailed-unresolvable (between), even with a backprop oracle and even
at a measured-shallow barrier. This matches band-intersection (criticality vs EP-viability) and T3
(cold = informative) in *direction*, and it is a genuine both-way test: shallow barriers were the
prereg's REFUTE-the-tension trigger, and they **failed to refute** — the tension survived its own
falsifier. Thread 2's question (does TOPOLOGICAL protection escape this?) remains open and is not
addressed here.

## 8. Honest gaps / not claimed

- **Not** a claim that the true E[cross] is exactly zero — only that it is **not resolvable** above
  sampling noise at n_noise ≤ 512 (heavy-tailed); "≈ E1-null floor" and "nonzero-but-Kramers-unresolvable"
  are observationally identical here, and *both* are NULL for a *readable* gradient. Distinguishing them
  would need variance-reduced estimators (e.g. stratified basin sampling) — an open thread.
- Settle depth 1200+400 is deployed/metastable-to-thermalized (seed 42 converged, seed 44 marginal vs its
  N*=1521). The cross was probed at converged depth for the floor; the T>0 face-dependence (metastable vs
  equilibrated) is the §5 mechanism, not separately swept at multiple depths per T.
- The marginal-basin/critical-K "fast first-passage" rescue channel is implicitly probed (ΔH ≈ 0.026 IS
  the marginal regime) and did not fire; a *targeted* near-separatrix carry-in cohort split was not run
  (prereg honest-gap: flagged, not frozen into the primary metric).
- The propagated-nudge "full recurrent EP" is a DESIGN-CHOICE operationalization of `ep_window`'s contrast
  through the one-way carry; the score-function cross corroborates but the two are different-variance
  estimators of the same object (prereg §1). Only the equilibrium K-face and the deterministic
  adjoint = holonomy identity are kernel-certified; the T>0 basin-score = Angle-2 identity remains
  PAPER-LEVEL (unverified offline).
- T_crit^vehicle undefined by the 0.5-criterion (§6); toy xref 0.152 used. Single task instance, toy scale
  (P = 468, 12-token grammar, M = 6). No claim transfers to the deployed Living-Mind readout without
  re-derivation.

---

## Files

- `experiments/ep_vehicle/basin_credit_test.py` — the test (imports frozen `ep_vehicle`, reuses the
  `sigma_dot_instrument` EM σ=√(2T) convention; batched physics asserted vs frozen scalar to 1e-16).
- `experiments/ep_vehicle/basin_credit_results_full.json` — 3 seeds × 12 T, oracle/local/score/r_flip/FD,
  n_noise-scaling, viability, Arrhenius ΔH, frozen verdict (`verdict_token = NULL`).
- `experiments/ep_vehicle/basin_credit_results_smoke.json` — harness/fidelity smoke + matched-CRN FD
  cross_cos = 1.0.
- This document.

---

## PROVENANCE (2026-07-04)

This doc + `basin_credit_results_full.json` are the test agent's on-disk output. The orchestrating
workflow (`wf_9cd8b49d-97f`) then FAILED at the agent's structured-output *reporting* step
(retry-cap exceeded after the 4273 s run) — so its synthesize + adversarial-referee phases did NOT
execute. The results are deterministic and complete; the load-bearing claim (`cross_snr ≈ 1, FLAT
across n_noise 128→512` = un-concentrable) was **independently spot-checked** post-hoc (confirmed:
T=0.152 snr 0.979→1.017, T=0.32 0.890→0.924, while the point-estimate thrashes 0.365→62). EP still
descends at T>0 (0.18–0.19 ≈ the T=0 value), so this is specifically a cross-block-credit null, not a
learning failure. A from-scratch adversarial reproduction is deferred to the ω-restored workflow's
referee. The two probe threads (Thread 1 theory, Thread 2 SU(2)/skyrmion) completed and are recorded
in the workflow journal.
