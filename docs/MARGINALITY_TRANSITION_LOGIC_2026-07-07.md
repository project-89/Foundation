# THE MARGINALITY-EQUALS-TRANSITION LOGIC — is a free vortex's marginality (F=0 at K=2/π) the actual phase transition? (item-4 of the 2/π ledger; 2026-07-07)

**STATUS: THEORY / ADJUDICATION (paper-level; NO lake, NO Lean node touched — another agent holds the
lake; python spot-checks only, shown inline). This note works the FOURTH and last un-adjudicated entry
of the 2/π closure ledger (`docs/TWO_OVER_PI_DERIVATION_2026-07-06.md §8`): the KT *logic* that a free
vortex's marginality IS the phase transition / operating point. It is DISTINCT from item-3 (the energy
form `E=πK ln(R/a)`, adjudicated separately) and from L2 / T-PD (whether the DYNAMICS reaches 2/π). It
PROVES nothing kernel-side and RELABELS no canon: `2/π` stays IMPORTED. What it does is state the open
link precisely, tier it honestly, decide whether it is separately closable or is inherently the carried
BKT-RG framework, and give the cheapest path if one exists — or the plain statement that it remains
CARRIED and exactly why that is acceptable.**

**Tier legend (never rounded up; a NULL is a result):**
**PROVEN-KERNEL** (Lean-certified, no sorry, blessed-three axioms) · **DERIVED** (composed here from
labelled in-tree inputs) · **CARRIED** (a standard step used as-is, its in-tree reconstruction shown) ·
**STANDARD** (textbook 2D-XY / BKT) · **NUMERIC** (spot-checked here, script inline) ·
**EMPIRICAL-ANCHORED** (a measured/anchored coefficient) · **HYPOTHESIS** (named open link) ·
**IMPORTED** (external result taken, not derived).

**Anti-smuggling rule (house discipline).** No step may assume `2/π`, nor the continuum vortex-gas RG it
is meant to justify, in order to "derive" that same object. The claim under audit is precisely the RG/
vortex-gas closure; §3 is written against laundering it into the single-vortex statics we already own.

---

## 0. HEADLINE — the verdict, capped at the evidence

> **item-4 is GENUINELY CARRIED. It is the one piece of the 2/π chain that is a physics *logic*, not a
> coefficient — and re-deriving it in-program is, to leading order, re-deriving the Kosterlitz–Thouless
> transition itself.** The program owns the SINGLE-vortex statics at kernel tier (`vortex_marginality`:
> `F(R)=(πK−2)ln(R/a)`, three regimes, `F=0 ⟺ K=2/π`, PROVEN-KERNEL). It does **not** own — and this note
> does not close — the step **single-vortex marginality ⇒ ensemble QLRO transition**: that the many-body
> vortex *gas* unbinds, and quasi-long-range order dies, at the *same* `K=2/π` where one free vortex
> becomes marginal. That step is the KT vortex-gas renormalization-group closure (dilute-gas fugacity
> flow + Coulomb-gas↔XY duality). It is **CARRIED (STANDARD)**, and it is **twice-encoded** in the program
> (the three-regime analysis in `VortexMarginality.lean` / `paper.tex:751-765`, and the Edge-Law statics
> `edge_law_pinned` / `EDGE_LAW_PINNING_2026-07-04`) — but *both encodings USE the logic; neither PROVES
> the single→ensemble closure.* It is **not separately closable** short of the vortex-gas RG; it is
> **not** the same object as L2 (L2 = dynamics-reaches-the-boundary; item-4 = the-boundary-is-the-
> transition), though the two are adjacent. **Carrying it is acceptable — standard, twice-encoded, exact
> (Coulomb-gas duality), and low-risk** — because the α program's honest claim is "derive α *given* the
> BKT transition value," with `2/π` already flagged IMPORTED (`paper.tex:49`), not "re-derive BKT."**

**One crux fact makes the gap *thin but real* (§4, NUMERIC).** The single-vortex free-energy slope
`(πK−2)` is *exactly* the negative of the ensemble KT fugacity RG eigenvalue `(2−πK)`; both vanish at
`K=2/π`. So the single-vortex energy–entropy balance and the ensemble RG transition *share their critical
condition by construction* — which is precisely why one can be read off the other, and precisely why that
reading is an IDENTITY-BY-IMPORT (the same physics written twice), not an independent derivation of the
ensemble transition from substrate primitives.

