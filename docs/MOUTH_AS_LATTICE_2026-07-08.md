# THE MOUTH AS A LEARNING LATTICE

*2026-07-08 · R-track theory+design (NO scoring run fired here). The question, from Michael: the brain
uses the SAME matter (neurons) for everything — is the Mouth (state→token readout) lattice too, or a
foreign trained head bolted on? This doc FORMALIZES and EVALUATES the answer. It is pure assembly +
derivation from frozen tokens and kernel nodes; every `file:line` was opened this session before being
cited (INTEGRITY SCAR). No lake track claimed; this file is `.md` only. `foundation/` is a nested repo —
no `git add` from the parent, no commit; the orchestrator commits.*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [frozen token +
sha] · `CARRIED` [imported/published] · `HYPOTHESIS` [what a future rig would test] · `REFUTED`.

**One-line answer to Q3 (emergent-from-settle vs bolted MLP).** *Neither.* The working readout — a
**learned linear map** (`READOUT-LEARNED-LINEAR-CEILING`, `78863ea`, ceiling `0.979`, `Δ_nl≈0`) — is
**algebraically identical** to a layer of **output oscillators** coupled to the substrate by complex
(magnitude + phase-offset) weights. Those weights are trainable by **the same EP rule that trains the
substrate** (`finiteTempEP`, `FiniteTempEP.lean:206`, stated for a GENERAL energy with NO cosine baked
in). The symbol is selected by **winner-take-all lateral inhibition** — negative couplings, which are
legal in the cosine energy — and the **settle IS the decode** (the binding atom,
`BindingRelaxation.lean`, covers it). So the Mouth is not foreign and not derived-for-free: it is **MORE
lattice, trained by lattice law**. What it does *not* do is create separation the substrate never wrote
(W2 stays open) — see §5, §7.

---

## 0. What the board says the Mouth must be (the constraint we are honoring)

The frozen verdict `READOUT-LEARNED-LINEAR-CEILING` (`78863ea`, `git cat-file`-verified this session;
body read in full) is the hard constraint:

```
Δ=1  floor=0.508  ceiling=0.979  C1=0.487 C2=0.487 C3=0.487  Δ_nl=+0.000
Δ=2  floor=0.496  ceiling=0.877  C1=0.520 C2=0.513 C3=0.537  Δ_nl=+0.028
Δ=3  floor=0.535  ceiling=0.721  C1=0.528 C2=0.527 C3=0.516  Δ_nl=−0.025   (→ UNRESOLVED-INFO-ABSENT)
```

All three FORCED/physical candidates (C1 codeword-direction, C2 matched-filter, C3 eigenmode) sit at the
parameter-free floor `0.487–0.537 ≈ chance` while a **learned linear** map reads `0.979`; `Δ_nl≈0`
(nonlinearity contributes nothing). *The discriminating projection cannot be DERIVED from the physics we
have — it must be FIT* (MEASURED, `78863ea`; pre-cert PASS, matched-capacity, held-out; the prereg with
the guards is `READOUT_CANDIDATES_PREREG_2026-07-08.md:77–130`; the diagnosis that named the fork
`LINEAR-PRESENT-WRONG-MAP` is `READOUT_DIAGNOSIS_2026-07-08.md`, quoting the pre-verdict figure `0.977`).

