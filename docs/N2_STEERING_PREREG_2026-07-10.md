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
  matched abstract-rule arm (SR/TD matrix, same interface, same budget) on held-out sequences? If they
  tie, the oscillator realization is DECORATIVE and we say so (OVERLAY §6).

Q2 is only adjudicated if at least one learned arm passes Q1 (no head-to-head between two failures).

## §1 SUBSTRATE N1 + BASIN LABELER (reuse, quenched)

- **N1** = the `binding_by_relaxation.py` torus scaffold (`build_scaffold:442`, `settle_offset:467`),
  the substrate of BINDING-SURVIVES-RESERVOIR (fc7ed0d). K_int selected per §5 from
  `K_INT_GRID = [0.3, 0.9, 1.5, 3.0]` (`binding_by_relaxation.py:1303`).
- **Basin label (pinned per re-referee M1):** `b ∈ π₀` = the TUPLE of `decode_band:218` values over
  the instance's designated free bands under free settle (`codeword:204` codebook). Instance family:
  `gen_G1:606` instances with the uniqueness filter INVERTED (≥ 4 distinct stable settled labels
  reachable from varied inits; `uniqueness_report:392`). B = the ENUMERATED realized-label count per
  instance, fixed BEFORE any training (expected range 4–12); N2's ear one-hot dim = B; A2's matrix is
  B×B; the §1b kernel is defined over these B labels.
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
- **Learning (certified law, self-supervised):** `K2` + ear + readout train by the EP two-settle
  contrast (`ep_grad_closed:255`, `ear_two_settle_grad:395`, `train_ear_mouth:401` machinery) on
  next-basin prediction: loss = cross-entropy of N2's Gibbs readout against the OBSERVED `b_{t+1}` of
  the driven process (§1b). The target is an external observed label — nothing backprops through N1's
  settle. Everything that LEARNS is in-energy for its own network (OVERLAY §6 crux).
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

