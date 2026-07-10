# THE PASSIVE-KERNEL TRIAL — PREREGISTRATION

*Rig (to be implemented against THIS frozen spec, in a separate GATED session):
`experiments/ep_kuramoto/passive_kernel.py` (OWN NEW file). This document is the frozen pre-registration
the verdict answers to; it is pinned BEFORE any scoring run and the rig REFUSES the verdict unless this
file is git-committed clean (`--confirm-verdict` + `prereg_committed()`, mirroring
`mouth_lattice.py:1078-1082` / `w2_intervention.py:531-547,642-664`). 2026-07-09 · EP-Kuramoto track.
NO lake, NO engine, NO git write from the rig; `foundation/` is a NESTED repo — no `git add` from the
parent, the orchestrator commits. I own `passive_kernel.py` + this prereg. `end_to_end.py`, `THE_BAR`,
`THE_CHANNEL`, `CONTRACTION_BUDGET` are a CONCURRENT workflow's — READ-ONLY; the rig REPRODUCES their
machinery self-contained with `file:line` citations rather than importing, exactly as `w2_intervention.py`
reproduced `rolling_ep.py`'s substrate. Every `file:line` below was opened THIS session before being cited
(INTEGRITY SCAR — never cite unread).*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three, no `sorry`] · `PROVEN-PAPER` ·
`DERIVED` [algebra/logic shown] · `MEASURED` [frozen token + sha] · `CARRIED` [imported/published/standard]
· `HYPOTHESIS` [what this rig tests] · `REFUTED`.

**Standing errata inherited (`docs/ERRATA_2026-07-09.md`, `c827103`).** W3 = RESOLVED-BY-CONCESSION +
SCOPED-TO-TOY (not "closed"); W2 = a GATING wall, **not** "the only wall"; the cancellation lemma
REPRODUCES ROUTING-FAILS and is SILENT on RESONANCE/GAUGE (it does NOT "explain the nine"); GROWTH
placement is UNRESOLVED (quantization), NOT null; helicity = CONSISTENT-WITH-2/π; multiband Q1 =
UNRESOLVED-BOTH-AT-FLOOR; "δ is outside EP" is REFUTED. None of these are re-used as settled here.

---

## §0 THE CHARGE, at full strength — and the naive evidence disposed of honestly

**The charge (stated so it can win).** Our coupled-oscillator lattice may be a **fixed nonlinear feature
map** — a reservoir / liquid-state machine (Jaeger ESN, Maass LSM; CARRIED, standard) — with the trained
mouth doing **all** the learning. On this reading the physics is TRUE BUT IDLE: the settle is a random
nonlinear expansion the readout is fit against, and every theorem we proved about it (EP, the binding
atom, the trade-off law) describes an ornament, not an organ. If the charge holds, the honest verdict is
that the lattice is **decorative**.

### 0.1 First, dispose of the naive evidence — it is CONFOUNDED TWICE

The standing intuition is: *"raw M-1 drive decodes at ≈1.000; the same signal after the settle decodes at
0.575 (`out_w2_intervention.log:36,39`) — therefore the settle DESTROYS information, therefore the lattice
is worse than nothing."* That inference is invalid, for two independent reasons, and both must be stated
plainly before the author's rhetoric is allowed to stand.

**(a) The trade-off theorem: a contractive settle MUST lose classification accuracy — that is the theorem
being OBEYED, not a scandal.** `BINDING_VS_SEPARATION_2026-07-08.md` DERIVES, from the implicit-function
theorem on the clamped fixed point, that binding and separation are governed by the free–free Hessian
`H_FF` and its inverse: binding-rate `λ_bind = −λ_min(H_FF)`, separation-gain `G = ‖(H_FF)⁻¹H_FS‖`, and
these are **reciprocal** — `|λ_bind|·G ≈ ‖H_FS‖`, pinned (`BINDING_VS_SEPARATION:108`, DERIVED). A settle
stiff enough to BIND (large `λ_min`, deep basin) drives `G → 0`: distinct drives collapse onto one fixed
point and separation — hence classification accuracy — **provably dies**. The measured `~18×` contraction
(`G_emp ≈ 0.05`, MEASURED, carried via `END_TO_END_PREREG_2026-07-08.md:182,230` ← `W2_DIAGNOSIS §4`) is
exactly this. So "the settle lost 1.000 → 0.575" is the trade-off law being satisfied. It is **not**
evidence the lattice is idle; a substrate that binds is *required* to lose separation.

**(b) The ceiling effect: the classification task has NO HEADROOM to show a kernel ADDING value.** The raw
M-1 drive decodes held-out concept identity at ≈1.000 (`out_w2_intervention.log:15` seed-0 decode 1.000;
`:39` mean 0.986; drive d′≈10.85 carried, `w2_intervention.py:29` ← `READOUT_LEDGER:158`). A feature map
applied to an ALREADY-SATURATED signal can only **hold or lose** — it can never demonstrate a gain, because
there is no gain to be had. Concept classification from the M-1 drive is solved *before the lattice runs*.
Any test that scores a kernel on a task the input already aces is structurally incapable of crediting the
kernel. The `W2-STANDS` verdict (`4412682`) measured exactly this saturated regime and is honest about it
(`w2_intervention.py:519-524` note); it does not — and cannot — settle the passive-kernel question.

Both confounds point the same way: **the classification task cannot decide whether the lattice is
decorative.** It is rigged, by the theorem and by the ceiling, to make any real settle look purely lossy.

### 0.2 Now state the charge in its DANGEROUS, testable form

Strip the invalid inference and what remains is sharp and survivable:

> **The settle demonstrably COSTS separation (theorem (a), measurement `G_emp≈0.05`). What does it BUY?**

A contraction that costs separation must buy **something a feedforward map cannot do** — binding (joint
constraint satisfaction), completion (denoising a corrupted input to a stored attractor), or memory
(carrying information across time). If it buys one of these by a margin, the physics is an organ. **If it
buys nothing — if a feedforward map, a random-couplings lattice, or a generic random reservoir at matched
capacity does as well — the lattice is decorative, and we should say so.** This trial is built to let that
last sentence win if it is true.

---

## §1 THE TWO TASKS — a COMMON task (at ceiling) and a HEADROOM task (where the settle should pay)

The trial runs the SAME four arms (§2) on TWO tasks. The first reproduces the confound; the second is the
one fair chance for the settle to buy something.

