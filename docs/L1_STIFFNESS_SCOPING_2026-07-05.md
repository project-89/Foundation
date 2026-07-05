# L1 STIFFNESS SCOPING — when does the CLR-frozen K_eff equal the vortex-free-energy stiffness? (2026-07-05)

**STATUS: THEORY / SCOPING (paper-level; no lake; small analytic + arithmetic checks only, all shown
inline). This document works out the ONE open link L1 of the α↔homeostat prize — the identification the
α derivation uses implicitly and the role-audit located exactly: `paper.tex:773` `[H-STIFF]`,
`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:43–53`. It states the lemma to prove, the regime where it plausibly
holds, the regime where it fails, and the sharpest cheap pre-registerable numerical check. It PROVES
nothing new: it scopes. Every imported number is named by WHICH OBJECT it is.**

**Rigor labels, per claim:** **STANDARD** (textbook 2D-XY / BKT) · **DERIVED** (composed here from
labelled inputs) · **EMPIRICAL** (measured / calibrated, provenance cited) · **IMPORTED** (external
constant taken, not derived) · **CONJECTURAL** (plausible, unproven) · **HYPOTHESIS** (the named open
link). Never rounded up. Nulls are results.

---

## 0. THREE NAMED OBJECTS — the same-value-wrong-object guard, front-loaded

The failure mode this note is written against is the program's fourth "SAME VALUE, WRONG OBJECT" trap
(`EDGE_ADJUDICATION_SPLIT_2026-07-05.md:112–117`): `2/π` imported into the wrong ROLE. There are THREE
distinct couplings that this arc must never silently collapse. Every number below is tagged with which
one it is.

| tag | object | definition | what it is in BKT source physics |
|---|---|---|---|
| **[BARE-K]** | bare coupling | the microscopic per-bond coupling constant `K` in `H = −Σ K_ij cos(θ_i−θ_j)`; its dimensionless form `β = K/D` (D = noise/temperature) | the *bare* lattice coupling. Its BKT point is **geometry-dependent**: square lattice bare `β_c ≈ 1.12` (`EDGE_MEMORY_PREREG_2026-07-04 §1`, `beta_BKT_lattice_ref`) |
| **[EFF-K_eff]** | CLR-frozen PLM local coupling | the per-bond equilibrium coupling the CLR dynamics settles each bond to and then FREEZES: `R₀(K*_ij) = 2K*_ij/(r·c_ij)` (`paper.tex:735`), a LOCAL mean | **the object the α proof plugs into** `F(R)`. In the single-vortex sector the Edge Law pins it to `2/π` (`paper.tex:759,763`) |
| **[RENORM-Υ]** | renormalized stiffness / helicity modulus | the true long-wavelength spin stiffness `Υ` of the frozen state; dimensionless `K_R := Υ/D` | **the object BKT marginality is REALLY about.** The Nelson–Kosterlitz universal jump `K_R(T_c⁻) = 2/π` is a statement about **this** object — the *renormalized* stiffness, **geometry-independent** (`EDGE_ADJUDICATION_SPLIT_2026-07-05.md:22–23`) |

**The question of this note, said in these three names:** the α derivation's part-(iii) evaluates
`F(R) = (π·[EFF-K_eff] − 2)ln(R/a)` (`paper.tex:753`) and reads marginality at `[EFF-K_eff] = 2/π`.
But the `K` that governs the continuum vortex free energy in the source physics is `[RENORM-Υ]/D`, not
`[EFF-K_eff]`. **[H-STIFF] is the claim `[EFF-K_eff] = [RENORM-Υ]/D` up to `O(x)`.** This note computes
`x`, and asks in which A9′ phase the evaluation legitimately happens.

**The three must never be read as one number even when they numerically coincide.** They coincide
(all `= 2/π`) exactly and only in the cold-phase frozen state — which is the whole content of the
lemma, not a licence to drop the distinction.

---

## 1. STANDARD — how a bare coupling renormalizes to a stiffness in the 2D XY model

