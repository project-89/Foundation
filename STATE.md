# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-06-23
- **Updated by:** Claude (Opus 4.8) — **Two complete kernel-certified arcs landed this session; registry
  22→29 nodes, `bash ci/check.sh` green.** (1) **R₀(2/π) flagship** (`Rung0_Substrate/R0Interval.lean`):
  Wallis theory → Taylor-remainder enclosures → `R0_two_div_pi_bound : R₀(2/π)∈(0.3031,0.3033)` (the 0.2975
  erratum is now a KERNEL theorem-violation) + `inv_R0_pow4_skeleton` (α `R₀⁻⁴` skeleton). Built WITHOUT
  integral_tsum (finite Taylor + `Real.exp_bound` + Wallis). (2) **The genuine ascent law** (`Ascent.lean`
  + `LaSalle.lean`): gradient-flow descent → LaSalle invariance-principle core (on mathlib ω-limit; LaSalle
  absent → upstreamable) → `lasalle_gradientFlow_omegaLimit_subset_critical` (gradient flow ⇒ ω-limit ⊆
  {∇H=0} = phase-locked modes) — built AFTER source-verifying the canon's "Theorem 7.1" is CIRCULAR. Self-
  contained via `ϕ : Flow ℝ β` (invariance derived, `ϕ 0=id` free).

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

**Spine + the two flagship arcs are in: substrate (Rung 0–2) + R₀(2/π) value + the genuine ascent law
(gradient flow ⇒ PLMs), 29 kernel-certified nodes, gate green.** The mission stands (rigorous
re-derivation that CLOSES gaps, 2026-06-20): the two keystones — **z=4 emergence** and **K_BKT pinning**
— remain the PRIMARY frontier targets. No single arc is mid-flight; pick the next from "Next actions".

## Last verified state (receipts — `bash ci/check.sh` green, 29 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `Tools/GenViews.lean` scans the compiled env for `NodeMeta`, runs
  `collectAxioms`, GATES every `proven` node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx`) + a
  RUNG-MONOTONICITY gate (no node depends on a higher-rung node). Both negative tests PROVEN. `generated/
  registry.yaml` auto-generated (29 nodes). NOT yet on a remote (Next #2).
- **Substrate Rung 0–2 (kernel-clean, no axiom):** primitives → capital (LT-01 algebra) → Bessel from
  scratch (`R₀`, `R₀′`, `d/dK log I₀=R₀`) → N-CLR-GRAD gradient-flow → Fiedler budget-neutrality →
  `K_BKT=2/π` IMPORTED → Dirac/Clifford (LT-89 chiral grading, LT-80 g=2 root) → z=4 ladder (Bravais
  `z≥d+1` floor + saturation, codim-2 point/line/surface core, simplex equiangularity). `Foundation/Rung{0,1,2}_*`.
- **NEW — R₀(2/π) value chain** (`Rung0_Substrate/R0Interval.lean`): Wallis `W 0..W 12` (`W(2j)=π·C(2j,j)/4ʲ`)
  → `I0_taylor_le`/`I1_taylor_le` (Lagrange-remainder enclosures via `Real.exp_bound`) →
  `R0_two_div_pi_bound : R₀(2/π)∈(0.3031,0.3033)` → `inv_R0_pow4_skeleton : 1/R₀⁴∈(118.1,118.6)`.
- **NEW — the genuine ascent law** (`Ascent.lean` + `LaSalle.lean`): `gradientFlow_hasDerivAt`/
  `gradientFlow_descent` (φ̇=−∇H ⇒ dH/dt=−‖∇H‖²≤0) · `tendsto_lyapunov_atInf` · `lasalle_const_on_omegaLimit`
  (V≡c on the ω-limit, T2 cluster-point argument) · `lasalle_gradientFlow_omegaLimit_subset_critical`
  (ϕ:Flow ⇒ ω-limit ⊆ {∇H=0}). Replaces the circular canon Thm 7.1.
- **Certs (standalone numpy+scipy, no engine dep):** `R₀(2/π)=0.30320246` (≠0.2975) · bulk CLR REPELS from
  2/π (`dK̇/dK=+0.143>0`) · α read-out `1/α_BKT=137.032` (honest: imported 2/π + selected z=4).
- **Indices (consult BEFORE grepping the parent corpus):** `docs/MIGRATION_STRATEGY.md` (189 LTs by import
  mode + the next-10 Lean queue) · `docs/LT_MAP.md` (inventory) · `docs/OPEN_DERIVATIONS.md` (gap ledger,
  kind-A formalization vs kind-B physics) · `docs/MIGRATION_PLAN.md` · `docs/LT_1_20_REVIEW.md`.
  **⚠ `LT_MAP.md` migration-status column NOT updated for the new R₀/ascent nodes — a roadmap follow-up.**

## Next actions (ranked)

1. **Finish the ascent-law arc — package the coherence gradient flow as a concrete `Flow ℝ β`** (the ODE
   flow construction via mathlib `Analysis/ODE/PicardLindelof` + uniqueness) and instantiate `H` = the
   Kuramoto energy (show its flow IS −∇H). Then `lasalle_gradientFlow_omegaLimit_subset_critical` fires on
   the ACTUAL coherence dynamics — the genuine "converges to PLMs" for the real system. (`I_φ↔−H` capital
   restatement is editorial.) This is the natural continuation of this session's work.
2. **P0 — CI-on-remote.** Gates work locally; register a `foundation/` remote (public/private + GitHub
   org = user's call), drop `ci/foundation-ci.yml` into `.github/workflows/`, confirm green + red-on-negative
   on a PR. Last step to make the discipline machine-enforced, not self-reported.
3. **P1 — Migrate up the rungs (the core loop).** Next-10 Lean queue (`MIGRATION_STRATEGY.md`), deps-ready:
   **LT-18** (Gibbs monotonicity `dE/dβ=−Var` — top pick) · **LT-02** (Lyapunov `dH/dt≤0`) · LT-03 · LT-13 ·
   LT-71 · LT-12 · LT-57 (rides Bessel) · LT-04 · LT-07. The ~13 headline-constant certs are independent.
4. **α follow-ons (rides R₀):** full `1/α_BKT=137.032` (needs the `(4/π)^{1/√e+α/2π}` rpow/log/exp step — a
   real interval task, not trivial) · LT-186 ratios (`K_cross=8/π²`, `R₀(K_cross)=3/8`) · Bessel roots
   `r_c=1.528`/`K*=0.97`. Tighten R₀ to 1e-7 with `pi_gt_d20` if wanted.
5. **Registry-drift / errata honesty pass (quick wins):** LT-80/89 HYPOTHESIS→proven (chiral grading IS
   proven in our Lean); "LT-81" collision; the 11 LT-1..20 drift flags (`LT_1_20_REVIEW.md`); the parent
   LT-82 "Diamond selection PROVED" overclaim (`research_registry/theorem_registry.yaml:1562-1564`, flagged
   by the adversarial audit, OUTSIDE the Foundation tree).
6. **P1 — Extend the gate to numeric/empirical nodes** (re-run certs keyed to `NodeMeta.cert`/`.script`) ·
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