- **A2** = reward-free SR/TD matrix `M(b,b')` over the same labels, one-step bootstrap (OVERLAY §2.3),
  trained on the SAME observed `(b_t, b_{t+1})` stream, actuating its NORMALIZED TD row (a Δ^B
  distribution — the S3-pinned wire interface) through the SAME frozen W. Parameter counts reported
  (B×B vs N2's trainable dof); same g0 grid, same selection budget (§5).
- The engine's Mechanism-A buffer (made live 2026-07-10) is A2's engine-side cousin; NOT tested here
  (rig is standalone numpy/scipy per AGENT.md §7).

## §4 CONTROL ARMS + NULLS (every one must be able to WIN)

| arm | what it kills if it wins |
|---|---|
| **A0** stream off, no overlay | the do-nothing floor (expected ≈ 0 hops at T=0 — reported honestly) |
| **N-frozen** — FULLY UNTRAINED N2: untrained K2 + untrained ear + untrained readout, all fresh seed-pinned inits (re-referee M5 — never A1's trained ear), same W, same g0 sweep, matched budget (§5) | **THE STRONGEST NULL (§0.2):** if random-N2 drive steers equally, LEARNING is decorative — only drive-injection matters |
| **N-mod** — N2 trained on SHUFFLED targets (b_{t+1} permuted within stream) | the prediction OBJECTIVE matters |
| **N-sym** — trained A1, gains symmetrized `g_ij ← (g_ij+g_ji)/2`, offsets φ kept | DIRECTION carries: with symmetric g the drive is −∇(shifted-XY) = IN-energy (§2 note) — this null isolates the out-of-energy directed component |
| **N-order** — trained A1, visit sequence time-shuffled before training | temporal ORDER (the SR content) matters, not co-occurrence |

Primary comparison per learned arm: **arm vs N-frozen** at margin. N-mod/N-sym/N-order adjudicate the
mechanism decomposition (scoped sub-tokens, both-way).

## §5 SELECTION BUDGETS (PRIME DIRECTIVE — symmetric, nested, stated before the run)

- Grids: `g0 ∈ {0.05, 0.1, 0.2, 0.4, 0.8}` · `η_learn ∈ {0.02, 0.05, 0.1}` (A1: EP rate; A2: TD rate).
  **Budget cardinality MATCHED at 15 cells per arm (referee M1):** A1 = 5×3 (g0×η); A2 = 5×3 (g0×η);
  **N-frozen = 5×3 (g0 × 3 independent random-`K2` draws, best-on-inner)** — the null gets the same
  number of selection shots.
- **N-mod / N-sym / N-order budgets (stated per referee M1):** each is a TRANSFORM of A1's
  inner-selected cell (same selected g0 and η; the transform applied on top) — zero additional
  selection, disclosed as such.
- N1 `K_int ∈ K_INT_GRID` selected ONCE by A0-free multistability quality on inner folds, then fixed
  for every arm (no arm gets a private medium; arm-neutral — referee-confirmed).
- Inner fold selects on TRAINING sequences; outer fold scores HELD-OUT sequences never seen by any
  selection step. 2-fold cross-fit (binding reservoir precedent, `nested_cv_lift`). **No arm is pinned
  at an imported constant; no arm tunes on the score it is graded on.**
- Seeds: 101, 102, 103. Calibration/feasibility seeds: 900, 901, 902 (never graded). Leave-one-out
  verdict stability reported as in binding.

## §6 GATES (all mandatory; any failure ⇒ VOID, not FAIL)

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
- **G3 — adjoint-identity (re-specified per referee S1; degenerate case pinned per re-referee M3):**
  compare N2's actual EP credit signal against the reverse-costate computed **through N1's settle**
  (the forbidden path, the `TOPOLOGICAL_ELIGIBILITY_TRACE` trap): cos must be < 0.9 over the same
  training window. The through-N1 costate is computed on a DIFFERENTIABLE SURROGATE of the decode
  (softmin over codeword costs at pinned temperature τ_soft = 0.1) since the hard argmin has zero
  gradient a.e.; if the surrogate costate norm < ε = 1e-8, the forbidden path is STRUCTURALLY ABSENT
  and G3 PASSES (record the norm — a NaN cosine against a zero vector is a pass condition, never a
  VOID). NOTE (frozen understanding): `cos(EP-credit, BPTT-through-N2's-own-settle) ≈ 1 is EXPECTED
  and CORRECT` — EP is the exact gradient of N2's own energy; that identity is NOT the trap and is
  not gated.
- **G4 — chaos/criticality sweep (the untested door):** at each g0, N1's two-trajectory FTLE proxy +
  marginality certificate (`active_exploration_routing.py:642-654` machinery). Report the (steering,
  chaos, criticality) triple per g0 — the LM-25/WORLD_I dichotomy on a structured drive. No window →
  token `NO-WINDOW` (the pre-registered expected outcome under the prior).
- **G5 — both-way reachability trace** printed before `--run` (`reachability_trace:548` idiom).

## §7 RULER (frozen)

**TRAJECTORY-CONSISTENCY only:** fraction of prescribed hops realized. **Actuation cadence (pinned per
re-referee M2, hold-per-hop):** at hop start, read `b_t` from the SETTLED state (the training
distribution — never mid-transit flicker), compute the arm's drive ONCE, hold it constant for
**exactly `N_HOP_SETTLE = 300` actuated settle steps** (binding `N_SETTLE_VERDICT=300` precedent),
re-read at the checkpoint. Hop k is REALIZED iff the π₀ label at the checkpoint equals the prescribed
basin. A state that never leaves basin A scores 0 on that hop. `L_seq = 3` hops per sequence,
**`N_seq = 48` held-out T-sampled sequences per seed/fold** (`n_eff = N_seq = 48` — hops within a
sequence are correlated, a missed early hop dooms later ones, so sequences are the independent unit;
the "both hop directions" clause of v2.0 is DELETED per re-referee S1 — T is directed and reverse hops
may have no support; direction-pair diagnostics live in §9). Quantum pinned at the conservative
`p = 0.5` (re-referee M6): **q = 0.0722, 3q = 0.217 — the frozen numeric margin floor.** Any margin
below `3q` is **UNRESOLVED, not NULL** (E1). NEVER retrieval accuracy (the metric-shape trap,
HANDOFF §6.4).

## §8 FROZEN TOKENS (both-way; emitted only if all gates pass)

- **T1 per learned arm (A1, A2):** `STEERS` iff outer-fold hop-consistency beats **N-frozen** by
  `≥ max(0.10, 3q)` in 3/3 seeds (leave-one-out stable); `NO-STEER` iff ≤ N-frozen + q in 3/3;
  else `UNRESOLVED`.
- **T2 mechanism sub-tokens (only for a STEERS arm):** vs N-mod / N-sym / N-order at the same margin —
  `OBJECTIVE-CARRIES` / `DIRECTION-CARRIES` / `ORDER-CARRIES`, each both-way.
- **T3 head-to-head (only if ≥ 1 arm STEERS):** `N2-EARNS-PHYSICS` iff A1 beats A2 by `≥ max(0.10, 3q)`
  on held-out sequences in 3/3 seeds; `MATRIX-WINS` mirror; `OSCILLATOR-DECORATIVE` iff |A1−A2| < 3q in
  3/3 (a TIE IS A FINDING — reported as such, OVERLAY §6). **Honesty note (re-referee M6):** with ~400
  observations of a small-B chain, A2's TD matrix sits near its estimation ceiling, so
  `N2-EARNS-PHYSICS` is physically near-unreachable ON THIS TOY even though code-reachable — the
  decisive branches here are `MATRIX-WINS` vs `OSCILLATOR-DECORATIVE`; the axes on which N2 could earn
  (scale, noise-robustness, generalization) are the §9 deferred follow-ups.
- **T4 the door:** `WINDOW-EXISTS(g0 range)` / `NO-WINDOW` from G4, independent of T1.
- **VOID conditions:** G1a fail → `VEHICLE-INFEASIBLE-PREDICTION`; G1b fail →
  `VEHICLE-INFEASIBLE-STEERING`; G1c double-fail → `VOID(wire)`; G2/G3/G5 fail → `VOID(instrument)`.
  A VOID fires a FRESH-vehicle follow-up, never a re-run of this config sold as a verdict.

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
from training; this is inherent to actuated testing and is disclosed, not gated.

## §10 EXECUTION

Builder implements `experiments/ep_kuramoto/n2_steering.py` (+ `_results.json`, `_results_smoke.json`),
reusing §1/§2 machinery by import or faithful port (cite source lines in code). Smoke ≤ 5 min; verdict
checkpoint/resume-safe. The rig refuses `--run` until this doc's gate-commit is clean. Opus
FATAL-capable referee reviews the BUILT rig against this doc before the gate-commit that arms `--run`.
Verdict fires via `nohup` against the gate commit.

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
