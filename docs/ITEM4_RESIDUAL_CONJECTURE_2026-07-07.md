# THE RESIDUAL CONJECTURE — item-4 stated as precise mathematics, and "physics lore" retired as a category (2026-07-07)

**STATUS: THEORY / CONJECTURE-POSING (paper-level; NO lake, NO Lean node touched, NO code run — this
note reads the committed record and the rigorous mathematical-physics literature and states the ONE
remaining physics import of the `2/π → α` chain as a precise, tiered, model-scoped conjecture. It PROVES
nothing kernel-side and RELABELS no canon: `2/π` stays IMPORTED.**

This note is the *consumer* endpoint of a three-track effort. It assumes:
- **R** (a rigor track) *pins what the mathematical-physics literature has proven* about BKT and carries
  each theorem's model scope. **No `R` doc is on disk as of this writing**, so §1 builds R's map here
  directly, from web-verified primary sources (every citation fetched and its scope checked — the program
  carries an INTEGRITY SCAR where an instance once fabricated citations; every reference below was
  verified against its abstract on 2026-07-07).
- **M** (the Lean track) *kernelizes what is tractable* — the single-vortex statics
  (`vortex_marginality`, `two_over_pi_balance`, `vortex_log_slope_pinned`), already committed.
- The **item-4 adjudication** (`MARGINALITY_TRANSITION_LOGIC_2026-07-07.md`): Link A (single-vortex
  statics) = OURS / KERNEL; Links B+C (ensemble unbinding + QLRO destruction) = CARRIED.
- The **08443f8 finding**: the attractor reframe is REFUTED — item-4 is IRREDUCIBLE; *every* route to
  `2/π` contains it.

**What this note DELIVERS.** After R pins and M kernelizes, item-4's remainder is stated in three forms —
(1) THE FIELD'S FORM (the sharpest open statement for the cosine-XY model), (2) OUR FORM (the statement
in the program's own objects, with the bare↔dressed care from the L1 arc), (3) THE MINIMAL BRIDGE (the
smallest additional statement that closes item-4 for OUR object IF the field proves its part). For each:
what its proof requires, why it is/isn't in reach, and its honest tier. **END STATE: the program's one
import = this document's precisely-named conjecture + R's pinned theorems.** "Physics lore" is retired as
a category (§6): what remains is a *named open problem of 2D statistical mechanics* plus a *carried
universality-class membership*, not vague lore.

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, blessed-three axioms) · **DERIVED** (composed from labelled in-tree
inputs) · **DERIVED-FORM** (functional form derived + size-scaling-confirmed; a coefficient stays
anchored) · **RIGOROUS-THEOREM** (a *proven* result of the mathematical-physics literature, its model
scope named) · **RIGOROUS-OPEN** (a statement not proven in the literature; its numerical status named) ·
**CARRIED / STANDARD** (a textbook 2D-XY / BKT step used as-is) · **NUMERIC** (spot-checked / numerically
confirmed) · **IMPORTED** (external result taken, not derived) · **CONJECTURE** (a named open link, here
stated precisely).

---

> ⚠ REFEREE NOTE (2026-07-08): the T6 factor-of-2 mass-duality form (2·m_XY=m_Height) is verified only as PLAUSIBLE from the Durand-Lammers abstract ("XY mass = right derivative of the dual free energy"); the exact factor rides the paper body, unfetched. Treat the qualitative duality as verified, the factor as unpinned.

## 0. HEADLINE — the residual, named

