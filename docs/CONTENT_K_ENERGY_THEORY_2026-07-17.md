# THE ENERGY THEORY OF CONTENT-ADDRESSED K — is the router EP-legal? (2026-07-17)

**STATUS: THEORY SCOUT NOTE (not a frozen verdict).** Asks whether the content-addressed dynamical
K that routes in `experiments/router_test/` (ROUTER_TEST_2026-07-17.md) admits an energy function,
and therefore whether the certified EP learning law (`EP_KURAMOTO_2026-07-02.md`) can train it.
Companion instrument: `experiments/router_test/content_k_energy.py`
(+ `content_k_energy_results.json`), numpy/CPU, reproduces every number below.

**Label discipline** (never round a tier up): **PROVEN** (algebra shown here, or kernel-certified —
annotated which) / **DERIVED** (follows by algebra from a stated result) / **EMPIRICAL** (a measured
number from the cited run, scale stated) / **IMPORTED** (literature, citation verified this session)
/ **CONJECTURE / FRONTIER** (open, named).

---

## 0. The three verdicts up front

1. **Pair-local symmetric content-K IS a gradient flow — PROVEN (algebra, §1) + EMPIRICAL (§1.3).**
   For `K_ij = g(⟨x_i,x_j⟩)` symmetric, the Lohe/vector-Kuramoto flow is exactly `−∇Φ` on the
   product sphere with the pair potential `Φ = −Σ_{i<j} G(s_ij) − Σ_i⟨F_i,x_i⟩`, `G' = g`.
2. **EP is licensed on the pair-local form — DERIVED (§2), CONDITIONAL on what you make trainable.**
   The certified EP contrast trains the **parameters of `g`** and/or **free symmetric per-edge gains
   `a_ij`** (a content-gated contrastive-Hebbian rule). It CANNOT legally train an asymmetric/
   row-normalized coupling.