### 1.1 COMMON task = held-out concept classification (the ceiling arena; reproduces §0)

M-1 similarity-preserving ear → (settle or not) → mouth → held-out synonym concept decode. This is the
`end_to_end.py` / `w2_intervention.py` task, raw drive AT CEILING (0.986–1.000). Its role here is **not**
to adjudicate the program — by §0 it *cannot*. It is (i) a bench-validity check (the drive must decode, or
VOID), and (ii) the arena where the DAMAGING tokens are EASIEST to fire (§5.4): on a saturated signal a
strong random-feature null classifies just as well, so `PHYSICS-DECORATIVE`/`PASSIVE-KERNEL` fire here by
construction, and the trade-off theorem drives `SETTLE-IS-INERT`. Predicted outcome on the common task:
the settle loses to no-settle (`SETTLE-IS-INERT`), exactly as the concurrent `END_TO_END_PREREG:179-200`
predicts `PIPELINE-WORKS-BUT-SETTLE-IS-INERT`. We report it and move on — a map on a saturated signal can
only hold or lose.

### 1.2 HEADROOM task = JOINT CONSTRAINT SATISFACTION (the settle's native operation) — JUSTIFIED

**Chosen headroom task: joint satisfaction of ≥2 simultaneous constraints on HELD-OUT constraint
combinations** — the binding rig's domain (`BINDING_BY_RELAXATION_PREREG_2026-07-08.md`). Justification,
from the physics, over the two alternatives (completion, memory):

1. **It is the trade-off theorem's exact payoff.** The theorem (§0.1a) says the settle spends separation to
   BUY binding. A task that REWARDS binding is precisely where a contractive settle is *supposed* to win.
   Testing the settle on classification (which rewards separation) tests it where the theorem says it must
   lose; testing it on joint constraint satisfaction tests it where the theorem says it may pay. This is the
   only self-consistent choice.
2. **A feedforward map provably cannot enforce joint consistency of a NOVEL constraint combination.** The
   joint-consistent assignment is the FIXED POINT of the clamped relaxation on an energy `H = −Σ K_{ij}
   cos(θ_i−θ_j)` whose constraint bonds make its minima the CSP solutions (`Kuramoto.lean:36`
   `kuramotoEnergy`; `kuramoto_bddBelow:51`; settle = gradient flow to the joint critical set,
   `BindingRelaxation.lean:164` `kuramoto_binding_omegaLimit_subset_critical`, and uniqueness on the
   convex branch `:148` `binding_unique_critical_of_strictMonoGrad`). A one-shot feedforward map is not a
   fixed-point solver; on a **held-out** combination of constraints it cannot have memorized the answer and
   cannot compute it in one pass. This makes the raw-drive ceiling condition satisfiable BY CONSTRUCTION
   (§1.3) — the opposite of the classification task.
3. **There is a standing positive to sharpen (not a fresh hope).** Binding-by-relaxation MEASURED
   `J=0.556` joint-satisfaction (vs chance `0.123`, 4.5×), beating a FAIR sequential/routing baseline by
   `JOINT_LIFT=+0.133` (`binding_verdict.log:57`) — AMBIGUOUS (sub-margin) but the one positive the program
   has. The passive-kernel trial does not re-litigate joint-vs-sequential; it asks the ORTHOGONAL question
   the binding rig never controlled for: is that lift the LEARNED lattice (N0>N2), OUR physics (N0>N3), or
   would ANY reservoir do (N0≈N3)? That is the new content.

*Alternatives rejected, honestly.* **Completion-from-corruption** is native to the settle but is confounded
by mouth capacity — a high-capacity trained mouth reading the raw corrupted drive can LEARN to denoise, so
a tie does not cleanly indict the physics. **Memory-across-time** requires temporal rollout machinery
(`rolling_ep.py`) and a carry the drive lacks by construction, which is a strong test but a different rig
(edge-memory track); it is deferred, not dismissed. Joint constraint satisfaction is the cleanest: the
capability gap (a feedforward map cannot solve a novel CSP) is provable, not capacity-tunable.

**Task construction (reproduced from `BINDING_BY_RELAXATION_PREREG:182-231`, self-contained).** Fixed
scaffold `W = K_base ⊕ constraint-bonds` (grammar fixed; per-trial content enters ONLY as clamps, never as
a `W` edit — the anti-GAUGE-FAILS choice). Graph families in ascending genuine-jointness: `G0` FACTORIZED
(control, jointness vacuous) → `G1` ORDERABLE CHAIN → **`G2` NON-ORDERABLE LOOP** (the minimal genuinely-
joint unit: a free slot pinned only by the INTERSECTION of ≥2 constraints; no greedy order solves it) →
`G3` FRUSTRATED (the reachable wall). The decisive surface is **G2**. Per trial: clamp given slots →
process (arm-dependent, §2) → mouth decodes all free slots → check every constraint on the decoded
assignment. `M`, `N_SLOT` small enough that an exact CSP oracle is cheap.

### 1.3 PRE-CERT HEADROOM CONDITION (hard gate — if the raw drive already solves it, the task is VOID)

The headroom task is only valid if the raw drive leaves headroom. Two gates, both hard, checked at verdict
scale BEFORE any arm is credited (failure → `VOID`, redesign):

- **GENUINELY-JOINT certificate** `g ≥ GENUINELY_JOINT_FRAC_MIN`. `g` = fraction of scored instances the
  GLOBAL-MIN oracle satisfies that NO GREEDY (best-over-orders one-constraint-at-a-time) order does
  (`BINDING_BY_RELAXATION_PREREG:244-246`, reproduced). `g ≈ 0` ⇒ the CSP is secretly sequentially
  solvable, jointness is vacuous ⇒ VOID (`FACTORIZES`-analog). This certifies the TASK is joint.
- **RAW-HEADROOM certificate** `J_oracle − J(N1) ≥ HEADROOM_MIN`. The raw-drive no-settle arm (N1, §2)
  must leave at least `HEADROOM_MIN` of oracle-reachable joint-satisfaction ON THE TABLE. **If the raw
  drive already solves the headroom task (`J(N1)` near `J_oracle`), the task has no headroom and is VOID.**
  This is the §0.2b ceiling condition, asserted for the headroom task specifically.

Both gates are the honest exit that keeps a favorable token from being manufactured on a task that was
either not joint or already solved by the input.