---

## 1. STATE THE KT LOGIC PRECISELY (what "marginality = transition" means)

The Kosterlitz–Thouless argument for the 2D-XY / Coulomb-gas transition is a chain of three logical links
(`Kosterlitz–Thouless 1973`, `Nelson–Kosterlitz 1977`; STANDARD). Stated with the objects named:

**Link A — the single-vortex energy–entropy balance (the "one free vortex" heuristic).**
A single free vortex in a box of size `L` (core `a`) costs spin-wave energy
`E = πK·ln(L/a)` (the log-divergent stiffness cost of the `1/r` phase winding) and gains configurational
entropy `S = 2·ln(L/a)` (it can sit at any of `~(L/a)²` places). Its free energy at `T=1` (program units,
`β=K/D`, LT-18) is
```
        F = E − T·S = (πK − 2)·ln(L/a).
```
- `K > 2/π ⇒ F → +∞`: making a free vortex costs unbounded free energy ⇒ vortices are **bound in
  neutral pairs** (a free one is suppressed).
- `K < 2/π ⇒ F → −∞`: a free vortex *lowers* the free energy ⇒ the vacuum **spontaneously proliferates**
  free vortices.
- `K = 2/π ⇒ F = 0 ∀L`: **marginal** — neither confined nor proliferating.
This is *entropy beating energy* at `K=2/π`: the entropy coefficient `2` overtakes the energy coefficient
`πK` exactly there. **[STANDARD; its consequences are PROVEN-KERNEL in-program — §2.]**

**Link B — the single-vortex fugacity governs the ENSEMBLE (the RG / vortex-gas closure).**
Link A is a heuristic about *one* vortex; the transition is a property of the *interacting gas* of vortices
at finite density. The bridge is the KT renormalization-group flow for the stiffness `K` and the vortex
fugacity `y = e^{−βμ_core}` (`RG_BRIDGE_IDENTITY_2026-07-05.md:30-46`, STANDARD):
```
        dy/dl   = (2 − πK)·y ,        dK⁻¹/dl = 4π³ y² ,       l = ln(L/a).
```
The fugacity's relevance eigenvalue is **`(2 − πK)`** — *identical* to Link A's balance (up to sign, §4).
- `K > 2/π`: `y` is **irrelevant** → flows to `y=0` at a finite renormalized `K_R > 2/π`: bound-pair /
  **QLRO** phase.
- `K < 2/π`: `y` is **relevant** → grows, the pair-screening `4π³y²` term collapses `K_R → 0`: vortices
  **unbind**, disorder.
- `K = 2/π`: the separatrix endpoint. The *ensemble* transition sits **exactly at the single-vortex
  marginal coupling**. This coincidence is Link B's content: the single-vortex fugacity eigenvalue *is*
  the ensemble's relevant/irrelevant discriminator. **[STANDARD — the KT vortex-gas RG; NUMERIC §4.]**

**Link C — unbinding = destruction of quasi-long-range order (the transition observable).**
Below unbinding (`K > 2/π`), bound neutral pairs are dielectric: they only *screen* `K` to a finite `K_R`,
leaving the spin-wave correlation algebraic, `⟨e^{i(θ(r)−θ(0))}⟩ ∼ r^{−η}`, `η = 1/(2πK_R)` — QLRO. At
unbinding, free vortices proliferate, correlations turn exponential, and QLRO is lost. At the transition
`K_R → 2/π⁺` so `η → 1/(2π·2/π) = 1/4` — the **universal jump** (Nelson–Kosterlitz). The transition IS
"the coupling at which QLRO dies," and Links A+B locate it at `2/π`. **[STANDARD; the QLRO amplitude half
is in-program at kernel tier, the log-divergence at DERIVED-paper — §2.]**

**The compressed statement of "marginality = transition":**
> *the coupling at which a single free vortex is marginal (Link A, `K=2/π`) is the coupling at which the
> interacting vortex gas unbinds (Link B) and quasi-long-range order is destroyed (Link C) — hence the
> thermodynamic BKT transition.* Link A is statics of ONE defect; **the transition claim is Links B+C**,
> and those are the RG / vortex-gas / duality content.

---

## 2. WHAT THE PROGRAM ALREADY HAS (node by node, tiered)

Read exactly against `Foundation/Rung0_Substrate/VortexMarginality.lean` and the Edge-Law arc.

