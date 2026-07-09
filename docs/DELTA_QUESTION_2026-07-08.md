# THE δ QUESTION — is the phase-offset δ EP-trainable, or does the Mouth need a second learning law?

*2026-07-08 · Track D (adversarial). The single sharpest question on the board: the Mouth track claimed
"the phase-offset `δ` is OUTSIDE EP by the cancellation theorem — only the symmetric part enters"
(`Mouth.lean:20–22`; `MOUTH_AS_LATTICE_2026-07-08.md §4b`). This doc VERIFIES OR REFUTES that claim from
first principles — it does not rubber-stamp it. Deliverable owns one NEW file
(`experiments/ep_kuramoto/delta_ep_check.py`); the Mouth rig files and Lean nodes are treated READ-ONLY
(a fix-agent is concurrently editing them). Every `file:line` was opened against the working tree this
session before being cited (INTEGRITY SCAR). `foundation/` is a NESTED repo — no `git add` from the
parent, no commit; the orchestrator commits.*

**Tiers (never rounded up).** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra shown here] · `MEASURED` [this session's
deterministic check] · `CARRIED` · `HYPOTHESIS` · `REFUTED`.

---

## VERDICT (branch (a) — the claim is REFUTED; δ IS EP-trainable)

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│  "δ is OUTSIDE EP by the cancellation theorem"  —  REFUTED.                                 │
│                                                                                            │
│  δ enters the readout energy differentiably (∂_δ u = J·sin(ψ_a−θ_r−δ) ≠ 0), so             │
│  finiteTempEP (FiniteTempEP.lean:206) — stated for a GENERAL energy with NO cosine and     │
│  hu (differentiability) its only real hypothesis — applies to the parameter δ EXACTLY as    │
│  it applies to the magnitude J.  The two-phase contrast trains δ by the SAME rule.          │
│                                                                                            │
│  The cancellation theorem does NOT bite on δ:  it annihilates the ANTISYMMETRIC part of a   │
│  REAL scalar weight on the EVEN channel cos(φ_i−φ_j).  A Hermitian phase twist J·e^{iδ}     │
│  lands entirely on the two SURVIVING channels (symmetric-cos + antisymmetric-sin).          │
│  The lemma was MIS-APPLIED: it was pointed at a Hermitian gauge twist, whose object is a    │
│  gradient, not at the non-reciprocal directed coupling the lemma actually kills.            │
│                                                                                            │
│  CONSEQUENCE: the "something else" DISSOLVES.  Both J and δ of every readout coupling       │
│  train by the one finiteTempEP rule.  The Mouth is 100% lattice-law — ONE learning law.     │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

This upgrades the Mouth result: not "magnitude free, phase carried" but "the whole complex readout
coupling `c = J·e^{iδ}` is EP-trained by the substrate's own rule." The referee's punch — *"a fixed `δ`
keeps `θ̇=−∇E` a gradient flow regardless of curl"* — is not a threat to this; it is the reason it holds.

---

## 1. The claim, stated exactly (both-way freeze of what is under test)

Two live statements of the claim on disk, verbatim:

- **`Mouth.lean:19–22`** (the Lean scope note under `T2 — EP-ENERGY-GENERAL`): *"HONEST SCOPE … FREE for
  the MAGNITUDE coupling … the phase-offset δ is OUTSIDE EP (cancellation theorem / GAP 1) … `finiteTempEP`
  covers the static gradient identity, no more."* Echoed in `node_mouthCouplingEP_affine`'s `paper` field
  (`Mouth.lean:164`): *"HONEST scope: magnitude only (δ outside EP / GAP 1)."*
- **`MOUTH_AS_LATTICE_2026-07-08.md §4b`** (`:386–391`, current disk): *"the readout coupling
  `c_{a,r}=J_{a,r}e^{iδ_{a,r}}` is complex = directed … By the cancellation theorem … an asymmetric coupling
  inside a cosine energy has its antisymmetric part cancel identically — so the magnitude `J_{a,r}` … is
  EP-trainable … while the phase-offset `δ_{a,r}` … is the non-gradient / gauge part."*

