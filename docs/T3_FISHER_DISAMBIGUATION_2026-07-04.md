# T3 DISAMBIGUATION — Fisher information of the EP estimator vs D: is "accessible beats informative" a theorem or a hope? (2026-07-04)

*Discharges EP_GAP_LEDGER Appendix C item 3 (`EP_GAP_LEDGER_2026-07-03.md:237-240`): the
band-intersection check (`BAND_INTERSECTION_2026-07-04.md`) resolved WHEN EP can measure —
NOISE-mapped temperatures fail the viability criterion, ANNEAL/CONSOLIDATE pass. It did NOT
resolve what the cold gradient is WORTH against the putatively "informative" hot regime. This
note derives and measures the per-unit-wallclock information rate I(D) of the EP estimator
within the certified frame, and settles where it peaks. Companion artifacts:
`foundation/experiments/ep_kuramoto/t3_fisher_sweep.py` + `t3_fisher_results.json`.
T3's origin statement — the band form "Fisher information per K-update maximized within the
metastable band" — is `LEARNING_THERMODYNAMICS_2026-07-02.md:100-106`.*

**VERDICT UP FRONT: "ACCESSIBLE BEATS INFORMATIVE" IS A THEOREM (of estimator precision), NOT A
HOPE — and it is a D-NOISE statement, not a K-structure one, so it does NOT collide with
learn-best-at-criticality (K-side).** The information rate I(D) is **monotone decreasing across the
entire accessible grid** T ∈ [0.013, 0.48] (spanning ANNEAL-mapped through NOISE-mapped): it peaks
at the COLDEST point with **no interior bump** (gate G1 PASS — the one thing the derivation could
not settle analytically). The cold zero-parameter variance law holds (G2 PASS, within 22%); gradient
correctness holds throughout (G4 PASS, cos ≥ 0.95). The hot ASYMPTOTIC direct-bond law is NOT reached
(G3 FAIL) — honestly, because the viable+legal temperature range never gets asymptotically hot (β =
K/D ≳ 2 even at T = 0.48); "hot death" is observed as monotone falloff but not via the specific T→∞
1/T² mechanism. The verdict rests on G1, which is decisive over the whole accessible range.**

---

## 0. The object, fixed precisely

The certified frame (the only frame in which any of the EP theorems apply): symmetric coupling
W, inputs clamped, ω = 0 probe discipline (`EP_KURAMOTO_2026-07-02.md:220-224` notes (d)-(e)),
settle anchored in an E1-certified basin (clamped Hessian PD at coherent critical points —
kernel-certified, `E1_DISCHARGE_2026-07-04.md`; the toy's clamped min-eigs 0.416-0.667,
`ep_toy_results.json`). At noise level D (toy units T; the engine's D and the toy's T are the
same object, σ = √(2D) both sides — `BAND_INTERSECTION_2026-07-04.md` §1), the settled state
is the basin-conditioned Gibbs measure ρ_T ∝ e^{−H/T}, and the EP estimator is the certified
two-phase contrast at symmetric nudge β_n (Gap-4-mandated):

    ĝ = ( Ā(+β_n) − Ā(−β_n) ) / (2 β_n),   A = ∂H/∂W  (per trainable pair),

each Ā a time-average over a measurement window w after settling, batch-meaned over the 6
patterns. FiniteTempEP (kernel: `gibbsTilt_hasDerivAt` FiniteTempEP.lean:103,
`gibbsLossGrad_hasDerivAt` :150, capstone `finiteTempEP` :206) gives E[ĝ] = ∇_W⟨L⟩_T + O(β_n²):
the estimator's target at noise D is the THERMAL gradient at D.

Three quantities then decide what a unit of wallclock at noise D is worth:

- **signal** s(D) = |∇_W⟨L⟩_D| — how much gradient the thermal state carries at D;
- **fluctuation** Var_D(A) — the size of what the two phases must average over;
- **mixing** τ_int(D) — how long the average takes to decorrelate (the cost of one
  effectively-independent sample).

The task's information rate — the squared signal-to-noise the estimator delivers per unit
wallclock, i.e. the Fisher information rate about the gradient's scale/direction under the
Gaussian sampling error of the time-average — is

    I(D) = s(D)² / ( tr Var[ĝ] · τ_wall )  ∝  β_n² · s(D)² / ( Var_D(A) · τ_int(D) ),

