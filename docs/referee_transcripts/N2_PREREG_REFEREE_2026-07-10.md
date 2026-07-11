# REFEREE TRANSCRIPT — N2_STEERING_PREREG v1 → verdict FATAL (2026-07-10)

*First-class referee artifact per ERRATA E7 action #1 ("commit referee transcripts + abort logs as
artifacts"). Referee: opus, FATAL-capable, prompted with "a review that finds nothing is a FAILED
review." Reviewed prereg v1 (uncommitted working-tree draft) against disk at foundation HEAD `844736d`.
The v1 text this report killed is superseded by v2 in `N2_STEERING_PREREG_2026-07-10.md`; this
transcript is the reason v2 exists. Report reproduced verbatim below.*

---

**Reviewed against disk at HEAD `844736d`.** All 15 cited code anchors verified correct (binding:
`codeword:204`, `decode_band:218`, `uniqueness_report:392`, `build_scaffold:442`, `settle_offset:467`,
`K_INT_GRID` line 1303 = `[0.30,0.90,1.50,3.00]`; ear_mouth: `FreeSubstrate:67`, `EarLearned:188`,
`ep_grad_closed:255`, `nudge_force_R:351`, `ear_two_settle_grad:395`, `train_ear_mouth:401`,
`unigram_cache_baseline:486`, `reachability_trace:548`, `prereg_committed:636`). No fabricated
citations.

## FATAL — F1. The "free basin-transition process" is undefined, and on the reused quenched substrate its spontaneous transition rate is measured to be exactly ZERO.

Where: §0 Q1; §1 (multistability selection); §2 (self-supervised target "N1's OBSERVED b_{t+1}");
§6 G1a.

Mechanism (verified on disk): the rig reuses `binding_by_relaxation.settle_offset` (:467) and
`ear_mouth_training.FreeSubstrate.settle` (:107) — both strictly T=0 deterministic gradient descent, no
noise/temperature/kick (grep for settle-time stochasticity = 0; the only `rng.normal` hits are
init/parameter draws). `docs/BASIN_CREDIT_T_2026-07-04.md:138`: the T=0 basin-flip rate is **0, 0, 0**
across seeds 42/43/44; nonzero flip rates require Langevin/finite-T (T≥0.02, :140). The "flip rate
0.17–0.5" cited by `OVERLAY_LEARNING_LAW §1.3` is explicitly labeled at `BASIN_CREDIT_T:150` a "T=0
structural flip-rate … a carry-vs-cold-init landscape quantity, NOT the thermal r_flip" — static
multistability, not a temporal transition process. Static multistability ≠ a transition process: a T=0
multistable system never hops without an actuator. With no external input stream anywhere in the doc,
a free N1 yields b_{t+1} = b_t identically; the self-supervised target is either the identity (SR
content-free, steering vacuous) or circular (observed under N2's own drive — the moving-target/deadly-
triad failure). "Observed under which dynamics" is never specified, and every disambiguation is
degenerate.

Why G1a does not save it: G1a tests only predictability-above-chance. If b_{t+1}=b_t, the logistic
reference scores ~100% — it PASSES while being maximally content-free; simultaneously unigram chance
≈ 1.0 makes `chance+0.15` unreachable → VOID. Which branch fires depends on the unspecified sequence
generator. Under the substrate as reused, G1a can only pass vacuously or VOID — never legitimately
certify a non-trivial learnable transition structure, because none exists at T=0. This is the
VEHICLE-INFEASIBLE ×2 pattern upstream of every gate. Note finite-T is not an escape hatch:
`BASIN_CREDIT_T:156-170` — hot enough to transition is hot enough to erase carry.