**[STANDARD]** In the 2D XY model two mechanisms carry `[BARE-K]` down to `[RENORM-Υ]`, and the
renormalized value is what jumps to `2/π` at the transition. This is why the bare critical coupling must
sit ABOVE `2/π`.

### 1.1 Spin-wave softening (analytic, non-singular)

Expanding `H = −Σ K cos(Δθ)` to harmonic order gives Gaussian spin waves with equal-time
nearest-neighbour phase variance (2D-XY, the standard BZ integral `∫ d²k/(2π)² (1−cos k_x)/(2−cos
k_x−cos k_y) = 1/2`):

> `⟨(Δθ)²_nn⟩_eq = D/(2K)`   ⟹   `⟨cos Δθ⟩ ≈ e^{−D/(4K)} ≈ 1 − D/(4K)`  **[STANDARD]**

so the diamagnetic (thermally-averaged) bond stiffness is softened to `Υ_sw = K(1 − D/(4K)) = K − D/4`
(energy units; `K` plays `J`, `D` plays `T`; Nelson–Kosterlitz 1977, cited at `paper.tex:751`
`\cite{NelsonKosterlitz1977}`). In dimensionless form:

> `K_R^{sw} := Υ_sw/D = β − 1/4`,   `β := K/D`.  **[STANDARD, leading order]**

*(The paramagnetic transverse-current correction is `O(β⁰)`-subleading in the Gaussian theory and is
dropped here; the coefficient `1/4` is the leading term. The exact bare→jump split is model-dependent —
only its O(1) magnitude is load-bearing below.)*

### 1.2 Vortex-pair dielectric screening (singular, drives the jump)

Bound vortex–antivortex pairs are a polarizable medium that screens the stiffness further. The
Kosterlitz–Thouless recursion in integral form (the Coulomb-gas dielectric, computed by the RIGOR
route, **cited not recomputed**):

> `1/K_R(l) = 1/K_bare + 4π³ ∫₀^l y(l')² dl'`  — `y` = pair fugacity
> (`VORTEX_VP_SCOPING.md:57`; `ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55`)  **[IMPORTED, computed]**

This route "reproduces the Nelson–Kosterlitz jump (`K_R → 2/π`)" — i.e. it is exactly the machine that
takes a *thermal* `[BARE-K]` and delivers the *renormalized* `[RENORM-Υ]` `= 2/π` at criticality.

### 1.3 Why bare `β_c ≈ 1.12 > 2/π` — the arithmetic, in the three names

The renormalized value must land ON the jump, so the bare must sit above it. Compose §1.1 + §1.2 at the
square-lattice bare critical point `[BARE-K]: β_c = 1.12`:

- spin waves: `K_R^{sw} = 1.12 − 0.25 = 0.87` **[DERIVED from STANDARD]**
- vortex pairs: `0.87 → 0.637 = 2/π` (the singular §1.2 reduction) **[the jump]**

So the `1.12 → 0.637` collapse (a 43% reduction of the bare) splits ≈ 0.25 spin-wave + ≈ 0.23 vortex —
**both O(1) at the transition.** `[BARE-K] ≫ [RENORM-Υ]` on any thermally-fluctuating lattice, and the
gap is not a small correction: it is the entire distance from 1.12 to 2/π.

**Independent corroboration that this is the right physics** (the v1 edge-memory rows, read in these
names): at `[BARE-K]: β = 2/π` on the honest 2D-XY lattice, §1.1 gives `K_R^{sw} = 0.637 − 0.25 =
0.387 < 2/π` → below the jump → vortex-proliferating → **disordered bulk**. The rig measured exactly
that: `β = 2/π` is BULK, `r = 0.025`, `τ_e = 1.05` (`EDGE_MEMORY_TEST_2026-07-05.md:66,137`), and the
marginal window onset brackets `β ≈ 1.12`, the lattice's OWN bare BKT (`:137–142`). The measured decay
exponent runs `~1.4–2.2×` the pure spin-wave `η/2 = 1/(4πβ)` (`:214`) — i.e. an *extra* dressing beyond
spin waves, the vortex-pair piece, of the right sign. **The frozen-J thermal lattice sits squarely in
the regime where [H-STIFF] FAILS** (§4.3), and v1 measured precisely that failure gap.

