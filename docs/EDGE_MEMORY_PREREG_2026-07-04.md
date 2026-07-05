# THE EDGE-MEMORY TEST — algebraic memory in the marginal critical PHASE + FROZEN pre-registration (2026-07-04)

**STATUS: THEORY (§1–2, labeled per claim) + FROZEN PRE-REGISTRATION (§3, never edited after this
commit). NO VERDICT RUN in this document — the test is registered, not executed. A machinery SMOKE
(§6) was run to prove the rig works; the verdict grid is GATED on this file being git-committed
BEFORE launch (`experiments/ep_kuramoto/edge_memory_test.py` refuses `--run` until then).**

This registers the **last untested regime for the memory-law arc: CRITICALITY.** The three prior
memory-law probes all sat the vehicle in a BULK phase and all came back NULL:

| probe | regime probed | result |
|---|---|---|
| `BASIN_CREDIT_T_2026-07-04.md` | T>0 basin credit, deep-basin bulk | NULL — no Goldilocks (tension survived its own falsifier, ΔH=0.026) |
| `OMEGA_VEHICLE_TEST_2026-07-04.md` | ω on generic spin-glass W | NULL-by-CHAOS (PINNED→chaos, no clean racetrack) |
| SU(2)/skyrmion assessment | static topological field | family-resemblance only (energetic, order-blind) |

None tuned the vehicle **AT the edge.** `HARMONIC_SECTOR_FRONTIER_2026-07-04.md §8.1` closed the ω arc
with an explicit, labeled OPEN HYPOTHESIS: *"harmonic memory does NOT form on generic coupling; whether
it forms at criticality is open… a NEW pre-registered test (structured or critically-tuned W), not a
rescue of this one."* This document is that new test.

**The prediction under test (the EDGE-MEMORY LAW).** At the BKT edge, and **through the quasi-ordered
critical PHASE below it**, memory decays as a **POWER LAW** — algebraic, scale-free: the *third kind* of
memory, neither the exponential-fast ripple of the disordered bulk nor the discrete π₀ cliff of the
deep basin. The leading memory-decay modulus λ_mem sits **at ~0 (marginal) across a WINDOW around the
edge** (a whole PHASE, not a knife-edge point), versus |λ_mem| ≫ 0 (fast forgetting) in the bulk. This
is nature's 1/f / critical-avalanche signature, and distinguishing a marginal **PHASE** (BKT) from a
marginal **POINT** (an ordinary transition) is the sharpest available signature.

**Label discipline** (house style, `OMEGA_VEHICLE_PREREG_2026-07-04.md §label-discipline`):
STANDARD / DERIVED / EMPIRICAL / DESIGN-CHOICE / CONJECTURAL. Never round up. A NULL is a result.
**We were burned three times by the same-word trap** (holonomy=backprop `BRIDGE_TEST`; skyrmion=energetic
`TOPOLOGICAL_ELIGIBILITY_TRACE`; ω=chaos `OMEGA_VEHICLE_TEST`) — so the same-word guards (§3.5) are
paramount and gate every "power law", "edge", and "marginal" claim.

**THE STANDING IMPORT (say it plainly, everywhere).** `K_BKT = 2/π` is the **program's one import**
(`decalibration_cert.py:47-48`: *"K_BKT = 2/π itself remains the program's one import"*). This test does
**NOT derive 2/π from nothing.** It asks a different question: **GIVEN the import that puts the legality
edge at β = 2/π, do the memory-law criticality signatures actually appear there — i.e. what does "the
system sits at the edge" MEAN dynamically?** The answer, if the law holds, is: *sitting at the edge means
your memory is algebraic and marginal.* That is the WHY-it-sits-there content, not a re-derivation of the
number.

---

## 0. What this document establishes

1. **[DERIVED — the identity that makes this the edge]** The legality band's hot edge is DEFINED by
   `R₀(K/D_high) = τ* = R₀(K_BKT)` ⇒ `K/D_high = K_BKT = 2/π` ⇒ `D_high = πK/2` — **the band edge IS the
   BKT line in (K,D)**, `β_edge = K/D_high = 2/π` exactly (`certs/lt03_decalibration/decalibration_cert.py:13-16,102-107`,
   re-computed to ~2e-15). So "tune the vehicle to the edge" = **set β = K/D to 2/π** (§1.1). This is a
   von-Mises / mean-field-connectivity statement; the 2D-XY LATTICE geometry has its OWN BKT line at a
   DIFFERENT β (see subtlety §1.4). Same-word guard: `β_MF = 2/π` ≠ `β_BKT^lattice`.