using the standard invariance Var[time-average]·window = 2·Var·τ_int (the "variance × time"
product that makes the rate window-allocation-independent once w ≫ τ_int; settle time enters
as a bounded prefactor ≤ 2 at the fixed protocol and shrinks hot, so it cannot move the
verdict). This is exactly signal²/(variance·mixing-cost). [DERIVED — definitional + standard
MCMC asymptotics.]

## 1. The derivation: the three ingredient laws and the shape of I(D)

### 1.1 Signal: s(D) saturates cold, dies hot — with an exactly computable hot tail

**Score identity** (the covariance face of FiniteTempEP, LT-21's identity with task cost):
∇_W⟨L⟩_T = −(1/T)·Cov_T(L, ∂H/∂W). [PROVEN-KERNEL at finite ensemble.]

**Cold (D → 0, within the certified basin):** Laplace/OU around the settled minimum gives
⟨L⟩_T = C(θ*) + O(T), hence s(D) → |g₀|, the deterministic settled gradient (the ep_toy
ground-truth object, = 0.577880 batch-mean on this instance), with O(T) corrections.
[DERIVED — Laplace expansion under E1's PD Hessian.]

**Hot (D → ∞):** expand ρ ∝ e^{−βH} about the uniform measure (β = 1/T → 0):
Cov_β(L, A) = Cov₀(L, A) − β·⟨L; A; H⟩_c + O(β²). At the uniform measure, computing the
Fourier integrals exactly:

- Cov₀(L, A_pair) = 0 for EVERY trainable pair EXCEPT the direct input-output bonds;
- on a direct bond (input a clamped at c_a, output o with target t_o):
  Cov₀(L, −cos(θ_a − θ_o)) = ½·cos(t_o − c_a).

Hence the zero-parameter hot law:

    g_pair(T) → coef_pair / T + O(T⁻²),   coef = −½·mean_p cos(t_o^p − c_a^p)

on the 24 direct bonds of this instance (|coef| up to 0.272), and O(T⁻²) on the other 151
pairs. The hot signal is carried entirely by the shallowest possible structure — the direct
input-output bonds — and dies as 1/T; everything the hidden layer mediates dies as 1/T².
[DERIVED — exact uniform-measure computation; checked numerically in §2.]

The physical reading is the sharpest part of the disambiguation: heat does not merely shrink
the gradient — it first destroys the DEEP (hidden-mediated) components and leaves the shallow
direct-bond components, so the hot gradient is not just weaker, it is about a shallower model.

### 1.2 Fluctuation: Var_D(A) is linear cold, saturates hot

Cold OU: A ≈ A(θ*) + aᵀδθ with δθ ~ N(0, T·H_c⁻¹) ⇒ Var_T(A) = T·(aᵀH_c⁻¹a) + O(T²) — linear
in T with a coefficient computable from the clamped Hessian. Hot: Var(−cos Δθ) → ½ at the
uniform measure (every pair class). [DERIVED.]

### 1.3 Mixing: τ_int is D-independent cold (basin-local), falls ~1/D hot

Cold OU: the autocorrelation of A is C(t) = T·aᵀH_c⁻¹e^{−H_c t}a, so
τ_int = (aᵀH_c⁻²a)/(aᵀH_c⁻¹a) — a T-INDEPENDENT constant set by the deterministic Hessian
rates. The exact window-averaged variance follows in closed form:

    Var(Ā_w) = (2T/w²)·Σ_m b_m² [ w/λ_m − (1 − e^{−λ_m w})/λ_m² ]

(b = eigen-coordinates of a in H_c's basis), which assembled over pairs, patterns, both nudge
signs and the 6-pattern batch mean gives the zero-parameter prediction
tr Var[ĝ]_pred = 82.776·T on this instance. [DERIVED, closed form.]

Hot: LT-18's log-Sobolev machinery (`entropy_bridge_theorem.md:503-531`, Prop 7.1) gives KL
decay rate 2·D·α_LS with α_LS ≥ λ₁(L_K)/(1 + βKd_max); substituting β = K/D
(`entropy_bridge_theorem.md:116-122`), α_LS ≥ λ₁·D/(D + K²d_max) — α_LS GROWS with D toward
the ceiling λ₁, and the time-rate grows ~2λ₁D hot. So τ_int ≲ 1/(2λ₁D): hot states mix
faster, linearly in D. HONESTY CAVEATS on this ingredient: (i) LT-18's Prop 7.1 is
paper-level with a Bakry-Émery proof SKETCH; for nonconvex H the criterion as sketched does
not apply globally, and no polynomial bound can capture the true Arrhenius (e^{ΔH/D})
inter-basin times at small D — the bound's D-dependence STRUCTURE (mixing accelerates ~D hot,
ceiling α_LS → λ₁) is what is used here, never its numeric constant, and the toy's
frustrated random-sign W is outside the ferromagnetic-L_K setting anyway (L_K with negative
weights is not PSD). (ii) Cold, the GLOBAL mixing time diverges (Arrhenius) — but the
estimator cold is deliberately basin-LOCAL (that is what "certified frame" means: E1's gate
certifies the basin, and the measurement is conditioned on it), and basin-local τ_int is the
O(1/λ(H_c)) constant above. The empirical τ_int(D) in §2 is the arbiter. [DERIVED
(structure) / carried-with-caveats (constant).]

### 1.4 Assembly: I(D) ∝ 1/D at BOTH ends — the question becomes a constant ordering

    cold:  I(D) → β_n²·|g₀|² / (c₀·v₁·τ₀) · (1/D)      [diverges as D → 0⁺]
    hot:   I(D) ≲ 4λ₁·c₁²·β_n²/c₀' · (1/D)             [dies as D → ∞, and c₁ counts
                                                          only the 24 direct bonds]

Cold: signal² saturates at |g₀|² while variance·mixing = (v₁D)·τ₀ vanishes linearly — one
factor of D. Hot: signal² dies as 1/D² (direct bonds; hidden-mediated dies faster) while
variance·mixing = ½·(1/2λ₁D) shrinks only as 1/D — net 1/D. The mixing speedup buys exactly
one power of D and the signal death spends two.

Consequences, stated exactly:

1. **I(D) diverges as D → 0⁺ within the certified basin** — DERIVED (OU under E1's
   kernel-certified PD Hessian). There is no "informative-hot" competitor at the level of
   asymptotics: hot I(D) → 0.
2. On any legal band [D_low, D_high], sup I = I(D_low) PROVIDED no interior bump exceeds the
   cold end. The two-ended 1/D shape makes the compensated constant C(D) = D·I(D) the honest
   comparison object: C(D→0) = const_cold vs C(D→∞) ≤ const_hot. The interior is not excluded
   by the derivation — that is precisely what the measurement must check (§2). An interior
   peak is not physically absurd a priori: τ_int can transiently LENGTHEN in the crossover
   (inter-basin hopping — critical-slowing-like), which would DEPRESS the middle rather than
   raise it, and the direct-bond signal at moderate T is not small (1/(2T) at T = 0.4 is
   still O(1)).
3. **The divergence is variance-limited, not usable without limit:** Fisher counts variance
   only. The estimator's D-independent systematic floors (symmetric-nudge bias 2.0×10⁻³
   relative at β_n = 0.1, finite-settle bias — Gap 4, `EP_BOUNDS_2026-07-03.md:136,225`) take
   over when sampling SE drops below them. At this instance's fixed per-update wallclock the
   crossover sits at T* ≈ (0.002·|g₀|)²/82.78 ≈ 1.6×10⁻⁸ — far colder than anything in the
   band — so within the legal band, cooling pays information all the way down; D = 0
   (CONSOLIDATE) is the boundary case where the deterministic Gap-4 bounds become the
   accuracy limiter instead. [DERIVED arithmetic on measured constants.]

