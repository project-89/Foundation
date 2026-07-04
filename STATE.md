# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-07-04
- **Updated by:** Claude (Fable 5) — **LATEST (2026-07-04, E1 discharge): EP GAP 3 HALF-CLOSED — E1
  ("isolated nondegenerate clamped free minimum") is now a THEOREM under a checkable condition.
  New `GroundedLaplacian.lean` (71→74 nodes, gate green, all blessed-three): clamped Kuramoto Hessian
  = GROUNDED WEIGHTED LAPLACIAN (kernel identity `kuramotoLine_secondDeriv` — second directional
  derivative of the real certified energy, no matrix plumbing) · grounded form PD under coherent
  weights + grounded free components (`grounded_quadform_posDef`, connectivity = ReflTransGen
  reachability PROVED) · capstone `kuramoto_coherent_critical_strict` (slope 0 + 2nd-deriv > 0 along
  every admissible line at a coherent clamped critical point ⇒ Hessian PD ⇒ E1 holds THERE). τ* tie:
  τ*-coherent bond ⇒ cos ≥ R₀(K_BKT)=0.3032 > 0 ⇒ condition (a) with margin — E1 = the program's own
  PLM condition wearing a Hessian. Per-instance O(E) sign certificate; toy retrodicted both ways
  (clamped min-eigs 0.416–0.667 / unclamped zero mode = grounding failing). Doc
  `docs/E1_DISCHARGE_2026-07-04.md`; ledger Gap 3 updated. STILL OPEN (named): the TRAJECTORY half —
  reaching a coherent critical point (convergence-to-which-attractor); Morse packaging (PD ⇒ isolated
  strict min) carried paper-level. Registry regenerated (74 nodes) — NOT committed (parent's call).**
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
global `Flow` constructed, no assumed dynamics, kernel-certified), 74 nodes, gate green.** The migration
loop is running (LT-18 + LT-15 + LT-57 migrated); pick the next from "Next actions".
The mission stands (rigorous re-derivation that CLOSES gaps, 2026-06-20): the two keystones —
**z=4 emergence** and **K_BKT pinning** — remain the PRIMARY frontier targets.

## Last verified state (receipts — build + gen_views gate green, 74 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `Tools/GenViews.lean` scans the compiled env for `NodeMeta`, runs
  `collectAxioms`, GATES every `proven` node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx`) + a
  RUNG-MONOTONICITY gate (no node depends on a higher-rung node). Both negative tests PROVEN. `generated/
  registry.yaml` auto-generated (74 nodes). NOT yet on a remote (Next #1).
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

The founding session fabricated file citations 3+ times — substance roughly right, which is exactly why it
was dangerous; only `ls`/`test -f`/loading-the-file caught it. **Rule: verify a file exists before citing
it; read a source before attributing to it.** Lived again 2026-06-23: `Flow.isInvariant_omegaLimit`'s
"performance explosion" was a TYPE ERROR (a bare function fed where a `Flow` structure was expected) —
bisection, not assumption, found it. Check, don't guess.
