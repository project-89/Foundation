# THE FINAL 2/π STATUS — the complete honest ledger after tracks C + K (2026-07-07)

**STATUS: THEORY / SYNTHESIS (no lake, no Lean node touched by this note; it reads and reconciles the
committed record). It assembles, piece by piece, the CURRENT tier of every link in the `K_c = 2/π`
chain after two closure tracks landed this cycle, states exactly what moved, and gives the calibrated
headline verdict — with the standing prohibition in force: while the marginality import (item-4)
stands, "2/π closed" is FORBIDDEN.**

This is a status ledger, not a new derivation. It certifies nothing kernel-side and relabels no canon:
**`2/π` stays IMPORTED** in the registry (`papers/publication/coherence_lattice_alpha/paper.tex:49`,
`STATE.md`). What it does is fix, honestly and per-claim, *where every piece now sits* and *what the
word "IMPORTED" means today vs what it meant before the decomposition*.

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, blessed-three axioms `[propext, Classical.choice, Quot.sound]`) ·
**DERIVED** (composed from labelled in-tree inputs) · **DERIVED-FORM** (the functional form is derived
+ size-scaling-confirmed; a coefficient stays anchored) · **NUMERIC** (spot-checked, script cited) ·
**STANDARD** (textbook 2D-XY / BKT, carried) · **CARRIED** (a standard step used as-is, in-tree anchor
named) · **EMPIRICAL-ANCHORED** (a coefficient fixed by one measurement) · **IMPORTED** (external
result taken, not derived) · **HYPOTHESIS / FRONTIER** (named open link).

---

## 0. THE HEADLINE VERDICT — calibrated, not rounded up