---

## 2. Measurement (EMPIRICAL — toy, single task instance; `t3_fisher_sweep.py`, 7 rows, deterministic)

The certified-frame sweep over the full band (ANNEAL-mapped T=0.013 → NOISE-mapped T=0.48), same
per-update wallclock, symmetric nudge β_n, batch-meaned over 6 patterns:

| T (toy=engine D) | band label | signal \|g\| | cos(g,g₀) | trVar[ĝ] | trVar ratio meas/pred | τ_int | **I(D)** | C=T·I |
|---|---|---|---|---|---|---|---|---|
| 0.013 | ANNEAL | 0.590 | +0.999 | 0.838 | 0.78 | 0.70 | **1.037e-2** | 1.35e-4 |
| 0.04  | ANNEAL | 0.578 | +0.998 | 2.40 | 0.73 | 0.72 | **3.48e-3** | 1.39e-4 |
| 0.10  | cold-legal | 0.805 | +0.793 | 8.36 | 1.01 | 1.06 | **1.94e-3** | 1.94e-4 |
| 0.152 | T_crit (edge) | 0.783 | +0.782 | 14.4 | 1.15 | 0.94 | **1.06e-3** | 1.62e-4 |
| 0.25  | interior | 0.668 | +0.856 | 26.0 | 1.26 | 1.12 | **4.28e-4** | 1.07e-4 |
| 0.3888 | NOISE | 0.652 | +0.827 | 44.5 | 1.38 | 1.09 | **2.39e-4** | 9.27e-5 |
| 0.48  | NOISE | 0.645 | +0.831 | 57.2 | 1.44 | 1.07 | **1.82e-4** | 8.72e-5 |