> **item-4 is ONE precisely-posed conjecture, not lore.** Every route to `K_c = 2/π` in the α chain
> passes through the single statement: *the coupling at which a single free vortex is marginal
> (`F = 0 ⟺ K = 2/π`, KERNEL in-program) is the coupling at which the interacting vortex ensemble
> unbinds and quasi-long-range order is destroyed, with the renormalized stiffness jumping the universal
> value `2/π` (η = 1/4).* This note gives that statement three exact forms and its honest tier in each.
>
> **The load-bearing fact from R's map (§1).** The *existence* of the BKT transition — that the 2D
> cosine-XY model has a low-temperature power-law (QLRO) phase and a high-temperature exponential phase,
> with `β_BKT ∈ (0,∞)` — is a **RIGOROUS THEOREM** (Fröhlich–Spencer 1981, for the plane rotator itself;
> re-proven for the XY model by van Engelenburg–Lis 2023 and Aizenman–Harel–Peled–Shapiro 2021 via
> height-function duality; the no-long-range-order upper bound is McBryan–Spencer 1977). What is **NOT**
> proven — for the cosine XY, for the Villain model, or for any lattice model — is the **exact universal
> jump VALUE `2/π`** (equivalently `η(β_c) = 1/4`). As of the 2026 state of the art (Durand–Lammers
> 2026) it remains **RIGOROUS-OPEN**, numerically confirmed since Weber–Minnhagen 1988.
>
> **So item-4 splits cleanly:** its *existence-of-transition* half is an IMPORTED RIGOROUS THEOREM (no
> longer lore); its *exact-jump-value* half is a NAMED OPEN CONJECTURE of mathematical physics. Neither
> is "physics lore." The α program imports exactly one open problem, precisely stated, plus one carried
> universality-class membership to reach our object.

**One line.** item-4 = (existence of the BKT phase: RIGOROUS-THEOREM, imported) + (the exact jump value
`2/π`: RIGOROUS-OPEN conjecture, imported) + (transfer of both to the CLR-dressed lattice: CARRIED
universality, modulo the KERNEL codim-2 reduction and the DERIVED-FORM [H-STIFF]).

---

## 1. THE MAP THIS NOTE CONSUMES — R's pinned theorems (web-verified, model scope carried)

R's job is to pin the rigorous literature and carry each theorem's MODEL SCOPE. Since no R doc is on
disk, this is R's map as built and verified here. **The paramount discipline (same-value/wrong-object
risk #9):** most rigorous BKT results are for the **Villain model / integer-valued height functions /
the Coulomb gas** — NOT the cosine-XY model, and NOT our CLR-dressed lattice. Every row carries its model
and its transfer status. A Villain-jump theorem cited as "the XY jump" would be the 9th same-object error.

| # | theorem | what it proves | MODEL SCOPE | tier | transfer to cosine XY |
|---|---|---|---|---|---|
| T1 | **McBryan–Spencer 1977** (*CMP* **53**, 299) | `⟨s₀·s_x⟩ ≤ C\|x\|^{−c/T}`: correlations decay *at least* algebraically at low T ⇒ **no** long-range order | `O(n)/SO(n)`, `n≥2`, incl. **plane rotator = cosine XY** | **RIGOROUS-THEOREM** | **native** (this IS the cosine model) — the *upper-bound* half of Link C |
| T2 | **Fröhlich–Spencer 1981** (*CMP* **81**, 527; *PRL* **46**, 1006) | polynomial (algebraic) decay for large β ⇒ a low-T QLRO phase exists ⇒ `β_BKT ∈ (0,∞)`: **the transition exists** | **rotator (cosine XY)**, Villain, SOS, `ℤ_n` (n large), Coulomb gas | **RIGOROUS-THEOREM** | **native for the rotator** — the *existence* content of Links B+C |
| T3 | **Lammers 2022** (height-fn delocalisation; dichotomy `arXiv:2211.14365`) | integer-valued height functions delocalise (variance → ∞) below a threshold; a localisation/delocalisation **dichotomy** | **integer-valued height functions**, general convex potentials | **RIGOROUS-THEOREM** | dual object; transfers **by proven duality** (T5) |
| T4 | **Aizenman–Harel–Peled–Shapiro 2021** (`arXiv:2110.09498`) | non-summable (power-law) correlation decay for **Villain** (via dual ℤ-restricted Gaussian depinning) **and XY** (via dual Bessel height fn); extends delocalisation to all doubly-periodic graphs incl. `ℤ²` | **Villain + XY**, via height-function duality | **RIGOROUS-THEOREM** | **XY covered** (via its Bessel dual) |
| T5 | **van Engelenburg–Lis 2023** (`arXiv:2303.08596`) | duality: height-fn delocalisation ⇒ **BKT phase for the XY model**; GFF variance bound; a percolation-based BKT proof for XY alternative to F–S | height fns ↔ **O(2) spin models incl. cosine XY** | **RIGOROUS-THEOREM** | **makes Villain/height → XY a PROVEN transfer**, not carried universality |
| T6 | **Durand–Lammers 2026** (`arXiv:2605.28473`) | mass duality `2·m_XY(β) = m_Height(β)` for all β; surface-tension differentiability near the corner; local behaviour *near* `β_c` | **cosine XY** ↔ dual height fn | **RIGOROUS-THEOREM** | native; state of the art — **does not address the jump value** |
| **T7** | **the exact universal jump `Υ(β_c⁻)/T_c = 2/π`** (η = 1/4) | the *value* of the renormalized-stiffness discontinuity at `β_c` | conjectured for **cosine XY, Villain, Coulomb gas alike** | **RIGOROUS-OPEN** (NUMERIC-confirmed: Weber–Minnhagen 1988, *PRB* **37**; and subsequent MC) | **open for every model** |
| — | KT 1973 (*JPC* **6**, 1181); Kosterlitz 1974 (*JPC* **7**, 1046); Nelson–Kosterlitz 1977 (*PRL* **39**, 1201) | the RG recursion `dy/dl=(2−πK)y`, `dK⁻¹/dl=4π³y²`; the jump `2/π` | 2D XY / Coulomb gas (heuristic RG) | **STANDARD / IMPORTED** | in-corpus (`references.bib`) |