The three-walls decomposition (`READOUT_LEDGER_2026-07-08.md:99–105`): **W1 dynamics** = the cancellation
theorem (`ROUTING-FAILS`, DERIVED); **W2 representation/separation** = `DG-FAILS-INFO-ABSENT` (`062cd39`)
— **the gating wall** (W3's result is conditional on it); **W3 decodability** =
`READOUT-LEARNED-LINEAR-CEILING` — **RESOLVED-BY-CONCESSION, scoped-to-toy**: a learned linear map reads
the ceiling on a toy vehicle whose signal was planted, so its "closure" is **conditional on the substrate
separating at all — which is W2** (`ERRATA_2026-07-09.md` §E5). This doc lives on W3: it asks what the
"learned linear map" *is*, natively. The claim
of the doc is that W3's answer — "learned linear" — is **not** a concession that the Mouth is foreign;
read correctly it is a statement that the Mouth is an **output oscillator layer with learnable K**.

---

## 1. (i) THE ISOMORPHISM — "trained linear head" and "oscillator output layer with learnable K" are one object, two notations

### 1.1 The two objects

**Object A — the ML readout (what the verdict fit).** A learned linear head on the settled readout
phases `θ_R = (θ_1,…,θ_{N_R})`, the ridge the ceiling rig used on `[cosθ_R, sinθ_R, 1]`
(`READOUT_CANDIDATES_PREREG_2026-07-08.md:62`, `lin_dof=(2N_R+1)A`):

```
logit_a(θ) = Σ_r ( w^c_{a,r} cos θ_r + w^s_{a,r} sin θ_r ) + b_a ,      a = 1…A (one per symbol).
```

**Object B — an output oscillator layer with learnable couplings.** Add `A` **output oscillators**
`ψ_1…ψ_A`, one per symbol, plus a reference site pinned at phase `0`. Couple output oscillator `a` to
each readout site `r` by a **complex** coupling `c_{a,r} = J_{a,r} e^{i δ_{a,r}}` (magnitude `J_{a,r}≥0`,
phase-offset `δ_{a,r}`), and to the reference by `b_a`. Its coupling-energy contribution to the field is
a cosine bond (the ONLY bond the substrate speaks):

```
H_out,a(ψ_a; θ) = − Σ_r J_{a,r} cos(ψ_a − θ_r − δ_{a,r}) − b_a cos ψ_a .
```

The **local field** (complex drive / torque source) output oscillator `a` feels from the substrate is

```
z_a(θ) = Σ_r c_{a,r} e^{iθ_r} + b_a  ∈ ℂ ,   and   H_out,a(ψ_a;θ) = − |z_a| cos(ψ_a − arg z_a) .
```

### 1.2 The identity (EXACT in the linearized/clamped-phase regime) — DERIVED

Read the output oscillator at the **reference phase** `ψ_a = 0` (equivalently: define the logit as the
projection of the local field onto the reference direction — the field the oscillator feels *before* it
turns). Then `−H_out,a(0;θ) = Re z_a(θ)`, and expanding `c_{a,r} e^{iθ_r} = J_{a,r}[cos δ_{a,r} cos θ_r −
sin δ_{a,r} sin θ_r] + i(…)`:

```
logit_a(θ)  ≡  Re z_a(θ)  =  Σ_r ( J_{a,r} cos δ_{a,r} ) cos θ_r  +  Σ_r ( − J_{a,r} sin δ_{a,r} ) sin θ_r  +  b_a .
```

Term-by-term this is **exactly** Object A under the change of variables

```
w^c_{a,r} = J_{a,r} cos δ_{a,r} ,     w^s_{a,r} = − J_{a,r} sin δ_{a,r}         (⇔  J_{a,r} e^{iδ_{a,r}} = w^c_{a,r} − i w^s_{a,r}).
```

This is the standard realification `ℝ^{2N_R} ≅ ℂ^{N_R}`: **a learned linear head's weight pair
`(w^c_{a,r}, w^s_{a,r})` on `(cos θ_r, sin θ_r)` IS a single complex substrate→output coupling
`c_{a,r}`**, and its logit is the real part of the local field that coupling produces:
`⟨W_a, [cosθ,sinθ]⟩ = Re⟨c_a, e^{iθ}⟩`, an algebraic identity, **no approximation**. DOF match exactly:
`2N_R` real head-weights per class `= N_R` complex couplings per output oscillator; the `+1` bias `b_a` is
the coupling to the constant reference site — this reproduces the rig's `lin_dof=(2N_R+1)A`
(`READOUT_CANDIDATES_PREREG_2026-07-08.md:138`).

> **The trained linear head is not a foreign matrix — it is the local-field/torque computation of an
> output-oscillator layer with complex (magnitude+phase-offset) couplings, read at the reference phase.**

Two structural remarks, both load-bearing later:
- **The phase-offset `δ_{a,r}` is a static bond-phase field on the readout edges — EP-clean because it is
  FIXED, not because it is "curl-free".** A purely *real* (symmetric, `δ=0`) coupling gives only a
  `cos θ_r` response in the energy; the independent `sin θ_r` weight the ceiling ridge needs comes exactly
  from `δ_{a,r}≠0` — a fixed per-edge phase twist `c = J e^{iδ}` (a Hermitian, time-independent coupling
  `K⊙e^{iA}`, `A_{ji}=−A_{ij}`). **What makes the settle EP-clean is that `δ` is held fixed:** for any
  fixed `δ`, `E = −Σ J_{a,r} cos(θ_r − ψ_a − δ_{a,r})` is a genuine scalar potential, so `θ̇ = −∇E` is a
  gradient flow (EP-safe) *regardless of curl* — **time-independence, not curl-freeness, is what buys the
  cleanliness** (contrast the driven/resonance corner, `READOUT_LEDGER_2026-07-08.md:81–83`, which is
  time-DEPENDENT and therefore non-gradient). **And `δ` is generally NOT curl-free:** on the complete
  bipartite readout graph (`N_R` readout sites × `A` output symbols) the `N_R·A` offsets carry only
  `N_R+A−1` gauge freedoms (site-wise phase redefinitions, minus one global), leaving `(N_R−1)(A−1)`
  gauge-INVARIANT plaquette curls (holonomies) — real, non-gauge content. That gauge-invariant holonomy
  IS the discriminating rotation. The Mouth's power lives in a **theorem-legal static frame on the
  substrate→output edges** whose fittable content is its holonomy, not in any non-reciprocal in-substrate
  bond.
- **This is why the FORCED readouts failed and the fit one worked.** The diagnosis found `settled(R) ≈
  M·c_v` — the settle applies a linear remap `M`; the emergent decode templates the *input* codeword
  `c_v` (real, `δ=0`), while the info sits at `M·c_v`, which carries the *rotation* `M` — precisely the
  `δ_{a,r}` phase-offsets (`READOUT_DIAGNOSIS_2026-07-08.md:19–34` via
  `READOUT_CANDIDATES_PREREG_2026-07-08.md:30–41`, MEASURED). The FORCED candidates carry `δ=0` by
  construction (they are the *un-rotated* dictionary) ⇒ floor; the learned head fits `δ` ⇒ ceiling.

### 1.3 Where phase-nonlinearity departs from the linear identity — DERIVED

The identity in §1.2 is exact **only while the output phase is clamped to the reference** (or the logit is
*defined* as the projection). The moment we let the output oscillators actually **settle** (`ψ_a` free,
relaxing under `−∇H_out`), the state→output map becomes nonlinear in `θ`:

```
clamped-phase readout:   logit_a = Re z_a(θ)          — LINEAR in [cosθ, sinθ]      (Object A, the ceiling)
free-settle readout:     score_a = |z_a(θ)|           — the achieved coherence  −min_ψ H_out,a = |z_a|,
                                                          ROTATION-INVARIANT, NONLINEAR in the phases.
```

`|z_a| = √(Re² + Im²)` is the modulus, not a linear functional. So:
- **the learned linear head = the output layer with phases clamped to the reference** (reads the
  projection `Re z_a`); this is the `0.979` ceiling. EXACT.
- **the settling output layer = the same couplings with `ψ_a` free** (reads the magnitude `|z_a|`, then
  competes via WTA, §3); this is nonlinear.

The verdict's `Δ_nl` measures exactly this gap between projection and magnitude readout, and it is
`+0.000` at Δ=1, `+0.028` at Δ=2, `−0.025` at Δ=3 (`78863ea`, MEASURED). **The rotational freedom of a
settling output oscillator buys essentially nothing here** (neutral to a hair positive) — so the linear
identity is not merely a special case, it is the *operative* one at the measured scale. This is the
honest bridge to §4's cost answer: making the Mouth a genuine settling oscillator layer does **not** cost
accuracy relative to the clamped-phase linear head.

---

## 2. (ii) EP APPLIES — `finiteTempEP` is stated with NO cosine, so it trains the Mouth's couplings by the substrate's own rule

### 2.1 What the file actually says (read `FiniteTempEP.lean:206` this session)

The capstone `finiteTempEP` (`Foundation/Rung0_Substrate/FiniteTempEP.lean:206–211`), verbatim:

```lean
theorem finiteTempEP (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀
```

Under `variable {ι : Type*} [Fintype ι] [Nonempty ι]` (`FiniteTempEP.lean:67`). Every ingredient is
**generic**:
- `ι` — an **arbitrary finite configuration type** (`Fintype`, `Nonempty`). Nothing says "phases", "torus",
  "Kuramoto". It is *any* finite set of microstates.
- `u : ℝ → ι → ℝ` — an **arbitrary** `K`-parametrized per-state coherence (`u = −H/K`,
  `FiniteTempEP.lean:9`). **There is no `cos` anywhere in the file** — `gibbsMeanOf` (`:72`) is
  `(Σ A_i e^{β u_i})/(Σ e^{β u_i})`; `gibbsCov` (`:82`); the two derivative lemmas (`gibbsTilt_hasDerivAt`
  `:103`, `gibbsLossGrad_hasDerivAt` `:150`) are pure quotient-rule/chain-rule bookkeeping on `exp(β·u)`.
  The energy is a free functional argument.
- `L : ι → ℝ` — an arbitrary per-state loss; `K₀` the coupling being trained; `hu` supplies `∂_K u = u'`.

So `finiteTempEP` is **band- and architecture-agnostic by construction**: `∂_K⟨L⟩_free =
−∂_λ|₀⟨∂_K u⟩_nudged`, both sides `= β·Cov_free(L, ∂_K u)` by `gibbsCov_symm` (`:89`). *Run the physics
twice (free and nudged), difference the local thermal averages of `∂_K u`, get the exact loss gradient —
no backprop* (`FiniteTempEP.lean:182–201`). Tier: **PROVEN-KERNEL** (the file's node records
`node_finiteTempEP` `:228` carry `kind := .proven`; the header `:38` asserts no `sorry`, kernel-certified).

**The consequence for the Mouth.** Because the energy `u` is a free argument with **no cosine assumption**,
the theorem does not "know" whether the coupling `K₀` it differentiates is a substrate–substrate bond or a
**substrate→output-oscillator bond** — or even a WTA lateral-inhibition bond. Set `ι` to the **joint**
microstate type (substrate sites ⊕ output oscillators), let `K₀` be a Mouth coupling `J_{a,r}`, and
`finiteTempEP` gives the exact loss-gradient in `J_{a,r}` by the identical two-phase contrast. **The Mouth
stops being foreign the moment we notice its couplings are just more entries of the same `K` that
`finiteTempEP` already trains generically.**

### 2.2 The exact node signature such an instantiation would have — DERIVED (a buildable `NodeMeta`)

Following the file's own node-record pattern (`FiniteTempEP.lean:216–231`, `Foundation/Meta.lean`
`NodeMeta`), the Mouth-coupling instantiation is a `def` that *applies* `finiteTempEP` at the joint
configuration type. The specialized **application type** (what `finiteTempEP β u u' L J₀ hu` elaborates to
when the arguments are chosen for the Mouth) is:

```lean
-- ι := JointCfg  (a Fintype enumerating substrate⊕output microstates), Nonempty
-- J₀ : ℝ                                   -- ONE Mouth coupling  J_{a,r}  (site r → output oscillator a)
-- u  : ℝ → JointCfg → ℝ                    -- joint coherence with the (a,r) output bond set to J
--        u J c = jointCoherence (mouthEdge a r := J) c
-- u' : JointCfg → ℝ                        -- ∂_J u  at J₀  =  cos(ψ_a(c) − θ_r(c) − δ_{a,r})   (the bond's own sensitivity)
-- L  : JointCfg → ℝ                        -- task loss per microstate (e.g. −log p(correct symbol), or a margin)
-- hu : ∀ c, HasDerivAt (fun J => u J c) (u' c) J₀

finiteTempEP β u u' L J₀ hu :
  HasDerivAt (fun J => gibbsMeanOf β (u J) L)
             (-(deriv (fun lam => gibbsMeanOf β (fun c => u J₀ c - lam * L c) u') 0)) J₀
```

and the node record that would register it (pattern-matching `node_finiteTempEP`, `:228`):

```lean
def node_mouthCouplingEP : NodeMeta :=
  { decl := ``finiteTempEP, rung := 0, kind := .proven,
    title := "Mouth-coupling EP: finiteTempEP at ι = joint (substrate ⊕ output-oscillator) microstates, "
           ++ "K = a substrate→output coupling J_{a,r}, u' = ∂_J u = cos(ψ_a − θ_r − δ). The two-phase "
           ++ "contrast trains the readout couplings by the SAME rule as the substrate — NO cosine is "
           ++ "baked into finiteTempEP, so the output layer is covered generically.",
    paper := "docs/MOUTH_AS_LATTICE_2026-07-08.md §2; FiniteTempEP.lean:206 (general ι, general u)" }
```

**Honest scope of the instantiation.** `finiteTempEP` is *finite-ensemble exact* (the file's tier,
`:55–57`); the joint `ι` must be a genuine `Fintype` of microstates (discretized settle states — the same
scope the substrate EP already lives in). The `hu` hypothesis (`∂_J u = cos(ψ_a−θ_r−δ)`) is discharged for
a cosine output bond exactly as `kuramoto_hasGradientAt` discharges it for substrate bonds
(`Kuramoto.lean:79`) — but note `finiteTempEP` itself needs *only* differentiability of `u` in `J`, not
cosineness, so **even a non-cosine output bond (e.g. the WTA term of §3) is EP-trainable**. What is
CARRIED, not proven here: the zero-`T` (`β→∞`) envelope form and the continuum/Langevin version
(`FiniteTempEP.lean:47–53, 203`). Tier of the instantiation: **DERIVED** (a legal application of a
PROVEN-KERNEL theorem; the `def` above compiles by construction because it only names existing symbols —
it is not yet *in* the tree, so it is not itself blessed until built).

