# THE GRADED-K vs UNIFORM-K EDGE-MEMORY TEST — is bond-EQUIVALENCE (uniform K) LOAD-BEARING for the
# certified QLRO scale-free power-law memory? — FROZEN PRE-REGISTRATION (2026-07-07)

**STATUS: THEORY (§0-2, labelled per claim) + FROZEN PRE-REGISTRATION (§3-8, never edited above the
freeze line after this commit). NO VERDICT RUN in this document — the test is registered, not
executed. NO code is written or modified in this document (the §7 code surface is a SPECIFICATION of
the minimal verbatim-reuse modification, not an implementation). NO git commit is performed here — the
orchestrator commits the prereg and fires the verdict.**

**What this test decides.** The z=4 selection derivation (`Z4_SELECTION_DERIVATION_2026-07-07.md`,
commit `bd6865b`) closes the GEOMETRY half (the five-regular-nets theorem excludes every
edge-transitive z=5 net; the simplex bound `n ≤ d+1` is PROVEN-KERNEL) but leaves the PHYSICS half
OPEN on exactly ONE link: **the substrate physics forces only ISOTROPY** (`M ∝ I`, a tight-frame
condition that z=5 and z=6 frames also satisfy — `Z4_SELECTION_DERIVATION §2.2`), **NOT
edge-transitivity / uniform-K**. The whole z=5-elimination (Route C) rides on the premise that
**uniform K is LOAD-BEARING** for the certified scale-free QLRO memory (`ibid. §2.3, §3.3, §6
HYPOTHESIS 2`). This test measures that premise directly:

> On the certified EDGE_MEMORY_V2 vehicle, at matched degree + matched mean-K + matched operating
> point, does making the bonds **INEQUIVALENT** (graded K) **COLLAPSE** the certified power-law
> memory (→ short/exponential), while uniform-K holds? If YES → uniform-K is required → z=5 (which
> is realizable only with inequivalent bonds) is excluded on memory grounds → **z=4 DERIVED via Route
> C** (the closer). If NO → uniform-K is a convenience → **z=4 stays SELECTED-not-DERIVED** (the honest
> negative that leaves the keystone open).

**Both outcomes are real results.** A NULL/NOT-NEEDED is not a failure; it is the honest verdict that
Route C's premise is false, and it retires the keystone rather than propping it up.

