# WHY CLR RENORMALIZES — the CLR fixed point IS a self-consistent harmonic (SCHA) dressed-stiffness equation (2026-07-05)

**STATUS: THEORY + EXPLORATORY-DIAGNOSTIC NUMERIC (paper-level; no lake; Langevin bench + analytic, all
shown inline and reproduced from the frozen `l1_direct_check` state). This note attacks the central
physics candidate of the RG bridge — *is the CLR drive a physical renormalization?* — and returns a
tiered answer that does not exceed its evidence. It PROVES nothing new kernel-side. It (a) derives the
precise sense in which the CLR per-bond fixed point is a Self-Consistent Harmonic Approximation (SCHA),
(b) computes exactly where the correspondence is EXACT and where it is NOT (the single-bond von Mises
measure vs the correlated lattice-Gaussian measure — a leading-order factor of 2), and (c) runs the
decisive four-object numeric that folds in the apples-to-apples floor fix the L1 verdict flagged. The
numeric is labelled EXPLORATORY-DIAGNOSTIC: it feeds the next prereg, it is not itself a gated verdict.**

**This is the SIXTH front of the α↔homeostat bridge, and the first that asks the mechanism question
head-on.** The RG bridge note settled the *flow* question (NO — CLR is not the Kosterlitz RG flow;
`RG_BRIDGE_IDENTITY_2026-07-05.md:178,289`). The L1 scoping note stated the *stiffness* link
(`[H-STIFF]`: is the CLR-frozen `K_eff` the renormalized stiffness?; `L1_STIFFNESS_SCOPING_2026-07-05.md:190`).
The L1 direct check *measured* it and returned **H-STIFF-VIOLATED as frozen** (`ρ_ANNEAL = 0.9752` misses
the ±2% band; commit `6a7c359`). This note asks the question underneath all three: **if `R₀(K) =
⟨cos⟩_vonMises(K)` is a thermal average, then the CLR writes a fluctuation-averaged alignment into `K` —
so the fixed point solves a self-consistent DRESSED-stiffness equation. Does the substrate therefore
renormalize *physically*, by construction?**

**Tiers (never rounded up):** **PROVEN** (Lean kernel) · **STANDARD** (textbook 2D-XY / SCHA) ·
**DERIVED** (composed on paper from labelled inputs) · **EMPIRICAL** (measured here, provenance cited) ·
**IMPORTED** (external constant/identification taken, not derived) · **HYPOTHESIS** (named open link) ·
**DISANALOGY** (an established structural mismatch) · **CONSISTENT** (numbers line up but the link is not
derived).

**Three couplings, named throughout (the standing same-value-wrong-object guard,
`L1_STIFFNESS_SCOPING_2026-07-05.md:24-28`):** **[BARE]** the un-dressed geometric drive `(r/2)cos Δθ`;
**[K_CLR]** the frozen CLR field `K*_ij`; **[Υ_meas]** the measured helicity modulus (renormalized
stiffness) of that same frozen state; and the new fourth object **[Υ_SCHA]** the self-consistent harmonic
prediction. `ρ := Υ_meas / K_CLR`.

---

## 0. HEADLINE (tiered, capped at the evidence)

> **The CLR per-bond fixed point `K*_ij = (r/2)cos(Δθ_ij)·R₀(K*_ij)` IS a self-consistent harmonic
> dressed-stiffness equation of the SCHA form `[dressed] = [bare]·⟨cos⟩(dressed)` — [DERIVED], and
> [EMPIRICAL]-confirmed: `[K_CLR] = 2.086` sits `0.711×[BARE] = 2.933` below the bare drive, dressed by
> exactly `R₀(K*) = ⟨cos⟩_vonMises`. So CLR renormalizes PHYSICALLY: the spin-wave dressing is absorbed
> at construction. BUT the CLR uses the SINGLE-BOND von Mises measure, which OVER-DRESSES by exactly the
> BZ lattice-screening factor 2 relative to the correlated-lattice SCHA — so it is a MEAN-FIELD SCHA, not
> the exact lattice SCHA. [DERIVED, leading order]. The measured helicity confirms the SCHA-half BOTH
> ways: the flat (vortex-free) control matches the SCHA spin-wave prediction to `0.03%` cold, and the
> measured stiffness DEPARTS from SCHA at NOISE because SCHA misses the vortex — the textbook SCHA
> failure, exhibited directly. The residual cold `ρ`-deficit that violated the ±2% band is NOT the
> denominator floor (the apples-to-apples fix moves `ρ` by `+0.0009`); it is the vortex soft-mode — the
> SCHA-missed vortex-half — a REAL correction `[H-STIFF]` must carry. Token: CLR-RENORMALIZES-CONFIRMED
> (EXPLORATORY-DIAGNOSTIC).**