---

## 2. THE FROZEN-PLM ARGUMENT — the paper's implicit defense, made explicit

The α proof does NOT evaluate `F(R)` on a thermal lattice. It evaluates it at a **CLR-frozen PLM**: "by
Lemma (plm-freezing), every bond coupling `K_ij` is then frozen at its unique equilibrium `K*_ij` … the
BKT free energy is evaluated at these frozen couplings" (`paper.tex:763`). The implicit defense — that a
frozen PLM is a `T→0` / consolidate state where thermal dressing vanishes so `[EFF-K_eff] ≈
[RENORM-Υ]/D` — is the content of `[H-STIFF]` (`paper.tex:773`). Made explicit, the defense turns on
**which A9′ phase the marginality evaluation happens in**, because the substrate does not run at `T→0`:
it cycles.

### 2.1 The operating noise band (A9′ cycle)

**[EMPIRICAL / DESIGN]** `LT-05` A9′ controller: `D = 1.5 / 0 / 0.05` for NOISE / CONSOLIDATE / ANNEAL,
durations `T = 300 / 600 / 300` (`LT_1_20_REVIEW.md:22`; `LT03_DECALIBRATION_2026-06-24.md:81–82`). The
slow variable is the coupling constant `K ∈ [1.62, 3.0]` (`BAND_INTERSECTION_2026-07-04.md:81`, point
`K_init = 2`); `D` is cycled fast around it. The global `β = K/D` per phase (`:85–87`): NOISE `β ≈ 1.33`,
ANNEAL `β ≈ 40`, CONSOLIDATE `β = ∞`. **The global β is ORDERED (≫ 2/π) in every phase**; the marginal
`[EFF-K_eff] = 2/π` lives in the single-vortex CORE sector, not the bulk (Edge Law sector caveat,
`EDGE_LAW_PINNING_2026-07-04.md:222–227`, gap G2).

### 2.2 The spin-wave dressing at each operating D (the load-bearing computation)

The fractional spin-wave softening of the stiffness is `x_sw = ⟨(Δθ)²_nn⟩_state / 2`. If the local bonds
thermalize to the phase's `D`, `x_sw = D/(4K)` (§1.1). Evaluated at the operating points, with the
coupling constant `K ≈ 2` (init; range over `K∈[1.62,3.0]` in brackets):

| A9′ phase | D | `x_sw = D/(4K)` at K=2 | range over K∈[1.62,3.0] | reading |
|---|---|---|---|---|
| **CONSOLIDATE** | 0 | **0** (exact) | 0 | no thermal spin waves — `[BARE-K] = [RENORM-Υ]` for the SW piece |
| **ANNEAL** | 0.05 | **0.0063** (≈0.6%) | 0.0042 – 0.0077 | cold: dressing `~0.01`, negligible |
| **NOISE** | 1.5 | **0.19** (≈19%) | 0.125 – 0.231 | hot: O(20%) — RE-DRESSES the stiffness IF local bonds thermalize |

**[DERIVED]** So the task's own framing is confirmed arithmetically: **the marginality evaluation is
legitimate in the cold phase (`x_sw ≈ 0` – `0.01`) and is NOT legitimate under a locally-thermalizing
NOISE burst (`x_sw ≈ 0.19`).** A worst-case upper bound: if the core bond itself thermalizes to its own
local `β = 2/π`, then `x_sw = 1/(4·(2/π)) = π/8 = 0.393` (D-independent, since `β` is pinned at the edge)
— a ~39% re-dressing. Either operating estimate (bulk-K `~0.19` or core `~0.39`) says the same thing:
**a fully-thermalized NOISE phase destroys `[H-STIFF]`; a cold phase preserves it.**