Concrete fix (redesign-level): specify the mechanism that generates N1's basin sequence and prove it
non-degenerate and learnable — either (1) an explicit external input stream with pinned Markov kernel
T(b'|b), G1a re-cast to require bounded transition rate AND above-chance predictability; or (2) hops
defined as actuator-driven at T=0 with the free arm's ~0 rate honestly reported as the do-nothing
floor, the "free transition process" premise deleted, and the SR object re-derived from
actuator-conditioned dynamics. Either way §1's multistability selection must be supplemented with a
pinned non-trivial transition rate and G1a must gate on a rate window in addition to predictability.

## SERIOUS — S1. G3 adjoint-identity check is mis-specified and would VOID a correctly working EP N2.

N2's EP two-settle contrast on its own symmetric energy is the EXACT loss gradient; BPTT through N2's
own differentiable settle computes the same gradient → cos ≈ 1.0 BY CONSTRUCTION → G3 (<0.9) fails →
VOID(instrument) for a correct rig. The prereg's "basin-discrete ⇒ cannot be ≈1" claim is wrong (CE
against a fixed one-hot target is smooth in N2's parameters). The trap G3 must guard is backprop
THROUGH N1 (`TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md`). Fix: compare N2's credit against the
reverse-costate THROUGH N1's settle; note explicitly that cos(EP-credit, BPTT-through-N2) ≈ 1 is
expected and correct; state the windows.

## SERIOUS — S2. The W-fallback trigger references an oracle that bypasses W; no W-actuation feasibility gate; structured W not pinned.

G1b's oracle is a direct soft-clamp — it never routes through W, so it cannot license the fallback.
Nothing certifies the random fixed projection W can EXPRESS a steering g_ij from N2's phase state; an
inexpressive wire fails all arms equally → false NO-STEER. The random→structured switch is
data-dependent and the structured W is only a family, not pinned. Fix: add G1c — push the oracle
next-basin distribution THROUGH W and require ≥ chance_hop + 0.35; fire the fallback off G1c on a
feasibility fold disjoint from the graded outer fold, logged as an abort-style artifact; fully pin the
structured W (construction + seed). Survives: the differential arm-vs-N-frozen design is robust to a
trivially-steering W (helps both arms equally).

## MINOR — M1. Selection-budget cardinality asymmetric (5 vs 15) and deviates from the binding precedent (matched 4-vs-4).

Fix: matched dummy budget for N-frozen (e.g. 3 random-K2 draws per g0) or explicit disclosure; state
the selection budgets of N-mod/N-sym/N-order.

## MINOR — M2. Per-hop settle depth / "hop realized" checkpoint not pinned (binding pinned N_SETTLE_VERDICT=300). Fix: freeze N_HOP_SETTLE in the prereg.

## MINOR — M3. n_eff for the quantum undefined (24 sequences vs 72 correlated hops → 3q swings 0.18–0.31). Fix: n_eff = N_seq with justification; freeze the numeric floor.

## MINOR — M4. Title/scope reads above tier ("the first physics-grounded overlay verdict") for a toy at high risk of VOID; §9 omits the load-bearing non-triviality assumption. Fix: retitle; add the assumption to §9.

## Survived (named): shared-K_int selection by A0-multistability is arm-neutral · the differential ruler is robust to a trivially-steering W · G4's chaos/marginality machinery exists (`active_exploration_routing.py:642-654`) · all 15 reuse anchors byte-accurate.

## VERDICT: FATAL — must not be frozen as-is; F1 requires redesign before freeze. Must-fold on re-freeze: S1, S2, M1–M4.

---
---

# ROUND 2 — RE-REVIEW of v2 (same referee, 2026-07-11) → verdict PASS-WITH-PUNCHES

*Summary of the round-2 report (folded into prereg v2.1 before gate-commit; findings verbatim-condensed).*

**F1 closure CONFIRMED:** §1b's driven kernel is a real non-degenerate process; G1a's two-clause gate
(rate window + conditional-on-transition margin) can neither pass on the identity map nor on
stay-prediction. All six v1 folds faithful. No architectural redesign needed.

**S1 (freeze-blocker):** arms are PRESCRIPTION-BLIND (only input is b_t; the target enters no arm) —
a perfectly-trained arm drives toward its argmax successor, ceiling ≈0.45–0.65/hop on T-sampled
prescriptions; the prescription generator was unpinned (builder degree of freedom); §7's "both hop
directions" contradicted §1b (T is directed — reverse hops can have no support). FOLDED: Q1 re-worded
as goal-blind kernel-following steering with the ceiling stated; generator pinned = paths SAMPLED FROM
T, seeds disjoint; both-directions clause deleted (diagnostic only, §9); goal-conditioned steering
named as follow-up.

**S2 (freeze-blocker):** v2.0's actuation `g_ij·sin(θ_j−θ_i)`, g≥0, dropped the spine's φ_ij offset
channel — it can only synchronize pairs, never pull toward the NON-ZERO codeword phase offsets that
define basins (PHI[v], binding_by_relaxation.py:194-196), so W_struct's description was physically
inexpressible and both W variants were likely to die at VOID(wire). FOLDED: full offset form
`g_ij·sin(θ_j−θ_i−φ_ij)` restored (OVERLAY §3), φ_ij frozen from the codebook of b*=argmax p̂, never
trained; noted that symmetric-g + antisymmetric-φ is −∇(shifted-XY) = in-energy, so N-sym now isolates
exactly the out-of-energy directed component.

**S3 (freeze-blocker):** the wire's input object was contradictory (N2 phase state vs p̂ vs TD row vs
one-hot) — interface mismatch would have confounded Q2. FOLDED: pinned `W: Δ^B → (g_ij, φ_ij)` for
every arm and gate; A1 feeds its Gibbs readout, A2 its normalized TD row, G1c the one-hot oracle.