**What this does and does not buy the bridge.** It CONFIRMS the *mechanism* claim (CLR = SCHA-half,
spin-wave dressing by construction) and it CONFIRMS that the L1-verdict miss is real dressing not an
artifact — so `[H-STIFF]` stays VIOLATED-as-frozen at the ANNEAL point, now *explained*. It does NOT
close the bridge: the von-Mises→lattice factor-of-2, the core-sector `2/π` pinning (this rig measures the
BULK mean, `K_CLR = 2.086 ≠ 2/π`), and the Edge-Law dynamics (L2) remain open. The decomposition
"CLR = SCHA-half + band = vortex-half" is **CONSISTENT, not DERIVED** (§3.4).

---

## 1. STANDARD — the SCHA for the 2D-XY stiffness

**[STANDARD]** The Self-Consistent Harmonic Approximation (SCHA; equivalently the variational
Feynman–Bogoliubov / Gaussian trial method) replaces the XY Hamiltonian
`H = −J Σ_⟨ij⟩ cos(θ_i−θ_j)` with the best harmonic trial `H₀ = ½ Σ_⟨ij⟩ J_eff (θ_i−θ_j)²`, and fixes
the renormalized coupling `J_eff` by minimizing the Bogoliubov free energy `F ≤ F₀ + ⟨H − H₀⟩₀`. The
stationarity condition is the **self-consistency**

> `J_eff = J·⟨cos(θ_i−θ_j)⟩₀`,   average over the Gaussian trial at coupling `J_eff`.   **[STANDARD]**

For a Gaussian field `⟨cos Δθ⟩₀ = e^{−½⟨(Δθ)²⟩₀}` (Debye–Waller), and the nn variance on the 2D square
lattice is the standard BZ integral (verified inline below, `= ½`):

> `⟨(Δθ)²_nn⟩₀ = (D/J_eff)·∫ d²k/(2π)² (1−cos k_x)/(2−cos k_x−cos k_y) = D/(2 J_eff)`.   **[STANDARD]**

So the dimensionless SCHA fixed point (with `β = J/D`, `k_eff = J_eff/D`) is

> `k_eff = β·e^{−1/(4 k_eff)}`   ⟹ (leading order)  `k_eff ≈ β − 1/4`.   **[STANDARD, leading order]**

This reproduces the L1 spin-wave stiffness `K_R^{sw} = β − 1/4` exactly
(`L1_STIFFNESS_SCOPING_2026-07-05.md:60`). **SCHA IS the self-consistent resummation of the spin-wave
softening.**

**What SCHA captures and what it misses [STANDARD].** (i) It captures the *spin-wave dressing*
self-consistently — the Debye–Waller softening feeds back on itself (stiffer coupling → smaller
fluctuations → less softening). (ii) It **MISSES vortices**: the Gaussian trial `H₀` has a single-valued
harmonic phase — no topological defects. Consequently SCHA gives a spinodal collapse of `J_eff` at a
temperature **above** the true BKT `T_c` (it neglects the vortex-unbinding that destroys the stiffness at
lower `T`). **SCHA overestimates `T_c`** (Pokrovsky–Uimin / Wood–Dash). This "captures spin-waves, misses
vortices, overestimates `T_c`" triple is the fingerprint we test for in §3.

---

## 2. THE MAPPING — the CLR fixed point read as a SCHA

### 2.1 `R₀(K) = ⟨cos⟩_vonMises(K)` is a thermal average [STANDARD]

The von Mises distribution `p(φ) ∝ e^{K cos φ}` is the exact single-angle Gibbs measure in a cosine
potential; its mean resultant length is

> `⟨cos φ⟩_vM = I₁(K)/I₀(K) = R₀(K)`.   **[STANDARD]**

`R₀(K)` is therefore a **fluctuation-averaged alignment** at concentration `K`, not a bare projection.
(Verified: `R₀(2/π) = 0.30320`, `repel_cert.py`; `R₀` monotone `↑ 1`, `l1_direct_check.py:141`.)