---

## §2 THE FOUR ARMS — matched capacity/DOF/nonlinearity; the mouth is IDENTICAL

Only what PRECEDES the mouth changes. The mouth is one EP-trained output-oscillator layer
(`FiniteTempEP.lean:206` `finiteTempEP`, general `ι`/`u`; decode `argmax_a Re z_a`), reproduced in numpy
(`MEASURED` via gradcheck, not itself kernel), trained on TRAIN features, scored on HELD-OUT. Its fitted
DOF `(2·N_R + 1)·C` is asserted IDENTICAL across all four arms, and the feature dimension is asserted
`= 2·N_R` for every arm (`N_C = N_R` asserted at config time), mirroring
`end_to_end.py:503-512` `assert_matched_capacity` / `mouth_dof:340`. A settle arm beating a smaller mouth,
or vice versa, would be unfair; the assertion forbids it.

The lattice at N0 has two parts: **`K_task`** = the constraint bonds (the per-trial CSP structure, GIVEN,
fixed grammar) and **`K_base`** = the medium (the reservoir couplings at a criticality-tuned operating
point; EP-trainable in the `rolling_ep.py:175-236` substrate, `ep_contrast:230`/`train_arm:261`). The
nulls change ONE thing each.

| # | arm | precedes the mouth | isolates | the question |
|---|---|---|---|---|
| **N0** | **ARCHITECTURE** | M-1 ear → **SETTLE** on the full lattice `K_base(critical/learned) ⊕ K_task` (Kuramoto gradient flow, `BindingRelaxation.lean:90,164`) → mouth reads settled `θ*[R]` | — | the deployed architecture |
| **N1** | **NO-SETTLE null** | M-1 ear → **NO settle** → mouth reads the RAW drive clamp (given slots only, no propagation) | the settle itself | does the lattice contribute **at all**? (`SETTLE-IS-INERT`) |
| **N2** | **UNTRAINED-LATTICE null** | M-1 ear → SETTLE on `K_base` **degree-and-weight-preserving SHUFFLED** (learned/critical placement destroyed) `⊕ K_task` UNCHANGED → mouth reads `θ*[R]` | EP's LEARNING of the medium (holding constraint structure fixed) | do TRAINED couplings beat RANDOM ones? (`PASSIVE-KERNEL` / `EP-LEARNING-MATTERS`) |
| **N3** | **RANDOM-PROJECTION null** | M-1 ear → a GENERIC random nonlinear reservoir at MATCHED output dim `2·N_R`, MATCHED nonlinearity family, MATCHED iteration depth, spectral radius SWEPT to its best (edge-of-chaos) → mouth reads the reservoir output | OUR physics vs generic random features | does the coupled-oscillator physics beat ANY reservoir? (`PHYSICS-DECORATIVE` / `LATTICE-DOES-WORK`) |

**N2, precisely.** A degree-and-weight-preserving shuffle scrambles the learned `K_base` values across the
FIXED edge set — degree exact, weight multiset exact, only the learned topology×weight PLACEMENT destroyed
(`LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009`, the shuffle that dropped CRITICAL 59% → ~23%,
`scripts/shuffle_checkpoint_k_2026-06-20.py`, 3 seeds; carried via `DEEP_SUBSTRATE_PREREG_2026-07-07.md:176`).
`K_task` is held EXACTLY equal to N0's, so N2 is the tight null: SAME constraint structure, SAME matched-
degree medium, DIFFERENT (random) placement/criticality. **The prior predicts N2 may ACQUIT the program**
(N0 > N2 ⇒ `EP-LEARNING-MATTERS`) — but the trial does not assume it; a tie fires `PASSIVE-KERNEL`.

**N3, precisely (anti-strawman).** N3 is the reservoir/LSM null the charge names. It is a random recurrent
map `θ_{t+1} = f(W_rand θ_t + drive)` with `W_rand` scaled to a spectral radius `ρ` **swept** and the BEST
held-out `ρ` reported (giving the generic reservoir its best shot — a weak N3 would be a strawman that N0
beats trivially and would VIOLATE the §5.4 easiest-to-fire requirement), `f` the SAME sin/phase
nonlinearity, iterated the SAME `n_iter` as the settle (matched compute), output dim `2·N_R` (matched
capacity). N3 has NO constraint-encoding energy landscape and NO energy-descent dynamics — it is generic
random features of the drive. On the COMMON task N3 is a STRONG null (random features classify saturated
signals well ⇒ `PHYSICS-DECORATIVE` easy there). On the HEADROOM task, N3 cannot enforce constraints it
does not encode — and that is not a strawman but the real, provable capability gap the reservoir charge
must confront: constraint satisfaction requires an energy landscape encoding the constraints plus a settle
to find its minimum; generic random features have neither.

*Honest scope of N2.* If the DEPLOYED architecture uses a FIXED (non-learned) reservoir for `K_base`, then
"EP's learning of the medium" is vacuous and N2 collapses toward N3; in that case the passive-kernel charge
about the couplings is CONCEDED by construction and the only live defense is N0 > N3 (the physics beats
generic features). The trial's N0 therefore uses the criticality-tuned / EP-trained `K_base` so that N2 is
a meaningful `EP-LEARNING-MATTERS` control; this is stated as a precondition, not smuggled.

---

## §3 RULERS — scale-robust only; matched capacity; NO PPL / cos-magnitude / eigengap / raw-recovery

**HEADROOM (decisive) PRIMARY = `J`, the JOINT-SATISFACTION RATE.** `J = P[⋀_c satisfied(c)]` over HELD-OUT
trials, computed as `f(decoded free slots, fixed constraint defs)` — it NEVER calls a retrieval / argmax-
over-stored-keys op (Gate A0, `BINDING_BY_RELAXATION_PREREG:295-298`, signature-inspected). The decode goes
THROUGH the identical mouth for every arm. Chance = `max(analytic M^{−f}, shuffled-scaffold empirical
floor)` (`BINDING_BY_RELAXATION_PREREG:228-231`). CORROBORATING: per-constraint marginal `min_c m_c` and
`SINGLY_GAP = min_c m_c − J` (large gap = capacity-1 binding, not joint). Reported ceilings: GLOBAL-MIN and
GREEDY oracles.