2. **[DESIGN — two vehicles, both-way honest]** "Tune to the edge" is operationalized two ways:
   **(i) PRIMARY — a 2D XY lattice patch on a torus** (uniform W>0, β swept through 2/π) — the HONEST BKT
   geometry, since BKT is DEFINED on the 2D XY model. **(ii) SECONDARY — the generic dense random-sign
   (spin-glass-class) vehicle graph at its OWN synchronization edge** — a DIFFERENT transition
   (mean-field/frustrated, NOT BKT — NAMED), expected to give the ORDINARY-POINT control (§1.5). The
   CONTRAST lattice-PHASE vs generic-POINT is the discriminating test.

3. **[DERIVED-STANDARD — the memory-law prediction]** In the QLRO critical phase the single-site
   (spin-wave) phase autocorrelation is ALGEBRAIC, `A(t) ~ t^{−η/2}` with `η = D/(2πK)` **varying
   continuously through the phase** (a marginal PHASE); above T_BKT vortices proliferate and `A(t) ~
   exp(−t/τ)` (a gapped bulk). This continuously-varying-exponent marginal phase is the textbook BKT
   dynamical signature (§2.1).

4. **[FROZEN PREREG]** The frozen metrics (§2), sweep (§3.0), thresholds, and both-way falsifiers
   EDGE-MEMORY-CONFIRMED / ORDINARY-POINT / NULL (§3.4), plus the SAME-WORD GUARDS (§3.5): the
   log-log-mirage guard (the exponential fit must FAIL by curvature, not merely fit worse), the
   edge-location guard (mean-field β ≠ lattice β), and the chaos guard (λ_lyap sign is landscape
   curvature, NOT the ω-restored deterministic chaos of `OMEGA_VEHICLE_TEST`).

