# CAPACITY × GENERATION MATH — the m^D count as finite combinatorics, and rolling-generation as iterated clamped relaxation, both made derivation-ready (2026-07-08)

**STATUS: THEORY / SCOPING. No lake, no Lean edit, no kernel node touched, no rig run, no heavy compute,
no git commit.** This document does two things and nothing more. **(A)** It states the `m^D` nested-torus
capacity count as a *finite-combinatorics* counting problem — an exact product recurrence with a closed
form — separates the part that is a **theorem** (the count) from the part that is a **conjecture** (that
the dynamics realizes the count), writes the **Lean-node shape** the count would take, and **reconciles
the count with the measured DEPTH-NEUTRAL verdict** (the crux the task names). **(B)** It makes the
rolling-generation math precise *before the experiment is built*: generation = iterated clamped
relaxation; it states the **contraction / stability condition** for a stable stream, the **edge condition**
(bounded vs diverge vs collapse), and the **working-memory-decay** law (a physical decay rate, not a
window), and tiers every piece STANDARD-lit / DERIVED-here / OPEN.

It imports the Lean kernel, the two source theory docs, and the fired rig verdict **READ-ONLY**. Every
`file:line` below was opened and read this session; nothing is attributed to a source not on disk
(**INTEGRITY SCAR** honored). The published-literature anchors (Geshkovski, Nunley, Acebrón,
Watanabe–Strogatz) are cited *as logged in the source docs* (`ATTENTION_CORRESPONDENCE §6.1`,
`GENERATION_AS_ROLLING_RELAXATION §5`, `NPD_BAND_CAPACITY §1`) and are **NOT re-verified against the web
here**.

**Kernel node count: 124 before, 124 after (`generated/registry.yaml:4`, `node_count: 124`, HEAD ~ef9a11d).
This document adds no formal object.**

**Tier legend (never rounded up; a NULL is a result):**
`PROVEN-KERNEL` (a named Lean theorem, blessed-three axiom basis `{propext, Classical.choice, Quot.sound}`)
· `PROVEN-PAPER` (standard theorem or kernel-adjacent result carried at paper level) · `DERIVED-here`
(elementary math under stated assumptions) · `STANDARD-lit` (published, cited in a source doc, not
re-verified here) · `CARRIED / IMPORTED` (used, not derived — e.g. the value `2/π`) · `MEASURED` (read from
a fired rig, scale + caveat stated) · `CONJECTURE-ours` (named, unproven). **The single discipline running
through both parts: representation ≠ barrier-stable storage.** `m^D` is a ceiling; the DEPTH-NEUTRAL
verdict is the standing evidence that the ceiling is NOT the dynamical capacity.

---

# PART A — THE m^D CAPACITY COUNT AS FINITE COMBINATORICS

## A.1 The object to be counted (stated so the count is a pure combinatorics problem)

The nested-torus slow manifold is a **rooted tree of collective circles** (`NPD_BAND_CAPACITY §1.2`,
verified). Each phase-locked cluster collapses `T^{|C|} → S¹` to one collective phase (Kuramoto
order-parameter / Watanabe–Strogatz reduction, `STANDARD-lit`); `k` clusters give a slow manifold `T^k`;
clusters-within-clusters give the **NPD tree** whose recursion is the kernel object `npd`
(`NestedDepth.lean:198`) and whose depth is bounded by `npd comp n ≤ n` (`npd_le`, `NestedDepth.lean:238`
— the honest multi-way bound, **not** `log₂ n`). Two conventions are fixed, not smuggled (§1.2):

- **Gauge.** The whole-system rotation `θ_i ↦ θ_i + c` is a symmetry; the tree's ROOT circle carries no
  address. Every addressing coordinate is a *relative* phase of a child w.r.t. its parent.
- **Per-tier alphabet.** A collective circle is not a continuum: a noise floor `δθ` tiles it into
  `m ≈ 2π/δθ` distinguishable positions. `m` is a property of the *coordinate*, so distinct tiers may
  carry distinct `m_ℓ` (`NPD_BAND_CAPACITY §2.1`, the von Mises Fisher derivation `m ≈ 2π√(n_eff κ r)`,
  `DERIVED-here`).

**Reduction to counting.** Fix the tree shape: depth `d`, and at tier `ℓ ∈ {1,…,d}` a per-circle
resolution `m_ℓ ∈ ℕ`. The number of **distinguishable joint coordinates along a root→leaf address chain**
is the number of ways to pick one resolvable sector at each of the `d` tiers — a product of finite
alphabets. This is a **counting problem**: no dynamics, no analysis, just `ℕ`-arithmetic once
`(d, {m_ℓ})` are given. That is what makes it Lean-able as finite combinatorics.

## A.2 The exact recurrence and closed form [DERIVED-here — the count is elementary and exact]

Let `N(ℓ)` be the number of distinguishable addresses using the top `ℓ` tiers. Each added tier multiplies
the alphabet by its own resolution:

```
        N(0) = 1                            (the gauge root carries no address)
        N(ℓ) = m_ℓ · N(ℓ−1)                 (RECURRENCE — one relative coordinate per tier)
   ⇒    N_addr(d) = ∏_{ℓ=1}^{d} m_ℓ         (CLOSED FORM — product over tiers).
```

**Uniform-resolution special case (the `m^D` headline).** If every tier resolves the same alphabet
`m_ℓ ≡ m`, then

```
        N_addr(d) = m^d       (address-chain reading, D = D_chain = d).
```

**The two honest exponent bounds (from `NPD_BAND_CAPACITY §2.2`, carried).** The address-chain count uses
`D_chain = d` independent relative coordinates; the raw geometric ceiling that treats every leaf circle as
an independent usable coordinate is `D_full = (#leaves) − 1 = b^d − 1` (one gauge circle removed, `b` =
branching). So

```
        d  =  D_chain  ≤  D  ≤  D_full  =  b^d − 1,          N_addr ≈ m^D.
```

**The branching-vs-resolution merge rule (carried).** A tier with `b` children uses `b` of its `m`
resolvable sectors, so it can address only `min(b, m)` children; **when `b > m` the finest branches merge**
— the exact degradation the deep-substrate diagnosis measured at the finest tier (`b=4`, recovery
`1.000 → 0.904` as `m_finest → 4`; `DEEP_SUBSTRATE_DIAGNOSIS §2.1`, `NPD_BAND_CAPACITY §3`).

The recurrence, the closed form, the uniform case, and the two-sided exponent bound are **exact elementary
arithmetic**. None of them is in doubt; the whole burden of honesty is in A.3 and A.5.

## A.3 What is a THEOREM vs what is the CONJECTURE

**THEOREM (finite combinatorics, Lean-able).** *Given* the tree shape `(d, {m_ℓ})` — i.e. *given* that
tier `ℓ` resolves `m_ℓ` distinguishable sectors — the address count is exactly `∏_ℓ m_ℓ`, with the closed
form, the uniform reduction `m^d`, and the bound `d ≤ D ≤ b^d − 1`. This is a statement about **counting
resolvable representations of the geometry**. It requires only `ℕ`-arithmetic and the tree structure that
is already the kernel's `npd` recursion.

**Two INPUTS that are DERIVED-here, not proven-kernel** (they feed the theorem its `m_ℓ`, so the theorem
is only as sharp as they are):

- `m_ℓ ≈ 2π√(n_eff κ r)` (von Mises Fisher information `I_F = κr`, Cramér–Rao; `NPD_BAND_CAPACITY §2.1`,
  assumptions A1–A3). At the BKT operating point `r = R₀(2/π) = 0.30320246` (**PROVEN-KERNEL**:
  `R0_two_div_pi_bound`, `R0Interval.lean:253`, `R₀(2/π) ∈ (0.3031,0.3033)`), giving `m ≈ 2.8√n_eff` —
  **modest**, order tens, growing only as `√n_eff`. The value `2/π` itself stays `IMPORTED`
  (`ITEM4_RIGOROUS_STATUS §V-JUMP`).
- The tree shape `(d, {m_ℓ}, b)` is read from the substrate (an instrument output), not derived.

**THE CONJECTURE (named, and the whole point of A.5).**

> **CONJECTURE-ours [m^D-DYNAMICAL].** That `N_addr ≈ m^D` is the capacity of the DYNAMICS — the number of
> addresses that are *stored behind escape barriers over the retention horizon* — and not merely the number
> the geometry can *represent* at an instant.

Storage requires each address to sit behind a Kramers escape barrier `ΔH` taller than the noise can cross
in the retention horizon `τ_e ~ exp(ΔH/D)` (`NPD_BAND_CAPACITY §5`, Lemma-3.3 stability). The count `m^D`
certifies *resolvability*, not *barrier-stability*. Therefore, as a strict inequality we can already write:

```
        N_addr(dynamical, barrier-stable)   ≤   m^D   (the representational CEILING).
```

**A.5 is the measurement of how strict this inequality is with respect to DEPTH.** The DEPTH-NEUTRAL
verdict says: strict enough that the depth-scaling of the two sides **diverges**.

## A.4 The Lean-node shape the count would take (specification only — NOT built here)

A future rung-clean node (Rung 0, blessed-three, no `sorry`) would formalize *only the ceiling*, never the
dynamical capacity. The natural shape, building on `NestedDepth.lean`:

```lean
-- per-tier resolution as a finite alphabet; tiers indexed 1..d
-- addrCount m d  :=  ∏_{ℓ ∈ Finset.range d} m ℓ         (Finset.prod over tiers)
def addrCount (m : ℕ → ℕ) (d : ℕ) : ℕ :=
  ∏ ℓ ∈ Finset.range d, m ℓ

-- (1) THE RECURRENCE — one line, Finset.prod_range_succ
theorem addrCount_succ (m : ℕ → ℕ) (d : ℕ) :
    addrCount m (d + 1) = m d * addrCount m d := by
  simp [addrCount, Finset.prod_range_succ, Nat.mul_comm]

-- (2) THE UNIFORM CLOSED FORM  m^d
theorem addrCount_uniform (M d : ℕ) (m : ℕ → ℕ) (hm : ∀ ℓ, m ℓ = M) :
    addrCount m d = M ^ d := by
  simp [addrCount, hm, Finset.prod_const, Finset.card_range]

-- (3) THE DEPTH IS BOUNDED BY THE KERNEL NPD BOUND — d ≤ npd comp n ≤ n
--     ties the exponent axis to  NestedDepth.npd_le  (NestedDepth.lean:238):
--     the number of addressable tiers can never exceed the node count.
--     (A `theorem addrDepth_le_nodes` would compose  d ≤ npd  with  npd_le.)

-- (4) THE TWO-SIDED EXPONENT BOUND  m^d ≤ N_full ≤ m^(b^d − 1)   for uniform m ≥ 1, b ≥ 1
--     (Nat.pow_le_pow_right on the exponent inequality d ≤ b^d − 1).
```

**Honest boundary the node must carry in its docstring (load-bearing).** `addrCount` counts
**resolvable representations of the nested torus**, i.e. an UPPER BOUND on capacity. It is **not** the
barrier-stable dynamical capacity; the gap between them is `CONJECTURE-ours [m^D-DYNAMICAL]`, and the
DEPTH-NEUTRAL measurement (A.5) is evidence the gap is depth-*divergent*. A Lean node here would be a
**ceiling theorem** and nothing more — exactly the same discipline by which `kuramoto_coherent_critical_strict`
(`GroundedLaplacian.lean:377`) proves a strict local minimum yet its docstring states plainly *"what is NOT
claimed anywhere: that the dynamics reaches such a point."* The count node inherits that exact caveat.

**Anti-circularity note.** `addrCount` derives its VALUE from `m_ℓ`, which is read from the substrate, and
from `d`, which is `npd`. Neither `2/π` nor any hypothesis-binder value enters the *count* — the count is
pure `ℕ`-arithmetic. The IMPORTED `2/π` appears only in the *input* `m` (via `r = R₀(2/π)`), and there only
through the already-kernel-certified `R0_two_div_pi_bound`. No derived value is smuggled into a hypothesis
binder (the `NK_CONDITIONAL` / `nk_jump` discipline is respected because this node proves a *count*, not the
BKT value).

## A.5 THE CRUX — reconciling the m^D count with the fired DEPTH-NEUTRAL verdict

**The verdict is real and it fired.** `experiments/ep_kuramoto/deep_substrate_results.json`, key
`H_MEM.VERDICT` (read this session):

```json
{ "TOKEN": "DEPTH-NEUTRAL",
  "tau_e_by_arm": {"A0": 2.439, "A1": 3.093, "A2": 2.781},
  "tau_ratio_A2_over_A0": 1.140, "tau_monotone_up": false,
  "PER_TIER_BANDS": false, "power_preserved": false, "power_degraded": false,
  "npd_ladder": [1, 2, 3] }
```

DEPTH-NEUTRAL is the frozen H-MEM token `0.7 ≤ τ_e(A2)/τ_e(A0) ≤ 1.5` with shape unchanged
(`DEEP_SUBSTRATE_PREREG §6`, read): **the memory horizon `τ_e` is flat across the NPD ladder — memory is
set by the operating point, not the nesting.** The realized NPD ladder is a genuine `1/2/3` (`npd_ladder`),
so this is a real dose-response over *realized* depth, not a construction artifact.

### A.5.1 The two quantities measure orthogonal things — and their depth-scaling DIVERGES

Put the count and the verdict side by side over the SAME ladder:

| quantity | what it measures | depth-scaling | status |
|---|---|---|---|
| `N_repr = ∏ m_ℓ ≈ m^d` | how many addresses the geometry can *hold at an instant* | **GROWS** with `d` (A.2) | ceiling; matches eigenVECTOR recovery `1.000→0.904` at the finest tier (`DEEP_SUBSTRATE_DIAGNOSIS §2.3`) |
| `τ_e` (H-MEM) | how *long* any single address survives | **FLAT** with `d` (`DEPTH-NEUTRAL`, ratio 1.14) | `MEASURED` (boundary; see A.5.3) |

They are not in contradiction; they are **decoupled axes**. `N_repr` is representational *breadth*; `τ_e`
is temporal *depth*. DEPTH-NEUTRAL says depth buys breadth **at fixed retention** — you can resolve
exponentially more addresses by nesting, but none of them lasts longer than the operating-point correlation
time. This is the *direct, measured form* of `representation ≠ barrier-stable storage`: the very split the
diagnosis already showed structurally (eigenVECTORS segment the fine tier at 0.904 **after** the
eigenVALUE gap — the barrier proxy — has closed to 1.64, `DEEP_SUBSTRATE_DIAGNOSIS §2.3, §3`).