**COMMON PRIMARY = EP-mouth HELD-OUT concept decode accuracy** (chance `1/C`), the `end_to_end.py` bar.
REPORTED ALONGSIDE = `eigvec_recovery_acc` (NJW spectral-clustering recovery, chance-corrected so
`chance_adj=0` at every scale, `w2_intervention.py:312-355`, reproduced verbatim — the raw-Hungarian
`+0.167` up-bias subtracted per call). NO cos-magnitude, NO eigengap, NO raw-recovery (the five scale-
sensitivity bites: PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8 below-chance artifact,
the raw-Hungarian up-bias).

**Matched capacity — asserted numerically** (§2): `N_C = N_R`; every arm's mouth carries identical DOF and
reads a `2·N_R` feature; the settle/no-settle/shuffle/reservoir differ ONLY in what produces that feature.

---

## §4 ANTI-PPL METRIC PRE-CERT — TWO-SIDED, HARD-GATED FIRST, AT VERDICT SCALE

The guard the program earned after FIVE metric bites. Run FIRST, ALWAYS at verdict scale, independent of
`--smoke`; a FAIL ABORTS to `VOID` before any arm is scored (idiom: `w2_intervention.py:385-419,575-594`).
`precert_passive_kernel(...)` certifies BOTH rulers two-sidedly on BOTH tasks AND the mouth's EP gradient
AND the headroom gates (§1.3):

- **DETECT** — a planted joint-satisfiable CSP whose solution GENERALIZES to held-out constraint
  combinations: `J ≥ chance + PRECERT_J_MARGIN` AND (common task) EP-mouth decode `≥ chance +
  PRECERT_DECODE_MARGIN`, `eigvec_recovery ≥ PRECERT_RECOV_ADJ`.
- **REJECT** — a planted null (constraints individually satisfiable but JOINTLY unsatisfiable, AND a
  shuffled-scaffold surface): `J` within `PRECERT_NULL_J_TOL` of the shuffled-scaffold floor; (common)
  decode within `MARGIN_CHANCE` of chance, `eigvec_recovery < PRECERT_NULL_RECOV_ADJ`.
- **EP-GRADCHECK** (both-way): planted separable loss ⇒ closed-form `finiteTempEP` grad `==` central
  finite-difference of `⟨L⟩` (residual `≤ GRAD_TOL`); CONSTANT per-token loss ⇒ EP grad `== 0` exactly
  (`≤ 1e-12`, no phantom gradient) (`w2_intervention.py` `precert` idiom; `FiniteTempEP.lean:206`).
- **HEADROOM GATES** (§1.3): `g ≥ GENUINELY_JOINT_FRAC_MIN` AND `J_oracle − J(N1) ≥ HEADROOM_MIN`, else
  `VOID` (task not joint, or already solved by the raw drive).

**Determinism.** `numpy.default_rng` + `scipy.kmeans2` / `linear_sum_assignment` with fixed integer seeds
ONLY; NO raw `hash()` (`w2_intervention.py:56`). Re-running a seed is bit-identical.

---

## §5 FROZEN both-way tokens + pinned margins (declared BEFORE any scoring)

### 5.1 Pinned constants (mirrored as module constants in the rig; never rounded up mid-run)

| constant | value | meaning |
|---|---|---|
| `SETTLE_MARGIN` | `0.05` | N0 must exceed N1 by ≥ this to say the **settle contributes** |
| `PHYS_MARGIN` | `0.10` | N0 must exceed N3 by ≥ this to say **our physics** beats generic random features |
| `EP_MARGIN` | `0.10` | N0 must exceed N2 by ≥ this to say **learned couplings** matter |
| `FLOOR_MARGIN` | `0.15` | N0 `J` must exceed the CSP chance floor by ≥ this (else nothing works) |
| `GENUINELY_JOINT_FRAC_MIN` | `0.30` | headroom gate: task is genuinely joint (else VOID) |
| `HEADROOM_MIN` | `0.20` | headroom gate: raw drive leaves ≥ this of oracle-`J` on the table (else VOID) |
| `PRECERT_J_MARGIN` | `0.25` | pre-cert planted `J` ≥ chance + this |
| `PRECERT_DECODE_MARGIN` | `0.45` | pre-cert planted common decode ≥ chance + this |
| `PRECERT_RECOV_ADJ` | `0.25` | pre-cert planted adj-recovery ≥ this |
| `PRECERT_NULL_J_TOL` | `0.10` | pre-cert null `J` within this of the shuffled floor |
| `PRECERT_NULL_RECOV_ADJ` | `0.10` | pre-cert null adj-recovery < this |
| `MARGIN_CHANCE` | `0.10` | pre-cert null common decode within this of chance |
| `GRAD_TOL` | `2e-7` | EP closed-form grad vs FD-of-loss |

Let `J0,J1,J2,J3` = held-out joint-satisfaction rates of N0–N3 on the HEADROOM task; `chance` = the CSP
floor. Define (checked in this order — the DAMAGING tokens are checked FIRST so they fire by default, §5.4):

```
void            = (not pre_cert)  or  (g < GENUINELY_JOINT_FRAC_MIN)  or  (J_oracle - J1 < HEADROOM_MIN)
                                   or  (J0 < chance + FLOOR_MARGIN)          # nothing clears the floor
settle_inert    = (J0 <= J1 + SETTLE_MARGIN)                                 # the lattice adds nothing at all
physics_decor   = (not settle_inert) and (J0 < J3 + PHYS_MARGIN)            # ties the generic reservoir
lattice_works   = (J0 >= J1 + SETTLE_MARGIN) and (J0 >= J3 + PHYS_MARGIN)   # beats no-settle AND random features
passive_kernel  = (J0 < J2 + EP_MARGIN)                                     # ties matched-degree random couplings
ep_matters      = (J0 >= J2 + EP_MARGIN)                                    # beats random couplings
```

### 5.2 The verdict is a PAIR: a PHYSICS-axis token and a LEARNING-axis token

**PHYSICS axis** (N0 vs N1, N3), precedence top-down:

| Token | Fires when | Meaning |
|---|---|---|
| **`VOID`** | `void` | pre-cert / headroom gate failed, or nothing clears the floor — no adjudication earned |
| **`SETTLE-IS-INERT`** | `settle_inert` | N0 ties/loses to the no-settle raw drive ⇒ **the lattice contributes nothing at all** — the MOST DAMAGING token; subsumes the learning axis |
| **`PHYSICS-DECORATIVE`** | `physics_decor` | N0 beats no-settle but TIES the generic reservoir ⇒ **our specific physics buys nothing over generic random features** (the reservoir/LSM charge SUSTAINED) |
| **`LATTICE-DOES-WORK`** | `lattice_works` | N0 beats no-settle AND the generic reservoir ⇒ **the substrate computes; the physics is not decorative** |

