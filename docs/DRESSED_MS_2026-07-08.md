# THE DRESSED McBRYAN–SPENCER — can re-weighting the complex-translation shift against the vortex-dressed coupling sharpen the MS exponent toward the renormalized value? A research-direction memo (2026-07-08)

**STATUS: RESEARCH-DIRECTION MEMO (theory + numeric spot-check; NO lake — B1 owns the Lean;
python-only here). This note takes the ONE co-location no one else in the rigorous-BKT literature
has — (a) the McBryan–Spencer complex-translation machinery IN KERNEL (`McBryanSpencer.lean`, 5
nodes), (b) the vortex-marginality F-form IN KERNEL (`VortexMarginality.lean`), and (c) the L1
finite-size *dressing decomposition* `Υ = K_eff(1 − x_sw − x_vortex − x_para)` as a DERIVED-FORM,
size-scaling-confirmed bridge (`L1_LEMMA_2026-07-05.md`, `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md`) —
and asks whether they combine into a SHARPER MS bound: re-run the complex translation with the shift
field `a_j` optimized against the DRESSED effective coupling rather than the bare one. It PROVES
nothing kernel-side, RELABELS no canon (`2/π` stays IMPORTED), and its deliverable is the PRECISE
statement of the dressed-MS lemma + the honest verdict on whether the numbers encourage it. "jump
proven" is FORBIDDEN; the ceiling of this note is a conditional-kernel bound (B1) + this research
direction + the numeric.**

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, blessed-three, no sorry) · **DERIVED** (composed here from labelled
inputs) · **DERIVED-FORM** (functional form derived + size-scaling-confirmed; a coefficient anchored) ·
**NUMERIC** (spot-checked here, provenance cited) · **RIGOROUS-THEOREM** / **RIGOROUS-OPEN**
(literature, model scope named) · **STANDARD / CARRIED** (textbook 2D-XY / BKT step) · **IMPORTED** ·
**CONJECTURE** (a named open link, stated precisely).

**Anti-smuggling (paramount for this note).** The dressing NEVER enters as an assumed renormalized
answer. It enters ONLY as the MEASURED/derived L1 decomposition, tiered term-by-term (§5), and the
numeric compares the dressed-MS exponent against the DIRECT `η` (helicity FSS) with no `2/π` fed in.
The same-value/wrong-object guard is in force: `[BARE-K] K_eff` (frozen mean), `[RENORM-Υ] K_R`
(measured helicity), and `[UNIV-2/π]` are kept distinct throughout.

---

## 0. HEADLINE — the verdict, capped at the evidence

> **The dressed-MS idea is a LEGAL contour deformation and a GENUINE (but modest) sharpening for one
> species of dressing — and it is provably the WRONG TOOL for the species that carries the jump.**
> Split cleanly:
>
> **(A) What dressed-MS CAN do — the static-inhomogeneity sharpening [legal; modest].** The MS bound
> exponent, minimized over the shift `a`, is exactly `−½·R_eff(0,x)`, the effective resistance of the
> network whose bond CONDUCTANCES are the couplings in the Boltzmann WEIGHT (§3, derived). Re-weighting
> `a` against an INHOMOGENEOUS bare coupling `K*_ij` (the CLR-frozen field, or its vortex-diamagnetic
> version `K*_ij cos Δθ*_ij`) is a valid complex translation — the per-bond cosine is unchanged, so the
> Cauchy/analyticity step (the `hshift` hypothesis of `mcbryan_spencer_two_point_bound`) survives verbatim
> (§7). It converts the exponent from `1/(2πK̄)` into a functional of the DRESSED (weighted) Green
> function. This is a real, in-kernel-reachable improvement over textbook uniform MS — but the object it
> reaches is still a BARE (static) conductance.
>
> **(B) What dressed-MS provably CANNOT do — reach `K_R` [the decisive negative].** The renormalized
> stiffness `K_R < K̄` is a FLUCTUATION effect (spin-wave Debye–Waller + vortex-pair dielectric
> screening); it lives in the *entropy* of the WEIGHT, integrated out, invisible to the first-moment
> (annealed) MS bound. Re-choosing the shift cannot see it: **rescaling the shift toward the softer `K_R`
> STRICTLY WORSENS the bare bound** — the cost coefficient in `Σ K̄(cosh Δa − 1)` is the bare `K̄`, and the
> quadratic optimum is at the bare profile (§4.2, exact: `u²/2 − u ≥ −½` with equality at `u = K̄/K_R = 1`).
> To put `K_R` into the exponent you must change the WEIGHT MS is applied to — coarse-grain out the
> fluctuations first — and controlling that reduction `K̄ → K_R` IS the open universal-jump problem
> (Conjecture F1). The dressed-shift idea does not shortcut it; it relocates it.
>
> **NUMERIC (§6, `dressed_ms_spotcheck.py`, L∈{16,24,32}, deterministic frozen vortex).** On the actual
> lattice the dressed-vs-bare exponent moves by `≲ 3%` and, for bulk correlations, in the *wrong
> direction* (the localized soft core makes the bulk-homogenized conductance stiffer than the mean),
> while the gap up to the L1-renormalized target `η_R = 1/(2πΥ)` stays fully open and is dominated by the
> size-independent fluctuation floor. **The accessible (static) correction vanishes as `ln L/L²`; the
> target gap does not.** At criticality the separation is stark: the direct helicity FSS pins
> `K_R(T_c⁻)=0.668` (JUMP-AT-EDGE-CONFIRMED), so `η(T_c)=0.238` while the bare MS gives only
> `η_MS(T_c)=1/(2π·1.109)=0.144` — the MS bound is loose by **66%**, exactly the fluctuation gap, and a
> few-percent static dressing cannot bridge it.

