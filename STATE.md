# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-06-24
- **Updated by:** Claude (Opus 4.8 → Fable 5) — **THE ASCENT-LAW ARC IS COMPLETE: the genuine "coherence dynamics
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
global `Flow` constructed, no assumed dynamics, kernel-certified), 58 nodes, gate green.** The migration
loop is running (LT-18 + LT-15 + LT-57 migrated); pick the next from "Next actions".
The mission stands (rigorous re-derivation that CLOSES gaps, 2026-06-20): the two keystones —
**z=4 emergence** and **K_BKT pinning** — remain the PRIMARY frontier targets.

## Last verified state (receipts — build + gen_views gate green, 58 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `Tools/GenViews.lean` scans the compiled env for `NodeMeta`, runs
  `collectAxioms`, GATES every `proven` node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx`) + a
  RUNG-MONOTONICITY gate (no node depends on a higher-rung node). Both negative tests PROVEN. `generated/
  registry.yaml` auto-generated (58 nodes). NOT yet on a remote (Next #1).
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
- **Certs (standalone numpy+scipy, no engine dep):** `R₀(2/π)=0.30320246` (≠0.2975) · bulk CLR REPELS from
  2/π (`dK̇/dK=+0.143>0`) · α read-out `1/α_BKT=137.032` (honest: imported 2/π + selected z=4).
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

1. **P0 — CI-on-remote.** Gates work locally; register a `foundation/` remote (public/private + GitHub
   org = user's call), drop `ci/foundation-ci.yml` into `.github/workflows/`, confirm green + red-on-negative
   on a PR. Last step to make the discipline machine-enforced, not self-reported.
2. **P1 — Migrate up the rungs (the core loop).** DONE this pass: LT-18 (Gibbs entropy) · LT-15
   (fingerprint kernel; Thm 3.2 = named Weyl gap) · LT-57 (entropy–spectrum dictionary; Iₙ recursion +
   bijection + Third-Law limits carried) · LT-02 core already in. Next deps-ready picks: **LT-03**
   (noise-band `D_low/D_high` — `numeric-cert`, calibration not parameter-free; gateway to the A9′
   noise→consolidate→anneal dynamics) · LT-13 · LT-71 · LT-12 · LT-04 · LT-07 · general-`Iₙ` Bessel
   extension (unlocks LT-57 Thm 4.1 recursion). The ~13 headline-constant certs are independent.
   **Upstream queue (formalization gaps found by the loop): Weyl/Courant–Fischer · LaSalle ·
   Flow-from-vector-field.**
3. **α follow-ons (rides R₀):** full `1/α_BKT=137.032` (needs the `(4/π)^{1/√e+α/2π}` rpow/log/exp step — a
   real interval task, not trivial) · LT-186 ratios (`K_cross=8/π²`, `R₀(K_cross)=3/8`) · Bessel roots
   `r_c=1.528`/`K*=0.97`. Tighten R₀ to 1e-7 with `pi_gt_d20` if wanted.
4. **Registry-drift / errata honesty pass (quick wins):** LT-80/89 HYPOTHESIS→proven (chiral grading IS
   proven in our Lean); "LT-81" collision; the 11 LT-1..20 drift flags (`LT_1_20_REVIEW.md`); the parent
   LT-82 "Diamond selection PROVED" overclaim (`research_registry/theorem_registry.yaml:1562-1564`, flagged
   by the adversarial audit, OUTSIDE the Foundation tree).
5. **P1 — Extend the gate to numeric/empirical nodes** (re-run certs keyed to `NodeMeta.cert`/`.script`) ·
   **`kbulk_fss.rs` + FSS run** (`docs/EXP_KBULK_FSS_SPEC.md`; closes the empirical half of K_bulk→16/π²).
7. **Open Rung 3** (SO(3)/strong, green-field) when ready.

## Open frontiers (the two keystones — the mission's PRIMARY targets)

- **Graph crystallization / z=4 emergence.** Structural floor (z≥d+1 + saturation + codim-2 + simplex) is
  PROVEN in Lean; the open piece is the DYNAMICAL SELECTION of z=exactly d+1 = the complexity free energy
  `F=E−T·S_complexity`. The native-capital variational route degenerated (`B_fb=1−μ₂≡0` on bipartite graphs;
  `certs/z4_capital/z4_capital_cert.py` reports EXPERIMENT BLOCKED). Pre-registered local form:
  `docs/EXP_Z4_EMERGENCE_SPEC.md`. Global form (CLR on amorphous graph → z→4?) is the harder, separate experiment.
- **Criticality pinning.** Why K_BKT=2/π? Bulk CLR provably repels; single-λ self-tuning REFUTED. Open:
  derive the vortex free-energy cost from the Kosterlitz RG with 2/π a one-λ functional minimum — or confirm
  2/π irreducibly imported (spine §3,§8,§9).

## Recent decisions (durable)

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
