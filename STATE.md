# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history into the dated docs, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-07-05
- **Updated by:** Claude (Fable 5)

## ★ LATEST (2026-07-04/05) — the free-energy/EP arc + the Edge Law + the edge-memory v2 verdict

The whole arc, terse; **detail lives in the dated docs cited** (each verified on disk). Lean at **81 nodes,
gate green**, blessed-three on every headline. Path: EP finalization → verdicts → harmonic/nulls → Edge Law
→ split verdicts → v2 CONFIRMED.

- **EP THEOREM LAYER (62→71→74→81 nodes; commits 6593a28 a025c39 6e72985 f0ba6be 0a79a02, registry 580e7e2d).**
  `FiniteTempEP.lean` (Gap 2: `∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged` = "gradient descent via entropy/free
  energy", KERNEL) · `KKT.lean` (Gap 1: λ IS the legality multiplier; inequality-KKT ABSENT from mathlib →
  4th upstream item) · `ChannelCapacity.lean` (info face `C=−log I₀+βR₀`, `dC/dβ=βχ>0` refutes LT-78 Cor 9.2) ·
  `GroundedLaplacian.lean` (E1 STATE-half: clamped Kuramoto Hessian PD under coherent weights, τ*-coherence =
  O(E) PD cert; trajectory half OPEN; 71→74, commit 9f5ec18). Ledger `docs/EP_GAP_LEDGER_2026-07-03.md` (Gap 1
  DECIDED=(b) EP=L1-continual/L0-frozen · Gap 2 ✔ · Gap 3=E1 · Gap 4 ✔). `SHANNON_INFORMATION_SURVEY` (3 corpus
  errors → registry: LT-64 7/7-drift+asymptote, LT-78 Cor 9.2 FALSE) · `SIGMA_DOT_INSTRUMENT` (5/5 PASS, Itô fixed).
- **EP FINALIZATION.** `docs/BAND_INTERSECTION_2026-07-04.md` (84a2d76) = PHASE-RESOLVED NESTING: engine D≡toy T,
  invariant β=K/D; criticality (K-side) ⊥ EP-viability (D-side); A9′ cycles D at fixed K; HARD RULE — D_noise=1.5
  never hosts an EP measurement. `docs/STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md` + `certs/langevin_estimator` (9/9,
  9cd8dd2): LSI→certified estimator; FINDING LT-18 §7.3 LSI constant FALSE globally (repaired local Bakry-Émery,
  parent 4th erratum). `docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md` (9cd8dd2): two-timescale descent PROVEN-PAPER +
  SA sketch + speed limit. `experiments/ep_vehicle/coherence_gate.py` (9cd8dd2): O(E) E1 cert as runtime module
  (sound, conservative). Engine fix parent 1b46c82b: `spectral.rs` TAU_PLM 0.3→0.30320246=R₀(K_BKT).
  `docs/T3_FISHER_DISAMBIGUATION_2026-07-04.md` + `experiments/ep_kuramoto/t3_fisher_sweep.py`: I(D)∝1/D both ends,
  MONOTONE over [0.013→0.48], no informative-hot peak (G1 PASS; G3 out of range).
- **EP-VEHICLE VERDICT** (`docs/EP_VEHICLE_PREREG_2026-07-04.md` + `experiments/ep_vehicle/`, prereg gate 4c68470;
  `docs/EP_VEHICLE_VERDICT_2026-07-04.md`): recurrent-Kuramoto vehicle (NOT a position lattice — avoids the exp96
  leak). **BRANCH 4 = EP UNDERPERFORMS**, pre-registered NEGATIVE: held-out 0.637 < BPTT-oracle 0.720 ≫ zo 0.205;
  N*+β triage cleared ⇒ EP-on-recurrent REFUTED at this scale. Equilibrium theorem CONFIRMED (cos(ĝ_EP,implicit)=1.0);
  deficit CARRY-LOCALIZED to backprop-through-time on the recurrent carry. Engine port GATED on the carry question.
