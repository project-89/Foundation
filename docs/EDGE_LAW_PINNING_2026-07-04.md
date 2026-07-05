# The edge law — K_BKT pinning as CONSTRAINED ASCENT (the statics half) — 2026-07-04

**STATUS: DERIVATION (statics), composed from three in-tree certified facts. The composition is a
STANDARD KKT argument over objects that are individually KERNEL-certified (band-edge identity, R₀
monotonicity, 1-D inequality-KKT) or CERT-certified (the repel numbers). What this document proves
is a CONDITIONAL: *IF the homeostatic operating point of the full loop is a local optimum of the
constrained objective (P) below, THEN that optimum lies on the band's hot edge — the BKT line
β = K/D = 2/π — with a strictly positive KKT multiplier μ > 0 equal to the exchange rate.* The
antecedent (that the full loop actually optimizes (P), i.e. that its fixed point sits on the edge)
is the DYNAMICS half and is NOT established here (§8).**

**Rigor labels, per claim:** **KERNEL** (Lean, axiom basis = blessed three, no sorry) ·
**CERT** (standalone numeric certificate in `certs/`, rerun in `ci/check.sh` Gate 4) ·
**IMPORTED** (external constant/identification taken, not derived) · **DERIVED** (composed here from
labelled inputs) · **EMPIRICAL** (measured, provenance cited) · **FRONTIER** (open). Never rounded up.

**The one import, said plainly up front.** `K_BKT = 2/π` is the PROGRAM'S SINGLE IMPORT — the
Kosterlitz vortex-marginality value. Nothing below derives `2/π` from nothing. What is derived is
**WHY the system SITS at 2/π given that import**: not by attraction to a potential minimum (that is
REFUTED), but by the ascent force pressing the operating point against a legality wall whose location
is exactly the BKT line. This inverts the keystone — pinning by constraint-ACTIVITY, not by
self-tuning.

---

## 0. The law candidate, stated

> **EDGE LAW (candidate).** The homeostatic operating point of the full living loop (CLR coherence
> ascent + the legality band + A9′ noise cycling) is a **BOUNDARY optimum** of the constrained
> program (P). The **active** boundary is the **BKT line** β = K/D = 2/π (equivalently the hot edge
> D = D_high = πK/2). At that boundary the KKT multiplier is strictly positive, μ > 0, and equals the
> **exchange rate** between predictive-energy descent and coherence legality. The system therefore
> LIVES on the BKT line, and its effective coupling *is* the edge value 2/π — which is why α is read
> off the R₀(2/π)⁴ skeleton "at criticality," mechanically rather than anthropically.

The constrained program, per `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §1.3` [DESIGN]:

> **(P)   minimize over K:   f(K) := E_eff(K, D) + V_cost(K)   subject to   g(K) ≤ 0**

where the K-sector of `f` is the certified CLR potential `V(K) = η[−c·log I₀(K) + K²/r]`
(`Foundation/Rung0_Substrate/CLR.lean:26–27`, N-CLR-GRAD) [KERNEL], and `g ≤ 0` is the
legality wall whose boundary `g = 0` is the BKT line (§3). CLR is gradient DESCENT on `V`:
`K̇ = −V′(K) = η[c·R₀(K) − 2K/r]` [KERNEL, CLR.lean N-CLR-GRAD].

---

## 1. The three composable facts