### A.5.2 The mechanism that makes them diverge [DERIVED-here from the diagnosis's own gap law]

Why does `N_repr` grow while `τ_e` stays flat? The fine-tier addresses that inflate `m^d` are **exactly the
ones with the shallowest barriers**:

1. **Barrier ≈ spectral gap.** A tier mode's Kramers barrier `ΔH` is set by its spectral gap (its isolation
   from the continuum). The diagnosis measured the finest-tier gap closing fastest:
   `gap_ratio ≈ c₀·contrast/L`, `c₀ ≈ 2.5` (`DEEP_SUBSTRATE_DIAGNOSIS §2.2`), finest tier smallest gap.
2. **Small gap ⇒ shallow barrier ⇒ short survival.** `τ_e ~ exp(ΔH/D)` (Arrhenius). The deep, fine
   addresses have the smallest `ΔH`, so they wash out *within* the same `τ_e` — they add to `N_repr` (the
   eigenvectors still segment them) but not to the retained horizon.
3. **The longest-lived mode is the COARSEST (tier-1), whose `τ_e` is depth-independent.** So adding depth
   piles up shallow-barrier fine addresses on top of a depth-invariant coarse survival time → `τ_e` FLAT
   (DEPTH-NEUTRAL) while `N_repr` GROWS.

**Consequence for the conjecture.** `CONJECTURE-ours [m^D-DYNAMICAL]` in its **strong form** — that the
barrier-stable dynamical capacity inherits the `m^d` depth-scaling — is **REFUTED-ON-THIS-VEHICLE** (the
quenched 2D-torus at the fair G-DEG budget) by DEPTH-NEUTRAL. The barrier-stable capacity is dominated by
the coarse, depth-independent modes:

```
        N_dyn(barrier-stable over τ_e)  is  DEPTH-FLAT   (this vehicle),
        while  N_repr = m^d  GROWS.
        ⇒  the CEILING inequality  N_dyn ≤ m^D  is depth-DIVERGENT, not tight.
```

This is not a demotion of the count — the count stands exactly as the representational ceiling it always
claimed to be (`NPD_BAND_CAPACITY §5` already forbade reading it as dynamical). DEPTH-NEUTRAL simply
*measures the gap the conjecture flagged* and finds it opens with depth. The honest one-liner:
**depth is a representational resource but not (on this vehicle) a retention resource.**

### A.5.3 Honest caveats on the DEPTH-NEUTRAL measurement (do not round the verdict up)

The verdict is **boundary-grade**, and the reconciliation must carry that:

- **The ratio sits on the DEPTH-NEUTRAL/DEPTH-EXTENDS boundary.** The recorded verdict used
  `tau_ratio = 1.14` (a representative), but the **3-seed mean is `τ_e(A2)/τ_e(A0) ≈ 1.535`** (seed-101/102/103
  A2/A0 = 1.14 / 1.06 / 1.76; A0 mean 3.99, A2 mean 6.13 — computed this session from `H_MEM.per_seed`),
  which *just crosses* the 1.5 DEPTH-EXTENDS threshold, driven by seed 103's 1.76. The token is
  DEPTH-NEUTRAL but it is **not comfortably interior**; a wider seed set could flip it.
- **All shape tokens came back AMBIGUOUS** (`shape_by_arm` all `AMBIGUOUS(...)`, `power_preserved:false`).
  The power-law-memory shape the substrate is *supposed* to carry at criticality is **not cleanly
  established** in this run — so the retention claim rests on `τ_e` point estimates whose functional form
  is unresolved. `PER_TIER_BANDS:false` and `band_count` even DROPS A0→A2 (3→2), the opposite of the
  per-tier-band prediction.
- **Scope.** DEPTH-NEUTRAL is QUENCHED (imprint-and-freeze, `DEEP_SUBSTRATE_PREREG §7.4`) on a 2D torus.
  The diagnosis (§3) is explicit that a **grown** substrate could restructure the graph and open a
  scale-invariant gap that reweight-on-a-fixed-torus cannot — so the strong-form refutation is
  *on-this-vehicle*, not universal. Whether a grown/sustained substrate makes `τ_e` depth-scaling is the
  deliberately-split open question.

**Net reconciliation (tiered).** `N_repr = m^d` GROWS — `DERIVED-here` (count) + `MEASURED` (eigenvector
recovery). `τ_e` is DEPTH-FLAT — `MEASURED`, boundary-grade, shape AMBIGUOUS. The strong-form
`[m^D-DYNAMICAL]` conjecture is `REFUTED-ON-THIS-VEHICLE` for the *depth-scaling* of barrier-stable
capacity; the count survives untouched as the representational ceiling. The mechanism (shallow-barrier fine
tiers) is `DERIVED-here` from the diagnosis's gap law and is itself falsifiable (a persistence instrument,
not a recovery instrument, is the clean test — `NPD_BAND_CAPACITY §5`).

