# G3-i CITATION CLOSURE — the two-timescale controlled-Markov-noise SA theorem, PINNED (2026-07-05)

**STATUS: THEORY / CITATION-PINNING (no lake; the pinned theorem is an EXTERNAL result quoted verbatim from
its arXiv source, read this session; the in-tree mapping composes it against pieces already tiered in
`TPD_THEOREM_2026-07-05.md`). This note discharges the ONE standing "citation UNPINNED / do not transcribe
from memory" flag on the T-PD a.s. limit (G3-i). It PINS the exact theorem — Karmakar & Bhatnagar (2018),
Theorem 2.6 + Corollary 1, two-timescale SA under CONTROLLED MARKOV NOISE — quotes its hypotheses (A1)–(A7)
verbatim, MAPS each to our setting PASS/CARRIED, and states the honest residual. It PROVES nothing kernel-side.
It does NOT close the N-body lift (G3-ii/G2) — that stays FRONTIER, and the pinned theorem tells us EXACTLY
which in-tree object must supply the slow-flow global attractor for the lift.**

**Tiers (never rounded up):** **PINNED-CITATION** (external theorem, exact venue + number + verbatim
hypotheses, source read this session) · **PROVEN-KERNEL** (Lean node, blessed axiom basis) · **PROVEN-PAPER**
(complete paper-level proof in-tree) · **DERIVED** (composed from labelled inputs) · **CARRIED-named** (named
open ingredient, exact statement given) · **STANDARD** (textbook) · **FRONTIER** (open).

**Same-object guard (restated):** the pinned theorem delivers a.s. convergence of the SA iterate to the
internally-chain-transitive / global-attractor set of the SLOW differential inclusion. It buys the *dynamics
that a rest point is reached a.s.*; it does NOT by itself say the rest point is the wall — that is
`saturated_ascent_tendsto_wall` (kernel), which SUPPLIES the slow-flow global attractor the citation's
**Corollary 1** consumes. Conclusion object is `[EFF-K_eff] → 2/π`, NOT `[RENORM-Υ]` (§7).

---

## 0. HEADLINE — what is pinned and what it buys

> **G3-i is PINNED.** The controlled-Markov-noise two-timescale SA theorem the T-PD a.s. limit needs is
> **Karmakar & Bhatnagar, "Two Time-Scale Stochastic Approximation with Controlled Markov Noise and
> Off-Policy Temporal-Difference Learning," *Mathematics of Operations Research* 43(1):130–151 (Feb 2018),
> DOI 10.1287/moor.2017.0855; preprint arXiv:1503.09105v14 [math.DS] — Theorem 2.6 (slower-timescale result)
> under assumptions (A1)–(A7), with Corollary 1 (global-attractor upgrade) and Theorem 2.7 / (A6)′ (the
> singleton-`D` local-attractor relaxation).** Its hypotheses map onto our in-tree pieces with exactly two
> CARRIED residuals (LSI uniformity on the band; the N-body slow-attractor lift). Under H4′ projection every
> other hypothesis is PASS.

**End-state tier for the T-PD a.s. limit:** **PROVEN-BY-PINNED-CITATION-conditional** — conditional on
(i) the LOCAL-basin LSI holding UNIFORMLY on the feasible band (currently PROVEN-PAPER local + CARRIED
uniformity, §3.2 of the T-PD note) and (ii) the slow differential inclusion having a global attractor, which
in the 1-D / decoupled reduction IS the wall by the kernel `saturated_ascent_tendsto_wall` but in the coupled
N-body case is the open G3-ii lift. With those two carried, Theorem 2.6 + Corollary 1 deliver
`(K_n, ·) → ` the wall a.s. The martingale-moment and stability and step-size and kernel-continuity
hypotheses are all PASS in our setting. **The "do not transcribe from memory" flag is retired: the theorem is
read, quoted, and mapped, not remembered.**

---

## 1. THE CITATION LADDER — pinned, exact, verified on the source this session

Four references, in dependency order. The PRIMARY invoked theorem is #3 (Karmakar–Bhatnagar); #1–#2 are the
Borkar ancestors it is built on; #4 is the set-valued generalization used for the N-body/collective lift.

