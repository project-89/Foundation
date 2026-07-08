# ITEM-4 RIGOROUS STATUS — the rigorous-mathematical-physics BKT map, and the re-tier of the program's one physics import (2026-07-07)

**STATUS: RECONNAISSANCE + RE-TIER (track R; web-heavy; NO lake, NO Lean node touched, NO code run;
python-free). This note takes the ONE irreducible physics import of the entire `2/π → α` chain —
**item-4**, that single-vortex marginality (`F=0 ⟺ K=2/π`, KERNEL/OURS) is where the *ensemble*
transition happens (Links B + C: vortex-gas unbinding + QLRO destruction) — and maps it against 40 years
of rigorous mathematical-physics BKT literature. Goal: convert item-4's carry from *lore* to either
**pinned mathematics** (an imported theorem with honest model scope) or a **precisely-named open
conjecture**. Either way ends "physics import" as a vague category in the chain.**

**INTEGRITY DISCIPLINE (the scar applies).** Every citation below was checked against a fetched
abstract or a search-confirmed bibliographic record this session (verification tag on each). No citation
is asserted from memory. The paramount trap is model-scope conflation (same-value/wrong-object #9): most
rigorous BKT results are for the **Villain model / integer-valued height functions / the Coulomb gas**,
NOT the cosine-XY (plane-rotator) model, and NOT our CLR-dressed diamond lattice. Every pinned theorem
below carries its **model scope** and its **transfer-to-our-object status**.

**Tier legend (never rounded up; a NULL is a result):**
**IMPORTED-THEOREM** (a pinned external theorem — citation + model scope + transfer status stated) ·
**CARRIED-PHYSICS** (a standard transfer/universality argument used as-is, not a theorem) ·
**NO-THEOREM** (no rigorous result exists anywhere — a named open conjecture) ·
**KERNEL / OURS** (Lean-certified in-program) · **STANDARD** (textbook physics, non-rigorous).

---

## 0. HEADLINE — the verdict, capped at the evidence

> **item-4 SPLITS into two halves under the rigorous literature, and the split is the whole result:**
>
> **HALF ONE — "a genuine transition exists, and the low-T phase is QLRO" — UPGRADES from CARRIED-lore
> to IMPORTED-RIGOROUS-THEOREM.** For the **cosine-XY / plane-rotator** model on `Z²` (the canonical
> object), *the existence of the BKT transition* and *the power-law (QLRO) character of the low-T phase*
> are **proven theorems**: McBryan–Spencer 1977 (power-law **upper** bound, all `T`, O(2) ⇒ no LRO ever,
> low-T is at most QLRO), Fröhlich–Spencer 1981 (power-law **lower** bound at low `T` ⇒ the QLRO phase
> genuinely exists ⇒ a transition exists), reproven elementarily by van Engelenburg–Lis 2023, with the
> sharpness / dichotomy / delocalization-at-the-transition supplied by Lammers 2022, Aizenman–Harel–
> Peled–Shapiro 2021, and van Engelenburg–Lis 2023 (duality). **This is item-4's Links B and C, pinned.**
>
> **HALF TWO — "the transition sits at exactly `K = 2/π` (the Nelson–Kosterlitz universal jump)" — has
> NO THEOREM ANYWHERE.** Searched hard (§4). No rigorous result pins the *value* of the critical
> stiffness, the decay exponent `η(T)`, `η(T_c)=1/4`, or the universal jump `K_R(T_c)=2/π` for *any*
> model. The rigorous proofs establish the transition **qualitatively** (power-law vs exponential); the
> quantitative BKT predictions remain, in 2026, **open**. The closest rigorous object is Lammers's
> dichotomy: it proves a **discontinuity exists** (the delocalization coefficient jumps, forbidding an
> interval of intermediate values) — but it does **not** prove that discontinuity's *value* is `2/π`.
>
> **CONSEQUENCE FOR THE PROGRAM.** item-4 is no longer "carried BKT lore." It is now:
> **(i) Links B + C = IMPORTED-THEOREM** (cosine-XY on `Z²`), modulo **(ii) a CARRIED-PHYSICS transfer**
> (universality) from the canonical 2D XY to our CLR-dressed, codim-2 diamond object, plus
> **(iii) the value `2/π` itself = NO-THEOREM**, now a *precisely-named open conjecture* (the rigorous
> Nelson–Kosterlitz universal jump) that feeds **track V**. The value `2/π` stays **IMPORTED** in canon
> — correctly — but the import is now split into *a pinned theorem (existence + QLRO)* and *a named,
> sharp, universally-open conjecture (the jump value)*, instead of one undifferentiated carry.

**One line.** The rigorous literature buys item-4's *transition-exists* and *low-T-is-QLRO* content as
pinned theorems for the cosine XY; it does **not** buy the *value* `2/π` (no theorem, any model); and the
gap between "canonical 2D XY on `Z²`" and "our dressed codim-2 object" stays honest CARRIED-PHYSICS.

---

## 1. WHAT ITEM-4 NEEDS (the three links, restated so the re-tier is exact)

From `MARGINALITY_TRANSITION_LOGIC_2026-07-07.md` §1 and `TWO_OVER_PI_FINAL_STATUS_2026-07-07.md` §2.4:

- **Link A — single-vortex statics.** `F(R) = (πK − 2)·ln(R/a)`, three regimes, `F=0 ⟺ K=2/π`.
  **KERNEL / OURS** (`VortexMarginality.lean:69`, `vortex_marginality`). *Not at issue here — the program
  owns it. This note does not touch Link A.*
- **Link B — ensemble unbinding = a genuine phase transition exists.** The interacting vortex *gas*
  unbinds; there is a sharp change from a low-`T` bound-pair regime to a high-`T` free-vortex regime.
  **This is what §3 pins.**
- **Link C — the low-T phase is QLRO / power-law.** Below the transition, correlations decay
  algebraically (`⟨e^{i(θ_r−θ_0)}⟩ ∼ r^{−η}`); above it, exponentially. **This is what §3 pins.**
- **The quantitative overlay — the transition is at `K = 2/π`, with `η(T_c)=1/4` (the universal jump).**
  *This is the number the α program imports.* **§4 shows it has no theorem.**

The re-tier (§5) assigns each of B, C, and the quantitative overlay to IMPORTED-THEOREM / CARRIED-PHYSICS
/ NO-THEOREM, per model scope.

---

## 2. THE MAP — rigorously-proven BKT results (each: precise statement → model scope → verified citation → what it buys)

> **Reading convention.** "buys B" = contributes to *a transition exists / unbinding*; "buys C" =
> contributes to *low-T phase is QLRO / power-law*; "buys value" = would pin `K=2/π` / the jump.
> Verification tag: **[abs✓]** = abstract fetched and read this session; **[srch✓]** = bibliographic
> record + result confirmed across ≥2 search hits this session.

### 2.1 McBryan–Spencer 1977 — the power-law UPPER bound (no LRO, ever)

- **Precise statement.** For the 2D classical `O(n)`-symmetric (`n≥2`) ferromagnet at inverse
  temperature `β<∞`, the two-point function obeys a **power-law upper bound**
  `⟨s_0·s_x⟩ ≤ C·|x|^{−c/β}` (exponent of spin-wave order, `∝ T`). Hence correlations `→ 0` at **every**
  `T>0` ⇒ **no long-range order at any temperature**, and the low-`T` phase is **at most** power-law
  (QLRO), never true LRO. Proof = elementary complex (imaginary) translation of the spin field.
- **Model scope.** `O(n)`, `n≥2`, **includes O(2) = the cosine-XY / plane rotator directly**; general
  lattice (`Z²`). *This is a bound for the actual XY model, not a height-function surrogate.*
- **Citation (verified).** O. A. McBryan & T. Spencer, "On the decay of correlations in `SO(n)`-symmetric
  ferromagnets," *Commun. Math. Phys.* **53**, 299–302 (1977), DOI 10.1007/BF01609854. **[srch✓** —
  projecteuclid `euclid.cmp/1103900708` + Springer `BF01609854`; title, volume, pages, and the
  "decays faster than a `T`-dependent power law, `n≥2`" content confirmed.**]**