**LEARNING axis** (N0 vs N2), reported alongside whenever the physics token is not `VOID`/`SETTLE-IS-INERT`:

| Token | Fires when | Meaning |
|---|---|---|
| **`PASSIVE-KERNEL`** | `passive_kernel` | N0 ties matched-degree random couplings ⇒ **EP's training is decorative for this task; the lattice is a fixed feature map** |
| **`EP-LEARNING-MATTERS`** | `ep_matters` | N0 beats random couplings ⇒ **trained couplings beat random ones** (the K-shuffle prior predicts this) |

The COMMON-task tokens are reported with the same adjudicator (predicted `SETTLE-IS-INERT` + `PHYSICS-
DECORATIVE`/`PASSIVE-KERNEL`, per §0/§1.1) but DO NOT decide the program — the program's non-decorative
claim survives ONLY if the HEADROOM task fires `LATTICE-DOES-WORK`.

### 5.3 Two-sided self-test (in the smoke)

The adjudicator is fired on PLANTED surfaces before any real number lands: `J0>J1,J0>J3,J0>J2` fires
`LATTICE-DOES-WORK` + `EP-LEARNING-MATTERS`; `J0≈J1` fires `SETTLE-IS-INERT`; `J0>J1` but `J0≈J3` fires
`PHYSICS-DECORATIVE`; `J0>J1,J0>J3` but `J0≈J2` fires `LATTICE-DOES-WORK` + `PASSIVE-KERNEL`; a broken
headroom gate fires `VOID` — each token demonstrated reachable.

### 5.4 WHY `PASSIVE-KERNEL`, `PHYSICS-DECORATIVE`, `SETTLE-IS-INERT` are the EASIEST to fire (by design)

This is a load-bearing requirement, made explicit:

1. **Precedence checks the damaging tokens FIRST.** `void → settle_inert → physics_decor → lattice_works`.
   A favorable token is reached only after every damaging one has been given first refusal.
2. **The margins are ONE-SIDED against N0.** Every favorable token requires N0 to EXCEED a null by a
   positive margin; a TIE fires the damaging token. There is no symmetric benefit-of-the-doubt — the null
   wins ties.
3. **The nulls are un-handicapped (anti-strawman).** N1 reads the pristine raw drive; N2 keeps N0's exact
   constraint bonds and a matched-degree medium; N3's spectral radius is SWEPT and its BEST held-out value
   reported. A generic reservoir gets its best shot; the learned lattice gets no crutch.
4. **The COMMON task is a free arena for the damaging tokens.** On a saturated signal the trade-off theorem
   guarantees the settle loses (`SETTLE-IS-INERT`) and strong random features classify as well
   (`PHYSICS-DECORATIVE`/`PASSIVE-KERNEL`). We do NOT rescue N0 there.
5. **The headroom gate can only VOID, never favor.** A task lacking headroom is thrown out, not scored as a
   win. A CLEAN LOSS on a valid headroom task is a clean damaging token, kept.

The favorable tokens are the ones that must EARN their way past all of this.

---

## §6 WHAT EACH TOKEN MEANS — and WHAT SURVIVES REGARDLESS

### 6.1 What each token would mean for the program

- **`LATTICE-DOES-WORK` (+ `EP-LEARNING-MATTERS`)** — the strongest survivable outcome: on a task with
  headroom, the settle buys joint constraint satisfaction that neither the raw drive nor a generic
  reservoir can, and the LEARNED couplings beat random ones. The physics is an organ, not an ornament. It
  does NOT retroactively rescue the classification result (that task remains ceiling-confounded); it shows
  the confound, not the lattice, was the problem.
- **`LATTICE-DOES-WORK` + `PASSIVE-KERNEL`** — the physics computes (structure+dynamics beat generic
  features), but the LEARNED placement of the medium is decorative for this task (a matched-degree random
  medium carrying the same constraints does as well). Honest split verdict: our substrate is a good FIXED
  computer; EP-training of the medium is not what makes it one here.
- **`PHYSICS-DECORATIVE`** — the settle contributes over no-settle, but a generic random reservoir at
  matched capacity does just as well: the reservoir/LSM charge is SUSTAINED. Our specific coupled-oscillator
  physics buys nothing a random reservoir doesn't. Damaging, and to be reported as such.
- **`SETTLE-IS-INERT`** — the most damaging: on the one task built to let the settle pay, it still adds
  nothing over the raw drive. The lattice is decorative end-to-end. If this fires on a VALID headroom task
  (gates passed), it is the honest death of the "the substrate computes" claim for this architecture.
- **`VOID`** — no adjudication; the task was not genuinely joint, or the raw drive already solved it, or
  the rulers failed their two-sided guard. Redesign, do not spin.

### 6.2 What SURVIVES every token (theorems do not depend on the architecture being good)

No token above touches any of the following — they are PROVEN or MEASURED independently of whether the
lattice is a good mind:

- **The EP theorem.** `finiteTempEP` (`FiniteTempEP.lean:206,227` PROVEN-KERNEL) is a method for ANY
  energy-based system with a Gibbs equilibrium; zero-T is the Scellier–Bengio envelope form (`:48` CARRIED).
  EP describes how ANY such system can be trained — it never claimed the lattice was the RIGHT system.
- **The cancellation lemma, the binding atom, the growth ops.** `restrictedEnergy_hasGradientAt`
  (`BindingRelaxation.lean:90`), `binding_unique_critical_of_strictMonoGrad` (`:148`),
  `kuramoto_binding_omegaLimit_subset_critical` (`:164`), the consensus/`differentiation_separates`
  growth atom (`Growth.lean:22`) — all PROVEN-KERNEL, all statements about the settle map's mathematics,
  not its usefulness.
- **The trade-off law.** `|λ_bind|·G ≈ ‖H_FS‖` (`BINDING_VS_SEPARATION:108`, DERIVED) is TRUE whether or
  not the settle is worth running — indeed a `SETTLE-IS-INERT`/`PHYSICS-DECORATIVE` verdict CONFIRMS it
  (the settle spent separation; the finding would be it bought nothing in return).
