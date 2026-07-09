# GROWTH DERIVATIONS — the topology fixed point (N-homeostat), capacity gain per spawn, and the DEPTH-NEUTRAL reconciliation (2026-07-08)

**STATUS: THEORY / SCOPING. No lake, no Lean edit, no kernel node touched, no rig run, no heavy compute,
no git commit.** This document does three things. **(1)** It models the engine's spawn/prune rules as a
**birth-death process on the node count `N(t)`**, derives the convergence condition (stable size vs
runaway vs collapse), and asks whether the substrate has an **N-homeostat** in the sense the A9 / edge-law
gives it a K-homeostat — answering *yes, but interior (demand-set) where K's is boundary (import-pinned),
and coupled to it*. **(2)** It quantifies the **capacity gain per directed spawn** in the `m^D` /
separability picture and the **demand-driven advantage** (`1/f_sat`) of collision-placed vs uniform growth.
**(3)** It reconciles the whole growth bet with the fired **DEPTH-NEUTRAL** verdict (the crux) — states
*precisely* why demand-driven growth is a DIFFERENT hypothesis from imposed quenched depth, argues both
sides honestly, and gives the **falsifiable discriminator** the rig must measure. The neurogenesis story is
not allowed to paper over the DEPTH-NEUTRAL caution.

It imports the Lean kernel, the two source capacity docs, the edge-law statics doc, the fired
deep-substrate verdict, and the engine source **READ-ONLY**. Every `file:line` below was opened and read
this session; nothing is attributed to a source not on disk (**INTEGRITY SCAR** honored). The
published-literature anchors (birth-death / stochastic-approximation) are cited *as standard* and are **NOT
re-verified against the web** here.

**Kernel node count: 128 before, 128 after (`generated/registry.yaml:4`, `node_count: 128`, HEAD f2b1da0).
This document adds no formal object.**

**Tier legend (never rounded up; a NULL is a result):**
`PROVEN-KERNEL` (a named Lean theorem, blessed-three axiom basis `{propext, Classical.choice, Quot.sound}`)
· `STANDARD` (textbook birth-death / SA result, cited as standard, not re-derived) · `DERIVED-here`
(elementary math under stated assumptions) · `CARRIED / IMPORTED` (used, not derived — e.g. the value
`2/π`) · `MEASURED` (read from a fired rig, scale + caveat stated) · `CONJECTURE-ours` (named, unproven) ·
`REFUTED-ON-VEHICLE` (a fired negative, scope stated). **The single discipline running through all three
parts: representational breadth ≠ barrier-stable storage** — `m^D` and `N` are breadth counts; the
DEPTH-NEUTRAL verdict is the standing evidence that raising them need not raise retention.

---

# PART 1 — THE TOPOLOGY FIXED POINT: N AS A BIRTH-DEATH PROCESS, AND THE N-HOMEOSTAT

## 1.1 The engine's two events, read as birth and death rates [DERIVED-here from the source]

The living lattice grows and prunes nodes by two local rules (`lattice_engine/src/growth.rs`, read this
session):

- **BIRTH (spawn).** A new L1 node is created when, after a cooldown, **more than 90 % of alive units have
  `I_H > saturation_threshold = 0.95`** (`GrowthManager::should_spawn`, `growth.rs:111-124`;
  `saturation_threshold` `:54`, `cooldown = 200` `:51`). The directed variant scores a *target* for the
  spawn from stress signals — **collision pressure** (`l1_collision_rate ≥ 0.5`, `bridge.rs:2749`),
  **frozen sync** (`ih > 0.95`, `bridge.rs:2755`), low diversity, few/dark heads — and fires when the best
  score clears `0.2` (`compute_directed_spawn` `bridge.rs:2720-2791`, `record_directed_spawn :2794`). The
  new node takes the **consensus phase** `θ_new = arg Σ_j e^{iθ_j}` and **wires to the top-amplitude
  neighbours** (`spawn_l1_node` `:134-197`). So birth is driven by **saturation / collision**: the field
  has run out of room to distinguish, and a node is added *where* it saturates.
- **DEATH (prune).** A node dies when its **per-node mean `K_slow` stays below `death_threshold = 0.01`
  for `death_window = 200` steps** (`check_deaths` `growth.rs:81-101`; thresholds `:52-53`), with a hard
  **survivor floor**: `alive_remaining > 1` is required to kill, so a layer never goes fully dark from
  starvation (`growth.rs:90`, test `:274-278`). So death is driven by **starvation**: a node that stops
  carrying coupling decays out.

**Mean-field reduction.** Let `N(t)` be the alive-node count and pass to expected rates. Write the
**saturation fraction** `s(N)` = expected fraction of alive nodes with `I_H` over the spawn threshold, and
the **starvation fraction** `q(N)` = expected fraction with `K_slow < K_death`. The engine's two events give
the mean-field node-count flow

```
        dN/dt  =  B(N)  −  D(N),        B(N) = birth rate,   D(N) = death rate.
```

Two engine-faithful forms, tiered separately:

- **Relay (engine-exact) form.** Birth is a *global relay*: one node per cooldown when `s(N) > s_thr = 0.9`,
  else none. Death is *per-node*: `D(N) = d · N · q(N)` (rate ∝ number of starved nodes). So
  `B(N) = (1/τ_cd) · 1[s(N) > 0.9]`. [`DERIVED-here`, transcribes `should_spawn`/`check_deaths`.]
- **Smooth (classical birth-death) form.** Replace the relay by its rate envelope `B(N) = b · N · s(N)`.
  This is the standard per-capita birth-death chain and is the object §1.2 analyses. [`STANDARD` machine;
  `DERIVED-here` for the specific `s,q`.]

## 1.2 The monotonicity that makes N settle [DERIVED-here — the load-coupling assumptions, stated]

The whole homeostat turns on **two sign facts**, which are load-coupling *assumptions* (stated, not
smuggled):

- **(M1) `s(N)` is DECREASING in `N`.** Saturation is a *load-per-node* quantity. If the discriminative
  demand (patterns to hold / collision pressure) is a load `Φ` spread over `N` nodes, per-node load falls
  as `Φ/N`, so `s(N) = P(load > θ_sat)` decreases with `N`: **more capacity relieves saturation.** [A1]
- **(M2) `q(N)` is INCREASING in `N`.** Starvation is *over-provision*. A node stays above `K_death` only
  while it is used; once the field has more nodes than the demand has distinct recurring patterns
  `P_dem`, the surplus nodes stop being recruited and decay below `K_death`. The simplest form is
  `q(N) ≈ max(0, (N − P_dem)/N)` — zero while `N ≤ P_dem`, rising toward 1 as `N` overshoots.
  **Over-provisioning starves nodes.** [A2]

Because the coupling budget the starvation test reads is `K_slow`, and `K_slow` is exactly the variable the
A9 / edge-law K-homeostat pins to the band (§1.4), the `q(N)` channel is **downstream of the K-homeostat**:
which nodes count as "starved" is set by the band-pinned `K` distribution's lower tail against
`death_threshold`. This is the coupling between the two homeostats, made precise in §1.4.

## 1.3 The convergence condition — stable N vs runaway vs collapse [STANDARD chain + DERIVED-here crossings]

**Stochastic statement (STANDARD).** `N(t)` is a continuous-time birth-death Markov chain on
`{1, 2, 3, …}` with birth rates `λ_N` and death rates `μ_N` (`μ_1 = 0` by the survivor floor,
`growth.rs:90`). Its stationary distribution, when it exists, is the textbook product
`π_N ∝ ∏_{k=1}^{N-1} λ_k/μ_{k+1}`, and it is **normalizable iff `Σ_N ∏ λ/μ < ∞`** (standard birth-death /
Karlin–McGregor; cited as standard, not re-derived). The ratio test on `r_N := λ_N/μ_N = B(N)/D(N)` gives
the three regimes directly:

```
        STABLE   (homeostatic N):   r_N = B(N)/D(N) → L < 1  as N→∞      ⇒  proper stationary π, mean ⟨N⟩ ≈ N*
        RUNAWAY  (unbounded growth): r_N → L > 1                          ⇒  transient, N → ∞
        COLLAPSE (to the floor):     r_N < 1 for all N ≥ N_min            ⇒  mass at N_min = 1 (survivor floor)
```

**Mean-field statement (DERIVED-here).** The deterministic flow `dN/dt = B(N) − D(N)` has a fixed point at
any `N*` with `B(N*) = D(N*)`. Under (M1)+(M2), `B(N) = b·N·s(N)` need not be monotone (the `N` prefactor
fights `s↓`), but the *ratio* `r(N) = b·s(N)/(d·q(N))` is **strictly decreasing** (numerator ↓, denominator
↑). Hence `r(N) = 1` has **at most one root `N*`**, and there:

```
        d/dN [ B − D ]  <  0   at N*     (r crosses 1 from above)   ⇒   N* is a STABLE fixed point.
```

So the crossing, *when it exists*, is automatically stable — a genuine **N-homeostat well**. The explicit
existence-and-regime conditions, in the engine's own quantities:

```
   STABLE:   b·s(N_min) > d·q(N_min)    (spawn wins when small)   AND   b·s(∞) < d·q(∞)   (prune wins when large)
             ⇒  a unique stable N* with  b·s(N*) = d·q(N*),   N* ≈ P_dem   (the demand scale, from M2).
   RUNAWAY:  b·s(∞) ≥ d·q(∞)            (the saturation floor is never relieved OR the death rate saturates
             below the birth floor)      ⇒  dN/dt > 0 ∀N,  N → ∞.
   COLLAPSE: d·q(N_min) ≥ b·s(N_min)     (even a minimal lattice starves faster than it saturates)
             ⇒  dN/dt < 0 ∀N,  N → N_min = 1  (the check_deaths survivor floor, growth.rs:90).
```