### 2.2 The CLR fixed point is `[dressed] = [bare]·⟨cos⟩(dressed)` [DERIVED]

The per-bond CLR fixed point on the frozen chiral-vortex phase profile is
(`paper.tex:778`, verbatim):

> `K*_ij = (r/2)·cos(Δθ_ij)·R₀(K*_ij)`.

Read it with §2.1:

> `K*_ij  =  [(r/2)cos Δθ_ij]  ·  ⟨cos φ⟩_vonMises(K*_ij)`
>          =   [BARE]           ·   [self-consistent thermal alignment at the DRESSED coupling].

This is **structurally identical to the SCHA self-consistency `J_eff = J·⟨cos⟩(J_eff)`** — [DERIVED,
algebraic identity of the fixed-point equation]. The three roles map cleanly:

| SCHA object | CLR object | tier |
|---|---|---|
| bare coupling `J` | **[BARE]** `(r/2)cos Δθ_ij` — the un-dressed geometric drive | DERIVED (reading of the FP) |
| dressing `⟨cos⟩₀` | `R₀(K*) = ⟨cos⟩_vonMises(K*)` — self-consistent, evaluated at the dressed `K*` | STANDARD |
| renormalized `J_eff` | **[K_CLR]** `K*_ij` — the frozen dressed coupling | DERIVED |

**What plays the temperature.** In SCHA the temperature enters through `⟨(Δθ)²⟩ ∝ D` (the Debye–Waller
exponent). In the CLR, the von Mises **concentration is the coupling `K` itself** — i.e. the CLR runs its
dressing at an INTRINSIC unit temperature `D_CLR ≡ 1` (the coupling is measured in units of the CLR
noise). This is the `β = K/D` identification of LT-18 read at `D=1` (`L1_STIFFNESS_SCOPING_2026-07-05.md:82`,
[IMPORTED]); it is why `R₀(K*)` in the fixed point takes `K*` directly and not `β = K*/D_eval`. **The A9′
evaluation noise `D_eval` (0 / 0.05 / 1.5) is a SEPARATE knob**: it dresses `[Υ_meas]` on top of the
already-dressed `[K_CLR]` (§3), and is `≈0` at the operating (CONSOLIDATE/ANNEAL) point.

### 2.3 Where it is EXACT and where it is NOT — von Mises single-bond vs lattice Gaussian [DERIVED]

The CLR and SCHA self-consistencies have the **same form** but take `⟨cos⟩` over **different measures**.
This is the one place the correspondence is not exact, and the difference is computable at leading order.

- **CLR — single-bond von Mises** `p(φ) ∝ e^{K cos φ}`: variance `Var_vM ≈ 1/K` (large `K`);
  `⟨cos⟩ = R₀(K) = 1 − 1/(2K) − 1/(8K²) + O(K⁻³)`. **Dressing `d_vM = 1/(2K)`** (leading).
- **SCHA — correlated lattice Gaussian**: nn variance `σ²_nn = (D/K)·(BZ) = D/(2K)`, and at the CLR's
  intrinsic `D=1`, `σ²_nn = 1/(2K)`; `⟨cos⟩ = e^{−σ²/2} = e^{−1/(4K)}`. **Dressing `d_lat = 1/(4K)`**
  (leading).

> **`d_vM / d_lat = 2` EXACTLY at leading order.**   **[DERIVED]**

The factor is `1/(BZ integral) = 1/(½) = 2`. **Physical content:** the single-bond von Mises puts the
*entire* phase fluctuation (`1/K`) on the one bond; in the lattice the nn phase difference variance is
only `1/(2K)` — HALF — because the three other bonds at each site share/screen the fluctuation (the BZ
integral `∫(1−cos k_x)/(2−cos k_x−cos k_y) = ½`). **The CLR OMITS the lattice screening; it is a
MEAN-FIELD SCHA that over-dresses the stiffness by 2×.**

