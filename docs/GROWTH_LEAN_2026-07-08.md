# G-LEAN — THE GROWTH THEOREMS as kernel nodes (2026-07-08)

**File:** `Foundation/Rung0_Substrate/Growth.lean` (rung 0, added to `Foundation.lean`).
**Kernel:** node_count **128 → 137** (9 new nodes). HEAD before: `f2b1da0`. `lake build` green;
`lake env lean --run Tools/GenViews.lean` → *"gen_views OK — 137 nodes; all `proven` nodes ⊆ allowlist,
no sorry; rung-clean (no cross-rung leaks)."* Every new node's transitive axiom basis is EXACTLY the
**blessed three** `{propext, Classical.choice, Quot.sound}` (verified in `generated/registry.yaml`).
No `git add`/commit performed (nested repo; orchestrator commits).

This formalizes the mathematical content of the living-lattice growth ops
(`lattice_engine/src/growth.rs`, `bridge.rs`, `coherence_gate.rs`) at the level the existing substrate
machinery supports — no overreach; the conditional pieces are named, not hidden.

---

## What landed, leg by leg

### Leg (a) — SPAWN-IS-DESCENT — **PROVEN-KERNEL (blessed-three), fully landed**

The engine spawns a new node at the neighbour-consensus phase `θ_new = arg ∑_{j∈nbrs} e^{iθ_j}`
(`growth.rs:165–174`), wired to those neighbours. Its local energy in its own coordinate `x`
(neighbours `θ_j` fixed, couplings `K_j`) is `E(x) = −∑_j K_j cos(x − θ_j)` — the one-coordinate
restriction of the Kuramoto/XY energy, i.e. the *new free site* of the just-landed binding atom
(`BindingRelaxation.lean`).

The whole sum of cosines **collapses to a single shifted cosine**:

| node | statement | meaning |
|---|---|---|
| `localSpawnEnergy_polar` | `E(x) = −R cos(x − x⋆)`, `(R,x⋆)` = polar form of `∑ K_j e^{iθ_j}` | the sum of cosines IS one cosine centred at the consensus |
| `localSpawnEnergy_ge` | `E(x⋆) ≤ E(x)` for all `x` | **the headline: x⋆ is the GLOBAL argmin** — spawning does not raise the new node's energy at birth; it places it at the minimum |
| `localSpawnEnergy_foc` | `∑_j K_j sin(x⋆ − θ_j) = 0` | the first-order/torque-balance condition — x⋆ is a **critical point** (∇E = 0) |
| `localSpawnEnergy_soc` | `∑_j K_j cos(x⋆ − θ_j) = R ≥ 0` | the curvature at x⋆ is the coherence amplitude `R = |∑ K e^{iθ}| ≥ 0`: a local **min**, strict on the aligned branch R>0 |
| `exists_consensus_polar` | `∃ R≥0, x⋆ : ∑ K cos θ = R cos x⋆ ∧ ∑ K sin θ = R sin x⋆` | the consensus always exists; **ties `x⋆` to `Complex.arg ∑ K e^{iθ}`** — exactly the engine's `arg ∑ e^{iθ}` (unweighted = equal K) |

(plus the kernel-proven helper `localSpawnEnergy_consensus`: `E(x⋆) = −R`, the minimum value.)