**The headline (DERIVED-here).** Because (M1) makes birth fade and (M2) makes death grow with `N`, a
crossing is *generic* and *stable*. The substrate self-sizes to `N* ≈ P_dem`: **the node count tracks the
task's intrinsic pattern count, not a fixed hyperparameter.** Runaway needs saturation that grows with
`N` (a positive feedback: adding nodes *creates* more collisions than it relieves — an anti-(M1) regime,
e.g. demand `Φ` scaling with `N`); collapse needs the death threshold set above the band's supply (anti-M1
at the floor). Both are off-homeostat pathologies with explicit inequalities, not defaults.

## 1.4 Is there an N-homeostat? — the A9 / edge-law comparison [DERIVED-here; the honest tier]

**The A9 / edge-law K-homeostat (CARRIED, `EDGE_LAW_PINNING_2026-07-04.md`, read this session).** The
substrate self-tunes the coupling `K` to the BKT band by **constrained ascent**: the CLR ascent force does
**not vanish** at `K_BKT` (`V′(K_BKT) = −0.1192·η ≠ 0`, `certs/clr_repulsion/repel_cert.py`, CERT) and
`2/π` is a *repeller* of the bulk flow, so the operating point is a **BOUNDARY optimum** of the constrained
program — pinned by an **active legality wall** whose boundary is the BKT line `K/D = 2/π`, with a strictly
positive KKT multiplier `μ = +0.1192·η > 0` (`kkt_stationarity_1d` / `gibbs_kkt_stationarity`
`KKT.lean:72,163`, PROVEN-KERNEL; `band_edge_is_KBKT` `BandEdge.lean`, PROVEN-KERNEL;
`R0_two_div_pi_bound` `R0Interval.lean:253`, `R₀(2/π) ∈ (0.3031,0.3033)`). The pin is **constraint-activity,
not attraction to a well**, and `2/π` stays **IMPORTED** (the program's single import).

**The N-homeostat (this document) is structurally different in three named ways:**

| axis | K-homeostat (A9 / edge law) | N-homeostat (§1.2–1.3) |
|---|---|---|
| **type of fixed point** | **BOUNDARY** optimum; ascent force `f′ ≠ 0` presses into a legality wall; pinned by `μ > 0` (constraint-active) | **INTERIOR** well; net rate `B − D` *vanishes* at `N*` and crosses with negative slope (a genuine attracting root of `r(N)=1`) |
| **what sets the value** | an **IMPORTED constant** `2/π` (the wall's location) — universal, task-independent | the **DEMAND** `P_dem` (M2) — `N* ≈ P_dem`, emergent, task-dependent, no imported target |
| **controller** | **bang-bang** (A9′ relay: consolidate/anneal/noise-burst; `EDGE_LAW §5.d.2`) riding an active constraint | can be read **either** as a smooth interior well (classical birth-death) **or** as a relay riding the saturation ceiling `I_H ≤ 0.95` (the engine's `should_spawn` is itself a relay) — §1.1 |

So the answer to the task's question — *does the substrate self-tune N?* — is: **yes, there is an
N-homeostat, and it is the topological analogue of the K-homeostat, but interior-and-demand-set rather than
boundary-and-import-pinned.** They are **coupled**: A9 pins `K` to the band (`death_threshold` is read
against the band-pinned `K_slow`), so the K-homeostat *supplies the D(N) channel* of the N-homeostat, while
saturation `I_H` (a coherence read) *supplies the B(N) channel*. K sets *how strongly each node couples*; N
sets *how many nodes there are to couple* — and each feeds the other's rate law.

**A kernel-adjacent structural echo (DERIVED-here, not a formalization).** The CLR already has exactly this
"redistribute vs change-the-mean" split at the *coupling* level: the **Fiedler / structural channel** sums
to zero (`fiedler_sum_zero` `Fiedler.lean:26`, PROVEN-KERNEL — `Σ_i (g_i − ⟨g⟩) = 0`), so it can move
coupling *onto bottlenecks / vortex cores* but **cannot move the scalar mean `⟨K⟩`**; the Shannon channel
sets the mean. **Directed spawn is the topological Fiedler channel**: it *redistributes representational
capacity onto the bottleneck* (the collision) rather than raising a uniform mean — the same
demand-targeting geometry, now on node count instead of edge coupling. This is an analogy, not a theorem,
and is tiered so.

**The honest tier on "converges" (do NOT round up).** The mean-field crossing (§1.3) is `DERIVED-here`
under (M1)+(M2); the birth-death machinery is `STANDARD`. But **that the coupled loop actually converges to
`N*` is NOT proven** — and it sits at *exactly the same open status* as the K-homeostat's own attractor,
which is a **NULL**: `L2_ATTRACTOR_THEOREM_2026-07-07.md` (read) audits the CLR+A9′ loop and finds
`2/π` is the homeostat's **SETPOINT, not an emergent fixed point** — closing L2 does not retire the import.
So the intellectually honest statement is: *the N-homeostat is a well by the same mean-field argument that
gives the K-homeostat a boundary; neither loop's convergence is a theorem; and the N-homeostat's stability
is `CONJECTURE-ours` at the dynamical level, `DERIVED-here` at the mean-field level.*

---

# PART 2 — CAPACITY GAIN PER SPAWN, AND THE DEMAND-DRIVEN ADVANTAGE

## 2.1 The capacity object (carried) [DERIVED-here in the source docs; CARRIED here]

From the sibling docs (`CAPACITY_GENERATION_MATH_2026-07-08.md`, `NPD_BAND_CAPACITY_2026-07-08.md`, both
read): the nested-torus slow manifold is a rooted tree of collective circles; the addressable count is

```
        N_addr  =  ∏_{ℓ=1}^{d} min(b_ℓ, m_ℓ)   ≈   m^D,      d = D_chain ≤ D ≤ D_full = b^d − 1,
```

with **per-circle resolution** `m ≈ 2π√(n_eff · κ · r)` and, at the BKT operating point `r = R₀(2/π) =
0.30320246` (PROVEN-KERNEL, `R0Interval.lean:253`; `κ ≈ 0.637`), `m ≈ 2.8·√n_eff` — **modest, growing only
as `√n_eff`** (`NPD_BAND_CAPACITY §2.1`). The load-bearing structural fact is the **branching-vs-resolution
merge rule**: a tier addresses only `min(b, m)` of its children, so **when `b > m` the finest branches
merge** — that merge is exactly a **collision** (two children the parent circle cannot resolve). This is the
`b > m` degradation the deep-substrate diagnosis measured at the finest tier (`b = 4`, recovery `1.000 →
0.904`; `NPD_BAND_CAPACITY §2.2, §3`).

## 2.2 Δ separability per directed spawn [DERIVED-here]

Read the addressable count as `N_addr = ∏_ℓ a_ℓ`, `a_ℓ = min(b_ℓ, m_ℓ)` the *realized* alphabet at tier
`ℓ`. The marginal gain of adding one node depends entirely on **which tier it lands on**:

```
        ∂ log N_addr / ∂(node at tier ℓ)  =  (1/a_ℓ) · ∂a_ℓ/∂(node).
```

- **At a SATURATED tier (`b_ℓ > m_ℓ`, a collision).** The binding constraint is `m_ℓ` (resolution), so
  `a_ℓ = m_ℓ`. A spawn there adds a fresh relative-phase circle — either raising that tier's resolution
  (`m_ℓ ↑`, via `+Δn_eff` recruited to the collision coordinate, so `Δm = m_ℓ · Δn_eff/(2 n_eff)` from the
  `√n_eff` law) or opening a **new sub-tier** that un-merges the collision (a genuine `splits_of_cut`
  event, `NestedDepth.lean:176`, PROVEN-KERNEL, raising `npd` by 1, `one_le_npd_of_split` `:219`). Either
  way **Δ separability > 0**, and it recovers up to the `(b_ℓ − m_ℓ)` merged (colliding) addresses that the
  deficit was costing.
- **At an UNSATURATED tier (`b_ℓ ≤ m_ℓ`).** The binding constraint is `b_ℓ` (branching), `a_ℓ = b_ℓ`, and
  the circle already resolves every child (`m_ℓ ≥ b_ℓ`). A spawn adds resolution that is **not used**
  (raises `m_ℓ` past `b_ℓ`, `min` unchanged) or adds a child past `m_ℓ` (which *merges*, by the rule).
  Either way **Δ separability ≈ 0** — a redundant node.

So the marginal capacity of a spawn is **positive iff it lands on a collision** (a `b > m` tier), and **zero
otherwise.** This is the exact hinge on which the demand-driven advantage turns.

## 2.3 The demand-driven advantage, quantified [DERIVED-here]

Let `f_sat` = the fraction of tiers (or address-slots) that are currently saturated (`b_ℓ > m_ℓ`,
collision-bearing). Then:

```
        directed spawn:  lands on a collision by construction (I_H saturation / collision_rate trigger,
                         §1.1)                      ⇒  E[Δ separability]  =  ΔS_+   (the full per-collision gain).
        uniform spawn:   lands on a random tier      ⇒  E[Δ separability]  =  f_sat · ΔS_+   (positive only
                         when it happens to hit a saturated tier).

        ⇒   demand-driven efficiency  =  ΔS_directed / ΔS_uniform  ≈  1 / f_sat.
```

**Interpretation (DERIVED-here).** When only a small fraction of the address tree is actually saturated
(the typical case — collisions are local, most of the manifold has `m ≥ b` headroom), **directed placement
is `1/f_sat` times more capacity-efficient than uniform growth.** Uniform growth spends most nodes on
already-resolved tiers (zero marginal, §2.2); directed growth spends every node where the resolution
deficit `b − m > 0` lives. This is the quantitative form of "spawn WHERE it saturates": the advantage is
the inverse of how rare collisions are. It is also the reason the engine's trigger is a *collision* signal
(`bridge.rs:2749,2755`) and not a wall-clock schedule — the trigger *is* the `f_sat > 0` detector.

**The grounding tie (DERIVED-here — why a spawned node can carry a barrier at all).** A spawned node is a
new **free site**; whether it settles to a *strict minimum* (an escape barrier, i.e. barrier-stable
storage, not just a representable coordinate) is governed by the **coherence gate** — *"every free
component reaches a clamped vertex through positive-weight edges"* ⇒ the clamped Hessian is PD ⇒ E1
(`coherence_gate.rs:1-40`; theorem `kuramoto_coherent_critical_strict` `GroundedLaplacian.lean:377`,
PROVEN-KERNEL). The engine's spawn rule is **built to discharge exactly this hypothesis**: the new node
takes the **consensus phase** `θ_new = arg Σ e^{iθ_j}` and wires to the **highest-amplitude neighbours**
(`growth.rs:134-197`), so its bonds satisfy `cos(θ_new − θ_j) > 0` — aligned, above the band margin
`R₀(2/π) > 0.3031` (`not_splits_of_coherent` `NestedDepth.lean:138`, PROVEN-KERNEL) — which is precisely
`w_ij = K_ij cos > 0`, the gate's positive-weight grounding condition. And a spawn *adds a free site* to
the very binding-relaxation machinery just landed (`restrictedEnergy_hasGradientAt`
`BindingRelaxation.lean:90`; `binding_omegaLimit_subset_critical` `:120`; the conditional uniqueness
`binding_unique_critical_of_strictMonoGrad` `:148` — all PROVEN-KERNEL): the spawned node is exactly one
more clamp-embedded free coordinate whose relaxation those theorems govern. **So a directed spawn born into
the aligned manifold is grounded-by-construction — it inherits a PD barrier.** [`DERIVED-here`, composed
from the kernel gate + engine placement.]

**The honest ceiling on that tie (do NOT over-read — this is the hinge into Part 3).** The coherence gate
certifies a barrier **EXISTS** (PD, strict min); it says **nothing about the barrier's HEIGHT**, and it is
**SUFFICIENT-NOT-NECESSARY** (`coherence_gate.rs:26`). Barrier *height* — the retention time
`τ_e ~ exp(ΔH/D)` — is set by the spectral gap / operating point, **not** by grounding. So the grounding
argument earns "a spawned node *can* store," never "a spawned node's barrier *resists the wash-out*." That
gap is the entire subject of Part 3, and the `m^D` / Δseparability counting above is — like its parent docs
— a **representational ceiling**, not a dynamical-storage count.

---

# PART 3 — THE DEPTH-NEUTRAL RECONCILIATION (THE CRUX)

## 3.1 The fired verdict, stated at its measured strength [MEASURED — boundary-grade]

The deep-substrate rig fired (`experiments/ep_kuramoto/deep_substrate_results.json`, read this session;
commit `ef9a11d`, verified in git log). Over a **REALIZED** NPD depth ladder `1/2/3` (`npd_by_arm`
A0=1/A1=2/A2=3, `guards.npd_ladder_realized: true`, at L=96, β=0.9 — via the eigvec-recovery gate that
repaired the false-negative gap instrument, `DEEP_SUBSTRATE_DIAGNOSIS §4`):

```
   H_MEM   TOKEN = DEPTH-NEUTRAL            τ_e = {A0: 2.44, A1: 3.09, A2: 2.78},  τ_e(A2)/τ_e(A0) = 1.14,
                                            tau_monotone_up = false,  shapes ALL AMBIGUOUS,  power_preserved = false.
   H_ROUTE TOKEN = DEPTH-IRRELEVANT-TO-ROUTING   d′ = {A0: 1.05, A1: 0.98, A2: 0.79}  (Δ_{A2−A0} = −0.256, DECREASING),
                                                 acc = {A0: 0.02, A1: 0.016, A2: 0.025}  (all near the floor).
```

**In words: imposed quenched depth bought NEITHER longer memory (`τ_e` flat, if anything the depth arm is
non-monotone) NOR better addressing (`d′` actually DECREASES with depth).** The representational ceiling
`m^d` GROWS with depth (Part 2; eigenVECTOR recovery survives to 0.904 at L=96,
`DEEP_SUBSTRATE_DIAGNOSIS §2.3`), but the barrier-stable, retained capacity does not.

**Boundary-grade caveats carried (not rounded up, per `CAPACITY_GENERATION_MATH §A.5.3`, read):** the
recorded `τ`-ratio 1.14 sits on the DEPTH-NEUTRAL/EXTENDS boundary — the **3-seed mean is ≈ 1.535** (as
logged there; not re-computed here), which *just crosses* the 1.5 line, driven by one seed's 1.76; **all
shape tokens are AMBIGUOUS** (the power-law memory shape the substrate should carry is *not cleanly
established*); and the whole verdict is **QUENCHED (imprint-and-freeze) on a 2D torus** — a *grown*
substrate is untested. The token is DEPTH-NEUTRAL but it is not comfortably interior.

## 3.2 The mechanism DEPTH-NEUTRAL exposed [DERIVED-here in the source; CARRIED]

Why `m^d` grows while `τ_e` stays flat (`CAPACITY_GENERATION §A.5.2`, `DEEP_SUBSTRATE_DIAGNOSIS §2.2`): the
fine-tier addresses that inflate `m^d` are **exactly the ones with the shallowest barriers**. A tier mode's
barrier `ΔH` ≈ its spectral gap; on the fair-budget 2D torus that gap closes as `gap_ratio ≈ c₀·contrast/L`
(`c₀ ≈ 2.5`), finest tier smallest and closing fastest. Small gap ⇒ shallow barrier ⇒ short survival
(`τ_e ~ exp(ΔH/D)`), so the deep, fine addresses **wash out within the same `τ_e`** — they add to breadth
(`m^d`) but not to the retained horizon, which is set by the coarse, depth-independent modes. **Depth is a
representational resource but not (on this vehicle) a retention resource.**

## 3.3 Why demand-driven growth is a DIFFERENT hypothesis — stated precisely [the core of the task]

**The precise difference is PLACEMENT-BY-DEMAND.**

- **Imposed depth** (deep-substrate): a quenched hierarchical `K` is stamped in **blind to load, uniformly,
  before any data** — structure *everywhere*, including on the many tiers where there is no collision.
  DEPTH-NEUTRAL then shows: the fine tiers it adds are precisely the shallow-barrier ones that wash out.
- **Demand-driven growth**: a node is added **only where a collision fires** (`I_H` saturation /
  `l1_collision_rate`, §1.1) — structure *exactly at the `b > m` deficit* (§2.2), and *only there*. The
  spawn trigger *is* the discriminative-load detector; the placement is under the collision's own selection
  pressure.

So the two are not the same experiment run at different densities — they differ in the one variable
DEPTH-NEUTRAL never varied: **WHERE the structure goes relative to the load.** Imposed depth is
placement-blind; grown depth is placement-by-demand.

### 3.3.1 SIDE A — the difference could be enough (the optimistic case) [CONJECTURE-ours, argued]

1. **Growth targets the barrier-BETWEEN axis, not the breadth axis.** A collision is a *low-barrier saddle*
   between two nearly-merged addresses. A directed spawn's job (dentate-gyrus pattern separation) is to
   **push those two addresses apart** — to *raise the barrier between them* — which is a **retention**
   operation, precisely the axis DEPTH-NEUTRAL found imposed depth failed to move. Imposed depth adds
   breadth (`m^d ↑`); demand-driven growth is aimed at `ΔH ↑` at the specific saddle. Different target
   quantity.
2. **Grown nodes are born grounded (§2.3).** The consensus-phase + high-amplitude wiring discharges the
   coherence gate ⇒ the spawned node inherits a PD barrier *by construction*, wired into the *strong*
   bonds — unlike a cold, blind, quenched fine tier that may sit in the diffusive continuum.
3. **Growth can RESTRUCTURE the graph; reweighting cannot.** DEPTH-NEUTRAL's `1/L` gap closure is a
   property of the **fair G-DEG reweight-only budget on a 2D torus** — the diagnosis is explicit
   (`§2.4, §3, §6`) that the gap survives at *any* scale the moment the substrate is *not* a 2D diffusive
   lattice (a dense modular graph keeps a gap of 18→620 as N grows, `§2.4`). Growth **adds edges / sparsifies
   inter-tier bonds** (`SpawnResult.edges`, `growth.rs:19`), i.e. it moves off the fixed 2D torus — the one
   move that could open a **scale-invariant** gap. Reweighting the imposed lattice cannot; growth can.

### 3.3.2 SIDE B — it is the same trap in new clothes (the skeptical case) [the caution, argued]

1. **The barrier LAW is placement-independent.** DEPTH-NEUTRAL's mechanism is `barrier ≈ spectral gap`, and
   the retained horizon `τ_e` is set by the **operating point**, not by structure. A grown node still sits
   at the *same* A9-pinned operating point (K on the band). If the substrate is still 2D-embedded, the
   grown tier's gap is still governed by the same diffusive scaling — placement changes *where* you put a
   (still-shallow) tier, not the law that makes it shallow. Grounding gives PD, **not deep-PD** (§2.3
   ceiling).
2. **Representation ≠ storage is independent of placement.** `m^D` is a ceiling whether tiers are imposed
   or grown. Part 2 shows growth raises the *ceiling* more efficiently (`1/f_sat`) — but the ceiling was
   *never the problem*; the problem is ceiling ≠ barrier-stable capacity. Directed growth could just be
   **optimizing the wrong quantity faster** — buying representational efficiency while leaving the
   dynamical-storage quantity DEPTH-NEUTRAL measured flat exactly as flat.
3. **The engine's trigger is a REPRESENTATIONAL signal.** `I_H` saturation and `collision_rate` fire on
   *instantaneous* overlap — a representational tell, not a retention tell. Spawning on a representational
   trigger optimizes representation. A retention-targeting rule would fire on a **memory that decayed**
   (a persistence failure), which the current spawn logic does **not** read. Structurally, the engine's
   directed spawn is a breadth-adder — and DEPTH-NEUTRAL predicts breadth-adders don't help retention.
4. **There is already a standing negative on the "grown beats fixed" bet.** The grown-encoder verdict
   (same commit `ef9a11d`, `GROWN_ENCODER_PREREG_2026-07-08.md §A5`, read) came back **PARTIAL**: a
   *grown/trained* invariance encoder — built for exactly this "growth does dynamically what the fixed
   encoder cannot" thesis — routes trained contexts at 0.91 (learnable routing exists, anti-lookup gap
   +0.766, **not** a lookup table) but **unseen-ID × unseen-ST ≈ 0.136 ≈ floor, `generalizes = False`**.
   The wall is **INVARIANCE-GENERALIZATION**, and growing/training did **not** breach it. That is a
   different mechanism (L0 readout vs L1 topology), but it is one concrete data point where *grown ≠
   escapes the wall*, and it must be weighed against Side A.

### 3.3.3 The honest verdict on both sides

Side A gives *reasons to expect a difference* (barrier-between target, born-grounded, graph-restructuring).
Side B gives *reasons the difference may be immaterial* (placement doesn't change the barrier law,
representation ≠ storage is placement-free, the trigger is representational, and a sibling grown experiment
already failed the wall). **Neither side is settled by analysis.** The neurogenesis / dentate-gyrus framing
(`GROWN_ENCODER_PREREG §0`) is `STANDARD-lit` *corroborating*, **not load-bearing** — it is exactly the kind
of biological rhyme the house discipline forbids treating as a theorem. The DEPTH-NEUTRAL caution stands and
is not papered over: **the whole growth bet is that placement-by-demand is enough, and that is a
`CONJECTURE-ours`, currently with two negatives in its neighbourhood** (imposed-depth DEPTH-NEUTRAL; grown-
encoder PARTIAL).

## 3.4 The falsifiable discriminator — what the rig MUST measure [DERIVED-here, pre-shaped]

To tell **"demand-driven growth helps"** from **"growth is depth-neutral too,"** the rig must isolate the
*one* variable (placement) and read the *retention* axis, not the breadth axis. Concretely — extending the
`CAPACITY_GENERATION Part C` / `NPD_BAND_CAPACITY §5` two-numbers discipline:

**The experiment.** On a **GROWN** substrate (grow `K` under the ascent dynamics, place nodes at collisions
per `growth.rs` / `compute_directed_spawn`), realize an NPD ladder, and hold **matched DOF budget and matched
operating point** against a **quenched imposed-depth control at the same NPD and same DOF** — so the *only*
difference between arms is placement-by-demand vs placement-blind.

**Read TWO numbers, never one:**
1. **Representation (recovery):** `N_repr` / eigenVECTOR tier-recovery — the scale-robust breadth instrument
   (`DEEP_SUBSTRATE_DIAGNOSIS §4`). (Both arms will likely grow this; it is *not* the discriminator.)
2. **Dynamical (persistence — THE discriminator):** write two colliding addresses, spawn the differentiating
   node, **roll under the operating-point noise for the retention horizon, then re-read** — a *persistence*
   instrument, not a *recovery* instrument. The load-bearing comparison:

```
   DISCRIMINATOR:   τ_e(grown, collision-placed tier)   vs   τ_e(imposed, blind tier)   at matched NPD + DOF + operating point.
     • GROWTH-IS-DEPTH-NEUTRAL-TOO   ⇐   ratio ≈ 1        (placement did not change the barrier law — Side B).
     • GROWTH-HELPS                  ⇐   ratio > 1 by margin  (collision-placed barriers are deeper — Side A).
   SHARPEST SINGLE NUMBER:  the barrier depth ΔH (≈ spectral gap) at the grown tier's separating coordinate —
     does it scale BETTER than the imposed tier's  c₀·contrast/L  (→ scale-invariant, like the dense-modular
     EXP-C graph, §3.3.1.3)?  If yes → growth genuinely restructures; if it still closes ~1/L → same trap.
```

**Mandatory guards (the antidote to the trap that already bit this program twice):**
- **Persistence behind a POSITIVE CONTROL** — a *planted deep barrier* MUST read as persistent; a *planted
  shallow* one MUST read as washing. Without this the `τ_e` shapes come back **AMBIGUOUS** (as they did in
  the fired H-MEM run, §3.1) and the discriminator is unreadable.
- **Matched DOF + matched operating point asserted in code** — the only fair "placement" null (the fair
  G-DEG budget of the diagnosis).
- **Both-way tokens frozen before the run**; `GROWTH-IS-DEPTH-NEUTRAL-TOO` must be reachable by construction
  (the disjoint imposed-control arm makes it so), so the rig can emit its own negative.

**The one-line discriminator:** *does a collision-placed tier RETAIN its discrimination over `τ_e` better
than a blind tier at the same depth and budget?* If yes, placement-by-demand is a real dynamical resource;
if the ratio is 1, demand-driven growth is DEPTH-NEUTRAL in new clothes. Until that number is measured, the
growth bet is `CONJECTURE-ours` — the neurogenesis story does **not** get to assume it.

---

# PART 4 — CONSOLIDATED TIERS + DISCIPLINE

**STANDARD (textbook, cited not re-derived).** Continuous-time birth-death chains; the product-form
stationary distribution `π_N ∝ ∏ λ/μ` and its `Σ ∏ λ/μ < ∞` normalizability / ratio-test regime split
(§1.3); the two-timescale stochastic-approximation frame the K-homeostat rides (Karmakar–Bhatnagar, carried
via `L2_ATTRACTOR_THEOREM`).

**DERIVED-here (elementary, under stated assumptions).** The mean-field `dN/dt = B(N) − D(N)` from the
engine's spawn/prune rules (§1.1); the monotonicity (M1) `s↓` + (M2) `q↑` and the resulting **unique stable
interior `N* ≈ P_dem`** with explicit stable/runaway/collapse inequalities (§1.3); the N-homeostat vs
K-homeostat interior-vs-boundary structure and their coupling through the band-pinned `K_slow` (§1.4); the
per-spawn marginal `∂log N_addr/∂node = (1/a_ℓ)∂a_ℓ` positive iff on a collision (§2.2); the **`1/f_sat`
demand-driven efficiency** (§2.3); the grounded-by-construction spawn (coherence gate discharged by
consensus-phase + high-amplitude wiring, §2.3); the placement-by-demand distinction and the falsifiable
`τ_e(grown collision-tier) vs τ_e(imposed blind-tier)` discriminator (§3.3–3.4).

**PROVEN-KERNEL (leaned on directly, READ-ONLY).** `R0_two_div_pi_bound` (`R0Interval.lean:253`);
`kkt_stationarity_1d`, `gibbs_kkt_stationarity` (`KKT.lean:72,163`); `band_edge_is_KBKT` (`BandEdge.lean`);
`fiedler_sum_zero` (`Fiedler.lean:26`); `npd`, `npd_le`, `not_splits_of_coherent`, `splits_of_cut`,
`one_le_npd_of_split` (`NestedDepth.lean:198,238,138,176,219`); `kuramoto_coherent_critical_strict`
(`GroundedLaplacian.lean:377`); the binding atom `restrictedEnergy_hasGradientAt`,
`binding_omegaLimit_subset_critical`, `binding_unique_critical_of_strictMonoGrad`,
`kuramoto_binding_omegaLimit_subset_critical` (`BindingRelaxation.lean:90,120,148,164`).

**CARRIED / IMPORTED.** `K_BKT = 2/π` (Kosterlitz, the program's single import); `β = K/D` as effective
coupling (LT-18); the `m^D` capacity count and `m ≈ 2.8√n_eff` (`NPD_BAND_CAPACITY`, `CAPACITY_GENERATION`);
the edge-law statics (`EDGE_LAW_PINNING`).

**MEASURED (fired rigs, boundary-grade, scope stated).** DEPTH-NEUTRAL `τ_e` ratio 1.14 (3-seed mean ≈1.535
as logged), shapes AMBIGUOUS; DEPTH-IRRELEVANT-TO-ROUTING `d′` 1.05→0.98→0.79 decreasing — both QUENCHED /
2D-torus only (`deep_substrate_results.json`, commit `ef9a11d`). Grown-encoder PARTIAL: trained 0.91,
gap +0.766, unseen×unseen 0.136≈floor, `generalizes=False` (same commit).

**CONJECTURE-ours (named, not established).** That the coupled loop actually **converges** to `N*` (same
open status as the K-homeostat's L2 attractor NULL); that directed growth raises **barrier-stable** (not
merely representational) capacity; that **placement-by-demand escapes DEPTH-NEUTRAL** — the whole growth
bet.

**REFUTED-ON-VEHICLE (fired negatives, scope stated).** Imposed quenched depth is DEPTH-NEUTRAL for memory
and DEPTH-IRRELEVANT for routing on the fair-budget 2D torus; the strong-form `[m^D-DYNAMICAL]` depth-scaling
of barrier-stable capacity is refuted on that vehicle (`CAPACITY_GENERATION §A.5`). *On-this-vehicle*, not
universal — a grown substrate is the deliberately-split open question.

**Discipline ledger.** No lake, no Lean edit, no kernel node touched — kernel stays **128 nodes**
(`generated/registry.yaml:4`, HEAD f2b1da0), gate untouched. No rig run, no heavy compute, no git commit
(orchestrator reviews + commits; `foundation/` is a nested repo — no `git add` from parent). Engine source
(`growth.rs`, `bridge.rs`, `coherence_gate.rs`) read READ-ONLY, never edited (it lives in the parent repo,
not `foundation/`). Every `file:line` cited was opened this session; the birth-death / SA literature is
cited as standard and **not re-verified against the web** (INTEGRITY SCAR honored). Honest tiers throughout;
the DEPTH-NEUTRAL verdict is reported at its measured boundary strength, and the neurogenesis story is held
to `CONJECTURE-ours` — it does not paper over the caution.

*Anti-circularity note: this document derives no VALUE that feeds any hypothesis binder — the N-homeostat
and Δseparability results are structural (node-count dynamics and finite counting); `2/π` enters only
through the already-kernel-certified `R0_two_div_pi_bound` as the operating point, and stays IMPORTED. The
NK / nk_jump binder discipline is respected: nothing here proves or consumes the BKT value.*