Verified inline (`scha_check.py:von_mises_vs_lattice`, reproduced):
```
BZ integral ∫(1−cos k_x)/(2−cos k_x−cos k_y) d²k/(2π)² = 0.50000   (expect ½)   [EMPIRICAL, exact]
K :   R₀(K)     d_vM=1−R₀   d_lat=1−e^{−1/4K}   d_vM/d_lat (exact)
2.0   0.6978    0.3022      0.1175              2.572
5.0   0.8934    0.1066      0.0488              2.186
10.0  0.9486    0.0514      0.0247              2.082         → 2 as K→∞  [DERIVED confirmed]
```
The exact ratio at the operating `K≈2` is `2.5`, not `2.0`: the `O(1/K)` tail of `R₀` is non-negligible
there. **The clean statement is the LEADING order (2×); the finite-`K` correction is real and of the same
sign (von Mises always over-dresses).** Never rounded up: at `K=2.086` the CLR dresses to `0.711×BARE`
while the lattice SCHA dresses only to `0.911×BARE` (§3), a genuine `O(1)` gap.

---

## 3. THE DECOMPOSITION CLAIM — the four-object numeric (EXPLORATORY-DIAGNOSTIC)

**Rig:** `foundation/experiments/ep_kuramoto/scha_check.py`, extending the frozen-vortex state of
`l1_direct_check.py` (imported, not forked; cross-check reproduces the committed L1 `ρ_N` exactly). Four
objects on the **SAME alive-x bond set with dead-core bonds handled identically** (the apples-to-apples
floor fix): `[BARE]`, `[K_CLR]`, `[Υ_SCHA]`, `[Υ_meas]`. Three A9′ arms + a flat (vortex-free) control.
`L=32`, seeds `{201,202,203}`, `~25 s`. **Label: EXPLORATORY-DIAGNOSTIC — feeds the next prereg.**

### 3.1 The four objects (L=32, alive-x, `n=1020`) [EMPIRICAL]

```
[BARE      (r/2)cos ]  = 2.9333                                 the un-dressed drive
[K_CLR     frozen   ]  = 2.0865   (K_CLR/BARE = 0.7113 = R₀ dressing)   ← dressed 29% below bare
[Υ_SCHA^vM  = K_CLR ]  = 2.0865   single-bond von-Mises SCHA (TAUTOLOGY: the CLR FP IS this)
[Υ_SCHA^lat  D=1    ]  = 2.6712   (/BARE = 0.9107)   lattice-Gaussian SCHA (dressed only 9%)
 diamag0 (T=0 helicity)= 2.0744   ⟨K* cos Δθ*⟩ — the frozen diamagnetic density
```

**Reading (i) — `[K_CLR]` is genuinely a DRESSED stiffness.** It sits at `0.711×[BARE]`, dressed by the
von Mises `R₀(K*)`. This is the SCHA-half, [EMPIRICAL]-confirmed: the CLR does not carry the bare drive,
it carries a fluctuation-softened coupling. **Reading (ii) — the dressing is the MEAN-FIELD (over-)
dressing.** The physically-correct lattice SCHA at the same intrinsic `D=1` dresses only to `0.911×BARE`
(`Υ_SCHA^lat = 2.671`); `[K_CLR] = 2.086` is dressed 2× more — the §2.3 factor. So the CLR renormalizes,
but to the mean-field value, not the exact lattice stiffness.

### 3.2 Prediction (ii) — `[K_CLR]` tracks `[Υ_SCHA]` better than `[BARE]` [EMPIRICAL]

Field-level (per-bond) tracking on the alive-x set:
```
cos(K_CLR, Υ_SCHA^lat) = 0.99986   ratio = 0.7811   |ratio−1| = 0.2189
cos(K_CLR, BARE)       = 0.99983   ratio = 0.7113   |ratio−1| = 0.2887
```
**Honest read:** the **cos-similarity is ~1 for BOTH** — because all three fields inherit the same
`cos(Δθ*)` spatial structure, cos-similarity is *not* discriminating (stated plainly, not rounded into a
result). The **RATIO discriminates**: `[K_CLR]` is closer to `[Υ_SCHA^lat]` (`|ratio−1|=0.219`) than to
`[BARE]` (`|ratio−1|=0.289`). So `[K_CLR]` is a dressed object that tracks a SCHA stiffness — but it
over-shoots the lattice SCHA (ratio `0.781 < 1`), the mean-field 2× again. **Prediction (ii) HOLDS in
direction; the magnitude carries the von-Mises caveat.**

### 3.3 Prediction (i) + the SCHA fingerprint — the per-arm table [EMPIRICAL]

