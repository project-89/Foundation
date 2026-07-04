# THE BRIDGE TEST — does the free/nudge carry-region difference equal the cross-block temporal gradient, LOCALLY (no backprop)? (2026-07-04)

*Numerical adjudication of the topological-eligibility-trace bridge conjecture
(`TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md` §4), run against the FROZEN pre-registered
metric supplied in the task synthesis (bridge_statement / testable_object / prereg_metric /
no_backprop_check / labels). Vehicle + settling + BPTT machinery reused from
`experiments/ep_vehicle/ep_vehicle.py` (frozen, untouched). Script:
`experiments/ep_vehicle/bridge_test.py`. Results: `experiments/ep_vehicle/bridge_test_results.json`
(3 seeds {42,43,44}, chain M=6, converged tol=1e-6, 72.4 s, deterministic — bit-identical on rerun).*

**Label discipline** (per `EP_VEHICLE_PREREG` §8): STANDARD / DERIVED / CONJECTURAL / EMPIRICAL.
Never round up. A refutation and a needed-correction-term are RESULTS, reported plainly.

---

## VERDICT (verbatim from the frozen rule)

> **REFUTED** — the free/nudge carry-region difference does NOT equal the cross-block temporal
> gradient as a **NO-BACKPROP** object at range ≥2. The single-contrast endpoint estimator gives
> **R = 0.00 on all three seeds** (the frozen REFUTED trigger is R ≤ 0.10), by the E1 endpoint-null
> **and** causality. The range-1 abelian survivor holds — but **only** via the O(N*) time-resolved /
> reverse sweep (backprop-in-disguise); the LOCAL lab-gauge forward shortcut fails and is per-seed
> inconsistent (cos = −0.196 / +0.054 / +0.452, INCONCLUSIVE by the prereg's own robustness clause).

This is a **PASS for the STANDARD CORE and REFUTED for the CONJECTURAL EXTENSION** — exactly the
layered outcome the synthesis pre-declared. Verdict lines, per layer:

- **PASS (STANDARD)** — the within-block equilibrium diagonal is a free/nudge two-phase contrast, no
  backprop: `cos(ĝ_EP_diag, ĝ_oracle_diag) = 0.99999999` (7–9 nines, all seeds). Reproduces the
  `EP_VEHICLE_VERDICT` cos = 1.0. (FiniteTempEP.lean.)
- **PASS (STANDARD)** — the abstract identity `G_cross = Σ g_b^T Φ_b…Φ_{a+1} B_a` holds: the reverse
  co-state equals the explicit forward-transport transpose to machine precision
  (`cos = 1.0000000000`, residual ≤ 4×10⁻¹⁶, all seeds). Textbook adjoint = holonomy-transpose.
- **REFUTED (CONJECTURAL)** — the *no-backprop locality* claim (single-contrast free/nudge carry
  read = G_cross) is false at range ≥2. No correction term rescues locality; the only fix
  (time-resolved sweep) *is* backprop.
- **CORRECTION REQUIRED, not optional** — the dominant recurrent-carry credit is **discrete
  basin-selection**, captured by NO smooth holonomy (§ T4). The smooth tower is the E1-null.

---

## 1. What was compared (converged regime; the regime is itself a finding)

The bridge's objects (E1-null, holonomy Φ, reciprocity) are DEFINED only at settled fixed points
(`E1_DISCHARGE_2026-07-04.md`: isolated nondegenerate clamped minimum, PD Hessian). At the DEPLOYED
depth N*≈491 the vehicle's cross-basin free settles are **under-converged** (they need 1100–7700
steps — `settle_steps` in the JSON), so the test settles each window to residual-gradient tolerance
1e-6 (adaptive depth). There the within-block diagonal EP equals the implicit gradient to ~1e-8 — the
regime where the `EP_VEHICLE_VERDICT` cos = 1.0 lives. A deployed-N* panel is reported separately
(§6): under-convergence there makes the "cross" transient-dominated — orthogonal to the bridge.

- **TARGET (backprop ground truth):** `G_cross^oracle` = full-carry BPTT-through-time (co-state
  threaded across window boundaries, `bridge_test.py:oracle_gradients`) MINUS the within-block
  diagonal `Σ_a B_a^T g_a`. This is the honest oracle the synthesis demands — NOT the deployed
  `bptt_window`, which truncates carry-in (`ep_vehicle.py:286-288`). FD-validated: full/diag/cross
  component cosines = **1.000000** on all seeds (`oracle_fd_validation`).
- **EP OBJECT (NO backprop):** the free/nudge carry-region difference, LAB gauge (raw phases),
  from forward settle relaxations only.

## 2. THE FIVE PRE-REGISTERED MEASUREMENTS