| # | Fact | Object | Label | Source |
|---|------|--------|-------|--------|
| 1 | The bulk CLR flow **REPELS** from K_BKT: the drift there is nonzero and directed, and 2/π is a hilltop (repeller), not a fixed point. So single-λ self-tuning to 2/π is **refuted**. | `d(K̇)/dK\|_{K_BKT} = +0.1428 > 0`; `K̇\|_{K_BKT} = +0.1192 ≠ 0` | CERT | `certs/clr_repulsion/repel_cert.py:44–62` |
| 2 | The legality band's **hot edge IS the BKT line**: `R₀(K/D) = τ* ⇔ K/D = 2/π`, hence `D_high = πK/2`, `β_edge = 2/π` exactly. | biconditional via R₀ injectivity | KERNEL | `Foundation/Rung0_Substrate/BandEdge.lean` (this session) + `certs/lt03_decalibration/decalibration_cert.py:13–16,87–109` |
| 3 | **1-D inequality-KKT with complementary slackness**: at a constrained local min, interior ⇒ μ = 0 (Fermat); boundary ⇒ μ = −f′/g′ ≥ 0 balances the ascent force. | `kkt_stationarity_1d`, `gibbs_kkt_stationarity` | KERNEL | `Foundation/Rung0_Substrate/KKT.lean:72,163` |

The **composition** (this document): fact 1 supplies a nonvanishing objective gradient at the
operating point; fact 3 says a nonvanishing gradient at a constrained optimum FORCES the boundary
case with μ > 0 (the interior/μ = 0 case requires the gradient to vanish); fact 2 says that boundary
is exactly β = 2/π. The three lock together into the Edge Law.

---

## 2. (a) The REPEL fact, from the actual cert — this is what makes the constraint ACTIVE

`certs/clr_repulsion/repel_cert.py` (rerun this session, PASS) computes the bulk/Shannon CLR drift
`K̇/η = R₀(K) − 2K/r` and its slope `d(K̇)/dK / η = R₀′(K) − 2/r` at the emergent budget `r* = 6.92`
(`COHERENCE_FIRST_FOUNDATION.md §3`). Verbatim cert output:

```
R0(2/pi)              = 0.30320246    (IMPORTED Kosterlitz marginality value; not 0.2975)
R0'(2/pi) closed form = 0.431799      (matches numeric to 1.4e-09)
r* (emergent)         = 6.92
bulk well  K*         = 2.7242        (stable: slope=-0.1979)   >> K_BKT=0.6366
drift at K_BKT (/eta) = +0.119208     (>0 -> flow pushes K UP, away from 2/pi)
d(K-dot)/dK at K_BKT  = +0.142782     (x eta)   ->  REPELS (>0)
```

Two numbers carry the whole argument, and they mean different things:

- **`K̇\|_{K_BKT} = +0.1192 ≠ 0`  ⟹  `V′(K_BKT) = −0.1192·η ≠ 0`.** The objective gradient does **not
  vanish** at the edge. In KKT terms `f′(K_BKT) ≠ 0`. This is the fact that makes the constraint
  ACTIVE: an interior optimum demands `f′ = 0` (Fermat), which is contradicted here, so the operating
  point at 2/π can only be a **boundary** optimum. [CERT ⟹ DERIVED]
- **`d(K̇)/dK\|_{K_BKT} = +0.1428 > 0`  ⟹  `V″(K_BKT) < 0`.** K_BKT is a **hilltop/repeller** of the
  bulk flow, not a well; the flow accelerates AWAY toward the stable bulk well `K* = 2.7242`. So 2/π
  is not a self-tuned fixed point of the bulk CLR — single-λ self-tuning is REFUTED, matching LT-214.
  [CERT]

**Direction (stated exactly, to avoid a same-word trap).** `V′(K_BKT) < 0` means the CLR ascent force
points toward **larger K** (more coupling / more order). For the operating point to be a constrained
MINIMUM of `f` at K_BKT, the feasible side must therefore be **K ≤ K_BKT**: the wall is a **CEILING on
the marginal/effective coupling**, `g(K) = K − K_BKT ≤ 0`, and the ascent force presses **UP into it**.
The cert's phrase "flow pushes K UP, away from 2/π" is exactly "the ascent force points into the
ceiling." The unconstrained flow would cross the wall and run to `K* = 2.72` (the dead, over-ordered
`cos ≈ 0.9995` state, `COHERENCE_FIRST_FOUNDATION.md §3`); the wall holds it at marginality.