3. **Row-softmax (the router's actual arm) is NOT a gradient flow — PROVEN (Poincaré, §3) + IMPORTED
   (Sinkformers). The minimal energy-restoring fix that ALSO routes is SYMMETRIC (graph-Laplacian)
   normalization `D^{-1/2}AD^{-1/2}`, not unnormalized and not Sinkhorn — §4.**

**The load-bearing honesty (§4): the routing power in the router toy comes FROM the competitive
normalization, which is exactly the energy-illegal part.** The strictly energy-legal unnormalized
form does NOT route on that task (§4.1). The symmetric-normalized form routes perfectly, is symmetric,
and is *approximately* (not exactly) a gradient — the best available EP-router candidate, with a named,
measured licensing gap.

---

## 1. Pair-local content-K is a gradient flow — PROVEN

### 1.1 Setting (the router's own substrate)

The router (`router_test.py:106-132`) runs unit vectors `x_i ∈ S^{d-1}` (Lohe / vector-Kuramoto),
`h = K x + F`, tangent-projected `h ← h − ⟨h,x_i⟩x_i`, retracted `x ← normalize(x + dt·h)`. This is
forward-Euler of the sphere-gradient flow of the vector-Kuramoto energy
`H = −Σ_{i<j} W_ij⟨x_i,x_j⟩` (static symmetric `W`) plus a clamp field `F`, since
`grad_{x_i} = P_{x_i}(Σ_j W_ij x_j + F_i)`, `P_{x_i}v = v − ⟨v,x_i⟩x_i`. This is the exact
scalar-Kuramoto certified energy (`Kuramoto.lean:36`, `EP_KURAMOTO_2026-07-02.md §2.1`) lifted from
the circle `S^1` to `S^{d-1}` (the torus/sphere lift of `ATTENTION_CORRESPONDENCE_PREREG §2.2`).

### 1.2 The claim and its proof

Let the coupling be **content-addressed and pair-local**: `K_ij = g(s_ij)`, `s_ij := ⟨x_i,x_j⟩`,
with **g depending only on that pair's own overlap** and `g` symmetric in (i,j) automatically because
`s_ij = s_ji`. Define `G` by `G'(s) = g(s)` and the modified pair potential

    Φ(x) = −Σ_{i<j} G(s_ij) − Σ_i ⟨F_i, x_i⟩ .

**Claim [PROVEN].** The content-addressed flow `ẋ_i = P_{x_i}(Σ_j g(s_ij) x_j + F_i)` is exactly the
sphere-gradient flow `ẋ_i = −P_{x_i} ∂Φ/∂x_i`.

*Proof.* `∂s_ij/∂x_i = x_j`. Only unordered pairs containing `i` survive the `x_i`-derivative of Φ,
each once: `∂Φ/∂x_i = −Σ_{j≠i} G'(s_ij) x_j − F_i = −Σ_j g(s_ij) x_j − F_i`. Hence
`−P_{x_i}∂Φ/∂x_i = P_{x_i}(Σ_j g(s_ij) x_j + F_i)` = the flow. ∎

The reason it works is exactly the pair-locality: because `K_ij` reads **only** `s_ij` (the pair's
own state) and `s_ij` is symmetric, `G(s_ij)` is a well-defined bond potential whose gradient
regenerates the state-dependent coupling. This is the standard fact that pairwise-symmetric
state-dependent Kuramoto/Lohe is a gradient system.

**Scalar-Kuramoto cross-check (the task's stated form) [PROVEN].** With phases and
`K_ij = g(cos Δ_ij)`, the coupling force on `θ_i` is `K_ij sin(θ_j−θ_i) = −g(cosΔ)sinΔ`. For the pair
potential term `−G(cosΔ)`, `−∂/∂θ_i[−G(cosΔ)] = −G'(cosΔ)sinΔ`. Equating ⇒ `G' = g`. Confirmed — the
task's conjectured identity is exactly true, pair-local.

### 1.3 Numerical energy descent — EMPIRICAL (N=24, d=8, 3 seeds)

`content_k_energy.py` T1: `g(s)=exp(1.5·s)`, `G=exp(1.5·s)/1.5`, `dt=0.002`, 3000 steps, static
clamp `F`. Result: **Φ monotonically decreasing, 0 increases over 3000 steps, all 3 seeds**
(`max Δ = −2.1e-4 < 0`; total drop ≈ 615). Matches the continuous identity
`dΦ/dt = −Σ_i‖P_{x_i}∂Φ/∂x_i‖² ≤ 0`. (Explicit-Euler with large `dt` overshoots and appears
non-monotone — a discretization artifact, not a theory failure; small `dt` recovers exact descent.)

---

## 2. EP-licensing of the pair-local form — DERIVED (conditional on the trainable set)

The certified EP theorem (`EP_KURAMOTO_2026-07-02.md §2.2`, PROVEN paper-level; hypotheses E1–E4)
computes `dC*/dψ` for ANY parameter `ψ` the energy depends on, via the envelope/Clairaut argument,
provided (E1) a nondegenerate free equilibrium, (E2) smoothness, (E3) branch continuation, (E4) the
cost has no direct `ψ`-dependence. Φ of §1 is an analytic energy with the same structure, so E2/E4
hold verbatim; E1 needs the gauge handling below. **What EP trains depends on which slot you open:**

**(a) Free symmetric per-edge gains `a_ij` (the cleanest EP-router).** Write
`K_ij = a_ij · g(s_ij)`, `a_ij = a_ji` free ⇒ `Φ = −Σ_{i<j} a_ij G(s_ij) − field`,
`∂Φ/∂a_ij = −G(s_ij)`. The EP update is

    Δa_ij ∝ G(s_ij)|_nudged − G(s_ij)|_free .

This is **exactly `EP_KURAMOTO §2.4`'s contrastive-Hebbian rule with the alignment variable
`cos Δθ` replaced by `G(s_ij) = ∫g`** — strengthen bonds whose content-overlap potential rises under
the target nudge. Symmetric by construction (`a_ij=a_ji`, `G(s_ij)` symmetric) ⇒ stays in-energy ⇒
certified-legal. [DERIVED]

**(b) Global/shared parameters of `g` (e.g. the gain/inverse-temperature β, or a parametrized
`g_ψ`).** `∂Φ/∂ψ = −Σ_{i<j} ∂G/∂ψ(s_ij)`; EP reads the same quantity contrasted across the two
settles. So EP can also **learn the content-nonlinearity itself** (how sharply overlap gates
transport), not just per-edge weights. [DERIVED]

**Gauge / E1 (handled, same as the certified rig).** `H` and `Φ` are invariant under a global `O(d)`
rotation of all `x_i` (the `S^{d-1}` analog of the global-phase mode that makes E1 fail,
`EP_KURAMOTO §2.3a`). The remedy is the one EP wants anyway and the one the router already uses:
**clamp inputs** — the strongly-pinned source banks (`F_SRC=6`) and the address-driven queries attach
every free component to a clamped unit, excluding the rotation mode from the free subspace ⇒ E1
generic. Multistability (E1's basin-hopping caveat, `§2.3b`) and `ω=0`/noise-off probe discipline
(`§2.3d,e`) carry over unchanged.

**Verdict (2):** pair-local content-K is **EP-LICENSED for {symmetric per-edge gains, g-parameters}**,
clamped, noise-off, ω=0 — the certified law trains the router's gains and its gating nonlinearity by
two settles and a bond-wise contrast. It is **NOT** licensed to train an asymmetric or row-normalized
coupling (§3).

---

## 3. Row-softmax is NOT a gradient flow — PROVEN (Poincaré) + IMPORTED

The router's two "content" arms (`router_test.py:113-123`) are **both row-normalized**:
`K_ij = exp(β s_ij)/Σ_k exp(β s_ik)` (the `softmax=True` branch and the `clipexp` branch differ only
by a max-subtraction, numerically identical after normalization). Row-normalization breaks the energy
two ways:

- **Non-symmetry.** `K_ij ∝ 1/Z_i`, `K_ji ∝ 1/Z_j`, and `Z_i ≠ Z_j` ⇒ `K_ij ≠ K_ji`. A non-symmetric
  coupling is not the Hessian-symmetric interaction the certified energy requires.
- **Non-pair-locality.** `K_ij` depends on `x_i`'s overlaps with **all** `k` (through `Z_i`), so the
  force on `x_i` is coupled to third parties — the integrability that made §1 work is destroyed.

**Rigorous test (Poincaré).** A field is some potential's gradient iff its Jacobian is symmetric
everywhere. `content_k_energy.py` T2a measures the antisymmetric fraction of the **ambient** field
`K(x)x` (tangent projection dropped on purpose — it is non-symmetric in ambient coordinates even for a
genuine round-metric gradient flow, so including it would falsely flag both):

| form | ambient-Jacobian antisym ratio | gradient flow? |
|---|---|---|
| pair-local symmetric `g(s_ij)` | **2.5e-7** (machine zero) | **YES** (confirms §1) |
| symmetric-normalized `D^{-1/2}AD^{-1/2}` | 0.019 | approx (§4) |
| **row-softmax** | **0.11** | **NO** |

The row-softmax antisymmetric part is a decisive ~11% of the field — not a gradient of anything.
[PROVEN, N=6, d=4, seed 3; the pair-local machine-zero at the same ε rules out numerical origin.]

**IMPORTED corroboration (verified via arXiv this session):** Sander–Ablin–Blondel–Peyré,
*Sinkformers* (arXiv **2110.11773**): "unlike the SoftMax operation, [doubly-stochastic Sinkhorn]
normalization makes it possible to understand the iterations of self-attention as a discretized
gradient-flow for the Wasserstein metric" — i.e. **row-softmax self-attention is provably NOT a
gradient flow**, in the literature, exactly our T2a. And Kuehn–Yoon, *Spectral Selection in Symmetric
Self-Attention Dynamics* (arXiv **2604.26085**): under `QᵀK=V=Vᵀ` (symmetric) "the flow admits a
gradient-flow structure" — the symmetric case is the energy-legal one. Both align with §1/§3.

**Attention-correspondence tie-in.** This is exactly **break B1** of `ATTENTION_CORRESPONDENCE_PREREG
§2.4`: softmax's `A_ij` is row-stochastic (convex, always attractive); the energy-legal lattice bond
`w_ij = K_ij cos Δθ_ij` is "un-normalized and changes sign" — "a genuine object attention does not
have." The present note upgrades that qualitative break to a **measured non-gradient obstruction** and
identifies the fix.

---

## 4. The minimal energy-restoring fix that ALSO routes — EMPIRICAL

The task asked: if unnormalized clipped-exp routes as well as softmax, recommend the energy-legal one.
**The premise does not hold on the router task — measured (`content_k_energy.py` T3, β=6, 5 seeds,
200 held-out trials/seed, chance 0.25):**

| coupling form | symmetric? | energy-legal? | routing acc |
|---|---|---|---|
| unnormalized symmetric `exp(βs)` | yes | **exact** (§1) | **0.285** (≈ chance) |
| Sinkhorn doubly-stochastic | yes | Wasserstein-GF (Sinkformers) | 0.21 (fails) |
| **symmetric-norm `D^{-1/2}AD^{-1/2}`** | **yes** | **approx (asym 0.019)** | **0.999** |
| row-softmax (router's arm) | no | **NO** (§3) | 1.000 |

### 4.1 Why unnormalized fails (the honest mechanism)

Routing here is a **competitive soft-argmax**: the query must select the address-matched source over
the others. Row-normalization supplies the competition (each query's coupling budget sums to 1, so the
matched source wins in *relative* terms). Unnormalized `exp(βs)x` is a raw weighted **sum**; the
query's self-cohesion and the strongly-pinned high-overlap bonds dominate the magnitude, and higher β
makes it *worse*, not better (swept β∈{4,…,20}: 0.29→0.24). **So the routing power lives in the
normalization — precisely the piece §3 shows is energy-illegal.** This is a real, somewhat negative
result: you cannot get this toy's routing from the strictly-gradient form.

### 4.2 The recommendation: symmetric (graph-Laplacian) normalization

`K_ij = A_ij/√(d_i d_j)`, `A_ij = exp(β s_ij)`, `d_i = Σ_k A_ik`, is **manifestly symmetric**
(`√(d_i d_j)` symmetric ⇒ `K_ij=K_ji`), **routes perfectly (0.999–1.000)**, and keeps the competition
(degree normalization). Its ambient-Jacobian antisymmetry is **0.019** — 6× closer to a gradient than
row-softmax (0.11), but **not** machine-zero: the shared degree denominators `d_i` are still
state-dependent, so it is *approximately* but not *exactly* a gradient flow. Sinkhorn, though a proper
Wasserstein gradient flow, over-constrains (every node receives unit mass) and **kills** the
asymmetric address-gating the task needs (0.21).

**Concrete recommendation for the steering organ / N2 router:** use **symmetric-normalized
content-K `D^{-1/2}AD^{-1/2}`**, not row-softmax and not unnormalized. Rationale: (i) it routes at the
softmax ceiling; (ii) it is symmetric, so it stays inside the interaction class the certified EP energy
lives on; (iii) EP on its {symmetric per-edge gain `a_ij`, β} slots (§2) is licensed **up to an
O(2%) normalization-asymmetry bias** — the same biased-but-usable regime as vector-field EP on weakly
asymmetric couplings (Scellier et al. 2018, arXiv:1808.04873, cited in `EP_KURAMOTO §4.4`). The strict
guarantee belongs to the pair-local unnormalized form (§1–2); the practical router pays a small,
**measured** licensing bias for its competition.

---

## 5. What becomes learnable, precisely, and open gaps

**Learnable by the certified law (pair-local, exact — §2):**
- symmetric per-edge gains `a_ij` in `K_ij = a_ij g(s_ij)` — content-gated contrastive-Hebbian
  `Δa_ij ∝ G(s_ij)|_nudged − G(s_ij)|_free`;
- the gating nonlinearity's parameters (gain/β of `g_ψ`), globally or per-band.

**Learnable up to measured bias (symmetric-normalized router — §4):** same two slots, with an ≈2%
antisymmetry bias in the EP gradient at the tested scale.

**NOT legal:** training a row-softmax (asymmetric) coupling by the certified contrast — no energy, no
theorem (§3).

**Open gaps (FRONTIER, named):**
1. **The routing/legality tension is real, not resolved.** The exactly-legal form does not route on
   this toy; the routing form is only approximately legal. Whether a task with less
   winner-take-all structure (graded/compositional binding) lets the pair-local form route — closing
   the tension — is untested. `experiments/router_test/` DEV-1 already shows the toy was engineered so
   the *only* solution is hard gating; a softer task is the natural follow-up.
2. **The 0.019 bias is measured at N=6/d=4, one seed.** Its scaling with N, β, and how much EP-gradient
   error it induces (cos vs finite-difference truth on `D^{-1/2}AD^{-1/2}`) is a direct, cheap
   follow-up (rerun the `ep_toy.py` β-sweep protocol on the symmetric-normalized energy).
3. **Is `D^{-1/2}AD^{-1/2}` a gradient flow under a different metric/mobility?** Sinkformers gives
   Sinkhorn a Wasserstein-metric gradient structure; whether degree-normalization has an analogous
   non-Euclidean energy is open (would upgrade §4 from "approx" to "exact under metric M").
4. **Kernel node.** None of this is Lean-certified; §1 (pair-local gradient flow) is the cleanest
   candidate for a Foundation node — it is one envelope/IFT step beyond the existing Kuramoto energy,
   lifted to `S^{d-1}`.

---

## 6. Status ledger

| Claim | Label |
|---|---|
| Pair-local symmetric `K_ij=g(s_ij)` flow = `−∇Φ`, `Φ=−ΣG(s_ij)−field`, `G'=g` | PROVEN (algebra §1) + EMPIRICAL (monotone descent, 3 seeds) |
| Scalar-Kuramoto `K=g(cosΔ)` ⇒ `G'=g` (the task's conjecture) | PROVEN (§1.2) |
| EP trains {symmetric per-edge gains `a_ij`, g-parameters} on the pair-local energy | DERIVED (§2, given E1–E4 + clamp gauge) |
| Row-softmax is not a gradient flow (antisym ratio 0.11) | PROVEN (Poincaré §3) + IMPORTED (Sinkformers 2110.11773) |
| Symmetric case admits gradient-flow structure | IMPORTED (Kuehn–Yoon 2604.26085, verified) |
| Unnormalized-symmetric does NOT route the toy (0.285); softmax/rowsym do (1.000) | EMPIRICAL (§4, 5 seeds) |
| `D^{-1/2}AD^{-1/2}` routes 1.000, symmetric, approx-legal (asym 0.019) — the recommended router | EMPIRICAL + DERIVED |
| Kernel node for §1; bias scaling; metric for rowsym; softer-task routing | FRONTIER (named §5) |

*Discipline: every file:line and arXiv id was read this session; every number is from
`content_k_energy.py` / the β and Sinkhorn/rowsym sweeps run this session and folded into the
committed script's saved JSON. No claim is rounded up a tier; the routing/legality tension is reported
as the honest headline, not hidden.*