---

# PART B — ROLLING-GENERATION MATH, DERIVATION-READY

## B.1 The generation map: iterated clamped relaxation (formal statement)

Generation and binding are the same primitive at two speeds (`GENERATION_AS_ROLLING_RELAXATION §3`,
`CONJECTURE-ours`): **binding = one settle under a fixed clamp set; generation = a rolling sequence of
settles under a clamp set that accretes one committed output per step.** The binding rig already implements
the settle exactly (`binding_by_relaxation.py`, read this session): `settle_offset` is one `T=0` gradient
relaxation on `H(θ) = −Σ_{bonds} w_ij cos(θ_i − θ_j − Δ_ij)` with the clamp realized as a zeroed gradient on
clamped sites (`:431-450`), and `arm_sequential` (`:487-532`) is *already* the commit-and-append iterated
form (settle → decode a free slot → freeze it as a new clamp → re-settle). So generation needs **no new
mechanism** — only the outer loop the sequential arm already runs.

Formally, index generation steps `k = 0, 1, 2, …`. State at step `k`: a clamp set `C_k ⊆ V` (prompt +
committed tokens) with clamped phases `θ_{C_k}`, and the free set `F_k = V ∖ C_k`. One step is:

```
  (settle)   θ*_{F_k}  =  argmin_{θ_F}  H(θ_F ; θ_{C_k})        — one gradient-flow relaxation
  (commit)   pick s ∈ F_k,  v_s = decode(θ*_s),  θ_s ← codeword(v_s)
  (accrete)  C_{k+1} = C_k ∪ {s},   F_{k+1} = F_k ∖ {s}.
```

The trajectory of interest is the **stream** `(θ*^{(0)}, θ*^{(1)}, …)` of settled configurations. "A stable
stream" = this trajectory stays bounded and non-degenerate (neither diverges nor collapses to a repeated
token). B.2–B.4 give the conditions.

## B.2 The single-settle contraction condition [PROVEN-KERNEL — the grounded Hessian is PD]

Each settle relaxes `F` under `θ_C` clamped. Near a coherent clamped critical point `θ*`, linearize the
gradient flow `dθ_F/dt = −∇_F H`:

```
        dξ/dt  =  −∇²_FF H(θ*) · ξ  =  −L_FF · ξ ,      ξ = θ_F − θ*_F,
```

where `L_FF` is the **grounded (clamped-support) weighted Laplacian** with effective weights
`w_ij = K_ij cos(θ*_i − θ*_j)`. The kernel proves `L_FF` is **positive definite** exactly when the coherent
weight + grounding hypotheses hold:

- **`PROVEN-KERNEL` `kuramoto_clamped_hessian_posdef`** (`GroundedLaplacian.lean:349`): if
  `w_ij ≥ 0` on every `F`-incident pair (`hw`) and **every free vertex reaches a clamped vertex through
  positive-weight edges** (`hconn`, `ReflTransGen`), then `d²/dt²|₀ H(θ + t·x) > 0` for every nonzero
  free-supported direction `x` — i.e. `∇²_FF H(θ*) ≻ 0`. Its abstract core is
  **`clamped_dirichlet_posDef`** (`GroundedLaplacian.lean:147`): the clamped Dirichlet form
  `Σ_ij w_ij (x_i − x_j)²` is `> 0` for `x ≠ 0` supported in `F` under exactly those two hypotheses.
- The **coherence tie**: `τ*`-coherence gives `cos(θ_i − θ_j) ≥ R₀(2/π) = 0.3032 > 0`
  (`kuramoto_clamped_hessian_posdef` docstring; `not_splits_of_coherent` `NestedDepth.lean:138`;
  `R0_two_div_pi_bound` `R0Interval.lean:253`), so on positive couplings coherent bonds satisfy `hw` with
  margin — the operating point *supplies* the contraction hypothesis.

**The contraction condition (DERIVED-here from the kernel node).** `L_FF ≻ 0` ⇒ the linearized settle
contracts geometrically with rate `λ_min(L_FF)` (the Fiedler value of the clamped block):

```
        ‖ξ(t)‖  ≤  e^{−λ_min(L_FF)·t} ‖ξ(0)‖ ,      λ_min(L_FF) > 0  ⟺  every free vertex is
                                                     coherently grounded to a clamp (hconn).
```