| in-program object | file:line | what it establishes | tier | which KT link |
|---|---|---|---|---|
| `vortexFreeEnergy K R a = (πK−2)·log(R/a)` | `VortexMarginality.lean:54` | the F-FORM (as a definition) | (form CARRIED, coeffs DERIVED — item-3) | A (form) |
| `vortex_marginality` | `:69` | the three regimes + **uniqueness `F=0 ⟺ K=2/π`** for a SINGLE pair | **PROVEN-KERNEL** | A (consequences) |
| `vortex_free_energy_binding` | `:117` | confined branch `K>2/π`: `F` StrictMono↑ in `R` (`F→+∞`, one free vortex costs unbounded F) | **PROVEN-KERNEL** | A (confined side) |
| `qlro_amplitude` | `:175` | `A=⟨e^{iθ}⟩=exp(−Var/2)` — the Gaussian/Debye–Waller amplitude identity | **PROVEN-KERNEL (Gaussian identity ONLY)** | C (spin-wave half) |
| the log-divergence `Var(θ)∼(T/2πK)ln(L/a)` → algebraic decay | `:36-37` (docstring) | turns the amplitude into QLRO power-law | **DERIVED-paper, NOT kernel** | C (spin-wave half) |
| `edge_law_pinned` | `:146` | a nonvanishing-gradient KKT point is boundary-pinned, `μ>0` | **PROVEN-KERNEL** | (statics of the *operating point*, not the transition — §3) |
| `two_over_pi_balance` | `:264` | `F = E − S` assembled; `F=0 ⟺ K=2/π` | **PROVEN-KERNEL (uses CARRIED profile+count)** | A (form + balance) |
| the α theorem `thm:vortex-marginality` | `paper.tex:741,751-765` | the three-regime analysis + part-(iii) constrained equilibrium AT `2/π` | prose DERIVATION; **CARRIES** Links B+C by citation `\cite{Kosterlitz1974,NelsonKosterlitz1977}` (`paper.tex:751`) | A + (B,C carried) |

**What this inventory says plainly.**
- The program **owns Link A's statics at kernel tier** — the single-vortex free energy, its three regimes,
  and the *uniqueness* of `2/π` as the single-vortex marginal coupling. This is `vortex_marginality`.
- The program **owns half of Link C at kernel tier** — the spin-wave QLRO *amplitude* identity
  (`qlro_amplitude`), with the log-divergence step honestly DERIVED-paper.
- The program **does NOT own Links B and C's transition content**: nothing in the kernel (nor in the α
  paper other than a citation) establishes that the single-vortex marginal point is where the *ensemble
  vortex gas* unbinds and QLRO is *destroyed*. `vortex_marginality`'s own docstring is explicit that it
  "formalizes the MARGINALITY CONDITION … NOT" the ensemble transition, and `qlro_amplitude`'s is explicit
  that the lattice log-divergence "stays DERIVED-paper, NOT kernel."

**The `2` is codim-2 (dimension-independent), so the marginal *transverse* physics is present at every d.**
Per the 2026-07-07 correction (`TWO_OVER_PI_DERIVATION_2026-07-06.md:47-63`, `DIMENSIONAL_LADDER_2026-07-07.md:101-131`)
the entropy coefficient `2` is the U(1)-winding codimension (`CodimTwo.lean`, PROVEN-KERNEL), *not* a d=3
reading — so Link A's `2/π` is dimension-independent. This *strengthens* the single-vortex statics (§2 row
`vortex_marginality`) but does **not** supply Links B+C: codim-2 tells you the defect's cross-section is a
2D BKT plane; it does not, by itself, prove that plane's *gas* transitions at `2/π`.

---

## 3. THE PRECISE OPEN STATEMENT — the single→ensemble gap, located exactly

> **OPEN (item-4).** The program has, PROVEN-KERNEL: for a single isolated vortex–antivortex pair,
> `F(R)=(πK−2)ln(R/a)` is sign-definite by `K` vs `2/π`, with `F=0 ⟺ K=2/π` (`vortex_marginality`). It
> does **not** have, at any in-program tier stronger than CARRIED/STANDARD: that this single-vortex
> marginal coupling `K=2/π` is the coupling at which the **interacting vortex ensemble** loses
> quasi-long-range order — the thermodynamic BKT transition. The missing content is the KT closure
> **[Link B]** `single-free-vortex-marginal-at-2/π ⇒ vortex-gas-unbinds-at-2/π` (the dilute-gas fugacity
> RG: the single-vortex fugacity eigenvalue governs the ensemble) and **[Link C]** `unbinding ⇒
> QLRO-destroyed` (Coulomb-gas ↔ XY duality: bound pairs ⟺ algebraic order). Both are STANDARD BKT;
> neither is derived from the substrate's own primitives in-program.