**The one sentence R's map licenses.** *The existence of the two BKT phases in the cosine-XY model
(T1, T2, T4, T5) is a rigorous theorem; the exact universal jump value `2/π` (T7) is not proven for any
model and is the residual open problem.* Everything item-4 imports is one of these two, plus the
transfer to our object (§2C).

**Assumptions made about R (to be reconciled if an R doc lands).** (a) R pins T1–T6 as above with the
same model scopes; (b) R confirms T7 as RIGOROUS-OPEN as of 2026; (c) R does *not* find a rigorous
XY-jump-value theorem hiding in the recent height-function literature. If R's map differs, §2A's tier for
Conjecture F must be re-reconciled — but §2B/§2C (our-object transfer) are independent of that outcome.

---

## 2. THE THREE FORMS

### 2A. THE FIELD'S FORM — the sharpest open statement for the cosine-XY model

> **CONJECTURE F (the universal jump for the cosine XY).** For the 2D classical XY (plane-rotator /
> cosine) model on `ℤ²`, `H = −Σ_{⟨ij⟩} cos(θ_i − θ_j)`, there is `β_c ∈ (0,∞)` such that:
> - **(F0, PROVEN)** for `β > β_c` the two-point function decays algebraically (QLRO) and for `β < β_c`
>   exponentially — the transition exists (T2, T4, T5), with no LRO at any β (T1);
> - **(F1, OPEN)** the renormalized stiffness (helicity modulus) `Υ_R(β)` is **discontinuous** at `β_c`,
>   with the left limit taking the **universal value**
>   ```
>          β_c · Υ_R(β_c⁻) = 2/π           ⟺           η(β_c) = 1/(2π · β_c Υ_R) = 1/4 ,
>   ```
>   jumping to `0` for `β < β_c`.
>
> **F1 is the residual open problem.** F0 is a theorem; F1 — the *value* — is not established for the
> cosine XY (nor Villain, nor the Coulomb gas).

**What its proof would require.** A rigorous control of the *renormalized* stiffness through criticality:
either (i) a rigorous version of the Kosterlitz vortex-gas RG (the `4π³y²` dielectric back-reaction driving
`K_R → 2/π⁺` as `β ↓ β_c`), i.e. a proof that the Coulomb-gas dielectric constant hits the universal value
at the unbinding point; or (ii) a rigorous scaling-limit / CFT identification pinning `η(β_c) = 1/4`. The
existence machinery (height-function delocalisation + duality) controls *whether* correlations are
power-law, not *which power* at `β_c`.

**Why it is not in reach.** The exact jump has resisted 45+ years. The existence proofs (T2, T4, T5)
deliberately do not compute the exponent at `β_c`; the 2026 state of the art (T6) characterises the mass
and surface tension *near* `β_c` with quadratic error bounds but explicitly does **not** touch the jump
value. A rigorous `2/π` would be a landmark result, not a corollary of current methods.