**One line.** Dressing the SHIFT re-weights against the WEIGHT's *static* conductances (a legal,
modest sharpening); the jump lives in the WEIGHT's *fluctuation* content, which no shift can reach —
so dressed-MS is a real refinement of Link-C's upper bound but **not** a rigorous route to `η(T)` or the
jump; that route reduces to the same uncontrolled constant (the vortex-gas dielectric reduction
`K̄ → K_R`). **Tier: RESEARCH DIRECTION. The numbers DISCOURAGE it as a jump route and mildly encourage
it only as a static-inhomogeneity refinement.**

---

## 1. THE FIELD'S BLOCKER, STATED EXACTLY (why `η(T)` is unpinned)

The rigorous literature (mapped in `ITEM4_RIGOROUS_STATUS_2026-07-07.md`) has the *character* of the 2D
cosine-XY transition as theorems but **no value theorem**. The precise mechanism of the block, in the
two bounds that sandwich the QLRO phase:

- **McBryan–Spencer 1977 (upper bound) — decays with the BARE `K`.** `⟨s_0·s_x⟩ ≤ C|x|^{−η_MS}` with
  `η_MS = 1/(2πK)`, `K = β` the bare coupling (`McBryanSpencer.lean:141` conditional kernel;
  `MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.6`). The exponent is `∝ 1/K_bare` because the complex-translation
  cost `K·Σ(cosh Δa − 1)` carries the bare `K` (§3). **This is the literal sense in which "MS bounds decay
  with the bare `K`."**
- **Fröhlich–Spencer 1981 (lower bound) — uncontrolled constant `C(β)`.** `⟨s_0·s_x⟩ ≥ c|x|^{−C(β)}`,
  `C(β)` from a multiscale expansion, **not matched to `η_MS`**
  (`ITEM4_RIGOROUS_STATUS_2026-07-07.md:130,269`).
- **Consequence: `η(T)` is un-pinned at EVERY `T`.** The upper exponent `1/(2πK_bare)` and the lower
  exponent `C(β)` do not meet, so even a single-`T` value of `η` is not rigorous — a fortiori not
  `η(T_c)=1/4` / the jump `K_R(T_c)=2/π`
  (`ITEM4_RIGOROUS_STATUS_2026-07-07.md:305,392` — the `[V-EXP]` residue; §4 there: NO-THEOREM, any model).

**The gap has a name: the MS exponent uses `K_bare`; the true exponent uses the renormalized `K_R`.**
`η_true(T) = 1/(2πK_R(T))` with `K_R ≤ K_bare` (fluctuations soften the stiffness). At low `T`,
`K_R ≈ K_bare` and MS is near-sharp; near `T_c`, `K_R ≪ K_bare` and MS is loose. **Any sharpening of `η`
must replace `K_bare` by `K_R` in the exponent.** This memo asks: can re-choosing the MS shift do it?

---

## 2. THE THREE CO-LOCATED ASSETS (what we hold that the field does not)