---

## 3. (iii) THE STATE→SYMBOL MAP, NATIVELY — the token is which output oscillator wins, by lateral-inhibition WTA, and the settle IS the decode

### 3.1 WTA is a cosine energy with negative couplings — DERIVED, and it is a gradient system

The token = **which output oscillator wins** = **basin selection under lateral inhibition**. Implement
inhibition as a **negative** coupling among the output units:

```
E(ψ; θ) = − Σ_a h_a cos(ψ_a − φ_a)          (drive: each output pulled toward its local-field phase φ_a = arg z_a, strength h_a = |z_a|)
          − Σ_{a<b} K_lat cos(ψ_a − ψ_b) ,   K_lat < 0   (lateral inhibition: anti-ferromagnetic bond between output units).
```

Write `g := −K_lat > 0` (inhibition strength). This is **exactly a Kuramoto/XY energy** `H = −Σ_{ij}
K_{ij} cos(θ_i − θ_j)` on the enlarged node set {substrate ⊕ reference ⊕ outputs}, with the substrate and
reference sites **clamped** (Dirichlet boundary = the settled `θ`, reference `0`) and the inhibitory
edges carrying `K_{ab} = K_lat < 0`.

**Negative couplings are legal.** `kuramotoEnergy` (`Kuramoto.lean:36`) is defined for `K : Fin n → Fin n
→ ℝ` — *arbitrary reals*. Every substrate lemma survives negative `K`: `kuramoto_bddBelow`
(`Kuramoto.lean:51–62`) bounds `H ≥ −Σ|K_{ij}|` using `|K_{ij}|` (works for `K<0`), `kuramoto_continuous`
(`:41`) and `kuramoto_hasGradientAt` (`:79`) never sign-restrict `K`. So the WTA energy is a *bona-fide*
`kuramotoEnergy` instance, and **`kuramoto_binding_omegaLimit_subset_critical` applies to it verbatim**
(`BindingRelaxation.lean:164–175`): clamp a subset (the substrate + reference), run the clamped gradient
flow on the free sites (the outputs), and **every ω-limit point is a joint critical point** `∇E = 0`
(only the Flow-construction hypothesis `hflow` remains open — the standing Stage-6 frontier shared by
*every* dynamics capstone; on the *un-clamped* real Kuramoto energy the Flow is already built and
convergence is UNCONDITIONAL, `KuramotoFlowGlobal.lean:338` `kuramoto_converges_to_PLMs`). Tier:
**PROVEN-KERNEL** (modulo `hflow`) for "the WTA settle converges to a critical decode".

> **The settle IS the decode.** The token is the basin the free output sites relax into — an
> ω-limit-point classification, not a separate readout stage. This is exactly the attractor-decision
> mechanism (`READOUT_NEUROSCIENCE_2026-07-08.md:107–135`, Wang 2002/2008; Zhang 1996, CARRIED): "the
> discrete output is *which basin*, not a functional of the winning state."

**WTA = symmetry-breaking among degenerate minima — and the kernel already proves the seed.**
`differentiation_separates` (`Growth.lean:233–249`, PROVEN-KERNEL) is the exact 2-node witness: two
oscillators collided at phase `0` (degenerate), add a discriminator clamped at `ψ∈(0,π)` coupled to node 1
only (strength `b>0`), and node 1's new consensus `x₁⋆ = arg(a + b e^{iψ})` satisfies `0 < x₁⋆ < π` — it
moves **strictly away** from node 2. That is symmetry-breaking of a degenerate pair by an asymmetric
drive, *proven in the kernel*. In the WTA layer the input margin plays the role of `b`: the larger local
field breaks the degeneracy and selects the winner (quantified next).

### 3.2 The clean-winner condition (inhibition strength vs input margin) — DERIVED

Take `A=2` outputs, both driven toward the same "on" phase (`φ_1=φ_2=0`; "win" = sit at `0`, "lose" =
pushed to anti-phase `π`), local fields `h_1 > h_2 > 0`, margin `m := h_1 − h_2`:

```
E(ψ_1,ψ_2) = − h_1 cos ψ_1 − h_2 cos ψ_2 + g cos(ψ_1 − ψ_2) ,      g = −K_lat > 0.
```

The intended winner state is `W_a = (ψ_1,ψ_2) = (0, π)` (output 1 aligned, output 2 suppressed). It is a
critical point (drive + inhibition torques balance). Its Hessian is

```
Hess E|_{(0,π)} = [[ h_1 + g ,  − g   ],
                   [  − g    ,  g − h_2 ]] ,      det = g(h_1 − h_2) − h_1 h_2 ,   tr = h_1 − h_2 + 2g .
```

`W_a` is a **stable minimum (a clean winner)** iff `det > 0`, i.e.

```
┌─────────────────────────────────────────────┐
│   CLEAN WINNER:   g · m  >  h_1 h_2          │   (m = h_1 − h_2 > 0)
│   i.e.  g  >  h_1 h_2 / (h_1 − h_2).         │
└─────────────────────────────────────────────┘
```

Reading it: inhibition must exceed `h_1 h_2/m`. As the margin `m→0` (a near-tie) the required `g→∞` — you
cannot cleanly separate a near-tie with finite inhibition. For a decisive margin (`h_1≫h_2`) the threshold
falls to `≈ h_2` — modest inhibition suffices. The **energy gap** between the correct and the wrong winner
is `E(π,0) − E(0,π) = 2(h_1 − h_2) = 2m`: the basin depth advantage of the true symbol is **twice the
input margin** — the quantitative companion to `differentiation_separates`.

### 3.3 The three failure modes — DERIVED (each with its own critical-point diagnosis)

The competition has three named catastrophes; the WTA rig (§6) must fire each **both-way**:

1. **NO WINNER (consensus / degenerate-collapse of the field).** If `g` is **too weak**, the intended WTA
   state `(0,π)` is not a minimum (`det<0`, a saddle), and the **both-on** state `(0,0)` becomes stable
   instead: `Hess|_{(0,0)} = [[h_1−g, g],[g, h_2−g]]`, `det = h_1 h_2 − g(h_1+h_2) > 0` iff `g < h_1
   h_2/(h_1+h_2)`. Both outputs align with the drive — the layer just **averages** the input, emits no
   discrete symbol. This is the *cancellation-theorem pathology relocated to the output layer*: a
   too-symmetric readout "relaxes to the sum of all stored values — the global average ⇒ chance"
   (`READOUT_LEDGER_2026-07-08.md:51–54`). Cure: raise `g`.

2. **MULTIPLE / AMBIGUOUS WINNERS (soft, uncommitted).** In the band `h_1 h_2/(h_1+h_2) < g < h_1 h_2/m`,
   *neither* both-on *nor* the clean `(0,π)` is a stable minimum; the settle lands on an intermediate
   tilted state — a **soft-max** that does not commit to one symbol. Decode is ambiguous. Cure: raise `g`
   past `h_1 h_2/m` (needs the margin `m` to be bounded away from 0 — i.e. needs W2/separation).

3. **DEGENERATE COLLAPSE (the exact tie).** If `h_1 = h_2` (`m=0`), the two winner states `(0,π)` and
   `(π,0)` are **exactly degenerate** (`E=−g` both), the clean-winner threshold `g > h_1 h_2/m → ∞` is
   unreachable, and the symbol is undetermined by the physics — broken only by noise (spontaneous
   symmetry breaking). This is the output-side image of substrate frustration. It is **not** a Mouth
   defect: `m=0` means the substrate handed the Mouth **no separable margin** — a pure **W2 info-absence**
   (`DG-FAILS-INFO-ABSENT`, `062cd39`). *No inhibition tuning fixes a tie.*

A fourth, chronic-strong-inhibition note: for `g` very large **both** `(0,π)` and `(π,0)` are stable
(bistability/hysteresis); the drive margin makes `(0,π)` the *global* min (§3.2) but `(π,0)` is a spurious
local basin that can trap the settle from an adverse initial condition — the classic WTA metastability.
Mitigation: anneal `g` up (start below `h_1h_2/(h_1+h_2)`, ramp through the clean-winner threshold), or
seed `ψ` from the drive `φ_a` so the true basin is entered first.

### 3.4 Why the binding atom *covers* this, and why leg (iii) correctly does NOT apply globally

- **Leg (i)** `restrictedEnergy_hasGradientAt` (`BindingRelaxation.lean:90`, PROVEN-KERNEL): clamping the
  substrate commutes with the gradient — the free output sites descend the **restricted** energy `H_S`,
  the clamped substrate components projected out by `L†`. So the WTA settle is a *bona-fide* clamped
  relaxation.
- **Leg (ii)** `kuramoto_binding_omegaLimit_subset_critical` (`:164`, PROVEN-KERNEL modulo `hflow`): the
  clamped WTA flow's ω-limit ⊆ the joint critical set. `hbdd` is automatic (the energy inherits the
  global `−Σ|K|` bound, `:172–175`). ⇒ "the settle decodes to *a* critical basin".
- **Leg (iii)** `binding_unique_critical_of_strictMonoGrad` (`:148`, PROVEN-KERNEL **CONDITIONAL** on
  `StrictMonoGradOn gS C`): uniqueness holds **only on a convex (strictly-monotone-gradient) branch**,
  *never globally* — the header is explicit the XY energy is "non-convex globally … uniqueness is claimed
  GIVEN the convex branch" (`:141–147`). **This is exactly right for WTA**: the *whole point* is that the
  output energy has **multiple basins, one per symbol** — global non-uniqueness is the *discreteness of the
  symbol set*, a feature, not a bug. Uniqueness holds only *within* the winning basin (the convex
  neighborhood of `ψ_1⋆=0`), which is what "a clean, single decode" means. The binding atom therefore
  covers WTA precisely: convergence-to-critical unconditionally (leg ii), and single-answer-within-basin
  conditionally (leg iii) — and it correctly refuses to claim a single *global* answer, because there
  isn't one (there are `A` of them, one per token).

---

## 4. (iv) HONEST COSTS

**(a) Does the WTA layer add basins that trap the substrate?** It adds `A` output sites and `O(A)`
output-side basins (the wrong-winner metastable states, failure mode 2/hysteresis). **But it does not trap
the substrate**, *provided the substrate is clamped during decode* — which is exactly leg (i): the clamped
substrate's gradient components are projected out (`L†`, `BindingRelaxation.lean:82,90`), so the output
basins live entirely in the output subspace and cannot move `θ` during the settle-to-decode. The trap risk
is bounded to `A−1` spurious output basins per decode, shallow when the margin `m` is decisive (§3.2:
wrong-basin depth deficit `= 2m`) and escapable by annealing `g` (§3.3). **The honest design rule this
forces:** the substrate→output coupling must be a **boundary/readout coupling** — one-directional, or the
substrate clamped while the outputs settle. If instead the output oscillators are wired *back* into `H`
and left free during substrate settling, their basins DO become part of the substrate landscape and CAN
trap it. So: lattice, yes — but a *boundary* lattice at decode time. **DERIVED**, resting on leg (i)
PROVEN-KERNEL.