**Tie to the caution / discipline.** `localSpawnEnergy_ge` is the precise sense in which *growth ⊆ the
descent structure*: the spawned coordinate is placed at the argmin of ITS local energy, so the birth
event cannot increase the substrate's energy in the new degree of freedom. This is the static optimum
statement; the *dynamical* claim that the gradient flow actually settles the new node onto `x⋆` rides
the standing **Flow-construction frontier** (`kuramoto_lasalle`'s `hflow`) — CARRIED, not re-proved
here (identical to every dynamics capstone in the repo).

### Leg (b) — PRUNE-PRESERVES-CRITICALITY — **PROVEN-KERNEL (blessed-three), exact 0-coupling case**

A node dies when its coupling starves (`growth.rs:81–100`, `K_slow < 0.01` for N steps). We prove the
**exact** endpoint (`ε → 0`) — a fully decoupled last node (all incident couplings zero):

| node | statement | meaning |
|---|---|---|
| `kuramoto_prune_energy` | `kuramotoEnergy K φ = kuramotoEnergy (restrictLast K) ψ` (ψ = φ on surviving nodes) | **prune is an EXACT restriction**: the decoupled node contributes nothing; the full energy *factors through* the restriction, so the energy landscape of the remainder is preserved verbatim — hence every critical point / minimum / level set is preserved |
| `kuramoto_prune_free` | configs agreeing off the last node have equal energy | the decoupled node is a **free direction / its own component**; the substrate places no constraint on it (the `NestedDepth.splits_of_cut` picture: a decoupled node is a separate component) |

These reference the **real** coherence energy `kuramotoEnergy` (Kuramoto.lean), not an idealized cousin.
Critical-point preservation is delivered at the energy level: `kuramoto_prune_energy` says the full
energy is (as a function of the surviving coordinates) *identical* to the remainder's energy, and
`kuramoto_prune_free` says the removed coordinate is flat — together, the critical set of the remainder
is exactly the critical set of the full system restricted to the surviving nodes, with the pruned
coordinate free.

**What stayed conditional (stated, not proved):**
- *The O(ε) near-decoupled version.* "All incident weights `< ε` ⟹ the remainder energy differs by
  `O(ε)` and the critical set is preserved in the `ε → 0` limit" is the continuity thickening of the
  exact statement. The exact `ε = 0` case (the cleanest form the brief names) is landed; the `O(ε)`
  perturbation bound is a **named CONDITIONAL** (a standard Lipschitz-in-K argument, not built here).
- *The explicit gradient-bijection node* `kuramotoGrad K φ = 0 ↔ kuramotoGrad (restrictLast K) ψ = 0`
  is a clean follow-on to `kuramoto_prune_energy` (the energy factors through the restriction ⇒ the
  gradients correspond via the coordinate inclusion's adjoint); it is **CARRIED** — the content is
  already established at the energy level; the explicit gradient node needs the reduced-space PiLp
  continuous-linear-restriction, deferred to avoid the PiLp CLM plumbing.

### Leg (c) — DIFFERENTIATION (the crown) — **PROVEN-KERNEL (blessed-three), the 2-site minimal case**

The directed collision-spawn (`bridge.rs:2720 compute_directed_spawn`) adds a node to pull apart
memories that have COLLIDED (share a fixed point). We prove the minimal seed **in full**:

*Setup.* Two nodes anchored to a common context (phase 0, coupling `a>0`) have collided — both sit at
0, phase gap 0 (this "before" state is `localSpawnEnergy_ge` with a single neighbour at 0). Add a
discriminator clamped at `ψ ∈ (0,π)`, coupled to node 1 only, `b>0`. Node 1's new equilibrium is the
spawn consensus of `{context 0, discriminator ψ}`, `x₁⋆ = arg(a + b e^{iψ})` — **leg (a) powers leg (c)**.

| node | statement | meaning |
|---|---|---|
| `differentiation_separates` | `0 < arg(a + b e^{iψ})` (helper `differentiation_separates_lt_pi`: `< π`) | **strict separation**: node 1's new fixed point `x₁⋆ ∈ (0,π)` is strictly greater than node 2's (still 0) — the two formerly-identical nodes acquire DISTINCT fixed points; the phase gap goes `0 → x₁⋆ > 0` |
| `differentiation_energy` | `E₁(x₁⋆) < E₁(0)` | **collision destabilised**: node 1's energy at its new equilibrium is strictly below its energy at the collision phase 0 — the discriminating coupling strictly lowers the energy away from the collision (the collided config is no longer node 1's minimum) |

**What stayed conditional (stated, not proved):** the **general** differentiation claim — for two
arbitrary configs sharing a fixed point (collision), adding a node that couples positively to one
pattern's support and not the other's yields distinct fixed points, formalized via Fiedler / overlap
(`Fiedler.lean` λ₂) — is a **named CONDITIONAL**. The 2-site minimal case is the kernel seed; the
general statement needs the multi-node fixed-point map and an overlap/connectivity separation bound,
not attempted here.

---

## The depth-neutral caution, stated precisely (NOT assumed away)

IMPOSED static depth bought nothing (`ef9a11d`: deep-substrate DEPTH-NEUTRAL; grown-encoder PARTIAL —
invariance-generalization is the wall). **These theorems do not claim growth closes that wall.** They
formalize a strictly weaker, honest fact: the growth OPS are *well-posed and compatible with the
substrate's descent/critical structure* —
- spawn lands the new coordinate at the energy **minimum** of its local field (`localSpawnEnergy_ge`),
- prune is an **exact restriction** that preserves the landscape (`kuramoto_prune_energy`),
- a discriminating spawn **provably separates** the specific colliding pair (`differentiation_*`).

The bet that DEMAND-DRIVEN growth differs from imposed depth is *precisely* that spawn fires ON a
collision/saturation signal and places the node at the argmin of THAT stressed configuration (leg a),
and that a directed collision-spawn provably pulls the collided pair apart (leg c) — capacity added
*where the demand is*, not uniformly. Whether that demand-locality closes the
invariance-generalization wall is an **empirical** question these nodes do not settle; they make the
operation mathematically sound, no more. That boundary is the honest tier of the whole growth bet.

---

## Anti-circularity

No derived canon VALUE (`R₀ = 0.30320246`, `2/π`, `α`, `137`, `K_BKT`) appears in any hypothesis binder
of any of the 11 theorems. Every statement is a structural fact about sums of cosines / the coherence
energy, assuming no constant: the binders are the abstract `K, θ, R, x⋆` (with the polar relation
`hC/hS`) and `a, b, ψ` (with positivity + `ψ ∈ (0,π)` — π the mathematical constant, not a lattice
value). Grep-clean (`grep -nE "0\.3032|2/π|alpha|R0|K_BKT" Growth.lean` → none in any binder).

---

## Foundation nodes built on (verified on disk, file:line)

- `Kuramoto.lean` — `kuramotoEnergy K φ = −∑ K cos Δθ` (leg b references the real energy directly).
- `BindingRelaxation.lean` — the new spawned node IS the binding atom's *new free site* (leg a is its
  one-coordinate restriction); conceptual base, not a Lean dependency.