**The counter-analysis under test (adopted verbatim as the thing to prove or break).** `E = −Σ_{a,r}
J_{a,r} cos(ψ_a − θ_r − δ_{a,r})` has `∂E/∂δ_{a,r} = −J_{a,r} sin(ψ_a − θ_r − δ_{a,r})` — a perfectly good,
generically nonzero derivative. `finiteTempEP` (`FiniteTempEP.lean:206`) is stated for a general energy `u`
differentiable in the parameter, with `hu` the only real hypothesis, so the covariance identity
`∂_param⟨L⟩ = β·Cov(L, ∂_param u)` should apply to `δ` EXACTLY as to `J`. If so, `δ` is EP-trainable and the
claim is false.

**Note the internal tension the claim already carries.** The SAME document, §1.2 (`:110–124`, *current disk*
— the fix-agent has already corrected it against the referee), now states the opposite of §4b: *"for any
fixed `δ`, `E = −Σ J_{a,r} cos(θ_r − ψ_a − δ_{a,r})` is a genuine scalar potential, so `θ̇ = −∇E` is a
gradient flow (EP-safe) regardless of curl."* §1.2 (fixed) says δ keeps the flow a **gradient**; §4b (not
yet fixed) calls δ **"the non-gradient / gauge part."** They cannot both be right. This doc adjudicates:
**§1.2 is correct; §4b and `Mouth.lean:20–22` are the residual error.**

---

## 2. Steelman FIRST — does the cancellation lemma actually bite on δ? (worked precisely; it does NOT)

The cancellation atom (`Cancellation.antisym_dsum_symm_zero`, `Cancellation.lean:50`, PROVEN-KERNEL): for an
**antisymmetric** array `A` (`A_ij=−A_ji`) and a **symmetric** pair-function `g` (`g_ij=g_ji`),
`∑_ij A_ij g_ij = 0`. Its energy corollary (`kuramotoEnergy_eq_symPart`, `:129`) and force corollary
(`kuramotoGrad_eq_symPart`, `:175`) are the statements "only the symmetric part `K⁺` enters." **The weight
`A` is a REAL scalar on the bond; the pair-function is the FIXED even `cos(φ_i−φ_j)`.** That is the entire
vocabulary of the lemma. The steelman asks: is `δ` — a phase INSIDE the cosine — such a weight?

**It is not, and the reason is a two-channel decomposition.** A phase-twisted bond is not a scalar times
`cos(φ_i−φ_j)`; expand it:

```
−J_{ij} cos(φ_i − φ_j − δ_{ij})  =  −(J_{ij} cos δ_{ij})·cos(φ_i − φ_j)  −  (J_{ij} sin δ_{ij})·sin(φ_i − φ_j).
                                       └─────── P_ij ───────┘  even        └─────── Q_ij ───────┘  ODD
```

So the most general first-harmonic pairwise energy is carried by **two** real weight-matrices — `P` on the
EVEN channel `cos(φ_i−φ_j)` and `Q` on the ODD channel `sin(φ_i−φ_j)`:
`H = −∑_ij [P_ij cos(φ_i−φ_j) + Q_ij sin(φ_i−φ_j)]`. Apply the swap `i↔j` to each channel (the lemma's own
move), using `cos` even and `sin` odd:

| channel | pair-function parity | which part of the weight SURVIVES the double sum | which VANISHES |
|---|---|---|---|
| `cos(φ_i−φ_j)` (EVEN) | even | **symmetric** `P⁺` | antisymmetric `P⁻` (the lemma) |
| `sin(φ_i−φ_j)` (ODD) | odd | **antisymmetric** `Q⁻` | symmetric `Q⁺` |

The second row is the lemma with the roles flipped: `symmetric × odd` sums to `−itself ⇒ 0`;
`antisymmetric × odd` sums to `+itself ⇒ generically NONZERO`. **So the energy-visible content is exactly
`{P⁺, Q⁻}`, and the annihilated content is exactly `{P⁻, Q⁺}`.**