- **HARMONIC / NULLS.** Bridge test (`docs/BRIDGE_TEST_2026-07-04.md` / `docs/TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md`):
  cross-block gradient IS the adjoint = BACKPROP (cos=1.0 to 4e-16); no-backprop conjecture REFUTED; real carry
  memory = DISCRETE basin flip (π₀), not smooth π₁ holonomy. Harmonic reframing (`docs/HARMONIC_SECTOR_FRONTIER_2026-07-04.md`):
  3 pre-registered tests all NULL — basin-credit-T NULL (no Goldilocks barrier), SU(2)=family-resemblance,
  ω-vehicle NULL-by-CHAOS on spin-glass W. Math confirmed (ω=harmonic form, β₁=253); physics chaoses on generic
  coupling. OPEN HYPOTHESIS: clean limit cycles at CRITICALITY / structured learned-K (edge of chaos) — new prereg.
- **THE EDGE LAW** (`docs/EDGE_LAW_PINNING_2026-07-04.md`, `BandEdge.lean`): statics kernel-certified —
  hot edge R₀(K/D)=τ* ⟺ β=2/π (KERNEL); repel +0.1192≠0 [CERT] excludes the KKT interior branch ⇒ pinning =
  BOUNDARY optimum, μ=+0.1192η>0 = constrained ascent. Explains: interior self-tuning false · A9′ bang-bang · α
  read AT the edge. **DERIVATION (conditional statics); dynamics half (T-PD) OPEN; 2/π stays THE import.**
  Role audit (`docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`): 2/π enters α in the CORRECT marginality role
  (`paper.tex:753-765`), applied to CLR-frozen DYNAMICAL couplings — NOT a role-error; **DISCOVERY: `paper.tex:763`
  IS the Edge Law** (α paper derived the same pinning informally months ago). Implicit step = [H-STIFF] = link L1,
  now LOCATED + scoped (`docs/L1_STIFFNESS_SCOPING_2026-07-05.md`: ~1% cold, O(1) hot/frozen-J).
- **SPLIT VERDICTS then v2 CONFIRMED** (edge-memory). Prereg-gated statics run e7850dd; adjudication split banked
  pre-rows a4dfd2c (`docs/EDGE_ADJUDICATION_SPLIT_2026-07-05.md`), rows in `docs/EDGE_MEMORY_TEST_2026-07-05.md`.
  v1: Column A NULL-as-frozen but tooth ESTIMATOR-BIAS-DOMINATED; Column B CONFIRMED — β=2/π is disordered BULK,
  window onset ~1.12 = the lattice's own bare BKT (2/π's honest provenance = Nelson–Kosterlitz UNIVERSAL JUMP =
  renormalized stiffness, geometry-independent). **v2 VERDICT IN (`docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md`;
  `experiments/ep_kuramoto/edge_memory_v2_results.json`; [H-STIFF] propagated paper.tex:773 + LT-187/LT-214,
  parent 3db25eb2):**
  - **COLUMN A = MEMORY CONFIRMED [EMPIRICAL]** (frozen token, fresh seeds {101,102,103}, bidirectionally-calibrated
    instrument): β=1.12/1.30/1.60 POWER-MARGINAL 3/3 = certified contiguous QLRO plateau. **THE DURABLE-VS-
    DIFFERENTIABLE TENSION IS NOT A LAW** — the critical/QLRO phase carries certified scale-free memory (the third
    kind: durable+smooth+long). v1's NULL = instrument artifact, demonstrated end-to-end.
  - **COLUMN B = JUMP-ELSEWHERE as frozen [SUGGESTED for the edge]** — bare-wall placement of 2/π un-vindicated
    (β=2/π bulk); helicity leg under-equilibrated at L≥64 (negative Υ̃ cell, 2× scatter). BUT per-L universal-line
    crossings β*(L)=1.080/1.098/1.117/1.209 march onto β_c≈1.12 with β·Υ̃(1.12)≈2/π ⇒ Nelson–Kosterlitz jump AT the
    true edge SUGGESTED-not-certified; **v3 clean helicity leg (hardened equilibration, ≥3 seeds) = the single
    remaining measurement for Column B.**