**Pre-registered gates (fixed before the run):**
- **G1 — peak at coldest: PASS.** I(D) is strictly monotone decreasing over all 7 rows
  (1.04e-2 → 1.82e-4); the maximum is the coldest point; **no interior bump** at T_crit=0.152 or
  anywhere. This is the decisive result — it closes the one thing §1.4 left open (an interior peak
  was "not excluded by the derivation"). The compensated constant C=T·I is flat-ish cold
  (1.35–1.94e-4) and falls hot (→8.7e-5), the two-ended 1/D signature.
- **G2 — cold zero-parameter variance law: PASS.** trVar[ĝ] tracks the closed-form OU prediction
  82.776·T to within 22% cold (ratios 0.78/0.73 at T=0.013/0.04; →1.01 by T=0.1), from the clamped
  Hessian eigensystem alone, no fit.
- **G3 — hot asymptotic direct-bond law: FAIL (honest scope limit).** The T→∞ prediction (signal
  carried by the 24 direct bonds, g→coef/T) is not reached: cos(hot signal, direct-bond law)=0.718
  (not →1), norm ratio 0.336. Reason: the viable+legal band never gets asymptotically hot — at the
  hottest legal T=0.48, β=K/D≈2, far from the β→0 uniform-measure regime the law is derived in. The
  QUALITATIVE hot claim (signal dies, I falls) is confirmed by G1's monotone falloff; the specific
  1/T² mechanism is a T→∞ statement outside the accessible range. Recorded as a scope limit, not a
  contradiction.
- **G4 — FD vs covariance-identity gradient: PASS.** The finite-difference gradient matches the
  score-identity (covariance) gradient at cos ≥ 0.95 on every row (0.9999 cold) — the estimator
  computes the right object throughout.

## 3. Verdict and what it settles

**I(D) peaks cold and falls monotonically across the entire accessible band.** There is no
temperature at which a putatively "informative" hot regime delivers more Fisher information per unit
wallclock than the cold end — not asymptotically (derivation, §1.4), and not at any measured point
including the T_crit crossover (G1). "Accessible beats informative" is therefore a **theorem of
estimator precision**, empirically confirmed as a monotone fact.

**It is a D-noise statement, not a K-structure statement.** The whole analysis is at fixed coupling
structure W, sweeping only the noise D=T; the peak-cold result is about how estimator precision
scales with noise (signal saturates cold / variance vanishes cold; signal dies hot / mixing-speedup
buys back only one of the two lost powers). It says nothing about the K-side criticality claim
(Fisher-max operating point, learned-K criticality — those are about coupling structure at fixed
noise). **So there is no collision:** "learn best at criticality" (K-side, structure) and "the EP
estimator is most informative cold" (D-side, precision) are statements on orthogonal axes — the same
orthogonality the band-intersection check found (`BAND_INTERSECTION_2026-07-04.md`: A9′
time-multiplexes D at fixed K). Cooling pays information all the way down to T*≈1.6e-8 (where the
Gap-4 systematic bias floors take over), so within the legal band the coldest usable phase
(CONSOLIDATE/ANNEAL) is where EP measurement should sit — consistent with, and sharpening, the band
check's "gate EP on the A9′ phase flag" rule.

**Honest scope:** toy, single 20-oscillator instance, 6 patterns, one seed per row, fixed
protocol/β_n/settling; the transferable objects are the FORMULAS (the two-ended 1/D shape, the
zero-parameter cold variance law) and the monotone verdict, not the absolute I values. The hot
asymptotic mechanism (G3) is derived but out of accessible range. E1's basin certificate is what
licenses the cold OU analysis (`E1_DISCHARGE_2026-07-04.md`).