**Why `edge_law_pinned` does NOT close it (the sharpest anti-smuggling point).** It is tempting to say
"the Edge Law proves the operating point sits at `2/π`, so marginality = the operating point = the
transition." This conflates two different claims:
- `edge_law_pinned` (`VortexMarginality.lean:146`, PROVEN-KERNEL) proves: *given* the loop optimizes the
  constrained objective, its rest point is on the boundary `g=0` with `μ>0`. Composed with `band_edge_is_KBKT`,
  that boundary is `β=2/π`. This is a statement about **where the CLR operating point rests** (statics of
  the *homeostat*), and it *consumes* the identification "`g=0` is the BKT line" — i.e. it *uses* the
  marginality condition as the definition of its wall. It does **not** independently establish that the
  wall is the ensemble QLRO transition.
- item-4 asks: *is the marginal coupling the ensemble transition?* — a statement about the **many-vortex
  thermodynamics**, upstream of and orthogonal to where the homeostat rests.

So the Edge Law is a *second encoding of Link A's role* (marginality as a constraint boundary the dynamics
presses against), not a proof of Links B+C. The α paper's own part-(iii) (`paper.tex:751-765`) is the
same: it derives that CLR ascent + topological ceiling pin `K_eff` to the marginal boundary, then reads
`K_eff=2/π` — again *using* "marginal ⟺ transition," which it carries by citing Kosterlitz/Nelson–Kosterlitz
at `paper.tex:751`. **Both in-program encodings of the marginality argument are downstream consumers of
Links B+C, never their source.** This is exactly why the Edge-Law doc itself lists the open task
(`EDGE_LAW_PINNING_2026-07-04.md:281-282`): *"Derive (or explicitly decline to derive) that the graph-local
per-bond marginality is the 2D-XY BKT transition, upgrading 'analogue' to 'identity'."* That line **is**
item-4, already named as open in the statics doc.

---

## 4. THE CRUX IDENTITY — thin gap, but IMPORTED-not-independent (NUMERIC)

The gap is *thin* in the precise sense that the single-vortex balance and the ensemble RG transition share
their critical condition *by construction of the same F-form*. Spot-check (inline, numpy):

```
K=0.550000  F_slope(1-vortex)=πK−2=-2.721e-01   λ_y(ensemble RG)=2−πK=+2.721e-01   sum=0.0e+00
K=0.636620  F_slope(1-vortex)=πK−2=+0.000e+00   λ_y(ensemble RG)=2−πK=+0.000e+00   sum=0.0e+00
K=0.700000  F_slope(1-vortex)=πK−2=+1.991e-01   λ_y(ensemble RG)=2−πK=-1.991e-01   sum=0.0e+00
                                                       marginal K = 2/π = 0.6366197723675814
```
`F_slope(single vortex) = −λ_y(ensemble RG fugacity eigenvalue)` at every `K`, both vanishing at `2/π`.
And the ensemble flow (KT recursion, realistic tiny bare fugacity `y₀=10⁻⁴`; inline integration):
```
K₀=0.6400 (+0.0034 above 2/π) → K_R=0.63998   y→0   BOUND / QLRO  (dielectric, K_R stays > 2/π)
K₀=0.6366 (   ≈ 2/π         ) → K_R=0.63650   separatrix
K₀=0.6300 (−0.0066 below 2/π) → K_R=0.0075    y grows   UNBOUND → disordered (QLRO destroyed)
K₀=0.6200 (−0.0166 below 2/π) → K_R=0.0076    y grows   UNBOUND → disordered
```
The ensemble bound↔unbound separatrix sits at `K=2/π` — the single-vortex marginal point. **[NUMERIC,
confirms STANDARD.]** And Link C's exponent at the transition: `η = 1/(2π·K_R) → 1/(2π·2/π) = 1/4`
(trivial, the universal jump). **[STANDARD; NUMERIC-trivial.]**