- **THE LOCK.** Full arc ledger (claim → tier → artifact → what changes it): `docs/CANON_LOCK_2026-07-05.md` —
  read that first.

---

## ⇄ SESSION PROTOCOL — read at start, run at end (every session)

**ON START:** read `AGENT.md` (load order), then this file top-to-bottom; pick from "Next actions"/frontiers/errata.
That is the whole onboarding — do not load the corpus.

**ON CLOSE (not optional):** (1) update this file IN PLACE (bump Last-updated; move done items out of "Next
actions"; re-rank). (2) verify before you write — every cited file exists (`ls`/Read), every number was run not
remembered. (3) re-gate + commit — `bash ci/check.sh` (build · gen_views axiom gate · generated-pure · certs all
pass); commit `generated/registry.yaml` if changed; message states verified-vs-claimed + Co-Authored-By.

*The axiom gate is MACHINE-ENFORCED (`ci/check.sh`); a sorry'd `proven` node or a cross-rung leak turns it red
(`ci/negative_test.sh`, `ci/rung_negative_test.sh`). ON-CLOSE discipline is self-reported until CI runs remote (Next #2).*

---

## Current focus

**Substrate (Rung 0–2) + R₀(2/π) value + the UNCONDITIONAL ascent law (`kuramoto_converges_to_PLMs`) + the
free-energy/EP theorem layer + the Edge-Law statics are IN — 81 nodes, gate green.** Edge-memory Column A CONFIRMED;
Column B awaits v3 helicity. The mission stands (rigorous re-derivation that CLOSES gaps, 2026-06-20): the two
keystones — **z=4 emergence** and **K_BKT pinning** — remain the PRIMARY frontier targets.

## Last verified state (receipts — gate green, 81 nodes, each `#print axioms` = the blessed three)

- **Anti-drift machine LIVE.** `Tools/GenViews.lean` scans the compiled env, `collectAxioms`-gates every `proven`
  node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx`) + rung-monotonicity gate; both negative tests PROVEN.
  `generated/registry.yaml` auto-generated (81 nodes). NOT yet on a remote (Next #2).
- **Substrate Rung 0–2 (kernel-clean):** primitives → capital (LT-01 algebra) → Bessel from scratch
  (`R₀`,`R₀′`,`d/dK log I₀=R₀`) → N-CLR-GRAD gradient-flow → Fiedler budget-neutrality → `K_BKT=2/π` IMPORTED →
  Dirac/Clifford (LT-89 chiral, LT-80 g=2) → z=4 ladder (Bravais z≥d+1 floor+saturation, codim-2 core, simplex).
- **R₀(2/π) value chain** (`R0Interval.lean`): Wallis `W 0..12` → Taylor enclosures →
  `R0_two_div_pi_bound ∈(0.3031,0.3033)` → `inv_R0_pow4_skeleton ∈(118.1,118.6)`.
- **Ascent law** (`Ascent.lean`+`LaSalle.lean`+`Kuramoto.lean`+`KuramotoFlow*.lean`): gradient-flow descent +
  LaSalle (convergence DERIVED from descent+BddBelow) + Kuramoto instantiation + global `Flow` constructed by hand
  → **`kuramoto_converges_to_PLMs` UNCONDITIONAL** (replaces circular canon Thm 7.1). Reusable spinoff:
  "bounded+globally-Lipschitz field ⇒ global Flow" (upstreamable).
- **Migration loop nodes:** LT-18 (`GibbsEntropy.lean`: `d⟨u⟩/dβ=Var`, `Var≥0`, `dS_G/dβ=−β·Var≤0`) · LT-15
  (`ModeMap.lean`: Thm 3.3 Lipschitz + gauge/relabel invariance; Thm 3.2 = named WEYL GAP, mathlib-absent) · LT-57
  (`EntropySpectrum.lean`: `m=−log C`, χ-identity, `ZPE=∫₀^β(1−C)`) · general-Iₙ (`BesselFamily.lean`, LT-57 Thm 4.1
  PROMOTED). **This week:** FiniteTempEP · KKT · ChannelCapacity · GroundedLaplacian · BandEdge (see LATEST).
- **Certs (numpy/scipy, no engine dep — all wired into ci/check.sh Gate 4):** `R₀(2/π)=0.30320246` · CLR repulsion
  (repel +0.119208, slope +0.142782, well 2.7242) · α read-out `1/α_BKT=137.032` (honest: imported 2/π + selected
  z=4) · `noise_band` (LT-03: 24 rows, F1–F4 doc-mismatches, 5 CALIBRATED labels — "no free parameters" refuted) ·
  `bessel_ratios` (4/π EXACT; K_cross=8/π² EMPIRICAL 0.57%; R₀(K_cross)=3/8 NOT exact 0.073%; D1–D3 doc errors;
  ⚠ TWO distinct "R₀": von Mises I₁/I₀ vs SO(3) a₁/a₀) · `lt03_decalibration` (39 rows) · `langevin_estimator` (9/9).
- **Indices (consult BEFORE grepping the parent corpus):** `docs/MIGRATION_STRATEGY.md` · `docs/LT_MAP.md`
  (**status column refreshed 2026-07-05: 15 migrated ✓/◐ + this-week nodes/verdicts table**) ·
  `docs/OPEN_DERIVATIONS.md` · `docs/MIGRATION_PLAN.md` · `docs/LT_1_20_REVIEW.md` · `docs/CANON_LOCK_2026-07-05.md`.

## Next actions (ranked)

1. **P0 — v3 CLEAN HELICITY LEG** = the single remaining measurement for edge-memory Column B (hardened
   equilibration, ≥3 seeds, memory budget now freeable since Column A settled). Confirms/refutes the universal
   jump AT the true edge (β*(L)→1.12, β·Υ̃(1.12)≈2/π). `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`.
2. **P0 — THE RG BRIDGE / L1 + L2** — prove [H-STIFF] (`L1_STIFFNESS_SCOPING_2026-07-05.md §4.4` = the cheap
   pre-registerable ρ=K_R/K_eff bench check, arms A/B/C) and L2 (dynamics half = T-PD convergence, UNIFIED G3).
   Bar for the α↔homeostat unification: helicity jumps at 2/π (v3, FSS-certified) AND L1+L2 Lean-green.
3. **P0 — EP carry question** — isolate the recurrence (single-block vehicle, predict EP≈BPTT); engine port GATED
   on it. Plus (b) coherence-gate wiring as a prereg amendment for the NEXT vehicle run.
4. **P0 — z=4 KEYSTONE RUN.** Prereg draft ready (`docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`): (i) adversarial
   freeze-gate review, (ii) lock competitor coords, (iii) §4.7 degeneracy audit, (iv) run once (falsifiers both ways).
   ⚠ pre-leak lock 2026-06-20 preserves blindness (raw-I_φ ordering leaked diamond-first, reversed from LT-82 MC).
5. **P0 — CI-on-remote.** Register a `foundation/` remote, drop `ci/foundation-ci.yml`, confirm green + red-on-negative.
6. **P1 — migrate up the rungs.** Deps-ready: LT-13 · LT-71 · LT-12 · LT-04 · LT-07 · LT-16. **Upstream queue:
   Weyl/Courant–Fischer · LaSalle · Flow-from-field · inequality-KKT (mathlib-absent, `LagrangeMultipliers.lean` TODO).**
7. **P1 — α follow-ons (ride R₀):** full `1/α_BKT=137.032` in Lean (the `(4/π)^{1/√e+α/2π}` interval step) ·
   tighten R₀ to 1e-7. **`kbulk_fss.rs` + FSS run** (`docs/EXP_KBULK_FSS_SPEC.md`; empirical half of K_bulk→16/π²).
8. **P2 — Open Rung 3** (SO(3)/strong) when ready (⚠ two-R₀ naming hazard: SO(3) R₀=a₁/a₀ ≠ von Mises I₁/I₀).

## Open frontiers (the two keystones — the mission's PRIMARY targets)

- **z=4 emergence.** Structural floor (z≥d+1 + saturation + codim-2 + simplex) PROVEN; open piece = DYNAMICAL
  SELECTION. B_fb blocker structurally diagnosed (bipartite ⇒ −1∈spec(P)); repaired protocol pre-registered
  (`docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md`, Next #4). Global form (CLR on amorphous graph → z→4?) needs
  engine edge-birth machinery (named gap).
- **K_BKT pinning.** STATICS now kernel-certified (Edge Law: boundary optimum μ>0). Open = the DYNAMICS half
  (T-PD convergence, L2) + whether 2/π is irreducibly imported vs a renormalized-jump anchor via the RG bridge (L1).
  Bulk CLR provably repels; single-λ self-tuning REFUTED (LT-214).

## Recent decisions (durable)

- **EP VEHICLE = recurrent Kuramoto, NOT a position lattice (2026-07-04, ledger App. B).** Position-symmetric K
  rebuilds the exp96 leak; tokens stream causally as CLAMPED drive. Fair oracle = BPTT-through-settling. Symmetric
  ±β nudging mandatory; settling depth = certified ACCURACY knob N*(μ,τ,β), not a speed knob.
- **PHASE-RESOLVED NESTING (2026-07-04): criticality ⊥ EP-viability.** K-side (Fisher-max) vs D-side (β=K/D);
  A9′ time-multiplexes D at fixed K. EP measurement GATES on the A9′ phase flag (cold only; D_noise=1.5 forbidden).
- **E1 = WIRE, DON'T PROVE (2026-07-04, ledger App. C).** State-half cert (coherence ⇒ PD Hessian, O(E)) replaces
  the probably-false universal "dynamics always reaches a coherent min": check τ*-coherence before each EP measurement.
- **EP GAP-1 (2026-07-03, user): EP is L1's continual rule — option (b).** L1 = symmetric always-on substrate (EP
  valid); L0 = small, trained-once, FROZEN (directed coupling, EP-as-stated never applies). Precondition: engine-L1
  K-symmetry across ALL writers (audit in `docs/EP_GAP_LEDGER_2026-07-03.md` — the EP-line inheritance doc).
- **Canon "Thm 7.1 (coherence ascent)" is CIRCULAR (2026-06-23).** Proof reads "Item (1) is exactly assumption
  (A10.2)"; A10.2 ASSUMES `dC/dt≥δ₊`. The Foundation ascent-law arc (Ascent/LaSalle) is the honest replacement.
- **Mission = rigorous RE-DERIVATION that CLOSES gaps (2026-06-20, user).** Honest labeling is the method, not a
  ceiling; the two keystones are PRIMARY. Keystone work runs as PRE-REGISTRATION (observable + verdict fixed blind,
  adversarial verification substituting for human blind-approval). Memory `feedback_foundation_is_rigorous_rederivation_2026_06_20`.
- **Foundation = intended PUBLIC repo (2026-06-20, user).** Parent corpus stays private. Papers migrate rung-native,
  gated-on-proof, mined-not-imported. Lean-first (mathlib-only, no PhysLean hard dep); certs run outside Lean; Rust
  is a research instrument, never a verification dependency. **Prove, don't axiomatize.**

## Process note (carried for the next agent)

**STANDING FAILURE MODE — "SAME VALUE, WRONG OBJECT" (4 instances: keystone F-form · holonomy-as-adjoint ·
U(1)-vs-SU(2) winding · 2/π bare-vs-renormalized-jump). Before importing ANY number or word into a derivation,
ask WHICH OBJECT it is (bare/renormalized · form/instance · static/dynamic · counter/recorder). Every catch so
far produced a deeper result than the naive claim. See `EDGE_ADJUDICATION_SPLIT_2026-07-05.md §Adjudication`.**

The founding session fabricated file citations 3+ times — substance roughly right, which is exactly why it was
dangerous; only `ls`/`test -f`/loading caught it. **Rule: verify a file exists before citing it; read a source
before attributing to it.** Lived again 2026-06-23 (`Flow.isInvariant_omegaLimit` "performance explosion" was a
TYPE ERROR — a bare function where a `Flow` structure was expected; bisection, not assumption, found it).