**M1–M6 (pins, all folded):** M1 basin label = tuple of decode_band over designated bands, gen_G1
inverted-uniqueness instances, B enumerated pre-training (4–12). M2 hold-per-hop actuation cadence
(read settled b_t once per hop, hold 300 steps); residual test-time distribution shift disclosed in §9.
M3 G3's through-N1 costate on a softmin surrogate (τ_soft=0.1); costate norm < 1e-8 ⇒ forbidden path
structurally absent ⇒ PASS (never a NaN-VOID). M4 calibration battery must verify G1a's windows before
freezing g_in (follow-rate alone does not bound the transition rate from above). M5 N-frozen = fully
untrained (K2 + ear + readout, fresh inits); seed streams separated (kernel 424242, W_rand 424243,
W_struct 424244). M6 quantum pinned at p=0.5 (q=0.0722, 3q=0.217 frozen floor); T3 honesty note that
N2-EARNS-PHYSICS is physically near-unreachable on this toy (A2 near estimation ceiling) — decisive
branches are MATRIX-WINS vs OSCILLATOR-DECORATIVE.

**Survived (named):** F1-closure mechanics · 15/15/15 budget symmetry incl. N-frozen's 3-draw dummy
budget · calibration-seed isolation (instrument-level, shared, never graded) · token logic (UNRESOLVED
band reachable; A0≈0 floor honest; VOID≠FAIL clean). §7 arithmetic verified (sqrt(0.25/48)=0.0722).

**VERDICT: PASS-WITH-PUNCHES — S1/S2/S3 + M1–M6 all folded in v2.1; frozen at gate-commit.**

---
---

# ROUND 3 — REVIEW of the v2.2 AMENDMENT (same referee, 2026-07-11) → verdict FATAL (census)

**Premise verification:** train_ear_mouth:401 holds K fixed (updates only wc/ws/wr/b + ear.H/ear.Phi) —
seam-1 premise TRUE. uniqueness_report:392 brute-force counts CSP solutions via global_min_oracle, zero
settles/stability — seam-3 premise TRUE. EAR_GRAD_SIGN precedent on disk at ear_mouth_training.py:385-398.