**But this "thinness" is exactly the trap.** The eigenvalue coincidence is *not* independent evidence that
the ensemble transitions at `2/π`: the program's `F(R)=(πK−2)ln(R/a)` **is** the Kosterlitz vortex free
energy (kernel-stated as such, `VortexMarginality.lean:51-54`, cited to Kosterlitz at `paper.tex:751`), and
the KT recursion's `(2−πK)` eigenvalue is derived in the source from that *same* free energy. So "the
single-vortex slope equals the ensemble eigenvalue" is **the same physics written twice**, i.e. an
IDENTITY-BY-IMPORT (`RG_BRIDGE_IDENTITY_2026-07-05.md:136-143`, §3.5), not a substrate-primitive derivation
of the ensemble transition. The coincidence *demonstrates internal consistency* of the carry; it does not
*discharge* it. Counting it as a closure would be the import-laundering the anti-smuggling rule forbids.

---

## 5. IS CLOSING IT = RE-DERIVING BKT? (adjudication of the three candidate routes)

**Route (a) — the honest closure: the vortex-gas RG from the substrate's own Coulomb gas.** To upgrade
Links B+C from CARRIED to DERIVED one must show that the substrate's interacting defect ensemble
(the CLR/A9′ Coulomb gas of vortex cores) flows under coarse-graining to the KT recursion with the
`4π³y²` pair-screening term as the O(1) transition driver, and that its low-`l` phase has algebraic
correlations. **This is, to leading order, re-deriving the Kosterlitz–Thouless transition** — the full
statistical-mechanics BKT derivation (Villain/Coulomb-gas duality + the RG closure), specialized to the
substrate. It is a *large* task and it is NOT cheaper than the textbook derivation; the substrate's own
Coulomb-gas parameters (`y₀=R₀(2/π)⁶`, forced-constant fugacity; `4π³y²` back-reaction O(10⁻³) at the
operating point) are already worked in `RG_BRIDGE_IDENTITY_2026-07-05.md §2.3,3` and there the honest
finding is a **DISANALOGY at the flow level** — the substrate does *not* run the KT recursion; it *rests at*
the KT fixed point by a different (constrained-ascent) mechanism. So Route (a) cannot even be executed as
"the substrate IS the KT flow"; the most it could yield is a from-scratch BKT derivation *alongside* the
substrate, which is re-deriving BKT and buys the α program nothing it does not already carry.

**Route (b) — the "already implies it" shortcut: Edge-Law statics + the carried vortex-gas free energy.**
Adjudicated **NO** in §3. The Edge Law + the F-form give: *the CLR operating point is pinned to the
single-vortex marginal boundary.* They do not give the ensemble QLRO-destruction identification — they
*consume* it. Composing them cannot produce Links B+C because neither input contains them: `edge_law_pinned`
is pure constrained-optimization (KKT), and `vortex_marginality` is pure single-pair real-analysis. There
is no ensemble/RG content anywhere in the composition to yield an ensemble/RG conclusion. **Route (b) is a
non-starter; it re-expresses the carry, it does not discharge it.**

**Route (c) — is item-4 just L2 / T-PD in equilibrium clothing?** **NO — DISTINCT, though adjacent.**
- L2 / T-PD (`RG_BRIDGE_IDENTITY_2026-07-05.md §4`, `EDGE_LAW_PINNING_2026-07-04.md:266-289`) proves the
  *antecedent* of the Edge Law: that the three-timescale loop *dynamically converges* to the KKT boundary.
  It is about **whether the dynamics reaches** the marginal coupling.
- item-4 is about **whether the marginal coupling is the ensemble transition** — a thermodynamic (static,
  many-body) statement that holds or fails *independently* of any dynamics. One could have a proven T-PD
  (dynamics lands on `2/π`) and *still* not have shown `2/π` is the QLRO transition (that is imported); and
  one could have a proven ensemble transition at `2/π` (Links B+C) and *still* not have shown the loop
  reaches it (that is T-PD). The two are logically orthogonal. **They are NOT the same object.** (They do
  share the downstream import L1/[H-STIFF] — that the frozen-local `K_eff` equals the *renormalized* `K_R`
  the transition is about — but L1 is a third, separate link, `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:43-53`.)

**Net.** The only route that would upgrade item-4 is (a) = re-deriving BKT. (b) is impossible-in-principle
from the inputs; (c) is a different theorem. **Item-4 is therefore not separately closable short of the
vortex-gas RG framework it carries.**

---

