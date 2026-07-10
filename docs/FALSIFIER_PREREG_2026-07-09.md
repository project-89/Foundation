# THE FALSIFIER — 2D-XY FINITE-SIZE-SCALING SYMMETRIC-SWEEP TRIAL — PREREGISTRATION

*Rig (implemented against THIS frozen spec, in a separate GATED session):
`experiments/ep_kuramoto/falsifier_2dxy.py` (OWN NEW file). This document is the frozen pre-registration
the verdict answers to; it is pinned BEFORE any scoring run and the rig REFUSES the verdict unless this
file is git-committed clean (`--confirm-verdict` + `prereg_committed()`, mirroring
`passive_kernel.py:1325-1342` / `w2_intervention.py:531-547,642-664`). 2026-07-09 · EP-Kuramoto track.
NO lake, NO engine, NO git write from the rig; `foundation/` is a NESTED repo — no `git add` from the
parent, the orchestrator commits. Owner owns `falsifier_2dxy.py` + this prereg.
`experiments/ep_kuramoto/passive_kernel.py` and `experiments/ep_kuramoto/edge_memory_v2.py` are a
CONCURRENT/prior workflow's — READ-ONLY; this rig REPRODUCES or IMPORTS their machinery self-contained
with `file:line` citations rather than silently forking, exactly as `w2_intervention.py` reproduced
`rolling_ep.py`'s substrate and `passive_kernel.py` reproduced `binding_by_relaxation.py`'s task grammar.
Every `file:line` citation below was opened THIS session before being cited (INTEGRITY SCAR — never cite
unread).*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three, no `sorry`] · `PROVEN-PAPER` ·
`DERIVED` [algebra/logic shown] · `MEASURED` [frozen token + sha] · `CARRIED` [imported/published/standard]
· `HYPOTHESIS` [what this rig tests] · `REFUTED`.