- `NestedDepth.lean` — `splits_of_cut` (a decoupled node = its own component; leg b's free-direction).
- `Fiedler.lean` — λ₂ / algebraic connectivity, the machinery the general leg-(c) conditional would use.

## Engine source ported-from (READ, not edited; parent repo)

- `lattice_engine/src/growth.rs` — `GrowthManager`: spawn at neighbour consensus `arg ∑ e^{iθ}`
  (`:165–174`); death by `K_slow < 0.01` starvation (`:81–100`).
- `lattice_engine/src/bridge.rs:2720` `compute_directed_spawn` — the directed collision-spawn
  (differentiate collided memories) formalized minimally by leg (c).
- `lattice_engine/src/coherence_gate.rs` — the free-component-reaches-clamped-vertex gate (same
  anchoring as the binding atom).

---

## Exact new node names (9)

```
Foundation.Rung0.localSpawnEnergy_polar     # (a) energy collapse to −R cos(x−x⋆)
Foundation.Rung0.localSpawnEnergy_ge        # (a) SPAWN-IS-DESCENT: consensus = global argmin
Foundation.Rung0.localSpawnEnergy_foc       # (a) first-order condition ∑ K sin(x⋆−θ)=0
Foundation.Rung0.localSpawnEnergy_soc       # (a) second-order: curvature = R ≥ 0
Foundation.Rung0.exists_consensus_polar     # (a) consensus exists = arg ∑ K e^{iθ}
Foundation.Rung0.kuramoto_prune_energy      # (b) prune = exact restriction (0-coupling)
Foundation.Rung0.kuramoto_prune_free        # (b) decoupled node = free direction / own component
Foundation.Rung0.differentiation_separates  # (c) strict separation 0 < x₁⋆ (< π)
Foundation.Rung0.differentiation_energy     # (c) collision destabilised: E₁(x₁⋆) < E₁(0)
```

Additional kernel-proven helpers (blessed-three, not registered as nodes):
`localSpawnEnergy_consensus` (`E(x⋆) = −R`), `differentiation_separates_lt_pi` (`x₁⋆ < π`).

**Tier summary:** leg (a) fully PROVEN-KERNEL (static optimum; dynamical convergence CARRIED via the
Flow frontier). leg (b) PROVEN-KERNEL for the exact 0-coupling case (O(ε) thickening + explicit
gradient node CARRIED/CONDITIONAL). leg (c) PROVEN-KERNEL for the 2-site minimal case (general
Fiedler/overlap separation = named CONDITIONAL).