```
arm            D    rho_aa   rho_N   Υ_meas  Υ_SCHA  meas/SCHA  param_aa  flat_rho  vortex_ΔP
CONSOLIDATE  0.00   0.9942  0.9933   2.0744  2.0744   1.0000    0.0000     —        0.0000
ANNEAL       0.05   0.9761  0.9751   2.0365  2.0620   0.9877    0.0263    0.9937    0.0263
NOISE        1.50   0.6982  0.6975   1.4568  1.7331   0.8405    0.1635    0.7567    0.1031
```
`Υ_SCHA(D) = diamag0·e^{−D/(4K_CLR)}` is the SCHA spin-wave prediction; `flat_rho` is the
vortex-FREE uniform-`K` control; `vortex_ΔP = param_aa − flat_param` is the extra current-fluctuation the
vortex adds.

**Prediction (i): FLOOR was NOT the miss — REAL dressing.** The apples-to-apples fix (alive-x,
`/n_alive_x`) moves `ρ_ANNEAL` from the committed `ρ_N = 0.9751` to `ρ_aa = 0.9761` — a shift of
**`+0.0009`**, `<0.1%`. `ρ_ANNEAL` stays **below** the `0.98` band edge. **The `~2%` geometric floor the
L1 builder pre-disclosed is real but small (`n_alive_x/N = 0.9961`, a `0.4%` dilution; the cos-weighting
`⟨K*cos⟩/⟨K*⟩ = 0.994` a further `0.6%`) — and fixing it does NOT rescue `[H-STIFF]` into band.** The
`H-STIFF-VIOLATED-as-frozen` token (commit `6a7c359`) STANDS. This is the branch the L1 prereg named:
*"real dressing — L1 needs the correction term."*

**The SCHA fingerprint, exhibited BOTH ways:**
- **SCHA captures the spin waves (cold).** The **flat (vortex-free) control** at ANNEAL gives
  `flat_rho = 0.9937`, matching the SCHA prediction `1 − D/(4K) = 0.9940` to **`0.03%`** [EMPIRICAL]. The
  pure spin-wave softening IS the SCHA, measured. `meas/SCHA` cold `= 0.988` (near 1).
- **SCHA misses the vortex (the residual + NOISE).** The vortex state adds `vortex_ΔP = 0.0263` of
  paramagnetic current-fluctuation at ANNEAL that the flat lattice does NOT have — the vortex's own soft
  (translational/breathing) mode. It is what moves the arm out of band: the **flat** (vortex-free) `ρ` is
  IN band at `0.9937`, the **vortex** `ρ_aa` is OUT at `0.9761` — the entire `≈1.8%` gap between them is
  the SCHA-invisible vortex mode (`vortex_ΔP/K_CLR = 0.0126` from the paramagnetic term plus the vortex's
  extra diamagnetic softening). At NOISE the vortex UNBINDS (winding lost; `l1_direct_check_results.json`
  `wind_p → 0`); `Υ_meas/Υ_SCHA = 0.84` and `vortex_ΔP = 0.103` — **SCHA over-predicts the stiffness by
  16%, the textbook "SCHA overestimates `T_c`" failure, seen directly.**

> **The cold `ρ`-deficit that violated the ±2% band is the SCHA-MISSED VORTEX SOFT-MODE — a genuine
> physical renormalization the frozen scalar `K_eff` does not encode, not a denominator artifact.**
> [EMPIRICAL]. This both *confirms* the SCHA-half (flat control) and *exhibits* the vortex-half (the
> residual), the two pieces of the decomposition.

### 3.4 The decomposition, and what would make it DERIVED vs merely CONSISTENT

**The claim (both-way):** CLR fixed point `=` spin-wave-renormalized stiffness (SCHA-half) **AND** the
legality band `=` the vortex condition (the `2/π` wall) `⟹` operating point `=` fully-renormalized
stiffness at the universal jump.

**What the numeric SUPPORTS (CONSISTENT):**
- **SCHA-half:** `[K_CLR]` is a self-consistent spin-wave-dressed stiffness (§2.2, §3.1); the flat
  control confirms the spin-wave softening is SCHA to `0.03%` (§3.3). **[DERIVED + EMPIRICAL].**
- **vortex-half, qualitatively:** the vortex soft-mode softening (§3.3) and the `2/π` vortex-marginality
  `F(R)=(πK−2)ln R` (`paper.tex:751-765`; `VortexMarginality.lean`, PROVEN) are the same physics the band
  imports; the CLR ascent presses UP into that wall (`repel_cert.py`: drift `+0.119` at `2/π`, well
  `K*=2.72`). Direction-consistent. **[IMPORTED + PROVEN kernel-side].**

