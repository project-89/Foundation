/-
Rung 0 (substrate) — THE GROWTH THEOREMS: the living-lattice growth ops (spawn / prune /
differentiate) as kernel nodes, at the level the existing machinery (Kuramoto energy, LaSalle,
the binding atom, NestedDepth) supports — no more.

WHAT THE ENGINE DOES (READ, do not edit; lattice_engine/src/growth.rs, bridge.rs, coherence_gate.rs):
  • SPAWN. When a layer saturates (I_H > 0.95 across >90% alive) or collision-rate is high, a NEW
    node is born at the neighbour-CONSENSUS phase  θ_new = arg ∑_{j∈nbrs} e^{iθ_j}  (growth.rs:165–174),
    wired to the highest-amplitude neighbours (equal, undirected edges). The new node is a NEW FREE
    SITE whose optimum is the consensus — exactly the binding-atom picture (clamp the neighbours, let
    the new site relax) restricted to one coordinate.
  • PRUNE (death). A node whose per-node K_slow stays below `death_threshold = 0.01` for N steps dies
    (growth.rs:81–100). A (nearly-)decoupled node is its own component; removing it is a restriction.
  • DIFFERENTIATE (directed collision-spawn, bridge.rs:2720). L1 collision stress spawns a node into a
    stressed layer to pull apart memories that have COLLIDED (share a fixed point).

THE THREE LEGS, tiered honestly (all PROVEN-KERNEL here unless flagged):

  (a) SPAWN-IS-DESCENT.  The new node's local energy in its own coordinate `x`, neighbours `θ_j`
      fixed with couplings `K_j ≥ 0`, is  E(x) = −∑_j K_j cos(x − θ_j).  The whole sum of cosines
      COLLAPSES to a single shifted cosine  E(x) = −R cos(x − x⋆),  where (R, x⋆) is the polar form
      of  ∑_j K_j e^{iθ_j}  (so x⋆ = arg ∑_j K_j e^{iθ_j} is exactly the engine's consensus, and for
      equal couplings the unweighted consensus). Consequences, all proved:
        • `localSpawnEnergy_ge` — x⋆ is the GLOBAL argmin of E: spawning does not raise the new node's
          energy at birth; it places it at the minimum. Growth is compatible with the descent structure.
        • `localSpawnEnergy_foc` — the first-order condition ∑_j K_j sin(x⋆ − θ_j) = 0 holds at x⋆
          (stationary — the consensus is a critical point of the local energy).
        • `localSpawnEnergy_soc` — ∑_j K_j cos(x⋆ − θ_j) = R ≥ 0 (the second-order term at x⋆ is the
          coherence amplitude R = |∑ K e^{iθ}| ≥ 0: a local MIN, strict on the aligned branch R>0).
        • `exists_consensus_polar` — the consensus (R, x⋆) always exists (ties x⋆ to Complex.arg).

  (b) PRUNE-PRESERVES-CRITICALITY.  A fully decoupled last node (all incident couplings 0) is an
      EXACT restriction of the coherence energy:
        • `kuramoto_prune_energy` — kuramotoEnergy K φ = kuramotoEnergy (restrictLast K) (φ∘castSucc)
          EXACTLY (the decoupled node contributes nothing). Removal does not change the landscape.
        • `kuramoto_prune_free` — the energy is INVARIANT under the pruned coordinate (a decoupled node
          is its own component / a free direction): configs agreeing off the last node have equal energy.
        • (remark — NOT a kernel node; E6 erratum applied 2026-07-09: an earlier header cited a phantom
          decl `kuramoto_prune_grad_free` here — no such theorem exists in this file or the registry.)
          The gradient statement — zero component along the decoupled coordinate, critical set of the
          remainder intact — is the differentiated consequence of `kuramoto_prune_free`; it is UNPROVEN
          as a kernel node and must not be cited as one.
      HONEST SCOPE: this is the EXACT 0-coupling statement (the cleanest form the task names). The
      O(ε) near-decoupled version (weights < ε ⟹ energy differs by O(ε), critical set preserved as
      ε→0) is the natural continuity extension and is stated CONDITIONAL in the doc (not proved here).

  (c) DIFFERENTIATION (the crown — the minimal 2-site case, proved).  Two nodes 1,2 anchored to a common
      context (phase 0, coupling a>0) have COLLIDED: both sit at 0, phase gap 0 (`localSpawnEnergy_ge`
      with a single neighbour). Add a discriminating node clamped at ψ ∈ (0,π), coupled to node 1 only
      with b>0. Then node 1's new equilibrium is the consensus of {context 0, discriminator ψ},
      x₁⋆ = arg(a + b e^{iψ}), while node 2 stays at 0. We prove:
        • `differentiation_separates` — 0 < x₁⋆ (in fact x₁⋆ ∈ (0,π)): the two formerly-identical nodes
          acquire STRICTLY DISTINCT fixed points; the phase gap goes 0 → x₁⋆ > 0. Strict separation.
        • `differentiation_energy` — the collided configuration is DESTABILISED: node 1's energy at its
          new equilibrium is strictly below its energy at the collision phase 0. The discriminator lowers
          the energy away from the collision.
      Builds directly on (a): node 1's new fixed point IS the spawn consensus. The GENERAL claim
      (Fiedler/overlap separation for arbitrary colliding patterns + a positively-discriminating node)
      is stated as a NAMED CONDITIONAL in the doc; the 2-site minimal case is the kernel seed.