*(Which SECTOR carries this ceiling — per-core-bond `K_core ≤ 2/π` vs a collective vortex-count floor
— is UNIFIED §6 gap G2, OPEN. The statics result needs only `f′ ≠ 0` at the operating point, which is
sector-independent; see §6.)*

---

## 3. (b) The band-edge identity — exact, kernel-certified

**Definition (IMPORTED identification, LT-03 de-calibration).** The PLM coherence threshold is
`τ* := R₀(K_BKT) = R₀(2/π) = 0.30320246…` (`decalibration_cert.py:87–91`) [CERT for the value;
IMPORTED for the identification of τ* with the Kosterlitz value]. Kernel value bound:
`R₀(2/π) ∈ (0.3031, 0.3033)` (`R0Interval.lean:253`, `R0_two_div_pi_bound`) [KERNEL].

**The identity (KERNEL, this session — `BandEdge.lean`).** For `K, D > 0`,

> `band_edge_is_KBKT :  R₀(K/D) = R₀(2/π)  ↔  K/D = 2/π`

proved by injectivity of R₀ on the nonnegative ray (`R0_strictMonoOn`, `R0Monotone.lean:215`
[KERNEL: R₀ is strictly monotone on [0,∞), so `.injOn`]). Its corollary

> `band_edge_D_high :  R₀(K/D) = R₀(2/π)  →  D = π·K/2`

pins the hot-edge noise to `D_high = πK/2` (at K = 2, `D_high = π`; the cert's `3.18 ≈ π`
retro-explained, `decalibration_cert.py:104`). So **`β_edge = K/D_high = 2/π` EXACTLY** — the band's
hot edge is the BKT line in the (K, D) plane, with **no free parameter left in `D_high`**. The
independent numeric witness: the inverse-Bessel root of `I₁(x)/I₀(x) = τ*` is `x* = 0.63661977… =
2/π` to `~2×10⁻¹⁵` and `K/x* = π·K/2` to machine precision (`decalibration_cert.py:101–109`,
verbatim `(A) inverse-Bessel root at tau* = K_BKT … 0.63661977 … OK`; `(A) D_high = pi*K/2 exactly …
1.00000000 … OK`) [CERT].

**Margin (KERNEL — `tau_star_coherent_pos`).** A τ*-coherent bond (`cos ≥ R₀(2/π)`) has `cos > 0`,
since `R₀(2/π) > 0.3031 > 0`. This discharges the grounded-Laplacian positive-weight hypothesis
(`GroundedLaplacian.lean:349` `kuramoto_clamped_hessian_posdef` needs `w_ij = K_ij·cos ≥ 0`) directly
from the edge: sitting on the BKT line guarantees the alignment sign that makes the clamped Hessian
PD. The edge doesn't only pin the ratio — it certifies the sign.

---

## 4. (c) The KKT composition — cite KKT.lean

`Foundation/Rung0_Substrate/KKT.lean` kernel-certifies (axiom basis = blessed three, no sorry) the
1-D one-inequality KKT theorem with complementary slackness:

- **`kkt_stationarity_1d` (KKT.lean:72)** [KERNEL]. At a local min `K*` of `f` on `{g ≤ 0}`
  (differentiable, CQ `g(K*)=0 → g′(K*)≠0`): `∃ μ ≥ 0, μ·g(K*) = 0, f′(K*) + μ·g′(K*) = 0`.
  - **INTERIOR** (`g(K*) < 0`): feasible set is a neighborhood ⇒ Fermat ⇒ `f′(K*) = 0` and **μ = 0**
    (KKT.lean:78–85). This is the exp17 zero-correlation regime.
  - **BOUNDARY** (`g(K*) = 0`): one-sided Fermat via the positive tangent cone ⇒ `μ = −f′/g′ ≥ 0`
    (KKT.lean:86–145), the exchange rate along the constraint surface.