So a single settle **converges to a unique local fixed point iff the clamp coherently grounds the free
set** — precisely `hconn`. Convergence of the *nonlinear* flow to the critical set is unconditional
(`PROVEN-KERNEL` `kuramoto_converges_to_PLMs`, `KuramotoFlowGlobal.lean:338`; via `LaSalle`
`lasalle_gradientFlow_omegaLimit_subset_critical` `LaSalle.lean:74` and the descent
`kuramoto_gradientFlow_descent` `Kuramoto.lean:110`); the PD Hessian upgrades "critical set" to "isolated
strict minimum" (`kuramoto_coherent_critical_strict` `GroundedLaplacian.lean:377`). The one thing the
kernel is explicit it does NOT prove: that the dynamics *reaches* such a point (`GroundedLaplacian.lean:376`
docstring) — carried as the E1 gap.

## B.3 The edge condition for the STREAM — bounded vs diverge vs collapse

The single-settle contraction (B.2) guarantees each step lands; the **stream** stability is a separate,
sharper condition. Because phases live on the compact torus `(S¹)^V`, the stream **cannot diverge to
infinity** — the maximum principle for the grounded Laplacian makes the harmonic extension
`θ*_F = −L_FF^{-1} L_FC θ_C` a *weighted average* of clamped phases (operator norm `≤ 1`), so committed
values stay in the convex hull of prior ones. "Diverge" is therefore not the failure mode; the two real
failure modes are set by `λ_min(L_FF)` relative to the operating point:

- **COLLAPSE (ordered regime, `λ_min(L_FF)` large).** A large spectral gap snaps the free field rigidly to
  the clamp mean; every committed token decodes the same synchronized value → the stream freezes into a
  repeated token. This is the Geshkovski **clustering→collapse** limit (`STANDARD-lit`, 2305.05465,
  logged `ATTENTION_CORRESPONDENCE §3.1`; `GENERATION_AS_ROLLING_RELAXATION §3` point 2): run to its limit,
  self-attention drives the particles to a Dirac mass. The binding rig confirms the tell on a real config —
  at the ordered op-point the SHIFT (relational) marginals crush to chance `1/M`
  (`cantbind_reachable_probe`, `binding_by_relaxation.py:814-829`), i.e. the collapsed medium cannot hold
  relational offsets.
- **NO-GRIP (disordered regime, free set not coherently grounded).** If `hconn` fails or the medium is
  below the ordering threshold, `λ_min(L_FF) → 0` in the *wrong* way (the free field decouples from the
  clamp), the settle carries no long-range influence, and the committed token is independent of prior
  context → incoherent stream. (`GENERATION_AS_ROLLING_RELAXATION §4`: disordered → no long-range grip →
  incoherent generation.)
- **THE EDGE (critical / QLRO band) — the stable stream.** `λ_min(L_FF)` marginally positive: the settle
  converges (PD, bounded) but the *softest* mode is nearly flat, so long-range influence persists as
  quasi-long-range order **without** rigid collapse. Distant clamps co-satisfy while distinct slots stay
  distinct. This is the coherent-without-collapse band — generation that grips the whole prior context yet
  never freezes into one token (`GENERATION_AS_ROLLING_RELAXATION §3.2`; `ATTENTION_CORRESPONDENCE §3.2`).

**The edge as a noise-schedule (the diffusion-frame / A9 tie) [CARRIED].** Holding the substrate at the
edge is the job of the **A9′ noise homeostat** (LT-219): the diffusion noise `D` relaxes toward
`D_target = D_base + π·K·max(0, (I_φ − R₀_thr)/(1 − R₀_thr))` (`ATTRACTOR_2PI_PREREG:59`, read), which
self-tunes `D` to hold `I_φ` at the coherence threshold — i.e. to keep `λ_min(L_FF)` marginal. In the
diffusion reading of generation, this homeostat **is** the noise schedule: each rolling step is a
clamp-then-relax under a `D` the homeostat pins to the critical band, the analog of a diffusion sampler's
temperature schedule. **Honest status:** that the coupled `(CLR ascent) ∩ (A9′ homeostat)` loop actually
*converges* to the `2/π` edge is the **OPEN L2** question (`ATTRACTOR_2PI_PREREG §L2`) — the edge is an
assumed operating point here, not a derived attractor; and the value `2/π` stays `IMPORTED`.

**Summary edge condition (DERIVED-here, resting on the kernel PD node).** A stable, non-collapsing,
non-incoherent stream requires the operating point where the grounded-Laplacian spectral gap is
**marginally positive**: `0 < λ_min(L_FF) ≪ λ_bulk`, with `λ_min` held marginal by the noise homeostat.
`λ_min` too large → collapse; `λ_min → 0`/ungrounded → no grip; marginal → the QLRO edge. This is the
physics restatement of "a good generator grips the context without repeating."

## B.4 Working-memory decay = the grounded-Laplacian Green's function [DERIVED-here + STANDARD-lit]

The influence a committed token exerts on the token forming later is **not a hard window** — it is a
physical decay rate set by the Green's function of the clamped block. From the harmonic extension,

```
        θ*_F  =  −L_FF^{-1} L_FC θ_C  =  G · (boundary drive),      G = L_FF^{-1}  (the Green's function).
```

