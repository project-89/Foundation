# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-07-04
- **Updated by:** Claude (Fable 5) — **LATEST (2026-07-04, FINALIZATION of "gradient descent via entropy
  and free energy" — the EP program is now one verdict-run + one note from finished mathematics with its
  SCOPE WRITTEN INTO ITS HYPOTHESES.** Driven by two LM-side adjudication passes (banked as EP_GAP_LEDGER
  Appendices B + C). Lean unchanged at 74 nodes (today's work is theory-paper + python certs + the engine
  fix); everything committed in the nested foundation repo. THE ARC:
  • **BAND INTERSECTION = PHASE-RESOLVED NESTING** (`docs/BAND_INTERSECTION_2026-07-04.md`, commit 84a2d76):
  engine D ≡ toy T (same Langevin convention, verified kuramoto.rs:111,114 ≡ instrument:209); invariant
  β=K/D. NOISE (β 1.08–2.0) maps OUTSIDE EP-viability (β_crit≈2.7–3.4, T_crit=0.152 — refined from the coarse
  [0.1,0.3] bracket), ANNEAL/CONSOLIDATE far inside; ANNEAL-mapped temp posts the BEST ratio in the sweep
  (mild settling noise HELPS). Verdict projection-robust (per-bond vs per-node ~16×, same side). ⇒ criticality
  (K-side) and EP-dies-hot (D-side) are DIFFERENT AXES; the A9′ cycle time-multiplexes D at fixed K — the two
  headline claims never collide. HARD RULE: EP measurement gates on the A9′ phase flag; **D_noise=1.5 must
  never host an EP measurement**.
  • **E1 STATE-HALF DISCHARGED, Lean-FULL** (`GroundedLaplacian.lean`, 71→74 nodes, commit 9f5ec18):
  clamped Kuramoto Hessian = GROUNDED WEIGHTED LAPLACIAN (`kuramotoLine_secondDeriv`, no matrix plumbing) ·
  PD under coherent weights + grounded free components (`grounded_quadform_posDef`, ReflTransGen reachability
  PROVED) · capstone `kuramoto_coherent_critical_strict`. τ* tie: τ*-coherent ⇒ cos ≥ 0.3032 > 0 ⇒ **coherence
  IS the PD certificate**, an O(E) per-instance check. Trajectory half (REACHING a coherent min) OPEN by name.
  • **EP VEHICLE built per the recurrent-Kuramoto flag** (`docs/EP_VEHICLE_PREREG_2026-07-04.md` + `experiments/
  ep_vehicle/`, commit 4c68470 = the prereg-before-verdict gate): symmetric internal K, tokens as causally-
  clamped drive (NOT a position lattice — avoids the exp96 leak), 3 arms (EP-symmetric-nudge / BPTT-through-
  settling ORACLE / zeroth-order). Leak certificate MECHANICAL-PASS; BPTT proven fair oracle (cos 0.99999995);
  N*=2421 self-certified from the clamped Hessian; β=0.003 (amendment A1 — toy β=0.1 branch-hops here).
  **VERDICT IN: BRANCH 4 (EP UNDERPERFORMS) — pre-registered NEGATIVE, theorem CONFIRMED, deficit CARRY-
  LOCALIZED.** Held-out EP 0.637 < BPTT-oracle 0.720 ≫ zo 0.205; triage cleared N*+β ⇒ EP-on-recurrent-
  vehicle REFUTED at this scale; BUT cos(ĝ_EP,implicit)=1.0 (equilibrium gradient EXACT) and carry-ablation
  localizes the gap to backprop-through-time on the recurrent carry (temporal credit outside equilibrium EP).
  Engine port GATED on the carry question; next prereg = isolate the recurrence. `docs/EP_VEHICLE_VERDICT_2026-07-04.md`.
  • **THE ONE NEW THEOREM: stochastic estimator certification** (`docs/STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md`
  + `certs/langevin_estimator` 9/9 PASS, commit 9cd8dd2): LSI→mixing→certified thermal-average estimator→
  FiniteTempEP-applies-to-what-the-rig-computes, full (λ,t_b,T) error budget, PROVEN-PAPER + toy-validated.
  FINDING: **LT-18 §7.3's LSI constant is FALSE as a global low-noise statement** (twisted-state counterexample
  + measured violation; repaired Holley–Stroock / local Bakry–Émery under the E1 PD Hessian) — erratum
  propagated to registry (parent 4th corpus correction). Toy θ* is METASTABLE ⇒ certified object = basin
  gradient (matches the coherence-gate frame).
  • **COMPLETENESS PAIR** (`docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md`, commit 9cd8dd2): two-timescale adiabatic
  descent lemma PROVEN-PAPER (DERIVED constants, sympy-verified) + SA convergence STATED+SKETCH; QS hypothesis
  named (piecewise-constant clamps license per-token EP). Speed limit PROVEN-PAPER for TOTAL σ̇ — settles the
  "which σ̇" ambiguity; checked clean vs the σ̇ instrument's data.
  • **COHERENCE GATE** (`experiments/ep_vehicle/coherence_gate.py`, commit 9cd8dd2): the O(E) E1 certificate as
  a runtime module — sound (0 PASS-but-not-PD), measurably conservative (66.7% FAIL-but-PD = the predicted
  sufficiency slack); wiring = prereg amendment for the NEXT run (in-flight verdict untouched).
  • **ENGINE FIX** (parent commit 1b46c82b): `spectral.rs` TAU_PLM 0.3 → 0.30320246 = R₀(K_BKT) (the
  band-check flagged the stale pre-decalibration value); lib compiles clean.
  • **T3 disambiguation** (`experiments/ep_kuramoto/t3_fisher_sweep.py`): I(D) ∝ 1/D BOTH ends (cold divergent,
  no informative-hot peak) — "accessible beats informative" is a D-noise statement, no K-side collision.
  Cold rows measured-confirmed (I∝1/T, zero-param variance law); **full sweep DONE — I(D) MONOTONE decreasing
  over the whole band [0.013→0.48], peak cold, NO interior bump (gate G1 PASS); G3 hot-asymptotic law out of
  accessible range (honest scope). `docs/T3_FISHER_DISAMBIGUATION_2026-07-04.md` finalized.**