**What is NOT shown (why it is CONSISTENT, not DERIVED):**
1. **The measured jump is BULK, not core.** This rig measures the BULK mean, `[K_CLR] = 2.086`, which is
   the SCHA-dressed value **far from `2/π = 0.637`**. The `2/π` lives only in the single-vortex CORE
   sector (the band, `EDGE_LAW_PINNING_2026-07-04.md:222`, gap G2); this rig does NOT isolate it. "Operating
   point at the jump" is a CORE-sector claim the bulk mean cannot certify. **[OPEN].**
2. **The von-Mises→lattice factor of 2 (§2.3).** The CLR dresses to the MEAN-FIELD stiffness, `2×` past
   the exact lattice SCHA. For the core `K_eff` to land on the *renormalized* `2/π` (not a mean-field
   over-dressed value) this factor must be shown controlled in the core sector. **[OPEN].**
3. **The vortex-half is a CONSTRAINT, not a dressing the CLR performs.** The SCHA-half is *absorbed by
   construction*; the vortex-half is *imported* as the legality wall the ascent presses against. They are
   two different kinds of object (a self-consistency vs a boundary condition). The bridge headline is
   therefore **"the SCHA-dressed ascent presses against the vortex wall"**, echoing the RG-bridge verdict
   (`RG_BRIDGE_IDENTITY_2026-07-05.md:180` — rests-at-the-edge, not is-the-flow). **[CONSISTENT].**
4. **L1 + L2 still open.** Even granting SCHA-half, `[H-STIFF]` (L1) is VIOLATED-as-frozen at ANNEAL by
   the vortex mode, and the Edge-Law *dynamics* (L2, the antecedent that the loop lands on the KKT
   boundary) is unproven (`RG_BRIDGE_IDENTITY_2026-07-05.md:219-248`). **[HYPOTHESIS].**

> **To promote CONSISTENT → DERIVED** one needs: (a) the core-sector helicity measured AT `2/π` (not the
> bulk mean) — the Column-B `v3` helicity leg; (b) the von-Mises→lattice factor bounded in the core; (c)
> the vortex soft-mode either included in the renormalized stiffness the α proof uses, or shown to be the
> very `y²` screening the band encodes; (d) L2. Until then the decomposition is **CONSISTENT** — the
> numbers line up in sign and the SCHA-half is confirmed, but the "operating point = renormalized jump"
> conjunction is not derived.

---

## 4. VERDICT + where this leaves the bridge

### 4.1 Tiered verdict

- **Is the CLR fixed point a self-consistent harmonic (SCHA) dressed-stiffness equation?** **YES —
  [DERIVED]** (§2.2, the algebraic identity `[dressed]=[bare]·⟨cos⟩(dressed)`) **and [EMPIRICAL]-confirmed**
  (`[K_CLR] = 0.711×[BARE]`, dressed by `R₀ = ⟨cos⟩_vM`; §3.1). CLR renormalizes physically.
- **Is it the EXACT lattice SCHA?** **NO — [DERIVED DISANALOGY]:** the single-bond von Mises measure
  over-dresses by the BZ factor `2` (leading; `2.5` at `K≈2`). CLR is a **MEAN-FIELD SCHA** (§2.3).
- **Does SCHA capture the substrate's dressing?** **Spin-wave half YES** (flat control `= SCHA` to
  `0.03%` cold); **vortex half NO** (the vortex soft-mode, `vortex_ΔP = 0.026` cold → `0.103` at NOISE, is
  SCHA-invisible) — the textbook "captures spin-waves, misses vortices" fingerprint, [EMPIRICAL]. §3.3.
- **Was the L1-verdict cold miss a floor artifact?** **NO — [EMPIRICAL]:** apples-to-apples moves
  `ρ_ANNEAL` by `+0.0009`; the deficit is the real vortex-mode dressing. **`H-STIFF-VIOLATED-as-frozen`
  STANDS, now EXPLAINED.**
- **Net:** **CLR-RENORMALIZES-CONFIRMED (EXPLORATORY-DIAGNOSTIC).** The `2/π` enters the α derivation NOT
  as a CLR flow fixed point (REFUTED, `repel_cert.py`) but as the vortex constraint boundary the
  **SCHA-dressed ascent presses against** — the mechanism reading the RG-bridge note reached for is now
  numerically supported, with the SCHA-half confirmed and the vortex-half exhibited. The decomposition is
  **CONSISTENT, not DERIVED** (§3.4).