**FATAL — F1 (v2.2 census degenerate both ways):** (1) with the clamp, gen_G1 anchored cores are UNIQUE
(n_sol=1 every instance; the §A amendment made anchored cores unique deliberately) ⇒ the ≥4-CSP
prefilter constructs ZERO qualifying instances. (2) Unclamped, every energy term is difference-based
(settle_offset:477-484) with onsite anchor OFF (ANCHOR_BIND=0.0 :149) ⇒ exact global U(1); the equally
spaced codebook (PHI[v]=PSI_BASE+2πv/M :195-196) means a global rotation by 2π/5 maps satisfying
assignment v to v+1: the "5 solutions" are ONE connected energy-flat orbit. (3) The census certifies the
slices anyway (random inits land across the orbit ⇒ occupancy ≥2; σ=0.05 probes cannot cross a ~0.63 rad
decode boundary and there is no restoring force along the flat direction ⇒ 8/8 stability). (4) The
artifact channel: −∇H and any symmetric-g drive conserve mean phase (Σ_i ∂H/∂θ_i = 0; symmetric-g pair
torques cancel), but the ASYMMETRIC drive has net torque ≠ 0 and rotates the zero mode at zero energetic
cost — sliding label A → ring-neighbor B with no separatrix crossed. Q1 would measure "which arm's drive
develops net torque," not basin navigation; G1b/G1c/G2 pass by the same slide; G4's FTLE won't flag a
marginal flat mode. Same-value/wrong-object at the rig's central noun. **Fix (localized, mandatory):**
break U(1) explicitly (permanent reference clamp / onsite anchor, census included); DROP the CSP-count
prefilter (wrong object); add a barrier-separation flatness guard to certification (ridge probe or
smallest-nonzero-Hessian floor); name the census-failure token (VEHICLE-INFEASIBLE-MULTISTABILITY).

**SERIOUS — S1 (open-set labels):** decode can take up to M^k values; census certifies a subset; up to
40% train non-follows can land uncertified ⇒ CE target with no class, undefined test ear input,
undefined G1a class set. Fix: OTHER class + gated rate ceiling; nearest-certified test ear; actuation
restricted to certified; G1a class set = B+OTHER.

**SERIOUS — S2 (census↔K_int circularity):** B depends on K_int but K_int is selected by "multistability
quality" (= census output) with no pinned formula or order. Fix: per-K_int census on calibration seeds;
select by max median certified B (tie-break lower K_int); freeze K_int→census→B→kernel before training;
pin census depth 300.

**Verified sound:** the pinned K2 rule's sign/form (ΔK2 = −η·(cos_free − cos_λ)/λ is the correct EP
descent for the loss-penalizing tilt; shared settles legitimate — C depends only on θ). Punches: M1 pin
the CENTERED estimator (ear machinery is centered; cancels O(λ) bias): ΔK2_ij = −η·[⟨cos⟩₋β −
⟨cos⟩₊β]/(2β). M2 pin G0's sign handling to the EAR_GRAD_SIGN calibrate-and-disclose precedent (the
ear's own literal formula measured cos ≈ −0.88 STABLY NEGATIVE). **Q2 matched-objective TRUE at the
fixed-point level** (γ=0 EMA row fixed point = realized kernel row = CE population minimizer; loss
geometry differs second-order at token level; N-frozen-mat is the right own-null). **Both ruler
restatements sound:** G3's vacuity analysis correct (open-loop ⇒ through-N1 costate identically zero BY
ARCHITECTURE — stronger than the round-2 a.e.-zero argument); label whitelist sound (discrete labels
carry zero gradient). Paired contrast statistically sound; NO-STEER and UNRESOLVED bands reachable.