- **Prior headline (2026-07-04, second overnight run + referees): THE FREE-ENERGY
  PROGRAM'S THEOREM LAYER IS IN. 62→71 nodes, gate green, 4 new theorem-files, all blessed-three:**
  **FiniteTempEP.lean** (Gap 2 CLOSED: ∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged — "gradient descent via entropy
  and free energy" is a KERNEL THEOREM; covariance face = LT-21 score identity with task cost) ·
  **KKT.lean** (G1 CLOSED: "λ IS the legality multiplier" — μ≥0, complementary-slack, μ=0 interior =
  exp17's regime DERIVED; inequality-KKT verified ABSENT from mathlib → 4th upstream item) ·
  **ChannelCapacity.lean** (the INFORMATION FACE: C = −log I₀+βR₀ = log2π−S_vM = zpe−β(1−R₀);
  dC/dβ = βχ>0 KERNEL-REFUTES LT-78 Cor 9.2; at the CLR fixed point V/η = capacity − cost) ·
  EP GAP LEDGER banked (`docs/EP_GAP_LEDGER_2026-07-03.md` = the EP-line inheritance doc): Gap 1 DECIDED
  (b) EP=L1-symmetric-continual, L0 frozen (K-symmetry AUDITED: symmetric-in-practice-but-violable, 7
  writers verified, α_inter k_eff-force trap found, guard specified) · Gap 2 ✔ · Gap 3 = named E1 ·
  Gap 4 ✔ DERIVED+MEASURED (`EP_BOUNDS`: bias rate = Hessian prediction to 0.4–2.5%; N=3 truncation-
  dominated ON-INSTANCE, symmetric nudging MANDATORY; 1/√P law to 0.3%; EXP-NATIVE-TEACHER ordering
  PRE-REGISTERED, factor √(πP/2)). **SHANNON SURVEY** (`SHANNON_INFORMATION_SURVEY`): Shannon-CLR's S_ij
  is Fiedler/LT-174 NOT Shannon; 3 corpus errors found+propagated to registry (LT-64 7/7-drift + wrong
  asymptote; LT-78 Cor 9.2 FALSE). **σ̇ INSTRUMENT built+validated** (5/5 PASS, Itô sign fixed;
  `SIGMA_DOT_INSTRUMENT`): T4's measurement side exists; EP learning survives Langevin to T=0.1.
  Commits: 6593a28 a025c39 6e72985 f0ba6be 0a79a02 (+registry 580e7e2d).
- **Prior headline (2026-06-24/07-02):** **LT-03 DE-CALIBRATED (all 5 constants resolved — τ_PLM := R₀(K_BKT)
  identification w/ EXACT collapses D_high=πK/2 & LT-06's 0.64=K_BKT; R_crit DISSOLVED: real constant is
  topology-derived R_cross=(b/s)·λmax(C_m)/λ₁(S_intra)=2.087, "1.5"/"2.5" were detector knob/grid artifacts;
  Boltzmann band-criterion VACUOUS ∀N≥4 → replaced by Kramers D_low=ΔH/ln(T_obs/τ₀); A9′ 4/6 window-derived,
  α_inter=0.3 ILLEGAL by own window, T_consolidate=600 flip RETRODICTS the NPD=1 failure) — cert
  `certs/lt03_decalibration` (39 rows, CI-enforced) + doc `docs/LT03_DECALIBRATION_2026-06-24.md`.
  **LEARNING-THERMODYNAMICS SURVEY done** (`docs/LEARNING_THERMODYNAMICS_2026-07-02.md`): the CLR potential
  IS von Mises free energy + cost (Z_vM=2π·I₀ — kernel-certified, previously unnamed); 5 sector-local F's,
  no unified F[θ,a,K]; attack order T5 (amplitude=precision, a*=R₀⁻¹(r), converts the 2026-07-01 WS2-B
  AMP-NEUTRAL null into a PREDICTION; decisive test = heteroscedastic rescue) → T4 (finite-time speed limit;
  needs σ̇ instrument) → T1-kernel only (Hellmann–Feynman dF/dK node); T2 = honest downgrade (accept rule is
  greedy zeroth-order, NOT EP); T3 unsupported as stated → restate as band-form. Spine erratum found: A_φ
  weights a_j but exact gradient is a_i·a_j. Earlier this arc: ascent law UNCONDITIONAL
  (`kuramoto_converges_to_PLMs`), migration loop (LT-18/15/57 + Iₙ family), 62 nodes, 7 certs, gate green.**
- **Prior headline (2026-06-24):** **THE ASCENT-LAW ARC IS COMPLETE: the genuine "coherence dynamics
  converge to phase-locked modes" is now UNCONDITIONAL and kernel-certified on the real Kuramoto system.
  Registry 29→42 nodes, build + gen_views gate green (all 41 proven ⊆ allowlist, no sorry, rung-clean);
  `#print axioms kuramoto_converges_to_PLMs` = [propext, Classical.choice, Quot.sound].** Across Stages
  4–6 (`LaSalle.lean` hardening: convergence DERIVED not assumed; `Kuramoto.lean`: energy instantiated, the
  abstract law fired on the real `H`; `KuramotoFlow.lean`: field globally Lipschitz + integral-curve
  uniqueness; `KuramotoFlowGlobal.lean`: the global `Flow` constructed by hand — existence via manifold
  integral curves + uniform Picard-Lindelöf, group law via determinism, joint continuity via Grönwall —
  discharging `kuramoto_lasalle`'s last hypothesis). Reusable spinoff: "bounded+globally-Lipschitz field ⇒
  global `Flow`" is upstreamable. (Construction de-risked by spikes wf_62ac20dc-c55 / wf_5f8b094a-3a2.)
  **Then the migration loop opened: LT-18 (Gibbs Entropy Bridge) migrated** (`GibbsEntropy.lean`, finite-
  ensemble classical core — fluctuation identity `d⟨u⟩/dβ=Var`, `Var≥0`, order-monotone, `dS_G/dβ=−β·Var≤0`)
  **and LT-15 (Mode Extraction, fingerprint kernel) migrated** (`ModeMap.lean` — Thm 3.3 Lipschitz
  `|c_k(Φ)−c_k(Φ')| ≤ 2k·sup|ΔΦ|` + Cor 8.2 gauge + Cor 8.3 relabeling invariance; **Thm 3.2 = named WEYL
  GAP**: mathlib has NO Weyl eigenvalue-perturbation / Courant–Fischer — upstreamable like LaSalle)
  **and LT-57 (Entropy-Spectrum dictionary) migrated** (`EntropySpectrum.lean` — central identity
  `m=−log C`, `C=e^{−m}`, χ-identity, `ZPE=∫₀^β(1−C)` full FTC form, + `I1_pos` via π−θ reflection)
  **and the general-Iₙ Bessel family added** (`BesselFamily.lean` — three-term recurrence
  `(n+1)Iₙ₊₁=(K/2)(Iₙ−Iₙ₊₂)` via single FTC + product-to-sum; **LT-57 Thm 4.1 spectral-ratio recursion
  PROMOTED carried→proven**, `r_{n+2}=r_n−(2(n+1)/K)r_{n+1}`, all ratios from C and K).
  **42→58 nodes**, gate green, `#print axioms` verified on every headline. `LT_MAP.md` status column
  refreshed (14 migrated ✓/◐).

---

## ⇄ SESSION PROTOCOL — read at start, run at end (do this every session)

**ON START:** read `AGENT.md` (load order), then this file top-to-bottom. Pick a task from
"Next actions" / open frontiers / errata. That is your whole onboarding — do not load the corpus.

**ON CLOSE (before you stop — not optional):**
1. **Update this file IN PLACE** — bump `Last updated`/`Updated by`; move done items out of
   "Next actions"; re-rank. STATE drifts the moment this is skipped.
2. **Verify before you write** — every file you cite exists (`ls`/Read it); every number was run,
   not remembered (the program's lived failure mode — see Process note).
3. **Re-gate + commit** — run `bash ci/check.sh` (build · gen_views axiom gate · generated-pure ·
   certs must ALL pass); commit `generated/registry.yaml` if it changed. Message states verified
   vs claimed; end with the Co-Authored-By line.

*The axiom gate is MACHINE-ENFORCED (`ci/check.sh`); a sorry'd `proven` node turns it red
(`ci/negative_test.sh`), a cross-rung leak too (`ci/rung_negative_test.sh`). The ON-CLOSE discipline
is still self-reported until CI runs on a remote (Next action #2).*

---

## Current focus

**Spine + flagship arcs in, and the ASCENT-LAW ARC IS COMPLETE: substrate (Rung 0–2) + R₀(2/π) value +
the genuine ascent law, now UNCONDITIONAL on the real Kuramoto system (`kuramoto_converges_to_PLMs` —
global `Flow` constructed, no assumed dynamics, kernel-certified), 77 nodes, gate green.** The migration
loop is running (LT-18 + LT-15 + LT-57 migrated); pick the next from "Next actions".
The mission stands (rigorous re-derivation that CLOSES gaps, 2026-06-20): the two keystones —
**z=4 emergence** and **K_BKT pinning** — remain the PRIMARY frontier targets.

## Last verified state (receipts — build + gen_views gate green, 77 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `Tools/GenViews.lean` scans the compiled env for `NodeMeta`, runs
  `collectAxioms`, GATES every `proven` node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx`) + a
  RUNG-MONOTONICITY gate (no node depends on a higher-rung node). Both negative tests PROVEN. `generated/
  registry.yaml` auto-generated (77 nodes). NOT yet on a remote (Next #1).
- **Substrate Rung 0–2 (kernel-clean, no axiom):** primitives → capital (LT-01 algebra) → Bessel from
  scratch (`R₀`, `R₀′`, `d/dK log I₀=R₀`) → N-CLR-GRAD gradient-flow → Fiedler budget-neutrality →
  `K_BKT=2/π` IMPORTED → Dirac/Clifford (LT-89 chiral grading, LT-80 g=2 root) → z=4 ladder (Bravais
  `z≥d+1` floor + saturation, codim-2 point/line/surface core, simplex equiangularity). `Foundation/Rung{0,1,2}_*`.
- **NEW — R₀(2/π) value chain** (`Rung0_Substrate/R0Interval.lean`): Wallis `W 0..W 12` (`W(2j)=π·C(2j,j)/4ʲ`)
  → `I0_taylor_le`/`I1_taylor_le` (Lagrange-remainder enclosures via `Real.exp_bound`) →
  `R0_two_div_pi_bound : R₀(2/π)∈(0.3031,0.3033)` → `inv_R0_pow4_skeleton : 1/R₀⁴∈(118.1,118.6)`.
- **The genuine ascent law** (`Ascent.lean` + `LaSalle.lean`): `gradientFlow_hasDerivAt`/
  `gradientFlow_descent` (φ̇=−∇H ⇒ dH/dt=−‖∇H‖²≤0) · `tendsto_lyapunov_atInf` · `lasalle_const_on_omegaLimit`
  (V≡c on the ω-limit) · `lasalle_gradientFlow_omegaLimit_subset_critical` (ϕ:Flow ⇒ ω-limit ⊆ {∇H=0}).
  Replaces the circular canon Thm 7.1.
- **NEW — Stage-4 hardening** (`LaSalle.lean`): `flow_gradientVelocity` (rate `−‖∇H‖²` at EVERY t via the
  flow group law) · `gradientFlow_antitone` · `lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`
  (convergence DERIVED from descent + `BddBelow`, not assumed — the assumed `hc` removed).
- **NEW — Stage-5 Kuramoto instantiation** (`Kuramoto.lean`): `kuramotoEnergy = −∑ K_ij cos(φ_i−φ_j)` on
  `EuclideanSpace ℝ (Fin n)` · `kuramoto_continuous` · `kuramoto_bddBelow` (H≥−∑|K|) · `kuramoto_hasGradientAt`
  (∇H=∑ K_ij sin(φ_i−φ_j)(eᵢ−eⱼ), HasFDerivAt-chain + Riesz `toDual(eᵢ)=projᵢ`) · `kuramoto_gradientFlow_descent`
  (dH/dt≤0 on the REAL energy) · `kuramoto_lasalle` (ascent law for the real system; hH/hgrad/hbdd discharged,
  only `hflow` = Flow construction remains).
- **Stage-6 Flow analytic core** (`KuramotoFlow.lean`): `kuramotoField = −∇H` · `kuramoto_field_lipschitz`
  (globally Lipschitz) · `kuramoto_integralCurve_unique` (DETERMINISM via `ODE_solution_unique_univ`).
- **NEW — Stage-6 capstone: the global `Flow`** (`KuramotoFlowGlobal.lean`): `kuramotoField_contDiff`/`_bounded` ·
  `kuramoto_exists_global_integralCurve` (manifold route: `contMDiff_vectorSpace_iff_contDiff` +
  `IsPicardLindelof.of_time_independent` uniform-ε + `exists_isMIntegralCurve_of_isMIntegralCurveOn`) →
  `kuramoto_exists_global_hasDerivAt` → `kuramotoSol` (solution operator) · Grönwall x-bounds + t-Lipschitz →
  `joint_cont` · `kuramotoFlow : Flow ℝ E` (group law via determinism) · `kuramotoFlow_velocity` ·
  **`kuramoto_converges_to_PLMs` — the ascent law UNCONDITIONAL (no hypotheses), `#print axioms` verified.**
- **NEW — Migration loop: LT-18 Gibbs Entropy Bridge** (`GibbsEntropy.lean`, Rung 0, finite-ensemble
  classical core): `gibbsMean_hasDerivAt` (fluctuation identity `d⟨u⟩/dβ=Var`, exponential-family
  first→second-moment) · `gibbsVar_nonneg` (Cauchy–Schwarz) · `gibbsMean_monotone` (order ↑ with β, Thm 4.2)
  · `gibbsEntropy_hasDerivAt` (`dS_G/dβ=−β·Var`, Thm 4.1) · `gibbsEntropy_antitoneOn` (entropy ↓, Thm 4.1).
  Carried-not-migrated: continuum T^N measure + §6 heat-capacity + §7 KL extension.
- **NEW — Migration loop: LT-15 Mode Extraction, fingerprint kernel** (`ModeMap.lean`, Rung 0):
  `plmFingerprint` (Def 2.3(c)) · `expI_dist_le` (chord bound) · `plmFingerprint_lipschitz` (Thm 3.3,
  `≤ 2k·sup|ΔΦ|`) · `plmFingerprint_phase_shift` (Cor 8.2 gauge) · `plmFingerprint_perm` (Cor 8.3).
  Carried: **Thm 3.2 frequency-Lipschitz = the WEYL GAP (mathlib lacks Weyl perturbation +
  Courant–Fischer; upstreamable)**; Prop 3.1/Thm 4.1/5.2/8.1 ride the M_m slow manifold (LT-14 frontier).
- **NEW — Migration loop: LT-57 Entropy-Spectrum dictionary** (`EntropySpectrum.lean`, Rung 0, namespace
  Foundation.Bessel): `I1_pos` (π−θ reflection) · `massGap_eq_neg_log_R0` (**Thm 3.1 central identity
  m=−log C**) · `R0_eq_exp_neg_massGap` (Cor 3.2) · `susceptibility_eq` (Thm 3.5, rides hasDerivAt_R0) ·
  `zpe_hasDerivAt` + `zpe_eq_integral` (**Thm 3.3 ZPE=∫₀^β(1−C)**, full FTC form; `continuous_I1`/
  `continuous_R0` public, reusable). Carried: Iₙ recursion (Thm 4.1, needs general Bessel family),
  full bijection (Thm 3.6/4.2, needs LT-18 continuum f(C)), Third-Law limits (Thm 5.1).
- **Certs (standalone numpy+scipy, no engine dep — ALL 6 wired into ci/check.sh Gate 4 (+ lt03_decalibration: 39 rows, τ* collapses exact, R_cross vs onset 2.8%, criterion-A vacuity ∀N≤4096)):**
  `R₀(2/π)=0.30320246` · CLR repulsion · α read-out
  `1/α_BKT=137.032` (honest: imported 2/π + selected z=4) · **NEW `noise_band` (LT-03):** analytic
  D_low/D_high skeleton reproduces (24 rows OK); 4 findings F1–F4 (doc numbers that DON'T reproduce,
  true values encoded — e.g. R_crit=10.24 not 8.74 given true C8 max eig; kNN-ring λ₁ was the plain-cycle
  value); 5 calibrations labeled CALIBRATED (R_crit=2.5 headline) — "no free parameters" refuted ·
  **NEW `bessel_ratios` (LT-186/60/61):** 4/π ratio EXACT; K_cross=8/π² = EMPIRICAL identification (0.57%);
  **R₀(K_cross)=3/8 NOT exact (0.073%)**; roots r_c=1.5277, K*=0.9698, K_t=2.2807 confirmed to 10 digits;
  3 doc errors encoded (D1 "2×K_BKT" wrong, D2 "1/63" wrong, D3 r_c formula symbol-slip); ⚠ TWO distinct
  "R₀" functions in the corpus (von Mises I₁/I₀ vs SO(3) a₁/a₀) — cert keeps both explicit.
- **Indices (consult BEFORE grepping the parent corpus):** `docs/MIGRATION_STRATEGY.md` (189 LTs by import
  mode + the next-10 Lean queue) · `docs/LT_MAP.md` (inventory, **status column refreshed 2026-06-24:
  14 migrated ✓/◐**) · `docs/OPEN_DERIVATIONS.md` (gap ledger, kind-A formalization vs kind-B physics)
  · `docs/MIGRATION_PLAN.md` · `docs/LT_1_20_REVIEW.md`.

## Next actions (ranked)

0. **P0 — EP FINALIZATION near-closed.** ✓ (a) **VERDICT ADJUDICATED** (`docs/EP_VEHICLE_VERDICT_2026-07-04.md`):
   frozen rule fired **BRANCH 4 (EP UNDERPERFORMS)**, stable across leave-one-out. Held-out EP 0.637 <
   BPTT 0.720 ≫ zo 0.205; triage cleared both suspects (N* held — recert raised depth to 1097/2728/1798,
   trunc <0.001 ≪ 0.05; β=0.003 clean) ⇒ **EP-on-recurrent-vehicle REFUTED at this scale** (pre-registered
   NEGATIVE, recorded not softened). The equilibrium THEOREM is CONFIRMED (cos(ĝ_EP,implicit)=1.0, all
   seeds); the deficit is CARRY-LOCALIZED (ablation 0.083→0.028 — BPTT's edge = backprop-through-time on
   the recurrent carry, the temporal credit OUTSIDE equilibrium EP). Next prereg (a): isolate the
   recurrence (single-block vehicle, predict EP≈BPTT); **engine port now GATED on the carry question.**
   ▶ REMAINING: (b) **T3 note** — full Fisher sweep re-running (interior + hot rows) → finalize
   `docs/T3_FISHER_DISAMBIGUATION_2026-07-04.md` (§0-1 derivation drafted; add §2 tables + §3 verdict; cold
   rows already confirm I∝1/T, no informative-hot peak). (c) **Coherence-gate wiring** as a prereg
   amendment for the NEXT vehicle run (insert `coherence_gate.py` after free-settle / before nudged-settles,
   skip-and-count on FAIL, anchor term passed in). Remaining EP theory (all NAMED, non-blocking): E1
   trajectory half (wire-don't-prove) · SA-convergence full proof · speed-limit ORD (needs Ṡ_sys estimator).

0b. **FRONTIER TESTED — the temporal-credit BRIDGE THEOREM is REFUTED-with-redirect** (`docs/TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md`
   verdict box + `docs/BRIDGE_TEST_2026-07-04.md`, derive→synth→test→referee, referee-reproduced). The cross-block gradient IS a
   path-ordered holonomy G_cross=Σ g_bᵀΦ_b…Φ_{a+1}B_a (Φ=𝒯exp(−∫H_FF)) — STANDARD — but that holonomy IS the ADJOINT = BACKPROP
   (cos(reverse-costate,forward-transpose)=1.0 to 4e-16); the connection is GL(F,ℝ) tangent-space J=−H_FF, NOT the SU(2)/SO(3)
   frame holonomy the proposal named (same word, different object → the α gating answer is moot). No-backprop conjecture REFUTED
   (single-contrast R=0, E1-null; only range-1 ABELIAN is local, no non-abelian win; range≥2 needs O(N*) sweep). **REDIRECT: the
   smooth cross-block gradient is exponentially negligible (‖Φ‖≈1e-5); the real carry memory is a DISCRETE BASIN FLIP (π₀-like
   attractor-selection, NOT smooth π₁ holonomy) — temporal credit here is discrete/combinatorial, not smooth-gradient.** OPEN
   (named): T>0 nonequilibrium correction untested; frame-sector SU(2) as a separate object unexamined.

0c. **THE HARMONIC-SECTOR REFRAMING — TESTED, first result NULL-by-CHAOS (2026-07-04).** After the bridge redirect, the
   temporal-credit frontier was reframed (`docs/HARMONIC_SECTOR_FRONTIER_2026-07-04.md`, ledger next-move #8): we formalized
   the GRADIENT/equilibrium sector (settles to bowls; memory = discrete basin cliff); LIFE is the HARMONIC/oscillatory sector
   (ω = the harmonic 1-form we clamped away; on a limit cycle the phase is a Floquet-1 marginal mode = durable AND continuous
   = the tension dissolved). THREE pre-registered tests, all pointing one way: (i) T>0 basin credit (`BASIN_CREDIT_T`) = NULL
   (no Goldilocks barrier; tension SURVIVED its own falsifier — ΔH=0.026 below the shallow-rescue threshold, still null);
   (ii) SU(2)/skyrmion = family resemblance (energetic, not barrier-free-topological); (iii) **ω-restored vehicle
   (`OMEGA_VEHICLE_TEST`) = NULL-by-CHAOS** — on the dense random-sign (spin-glass) W, depinning goes PINNED→CHAOS skipping
   the clean racetrack (M_a 1e-6 bowl → 4e7 chaos); same-word guard HELD (no Floquet-1 survives; the two prongs mutually
   exclusive across 63 cells); chaos forgets FASTER than the bowl. The reframing's MATH is confirmed (ω=harmonic form; cycle
   space β₁=253 = in-principle memory); the PHYSICS on generic coupling chaoses. **OPEN HYPOTHESIS (labeled, NOT a rescue):**
   does the ω≠0 sector form clean limit cycles at CRITICALITY / on structured learned-K coupling (edge of chaos = the
   program's central claim)? — a NEW prereg. Honest status: harmonic memory does NOT form on generic coupling; the critical
   regime is untested.

0d. **THE EDGE LAW + THE EDGE-MEMORY VERDICT (2026-07-04/05).** (i) **Pinning STATICS kernel-certified** (77 nodes,
   `BandEdge.lean` + `EDGE_LAW_PINNING`): the legality band's hot edge IS the BKT line (R₀(K/D)=τ* ⟺ β=2/π, kernel);
   repel (+0.1192≠0) excludes the KKT interior branch ⇒ pinning = BOUNDARY optimum, μ=+0.1192η>0 = constrained ascent.
   Explains: interior self-tuning false · A9′ bang-bang · α read at the edge. Dynamics half (T-PD) open; 2/π stays THE
   import. (ii) **Edge-memory verdict (prereg-gated e7850dd, referee bit-exact): NULL AS FROZEN — but the sole failed
   tooth (decade-stability, 18/18) is ESTIMATOR-BIAS-DOMINATED** (referee debias: a TRUE power law fails it at these
   exponents; debiased data certifies POWER at QLRO exponents, controls untouched). "Tension is a LAW" NOT banked
   (referee mandate). The ordered side IS a 6-β contiguous marginal window (τ_e 15.8→1014.8, ΔAIC to +12,344, α ~
   spin-wave scale; generic control 33/33 nothing). **Column A = UNRESOLVED-PENDING-V2** (v2 prereg mandatory: unbiased
   ÷(N−t) ACF, log-lag drift split, hardened equilibration, named marginal-uncertified token — predicted to certify).
   (iii) **Column B (banked pre-rows at a4dfd2c): CONFIRMED EXACTLY — the window EXCLUDES 2/π** (2/π = disordered bulk
   r=0.025; onset brackets 0.80–1.12 = the lattice's OWN bare BKT). 2/π's honest provenance = the NELSON–KOSTERLITZ
   UNIVERSAL JUMP (renormalized stiffness at T_c⁻, geometry-INDEPENDENT), not a bare coupling. **⇒ THE LIVE QUESTION
   under BOTH τ* and α: the RG BRIDGE — is the program's β=K/D an effective/renormalized coupling whose value 2/π marks
   the transition by the universal jump?** If argued: the whole arc STRENGTHENS (universal anchor). If not: edge
   placement rests on LT-03. Docs: `EDGE_ADJUDICATION_SPLIT_2026-07-05.md` (the scored split), `EDGE_MEMORY_TEST_2026-07-05.md`.
   Next: v2 edge-memory prereg+run (mandated) · THE RG BRIDGE question · z=4 keystone · CI-on-remote.
   **UPDATE (2026-07-05, α ROLE-AUDIT — `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`):** 2/π enters α in the CORRECT
   (marginality/universal-jump) role at paper.tex:753-765, applied to CLR-frozen DYNAMICAL couplings; NOT a
   role-error. The implicit step = [H-STIFF] "frozen-PLM local K = vortex stiffness" = link L1, now LOCATED
   (to be added as a named hypothesis at paper.tex:753/763 + registry). v1 Column-B is CONSISTENT with α
   (frozen-J lattice ≠ dynamical-coupling substrate — v1 measured exactly that difference). **DISCOVERY:
   paper.tex:763 IS the Edge Law** — the α paper derived the constrained-ascent pinning informally months ago
   (CLR drives up · topological ceiling · equilibrium ON the boundary); this week's EDGE_LAW_PINNING + KKT +
   BandEdge formalized the SAME theorem from the learning side. The unification = ONE theorem written twice;
   remaining opens = L1 (stiffness identification) + L2 (dynamics/T-PD). ⚠ AGENT FLEET AT MONTHLY SPEND CAP
   (2026-07-05): v2 build + further waves deferred — audit done in-loop; resume fleet when budget resets or
   on a cheaper model at user's call.
   **V2 VERDICT IN (2026-07-05, opus fleet + in-loop run — `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`):**
   **COLUMN A: MEMORY CONFIRMED** (frozen token; fresh seeds; bidirectionally-calibrated instrument): β=1.12/1.30/1.60
   POWER-MARGINAL 3/3 — certified contiguous plateau; **THE DURABLE-VS-DIFFERENTIABLE TENSION IS NOT A LAW** — the QLRO
   critical phase carries certified scale-free memory (the third kind: durable+smooth+long). v1's NULL = instrument
   artifact, demonstrated end-to-end. **COLUMN B: JUMP-ELSEWHERE as frozen** — but the helicity leg is under-equilibrated
   (negative Υ̃ cell, 2× scatter; pair-crossings in noise at g≈0.24) while the per-L universal-line crossings
   β*(L)=1.080/1.098/1.117/1.209 march onto the lattice's own β_c≈1.12 with β·Υ̃(1.12)≈2/π — the Nelson–Kosterlitz
   picture SUGGESTED at the true edge, awaiting a clean v3 helicity leg (hardened equilibration, ≥3 seeds). [H-STIFF]
   propagated (paper.tex:773 + LT-187/LT-214, parent 3db25eb2); L1 scoped (~1% cold, `L1_STIFFNESS_SCOPING`). NEXT:
   v3 helicity (the single remaining measurement for Column B) · L1/L2 theorem work · z=4 keystone · CI-on-remote.

✓ **ASCENT-LAW ARC CLOSED (2026-06-24).** Stage 6 done: the global `Flow` is constructed
(`KuramotoFlowGlobal.lean` — global existence via manifold integral curves + uniform Picard-Lindelöf,
group law via determinism, joint continuity via Grönwall) and `kuramoto_converges_to_PLMs` is now
UNCONDITIONAL and kernel-certified (`#print axioms` = the blessed three). The genuine ascent law holds
end-to-end on the real Kuramoto system with no assumed dynamics. **Reusable spinoff:** the
"bounded+globally-Lipschitz autonomous field ⇒ global `Flow`" construction is upstreamable to mathlib.

✓ **LOWER-WORK WAVE CLOSED (2026-06-24, ultracode).** LT-03 → `certs/noise_band` (4 findings F1–F4,
5 calibrations labeled) · LT-186/60/61 → `certs/bessel_ratios` (3 doc errors D1–D3; 3/8 NOT exact) ·
general-Iₙ (`BesselFamily.lean`, LT-57 Thm 4.1 PROMOTED) · registry honesty pass EXECUTED (14 HONEST-STATUS
notes; LT-06 label downgraded; 0.2975 sweep = NULL, never leaked into the registry; NOTE: LT-80/89 were
EMPIRICALLY_SUPPORTED not HYPOTHESIS — old item 4 misremembered) · **z=4 keystone PRE-REGISTRATION
drafted: `docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`** (blocker diagnosed structurally: bipartite ⇒
−1∈spec(P) ⇒ B_fb≡0 on the entire Dirac-constrained set; + C_per_site double-normalization defect found;
frozen protocol, both-way falsifiers, adversarial freeze-gate, mandatory pre-flight degeneracy audit).

1. **P0 — THE KEYSTONE RUN: z=4 crystallization, local form.** The pre-registration draft is ready
   (`docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`). Next: (i) independent adversarial FREEZE-GATE review
   (§4.6 step 1 — an agent with no involvement in the draft), (ii) lock competitor coordinates from cited
   sources, (iii) run the §4.7 pre-flight degeneracy audit, (iv) execute the frozen protocol once. Either
   outcome is decisive (§4.5 falsifiers both ways). ⚠ disclosure: the blocked run leaked a raw-I_φ living-
   regime ordering (diamond first — REVERSED from LT-82's MC ordering); blindness preserved via the
   pre-leak 2026-06-20 lock.
2. **P0 — CI-on-remote.** Gates work locally; register a `foundation/` remote (public/private + GitHub
   org = user's call), drop `ci/foundation-ci.yml` into `.github/workflows/`, confirm green + red-on-negative
   on a PR. Last step to make the discipline machine-enforced, not self-reported.
3. **P1 — Migrate up the rungs (the core loop).** DONE 2026-07-03: R₀ strict monotonicity (`R0Monotone.lean`) ·
   Hellmann–Feynman (`HellmannFeynman.lean`) — both PROVEN. Next deps-ready picks: `kkt_stationarity_1d` +
   Gibbs instantiation (UNIFIED G1's remaining item) · LT-13 · LT-71 · LT-12 · LT-04 · LT-07 · LT-16 (numeric
   cert). **Upstream queue: Weyl/Courant–Fischer · LaSalle · Flow-from-vector-field · inequality-KKT (absent from mathlib, verified 2026-07-04; LagrangeMultipliers.lean carries the open TODO).**
3b. **Learning-thermodynamics follow-ups.** ✓ DONE 2026-07-03: T5 derivation + rescue (PRECISION DIES —
   amplitude decorative on exp96 family; 3 escape routes need NEW preregs) · spine A_φ erratum fixed · 3
   amplitude laws adjudicated (one licensed law, two coordinate systems; Axiom 6 retired). REMAINING:
   constrained-functional program (P1/P2 discriminating experiments, `kkt_stationarity_1d` node, μ-boundedness
   H4) · EP path: β-annealing in the toy → engine nudged-phase design (8-item gap list, EP doc §4) · σ̇
   entropy-production estimator (T4's instrument) · α_inter=0.08 A/B (decalibration window test).
4. **α follow-ons (rides R₀):** full `1/α_BKT=137.032` in Lean (the `(4/π)^{1/√e+α/2π}` rpow/log/exp
   interval step) · tighten R₀ to 1e-7 with `pi_gt_d20` if wanted. (LT-186 ratios + Bessel roots now
   cert-verified — see bessel_ratios; Lean-interval versions are the promote path.)
5. **P1 — Extend the gate to numeric/empirical nodes** (re-run certs keyed to `NodeMeta.cert`/`.script`) ·
   **`kbulk_fss.rs` + FSS run** (`docs/EXP_KBULK_FSS_SPEC.md`; closes the empirical half of K_bulk→16/π²).
6. **Open Rung 3** (SO(3)/strong, green-field) when ready. (Note the TWO-R₀ naming hazard from
   bessel_ratios: the SO(3) frame sector's R₀ = a₁/a₀ ≠ von Mises I₁/I₀.)

## Open frontiers (the two keystones — the mission's PRIMARY targets)

- **Graph crystallization / z=4 emergence.** Structural floor (z≥d+1 + saturation + codim-2 + simplex) is
  PROVEN in Lean; the open piece is the DYNAMICAL SELECTION. The B_fb blocker is now structurally DIAGNOSED
  (bipartite ⇒ −1∈spec(P), an in-principle degeneracy on the whole Dirac-constrained set) and the repaired
  protocol is PRE-REGISTERED: `docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` (supersedes-extends
  `EXP_Z4_EMERGENCE_SPEC.md`, retains its pre-leak lock) — see Next action #1. Global form (CLR on amorphous
  graph → z→4?) roadmapped in §6 of the prereg (engine lacks edge-birth machinery — named gap).
- **Criticality pinning.** Why K_BKT=2/π? Bulk CLR provably repels; single-λ self-tuning REFUTED. Open:
  derive the vortex free-energy cost from the Kosterlitz RG with 2/π a one-λ functional minimum — or confirm
  2/π irreducibly imported (spine §3,§8,§9).

## Recent decisions (durable)

- **EP VEHICLE = recurrent Kuramoto, NOT a position lattice (2026-07-04, LM-adopted, ledger App. B).**
  Symmetric coupling over token POSITIONS would rebuild the exp96 leak (t absorbs t+1). The vehicle is a
  recurrent net: symmetric internal K (EP-valid), tokens streaming causally as CLAMPED DRIVE (future tokens
  can't leak — not yet arrived), prediction read from internal state. Baselines re-cache on THIS vehicle
  (cached AdamW 44%/88% live on the causal position-lattice — wrong comparator; fair oracle = BPTT-through-
  settling). Two Gap-4 findings are HARD CONSTRAINTS: symmetric ±β nudging mandatory; settling depth = a
  certified ACCURACY knob (bias bound N*(μ,τ,β)), not a speed knob.
- **PHASE-RESOLVED NESTING (2026-07-04, ledger App. B answered): criticality ⊥ EP-viability.** Criticality
  is a K-side claim (Fisher-max), EP-viability a D-side claim (β=K/D); the A9′ cycle time-multiplexes D at
  fixed K, so "learn best at criticality" and "EP dies hot" are about different axes and never collide. EP
  measurement GATES ON THE A9′ PHASE FLAG (cold phases only; D_noise=1.5 forbidden).
- **E1 = WIRE, DON'T PROVE (2026-07-04, ledger App. C).** The state-half certificate (coherence ⇒ PD
  Hessian, O(E) check) REPLACES the probably-false universal "dynamics always reaches a coherent minimum":
  check τ*-coherence before each EP measurement, skip on FAIL. Conditional-and-certified beats universal-
  and-unprovable. Universal trajectory theorem stays a nice open problem, not a blocker.
- **EP GAP-1 RESOLVED BY DECISION (2026-07-03, user-adopted): EP is L1's continual-learning rule —
  option (b).** L1 = the symmetric, always-on substrate where EP is valid; **L0 = small,
  conventionally-trained-once, FROZEN** (its causal/directed coupling has no symmetric potential —
  EP-as-stated never applies there, and never needs to). De-risks the whole backprop-free program:
  directed-EP is not needed. Named precondition: engine-L1 K-symmetry across ALL writers (audit
  attached to `docs/EP_GAP_LEDGER_2026-07-03.md` — the inheritance doc for the whole EP line; any
  future session on learning starts THERE). EXP-NATIVE-TEACHER = EP-on-L1, L0 frozen.
- **Canon "Theorem 7.1 (coherence ascent)" is CIRCULAR (2026-06-23, source-verified).** Its proof
  (`papers/.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:740`) reads "Item (1) is exactly
  assumption (A10.2)"; A10.2 ASSUMES `dC/dt≥δ₊`. LaSalle is NOT used; the genuine Lyapunov content is the
  auxiliary Thm 7.2. Sharpens the standing LT-01 drift flag. **The Foundation's ascent-law arc
  (Ascent/LaSalle) is the honest, kernel-certified replacement** — gradient-flow descent + LaSalle ⇒
  ω-limit = critical points, nothing assumed about the flow beyond it being a `Flow`.
- **Mission = rigorous RE-DERIVATION that CLOSES gaps (2026-06-20, user).** Honest labeling is the method,
  not a ceiling. The two keystones are PRIMARY targets. Keystone work runs as PRE-REGISTRATION (observable
  + verdict fixed blind, adversarial verification substituting for human blind-approval). Memory
  `feedback_foundation_is_rigorous_rederivation_2026_06_20`.
- **Foundation = intended PUBLIC repository (2026-06-20, user).** Parent corpus stays private. Papers
  migrate in rung-native, gated-on-proof, mined-not-imported; Foundation = source of truth. Lean-first;
  papers deferred until rungs ripen. ARCHITECTURE §5.
- **Mathlib-only Lean spine** (no PhysLean hard dep). Certs run outside Lean. **Rust is a research
  instrument, never a verification dependency.** **Prove, don't axiomatize** (the Bessel/Wallis chain is
  axiom-free, built from native defs). **gen_views runs interpreted** (`lake env lean --run`).
- **Adversarial re-audit (wf_59f95e64, 2026-06-22) = SOUND AND HONEST.** Every load-bearing number
  reproduced; only real overclaim is the inherited-and-disclaimed parent LT-82 label.

## Process note (carried for the next agent)

**STANDING FAILURE MODE — "SAME VALUE, WRONG OBJECT" (4 instances: keystone F-form · holonomy-as-
adjoint · U(1)-vs-SU(2) winding · 2/π bare-vs-renormalized-jump). Before importing ANY number or
word into a derivation, ask WHICH OBJECT it is (bare/renormalized · form/instance · static/dynamic ·
counter/recorder). Every catch so far produced a deeper result than the naive claim — the habit
pays. See EDGE_ADJUDICATION_SPLIT_2026-07-05 §Adjudication.**


The founding session fabricated file citations 3+ times — substance roughly right, which is exactly why it
was dangerous; only `ls`/`test -f`/loading-the-file caught it. **Rule: verify a file exists before citing
it; read a source before attributing to it.** Lived again 2026-06-23: `Flow.isInvariant_omegaLimit`'s
"performance explosion" was a TYPE ERROR (a bare function fed where a `Flow` structure was expected) —
bisection, not assumption, found it. Check, don't guess.