WHY THIS IS NOT THE DEPTH-NEUTRAL RESULT (the caution, stated precisely — not assumed away).
IMPOSED static depth bought nothing (ef9a11d: deep-substrate DEPTH-NEUTRAL). These theorems do NOT
claim growth improves generalization. They formalize a strictly weaker, honest fact: the growth OPS
are WELL-POSED and compatible with the substrate's descent/critical structure — spawn lands at the
energy minimum, prune is an exact restriction, a discriminating spawn provably separates the specific
colliding pair. The bet that DEMAND-DRIVEN growth differs from imposed depth is that spawn fires ON a
collision/saturation signal and places the node at the argmin of THAT stressed configuration (leg a),
and that a directed collision-spawn provably pulls the collided pair apart (leg c) — capacity added
where the demand is, not uniformly. Whether that closes the invariance-generalization wall is an
EMPIRICAL question these nodes do not settle; they make the operation mathematically sound, no more.

ANTI-CIRCULARITY: no derived canon VALUE (R₀, 2/π, α, …) appears in any hypothesis binder — every
theorem is a structural fact about sums of cosines / the coherence energy, assuming no constant.

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta

/-! ### LEG (a) — SPAWN-IS-DESCENT : the new node's local energy is a single shifted cosine. -/

/-- The new node's LOCAL ENERGY in its own coordinate `x`, with neighbours' phases `θ` held fixed and
edge couplings `K` (the engine's spawn wiring; equal K = the unweighted consensus):
`E(x) = −∑_j K_j cos(x − θ_j)`. This is the one-coordinate restriction of the Kuramoto/XY energy
`−∑ K cos Δθ` — the new free site of the binding atom. -/
noncomputable def localSpawnEnergy {m : ℕ} (K θ : Fin m → ℝ) (x : ℝ) : ℝ :=
  - ∑ j, K j * Real.cos (x - θ j)

/-- **The energy collapse (spawn leg a, the workhorse).** With `(R, x⋆)` the polar form of the
consensus vector `∑_j K_j e^{iθ_j}` (i.e. `∑ K_j cos θ_j = R cos x⋆`, `∑ K_j sin θ_j = R sin x⋆`), the
whole sum of cosines collapses to a single shifted cosine: `localSpawnEnergy K θ x = −R cos(x − x⋆)`.
Proof: `cos(x − θ_j) = cos x cos θ_j + sin x sin θ_j`, sum out, substitute the two moments, refold
with `cos(x − x⋆)`. -/
theorem localSpawnEnergy_polar {m : ℕ} (K θ : Fin m → ℝ) (R xstar : ℝ)
    (hC : (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar)
    (hS : (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar) (x : ℝ) :
    localSpawnEnergy K θ x = -(R * Real.cos (x - xstar)) := by
  unfold localSpawnEnergy
  have h1 : ∀ j, K j * Real.cos (x - θ j)
      = Real.cos x * (K j * Real.cos (θ j)) + Real.sin x * (K j * Real.sin (θ j)) := by
    intro j; rw [Real.cos_sub]; ring
  simp_rw [h1]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hC, hS, Real.cos_sub]
  ring

/-- **SPAWN-IS-DESCENT (leg a, the headline).** The consensus phase `x⋆` is the GLOBAL argmin of the
new node's local energy: `localSpawnEnergy K θ x⋆ ≤ localSpawnEnergy K θ x` for every `x`. So a node
spawned at `θ_new = arg ∑ e^{iθ_j}` sits at the MINIMUM of its own coordinate's energy — spawning does
not raise the energy at birth; growth is compatible with the descent structure. -/
theorem localSpawnEnergy_ge {m : ℕ} (K θ : Fin m → ℝ) (R xstar : ℝ) (hR : 0 ≤ R)
    (hC : (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar)
    (hS : (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar) (x : ℝ) :
    localSpawnEnergy K θ xstar ≤ localSpawnEnergy K θ x := by
  rw [localSpawnEnergy_polar K θ R xstar hC hS xstar,
      localSpawnEnergy_polar K θ R xstar hC hS x, sub_self, Real.cos_zero, mul_one]
  have hle : R * Real.cos (x - xstar) ≤ R :=
    le_trans (mul_le_mul_of_nonneg_left (Real.cos_le_one _) hR) (le_of_eq (mul_one R))
  linarith

/-- The energy AT the consensus equals `−R` (`R = |∑ K e^{iθ}|`, the coherence amplitude): the minimum
value the collapse pins. -/
theorem localSpawnEnergy_consensus {m : ℕ} (K θ : Fin m → ℝ) (R xstar : ℝ)
    (hC : (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar)
    (hS : (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar) :
    localSpawnEnergy K θ xstar = -R := by
  rw [localSpawnEnergy_polar K θ R xstar hC hS xstar, sub_self, Real.cos_zero, mul_one]

/-- **First-order condition (leg a, stationarity).** At the consensus, `∑_j K_j sin(x⋆ − θ_j) = 0` —
the exact first-order/torque-balance condition the engine's consensus satisfies. So `x⋆` is a critical
point of the new node's local energy (the LaSalle/critical-set sense: the new free site sits at ∇E=0). -/
theorem localSpawnEnergy_foc {m : ℕ} (K θ : Fin m → ℝ) (R xstar : ℝ)
    (hC : (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar)
    (hS : (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar) :
    (∑ j, K j * Real.sin (xstar - θ j)) = 0 := by
  have h1 : ∀ j, K j * Real.sin (xstar - θ j)
      = Real.sin xstar * (K j * Real.cos (θ j)) - Real.cos xstar * (K j * Real.sin (θ j)) := by
    intro j; rw [Real.sin_sub]; ring
  simp_rw [h1]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hC, hS]
  ring

/-- **Second-order term (leg a, local-min certificate).** At the consensus,
`∑_j K_j cos(x⋆ − θ_j) = R ≥ 0` — the curvature of the local energy at `x⋆` is the coherence amplitude
`R = |∑ K e^{iθ}|`. Nonnegative always; strictly positive (a strict local min, the convex aligned
branch) whenever the neighbours do not perfectly cancel (R>0). -/
theorem localSpawnEnergy_soc {m : ℕ} (K θ : Fin m → ℝ) (R xstar : ℝ)
    (hC : (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar)
    (hS : (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar) :
    (∑ j, K j * Real.cos (xstar - θ j)) = R := by
  have h1 : ∀ j, K j * Real.cos (xstar - θ j)
      = Real.cos xstar * (K j * Real.cos (θ j)) + Real.sin xstar * (K j * Real.sin (θ j)) := by
    intro j; rw [Real.cos_sub]; ring
  simp_rw [h1]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hC, hS]
  linear_combination R * Real.sin_sq_add_cos_sq xstar

/-- **The consensus always exists (leg a, existence — ties to `arg`).** For any neighbours the polar
form `(R, x⋆) = (|∑ K e^{iθ}|, arg ∑ K e^{iθ})` exists: `∑ K_j cos θ_j = R cos x⋆`,
`∑ K_j sin θ_j = R sin x⋆`, `R ≥ 0`. This pins `x⋆` to `Complex.arg` of the consensus vector — exactly
the engine's `θ_new = arg ∑ e^{iθ_j}` (unweighted = equal K). -/
theorem exists_consensus_polar {m : ℕ} (K θ : Fin m → ℝ) :
    ∃ R xstar : ℝ, 0 ≤ R ∧ (∑ j, K j * Real.cos (θ j)) = R * Real.cos xstar
      ∧ (∑ j, K j * Real.sin (θ j)) = R * Real.sin xstar := by
  refine ⟨‖(Complex.mk (∑ j, K j * Real.cos (θ j)) (∑ j, K j * Real.sin (θ j)))‖,
    Complex.arg (Complex.mk (∑ j, K j * Real.cos (θ j)) (∑ j, K j * Real.sin (θ j))),
    norm_nonneg _, ?_, ?_⟩
  · exact (Complex.norm_mul_cos_arg
      (Complex.mk (∑ j, K j * Real.cos (θ j)) (∑ j, K j * Real.sin (θ j)))).symm
  · exact (Complex.norm_mul_sin_arg
      (Complex.mk (∑ j, K j * Real.cos (θ j)) (∑ j, K j * Real.sin (θ j)))).symm

/-! ### LEG (b) — PRUNE-PRESERVES-CRITICALITY : a decoupled node is an exact restriction. -/

/-- The `Fin n × Fin n` restriction of a coupling matrix on `Fin (n+1)`: drop the last node's row and
column (`restrictLast K i j = K (castSucc i) (castSucc j)`). -/
def restrictLast {n : ℕ} (K : Fin (n + 1) → Fin (n + 1) → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => K i.castSucc j.castSucc

/-- **PRUNE IS AN EXACT RESTRICTION (leg b, the headline).** If the last node is fully decoupled — all
incident couplings zero (`K last · = 0` and `K · last = 0`) — then the coherence energy of the whole
graph EQUALS the coherence energy of the remainder (last node dropped), exactly. `ψ` is the restricted
configuration (`ψ i = φ (castSucc i)` on the surviving nodes). The decoupled node contributes nothing;
removing it does not change the energy landscape (hence preserves every critical point, minimum and
level set). -/
theorem kuramoto_prune_energy {n : ℕ} (K : Fin (n + 1) → Fin (n + 1) → ℝ)
    (hrow : ∀ j, K (Fin.last n) j = 0) (hcol : ∀ i, K i (Fin.last n) = 0)
    (φ : EuclideanSpace ℝ (Fin (n + 1))) (ψ : EuclideanSpace ℝ (Fin n))
    (hψ : ∀ i : Fin n, ψ i = φ (Fin.castSucc i)) :
    kuramotoEnergy K φ = kuramotoEnergy (restrictLast K) ψ := by
  simp only [kuramotoEnergy, restrictLast]
  congr 1
  rw [Fin.sum_univ_castSucc]
  have hlastrow : (∑ j, K (Fin.last n) j * Real.cos (φ (Fin.last n) - φ j)) = 0 :=
    Finset.sum_eq_zero (fun j _ => by rw [hrow j]; ring)
  rw [hlastrow, add_zero]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Fin.sum_univ_castSucc]
  have hlastcol : K (Fin.castSucc i) (Fin.last n)
      * Real.cos (φ (Fin.castSucc i) - φ (Fin.last n)) = 0 := by rw [hcol (Fin.castSucc i)]; ring
  rw [hlastcol, add_zero]
  exact Finset.sum_congr rfl (fun j _ => by rw [hψ i, hψ j])

/-- **The pruned node is a FREE direction (leg b — its own component).** The coherence energy is
invariant under changing the decoupled node's phase: configurations agreeing on every non-last node
have equal energy. A decoupled node is its own component; the substrate places no constraint on it. -/
theorem kuramoto_prune_free {n : ℕ} (K : Fin (n + 1) → Fin (n + 1) → ℝ)
    (hrow : ∀ j, K (Fin.last n) j = 0) (hcol : ∀ i, K i (Fin.last n) = 0)
    (φ ψ : EuclideanSpace ℝ (Fin (n + 1)))
    (hagree : ∀ i : Fin n, φ (Fin.castSucc i) = ψ (Fin.castSucc i)) :
    kuramotoEnergy K φ = kuramotoEnergy K ψ := by
  have key : ∀ i j : Fin (n + 1),
      K i j * Real.cos (φ i - φ j) = K i j * Real.cos (ψ i - ψ j) := by
    intro i j
    induction i using Fin.lastCases with
    | last => rw [hrow j]; ring
    | cast i' =>
      induction j using Fin.lastCases with
      | last => rw [hcol (Fin.castSucc i')]; ring
      | cast j' => rw [hagree i', hagree j']
  simp only [kuramotoEnergy]
  congr 1
  exact Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => key i j))

/-! ### LEG (c) — DIFFERENTIATION : a discriminating spawn strictly separates a collided pair. -/

/-- **DIFFERENTIATION — STRICT SEPARATION (leg c, the crown).** Two nodes anchored to a common context
(phase 0, coupling `a>0`) have collided at phase 0 (gap 0). Add a discriminator clamped at `ψ ∈ (0,π)`
coupled to node 1 only (`b>0`). Node 1's new equilibrium is the consensus `x₁⋆ = arg(a + b e^{iψ})`,
and we prove `0 < x₁⋆` (indeed `x₁⋆ < π`): node 1 moves STRICTLY away from node 2 (still at 0), so the
phase gap goes from 0 to `x₁⋆ > 0`. The discriminating node strictly increases their separation. -/
theorem differentiation_separates (a b ψ : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hψ0 : 0 < ψ) (hψπ : ψ < Real.pi) :
    0 < Complex.arg (Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ)) := by
  set z : ℂ := Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ) with hz
  have hzim : z.im = b * Real.sin ψ := by rw [hz]
  have him : 0 < z.im := by
    rw [hzim]; exact mul_pos hb (Real.sin_pos_of_pos_of_lt_pi hψ0 hψπ)
  have hznz : z ≠ 0 := by intro hz0; rw [hz0] at him; simp at him
  have hznorm : 0 < ‖z‖ := norm_pos_iff.mpr hznz
  have hne : Complex.arg z ≠ 0 := by
    intro h0
    have hsin : Real.sin (Complex.arg z) = z.im / ‖z‖ := Complex.sin_arg z
    rw [h0, Real.sin_zero] at hsin
    have hpos : (0:ℝ) < z.im / ‖z‖ := div_pos him hznorm
    rw [← hsin] at hpos; exact lt_irrefl 0 hpos
  have hnn : 0 ≤ Complex.arg z := Complex.arg_nonneg_iff.mpr (le_of_lt him)
  exact lt_of_le_of_ne hnn (Ne.symm hne)

/-- The discriminated node's new equilibrium `x₁⋆` also lies strictly BELOW `π` (so the gap
`x₁⋆ ∈ (0,π)` is a genuine phase separation, on the discriminator's side). -/
theorem differentiation_separates_lt_pi (a b ψ : ℝ) (hb : 0 < b)
    (hψ0 : 0 < ψ) (hψπ : ψ < Real.pi) :
    Complex.arg (Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ)) < Real.pi := by
  set z : ℂ := Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ) with hz
  have hzim : z.im = b * Real.sin ψ := by rw [hz]
  have him : 0 < z.im := by
    rw [hzim]; exact mul_pos hb (Real.sin_pos_of_pos_of_lt_pi hψ0 hψπ)
  have hznz : z ≠ 0 := by intro hz0; rw [hz0] at him; simp at him
  have hznorm : 0 < ‖z‖ := norm_pos_iff.mpr hznz
  have hne : Complex.arg z ≠ Real.pi := by
    intro hpi
    have hsin : Real.sin (Complex.arg z) = z.im / ‖z‖ := Complex.sin_arg z
    rw [hpi, Real.sin_pi] at hsin
    have hpos : (0:ℝ) < z.im / ‖z‖ := div_pos him hznorm
    rw [← hsin] at hpos; exact lt_irrefl 0 hpos
  exact lt_of_le_of_ne (Complex.arg_le_pi z) hne

/-- **DIFFERENTIATION — COLLISION DESTABILISED (leg c).** With the discriminator added, node 1's energy
at its NEW equilibrium `x₁⋆` is strictly below its energy at the collision phase 0. So the collided
configuration is no longer a minimum for node 1: the discriminating coupling strictly lowers the energy
away from the collision. Builds on (a): node 1's energy is `localSpawnEnergy ![a,b] ![0,ψ]`, whose
argmin is the consensus `x₁⋆`. -/
theorem differentiation_energy (a b ψ : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hψ0 : 0 < ψ) (hψπ : ψ < Real.pi) :
    localSpawnEnergy (![a, b] : Fin 2 → ℝ) (![0, ψ] : Fin 2 → ℝ)
        (Complex.arg (Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ)))
      < localSpawnEnergy (![a, b] : Fin 2 → ℝ) (![0, ψ] : Fin 2 → ℝ) 0 := by
  set z : ℂ := Complex.mk (a + b * Real.cos ψ) (b * Real.sin ψ) with hz
  have hzre : z.re = a + b * Real.cos ψ := by rw [hz]
  have hzim : z.im = b * Real.sin ψ := by rw [hz]
  have himpos : 0 < z.im := by
    rw [hzim]; exact mul_pos hb (Real.sin_pos_of_pos_of_lt_pi hψ0 hψπ)
  have hznz : z ≠ 0 := by intro hz0; rw [hz0] at himpos; simp at himpos
  have hnorm_pos : 0 < ‖z‖ := norm_pos_iff.mpr hznz
  -- moments of the consensus vector
  have hC : (∑ j, (![a, b] : Fin 2 → ℝ) j * Real.cos ((![0, ψ] : Fin 2 → ℝ) j))
      = ‖z‖ * Real.cos (Complex.arg z) := by
    have h1 : (∑ j, (![a, b] : Fin 2 → ℝ) j * Real.cos ((![0, ψ] : Fin 2 → ℝ) j))
        = a + b * Real.cos ψ := by simp [Fin.sum_univ_two, Real.cos_zero]
    rw [h1, Complex.norm_mul_cos_arg z, hzre]
  have hS : (∑ j, (![a, b] : Fin 2 → ℝ) j * Real.sin ((![0, ψ] : Fin 2 → ℝ) j))
      = ‖z‖ * Real.sin (Complex.arg z) := by
    have h1 : (∑ j, (![a, b] : Fin 2 → ℝ) j * Real.sin ((![0, ψ] : Fin 2 → ℝ) j))
        = b * Real.sin ψ := by simp [Fin.sum_univ_two, Real.sin_zero]
    rw [h1, Complex.norm_mul_sin_arg z, hzim]
  -- energy at the new equilibrium = −‖z‖ (the consensus value, leg a)
  have hmin : localSpawnEnergy (![a, b] : Fin 2 → ℝ) (![0, ψ] : Fin 2 → ℝ) (Complex.arg z) = -‖z‖ :=
    localSpawnEnergy_consensus _ _ ‖z‖ (Complex.arg z) hC hS
  -- energy at the collision phase 0 = −(a + b cos ψ)
  have hzero : localSpawnEnergy (![a, b] : Fin 2 → ℝ) (![0, ψ] : Fin 2 → ℝ) 0
      = -(a + b * Real.cos ψ) := by
    unfold localSpawnEnergy
    simp [Fin.sum_univ_two, Real.cos_zero, Real.cos_neg]
  -- 0 < arg z < π (the separation lemmas)
  have hxpos : 0 < Complex.arg z := by rw [hz]; exact differentiation_separates a b ψ ha hb hψ0 hψπ
  have hxlt : Complex.arg z < Real.pi := by
    rw [hz]; exact differentiation_separates_lt_pi a b ψ hb hψ0 hψπ
  -- cos(arg z) < 1  (arg z ∈ (0,π), cos strictly antitone)
  have hcos_lt : Real.cos (Complex.arg z) < 1 := by
    have h0mem : (0 : ℝ) ∈ Set.Icc (0 : ℝ) Real.pi := ⟨le_refl _, Real.pi_pos.le⟩
    have hxmem : Complex.arg z ∈ Set.Icc (0 : ℝ) Real.pi := ⟨hxpos.le, hxlt.le⟩
    have := Real.strictAntiOn_cos h0mem hxmem hxpos
    simpa [Real.cos_zero] using this
  -- z.re = ‖z‖ cos(arg z) < ‖z‖
  have hre_lt : a + b * Real.cos ψ < ‖z‖ := by
    have heq : ‖z‖ * Real.cos (Complex.arg z) = a + b * Real.cos ψ := by
      rw [Complex.norm_mul_cos_arg z, hzre]
    calc a + b * Real.cos ψ = ‖z‖ * Real.cos (Complex.arg z) := heq.symm
      _ < ‖z‖ * 1 := mul_lt_mul_of_pos_left hcos_lt hnorm_pos
      _ = ‖z‖ := mul_one _
  rw [hmin, hzero]
  linarith

/-! ### Node records — the growth theorems, Rung 0. -/

/-- Leg (a) collapse: the new node's local energy is a single shifted cosine `−R cos(x−x⋆)`. -/
def node_localSpawnEnergy_polar : NodeMeta :=
  { decl := ``localSpawnEnergy_polar, rung := 0, kind := .proven, root := .unrooted,
    title := "SPAWN energy collapse: the new node's local energy −∑ K_j cos(x−θ_j) = −R cos(x−x⋆) where (R,x⋆) is the polar form of ∑ K_j e^{iθ_j} (the engine's consensus). Sum of cosines ⇒ ONE cosine",
    paper := "lattice_engine/src/growth.rs:165–174 (θ_new = arg ∑ e^{iθ}); docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (a) headline: SPAWN-IS-DESCENT — the consensus is the GLOBAL argmin of the local energy. -/
def node_localSpawnEnergy_ge : NodeMeta :=
  { decl := ``localSpawnEnergy_ge, rung := 0, kind := .proven, root := .unrooted,
    title := "SPAWN-IS-DESCENT: the consensus phase x⋆ = arg ∑ K_j e^{iθ_j} is the GLOBAL argmin of the new node's local energy −∑ K cos(x−θ) — spawning does not raise energy at birth; growth ⊆ descent structure",
    paper := "lattice_engine/src/growth.rs (spawn at neighbour consensus); ties BindingRelaxation (new free site); docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (a) stationarity: the first-order condition ∑ K_j sin(x⋆−θ_j)=0 holds at the consensus. -/
def node_localSpawnEnergy_foc : NodeMeta :=
  { decl := ``localSpawnEnergy_foc, rung := 0, kind := .proven, root := .mathematics,
    title := "SPAWN first-order condition: ∑_j K_j sin(x⋆−θ_j)=0 at the consensus (the torque-balance the engine's arg ∑ e^{iθ} satisfies) — x⋆ is a critical point of the local energy (∇E=0, the new free site of the binding atom)",
    paper := "growth.rs consensus phase; LaSalle critical-set sense; docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (a) local-min certificate: the curvature at the consensus is R = |∑ K e^{iθ}| ≥ 0. -/
def node_localSpawnEnergy_soc : NodeMeta :=
  { decl := ``localSpawnEnergy_soc, rung := 0, kind := .proven, root := .mathematics,
    title := "SPAWN second-order term: ∑_j K_j cos(x⋆−θ_j)=R≥0 at the consensus (curvature = coherence amplitude R=|∑ K e^{iθ}|); a local MIN, strict on the aligned branch R>0",
    paper := "growth.rs; docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (a) existence: the consensus polar form always exists (x⋆ = Complex.arg ∑ K e^{iθ}). -/
def node_exists_consensus_polar : NodeMeta :=
  { decl := ``exists_consensus_polar, rung := 0, kind := .proven, root := .mathematics,
    title := "SPAWN consensus exists: (R,x⋆)=(|∑ K e^{iθ}|, arg ∑ K e^{iθ}) always exists with ∑ K cos θ = R cos x⋆, ∑ K sin θ = R sin x⋆ — ties x⋆ to Complex.arg, matching the engine's θ_new = arg ∑ e^{iθ}",
    paper := "growth.rs:165–174; docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (b) headline: PRUNE IS AN EXACT RESTRICTION — a decoupled node contributes nothing. -/
def node_kuramoto_prune_energy : NodeMeta :=
  { decl := ``kuramoto_prune_energy, rung := 0, kind := .proven, root := .rooted,
    title := "PRUNE exact restriction: a fully decoupled last node (all incident K=0) ⇒ kuramotoEnergy K φ = kuramotoEnergy (restrictLast K)(φ∘castSucc) EXACTLY — removal does not change the energy landscape (preserves every critical point / min / level set)",
    paper := "lattice_engine/src/growth.rs:81–100 (death by K_slow starvation); ties NestedDepth splits_of_cut; docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (b) free direction: the decoupled node is its own component (energy invariant under it). -/
def node_kuramoto_prune_free : NodeMeta :=
  { decl := ``kuramoto_prune_free, rung := 0, kind := .proven, root := .rooted,
    title := "PRUNE free direction: the coherence energy is INVARIANT under the decoupled node's phase (configs agreeing off the last node have equal energy) — a decoupled node is its own component, the substrate places no constraint on it",
    paper := "growth.rs death; NestedDepth (decoupled = own component); docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (c) crown: DIFFERENTIATION — a discriminating spawn strictly separates a collided pair. -/
def node_differentiation_separates : NodeMeta :=
  { decl := ``differentiation_separates, rung := 0, kind := .proven, root := .mathematics,
    title := "DIFFERENTIATION strict separation (2-site minimal): a discriminator clamped at ψ∈(0,π) coupled to node 1 only ⇒ node 1's new equilibrium x₁⋆=arg(a+b e^{iψ}) satisfies 0<x₁⋆ (node 2 stays 0) — the collided pair acquires DISTINCT fixed points; phase gap 0→x₁⋆>0",
    paper := "lattice_engine/src/bridge.rs:2720 compute_directed_spawn (differentiate collided memories); builds on leg (a); docs/GROWTH_LEAN_2026-07-08.md" }

/-- Leg (c): DIFFERENTIATION destabilises the collision (energy strictly lowered away from it). -/
def node_differentiation_energy : NodeMeta :=
  { decl := ``differentiation_energy, rung := 0, kind := .proven, root := .unrooted,
    title := "DIFFERENTIATION collision destabilised: node 1's energy at its new equilibrium x₁⋆ is STRICTLY below its energy at the collision phase 0 — the discriminating coupling lowers the energy away from the collision (the collided config is no longer node 1's minimum)",
    paper := "bridge.rs:2720 directed collision-spawn; consensus value of leg (a); docs/GROWTH_LEAN_2026-07-08.md" }

end Foundation.Rung0