Now place a **Hermitian** readout bond (`J` symmetric, `δ` antisymmetric across the bond — the condition
`c_{r,a}=c_{a,r}^*` that makes the energy real, `A_{ji}=−A_{ij}` in `READOUT_LEDGER:82`):

```
P_ij = J_ij cos δ_ij   is SYMMETRIC   (J symm, cos even in δ)         ⇒ P = P⁺   (survives)
Q_ij = J_ij sin δ_ij   is ANTISYMMETRIC (J symm, sin odd in δ)        ⇒ Q = Q⁻   (survives)
```

**A Hermitian phase twist lands entirely on the two SURVIVING channels. Nothing of it is annihilated.** The
magnitude AND the phase are both energy-visible: `P⁺ = J cos δ` and `Q⁻ = J sin δ`. The cancellation lemma
kills `{P⁻, Q⁺}` — which for a Hermitian bond are IDENTICALLY ZERO to begin with. `P⁻ = ½(c_{ij}−c_{ji}^*)`
on the real channel is precisely **non-Hermiticity = non-reciprocity = directedness** — the `A_{ij}≠A_{ji}`
routing coupling of W1 (`READOUT_LEDGER §1.1`, `Cancellation.lean:175`). **δ is not that object.**

> **The lemma bites the non-reciprocal (non-Hermitian) directions `{P⁻,Q⁺}`; δ lives on the reciprocal
> (Hermitian) survivors `{P⁺,Q⁻}`. Applying "only the symmetric part enters" to δ conflates a phase-twist
> with a directed coupling — the two are orthogonal in weight-space.**