- **`gibbs_kkt_stationarity` (KKT.lean:163)** [KERNEL]. The Gibbs instantiation: with `f = ⟨L⟩_{β,u(K)}`
  the finite-ensemble Gibbs-averaged predictive loss (K-derivative = the score identity
  `β·Cov_free(L, ∂_K u)`, `gibbsLossGrad_hasDerivAt`), the legality multiplier exists, is ≥ 0,
  vanishes off the boundary, and on the boundary balances the score-identity gradient:
  `β·Cov_free(L, ∂_K u) + μ·g′(K*) = 0`.

**Apply to the operating point.** Take `f = E_eff + V_cost` (K-sector = the CLR potential `V`), and
`g(K) = K − K_BKT` the marginal-sector ceiling (boundary = the BKT line, §3). The repel cert gives
`f′(K_BKT) = V′(K_BKT) = −0.1192·η ≠ 0` (§2). By `kkt_stationarity_1d`, the **interior branch is
impossible** (it forces `f′ = 0`), so the operating point falls in the **boundary branch**, with

> **μ = −f′(K_BKT)/g′(K_BKT) = −(−0.1192·η)/(+1) = +0.1192·η  >  0.**

That is the KKT multiplier, strictly positive, equal to the exchange rate `|∂E_eff/∂b| / |∂I_φ/∂b|`
(`UNIFIED §2.2`). The CQ `g′ = 1 ≠ 0` is trivially met; the general band-constraint CQ (`∇I_φ ≠ 0` on
the edge) is itself backed by `R0_deriv_pos`/`R0_strictMonoOn` (χ > 0), `R0Monotone.lean` — the same
node that gives the identity in §3 also supplies the KKT constraint qualification (UNIFIED §2.3, H5).

---

## 5. (d) What the Edge Law EXPLAINS

**(d.1) Why interior self-tuning was refuted — it is false, and now MECHANICALLY so.** The refutation
was empirical/CERT (LT-214; repel cert: 2/π is a hilltop). The Edge Law says *why the refutation was
inevitable*: a nonvanishing ascent force at 2/π (`f′ ≠ 0`, §2) makes the interior/μ = 0 case
logically impossible (KKT interior branch ⇒ `f′ = 0`). Pinning cannot be interior attraction; it can
only be **boundary activity**. The search for a one-λ functional whose minimum is 2/π
(`STATE.md` keystone-2) is looking for an object the KKT algebra forbids — the pin is `μ > 0`, not
`f′ = 0`. [DERIVED]

**(d.2) Why A9′ is bang-bang.** A boundary-riding optimum with an active inequality multiplier is
controlled by a **relay (bang-bang) primal-dual law**: the dual `μ` integrates constraint violation
and switches the control against the wall. `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md §2.3, §3.ii`
already derives A9′ as exactly this — "a bang-bang (relay) realization of primal-dual dynamics with μ
quantized into three levels" (consolidate = ride the floor / anneal = decay μ / noise-burst = dual
ascent sized by the vortex budget `d_topology = π·K·Φ(R)`). The Edge Law supplies the *reason* the
controller is bang-bang rather than a smooth regulator: it is riding an **active constraint boundary**,
and boundary-riding controllers of an inequality-constrained optimum are generically bang-bang. The
`β = K/D` time-multiplexing (A9′ cycles D at fixed K, `STATE.md` "PHASE-RESOLVED NESTING") is the
controller sweeping the operating point along the `D_high = πK/2` edge. [DERIVED, mapping-level;
the map itself is UNIFIED §3.ii DESIGN, made falsifiable by UNIFIED P3.]

