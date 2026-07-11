# N2 STEERING-ORGAN PREREG v2 — overlay-verdict ATTEMPT on the quenched binding toy

**Date:** 2026-07-10 (v1) / 2026-07-11 (v2 redesign) · **Status:** DESIGN → FROZEN at gate-commit (the
rig must refuse `--run` until this doc is committed clean; `ear_mouth_training.py:636 prereg_committed()`
is the idiom). Fires against the gate commit. **Spine:** `OVERLAY_LEARNING_LAW_2026-07-10.md` §3/§4/§6.
**Referee record:** v1 was killed FATAL by an opus FATAL-capable referee (F1: the T=0 quenched substrate
has a MEASURED spontaneous basin-transition rate of exactly zero, `BASIN_CREDIT_T_2026-07-04.md:138`, so
v1's "free basin-transition process" did not exist and its G1a could only pass vacuously or VOID).
Transcript: `docs/referee_transcripts/N2_PREREG_REFEREE_2026-07-10.md`. v2 closes F1 with the
DRIVEN-TRAIN / ACTUATED-TEST design (§1b) and folds S1, S2, M1–M4. **Prior:** the 8/8 aesthetic-prior
applies double — this is the most beautiful hypothesis in the program. Expected outcome UNDER THE PRIOR:
the overlay fails to move basin selection (LM-25 regime) or destroys criticality (WORLD_I regime), and
the oscillator ties the matrix. Every token is reachable both ways; the strongest null is named (§4) and
RUNS.

---

## §0 THE TWO QUESTIONS (frozen)

- **Q1 — STEERING (goal-blind kernel-following; re-worded per re-referee S1):** the arms are
  PRESCRIPTION-BLIND — every arm's only input is the current basin `b_t`; the prescribed target enters
  only the ruler and the oracle gates. Q1 therefore tests: does the LEARNED drive realize T-consistent
  multi-hop sequences better than unlearned drive — i.e., does learned kernel content steer — NOT
  goal-directed navigation (that is a named follow-up, §9). Ceiling note (frozen understanding): a
  perfect argmax-kernel-follower with perfect actuation has an expected per-sequence consistency
  ceiling well below 1 on T-sampled prescriptions (≈ 0.45–0.65 per hop mix of 0.65/0.35 branches) —
  margins are read against N-frozen, never against 1.0.
- **Q2 — THE HEAD-TO-HEAD ("physics all the way down earns something"):** does N2-as-oscillator beat a
  matched abstract-rule arm (the γ=0 one-step kernel TABLE, §3 — same interface, same objective, same
  budget) on held-out sequences? If they tie, the oscillator realization is DECORATIVE and we say so
  (OVERLAY §6).

Q2 is only adjudicated if at least one learned arm passes Q1 (no head-to-head between two failures).

## §1 SUBSTRATE N1 + BASIN LABELER (reuse, quenched)

- **N1** = the `binding_by_relaxation.py` torus scaffold (`build_scaffold:442`, `settle_offset:467`),
  the substrate of BINDING-SURVIVES-RESERVOIR (fc7ed0d). K_int selected per §5 from
  `K_INT_GRID = [0.3, 0.9, 1.5, 3.0]` (`binding_by_relaxation.py:1303`).
- **Basin label (pinned per re-referee M1):** `b ∈ π₀` = the TUPLE of `decode_band:218` values over
  the instance's designated free bands under free settle (`codeword:204` codebook).
- **Basin CENSUS (v2.3 — round-3 referee FATAL redesign; the v2.2 census was degenerate both ways:
  clamped, `gen_G1` anchored cores are UNIQUE so the ≥4-CSP-solution prefilter passes ZERO instances;
  unclamped, the difference-only energy (`settle_offset:477-484`, onsite anchor OFF at
  `ANCHOR_BIND=0.0` :149) has an exact global U(1) symmetry, so the "≥4 solutions" are decode-slices
  of ONE energy-flat gauge orbit — and a directed drive can slide between labels by pure net torque,
  crossing no separatrix):**
  1. **U(1) is BROKEN explicitly:** the instance's entity band `E` is a permanently HARD-CLAMPED
     reference (at codeword-0 phases) for the ENTIRE rig — census, train, test, every arm and gate —
     a declared in-energy boundary condition (the binding clamp idiom; `settle_offset:467` takes
     `clamp_idx` natively). Basin labels = the tuple over the remaining FREE bands. NB this does not
     touch the soft-clamp EAR lesson — nothing trains through this boundary.
  2. **The CSP-count prefilter is DROPPED** (it counts satisfying assignments — the wrong object, and
     unique once anchored). The DYNAMICAL census alone defines B: genuine multistability must come
     from frustrated/defect local minima (empirically plausible: the binding verdict's critical-band
     joint-satisfaction J ≈ 0.556 means ~44% of settles land in defect basins).
  3. **Census, per instance:** `N_census = 64` free settles (depth 300, the binding precedent) from
     varied random inits (seed stream 424247); a label is a CERTIFIED BASIN iff (a) occupancy ≥ 2,
     (b) stability: 8/8 perturbation probes (σ = 0.05 rad, re-settle depth 300) return the same
     label, AND (c) **barrier separation (the flatness guard; constants re-pinned per round-4 S2/M1 —
     the v2.3 `0.05·|E_endpoint|` compared an INTENSIVE barrier to an EXTENSIVE energy and would have
     merged everything, spuriously VOIDing the vehicle):** for each certified pair, the SCAFFOLD
     energy (drive off) along the per-site WRAPPED-difference linear interpolation between their
     settled states must exceed the HIGHER-energy endpoint by **`ε_barrier = 0.25·K_int`** (a quarter
     of one medium bond — the intensive, bond-scale unit of a genuine defect barrier) at the path max;
     otherwise the labels MERGE into one basin. Disclosure (one-sided by geometry): any straight path
     from A to B must cross A's basin boundary, so path-max ≥ true saddle — geometric false-MERGE is
     impossible; false-SEPARATE (a curved flat valley whose straight chord climbs an irrelevant bump)
     remains possible and is the disclosed residual risk.
  4. **B = the number of certified basins per instance**, fixed BEFORE any training; keep instances
     with B ≥ 4. **If no instance in the pinned family reaches B ≥ 4 at the selected K_int, the frozen
     token is `VEHICLE-INFEASIBLE-MULTISTABILITY`** — a VOID outcome, never silent re-tuning.
  The §1b kernel is defined over the certified labels; class shapes below (round-4 M2).
- **Open-set labels (v2.3 round-3 S1; shapes + source-side handling pinned per round-4 M2):**
  **OTHER is a TARGET-ONLY class.** Input side (both phases, both arms): any uncertified label —
  a train-stream `b_t` after a non-follow, or a test-time read — maps to the NEAREST certified label
  by decode cost, so N2's ear one-hot dim = **B** and A2's matrix rows = **B** (source classes).
  Target side (train): a pair whose realized `b_{t+1}` is uncertified keeps target class `OTHER`
  (kept, not dropped — preserves the stream's transition-rate integrity), so N2's readout and A2's
  matrix columns = **B+1** (A2 is **B × (B+1)**). The OTHER-rate is REPORTED and gated: rate > 0.15 —
  a frozen CONVENTION (~⅜ of the worst-case 40% non-follow budget), not a derived bound — ⇒ the
  census under-covers the reachable set ⇒ `VOID(census-inadequate)`. Actuation distributions are
  restricted to the B certified classes (renormalized; OTHER never actuated); prescriptions are drawn
  over certified basins only; hops scored against the prescribed basin as usual. G1a's class set =
  B + OTHER (targets), stated.
- **Instances (pinned per round-4 M3):** ONE instance per verdict seed, drawn from rng stream
  **424249**. The calibration census (§5) selects K_int ONLY; **the census is RE-RUN on each verdict
  seed's instance at the frozen K_int** (calibration basins cannot supply verdict-instance basins),
  and each seed's rig sizes to its own per-instance B.
- **HONEST DYNAMICS (v2, replaces v1's refuted premise):** at T=0 the free spontaneous transition rate
  is ZERO (`BASIN_CREDIT_T:138`) — there is NO free basin process. All transitions in this rig are
  DRIVEN (§1b) or ACTUATED (§7). The A0 do-nothing floor is expected ≈ 0 and is reported as such.
- **QUENCHED CAVEAT (AGENT.md §2.1):** N1's K is FROZEN. Living-K interaction = named follow-up.

## §1b THE TRANSITION PROCESS (closes referee F1)

**TRAIN phase — the driven process (the "world" that generates transitions):** at each macro-step t, an
external input drive `u_t` (soft cosine clamp toward the anchor pattern of a target basin, input gain
`g_in`) is applied for `N_HOP_SETTLE` steps; the target is sampled from a **pinned Markov kernel**
`T(b'|b_t)`: from each basin, exactly 2 successor basins with probabilities **0.65 / 0.35**, no
self-loop, successor sets fixed per instance by seed 424242. The realized `b_{t+1}` = decode after the
settle window (it usually but NOT always follows the input — the realized kernel is the learnable
object). `g_in` is calibrated ONCE on calibration seeds {900, 901, 902} (disjoint from verdict seeds) to
put the realized follow-rate in **[0.6, 0.95]**, then FROZEN before any verdict seed runs; the
calibration battery is committed with the rig (edge_memory_v2 calibration-battery precedent).
**The calibration battery must also verify G1a's two clauses on the calibration seeds** — realized
transition rate in [0.3, 0.95] AND the logistic-reference margins — before `g_in` freezes (re-referee
M4: the follow-rate window alone does not bound the transition rate from above; non-follow events can
land in third basins).
**The overlay is OFF during the entire train phase** — N2/A2 learn by pure observation of `(b_t,
b_{t+1})` pairs (this kills v1's circularity: no moving-target MDP during learning; closed-loop
co-adaptation is out of scope, §9). Stream length: 400 macro-steps per seed/fold.

**TEST phase — actuated steering (stream OFF):** the input stream is removed; the armed overlay alone
must drive prescribed sequences A→B→C at T=0. **Prescription generator (pinned per re-referee S1):**
prescribed sequences are PATHS SAMPLED FROM `T` (both successors drawn at their natural 0.65/0.35
rates), generated with seeds disjoint from every training stream — so every prescribed hop has support
in `T` at its natural frequency and the learned SR content is relevant by construction. "Steering" =
crossing separatrices by the directed drive — feasibility is certified by G1b/G1c/G2 before any arm is
scored.

**The SR object (re-derived per referee F1):** what N2/A2 learn is the transition structure of the
DRIVEN process (the kernel `T` as realized through N1's landscape), not a nonexistent free process.
Prediction is nontrivial because N2 sees ONLY `b_t` (never `u_t`): its ceiling is the realized kernel
itself, above unigram chance iff the kernel's structure survives the landscape — exactly what G1a gates.

## §2 THE THESIS ARM A1 — N2-as-oscillator (the steering organ)

- **N2** = second oscillator network (M = 32 nodes, own symmetric `K2`, own cosine energy `H2`) — a
  `FreeSubstrate` instance (`ear_mouth_training.py:67`).
- **Ear:** N1's CURRENT basin label `b_t`, one-hot through the learned soft-Zeeman clamp
  (`EarLearned:188`, `nudge_force_R:351`) — soft cosine field, never a hard Dirichlet clamp.
- **Learning (certified law, self-supervised):** ear + readout train by the EP two-settle contrast
  (`ep_grad_closed:255`, `ear_two_settle_grad:395`, `train_ear_mouth:401` machinery) on next-basin
  prediction: loss = cross-entropy of N2's Gibbs readout against the OBSERVED `b_{t+1}` of the driven
  process (§1b). The target is an external observed label — nothing backprops through N1's settle.
  Everything that LEARNS is in-energy for its own network (OVERLAY §6 crux).
- **The K2 learner (PINNED per v2.2 amendment — `train_ear_mouth:401` holds K FIXED and does NOT
  supply this; the update below is the missing spec):** N2's internal coupling trains by the same EP
  contrast applied to the coupling block. With `u2 = −H2` and `∂u2/∂K2_ij = cos(θ_i − θ_j)`, the
  update is the classic Kuramoto-EP coupling rule, in the **CENTERED form (pinned v2.3, round-3 M1 —
  the ear machinery is centered, `ear_two_settle_grad_raw` consumes θ₊β/θ₋β; centering cancels the
  O(λ) curvature bias and both nudged settles are already computed):**
  `ΔK2_ij = −η · [ ⟨cos(θ_i−θ_j)⟩_{−β} − ⟨cos(θ_i−θ_j)⟩_{+β} ] / (2β)`,
  the two averages read from the SAME ±β nudged settles the ear/readout contrast uses (deterministic
  settles standing in for Gibbs means — the CARRIED step, disclosed exactly as in the ear/mouth rig;
  round-3 referee verified the sign/form against the FiniteTempEP loss-penalizing-tilt convention).
  **Symmetry:** `cos_ij = cos_ji` ⇒ the update is symmetric ⇒ K2 stays symmetric given symmetric init;
  the rig ASSERTS symmetry every epoch (never projects silently). **Init:** all-to-all (no self-bonds),
  `K2_ij = 0.5 + N(0, 0.05)` symmetrized, seed 424245. **Partition:** trainable = {K2 (M(M−1)/2 dof),
  ear (h, φ per input site), readout (wc, ws, wr, b)}; frozen = {W, φ_ij wire offsets, g0 at the
  selected cell}. **N2 settle depth:** `n_settle_N2 = 40` (`w2_intervention` precedent), both settles.
  **Certification = gate G0 (§6):** per-block FD-vs-EP-contrast gradcheck at training depth — mouth
  cos ≥ 0.999 (exact precedent), ear cos ≥ 0.85, **K2 cos ≥ 0.85 with stable sign** (ear ~0.88
  precedent for settle-mediated blocks); recorded pre-verdict, failure ⇒ VOID(instrument).
- **Wire (output, FIXED — never trained; re-specified per re-referee S2/S3):** the wire is a frozen map
  **`W : Δ^B → (g_ij ≥ 0, φ_ij)`** — its INPUT is a distribution over basin labels for EVERY arm and
  gate (A1 feeds its Gibbs readout `p̂(b)`; A2 its normalized TD row; G1c the one-hot oracle — the
  interface is genuinely matched, which is what makes Q2 fair). Its OUTPUT actuates the spine's full
  offset form (`OVERLAY_LEARNING_LAW §3`): `θ̇_i += Σ_j g_ij · sin(θ_j − θ_i − φ_ij)` — the offset
  channel is REQUIRED because basin identity in this labeler is a pattern of NON-ZERO relative phases
  (codewords `PHI[v]`, `binding_by_relaxation.py:194-196`); an offset-free attractive drive can only
  synchronize pairs, never select a codeword (re-referee S2 — v2.0's offset-free form was analytically
  unable to steer). **Offsets (deterministic, never trained):** `b* = argmax p̂`; for each driven pair,
  `φ_ij = Φ_{b*}(i) − Φ_{b*}(j)` from the labeler codebook (`site_map_for:412`). Note the physics this
  buys the null battery: with SYMMETRIC `g` and antisymmetric `φ` (`φ_ji = −φ_ij` by construction),
  this drive is `−∇` of a shifted-XY energy — IN-energy; only ASYMMETRIC `g` makes it non-gradient. So
  N-sym (§4) isolates exactly the out-of-energy directed component vs an in-energy landscape tilt.
  **Gain variants pinned NOW:** `W_rand` = Gaussian |N(0,1)| gain mask over anchor pairs, seed 424243
  (primary); `W_struct` = uniform gain on the anchor pairs of `b*`'s bands, mask seed 424244. Both
  scaled by `g0·p̂(b*)`. (Kernel successor-set seed is 424242 — three separate seed streams, re-referee
  M5.) The `W_rand → W_struct` switch fires ONLY off **G1c failing on calibration seeds {900–902}** (a
  feasibility fold disjoint from every graded fold), is logged as an abort-style artifact in the
  results JSON, and whichever W survives is used by EVERY arm and null. Overall gain `g0` is the one
  actuation hyperparameter (§5). The drive is a separate additive term OUTSIDE `∇H1`, never entering
  N1's K/energy (the theorem-forced slot, `Cancellation.lean` scope note).
- **Three timescales, pinned:** N1 settle (N_HOP_SETTLE) ≪ N2 settle + one EP update (per macro-step)
  ≪ N1 K-drift (zero — quenched).

## §3 THE COMPARISON ARM A2 — abstract rule, matched interface

- **A2 = a table learner at the MATCHED OBJECTIVE (pinned per v2.2 amendment):** a B×B matrix
  `M(b,b')` trained on the SAME observed `(b_t, b_{t+1})` stream by the **γ = 0 one-step rule**
  `M(b_t,·) ← M(b_t,·) + η·[onehot(b_{t+1}) − M(b_t,·)]` — i.e., online estimation of the one-step
  transition kernel, the SAME target A1's cross-entropy trains toward. Q2 thereby compares the
  REPRESENTATION SUBSTRATE (oscillator vs table) at a matched objective, not two different objectives
  (v2.1's unpinned "SR/TD bootstrap" allowed a γ > 0 discounted-occupancy target — a DIFFERENT object
  that could manufacture the head-to-head either way; the genuine discounted SR for both arms is a §9
  follow-up). A2 actuates its normalized `M(b_t,·)` row (a Δ^B distribution — the S3 wire interface)
  through the SAME frozen W. Parameter counts reported (B×B vs N2's trainable dof); same g0 grid, same
  selection budget (§5).
- The engine's Mechanism-A buffer (made live 2026-07-10) is A2's engine-side cousin; NOT tested here
  (rig is standalone numpy/scipy per AGENT.md §7).

## §4 CONTROL ARMS + NULLS (every one must be able to WIN)

| arm | what it kills if it wins |
|---|---|
| **A0** stream off, no overlay | the do-nothing floor (expected ≈ 0 hops at T=0 — reported honestly) |
| **N-frozen-osc** — FULLY UNTRAINED N2: untrained K2 + untrained ear + untrained readout, all fresh seed-pinned inits (re-referee M5 — never A1's trained ear), same W, same g0 sweep, matched budget (§5). **A1's null.** | **THE STRONGEST NULL for A1 (§0.2):** if random-N2 drive steers equally, LEARNING is decorative — only drive-injection matters |
| **N-frozen-mat** — UNTRAINED A2: random row-stochastic matrix (Dirichlet(1) rows), 3 seed-pinned draws (seed stream 424246), same W, same g0 sweep, matched budget (§5). **A2's null (v2.2: each arm faces its OWN untrained-substrate null — comparing A2 against an untrained OSCILLATOR would confound substrate with training).** | the matched null for A2: if a random table's drive steers equally, A2's learning is decorative |
| **N-mod** — N2 trained on SHUFFLED targets (b_{t+1} permuted within stream) | the prediction OBJECTIVE matters |
| **N-sym** — trained A1, gains symmetrized `g_ij ← (g_ij+g_ji)/2`, offsets φ kept | DIRECTION carries: with symmetric g the drive is −∇(shifted-XY) = IN-energy (§2 note) — this null isolates the out-of-energy directed component |
| **N-order** — trained A1, visit sequence time-shuffled before training | temporal ORDER (the SR content) matters, not co-occurrence |

Primary comparison per learned arm: **arm vs its OWN untrained null** (A1 vs N-frozen-osc; A2 vs
N-frozen-mat) at the paired margin. N-mod/N-sym/N-order adjudicate the mechanism decomposition (scoped
sub-tokens, both-way; **defined generically for ANY learned arm that STEERS** — target-shuffle /
gain-symmetrization / stream-shuffle applied to that arm's training stream and wire output at its
selected cell).

## §5 SELECTION BUDGETS (PRIME DIRECTIVE — symmetric, nested, stated before the run)

- Grids: `g0 ∈ {0.05, 0.1, 0.2, 0.4, 0.8}` · `η_learn ∈ {0.02, 0.05, 0.1}` (A1: EP rate; A2: table
  rate). **Budget cardinality MATCHED at 15 cells per arm (referee M1; nulls enumerated per round-3
  M3):** A1 = 5×3 (g0×η); A2 = 5×3 (g0×η); **N-frozen-osc = 5×3 (g0 × 3 independent random-`K2`+ear+
  readout draws, stream 424248, best-on-inner); N-frozen-mat = 5×3 (g0 × 3 Dirichlet(1) row-stochastic
  draws, stream 424246, best-on-inner)** — each null gets the same number of selection shots as its
  arm.
- **N-mod / N-sym / N-order budgets (stated per referee M1):** each is a TRANSFORM of A1's
  inner-selected cell (same selected g0 and η; the transform applied on top) — zero additional
  selection, disclosed as such.
- **Census ↔ K_int bootstrap (pinned order, v2.3 round-3 S2):** for each `K_int` in the grid, run the
  §1 census on the calibration seeds {900–902}; select `K_int` by the pinned metric — **max median
  certified-basin count B across calibration seeds, tie-break lower K_int** — then freeze
  `K_int → census → B → kernel` BEFORE any training. One K_int for every arm (no arm gets a private
  medium; arm-neutral — referee-confirmed). Census settle depth = 300 (pinned, §1).
- Null seed streams (pinned): N-frozen-osc inits stream **424248**; N-frozen-mat Dirichlet rows stream
  424246 (§4); census inits 424247; K2 init 424245; W_rand 424243; W_struct mask 424244; kernel
  successor sets 424242; verdict-instance draws 424249 (§1, round-4 M3).
- Inner fold selects on TRAINING sequences; outer fold scores HELD-OUT sequences never seen by any
  selection step. 2-fold cross-fit (binding reservoir precedent, `nested_cv_lift`). **No arm is pinned
  at an imported constant; no arm tunes on the score it is graded on.**
- Seeds: 101, 102, 103. Calibration/feasibility seeds: 900, 901, 902 (never graded). Leave-one-out
  verdict stability reported as in binding.

## §6 GATES (all mandatory; G0–G3 + G5 failure ⇒ VOID, not FAIL; G4 emits its own reported token)

- **G1a — driven-process learnability (v2, non-triviality-proof per referee F1):** on the §1b driven
  stream, BOTH: (i) realized transition rate `P(b_{t+1} ≠ b_t) ∈ [0.3, 0.95]` (the identity-map
  degeneracy is excluded by construction and VERIFIED here), and (ii) a logistic-regression reference
  (b_t one-hot → b_{t+1}) beats unigram chance (`unigram_cache_baseline:486` idiom) by ≥ 0.15,
  **scored over all macro-steps AND separately over transition events only** — the
  conditional-on-transition score must also clear its own unigram by ≥ 0.10 (so the reference cannot
  pass by predicting stay-events).
- **G1b — substrate steerability (oracle, bypasses W):** a direct soft-clamp oracle toward the target
  basin's anchors must realize ≥ `chance_hop + 0.35` of prescribed hops at test config, where
  `chance_hop` = A0's rate (expected ≈ 0). If even clamping cannot cross the separatrices, no overlay
  verdict is meaningful → `VEHICLE-INFEASIBLE-STEERING`.
- **G1c — WIRE expressivity (new per referee S2):** feed the ORACLE next-basin distribution (one-hot on
  the prescribed hop) through the frozen W → `g_ij` → actuate: must realize ≥ `chance_hop + 0.35` on
  the calibration seeds. This certifies W can EXPRESS a steering pattern independent of any learning.
  Fails on `W_rand` → the pinned `W_struct` fallback fires (logged, §2); fails on BOTH → `VOID(wire)`.
- **G2 — pre-cert at verdict scale:** a PLANTED hand-built `g_ij` known to drive A→B must be DETECTED
  by the trajectory-consistency ruler and a null (g=0) REJECTED, at exact verdict scale.
- **G3 — no-backprop-through-N1 certification (RESTATED per v2.2 amendment — the v2.1 cosine was
  VACUOUS in this rig):** training is OPEN-LOOP (§1b: overlay off), so N1's state does not depend on
  N2's parameters AT ALL during the training window — the through-N1 costate w.r.t. N2's parameters is
  identically zero BY ARCHITECTURE, and a cosine against it is undefined, not informative. G3 is
  therefore certified structurally, in two parts: **(a) architectural-absence proof** — one paragraph
  in the results JSON stating the open-loop dataflow (N1 → labels → N2; no reverse edge), PLUS a
  code-level ASSERTION audited by the rig: N2's update function consumes ONLY
  `{θ_N2 free/nudged local statistics, b_t, b_{t+1}}` — any additional input (in particular any
  function of N1's continuous state θ_N1) is a hard failure ⇒ VOID(instrument). **(b) the cosine
  machinery is SCOPED to future closed-loop variants** (where the trap becomes live): if ever run, the
  shared coordinate space is N2's PARAMETER space (K2 ⊕ ear ⊕ readout vectorized), the through-N1
  costate uses the softmin surrogate (τ_soft = 0.1) with the ε = 1e-8 structurally-absent-⇒-PASS rule
  (re-referee M3), and cos < 0.9 is required. NOTE (frozen understanding):
  `cos(EP-credit, BPTT-through-N2's-own-settle) ≈ 1 is EXPECTED and CORRECT` — EP is the exact
  gradient of N2's own energy; that identity is NOT the trap and is not gated.
- **G0 — learner certification (v2.2, new; sign convention pinned v2.3 per round-3 M2):** per-block
  FD-vs-EP gradchecks at training depth — mouth ≥ 0.999; ear and K2: **|cos| ≥ 0.85 with STABLE sign
  across probes; a stably NEGATIVE cosine is handled by the house `EAR_GRAD_SIGN` precedent
  (`ear_mouth_training.py:385-398`): a disclosed sign-calibration constant, applied once and recorded
  in the results JSON — never a silent flip** — plus the K2 symmetry assertion. Any failure ⇒
  VOID(instrument) before any arm is scored.
- **G4 — chaos/criticality sweep (the untested door):** at each g0, N1's two-trajectory FTLE proxy +
  marginality certificate (`active_exploration_routing.py:642-654` machinery). Report the (steering,
  chaos, criticality) triple per g0 — the LM-25/WORLD_I dichotomy on a structured drive. No window →
  token `NO-WINDOW` (the pre-registered expected outcome under the prior).
- **G5 — both-way reachability trace** printed before `--run` (`reachability_trace:548` idiom).

## §7 RULER (frozen)

**TRAJECTORY-CONSISTENCY only:** fraction of prescribed hops realized. **Actuation cadence (pinned per
re-referee M2; checkpoint re-pinned per round-4 S1 — a label decoded UNDER DRIVE can be an elastic
TILT, a drive-displaced equilibrium past the decode boundary that never entered the target basin):**
at hop start, read `b_t` from the settled DRIVE-OFF state, compute the arm's drive ONCE, hold it
constant for **exactly `N_HOP_SETTLE = 300` actuated settle steps** (binding `N_SETTLE_VERDICT=300`
precedent), then **switch the drive OFF, free-re-settle for 300 steps, and decode.** Hop k is REALIZED
iff the DRIVE-OFF settled label equals the prescribed basin — "hop" means ENTERED THE BASIN by
construction (re-aligning the ruler with §1b's separatrix claim); the next hop's ear reads this same
drive-off label. G2's planted pattern is certified against this same drive-off ruler. A state that never leaves basin A scores 0 on that hop. `L_seq = 3` hops per sequence,
**`N_seq = 48` held-out T-sampled sequences per seed/fold** (`n_eff = N_seq = 48` — hops within a
sequence are correlated, a missed early hop dooms later ones, so sequences are the independent unit;
the "both hop directions" clause of v2.0 is DELETED per re-referee S1 — T is directed and reverse hops
may have no support; direction-pair diagnostics live in §9).

**The statistical unit is the PAIRED per-sequence contrast (v2.2 amendment — v2.1's frozen 3q = 0.217
was a single-arm binomial quantity misapplied to arm DIFFERENCES):** within a seed/fold, every arm and
its null score the SAME 48 prescriptions from the SAME initial conditions (pinned pairing). Define
`d_s = score_arm(s) − score_null(s)` per sequence; the comparison statistic is `mean(d_s)` with paired
standard error `q_pair = sd(d_s)/√48` estimated from the data. **Margin = max(0.10, 3·q_pair)**;
`|mean(d_s)| < 3·q_pair` is **UNRESOLVED, not NULL** (E1). The single-arm quantum (q = 0.0722 at
p = 0.5) is retained ONLY for reporting single-arm rates against fixed references (A0 floor, oracle
gates), never for arm-vs-arm tokens. NEVER retrieval accuracy (the metric-shape trap, HANDOFF §6.4).

## §8 FROZEN TOKENS (both-way; emitted only if all gates pass)

- **T1 per learned arm (A1, A2) — against its OWN untrained null (v2.2):** `STEERS` iff the paired
  contrast vs its matched null (A1 vs N-frozen-osc; A2 vs N-frozen-mat) has
  `mean(d_s) ≥ max(0.10, 3·q_pair)` in 3/3 seeds (leave-one-out stable); `NO-STEER` iff
  `mean(d_s) ≤ q_pair` in 3/3; else `UNRESOLVED`.
- **T2 mechanism sub-tokens (only for a STEERS arm):** vs N-mod / N-sym / N-order at the same margin —
  `OBJECTIVE-CARRIES` / `DIRECTION-CARRIES` / `ORDER-CARRIES`, each both-way.
- **T3 head-to-head (only if ≥ 1 arm STEERS):** on the paired A1-vs-A2 contrast over the same
  held-out prescriptions/inits: `N2-EARNS-PHYSICS` iff `mean(d_s) ≥ max(0.10, 3·q_pair)` in 3/3 seeds;
  `MATRIX-WINS` mirror; `OSCILLATOR-DECORATIVE` iff `|mean(d_s)| < 3·q_pair` in 3/3 (a TIE IS A
  FINDING — reported as such, OVERLAY §6). **Honesty note (re-referee M6):** with ~400
  observations of a small-B chain, A2's TD matrix sits near its estimation ceiling, so
  `N2-EARNS-PHYSICS` is physically near-unreachable ON THIS TOY even though code-reachable — the
  decisive branches here are `MATRIX-WINS` vs `OSCILLATOR-DECORATIVE`; the axes on which N2 could earn
  (scale, noise-robustness, generalization) are the §9 deferred follow-ups.
- **T4 the door:** `WINDOW-EXISTS(g0 range)` / `NO-WINDOW` from G4, independent of T1.
- **VOID conditions (v2.3 list):** census fails everywhere → `VEHICLE-INFEASIBLE-MULTISTABILITY`;
  train OTHER-rate > 0.15 → `VOID(census-inadequate)`; G0 fail → `VOID(instrument)`; G1a fail →
  `VEHICLE-INFEASIBLE-PREDICTION`; G1b fail → `VEHICLE-INFEASIBLE-STEERING`; G1c double-fail →
  `VOID(wire)`; G2/G3/G5 fail → `VOID(instrument)`. A VOID fires a FRESH-vehicle follow-up, never a
  re-run of this config sold as a verdict.

## §9 WHAT THIS DOES NOT TEST (scope, stated now — incl. referee M4)

**Load-bearing assumption made explicit (referee M4):** this rig assumes the DRIVEN process of §1b has
a non-degenerate, learnable transition structure at the quenched T=0 op-point — established only if
G1a (with its v2 non-triviality clauses) passes; otherwise the verdict is `VEHICLE-INFEASIBLE-
PREDICTION`, not NO-STEER. Also untested: living-K N1 (quenched) · closed-loop co-adaptation (overlay
OFF during training; the moving-target MDP is the §2.3 named risk, deferred) · **goal-CONDITIONED
steering (re-referee S1: the arms are prescription-blind; giving an arm the target as input is the
named follow-up)** · reverse-direction hops (T is directed; the deleted "both directions" clause
returns only as a reported diagnostic on hop-pairs where T contains both) · reward-shaped steering
(pure self-supervised SR only) · the engine's Mechanism A · scale beyond the binding toy · A9′-scheduled
offline replay (online observation only; replay = the OVERLAY §2.4 follow-up) · any mouth/readout claim.
Residual disclosed shift (re-referee M2): at test, `b_t` arrives via the arm's own drive rather than
the stream — hold-per-hop cadence keeps the ear on settled labels, but the state DISTRIBUTION differs
from training; this is inherent to actuated testing and is disclosed, not gated. **v2.2 additions:**
the DISCOUNTED (γ > 0) successor representation — both arms here train the γ = 0 one-step kernel at a
matched objective; discounted-occupancy variants of BOTH arms are the follow-up. And the G3 cosine
check is scoped OUT of this rig (open-loop training makes the through-N1 path structurally absent);
it becomes live, with its pinned coordinate space, only in a closed-loop follow-up.

## §10 EXECUTION

Builder implements `experiments/ep_kuramoto/n2_steering.py` (+ `_results.json`, `_results_smoke.json`),
reusing §1/§2 machinery by import or faithful port (cite source lines in code). Smoke ≤ 5 min; verdict
checkpoint/resume-safe. The rig refuses `--run` until this doc's gate-commit is clean. Opus
FATAL-capable referee reviews the BUILT rig against this doc before the gate-commit that arms `--run`.
Verdict fires via `nohup` against the gate commit.

**Census-pilot-first sequencing (round-4 M4, mandatory):** the builder implements and runs the CENSUS
PILOT (census + K_int bootstrap on the calibration seeds) FIRST, and reports the per-K_int B
distribution and occupancy histogram BEFORE building the arm/null machinery — the ≥4-diverse-defect-
basins question is the campaign's live feasibility risk and must be answered at minimum build cost.
**`N_census = 64` is FROZEN against adaptive inflation:** re-rolling a failed census until B ≥ 4 is
tuning the instrument on its outcome — the `VEHICLE-INFEASIBLE-MULTISTABILITY` VOID must fire instead.

## §11 REFEREE RECORD

v1: FATAL (F1 vehicle-degeneracy — T=0 flip rate 0; plus S1 adjoint-window, S2 wire-gate, M1–M4),
transcript `docs/referee_transcripts/N2_PREREG_REFEREE_2026-07-10.md`. v2.0: F1 closed by §1b; the six
v1 punches folded. **v2 re-referee (same opus referee, round 2): PASS-WITH-PUNCHES** — F1 closure
confirmed ("no architectural redesign needed"); freeze-blockers S1 (prescription-blind arms → Q1
re-worded goal-blind, T-sampled generator pinned, both-directions clause deleted), S2 (offset-free
actuation could not select codeword basins → the spine's frozen `φ_ij` channel restored), S3 (wire
input contradictory → pinned `W: Δ^B → (g_ij, φ_ij)` for every arm and gate); pins M1 (label = band
tuple, gen_G1 inverted-uniqueness, B enumerated pre-training), M2 (hold-per-hop cadence), M3 (G3
soft-decode surrogate + ε-pass rule), M4 (calibration battery checks G1a's windows), M5 (N-frozen fully
untrained incl. ear/readout; seed streams 424242/424243/424244 separated), M6 (q pinned at p=0.5 →
3q = 0.217; T3 near-unreachability of N2-EARNS on this toy stated). **All folded in this v2.1 text
(round-2 transcript appended to the same transcript file). This is the FROZEN version at gate-commit.**

## §12 v2.2 AMENDMENT RECORD (2026-07-11, pre-fire — trigger: Michael's four-seam review)

Michael reviewed frozen v2.1 and held the fire on four seams; all four confirmed against disk and
folded IN PLACE above (this section is the changelog; the v2.1 text is in git at the prior gate-commit).

1. **K2 learner was unspecified** — the cited `train_ear_mouth:401` holds K FIXED (verified); v2.1's
   "K2 + ear + readout train" cited machinery that does not train K2. → §2 now pins the Kuramoto-EP
   coupling rule (ΔK2 from the free/nudged cos contrast), symmetry assertion, init (seed 424245),
   parameter partition, n_settle_N2 = 40, and the new gate **G0** (per-block gradcheck incl. K2 ≥ 0.85
   sign-stable).
2. **Q2 compared mismatched objectives and mismatched nulls** — v2.1's A2 was an unpinned "SR/TD
   bootstrap" (γ unpinned = a different target than A1's one-step CE), and A2 had no untrained-matrix
   null. → §3 pins A2 = γ=0 one-step kernel estimation (matched objective; discounted SR = §9
   follow-up); §4 splits the strongest null per arm (**N-frozen-osc** for A1, **N-frozen-mat** =
   Dirichlet rows, seed 424246, 3 draws for A2); §8 T1 scores each arm against its OWN null.
3. **The basin vehicle was not specified by the cited code** — `uniqueness_report:392` brute-force
   counts CSP solutions, no settles, no stability test (verified). → §1 pins the DYNAMICAL BASIN
   CENSUS (64 seeded free settles, occupancy ≥ 2, 8/8 perturbation-stability at σ = 0.05 rad, B =
   certified count, B ≥ 4 to qualify; uniqueness_report demoted to prefilter).
4. **Two rulers were operationally incomplete** — (a) G3's cosine was VACUOUS here: open-loop training
   ⇒ N1 never depends on N2's parameters ⇒ the through-N1 costate is identically zero. → G3 restated
   as structural certification (architectural-absence statement + code-level input-whitelist
   assertion), cosine machinery scoped to closed-loop follow-ups with its coordinate space (N2
   parameter space) pinned. (b) The frozen 3q = 0.217 was a single-arm binomial quantity used for arm
   DIFFERENCES. → §7 pins the PAIRED per-sequence contrast (same prescriptions + same inits across
   arms; margin = max(0.10, 3·q_pair), q_pair = sd(d_s)/√48); the single-arm quantum survives only for
   single-arm-vs-fixed-reference reporting.

Re-freeze at the v2.2 gate-commit; the rig's `--run` gate must reference the v2.2 commit or later.

## §12b v2.3 AMENDMENT RECORD (2026-07-11 — trigger: round-3 referee FATAL on the v2.2 census)

Round-3 referee (same opus referee, adjudicating the v2.2 amendment) confirmed all four v2.2 premises
on disk, verified the K2 rule's sign/form against the FiniteTempEP convention, passed the Q2
matched-objective and both ruler restatements — and returned **FATAL on the basin vehicle**: the v2.2
census was degenerate both ways (clamped: `gen_G1` anchored cores are unique ⇒ the ≥4-CSP prefilter
passes ZERO instances; unclamped: the difference-only energy has exact global U(1) symmetry ⇒ the
"basins" were decode-slices of one energy-flat gauge orbit, and an asymmetric drive can slide between
labels by pure net torque with no separatrix crossed — Q1/G1b/G1c/G2 all contaminated by the zero-mode
artifact channel). Folds in v2.3: §1 census redesigned (permanent hard-clamped reference band `E`
breaks U(1) for the whole rig; CSP prefilter dropped — the dynamical census alone defines B over
frustrated/defect minima; barrier-separation ridge probe `ε_barrier` added to certification;
`VEHICLE-INFEASIBLE-MULTISTABILITY` named). S1 → open-set OTHER-class handling (B+1 classes, gated
OTHER-rate ≤ 0.15, nearest-certified test ear, actuation restricted to certified). S2 → census↔K_int
bootstrap order + pinned selection metric (max median B, tie-break lower K_int) + census depth 300.
M1 → K2 estimator pinned CENTERED (±β)/(2β). M2 → G0 sign gate = |cos| ≥ 0.85 stable-sign with the
disclosed EAR_GRAD_SIGN calibration precedent. M3 → five cross-reference repairs (§0 Q2 wording, §4
per-arm-null footer + generic T2 transforms, §5 null budget enumeration + N-frozen-osc stream 424248,
§8 VOID list incl. G0 + census tokens, §6 header G4 scope). Re-freeze at the v2.3 gate-commit; the
rig's `--run` gate must reference the v2.3 commit or later.

## §12c v2.4 AMENDMENT RECORD (2026-07-11 — trigger: round-4 referee PASS-WITH-PUNCHES on the v2.3 census redesign; FINAL FREEZE)

Round-4 (same referee, census-scope only) confirmed the v2.3 architecture — clamp genuinely breaks
U(1) and kills the net-torque slide; dynamical census is the right object; ridge probe geometrically
one-sided in the safe direction (false-merge impossible; false-separate the disclosed residual);
bootstrap order sound; VOID tokens honest; all v2.3 cross-reference repairs verified landed — and
returned six punches, all folded verbatim here: **S1** the driven-state checkpoint could score elastic
TILTS as hops → §7 re-pinned: after the 300 actuated steps, drive OFF + free re-settle 300 + decode;
hop = ENTERED THE BASIN; ear reads the drive-off label; G2 certified against the same drive-off ruler.
**S2** `ε_barrier = 0.05·|E_endpoint|` was intensive-vs-extensive broken (would merge everything and
spuriously VOID) → re-pinned `ε_barrier = 0.25·K_int` vs the higher-energy endpoint. **M1** wrapped
per-site interpolation, scaffold-only probe energy, probe/stability depths stated, one-sidedness
disclosure. **M2** OTHER is TARGET-only; input side maps uncertified → nearest certified (train AND
test, both arms; ear rows B, A2 = B×(B+1)); 0.15 stated as frozen convention. **M3** one instance per
verdict seed (stream 424249); census RE-RUN per verdict instance at frozen K_int; per-seed B sizing.
**M4** census-pilot-first sequencing mandated in §10; N_census=64 frozen against adaptive re-rolls.
Round-4's own words: "Nothing here requires another redesign." **v2.4 = the FROZEN verdict text**;
the rig's `--run` gate must reference the v2.4 commit or later. Remaining pipeline: builder finishes
against v2.4 → census pilot report → built-rig FATAL-capable referee → arm `--run` → fire.

## §13 v3 VEHICLE AMENDMENT — **PROPOSED, NOT IN FORCE** (2026-07-11; freezes only AFTER the v2.4 verdict formally lands)

**Trigger:** the §10 census pilot measured the gen_G1 CHAIN vehicle infeasible (median certified-B < 4
at every K_int; ceiling confirmed under 16× oversampling; artifact `n2_steering_census_pilot.json`,
commit 5a8a975). The v2.4 verdict — expected `VEHICLE-INFEASIBLE-MULTISTABILITY` — fires unchanged
against the frozen v2.4 text; NOTHING in this section alters it. Per §8, a VOID fires a fresh-vehicle
follow-up; this section is that follow-up, PROPOSED pending referee + the formal v2.4 token.

**Vehicle-selection evidence (disclosed scouting — `n2_vehicle_scout.py` + results JSON, committed
5a8a975):** the v2.4 census procedure reproduced EXACTLY (N=64, depth 300, occ ≥ 2, 8/8 stability,
ridge 0.25·K_int vs higher endpoint), only the instance family changed, on scout seeds {930–932} /
init stream 424250 (disjoint from every pinned stream). Physics ground for the family change (not
fishing): trees have no frustration — chain constraints propagate uniquely from the clamp, so defect
diversity is structurally poor; a RING whose constraint deltas sum to `w ≢ 0 (mod M)` is unsatisfiable
by the loop-sum obstruction, and every placement of the violated edge propagates a DISTINCT decodable
value tuple = a barrier-separated basin. Scout result: at `w = 2`, median certified-B = 6/6/7 for
n_ring = 4/5/6 at K_int = 0.3 (per-seed B = [5,7,6] at n_ring=5; barrier margins 1.9–14.7 vs
ε = 0.075; occupancy well-spread, top basins 8–14/64; the ridge probe correctly merged one genuinely
flat-connected pair). No within-family re-rolls occurred.

**The v3 vehicle (the ONLY change to the frozen design):** §1's instance family becomes the frustrated
cycle `gen_cycle(n_ring, w=2)`: vars `[E, V1..Vn]`, `clamp = {E: 0}` (the same v2.4 hard reference),
cons = `(E,V1,0)` attachment + ring `(V1,V2,0) … (V_{n-1},V_n,0), (V_n,V1,2)` (loop-sum = 2 mod 5).
`n_ring` drawn per verdict seed uniformly from {4, 5, 6} on the pinned instance stream 424249. Every
other pinned object — arms, nulls, wire, gates G0–G5, statistics, budgets, seeds, tokens — is
UNCHANGED.

**Blind re-certification (mandatory):** the §5 census↔K_int bootstrap re-runs on FRESH calibration
seeds **{910, 911, 912}** — disjoint from the chain pilot's {900–902} AND the scout's {930–932}. The
scout's K_int=0.3 finding is EVIDENCE, not a selection: the bootstrap alone selects K_int, blind. If
the fresh-seed census returns feasible=False, the token is `VEHICLE-INFEASIBLE-MULTISTABILITY(v3)` and
the vehicle question escalates to Michael — no third family without a design review. `g_in`
calibration (§1b) likewise re-runs on {910–912}.

**Noted for the synthesis (not a claim):** basin DIVERSITY peaks at weak medium (K_int=0.3) while the
binding-LIFT peaked at intermediate (0.9) — multistability is another function living in its own phase
(the multi-phase map, STATE synthesis). If the blind bootstrap lands at 0.3, all gates (incl. G4's
chaos/criticality sweep) run at that op point as specced.