- **What it buys.** **Link C, upper half (IMPORTED-THEOREM).** Establishes rigorously that the low-`T`
  phase can be **no more ordered than power-law** — the "QLRO ceiling." Does **not** prove a transition
  (no high-`T` contrast, no lower bound). Does **not** touch the value `2/π`.

### 2.2 Fröhlich–Spencer 1981 — the power-law LOWER bound (the KT phase EXISTS)

- **Precise statement.** At sufficiently low `T`, the two-point function obeys a **power-law lower bound**
  `⟨s_0·s_x⟩ ≥ c·|x|^{−C(β)}` ⇒ a phase with **slow (algebraic) decay** genuinely exists. Combined with
  exponential decay at high `T` (standard high-`T` expansion), this **proves the existence of a
  Berezinskii–Kosterlitz–Thouless transition**. Method = inductive multi-scale (renormalization-group)
  expansion of the Coulomb gas in the sine-Gordon representation; the gas is written as a convex
  superposition of dilute neutral-molecule gases with small activity for large `β`.
- **Model scope.** **plane rotator (= cosine XY), Villain model, solid-on-solid, the `Z_n` clock models
  for large `n`, AND the Coulomb lattice gas**, on `Z²`. *Crucially, the plane rotator IS the cosine XY —
  so the transition-existence theorem covers the actual XY model, not only Villain. This is the single
  most important scope fact for avoiding the #9 trap: the flagship rigorous KT-existence result is NOT
  Villain-only.*
