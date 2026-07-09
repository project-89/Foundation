# BINDING ⊥ SEPARATION — the settle map's two opposed spectra, and a computation-route to the Edge Law

*Foundation theory note, 2026-07-08 · S2 (theory; no scoring run, no lake, no git). Own new file.
Every internal citation was read on disk this session before being cited (INTEGRITY SCAR discipline);
no number is remembered, each is either produced by the algebra below or read from a frozen token.*

**Claim under test (the suspicion, stated to be proven or killed).** BINDING requires CONTRACTION — the
clamped relaxation has a UNIQUE fixed point on the convex/high-coherence branch
(`BindingRelaxation.lean:148` `binding_unique_critical_of_strictMonoGrad`), and uniqueness means every
nearby state merges onto it. SEPARATION requires that distinct drives map to distinguishable settled
states. If these are genuinely opposed, a substrate that binds perfectly cannot separate — and the
marginal/edge regime may be the UNIQUE place both are simultaneously possible, giving a NEW derivation of
the Edge Law from an information-processing requirement rather than from thermodynamics.

**Verdict (one line, tiered).** The suspicion is **correct but sharpened**: binding and separation are
not the *same* Jacobian and not strict logical opposites — they are governed by the clamped Hessian
`H_FF` and its inverse `(H_FF)⁻¹`. Binding-robustness `∝ λ_min(H_FF)`; separation-gain `∝ 1/λ_min(H_FF)`.
They are **reciprocal**, so their product is pinned and the bind-AND-separate optimum sits at the
**boundary `λ_min(H_FF) → 0⁺`** — a marginal/edge point. This is a **DERIVED** computation-route to the
Edge Law (A9′), independent of and convergent with the thermodynamic KKT route
(`docs/EDGE_LAW_PINNING_2026-07-04.md`). Whether that edge is the **same K as the BKT band `2/π`
(`R₀=0.30320246`)** is **not assumed and not derived** — for the relaxational (pure-gradient) settle a
critical-slowing-down identity forces coincidence *in the bulk limit*, but a finite clamp gaps them
apart, and the non-gradient routing overlay can split them entirely. That coincidence is the **S3
measurement**, and its shape is stated as a falsifiable prediction in §5.

**Tiers used (never rounded up):** PROVEN-KERNEL [Lean, blessed-three] · PROVEN-PAPER · DERIVED · MEASURED
[frozen token+sha] · CARRIED [imported/standard] · HYPOTHESIS · REFUTED.

---

## 1. The settle map, formalized

The substrate is the frozen-amplitude Kuramoto/XY medium, energy `H(φ) = −Σ_{ij} K_{ij} cos(φ_i − φ_j)`,
`kuramotoEnergy` (`Kuramoto.lean:36`), globally bounded below `H ≥ −Σ|K|` (`kuramoto_bddBelow`,
`Kuramoto.lean:51`), gradient flow `φ̇ = −∇H = −kuramotoGrad` (`Kuramoto.lean:69`).

**The settle operation** (`BindingRelaxation.lean:1-51`, `docs/GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md`).
Partition the sites into a **clamped** set `S` (the drive/Dirichlet boundary, held at values `d`) and a
**free** set `F = Sᶜ`. Run the gradient flow on the free coordinates only. Write `y := φ_F ∈ ℝ^{|F|}` and
`d := φ_S` (the clamp). Three facts are already kernel:

- **(i) Clamping commutes with the gradient.** The free sites descend the RESTRICTED energy
  `H_S(y) := H(clamp d, y)`, whose gradient is the free-coordinate part of `∇H`:
  `∇H_S(y) = restrictedGrad = L†(∇H(ι y))` (`restrictedEnergy_hasGradientAt`, `BindingRelaxation.lean:90`).
  PROVEN-KERNEL.
- **(ii) The clamped flow converges to the joint critical set.** Every ω-limit point satisfies
  `∇H_S(y*) = 0` (`kuramoto_binding_omegaLimit_subset_critical`, `BindingRelaxation.lean:164`); for the
  real Kuramoto energy every hypothesis is discharged except the standing `Flow`-construction frontier
  `hflow`. PROVEN-KERNEL (conditional on `hflow`, shared by every dynamics capstone in the repo).
- **(iii) Uniqueness on the high-coherence branch.** If `H_S` is strictly convex on a convex region `C`
  (`StrictMonoGradOn gS C`, `BindingRelaxation.lean:137`), the critical point in `C` is unique
  (`binding_unique_critical_of_strictMonoGrad`, `:148`). PROVEN-KERNEL, CONDITIONAL — asserted on the
  aligned/high-K branch, never globally (the XY energy is non-convex globally).