## 6. THE CHEAPEST PATH — and why CARRIED is the right resting state

**There is no cheap in-program derivation.** The honest options, ordered by cost:

1. **KEEP CARRIED (recommended).** Leave Links B+C as STANDARD/IMPORTED, with the single-vortex statics
   (`vortex_marginality`) and the QLRO amplitude (`qlro_amplitude`) at kernel tier as the in-program
   *reconstruction* of the carry's *consequences*, and the honest label already in place (`paper.tex:49`
   "the imported Kosterlitz vortex-marginality value"; `TWO_OVER_PI_DERIVATION_2026-07-06.md:305-307`
   item-4 = CARRIED, twice-encoded). Cost: zero. Risk: negligible (§6.1). **This is the correct resting
   state.**
2. **DOCUMENT-DECLINE (a one-line canon upgrade, optional).** Discharge the Edge-Law open task
   `EDGE_LAW_PINNING_2026-07-04.md:281-282` by *explicitly declining* to derive the graph-local↔2D-XY-BKT
   identity, citing this note — i.e. formally record that the "analogue → identity" upgrade is CARRIED and
   why. Cost: a citation. This does not change any tier; it closes an open *task* by adjudicating it
   "carried, by design," which is what §5 establishes.
3. **RE-DERIVE BKT (not recommended, out of scope).** Route (a). A standalone statistical-mechanics
   deliverable of no benefit to the α claim, and — per the RG-bridge finding — not even expressible as
   "the substrate is the KT flow." Only worth it as independent physics, never as a 2/π-closure step.

### 6.1 Why carrying item-4 is acceptable — the four reasons, stated plainly

- **STANDARD.** The KT vortex-gas transition is textbook (Kosterlitz–Thouless, *J. Phys. C* **6**, 1181,
  1973; Nelson–Kosterlitz, *PRL* **39**, 1201, 1977), cited in-corpus (`references.bib`, `paper.tex:751`).
- **TWICE-ENCODED, self-consistently.** The program reconstructs the carry's consequences at two
  independent kernel sites — the three-regime uniqueness (`vortex_marginality`) and the constrained-ascent
  pinning (`edge_law_pinned`) — and the crux eigenvalue identity (§4) confirms they are mutually
  consistent. A carry that reproduces its own consequences at two proof sites is low-risk to *use*.
- **EXACT / LOW-RISK.** The location of the BKT transition at the vortex-unbinding point is not a
  fitted or contested result: it is exact via Coulomb-gas ↔ Villain-XY duality and confirmed by decades of
  numerics (universal jump `η=1/4`, §4). The probability that "marginality ≠ transition" for a 2D U(1)
  defect gas is, physically, nil.
- **CORRECTLY SCOPED.** The α program's claim is "derive `1/α` *given* the BKT transition value `2/π`,"
  with `2/π` flagged IMPORTED throughout. It does **not** claim to re-derive BKT, so carrying the
  marginality-equals-transition logic is *inside its stated scope*, not a hidden debt. The genuinely open,
  program-specific links are elsewhere: **L1/[H-STIFF]** (which *stiffness* — bare vs renormalized — `2/π`
  conditions) and **L2/T-PD** (whether the *dynamics* reaches it). item-4 is the shared textbook backdrop
  both of those are stated against.

---

## 7. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| single-vortex `F=(πK−2)ln(R/a)`, three regimes, `F=0 ⟺ K=2/π` (Link A consequences) | **PROVEN-KERNEL** | `VortexMarginality.lean:69` |
| confined branch `F→+∞` (one free vortex costs unbounded F) | **PROVEN-KERNEL** | `VortexMarginality.lean:117` |
| QLRO spin-wave amplitude `A=exp(−Var/2)` (Link C, half) | **PROVEN-KERNEL (Gaussian identity only)** | `VortexMarginality.lean:175` |
| lattice log-divergence → algebraic QLRO decay (Link C, half) | **DERIVED-paper, NOT kernel** | `VortexMarginality.lean:36-37` |
| entropy coefficient `2` = codim-2, dimension-independent | **PROVEN-KERNEL (value)** | `CodimTwo.lean`; `TWO_OVER_PI…:47-63` |
| single-vortex slope = −(ensemble fugacity RG eigenvalue), both 0 at `2/π` | **NUMERIC (confirms STANDARD)** | §4, inline |
| ensemble bound↔unbound separatrix at `K=2/π` | **NUMERIC (confirms STANDARD)** | §4, inline KT flow |
| **Link B (single→ensemble RG closure)** | **CARRIED / STANDARD / IMPORTED** | Kosterlitz–Thouless 1973; `RG_BRIDGE…:30-46` |
| **Link C (unbinding ⇒ QLRO destroyed)** | **CARRIED / STANDARD / IMPORTED** | Nelson–Kosterlitz 1977; Coulomb-gas duality |
| Edge-Law pinning proves the *operating point* is at the boundary (NOT the transition) | **PROVEN-KERNEL (statics), consumes the carry** | `VortexMarginality.lean:146`; §3 |
| item-4 = re-deriving BKT to close (Route a); (b) impossible from inputs; (c) ≠ L2 | **DERIVED (adjudication)** | §5 |
| the "analogue→identity" upgrade | **CARRIED-by-design (decline, optional)** | `EDGE_LAW_PINNING…:281-282`; §6 |
| canon status of `2/π` | **unchanged: IMPORTED** | `paper.tex:49`; STATE.md |