### 4.2 Ordered next steps (cheap falsifiers first)

| # | item | tier target | why |
|---|---|---|---|
| 1 | **Core-sector helicity at the vortex core** (not the bulk mean) — does `K_eff^core → 2/π`? | EMPIRICAL | the §3.4-(1) gap: this rig measured BULK `2.086`; the `2/π` claim is core-sector. Pairs with `v3` helicity. |
| 2 | **von-Mises→lattice factor bound in the core** (is the 2× controlled where `K_eff→2/π`?) | DERIVED | §3.4-(2); decides whether the mean-field over-dressing corrupts the jump location. |
| 3 | **Is the vortex soft-mode the `y²` screening?** connect `vortex_ΔP` to the KT dielectric `4π³y²` | DERIVED | §3.3 residual = §1 vortex-pair channel? would fuse the two halves. |
| 4 | **Frozen-BARE control** (freeze couplings at `[BARE]`, thermalize at `D=1`, measure Υ) → does the LATTICE dress bare down to `2.671` (lattice SCHA) or `2.086` (CLR)? | EMPIRICAL | directly tests whether the substrate's *physical* dressing is mean-field or lattice — the sharpest §2.3 falsifier. |
| 5 | **T-PD boundary pre-check + L2** (`RG_BRIDGE §4.4`) | EMPIRICAL→FRONTIER | the dynamics antecedent; unchanged by this note. |

**The standing guard (restated):** the shared value `2/π` + the shared marginality condition is NOT
evidence of a shared dynamical object; and now, the SCHA correspondence is a *mean-field* one — name
which measure every `⟨cos⟩` is taken over (single-bond von Mises vs lattice Gaussian) and which coupling
every claim is about (`[BARE]`/`[K_CLR]`/`[Υ_SCHA]`/`[Υ_meas]`). This note's own result — CLR IS a SCHA —
must not be over-read into CLR IS the *exact* renormalization: the factor of 2 is the receipt.

---

*Sources (file:line, load-bearing, verified on disk 2026-07-05):
`papers/publication/coherence_lattice_alpha/paper.tex:733` (PLM-freezing CLR ODE `K̇=η[R₀(K)c−2K/r]`),
`:751-765` (vortex marginality, `F(R)=(πK_eff−2)ln R`), `:773` (`[H-STIFF]` named hypothesis), `:778`
(the per-bond CLR fixed point `K_ij=(r/2)cos(Δθ_ij)R₀(K_ij)`) ·
`foundation/docs/L1_STIFFNESS_SCOPING_2026-07-05.md:24-28` (three named couplings), `:52-60`
(`⟨(Δθ)²_nn⟩=D/(2K)`, `K_R^{sw}=β−1/4`), `:82` (`β=K/D` LT-18), `:190-201` (`[H-STIFF]` lemma) ·
`foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md:178,180,219-248,289` (PARTIAL-CORRESPONDENCE; L2 gap
list; rests-at-the-edge) · `foundation/docs/EDGE_LAW_PINNING_2026-07-04.md:222` (G2 core-sector caveat) ·
`foundation/Foundation/Rung0_Substrate/VortexMarginality.lean` (`vortex_marginality`, `edge_law_pinned`,
PROVEN) · `certs/clr_repulsion/repel_cert.py` (CERT: drift `+0.119208` at `2/π`, well `K*=2.7242`,
`R₀(2/π)=0.30320` — reproduced) · `foundation/experiments/ep_kuramoto/l1_direct_check.py` (frozen-vortex
rig; `H-STIFF-VIOLATED` verdict, commit `6a7c359`; `ρ_CONSOLIDATE=0.9933`, `ρ_ANNEAL=0.9752`) ·
`foundation/experiments/ep_kuramoto/scha_check.py` + `scha_check_results.json` (THIS note's four-object
diagnostic; all inline numbers reproduced). IMPORTS carried: `K_BKT=2/π` (Nelson–Kosterlitz universal
jump, `[RENORM-Υ]`, NOT a CLR output); `β=K/D` (LT-18); the SCHA / Feynman–Bogoliubov variational method
(STANDARD).*