### 2.3 The substrate's OWN escape — band-selective noise (why NOISE may NOT re-dress the local stiffness)

There is a real, substrate-native reason the NOISE phase may leave `[EFF-K_eff] ≈ [RENORM-Υ]` intact.
The A9′ NOISE window is **not white thermal noise**; it is band-selected: `D_noise = 1.5` is chosen to
"decohere global Fiedler mode at saturation ∧ **keep neighbor PLMs**" (`LT03_DECALIBRATION_2026-06-24.md:81`).
The `θ̄` (k=0 global) mode is a soft Goldstone that diffuses (`Var(θ̄) ~ 2Dt/N`,
`EDGE_MEMORY_PREREG_2026-07-04 §1.2`); the NEAREST-NEIGHBOUR phase difference — which sets `x_sw` — is a
STIFF mode. A noise budget spent decohering the soft global mode need not thermalize the stiff local
bonds to the full equilibrium `D/(2K)`. **If** the NOISE band delivers `⟨(Δθ)²_nn⟩ ≪ D/(2K)` (local
bonds preserved), **then** `x_sw` stays at anneal-level `~0.01` even during NOISE, and `[H-STIFF]` holds
across the whole cycle.

**This is EMPIRICAL/DESIGN, not proven, for the LOCAL stiffness.** LT-03 calibrates the window against
the GLOBAL Fiedler mode (`R_crit 1.5 vs 2.5`, `LT_1_20_REVIEW.md:20`) — it does not certify that
`⟨(Δθ)²_nn⟩` stays cold during NOISE. **This is the single measurable that decides whether the cycle
re-dresses the stiffness** (§4.4, the check).

---

## 3. VORTEX-PAIR SCREENING at the frozen state — connect, do not recompute

The α single-vortex sector assumes an **isolated** unit-charge vortex in vacuum (`paper.tex:757–759`):
one vortex, no partners. The §1.2 dielectric screening is proportional to the bound-pair fugacity `y`.
Two facts, both **imported** from the RIGOR route:

1. **At a frozen PLM with a single isolated vortex there are no thermal pairs.** In CONSOLIDATE
   (`D = 0`) thermal pair creation is off (`y → 0`); the dielectric integral `4π³∫y²dl → 0`; hence
   `1/K_R ≈ 1/K_bare` for the vortex piece — **nothing to screen.** The isolated-vortex vacuum is
   self-consistently un-screened. **[DERIVED from IMPORTED integral]**

2. **The residual (forced, geometric) pair fugacity on the diamond is tiny.** The minimal diamond
   vortex is a `2π` winding round one girth-6 hexagon with **forced exact** fugacity
   `y₀ = R₀⁶ = 7.7695584426×10⁻⁴` (`VORTEX_VP_SCOPING.md:65`). The screening correction it induces is
   `x_vortex = 4π³ y₀² L_eff`. With `L_eff ≈ 40` (`ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:73`):

   > `x_vortex = 124.025 × (7.77×10⁻⁴)² × 40 ≈ 3.0×10⁻³` (≈0.3%)  **[DERIVED]**

   — the same object as the `+0.004` VP piece the Coulomb-gas dielectric already produces
   (`VORTEX_VP_SCOPING.md:57`), and the reason `Δ(1/α) ∝ y₀²` sits at the `few×10 ppb` floor. **The
   vortex-pair contribution to the bare↔renormalized gap at the frozen diamond PLM is `O(10⁻³)` —
   negligible next to the spin-wave term.**

So of the two renormalization channels, at the frozen isolated-vortex state the vortex-pair channel is
structurally small (`~0.3%`, geometry-forced tiny fugacity) and the whole question reduces to the
spin-wave channel of §2 — i.e. to **which phase the evaluation happens in.**

---

## 4. THE DELIVERABLE

### 4.1 The L1 LEMMA to prove — `[H-STIFF]`, stated precisely