**One-line verdict.** *Marginality-equals-transition* is the KT vortex-gas logic — Link A (single-vortex
statics) is ours at kernel tier, but the transition content (Links B+C: ensemble unbinding + QLRO
destruction) is CARRIED, STANDARD, and twice-encoded-but-never-proven in-program. Closing it = re-deriving
BKT (Route a); the Edge-Law "shortcut" (Route b) consumes rather than discharges it; and it is a *distinct*
theorem from L2/T-PD (Route c). It is the one genuinely-carried piece of the 2/π chain, and carrying it is
acceptable and correct — standard, exact via Coulomb-gas duality, twice-encoded self-consistently, low-risk,
and squarely inside the α program's stated scope (derive α *given* BKT, `2/π` IMPORTED).

---

*Sources (file:line, load-bearing, verified on disk 2026-07-07):
`Foundation/Rung0_Substrate/VortexMarginality.lean:51-54` (F-form def), `:69` (`vortex_marginality`,
three regimes + uniqueness, PROVEN-KERNEL), `:117` (`vortex_free_energy_binding`, confined branch),
`:146` (`edge_law_pinned`, PROVEN-KERNEL), `:175` (`qlro_amplitude`, Gaussian identity), `:36-37`
(log-divergence DERIVED-paper), `:264` (`two_over_pi_balance`) ·
`papers/publication/coherence_lattice_alpha/paper.tex:49` (2/π IMPORTED caveat), `:741,751-765` (vortex
marginality theorem + three regimes + part-iii constrained equilibrium), `:757`
(`\cite{Kosterlitz1974,NelsonKosterlitz1977}` — where Links B+C are carried), `:773` ([H-STIFF]) ·
`foundation/docs/TWO_OVER_PI_DERIVATION_2026-07-06.md:47-63` (codim-2 dimension-independent correction),
`:296,305-307` (item-4 = KT logic CARRIED, twice-encoded) ·
`foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md:30-46` (KT recursion), `:136-143,178-188` (identity-by-
import; DISANALOGY at flow level), `§2.3,3` (substrate Coulomb-gas parameters) ·
`foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:16-34` (marginality role), `:43-53` (L1 located),
`:62-64` (universality guard) · `foundation/docs/EDGE_LAW_PINNING_2026-07-04.md:266-289` (dynamics half),
`:281-282` (the "analogue→identity" open task = item-4) · `foundation/docs/L1_LEMMA_2026-07-05.md`,
`L1_DIRECT_CHECK_PREREG_2026-07-05.md` (L1, the distinct stiffness link) ·
`foundation/docs/DIMENSIONAL_LADDER_2026-07-07.md:101-131,267-268` (codim-2 marginal transverse physics)
· `Foundation/Rung2_Matter_3D/CodimTwo.lean` (codim-2, PROVEN-KERNEL, referenced not opened).
STANDARD-lit: Kosterlitz & Thouless, J. Phys. C 6, 1181 (1973); Nelson & Kosterlitz, PRL 39, 1201 (1977).
NUMERIC: inline (kt_check / kt_flow, numpy). IMPORTS carried: the KT single-vortex marginality logic
(Links B+C, STANDARD); `K_BKT=2/π` (Nelson–Kosterlitz jump). NO lake, NO Lean node touched; no canon
tier changed; no git commit (orchestrator commits).*