**Honest tier: RIGOROUS-OPEN** (F1), riding **RIGOROUS-THEOREM** (F0). Numerically confirmed to high
precision (Weber–Minnhagen 1988 and successors). This is a *named open problem of mathematical physics*,
not lore.

---

### 2B. OUR FORM — the statement in the program's objects (with the bare↔dressed care)

> **CONJECTURE O (marginality = transition, for the CLR-dressed lattice).** Let the substrate be the
> CLR-frozen diamond lattice; in any plane transverse to a unit vortex line the cross-section is a 2D XY
> plane (codim-2, `CodimTwo.lean`, KERNEL). Let `K_R` be the **renormalized** (spin-wave- and
> pair-dressed) transverse stiffness of that plane's interacting vortex-core ensemble. Then the coupling
> at which that ensemble unbinds and `⟨e^{i(θ(r)−θ(0))}⟩` crosses from algebraic to exponential (the
> substrate's **QLRO-destruction point**) is **exactly** the single-vortex marginality boundary
> `F(R) = (πK_R − 2)·ln(R/a) = 0 ⟺ K_R = 2/π` of `vortex_marginality`.

**The bare↔dressed care (which stiffness crosses `2/π`) — load-bearing, from the L1 arc.** The crossing
is on the **renormalized** `K_R`, *not* the bare CLR-frozen local mean `K_eff`. This is not pedantry: on a
frozen-`J` (non-dynamical) lattice the bare critical coupling is `β_c ≈ 1.12 ≠ 2/π` (measured,
`EDGE_MEMORY_V2`); the value `2/π` is the *Nelson–Kosterlitz universal-jump* value of the *dressed*
stiffness (`ALPHA_2PI_ROLE_AUDIT_2026-07-05`). Conjecture O therefore has **two** open pieces of distinct
character:
- **the transition claim itself** — that the ensemble QLRO-destruction point of *this* lattice sits at the
  single-vortex marginal `K_R`: this is item-4 proper (Links B+C), **CARRIED / STANDARD**;
- **the identification `K_eff ≈ K_R` at the operating point** — that the substrate's frozen local coupling
  IS the renormalized stiffness the jump is about: this is the *separate* link **[H-STIFF] / L1**, now
  **DERIVED-FORM** (`Υ = K_eff(1 − x_sw − x_vortex − x_para)`, size-scaling confirmed `L∈{12..64}`,
  `L1_STIFFNESS_SCALING_PREREG_2026-07-07`), with only its coefficient `C_PARA ≈ 4.6553` a named frontier.

**What O owns already (KERNEL, from M).** The single-vortex statics: `F = (πK_R − 2)ln(R/a)`, three
regimes, and `F = 0 ⟺ K_R = 2/π` (`vortex_marginality`, `VortexMarginality.lean:69`); the confined branch
`F → +∞` (`:117`); the QLRO spin-wave amplitude `A = exp(−Var/2)` (`qlro_amplitude`, `:175`, Gaussian
identity only); the log-slope pinned exactly to `πK_cont` (`vortex_log_slope_pinned`, `:414`). What O does
**not** own is the ensemble-transition content — exactly the item-4 gap.

**What its proof would require.** O ⊃ F: Conjecture O contains Conjecture F (the field jump) *for our
lattice's universality class*, PLUS the model-transfer of §2C. It cannot be closed while F1 is open, and
even a proven F1 would not close O without the transfer.

**Honest tier.** Link A statics = **KERNEL**; the ensemble transition (Links B+C) = **CARRIED /
STANDARD**; the `K_eff ≈ K_R` identification = **DERIVED-FORM** (coefficient a frontier); the composite
identification "QLRO-destruction point = single-vortex marginal boundary for THIS substrate" =
**CONJECTURE O**, riding an OPEN field statement (F1) it cannot outrank.

---

### 2C. THE MINIMAL BRIDGE — the smallest statement that closes item-4 for OUR object, given the field

> **BRIDGE B (model-transfer: Villain → cosine XY → CLR-dressed lattice).** *Suppose the field proves
> Conjecture F1 — the universal jump `β_c Υ_R(β_c⁻) = 2/π` for the 2D cosine-XY model (or its rigorous
> height-function-dual equivalent).* Then item-4 closes for the CLR-dressed lattice **iff** the following
> transfer holds:
> 1. **[codim-2 reduction — KERNEL]** the transverse cross-section of a diamond-lattice unit vortex line
>    is a 2D XY plane (`CodimTwo.lean:39`, `finrank_ℝ ℂ = 2`; dimension-independent). *Owned.*
> 2. **[universality-class membership — CARRIED]** the CLR-dressed lattice's transverse vortex-core gas
>    lies in the **2D-XY BKT universality class**, i.e. it flows to the same fixed point as the cosine XY.
>    *Not proven:* no rigorous theorem transfers a jump value from the cosine XY to an arbitrary graph with
>    dressed (CLR-frozen) couplings; this is CARRIED universality.
> 3. **[bare↔dressed identification — DERIVED-FORM]** the CLR-frozen local coupling equals, at the
>    consolidate/`T→0` operating point, the renormalized stiffness the jump is about: `K_eff ≈ K_R`
>    ([H-STIFF] / L1). *Form derived, coefficient `C_PARA` a frontier.*

**The honest split of the transfer chain — where "carried" is actually "proven."** The two legs differ
sharply in status, and honesty requires stating which:
- **Villain → cosine XY is now RIGOROUS, not carried.** The classical worry ("rigorous BKT results are
  Villain-only; the cosine model is a universality *hope*") is **retired** for the *existence* content:
  van Engelenburg–Lis 2023 (T5) and Aizenman–Harel–Peled–Shapiro 2021 (T4) transfer height-function
  delocalisation to the cosine XY *by a proven duality*, and Durand–Lammers 2026 (T6) gives the exact
  mass duality `2m_XY = m_Height`. So Villain↔XY is a **RIGOROUS-THEOREM transfer** for existence — it does
  **not** cost the program a carried-universality assumption. (It does *not* transfer the jump value, which
  is open on both sides.)
- **cosine XY → CLR-dressed lattice is CARRIED.** No theorem covers this leg. It is discharged in-program
  by (1) the KERNEL codim-2 reduction and (3) the DERIVED-FORM [H-STIFF], modulo (2) the CARRIED claim
  that the dressed-coupling defect gas is in the 2D-XY class. This is the program's genuine carried
  assumption at the transfer — and it is the *standard* universality statement (a short-range 2D `U(1)`
  defect gas is in the BKT class), low-risk, but CARRIED, not proven.

**What Bridge B buys.** IF F1 is proven, item-4 for our object reduces to exactly two residual statements,
both already located and tiered: **(2) universality-class membership** (CARRIED, standard, low-risk) and
**(3) [H-STIFF]** (DERIVED-FORM, coefficient a frontier). Nothing else. The bridge names the *entire*
remaining debt as those two lines.

**Why the "iff" is honest and not sharper.** Necessity: if the CLR-dressed gas were *not* in the XY class,
the field jump would not apply to it, so (2) is required. Sufficiency: (1)+(2)+(3) supply the codim-2
reduction, the class membership that lets the field theorem apply, and the coupling identification — which
is exactly what "the substrate's transition is at `2/π`" needs. The bridge cannot be weakened below (2)+(3)
because (2) is what makes an XY theorem *about our object* and (3) is what makes `2/π` about *our coupling*.

**Honest tier of Bridge B: DERIVED (adjudication).** Its ingredients are KERNEL (1) + CARRIED (2) +
DERIVED-FORM (3); the bridge *statement* — "F1 + (1)+(2)+(3) ⟹ item-4 closed for our object" — is a clean
logical composition. It converts an open *physics-import* into an open *field problem (F1)* plus a
*standard universality carry (2)* plus a *named coefficient frontier (3)*.

---

## 3. THE MODEL-SCOPE DISCIPLINE (the paramount trap, stated as a checklist)

Every claim item-4 rests on, with its model and whether the transfer to our object is proven or carried:

| statement | native model | proven for cosine XY? | our-object transfer | net tier |
|---|---|---|---|---|
| no LRO (upper bound) | O(n), n≥2 | **yes** (T1, native) | codim-2 KERNEL + universality CARRIED | RIGOROUS + CARRIED transfer |
| BKT phase EXISTS (two phases) | rotator/Villain/height | **yes** (T2 native; T4/T5 via proven duality) | codim-2 KERNEL + universality CARRIED | RIGOROUS + CARRIED transfer |
| single free vortex marginal at `K_R=2/π` | 2D XY statics | — (this is OURS) | native in-program | **KERNEL** |
| ensemble unbinds AT the single-vortex marginal point | 2D XY (RG) | heuristic (KT/NK) | CARRIED (Link B) | CARRIED / STANDARD |
| exact jump VALUE `2/π` (η=1/4) | XY/Villain/Coulomb | **NO — OPEN (T7)** | would need F1 + Bridge B | **RIGOROUS-OPEN** |
| `K_eff` (frozen local) = `K_R` (renormalized) | CLR-dynamical lattice | — (program-specific) | [H-STIFF]/L1 | DERIVED-FORM (coeff frontier) |

**The trap, resolved.** The recent rigorous machinery (T3–T6) is *born* on height functions / Villain,
but (a) T1 and T2 are **native to the cosine rotator**, and (b) T4/T5/T6 make the Villain/height → cosine
XY transfer a **proven duality**, not a universality hope — for the *existence* content only. The **jump
value** (T7) is open on *every* model, so no Villain result is being smuggled in as an XY result: item-4's
open piece is open uniformly, and our-object closure additionally needs the CARRIED cosine-XY →
CLR-lattice universality leg (§2C). No same-value/wrong-object error is committed: we import an
existence theorem that *is* about the cosine XY, and we name the jump value as open for all models.

---

## 4. WHAT THIS BUYS α — the honest final sentence of the derivation's epistemic status

The α chain is `Diamond(z=4) → BKT(2/π) → R₀ → V=R₀⁴ → n=1/√e → … → 1/α = 137.036`. The `2/π` node is the
sole physics import (08443f8: irreducible — every route to `2/π` contains item-4). After this note, that
import is named to the last tier. The honest final sentence:

> **`1/α = 137.036` is derived from the CLR-frozen diamond-lattice skeleton GIVEN one imported statement
> of two-dimensional statistical mechanics: that the renormalized stiffness of the transverse vortex
> ensemble is discontinuous at the single-vortex marginal coupling with the universal value `2/π`
> (the Nelson–Kosterlitz jump). The EXISTENCE half of that statement — that the 2D cosine-XY model has a
> BKT transition between a power-law and an exponential phase — is a RIGOROUS THEOREM (Fröhlich–Spencer
> 1981; van Engelenburg–Lis 2023; Aizenman–Harel–Peled–Shapiro 2021; upper bound McBryan–Spencer 1977).
> The exact-VALUE half — the jump `= 2/π`, `η(β_c) = 1/4` — is, as of 2026, an OPEN PROBLEM of
> mathematical physics for the cosine XY (and for the Villain model and Coulomb gas), numerically
> confirmed to high precision (Weber–Minnhagen 1988) but not proven; and transferring even a future proof
> to the CLR-dressed lattice requires one CARRIED universality-class membership plus the DERIVED-FORM
> [H-STIFF] coupling identification. The α derivation is therefore EXACT MODULO BKT — precisely: modulo
> one named open conjecture (the universal jump value) plus one standard carried universality assumption —
> NOT modulo lore, and NOT modulo a value the program failed to derive.**

**What shrank.** Before: "`2/π` is imported from BKT theory" — a single external black box covering the
number, the form, and the transition. Now: the number and form are KERNEL/DERIVED; the import is a
**single, named, half-proven physics statement** whose open residual is a *specific* open problem of the
field (the jump value), not an in-program failure. The α claim's caveat (`paper.tex:49`) is now backed by
a precisely-tiered ledger, not a hand-wave.

---

## 5. WHY item-4 IS IRREDUCIBLE (consuming 08443f8 — not re-litigating it)

The 08443f8 finding settles that item-4 cannot be routed around: a genuinely *emergent* `2/π` would need a
`2/π`-free vortex-proliferation trigger whose rest coupling *is* `2/π` by `vortex_marginality` — but
identifying "proliferation onset = the operating point" **IS** item-4. So the attractor route secretly
contains item-4; the Edge-Law route *consumes* it (Route b, `MARGINALITY_TRANSITION_LOGIC §3`); and it is a
*distinct* theorem from L2/T-PD (Route c). Therefore the residual conjecture of this note is not one import
among several — it is **the** import, and stating it precisely (§2) discharges the program's entire
"physics import" category down to F1 + the carried universality leg.

This is CORRECT SCOPE, not a defeat: the α program always claimed "derive α *given* BKT." This note makes
"given BKT" mean exactly "given Conjecture F1 (RIGOROUS-OPEN) + Bridge B's carried universality (2) +
[H-STIFF] (DERIVED-FORM)" — and nothing looser.

---

## 6. END STATE — "physics lore" retired as a category

The program's imports were previously a vague bucket: "BKT physics," "the marginality argument," "standard
2D-XY." This note replaces that bucket with a *finite, tiered, model-scoped* list:

**Imported (the complete list for the `2/π → α` chain):**
1. **Conjecture F1** — the exact universal jump `2/π` for the cosine XY. **RIGOROUS-OPEN**, numerically
   confirmed. *A named open problem of the field.*
2. **T1, T2, T4, T5, T6** — existence of the BKT phase / no LRO for the cosine XY. **RIGOROUS-THEOREMS**,
   cited with DOIs/arXiv IDs and model scopes. *Imported proven results, not lore.*
3. **Bridge B (2)** — cosine-XY → CLR-lattice universality-class membership. **CARRIED**, standard,
   low-risk. *A named universality carry.*

**Derived / kernel in-program (no longer imported):** the value `2/π` (balance KERNEL, the `2` codim-2
KERNEL, the `π` DERIVED+NUMERIC), the `1/r` form and its continuum-limit log-slope (KERNEL), the codim-2
reduction (KERNEL), and [H-STIFF]'s form (DERIVED-FORM).

There is no residual labelled "physics lore." Every former lore item is now either a KERNEL/DERIVED
in-program result, a cited RIGOROUS-THEOREM with named scope, a named RIGOROUS-OPEN conjecture (F1), or a
named CARRIED universality assumption (Bridge B-2). **The category is retired.** The program's honest
one-line import is:

> *`2/π` is imported as: one open conjecture of 2D statistical mechanics (the universal jump value,
> numerically confirmed) + the rigorous existence theorems it accompanies + one standard universality
> carry to reach the CLR-dressed lattice.*

---

## 7. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| no LRO in cosine XY (upper bound) | **RIGOROUS-THEOREM** | McBryan–Spencer 1977, *CMP* **53**, 299 (T1) |
| cosine-XY BKT phase EXISTS (`β_BKT∈(0,∞)`) | **RIGOROUS-THEOREM** | Fröhlich–Spencer 1981 (T2); van Engelenburg–Lis 2023 (T5); Aizenman–Harel–Peled–Shapiro 2021 (T4) |
| single-vortex `F=(πK−2)ln`, `F=0 ⟺ K=2/π` | **KERNEL** | `vortex_marginality` (`VortexMarginality.lean:69`) |
| ensemble unbinds AT the single-vortex marginal point (Link B) | **CARRIED / STANDARD** | KT 1973; `RG_BRIDGE_IDENTITY:30-46` |
| unbinding ⟹ QLRO destroyed (Link C, transition half) | **CARRIED / STANDARD** | Nelson–Kosterlitz 1977; Coulomb-gas duality |
| **exact universal jump value `2/π` (η=1/4)** | **RIGOROUS-OPEN** (NUMERIC-confirmed) | **Conjecture F1**; Weber–Minnhagen 1988, *PRB* **37**; not addressed by Durand–Lammers 2026 (T6) |
| Villain/height → cosine-XY transfer (existence) | **RIGOROUS-THEOREM (proven duality)** | vEL 2023 (T5); AHPS 2021 (T4); Durand–Lammers 2026 (T6) |
| cosine-XY → CLR-lattice universality-class membership | **CARRIED** | **Bridge B-(2)**; standard 2D-`U(1)` defect gas |
| codim-2 transverse reduction | **KERNEL** | `CodimTwo.lean:39` |
| `K_eff` (frozen) = `K_R` (renormalized), [H-STIFF] | **DERIVED-FORM** (coeff `C_PARA` frontier) | `L1_STIFFNESS_SCALING_PREREG_2026-07-07`; `50ca299` |
| item-4 irreducible (every route contains it) | **DERIVED (adjudication)** | 08443f8; `MARGINALITY_TRANSITION_LOGIC §5` |
| canon status of `2/π` | **unchanged: IMPORTED** | `paper.tex:49`; `STATE.md` |

**One-line verdict.** item-4's remainder is **Conjecture F1** (the exact universal jump `2/π` for the
cosine XY — a RIGOROUS-OPEN problem of mathematical physics, existence proven, value numerically confirmed)
plus **Bridge B** (the model-transfer to the CLR-dressed lattice: KERNEL codim-2 + CARRIED universality +
DERIVED-FORM [H-STIFF]). The program imports exactly this, precisely named. "Physics lore" is retired.

---

*Sources (verified on disk / web 2026-07-07).*
*In-program (on disk):* `Foundation/Rung0_Substrate/VortexMarginality.lean:69` (`vortex_marginality`,
KERNEL), `:117` (confined branch), `:175` (`qlro_amplitude`), `:264` (`two_over_pi_balance`), `:414`
(`vortex_log_slope_pinned`) · `Foundation/Rung2_Matter_3D/CodimTwo.lean:39` (codim-2, KERNEL) ·
`papers/publication/coherence_lattice_alpha/paper.tex:49` (2/π IMPORTED caveat), `:741-775`
(vortex-marginality theorem + part-iii + [H-STIFF]), `:1224` (Thm-greens `Ĝ_diff=1/z`) · docs:
`MARGINALITY_TRANSITION_LOGIC_2026-07-07.md` (Link A ours / Links B+C carried), `TWO_OVER_PI_FINAL_STATUS_2026-07-07.md`
(per-piece ledger), `RG_BRIDGE_IDENTITY_2026-07-05.md:30-46,152-188,289-300` (KT recursion; DISANALOGY at
flow level; substrate rests-at-fixed-point), `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` (renormalized-`K_R` role;
bare `β_c≈1.12`), `L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` + `50ca299` (L1-SCALING-CONFIRMED,
DERIVED-FORM), `C_PARA_FROM_KT_SCREENING_2026-07-07.md` (coefficient frontier),
`EDGE_LAW_PINNING_2026-07-04.md:281-282` (the analogue→identity open task = item-4) · commit 08443f8
(attractor reframe REFUTED; item-4 IRREDUCIBLE).
*Literature (web-verified abstracts, 2026-07-07; model scope carried):* McBryan & Spencer, *Comm. Math.
Phys.* **53**, 299–302 (1977) — O(n), n≥2, power-law upper bound [T1]; Fröhlich & Spencer, *Comm. Math.
Phys.* **81**, 527–602 (1981) and *Phys. Rev. Lett.* **46**, 1006–1009 (1981) — KT transition existence for
rotator/Villain/SOS/ℤ_n/Coulomb gas [T2]; Lammers, "A dichotomy theory for the height functions of the BKT
transition", `arXiv:2211.14365` — height-function delocalisation dichotomy [T3]; Aizenman, Harel, Peled &
Shapiro, "Depinning in integer-restricted Gaussian fields and BKT phases of two-component spin models",
`arXiv:2110.09498` (2021) — power-law decay for Villain AND XY via height-function duality [T4]; van
Engelenburg & Lis, "On the duality between height functions and continuous spin models", `arXiv:2303.08596`
(2023) — delocalisation ⇒ BKT phase for XY, proven duality [T5]; Durand & Lammers, "The BKT transition and
surface tension differentiability", `arXiv:2605.28473` (2026) — mass duality `2m_XY=m_Height`, does NOT
address the jump value [T6]; Weber & Minnhagen, *Phys. Rev. B* **37** (1988) — numerical confirmation of the
universal jump [T7 NUMERIC]. STANDARD/in-corpus: Kosterlitz & Thouless, *J. Phys. C* **6**, 1181 (1973);
Kosterlitz, *J. Phys. C* **7**, 1046 (1974); Nelson & Kosterlitz, *Phys. Rev. Lett.* **39**, 1201 (1977).
IMPORTS carried: Conjecture F1 (RIGOROUS-OPEN jump value); the existence theorems T1–T6 (proven); Bridge
B-(2) universality-class membership (CARRIED). `2/π` stays IMPORTED. NO lake, NO Lean node touched, no code
run, no canon tier changed; no git commit (orchestrator commits).*