> **[H-STIFF] (prize link L1).** Let the substrate rest at a CLR-frozen PLM (`paper.tex:763`)
> containing a single isolated unit-charge vortex, with CLR-frozen local coupling field `[EFF-K_eff]`.
> Let `Υ(D_eval)` be the helicity modulus `[RENORM-Υ]` of that SAME frozen configuration measured at
> evaluation noise `D_eval`, and `K_R := Υ/D_eval`. Then
> ```
>     [EFF-K_eff] = K_R · (1 + O(x)),   x = x_sw + x_vortex,
> ```
> with `x_sw = ⟨(Δθ)²_nn⟩_state / 2` (spin-wave dressing; `= D_eval/(4K)` if the local bonds thermalize,
> §2.2) and `x_vortex = 4π³ y₀² L_eff`, `y₀ = R₀⁶ = 7.77×10⁻⁴` (§3). The α proof's part-(iii)
> substitution of `[EFF-K_eff]` for `K_R` in `F(R) = (πK_R − 2)ln(R/a)` is valid **iff `x ≪ 1`.**

`x` is the object the lemma must bound. It has two named pieces, one per renormalization channel.

### 4.2 The regime where it plausibly HOLDS — cold-phase evaluation

**[CONJECTURAL, quantified]** Evaluate marginality in the COLD phase (CONSOLIDATE `D=0` or ANNEAL
`D=0.05`) of a genuinely frozen PLM:

- `x_sw ∈ {0, 0.006–0.008}` (§2.2) — spin-wave dressing off / negligible.
- `x_vortex ≈ 3×10⁻³` (§3) — isolated-vortex vacuum, geometry-forced tiny.
- **`x ≲ 0.01` (≈1%).** Here `[BARE-K] ≈ [EFF-K_eff] ≈ [RENORM-Υ]/D`, all `≈ 2/π`; the three objects
  legitimately collapse, and reading marginality at `[EFF-K_eff] = 2/π` is sound to ~1%.

This is the regime the α derivation implicitly assumes. It is the natural rest state: the CONSOLIDATE
phase is where the PLM is frozen and phases are locked. **If** (§2.3) the NOISE band is band-selective
enough to keep `⟨(Δθ)²_nn⟩` cold, the cold-phase regime is the whole A9′ cycle.

### 4.3 The regime where it FAILS