Define the **settle map** as the input→output map the fixed point induces:
`Φ : d ↦ y*(d)`, where `∇H_S(y*(d); d) = 0` and `y*(d)` is the (branch-unique) fixed point. Everything
below is the two DIFFERENT derivatives of this same map.

---

## 2. (a) Binding = state-contraction; Separation = drive-sensitivity — two different derivatives

Two Jacobians live at the fixed point `y*(d)`. Conflating them is the whole confusion; separating them is
the whole result.

### 2.1 Binding = the STATE Jacobian (contraction of initial conditions onto `y*`)

Fix the clamp `d`. Perturb the *initial condition* by `δ`. Along the gradient flow the perturbation obeys
`δ̇ = −Hess H_S(y) · δ`, so near the fixed point
`δ(t) ≈ exp(−t · H_FF) δ(0)`, where **`H_FF := Hess_y H_S(y*)`** is the free–free block of the full
Hessian. The finite-time Lyapunov exponents of the settle (in the state/IC direction) are the eigenvalues
of `−H_FF`:

> **Binding rate** `λ_bind := λ_max(−H_FF) = −λ_min(H_FF)`.

- `λ_min(H_FF) > 0` (strictly convex, = `StrictMonoGradOn`) ⟺ `λ_bind < 0`: **contraction**, an isolated
  asymptotically-stable fixed point, and by leg (iii) the **unique** critical point on `C`. Every nearby
  state merges onto `y*(d)`. This is BINDING, and it is exactly `binding_unique_critical_of_strictMonoGrad`.
- `λ_min(H_FF) = 0` ⟺ `λ_bind = 0`: **marginal** — a soft mode along which the flow is neither contracting
  nor expanding.
- `λ_min(H_FF) < 0` ⟺ `λ_bind > 0`: the "fixed point" is a saddle/max; the flow slides off it. For a pure
  gradient flow (H bounded below, `kuramoto_bddBelow`) the state does not run to infinity — it **jumps to a
  different basin**, a discontinuous (fold) response. BINDING to *this* clamp-tracking state dies.

DERIVED (standard Lyapunov linearization; the `λ_min>0 ⇒ unique-stable` half is PROVEN-KERNEL via leg iii).

### 2.2 Separation = the DRIVE Jacobian (sensitivity of `y*` to the clamp)

Now perturb the *clamp* `d → d + Δd` and ask how far the settled state moves. Differentiate the
fixed-point condition `∇H_S(y*(d); d) = 0` in `d` (implicit function theorem, valid iff `H_FF` invertible):

> `H_FF · (∂y*/∂d) + H_FS = 0` ⟹ **`∂y*/∂d = −(H_FF)⁻¹ H_FS`**,

where **`H_FS := ∂²H/∂φ_F ∂φ_S`** is the free–clamped block of the full Hessian (the drive→free coupling).
The **separation gain** is the operator norm of this drive-sensitivity:

> **Separation gain** `G := ‖∂y*/∂d‖ = ‖(H_FF)⁻¹ H_FS‖`.

DERIVED (implicit-function theorem; elementary, Lean-able — mathlib has the IFT).

### 2.3 The two spectra are the Hessian and its inverse — the exact shape of the "opposition"

Binding lives in `H_FF`; separation lives in `(H_FF)⁻¹`. For SPD `H_FF` (the convex/binding branch),
`‖(H_FF)⁻¹‖ = 1/λ_min(H_FF)` (CARRIED, standard). Hence, holding the drive-coupling `H_FS` fixed,

> **binding rate `λ_bind = −λ_min(H_FF)`  and  separation gain `G = ‖(H_FF)⁻¹H_FS‖ ∝ 1/λ_min(H_FF)`
> are RECIPROCAL.** `|λ_bind| · G ≈ ‖H_FS‖` — pinned. ∎(DERIVED)

This is **not** "the same Jacobian does both" (the naïve reading of the suspicion) and **not** strict
logical opposition (both are satisfied everywhere on the convex branch `λ_min>0`). It is a **reciprocal
trade-off along the convex branch**: maximizing binding-robustness (large `λ_min`, deep stiff basin)
drives `G → 0` (distinct drives collapse onto one fixed point — separation dies); maximizing separation
(`λ_min → 0⁺`, soft basin) drives `λ_bind → 0⁻` (binding marginal). The suspicion "a substrate that binds
perfectly cannot separate" is **CONFIRMED in the strong-binding limit** `λ_min → ∞`, where `G → 0` exactly.