- **The entire physics sector.** `z=4`, `K_BKT`, `R₀(2/π)=0.30320246`, α, `g`, gravity — appear in NO
  adjudication here (anti-circularity). A decorative mouth-lattice does not unmake a 1.5-ppb α.

The honest scope: this trial adjudicates whether the coupled-oscillator lattice, AS AN ARCHITECTURE FOR
THIS COMPUTATION, earns its keep. A damaging token indicts the architecture's utility, not the mathematics
or the physics-sector results.

---

## §7 HONEST NON-CLAIMS + boundary with the concurrent workflow

1. **No verdict is fired by this document.** It is the frozen prereg; the rig is spec-only here (NO rig
   code written this session). The verdict is a separate GATED launch (`--run --confirm-verdict`, prereg
   committed clean).
2. **Complementarity with `end_to_end.py` (concurrent, READ-ONLY).** `END_TO_END_PREREG:77-94` tests N0 vs
   N1 (settle vs no-settle) on the CLASSIFICATION task and predicts `PIPELINE-WORKS-BUT-SETTLE-IS-INERT`
   (`:179-200`). This trial does NOT duplicate or edit it: it ADDS the two nulls that rig lacks (N2
   untrained-lattice, N3 random-projection) AND the headroom CSP task that a ceiling task cannot provide.
   The two rigs agree on the classification prediction; this one asks the question that survives it.
3. **A held-out `SETTLE-IS-INERT` on the headroom task indicts THIS substrate/operating-point/ear/CSP
   combination** — it does not by itself refute every possible settle contribution (completion, memory are
   untested here). It does show the settle adds nothing THIS trained mouth could not read off the input on
   a task with headroom, which is the load-bearing claim.
4. **N2's `EP-LEARNING-MATTERS` reading presupposes a learned/critical `K_base`** (§2 scope note). On a
   fixed-reservoir architecture N2 collapses toward N3 and the couplings-charge is conceded by construction.
5. **The mouth reproduction is `MEASURED` (gradcheck), not kernel.** The numpy `finiteTempEP` closed form
   is a legal application of the blessed node, re-verified two-sided in the pre-cert.
6. **Keystones untouched** — anti-circularity (§6.2): `z=4`, `K_BKT`, `R₀`, α, `g` appear in no margin.

---

## §8 GATE + determinism + ownership (mirror `mouth_lattice.py:1078-1082`)

```
python3 passive_kernel.py --smoke                  # machinery + two-sided pre-cert @ verdict scale +
                                                    #   both-way self-test; NOT the verdict (SAFE DEFAULT)
python3 passive_kernel.py --run --confirm-verdict  # GATED verdict battery; REFUSES unless this prereg is
                                                    #   git-committed clean; writes results json (NO git write)
```

A bare `python3 passive_kernel.py` runs the SMOKE. The verdict path requires BOTH `--confirm-verdict` AND
`prereg_committed()` returning clean (`w2_intervention.py:531-547` idiom), else `sys.exit`. Deterministic
throughout; smoke scale SMALL; verdict scale fixed a priori (C, N_R, seeds `{0,1,2}`, 2/3-seed majority per
token). NO lake, NO engine, NO `git add` from the rig.

---

## §9 PROVENANCE — every `file:line` opened THIS session before being cited