1. **Frozen-J thermal lattice (v1's regime).** A non-dynamical thermal-equilibrium XY config at fixed
   bare `β`: both channels are O(1) at the transition (§1.3), `x = O(1)`, and `[BARE-K]: β_c = 1.12 ≠
   [RENORM-Υ]: 2/π`. This is measured (`EDGE_MEMORY_TEST_2026-07-05.md`). `[H-STIFF]` is FALSE here —
   correctly, because a frozen-J lattice has nothing driving its couplings, so its bare coupling is not
   pinned at anything and `[EFF-K_eff]` (a CLR object) does not even exist. **v1 does not contradict the
   α claim — it measures the failure of the generic case the α claim explicitly excludes**
   (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:36–39`).

2. **Hot / NOISE-phase evaluation with local thermalization.** If marginality is read during a NOISE
   burst that DOES thermalize the local bonds (`x_sw ≈ 0.19–0.39`, §2.2), `[EFF-K_eff]` overstates
   `[RENORM-Υ]/D` by ~20–40%; the frozen local mean is not the renormalized stiffness. The lemma must
   therefore SPECIFY cold-phase evaluation, and the substrate must actually rest there — which reduces to
   the untested §2.3 band-selectivity claim.

### 4.4 The sharpest cheap numerical check — PRE-REGISTERABLE (spec only; DO NOT run here)

Measure `[RENORM-Υ]` DIRECTLY on a small CLR-frozen PLM with a vortex and compare to `[EFF-K_eff]`. This
is the one measurement that decides L1 empirically at bench scale.

**Rig (small).** `L = 16–32` 2D-XY patch (or a slice of the actual consolidated substrate); relax under
CLR to its frozen `K`-field; inject one unit vortex via twisted / winding boundary conditions.

**Three objects to read off the SAME frozen configuration:**
- `[EFF-K_eff]` = the CLR-frozen local coupling field (read directly — the mean surviving-bond `K*`, or
  the core-bond `K*`).
- `[RENORM-Υ]` = the helicity modulus via the STANDARD twisted-BC / current-response estimator
  `Υ = (1/N)[ Σ K cos(Δθ)(ê·x̂)² − (1/D)⟨(Σ K sin(Δθ)(ê·x̂))²⟩ ]` (Nelson–Kosterlitz), measured **in
  the frozen state at `D_eval`, without re-thermalizing.** Form `K_R = Υ/D_eval`.
- the ratio **`ρ := K_R / [EFF-K_eff]`.** `[H-STIFF]` predicts `ρ ≈ 1`.

**Pre-registered arms + tokens (freeze BEFORE running — v2 discipline,
`EDGE_ADJUDICATION_SPLIT_2026-07-05.md:119–132`):**

| arm | condition | prediction | token if met |
|---|---|---|---|
| A (cold) | CONSOLIDATE/ANNEAL, `D_eval ≤ 0.05` | `ρ ∈ [0.98, 1.02]` | **STIFF-INTACT** — `[H-STIFF]` holds in the cold phase |
| B (hot) | NOISE, `D_eval = 1.5` | band-selective (§2.3): `ρ ∈ [0.95, 1.00]`; local-thermalization: `ρ ≈ 0.6–0.8` | **discriminates** the band-selectivity defense — the arm that matters most |
| C (control) | frozen-J thermal lattice at bare `β = 2/π`, no CLR | `ρ ≈ 0.5–0.6` (v1 disordered regime) | **NEG-CONTROL** — confirms the estimator detects renormalization when it is present |

**Mandatory guards (import the v1 lessons):**
1. **Measure `⟨(Δθ)²_nn⟩` directly in each phase** — this is `2·x_sw`, the physical readout of §2.2/§2.3.
   Arm B's verdict is really a measurement of whether NOISE keeps the local bonds cold.
2. **Do NOT re-thermalize the frozen state.** Measure `Υ` on the frozen config with at most a single
   relaxation at `D_eval`; a fresh thermal equilibration would manufacture the failure (it would BE arm C).
3. **Finite-size for any jump claim.** If arm A is used to argue `[RENORM-Υ]` sits AT `2/π` (not merely
   `= [EFF-K_eff]`), use Weber–Minnhagen multi-size crossing (`EDGE_ADJUDICATION_SPLIT_2026-07-05.md:129–132`);
   a single-size `Υ` near `2/π` is a rounded shoulder, not the jump. **[H-STIFF] itself only needs `ρ ≈ 1`,
   which is size-robust — the jump-location claim is the separate, harder one.**
4. **Fresh-runs discipline:** the arm-A prediction is the HYPOTHESIS, not the confirmation; freeze the
   prereg + rig by git-commit before launch (the v2 gate).

**Why it is decisive and cheap:** the estimator is `O(N)` per sample; `L ≤ 32` suffices for `ρ` (not for
the jump); it needs no big job. It converts L1 from "unproven identification" to a measured ratio with a
pre-committed pass band — and arm B/guard-1 directly test the §2.3 band-selectivity escape that is the
only thing standing between "holds in the cold phase" and "holds across the A9′ cycle."

---

## 5. Status ledger

| item | object(s) | status |
|---|---|---|
| bare→renormalized gap on a thermal lattice | `[BARE-K] → [RENORM-Υ]` | STANDARD; `1.12 → 2/π`, split ~0.25 SW + ~0.23 vortex (§1.3) |
| why bare `β_c = 1.12 > 2/π` | `[BARE-K]` vs `[RENORM-Υ]` | STANDARD — bare must sit above so renormalized lands on the jump |
| spin-wave dressing at operating D | `x_sw` | DERIVED — CONSOLIDATE 0 · ANNEAL ~0.006 · NOISE ~0.19 (core worst-case π/8≈0.39) |
| NOISE keeps local bonds cold? | `⟨(Δθ)²_nn⟩` under NOISE | EMPIRICAL/DESIGN, **untested for the local stiffness** — the pivotal gap (§2.3) |
| vortex-pair screening at frozen PLM | `x_vortex` | DERIVED from IMPORTED integral — `~3×10⁻³`, negligible; single-vortex vacuum un-screened (§3) |
| cold-phase total `x` | `x` | CONJECTURAL, quantified — `≲0.01` (≈1%); `[H-STIFF]` plausibly holds (§4.2) |
| `[H-STIFF]` in general (hot / frozen-J) | `x = O(1)` | FAILS — v1 measured it (§4.3) |
| the L1 lemma | `[EFF-K_eff] = K_R(1+O(x))` | HYPOTHESIS — stated precisely (§4.1); check spec'd (§4.4) |
| `2/π` itself | `[RENORM-Υ]` jump | IMPORTED — Nelson–Kosterlitz universal jump; NOT derived; "2/π universal" does NOT bleed to "α universal" (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:62–64`) |

**One-line verdict.** `[H-STIFF]` (`[EFF-K_eff] = [RENORM-Υ]/D`) plausibly holds to `O(1%)` **when
marginality is evaluated in the cold (CONSOLIDATE/ANNEAL) phase of a genuinely frozen PLM** — there the
spin-wave dressing is `~0.006` and the isolated-vortex pair screening is `~0.003`. It **fails at O(1)** on
a thermal frozen-J lattice (v1's measured `1.12≠2/π`) and under a locally-thermalizing NOISE burst
(`x_sw~0.2–0.4`). The single unproven pivot is whether the band-selective A9′ NOISE keeps the LOCAL
nearest-neighbour bonds cold; that is one cheap, pre-registerable measurement (§4.4, arm B / guard 1).

---

*Sources (file:line, load-bearing): `papers/publication/coherence_lattice_alpha/paper.tex:735,741,751–765,773`
(vortex-marginality theorem, `F(R)=(πK_eff−2)ln R`, frozen-K evaluation, `[H-STIFF]` named hypothesis) ·
`foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:36–39,43–53,62–64` (L1 located; renormalized-vs-bare;
universality guard) · `foundation/docs/EDGE_ADJUDICATION_SPLIT_2026-07-05.md:22–23,112–117,119–132`
(NK jump = renormalized stiffness; same-value-wrong-object; the three guards) ·
`foundation/docs/EDGE_MEMORY_TEST_2026-07-05.md:66,137–142,214` (β=2/π is disordered bulk; onset≈1.12;
exponent ~1.4–2.2× spin-wave) · `foundation/docs/EDGE_MEMORY_PREREG_2026-07-04.md §1.2–1.3`
(θ̄ Goldstone diffusion; η=D/(2πK); β_c^lattice=1.12) · `foundation/docs/EDGE_LAW_PINNING_2026-07-04.md:34,69–75,222–227`
(β_edge=2/π; sector G2) · `papers/publication/coherence_lattice_alpha/VORTEX_VP_SCOPING.md:57,65`
(KT screening integral, NK jump reproduced, y₀=R₀⁶=7.77e-4, +0.004 VP) ·
`papers/publication/coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md:55,73` (Coulomb-gas
dielectric → K_R→2/π; L_eff) · `foundation/docs/LT03_DECALIBRATION_2026-06-24.md:81–82` (D_noise=1.5
decohere global Fiedler mode ∧ keep neighbor PLMs; D_anneal=0.05) · `foundation/docs/BAND_INTERSECTION_2026-07-04.md:81,85–87`
(K∈[1.62,3.0], K_init=2, per-phase β) · `foundation/docs/LT_1_20_REVIEW.md:20,22` (A9′ D=1.5/0/0.05,
T=300/600/300). IMPORTS carried: K_BKT=2/π (Nelson–Kosterlitz universal jump, `[RENORM-Υ]`); β=K/D as
effective coupling (LT-18); the KT screening integral (RIGOR route).*
