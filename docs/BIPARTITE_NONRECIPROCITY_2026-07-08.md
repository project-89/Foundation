# THE BIPARTITE / NON-RECIPROCITY THEOREM — does a bipartite lattice escape the routing cancellation?

*Assembled 2026-07-08 · Claude (Fable, track B) · R1 track. Michael's question: does a **bipartite**
lattice escape the routing cancellation theorem, the way a bipartite lattice once fixed a cancellation
in the electron-vortex work (lt186)? This doc derives the answer, corrects the precedent honestly, and
ranks whether non-reciprocity is a live routing mechanism for us. The scalar cancellation lemma it
rests on is now **kernel-certified** (§7, Lean `Cancellation.lean`, node_count 137→143).*

**One-line answer.** **No — bipartite alone does NOT escape**, because the cancellation is graph-
independent (it rests on `cos(θ_i−θ_j)` being EVEN under i↔j, and an antisymmetric weight times an even
pair-function vanishes on ANY graph with ANY coupling — now a kernel theorem). The escape that a
bipartite structure *hosts* is **non-reciprocity** (`K_AB ≠ K_BA`), and it works **only by abandoning
the gradient**: a non-reciprocal coupling left inside `−∇H` still cancels; you must posit `θ̇ = f`
directly, which is then **not the gradient of any scalar**. That buys directed routing at a stated
price — **no energy ⇒ no free-energy identity ⇒ EP's learning precondition breaks** — forcing exactly
the two-timescale split the theorem already names. For US it is the structurally-correct home for the
*overlay slot*, but it supplies a **wire, not a key**, so as a standalone it reproduces
FLASH-ROUTES-BUT-TRIVIAL; it does not touch W2, the gating wall.