The very `sin θ_r` response §1.2 needs for the ceiling ("the independent `sin θ_r` weight … comes exactly
from `δ≠0`", `MOUTH_AS_LATTICE:112–113`) IS the surviving `Q⁻` channel. §1.2 relies on δ being in the
energy; §4b's "δ cancels / is non-gradient" contradicts the mechanism §1.2 depends on.

**A second, independent reason the lemma cannot bite: wrong derivative.** The cancellation theorem is about
`∂_φ H` (the FORCE — derivative in the DYNAMICAL phase; `kuramotoGrad_eq_symPart`, `:175`). EP-trainability
is about `∂_δ H` (derivative in a PARAMETER). These are different maps. Even the force `∂_{ψ_a} H_out =
J sin(ψ_a−θ_r−δ)` depends on δ (δ is not gauge-trivial in the dynamics either); but EP needs only `∂_δ u ≠
0`, which holds unconditionally. The lemma's statement about the force of antisymmetric REAL couplings
places no constraint on `∂_δ u`. **Category mismatch on top of channel mismatch.**

---

## 3. Branch (a) — δ IS EP-trainable: the exact node signature (DERIVED, buildable)

`finiteTempEP β u u' L K₀ hu` (`FiniteTempEP.lean:206–211`) is architecture-agnostic: arbitrary `Fintype ι`,
arbitrary `u : ℝ → ι → ℝ`, and the ONLY real hypothesis is `hu : ∀ i, HasDerivAt (fun K => u K i) (u' i)
K₀`. Set the trained parameter to δ. A single readout bond enters the joint per-state coherence through the
cosine (`u = −H/K_T`; the bond contributes `+ (J/K_T)·cos(ψ_a−θ_r−δ)`):

```lean
-- ι := JointCfg  (Fintype of substrate ⊕ output-oscillator microstates, Nonempty)
-- Jc c := J_{a,r}/K_T ,  yc c := ψ_a(c) − θ_r(c)  (state-dependent),  δ₀ the linearization point
-- u δ c = u₀ c + Jc c · cos(yc c − δ) ,   ∂_δ u = Jc c · sin(yc c − δ)   (the QUADRATURE torque)

/-- hu discharge for the PHASE bond (δ enters through cos, so ∂_δ u is a sin — the exact
    analog of mouth_bond_hasDerivAt:81, but non-affine; still one-line differentiable). -/
theorem mouth_phase_hasDerivAt {JointCfg} (u₀ Jc yc : JointCfg → ℝ) (δ₀ : ℝ) (c : JointCfg) :
    HasDerivAt (fun δ => u₀ c + Jc c * Real.cos (yc c - δ)) (Jc c * Real.sin (yc c - δ₀)) δ₀ := by
  have hx  : HasDerivAt (fun δ : ℝ => yc c - δ) (-1) δ₀ := (hasDerivAt_const δ₀ (yc c)).sub (hasDerivAt_id δ₀)
  have hco : HasDerivAt (fun δ : ℝ => Real.cos (yc c - δ)) (Real.sin (yc c - δ₀)) δ₀ := by simpa using hx.cos
  exact (hco.const_mul (Jc c)).const_add (u₀ c)

/-- The PHASE offset is EP-trainable by the SAME two-phase contrast as the magnitude — a free
    instantiation of finiteTempEP at the trained parameter δ, hu auto-discharged. -/
theorem mouthPhaseEP {JointCfg} [Fintype JointCfg] [Nonempty JointCfg]
    (β : ℝ) (u₀ Jc yc L : JointCfg → ℝ) (δ₀ : ℝ) :
    HasDerivAt (fun δ => gibbsMeanOf β (fun c => u₀ c + Jc c * Real.cos (yc c - δ)) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun c => (u₀ c + Jc c * Real.cos (yc c - δ₀)) - lam * L c)
            (fun c => Jc c * Real.sin (yc c - δ₀))) 0)) δ₀ :=
  finiteTempEP β (fun δ c => u₀ c + Jc c * Real.cos (yc c - δ))
    (fun c => Jc c * Real.sin (yc c - δ₀)) L δ₀ (fun c => mouth_phase_hasDerivAt u₀ Jc yc δ₀ c)
```

This is `mouthCouplingEP_affine` (`Mouth.lean:92`) with two substitutions and nothing else: the observable
that gets contrasted is `∂_δ u = (J/K_T)·sin(ψ_a−θ_r−δ)` (the **quadrature** local torque) instead of
`∂_J u = (1/K_T)·cos(ψ_a−θ_r−δ)` (the **in-phase** torque). Both discharge `hu`; both feed `finiteTempEP`;
both yield `∂_param⟨L⟩ = β·Cov_free(L, ∂_param u)`. Tier: **DERIVED** — a legal application of a
PROVEN-KERNEL theorem, buildable, not yet in the tree (the same tier `mouthCouplingEP` carried before it was
landed). **It directly contradicts `Mouth.lean:20–22`'s "δ is OUTSIDE EP."**

The only structural difference between J and δ is affine-vs-cosine entry — a `HasDerivAt` triviality, not an
EP boundary. `finiteTempEP` never sees the difference: to it, δ and J are both the parameter `K₀`.

---

## 4. MEASURED — the covariance identity holds for δ, three ways (deterministic, this session)

`experiments/ep_kuramoto/delta_ep_check.py` (NEW, owned; numpy `default_rng(0)`, no raw `hash()`, <1 s)
instantiates `finiteTempEP`'s exact finite-ensemble convention with the trained parameter = δ, and checks
the capstone three independent ways plus a two-sided guard and the cancellation contrast. Result:

```
finiteTempEP with trained parameter = δ (the phase offset):
  LHS   ∂_δ⟨L⟩ (finite-diff)      = -0.046912018357
  K-face β·Cov(L, ∂_δ u)          = -0.046912018335     |LHS − K-face| = 2.1e-11
  λ-face −∂_λ|0 ⟨∂_δ u⟩_nudged    = -0.046912018381     |LHS − λ-face| = 2.4e-11   → APPLIES TO δ ✓
  NULL guard: constant loss ⇒ EP ∂_δ⟨L⟩ = -1.6e-16      (no phantom gradient) ✓
  MAGNITUDE control (∂_J): FD vs K-face |Δ| = 3.4e-12    (δ is not special vs J) ✓

CONTRAST (δ ≠ the cancellation sector):
  directed real coupling P⁻ energy       = -8.3e-17      (cancellation ⇒ 0) ✓
  Hermitian twist  E(δ) − E(δ=0)         = -9.092380     (δ MOVES the energy) ✓
```

The K-face (`gibbsLossGrad_hasDerivAt`, `:150`) and the λ-face two-phase contrast (`gibbsTilt_hasDerivAt`,
`:103`) agree with the direct finite-difference of `∂_δ⟨L⟩` to ~2e-11 — the capstone `finiteTempEP`
holds for δ. The NULL guard fires (constant loss ⇒ exactly-zero EP gradient — the "no phantom gradient"
property, the same guard the Mouth prereg's `EP-TRAINS-THE-MOUTH` token uses). The contrast is the visual
proof of §2: a genuinely directed real coupling contributes ~0 to the energy (cancellation), while the
Hermitian δ twist moves it by 9.09. **δ is trained by the same machinery as J, and it is a different object
from the coupling the lemma kills.** Tier: **MEASURED** (in-vitro of the theorem's exact convention; not the
engine — the geometry transfers, absolute numbers are toy).

---

## 5. Characterizing δ's phase space honestly — gauge, holonomy, and what EP descends

On the complete bipartite readout graph (`N_R` sites × `A` output symbols), δ has:

```
  total offsets              N_R · A
  gauge freedoms             N_R + A − 1     (per-oscillator phase-reference redefinitions, minus 1 global)
  gauge-invariant holonomy   (N_R − 1)(A − 1)  = N_R·A − (N_R + A − 1)      ← the physical, non-removable curl
```

matching the referee's count exactly (and §1.2 current, `MOUTH_AS_LATTICE:119–124`). δ is **generally NOT
curl-free**: the `(N_R−1)(A−1)` plaquette holonomies are real content — this is the discriminating rotation
`M` the diagnosis found (`settled(R) ≈ M·c_v`, §1.2). The referee's punch corrects the earlier "curl-free ⇒
EP-clean" justification (`READOUT_LEDGER:82–83`): the premise is false, but the conclusion survives on a
**stronger** footing — *EP-cleanliness needs only a scalar energy differentiable in the parameter, which
holds for ANY fixed δ, curl-free or not.* **Time-independence, not curl-freeness, is what buys it** (§1.2
current). So the referee's "fixed δ keeps `θ̇=−∇E` a gradient flow regardless of curl" is not an objection —
it is precisely why `finiteTempEP` applies to δ.

**Is the learnable content "exactly the curl"?** EP descends whatever the loss actually depends on, and it
does so with the *same* rule. Concretely, EP computes `∂_{δ_{a,r}}⟨L⟩` for all `N_R·A` offsets; along any
direction the loss is flat (a genuine gauge direction of the loss) it returns **exactly zero** (the NULL
guard is the local witness — §4). So EP automatically quotients the gauge redundancy and trains only the
physical content — **no auxiliary Hebbian phase rule, no Wilson-loop / holonomy update, no second
timescale.** The size of that physical content depends on the readout mode:

- **SETTLE-WTA** (reads `|z_a|`, rotation-invariant): output-side references are flat ⇒ the learnable content
  is essentially the `(N_R−1)(A−1)` gauge-invariant **holonomy** (the curl), and EP descends it.
- **PROJECTION** (reads `Re z_a` at a pinned reference — the `0.979` ceiling): the pin breaks output-side
  rotation invariance, so those references become genuine learnable directions too; more of the `N_R·A`
  offsets carry loss-gradient, and EP descends them as well.

Either way the descent rule is `finiteTempEP` itself — **EP-compatible by construction; the gradient is
never broken.** The learnable content is between `(N_R−1)(A−1)` (pure holonomy) and `N_R·A` (holonomy +
reference-broken frame), all trained by the one law.

---

## 6. Honest scope — what does NOT change, and where the real second-timescale object lives

1. **The genuine directed sector IS correctly outside EP — and δ is not it.** A non-reciprocal REAL coupling
   `A_{ij}≠A_{ji}` (`P⁻`, `Q⁺` — non-Hermitian) has no potential (`BIPARTITE_NONRECIPROCITY §3`, Poincaré/
   Clairaut), so `finiteTempEP` has no `u` and EP genuinely breaks (`BIPARTITE §4`). That is the real
   content of GAP 1 (`EP_GAP_LEDGER:23–34`: "symmetric vs directed fork," resolved by scoping EP to the
   symmetric substrate) and of W1. **The claim under test borrowed the directed sector's true "outside EP"
   status and mis-applied it to δ, a Hermitian gauge twist that keeps its gradient.** The BIPARTITE doc
   already separates these three corners (`§3`, table): *static gauge* (Hermitian twist, **kept a gradient**,
   failed only at ROUTING → `GAUGE-FAILS` `f28eb39`) vs *resonance* (time-dependent, non-gradient) vs
   *static non-reciprocity* (nonzero-curl real, non-gradient). δ is the first — a **gradient** object.
   `GAUGE-FAILS` is a routing (W2/W1) verdict, **not** an EP-trainability verdict; the static gauge's failure
   to move information by content says nothing about whether its δ can be fit by EP (it can).

2. **W2 is untouched.** δ being EP-trainable does not create separation the substrate never wrote. The mouth
   reads what L0 separated; the linear ceiling still decays `0.979→0.877→0.721` and hits
   `UNRESOLVED-INFO-ABSENT` at Δ=3 (`78863ea`). Inherit `ERRATA E5`: W3 is RESOLVED-BY-CONCESSION /
   scoped-to-toy, and the cancellation theorem is **silent** on `RESONANCE-FAILS`/`GAUGE-FAILS` (it
   post-dicts one in-energy failure). This doc changes none of that — it removes a spurious *second learning
   law*, not a wall.

3. **The shared carried caveats are shared, not δ-specific.** `finiteTempEP` gives the **static** gradient
   identity at finite ensemble; the zero-T envelope form (β→∞) and the continuum/Langevin version are CARRIED
   (`FiniteTempEP.lean:47–53, 203`), and the two-phase estimator's validity rides the OPEN GAP-3 trajectory
   question (`EP_GAP_LEDGER GAP 3`; `Mouth.lean:22`). **All of these apply to J and δ identically** — the
   settle depends on J exactly as it depends on δ. There is **no** δ-specific residue at the `finiteTempEP`
   level. The multi-basin WTA layer sharpens GAP-3 for the whole Mouth, magnitude included.

---

## 7. The concrete correction (for the orchestrator / fix-agent — I do not edit the read-only files)

- **`Mouth.lean:20–22`** and **`:164`**: replace *"the phase-offset δ is OUTSIDE EP (cancellation theorem /
  GAP 1)"* / *"magnitude only (δ outside EP / GAP 1)"* with *"BOTH the magnitude J and the phase δ are
  EP-trainable by `finiteTempEP` (δ enters through the cosine ⇒ `∂_δ u = J·sin(ψ_a−θ_r−δ)`, `hu` discharged
  by `mouth_phase_hasDerivAt`; the cancellation theorem annihilates the non-reciprocal `{P⁻,Q⁺}` sector, NOT
  a Hermitian phase twist). Carried, shared with J: β→∞ envelope, GAP-3 trajectory, finite ensemble."* The
  buildable nodes are `mouth_phase_hasDerivAt` + `mouthPhaseEP` (§3).
- **`MOUTH_AS_LATTICE §4b` (`:386–391`)**: strike *"complex = directed … δ is the non-gradient / gauge
  part."* It contradicts the (already-corrected) §1.2. Correct reading: *"complex = **Hermitian** (reciprocal
  with a phase); its `{P⁺,Q⁻}` content is fully energy-visible and BOTH J and δ are EP-trained. The
  two-timescale story is retired for the Mouth: the phase-frame is fit by the SAME EP rule, not carried."*
- **Net upgrade to the synthesis (§5 of the Mouth doc):** the Mouth is **100% lattice-law with ONE learning
  law** — output-oscillator layer, magnitude AND phase EP-trained, WTA-decoded, settle-is-decode. Strictly
  stronger than "magnitude free, phase carried."

---

## 8. Provenance (every `file:line` opened this session)

| Claim | Tier | Source (verified this session) |
|---|---|---|
| `finiteTempEP` general `ι`, general `u`, NO cosine, `hu` the only real hypothesis | **PROVEN-KERNEL** | `FiniteTempEP.lean:67, 103, 150, 206–211`; `gibbsCov_symm:89` |
| Cancellation atom: antisym weight × EVEN pair-fn ⇒ 0 (weight is a REAL scalar on `cos(φ_i−φ_j)`) | **PROVEN-KERNEL** | `Cancellation.lean:50`; energy `:129`; force `:175` |
| Two-channel split: energy-visible = `{P⁺ (sym-cos), Q⁻ (antisym-sin)}`; annihilated = `{P⁻, Q⁺}` | **DERIVED** (§2, the lemma both ways) | this doc §2; `Cancellation.lean:50` |
| Hermitian twist `J e^{iδ}` (J sym, δ antisym) lands on `{P⁺,Q⁻}` ⇒ magnitude AND phase energy-visible | **DERIVED** | this doc §2 |
| `δ` is EP-trainable: `∂_δ u = J·sin(ψ_a−θ_r−δ)`; `mouth_phase_hasDerivAt` + `mouthPhaseEP` (analog of `:92`) | **DERIVED** (legal application, buildable) | this doc §3; `Mouth.lean:81, 92, 164` |
| Covariance identity holds for δ 3 ways (~2e-11); NULL guard 0; directed P⁻ cancels; δ moves energy 9.09 | **MEASURED** | `experiments/ep_kuramoto/delta_ep_check.py` (this session, `default_rng(0)`) |
| Gauge count `N_R·A` / `N_R+A−1` / `(N_R−1)(A−1)`; δ NOT curl-free; time-independence buys EP-cleanliness | **DERIVED** + **CARRIED** | this doc §5; `MOUTH_AS_LATTICE §1.2 :110–124` (current) |
| Directed (non-reciprocal) coupling has no potential ⇒ genuinely outside EP; δ is NOT that object | **PROVEN-PAPER** (CARRIED) | `BIPARTITE_NONRECIPROCITY §3–4`; `EP_GAP_LEDGER GAP 1 :23–34` |
| static gauge "kept a gradient," failed only at ROUTING (`GAUGE-FAILS`); cancellation silent on 9 negatives | **CARRIED** / **ERRATA** | `BIPARTITE §3` table; `ERRATA_2026-07-09.md E5` |
| The claim under test (δ outside EP) and its internal contradiction with §1.2 (fixed) | **REFUTED** (the claim) | `Mouth.lean:20–22`; `MOUTH_AS_LATTICE §4b :386–391` vs §1.2 `:110–124` |

**Honest non-claims.** (1) `mouthPhaseEP`/`mouth_phase_hasDerivAt` are DERIVED (buildable legal
applications), not yet blessed nodes — landing them is a lake track I did NOT fire (no lake held). (2) The
numerical check is a finite-ensemble in-vitro of the theorem's convention, toy scale — geometry transfers,
absolute accuracy does not. (3) The β→∞ envelope, GAP-3 trajectory, and finite-ensemble scope are CARRIED
and shared with the magnitude — δ adds no new open item. (4) No canon value (`R₀`, `2/π`, `K_BKT`, `z=4`)
enters any step here (anti-circularity; the whole argument is structural facts about `cos`/`sin` parity and
`exp(β·u)`). (5) W2 (`DG-FAILS-INFO-ABSENT`, `062cd39`) is untouched — this doc removes a second learning
law, not a wall.

*One sentence: the phase-offset δ is a Hermitian gauge twist that keeps its gradient — it lands on the
energy's surviving `sin`-channel, is differentiated by `finiteTempEP` exactly as the magnitude is, and is
trained by the identical two-phase contrast; the cancellation theorem kills the orthogonal non-reciprocal
directions and was mis-pointed at δ, so the "something else" dissolves and the living mind runs on ONE
learning law.*