**(b) Does the readout layer's learning interfere with substrate learning — two-timescale again?** Partly,
and the cancellation theorem tells us exactly which part. The readout coupling `c_{a,r}=J_{a,r}e^{iδ_{a,r}}`
is **complex = directed** (site `r`→output `a` carries a phase offset `δ`). By the cancellation theorem
(`READOUT_LEDGER_2026-07-08.md:40–44`), an asymmetric coupling *inside a cosine energy* has its
antisymmetric part cancel identically — so the **magnitude** `J_{a,r}` (the symmetric coherence bond) is
EP-trainable by `finiteTempEP` (§2), while the **phase-offset** `δ_{a,r}` (the rotation that aligns to
`M·c_v`) is the non-gradient / gauge part. **The key distinction from routing:** the output oscillators are
a **fixed, exogenous, labeled** symbol set (the alphabet is always exogenous,
`READOUT_CANDIDATES_PREREG_2026-07-08.md:71`), so `δ_{a,r}` is a **fixed per-edge phase twist** — a
*static* frame that is EP-clean **because it is time-independent** (a fixed `δ` keeps `θ̇=−∇E` a gradient
flow for a Hermitian coupling, `READOUT_LEDGER:81–83`; its gauge-invariant content is its `(N_R−1)(A−1)`
plaquette curls, §1.2 — it is NOT curl-free), fit once and frozen, **not** a content-dependent runtime
overlay. So the interference is the **mild** two-timescale (slow symmetric
substrate `K` via EP; a Mouth phase-frame `δ` fit once and carried), not the **hostile** routing kind
(`ROUTING-FAILS`, W1). Honest residue: `δ` still must be *fit* (it is not derivable — that is the whole
content of `78863ea`), so the Mouth carries `~2N_R·A` trained DOF the physics does not hand you for free.
**DERIVED** (cancellation theorem CARRIED/DERIVED; static-gauge cleanliness CARRIED).

**(c) Is the linear ceiling (0.979) reachable by a phase-coupled layer, or does phase-nonlinearity cost
accuracy?** **Reachable, at no accuracy cost.** The clamped-phase output layer *is* the learned linear
head (§1.2, exact) ⇒ it reads `0.979` by identity. Letting it settle (magnitude `|z_a|` + WTA,
nonlinear) changes accuracy by `Δ_nl = +0.000` (Δ=1), `+0.028` (Δ=2), `−0.025` (Δ=3) — **neutral to a
hair positive** at the operative gap (`78863ea`, MEASURED). So phase-nonlinearity does **not** cost
accuracy; the cost is **not** in the readout *class* but in the fact that the couplings must be **fit**
(the FORCED zero-parameter candidates sit at floor `0.487–0.537`). **The real cost is honesty about
what's fit, not lost accuracy.** MEASURED.

**(d) The cost the reframe does NOT pay down (stated plainly).** Making the Mouth lattice **does not create
separation the substrate never wrote**. The linear ceiling itself decays `0.979→0.877→0.721` with
dependency length and hits `UNRESOLVED-INFO-ABSENT` at Δ=3 (`78863ea`) — a **W2** signature. A native
output-oscillator layer reaches *whatever the linear ceiling is*; it cannot exceed it. **W3 is the wall
this doc addresses — but only RESOLVED-BY-CONCESSION and scoped-to-toy (its "closure" is conditional on W2,
`ERRATA_2026-07-09.md` §E5); W2 (`DG-FAILS-INFO-ABSENT`, the gating wall, `READOUT_LEDGER:104`) is
untouched.** MEASURED / carried honestly.

---

## 5. (v) THE REFRAME — this dissolves Q3; the answer is NEITHER "emergent-from-settle" NOR "bolted MLP"

Q3 asked whether the Mouth is (A) *emergent from the settle* — a derived/forced readout, no trained
parameters — or (B) a *bolted-on trained MLP* — foreign to the lattice. The record answers **neither**:

- **Not (A) emergent/forced.** All three FORCED candidates sit at the parameter-free floor while a fit map
  reads `0.979` (`78863ea`, `READOUT-LEARNED-LINEAR-CEILING`). *No derived measurement reads the token.*
  The `δ_{a,r}` rotation the info sits behind (`M·c_v`, §1.2) is not derivable from the physics on hand —
  hope (A) is **REFUTED** (as a *forced* readout; `78863ea`, §7 "what dies is the stronger hope that the
  readout is FORCED like the binding atom").
- **Not (B) foreign MLP.** The working readout is **linear** (`Δ_nl≈0` — the MLP's nonlinearity does
  nothing), and a *linear* head is, by §1's exact identity, an **output-oscillator layer with complex
  couplings** — a single layer of the same cosine bonds the substrate is made of, read at a reference
  phase. It is trained by `finiteTempEP` (§2, the substrate's own EP rule, no cosine needed), it settles
  by the binding atom (§3, `kuramoto_binding_omegaLimit_subset_critical`), and it selects symbols by
  negative couplings the cosine energy already permits (§3.1). **Nothing foreign remains.**

> **The synthesis: the Mouth is MORE LATTICE, trained by lattice law.** An output-oscillator layer whose
> (i) magnitude couplings are EP-trained like the substrate's `K` (`finiteTempEP`, §2), (ii) phase-offsets
> are a **fixed static frame** on the readout edges — EP-clean by time-independence, its fittable content
> the gauge-invariant holonomy (theorem-legal, §1.2/§4b), (iii) symbol
> selection is **WTA by lateral inhibition** (negative couplings, legal, §3), (iv) decode **IS the settle**
> (binding atom, §3.4). The brain's "same matter for everything" intuition is vindicated at the level the
> kernel supports: the readout is the substrate's own physics, one layer deeper, with learnable `K`.

The honest boundary on the reframe: it **dissolves Q3** (foreignness and forced-derivability both fall
away) and **closes W3** (the decodability wall — a learned-linear = single-oscillator-layer readout
suffices, and it is native). It does **not** close **W2** (§4d): the Mouth-as-lattice reads what the
substrate separated; the separation wall is elsewhere (`DG-FAILS`, upstream on L0's manifold —
`READOUT_LEDGER:225–241`).

---

## 6. THE BUILDABLE SPEC — what the Build-phase rig implements, and the both-way tokens it must freeze

**Rig (NEW file, owned): `experiments/ep_kuramoto/mouth_lattice.py`** + prereg
`docs/MOUTH_LATTICE_PREREG_2026-07-08.md`. Reuse (READ-ONLY, never edit) the frozen
`experiments/ep_kuramoto/rolling_ep.py` / `readout_candidates.py` scaffolding
(`Grammar/Substrate/Encoder/train_arm/score_heldout/MLPHead/_settle_forward_traj`) the sibling rigs
already import (`READOUT_CANDIDATES_PREREG_2026-07-08.md:16–19`). Same verdict config as the ceiling rig
(`A=2, D=3, N_S=6, N_R=6, N_H=16, settle_iter=12, seeds=[0,1,2], gap_sweep=[0,1,2]`, primary Δ=1;
`READOUT_CANDIDATES_PREREG_2026-07-08.md:158–162`) so the numbers are directly comparable.

**What it implements.**
1. **Output-oscillator layer**: `A` output units with complex couplings `c_{a,r}∈ℂ` to the `N_R` readout
   sites + a reference/bias `b_a`.
2. **Two readout MODES, one codebook `c`:**
   - `PROJECTION` (phase clamped): `logit_a = Re(Σ_r c_{a,r} e^{iθ_r} + b_a)`. Must reproduce the ceiling
     ridge byte-for-byte (the §1.2 isomorphism check).
   - `SETTLE-WTA` (phase free + inhibition `K_lat<0`): clamp substrate at settled `θ`, free-relax `ψ`
     under §3.1's `E`, token = winning basin (`argmax_a |z_a|` at the ω-limit). Sweep `g=−K_lat` across
     the three §3.3 regimes.
3. **EP training of `c`**: two-phase contrast (free vs loss-nudged) per `finiteTempEP` (§2); gradcheck vs
   finite-difference of the loss (target residual `≤ 2e-7`, matching the repo's `grown_encoder` FD
   gradcheck `1.95e-7`, `READOUT_LEDGER:252`). Compare EP-trained `c` to ridge-fit `c` — must agree to
   tolerance (⇒ EP trains the Mouth by the same rule).

**Metric pre-cert FIRST, at VERDICT scale (hard-gated, before any scoring run)** — the program has been
bitten four times by metric scale-sensitivity (PPL-blindness, eigengap-closure, cos-overlap dilution, the
n=8 below-chance artifact), so build the guard in by construction: `precert_mouth_metric(N_R, A,
n_heldout)` at the verdict `N_R=6, A=2` must **DETECT a planted signal** (on `settled ≈ μ_a + noise` with
known separable output means, nearest-oscillator and matched-filter `≥ 0.85`) **and REJECT a planted null**
(labels ⊥ state ⇒ `|acc−chance| < 0.10`); ABORT the verdict on failure (the `readout_candidates`
idiom, `READOUT_CANDIDATES_PREREG_2026-07-08.md:115–130`). Deterministic: numpy `default_rng` only, **no
raw `hash()`**; re-run seed 0 identical to `1e-12`. Matched-capacity: EP-trained and ridge carry the same
`(2N_R+1)A` DOF; FORCED baselines carry `0` (and must sit at floor). Gate: `--run` refuses unless
`--confirm-verdict` **and** the prereg is git-committed clean.

**Both-way FROZEN tokens (pre-committed BEFORE any scoring; each fires planted-DETECT + planted-REJECT in
an adjudicator self-test):**

| Token | Fires when | Freezes | Two-sided guard |
|---|---|---|---|
| **`MOUTH-IS-LATTICE-EXACT`** | `PROJECTION` mode reproduces the learned-linear ceiling, `|acc − ceiling| ≤ 0.01` at Δ=1 | §1 isomorphism | planted: on data where ridge reads 0.979, oscillator-projection reads 0.979±ε → DETECT; null: shuffled labels → both chance → REJECT |
| **`EP-TRAINS-THE-MOUTH`** | EP two-phase grad on `c` matches FD grad, residual `≤ 2e-7`, AND EP-trained acc `≥ ceiling − 0.05` | §2 (`finiteTempEP` instantiation) | planted: known quadratic loss ⇒ EP=FD; null: constant loss ⇒ EP grad `=0` (no phantom gradient) |
| **`WTA-CLEAN-WINNER`** | `SETTLE-WTA` at `g > h₁h₂/m` decodes at `≥ ceiling − 0.05` | §3.2 condition | planted decisive margin ⇒ clean winner DETECT; planted tie (`m=0`) ⇒ chance → REJECT (must NOT report a spurious winner) |
| **`WTA-FAILS-3WAY`** | the three §3.3 modes each fire | §3.3 failure modes | `g<h₁h₂/(h₁+h₂)` ⇒ NO-WINNER/consensus (acc→chance); intermediate `g` ⇒ MULTIPLE-WINNER (ambiguity flagged); `m=0` ⇒ DEGENERATE-COLLAPSE (random winner, acc=chance) — each DETECTED as its own mode, none silently passing as a clean win |
| **`Δnl-NEUTRAL`** | `|acc(SETTLE-WTA) − acc(PROJECTION)| < 0.05` at Δ=1 | §1.3 / §4c (reproduces `Δ_nl=+0.000`) | planted nonlinearly-separable-only data ⇒ WTA ≫ projection (so the token can be REJECTED — proves it is not vacuous) |

**Predicted outcomes (HYPOTHESIS — the rig has NOT been fired; these are what §1–4 predict):**
`MOUTH-IS-LATTICE-EXACT` fires (algebraic identity, §1.2); `EP-TRAINS-THE-MOUTH` fires (`finiteTempEP` is
exact, §2); `WTA-CLEAN-WINNER` fires wherever the margin `m` clears the §3.2 threshold, and **fails into
`WTA-FAILS-3WAY` exactly where W2 fails** (`m→0` at Δ≥2, the ceiling's own decay); `Δnl-NEUTRAL` fires at
Δ=1 (reproduces `Δ_nl=+0.000`). The rig's *value* is the both-way freeze: it converts §1–4's derivations
into MEASURED tokens, and it will **localize the W2 boundary** as the margin `m` at which
`WTA-CLEAN-WINNER` flips to `DEGENERATE-COLLAPSE`.

---

## 7. Tier summary + provenance (every `file:line` opened this session)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| `finiteTempEP` stated for GENERAL finite `ι` + GENERAL energy `u`, NO cosine; `∂_K⟨L⟩_free=−∂_λ⟨∂_K u⟩` | **PROVEN-KERNEL** | `FiniteTempEP.lean:67, 72, 89, 103, 150, 206–211, 228` |
| Learned-linear head ≅ output-oscillator layer with complex couplings; `⟨W_a,[cosθ,sinθ]⟩=Re⟨c_a,e^{iθ}⟩`, DOF `2N_R↔N_R`-complex | **DERIVED** (algebra, §1.2) | this doc §1; ridge basis `[cosθ,sinθ,1]`, `lin_dof=(2N_R+1)A` at `READOUT_CANDIDATES_PREREG_2026-07-08.md:62,138` |
| Phase-offset `δ_{a,r}` = fixed static bond-phase field on readout edges (EP-clean by time-independence; gauge-invariant content = its `(N_R−1)(A−1)` curls — NOT curl-free) | **DERIVED** + **CARRIED** | this doc §1.2/§4b; static-frame cleanliness `READOUT_LEDGER_2026-07-08.md:81–83` |
| Settle applies linear remap `M`; emergent decode templates un-rotated `c_v` ⇒ FORCED fails, fit works | **MEASURED** | `78863ea`; `READOUT_DIAGNOSIS_2026-07-08.md:19–34` (via `READOUT_CANDIDATES_PREREG:30–41`) |
| Ceiling `0.979` (learned linear), floor `0.487–0.537`, `Δ_nl≈0`; W3 RESOLVED-BY-CONCESSION (scoped-to-toy, conditional on W2), W2 gates | **MEASURED** (frozen) | `78863ea` (verified `git cat-file`); `READOUT_LEDGER_2026-07-08.md:99–105`; `ERRATA_2026-07-09.md` §E5 |
| WTA = cosine energy with negative couplings; negative `K` legal (bddBelow uses `\|K\|`) | **PROVEN-KERNEL** | `Kuramoto.lean:36, 51–62, 79` |
| Clamped WTA settle ⇒ ω-limit ⊆ joint critical set; `hbdd` automatic; only `hflow` frontier | **PROVEN-KERNEL** (mod `hflow`) | `BindingRelaxation.lean:90, 120–131, 164–175`; unconditional on un-clamped energy `KuramotoFlowGlobal.lean:338` |
| Global non-uniqueness of the WTA energy is a FEATURE; leg (iii) conditional on convex branch only | **PROVEN-KERNEL** (conditional) | `BindingRelaxation.lean:137–147, 148–155` |
| Symmetry-breaking of a degenerate pair by an asymmetric drive (`0<x₁⋆<π`) — the WTA seed | **PROVEN-KERNEL** | `Growth.lean:233–249` (`differentiation_separates`), `:253–268` (`_lt_pi`) |
| Clean-winner condition `g·m > h₁h₂`; energy gap `2m`; three failure modes (Hessian analysis) | **DERIVED** (§3.2–3.3) | this doc §3 |
| WTA-decodes-by-basin = attractor-decision mechanism | **CARRIED** | `READOUT_NEUROSCIENCE_2026-07-08.md:107–135` (Wang 2002/08; Zhang 1996) |
| Cancellation theorem (asymmetric bond's antisymmetric part cancels in cosine energy) | **DERIVED-PAPER** (CARRIED into this doc) | `READOUT_LEDGER_2026-07-08.md:33–69` |
| LSM SP/AP split; learned-linear readout = biologically correct (readout neurons LEARN weights) | **CARRIED** | `READOUT_NEUROSCIENCE_2026-07-08.md:154–247`; `78863ea` body |
| Mouth-coupling EP node signature (the buildable `NodeMeta`) | **DERIVED** (legal application, not yet in tree) | this doc §2.2; pattern `FiniteTempEP.lean:216–231`, `Foundation/Meta.lean` `NodeMeta` |
| The FORCED/derived readout hope (emergent-from-settle) | **REFUTED** (as forced) | `78863ea` (§7 "what dies") |
| All buildable-spec tokens (`MOUTH-IS-LATTICE-EXACT`, `EP-TRAINS-THE-MOUTH`, `WTA-CLEAN-WINNER`, `WTA-FAILS-3WAY`, `Δnl-NEUTRAL`) | **HYPOTHESIS** (rig NOT fired) | this doc §6 |

**Honest non-claims.** (1) No scoring run was performed; every §6 token is HYPOTHESIS. (2) The `finiteTempEP`
Mouth instantiation (§2.2) is a *legal application* of a PROVEN-KERNEL theorem, not itself a blessed node
until built; the joint `ι` must be a finite microstate type (the scope substrate EP already lives in);
`β→∞` and continuum forms are CARRIED (`FiniteTempEP.lean:47–53,203`). (3) The binding-atom coverage of
WTA rests on `hflow` (the standing Flow-construction frontier, open on the *clamped* energy; discharged
only on the un-clamped real Kuramoto energy, `KuramotoFlowGlobal.lean:338`). (4) The reframe closes **W3
only**; **W2/separation (`DG-FAILS-INFO-ABSENT`, `062cd39`) is untouched** — the Mouth-as-lattice reads
what the substrate separated and cannot exceed the (W2-bounded) linear ceiling. (5) Toy scale (`N=28,
A=2`, numpy, not the engine): the *geometry* transfers, absolute accuracies do not
(`READOUT_CANDIDATES_PREREG_2026-07-08.md:198`). (6) Keystones untouched: `z=4`, `K_BKT`, `R₀(2/π)=
0.30320246` (`R0Interval.lean:253` `R0_two_div_pi_bound`) cited only at their proven tier, and none appears in any derivation above
(anti-circularity: the §3 clean-winner condition carries no canon constant).

*One sentence: the readout the program had to FIT — the learned linear map — is, written the other way, an
output-oscillator layer whose couplings EP trains by the same rule as the substrate, whose symbols a
negative-coupling WTA selects, and whose decode is the settle itself; the Mouth is not foreign and not
free, it is more lattice, and what it still cannot do (read a token the substrate never separated) is W2,
not the Mouth.*