| asset | what it is | tier | anchor |
|---|---|---|---|
| **MS machinery** | the complex-translation bound down to `exp(−bdry + K·Σ(cosh Δa − 1))`, and its Cauchy/analyticity step named as a hypothesis | **KERNEL (conditional)** | `McBryanSpencer.lean:56,70,79,96,141`; `MCBRYAN_SPENCER_LEAN_2026-07-07.md` |
| **F-form / marginality** | `F(R)=(πK−2)ln(R/a)`, `F=0 ⟺ K=2/π`, three regimes | **KERNEL** | `VortexMarginality.lean:69` |
| **L1 dressing decomposition** | `Υ = K_eff(1 − x_sw − x_vortex − x_para)`, each term derived/measured; `x_para ~ ln L/L²` size-scaling CONFIRMED | **DERIVED-FORM** | `L1_LEMMA_2026-07-05.md`; `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` |

The bet: (a) gives the bound STRUCTURE (`exponent = a-functional of the bond-cost profile / K`); (c) gives
the DRESSING quantitatively at finite `L`. The question is whether inserting (c)'s dressing into (a)'s
optimal shift sharpens the exponent from `1/(2πK_bare)` toward `1/(2πK_R)`.

---

## 3. THE MS EXPONENT IS AN EFFECTIVE RESISTANCE — where `K_bare` enters, and what "dressing the shift" means

### 3.1 The kernel bound and its quadratic optimum

The kernel MS bound (`mcbryan_spencer_two_point_bound`, `McBryanSpencer.lean:141`), for a general per-bond
shift `a` and bond couplings `{K_ij}` in the weight, is
```
   |⟨e^{i(θ_0−θ_x)}⟩|  ≤  exp( −(a_0 − a_x)  +  Σ_{⟨ij⟩} K_ij·(cosh(a_i − a_j) − 1) ) ,      (MS)
```
valid for EVERY real profile `a` (the kernel node carries this with `hshift` supplying the Cauchy step;
`K_ij` free). In the small-gradient regime `cosh t − 1 = t²/2 + O(t⁴)` the exponent is the convex
functional
```
   Φ(a)  =  −(a_0 − a_x)  +  ½ Σ_{⟨ij⟩} K_ij·(a_i − a_j)²  =  −(a_0 − a_x) + ½·a^T L_K a ,      (Φ)
```
with `L_K` the **weighted graph Laplacian** of conductances `c_ij := K_ij`. Its minimizer solves
`L_K a = δ_0 − δ_x`, i.e. `a = L_K^+(δ_0 − δ_x)`, and back-substitution gives the sharp identity
```
   min_a Φ(a)  =  −½·(δ_0 − δ_x)^T L_K^+ (δ_0 − δ_x)  =  −½·R_eff(0, x) ,          (★ EXPONENT = ½ R_eff)
```
where `R_eff(0,x)` is the **effective resistance** between `0` and `x` in the network with conductances
`{K_ij}` (`a_0 − a_x = R_eff`, and the Dirichlet energy at the optimum equals `½R_eff` — the standard
resistor equipartition). **[DERIVED — elementary; the discrete analogue of MS §1.6's Green-profile
choice, `MCBRYAN_SPENCER_LEAN_2026-07-07.md:129-144`.]**

**Where `K_bare` enters, made explicit.** For a UNIFORM conductance `c_ij = K̄`, `L_K = K̄·(−Δ)`, so
`R_eff(0,x) = (1/K̄)·R_eff^{(1)}(0,x)` with `R_eff^{(1)}` the unit-conductance lattice resistance
`≈ (1/π)ln|x|`. Then `min_a Φ = −(1/(2πK̄))ln|x| ⟹ η_MS = 1/(2πK̄)`. **The `1/K̄` is the `1/c` prefactor of
the effective resistance — the bare coupling enters as the conductance of the WEIGHT.** This is `(★)`
specialized, and it is exactly the literature blocker of §1.

### 3.2 "Dressing the shift" = re-weighting the effective resistance against a DRESSED conductance

`(★)` makes the dressed-MS idea precise: **the exponent is a functional of the conductance field
`{c_ij}`; "choosing `a` against the dressed coupling" means computing `R_eff` in the network whose
conductances are the DRESSED bond weights, not the uniform bare `K̄`.** Three candidate conductance
fields on the CLR-frozen substrate (all with the SAME per-bond cosine, so all legal MS translations — §7):