The influence of a single clamp at site `p` on the settled phase at free site `q` is `G(p,q)`. Its decay
with separation is the working-memory decay law:

- **Off-critical medium (correlation length `ξ` finite): `G(p,q) ~ e^{−|p−q|/ξ}` — an EXPONENTIAL decay =
  a hard context window of size `ξ`.** This is the "window" picture, and it is what a non-critical
  substrate gives.
- **Critical / QLRO medium: `G(p,q) ~ |p−q|^{−η}` — a POWER-LAW decay = NO hard window, only an algebraic
  fade.** On the 2D-XY critical line the grounded Green's function equals the spin–spin correlation, which
  is quasi-long-range: `⟨cos(θ_0 − θ_r)⟩ ~ r^{−η}` (`STANDARD-lit`, 2D-XY / BKT; the edge is our BKT/QLRO
  vortex-confinement threshold, `ATTENTION_CORRESPONDENCE §3.2`, `SAME-VALUE guard` carried). At the BKT
  point the standard exponent is `η = 1/4` (`STANDARD-lit`, carried; not re-derived here).

**Rolling ⇒ the decay is in TOKEN-DISTANCE, and the "effective context length" is a physical decay rate.**
In generation the relevant separation is the number of intervening commits (temporal distance in the
stream), so the influence of a token committed `Δk` steps ago fades as:

```
        influence(Δk)  ~  Δk^{−η}     (critical / QLRO — algebraic, NO window)
                     vs  e^{−Δk/ξ}    (off-critical — a hard window of length ξ).
```

**The effective context length is `ξ` (a physical decay rate), not a fixed window; at the edge `ξ → ∞`
and the fade is a pure power law** — the substrate reading of "unbounded but algebraically-weighted
context." This is exactly why the edge is the interesting regime: only there does distant context bind at
all (power-law, not exponentially killed) while still fading (not rigidly locked = collapse).

**Honest tie to A.5 / DEPTH-NEUTRAL (the two parts meet here).** This power-law claim is the *predicted*
shape of the H-MEM decay `A(t)`. The fired H-MEM run returned **`shape = AMBIGUOUS` on every arm**
(`power_preserved:false`, A.5.3) — so the power-law working-memory-decay law is `DERIVED-here` from the
Green's-function = QLRO-correlation identity, but its empirical shape is **NOT yet confirmed** on the
quenched vehicle. And DEPTH-NEUTRAL says the decay *timescale* `τ_e` (the `ξ` analog) does **not** grow with
nesting depth — consistent with B.4: the effective context length is set by the operating point (where the
homeostat holds `λ_min`), not by how deeply the address tree nests. The generation math and the capacity
verdict are the *same physics*: retention is an operating-point property, breadth is a depth property.

## B.5 STANDARD-lit / DERIVED-here / OPEN ledger for Part B

**`STANDARD-lit` (cited in the source docs, not re-verified here).**
- Tokens = particles on `S^{d−1}`; one attention layer = one forward-Euler step of the interacting-particle
  flow; the circle reduction to Kuramoto (`β=0` case); Nunley Lemma 2 (value update = a Kuramoto coupling
  step); the clustering/collapse theorem (Geshkovski 2312.10794 / 2305.05465; Nunley 2606.11585) — all
  logged `ATTENTION_CORRESPONDENCE §6.1`, restated `GENERATION_AS_ROLLING_RELAXATION §1, §5`.
- Contraction-mapping / Banach fixed-point for an iterated settle; the discrete maximum principle
  (harmonic extension is a weighted average) — standard; used in B.2/B.3.
- 2D-XY / BKT quasi-long-range order `⟨cos(θ_0−θ_r)⟩ ~ r^{−η}`, `η(BKT)=1/4` — standard statistical
  mechanics; used in B.4.

**`DERIVED-here` (elementary, under stated assumptions, resting on the kernel PD node).**
- The single-settle contraction rate `λ_min(L_FF)` and the "coherent grounding ⟺ contraction" equivalence
  (B.2), built directly on `kuramoto_clamped_hessian_posdef` / `clamped_dirichlet_posDef`.
- The three-regime edge condition (collapse / no-grip / marginal-`λ_min`) as the stream-stability law
  (B.3).
- Working-memory decay = `G = L_FF^{-1}`, with the power-law-vs-exponential dichotomy and the token-distance
  rolling reading (B.4).

**`PROVEN-KERNEL` (leaned-on directly).** `kuramoto_clamped_hessian_posdef` (:349), `clamped_dirichlet_posDef`
(:147), `kuramoto_coherent_critical_strict` (:377), `kuramoto_converges_to_PLMs`
(`KuramotoFlowGlobal.lean:338`), `not_splits_of_coherent` (`NestedDepth.lean:138`), `npd_le`
(`NestedDepth.lean:238`), `R0_two_div_pi_bound` (`R0Interval.lean:253`), the LaSalle/descent chain
(`LaSalle.lean:74`, `Kuramoto.lean:110`), and — for the learning frame the homeostat rides on —
`finiteTempEP` (`FiniteTempEP.lean:206`, the band-agnostic general-energy EP anchor, NO cosine) and the
constrained-optimum `gibbs_kkt_stationarity` (`KKT.lean:163`).