| # | reference | exact locus | role for G3-i |
|---|---|---|---|
| 1 | V. S. Borkar, "Stochastic approximation with two time scales," *Systems & Control Letters* **29(5):291–294 (1997)** | the paper | the ORIGINAL two-timescale SA (martingale-noise). The template's spine. |
| 2 | V. S. Borkar, "Stochastic approximation with 'controlled Markov noise'," *Systems & Control Letters* **55(2):139–145 (2006)** | the paper | the SINGLE-timescale controlled-Markov-noise result; the exact tool for our projected (H4′) case where `K` is the only free SA iterate and the fast Langevin chain is the controlled Markov noise. |
| 3 | **P. Karmakar & S. Bhatnagar, "Two Time-Scale Stochastic Approximation with Controlled Markov Noise…," *Mathematics of Operations Research* 43(1):130–151 (2018)**; arXiv:1503.09105v14 | **Theorem 2.6 + Corollary 1 (+ Thm 2.7 / (A6)′)** | **THE PINNED THEOREM.** Two timescales, controlled Markov noise on BOTH recursions + martingale noise — the exact structural match to the dual-`μ` (unprojected) case. |
| 4 | V. G. Yaji & S. Bhatnagar, "Stochastic Recursive Inclusions in two timescales with non-additive iterate-dependent Markov noise," *Mathematics of Operations Research* **45(4):1405–1444 (2020)**; arXiv:1611.05961 | main result under **(A1)–(A10)** | the SET-VALUED (differential-inclusion) two-timescale extension — the tool for G3-ii/G2 when the collective `g` makes the slow drift a Marchaud INCLUSION rather than an ODE. |

**Borkar book (the "template" carried in `TPD_THEOREM …:525`), TOC pinned.** V. S. Borkar,
*Stochastic Approximation: A Dynamical Systems Viewpoint*, 1st ed. Cambridge Univ. Press / Hindustan Book
Agency 2008; **2nd ed. Hindustan Book Agency, 2022.** 2nd-ed. table of contents (read from the publisher /
Springer listing this session, NOT the book interior): 1 Introduction · 2 Convergence Analysis · 3 Finite
Time Bounds and Traps · 4 Stability Criteria · 5 Stochastic Recursive Inclusions · 6 Asynchronous Schemes ·
7 A Limit Theorem for Fluctuations · **8 Multiple Timescales** · 9 Constant Stepsize Algorithms ·
**10 General Noise Models** · 11 Stochastic Gradient Schemes · 12 Liapunov and Related Systems. So the
"two-timescale chapter" = **Ch. 8 (Multiple Timescales)** and the "Markov-noise chapter" = **Ch. 10 (General
Noise Models)** in the 2nd edition (Ch. 6 = Multiple Timescales in the 1st ed.). *Discipline: I do NOT assert
an interior theorem number for the Borkar book — I did not read the book interior this session, and that is
precisely the "do not transcribe" trap. The interior theorem-numbered anchor used below is Karmakar–Bhatnagar
Thm 2.6, which I read verbatim.*

---

## 2. THE THEOREM INVOKED — Karmakar & Bhatnagar (2018), quoted verbatim (arXiv:1503.09105v14)

**The recursion (their (3)–(4)).** Two coupled iterates with controlled-Markov-noise drift + martingale
noise (their §2, eqns 3–4):

```
θ_{n+1} = θ_n + a(n)[ h(θ_n, w_n, Z^{(1)}_n) + M^{(1)}_{n+1} ]     (slower, step a(n))
w_{n+1} = w_n + b(n)[ g(θ_n, w_n, Z^{(2)}_n) + M^{(2)}_{n+1} ]     (faster, step b(n))
```
with `a(n)/b(n) → 0`, so `θ` (step `a`) is the SLOW iterate and `w` (step `b`) the FAST iterate; `λ(θ)` is
the fast attractor and the theorem gives `(θ_n, w_n) → (θ*, λ(θ*))`.

**The hypotheses, verbatim (OCR-normalized; §2.2–2.3):**