| field | conductance `c_ij` | what it captures | tier |
|---|---|---|---|
| **bare** | `K̄` uniform | textbook MS | STANDARD |
| **field** | `K*_ij` (the inhomogeneous CLR frozen field) | static bond-disorder of the frozen coupling | DERIVED (from profile) |
| **dress** | `K*_ij·cos(Δθ*_ij)` (the vortex-diamagnetic bond weight) | the **vortex-dressed effective coupling** (the T=0 stiffness density; = L1's `diamag0`) | DERIVED (from profile) |

The dressed-MS bound is then `|⟨e^{i(θ_0−θ_x)}⟩| ≤ exp(−½ R_eff^{dress}(0,x))`, with `R_eff^{dress}` the
effective resistance of the `K*cos` network. **This is a genuine bound with a genuinely different (and,
where the coupling is inhomogeneous, LOWER-exponent-if-softer) exponent — the object §6 measures.**

---

## 4. THE DECISIVE DISTINCTION — two dressings, only one reachable by the shift

### 4.1 D1 (static inhomogeneity) vs D2 (fluctuation renormalization)

The total bare↔renormalized gap `K̄ − K_R` has two physically distinct origins, and `(★)` reaches only
one:

- **D1 — static bond-conductance inhomogeneity.** The frozen coupling `K*_ij` (and its diamagnetic
  version `K*cos`) varies bond-to-bond: stiffer in the bulk (`cos≈1`), softer/dead near vortex cores.
  This IS in the WEIGHT's conductances, so re-weighting `a` against it (`R_eff` of the `K*` or `K*cos`
  network) captures it. **Reachable by the dressed shift.** But it is a BARE (static, `T`-independent
  geometric) object — a homogenization of the frozen coupling, not the fluctuation softening.
- **D2 — fluctuation renormalization `K̄ → K_R`.** The renormalized stiffness is softened by INTEGRATED-OUT
  fluctuations: the spin-wave Debye–Waller factor `e^{−½⟨Δθ²⟩}` and the vortex-pair dielectric screening
  (the Coulomb-gas back-reaction `4π³y²`, `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55` — the dielectric
  route that reproduces `K_R→2/π`). These are ENTROPY, not a static coupling. **The first-moment
  (annealed) MS bound integrates the weight ONCE; it never sees the fluctuation reduction of the
  effective stiffness. Not reachable by any shift `a`.**

**The jump lives entirely in D2.** `K_R(T_c⁻) = 2/π` is the *fluctuation-renormalized* stiffness at
criticality; on the frozen-J lattice the *bare* edge is `β_c ≈ 1.12 ≠ 2/π`
(`ALPHA_2PI_ROLE_AUDIT_2026-07-05`, `EDGE_MEMORY_V2`). So sharpening the exponent to the jump requires
D2, which the shift cannot touch.

### 4.2 The analytic backbone — dressing the shift toward `K_R` STRICTLY WORSENS the bare bound

This is the exact statement that dressed-MS cannot reach D2. Let `a* = (1/K̄)[G(·,0) − G(·,x)]` be the
bare-optimal profile (conductance `K̄`), and consider rescaling it toward the softer `K_R`:
`a = (K̄/K_R)·a* =: u·a*`, `u := K̄/K_R > 1`. The bare-weight exponent (cost coefficient `K̄`) is
```
   Φ(u·a*)  =  −u·(a*_0 − a*_x)  +  u²·½·a*^T L_{K̄} a*
            =  (a*_0 − a*_x)·( −u + ½u² ) ,          since  ½ a*^T L_{K̄} a* = ½(a*_0 − a*_x).
```
The scalar `g(u) = ½u² − u` has `g'(u) = u − 1 > 0` for `u > 1`, so `g` is **strictly increasing above
`u = 1`**, with `min g = g(1) = −½`. Since `(a*_0 − a*_x) = R_eff^{(K̄)} > 0`, **any `u > 1` (any tilt of
the shift toward the softer `K_R`) makes the exponent LESS NEGATIVE ⟹ the bound STRICTLY WORSE.** The
bare-optimal shift is at `u = 1`; the renormalized target `u = K̄/K_R` is the worst legal rescaling.
**[DERIVED — exact.]**

At criticality `u = 1.12/0.637 ≈ 1.76`: `g(1.76) = 0.548·... = 1.548 − 1.76 = −0.212` vs `g(1) = −0.500`.
So aiming the shift at `K_R` degrades the bound exponent to `0.212/0.500 = 42%` of the bare-optimal — it
loses more than half the bound. **The shift optimizes toward the STIFFEST (bare) conductance, never the
softest (renormalized) one. This is the mathematical reason D2 is out of reach.**