5. **[CONJECTURAL — the law candidate this feeds]** If confirmed, the result is the empirical face of the
   **K_BKT-pinning-as-CONSTRAINED-ASCENT** law (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md`, the shared
   context below): CLR pushes INTO the legality boundary; the boundary IS the BKT line; the homeostatic
   optimum is the **boundary case of KKT** (`Foundation/Rung0_Substrate/KKT.lean:72,163` —
   `kkt_stationarity_1d` + `gibbs_kkt_stationarity`, interior⇒μ=0 / boundary⇒μ>0); A9′ is the bang-bang
   homeostat oscillating against the edge (`UNIFIED_FUNCTIONAL_CONSTRAINED §(ii):274-280`). The
   memory-law signature is *what living at that boundary FEELS like from inside the dynamics.* This
   linkage is CONJECTURAL and is NOT itself tested here.

---

## 1. What "tune the vehicle to the edge" MEANS precisely (the derivation)

### 1.1 The edge is the BKT line: β = K/D = 2/π [DERIVED, cert-verified]

The legality band's hot edge is fixed by the identity (`decalibration_cert.py:87-109`):
`τ* := R₀(K_BKT) = I₁(2/π)/I₀(2/π) = 0.30320246`; the inverse-Bessel root of `I₁(x)/I₀(x) = τ*` is
`x* = K_BKT = 2/π` to ~2e-15; hence `D_high = K/x* = πK/2` EXACTLY, i.e. `β_edge = K/D_high = 2/π`. R₀ is
strictly increasing (`Foundation/Rung0_Substrate/R0Monotone.lean:215 R0_strictMonoOn`, kernel), so the
root is unique — the edge is a single well-defined β. **Control convention (frozen):** the noisy Kuramoto
/ stochastic-XY dynamics `θ̇ = −∇H + √(2D)·ξ` (Euler–Maruyama `√(2D·dt)`, matching
`ep_kuramoto/sigma_dot_instrument.py:209`, D ≡ temperature T) has the single control `β = K/D`. We FIX
D = 1 and set K = β, sweeping β through 2/π. Cold/ordered = high β; hot/disordered = low β.

### 1.2 The memory metric: two-time phase autocorrelation of the spin-wave field [DERIVED-STANDARD]

Memory = the stationary autocorrelation of a perturbation (fluctuation–dissipation). The PRIMARY
observable is the **single-site two-time phase autocorrelation in the global-phase-subtracted frame**:
`φ_i(t) = θ_i(t) − θ̄(t)`, `θ̄ = arg(Σ_j e^{iθ_j})`;
`A(t) = ⟨cos(φ_i(t₀+t) − φ_i(t₀))⟩` averaged over sites i and origins t₀. Rotation-invariant (a phase
difference). WHY subtract θ̄ (a frozen DESIGN-CHOICE and a same-word/zero-mode guard, §3.5): the global
rotation is a Goldstone zero mode that DIFFUSES (`Var(θ̄) ~ 2Dt/N`), so an un-subtracted A(t) carries a
spurious slow EXPONENTIAL envelope `exp(−Dt/N)` that dominates the tail and MASKS the algebraic spin-wave
decay — a mislabeled-exponential trap **directly observed during rig construction** (un-subtracted QLRO
A(t) read exp-favoured despite a decade-stable α). Removing the k=0 mode isolates the spin-wave
(relative-phase) memory the edge-theory is about.

### 1.3 The BKT prediction on A(t) [DERIVED-STANDARD]

For overdamped (model-A) dynamics of the 2D XY field, in the quasi-ordered (QLRO / spin-wave) phase the
relative-phase variance grows logarithmically, `⟨(Δφ_i)²⟩ ≈ (D/2πK)·ln(t/t₀)`, so
`A(t) = exp(−½⟨(Δφ)²⟩) ~ t^{−η/2}`, `η = D/(2πK)` — an **ALGEBRAIC** decay whose exponent varies
CONTINUOUSLY through the phase (η→0 deep-cold, η→¼ at T_BKT). Above T_BKT vortices unbind, a finite
correlation length ξ appears, and A(t) → `exp(−t/τ)` — **EXPONENTIAL**. So:
- **critical PHASE (β ≳ β_BKT^lattice):** power-law A(t), marginal (slow) memory — over a WINDOW.
- **disordered bulk (β < β_BKT^lattice):** exponential A(t), fast (gapped) memory.

### 1.4 SUBTLETY (named): the mean-field import 2/π ≠ the lattice's OWN BKT β [DERIVED-STANDARD + honest gap]

The import `β_MF = 2/π ≈ 0.637` is a **von-Mises / mean-field-connectivity** critical ratio (the
self-consistent single-site order parameter R₀). The **true 2D-XY lattice BKT** is at `T_BKT ≈ 0.893 J`
(Hasenbusch 2005), i.e. `β_BKT^lattice = (J/T)_c ≈ 1.12` — a DIFFERENT number, because mean-field
overestimates T_c. **This is a same-word hazard and we NAME it:** the rig reports the lattice's OWN
measured edge (from the r(β) rise / order-parameter scaling) AND where 2/π falls relative to it. The
edge-memory LAW (algebraic marginal PHASE at criticality) is what is tested; the exact β-LOCATION of the
edge is geometry-dependent and is a measured output, not an assumption. **This does not weaken the import
claim** — it sharpens it: "the system sits at the edge" is a statement about the dynamical REGIME
(algebraic/marginal), and the mean-field β = 2/π is the connectivity-appropriate coordinate of that regime.

### 1.5 The generic-W secondary is a DIFFERENT transition (NAMED) [DESIGN-CHOICE]

Vehicle (ii) is the dense symmetric random-sign W (the `ep_vehicle.make_weights` class): frustrated
⇒ **mean-field / spin-glass** synchronization, NOT BKT — a different universality class, labeled as such.
Its ordered side is genuinely GAPPED (mean-field order = massive), so it is expected to be the
**ORDINARY-POINT control**: marginal only AT its own β_c^gen (measured), exponential/fast on both sides.
The predicted CONTRAST — lattice = marginal PHASE (wide plateau), generic = marginal POINT — is the
crux of the both-way design. If the generic graph ALSO showed a wide marginal phase, that would UNDERCUT
BKT-specificity and is reported loudly.

### 1.6 The λ axes and the honest three-regime picture [DERIVED + same-word guard]

- **λ_mem (PRIMARY marginality axis):** `τ_e` = the lag at which A(t) first falls to 1/e; `λ_mem = 1/τ_e`.
  Slow (large τ_e, λ_mem≈0) = MARGINAL; fast = BULK. Power-law A(t) stays above 1/e for a long time ⇒
  τ_e large ⇒ marginal; a gapped exponential crosses 1/e fast ⇒ bulk. A marginal WINDOW (a contiguous run
  of marginal β) = the BKT critical PHASE; a marginal POINT = an ordinary transition.
- **λ_lyap (SECONDARY diagnostic):** the Benettin finite-time Lyapunov exponent of the deterministic
  tangent along the noise-driven stationary trajectory. **Same-word guard (paramount):** this is NOT the
  deterministic chaos of the ω-restored `OMEGA_VEHICLE_TEST` — the flow here is a relaxational GRADIENT
  flow. λ_lyap is the SIGN of the mean local landscape curvature: **coherent/ordered ⇒ positive weighted
  Laplacian Hessian ⇒ λ_lyap < 0 (stiff bowl); disordered/rough ⇒ indefinite Hessian along the noisy path
  ⇒ λ_lyap > 0 (locally expanding).** The sign crossing near the edge is a corroborating marginality
  signal, reported not adjudicated. **The task's "λ>0 chaos bulk" does NOT exist in this no-ω gradient
  flow** — the two lattice bulks are deep-ordered-stiff (λ_lyap<0) and disordered-rough (λ_lyap>0), BOTH
  fast-memory (|λ_mem|≫0); the λ>0 *chaos* regime is the ω-restored phenomenon, cross-referenced not
  claimed here.

---

## 2. FROZEN METRICS

### 2.1 PRIMARY observable A(t) and its autocorrelation

`A(t)` as defined in §1.2, computed by per-site FFT autocorrelation of the stored complex
`ζ_i = e^{iθ_i}·conj(û)`, û = unit global phase, averaged over `N_CORR_SITES = 256` sites, normalized
`A(0)=1` (`edge_memory_test.py:phase_two_time_acf:291`). SECONDARY corroborating observables (reported,
NOT adjudicated): the global order-parameter fluctuation autocorrelation and the bond-energy fluctuation
autocorrelation.

### 2.2 THE FROZEN FITTER — exp vs power-law model comparison + anti-mirage guard (`fit_memory:389`)

Fit both models on the SAME window `[t_lo, t_hi]`, in log space, by OLS:
- **exponential** `A = a·exp(−t/τ)` (log A vs t),  **power law** `A = b·t^{−α}` (log A vs log t).

Window (frozen): `t_lo = T_LO_SKIP_TIME = 0.5` time-units (skip the microscopic ballistic head — fit the
ASYMPTOTIC tail, standard critical-dynamics practice); `t_hi` = the noise-floor crossing (`C_FLOOR=1e-3`),
capped for the LATTICE at `FSS_TAIL_FRAC·L²/K` (fit BELOW the finite-size relaxation time `t_FSS ~
L²/(K(2π)²)`; fitting past it hits the L-dependent QLRO plateau and flattens the slope).

Model comparison rule (frozen — the four TEETH; the task's demand = *"require the EXPONENTIAL fit to FAIL,
not just the power fit to pass; guard the log-log mirage"*):
1. **decisive AIC:** `ΔAIC = AIC_exp − AIC_pow ≥ DAIC_MIN = 10` (power decisively better; Burnham–Anderson).
2. **power fits well:** `R²_pow ≥ POW_R2_MIN = 0.98`.
3. **DECADE-STABLE slope:** `|α_1st-half − α_2nd-half| / α_full ≤ ALPHA_DRIFT_MAX = 0.25`. A scale-free
   law has the SAME log-log slope in the first and last half-decade; **a stretched exponential / crossover /
   lazy-log-log MIRAGE steepens** — this is the primary mirage killer.
4. **the EXPONENTIAL FAILS by curvature:** the exp-residual systematic bow ≥ `CURV_RATIO_MIN = 3×` the
   power-residual bow (`curv_ratio = bow_exp/bow_pow ≥ 3`), i.e. the exponential is the WRONG functional
   SHAPE — not merely a slightly worse fit. **Why the bow-ratio and not an absolute runs test:** with
   thousands of lag points the Wald–Wolfowitz runs-z grows as √n for ANY tiny systematic deviation, so an
   absolute `|z|<3` "structureless" cut is unachievable and inappropriate; the curvature RATIO is the
   n-robust form. (runs-z IS reported as a diagnostic.)
Plus **α ∈ (0.01, 2.0)** (physical band; QLRO α = η/2 can be ~0.03) and **≥ MIN_DECADES = 2** decades of
lag for a POWER verdict (a scale-free claim needs ≥2 decades).

Verdict tokens per cell (frozen, loud, never relabeled):
- **POWER** iff (decades≥2) ∧ (1)∧(2)∧(3)∧(4) ∧ (α in band).
- **EXPONENTIAL** iff `ΔAIC ≤ −10` ∧ `R²_exp ≥ 0.98` ∧ `curv_ratio ≤ 1/3` (a fast bulk exponential needs
  no 2-decade span).
- **AMBIGUOUS(<specific reason>)** otherwise — e.g. `power-favoured-but-insufficient-range`,
  `exp-not-worse-shape(curv_ratio=…)` (the mirage caught), `slope-drifts(…)`, `dAIC-indecisive`.

### 2.3 λ_mem marginality (`lambda_mem:473`, frozen)

`τ_e` = 1/e-crossing lag of A(t) in TIME units (censored at the record end if A never crosses 1/e =
strongly marginal). **MARGINAL** iff `τ_e ≥ TAU_MARG_TIME = 5.0`; **BULK** iff `τ_e ≤ TAU_BULK_TIME = 0.5`.

### 2.4 λ_lyap Benettin FTLE (`lyapunov_lattice:500`, frozen, SECONDARY)

Leading finite-time Lyapunov exponent of the deterministic tangent `u̇ = −Hess(θ(t))·u` along the noisy
trajectory, renormalized every `LYAP_RENORM_EVERY = 10` steps. Reported with the §1.6 curvature-sign
reading. NOT adjudicated as a chaos detector (same-word guard).

### 2.5 Regime read-out per (β, seed)

r_mean (order), the fit token, τ_e (marginal/bulk), λ_lyap. A per-cell REGIME LABEL (`_cell_label:619`):
**POWER-MARGINAL** (POWER ∧ marginal — the critical signature) / **MARGINAL-UNRESOLVED** (marginal ∧
power-favoured but shape not certified, e.g. near-flat deep-QLRO or <2 decades — corroborates the plateau)
/ **BULK** (not marginal = fast) / **OTHER**.

---

## 3. FROZEN PRE-REGISTRATION

**Freeze semantics** (`OMEGA_VEHICLE_PREREG_2026-07-04.md §freeze`): §1–3 are frozen at this commit; the
verdict run is GATED on this file being git-committed BEFORE launch (`edge_memory_test.py:prereg_committed`
enforces it — `git ls-files` + clean-tree check); a smoke record (§6) and the verdict are appended below
the freeze line and never edit above it. All thresholds are frozen; both-way falsifiers stated; AMBIGUOUS
is reported loudly and never relabeled. **No verdict run in this document.**

### 3.0 The frozen sweep

- **β grid:** `{0.20, 0.35, 0.50, 0.63662 (=2/π), 0.80, 1.00, 1.12, 1.30, 1.60, 2.00, 3.00}` — brackets
  the disordered bulk (< 2/π), the mean-field edge (2/π), the lattice BKT (~1.12), and the deep QLRO phase.
- **vehicle (i):** L×L torus, `L_LATTICE = 96` (large L REQUIRED so the algebraic window
  `[T_LO_SKIP, FSS cap]` spans ≥2 decades across the QLRO phase — the §4 FSS gap; at L=64 only β~1.1–1.5
  resolves cleanly, established in the smoke's capability probe).
- **vehicle (ii):** dense random-sign W, `N_GENERIC = 256`, same β grid.
- **seeds** `{42, 43, 44}`; **D = 1**, dt = 0.01; burn-in `N_BURN = 40000` EM steps; record `N_RECORD =
  40000` samples every `SAMPLE_EVERY = 5` steps.

### 3.1 (a) SHAPE — POWER in the critical phase, EXPONENTIAL in the bulk

Per (vehicle, β) the fit token (§2.2), aggregated over seeds by 2/3-majority (§3.4). **PASS-signal:** the
lattice shows a contiguous run of POWER-MARGINAL β on the ordered side; the disordered bulk (low β) is
BULK. **Both-way:** if NO β is POWER-MARGINAL → the shape prediction fails (→ falsifier NULL); if POWER
appears only at one isolated β → ORDINARY-POINT.

### 3.2 (b) MARGINAL WINDOW — λ_mem ~ 0 across a PHASE, not a point

`τ_e(β)` marginal (§2.3). **PASS-signal:** a marginal PLATEAU (≥ `PLATEAU_MIN_CELLS = 3` contiguous
marginal β, containing ≥1 certified POWER-MARGINAL β) that includes the edge region and extends into the
low-T (high-β) side — the BKT critical-PHASE prediction (quasi-marginal through the low-T side, NOT a
knife-edge point). **Both-way:** marginal at ≤ `POINT_MAX_CELLS = 1` isolated β = ORDINARY-POINT;
never-marginal = NULL. **Both bulks must be non-marginal** (|λ_mem| large / fast τ_e) — the controls.

### 3.3 (c) the generic-W control

The generic-W secondary is expected ORDINARY-POINT (marginal POINT at β_c^gen, bulk either side). Reported
as the both-way contrast to the lattice; a wide generic marginal phase is reported as undercutting
BKT-specificity.

### 3.4 BOTH-WAY FALSIFIERS (frozen verdict rule, `adjudicate:619`)

Aggregate each β over seeds (2/3-majority label). Longest marginal plateau = longest contiguous run of
{POWER-MARGINAL ∪ MARGINAL-UNRESOLVED} β that contains ≥1 POWER-MARGINAL β.
- **EDGE-MEMORY-CONFIRMED** iff (lattice plateau ≥ 3) ∧ (the lowest-β cell is BULK). *The tension is
  DISSOLVED at criticality:* algebraic memory lives in a marginal critical PHASE — the third kind of
  memory, exactly where the interior-mechanism nulls said to look next.
- **ORDINARY-POINT** iff POWER-MARGINAL appears but the plateau ≤ 1 (marginal only at a point). BKT-PHASE
  specificity refuted; it is a point transition. (Still a real, distinct outcome — recorded, not softened.)
- **NULL** iff NO POWER-MARGINAL β and NO plateau (exponential/fast everywhere). **The edge-memory law is
  REFUTED on this substrate; the durable-vs-differentiable tension is a LAW — say it.** (As `BASIN_CREDIT_T`
  and `OMEGA_VEHICLE_TEST` recorded theirs. A NULL is a result.)
- **PARTIAL** otherwise — reported loudly, never relabeled.

### 3.5 SAME-WORD GUARDS (MANDATORY, PARAMOUNT)

Three prongs, each burned into a prior failure:
1. **"power law" (the log-log mirage).** A POWER token is VOID unless the EXPONENTIAL fit FAILS by
   systematic curvature (`curv_ratio ≥ 3`) AND the power slope is DECADE-STABLE (`drift ≤ 0.25`). A lazy
   log-log straight line, a stretched exponential, or a slow single-exponential is NOT a power law: the
   stretched-exp is killed by decade-instability; the slow-exp is killed because the exponential then
   FITS (curv_ratio < 3, → EXPONENTIAL not POWER). *(Smoke §6: the stretched-exponential synthetic is
   correctly NOT classified POWER.)*
2. **"edge" (mean-field β ≠ lattice β).** β_MF = 2/π is a connectivity coordinate; the lattice's BKT is at
   β ≈ 1.12. The rig reports the lattice's OWN measured edge; the plateau location is measured, not assumed
   to be 2/π (§1.4).
3. **"chaos" (λ_lyap sign, NOT ω-chaos).** λ_lyap>0 in the disordered bulk is landscape-roughness of a
   GRADIENT flow, not the deterministic chaos of the ω-restored vehicle. It is SECONDARY and never used to
   claim a chaos bulk (§1.6).

### 3.6 Guardrails (honest scope)

(i) This is a RELAXATIONAL (no-ω) test — it probes the memory-law at criticality via the noise control
β = K/D, NOT the ω/harmonic sector; it is complementary to, not a redo of, `OMEGA_VEHICLE_TEST`. (ii) All
(a)–(c) numbers are EMPIRICAL on a finite lattice; the thermodynamic BKT statements are DERIVED-STANDARD
references, not claims that the finite patch is in the thermodynamic limit. (iii) The verdict does NOT
touch the mean-field K_BKT=2/π import; it locates the memory-law regime relative to it.

---

## 4. Honest gaps carried forward

1. **FSS window requirement.** The algebraic window `[T_LO_SKIP, FSS_TAIL_FRAC·L²/K]` must span ≥2 decades
   for a POWER verdict; this NEEDS large L (≈96+ at K≈2), and DEEP QLRO (high β, small η) decays so slowly
   that A(t) is near-flat over accessible lags — the POWER SHAPE is cleanest at intermediate β (near the
   edge) while the MARGINAL signal (τ_e) is unambiguous throughout. Cells too short return
   AMBIGUOUS(insufficient-range) — the honest both-way outcome, not forced.
2. **Equilibration.** Near the edge, vortex-unbinding equilibration is slow; the smoke saw an anomalous
   low-r cell at only 12k burn. The verdict uses N_BURN = 40000 and reports r_mean(β) per seed; the
   pre-verdict sanity gate is r-monotonicity in β (a non-monotone ordered cell = under-equilibrated, flag).
3. **Mean-field vs lattice edge (§1.4).** Whether the measured lattice plateau coincides with 2/π is a
   measured output; the import is a connectivity coordinate, not a lattice prediction.
4. **λ_lyap is a landscape-curvature diagnostic, not a chaos detector** in the no-ω gradient flow (§1.6).
5. **Single lattice / single grammar / finite N.** EMPIRICAL, this geometry. No claim transfers to the
   deployed Living-Mind readout without re-derivation.
6. **Usefulness is downstream and unclaimed.** That algebraic critical memory is *learnable* or that the
   engine's memory *lives* at the edge is CONJECTURAL (the constrained-ascent law §0.5); confirming the
   memory-law signatures opens that door, it does not walk through it.

## 5. Status ledger

| claim | label |
|---|---|
| band edge = BKT line, β_edge = K/D_high = 2/π exactly | DERIVED (cert `decalibration_cert.py:13-16,102-107`) |
| K_BKT = 2/π is the program's one IMPORT; this test does not re-derive it | STANDARD-IMPORT (`decalibration_cert.py:47`) |
| A(t) = single-site spin-wave phase autocorrelation, global-phase-subtracted | DERIVED-STANDARD + DESIGN-CHOICE (zero-mode guard) |
| QLRO critical phase: A(t) ~ t^{−η/2} algebraic, η=D/2πK varying (marginal PHASE) | DERIVED-STANDARD (2D XY spin-wave / BKT) |
| disordered bulk: A(t) ~ exp(−t/τ) (gapped, fast) | DERIVED-STANDARD |
| mean-field β_MF=2/π ≠ lattice β_BKT≈1.12 (same-word hazard, named) | DERIVED-STANDARD + honest gap |
| generic-W = mean-field/spin-glass POINT transition (NOT BKT), the ordinary-point control | DESIGN-CHOICE |
| fitter model-comparison + anti-mirage (decade-stability + exp-fails-by-curvature) | FROZEN PREREG (§2.2) |
| λ_mem marginal window (plateau=PHASE vs point=ordinary) | FROZEN PREREG (§2.3, §3.2) |
| λ_lyap sign = landscape curvature (NOT ω-chaos) | DERIVED + same-word guard (§1.6) |
| both-way falsifiers EDGE-MEMORY-CONFIRMED / ORDINARY-POINT / NULL | FROZEN PREREG (§3.4) |
| constrained-ascent law (K_BKT pinning = KKT boundary, A9′ bang-bang) that this feeds | CONJECTURAL (`UNIFIED_FUNCTIONAL_CONSTRAINED`, `KKT.lean`) — not tested here |

---

## SHARED CONTEXT — the law candidate this test feeds (for the inheriting session)

**THE IDENTITY** (exact, in-tree): the legality band's hot edge is DEFINED by `R₀(K/D_high) = τ* =
R₀(K_BKT)` ⇒ `K/D_high = K_BKT = 2/π` ⇒ `D_high = πK/2` — the band edge IS the BKT line in (K,D),
`β_edge = 2/π` exactly (`certs/lt03_decalibration/decalibration_cert.py:13-16,102-107`).

**THE THREE COMPOSABLE FACTS:** (1) bulk CLR provably REPELS / climbs past criticality — single-λ
self-tuning REFUTED (the repel cert; `STATE.md` keystone-2 "Criticality pinning… Bulk CLR provably
repels; single-λ self-tuning REFUTED"). (2) the band edge = BKT line (above). (3) the KKT theorem is
kernel-certified (`Foundation/Rung0_Substrate/KKT.lean:72,163` — `kkt_stationarity_1d` +
`gibbs_kkt_stationarity`: interior ⇒ μ=0, boundary ⇒ μ>0 balancing the ascent force).

**THE LAW CANDIDATE:** K_BKT pinning = CONSTRAINED ASCENT — CLR pushes INTO the legality boundary, the
boundary IS the BKT line, the homeostatic optimum is the BOUNDARY case of KKT (μ>0 = the exchange rate);
A9′ is the bang-bang homeostat oscillating against the edge (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md
§(ii):274-280`). This **INVERTS the keystone**: pinning by constraint-activity, not attraction — exactly
why interior mechanisms were refuted. Also: α is read off AT the edge (the R₀(K_BKT)⁴ skeleton). **This
test supplies the empirical face:** the dynamical memory signature of living on that boundary is algebraic,
marginal, critical.