**Tiers (honest, never rounded up).** PROVEN-KERNEL [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`] · PROVEN-PAPER [proof shown, not Lean-certified] · DERIVED · MEASURED [frozen token+sha]
· CARRIED [imported/published] · HYPOTHESIS · REFUTED. Every `file:line` was read against the working
tree before citing (INTEGRITY SCAR). The one external citation (Fruchart et al.) was web-verified this
session (title, authors, venue, DOI) but the PDF was not re-derived here — tiered CARRIED.

---

## 1. The precedent, corrected (lt186:128) — WHICH symmetry cancels

The vortex precedent, read exactly (`papers/current/lattice_theory/lt186_schwinger_formula_from_kcloud.md:128,130`):

> "The chiral vortex has **opposite winding** on A and B sublattices (+2π on A, −2π on B). This creates
> equal and opposite orbital currents that cancel exactly **when K is uniform**." … "When K becomes
> dynamical, `K_A ≠ K_B` locally, breaking the cancellation symmetry and creating a net moment."

So the honest shape is **NOT** "bipartite fixed a cancellation." It is:

> **A SYMMETRY caused the cancellation; BREAKING the symmetry restored the effect.**

But the two cases break **different symmetries**, and this is the crux Michael's question turns on:

| | **Vortex (lt186)** | **Routing (W1 cancellation)** |
|---|---|---|
| The cancelling object | net orbital moment of the vortex | the directed force of a directed coupling |
| The symmetry that cancels it | **A↔B sublattice-exchange** of the winding, under **uniform** K | **i↔j reciprocity/evenness** of the pair energy `cos(θ_i−θ_j)` |
| What breaks it | **staggered** K (`K_A≠K_B`) — *still reciprocal* (`K_ij=K_ji`) | **non-reciprocal** K (`K_ij≠K_ji`) — *and leaving the gradient* |
| Does bipartiteness matter? | yes — the winding lives on the A/B split | **no** — the cancellation is graph-independent |

The trap: the vortex was fixed by making K **spatially non-uniform but still symmetric** (`K_A≠K_B`, yet
`K_ij=K_ji` on every bond). A spatially-staggered *symmetric* K does **nothing** for routing — the
routing cancellation is about **reciprocity**, which a symmetric staggered K does not break (its
antisymmetric part is identically zero). Michael's instinct — "symmetry-breaking is the theme" — is
correct; but the specific symmetry to break for routing is **reciprocity**, and **bipartiteness per se
is a red herring** for it. Bipartiteness only matters *downstream*, as the natural two-population
scaffold on which non-reciprocity (`K_AB≠K_BA`) is usually written (§3).

---

## 2. THE THEOREM — bipartite does NOT escape (proof, now kernel-certified)

**Claim (verifying Michael's (i)).** On the coherence energy `H = −∑_{ij} K_{ij} cos(θ_i−θ_j)`, the
antisymmetric part `K^−_{ij}=(K_{ij}−K_{ji})/2` of the coupling contributes **zero** — to the energy
AND to the force — on **any** index set, with **any** coupling (uniform, staggered, bipartite). Only the
symmetric part `K^+_{ij}=(K_{ij}+K_{ji})/2` acts.

**Proof (the atom).** Let `A` be antisymmetric (`A_{ij}=−A_{ji}`) and `g` symmetric (`g_{ij}=g_{ji}`). Then

```
S := ∑_i ∑_j A_{ij} g_{ij}   =(swap i↔j)=   ∑_i ∑_j A_{ji} g_{ji}   =   ∑_i ∑_j (−A_{ij}) g_{ij}   =   −S,
```

so `S = 0`. No graph structure enters — the pairing `(i,j)↔(j,i)` is available on every complete index
set, and a bipartite adjacency (zeros within sublattices) is just a special antisymmetric `A`, so it
cancels the same way. ∎  *(PROVEN-KERNEL: `Cancellation.antisym_dsum_symm_zero`.)*

**Two corollaries, both kernel-certified:**

- **Energy.** `cos(θ_i−θ_j)` is even under i↔j (`cos` even, `θ_i−θ_j ↦ −(θ_i−θ_j)`), so with `g=cos`:
  an antisymmetric coupling stores **zero energy** (`kuramotoEnergy_antisym_eq_zero`), and therefore
  `kuramotoEnergy K φ = kuramotoEnergy K^+ φ` for every K, φ (`kuramotoEnergy_eq_symPart`). *No coupling
  — uniform, staggered, or bipartite — makes its directed part visible to the energy.*
- **Force.** The gradient terms `(A_{ij} sin(θ_i−θ_j))·(e_i−e_j)` are each **odd** under i↔j (three odd
  factors: `A`, `sin`, `e_i−e_j`), so an antisymmetric coupling exerts **zero force**
  (`kuramotoGrad_antisym_eq_zero`), and `kuramotoGrad K φ = kuramotoGrad K^+ φ` (`kuramotoGrad_eq_symPart`).

This is the coordinate identity already recorded in the substrate — `Kuramoto.lean:67`:
`(∇H)_k = ∑_j (K_{kj}+K_{jk}) sin(θ_k−θ_j)` — the force manifestly reads only the symmetric combination.
It is the structural reason (READOUT_LEDGER_2026-07-08.md:61-69): `−∇H` has a symmetric Hessian by
**Clairaut/Schwarz**, so a force from an energy is necessarily reciprocal; a directed (`A_{ij}≠A_{ji}`)
association is `−∇H` **of nothing**. It reproduces **ROUTING-FAILS** (STATE.md:63, `7560544`) analytically.

**Verdict on (i): CONFIRMED.** Bipartite alone does not escape. The cancellation is graph-independent
and now kernel-certified.

---

## 3. THE NON-RECIPROCAL ESCAPE — real, but only by leaving the gradient (verifying Michael's (ii))

Michael's (ii): the escape is available on a bipartite lattice via **non-reciprocal inter-sublattice
coupling** (`K_AB ≠ K_BA`), because then `θ̇` is not `−∇H` of any scalar; show no potential exists.

**The refinement that must be stated first (or the claim is wrong).** Non-reciprocity `K_AB≠K_BA`
**inserted into the cosine energy and differentiated** still cancels — that is precisely
`kuramotoGrad_eq_symPart` (§2): `−∇H` reads only `(K_AB+K_BA)/2`. So the escape is **not** "use a
non-reciprocal K inside `H`." The escape is to **abandon the gradient** and **posit the equation of
motion directly**:

```
θ̇_i  =  f_i(θ)  :=  ∑_j K_{ij} sin(θ_j − θ_i),      with  K_{ij} ≠ K_{ji}   (NOT symmetrized).
```

**No-potential proof (Poincaré / Clairaut).** Suppose `f = −∇H` for some C² scalar `H`. Then the
Jacobian `∂f_i/∂θ_j = −∂²H/∂θ_i∂θ_j` is **symmetric** by Clairaut (`∂f_i/∂θ_j = ∂f_j/∂θ_i`). Compute the
off-diagonal entries (`i≠j`):

```
∂f_i/∂θ_j  =  K_{ij} cos(θ_j − θ_i),
∂f_j/∂θ_i  =  K_{ji} cos(θ_i − θ_j)  =  K_{ji} cos(θ_j − θ_i)   (cos even).
```

Symmetry demands `K_{ij} cos(θ_j−θ_i) = K_{ji} cos(θ_j−θ_i)` **for all θ**, i.e. `K_{ij} = K_{ji}`. So if
`K_{ij} ≠ K_{ji}` for even one pair, the Jacobian is **not symmetric**, and by the necessary condition of
Poincaré's lemma **no potential `H` exists**. ∎  *(PROVEN-PAPER; a natural future kernel node — the
Jacobian-asymmetry ⇒ non-exactness statement.)*

Now the antisymmetric part **survives and does work**. Split `f_i = ∑_j K^+_{ij} sin(θ_j−θ_i) + ∑_j
K^−_{ij} sin(θ_j−θ_i)`. The first sum is `−∇(gradient energy)`; the second — the **antisymmetric overlay**
— is exactly the term `kuramotoGrad_eq_symPart` proves is invisible to any gradient, and here it is added
**directly to `θ̇`, outside `∇H`**. Its curl is nonzero. This realizes the theorem's OWN named escape
(READOUT_LEDGER:71-84): *routing must be a fast NON-GRADIENT overlay `∑_j A_{ij} sin(θ_j−θ_i)` with
`A_{ij}≠A_{ji}` added directly to `θ̇`* — structurally, via non-reciprocity.

**Distinct from the two escape corners already frozen.** This is **static** (time-independent)
non-reciprocity with **nonzero curl** — not the same object as either frozen corner:
- **static gauge** (S1, curl-**free** Hermitian twist `K⊙e^{iA}`, `A_{ji}=−A_{ij}`) is a removable pure
  gauge; it kept a gradient and still FAILED (**GAUGE-FAILS**, STATE.md:65, `f28eb39`, "the medium
  scrambles the phases").
- **resonance** (driven, **time-dependent** gauge) FAILED (**RESONANCE-FAILS**, STATE.md:64, `9d34617`,
  "the coupling fights the address; lock collapses in-task").

Static non-reciprocity (nonzero curl, time-independent) is a **genuinely new corner** — it is neither
removable nor time-driven. It has a real literature: **Fruchart, Hanai, Littlewood, Vitelli,
"Non-reciprocal phase transitions," Nature 592, 363–369 (2021)**, DOI 10.1038/s41586-021-03375-9
(CARRIED, web-verified this session): two-population non-reciprocity generically produces **time-dependent
(traveling / chiral) states** in which spontaneously-broken continuous symmetries are dynamically
restored, and the transitions are controlled by spectral singularities (**exceptional points**). That
last fact is the price in disguise — see §4.

**Verdict on (ii): CONFIRMED, with a sharpened statement.** Non-reciprocity does escape — but the escape
is "leave the gradient," not "put an asymmetric K in `H`." Bipartiteness is neither necessary nor
sufficient; it is only the natural two-population scaffold for writing `K_AB≠K_BA`. Reciprocity, not
sublattice structure, is the axis.

---

## 4. THE PRICE — non-gradient ⇒ EP's precondition breaks (verifying Michael's (iii))

**The identity that dies.** Finite-temperature EP is kernel-certified as `FiniteTempEP.lean:206`
(`finiteTempEP`): the nudge-response of a Gibbs average equals a covariance (`−β·Cov`), which IS the
free-energy/entropy-gradient learning signal. Its very **type signature takes a coupling-dependent
energy** `u : ℝ → ι → ℝ` and differentiates the Gibbs mean `gibbsMeanOf β (u K) L` in `K`. **Remove the
energy and there is no `u`** — the theorem has no input. Concretely, a non-gradient flow has:

1. **No energy `H`** (§3, Poincaré) ⇒ **no free energy** `F = E − TS` ⇒ the `finiteTempEP` identity has
   no argument. The whole EP contrastive rule `K ← K − η(⟨∂_K u⟩_free − ⟨∂_K u⟩_λ)/λ`
   (`FiniteTempEP.lean:198-206`) is undefined.
2. **Possibly no fixed point at all** — the non-reciprocal literature's traveling/chiral states are
   **limit cycles**, not equilibria; EP needs a stationary state to read out.
3. Even where a fixed point exists, there is no scalar whose stationarity/gradient furnishes the local
   two-phase learning signal. This is the program's headline made rigorous (READOUT_LEDGER:66-69):
   **"attention-ness (query≠key asymmetry) and EP-hostility (non-reciprocity) are the same object."**

**So the split is forced, not chosen.** Non-reciprocity cannot be **where the substrate learns**. It must
live on the **fast timescale** as an inference-time overlay, while the **slow K-descent** still sees a
gradient and learns the **symmetric** `K^+` under EP. That is exactly the two-timescale split the
cancellation theorem already forces (READOUT_LEDGER:73-78): *learning = slow symmetric EP-certified
gradient; routing = fast non-gradient overlay, computed at inference, never learned by EP.* The
non-reciprocal `K^−` is a **fixed or externally-computed** fast overlay (e.g. derived from a query), not
a plastic EP variable.

**A second, dynamical price (the exceptional-point tax).** Fruchart et al.'s exceptional points are the
same failure mode as RESONANCE-FAILS: past a threshold the non-reciprocal overlay **destabilizes the
settle** (traveling states — "the coupling fights the address; lock collapses"). Weak enough to preserve
the settle, it injects little; strong enough to route, it breaks relaxation. This is the repo's own
measured **info-vs-criticality tradeoff** (ROUTING_IDEATION_SWARM_2026-07-08.md:127: field-style
injection at `β=0.1` collapsed the critical regime, spread `0.40→0.13`; `β=0.02` preserved criticality
but injected **no** decodable content). A non-reciprocal overlay inherits this tax by construction.

**Verdict on (iii): CONFIRMED.** No energy ⇒ no free-energy identity ⇒ EP precondition breaks ⇒
non-reciprocity is fast-overlay-only. Plus a dynamical tax (exceptional points) the literature makes
generic.

---

## 5. THE CHEAPER ESCAPE — a per-site DRIVE (verifying Michael's (iv))

The cancellation theorem (S2) is a statement about a pairwise **COUPLING** term `A_{ij} cos(θ_i−θ_j)`
inside `H`. A **per-site drive** `d_i(t)` added to `θ̇_i` is **not a pair coupling** — it carries a
single index — so **it is outside the hypothesis of every lemma in §2** (there is no `(i,j)↔(j,i)` pair to
cancel). This is the observation flagged at ROUTING_IDEATION_SWARM card-2 / the drive cards
(miner-2 `:55-61`, miner-3 `:92-98`, JUDGE slate #2 `:339-340`). Is it a legitimate, EP-safe channel?
**Two kinds must be separated:**

**(a) Per-site POTENTIAL drive** `H_drive = −∑_i h_i cos(θ_i − ψ_i)` (a diagonal pinning field). This IS
a gradient — `−∇` of a per-site energy — so it is **fully EP-safe** (`finiteTempEP` applies; it just adds
a diagonal term to `u`). It is not subject to §2 (no i↔j pair). **But it is diagonal**: it can only bias
each site toward its **own preset target** `ψ_i`. It carries no `(i,j)` structure, so **it cannot move
information between sites by content** — it is a clamp/bias, **not a router**.

**(b) Per-site EXTERNAL drive** `θ̇_i += d_i(t)` with `d_i` an exogenous, content-dependent signal (e.g.
the question-drive `d_q(t)=β·sin(θ^*_q−θ_i)`, swarm Card 1). Treated as an **input/clamp**, this is
EP-safe in the way EP already handles inputs — **EP always clamps its input layer**; the slow K-descent
runs over the free variables and never differentiates the exogenous drive. So the drive injects query
content **without** breaking EP. What it does **not** do: the *routing decision* (which stored item the
drive resolves to) is still delegated to the **symmetric substrate's basin structure** — precisely what
the frozen tokens measured. STATE.md:73-75: **T1** question-drive dual-anchor = **PARTIAL** (real
monotone PLV lift, but 0% dual-lock at clear paraphrase, `ff91255`); **T2** back-pressure =
**TRAJECTORY-SHAPE-BOUND** (carries no invariance the snapshot lacks). The drive is a query-injection
channel whose routing power is **bounded by the symmetric substrate**; it inherits **W2** (the key),
while cleanly avoiding **W1** (no pair, no cancellation).

**Comparison.**

| | **Non-reciprocal coupling** `K_ij≠K_ji` | **Per-site drive** `d_i(t)` |
|---|---|---|
| Structure | **off-diagonal**, directed A→B association | **diagonal**, per-site bias / input |
| Escapes W1? | yes — non-gradient overlay (§3) | yes — trivially (not a pair term) |
| Gradient / energy? | **none** (§3) | (a) yes (potential) / (b) input-clamp |
| EP-safe? | **no** — must be fast overlay, never learned | **yes** — potential is `−∇`; drive is a clamp |
| Stability | exceptional-point tax; destabilizes settle | stable (bounded diagonal / clamped input) |
| Can it content-route? | **yes, structurally** (genuine A→B) | **no by itself** — delegates to symmetric substrate |
| Frozen status | untested in this exact (static-non-reciprocal) form | T1 PARTIAL / T2 TRAJECTORY-SHAPE-BOUND (measured) |

The per-site drive is the **cheaper, safer, already-in-tree** channel (EP-safe, stable, no cancellation),
but it is **not a router** — it injects the query and hands the actual selection back to the symmetric
memory. Non-reciprocal coupling is the **only** structural route to genuine directed off-diagonal
association, at the price of EP and stability.

**Verdict on (iv): CONFIRMED and sharpened.** A per-site drive is a legitimate, EP-safe channel and is
correctly outside S2 — but it is a bias/input, not an off-diagonal router; it dodges W1 and inherits W2.

---

## 6. RANKED VERDICT — is non-reciprocity a live routing mechanism for US?

The decisive framing (READOUT_LEDGER §3): **W1 is not the binding wall.** The cancellation theorem
*reproduces* ROUTING-FAILS (the in-energy delegation class) and *tells us* routing must be a fast
non-gradient overlay — it does **not** by itself explain all nine in-medium negatives (it is silent about
RESONANCE-FAILS and GAUGE-FAILS; `ERRATA_2026-07-09.md` §E5). Non-reciprocity is **one such overlay** —
and a structurally sound, genuinely-new one. But the **gating wall is W2** (`DG-FAILS-INFO-ABSENT`,
`062cd39`, STATE.md:67): the context-invariant key
is not present at the L1 readout. Non-reciprocity supplies a **wire**, not a **key** — to make `K_ij`
non-reciprocal *for the right pair* you must already know the query→target association, which is exactly
the absent key. This is the FLASH lesson verbatim (STATE.md:66, `5293052`,
**FLASH-ROUTES-BUT-TRIVIAL**): given clean keys the directed wire routes perfectly (ID-key ceiling 1.0);
the substrate fingerprint cannot key it (fp-key 0.088 < chance). A standalone non-reciprocal router
reproduces that result.

**Ranked slate:**

1. **DO NOW — the per-site DRIVE / composite key work, not a non-reciprocal build.** The bottleneck is
   the **upstream (L0-manifold) key**, per the ledger's sharpest open question (READOUT_LEDGER:225-236).
   Per-site drives (T1/T2) are the cheap, EP-safe, already-instrumented channel for injecting a query;
   the open move is keying on **L0's coupling-manifold position upstream of the settle** and reading it
   with a **trained head at matched capacity** (W2+W3), not adding a directed wire in-medium.

2. **HOLD as the correct OVERLAY SLOT — gate on a solved key.** Static non-reciprocity is the
   theoretically-correct home for the *overlay* leg of the composite (the "fast non-gradient overlay
   outside `∇H`" the theorem demands). It should be built **only after** an upstream key exists to tell
   it which `K_ij` to break. Building it now, keyless, is the FLASH/RESONANCE trap in a new costume.

3. **DO NOT — a standalone in-medium non-reciprocal router.** It would (a) reproduce
   FLASH-ROUTES-BUT-TRIVIAL (wire, no key — W2 untouched), and (b) pay the exceptional-point tax
   (RESONANCE-FAILS-class settle collapse). The theorem's guard applies (READOUT_LEDGER:238-241): if the
   L0-upstream key also fails, the limit is real — do not try a further in-medium mechanism.

**Bottom line for us.** Non-reciprocity is **theoretically live and genuinely new** as the overlay
mechanism — Michael's chain (i)–(iv) is **correct** once (ii) is sharpened to "leave the gradient." But
it is **not the next build**: W1 is already explained, and non-reciprocity does nothing for W2, the wall
that actually blocks us. It earns a **HOLD in the overlay slot of the composite**, gated on the
L0-upstream key — not a standalone rig.

---

## 7. THE KERNEL LANDED — the cancellation lemma, formalized (node_count 137 → 143)

The scalar cancellation lemma "an antisymmetric affinity contributes zero to any even-pair-potential
energy" — DERIVED (paper-level) but **never formalized** — is now kernel-certified. New rung-clean file
`Foundation/Rung0_Substrate/Cancellation.lean` (wired into `Foundation.lean`), **6 nodes**, each
`#print axioms` = the blessed three `{propext, Classical.choice, Quot.sound}`, **no sorry**, rung-0
(rung-clean, no cross-rung leak). `gen_views OK — 143 nodes`.

| node | statement | role |
|---|---|---|
| `antisym_dsum_symm_zero` | antisym `A` × symm `g` ⇒ `∑_ij A_ij g_ij = 0` (any n) | **THE atom** — graph-independent |
| `antisym_dsum_zero` | antisym `F` (ℝ-module valued) ⇒ `∑_ij F_ij = 0` | vector twin (force terms) |
| `kuramotoEnergy_antisym_eq_zero` | antisym `A` ⇒ `kuramotoEnergy A φ = 0` | energy cancellation |
| `kuramotoEnergy_eq_symPart` | `kuramotoEnergy K φ = kuramotoEnergy K⁺ φ` | only `K⁺` enters the energy |
| `kuramotoGrad_antisym_eq_zero` | antisym `A` ⇒ `kuramotoGrad A φ = 0` | force cancellation |
| `kuramotoGrad_eq_symPart` | `kuramotoGrad K φ = kuramotoGrad K⁺ φ` | **W1**: only `K⁺` exerts force |

**node_count before: 137 (HEAD `d17cbf1`). node_count after: 143 (+6).** This is the lemma that
*reproduces* ROUTING-FAILS: any content-addressed routing delegated to the settle inside `H` is
annihilated by `kuramotoGrad_eq_symPart`, on any graph, with any coupling — bipartite included. It covers
the in-ENERGY delegation class only; it does **not** explain RESONANCE-FAILS or GAUGE-FAILS
(`ERRATA_2026-07-09.md` §E5).

---

## 8. Provenance

- Vortex precedent: `papers/current/lattice_theory/lt186_schwinger_formula_from_kcloud.md:128,130` (read).
- Cancellation theorem statement, escape, scope, Clairaut mechanism: `foundation/docs/READOUT_LEDGER_2026-07-08.md:61-84, 99-105, 225-241` (read).
- Routing matrix + frozen shas: `foundation/STATE.md:59-79` (read); ROUTING-FAILS `7560544`, RESONANCE-FAILS `9d34617`, GAUGE-FAILS `f28eb39`, FLASH `5293052`, DG-FAILS `062cd39`.
- Per-site-drive cards + info-vs-criticality prior: `foundation/docs/ROUTING_IDEATION_SWARM_2026-07-08.md:55-61, 92-98, 127, 339-340` (read).
- EP identity requiring an energy: `foundation/Foundation/Rung0_Substrate/FiniteTempEP.lean:198-206` (`finiteTempEP`, read).
- Coordinate gradient form: `foundation/Foundation/Rung0_Substrate/Kuramoto.lean:36,67,69-71` (read).
- Kernel nodes: `foundation/Foundation/Rung0_Substrate/Cancellation.lean` (authored this session; `lake build` green, `gen_views` 143 nodes, blessed-three, no sorry).
- External: Fruchart, Hanai, Littlewood, Vitelli, *Non-reciprocal phase transitions*, Nature **592**, 363–369 (2021), DOI 10.1038/s41586-021-03375-9 (CARRIED; web-verified title/authors/venue/DOI this session — [nature.com](https://www.nature.com/articles/s41586-021-03375-9)).