---

## 5. INSERTING THE L1 DECOMPOSITION — which terms are D1, which D2 (tiered, not smuggled)

The L1 lemma `Υ = K_eff(1 − x_sw − x_vortex − x_para)` (`L1_LEMMA_2026-07-05.md`) resolves the dressing
term-by-term. Classifying each by §4.1 — this is the whole reason the co-location is informative:

| L1 term | physical origin | D1 (static, shift-reachable) or D2 (fluctuation, unreachable)? | tier |
|---|---|---|---|
| `x_vortex(core) = 1 − diamag0/K_eff` | geometric diamagnetic deficit of the frozen vortex profile (`cos Δθ* < 1`) | **D1** — a static bond-weight deficit; IN the `K*cos` conductance | DERIVED-form / exact-from-profile |
| `x_sw = D/(4K)` | spin-wave Debye–Waller (thermal Gaussian fluctuations) | **D2** — integrated-out fluctuation | DERIVED + STANDARD |
| `x_para = param_aa/K_eff ~ C·ln L/L²` | SCHA-missed vortex paramagnetic soft-mode (current fluctuation) | **D2** — integrated-out fluctuation | DERIVED-form (coeff anchored) |

**The verdict the classification forces.** Of the three dressing terms, **only `x_vortex(core)` is
D1** — the sole piece the dressed shift can access. `x_sw` and `x_para` are D2 (fluctuation), invisible
to the shift. So the MAXIMUM the dressed-MS bound can recover, even ideally, is the `x_vortex(core)`
fraction of the gap. And `x_vortex(core) ~ ln L/L² → 0` (`L1_LEMMA §3.2-3.3`, `A≈2.1`), whereas the
unreachable `x_sw = D/(4K)` is **size-independent** (a finite floor at any `D > 0`) and `x_para` also
carries the vortex log. **The reachable piece VANISHES with `L`; the unreachable gap does not.** This is
the size-scaling separation, and it is the sharpest form of the negative.

*(Anti-smuggling note: the classification uses the L1 terms as MEASURED/derived inputs; it assumes no
value of `K_R` and no `2/π`. The numeric §6 compares the dressed exponent against the DIRECTLY measured
`η` with nothing renormalized fed in.)*

---

## 6. THE NUMERIC SPOT-CHECK — dressed-vs-bare exponent on the actual lattice (`dressed_ms_spotcheck.py`)

**Rig.** Reuses `build_frozen_vortex` (`l1_direct_check.py:218`, deterministic) and the L1 term
predictions (`x_sw_pred`, `x_para_pred` from `l1_lemma_check.py`) verbatim. For each conductance field
(§3.2) it builds the weighted torus Laplacian, computes `R_eff(0,x)` via the Moore–Penrose pseudoinverse
between bulk source–sink pairs (core-avoiding, `ring=3`), and reads the exponent off `(★)`. Two
estimators: a robust **fixed-separation ratio** `R_eff^{dress}/R_eff^{bare}` at `d = L/4` (same pairs —
cancels the finite-size log constant; PRIMARY) and an independent **log-slope fit** of `R_eff` vs
`ln(sep)` (CORROBORATING). `L ∈ {16, 24, 32}`, seed 201.

**Method validation.** The uniform network recovers the analytic `η_bare = 1/(2πK̄)` from its own
log-slope to within the finite-torus fit error (`rel_err = 3.9% / 14.4% / 16.0%` at L=16/24/32 — the fit
degrades on the small torus; the RATIO estimator is exact-relative and is why it is primary). `(★)` is
confirmed as the correct exponent identity.

**Results.**

| L | `K̄` | `Υ` (L1) | `η_bare=1/(2πK̄)` | `η_dress` (ratio) | `R_eff` ratio | `η_R=1/(2πΥ)` [target] | gap closed by dress |
|---|---|---|---|---|---|---|---|
| 16 | 2.0144 | 1.8853 | 0.07901 | 0.07679 | 0.9719 | 0.08442 | **−41.1%** (wrong way) |
| 24 | 2.0612 | 1.9841 | 0.07721 | 0.07664 | 0.9925 | 0.08021 | **−19.2%** |
| 32 | 2.0803 | 2.0266 | 0.07651 | 0.07624 | 0.9965 | 0.07853 | **−13.3%** |