**OPEN (named, not earned).**
- **E1 reachability** — the kernel proves the clamped critical point is a strict minimum but NOT that the
  dynamics reaches it (`GroundedLaplacian.lean:376`). Every "the settle lands at the joint fixed point"
  statement inherits this gap.
- **The edge is an ATTRACTOR** — that `(CLR ascent) ∩ (A9′ homeostat)` converges to the `2/π` edge is OPEN
  L2 (`ATTRACTOR_2PI_PREREG`); the value `2/π` stays `IMPORTED`.
- **B4 routing power** (`ATTENTION_CORRESPONDENCE §2.4`, `GENERATION §4`) — whether rolling relaxation has
  the content-routing power a transformer's per-layer QK recomputation has is unearned; the deepest risk
  for the generation claim.
- **Power-law shape unconfirmed** — the predicted algebraic working-memory decay (B.4) returned
  `AMBIGUOUS` in the one fired H-MEM run (A.5.3).
- **B1–B6 all still stand** (`GENERATION §5`) — softmax normalization (B1), chord-vs-tangent (B2), the
  `W_V` value-transform (B3), fast-routing-vs-slow-K (B4), sphere-vs-torus (B5), depth-clock-vs-settle-clock
  (B6). This note loosens none of them.

---

# PART C — CONSOLIDATED TIERS, WHAT A RIG WOULD MEASURE, DISCIPLINE

**What is settled.**
- **(A) The count is an exact finite-combinatorics theorem** *given the tree shape*: `N_addr = ∏_ℓ m_ℓ`,
  uniform `m^d`, bound `d ≤ D ≤ b^d − 1`. Lean-able as `addrCount` (A.4) — a **ceiling** node, never a
  dynamical-capacity node.
- **(B) The generation primitive is kernel-anchored**: one settle contracts iff the clamp coherently
  grounds the free set (`kuramoto_clamped_hessian_posdef`), the stream is stable only at the marginal-`λ_min`
  edge, and working-memory decays as the grounded Green's function (power law at the edge, window off it).

**What is honest-open.**
- `[m^D-DYNAMICAL]` strong form is **REFUTED-ON-THIS-VEHICLE** by the fired **DEPTH-NEUTRAL** verdict for
  the *depth-scaling of barrier-stable capacity* (A.5) — but the verdict is boundary-grade (3-seed mean
  ratio 1.535, shapes AMBIGUOUS) and QUENCHED-only; a grown substrate is untested.
- The edge is an assumed operating point (attractor OPEN); `2/π` IMPORTED; the power-law memory shape
  unconfirmed; B1–B6 stand.

**What a rig would measure (pre-shaped, for when the generation experiment is built).** Implement generation
as *iterated* `settle_offset` + commit-append (the `arm_sequential` loop run long, `binding_by_relaxation.py`),
and read TWO numbers, never one (the `NPD_BAND_CAPACITY §5` / DEPTH-NEUTRAL discipline):
1. **Representational (recovery):** `N_repr` — how many distinct addresses the stream can hold at an instant
   (the eigenVECTOR-recovery instrument, scale-robust, `DEEP_SUBSTRATE_DIAGNOSIS §4`).
2. **Dynamical (persistence):** the barrier-stable count and `τ_e` — write an address, roll under the
   operating-point noise for the horizon, re-read (a *persistence* instrument, not recovery). This is the
   clean test of `[m^D-DYNAMICAL]` and the confirm-or-refute of DEPTH-NEUTRAL beyond the boundary run.
   Each behind a **positive control** (planted power-law decay MUST be detected as POWER; planted window
   MUST be detected as EXPONENTIAL) — the antidote to the AMBIGUOUS-shape trap.

**Discipline ledger.** No lake, no Lean edit, no kernel node touched — kernel stays **124 nodes**
(`generated/registry.yaml:4`), gate untouched. No rig run, no heavy compute, no git commit (orchestrator
reviews + commits; `foundation/` is a nested repo — no `git add` from parent). Every `file:line` cited was
opened this session; the published-literature anchors are cited as logged in the source docs and **not
re-verified against the web** (INTEGRITY SCAR honored). Honest tiers throughout; the DEPTH-NEUTRAL verdict
is reported at its measured boundary strength, not rounded up.

*Nothing above is claimed proven or measured beyond: the count theorem (elementary), the fired DEPTH-NEUTRAL
token (boundary-grade, shapes AMBIGUOUS), and the named kernel nodes. Part A's `m^D` is a representational
ceiling; Part B's contraction rests on `kuramoto_clamped_hessian_posdef`; the edge is assumed, `2/π`
IMPORTED, and B1–B6 stand.*