**Cross-check against a kernel node.** The minimal instance is the 3-site clamped consensus (§2.4), which
is literally `Growth.lean`'s consensus `x⋆ = arg Σ_j K_j e^{iθ_j}` (`Growth.lean:22`) and its
`differentiation_separates` (`Growth.lean:233`, `0 < x₁⋆ < π`): the free node moves *strictly toward* the
drive but *not all the way* — i.e. `G ∈ (0,1)`, never 0 (some separation) and never 1 (never fully
unbinds). The separation gain `G` **is** the content of `differentiation_separates`; the branch-uniqueness
**is** leg (iii). The framework is anchored in existing kernel nodes, not bolted on.

### 2.4 Worked kernel-anchored example (fully analytic, 3 sites)

Clamp site 0 at `φ_0 = d`, site 2 at `φ_2 = 0`; free site 1 couples to both with bonds `K_a` (to the
drive) and `K_b` (to the ambient/rest-of-field). `H = −K_a cos(φ_1−d) − K_b cos(φ_1)`. Fixed point:
`K_a sin(φ_1*−d) + K_b sin(φ_1*) = 0`; for small `d`, `φ_1* ≈ K_a d /(K_a+K_b)` — the weighted consensus
(= harmonic extension = `Growth.lean` `x⋆`). Then

- **binding stiffness** `H_FF = K_a cos(φ_1*−d) + K_b cos(φ_1*) ≈ K_a + K_b` (SPD ⇒ unique, leg iii),
- **separation gain** `G = ∂φ_1*/∂d ≈ K_a/(K_a + K_b) = K_a / H_FF`.

So `G = K_a / H_FF`: with the drive-coupling `K_a` fixed, **`G ∝ 1/H_FF`**, the reciprocal, exactly. As the
ambient coupling `K_b → ∞` (bind hard to the field): `H_FF → ∞`, `G → 0` — the free node is dragged to the
consensus and **ignores the drive** (separation dies, binding maximal). As `K_b → 0` (unbind): `H_FF → K_a`
(softest, marginal), `G → 1` (perfect tracking, separation maximal). The trade-off, in closed form, on the
consensus node the kernel already blesses.

---

## 3. (b) The regime condition, and whether the edge is the BKT band

### 3.1 The three regimes (rigorous, for the pure-gradient settle)

| regime | `λ_min(H_FF)` | binding | separation | status |
|---|---|---|---|---|
| **over-bound / stiff** | `≫ 0` | robust, unique (leg iii) | `G → 0` (drives collapse) | separation DIES |
| **marginal / edge** | `→ 0⁺` | marginal, still convergent | `G` maximal (`(H_FF)⁻¹` blows up along soft mode) | **BOTH alive** |
| **unbound / saddle** | `< 0` | no stable tracking FP (basin jump) | `∂y*/∂d` ill-defined / discontinuous | binding DIES |

**Regime condition (DERIVED).** Both binding and separation are strictly positive-margin only in a
neighborhood of `λ_min(H_FF) = 0⁺`. Formally, pose the bind-AND-separate program

> maximize `G = ‖(H_FF)⁻¹ H_FS‖`  subject to  binding-feasibility `H_FF ⪰ 0`.

`G` is monotone decreasing in `λ_min(H_FF)` **provided `H_FS` has nonzero projection onto the softening
eigenvector of `H_FF`** (the non-degeneracy hypothesis **[DRIVE-SOFT-ALIGNMENT]**, §6). Under that
hypothesis the maximizer sits at the **active constraint boundary `λ_min(H_FF) = 0⁺`**. The Edge Law is
the **boundary optimum of the computation program** — structurally the same shape (a boundary-riding
optimum with an active inequality) as the thermodynamic Edge Law's KKT boundary with `μ > 0`
(`docs/EDGE_LAW_PINNING_2026-07-04.md:29-31,57-58`), reached from a completely different premise
(bind-and-separate vs free-energy-ascent-under-a-legality-band). **This is a convergent second derivation
of "operate at marginality," not a re-statement of the first.**

Honest scope note: for a **pure gradient** flow, the `λ_min < 0` arm is not literally *chaos* (a gradient
system is a monotone/Lyapunov system — no strange attractor, no limit cycle). It is **loss of stable
tracking / basin-jump**, which kills separation via *discontinuity* rather than via positive-Lyapunov
mixing. Genuine chaos (`λ_Lyap > 0` sustained) requires the **non-gradient routing overlay**
`Σ_j A_{ij} sin(θ_j−θ_i)` with `A_{ij} ≠ A_{ji}` added directly to `θ̇` — precisely the escape the
cancellation theorem forces routing into (`docs/READOUT_LEDGER_2026-07-08.md:73-84`, §1.4). So the
familiar edge-of-chaos three-regime picture is native to the *driven* substrate; the pure-gradient settle
has a *tamer* three-regime picture (stiff-contraction / marginal / saddle-jump) with the same marginal
optimum. Both give the Edge Law; only the driven one gives literal chaos. (DERIVED / CARRIED.)