### T2 — range-≥2 endpoint falsifier (the FROZEN-RULE PRIMARY metric) → REFUTED

The single-contrast endpoint estimator (nudge the loss window's OUT ±β, one extra settle each,
read the free/nudge endpoint difference in the carry region, contract to credit earlier windows,
LAB gauge) gives, on the deployed causal stream:

| seed | R = ‖ĝ_cross^EP‖ / ‖G_cross^oracle‖ | frozen trigger (R ≤ 0.10) |
|---|---|---|
| 42 | **0.00** | REFUTED |
| 43 | **0.00** | REFUTED |
| 44 | **0.00** | REFUTED |

**Two independent reasons, both pre-declared** (`no_backprop_check`): (1) **CAUSALITY** — a downstream
nudge does not recompute any earlier window's settled state (one-way carry), so the free/nudge
difference read at window a<b is *identically the zero vector* (§ T5). (2) **E1 endpoint-null** — even
granting acausal transport, the endpoint free/nudge response is the *within-block* adjoint
`H_FF⁻¹∂C`, not the transported cross adjoint: the direction test `cos(endpoint response,
transported cross adjoint)` sits at −0.35…+0.32 (mean +0.04 / −0.16 / −0.51), all ≤ 0.30. **The
single-extra-settle property that WAS the entire EP win does not survive to range ≥2.**

### T1 — range-1 survivor → holds ONLY via the O(N*) sweep; the local shortcut FAILS

| estimator | gauge | range-1 cos | status | cost |
|---|---|---|---|---|
| time-resolved / reverse co-state | — | **1.000** (all seeds) | survivor **holds** | O(N*) sweep = **backprop-in-disguise** |
| per-segment SVD/polar gauge | polar | **1.000** (all seeds) | survivor holds | full explicit Φ = O(N*·F) forward sweep; **not single-valued** |
| forward-reciprocity single contrast | **lab (deployed)** | **−0.196 / +0.054 / +0.452** | **FAILS**, per-seed **INCONSISTENT** | 2 settle runs (local) |

