# EP GAP LEDGER — from machinery to the actual claim (2026-07-03)

*The banked gap list for the backprop-free learning program, stated by the Living Mind session
2026-07-03 and adopted here verbatim-in-substance. This is the inheritance document: any future
session working the EP/learning line starts HERE. Statuses are tied to the foundation tree and
updated as links close. Companions: `EP_KURAMOTO_2026-07-02.md` (zero-T theorem + toy),
`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md`, `LEARNING_THERMODYNAMICS_2026-07-02.md`.*

---

## THE CLAIM (what "fully proven" means — every link a theorem, in the substrate we deploy)

> Run the physics twice (free, then output-nudged) → difference a LOCAL quantity at each edge →
> that difference EQUALS ∇_K of the predictive loss → and the slow K-flow that follows it
> DESCENDS a free energy F = E − TS.

The 2026-07-02 overnight tracks proved the middle links for one special case (symmetric
coupling, zero temperature, fixed point assumed). What follows is the honest distance from
there to the claim.

---

## GAP 1 — symmetric vs. directed (THE FORK). **STATUS: RESOLVED BY DECISION 2026-07-03 — option (b).**

EP is valid only for gradient dynamics (symmetric K ⇒ force = −∇H). The language rig's L0
coupling is causal/directed (lower-triangular) ⇒ no symmetric potential ⇒ EP-as-stated does
NOT apply to L0. Two resolutions existed: (a) generalized/vector-field EP for directed dynamics
(Scellier's later work, Laborieux–Zenke — literature real, unverified here); (b) architectural.

**DECISION (b), adopted:** **EP is L1's continual-learning rule.** L1 — the symmetric,
always-on thinking substrate — is exactly where EP is valid. L0 is small, conventionally
trained once, and frozen. "Backprop-free continual learning" was always a claim about the
living substrate, not the transducer. This de-risks the entire program: directed-EP is never
needed. (It is also the architecture's own logic: L0 = transducer, L1 = mind.)

**Named precondition — AUDITED (Appendix A, 2026-07-03):** L1's K is **symmetric in practice
but violable** — all 7 deployed writers verified symmetric (file:line), but the invariant is
emergent (per-directed-edge storage; the reader would act on asymmetry), with four named break
paths — most subtly α_inter<1, which desymmetrizes the FORCE (`k_eff`) while stored K stays
symmetric. **Precondition DISCHARGED-WITH-OBLIGATION:** the deployed config is EP-eligible
today; the minimal guard (config gate + k_total AND k_eff reciprocity checks — Appendix A) must
ship with the first EP-on-L1 experiment.

**Consequence for experiments:** EXP-NATIVE-TEACHER tests EP on L1 (symmetric substrate) with
L0 frozen; no directed-EP arm.

## GAP 2 — the finite-temperature EP theorem (the "via entropy and free energy" statement). **STATUS: ✔ CLOSED 2026-07-03 — KERNEL-CERTIFIED (`FiniteTempEP.lean`, 3 nodes, blessed-three axioms).** Landed: `gibbsTilt_hasDerivAt` (nudge-response = −β·Cov, the engine), `gibbsLossGrad_hasDerivAt` (∂_K⟨L⟩ = β·Cov(L, ∂_K u) — LT-21's score identity with task cost, now a kernel node), `finiteTempEP` (∂_K⟨L⟩_free = −(∂_λ)|₀⟨∂_K u⟩_nudged — the capstone; contrast corollary as doc-note). Sign convention compiler-verified: nudge = loss-penalizing tilt u ↦ u − λL. Finite ensemble, EXACT (no limits needed — stated as derivative equality); continuum/Langevin stays carried.

Zero-T EP (envelope form, `EP_KURAMOTO` §2) and Hellmann–Feynman (`HellmannFeynman.lean`,
PROVEN) existed separately. The fusing theorem: at temperature T (A9″ noise, β = K/D per
LT-18), the settled state is Gibbs; clamping the output tilts the free energy by the loss; then

> **∂_K ⟨L⟩_free = (nudge-response) of ⟨∂_K H⟩ — the two-phase contrast of thermal averages IS
> the exact loss gradient**, with the single-ensemble covariance face
> ∂_K⟨L⟩ = β·Cov_free(L, ∂_K u) = LT-21's score identity with task cost.

Being kernel-certified now at finite ensemble (`FiniteTempEP.lean`: tilt-derivative = −β·Cov +
covariance symmetry + the capstone equality; ~3 nodes). The continuum/Langevin version stays
carried physics. **T5's bonus, inherited:** amplitude closed decorative ⇒ the EP update
simplifies from Δ[aᵢaⱼ cos Δθ] to **contrastive Hebbian on phase alignment, Δ[cos Δθ]** — the
CLR's own drive evaluated contrastively. T5 didn't just close a sector; it simplified the
learning rule.

## GAP 3 — fixed-point convergence (EP's silent precondition). **STATUS: HALF-CLOSED 2026-07-04 — the STATE half is a THEOREM under a checkable condition (`docs/E1_DISCHARGE_2026-07-04.md`); the TRAJECTORY half (reaching such a state) stays OPEN.**

**UPDATE 2026-07-04 (E1 discharge, kernel-certified):** E1 no longer needs to be carried as
an opaque hypothesis. At any clamped critical point whose effective weights
w_ij = K_ij·cos(θ*_i−θ*_j) are nonnegative on F-incident bonds (τ*-coherent bonds on
positive couplings pass with margin: cos ≥ R₀(K_BKT) = 0.3032) and whose free components
are all grounded through positive-weight edges, the clamped Hessian is the grounded
weighted Laplacian and is POSITIVE DEFINITE ⇒ isolated nondegenerate strict local minimum
⇒ E1 holds AT that point. Kernel: `GroundedLaplacian.lean` (`grounded_quadform_posDef`,
`kuramotoLine_secondDeriv`, capstone `kuramoto_coherent_critical_strict`; blessed-three,
71→74 nodes). Per-instance O(E) sign certificate + the toy's direct eigencheck (0.416–0.667)
are both live checks. Downstream statements should now carry "(E1: holds at any point
passing the coherence+grounding check — theorem)" instead of the bare hypothesis.
REMAINING (unchanged): convergence-to-WHICH-attractor — nothing proven selects a coherent
minimum over a saddle/incoherent critical point; saddle-avoidance stays generic-initial-
condition territory.

The transfer theorem needs the free phase to settle to a stable isolated minimum (modulo gauge)
— not a limit cycle, not a wandering orbit. What IS proven: gradient flow ⇒ ω-limit ⊆ {∇H=0}
(`kuramoto_converges_to_PLMs`, unconditional) — convergence to the CRITICAL SET, which includes
saddles and does not give isolated/nondegenerate. The gauge zero mode is handled by clamping
(EP doc §2, verified numerically in the toy). REMAINING: network-level
convergence-to-an-isolated-fixed-point, genuinely unproven. Treat like LaSalle was treated:
either discharge it (plausible route: pure damping + symmetric coupling + clamped boundary in
the critical regime ⇒ Morse-type nondegeneracy generically) or every downstream statement
carries "E1 (isolated nondegenerate free minimum)" as a NAMED hypothesis. Nothing gets labeled
unconditional until then.

## GAP 4 — the two quantitative bounds. **STATUS: ✔ DERIVED (paper-level, E1-conditional) + MEASURED (toy, referee-reproduced bit-exact) — 2026-07-04.** (`EP_BOUNDS_2026-07-03.md` + `ep_bounds.py`, 5/5 pre-set verdicts.)

- **Finite-settling bias — DERIVED-LOCAL + MEASURED:** |EP_N − EP_∞| ≤ C·e^{−μτN}; fitted decay
  rates match the clamped-Hessian prediction to 0.4–2.5% (R² ≥ 0.999997), including a
  second-order discovery (the SOFTER of the two ±β nudged Hessians sets the symmetric rate).
  **ON THIS INSTANCE (μ,τ,β-specific — do not blanket-generalize): N=3 is truncation-dominated
  (412× the β-bias floor, 22% gradient magnitude — though still 0.79× exact descent per unit
  norm, weak-not-dead) and certification needs N ≈ 240–480.** One-sided nudging with unconverged
  free phase is DESTROYED (cos 0.006) — **symmetric nudging is mandatory for truncated rigs.**
  The transferable objects are the FORMULAS N*(μ,τ,β), not the instance numbers. E1 carried.
- **Variance separation — CONFIRMED:** the 1/√P alignment law measured to 0.3% at P=175
  (0.06020 vs Γ-ratio 0.06040); descent-per-update at matched norm: EP/exact = 1.0000,
  zeroth-order/exact ≈ 0.06 (= the prediction); 300-update arms: exact −79.6%, EP −90.3%,
  zo-accept −7.1%. **EXP-NATIVE-TEACHER's arm ordering is now pre-registered with separation
  factor √(πP/2)** (16.6 at P=175; 125–396 at production P — labeled extrapolation-by-formula).

## POLISH (genuine, not blockers)

- **Two-timescale adiabatic theorem:** fast θ = inference, slow K descends the θ-averaged F̄,
  λ = temperature/timescale ratio. Ingredients: Hellmann–Feynman (∇_K F̄ — PROVEN), Fenichel
  (separation — LT-14 frontier), the constrained-functional T-PD statement (H1–H6, stated).
- **Stochastic-thermodynamic speed limit:** loss-descent rate ≤ entropy-production bound (makes
  the on-device energy budget calculable). Doorway: LT-18 §7 log-Sobolev (carried). Instrument
  gap CLOSED 2026-07-04: the σ̇ instrument is BUILT and validated (5/5 PASS —
  equilibrium-zero, first-law closure, quench, Jarzynski, corrected Itô control;
  `SIGMA_DOT_INSTRUMENT_2026-07-03.md`). The T4 THEOREM itself remains open; the instrument
  supplies its measurable side. Exploratory scoping: EP learning survives Langevin settling
  to T=0.1, dies by T=0.3; efficiency η=−ΔL/Q monotone decreasing in T.

## THE TWO NON-DERIVATION ITEMS (keep honest, always)

1. **The empirical keystone — FIRST DATA IN (2026-07-04): a pre-registered NEGATIVE, theorem
   confirmed, mechanism localized.** The EP-vehicle verdict (`EP_VEHICLE_VERDICT_2026-07-04.md`,
   frozen rule fired **branch 4 stable across leave-one-out**): on the recurrent vehicle at P=468 /
   this grammar / 25 epochs / T=0, **EP UNDERPERFORMS the BPTT oracle** (held-out 0.637 vs 0.720)
   while crushing zeroth-order (0.205). Triage cleared both suspects (N* held — recert raised depth
   to 1097/2728/1798, trunc < 0.001 ≪ 0.05; β=0.003 clean) ⇒ **EP-on-recurrent-vehicle REFUTED at
   this scale** (recorded, not softened). BUT: (i) the EQUILIBRIUM THEOREM IS CONFIRMED —
   cos(ĝ_EP_settled, ĝ_implicit) = 1.0 to 10 digits, all seeds; EP computes the exact equilibrium
   gradient. (ii) The deficit is CARRY-LOCALIZED — carry ablation shrinks the gap 0.083 → 0.028
   (BPTT's edge is exact backprop-through-time on the recurrent carry, the cross-block temporal
   credit OUTSIDE the equilibrium theorem — the QS/adiabatic frontier). **The tension:** Gap-1(b)
   forced the recurrent vehicle (to avoid the exp96 leak), but EP's equilibrium validity is exactly
   what the recurrence's temporal credit falls outside of. Next prereg (a): isolate the recurrence
   (single-block/carry-detached vehicle) — prediction EP ≈ BPTT there. **Engine port (step 3) is now
   GATED on the carry question — NOT a naive "EP matches backprop" bet.** The cached AdamW 44%/88%
   were retired as cross-architecture (Appendix B); the fair oracle is BPTT-on-this-vehicle. Theorems
   make this a TEST OF A THEORY; the theory now has its first honest datum.
2. **The standing carve-out:** all of this founds HOW the mind learns, not WHAT it means.
   Meaning enters through the data the loss is computed against. (December's four-way result
   stands inside the new theory.)

---

## Ordered next moves (as adopted)

1. ✔ Gap 1 → decision (b) taken (this doc); K-symmetry audit attached.
2. ▶ Gap 2 → `FiniteTempEP.lean` (in flight).
3. ✔ (state half, 2026-07-04) Gap 3 → nondegeneracy DISCHARGED as a theorem under the
   checkable coherence+grounding condition (`E1_DISCHARGE_2026-07-04.md`); the trajectory
   half (reaching a coherent critical point) is the residual named open.
4. Gap 4 → the two bounds (finite-N bias first — it certifies the existing rig).
5. ✔ (first datum, 2026-07-04) The empirical keystone → EP-vehicle verdict: BRANCH 4, EP
   underperforms BPTT on the recurrent CARRY; equilibrium theorem confirmed; deficit is
   cross-block TEMPORAL credit (`EP_VEHICLE_VERDICT_2026-07-04.md`).
6. ✔ **THE TEMPORAL-CREDIT FRONTIER — bridge theorem TESTED, REFUTED-with-redirect (2026-07-04).**
   `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md` (verdict box) + `BRIDGE_TEST_2026-07-04.md`
   (derive→synth→test→referee, referee-reproduced). RESULT: (a) the cross-block gradient IS a
   path-ordered holonomy G_cross = Σ g_bᵀ Φ_b…Φ_{a+1} B_a (Φ = 𝒯exp(−∫H_FF)) — STANDARD — but that
   holonomy IS the adjoint = BACKPROP (cos(reverse-costate, forward-transpose)=1.0); the geometric word
   adds zero computational content. (b) The connection is GL(F,ℝ) tangent-space (J=−H_FF), NOT the
   SU(2)/SO(3) frame holonomy — same word, different object; the α gating-question answer (U(1), no
   transfer) is moot because the relevant holonomy isn't the frame one at all. (c) The no-backprop
   conjecture is REFUTED: single-contrast endpoint R=0 (E1-null); the only local regime is range-1
   ABELIAN (scalar trace, no non-abelian win); range≥2 order-sensitivity is real (commutator≈0.2) but
   needs the O(N*) sweep = backprop. (d) THE REDIRECT: the smooth cross-block gradient is exponentially
   negligible (‖Φ‖≈1e-5); the real carry memory is a DISCRETE BASIN FLIP (within-basin smooth≈0,
   flip O(1) rad) — a π₀-like attractor-selection quantity, NOT a smooth π₁ holonomy. Temporal credit
   here is DISCRETE/combinatorial, not smooth-gradient. OPEN (named, non-load-bearing): T>0
   nonequilibrium correction untested; frame-sector SU(2) as a separate object unexamined.
7. Next prereg (from the verdict): isolate the recurrence (single-block/carry-detached vehicle,
   predict EP ≈ BPTT) — the clean control that confirms the deficit IS the carry.
8. ▶▶ **THE FRONTIER REFRAMING (2026-07-04): the HARMONIC / OSCILLATORY sector** (`HARMONIC_SECTOR_FRONTIER_2026-07-04.md`).
   The temporal-credit answer the recent negatives point at is NOT a better object in the gradient sector — it is a
   DIFFERENT SECTOR we clamped away (ω=0). We formalized relaxational gradient flow (settles to bowls; only durable
   memory = discrete basin cliff). The substrate is ω≠0 Kuramoto: PLMs are ROTATING LIMIT CYCLES, and the phase on a
   cycle is a Floquet-multiplier-1 MARGINAL mode — durable AND continuous (neither ripple nor cliff), dissolving the
   robustness-vs-differentiability tension. THE MISSING MATH = the HARMONIC sector of the flow (Helmholtz-Hodge:
   gradient=have; rotational+harmonic=missing); harmonic circulation is curl-free+div-free = durable+continuous+
   TOPOLOGICAL, protected by the flow-domain topology (needs holes/tori) NOT by energy walls. This re-answers the
   topology thread: the protected memory is the DYNAMIC harmonic WINDING (π₁), NOT the static skyrmion (π₃, energetic/
   order-blind — probe-confirmed). All three recent negatives = one cause (working the gradient sector of a system whose
   memory is harmonic): bridge (fixed-point, no harmonic sector) · skyrmion (static field needs walls; escape is dynamic
   circulation) · ΔEP correction (the non-equilibrium content leaking in). Entropy-export = the ENABLING condition
   (no persistent currents at equilibrium ⇒ oscillation requires driving). FIRST TEST = the ω-restored vehicle
   (`OMEGA_VEHICLE_PREREG`): does the carry become a continuous persistent phase (marginal Floquet mode) that dissolves
   the cliff? STATUS: reframing DERIVED-STANDARD (Hodge/Floquet); the "memory lives here" claim CONJECTURAL + testable.

---

## APPENDIX A — Gap-1 precondition AUDIT RESULT (2026-07-03, read-only engine audit, citations file:line)

**Verdict: L1 K is SYMMETRIC IN PRACTICE BUT VIOLABLE** — an emergent invariant (symmetric init
`CouplingField::uniform` + even update kernels), NOT enforced by storage or reader.

- **Storage is per-DIRECTED-edge** (CSR, each undirected edge stored twice; `k_slow/k_fast` flat
  vecs indexed per directed edge — `graph.rs:22,47,67-77`, `fields.rs:132-149`). The reverse-edge
  map exists (`graph.rs:124-145`) but is used only in a unit test — never to mirror writes.
- **All 7 deployed writers verified SYMMETRIC** (even kernels: `cos(Δθ)`, `(v₂ᵢ−v₂ⱼ)²`, gated
  ratchets; edge-spawn pushes both directions identically): fused CLR+Shannon
  `parallel.rs:5124-5273`, CanonCLR/ShannonCLR `clr.rs`, fast-lattice variants, consolidate
  `fields.rs:303-356`, bridge-pin `fields.rs:430-534`, spawn `parallel.rs:3174-4002`.
- **Four break paths (the reason "violable"):** (1) gauge sector (`cos_dressed` symmetric only if
  `V_ji = V_ijᵀ`; default `gauge=None`); (2) **α_inter < 1 structure-preserving consolidate — the
  load-bearing subtle one: stored K stays symmetric but `k_eff_cache[e] ≠ k_eff_cache[rev[e]]`
  when only one endpoint is in NOISE (`parallel.rs:4471-4487`) ⇒ the FORCE is non-reciprocal
  while every stored-K check passes** (default α_inter=1.0 → no-op); (3) `k_succ` — directed by
  design, disabled and unwired by default; (4) PredictiveEnergyCLR — asymmetric top-K writer,
  PROPOSED, not instantiated.
- **The reader would act on asymmetry** (drift uses `k_eff_cache[e]` per directed edge, no
  symmetrization — `parallel.rs:5038,5074`): symmetry rests entirely on writer discipline.
- **MINIMAL GUARD (the decision's implementation obligation, to add before any EP-on-L1 run):**
  config gate `assert α_inter == 1.0 ∧ gauge.is_none() ∧ ¬k_succ.enabled()` + periodic field
  invariant `|k_total(e) − k_total(rev[e])| < ε` **and** `|k_eff_cache(e) − k_eff_cache(rev[e])|
  < ε` (the second catches the α_inter path; a `debug_assert` in the k_eff build loop at
  `parallel.rs:4487` localizes regressions).
- **L0 directedness CONFIRMED** (causal mask zeroes `w[i,j]`, j>i — `metal_transformer.rs:1404-
  1409`): L0's Jacobian is non-symmetric by construction — exactly why the (b) decision freezes
  it and scopes EP to L1.

**Status: Gap-1's precondition is DISCHARGED-WITH-OBLIGATION** — the deployed configuration is
EP-eligible today; the guard above must ship with the first EP-on-L1 experiment (it is O(1) +
O(E) checks, not research).

---

## APPENDIX B — LM-side adjudication feedback (2026-07-04): one flag, one question — both adopted

**FLAG (vehicle correction, adopted): EXP-NATIVE-TEACHER's vehicle is NOT the WS2 rig.** Symmetric
coupling over token POSITIONS rebuilds the exp96 leak (position t absorbs t+1). The EP vehicle is a
**recurrent Kuramoto network**: symmetric internal K (EP-valid), tokens streaming in causally as
DRIVE (future tokens can't leak — they haven't arrived), prediction read from internal state. That
is L1, as Gap 1(b) intended. CONSEQUENCES: (i) the cached AdamW 44%/88% baselines live on the causal
position-lattice — a different architecture — and do NOT transfer; the fair oracle baseline is
**BPTT-through-settling on the same recurrent vehicle**, cached alongside EP and zeroth-order arms;
the frozen arm ORDERING survives (architecture-relative), the absolute anchors re-cache. (ii) Two
Gap-4 findings are now HARD BUILD CONSTRAINTS: symmetric ±β nudging mandatory (one-sided destroyed
at truncated settling); settling depth is a certified ACCURACY knob with the bias bound N*(μ,τ,β)
to respect, not a speed knob.

**QUESTION (the sharpest unnamed one, adopted as next-action #1): DO THE TWO BANDS OVERLAP?**
σ̇ scoping: EP learning survives Langevin T = 0.1, dies by T = 0.3 (toy units). The criticality
program pins the substrate at canonical A9″ D values. NOBODY has converted the engine's canonical D
into toy temperature units and checked whether the operating point sits inside the EP-viability
band. If yes: the critical band and the learnability band NEST — self-consistent. If no: "learn
best at criticality" and "EP dies hot" COLLIDE, and the resolution (annealed nudging / per-phase
temperature / revising which band is load-bearing) must precede the engine build. Note the live
resolution hypothesis: A9′ is a CYCLE — if CONSOLIDATE/ANNEAL phases (D = 0 / 0.05) map inside
EP-viable and the NOISE phase (D = 1.5) maps outside, the answer is "phase-resolved nesting":
gradient learning in the cold phases, escape in the hot one — the architecture already alternates.

**ADOPTED SEQUENCE:** (1) band-intersection check (unit conversion β = K/D + toy sweep over the
engine's canonical D range) → (2) miniature-first EP vehicle (Python symmetric recurrent Kuramoto,
streaming input; arms: EP-symmetric-nudge / BPTT-through-settling oracle / zeroth-order;
PRE-REGISTERED and prereg GIT-COMMITTED BEFORE the verdict run; settling depth per the certified
bias bound) → (3) only then the Rust engine port, with the α_inter/k_eff guard wired as an
assertion. E1 discharge runs in parallel on the foundation side (blocks nothing empirical).

---

## APPENDIX C — THE FINALIZATION ROADMAP (2026-07-04, LM-side adjudication; adopted)

The chain is: one wiring decision + one new theorem + one disambiguation + one validation pass,
plus two principled-completeness theorems. Ordered by what blocks "physics-based gradient
descent, proven":

1. **E1 trajectory half → WIRE, DON'T PROVE (decision, adopted).** The state half's O(E)
   certificate converts "prove dynamics always reaches a coherent minimum" (probably FALSE in
   general — frustrated landscapes have incoherent critical points) into "check τ*-coherence
   before each EP measurement; skip the update if it fails." Conditional-and-certified beats
   universal-and-unprovable: IF the settle lands coherent THEN the gradient is exact, verified
   at runtime for pennies. → coherence gate wired into the vehicle NEXT TO the leak certificate
   and the A9′ phase-flag gate (post-verdict amendment; the frozen prereg is not touched
   mid-run). Universal trajectory theorem stays a nice open problem, not a blocker. LaSalle
   remains on the upstream list for the conditional convergence chain.
2. **THE ONE NEW THEOREM: stochastic estimator certification.** FiniteTempEP is exact between
   Gibbs averages; the engine has finite-time Langevin trajectories. Missing link: LSI →
   exponential mixing → certified thermal-average estimator (quantified bias/variance) →
   FiniteTempEP applies to what the rig computes. Corpus ingredient: LT-18 §7.3's
   α_LS ≥ λ₁(L_K)/(1+βKd_max). The stochastic counterpart of the (done) deterministic
   finite-settling bound. Foundation's next theorem (paper-level + toy-validated cert;
   continuum Lean out of scope by standing policy).
3. **T3 disambiguation — ✔ SETTLED 2026-07-04** (`T3_FISHER_DISAMBIGUATION_2026-07-04.md`):
   "accessible beats informative" is a THEOREM of estimator precision, not a hope. I(D) ∝ 1/D at
   both ends (derived) AND monotone decreasing across the whole accessible band [0.013→0.48] with
   NO interior bump (measured, gate G1 PASS). It is a D-NOISE statement (fixed K, sweep noise), NOT
   a K-structure one ⇒ no collision with learn-best-at-criticality (orthogonal axes; A9′
   time-multiplexes D at fixed K). Cooling pays information down to T*≈1.6e-8 (Gap-4 bias floor).
   Honest scope: hot ASYMPTOTIC direct-bond law (G3) out of accessible range (β≳2 even hot).
4. **Principled-completeness pair (correctness doesn't wait):** the two-timescale adiabatic
   theorem (slow K on EP estimates descends θ-averaged F̄; ratio = smallness parameter;
   Hellmann–Feynman in hand; + the QUASI-STATIC FOOTNOTE: streaming input makes the energy
   piecewise-constant, each settle at fixed clamp — state it, it licenses per-token EP) and the
   T4 speed limit (theory catching up to its own σ̇ instrument).
5. **Validation pass.** RETRODICTION #1 ALREADY LANDED unlabeled: τ* = R₀(K_BKT) = 0.3032 —
   the hand-tuned PLM threshold from months ago — turned out to be exactly the PD-certificate
   boundary in E1's state half. The theory retrodicted a constant it was never shown. Run the
   rest (D bands, λ, clamps) once the layer stabilizes; fix the `spectral.rs:33` τ=0.30
   hardcode (pre-decalibration value still deployed).

**EXPLICIT DO-NOT LIST (effort must not leak):** directed EP (mooted by Gap 1(b)) · universal
convergence theorem (superseded by the runtime certificate) · keystone unification
(learning-F ≡ crystallization-F — the deepest prize, but ABOVE the gradient-descent claim, not
under it; the freeze-gate takes its time).

**END STATE:** "gradient descent via entropy and free energy" = finished mathematics with its
scope written into its hypotheses: certified per-measurement, on the symmetric substrate, in
the cold phase, at certified settling depth. The in-flight verdict run supplies the empirical half.