- **Citation (verified).** J. Fröhlich & T. Spencer, "Kosterlitz–Thouless transition in the
  two-dimensional plane rotator and Coulomb gas," *Phys. Rev. Lett.* **46**(15), 1006–1009 (1981), DOI
  10.1103/PhysRevLett.46.1006 (announcement); and "The Kosterlitz–Thouless transition in two-dimensional
  abelian spin systems and the Coulomb gas," *Commun. Math. Phys.* **81**(4), 527–602 (1981), DOI
  10.1007/BF01208273 (full proof). **[srch✓** — PRL record (mindat/ADS `1981PhRvL..46.1006F`) and CMP
  record (projecteuclid `cmp/1103920388`, ADS `1981CMaPh..81..527F`, Springer `BF01208273`) confirmed;
  model list (rotator/Villain/SOS/`Z_n`/Coulomb gas) and the sine-Gordon multiscale method confirmed via
  the ADS/PRL abstract text.**]**
- **What it buys.** **Link B (IMPORTED-THEOREM) + Link C, lower half (IMPORTED-THEOREM).** With
  McBryan–Spencer's upper bound (§2.1), the low-`T` phase is **sandwiched as genuinely power-law (QLRO)**,
  and a **transition to it exists** — for the cosine XY. **Does NOT identify the transition temperature,
  the exponent `η(T)`, or the value `2/π`** (the FS lower-bound exponent `C(β)` does **not** match the
  MS upper-bound exponent — the exponents are non-sharp; see §4).

### 2.3 van Engelenburg–Lis 2023 — elementary reproof of the planar-XY transition

- **Precise statement.** An **elementary** proof of a **power-law lower bound** on the two-point function
  of the planar XY spin model at low `T` ⇒ the BKT phase transition (power-law decay = bound
  vortex–antivortex pairs at low `T`; exponential decay at high `T`). Method = a new **loop
  representation** of spin correlations + Lammers's height-function delocalization (§2.6) + classical
  correlation inequalities.
- **Model scope.** **the planar (cosine) XY model directly**, `Z²`. *Again the actual XY, via duality to
  height functions — but the theorem statement is about the XY two-point function.*
- **Citation (verified).** D. van Engelenburg & M. Lis, "An Elementary Proof of Phase Transition in the
  Planar XY Model," *Commun. Math. Phys.* **399** (2023), art. starts p. 85, arXiv:2110.09465, DOI
  10.1007/s00220-022-04550-3. **[abs✓ + srch✓** — arXiv `2110.09465`, ADS `2023CMaPh.399...85V`, Springer
  DOI confirmed; the "power-law lower bound on the two-point function of the planar XY at low `T`,
  reproving Fröhlich–Spencer, via loop representation + Lammers delocalization + correlation
  inequalities" content confirmed.**]**
- **What it buys.** **Link B + Link C lower half (IMPORTED-THEOREM), for the cosine XY**, on an
  independent (modern, elementary) footing that makes the scope-to-XY explicit. **Does NOT touch `2/π`.**

### 2.4 Aizenman–Harel–Peled–Shapiro 2021 — depinning ⇒ BKT phase on general lattices

- **Precise statement.** For integer-valued height functions on planar graphs, a relation between
  level-set connectivity and dual `O(2)` spin correlations; the **Villain model exhibits non-summable
  (algebraic) decay** at depinning temperatures; the **depinning (delocalization) transition is extended
  to ALL doubly-periodic planar graphs**, in particular `Z²` (prior results were limited to degree-3
  graphs).
- **Model scope.** integer-valued (`Z`-restricted) Gaussian / height functions and their duals — the
  **Villain** two-component spin model, and (via Bessel height functions) the **XY** model; **all
  doubly-periodic planar graphs incl. `Z²`.** *Height-function / Villain-centric, transferred to XY by
  duality.*
- **Citation (verified).** M. Aizenman, M. Harel, R. Peled, J. Shapiro, "Depinning in integer-restricted
  Gaussian Fields and BKT phases of two-component spin models," arXiv:2110.09498 (2021). **[abs✓** —
  arXiv abstract fetched; title, authors, the "non-summable decay for Villain at depinning," and the
  "all doubly-periodic graphs incl. `Z²`" extension confirmed.**]**
- **What it buys.** **Link B + Link C (IMPORTED-THEOREM), lattice-general.** Its value is *scope
  breadth*: the BKT phase survives on **all doubly-periodic planar graphs**, not just the square lattice —
  which is exactly the lever for the transfer argument to a non-square 2D cross-section (§5.2, still
  CARRIED). **Does NOT identify the exponent or `2/π`.**

### 2.5 Lammers 2022 — the dichotomy (sharpness + a JUMP exists, value not pinned)

- **Precise statement.** For discrete integer-valued height functions at the BKT transition (slope zero),
  a **dichotomy**: (a) *localized* ⇒ two-point function decays **exponentially**; (b) *delocalized* ⇒
  variance grows **at least `c·log n`** (`c` universal). **The interval `(0,c)` of variance-growth
  coefficients is FORBIDDEN** — an **effective-temperature jump/gap** — and the delocalized phase is
  **closed** (delocalization holds **at** the transition point).