**(d.3) Why α is read AT the edge — the anthropic observation made mechanical.** The α skeleton is
`1/R₀(2/π)⁴` (`R0Interval.lean:332` `inv_R0_pow4_skeleton ∈ (118.1,118.6)`) [KERNEL] — it evaluates
R₀ **at the edge value 2/π**. The Edge Law says the system does not merely *pass through* 2/π; it
**LIVES there** (a boundary optimum is where the loop rests). So the effective coupling that any
internal observer measures IS the edge value, and the coupling that enters α IS `R₀(2/π)`. The
"we observe α at criticality" step is then not anthropic selection over a landscape — it is the
mechanical statement that the homeostat's rest point is the constraint boundary. The coupling is
read at the edge because the system *is* the edge. [DERIVED; the α value chain beyond the skeleton
(the (4/π) VP/LCE factor) is separate and unaffected.]

---

## 6. (e) HONEST SCOPE — what is imported, graph-local, and NOT established

1. **`2/π` stays IMPORTED.** This document derives WHERE the system sits given `K_BKT = 2/π`; it does
   NOT derive `2/π`. The Kosterlitz vortex-marginality value is the program's one import
   (`STATE.md` keystone-2 remains open: "confirm 2/π irreducibly imported"). Every "= 2/π" below is
   "= the imported constant," not "= a derived number."

2. **`β = K/D` as the per-bond effective coupling is LT-18, IMPORTED.** The identification of the
   coupling-to-noise ratio with an inverse temperature / effective coupling is
   `LT-18 §2.4` (`18_entropy_bridge_theorem.md:114–122`) [CANON, imported here]. The band-edge Lean
   identity is a statement about the pure function R₀ of the real ratio `K/D`; that this ratio IS the
   physical per-bond effective coupling is the imported LT-18 reading, not a Lean theorem.

3. **The band criterion is a GRAPH-LOCAL object — a graph-local ANALOGUE of the BKT line, not the 2D
   correspondence.** `R₀(K/D) ≥ τ*` is a **per-bond von Mises** coherence criterion on a single bond's
   neighbor correlation. Calling its edge "the BKT line" identifies it with the 2D-XY Kosterlitz
   threshold **by the shared value 2/π**, NOT by a derived 2D-XY renormalization-group correspondence.
   The identification does **NOT** establish: (i) that the graph-local per-bond marginality is the same
   object as the 2D-XY vortex-unbinding transition; (ii) any finite-size / dimensional scaling law;
   (iii) that the collective (multi-bond) wall has the per-bond form. It is a **graph-local analogue**
   of the BKT line unless and until the 2D correspondence is derived (that derivation is not attempted
   here).

4. **The sector (bulk vs core) is OPEN (UNIFIED G2).** The living bulk runs at `K_bulk ≈ 1.60 > 2/π`
   (spine, measured) — a global per-bond ceiling `K ≤ 2/π` is CONTRADICTED. The ceiling in §2/§4 binds
   the **marginal/core sector** (the sub-population where the repel-cert fixed-point analysis lives),
   not the bulk. The exact collective form (per-core-bond vs vortex-count floor vs the two-channel
   Fiedler-budget split) is UNIFIED gap G2 [FRONTIER]. **The statics result is robust to G2**: it
   needs only `f′ ≠ 0` at the operating point (§2), which holds in whatever sector carries the wall.

5. **What is NOT established — the DYNAMICS half.** This document proves a CONDITIONAL: *IF the loop's
   fixed point is a local optimum of (P), THEN it is on the edge with μ > 0.* It does **NOT** prove the
   antecedent — that the full three-timescale loop (fast Langevin θ, slow CLR K, slowest dual μ)
   actually CONVERGES to a KKT point of (P). That is the T-PD convergence theorem
   (`UNIFIED §2.3`, gap G3) [FRONTIER], which is genuinely new mathematics (three timescales, non-convex
   `E_eff`, fast kernel depending on the slow variable through both landscape and temperature `β = K/D`,
   plus μ-boundedness G5). **This doc is the STATICS anchor — the edge locus and its KKT status — not
   the dynamics.**

---

## 7. The composed statics statement (verbatim, for citation)