**Reading (robust, method-independent).**
1. **The dressing barely moves the exponent:** `|η_dress − η_bare|/η_bare ≲ 3%` (ratio method) and the
   independent log-slope fit shows `η_dress ≈ η_bare` to `< 1%` at L=24,32. Either way the dressed
   exponent is NOT near `η_R`.
2. **It moves the WRONG WAY (or is null).** The ratio `R_eff^{dress}/R_eff^{bare} < 1`, so the dressed
   exponent goes DOWN, *away* from the (higher) renormalized target `η_R`. Physical reason: the coupling
   deficit is a LOCALIZED soft inclusion at the cores, which current routes around — so the bulk-dominated
   `R_eff` between bulk points sees the STIFFER bulk conductance (`≈ K_eq > K̄`, since `K̄` is dragged down
   by the near-core bonds). Static homogenization HARDENS the effective coupling for bulk transport; the
   fluctuation renormalization SOFTENS it. **They pull opposite ways** — a second, independent reason (on
   top of §4.2) that dressed-MS cannot track the jump.
3. **The size-scaling confirms §5.** The (already tiny) dressing effect SHRINKS with `L` (`ratio →1`), as
   `x_vortex ~ ln L/L² → 0`, while the target gap `η_R − η_bare` is held up by the size-independent `x_sw`
   floor. The accessible correction vanishes; the gap does not.

**The critical-regime framing (where the jump actually is).** The L1 machinery operates on COLD frozen
states, where the whole renormalization is a few percent — so the cold gap is small and the point is the
DIRECTION/scaling, not the magnitude. At CRITICALITY the magnitudes are decisive: the direct helicity FSS
(`helicity_v3_results.json`, **JUMP-AT-EDGE-CONFIRMED**) pins `K_R(T_c⁻) = 0.668` at `β_c = 1.109`, so
```
   η(T_c)      = 1/(2π·0.668)  = 0.238        (direct measurement; ≈ NK η=1/4)
   η_MS(T_c)   = 1/(2π·1.109)  = 0.144        (bare MS at the same edge)
```
**The bare MS bound is loose by `0.238/0.144 = 1.66` — a 66% gap — and that gap is PURELY D2** (the
`K̄/K_R = 1.76` fluctuation softening). The static dressing accessible to the shift is a few percent and
of ambiguous sign. **A few-percent static homogenization cannot bridge a 66% fluctuation gap.** The
numbers DISCOURAGE dressed-MS as a jump route.

---

## 7. THE PRECISE DRESSED-MS LEMMA + THE MISSING LEMMA

### 7.1 What IS legal and provable (the modest positive)

> **DRESSED-MS BOUND (inhomogeneous-conductance MS; DERIVED, kernelizable-in-principle).** For the
> cosine-XY weight on a finite graph with per-bond couplings `{K_ij ≥ 0}` (possibly inhomogeneous), and
> for ANY real shift `a`, the kernel bound `(MS)` holds verbatim (`mcbryan_spencer_two_point_bound` is
> already stated with a free per-bond `da` and the bond couplings inside `K·Σ`). Minimizing over `a` in
> the quadratic regime gives `|⟨e^{i(θ_0−θ_x)}⟩| ≤ exp(−½ R_eff^{K}(0,x))`, with `R_eff^K` the effective
> resistance of the `{K_ij}` network `(★)`.

**Why it is legal (the analyticity survives).** The complex translation `θ_j ↦ θ_j + i a_j` is per-SITE;
each bond term `cos(θ_i − θ_j + i(a_i − a_j))` is entire and `2π`-periodic REGARDLESS of whether `K_ij` is
uniform or dressed. So the Cauchy contour-shift identity `hshift` (`McBryanSpencer.lean:152`) is unchanged
— the same named hypothesis discharges the inhomogeneous case. **Only the OPTIMALITY argument changes**
(weighted vs unweighted Dirichlet form), and that is a strict improvement, not a new analytic risk. **This
is the honest content of "the dressed shift is a legal contour deformation."** What it needs beyond the
current kernel: the inhomogeneous discrete-Green / effective-resistance asymptotics (a HARDER instance of
the SAME mathlib gap already named for uniform MS, `MCBRYAN_SPENCER_LEAN_2026-07-07.md:211-224`) — not a
new species of obstruction.

### 7.2 What is NOT legal-without-a-new-lemma (the jump route)