---

*(§6 SMOKE RECORD is appended below the freeze line; nothing above it changes. The verdict run is GATED on
this file being git-committed BEFORE launch. NO VERDICT RUN was performed in producing this document.)*

---

## 6. SMOKE RECORD (machinery proof, appended 2026-07-04 — NOT the verdict)

Rig `experiments/ep_kuramoto/edge_memory_test.py --smoke` (numpy+scipy only, ~2 s). Results
`experiments/ep_kuramoto/edge_memory_results_smoke.json`. **The smoke proves the machinery works; it is
NOT interpreted as a result.** ALL PASS:

- **[A] the frozen fitter distinguishes synthetic ground-truth series** at the frozen model-comparison
  rule: `exp` (τ=8 samples) → **EXPONENTIAL** (ΔAIC=−275, curv_ratio<1); `power` (α=0.6) → **POWER**
  (ΔAIC=+20764, drift=0.00, r²_pow≈1, curv_ratio≫3); `stretched` (a deliberate MIRAGE, exp(−√(t/τ))) →
  **NOT POWER** (correctly AMBIGUOUS — killed by ΔAIC-favours-exp + decade-instability). The anti-mirage
  guard holds.
- **[B] the 2D XY lattice patch PHASE-LOCKS below the edge:** on a 16×16 torus, r_mean = 0.071 (β=0.2,
  disorder) → 0.162 (β=2/π) → **0.858 (β=2, cold/ordered)**; r_cold > 0.6 and > 2× r_hot. PASS.