> **STATICS (proved, conditional).** Let the full loop's homeostatic operating point be a local
> minimum `K*` of the constrained objective `f = E_eff + V_cost` on the legality-feasible set
> `{g ≤ 0}`, with the K-sector of `f` the certified CLR potential `V` [KERNEL, CLR.lean] and the wall
> boundary `g = 0` the band's hot edge. Then:
>
> 1. **The edge is the BKT line.** `g(K*) = 0` ⟺ `β* = K*/D_high = 2/π` ⟺ `D_high = πK*/2`, by
>    `band_edge_is_KBKT` + `band_edge_D_high` (R₀ injectivity, KERNEL) [BandEdge.lean].
> 2. **The optimum is on the boundary, not the interior.** The ascent force does not vanish at the
>    edge: `f′(K_BKT) = −0.1192·η ≠ 0` [CERT, repel_cert.py]. By `kkt_stationarity_1d` the interior
>    branch (which forces `f′ = 0`) is excluded [KERNEL, KKT.lean].
> 3. **The multiplier is strictly positive and equals the exchange rate.**
>    `μ = −f′(K*)/g′(K*) = +0.1192·η > 0` [KERNEL boundary branch + CERT value], the marginal rate of
>    predictive-energy against coherence legality (`gibbs_kkt_stationarity`, the score-identity form).
>
> Hence the operating point LIVES on the BKT line by constraint activity (μ > 0), not by attraction
> to a minimum (`f′ ≠ 0`); its effective coupling IS 2/π; and α, read off `R₀(2/π)⁴`, is read at the
> edge mechanically.
>
> **IMPORTS carried:** `K_BKT = 2/π` (Kosterlitz); `β = K/D` as effective coupling (LT-18); the
> per-bond band as a graph-local BKT analogue. **NOT PROVEN:** that the loop's fixed point IS such a
> `K*` (the dynamics half, T-PD).

---

## 8. What remains for the DYNAMICS half

The statics fixes the *conditional*. To close the keystone, the DYNAMICS half must prove the
antecedent — that the full-loop fixed point actually sits on the boundary:

- **T-PD convergence (UNIFIED G3, FRONTIER).** Three-timescale projected primal-dual (fast Langevin
  ρ_{β,K}; slow K by Hellmann–Feynman-estimated descent; slowest dual μ ← [μ + c·g]₊) converges a.s.
  to the KKT set of (P). New mathematics: non-convex `E_eff`, fast kernel depending on the slow
  variable through BOTH landscape and temperature `β = K/D`, and a projected dual. Borkar two-timescale
  is a template, not a proof (its chapter/theorem numbers are UNVERIFIED — pin before proof work).
- **μ-boundedness (UNIFIED G5).** The dual iterate can blow up on a thin feasible set; either prove
  boundedness or install a projection ceiling (which weakens T-PD).
- **The wall's collective form (UNIFIED G2).** Resolve per-core-bond vs vortex-count vs Fiedler-budget
  so that "the boundary the loop rests on" is a single, sector-correct constraint — needed to make the
  `g` in §4 the real system's `g`, not the 1-D scalar stand-in.
- **The 2D correspondence (§6.3).** Derive (or explicitly decline to derive) that the graph-local
  per-bond marginality is the 2D-XY BKT transition, upgrading "analogue" to "identity."
- **Empirical closes.** UNIFIED P1–P4 (stratified exp17; integral-not-instantaneous μ; A9′ duty cycle
  ∝ violation integral; r as a dual price) each independently test the boundary-activity picture on an
  existing rig.

Landing T-PD turns the §7 conditional into an unconditional: *the loop's operating point IS on the
BKT line, μ > 0.* Until then, the Edge Law is the statics — the geometry of the rest point given that
the loop optimizes (P), with every import named.

---

## 9. The α paper already contains this argument informally — and the shared open link [H-STIFF]