The lab-gauge forward shortcut is per-seed inconsistent — mirroring the `EP_VEHICLE_VERDICT`
`cos_ep_bptt` diagnostic (0.236 / 1.000 / −0.004). By the prereg's own robustness clause this leg is
**INCONCLUSIVE**; we lean on the robust signals (T2 R=0, SVD-gauge, T5, T4). The reciprocity failure
is because a multi-step settle through a *rotating* Hessian makes Φ ≠ Φᵀ (§ T3): Φ → (rank-1
symmetric slow mode) × (asymmetric transient), so `cos(Φg, Φᵀg) = cos(u, w)` with u ≠ w. The polar
gauge makes range-1 exact **trivially** (in Φ=UΣVᵀ's own frame, Σ is symmetric) — which is precisely
why it requires the explicit Φ (the O(N*·F) sweep) and is *not* a single-contrast local read.

### T3 — order-sensitivity → OPERATIVE (the gauge no-go bites)

Median `‖[H_FF(t),H_FF(t')]‖ / ‖H_FF‖²` along the settle (log-spaced sampling capturing the
transient): **0.191 / 0.214 / 0.226** (max 0.34 / 0.28 / 0.36), all ≥ the 0.05 gate → path-ordering is
real. The gauge no-go therefore bites: **no single window-time gauge makes the forward-measured
holonomy-difference equal G_cross once [J_a,J_b]≠0** — quantified by the SVD-gauge collapse across
range:

| range R | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| SVD-gauge recip cos (seed 42) | 1.000 | 0.056 | 0.029 | 0.008 | 0.008 |

Range-1 exact in the per-segment polar gauge; the interior frame-mismatch collapses it at R≥2. **The
proposal's claimed advantage (non-abelian sequence recording) and its measurement mechanism
(forward nudge = local, no backprop) are mutually exclusive** — the non-abelian regime is the ONLY one
where the holonomy beats a scalar trace, and it is exactly the regime where the local read fails.
(Label caution, delivered as the synthesis demanded: Φ lives in the **GL(F,ℝ)/O(F=24) tangent-frame
group, NOT the SU(2)/SO(3) frame sector** the proposal's §5 names — same word, different object; the
proposal's SU(2) bridge is NOT delivered here.)

### T4 — basin-vs-smooth decomposition → BASIN-DOMINANCE (the real credit is discrete)

Warm(carried)-vs-cold(fixed-init) settled-state RMS phase distance, per window:

| | within-basin windows | basin-flipped windows |
|---|---|---|
| warm–cold distance | **exactly 0.000** (E1-null: warm-start-independent fixed point) | **1.1–1.4 rad** (O(1) discrete jump) |
| basin-flip rate | 0.50 / 0.17 / 0.50 (seeds 42/43/44) | |

The **within-basin smooth channel is literally zero** (the E1-null, exact) while the discrete
basin-flip channel is O(1) — matching the carry-ablation delta class (0.026 / 0.029,
`EP_VEHICLE_VERDICT` §3). **No smooth holonomy captures a basin flip**: ‖Φ‖ ≤ ρ^N* ≈ 0.005 (measured
median 1.4–2.9×10⁻⁵ at this depth, and → 10⁻²¹ as depth grows, `e1_null_trend`), while the flip
effect is ~1 rad. The both-way falsifier fired for basin-dominance, not for the smooth channel.

### T5 — causality zero → one-way handoff CONFIRMED

Nudge the last window's OUT; the free/nudge difference of every earlier window's settled state is
**0.0e+00 exactly** (≤ machine-ε·‖g‖) on all seeds. The both-way clause (any nonzero upstream
response would falsify the one-way handoff) did not fire: **the carry is a one-way handoff; there is
no upstream transport to gauge without reintroducing the forbidden bidirectional leak
(Gap-1(b)/exp96).** In the deployed dynamical system the object does not exist to be read.

## 3. NO-BACKPROP property — empirically CONFIRMED

Enforced by a runtime guard (`bridge_test.py:nobackprop`): every EP estimator runs inside a context
that ASSERTS the reverse-co-state and linear-solve counters do not move. Final:
`reverse_costate_steps = 177310` (used by the ORACLE only), `linalg_solve = 0`; **zero adjoint/solve
ops fired inside any EP estimator** across the whole run (the assertion would have raised otherwise).
The no-backprop object is a genuine *physical* forward nudge: the tangent-linear JVP equals a literal
two-settle-run finite difference to `cos = 0.99999+`, relerr ~1×10⁻³ (`jvp_vs_fd_range1`). "No
explicit Jacobian / all-physics" ≠ "local, no backprop": the only object that recovers G_cross is the
O(N*) time-resolved read, which *is* BPTT-through-time reproduced step-by-step.

## 4. Correction terms — tested WITH and WITHOUT

- **Equilibrium subtraction (mandatory).** WITHOUT it, the cross question is invisible: EP nails the
  diagonal (cos = 1.0), which is 99.9995% of the full gradient (‖cross‖/‖diag‖ ≈ 5–7×10⁻⁶), so any
  cross signal is swamped. WITH it (the off-diagonal `G_cross`), the endpoint EP gives R = 0. → the
  clean object is off-diagonal only; subtraction is not optional.
- **Discrete basin-selection term (REQUIRED).** WITHOUT it, the smooth-holonomy prediction for the
  carry gradient is ~ρ^N* ≈ 0 (E1-null) — which **cannot** be the deployed 0.083 carry gap. WITH the
  discrete term (T4: O(1) flips at rate 0.17–0.50, matching the 0.026/0.029 ablation class), the carry
  credit is accounted for. The smooth holonomy alone fails; the basin term is load-bearing.
- **Nonequilibrium Δ_EP (T>0) — UNTESTED here, a prediction; the T=0 falsifier PASSED.** The vehicle
  is T=0/deterministic, so the entropy-production correction `Δ_EP = (ds_b/dK)ᵀ Cov_path(Φᵀ∇C, 𝒮)`
  MUST be exactly 0 (residual ≤ O(β²)). Measured deterministic-transport identity residual
  (|1 − cos(reverse, explicit-forward-transpose)|) = **4×10⁻¹⁶ / 1×10⁻¹⁶ / 0.0** — the HARD both-way
  falsifier for Angle-2's Step-5a exactness proof **did not fire** (a nonzero T=0 residual would have
  refuted it). Δ_EP is a warm-substrate (T>0) prediction, honestly UNTESTED by this frozen run.

## 5. E1-null, quantified (the smooth tower IS the truncation residual)

`‖Φ‖` collapses geometrically with settle depth — the fixed point is warm-start-independent
(E1_DISCHARGE PD-Hessian isolated minimum):

| depth (seed 42) | 1102 | 1502 | 2302 | 4102 |
|---|---|---|---|---|
| ‖Φ‖ | 2.5×10⁻⁶ | 2.4×10⁻⁸ | 2.2×10⁻¹² | 1.9×10⁻²¹ |

The magnitude certificate `‖Φ_{b←a}‖ ≤ (ε/C0)^{b−a} = 0.005^{b−a}` (`ep_vehicle.py:404`) holds with
enormous margin. **The smooth cross-block equilibrium gradient is, to the certified accuracy,
indistinguishable from the truncation error of the diagonal** — a sharpening of the E1-null: the same
convergence knob that perfects the diagonal (verdict's cos = 1.0-to-10-digits) sends Φ → 0.

## 6. Deployed-N* panel (honest, secondary)

At the deployed fixed depth N* the cross-basin free settles are under-converged (seed 42 residual
gradient 0.44; seeds 43/44 better: 9.8×10⁻³ / 3.1×10⁻³). There the "cross" is transient-dominated
(‖cross‖/‖diag‖ = 0.70 / 0.046 / 0.0035) and EP's equilibrium diagonal degrades (diag-vs-oracle cos =
0.115 / 0.808 / 0.987) — an **under-convergence artifact** that makes the deployed reality *even more*
hostile to a local endpoint estimator, and is orthogonal to the clean bridge question. It does not
change the verdict (T2 R = 0 is regime-robust).

## 7. What is NOT claimed

Not a refutation of FiniteTempEP (CONFIRMED, cos = 1.0). Not a refutation of the abstract
adjoint=holonomy identity (CONFIRMED to machine precision). Not a test of the SU(2)/SO(3) frame-sector
holonomy (Φ here lives in the GL(F)/O(24) tangent-frame group — same word, different object; the
proposal's §5 SU(2) bridge is undelivered). Not a warm-substrate (T>0) test (Δ_EP UNTESTED — a
prediction). Scope, as the vehicle's: P = 468, 12-token grammar, M = 6 chain, T = 0, single-basin.

**Honest gaps carried forward.** (a) The as-deployed BPTT oracle truncates carry-in
(`ep_vehicle.py:286-288`); this test built the full-carry oracle, so the deployed 0.083 separator and
the theoretical G_cross are confirmed to be *different objects* (§6). (b) Φ across basin boundaries is
undefined (single-basin scope). (c) The SU(2)/frame-sector bridge (`TOPOLOGICAL_ELIGIBILITY_TRACE`
§5/§5.5) is unproven and not delivered. (d) Δ_EP at T>0 untested. (e) The forced-N* under-convergence
for cross-basin windows (§6) means the deployed dynamics are not purely at equilibrium — a real
property of the streaming vehicle, unclosed.

---

## REFEREE CAVEATS (adversarial pass, applied 2026-07-04 — honest-presentation fixes)

The referee reproduced the script bit-for-bit and judged the verdict CORRECT (if anything the
author was *harsher* on the conjecture than the evidence required). Six presentation caveats, kept
so no number is read as more than it is:

1. **`T2 deployed_causal_R = 0.00` is a STRUCTURAL identity, not an independent measurement.** At a
   converged fixed point ∂θ*/∂s_b = 0 exactly (the E1 endpoint-null: a settled basin minimum forgets
   its carry-in), so the single-contrast endpoint estimator is identically zero — the code line
   assigns `np.zeros(P)`. The *physics* content (fixed points forget the carry-in) is real and is
   independently measured: ‖Φ‖ median ≈ 1.4–2.9e-5 and within-basin smooth distance ≈ 0. Read R=0 as
   "the endpoint contrast is structurally null," not as a fitted measurement.
2. **`T1 time-resolved = 1.0` is a tautology** ("backprop computes the gradient"), not a 3-seed
   measurement — it restates that the reverse co-state equals the gradient by construction.
3. **The no-backprop guard is meaningful on its load-bearing leg only.** `reverse_costate_steps`
   correctly registers 0 inside every EP estimator (all 177,310 are the ORACLE's) — that is the real
   no-backprop assertion and it holds. The companion `linalg_solve` counter is vestigial (never
   incremented; nothing calls a linear solve), so it certifies nothing — don't cite it as evidence.
4. **G_cross is NEGLIGIBLE in the converged regime, so "EP misses G_cross" is NOT "EP misses a large
   gradient."** ‖cross‖/‖diag‖ ≈ 5–7e-6 at convergence: the smooth cross-block gradient the bridge is
   *about* is exponentially tiny here. The behavioral carry deficit (`EP_VEHICLE_VERDICT`, 0.083) is
   the DISCRETE basin-flip channel (T4), which no smooth-gradient object — EP *or* backprop — captures.
5. **The T=0 Δ_EP "falsifier pass" is definitional.** At T=0 there is no stochasticity, so the
   nonequilibrium entropy-production correction (Angle 2) is identically zero; the T>0 prediction it
   makes is **UNTESTED here** — a named open thread (does finite-noise operation change the picture?).
6. **External physics-lit citations** (Baiesi–Maes–Wynants; Prost–Joanny–Parrondo; Scellier–Bengio;
   Ernoult–Grollier) were not verified offline — non-load-bearing framing references only.