| Claim | Tier | Source (verified on disk this session) |
|---|---|---|
| naive evidence: settled decode 0.575, raw-drive decode 0.986 / seed-0 1.000 | MEASURED | `out_w2_intervention.log:36,39,15` |
| W2-STANDS: adj-recovery 0.053 (m1) vs 0.026 (golden), margin 0.15 UNMET; scramble floor 0.010/0.008 | MEASURED | `out_w2_intervention.log:35-38,51`; `w2_intervention.py:33-40` (`4412682`) |
| the settle DESTROYS unsupervised geometry though info is linearly present | MEASURED (token note) | `w2_intervention.py:519-524` |
| trade-off law `|λ_bind|·G ≈ ‖H_FS‖`; binding costs separation | DERIVED | `BINDING_VS_SEPARATION_2026-07-08.md:108` (also `:17-19,104-115`) |
| `~18×` settle contraction `G_emp≈0.05` | MEASURED | `END_TO_END_PREREG_2026-07-08.md:182,230` ← `W2_DIAGNOSIS §4` |
| drive-ceiling d′≈10.85 (raw drive = where the info lives) | MEASURED (carried) | `w2_intervention.py:29` ← `READOUT_LEDGER:158` |
| headroom task = joint constraint satisfaction; G0–G3, G2 the joint unit; `J`, `JOINT_LIFT`, `g`, oracles, chance floors, Gate A0 | DERIVED + CARRIED | `BINDING_BY_RELAXATION_PREREG_2026-07-08.md:182-231,244-246,295-298,327-337` |
| standing positive: `J=0.556`, `JOINT_LIFT=+0.133`, chance `0.123` | MEASURED | `binding_verdict.log:57` |
| K-shuffle (degree+weight-preserving) drops CRITICAL 59% → ~23%, 3 seeds | MEASURED | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009` (via `DEEP_SUBSTRATE_PREREG_2026-07-07.md:176`) |
| settle = clamped restricted-XY gradient flow to the joint critical set; uniqueness on the convex branch | PROVEN-KERNEL | `BindingRelaxation.lean:90,148,164`; `Kuramoto.lean:36,51,69` |
| growth/consensus atom `x⋆ = arg Σ_j K_j e^{iθ_j}`; `differentiation_separates` | PROVEN-KERNEL | `Growth.lean:22` (`0<x₁⋆∈(0,π)`, cross-checked `BINDING_VS_SEPARATION:117-120`) |
| EP theorem: `finiteTempEP` general `ι`/`u`; zero-T = Scellier–Bengio envelope (carried) | PROVEN-KERNEL / CARRIED | `FiniteTempEP.lean:206,227,48` |
| mouth = EP-trained output-oscillator layer; DOF `(2N_R+1)·C`; matched-capacity assert idiom | DERIVED + CARRIED | `end_to_end.py:340,503-512` (READ-ONLY, reproduced); `FiniteTempEP.lean:206` |
| eigvec-recovery chance-corrected (no raw-Hungarian up-bias); NJW; scale-robust | CARRIED | `w2_intervention.py:312-355` |
| reservoir operating points (disordered/critical/ordered), bands, cert idiom | CARRIED | `routing_check.py:140-141,294,329,444` |
| gate idiom (`--confirm-verdict` + prereg-committed-clean) | CARRIED | `mouth_lattice.py:1078-1082`; `w2_intervention.py:531-547,642-664` |
| standing errata inherited | CARRIED | `ERRATA_2026-07-09.md` (whole, `c827103`) |
| concurrent workflow owns `end_to_end.py`/`THE_BAR`/`THE_CHANNEL`/`CONTRACTION_BUDGET` — READ-ONLY | — | files present on disk this session (not edited) |

*One sentence: the trial runs four capacity-matched arms — architecture, no-settle, untrained-lattice,
random-projection — behind ONE identical trained mouth, on a saturated COMMON task (which by the trade-off
theorem and the ceiling can only show the settle LOSING) and on a HEADROOM joint-constraint-satisfaction
task with the raw drive certified off ceiling, freezing `LATTICE-DOES-WORK`/`EP-LEARNING-MATTERS` only if
the settle beats an un-handicapped no-settle, random-couplings, AND generic-reservoir null by pinned
one-sided margins, and making `SETTLE-IS-INERT`/`PHYSICS-DECORATIVE`/`PASSIVE-KERNEL` the default the
physics must earn its way past.*

---

## §A AMENDMENT — the three nulls were STRAWMEN; de-strawmanned before ANY scoring (2026-07-09)

**Legality.** This amendment CHANGES the arm construction (§2). It is legal because **the verdict has NEVER
been scored** — `run_verdict`/`--run --confirm-verdict` has not been executed, so `passive_kernel_results.json`
carries no adjudication that this could retro-fit. The prereg is amended, re-committed, and only THEN may the
verdict run (the gate `prereg_committed()` still enforces a clean commit). The pinned §5.1 margins, the §5
token logic, the §4 pre-cert, and the anti-circularity keystones (§6.2) are UNCHANGED. What changed is that
the three nulls, as originally implemented in `passive_kernel.py` (`3f4aedf`), were **strawmen** that made the
favorable tokens unearnable-but-vacuous: a first scale run returned `J0=0.350, J1=0.033, J2=0.308, J3=0.075,
chance=0.040` → `LATTICE-DOES-WORK`+`PASSIVE-KERNEL`, both hollow. The fixes:

**FIX 1 — N2 shuffled an UNTRAINED i.i.d. medium (`PASSIVE-KERNEL` was vacuous).** `medium_bonds` returned an
i.i.d.-random `K_base` that was NEVER trained; only the mouth was. Shuffling untrained noise gives noise, so
`J2≈J0` by construction and `PASSIVE-KERNEL` could not fail. **Now** `K_base` is EP-trained on the headroom
task BEFORE the arms run (`train_medium_ep`), using the **finiteTempEP two-phase contrast** — the mouth's own
`train_mouth_ep` rule applied to the MEDIUM couplings: free phase settle → symmetric ±β weak-clamp of the free
slots toward the ORACLE codeword → per-bond gradient `dC/dw ≈ −(1/2β)[cos Δ⁺ᵝ − cos Δ⁻ᵝ]` (Scellier–Bengio
2017 / Laborieux 2021 symmetric estimator). **Why EP not the CLR drift:** prereg-N2 tests *EP's LEARNING* of
the medium, which only a task-coupled rule probes; the CLR drift (`CLR.lean clrDrift`) is task-agnostic
(criticality-placement, a different question) and is the sanctioned fallback only if the task loss were
ill-posed. **It is not ill-posed here.** The EP gradient was **verified against a finite-difference of the
free-phase loss** (correct descent sign on the strong-gradient bonds; it tracks the true gradient). Two
hyperparameter facts, both verified vs FD, are pinned in the config: a LARGE β pushes the ±β phases into
different basins and corrupts the contrast, and `lr ≥ 0.1` DIVERGES at L=10 — so the medium uses `β=0.1,
lr=0.05`, at which EP is STABLE and reduces the loss (`4.00 → ~3.90`, matching the FD upper bound). **Honest
scope:** the medium's headroom to help is MODEST (a *shared* medium cannot encode instance-specific CSP
solutions; even the true FD gradient only buys ~2–3%). So a `PASSIVE-KERNEL` verdict may still fire — but now
for a REAL reason (the learned placement of a genuinely-trained medium has little task headroom), not because
noise was shuffled. `train_medium_ep` reports `‖K_trained−K_init‖` and the loss trajectory; **a non-improving
or diverging medium is REPORTED as a finding ("EP cannot train this medium on this task"), never hidden**, and
in that case N2 collapses toward the fixed-medium reading of the §2 scope note.

**FIX 2 — N3 carried NO constraint bonds (`PHYSICS-DECORATIVE` unfireable, `LATTICE-DOES-WORK` unearned).**
The reservoir arm ran `random_reservoir_bonds` with `_empty_subbonds()` — no constraint energy — so a
constraint task was unsolvable by construction and `J3≈chance`; beating it proved nothing. **Now** N3 carries
the **SAME `K_task` constraint bonds** as N0 (`constraint_subbonds`) on the same slots at matched DOF, and
differs from N0 ONLY in the MEDIUM: a generic random reservoir (signed couplings, spectral radius SWEPT to its
best held-out ρ) in place of our critical/trained lattice. N3 is now a genuine competitor; `PHYSICS-DECORATIVE`
fires iff our specific physics buys nothing a random medium doesn't, at matched constraint energy.

**FIX 3 — N1 read the RANDOM-INIT free bands (the RAW-HEADROOM gate was vacuous).** The no-settle arm returned
the random init of the free slots → exactly chance REGARDLESS of the task, so `J_oracle − J1 ≥ HEADROOM_MIN`
could never VOID. **Now** N1 is `drive_readout_theta`: the raw drive in ONE feedforward sweep, no propagation —
each free slot a functional bond determines directly from a CLAMPED slot is written; the rest read the drive
clamp. This SOLVES drive-solvable tasks (verified: N1 J≈1.0 on factorized **G0** ⇒ the gate WOULD VOID it) and
sits near chance on the genuinely-joint **G2** core (a one-pass map provably cannot resolve DISJ + free-free
SH). The pre-cert now asserts `gate_voids_drive_solvable_G0`, so the RAW-HEADROOM gate genuinely tests "can the
raw drive already solve it" — the guard the classification task failed.

**MINOR — matched-capacity asserts were cosmetic.** They compared a hardcoded `mouth_dof()` constant returned
identically by every arm. **Now** the per-arm mouth DOF is the ACTUAL trained-mouth parameter count
(`wc.size+ws.size+b.size`) and the feat dim is the real feature width, both read from the constructed objects;
the assert requires the arms to AGREE and to match the spec — it genuinely fails on a mis-sized arm (verified).

**Margin implications.** No pinned margin (§5.1) changed. The de-strawmanning is expected to move the arm
numbers substantially: N1 stays near chance on G2 (headroom preserved, but now for a principled reason);
N3 rises well above chance (it now has constraint energy), so `PHYSICS-DECORATIVE`/`LATTICE-DOES-WORK` becomes
a REAL contest; N2 vs N0 now tests a genuinely-trained-vs-shuffled medium (with the honest caveat that the
medium's task headroom is modest). If the honest verdict on the fixed arms is `SETTLE-IS-INERT`,
`PHYSICS-DECORATIVE`, or `PASSIVE-KERNEL`, it is reported as such — the fixes make the nulls STRONG so that a
decorative lattice is called decorative. `--run` was NOT fired by this amendment.

---

## §B POST-VERDICT ERRATUM (appended 2026-07-09, adversarial audit — HISTORICAL-RECORD RULE: the body
above is UNCHANGED; this block corrects it by quotation, it does not rewrite it)

*Compiled from the 2026-07-09 five-finder/five-referee adversarial audit (kernel track). Full record:
`docs/ADVERSARIAL_AUDIT_2026-07-09.md`. Cross-ref: `docs/ERRATA_2026-07-09.md` §E8/E10.*

**(a) §9/§6.2 TIER CORRECTIONS — two kernel citations are CONDITIONAL, not unconditional, as tabled.**

The provenance table (§9) and §6.2 ("what survives every token") both list, as flatly `PROVEN-KERNEL`
with no conditional flag:

> `kuramoto_binding_omegaLimit_subset_critical` (`BindingRelaxation.lean:164`) — settle's ω-limit set
> `⊆` the joint critical set
> `binding_unique_critical_of_strictMonoGrad` (`BindingRelaxation.lean:148`) — uniqueness on the
> "convex branch"

Verified directly against `BindingRelaxation.lean` this session: `:164`'s theorem is CONDITIONAL on the
unproven hypothesis `hflow` (the global Kuramoto-flow construction is not yet ported to the clamped
system — Flow-construction frontier, `:124`/`:168`); `:148`'s uniqueness is CONDITIONAL on the named
convexity binder `StrictMonoGradOn` (`:137`), which holds only on a stated branch and is **NEVER
global** (the XY/Kuramoto energy is non-convex globally). Both are correctly flagged CONDITIONAL
elsewhere in the program (`STATE.md` KERNEL STATE section; `BINDING_VS_SEPARATION_2026-07-08.md:52-53`
— "PROVEN-KERNEL, CONDITIONAL — asserted on the branch"; `CONTRACTION_BUDGET_2026-07-08.md:68` — "leg-
iii cond."). This prereg's §9/§6.2 tables are the un-flagged citations; correct them to:

> `kuramoto_binding_omegaLimit_subset_critical` — PROVEN-KERNEL, **CONDITIONAL on `hflow`** (unproven;
> the Flow construction has not been ported to the clamped system)
> `binding_unique_critical_of_strictMonoGrad` — PROVEN-KERNEL, **CONDITIONAL on `StrictMonoGradOn`**
> (holds on a stated branch only, never globally)

**(b) The §1.2 "a feedforward map provably cannot enforce joint consistency" claim cites no existing
theorem — RECLASSIFY HEURISTIC.**

§1.2 point 2 (line ~109-117) reads: *"A feedforward map **provably cannot** enforce joint consistency of
a NOVEL constraint combination... (`Kuramoto.lean:36` `kuramotoEnergy`; `kuramoto_bddBelow:51`; settle =
gradient flow to the joint critical set, `BindingRelaxation.lean:164` ...; and uniqueness on the convex
branch `:148` ...). A one-shot feedforward map is not a fixed-point solver... cannot compute it in one
pass."* No cited node — nor any other node in the kernel — states or proves an impossibility result
about feedforward maps; the citations are entirely about the SETTLE's own mathematics (that it IS a
gradient flow to the critical set, conditionally per (a) above). The "provably cannot" is the rig
author's own argument from universal-approximation intuition dressed in kernel citations; universal
approximation theorems in fact cut the other way at unconstrained size, so the claim, while plausible as
a *practical* capacity argument at MATCHED, bounded DOF (which is what §2's matched-capacity design
actually tests), is not a theorem. **Action: strike "provably cannot"; reclassify the claim
`HEURISTIC` — the pinned N0-vs-N1 margin (§5.1 `SETTLE_MARGIN`) is the actual empirical test of this
claim, and it stands unaffected; only the word "provably" and the theorem-style citation dressing are
withdrawn.**

**(c) Cross-reference: this prereg's own headline is scoped by ERRATA E8/E10.**

`docs/ERRATA_2026-07-09.md` E8 down-tiers the sibling `PHYSICS-DECORATIVE` finding to **NOT
ESTABLISHED** (asymmetric optimization of controls: the competitor arm N3 was swept to maximize the
score it was graded on while N0 was pinned at `K_CRIT=0.90`, a constant imported from a different
substrate) and E10 names the general failure mode ("the same flaw manufactured our strongest positive
and our strongest negative — the bias has no direction"). This prereg's own §2 N3 construction (spectral
radius `ρ` **swept to its best held-out value**, §2 "N3, precisely") and N0's construction should be
read against that finding before any verdict from `passive_kernel.py --run` is trusted: confirm N0's
operating point is NOT pinned at an imported constant, and that N3's sweep is genuinely held-out
(inner-fold-selected, outer-fold-scored per the PRIME DIRECTIVE) before crediting any `LATTICE-DOES-
WORK` or `PASSIVE-KERNEL` token this rig produces. Neither §5.1's pinned margins nor this prereg's own
token logic are altered by (a)-(c); what changes is the tier of two citations and the removal of one
unsupported "provably."