**Tiers (never rounded up):** **PROVEN-KERNEL** · **DERIVED** (composed on paper from labelled inputs)
· **MEASURED** (this program's dynamics) · **IMPORTED** (external theorem/constant) · **HYPOTHESIS /
FRONTIER** (open). **Label discipline** (house style, inherited from V2): STANDARD / DERIVED /
EMPIRICAL / DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS. A NULL is a result. **SAME-VALUE-WRONG-OBJECT
discipline** (`STATE.md:174`, the named program failure mode): name WHICH OBJECT every number is
(§0.1), most importantly the coordination number 4.

---

## 0. What this document establishes

1. **[DERIVED — the target link]** Route C of the selection derivation (`Z4_SELECTION_DERIVATION
   §3.3`) reads: *uniform-K ⇒ bond-equivalence (edge-transitivity) ⇒ (five-regular-nets theorem, no
   z=5 edge-transitive net) ⇒ within the corridor only nbo/dia survive ⇒ (isotropy + ℝ³-spanning) ⇒
   dia (z=4).* Its ONE unproven premise is **uniform-K is LOAD-BEARING** (`ibid. §2.3`, tier
   HYPOTHESIS). This test is the "missing experiment" named verbatim in `ibid. §5 step 2` and `§6
   HYPOTHESIS 2`.

2. **[MEASURED — the object that would break]** EDGE_MEMORY_V2 certified, on fresh seeds with a
   bidirectionally-calibrated instrument, that **the QLRO phase carries scale-free (power-law) memory
   in a marginal window** (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md:8-19`: MEMORY = **CONFIRMED**;
   β=1.12,1.30,1.60+ = POWER-MARGINAL 3/3 seeds; a certified ≥3-β power-marginal plateau). Every
   EDGE_MEMORY run to date is **uniform-β by construction** — a single scalar coupling `K=β` on a
   uniform torus (`edge_memory_v2.py:grad_H_bonds:194`, `run_lattice:237` `K=beta`). So "uniform-K is
   load-bearing" is, as of now, a **CONVENIENCE of the test design, not proven** (`ibid. §2.3`,
   "Honest status"). This test removes the convenience and looks.

3. **[G-guards]** Five fairness guards (§3) hold degree + mean-K + operating-point fixed so that
   **bond-equivalence is the ONLY variable**. The certified instrument (the G2 bidirectional
   calibration battery, `edge_memory_v2.py:calibration_battery:755`) is REUSED UNCHANGED and still
   HARD-GATES the run — the estimator is arm-agnostic, so the graded arm is scored by the same
   certified fitter as the uniform arm.

### 0.1 SAME-VALUE-WRONG-OBJECT LEDGER (name which object every number is — mandatory, up front)

| number | value | WHICH OBJECT it is | role here |
|---|---|---|---|
| `z_vehicle` | **4** | the **2D-XY square-torus coordination** (4 NN bonds, `lattice_neighbors:160`) | a HELD-FIXED CONSTANT of the inherited V2 vehicle — **NOT** the 3D selection target |
| `z_target` | 4 (to be derived) | the **3D diamond coordination** (the selection derivation's target) | **NEVER referenced in this test's physics** — see the anti-smuggle §6 |
| `c` (width) | swept 0→0.5 | the **bond-inequivalence knob** = `CoV(K_b) = σ_K/K̄` | the ONE variable (§2) |
| `β = K̄/D` | swept over `BETA_GRID` | the **mean bare coupling** (D=1 ⇒ `K̄=β`); for graded arms the ARITHMETIC MEAN over all bonds | the operating-point knob (`:71,:123`) |
| `2/π` | 0.63662 | the **Nelson–Kosterlitz universal jump** (renormalized stiffness) | inherited role, NOT touched by graded-K (helicity guard only, §3.4) |
| `α` (memory) | measured | the **QLRO spin-wave decay exponent** of `A(t)~t^{−α}` | the memory observable (`fit_memory:435`) |
| `τ_e` | measured | the **1/e memory horizon** in TIME units (`lambda_mem:492`) | the horizon observable |

**The load-bearing ledger entry is the first one.** `z_vehicle = 4` (the 2D square torus) and
`z_target = 4` (3D diamond) share the value 4 and are held as **DISTINCT OBJECTS**. The 2D torus is
z=4 only incidentally; the test's conclusion (uniform-K load-bearing: yes/no) is **lattice-generic**
— a statement about bond-equivalence per se, not about the value 4 — and degree is held **fixed on
both arms** precisely so coordination number is NOT a variable of this test (§6).

---

## 1. The hypothesis under test + the two competing priors (both-way genuinely reachable)

### 1.1 The Route-C premise, stated as the null and the alternative [HYPOTHESIS]

- **H_LOAD (Route C's premise):** the certified scale-free QLRO memory REQUIRES a single dressed
  critical coupling — one `K_BKT`, one transition — so every bond must sit at the same `K`. Bond
  inequivalence (unequal dressed `K` per bond) destroys the single critical manifold ⇒ no scale-free
  power-law memory. *(The program's SCHA reading, `Z4_SELECTION_DERIVATION §2.3`: dressed `K =
  (r/2)·cos_eff·R₀(K)`; unequal `cos_eff`/`K_b` ⇒ unequal dressed `K` ⇒ no single critical manifold.)*
- **H_FREE (the alternative):** the QLRO phase is a marginal PHASE (a continuous line of critical
  points, `EDGE_MEMORY_V2_PREREG §1.1`), and weak bond disorder merely shifts where you sit on it. The
  power-law memory survives graded-K; uniform-K is a convenience.

### 1.2 The honest a-priori — the two priors DISAGREE (so the test is worth running)

**[CONJECTURAL, stated both ways, NOT read into the frozen tokens]** Standard weak-disorder reasoning
cuts toward **H_FREE**: quenched bond randomness in the 2D-XY / BKT universality class is generally
expected **marginally irrelevant**, shifting `T_BKT` only at `O(c²)` in the disorder width and leaving
the QLRO (quasi-long-range-order) phase and its continuously-varying `η(K)` intact. On that prior,
weak graded-K PRESERVES the memory ⇒ **UNIFORM-K-NOT-NEEDED** — the honest negative. The program's
single-dressed-K/SCHA argument (H_LOAD) predicts the opposite: a **COLLAPSE**. **These priors
disagree; neither is assumed; the frozen tokens (§5) decide.** This is exactly the "genuine falsifier
of this whole selection" flagged in `Z4_SELECTION_DERIVATION §5 step 2` ("If it survives, uniform-K is
a convenience and z=5-with-inequivalent-bonds is NOT excluded on memory grounds"). Writing the prior
down BEFORE the rows is the discipline; it is NOT part of the adjudication.

---

## 2. THE GRADED-K CONSTRUCTION (frozen) — how to make bonds INEQUIVALENT, only that

The uniform arm is the inherited V2 dynamics verbatim: `grad_H_bonds` with a scalar `K=β` on every
one of the `2L²` bonds of the `L×L` torus (`lattice_neighbors:160`, each undirected bond listed once:
one x-bond + one y-bond per site). The graded arm replaces the SCALAR `K` with a **per-bond vector
`K_b`** of length `2L²`, aligned to the `(PI, PJ)` bond ordering. Everything else is held identical.

### 2.1 The width knob = coefficient of variation `c` [DESIGN-CHOICE]

The single bond-inequivalence knob is `c = σ_K / K̄ = std(K_b)/mean(K_b)` (dimensionless coefficient
of variation). `c=0` ⇒ uniform (recovers V2 exactly). The frozen **WIDTH SWEEP**:

```
c ∈ {0.00, 0.10, 0.20, 0.30, 0.40, 0.50}      # 0.00 = the uniform control (self-consistency, §3.5)
```

`c` is the natural bond-inequivalence measure and has the same meaning across all three distributions
below, so the width sweep is comparable distribution-to-distribution.

### 2.2 The frozen distributions of `K_b` (mean rescaled to β EXACTLY) [DESIGN-CHOICE]

Draw raw per-bond values, then **rescale to the exact mean** `K_b := β · k_b^raw / mean(k_b^raw)` so
the realized arithmetic mean over all `2L²` bonds equals `β` to machine precision (this removes the
finite-draw sample-mean confound — see G-MEAN, §3.2). Quenched: draw ONCE per seed and **hold fixed**
through anneal + burn + measurement (bond inequivalence is a STRUCTURAL property of the lattice, like
a crystal's bond geometry — not thermal noise; annealed disorder would be a different physics).

- **PRIMARY — UNIFORM distribution.** `k_b^raw ~ U[1−a, 1+a]` with `a = c·√3` (so `CoV = a/√3 = c`).
  Symmetric, single-mode, bounded, all-positive for `c ≤ 0.5` (`a=0.866`, min `K_b = 0.134β > 0`).
  This is the graded control's headline arm.
- **SECONDARY (stress) — BIMODAL two-class distribution.** `k_b^raw ∈ {1−c, 1+c}`, each with prob
  ½ (assigned i.i.d. per bond). `CoV = c` exactly. This is the **harshest** bond-inequivalence at
  fixed `c` (all mass at two extremes = literally TWO bond classes) and is the physically pointed one:
  it mirrors the `≥2 inequivalent edge orbits` (e.g. the trigonal-bipyramidal 3-equatorial + 2-axial
  split) that EVERY z=5 net is forced into (`Z4_SELECTION_DERIVATION §3.4`). Run at `c ∈ {0.30, 0.50}`.
- **TERTIARY (robustness, optional) — LOG-NORMAL.** mean `β`, `σ_ln = √(ln(1+c²))`; always positive,
  heavy-tailed. Confirms the verdict is not an artifact of the bounded uniform support. Run at
  `c=0.30` only if budget allows; NOT part of the frozen tokens.

### 2.3 Positivity / no-frustration guard is BUILT IN [DESIGN-CHOICE, load-bearing]

All `K_b > 0` (ferromagnetic) for every tested `c` (the sweep caps at `c=0.5` precisely to keep the
uniform support positive). **This is not incidental: a sign-flipped bond introduces FRUSTRATION — a
DIFFERENT transition (spin-glass, the generic-W control's regime, `run_generic:267`) — which would be
a confound, not bond-inequivalence.** Graded-K here changes only bond STRENGTH, never sign, never
connectivity. (See G-SIGN, §3.4.)

---

## 3. THE FIVE FAIRNESS GUARDS (frozen) — isolate bond-equivalence, nothing else

### G-DEG — DEGREE matched (STRUCTURAL, not statistical) [DESIGN-CHOICE]

Both arms use the **identical** `lattice_neighbors(L)` torus (`:160`). Every site has exactly 4
incident bonds on both arms; the bond list `(PI,PJ)` and the total `2L²` are byte-identical. Degree is
a held CONSTANT, not a matched random variable. **Verify at run start:** assert the graded arm's
`(PI,PJ,N)` equals the uniform arm's, and the per-site degree histogram is `{4: L²}` on both. (No
rewiring, no bond addition/deletion — graded-K touches only the weight vector.)

### G-MEAN — MEAN-K matched EXACTLY [DESIGN-CHOICE, load-bearing]

The rescaling in §2.2 forces `mean(K_b) = β` to machine precision. **Verify per seed:** assert
`|mean(K_b) − β| < 1e-12`. The COUPLING BUDGET (total `Σ_b K_b = 2L²·β`) is identical on both arms —
so a graded-K arm cannot win or lose memory by secretly having more or less total coupling. **Reported
covariate (NOT matched):** the per-SITE incident-K spread `std_i(Σ_{b∋i} K_b / 4)` — a downstream
consequence of bond inequivalence that we report, not remove (removing it would over-constrain and
partly re-impose equivalence).

### G-OP — OPERATING-POINT matched (the deciding guard) [DESIGN-CHOICE, load-bearing]

The confound this guard kills: if graded-K SHIFTS the critical coupling `β_c`, then a fixed-`β`
comparison would compare QLRO-uniform against bulk-graded (or vice versa) — the memory would differ
only because the two arms sit at DIFFERENT operating points, NOT because bond-equivalence matters. So
the operating point is held fixed by the physically-meaningful measure — **matched order parameter**
— and the fixed-`β` reading is used only where a guard confirms it coincides:

- **Primary alignment = matched `r` (matched distance-into-phase).** Both arms are swept across the
  full `BETA_GRID`; `r(β)` is measured on each (`run_lattice` returns `r_mean`, `:264`). Define the
  target `r* = r_uniform(β = 1.30)` (the uniform arm's canonical lead POWER-MARGINAL cell,
  `EDGE_MEMORY_V2_VERDICT:11`). On the graded arm, the **matched-r comparison cell** is the `β_g` with
  `r_graded(β_g) = r*`, found by linear interpolation on the grid; `τ_e` and `α` at `β_g` are
  linearly interpolated between the two bracketing grid cells (FROZEN interpolation rule). The graded
  arm sits the SAME distance into the ordered phase as the uniform arm — matched operating point.
- **β_c-shift guard (decides whether fixed-β is ALSO fair).** Compute `Δr(β) = r_graded(β) −
  r_uniform(β)` across the QLRO window `β ∈ [1.00, 1.60]`. **If `max|Δr| ≤ 0.05`** → `β_c` is
  preserved (disorder marginally irrelevant at this `c`) → matched-β ≡ matched-r → the **fixed-β
  comparison is FAIR and is reported as the primary, cleanest reading** (this is the expected regime
  at small `c`). **If `max|Δr| > 0.05`** → the arms are operating-point-mismatched at fixed β → the
  matched-r alignment is MANDATORY and the fixed-β reading is FLAGGED CONFOUNDED (not used for the
  token).
- **Secondary corroboration = graded helicity-FSS `β_c` (optional, §3.6).** Locate `β_c^graded(L→∞)`
  by the same Weber–Minnhagen crossing machinery (`adjudicate_jump:621`) with a graded-K helicity
  estimator (§3.6). `|β_c^graded − β_c^uniform| ≤ 0.10` corroborates matched-β; a larger shift
  corroborates the mandatory matched-r alignment. Run on the uniform arm + `c=0.30` only (budget).

### G-SIGN — UNFRUSTRATED (all bonds ferromagnetic) [DESIGN-CHOICE]

All `K_b > 0` on both arms (§2.3). **Verify per seed:** assert `min(K_b) > 0`. This holds connectivity
and sign fixed so the ONLY difference from uniform is bond STRENGTH inequivalence — not a change of
universality class.

### G-ZERO — c=0 SELF-CONSISTENCY (rig-validity HARD GATE) [DESIGN-CHOICE]

At `c=0` the graded dynamics is byte-identical to V2's uniform dynamics (the per-bond vector is a
constant `β`). The `c=0` run **MUST reproduce the V2 uniform MEMORY_VERDICT = CONFIRMED** (`plateau
≥ 3` ∧ low-β BULK) on the graded-test seeds. **If it does not, the rig is broken — ABORT, no verdict**
(mirrors V2's G2 hard gate). This is the uniform ARM of the comparison and the regression tripwire in
one.

### 3.6 Graded helicity estimator (secondary guard only) [DERIVED]

For the operating-point corroboration, the K-reduced helicity (`run_helicity_cell:545`) generalizes to
graded-K by carrying `K_b` inside both the stiffness and the current: `Υ̃_graded = (1/N)⟨Σ_x K_b
cos Δθ_b⟩ − (1/N)·Var(Σ_x K_b sin Δθ_b)` over x-bonds, with the universal line now `Υ/T =
Υ̃_graded → 2/π` (the `K̄=β` factor is absorbed into the per-bond `K_b`; at `c=0` this reduces
exactly to the V2 estimator `β·Υ̃`). **Tier: DERIVED, SECONDARY.** Because this estimator is a new
derivation (small risk of a subtle graded-stiffness error), the PRIMARY operating-point alignment is
the estimator-light matched-`r` (§ G-OP), and the graded helicity is corroboration only.

---

## 4. FROZEN OBSERVABLES (reused VERBATIM from edge_memory_v2.py — arm-agnostic)

Measured on BOTH arms, all seeds `{101,102,103}` (`SEEDS:141`), at `L=96` (`L_LATTICE:137`), across
`BETA_GRID` (`:123`). **Not one observable, fitter, threshold, or adjudicator changes** — the graded
arm is scored by the certified V2 instrument:

1. **`τ_e` (memory horizon)** — `lambda_mem(C, sample_dt):492`: first-1/e-crossing lag in time units;
   `marginal` iff `τ_e ≥ TAU_MARG_TIME = 5.0` (`:112`), `bulk` iff `τ_e ≤ TAU_BULK_TIME = 0.5`
   (`:113`); `censored` flag if never crossed.
2. **The POWER-vs-EXPONENTIAL fit token + exponent `α`** — `fit_memory(C, sample_dt):407`: OLS
   exp-vs-power comparison with the four anti-mirage teeth (decisive `ΔAIC≥10`; `R²_pow≥0.98`; LOG-LAG
   decade-stable drift `≤ ALPHA_DRIFT_MAX=0.25`, `:103`; exp-worse-by-curvature `≥3`). Tokens POWER /
   EXPONENTIAL / AMBIGUOUS(reason); `α = −b_pow` (`:435`).
3. **Per-cell regime label** — `_cell_label:827`: POWER-MARGINAL / MARGINAL-UNRESOLVED / BULK / OTHER.
4. **Plateau + window scalars** — `adjudicate_memory:862`: `plateau_with_power_len` (longest
   contiguous {POWER-MARGINAL ∪ MARGINAL-UNRESOLVED} run containing ≥1 POWER-MARGINAL),
   `marginal_window_len`, `n_power_marginal_beta`, `low_beta_is_bulk`.
5. **The MEMORY_VERDICT token** — `adjudicate_memory:905-915`: CONFIRMED / MARGINAL-UNCERTIFIED /
   ORDINARY-POINT / NULL / PARTIAL, with `PLATEAU_MIN_CELLS=3` (`:119`), `POINT_MAX_CELLS=1` (`:120`).

**The headline comparison quantities** (per arm, at the matched-r critical cell of §G-OP, 2/3-seed
majority): `plateau_power`, `n_pm`, `τ_e`, `α`, fit token, MEMORY_VERDICT.

---

## 5. FROZEN BOTH-WAY TOKENS + MARGINS (committed BEFORE the rows)

**Precondition gate (both directions).** The uniform arm (`c=0`) MUST be CONFIRMED (G-ZERO). If not →
**VOID** (broken rig, re-run, no interpretation). All tokens below are read on the PRIMARY UNIFORM
distribution (§2.2) at the matched operating point (§G-OP), 2/3-seed majority, with the bimodal stress
arm as corroboration.

### ★ UNIFORM-K-LOAD-BEARING — the CLOSER (graded-K COLLAPSES the scale-free memory)

Fires iff ALL of, evaluated at the **modest width `c = 0.30`** AND persisting/deepening at `c ∈
{0.40, 0.50}` (monotone worsening), primary uniform distribution:

- **(C1)** uniform arm `c=0`: MEMORY_VERDICT = CONFIRMED. *(precondition, G-ZERO)*
- **(C2) PHASE destroyed:** graded arm `plateau_power ≤ POINT_MAX_CELLS = 1` — no ≥3-cell
  power-marginal PHASE survives (`adjudicate_memory` → ORDINARY-POINT / MARGINAL-UNCERTIFIED / NULL,
  i.e. NOT CONFIRMED).
- **(C3) SHAPE flip:** at the matched-r critical cell, the fit token is EXPONENTIAL or
  AMBIGUOUS(non-POWER) where the uniform arm at matched-r is POWER, on ≥2/3 seeds.
- **(C4) HORIZON drop:** `τ_e^graded / τ_e^uniform ≤ 0.5` (≥2× shortening) at the matched-r cell,
  **AND** the graded cell drops OUT of marginal (`τ_e^graded < TAU_MARG_TIME = 5.0` while
  `τ_e^uniform ≥ 5.0`).

**Interpretation (if fired):** bond-inequivalence destroys the certified QLRO power-law memory at
fixed degree, mean-K, and operating point ⇒ **uniform-K is LOAD-BEARING** ⇒ Route C's premise upgrades
HYPOTHESIS→DERIVED ⇒ edge-transitivity is required ⇒ the five-regular-nets theorem (`IMPORTED`,
no edge-transitive z=5 net) excludes z=5 ⇒ **z=4 DERIVED** (`Z4_SELECTION_DERIVATION §5, Route C`).
CANON_LOCK E4 movable toward CLOSED.

### ★ UNIFORM-K-NOT-NEEDED — the HONEST NEGATIVE (graded-K PRESERVES the memory)

Fires iff ALL of, evaluated at the **LARGEST tested width `c = 0.50`** (uniform dist) AND surviving
the **bimodal stress at `c = 0.50`**, 2/3-seed majority:

- **(N1)** uniform arm `c=0`: CONFIRMED. *(precondition, G-ZERO)*
- **(N2) PHASE preserved:** graded arm MEMORY_VERDICT = CONFIRMED (`plateau_power ≥ 3` ∧ `n_pm ≥ 1`
  ∧ low-β BULK).
- **(N3) SHAPE preserved:** POWER token at the matched-r critical cell on ≥2/3 seeds.
- **(N4) HORIZON preserved:** `τ_e^graded / τ_e^uniform ≥ 0.7` (within 30%) at the matched-r cell,
  AND `α^graded ∈ [0.5, 1.5]·α^uniform` (exponent not blown up).

**Interpretation (if fired):** uniform-K is a CONVENIENCE, not a requirement ⇒ Route C's premise is
**FALSIFIED** ⇒ z=5-with-inequivalent-bonds is NOT excluded on memory grounds ⇒ **z=4 stays
SELECTED-not-DERIVED** (`Z4_SELECTION_DERIVATION §6 HYPOTHESIS 2, §5 step 2`). Route C dies; the
derivation then rests solely on the underived equiangularity premise (Route E: geometry PROVEN-KERNEL,
physics premise unsupported). CANON_LOCK E4 stays OPEN. **This is a genuine result — it retires a
keystone rather than propping it up.**

### ★ PARTIAL — graded-K DEGRADES BUT SURVIVES (quantify the dose-response)

Any outcome not matching the two above. **Report LOUDLY** the full dose-response across the width
sweep: `plateau_power(c)`, `n_pm(c)`, `τ_e(c)/τ_e(0)`, `α(c)`, fit-token(c), MEMORY_VERDICT(c), and
the **crossover width `c_*`** = the smallest `c` at which `plateau_power` first drops below
`PLATEAU_MIN_CELLS = 3` (the memory PHASE first fails). Sub-classify:

- **PARTIAL-DOSE-RESPONSE:** `plateau_power` and `τ_e(c)/τ_e(0)` decrease monotonically; memory
  survives (plateau ≥ 3) up to `c_*` then fails. ⇒ uniform-K is NOT a knife-edge requirement but there
  is a **finite bond-inequivalence tolerance `c_*`**. Whether z=5 is excluded then depends on whether
  z=5's OWN effective bond-inequivalence exceeds `c_*` — a QUANTITATIVE follow-on (compute the
  trigonal-bipyramidal 3-equatorial/2-axial effective `c_z5` from the z=5 coordination figure; NB this
  follow-on may reference the z=5 tbp geometry, which is ALLOWED — the ban is on z=4/diamond, §6 — but
  it is a SEPARATE computation, not part of this frozen test).
- **PARTIAL-FRAGILE:** memory fails `plateau ≥ 3` already at the smallest `c = 0.10` but does not fully
  collapse (some marginal window persists). Leans LOAD-BEARING; not a clean closer.

---

## 6. ANTI-SMUGGLING NOTE (the discipline this test lives or dies by)

1. **NO z=4 / diamond anywhere in the physics.** The test's argument is entirely about **bond
   equivalence vs inequivalence** on the certified EDGE_MEMORY vehicle. It never references the
   tetrahedron, the diamond net, `d+1`, `⌈π⌉`, or the value 4 as a target. The 2D-XY torus happens to
   be 4-coordinated, but (SAME-VALUE-WRONG-OBJECT, §0.1) `z_vehicle = 4` is a **held-fixed constant of
   the inherited vehicle**, a DIFFERENT OBJECT from `z_target = 4` (3D diamond). Coordination number is
   held IDENTICAL on both arms (G-DEG) precisely so it is NOT a variable and cannot smuggle a "4".

2. **The graded control is the ONLY variable.** Degree (G-DEG, structural identity), mean-K (G-MEAN,
   exact to machine precision), operating point (G-OP, matched-r + β_c-shift guard), and bond sign
   (G-SIGN, all ferromagnetic) are ALL held fixed. The single knob is `c = CoV(K_b)`. A graded-K arm
   that also shifted the mean coupling off-criticality (the named confound in the task) is impossible
   by construction: the mean is RESCALED to β exactly (§2.2, G-MEAN) and the operating point is matched
   by `r` not by nominal β (G-OP), so a criticality shift cannot masquerade as a memory difference.

3. **The instrument is not re-tuned per arm.** The G2 bidirectional calibration battery
   (`calibration_battery:755`) — which certifies the estimator does not manufacture a false positive
   OR false negative — is REUSED UNCHANGED and HARD-GATES the run. The graded arm is scored by the
   identical fitter/thresholds as the uniform arm. No graded-specific tooth, threshold, or window.

4. **Both directions are genuinely reachable.** The a-priori priors DISAGREE (§1.2): weak-disorder
   irrelevance argues NOT-NEEDED, the SCHA single-K argument argues LOAD-BEARING. The frozen tokens
   (§5) are symmetric in stringency — LOAD-BEARING requires a clean mid-width collapse that DEEPENS
   with `c`; NOT-NEEDED requires survival of the HARSHEST width AND the bimodal stress. Neither is a
   foregone conclusion, and a NULL/NOT-NEEDED is explicitly logged as the honest keystone-retiring
   result, not a failure.

---

## 7. CODE SURFACE (SPECIFICATION only — verbatim reuse; NO code written in this document)

The minimal modification thread a per-bond `K_b` vector through the DYNAMICS while leaving every
OBSERVABLE / FITTER / ADJUDICATOR untouched. Proposed as a NEW gated rig
`edge_memory_graded.py` that IMPORTS from `edge_memory_v2.py` (does not edit it), so V2 stays
byte-frozen:

- **Thread `K_b` through 4 functions only** (accept an optional per-bond `K_bonds` array; when `None`,
  behave exactly as scalar `K` = the uniform path):
  - `grad_H_bonds:194` → `s = K_bonds * np.sin(theta[PI]-theta[PJ])` (elementwise, `K_bonds` aligned
    to `(PI,PJ)`); scalar fallback when `None`.
  - `anneal_lattice:218` → ramp each bond `K_b: K_ANNEAL_START → K_b^target` (ramp the whole vector).
  - `run_lattice:231` → build `K_b` once per seed from `(β, c, dist, rng)` (§2.2 + rescale + assert
    G-MEAN/G-SIGN), pass to the two above; `fss_cap_time(L,β)` and `n_burn_beta(β)` keep using the
    MEAN `β` (window/burn scale on the mean coupling — correct).
  - `lyapunov_lattice:514` → same per-bond `K_b` in the Jacobian (`contrib = K_b * d * (u[PI]-u[PJ])`).
- **UNCHANGED (reused verbatim):** `phase_two_time_acf_unbiased:317`, `fit_memory:407`,
  `lambda_mem:492`, `_cell_label:827`, `adjudicate_memory:862`, and the entire G2 battery
  `calibration_battery:755`. These take a series or a cell dict — arm-agnostic by construction.
- **New frozen constants:** `GRADED_C_SWEEP = [0.0,0.1,0.2,0.3,0.4,0.5]`, `GRADED_DISTS =
  ["uniform","bimodal"]`, results → `edge_memory_graded_results.json`; helicity guard reuses
  `HELICITY_L/HELICITY_BETA_GRID` on {uniform, c=0.30} only.
- **Gate (identical pattern to V2):** refuse `--run` until THIS prereg (`Z4_UNIFORM_K_PREREG_2026-07-07.md`)
  is git-tracked-and-clean (mirror `prereg_committed:1093`) AND the G2 battery passes at run start
  (mirror `run_verdict:1113`) AND the G-ZERO self-consistency gate passes. Launch (GATED, fired by the
  ORCHESTRATOR, not here):
  ```
  cd foundation/experiments/ep_kuramoto
  python3 -u edge_memory_graded.py --run --confirm-verdict
  ```

**Runtime projection [EMPIRICAL, from V2 §7.1].** The V2 memory leg (11β × 3 seeds, L=96) projected
≈ 58.6 min. The graded grid = uniform-dist × 6 widths (incl `c=0` = the uniform arm) + bimodal × 2 =
8 memory sweeps ⇒ ≈ **7–9 hours** single-core numpy (detached; `python3 -u`). To bound cost, a frozen
REDUCED β sub-grid `{0.20, 0.80, 1.00, 1.12, 1.30, 1.60, 2.00}` (7β, keeps a low-β BULK anchor for
`adjudicate_memory`'s `low_beta_is_bulk`) may be used for the graded arms (~36% cut) while the uniform
`c=0` arm runs the FULL grid; the helicity guard adds ≈ 12 min (uniform + one graded width). This is a
projection, not a measurement.

---

## 8. Honest gaps carried forward (labelled) + tier ledger

**Honest gaps:**
1. **[EMPIRICAL, single geometry]** the test runs on the 2D-XY square torus (the V2 vehicle). The
   conclusion (uniform-K load-bearing: yes/no) is argued lattice-generic, but a same-`c` robustness
   leg on a different-degree lattice (honeycomb z=3 / triangular z=6) is NOT frozen here — an optional
   follow-on. (Frustrated triangular would add a sign confound; run only ferromagnetic.)
2. **[DERIVED, secondary]** the graded helicity estimator (§3.6) is a new derivation; the primary
   operating-point alignment (matched-r) does not depend on it. If §5 fires on matched-r alone, the
   verdict stands without the helicity leg.
3. **[FRONTIER, follow-on]** if PARTIAL with a finite tolerance `c_*`, the bridge to z=5 requires
   computing z=5's effective bond-inequivalence `c_z5` from the trigonal-bipyramidal coordination
   figure — a SEPARATE computation (§5 PARTIAL), flagged, not part of this frozen test.
4. **[CONJECTURAL]** the a-priori disorder-irrelevance lean (§1.2) is NOT read into the tokens; it is
   written down only to make the both-way reachability explicit.

**Tier ledger:**
- **IMPORTED:** five-regular-nets theorem (Delgado-Friedrichs/O'Keeffe/Yaghi, *Acta Cryst.* A59,
  2003 — no edge-transitive z=5 net); `K_BKT = 2/π`; the certified V2 fitter/estimator + G2 battery.
- **MEASURED (V2, the anchor):** QLRO scale-free power-law memory = CONFIRMED, uniform-β
  (`EDGE_MEMORY_V2_VERDICT:8-19`).
- **DERIVED (this doc):** the graded-K construction (§2), the five fairness guards (§3), the frozen
  both-way tokens (§5), the graded helicity estimator (§3.6).
- **HYPOTHESIS / FRONTIER (what this test decides):** uniform-K is LOAD-BEARING for the QLRO memory
  (`Z4_SELECTION_DERIVATION §6 HYPOTHESIS 2`) — the ONE open link of the whole z=4 selection; z=4
  stays SELECTED/IMPORTED, not DERIVED, until this returns LOAD-BEARING. CANON_LOCK E4 OPEN.

**One-line honest headline.** *This is the named rescue experiment for the z=4 keystone: on the
certified EDGE_MEMORY_V2 vehicle, at matched degree + exact mean-K + matched operating point, make the
bonds inequivalent (graded K, width `c=CoV`, uniform + bimodal-stress) and read the certified
power-law-memory observables (`τ_e`, POWER-vs-EXP, plateau) on both arms — COLLAPSE ⇒ uniform-K
load-bearing ⇒ z=5 excluded ⇒ z=4 DERIVED (the closer); PRESERVATION ⇒ uniform-K is convenience ⇒ z=4
stays selected-not-derived (the honest negative) — with the graded control as the ONLY variable and NO
z=4/diamond anywhere in the physics.*

---

*(Nothing above this line is edited after the freeze/commit. The verdict run is GATED on this file
being git-committed BEFORE launch AND the G2 battery passing AND the G-ZERO self-consistency gate. NO
VERDICT RUN and NO git commit were performed in producing this document — the orchestrator fires both.)*

---

*Sources (file:line, verified on disk 2026-07-07):*
*Machinery — `experiments/ep_kuramoto/edge_memory_v2.py`: `lattice_neighbors:160`, `grad_H_bonds:194`,
`n_burn_beta:213`, `anneal_lattice:218`, `run_lattice:231` (`K=beta:237`, `r_mean:264`),
`run_generic:267`, `fss_cap_time:296`, `phase_two_time_acf_unbiased:317`, `fit_memory:407` (`α:435`),
`lambda_mem:492` (`TAU_MARG_TIME=5.0:112`, `TAU_BULK_TIME=0.5:113`), `lyapunov_lattice:514`,
`run_helicity_cell:545`, `adjudicate_jump:621`, `calibration_battery:755`, `_cell_label:827`,
`adjudicate_memory:862` (tokens `:905-915`, `PLATEAU_MIN_CELLS=3:119`, `POINT_MAX_CELLS=1:120`),
`prereg_committed:1093`, `run_verdict:1113`. Constants: `BETA_GRID:123`, `SEEDS=[101,102,103]:141`,
`L_LATTICE=96:137`, `N_ANNEAL:80`, `K_ANNEAL_START=0.30:83`, `ALPHA_DRIFT_MAX=0.25:103`.*
*Selection derivation — `docs/Z4_SELECTION_DERIVATION_2026-07-07.md` §2.2 (physics forces only
isotropy), §2.3 (uniform-K HYPOTHESIS, SCHA dressed K), §3.3 (Route C + five-regular-nets), §3.4
(z=5 = ≥2 inequivalent edge orbits, tbp 3-equatorial/2-axial), §5 step 2 (the named missing
experiment), §6 HYPOTHESIS 2 · commit `bd6865b`.*
*Memory anchor — `docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md:8-19` (MEMORY CONFIRMED, uniform-β) ·
`docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md §1.1` (QLRO marginal PHASE), §4 (frozen tokens) ·
`docs/EDGE_ADJUDICATION_SPLIT_2026-07-05.md` (both-way split discipline).*
*IMPORTS: `K_BKT=2/π`; five-regular-nets theorem (Acta Cryst. A59, 2003). Discipline: no tier
promoted; z=4 NOT claimed derived; degree held fixed (z_vehicle=4 ≠ z_target=4, wrong-object); graded
control the only variable; both-way reachable; NO git commit; NO verdict run.*

---

## §11 REFEREE-MANDATED REVISION (2026-07-07, ACCEPT-WITH-REVISION) — the closure LICENSING is down-tiered and re-routed

The referee CONFIRMED the test's internal fairness (byte-identical uniform arm, exact mean-K/degree
match, order-parameter-matched operating point, both tokens genuinely reachable, no z=4/diamond in the
dynamics) and that the experiment is worth running both ways. It docked exactly ONE thing — a
paper-level over-claim in what a COLLAPSE licenses, inherited verbatim from the derivation. This
revision fixes it; the FROZEN tokens (§5) and the rig are UNCHANGED (the physics measured is the same);
only the INTERPRETATION of a COLLAPSE is corrected.

**THE BACKWARDS IMPLICATION (the gap).** The derivation's Route C reads "uniform-K ⇒ edge-transitivity
⇒ five-regular-nets excludes z=5." But the valid direction is **edge-transitive ⇒ uniform-K, NOT the
converse** — a net can carry equal coupling on ≥2 geometrically-inequivalent edge orbits. So a
COLLAPSE ("memory needs uniform effective coupling") does NOT entail "the substrate must be
edge-transitive," and therefore does NOT license the five-regular-nets (Route C) exclusion of z=5.

**THE CORRECTED LICENSING (Route E, our own kernel).** A COLLAPSE licenses, at most,
**UNIFORM-(dressed-)K-LOAD-BEARING** — the substrate requires a single effective coupling on every
bond. The honest chain to z=5-exclusion then runs through the EQUAL-ANGLE / SIMPLEX channel, i.e. our
own PROVEN-KERNEL bound `equiangular_card_le_dim : n ≤ d+1` (Simplex.lean), NOT the external
five-regular-nets theorem:

  COLLAPSE ⇒ uniform *effective* coupling K_eff required on every bond
          ⇒ [BRIDGE B1] via K_eff = f(bond angle) (the SCHA cos_eff link) ⇒ equal K_eff ⟺ equal angles
          ⇒ equiangular bonds required
          ⇒ [KERNEL] equiangular_card_le_dim ⇒ z ≤ d+1 = 4 ⇒ z=5 excluded ⇒ z=4 DERIVED.

**THE TWO NAMED RESIDUAL BRIDGES (this test does NOT validate them — flagged as their own gaps):**
- **[BRIDGE B1] bare-K ↔ dressed-K ↔ angle.** This test grades the BARE K on a geometrically-uniform
  torus, so it probes the bare-K channel; the actual z=5 mechanism is angle-induced *dressed*-K
  inequivalence (SCHA cos_eff). "Bare-K disorder ≈ angle-induced dressed-K disorder" is the SCHA §2.3
  HYPOTHESIS — validated only at its endpoint here. A clean closure needs B1 shown separately (or the
  test re-run grading dressed-K/cos_eff directly).
- **[BRIDGE B2] 2D-XY QLRO → 3D coordination.** The certified memory is a 2D-XY QLRO/BKT power-law
  phenomenon on the vehicle; the selection target is a 3D substrate coordination (where XY has true LRO
  not QLRO). The transfer is argued lattice-generic but not fully justified.

**REVISED TOKEN SEMANTICS (both-way, honest — the measured tokens are unchanged, their LICENSING is):**
- **UNIFORM-K-LOAD-BEARING** (was "z=4 DERIVED via Route C") → now = **a NECESSARY step, not sufficient**:
  it establishes uniform-K is required, licensing the Route-E chain ABOVE *modulo* bridges B1+B2. The
  keystone then closes iff B1 (and B2) are separately discharged — named follow-ons, not this run.
- **UNIFORM-K-NOT-NEEDED** → **the stronger, cleaner outcome for the keystone question**: if graded-K
  preserves the QLRO memory, then NO uniform-K route (neither five-regular-nets nor equiangular)
  excludes z=5 on memory grounds — Route C AND Route E premises both fail, and **z=4 stays
  SELECTED-not-DERIVED**. This retires the uniform-K approach honestly rather than propping it up.

NET: the experiment remains worth running — it decisively tests the *premise* shared by both exclusion
routes (does the QLRO memory tolerate bond-inequivalence?). But NEITHER token fully closes z=4 on its
own: LOAD-BEARING is necessary-not-sufficient (needs B1+B2); NOT-NEEDED undercuts the whole uniform-K
approach. The headline "z=4 DERIVED" is RETRACTED from this test's licensing; the honest ceiling a
COLLAPSE reaches is "uniform-K load-bearing ⇒ z=4 derivable via Route-E-modulo-B1-B2."