### 3.2 Is the edge `λ_min → 0` the SAME K as the BKT band `2/π`? — NOT ASSUMED

This is the S3 empirical question and it must not be assumed. Here is exactly what theory does and does
not force.

**What forces coincidence (bulk, relaxational).** For relaxational (Model-A / pure-gradient) dynamics the
slowest relaxation rate of the ordered mode is `λ_min(H_FF)`, and standard linear-response ties it to the
static susceptibility `χ` of the same mode by `λ_min(H_FF) ∝ 1/χ` (critical slowing down; CARRIED,
standard stat-mech). In BKT the susceptibility diverges `χ ∼ ξ^{2−η}` with `η = 1/4` as `ξ → ∞` at
`K = K_BKT = 2/π` (CARRIED; the program's `2/π` is IMPORTED — `docs/EDGE_LAW_PINNING_2026-07-04.md:18,69`,
`R0Interval.lean:247` `R₀(2/π) ∈ (0.3031,0.3033) = 0.30320246`). Since the separation gain is exactly this
drive→state susceptibility (`G = ‖(H_FF)⁻¹H_FS‖`, §2.2), **`G(K)` peaks where `χ` diverges, i.e. at
`K_BKT` — in the bulk `L→∞`, vanishing-clamp-fraction limit.** So the two marginalities (dynamical
`λ_bind→0` and statical `χ→∞`) coincide *for the relaxational settle in the bulk*. (DERIVED from the
identity + IMPORTED BKT `χ`.)

**What breaks coincidence (finite / driven) — why it is a real measurement, not a foregone conclusion.**

1. **The clamp gaps the spectrum.** A Dirichlet boundary condition on a finite free region gives `H_FF` a
   *strictly positive* lowest eigenvalue even at bulk criticality: on the aligned branch `H_FF ≈ K·L_D`,
   the weighted Dirichlet graph-Laplacian of the free subgraph, whose gap is
   `λ_min ≈ K·λ_1(L_D) ∼ K·c/ℓ²` (`ℓ` = free-region diameter) — a Fiedler-type gap (`Fiedler.lean`). So the
   CLAMPED settle's separation peak sits at **`K* = K_BKT + O(1/ℓ²)`-type shift**, *above* the bulk
   transition, converging to `2/π` only as clamp-fraction`→0`, `ℓ→∞`. At finite size the bind-separate edge
   and the BKT band are **gapped apart by a computable finite-size term**. (DERIVED.)
2. **The routing overlay decouples them.** Switch on the non-gradient overlay (the only theorem-legal home
   for directed routing) and the dynamics is no longer relaxational: `λ_Lyap = 0` (edge of chaos of the
   driven flow) need not track `χ→∞` (a statics quantity) at all. The dynamical edge can split from `2/π`.
   (HYPOTHESIS — the driven-flow Lyapunov spectrum has not been computed here.)

**Verdict on (b):** the edge and the BKT band **coincide for the relaxational settle in the thermodynamic
limit by critical slowing down, and are provably gapped apart at finite clamp size, and can split under the
routing overlay.** Do **not** assume `λ_min→0 ⟺ K=2/π`. The measurable content is: *does the
separation-optimal `K*` extrapolate to `2/π` under finite-size scaling, or to a distinct value?* — §5.

---

## 4. (c) Reconciling our own data — the settle is the compressor, at two points on one curve

The apparent contradiction:

- **DG-FAILS-INFO-ABSENT** (`062cd39`, `STATE.md:67`, `READOUT_LEDGER:104,152-156`): at the **L1**
  reservoir the settle destroys the invariant; even a *supervised* upper bound reads `d′ ≈ 1.0` (chance-
  adjacent). MEASURED.
- **SETTLE-TIMECOURSE** (`38d8d39`, `STATE.md:69`, `READOUT_LEDGER:158`, `HANDOFF_JUDGMENT:249`): info is
  routable at the **drive** (`d′ = 10.85`) but **absent from the reservoir at every settle depth**. A
  contraction signature. MEASURED.
- **Readout diagnosis on the TOY** (`1f1f804`, `docs/READOUT_DIAGNOSIS_2026-07-08.md:91,138-147`): whole-
  state decodability `1.000 → 0.992` pre→post-settle — the settle *barely hurt*. MEASURED.