> **RENORMALIZED-MS CONJECTURE (what reaching `K_R` would require) — CONJECTURE, reduces to F1.** To make
> the MS exponent `1/(2πK_R)`, one must apply `(MS)` not to the bare weight but to a COARSE-GRAINED
> effective weight `w_eff` whose bond couplings are the renormalized `K_R`. This needs a coarse-graining
> map `w_bare ↦ w_eff` such that **(i)** the two-point function is preserved, **(ii)** `w_eff` remains
> entire and `2π`-periodic (analyticity survives block-spinning — a real but secondary lemma), and
> **(iii)** the coupling reduction `K̄ → K_R` is CONTROLLED.

**The missing lemma is (iii), and (iii) IS the open universal-jump problem.** Controlling `K̄ → K_R` with
its value at criticality is exactly Conjecture F1 (`ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2A`) — the
rigorous vortex-gas dielectric RG (`dK⁻¹/dl = 4π³y²`) that the field has not closed in 45 years, and that
the FS multiscale expansion deliberately does NOT compute (it gives existence, not the value). **So the
dressed-MS idea does not reduce F1 to something easier; it re-expresses F1 as the coarse-graining-control
lemma (iii).** The "uncontrolled constant" of the field's lower bound reappears as the uncontrolled
reduction `K̄ → K_R`. Item (ii) (analyticity of the block-spinned weight) is a genuine, possibly-tractable
sub-question — but it is worthless without (iii).

---

## 8. HONEST ASSESSMENT — is this a path to pinning `η(T)`?

**As a route to the jump / `[V-EXP]`: NO — it reduces to the same uncontrolled constant.** By §4.2
(rescaling toward `K_R` worsens the bare bound) and §6 (the on-lattice dressing is `≲3%`, wrong-signed,
and vanishing while the gap is finite), the dressed SHIFT cannot reach the fluctuation-renormalized `K_R`.
Reaching it requires the RENORMALIZED-MS coarse-graining lemma §7.2, whose controlling step (iii) is F1
itself. **The numbers discourage it: the dressing dressed-MS can touch (D1, static, `x_vortex ~ ln L/L²`)
is disjoint from the dressing that carries the jump (D2, fluctuation, `x_sw + x_para` + the `O(1)`
critical softening).** This is a clean NULL for the jump direction, and it is a *result*: it says the
program's MS asset and its L1 asset, though both real, **do not compose into a jump proof** by the
shift-dressing mechanism — the composition fails at a named, structural point (first-moment bounds are
blind to entropy).

**As a refinement of Link-C's upper bound: mildly YES, and worth one lean node.** §7.1's dressed-MS bound
is a legal, strict sharpening of textbook uniform MS for any INHOMOGENEOUS coupling — and the CLR
substrate genuinely has inhomogeneous couplings. It converts the kernel exponent from `1/(2πK̄)` to the
`R_eff`-functional `−½R_eff^K(0,x)`, on the same `hshift` hypothesis, no new analytic carry. That is a
real (if modest) in-kernel-reachable improvement, and it is the correct honest home for "the MS bound
structure is a functional of the dressed Green function." **Recommended tier: a candidate B1 node**
(`mcbryan_spencer_two_point_bound` already admits the per-bond `da` and inhomogeneous `K·Σ` — the
effective-resistance optimum is the natural corollary), **stated as the static-inhomogeneity refinement,
explicitly NOT the jump.**

**What would flip the verdict.** Only a rigorous handle on (iii) — the controlled `K̄ → K_R` reduction —
which is F1. If a future result proves the dielectric reduction hits `2/π` (the α-corpus dielectric route
`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55` is the physics of it, but NUMERIC/`~%`, not rigorous), THEN
applying `(MS)` to the coarse-grained weight would land `η(T_c)=1/4` — but at that point F1 is already
proven and MS is a corollary, not the lever. **Dressed-MS is downstream of the jump, not a route to it.**

---