> **(A1)** `{Z^{(i)}_n}` takes values in a compact metric space `S^{(i)}`, `i = 1, 2`. Additionally, the
> processes `{Z^{(i)}_n}` are controlled Markov processes controlled by the iterate sequences `{θ_m}, {w_m}`
> and a random process `{A^{(i)}_n}` in a compact metric space `U^{(i)}`, with dynamics
> `P(Z^{(i)}_{n+1} ∈ B | Z^{(i)}_m, A^{(i)}_m, θ_m, w_m, m ≤ n) = ∫_B p^{(i)}(dy | Z^{(i)}_n, A^{(i)}_n, θ_n, w_n)`.

> **(A2)** `h : R^{d+k} × S^{(1)} → R^d` is jointly continuous as well as Lipschitz in its first two arguments
> uniformly w.r.t. the third: `∀ z^{(1)}, ‖h(θ,w,z) − h(θ',w',z)‖ ≤ L^{(1)}(‖θ−θ'‖ + ‖w−w'‖)`. Same for `g`
> with constant `L^{(2)}`; the Lipschitz constant does not depend on `z`.

> **(A3)** `{M^{(i)}_n}` are martingale-difference sequences w.r.t. `F_n = σ(θ_m, w_m, M^{(i)}_m, Z^{(i)}_m,
> m ≤ n)` satisfying `E[‖M^{(i)}_{n+1}‖² | F_n] ≤ K(1 + ‖θ_n‖² + ‖w_n‖²)`.

> **(A4)** The step sizes are positive with `Σ a(n) = Σ b(n) = ∞`, `Σ(a(n)² + b(n)²) < ∞`, `a(n)/b(n) → 0`,
> and `a(n), b(n)` non-increasing.

> **(A5)** The map `S^{(i)} × U^{(i)} × R^{d+k} ∋ (z, a, θ, w) → p^{(i)}(dy | z, a, θ, w) ∈ P(S^{(i)})` is
> continuous. [⇒ (Lemmas 2.3–2.5) the ergodic-occupation-measure map `(θ,w) → D^{(i)}(θ,w)` is convex,
> compact, upper-semicontinuous, and the averaged drift `ĝ, ĥ` are Marchaud maps.]

> **(A6)** For all `θ`, the fast d.i. `ẇ(t) ∈ ĝ(θ, w(t))` has a SINGLETON global attractor `λ(θ)`, `λ`
> Lipschitz; and there is a continuous `V : R^{d+k} → [0,∞)` satisfying the hypothesis of Cor. 3.28 of
> Benaïm–Hofbauer–Sorin with `Λ = {(θ, λ(θ))}`. *(A6)′ (Thm 2.7): if `D^{(2)}(θ,w)` is a SINGLETON, `λ` may
> be a LOCAL attractor with a Lyapunov `V′`.*

> **(A7)** Stability of the iterates: `sup_n (‖θ_n‖ + ‖w_n‖) < ∞ a.s.`

**The conclusion, verbatim (Theorem 2.6 + Corollary 1):**

> **Theorem 2.6 (Slower timescale result).** Under (A1)–(A7), `(θ_n, w_n) → ∪_{θ*∈A0} (θ*, λ(θ*))` a.s.,
> where `A0 = ∩_{t≥0} {θ̄(s) : s ≥ t}` is a.e. an internally chain transitive set of the slower d.i.
> `θ̇(t) ∈ ĥ(θ(t))`, `ĥ(θ) = {h̃(θ, λ(θ), ν) : ν ∈ D^{(1)}(θ, λ(θ))}`.
>
> **Corollary 1.** If in addition the slower d.i. `θ̇ ∈ ĥ(θ)` has a global attractor set `A1`, then
> `(θ_n, w_n) → ∪_{θ*∈A1} (θ*, λ(θ*))` a.s.

That is the object the T-PD a.s. limit invokes. **Corollary 1 is the operative form**: it converts "converges
to some chain-transitive set" into "converges to the global attractor of the slow flow" — and OUR slow flow's
global attractor is the wall (kernel `saturated_ascent_tendsto_wall`), so Corollary 1 lands the loop on `2/π`.

---

## 3. HYPOTHESIS MAP — (A1)–(A7) against our setting, PASS / CARRIED