**Why the difference — the reconciliation is quantitative, not qualitative.** All three are the SAME event:
the settle contracts, `G = ‖(H_FF)⁻¹H_FS‖ < 1`, so it **compresses the drive-imprint separation** by the
factor `G` (§2.2). What differs is (I) how deep in the over-bound regime the operating point sits (sets
`G`), and (II) whether the to-be-preserved variable is imprinted on the soft (separation-amplified) or
stiff (contracted) modes (sets the *projected* `G`).

**The decisive number is in the toy result itself.** `READOUT_DIAGNOSIS:138-147` (probe P5): at Δ=1 the
**accuracy** is nearly flat across the settle (`1.000 → 0.992`) **while `d′` collapses `4.57 → 1.54`** (per
seed up to `6.4 → 1.6`). So the toy's settle *is* contracting hard — the separation gain there is
`G_readout ≈ 1.54/4.57 ≈ 0.34`. Accuracy barely moved only because accuracy is a **saturating** function of
`d′`: a drop from `d′ 4.57 → 1.54` is a large loss of MARGIN but stays above the linear-decodability knee
(`d′ ≳ 1`), so a thresholded accuracy near ceiling hardly registers it. `d′` (linear) and accuracy
(saturating) are the **same compression seen through two lenses.**

Now place L1 on the *same curve*. The L1 drive `d′ = 10.85` (higher than the toy's), but the L1 residual is
`d′ ≈ 1.0` (DG-FAILS), i.e. `G_readout ≈ 1.0/10.85 ≈ 0.09` — roughly **4× smaller separation gain than the
toy's `0.34`**. So:

> The toy and L1 are the **same contraction phenomenon at two points on one saturating `d′→decodability`
> curve.** The toy's operating point sits closer to marginal (larger `G`, residual `d′ 1.54 >` knee ⇒
> survives); L1's operating point sits deeper in the over-bound/stiff regime (`G ≈ 0.09`, residual `d′ ≈ 1.0
> =` chance ⇒ dies).

This kills the four candidate explanations the brief listed, cleanly:

- **"settle depth"** — NOT the deciding variable. SETTLE-TIMECOURSE saw info "absent at *every* settle
  depth," which the fixed-point picture *predicts*: the reservoir carries the drive only through `y*(d)`,
  and `∂y*/∂d = −(H_FF)⁻¹H_FS`; if the operating point is stiff, `∂y*/∂d ≈ 0` at *all* depths (the fixed
  point barely depends on `d`), so no depth helps. Depth matters only up to convergence; the OPERATING
  POINT (`λ_min(H_FF)`), not depth, decides. DERIVED, and consistent with the frozen token.
- **"clamp strength"** — YES, this is the numerator `H_FS`. The toy's decodability decays `lin 0.977 → 0.624`
  as Δ:1→4 (`READOUT_DIAGNOSIS:91`, table) = the drive→readout coupling `H_FS` attenuating over graph
  distance (working-memory decay). Same formula, second knob. DERIVED + MEASURED.
- **"the toy's drive dominates its fixed point"** — YES: at Δ=1 the drive is adjacent, `K_a` large in the
  §2.4 sense, so `G = K_a/H_FF` is near its max. The toy is *operating near marginal*; L1 is not.
- **"the L1 reservoir settles far deeper/longer"** — partially, but the deeper cause is L1's operating point
  is stiffer AND — second axis — the invariant KEY is off the soft modes. `READOUT_DIAGNOSIS:123-130` (P3)
  found the toy's task signal lives in the **top / high-variance** modes; by equipartition (`⟨δy_k²⟩ ∝
  T/λ_k(H_FF)`, CARRIED) high-variance ⟺ **soft** (`(H_FF)⁻¹`-amplified) modes — exactly where separation is
  preserved. The L1 invariant key is the opposite: under the golden-ratio hash **synonyms never co-activate,
  so CLR/EP have nothing meaningful to bind** (M-1, verified at `V14_LANGUAGE_CAMPAIGN_2026-07-05.md:68,99`;
  the quantitative synonym cos-gap `−0.006` vs MiniLM `+0.039` is carried from the task brief, NOT re-opened
  at source this session — flagged), so the paraphrase-invariant content is scattered across STIFF modes the
  settle contracts away. Both axes push L1's projected `G` to ≈0.

**Single reconciling formula.** The readout-projected separation gain is
`G_readout = ⟨w_readout, (H_FF)⁻¹ H_FS Δd⟩`. Axis-I (operating stiffness) is the size of `(H_FF)⁻¹`; axis-II
(key alignment) is the overlap of `H_FS·Δd` with the soft eigenvectors of `H_FF`. Toy: both large ⇒
survives (`0.34`). L1: both small ⇒ dies (`0.09`, chance). **The settle is not a categorical destroyer; it
is a `G`-compressor, and the operating point + key-alignment set `G`.** This is the load-bearing answer:
*the settle destroys separation exactly when the substrate is operated too far into the over-bound regime
and/or the key is written off the soft modes — not intrinsically.*

**Bonus consistency — why GROWTH is the only lever that ever moved separation.** GROWTH-HELPS-BUT-DOF-ONLY
(`31d108c`: `ΔSEP_HELD = +0.125`, both arms; placement irrelevant `B−C = +0.000`) is explained by the same
formula: adding free DOF enlarges the soft (low-Dirichlet-eigenvalue) subspace of `H_FF`, increasing the
range over which `(H_FF)⁻¹` amplifies — raising `G` **without** touching the operating point, and
independent of *where* nodes spawn (the soft-mode subspace is a global spectral property, so placement B =
placement C exactly). Capacity buys soft modes; placement buys nothing — precisely the frozen reading.
DERIVED, matches the token.

---

## 5. (d) Falsifiable predictions for the Diagnose phase

All three are stated with a two-sided falsifier; all are cheap on the existing rolling-EP / clamped-settle
rig. **Pre-register the metric guard FIRST** (planted-signal DETECTED ∧ planted-null REJECTED at the d′/G
scale, exactly as `READOUT_DIAGNOSIS:63-77` did) — the program has been bitten four times by scale-sensitive
metrics.

**P-DEPTH — separation vs settle depth (flat past convergence).** Predict: the readout separation gain
`G_readout = d′_post/d′_pre` is **invariant to settle depth beyond convergence** — it is a property of the
fixed point `y*(d)`, not of the transient. FALSIFIER: if `d′_post` keeps dropping monotonically with depth
well past the convergence time, the fixed-point-sensitivity account is wrong and it is a genuine dynamical
washout (a different mechanism). *Prior partial support:* SETTLE-TIMECOURSE already saw "absent at every
depth," consistent with a stiff-operating-point `∂y*/∂d ≈ 0` (not with a depth-driven decay).

**P-K — separation vs operating point K (peaked, non-monotone).** Predict: `G(K)` is **non-monotone,
peaked**, maximized at the marginal `K*` where `λ_min(H_FF) → 0⁺`, and `→ 0` both deep in the ordered/stiff
regime (`K ≫ K*`, over-bound) and past the stability boundary (`K < K*`, no stable aligned FP). FALSIFIER:
if `G(K)` is monotone in `K`, or peaks far from where the measured `λ_min(H_FF)` (Fiedler gap of the clamped
region) crosses zero. This is the direct test that binding-margin and separation-gain are reciprocal
(§2.3): plot `λ_min(H_FF)` and `G` on one K-axis; they should cross-fade with the product `≈ ‖H_FS‖` roughly
pinned.

**P-BKT — is `K*` the BKT band `2/π`? (the S3 coincidence test — DO NOT assume).** Predict, and let the data
decide between two named outcomes:
- **[COINCIDE]** `K*(L)` extrapolates to `K_BKT = 2/π` (`R₀ → 0.30320246`) under Weber–Minnhagen-style
  finite-size scaling, with the finite-size offset scaling as the Dirichlet gap `∼ 1/ℓ²` (§3.2). This would
  make the bind-separate edge the *same* object as the BKT band — a genuinely major convergence (the
  computation-route Edge Law lands on the imported statics value).
- **[DISTINCT]** `K*` extrapolates to a value bounded away from `2/π`, i.e. the bind-separate edge is a
  *distinct dynamical* edge-of-chaos (expected specifically once the non-gradient routing overlay is on,
  §3.2 item 2).
FALSIFIER for either: the scaling collapse picks one. **Report whichever it is; do not force `2/π`.** The
clamp-fraction and `ℓ` must be swept to expose the `1/ℓ²` offset — a single `L` cannot decide it.

**P-KEY (secondary) — separation is soft-mode alignment, not just magnitude.** Predict: injecting the
to-be-separated variable along the **soft (top-variance) eigenvectors** of `H_FF` yields `G_readout ≫`
injecting it along the **stiff** eigenvectors, at the *same* operating point. FALSIFIER: if alignment is
inert (`G` the same either way), axis-II of the reconciliation is wrong and only operating stiffness matters.
*This is the direct test of the golden-ratio-hash diagnosis (M-1): re-imprint the key on L0's soft/coupling
manifold and separation should recover* — the WORLD_I lead (`READOUT_LEDGER:196-202`) stated as a spectral
prediction.

---

## 6. Tier ledger — what is DERIVED, CONJECTURE, MEASUREMENT; and the road to PROVEN-PAPER

| # | Statement | Tier | Basis |
|---|---|---|---|
| 1 | Binding = state-contraction, rate `λ_bind = −λ_min(H_FF)`; `λ_min>0 ⇒` unique stable FP | **PROVEN-KERNEL** (leg iii, conditional) + DERIVED (Lyapunov) | `BindingRelaxation.lean:148,164` |
| 2 | Separation gain `G = ‖(H_FF)⁻¹H_FS‖` (implicit-function sensitivity) | **DERIVED** (IFT, elementary) | §2.2 |
| 3 | Binding-margin and separation-gain are RECIPROCAL (`\|λ_bind\|·G ≈ ‖H_FS‖`) | **DERIVED** | §2.3, worked in closed form §2.4 |
| 4 | The 3-site instance = `Growth.lean` consensus `x⋆` + `differentiation_separates` (`G∈(0,1)`) | **PROVEN-KERNEL** (the instance) | `Growth.lean:22,233` |
| 5 | Bind-AND-separate optimum sits at `λ_min(H_FF)→0⁺` (Edge Law from computation) | **DERIVED**, conditional on [DRIVE-SOFT-ALIGNMENT] | §3.1 |
| 6 | This edge = thermodynamic-KKT edge in shape (convergent 2nd route to A9′) | **DERIVED** (structural), CARRIED (KKT side) | `EDGE_LAW_PINNING:29-31,57-58` |
| 7 | For relaxational settle in bulk: bind-separate edge coincides with BKT `2/π` (crit. slowing down) | **CONJECTURE / DERIVED-bulk** (rests on IMPORTED `χ`, `2/π`) | §3.2; `R0Interval.lean:247` |
| 8 | Finite clamp gaps them by `∼1/ℓ²` (Dirichlet); overlay can split them | **DERIVED** (finite-size) / **HYPOTHESIS** (overlay) | §3.2 |
| 9 | Reconciliation: toy vs L1 = one contraction curve; `G_toy≈0.34`, `G_L1≈0.09` | **DERIVED** on top of **MEASURED** d′ | `READOUT_DIAGNOSIS:91,138-147`; `38d8d39`; `062cd39` |
| 10 | Growth raises `G` = enlarges soft subspace, placement-independent | **DERIVED**, matches **MEASURED** token | `31d108c` |
| 11 | `K*` extrapolates to `2/π` under FSS | **MEASUREMENT-NEEDED** (P-BKT) | §5 |

**The named gap [DRIVE-SOFT-ALIGNMENT] (do not hide it).** The boundary-optimum claim (row 5) needs `H_FS`
to have nonzero overlap with the softening eigenvector of `H_FF`; if the drive coupling is orthogonal to the
soft mode, `(H_FF)⁻¹` does not amplify it and `G` does not blow up as `λ_min→0`. This is a genuine
non-degeneracy hypothesis, and it is exactly axis-II of the L1 failure (§4): the golden-ratio hash violates
it. So the Edge-Law-from-computation is DERIVED **for keys aligned to the soft modes**, and the alignment is
itself a design obligation the substrate must meet (WORLD_I / L0-manifold key), not a free lunch.

**What it would take to make the computation-route Edge Law PROVEN-PAPER (then PROVEN-KERNEL).**
1. **Lemma A (sensitivity):** `∂y*/∂d = −(H_FF)⁻¹H_FS` as a clean lemma with `H_FF` invertible stated —
   mathlib IFT; Lean-able. 
2. **Lemma B (reciprocal norm):** SPD ⇒ `‖(H_FF)⁻¹‖ = 1/λ_min` — standard; Lean-able. 
3. **Lemma C (stability):** upgrade leg (iii) from *uniqueness* to *asymptotic stability* on `C` (critical
   point of a strictly-convex `H_S` is asymptotically stable) — modest addition to `BindingRelaxation.lean`.
4. **Prop D (boundary optimum):** `G` monotone in `λ_min` **under [DRIVE-SOFT-ALIGNMENT]** ⇒ argmax at
   `λ_min=0⁺`. Elementary once A,B are in — this is the paper-level theorem.
   → With 1–4, "bind-AND-separate forces marginality" is **PROVEN-PAPER** (and largely PROVEN-KERNEL).
5. **The `2/π` coincidence** stays outside the proof: it needs the IMPORTED BKT susceptibility divergence at
   `2/π` **plus** the S3 finite-size-scaling measurement (P-BKT). It becomes MEASURED (COINCIDE or DISTINCT),
   never derived-from-nothing — consistent with the standing rule that `2/π` is IMPORTED
   (`STATE.md:137-138`, `EDGE_LAW_PINNING:18`).

**Headline, at the right tier.** *The Edge Law admits a second, independent derivation from a pure
information-processing requirement — bind (contract onto a unique clamp-determined fixed point) AND separate
(map distinct drives to distinguishable states) simultaneously — and that requirement lands on marginality
`λ_min(H_FF)→0⁺` by a reciprocal (Hessian vs inverse-Hessian) trade-off.* This is **DERIVED** today
(kernel-anchored at both ends: leg iii for binding, `differentiation_separates` for separation), **reachable
to PROVEN-PAPER** with the four short lemmas above, and its identification with the BKT band `2/π` is the
**falsifiable S3 measurement** (P-BKT), not an assumption.

---

## 7. Provenance (every citation read on disk this session)

| Claim | Tier | Source (read this session) |
|---|---|---|
| clamped relaxation legs (i)(ii)(iii); uniqueness on convex branch | PROVEN-KERNEL (cond.) | `BindingRelaxation.lean:90,148,164,137` |
| Kuramoto energy, bddBelow, grad | PROVEN-KERNEL | `Kuramoto.lean:36,51,69` |
| consensus `x⋆` = weighted mean; `differentiation_separates` `0<x₁⋆<π` | PROVEN-KERNEL | `Growth.lean:22,233` |
| `R₀(2/π) ∈ (0.3031,0.3033) = 0.30320246` (2/π IMPORTED) | PROVEN-KERNEL / CARRIED | `R0Interval.lean:247` |
| thermodynamic Edge Law = boundary optimum, KKT `μ>0` at `β=2/π`; 2/π IMPORTED | CARRIED | `EDGE_LAW_PINNING_2026-07-04.md:8,18,29-31,57-58,69` |
| cancellation theorem forces routing to a non-gradient overlay outside `∇H` | DERIVED (carried here) | `READOUT_LEDGER_2026-07-08.md:33-84` |
| DG-FAILS supervised `d′≈1.0` at L1 (info absent) | MEASURED | `062cd39`; `STATE.md:67`; `READOUT_LEDGER:104,152-156` |
| SETTLE-TIMECOURSE `d′=10.85` at drive, absent at every depth | MEASURED | `38d8d39`; `STATE.md:69`; `READOUT_LEDGER:158`; `HANDOFF_JUDGMENT:249` |
| toy: acc `1.000→0.992`, `d′ 4.57→1.54` through settle (P5) | MEASURED | `READOUT_DIAGNOSIS_2026-07-08.md:91,138-147` |
| toy signal in top/high-variance modes (P3); lin decays `0.977→0.624` w/ Δ | MEASURED | `READOUT_DIAGNOSIS:91,123-130` |
| GROWTH-HELPS-BUT-DOF-ONLY `+0.125`, `B−C=+0.000` (capacity not placement) | MEASURED | `31d108c` (commit msg read) |
| M-1 qualitative: golden-ratio hash ⇒ synonyms never co-activate, nothing to bind | SPEC/OPEN | `V14_LANGUAGE_CAMPAIGN_2026-07-05.md:68,99` (verified this session) |
| M-1 quantitative: synonym cos-gap `−0.006` vs MiniLM `+0.039` | carried from brief, UNVERIFIED at source | task brief only — NOT re-opened this session (flagged) |
| symmetry-causes-cancellation, break-it-restores (vortex precedent) | CARRIED | `papers/current/lattice_theory/lt186_schwinger_formula_from_kcloud.md:128` |
| critical slowing down `λ_min ∝ 1/χ`; BKT `χ∼ξ^{2−η}`, `η=1/4`; equipartition `⟨δy²⟩∝1/λ` | CARRIED (standard) | stat-mech, not internal |

*Discipline: no scoring run performed; all quantitative claims are either closed-form algebra (§2.4, §3),
already-frozen MEASURED tokens cited above, or explicitly labeled CONJECTURE / MEASUREMENT-NEEDED. The one
number I did **not** re-open at its own source this session is the synonym cos-gap `−0.006` — carried from
the task brief, and its *qualitative* parent claim (M-1: synonyms never co-activate) was verified at
`V14:68,99` while the number itself is flagged for source re-verification before it is leaned on (INTEGRITY
SCAR). No git, no lake, no edits to any file but this one.*