## 9. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| MS exponent `= −½ R_eff(0,x)` of the WEIGHT's conductance network | **DERIVED** (this note §3) | `(★)`; `McBryanSpencer.lean:141`; `MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.6` |
| dressed-MS bound (inhomogeneous `K_ij`) is a LEGAL translation (analyticity via the same `hshift`) | **DERIVED** (§7.1) | `McBryanSpencer.lean:152` (per-bond `da`, free `K·Σ`) |
| rescaling the shift toward `K_R` strictly WORSENS the bare bound (`½u²−u ≥ −½`) | **DERIVED — exact** | §4.2 |
| the L1 dressing splits D1 (`x_vortex`, shift-reachable) vs D2 (`x_sw`,`x_para`, unreachable) | **DERIVED-FORM** | §5; `L1_LEMMA_2026-07-05.md §2-4`; `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` |
| on-lattice dressed-vs-bare exponent moves `≲3%`, wrong-signed, vanishing as `ln L/L²` | **NUMERIC** (L∈{16,24,32}) | §6; `dressed_ms_spotcheck.py`; `dressed_ms_spotcheck_results.json` |
| at `T_c`, bare MS loose by 66% (`η_MS=0.144` vs `η=0.238`), gap is pure D2 | **NUMERIC / DERIVED** | §6; `helicity_v3_results.json` (`K_R(T_c⁻)=0.668`, JUMP-AT-EDGE-CONFIRMED) |
| reaching `K_R` needs the RENORMALIZED-MS coarse-graining lemma, whose control step = F1 | **CONJECTURE (reduces to F1)** | §7.2; `ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2A` |
| dressed-MS as a JUMP route | **NULL — discouraged** | §8 |
| dressed-MS as a static-inhomogeneity Link-C refinement | **RESEARCH DIRECTION — mildly encouraged; candidate B1 node** | §7.1, §8 |
| `η(T_c)=1/4` / `K_R(T_c)=2/π` (the jump value) | **RIGOROUS-OPEN — IMPORTED, unchanged** | `ITEM4_RIGOROUS_STATUS_2026-07-07.md §4`; NOT touched here |

**One-line verdict.** The dressed complex translation is a legal, modest sharpening of the MS upper
bound for the substrate's STATIC coupling inhomogeneity — a real refinement of Link-C — but it is
provably blind to the FLUCTUATION renormalization `K̄ → K_R` that carries the Nelson–Kosterlitz jump:
rescaling the shift toward `K_R` only worsens the bare bound (§4.2), the on-lattice dressing is `≲3%`,
wrong-signed, and vanishing while the gap is finite (§6), and reaching `K_R` reduces to the open F1
(§7.2). **Dressed-MS is downstream of the jump, not a route to it.** `2/π` stays IMPORTED; "jump proven"
stays FORBIDDEN; the deliverable is this precise lemma statement + the discouraging numbers, tiered.

---

*Sources (file:line, load-bearing). In-tree KERNEL: `Foundation/Rung0_Substrate/McBryanSpencer.lean:56,
70,79,96,141` (the five MS nodes; `:152` the `hshift` Cauchy hypothesis), `VortexMarginality.lean:69`
(`vortex_marginality`, `F=0⟺K=2/π`). Docs: `MCBRYAN_SPENCER_LEAN_2026-07-07.md` (§1.5 MS bound, §1.6
Green profile, §5 mathlib gap), `ITEM4_RIGOROUS_STATUS_2026-07-07.md` (§1 links, §2.1-2.2 MS/FS bounds,
§4 no-value-theorem, §7 `[V-JUMP]/[V-EXP]/[V-TRANSFER]`), `ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md` (§2A
Conjecture F1, §2B bare↔dressed care, §2C Bridge B), `L1_LEMMA_2026-07-05.md` (§2 `x_sw`, §3 `x_vortex`,
§4 `x_para` — the decomposition), `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` (`x_para ~ ln L/L²`,
`C_PARA=4.6553`, size-scaling CONFIRMED), `HELICITY_V3_PREREG_2026-07-05.md` (the three named couplings;
WM FSS), `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` (bare `β_c≈1.12` vs renormalized `2/π`),
`papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55` (the Coulomb-gas
dielectric route reproducing `K_R→2/π` — the D2 mechanism). Rigs/data (this session):
`experiments/ep_kuramoto/dressed_ms_spotcheck.py` (+ `dressed_ms_spotcheck_results.json`), reusing
`l1_direct_check.py:218` (`build_frozen_vortex`), `l1_lemma_check.py` (`x_sw_pred`, `x_para_pred`,
`ARM_D`); `helicity_v3_results.json` (`jump_verdict`: `K_R(T_c⁻)=0.66758`, `β_c^WM=1.10900`,
`JUMP-AT-EDGE-CONFIRMED`). IMPORTS carried: `2/π` (Nelson–Kosterlitz jump, `[UNIV-2/π]`); `β_c≈1.12`
(Hasenbusch bare square-lattice BKT); `r*=5.905`. NO lake, NO Lean node touched, no canon tier changed;
`2/π` stays IMPORTED; "jump proven" FORBIDDEN; no git commit (orchestrator re-verifies + commits).*