- **[C] end-to-end machinery runs** (A(t) fit / λ_mem / λ_lyap all compute on a short run); λ_lyap sign
  ordering **cold(β=2)=−0.19 < 0 < hot(β=0.2)=+0.07** confirms the §1.6 landscape-curvature reading.
- **CAPABILITY PROBE (labeled beyond-smoke, NOT the verdict):** on L=64 the frozen fitter FIRES a clean
  **POWER** token at β=1.30 (α=0.100, drift=0.24, r²_pow=1.00, curv_ratio=8.7, 2.10 decades, τ_e=256 =
  marginal) and MARGINAL-UNRESOLVED at β=1.10 (τ_e=48, power-favoured, slope not yet decade-stable), with
  β=0.30 a clean BULK (τ_e=0.6) — the predicted marginal-onset structure appears on real critical-phase
  data. This confirms the metrics are CAPABLE of the predicted tokens (not perpetually AMBIGUOUS); the
  full grid at L=96 × 3 seeds is the GATED verdict.

**Exact launch command for the verdict (GATED — commit THIS file first):**
```
cd foundation/experiments/ep_kuramoto
python3 edge_memory_test.py --run --confirm-verdict
```
(Refuses to run until `docs/EDGE_MEMORY_PREREG_2026-07-04.md` is git-tracked and clean.)