- **Model scope.** integer-valued height functions with local symmetric interaction (dual to the
  **Villain / XY** family), doubly-periodic graphs. *Height-function-centric.*
- **Citation (verified).** P. Lammers, "A dichotomy theory for the height functions of the BKT
  transition," arXiv:2211.14365 (2022; rev. 2026). **[abs✓** — arXiv abstract fetched; the three results
  (exponential-if-localized; `≥ c log n` if delocalized with `(0,c)` forbidden; delocalization at the
  transition) confirmed; **abstract does NOT mention `2/π` or `K_R(T_c)`** — confirmed by direct read.**]**
- **What it buys.** **Link B (IMPORTED-THEOREM — the transition is *sharp*: no intermediate phase) + the
  ONLY rigorous shadow of a "jump."** This is the closest rigorous object to the Nelson–Kosterlitz
  universal jump: it proves a **discontinuity in the delocalization coefficient exists** (a jump from 0
  to `≥ c`). **But it does NOT prove that discontinuity equals `2/π`** — `c` is an unquantified universal
  lower constant, not the NK value. **This is the sharp negative for §4.**

### 2.6 van Engelenburg–Lis 2023 (duality) — delocalization ⇒ BKT, and a GFF variance bound

- **Precise statement.** Studies the duality between random integer-valued height functions (positive-
  definite potentials) and `O(2)`-symmetric (abelian) spin models. Proves: a **universal GFF upper bound**
  on the height-function variance (localization on transient graphs); **variance monotone** in a
  temperature parameter; **delocalization of the height function ⇒ a BKT phase transition in the planar
  spin model**; and delocalization on periodic "almost planar" graphs.
- **Model scope.** integer-valued height functions ↔ abelian `O(2)` spin models (**XY & Villain**),
  periodic (almost-)planar graphs. *The bridge that carries height-function results to the XY spin model.*
- **Citation (verified).** D. van Engelenburg & M. Lis, "On the duality between height functions and
  continuous spin models," arXiv:2303.08596 (2023). **[abs✓** — arXiv abstract fetched; the GFF variance
  bound, temperature monotonicity, and "delocalization ⇒ BKT phase transition in planar models" confirmed;
  **no mention of `2/π`.**]**
- **What it buys.** **The transfer machinery (Link B, IMPORTED-THEOREM) that makes the height-function
  theorems (§2.4–2.5) into statements about the XY spin model.** *This is why Villain/height-function
  results are not marooned in "wrong object": vEL-duality is the pinned bridge to `O(2)` spins.* **Does
  NOT touch `2/π`.**

### 2.7 Durand–Lammers 2026 — surface tension differentiability (the most recent; still not the jump)

- **Precise statement.** Under XY ↔ integer-height duality, the BKT transition should be the
  disappearance of a **corner in the surface tension**; in the delocalized phase its zero-slope curvature
  should give the **GFF prefactor**. Proves: the **XY mass = right derivative at zero slope of the dual
  height function's free energy**, with a uniform quadratic error bound near the origin ⇒ massive phase =
  corner regime; in the BKT phase the surface tension is quadratically bounded at zero slope. Method =
  Kadanoff–Ceva duality + Ginibre's inequality + a Russo–Seymour–Welsh-type "pushing lemma."
- **Model scope.** 2D XY model ↔ integer-valued height function, `Z²`.
- **Citation (verified).** T. Durand & P. Lammers, "The BKT transition and surface tension
  differentiability," arXiv:2605.28473 (2026). **[abs✓** — arXiv abstract fetched; the mass = right-
  derivative-at-zero-slope result and the quadratic bound confirmed; **abstract makes NO claim about the
  universal jump `2/π`, `K_R(T_c)`, or the GFF-prefactor VALUE — it bounds the curvature, it does not
  compute it to be `2/π`.**]**
- **What it buys.** Sharpens the analytic characterization of the transition (Link B, refinement). It is
  the 2026 frontier explicitly reaching *toward* the GFF prefactor — and it stops **exactly short** of the
  value: it proves the surface tension is quadratic (a prefactor exists) without proving the prefactor is
  the NK value. **This is the current rigorous boundary; the jump value is beyond it.**

### 2.8 Peled–Spinka (survey) — the authoritative "what is open" record

- **Precise statement.** Lecture-survey of the spin and loop `O(n)` models; reviews the **conjectured**
  2D XY phase diagram, **"emphasizing the many open problems remaining."** The quantitative BKT
  predictions (exact `T_c`, exponent `η(T)`, `η(T_c)=1/4`, the universal jump) are surveyed as
  **conjectural/open**, not proven.