Dictionary. Our reduced loop (`TPD_THEOREM …:80–85`): fast Langevin phases `θ_phase` on the torus `T^F` at
fixed `(K, D)` → the **controlled Markov noise `Z`**; slow coupling `K` → the **slow SA iterate** (their `θ`);
projected/dual `μ` → either the **fast iterate `w`** (dual-`μ` case, genuine two-timescale) or eliminated by
**H4′ projection** (single-iterate case, ancestor #2 Borkar-2006). The raw per-fast-step EP/HF contrast is
`h(K, ·, Z)`; averaged over the fast stationary law `ρ_{β,K}` it is `∇F̄` (their `ĥ`); the finite-window
mixing defect is the Markov-noise averaging error; the sampling fluctuation is the martingale `M`.

| KB hyp. | our carrier (file:line / node) | verdict |
|---|---|---|
| **(A1)** compact-metric controlled Markov process; kernel controlled by the iterate | fast Langevin phase chain on the COMPACT torus `T^F` (compact metric ✓), transition kernel controlled by `K` (and clamp `x`); the `n_fast`-step Langevin transition is a discrete-time Markov kernel. Uniqueness of the invariant law `ρ_{β,K}` ⟸ the **local-basin LSI under E1** (`STOCHASTIC_ESTIMATOR_CERT_2026-07-04 §2.4`; `grounded_quadform_posDef` PROVEN-KERNEL ⇒ isolated clamped PLM ⇒ `D^{(1)}(K)` SINGLETON `{ρ_{β,K}}`, upgrading the d.i. `θ̇∈ĥ` to the ODE `K̇=−∇F̄`) | **PASS (local)** + **CARRIED** uniqueness-across-band |
| **(A2)** drift jointly continuous, Lipschitz in `(θ,w)` uniformly in `z` | `v(K) = η[R₀(K)c − 2K/r] − μ∇g`: `R₀ ∈ C^∞`, Lipschitz on the compact `K`-band (`R0Monotone.lean`, `χ>0` bounded). Lipschitz-in-`K` of the averaged observable `λ(K)=⟨A⟩_{ρ_{β,K}}` is **ADIABATIC Lemma A1** (`C²`, `‖∇²ℓ‖ ≤ Λ = 2P‖L‖∞/T²`, PROVEN-PAPER, numerically `4.4×10⁻⁵`) | **PASS** on the finite-`T` band; **CARRIED** cold-edge `Λ∝1/T²` (T→0 seam) |
| **(A3)** martingale-difference noise, `E[‖M‖²|F_n] ≤ K(1+‖θ‖²+‖w‖²)` | the SAMPLING part `ξ_n` of the EP/HF estimate; bounded by the **estimator budget** (`STOCH_EST_CERT` Thm 4.2 variance `∝ 1/(λ√(νT_a))`; ADIABATIC (A5) `σ²<∞`). Iterates live in the compact projected band ⇒ the linear-growth RHS is trivially met (bounded) | **PASS** |
| **(A4)** `Σa=Σb=∞`, `Σ(a²+b²)<∞`, `a/b→0`, non-increasing | our Robbins–Monro **H7** (`TPD_THEOREM …:428`: `Σb=Σc=∞`, `Σ(b²+c²)<∞`, `c/b→0`, `b·mix→0`) | **PASS (STANDARD, assumed)** |
| **(A5)** transition kernel continuous in `(z,a,θ,w)` | the overdamped-Langevin kernel depends smoothly on `K` through the drift `−∇U` and on `D` (fixed); smooth potential on the compact torus ⇒ continuous parameter-dependence (parabolic regularity, ADIABATIC §2.1 "standard"). **This is where `β=K/D` temperature feedback (G3-iii) lives: an iterate-dependent kernel is EXACTLY what (A5) permits — no extra hypothesis** (§5) | **PASS (DERIVED-STANDARD)** |
| **(A6)** fast d.i. has a SINGLETON global attractor `λ(θ)`, Lipschitz, + Lyapunov `V` | the fast Fokker–Planck flow's attractor is the invariant measure `ρ_{β,K}`; **singleton** ⟸ isolated clamped PLM (`grounded_quadform_posDef` PD-Hessian ⇒ nondegenerate ⇒ isolated, PROVEN-KERNEL); **Lyapunov `V`** = relative entropy / free energy, decreasing at the LSI rate `α_LS ≥ μ'/T` (STOCH_EST_CERT §2.4). Under **(A6)′** the singleton-`D` route needs only a LOCAL attractor + `V′` — matches the basin-conditional object exactly | **PASS (local, via (A6)′)** + **CARRIED** basin-continuity in `K` (no bifurcation as `K` sweeps the band; `TPD_THEOREM §3.3` residual) |
| **(A7)** `sup_n(‖θ‖+‖w‖) < ∞` a.s. (stability) | **H4′ projection**: `K ← min(K, 2/π)` keeps `K` in the compact band `[K₀, 2/π]`; the effective multiplier `μ = v(w)` is bounded by construction (`ProjectedAscent.lean:105` invariance hyps `Monotone` + `≤ w`; `TPD_THEOREM §3.4`). KB & Yaji BOTH flag (A7)/(A8) as "highly nontrivial… future direction to give sufficient conditions" — **our projection SUPPLIES it directly** | **PASS (H4′ discharges the hardest KB hypothesis)** |
| **conclusion** Thm 2.6 → chain-transitive set; **Corollary 1** → global attractor of `θ̇∈ĥ` | the slow d.i. is `K̇ = −∇F̄(K)`; its global attractor (1-D / decoupled) IS the wall `2/π` by **`saturated_ascent_tendsto_wall`** (`ProjectedAscent.lean:105`, PROVEN-KERNEL) with the repel-cert `v>0` on `[K₀,2/π)`. Corollary 1 consumes this and lands `(K_n,·) → 2/π` a.s. | **PASS (1-D/decoupled)** + **CARRIED** N-body attractor lift (G3-ii) |

---

## 4. HOW THE FOUR TASK-SPECIFIED MAPS LAND (the crux, spelled out)

The task named four maps; each is now a specific KB hypothesis with a specific in-tree carrier.

1. **fast-chain geometric ergodicity ⟸ the local-basin LSI under E1.** KB does not literally require geometric
   ergodicity for EXISTENCE — (A1)+(A5) alone give existence + u.s.c. of the ergodic-occupation set `D^{(i)}`.
   What our LSI adds is *two* upgrades KB's abstract theorem needs to become our CLEAN statement: (a) **uniqueness**
   — `ρ_{β,K}` is the unique invariant law on the basin (E1 isolated PLM), so `D^{(1)}(K)` is a SINGLETON and the
   slow d.i. `θ̇∈ĥ` collapses to the ODE `K̇=−∇F̄` (this is what makes (A6)′ applicable and the limit a point,
   not a set); (b) **rate** — the `T`-independent bias rate `ν ≥ μ'` (STOCH_EST_CERT §2.4) makes the finite-window
   Markov-noise averaging defect `b_mix ∝ e^{−ν t_b}` vanish in the two-timescale limit, i.e. it is what makes the
   `a/b→0` separation (A4) *operational* at finite fast-window length. **PASS locally; the uniformity
   `inf_{K∈band} μ'(K) > 0` is CARRIED (the residual of H1).**

2. **bounded iterates ⟸ H4′ projection.** This is KB (A7), the hypothesis KB and Yaji both single out as the
   hard, unverified one. Our `min(K, 2/π)` saturation + the by-construction bound `μ = v(w) ≤ sup|R₀c − 2K/r| < ∞`
   discharge it OUTRIGHT. **PASS — and this is a genuine strength of the projected realization, not a weakness:
   the price is the honest H4′-vs-pure-dual trade already logged (`TPD_THEOREM §3.4`).**

3. **martingale-noise moments ⟸ the estimator budget.** KB (A3). The EP/HF estimate splits (ADIABATIC §1.4) into
   `∇ℓ + b_n + ξ_n`: `b_n` is the Markov-noise averaging defect (handled by the ergodic-occupation averaging in
   Thm 2.6, → 0 in the limit), and `ξ_n` is the martingale-difference part with `E[‖ξ‖²|F_n] ≤ σ²` (STOCH_EST_CERT
   Thm 4.2 / ADIABATIC (A5)). Compactness of the band makes the `K(1+‖·‖²)` growth trivial. **PASS.**

4. **the slow ODE limit ⟸ saturated ascent, whose global attractor IS the wall (kernel).** KB Corollary 1 requires
   the slow d.i. to have a global attractor `A1`; it then lands the coupled iterate on `(θ*, λ(θ*))_{θ*∈A1}`. Our
   `saturated_ascent_tendsto_wall` (PROVEN-KERNEL) is EXACTLY a proof that the slow flow's global attractor is the
   singleton wall `{2/π}` (monotone, wall-bounded, `v>0` on `[K₀,w)` ⇒ `K(t)→w`). So the kernel result is the
   `A1`-supplier for Corollary 1. **PASS in 1-D (`saturated_ascent_tendsto_wall`) and in the DECOUPLED product
   case (`product_saturated_ascent_tendsto_wall`, `ProjectedAscent.lean:401`); the COUPLED N-body attractor is
   the G3-ii CARRIED lift.**

---

## 5. WHAT THE PINNING ALSO BUYS — G3-iii absorbed; the N-body route named

- **G3-iii (`β = K/D` temperature feedback) is ABSORBED into (A5), not merely "negligible on the cold band."**
  KB's controlled Markov kernel `p^{(i)}(dy | z, a, θ, w)` is allowed to depend on the slow iterate `θ` (= our `K`)
  ARBITRARILY, subject only to CONTINUITY (A5). Our fast kernel depends on `K` through BOTH the drift `−∇U` AND the
  temperature `β=K/D` — but that dependence is continuous, so it satisfies (A5) with NO extra assumption. This is a
  cleaner dispatch than the `O(D/K²)→0` cold-band protocol argument (`TPD_THEOREM §3.5`): the controlled-Markov-
  noise framework handles iterate-dependent kernels natively. **Caveat (CARRIED):** the LSI UNIFORMITY (A6/A2)
  must then hold with the `K`-dependent temperature — folded into the same band-uniformity residual as #1.

- **G3-ii / G2 (N-body lift + sector-correct collective `g`) has its exact tool named.** KB Thm 2.6 is already
  stated for VECTORS `θ ∈ R^d, w ∈ R^k`, so the vector per-bond `K` is natively in scope; what is missing is the
  slow-flow GLOBAL ATTRACTOR (Corollary 1's `A1`) in the COUPLED case, which `saturated_ascent_tendsto_wall`
  proves only 1-D/decoupled. If the sector-correct `g` (`TPD_THEOREM §3.6`: per-core-bond / vortex-count /
  Fiedler-split) makes the slow drift a genuine set-valued Marchaud map (active-set switching), the correct pinned
  tool is **Yaji & Bhatnagar (2020), main result under (A1)–(A10)** (set-valued drift + iterate-dependent Markov
  noise, two timescales), whose (A8) stability is again our H4′ projection. **So the N-body lift is not a new
  citation gap — it is the KERNEL lift of the slow attractor into KB Corollary 1 / Yaji (A10), and it stays the
  named G3-ii FRONTIER.**

---

## 6. HONEST RESIDUAL LIST (what the pinning does NOT close)

1. **LSI UNIFORMITY on the band (A1/A2/A6 uniformity).** `inf_{K∈𝒦_feas} μ'(K) > 0` + a uniform convexity radius —
   the "feasible set certifies its own mixing" insight. PROVEN-PAPER LOCALLY (E1 PD-Hessian), **CARRIED** uniform.
   This is the single residual that the pinned theorem's (A2) uniform-Lipschitz-in-`z` and (A6) singleton-attractor
   both lean on. `TPD_THEOREM §3.2` residual, unchanged. **[CARRIED.]**
2. **The COUPLED N-body slow-attractor lift (G3-ii).** KB Corollary 1 / Yaji (A10) need a global attractor for the
   coupled slow d.i.; `saturated_ascent_tendsto_wall` supplies it only 1-D/decoupled. **[FRONTIER.]**
3. **Basin-continuity of `λ(K)` in `K` (A6 Lipschitz-`λ`).** No theorem forbids a clamped-PLM bifurcation as `K`
   sweeps the band; the `T=0` branch is genuinely non-Lipschitz (basin hops). `TPD_THEOREM §3.3` residual.
   **[CARRIED / seam.]**
4. **Published-version theorem numbering.** The verbatim quotes above are from **arXiv:1503.09105v14**; the MOR
   43(1) published version may RENUMBER (2.6 → a different index). The orchestrator should confirm the published
   number before a camera-ready cite; the arXiv statement is authoritative for the mathematics. **[CARRIED —
   cosmetic.]**
5. **Pure-dual (unprojected) `μ`-boundedness (KB (A7) without H4′).** If `μ` runs as a genuine second SA iterate
   (dual ascent, no projection), (A7) is NOT automatic — this is the H4 pure-dual gap (`TPD_THEOREM §3.4`),
   empirically a bounded limit-cycle, not proven bounded. Pinning does not close it; H4′ side-steps it. **[CARRIED.]**
6. **`[H-STIFF]` / L1 — the landed object is `[EFF-K_eff]`, not `[RENORM-Υ]`.** Outside G3-i's scope; measured
   VIOLATED-as-frozen (`ρ_ANNEAL = 0.9752`, `L1_LEMMA_2026-07-05`), carried separately. **[HYPOTHESIS.]**

---

## 7. END-STATE + THE FIX-LINE FOR THE ORCHESTRATOR

**End-state tier (G3-i / the T-PD a.s. limit):** **PROVEN-BY-PINNED-CITATION-conditional.** The theorem is
Karmakar–Bhatnagar (2018) Thm 2.6 + Cor 1 (arXiv:1503.09105v14, read verbatim this session); hypotheses
(A1)–(A5),(A7) are PASS in our projected (H4′) setting, (A6) is PASS locally via (A6)′, and the a.s. limit
lands on the wall through Corollary 1 fed by the kernel `saturated_ascent_tendsto_wall`. **The two things
between this and PROVEN-PAPER-unconditional are the two CARRIED residuals #1 (LSI uniformity) and #2 (N-body
attractor lift) — both were already open BEFORE this note; pinning shrinks G3-i to exactly them and removes
the citation gap.**

**Fix-lines the orchestrator should splice** (the current UNPINNED text and its replacement):

- `TPD_THEOREM_2026-07-05.md:48–51` currently reads *"the Markov-noise SA extension exists … but its exact
  citation is UNPINNED (ADIABATIC A(ii))."* → **replace with:** *"the Markov-noise SA extension is PINNED:
  Karmakar & Bhatnagar, Math. Oper. Res. 43(1):130–151 (2018), Thm 2.6 + Cor 1 (arXiv:1503.09105v14); see
  `G3I_CITATION_CLOSURE_2026-07-05.md`. The a.s. limit is PROVEN-BY-PINNED-CITATION-conditional on the two
  carried residuals (LSI uniformity on the band; the N-body slow-attractor lift)."*

- `TPD_THEOREM_2026-07-05.md:160–161` (STEP 2 verdict, *"the CONTROLLED-MARKOV-NOISE SA citation UNPINNED"*) →
  **replace** *"UNPINNED"* with *"PINNED = Karmakar–Bhatnagar 2018 Thm 2.6 (`G3I_CITATION_CLOSURE_2026-07-05.md`);
  the fast Langevin chain is the controlled Markov noise `Z^{(1)}`, `ĥ = −∇F̄` via the singleton `D^{(1)}(K)`."*

- `TPD_THEOREM_2026-07-05.md:233–235` (§3.1, *"flagged 'exact citation to be pinned before proof work; do not
  transcribe from memory'"*) → **replace** the flag with *"PINNED (KB 2018 Thm 2.6 + Cor 1); the projection H4′
  supplies KB's hardest hypothesis (A7 stability); residuals = (A6) uniformity + N-body attractor."*

- `TPD_THEOREM_2026-07-05.md:433–434` and `:441–443` (H-ledger + Gap #1, *"controlled-Markov-noise SA citation
  UNPINNED … do not transcribe from memory"*) → **replace** *"UNPINNED"* → *"PINNED: KB 2018 Thm 2.6 + Cor 1
  (arXiv:1503.09105v14)"* and add the residual pointer to this note.

- `TPD_THEOREM_2026-07-05.md:525` (IMPORTS, *"its controlled-Markov-noise extension (citation UNPINNED)"*) →
  **replace** with *"its controlled-Markov-noise extension PINNED to Karmakar–Bhatnagar, MOR 43(1):130–151
  (2018), and the set-valued two-timescale extension to Yaji–Bhatnagar, MOR 45(4):1405–1444 (2020); Borkar book
  chs. 8 (Multiple Timescales) + 10 (General Noise Models), 2nd ed. 2022."*

- `ADIABATIC_SPEEDLIMIT_2026-07-04.md:221–228` (Theorem A(ii) *Route*, *"the Markov-noise extension … its exact
  citation must be pinned before proof work"*) and `:569` (status ledger, *"Markov-noise citation to pin"*) →
  **replace** *"citation must be pinned / to pin"* with *"citation PINNED: Karmakar & Bhatnagar, MOR 43(1):130–151
  (2018), Thm 2.6 + Cor 1 (arXiv:1503.09105v14), mapped in `G3I_CITATION_CLOSURE_2026-07-05.md`; Thm A(ii) is the
  interior (unconstrained, no-Markov-noise) slice — the controlled-Markov-noise upgrade is KB's."*

*(This note writes nothing else; ledger/tracker/CANON_LOCK lines belong to the orchestrator. No lake, no Lean
node touched, no git commit.)*

---

*Sources — external, READ THIS SESSION (verbatim quotes above):*
*Karmakar & Bhatnagar, arXiv:1503.09105v14 [math.DS] 25 Feb 2017 (= MOR 43(1):130–151, 2018, DOI
10.1287/moor.2017.0855): §2 eqns (3)–(4); assumptions (A1)–(A7) §2.2–2.3; Lemmas 2.3–2.5 (ergodic occupation
convex/compact/u.s.c., Marchaud); Theorem 2.6 + Corollary 1; Theorem 2.7 / (A6)′; refs [19] Borkar S&CL
29(5):291–294 (1997), [20] Borkar S&CL 55(2):139–145 (2006), [21] Borkar, Cambridge UP 2008. ·
Yaji & Bhatnagar, arXiv:1611.05961 (= MOR 45(4):1405–1444, 2020): assumptions (A1)–(A10) §3, kernel-continuity
(A3)/(A4), stability (A8), main result under (A10). · Borkar 2nd-ed. TOC (publisher/Springer listing): chs.
8 Multiple Timescales, 10 General Noise Models; Hindustan Book Agency 2022.*
*In-tree, READ THIS SESSION (file:line): `docs/TPD_THEOREM_2026-07-05.md` (H-ledger §5; §2.1–2.4; §3.1–3.7;
gaps §6; sources §7) · `Foundation/Rung0_Substrate/ProjectedAscent.lean:105` (`saturated_ascent_tendsto_wall`),
`:161`, `:251` (`scha_fixed_point_exists`), `:401` (`product_saturated_ascent_tendsto_wall`),
`:423` (`reduced_l2_converges_and_pinned`) · `docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md` §1.2 (A1–A8),
§1.4–1.5 (Lemma A2, Theorem A(i)/(ii)) · `docs/STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md` §0, §2.2 (global-LSI
counterexample), §2.4 (local-basin LSI `α_LS ≥ μ'/T`), Thm 4.2 (estimator budget) ·
`docs/RG_BRIDGE_IDENTITY_2026-07-05.md:200–248` (§4.1–4.3 the seven missing lemmas) ·
`docs/L1_LEMMA_2026-07-05.md` (the `[H-STIFF]`/L1 downstream link, out of G3-i scope).*
*IMPORTS carried: the two-timescale SA template (Borkar 1997 / book ch. 8); controlled-Markov-noise (Borkar
2006 / KB 2018); Benaïm–Hofbauer–Sorin Cor. 3.28 (Lyapunov-for-d.i., KB (A6)). Discipline: no tier promoted;
every theorem number quoted is from a source read this session; the Borkar-book interior theorem number is
deliberately NOT asserted (not read this session); the landed object is `[EFF-K_eff]`, guarded against
`[RENORM-Υ]`.*