> **Is `2/π` now "DERIVED MODULO the one stated BKT import (marginality = transition) + the frontier
> dynamics (L2)"?**
>
> **Almost — but not exactly, and the honesty is in the "not exactly."** The *number* `2/π`, read as
> *the stiffness at which a single free vortex is marginal*, is now **DERIVED** — every coefficient of
> the free energy `F = (πK − 2)·ln(R/a)` is tied to an in-tree primitive and either KERNEL-certified or
> derived-and-numerically-confirmed (§2). What keeps `2/π` **IMPORTED** is a **single physics logic**,
> not a number: **item-4 — that this single-vortex marginal coupling IS the phase transition** (the
> Nelson–Kosterlitz universal jump; the ensemble vortex gas unbinds and quasi-long-range order dies at
> the same `K = 2/π`). Re-deriving that *is* re-deriving BKT.
>
> **The residual is NOT purely "the standing import + L2."** Beyond item-4 (the standing import) and L2
> (the dynamics frontier), two further items remain, and honesty requires naming them — but **neither
> is a value-gap and neither is the marginality import**:
> 1. **Two STANDARD-physics carries inside item-3** — the *exact analytic* `O((a/r)²)` discrete-Green
>    bulk bound, and the unit-vortex *topological selection*. Both are textbook lattice field theory /
>    topology, low-risk, and the *load-bearing* step they gate ("additive correction ⟹ log coefficient
>    exactly `πK_cont`") is now **KERNEL** (§1). They are CARRIED, not open value questions.
> 2. **The L1 coefficient `C_PARA ≈ 4.6553`** — an anchored bench amplitude in the bare↔renormalized
>    bridge. Its *form* is now DERIVED-FORM (confirmed); only its first-principles *value* is a **named
>    frontier** (the KT `4π³y²` screening). This is about *which object* `2/π` conditions, not the
>    value of `2/π`.
>
> **So the precise verdict:** `2/π`'s *value* is derived modulo **(i)** the one standing BKT import
> (item-4) plus **(ii)** two low-risk STANDARD carries inside item-3; the broader "α from `2/π`" claim
> additionally waits on **L1** (now DERIVED-FORM, coefficient a frontier) and **L2** (dynamics, a
> separate frontier). **z = 4 is OFF the critical path entirely** — `2/π` does not depend on it
> (the `2` is codim-2, dimension-independent; the 2026-07-07 correction). **No genuine value-gap
> survives outside item-4.** `2/π` stays IMPORTED — correctly — and **"closed" stays forbidden.**

**One line:** `2/π` went from *an imported number* to *an imported physics statement (marginality =
transition)* riding an otherwise-derived value chain. The import shrank; it did not vanish.

---

## 1. WHAT MOVED THIS CYCLE (tracks C + K)

**Track C = NULL.** No result to record. (A NULL is a result; nothing on the C track changed a tier.)

**Track K = ITEM-3 CONTINUUM-LIMIT RESIDUAL, RESOLVED ON ITS DECISIVE QUESTION.** The one carried
input of `2/π`'s FORM that K attacked is the *continuum limit* of the vortex energy `E = πK_cont·ln(R/a)`:
on the lattice the discrete-harmonic minimiser is `1/r + O((a/r)²)` (not exact `1/r`), and the
coarse-graining `−ΣK cos(Δθ) → (K_cont/2)∫|∇θ|²` dresses the stiffness by higher-`k` dispersion. The
sharp question: **does the lattice correction touch the LOG COEFFICIENT (a MULTIPLICATIVE `πK → πK(1+ε)`
that would renormalize the slope) or only the CORE CONSTANT (an ADDITIVE `C(R)` that drops from the
slope)?** The slope is exactly what feeds `πK` into `F = (πK − 2)ln(R/a)` and the KT fugacity scaling
dimension `(2 − πK)`.

**Answer: ADDITIVE, not multiplicative.** The leading `1/r` energy-density coefficient is
`winding² · π · K_cont`, and the winding is an integer *exact on the lattice*
(`vortex_azimuthal_gradient`, `VortexMarginality.lean:316`; `CodimTwo.lean:39`). Only a *marginal*
(`∝ 1/r`) density correction could renormalize the log coefficient, and the integer winding forbids it —
so every lattice correction is strictly subleading (`O((a/r)²)` bulk), integrable, hence a
bounded/convergent *additive* constant that drops from the slope. The log coefficient stays **exactly
`πK_cont`**.

What this delivered (all verified on disk this note):
- **Two new KERNEL nodes**, rung-0, `kind := .proven`, blessed-three basis, no sorry:
  - `vortex_log_slope_pinned` (`VortexMarginality.lean:414`) — if `E(R)=πK·log(R/a)+C(R)` with `|C|≤B`
    bounded, any windowed log-slope `[E R₂−E R₁]/log(R₂/R₁)` equals `πK` up to `≤ 2B/log(R₂/R₁)`: a
    bounded additive core is `1/log(window)`-suppressed and cannot renormalize the coefficient. **`K`
    free — no `2/π` assumed.** Node meta at `:536`.
  - `vortex_octave_slope_tail` (`:451`) — if `C` converges to `C_∞` with tail bounds `t₁, t₂`, the
    octave slope `[E(2R)−E R]/log2` equals `πK` up to `(t₁+t₂)/log2`: a decaying tail drives the octave
    slope to *exactly* `πK` at the tail rate. **`K` free.** Node meta at `:542`.
- **Decisive both-way NUMERIC** (`experiments/ep_kuramoto/continuum_limit_tail.py`, real diamond
  cross-section): receding-window log-slope `m → π` (square: `m − π` marches `+0.0137 → +0.0011`
  monotone, NOT to `π(1+ε)`); the multiplicative coefficient is **universal** across
  square/honeycomb/triangular (`3.14268 / 3.14827 / 3.14851`), the additive constant **lattice-dependent**
  (`4.07 / 4.12 / 4.23`); octave-excess tail `q ≈ 1 > 0` (counting-cutoff boundary layer); a synthetic
  `1.03·π` multiplicative control FAILS every additive signature (`m → 3.236 = 1.03π`, residual diverges
  at `+0.094`/octave, `q = 0`).
- **Doc:** `docs/CONTINUUM_LIMIT_RIGOR_2026-07-07.md`.
- **Build (track K's verified claim, reported not re-run here):** `lake build` green (8527 jobs);
  `gen_views` green — **101 nodes** (was 99 at `b193ca6`; +2 item-3 nodes), all `proven` ⊆ allowlist,
  no sorry, rung-clean.

**The honest split K observed (and this note preserves):** the KERNEL owns *"additive ⟹ coefficient
exact"*; the DERIVED+NUMERIC content owns *"the corrections ARE additive."* The residual *within*
item-3 — the exact analytic `O((a/r)²)` discrete-Green bulk bound, and the unit-vortex topological
selection — stays **CARRIED** (mathlib-out-of-scope; standard). **`2/π` did not close.** The marginality
import (item-4) was untouched.

---

## 2. THE PER-PIECE LEDGER — every link, its CURRENT tier, and what (if anything) moved

Read directly against `Foundation/Rung0_Substrate/VortexMarginality.lean`, `CodimTwo.lean`, and the
committed docs. **Bold = changed since the 2026-07-06 derivation note.**

### 2.1 THE VALUE — balance, the `2`, the `π`, the units (`2/π` as the marginal-stiffness number)

| piece | current tier | anchor | moved? |
|---|---|---|---|
| **balance** `F = 0 ⟺ K = 2/π` (uniqueness; three regimes) | **KERNEL** | `vortex_marginality` (`VortexMarginality.lean:69`); `two_over_pi_balance` (`:264`); confined branch `F→+∞` (`:117`) | no (already KERNEL) |
| the **`2`** = transverse dimension `d_⊥` = codim-2 of the U(1) winding | **KERNEL (value), dimension-INDEPENDENT** | `codim_two_kernel` (`CodimTwo.lean:39`, `finrank_ℝ ℂ = 2`); site-count exponent `→ 2` NUMERIC | corrected 2026-07-07: `2` is codim-2 (every `d`), **NOT** `d−1`/z=4 |
| the **`π`** = angular integral `½·∮dφ = ½·2π` | **DERIVED + NUMERIC** | `two_over_pi_energy_entropy.py` §2.3: reduced log-slope `→ π`, universal across 3 lattices to 0.08% | no |
| lattice→continuum stiffness `K_cont = K·za²/(4A_cell)`; the `z` | **DERIVED + NUMERIC** | = Thm-greens 2nd moment `Σ_δ δ⊗δ`; `Ĝ_diff → 1/z` (`paper.tex:1224`) | no |
| **units** `β = K/D`, `T → 1` (so `F=(πK−2)ln` is exact in program units) | **DERIVED (convention)** | LT-18 "noise IS inverse temperature" (`LT_1_20_REVIEW.md:7`) | no |
| **`K_c = 2/π` as the single-vortex MARGINAL stiffness** | **DERIVED** (modulo the two item-3 STANDARD carries below) | §0–§5 of the 2026-07-06 note, now with item-3 upgraded | value chain clean; import is item-4 |

**Net for the value:** every coefficient of the free energy is derived or KERNEL. The value `2/π`, as
*the coupling where one free vortex is marginal*, is **DERIVED**. It is **independent of z = 4** (the `2`
is codim-2, not `d−1`). The value is *not* the frontier.

### 2.2 ITEM-3 — the vortex `1/r` FORM and its continuum LIMIT

| piece | current tier | anchor | moved? |
|---|---|---|---|
| the `1/r` phase-profile **FORM** (`E = πK·log(R/a)` in the rot.-symmetric family) | **KERNEL** | `vortex_energy_coefficient` (`:218`), `vortex_energy_minimizing` (`:341`); the `1/r` is the energy-*minimiser* (graph-Laplacian PSD), not assumed | landed prior cycle (`VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md`) |
| **continuum-limit LOG-SLOPE is exactly `πK_cont` (additive, not multiplicative)** | **KERNEL (the logical step) + DERIVED-from-λ(k) + decisively NUMERIC (the premise)** | **`vortex_log_slope_pinned` (`:414`), `vortex_octave_slope_tail` (`:451`), NEW; `continuum_limit_tail.py`** | **★ MOVED THIS CYCLE (track K): asserted → derived-and-kernel-isolated** |
| leading `1/r` coefficient topologically PINNED (`winding² πK_cont`, winding exact on lattice) | **DERIVED (rides KERNEL)** | `vortex_azimuthal_gradient` (`:316`), `CodimTwo.lean:39` | clarified this cycle (the mechanism behind "additive") |
| **residual (a):** exact analytic `O((a/r)²)` discrete-Green **bulk bound** | **CARRIED (STANDARD, not kernelised)** | §2/§5 scope of `CONTINUUM_LIMIT_RIGOR`; 2D discrete-Green asymptotics are mathlib-out-of-scope | still carried (honestly) |
| **residual (b):** unit-vortex **topological selection** (the relevant excitation) | **CARRIED (topology)** | `paper.tex:451` (`π₁(S¹)=ℤ`); `CodimTwo.lean` | still carried |

**Net for item-3:** RESOLVED on its decisive question — the lattice correction is **additive**, the log
coefficient is **exactly `πK_cont`**, topologically protected. The two remaining carries are STANDARD
and low-risk; the load-bearing implication is KERNEL.

### 2.3 L1 — WHICH stiffness `2/π` conditions (bare ↔ renormalized `[H-STIFF]`)

| piece | current tier | anchor | moved? |
|---|---|---|---|
| `2/π` conditions the **RENORMALIZED** `K_R` (the NK universal-jump role, not a bare-lattice `β_c`) | **role-CORRECT** (`π`, `2` shown dressing-invariant) | `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`; bare edge `β_c ≈ 1.12 ≠ 2/π` measured (`EDGE_MEMORY_V2`) | no |
| **L1 FORM** — `Υ = K_eff·(1 − x_sw − x_vortex − x_para)`; the last anchored term `x_para(L) ~ ln(L)/L²` | **DERIVED-FORM** (size-scaling CONFIRMED `L∈{12..64}`) | **`L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` + verdict `L1-SCALING-CONFIRMED` (`50ca299`): `p_fit=−1.792`, `s_B=−0.073≥−0.20`, `B_spread=0.180≤0.60`; reduced-χ² 10.45 vs 1/L² 113.9 vs const 1272** | **MOVED (this cycle, K's sibling track): HYPOTHESIS/anchored → DERIVED-FORM** |
| the bare↔renormalized **gap** (`ρ_CONSOLIDATE → 1` in thermodynamic limit) | **DERIVED-FORM** (a vanishing finite-size dressing) | `50ca299` verdict | moved with the above |
| **L1 COEFFICIENT `C_PARA ≈ 4.6553`** (the amplitude of `x_para`) | **EMPIRICAL-ANCHORED → NAMED FRONTIER** | its first-principles link to the KT `4π³y²` screening: `C_PARA_FROM_KT_SCREENING_2026-07-07.md`; `CLR_SCHA_RENORMALIZATION_2026-07-05.md:314` | still anchored (a frontier, not a value-gap) |
| canon status of E1(L1) | **HYPOTHESIS** (unchanged canon-side) | `CANON_LOCK_2026-07-05.md:66` | no canon tier change |

**Net for L1:** the *form* of the bare↔dressed bridge is now derived and confirmed across a size ladder;
only the *coefficient* is anchored, and it is a named frontier — **about the object `2/π` conditions,
not about the value `2/π`.**

### 2.4 ITEM-4 — marginality = transition (the STANDING BKT import)

| piece | current tier | anchor | moved? |
|---|---|---|---|
| **Link A** — single-vortex `F=(πK−2)ln(R/a)`, three regimes, `F=0 ⟺ K=2/π` | **KERNEL** | `vortex_marginality` (`:69`) | no |
| **Link C (spin-wave half)** — QLRO amplitude `A = exp(−Var/2)` | **KERNEL (Gaussian identity only)** | `qlro_amplitude` (`:175`) | no |
| Link C — lattice log-divergence `→` algebraic decay | **DERIVED-paper (not kernel)** | `VortexMarginality.lean:36-37` | no |
| **Link B** — single-vortex marginality ⇒ ensemble vortex gas UNBINDS (KT vortex-gas RG closure) | **CARRIED / STANDARD / IMPORTED** | Kosterlitz–Thouless 1973 (*J. Phys. C* **6**, 1181); `RG_BRIDGE_IDENTITY_2026-07-05.md:30-46` | **NOT attempted (correctly)** |
| **Link C (transition half)** — unbinding ⇒ QLRO destroyed (Coulomb-gas ↔ XY duality) | **CARRIED / STANDARD / IMPORTED** | Nelson–Kosterlitz 1977 (*PRL* **39**, 1201) | **NOT attempted** |
| crux identity — single-vortex slope `(πK−2)` = −(ensemble fugacity eigenvalue `2−πK`), both 0 at `2/π` | **NUMERIC (confirms STANDARD; IDENTITY-BY-IMPORT, not independent)** | `MARGINALITY_TRANSITION_LOGIC_2026-07-07.md §4` | adjudicated this cycle |
| Edge Law pins the *operating point* to the boundary (NOT the transition) | **KERNEL (statics); CONSUMES the carry** | `edge_law_pinned` (`:146`); §3 of the item-4 note | adjudicated (Route b = non-starter) |

**Net for item-4:** the **standing BKT import** — the one piece of the chain that is a physics *logic*,
not a coefficient. Adjudicated this cycle (`MARGINALITY_TRANSITION_LOGIC_2026-07-07.md`): closing it =
re-deriving BKT (Route a); the Edge-Law "shortcut" *consumes* rather than discharges it (Route b); it is
a **distinct** theorem from L2 (Route c). **Twice-encoded, self-consistent, exact via Coulomb-gas
duality, low-risk, and squarely inside the α program's stated scope** ("derive α *given* the BKT value,
`2/π` IMPORTED"). Recommended resting state: **KEEP CARRIED** (optional one-line document-decline).

### 2.5 L2 — the DYNAMICS (does CLR/T-PD reach `2/π`?)

| piece | current tier | anchor | moved? |
|---|---|---|---|
| T-PD convergence — three-timescale loop dynamically converges to the KKT marginal boundary | **FRONTIER** (not this workflow) | `EDGE_LAW_PINNING_2026-07-04.md:266-289`; `RG_BRIDGE_IDENTITY_2026-07-05.md §4`; `STATE.md` P0 | no (out of scope) |

**Net for L2:** the dynamics frontier. Logically **orthogonal** to item-4: one could have T-PD proven and
still import that `2/π` is the transition; one could have item-4 proven and still not have the loop reach
it. Separate workflow.

---

## 3. WHAT "2/π IMPORTED" MEANS IN CANON — now vs before

This is the load-bearing shift, and it must be stated exactly.

**BEFORE the decomposition (the pre-2026-07 registry sense).** `paper.tex:49` calls `2/π` *"the imported
Kosterlitz vortex-marginality value."* "IMPORTED" meant: **the whole number `K_c = 2/π` is taken
wholesale from BKT theory** — its coefficients `π` and `2`, the free-energy form `F = (πK−2)ln(R/a)`,
the `1/r` profile, the continuum limit of the log-slope, *and* the identification that this coupling is
the transition. All of it was a single external black box.

**NOW (after tracks C + K and the surrounding decomposition).** The black box is opened. "IMPORTED" no
longer refers to the *number*:
- the balance `F=0 ⟺ K=2/π` is **KERNEL**;
- the `2` is **KERNEL** (codim-2, dimension-independent);
- the `π` is **DERIVED + NUMERIC** (angular integral, lattice-independent);
- the units are a **DERIVED convention** (`β=K/D`);
- the `1/r` FORM is **KERNEL**, and its continuum-limit log-slope is **KERNEL-isolated** as exactly
  `πK_cont` (additive, not multiplicative — this cycle);
- the WHICH-stiffness bridge (L1) is **DERIVED-FORM**.

What remains **IMPORTED** is a **single physics statement, not a coefficient**: **item-4 — that the
single-vortex marginal coupling IS the phase transition** (the Nelson–Kosterlitz universal jump; the
ensemble vortex gas unbinds and QLRO dies at the same `K = 2/π`; Links B + C of the KT argument). This
is a *logic* whose re-derivation is re-deriving BKT.

**So the meaning of "2/π IMPORTED" shrank from "we take the number `2/π`" to "we take the standard
statement that vortex marginality is the BKT transition."** Same three characters in the registry; a
far smaller, far more precisely-located debt behind them. That relocation — number → logic — is the
substantive result of the whole 2/π arc, and it is exactly why the canon tier does **not** change while
the honest verdict *does* move.

---

## 4. THE MINIMAL REMAINING WORK TO FULL CLOSURE

Ordered by what each buys, with the honest cost.

1. **item-4 (the only genuine value-adjacent import).** To upgrade Links B + C from CARRIED to DERIVED:
   re-derive the KT vortex-gas RG closure (dilute-gas fugacity flow + Coulomb-gas ↔ Villain-XY duality)
   from the substrate's own defect ensemble. **This is re-deriving BKT** — a standalone stat-mech
   deliverable, **not cheaper than the textbook derivation**, and per the RG-bridge finding the
   substrate does *not* run the KT flow (it *rests at* the fixed point by constrained ascent), so it
   cannot even be executed as "the substrate IS the KT flow." **Recommended: KEEP CARRIED** (or the
   one-line document-decline of the Edge-Law open task `EDGE_LAW_PINNING_2026-07-04.md:281-282`). This
   is the correct resting state; closing it buys the α program nothing it does not already carry.
2. **item-3 residual (low-risk, kernelisation only).** Kernelise (a) the exact analytic `O((a/r)²)`
   discrete-Green bulk bound and (b) the unit-vortex topological selection. Both are mathlib-heavy
   (regular-value theorem / discrete-Green asymptotics unformalised) — a Lean-infrastructure task, not a
   physics gap. The load-bearing implication is already KERNEL, so this is polish, not closure.
3. **L1 coefficient `C_PARA ≈ 4.6553`.** Derive it from the KT `4π³y²` screening (the
   `C_PARA_FROM_KT_SCREENING_2026-07-07.md` frontier). Closes the *last anchored coefficient* of the
   bare↔dressed bridge. About the object `2/π` conditions, not the value.
4. **L2 / T-PD.** Prove the three-timescale dynamics converges to the marginal boundary. Separate
   frontier / separate workflow; orthogonal to item-4.

**The minimal work to full closure of the VALUE is item-4 alone** (with item-3's two carries as
low-risk polish) — and item-4 = re-deriving BKT, correctly out of scope. There is **no cheap path to
"closed,"** and there is no honest one that does not re-derive BKT. **This is why "2/π closed" stays
forbidden.**

---

## 5. THE TIERED STATUS GRAPH (one screen)

```
  K_c = 2/π  = d_⊥ / (angular integral) = 2 / (½·2π)
   │
   ├── VALUE (the number, as single-vortex marginal stiffness) ............... DERIVED
   │     ├── balance  F=0 ⟺ K=2/π ............ vortex_marginality:69 ......... KERNEL
   │     ├── the 2 = codim-2 (dim-INDEPENDENT) . CodimTwo.lean:39 ............. KERNEL   (⊥ z=4)
   │     ├── the π = angular integral ......... 3 lattices → π (0.08%) ....... DERIVED+NUMERIC
   │     ├── K_cont carry, the z .............. = Thm greens Ĝ_diff→1/z ...... DERIVED+NUMERIC
   │     └── units β=K/D, T→1 ................. LT-18 ....................... DERIVED (convention)
   │
   ├── item-3  vortex FORM + continuum LIMIT
   │     ├── 1/r FORM (energy-minimiser) ...... vortex_energy_minimizing:341 . KERNEL
   │     ├── log-slope EXACTLY πK_cont ★ ...... vortex_log_slope_pinned:414 .. KERNEL (implication)
   │     │     (additive not multiplicative)    vortex_octave_slope_tail:451    + DERIVED+NUMERIC (premise)
   │     ├── analytic O((a/r)²) bulk bound .... discrete-Green asymptotics ... CARRIED (STANDARD)
   │     └── unit-vortex selection ............ π₁(S¹)=ℤ ................... CARRIED (topology)
   │
   ├── L1  WHICH stiffness (bare↔renormalized)
   │     ├── conditions renormalized K_R ...... role-audit ................. role-CORRECT
   │     ├── x_para ~ ln(L)/L² FORM ........... L1-SCALING-CONFIRMED (50ca299) DERIVED-FORM
   │     └── coefficient C_PARA≈4.6553 ........ KT 4π³y² screening ......... FRONTIER (anchored)
   │
   ├── item-4  MARGINALITY = TRANSITION  ★ THE STANDING IMPORT ★
   │     ├── Link A statics (F, regimes) ...... vortex_marginality:69 ....... KERNEL
   │     ├── Link B ensemble unbinds .......... Kosterlitz–Thouless 1973 .... CARRIED / IMPORTED
   │     └── Link C QLRO destroyed ............ Nelson–Kosterlitz 1977 ...... CARRIED / IMPORTED
   │            (re-deriving B+C = re-deriving BKT — out of scope, correctly carried)
   │
   └── L2  DYNAMICS reaches 2/π (T-PD) ........ EDGE_LAW / RG_BRIDGE ........ FRONTIER (separate)

   canon status of 2/π ........................ paper.tex:49, STATE.md ...... IMPORTED (unchanged)
```

`★` = moved this cycle (track K: item-3 log-slope) or its sibling (L1 form).

---

## 6. THE STANDING PROHIBITION (restated, so it cannot drift)

`2/π` is **IMPORTED** in canon and stays so. **"2/π closed" is FORBIDDEN** while the marginality import
(item-4) stands — and item-4 is the standing BKT import whose closure = re-deriving BKT, correctly out
of scope. What this cycle earned is honest and bounded: **the value chain is derived, the import is now
a located physics logic rather than a number, and the derivation surface genuinely shrank** — item-3's
continuum limit moved from asserted to KERNEL-isolated, and L1's form from anchored to DERIVED-FORM.
The number is understood; the one standing statement behind it is honestly carried, not claimed.

---

*Sources (file:line, verified on disk 2026-07-07):*
`Foundation/Rung0_Substrate/VortexMarginality.lean:54` (`vortexFreeEnergy` F-form), `:69`
(`vortex_marginality`, KERNEL), `:117` (`vortex_free_energy_binding`), `:146` (`edge_law_pinned`,
KERNEL), `:175` (`qlro_amplitude`), `:218` (`vortex_energy_coefficient`), `:264` (`two_over_pi_balance`),
`:316` (`vortex_azimuthal_gradient`), `:341` (`vortex_energy_minimizing`), `:414`
(`vortex_log_slope_pinned`, NEW, node meta `:536`), `:451` (`vortex_octave_slope_tail`, NEW, node meta
`:542`) · `Foundation/Rung0_Substrate/Kuramoto.lean:36` (`kuramotoEnergy`) ·
`Foundation/Rung2_Matter_3D/CodimTwo.lean:39` (`codim_two_kernel`, `finrank_ℝ ℂ = 2`, codim-2
independent of `d`) · `papers/publication/coherence_lattice_alpha/paper.tex:49` (2/π IMPORTED caveat),
`:451` (winding `π₁(S¹)=ℤ`), `:751-765` (vortex-marginality theorem, three regimes, part-iii), `:773`
([H-STIFF]), `:1224` (Thm greens `Ĝ_diff=1/z`) · docs: `TWO_OVER_PI_DERIVATION_2026-07-06.md` (+ its
2026-07-07 codim-2 correction §0), `CONTINUUM_LIMIT_RIGOR_2026-07-07.md` (item-3, this cycle),
`VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md` (1/r FORM KERNEL), `MARGINALITY_TRANSITION_LOGIC_2026-07-07.md`
(item-4 adjudication), `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` (+ `L1-SCALING-CONFIRMED`, commit
`50ca299`), `L1_LEMMA_2026-07-05.md` (the `Υ` decomposition), `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`
(marginality role, L1 located), `C_PARA_FROM_KT_SCREENING_2026-07-07.md` (the coefficient frontier),
`CLR_SCHA_RENORMALIZATION_2026-07-05.md:314` (KT `4π³y²` screening), `EDGE_LAW_PINNING_2026-07-04.md:281-282`
(the analogue→identity open task = item-4), `RG_BRIDGE_IDENTITY_2026-07-05.md:30-46` (KT recursion),
`CANON_LOCK_2026-07-05.md:66` (E1(L1) HYPOTHESIS), `STATE.md` (keystones; same-value-wrong-object
discipline) · NUMERIC: `experiments/ep_kuramoto/continuum_limit_tail.py`, `two_over_pi_energy_entropy.py`,
`l1_stiffness_scaling.py` · LITERATURE (web-verified, standard 2D-Coulomb-gas / BKT RG): Kosterlitz &
Thouless 1973, *J. Phys. C: Solid State Phys.* **6**, 1181; Kosterlitz 1974, *J. Phys. C* **7**, 1046
(the recursion `dy/dl=(2−πK)y`, `d(K⁻¹)/dl=4π³y²`, marginal at `πK=2`); Nelson & Kosterlitz 1977,
*PRL* **39**, 1201 (the universal jump). IMPORTS carried: the KT single-vortex marginality logic (item-4,
STANDARD); the exact analytic `O((a/r)²)` bulk bound; unit-vortex selection. `2/π` stays IMPORTED. This
note touched no Lean node and ran no lake; the 101-node / green-build state is track K's independently
verified claim (`CONTINUUM_LIMIT_RIGOR_2026-07-07.md`). No git commits.*