The α paper's marginality theorem (`papers/publication/coherence_lattice_alpha/paper.tex`, proof at
`:751-765`) derives the same edge-pinning **informally, months earlier**, for the single-vortex
sector. Its part (iii) (`paper.tex:763`) — "since the unconstrained CLR drives K_eff above K_BKT
(part i), and the topological constraint requires K_eff ≤ K_BKT for the vortex to exist (part ii),
the CLR equilibrium in the single-vortex sector is at the constraint boundary" — is, verbatim in
structure, the constrained-ascent law formalized here: CLR-repels (part i = the +0.1192 repel drift,
§2), the legality/topological ceiling (part ii = the band edge / marginality line, §3), equilibrium
ON the boundary (= the KKT boundary branch μ > 0, §4). The two programs converged on one law from
opposite ends: the α paper derived it informally for the single-vortex sector; this document
kernel-certifies its statics skeleton from the learning side. **`paper.tex:763` IS the Edge Law
statics.** (Role audit: `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §4`.)

**The shared open link is L1 = [H-STIFF]** (role audit §2, `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`):

> **[H-STIFF]:** the frozen-PLM local coupling `K_eff` equals the stiffness `K` appearing in the
> vortex free energy `F(R) = (πK − 2)ln(R/a)`, up to corrections small at the operating point —
> **HYPOTHESIS (unproven link L1)**; on a frozen-J (non-dynamical) lattice this identification
> **FAILS** (bare `β_c ≈ 1.12` vs renormalized jump `2/π`, measured `EDGE_MEMORY_TEST_2026-07-05`);
> the claim is specific to CLR-dynamical couplings.

Both programs carry the SAME implicit step: the `K` in `F(R) = (πK − 2)ln(R/a)` is, in the source
Kosterlitz physics, the RENORMALIZED (spin-wave-and-pair-dressed) stiffness, while both evaluate it
at the **bare-local frozen mean**. On a thermally fluctuating frozen-J lattice these differ (that
bare-1.12-vs-jump-2/π gap is what `EDGE_MEMORY_TEST_2026-07-05` measured on Column B). The implicit
defense — available but unmade — is that the CLR equilibrium is a frozen PLM (T→0 / consolidate-phase
evaluation) where thermal dressing vanishes and bare ≈ renormalized. Making that precise — under A9′
cycling, at the operating D, with the vortex present — is exactly this document's L1 (β = K/D is an
effective STIFFNESS; §6.2), and it is the same L1 the α paper carries. The α paper now names it
inline as `[H-STIFF]` at `paper.tex:753/763`; the registry mirrors it on LT-214 and LT-187
(`theorem_registry.yaml`, HONEST-STATUS 2026-07-05). **[H-STIFF] is the shared open link; the
marginality ROLE of 2/π is not in question (that is correct — the universal-jump condition), only the
bare-local-vs-renormalized stiffness identification at the operating point.**

---

*Sources (file:line, load-bearing): `Foundation/Rung0_Substrate/BandEdge.lean` (this session,
`band_edge_is_KBKT` / `band_edge_D_high` / `tau_star_coherent_pos`, KERNEL — #print axioms = blessed
three) · `KKT.lean:72,163` (KERNEL) · `R0Monotone.lean:215` (`R0_strictMonoOn`, KERNEL) ·
`R0Interval.lean:253,332` (`R0_two_div_pi_bound`, `inv_R0_pow4_skeleton`, KERNEL) ·
`CLR.lean:26–44` (N-CLR-GRAD, KERNEL) · `certs/clr_repulsion/repel_cert.py:44–62` (CERT, PASS this
session: drift +0.119208, slope +0.142782, well 2.7242) · `certs/lt03_decalibration/decalibration_cert.py:13–16,87–109`
(CERT, PASS: root = 2/π to ~2e-15, D_high = πK/2) · `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md`
§1.3/§2.2/§2.3/§3.ii/§6 (DESIGN) · `LT03_DECALIBRATION_2026-06-24.md:13,23–26` · LT-18 §2.4 · STATE.md
keystone-2 / PHASE-RESOLVED NESTING. Import: K_BKT = 2/π (Kosterlitz); β = K/D (LT-18).*