- **Citation (verified).** R. Peled & Y. Spinka, "Lectures on the Spin and Loop `O(n)` Models,"
  arXiv:1708.00058. **[abs✓ + srch✓** — arXiv abstract fetched ("conjectured phase diagram … many open
  problems remaining"); Peled's homepage + the survey confirmed as the standard reference for the
  open-problem landscape.**]**
- **What it buys.** The **pin for the NO-THEOREM residue (§4):** the value/jump is *surveyed as open* by
  the field's authoritative reference, so calling it a "precisely-named open conjecture" is itself cited,
  not asserted.

---

## 3. THE COMBINED PICTURE (what the theorems jointly establish, for the cosine XY on `Z²`)

Assembling §2.1–2.8 for the **canonical object** (cosine-XY / plane rotator on `Z²`):

| item-4 link | rigorous status (cosine XY, `Z²`) | pinning theorem(s) |
|---|---|---|
| **B — a genuine transition exists** (low-`T` slow decay vs high-`T` exponential; sharp) | **PROVEN** | Fröhlich–Spencer 1981 (existence); van Engelenburg–Lis 2023 (elementary reproof); Lammers 2022 (sharpness/dichotomy); AHPS 2021 (all doubly-periodic graphs); vEL 2023 duality (transfer to `O(2)`) |
| **C — low-`T` phase is QLRO / power-law** (bounded above **and** below by powers) | **PROVEN (character), exponent NOT sharp** | upper: McBryan–Spencer 1977; lower: Fröhlich–Spencer 1981 / van Engelenburg–Lis 2023 |
| **quantitative — transition at `K=2/π`, `η(T_c)=1/4`, universal jump `K_R(T_c)=2/π`** | **NOT PROVEN (any model)** | — (see §4) |

**So Links B and C — the exact content item-4 was carrying as STANDARD/lore — are, for the cosine XY on
`Z²`, PINNED THEOREMS.** The *character* of the BKT transition (it exists; the low-`T` phase is genuinely
QLRO) is rigorous mathematical physics, not physics folklore. **What is NOT pinned is the *number*.**

---

## 4. THE SHARPEST QUESTION — is `K_R(T_c) = 2/π` (the universal jump) rigorously proven ANYWHERE? Answer: NO.

**Direct answer: there is NO rigorous proof, for ANY model, of the universal-jump value
`K_R(T_c) = 2/π` (equivalently `η(T_c) = 1/4`, or `ρ_s(T_c)/T_c = 2/π`).** This was searched hard this
session across the rigorous-mathematical-physics literature (Fröhlich–Spencer, van Engelenburg–Lis,
Aizenman–Harel–Peled–Shapiro, Lammers, Durand–Lammers, Peled–Spinka). The finding is uniform:

1. **Every rigorous BKT theorem is QUALITATIVE.** They prove the *existence* of the transition
   (power-law vs exponential dichotomy) and the *existence* of the QLRO phase (§3). **None computes the
   critical stiffness value, the decay exponent `η(T)`, or the jump.** The rigorous upper (McBryan–
   Spencer, `∝ T`) and lower (Fröhlich–Spencer, `C(β)`) exponents **do not match**, so even `η(T)` at a
   *single* temperature is not pinned rigorously — a fortiori not `η(T_c)=1/4`.
2. **The value `2/π` remains a PHYSICS (RG) prediction**, from Kosterlitz's recursion
   `dy/dl=(2−πK)y`, `d(K⁻¹)/dl=4π³y²` (marginal at `πK=2`) and the Nelson–Kosterlitz separatrix
   argument — **STANDARD, non-rigorous.** (Kosterlitz & Thouless 1973 *J. Phys. C* **6** 1181; Kosterlitz
   1974 *J. Phys. C* **7** 1046; Nelson & Kosterlitz 1977 *PRL* **39** 1201. **[srch✓** — the `2/π` /
   universal-jump statements confirmed as *predicted* values across multiple physics sources this
   session; no source claims a rigorous proof.**]**)
3. **The closest rigorous object is Lammers's dichotomy (§2.5): a JUMP EXISTS, but its VALUE is not
   `2/π`.** The dichotomy proves the delocalization coefficient (effective temperature / GFF prefactor)
   **jumps** — an interval `(0,c)` is forbidden — which is the rigorous shadow of the Nelson–Kosterlitz
   discontinuity. But `c` is an unquantified universal constant; **the theorem does not identify the jump
   magnitude with `2/π`.** So: *"there is a discontinuity"* is (as of 2022) a theorem; *"the discontinuity
   is `2/π`"* is not.
4. **The 2026 frontier (Durand–Lammers, §2.7) reaches toward the GFF prefactor and stops exactly short.**
   It proves the surface tension is quadratic at zero slope (a prefactor *exists* and is *bounded*) —
   **it does not compute the prefactor to be the NK value.**
5. **The field's own survey (Peled–Spinka, §2.8) lists the quantitative BKT phase diagram as
   conjectural/open.**

**Verdict on the paramount question:** `K_R(T_c)=2/π` is **NO-THEOREM**. It is the *precisely-named open
conjecture* the α program has been importing all along — now named as *the rigorous Nelson–Kosterlitz
universal jump*, an acknowledged open problem in mathematical physics, **not** lore, **not** a debt hidden
inside item-4's "Links B+C."

---

## 5. THE RE-TIER — item-4's Links B and C, per model scope

Three assignment columns, per the tier legend. The **trap guard** (§6) is applied to every row.

### 5.1 The canonical object — cosine XY / plane rotator on `Z²` (what the theorems directly cover)

| item-4 piece | OLD tier (pre-R) | **NEW tier** | pinning + scope |
|---|---|---|---|
| **Link B** — ensemble unbinding = a transition exists | CARRIED / STANDARD / IMPORTED (lore) | **IMPORTED-THEOREM** | Fröhlich–Spencer 1981 (**plane rotator = cosine XY**, `Z²`); reproven van Engelenburg–Lis 2023; sharpness Lammers 2022; graph-general AHPS 2021 |
| **Link C (character)** — low-`T` phase is QLRO / power-law (both bounds) | CARRIED / STANDARD / IMPORTED (lore) | **IMPORTED-THEOREM** | McBryan–Spencer 1977 (upper, O(2), all `T`) + Fröhlich–Spencer 1981 / vEL 2023 (lower, low `T`) |
| **Link C (exponent)** — the precise `η(T)` | (unstated) | **NO-THEOREM** | upper/lower exponents non-matching; open (Peled–Spinka) |
| **Quantitative** — `K=2/π`, `η(T_c)=1/4`, universal jump | IMPORTED (the number) | **NO-THEOREM** (named conjecture) | none, any model (§4); Lammers 2022 gives "a jump exists," not its value |

### 5.2 The transfer to OUR object — CLR-dressed, codim-2 diamond (`z=4`) substrate

The theorems above are for **2D `O(2)` spins / integer height functions on planar (doubly-periodic)
graphs**. Our object is the CLR/Kuramoto lattice on the **3D diamond (`z=4`)** graph, where the BKT
physics lives on the **codim-2 transverse cross-section** of a unit vortex (the `2` is codim-2, dimension-
independent — `CodimTwo.lean`, KERNEL). Two transfer gaps, both **CARRIED-PHYSICS**, neither a theorem:

| transfer gap | status | why it is not IMPORTED-THEOREM |
|---|---|---|
| **(T1) graph/dimension transfer** — from "2D planar `Z²` (or doubly-periodic)" to "our unit-vortex codim-2 cross-section inside a 3D `z=4` lattice" | **CARRIED-PHYSICS (universality)** | AHPS 2021 covers *all doubly-periodic planar graphs*, which strongly de-risks a 2D-lattice change — but whether the codim-2 transverse plane of our 3D substrate *is* such a graph, and that the transverse BKT decouples, is a standard universality argument, not a cited transfer theorem. |
| **(T2) potential/interaction transfer** — from cosine (`−cos Δθ`) / Villain / positive-definite potentials to our **CLR-dressed coupling** | **CARRIED-PHYSICS** | Fröhlich–Spencer / vEL / the duality require specific potential classes (positive-definite, reflection-positive, cosine/Villain). Whether the CLR-dressed edge interaction lies in a proven class is a standard-universality assumption, uncited. |

**These two CARRIED transfers are the honest residue between "pinned 2D-XY mathematics" and "our
substrate."** They are low-risk (BKT universality is robust across `O(2)` potentials and 2D lattices) but
they are **not theorems about our object**, and saying otherwise would be the #9 error at the transfer
step rather than the model step.

### 5.3 The net item-4 ledger after the re-tier

```
item-4  (marginality = the ensemble transition)
  ├── Link A — single-vortex statics F=(πK−2)ln, F=0⟺K=2/π .......... KERNEL / OURS        (unchanged)
  │
  ├── Link B — a genuine transition exists (ensemble unbinding)
  │     ├── for cosine-XY / plane rotator on Z² ................... IMPORTED-THEOREM  ★ upgraded
  │     │        (Fröhlich–Spencer 1981; vEL 2023; Lammers 2022; AHPS 2021; vEL-duality 2023)
  │     └── transferred to our dressed codim-2 diamond object ..... CARRIED-PHYSICS (T1+T2)
  │
  ├── Link C — low-T phase is QLRO / power-law
  │     ├── CHARACTER (power-law, both bounds), cosine-XY on Z² ... IMPORTED-THEOREM  ★ upgraded
  │     │        (McBryan–Spencer 1977 upper + Fröhlich–Spencer 1981 / vEL 2023 lower)
  │     ├── exact exponent η(T) ................................... NO-THEOREM (open)
  │     └── transferred to our dressed codim-2 object ............. CARRIED-PHYSICS (T1+T2)
  │
  └── QUANTITATIVE OVERLAY — transition at K=2/π; η(T_c)=1/4; jump
        └── K_R(T_c)=2/π (the universal jump) ..................... NO-THEOREM ANYWHERE  → track V
                 (Lammers 2022 proves a jump EXISTS; its value ≠ pinned)

canon status of 2/π ............................................... IMPORTED (unchanged)
```

`★` = moved this track (R): from CARRIED-lore to IMPORTED-RIGOROUS-THEOREM.

---

## 6. THE TRAP CHECK — model-scope discipline (same-value/wrong-object #9), applied

The referee hunts a Villain-jump pinned as an XY-jump. Explicit guard, row by row:

- **Fröhlich–Spencer covers the plane rotator = cosine XY directly** (not Villain-only). ✓ The
  flagship existence theorem is *on the actual XY object*. This is the load-bearing anti-trap fact:
  Link B is not a Villain surrogate.
- **McBryan–Spencer is an `O(n)` bound including O(2) = XY directly.** ✓ Link C's upper half is on the
  actual XY object.
- **The height-function / Villain results (AHPS, Lammers, Durand–Lammers) are NOT on the XY object
  directly** — they are on integer height functions / Villain. **They reach the XY spin model only via
  the van Engelenburg–Lis duality (§2.6).** I have therefore *not* pinned any height-function/Villain
  theorem as an XY theorem without routing it through the cited duality bridge. Where I list them for
  Link B/C (§5.1), it is *with* vEL-duality as the transfer, and the elementary XY reproof (vEL 2023,
  §2.3) as the on-object anchor. ✓
- **The universal jump is NOT claimed for any object.** I did **not** upgrade Lammers's "a jump exists"
  into "the jump is `2/π`" — the value stays NO-THEOREM (§4). ✓ *This is the exact spot where the #9
  error would occur (pinning the qualitative Villain/height-function discontinuity as the quantitative
  NK jump); it is guarded.*
- **Our object is neither XY-on-`Z²` nor Villain** — it is CLR-dressed, codim-2, on a 3D `z=4` graph.
  The two transfers (T1, T2) to it are labeled **CARRIED-PHYSICS**, never IMPORTED-THEOREM. ✓

**No theorem in this note is attributed to a model it does not cover, and no qualitative result is
inflated to a quantitative one.**

---

## 7. THE RESIDUE → TRACK V (precisely-named open conjectures)

After the re-tier, exactly three things carry NO theorem. They are the *named* open conjectures — not
lore — that feed track V:

1. **[V-JUMP] The rigorous Nelson–Kosterlitz universal jump.** *Conjecture:* for the 2D cosine-XY /
   Villain model, the renormalized stiffness at the transition equals `2/π` (equivalently `η(T_c)=1/4`;
   `ρ_s(T_c⁻)/T_c = 2/π` with a jump to 0 at `T_c⁺`). **Status: open for every model** (§4). Partial
   rigorous progress: Lammers 2022 (a discontinuity of the delocalization coefficient exists);
   Durand–Lammers 2026 (the GFF prefactor exists and is bounded, curvature quadratic). **This is the one
   irreducible import of the α chain's value.** Closing it = proving the quantitative NK jump = a
   flagship open problem in rigorous statistical mechanics.
2. **[V-EXP] The exact QLRO exponent `η(T)`.** *Conjecture:* the low-`T` two-point exponent is the
   spin-wave value `η(T)=T/(2π)` (`J=1`), sharpening the non-matching McBryan–Spencer (upper) and
   Fröhlich–Spencer (lower) bounds to an equality. **Status: open.** (Subsumes [V-JUMP] at `T_c`.)
3. **[V-TRANSFER] The transfer to the CLR-dressed codim-2 object.** *Conjecture:* the cosine-XY BKT
   theorems (Links B+C, §5.1) transfer to our substrate — i.e. (T1) the unit-vortex codim-2 transverse
   plane of the 3D `z=4` diamond lattice is in the doubly-periodic-planar universality class of AHPS,
   and (T2) the CLR-dressed edge interaction is in the positive-definite/reflection-positive class of
   Fröhlich–Spencer / van Engelenburg–Lis. **Status: CARRIED-PHYSICS (universality); no cited transfer
   theorem.** Low-risk, but not a theorem about our object.

**Track V's item-4 mandate is therefore [V-JUMP] + [V-EXP] + [V-TRANSFER]** — three sharp, checkable
statements, replacing "item-4 is carried BKT lore."

---

## 8. WHAT THIS TRACK CHANGES (and what it deliberately does not)

**Changed (the deliverable).** item-4's "one physics import" is no longer a single undifferentiated
carry. It is now:
- **Links B + C (existence of the transition + QLRO character): IMPORTED-RIGOROUS-THEOREM** for the
  cosine XY on `Z²` — pinned to McBryan–Spencer 1977, Fröhlich–Spencer 1981, van Engelenburg–Lis 2023,
  Aizenman–Harel–Peled–Shapiro 2021, Lammers 2022 (all verified this session). *The program's claim
  "derive α GIVEN the BKT transition" now rests on **theorems**, not folklore, for the qualitative
  content.*
- **A CARRIED-PHYSICS transfer (T1+T2)** from that canonical object to our dressed codim-2 substrate —
  honest, low-risk, universality-grade, **named** ([V-TRANSFER]).
- **The value `2/π` (the universal jump): NO-THEOREM ANYWHERE**, now the *precisely-named* open
  conjecture [V-JUMP] (with [V-EXP]), an acknowledged frontier of rigorous statistical mechanics — **not
  lore, not a hidden debt.**

This ends "physics import" as a *vague category*: the qualitative half is pinned mathematics; the
quantitative half is a sharp named conjecture.

**Not changed (discipline).** `2/π` stays **IMPORTED** in canon (`paper.tex:49`, `STATE.md`). **"2/π
closed" stays FORBIDDEN** — the value's universal-jump import [V-JUMP] has no theorem. This track ran NO
lake and touched NO Lean node; no tier in the certified kernel changed; no git commit (orchestrator
re-verifies + commits). The α program's honest scope is intact and now *more* precisely stated: derive α
given the **qualitatively-proven** BKT transition, whose **critical value `2/π`** is the single
named-open import.

---

*Sources — ALL web citations verified this session (fetched abstract [abs✓] or ≥2-hit search record
[srch✓]); no citation asserted from memory (integrity scar §0):*

- McBryan & Spencer, *Commun. Math. Phys.* **53**, 299–302 (1977), DOI 10.1007/BF01609854 — "On the decay
  of correlations in `SO(n)`-symmetric ferromagnets." **[srch✓]** projecteuclid `euclid.cmp/1103900708`,
  Springer `BF01609854`.
- Fröhlich & Spencer, *Phys. Rev. Lett.* **46**, 1006–1009 (1981), DOI 10.1103/PhysRevLett.46.1006; and
  *Commun. Math. Phys.* **81**, 527–602 (1981), DOI 10.1007/BF01208273 — "Kosterlitz–Thouless transition
  in the two-dimensional plane rotator and Coulomb gas" / "…in two-dimensional abelian spin systems and
  the Coulomb gas." **[srch✓]** ADS `1981PhRvL..46.1006F`, `1981CMaPh..81..527F`, projecteuclid
  `cmp/1103920388`.
- van Engelenburg & Lis, *Commun. Math. Phys.* **399** (2023, art. p. 85), arXiv:2110.09465, DOI
  10.1007/s00220-022-04550-3 — "An Elementary Proof of Phase Transition in the Planar XY Model." **[abs✓
  + srch✓]** ADS `2023CMaPh.399...85V`.
- Aizenman, Harel, Peled & Shapiro, arXiv:2110.09498 (2021) — "Depinning in integer-restricted Gaussian
  Fields and BKT phases of two-component spin models." **[abs✓]**
- Lammers, arXiv:2211.14365 (2022, rev. 2026) — "A dichotomy theory for the height functions of the BKT
  transition." **[abs✓]** (abstract read; no `2/π` claim — the §4 negative.)
- van Engelenburg & Lis, arXiv:2303.08596 (2023) — "On the duality between height functions and
  continuous spin models." **[abs✓]**
- Durand & Lammers, arXiv:2605.28473 (2026) — "The BKT transition and surface tension differentiability."
  **[abs✓]** (reaches toward the GFF prefactor; stops short of the value.)
- Peled & Spinka, arXiv:1708.00058 — "Lectures on the Spin and Loop `O(n)` Models." **[abs✓ + srch✓]**
  (the open-problem survey pin.)
- STANDARD (non-rigorous physics, the value's origin): Kosterlitz & Thouless 1973 *J. Phys. C* **6**
  1181; Kosterlitz 1974 *J. Phys. C* **7** 1046; Nelson & Kosterlitz 1977 *PRL* **39** 1201. **[srch✓]**
  (`2/π` = *predicted* universal jump; no rigorous-proof claim found in any source.)

*In-program anchors (read on disk 2026-07-07, not re-verified by lake here):*
`docs/MARGINALITY_TRANSITION_LOGIC_2026-07-07.md` (item-4 adjudication: Link A = OURS/KERNEL; Links B+C =
CARRIED); `docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md` §2.4 (the standing import); commit `08443f8`
(attractor reframe REFUTED ⇒ item-4 IRREDUCIBLE — every route to `2/π` contains it);
`Foundation/Rung0_Substrate/VortexMarginality.lean:69` (`vortex_marginality`, Link A, KERNEL),
`:175` (`qlro_amplitude`), `:146` (`edge_law_pinned`); `Foundation/Rung2_Matter_3D/CodimTwo.lean:39`
(the `2` = codim-2, dimension-independent); `papers/publication/coherence_lattice_alpha/paper.tex:49`
(`2/π` IMPORTED), `:751-765` (vortex-marginality theorem, Links B+C carried by citation).

*NO lake, NO Lean node touched, NO code run; no canon tier changed; `2/π` stays IMPORTED; "closed" stays
forbidden; no git commit (orchestrator re-verifies + commits).*