**MINOR — M3 cross-references introduced by v2.2:** §0 Q2 still said "SR/TD matrix"; §4 footer still
"arm vs N-frozen"; §5 enumerated only N-frozen-osc's cells + -osc seed stream unpinned; §8 VOID list
omitted G0; T2 undefined if A2 alone STEERS (scope generically). (Carried note: §6 header "any failure ⇒
VOID" vs G4 report-only.)

**VERDICT: FATAL (census) — redesign §1 vehicle spec per F1; fold S1/S2/M1/M2/M3. All folded in v2.3.**

---
---

# ROUND 4 — REVIEW of the v2.3 CENSUS REDESIGN (same referee, 2026-07-11) → PASS-WITH-PUNCHES

**Q1 (clamp):** correct fix — uniform rotation now twists every E-adjacent bond, zero mode gapped, no
continuous symmetry remains, v2.2 net-torque slide dead. BUT the gap is SOFT (~15 boundary bonds
restoring a ~97-site mode) and §7's checkpoint read the label UNDER DRIVE → **S1: elastic-TILT artifact
channel** — a strong drive can hold the soft sector displaced past a decode boundary (~0.63 rad) as a
drive-displaced equilibrium that decodes to the target without entering its basin; G2 would certify the
same tilt. Fix: drive-off free re-settle (depth 300) before decode; hop = entered-the-basin; ear reads
the drive-off label. (The differential vs N-frozen survives either way — the token wouldn't be vacuous,
but it would measure decode-flipping, not navigation.)

**Q2 (B ≥ 4 plausibility):** binding J≈0.556 gives defect MASS (44%), not defect DIVERSITY — the ~28
defect settles must concentrate into ≥3 distinct labels at occupancy ≥2; with 125 possible tuples they
could be too scattered (occupancy fails) or too stereotyped (B=2). Unmeasured either way → **M4**:
census-pilot-first sequencing (feasibility answered at minimum build cost) + N_census=64 frozen against
adaptive re-rolls (a re-rolled census is tuning the instrument on its outcome; the VOID must fire).

**Q3 (ridge probe):** geometrically SOUND and one-sided the safe way — any straight path from A to B
crosses A's boundary, so path-max ≥ true saddle: false-MERGE impossible; false-SEPARATE (curved flat
valley, chord climbs an irrelevant bump) is the disclosed residual. And the U(1) rotation IS a straight
line in ambient coordinates — the probe catches exactly the v2.2 artifact. BUT **S2: ε_barrier =
0.05·|E_endpoint| is scale-BROKEN** — intensive barrier vs extensive energy: at L=10, |E| ≈ 50–500 so
ε ≈ 2.5–27 while a genuine defect barrier is ~(1−cos 0.63)·(~12 bonds)·K_int ≈ 0.6–6 — systematically
below ε across the whole grid ⇒ wholesale merging ⇒ spurious VEHICLE-INFEASIBLE-MULTISTABILITY: the rig
was pre-doomed to VOID by a unit error in a frozen constant. Fix: ε_barrier = 0.25·K_int (bond-scale,
intensive), reference = higher-energy endpoint. **M1**: wrapped per-site interpolation (path is
branch-dependent otherwise), scaffold-only energy (drive off), depths stated, disclosure added.

**Q4 (OTHER):** coherent except **M2**: §3 "B×B" contradicted §1's B+1 targets (pin A2 = B×(B+1));
source-side handling at TRAIN was unpinned (pin nearest-certified for inputs, both phases both arms;
OTHER is TARGET-only); 0.15 is a frozen convention, not derived — say so.

**Q5 (bootstrap):** order + metric sound, arm-neutral. **M3**: instance count/draw unpinned — pin one
instance per verdict seed (stream 424249), census RE-RUN per verdict instance at the frozen K_int
(calibration census selects K_int only), per-seed B sizing.

**Q6 (cross-refs):** all five v2.3 repairs verified landed; seed table collision-free; no new breaks
beyond M2's.

**VERDICT: PASS-WITH-PUNCHES — fold S1, S2, M1–M4, then freeze. "Nothing here requires another
redesign." All six folded verbatim in v2.4.**