**Standing context this rig answers to (`docs/SWEEP_RECONCILIATION_2026-07-09.md` §6, `docs/
ADVERSARIAL_AUDIT_2026-07-09.md` §4/§5#2).** SWEEP_RECONCILIATION names this rig "the single
highest-leverage experiment": a 2D-XY lattice with finite-size scaling, running the passive-kernel joint-CSP
task with a SYMMETRIC nested-CV sweep of medium coupling K, for BOTH the structured-lattice arm and the
random-reservoir arm, with the 2/π point marked. ADVERSARIAL_AUDIT's F-SCHEDULE addition (§4): "the
falsifier as currently specified... still tests 'optimum near 2/π' — a phase-multiplexed schedule arm
should be added before the falsifier is trusted to have tested the doctrine's strongest surviving form."
This document freezes BOTH.

---

## §0 THE CHARGE, at full strength, and the two confounds it must resolve

### 0.1 What is at stake

`passive_kernel.py`'s HEADROOM verdict (SWEEP_RECONCILIATION D1) measured `J0=0.379` (our lattice) `<
J3=0.854` (a swept random reservoir) — the flagship negative "PHYSICS-DECORATIVE" (our coupled-oscillator
physics buys nothing a generic reservoir doesn't). SWEEP_RECONCILIATION's audit down-tiers the
INTERPRETATION (not the raw fact) as **ARTIFACT**, for two independently verified reasons:

- **D1 — asymmetric selection budget.** `passive_kernel.py:1674-1678`: N3's spectral radius `rho` is SWEPT
  over `[0.6,0.9,1.1,1.3]` and the BEST value is reported (`best_rho = max(n3_sweep, key=... J)`) — selected
  AND scored on the SAME held-out set (`g2_te`). N0 is PINNED at `K_CRIT=0.90` (`passive_kernel.py:477`) for
  every seed, never swept. This is not a physics comparison; it is "an unswept arm vs a best-of-4
  selected-on-test arm."
- **D2 — wrong-object "critical."** `passive_kernel.py:624` (`medium_bonds`) builds an ALL-POSITIVE
  (`np.abs(B)`) heterogeneous ferromagnetic torus at `K_int=0.90` — this is deep in the ORDERED phase
  (`r≈0.999` per `W2_DIAGNOSIS §5`), not at criticality. The `K_CRIT=0.90` label is inherited verbatim from
  `routing_check.py:83`, which is a DIFFERENT (input→reservoir) substrate — a SAME-VALUE-WRONG-OBJECT
  import. **Consequence: `passive_kernel.py`'s all-to-all lattice has no real critical point to be "near" in
  the first place** — the Edge Law ("does computation peak near 2/π") has literally never been tested,
  because no rig before this one has built a substrate WITH a genuine BKT transition and then measured a
  computational task's optimum against it (`W2_DIAGNOSIS §5:253`, "No BKT / 2/π test exists at this scale").

### 0.2 The charge, stated so it can win

> Even on a substrate with a REAL critical point, and even with BOTH arms given an IDENTICAL, symmetric,
> nested-CV selection budget, the structured 2D-XY lattice still loses to a random reservoir — AND/OR the
> computational optimum sits nowhere near 2/π and does not approach it with size — AND/OR a schedule beats
> nothing a well-chosen constant pin doesn't already achieve. If any of these hold, the corresponding
> doctrine claim is FALSIFIED, not merely under-tested.

This rig is built so all three can lose.

---

## §1 THE SUBSTRATE — finite-T Langevin 2D-XY torus (NOT `passive_kernel.py`'s T=0 relaxation)

**Why finite-T.** `passive_kernel.py`'s `Substrate.settle` / `settle_csp` (`passive_kernel.py:182-190,
688-740`) are T=0 deterministic gradient flows to a fixed point — there is no thermal fluctuation, hence no
genuine marginal/critical REGIME on-grid (only a coupling-strength parameter with no phase transition
physics attached). This rig instead reuses `edge_memory_v2.py`'s overdamped Langevin XY sampler
(`grad_H_bonds`, `em.py:194-200`; the G4 annealed-init hardening, `anneal_lattice`, `em.py:218-228`): `dθ =
-∇H·dt + √(2D·dt)·ξ`, `D` FIXED (`D_FIXED=1.0`), `K` (equivalently `beta=K/D`) SWEPT — so a genuine
disordered → critical → ordered crossover exists on-grid for every L in the FSS ladder, which is the
precondition for "does computation peak near 2/π" being an askable question at all (per
SWEEP_RECONCILIATION §6's diagnosis of what was missing).

**Geometry.** `L × L` periodic torus (`pk._torus_neighbors`, `passive_kernel.py:605-613`, B_BAND-independent,
imported unchanged), `L ∈ {8, 16, 32}` (finite-size-scaling ladder).

**Medium (structured lattice, N0′).** Heterogeneous ferromagnetic: per-edge weight `K_int·(1 + hetero·|N(0,1)|)`,
`hetero=MEDIUM_HETERO=0.6` (verified `passive_kernel.py:480,632`), UNIT-scaled (`medium_bonds_hetero_unit`,
reproduced/parametrized from `passive_kernel.py:624-634`) so `K_int` (the swept quantity) multiplies a FIXED
per-edge quenched-disorder pattern. Heterogeneity is REQUIRED for N-B (the shuffle null) to be non-vacuous —
a uniform lattice's weight-shuffle is a no-op.

**Medium (reservoir, N3′).** Generic random signed couplings on the SAME torus edge set (matched
connectivity/degree), UNIT-scaled to spectral radius 1.0 (`reservoir_bonds_unit`, reproduced/parametrized
from `pk.random_reservoir_bonds`, `passive_kernel.py:645-661`), so the swept `rho` candidate plays the
IDENTICAL role as N0′'s swept `K_int` (both multiply a unit-scale medium during the SAME anneal-ramp
procedure) — the PRIME DIRECTIVE requires this structural symmetry, not just equal candidate counts.

**Task bonds (`K_task`, both arms, IDENTICAL).** The passive-kernel joint-CSP grammar's constraint bonds
(`K_CONS=2.0`, verified `passive_kernel.py:476`; DISJ softmax double-well, `DISJ_BETA=4.0`, verified
`passive_kernel.py:481`), reproduced parametrized by a per-L oscillators-per-variable width `B_BAND(L)` (§2)
since `passive_kernel.py` hard-codes `B_BAND=3` at module scope. Task bonds are FIXED strength throughout
every phase of every settle (never annealed/scheduled — only the MEDIUM coupling is time-varying); this is
what makes the arms differ ONLY in medium physics, never in what problem is being solved.

**Clamp.** Given slots (`E`) are a hard Dirichlet boundary: gradient zeroed AND the site value hard-reset to
its clamp target every Langevin step (a real, disclosed difference from `passive_kernel.py`'s T=0 rig, where
zero-gradient alone suffices — at finite T, noise would otherwise perturb a zero-gradient clamp site).

**Readout.** The "settled" free-slot (`P`,`R`) phase fed to the mouth is the CIRCULAR MEAN of `e^{iθ}` over
the READ portion of the settle (not a single snapshot) — the correct generalization of a T=0 fixed-point read
to a finite-T stochastic process.

**No basin-restart.** `passive_kernel.py`'s `N_RESTART=3` best-of-by-physical-energy device
(`passive_kernel.py:822,900-907`) is a T=0-specific local-minima escape hack. Finite-T Langevin with an
annealed ramp IS the escape mechanism (thermal fluctuation); restart is dropped for every arm alike
(disclosed deviation, applied symmetrically).

---

## §2 THE TASK — passive-kernel's joint-CSP (REUSED grammar), with a CAPACITY MANDATE

**REUSED, B_BAND-independent, imported unchanged from `passive_kernel.py`:** the `G2` disjunctive-joint core
and `G0` factorized control graph families (`gen_G0`/`gen_G2`, `passive_kernel.py:756-796`; DISJ genuinely
non-orderable, `g→1` by construction, `passive_kernel.py:763-787`), `satisfied`/`joint_satisfaction`/
`n_satisfied` (`:509-527`), `global_min_oracle`/`greedy_solves`/`genuinely_joint_fraction`/
`uniqueness_report` (`:530-601`), `make_instances`/`oracle_labels`/`analytic_chance` (`:803-819`).
`M_VALUES=5` symbol alphabet (verified `:473`).

**REPRODUCED, parametrized by `B_BAND(L)` (`passive_kernel.py` hard-codes `B_BAND=3` module-wide — this rig
needs a per-L value, §2.1):** the ring codebook (`phi_table`/`codeword`, reproduced from `:484-490`),
`site_map_for` (`:616-621`), `constraint_subbonds` (`:664-685`), `_init_theta_csp` (`:743-752`),
`drive_readout_theta`/N-C (`:825-853`).

### 2.1 CAPACITY MANDATE — `B_BAND(L) = round(3·L/8)`

`B_BAND` is the number of oscillators representing each CSP variable — the per-symbol representational
width. `passive_kernel.py` fixes it at 3 regardless of substrate size. This rig scales it with the lattice's
linear size (`B_BAND(8)=3, B_BAND(16)=6, B_BAND(32)=12`) so a bigger substrate is asked to carry a richer
per-symbol code rather than being tested on a fixed 3-oscillator toy problem no matter how large `L` grows —
DESIGN-CHOICE, disclosed, not silently reused from `passive_kernel.py`'s toy-scale default. Mouth DOF
`(2·B_BAND+1)·M_VALUES` therefore grows with L (35/65/125) — matched-capacity is asserted WITHIN each L
(every arm at a given L shares the SAME mouth DOF), not across L (FSS compares OPTIMA, not raw scores,
across sizes).

### 2.2 N-D — the meaning-blind / similarity-preserving distinction, re-derived for a discrete alphabet

`passive_kernel.py`'s golden-hash-vs-`m1` distinction (`golden_clamp` vs `make_maps["m1"]`,
`passive_kernel.py:224-245`) has no literal analogue for a FINITE, FULLY-ENUMERATED `M=5`-symbol alphabet: it
was designed to test held-out-SYNONYM generalization of a continuous semantic embedding, and the CSP grammar
has no synonym axis (every symbol is directly clamped by its integer value, known at train time). The
physically valid substitute, freezing BOTH the codeword table and the constraint-bond phase-rotation
mechanism CONSISTENTLY: `codeword(v) = base + 2π·(gold_a·v mod M)/M` for a UNIT multiplier `gold_a` (an
automorphism of `Z_5`; `gcd(gold_a,5)=1`). `gold_a=1` is the RING (adjacent labels adjacent in phase,
"similarity-preserving," PRIMARY for every frozen token). `gold_a=GOLD_A=2` scrambles which physical
ring-slot holds which integer label (order `0,2,4,1,3`, "meaning-blind") while remaining an EXACT
automorphism — REQUIRED so the SAME phase-rotation constraint bonds (`dp = 2π·(gold_a·off mod M)/M`,
correspondingly scaled) still correctly implement the SAME symbolic constraints. A non-affine "golden"
scramble would silently break task solvability (phase-rotation bonds can only implement constraints that
commute with the codeword map) — this is a HARD requirement, not a simplification of convenience.

N-D is a CORROBORATING check, not a primary token axis: re-score N0′/N3′'s ALREADY nested-CV-SELECTED
operating point (from the `gold_a=1` run, no re-selection) under `gold_a=GOLD_A` on the SAME outer-test
folds. Cheap (no candidate search), reported alongside the primary verdict.

### 2.3 Pre-registered headroom certificate (mirrors `passive_kernel.py` §1.3, reused machinery)

- **GENUINELY-JOINT** `g ≥ GENUINELY_JOINT_FRAC_MIN=0.30` on `G2` (via `pk.genuinely_joint_fraction`) — `G2`
  is genuinely joint BY CONSTRUCTION (`g=1.000` verified in smoke, `frac_unique=1.00`); `G0` (factorized
  control) has `g≈0`.
- **RAW-HEADROOM** — N-C (raw-drive, `drive_readout_L`, one feedforward sweep, no propagation) must sit near
  chance on `G2` (verified in smoke: `J_drive=0.000` vs `chance=0.040`, well within `DRIVE_VOID_TOL=0.15`);
  the SAME feedforward map SOLVES `G0` (drive-solvable factorized instances) by construction, so the gate is
  not a strawman that always returns chance regardless of the task.

---

## §3 THE ARMS — matched candidate count, matched fidelity schedule, matched Langevin machinery

All FIVE swept/compared processes precede the IDENTICAL EP-trained mouth (`pk.train_mouth_ep` /
`mouth_predict` / `mouth_dof` / `feat_phase` / `_standardize` / `_score_J`, imported UNCHANGED from
`passive_kernel.py:299-395,960-979`, generic over feature width — `FiniteTempEP.lean:206`
`finiteTempEP`, general `ι`/`u`). Only what PRECEDES the mouth differs.

| # | arm | medium | candidate swept | selection budget |
|---|---|---|---|---|
| **N0′** | structured 2D-XY lattice | heterogeneous ferromagnet (§1) | `K_int` over `BETA_GRID` (12 pts, §3.1) | NESTED CV (§4) |
| **N3′** | random reservoir | generic signed, unit-scaled (§1) | `rho` over `RHO_GRID` = IDENTICAL 12-pt list | NESTED CV (§4), IDENTICAL structure |
| **SCHEDULE** | structured lattice, TIME-VARYING K | write@weak(fixed) → retain@2/π(fixed) → read@`K_read` (swept) | `K_read` over `SCHEDULE_K_READ_GRID` = IDENTICAL 12-pt list | NESTED CV (§4), IDENTICAL structure |
| **N-B** | structured lattice, degree+weight-preserving SHUFFLED (`pk.shuffle_medium_bonds`, imported unchanged) | — | uses N0′'s ALREADY-SELECTED `K*` per outer fold (no separate search) | none (isolates STRUCTURE vs matched-degree random placement) |
| **N-C** | none (raw drive, one feedforward sweep) | — | none (K-independent) | none |

No medium EP-training (unlike `passive_kernel.py`'s N2/`EP-LEARNING-MATTERS` axis) — out of scope; N-B here
isolates the realized quenched-disorder PLACEMENT (topology×weight pattern), not learned-vs-random weights.

### 3.1 The frozen 12-point candidate grid — IDENTICAL for N0′, N3′, and SCHEDULE's `K_read`

```
BETA_GRID = [0.20, 0.35, 0.50, 0.6366197723675814, 0.80, 1.00, 1.05, 1.10, 1.12, 1.15, 1.60, 3.00]
```

Spans disordered (0.20) → critical (`2/π=0.6366197723675814`, EXACT) → the lattice's own bare edge region
(five points bracket `1.05–1.15`, INCLUDING `1.12`, the literature bare square-lattice BKT coupling,
Hasenbusch 2005, cited `edge_memory_v2.py:67-68`) → deep ordered (3.00). ≥10 points per the mandate (12
delivered). `RHO_GRID` and `SCHEDULE_K_READ_GRID` are the SAME 12 numbers — no arm's search space is bigger,
denser, or differently shaped than another's (the mirror-fix for `passive_kernel.py:1674-1678`'s
best-of-4-on-test asymmetry).

### 3.2 SCHEDULE — the piecewise `K_int(t)` (F-SCHEDULE, `ADVERSARIAL_AUDIT_2026-07-09.md` §4/§5#2)

`write@K_write=BETA_GRID[0]=0.20 (fixed, weakest)` for `0.20·total_steps` → `retain@K_retain=2/π=
0.6366197723675814 (fixed, the doctrine's own mid-point)` for `0.50·total_steps` → `read@K_read (SWEPT
candidate)` for `0.30·total_steps` (`SCHEDULE_FRAC=(0.20,0.50,0.30)`, frozen). `total_steps` is IDENTICAL to
the constant-K arms' total budget (fairness beyond the selection-budget requirement — every dynamics-based
arm gets the SAME total Langevin step count). Recording (for the mouth feature AND the phase certificate)
happens ONLY during the final (read) phase — after the schedule has already imprinted (write) and
consolidated (retain).
**(Fairness disclosure, referee punch P1 2026-07-09: only TOTAL steps are equalized. Const-K arms read
over n_read=200 after a full anneal+burn equilibration at their K; the SCHEDULE arm reads over
round(0.3·800)=240 steps beginning IMMEDIATELY after the retain phase, with no burn-in at K_read — a
non-equilibrated transient. The read/equilibration windows are therefore NOT equalized. Net direction is
ambiguous and small relative to the 0.08 margin, and the transient arguably HANDICAPS the schedule arm
(conservative for SCHEDULE-BEATS-BEST-PIN); disclosed rather than claimed as full fairness.)**

### 3.3 Fidelity schedule — IDENTICAL for every swept arm

`(n_anneal, n_burn, n_read)` step budgets: **COARSE** `(80,80,40)`=200 total, used ONLY for INNER-fold
candidate screening (subsampled, §4); **FULL** `(300,300,200)`=800 total, used for OUTER-fold final scoring.
Smoke uses `(6,6,4)`=16 / `(15,15,10)`=40. No arm is screened at a different fidelity than another.

---

## §4 NESTED CV — THE PRIME DIRECTIVE

**Inner fold SELECTS, outer fold SCORES, IDENTICAL structure for N0′/N3′/SCHEDULE.** For each of `N_OUTER`
outer folds (deterministic `numpy.default_rng` partition, `N_OUTER=3` at `L∈{8,16}`, `N_OUTER=2` at `L=32`
— DISCLOSED, brief-sanctioned reduction, not a differential advantage since it applies to EVERY swept arm
identically at that `L`): the outer-train partition is further split into `N_INNER=2` inner folds; each of
the 12 candidates is scored on `2·N_INNER` inner train/val settles at COARSE fidelity, subsampled to
`inner_subsample=20` training instances; the candidate with the best mean inner-validation `J` is selected;
the mouth is then RE-TRAINED at FULL fidelity on the WHOLE outer-train partition using the selected
candidate, and scored on the outer-test partition the candidate search NEVER touched. The arm's final `J` is
the mean outer-test `J` across outer folds.

**No arm is pinned by doctrine.** N0′ does NOT use `K_CRIT=0.90` or any other imported constant — its `K` is
selected exactly the way N3′'s `rho` is selected, on data the search never scores on.

---

## §5 RULERS

**PRIMARY = `J`, the joint-satisfaction rate** (`P[⋀_c satisfied(c)]` over HELD-OUT outer-test trials,
`pk._score_J`, imported unchanged) — reads ONLY (decoded free slots, fixed constraint defs), NEVER a
retrieval/argmax-over-stored-keys op (Gate A0 lineage, `passive_kernel.py` §3). Chance = `analytic_chance`
(`M^{-|free|}`).

**PHASE CERTIFICATE** (per outer-test instance, aggregated per cell): `r_mean` (bulk order-parameter
magnitude, `BULK_SAMPLE=64` non-clamp/non-task sites), `tau_e` (1/e-crossing correlation time), label ∈
{MARGINAL, ORDERED, DISORDERED}. Answers "was criticality even present" directly from the artifact (§6).

**Measurement-quantum / resolution-vs-effect gate.** `quantum(n_test) = 1/n_test`. Every frozen margin
(`MARGIN_J=0.08`) is required `≥ QUANTUM_MULT(=3) × quantum(n_test)`, checked and reported (`quanta_ok`) at
verdict scale from the ACTUAL outer-test counts (at `n_inst_pool=150`, `n_test` per fold is on the order of
40–75, giving `quantum≈0.013–0.025`, so `3×quantum≈0.04–0.075 < MARGIN_J=0.08` — the gate is expected to
clear; it is asserted from real counts, not assumed).

**Multiplicity budget.** Three token axes (physics, edge-locus, schedule) are computed ONCE each, jointly,
as a single verdict tuple — not tested sequentially with early stopping, not re-run per-L as independent
tests (the "-ACROSS-SIZES"/consistency requirement in §6 already demands agreement across all three `L`'s
for a non-tie physics token, which is the FSS-appropriate substitute for a per-L significance test). No
p-values are computed; margin-gating at `k=3` quanta is the practical multiplicity control.

---

## §6 PHASE CERTIFICATE — machinery and RESCALED thresholds (disclosed, not a silent reuse)

`edge_memory_v2.py`'s `lambda_mem`'s 1/e-crossing INTERPOLATION (`em.py:492-508`) is reused verbatim. Its
absolute-TIME thresholds (`TAU_MARG_TIME=5.0`, calibrated for `em.py`'s dedicated memory-test at
`N_RECORD=40,000` samples) are **NOT** reused — on this rig's ~200-400-sample read window they would never
fire MARGINAL (a silent same-instrument-wrong-scale bug, caught during smoke: the first-draft rig, reusing
`em.autocorr_unbiased_scalar` + `em`'s absolute thresholds, classified a synthetic tau=6 series as tau_e≈1,
i.e. FAILED to detect its own plant). Two fixes, both disclosed:

1. **Estimator**: `em.autocorr_unbiased_scalar` (deliberately UNBIASED, divides by `N-lag`) is calibrated for
   `em.py`'s long window, where the `N/(N-lag)` correction is safe; on this rig's short window it amplifies
   tail noise into spurious early 1/e-crossings. This rig uses a BIASED (divide-by-`N`) direct autocorrelation
   (`_biased_acf_scalar`) — the opposite trade (a documented, conservative UNDERESTIMATE of `tau_e`, much
   lower variance at short N), the correct trade for a short window.
2. **Thresholds**: fraction-of-window, not absolute time — `TAU_MARG_FRAC=0.06`, `TAU_BULK_FRAC=0.03`,
   calibrated (not guessed) against the biased estimator's own measured behavior on synthetic AR(1) plants
   (a synthetic series with relaxation time far exceeding the window still reads `tau_e ≈ 0.08·n_read` — the
   estimator's own attenuation ceiling; `TAU_MARG_FRAC=0.06` sits safely below that ceiling and above the
   fast-plant's measured `tau_e ≈ 0.01·n_read`, verified in the pre-cert, §7).

`R_ORDER_THRESH=0.40` (bulk `|⟨e^{iθ}⟩|`, when not MARGINAL) separates ORDERED from DISORDERED.
DESIGN-CHOICE tier — this is a QUALITATIVE "was a marginal/slow-relaxing regime present" certificate, not a
Weber-Minnhagen multi-size helicity FSS locating the universal jump to high precision (`edge_memory_v2.py`'s
own, separate, much longer-running program). Scope: answers "was criticality even present" per cell; does
NOT re-derive the BKT jump location independently.

---

## §7 ANTI-PPL METRIC PRE-CERT — two-sided, hard-gated first, at verdict scale

Mirrors `passive_kernel.py` §4 (`w2_intervention.py:385-419,575-594` idiom). Runs BEFORE any arm is scored;
FAIL aborts to VOID.

- **J-ruler**: planted signal (codeword + jitter=0.20 in the free bands) must DETECT (`J ≥ chance +
  PRECERT_J_MARGIN=0.25`); planted null (random bands) must REJECT (`|J - chance| ≤
  PRECERT_NULL_J_TOL=0.10`). Verified in smoke: `detect_J=1.000`, `reject_J=0.033` vs `chance=0.040`.
- **Phase-certificate ruler**: ALWAYS run at a FIXED `PRECERT_PHASE_N_READ=150` window regardless of
  smoke/verdict production scale (`passive_kernel.py`'s "precert ALWAYS at VERDICT scale" idiom) — a slow
  synthetic (true relaxation time `1.5×` the window, ensemble-averaged over `PRECERT_PHASE_N_REPS=24`
  independent draws to control single-draw ACF variance, mimicking the real signal's own
  `BULK_SAMPLE`-site spatial averaging) must read MARGINAL; a fast synthetic (`0.01×` the window) must NOT.
  Verified in smoke: slow→MARGINAL (detect), fast→NOT-MARGINAL (reject).
- **EP gradcheck** (both-way, `pk.gradcheck_mouth`, imported unchanged): planted separable loss ⇒ closed-form
  `finiteTempEP` grad `==` central finite-difference (`≤ GRAD_TOL`); constant per-token loss ⇒ grad `== 0`
  exactly. Verified in smoke: `fd_residual=1.6e-11`, `null_grad_max=3.6e-18`.
- **Headroom gates** (§2.3): `g_ok` and the raw-drive floor check.

A FAIL on ANY of these VOIDs the run before any arm is credited.

---

## §8 FROZEN TOKENS — three axes, both polarities, margins ≥ `k=3` quanta

### 8.1 PHYSICS axis (N0′ vs N3′, aggregated across ALL THREE sizes)

```
margin(L) = J_lattice(L) - J_reservoir(L)        [nested-CV outer-test means, per L]
LATTICE-WINS                if margin(L) >= MARGIN_J(=0.08) for EVERY L in {8,16,32}
LATTICE-LOSES-ACROSS-SIZES  if margin(L) <= -MARGIN_J        for EVERY L in {8,16,32}
ARMS-TIE                    otherwise (no consistent winner — the honest residual)
```

`-ACROSS-SIZES` is load-bearing: a single-size result is toy-scoped, not a verdict. Unlike
`passive_kernel.py`'s one-sided-against-N0 convention (§5.4 there: "a TIE fires the damaging token"), this
rig's mandate is EXPLICITLY symmetric by construction (both arms identically nested-CV'd) — `ARMS-TIE` is a
genuine "no consistent winner" residual here, not a bias toward one polarity. This is a DISCLOSED difference
from `passive_kernel.py`'s convention, justified by this rig's different (symmetric-by-design) mandate, not
a silent relaxation of discipline.

### 8.2 EDGE-LOCUS axis (does N0′'s selected `K*(L)` drift toward a NAMED edge as `L` grows)

**(Scope caveat, referee punch P4 2026-07-09: the bare target 1.12 is the Hasenbusch UNIFORM-lattice
literature value; it is NOT the true bare critical coupling of this heterogeneous (mean-1.48×) Langevin
substrate. A non-drift toward 1.12 is therefore EXPECTED and must not be over-read as an anti-edge
finding — the double-guard (near AND drift) plus the honest ELSEWHERE default carry the load.)**

```
target "2/pi(renormalized_K_R)"      = 0.6366197723675814
target "lattice_beta_c(bare,1.12)"   = 1.12   (BETA_BKT_LATTICE_REF, edge_memory_v2.py:67)
d(L, target) = |K*(L) - target|
drifts(target) = (d(Lmin,target) - d(Lmax,target)) >= DRIFT_MARGIN(=0.05)
near(target)   =  d(Lmax,target) <= NEAR_TOL(=0.15)
OPTIMUM-NEAR-EDGE-AND-DRIFTS  if near(t) AND drifts(t) for at least one target t (state WHICH t)
OPTIMUM-ELSEWHERE-NO-DRIFT    otherwise
```

`K*(L)` = median of N0′'s per-outer-fold, per-seed SELECTED candidate at that `L`. The bare/renormalized
distinction (`2/π` = the Nelson-Kosterlitz UNIVERSAL JUMP = RENORMALIZED stiffness `K_R(Tc-)`, vs `1.12` =
the BARE square-lattice coupling, Hasenbusch 2005) is NEVER conflated — the token explicitly names WHICH edge
if it fires (SWEEP_RECONCILIATION D3's same-value-wrong-object trap #4).

### 8.3 SCHEDULE axis (does SCHEDULE beat the BEST of every pinned point)

```
bestpin(L) = max(J_lattice(L), J_reservoir(L))
margin(L)  = J_schedule(L) - bestpin(L)
SCHEDULE-BEATS-BEST-PIN  if margin(L) >= MARGIN_J(=0.08) for EVERY L in {8,16,32}
SCHEDULE-NO-GAIN         otherwise
```

### 8.4 Two-sided self-test (in the smoke, BEFORE any real number lands)

All SIX tokens (3 physics + 2 edge-locus + 2 schedule) fired on PLANTED `(J_lattice_by_L, J_reservoir_by_L,
Kstar_by_L, J_schedule_by_L)` tuples — verified in smoke: `physics tokens fired: ['ARMS-TIE',
'LATTICE-LOSES-ACROSS-SIZES', 'LATTICE-WINS']`, `edge-locus tokens fired: ['OPTIMUM-ELSEWHERE-NO-DRIFT',
'OPTIMUM-NEAR-EDGE-AND-DRIFTS']` (both the `2/π` and the `beta_c=1.12` variants individually fired and
correctly labeled), `schedule tokens fired: ['SCHEDULE-BEATS-BEST-PIN', 'SCHEDULE-NO-GAIN']`. `all_pass=True`.

---

## §9 PRE-REGISTERED FAILURE CONDITIONS (the falsifier can lose)

- If N0′'s nested-CV best-K does NOT beat N3′'s nested-CV best-rho at matched budget across ALL THREE sizes
  → `LATTICE-LOSES-ACROSS-SIZES`: the "our physics does computational work" thesis is FALSIFIED at substrate
  scale — not merely decorative, actively no better than a random reservoir, under a fair fight.
- If N0′'s computational optimum sits far from BOTH `2/π` and the lattice's own `beta_c`, or is close to one
  by coincidence at small `L` without genuinely converging as `L` grows → `OPTIMUM-ELSEWHERE-NO-DRIFT`: the
  Edge Law, as a mind-operating doctrine, is FALSIFIED at the first substrate where it was ever askable; `2/π`
  remains a physics import (registry:878, `kind: assumed`) with no demonstrated computational mandate.
- If SCHEDULE does not beat the best constant pin at every size → `SCHEDULE-NO-GAIN`: F-SCHEDULE's synthesis
  claim (no sub-claim's own optimum sits at one shared point) does not survive contact with a symmetric,
  matched-candidate-count control on the ONE task this program has a headroom-certified rig for.
- If ALL THREE axes fire their favorable token → the current `PHYSICS-DECORATIVE` verdict (DT-1,
  SWEEP_RECONCILIATION §5) is confirmed an ARTIFACT of asymmetric selection, the Edge Law gets its first
  positive substrate-level evidence, and F-SCHEDULE is corroborated — the operating-point question reopens in
  the program's favor, but ONLY at the scope this rig actually tests (toy FSS ladder `L≤32`, one task family).

---

## §10 HONEST NON-CLAIMS + boundary with concurrent workflows

1. **No verdict is fired by this document.** Frozen prereg only; `--run --confirm-verdict` is a separate
   GATED launch requiring this file git-committed clean.
2. **`passive_kernel.py` and `edge_memory_v2.py` are READ-ONLY** for this rig — every reused function is
   either imported unchanged (task grammar, EP mouth, DOF machinery, torus/reservoir/shuffle construction —
   all B_BAND-independent) or reproduced with an explicit parametrization + citation (codeword/site-map/
   constraint-bonds, needed because `passive_kernel.py` hard-codes `B_BAND` at module scope; the
   phase-certificate classification thresholds, needed because `edge_memory_v2.py`'s are calibrated for a
   ~200× longer window).
3. **A `LATTICE-LOSES-ACROSS-SIZES` or `OPTIMUM-ELSEWHERE-NO-DRIFT` verdict indicts THIS substrate/task/
   fidelity-budget combination** — it does not by itself refute every possible coupled-oscillator
   architecture or every possible task (completion, memory-across-time remain untested here, as in
   `PASSIVE_KERNEL_PREREG_2026-07-09.md`'s own honest non-claims). It DOES show the Edge Law has now been
   tested on a substrate where it was actually askable, for the first time.
4. **Keystones untouched (anti-circularity).** `2/π`, `R₀(K_BKT)=0.30320246`, `z=4`, α, `g`, gravity appear in
   NO scoring margin — `2/π` and `1.12` are the NAMED TARGETS of the edge-locus drift test, never an input to
   any threshold, weight, or selection rule. A `OPTIMUM-ELSEWHERE-NO-DRIFT` verdict does not unmake the
   physics sector's independently-derived results (SWEEP_RECONCILIATION §7); it only says the imported `2/π`
   has no demonstrated MIND-operating mandate at this scale.
5. **The Lean kernel is untouched.** No token here touches `finiteTempEP`, the CLR gradient-flow result, or
   any blessed-three theorem — this rig adjudicates whether a coupled-oscillator ARCHITECTURE, at a
   FSS-testable scale, earns its keep computationally; it says nothing about the mathematics.

---

## §11 GATE + determinism + ownership (mirror `passive_kernel.py:1323-1342,412-419`)

```
python3 falsifier_2dxy.py --smoke                  # machinery + verdict-scale pre-cert + both-way
                                                     #   self-test + a REAL smoke-scale cell; NOT the
                                                     #   verdict (SAFE DEFAULT)
python3 falsifier_2dxy.py --run --confirm-verdict   # GATED verdict battery; REFUSES unless this prereg
                                                     #   is git-committed clean; cell-by-cell JSON
                                                     #   checkpoint/resume (skips completed (L,seed) cells)
```

A bare `python3 falsifier_2dxy.py` runs the SMOKE. Deterministic throughout (`numpy.default_rng` fixed
integer seeds only, verified same-seed bit-identical re-run in smoke); verdict scale fixed a priori
(`n_inst_pool=150`, `inner_subsample=20`, `ep_epochs=350`, seeds `{0,1,2}`). NO lake, NO engine, NO `git add`
from the rig.

---

## §12 PROVENANCE — every `file:line` opened THIS session before being cited

| Claim | Tier | Source (verified on disk this session) |
|---|---|---|
| D1 asymmetric selection (`best_rho=max(...)` on `g2_te`; `K_CRIT=0.90` pinned) | MEASURED | `passive_kernel.py:477,1674-1678` |
| D2 wrong-object "critical" (`medium_bonds` all-positive ferromagnet; `K_CRIT` provenance a different substrate) | MEASURED | `passive_kernel.py:624,632`; `routing_check.py:83` (cited in `passive_kernel.py:477`'s own comment) |
| J0/J1/J2/J3 headline numbers, chance, g=1.000 | MEASURED | `SWEEP_RECONCILIATION_2026-07-09.md` §1 D1 (re-derived from `passive_kernel.py` on disk) |
| No BKT/2-pi test exists at this scale | CARRIED (audit finding) | `SWEEP_RECONCILIATION_2026-07-09.md` §1 D3, citing `W2_DIAGNOSIS §5:253` |
| F-SCHEDULE mandate (write@weak→retain@QLRO→read@stiff; no sub-claim sits at one shared 2/π) | CARRIED (audit finding) | `ADVERSARIAL_AUDIT_2026-07-09.md` §4 "F-SCHEDULE", §5 item 2 |
| task grammar (G0/G2, satisfied/joint_satisfaction/global_min_oracle/greedy_solves/genuinely_joint_fraction, M_VALUES=5) | CARRIED (reused unchanged) | `passive_kernel.py:473,509-601,756-819` |
| EP-trained mouth (finiteTempEP closed form, train_mouth_ep, mouth_dof, feat_phase, _score_J) | PROVEN-KERNEL / CARRIED (reused unchanged) | `passive_kernel.py:299-395,960-979`; `FiniteTempEP.lean:206` |
| torus/reservoir/shuffle DOF-matching machinery | CARRIED (reused unchanged) | `passive_kernel.py:605-613,645-661,637-642` |
| finite-T Langevin substrate (grad_H_bonds idiom, G4 annealed-init hardening) | CARRIED (reused, adapted for clamp+task bonds) | `edge_memory_v2.py:194-200,218-228` |
| K_BKT=2/pi=0.6366197723675814 (RENORMALIZED, R0Interval.lean:248) | CARRIED (canon) | `edge_memory_v2.py:65`; program canon |
| BETA_BKT_LATTICE_REF=1.12 (BARE square-lattice, Hasenbusch 2005) | CARRIED (standard, cited) | `edge_memory_v2.py:67-68` |
| lambda_mem 1/e-crossing interpolation (reused verbatim); TAU_MARG_TIME=5.0 (NOT reused, see §6) | CARRIED (interpolation only) | `edge_memory_v2.py:492-508` |
| K-shuffle (degree+weight-preserving) idiom | CARRIED | `passive_kernel.py:637-642`, citing `LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009` |
| gate idiom (`--confirm-verdict` + prereg-committed-clean) | CARRIED | `passive_kernel.py:1325-1342`; `w2_intervention.py:531-547,642-664` |
| R₀(K_BKT)=0.30320246 canon, anti-circularity (appears in no margin) | CARRIED (canon) | `spectral.rs:38`; `passive_kernel.py:94` idiom |
| standing errata / down-tiers this rig answers to (DT-1, DT-2) | CARRIED | `SWEEP_RECONCILIATION_2026-07-09.md` §5 |
| smoke-verified numbers cited in §7/§8.4 (g=1.000, J_drive=0.000, detect_J=1.000, reject_J=0.033, gradcheck residuals, all-six-tokens-fired) | MEASURED | `falsifier_2dxy.py --smoke` run this session, `falsifier_2dxy_results_smoke.json` |

*One sentence: this rig builds a genuine finite-T Langevin 2D-XY torus with a real critical point (the
precondition SWEEP_RECONCILIATION D2/D3 found missing), runs the passive-kernel joint-CSP task on it with a
capacity-scaled per-L symbol width, and adjudicates THREE frozen, both-polarity token axes — LATTICE-WINS/
LOSES-ACROSS-SIZES/TIE, OPTIMUM-NEAR-EDGE(named)-AND-DRIFTS/ELSEWHERE-NO-DRIFT, SCHEDULE-BEATS-BEST-PIN/
NO-GAIN — from an IDENTICAL nested-CV selection budget (candidate count, fold structure, fidelity schedule)
applied to every swept arm alike, the exact mirror-fix for the asymmetric-sweep flaw that manufactured both
the program's strongest positive (binding) and its strongest negative (passive-kernel) by the same mechanism
running in opposite directions.*
