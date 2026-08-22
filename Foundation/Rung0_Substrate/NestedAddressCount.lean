/-
Rung 0 (substrate) — NESTED ADDRESS COUNT as finite combinatorics.

This module formalizes only the representational ceiling carried by a nested address geometry.
For `d` addressable tiers, with tier `ℓ` resolving `m ℓ` symbols, `addrCount m d` is the
finite product of the per-tier alphabet sizes.  Its value is therefore `M ^ d` when every tier
has the same resolution `M`.

HONEST SCOPE.  These declarations count resolvable representations.  They do not prove that any
address is barrier-stable, dynamically retained, learned, or reachable, and they make no claim
about dynamical capacity or capability.  The depth bound only composes an assumed address depth
with the structural `npd_le` node bound from `NestedDepth`; it does not supply that assumption.
-/
import Foundation.Rung0_Substrate.NestedDepth

namespace Foundation.Rung0

/-- The representational address count through `d` tiers.  `Finset.range d` is the zero-based
encoding of the mathematical tiers `1, ..., d`; its factors are `m 0, ..., m (d - 1)`. -/
def addrCount (m : ℕ → ℕ) (d : ℕ) : ℕ :=
  ∏ ℓ ∈ Finset.range d, m ℓ

/-- Adding one address tier multiplies the representational count by that tier's resolution. -/
theorem addrCount_succ (m : ℕ → ℕ) (d : ℕ) :
    addrCount m (d + 1) = m d * addrCount m d := by
  simp [addrCount, Finset.prod_range_succ, Nat.mul_comm]

/-- A uniform per-tier resolution `M` gives the representational ceiling `M ^ d`. -/
theorem addrCount_uniform (M d : ℕ) (m : ℕ → ℕ) (hm : ∀ ℓ, m ℓ = M) :
    addrCount m d = M ^ d := by
  simp [addrCount, hm, Finset.prod_const, Finset.card_range]

/-- If the number `d` of addressable tiers is bounded by structural NPD, then it is bounded by
the node count.  This is only an exponent/node ceiling; `hd` remains an explicit input. -/
theorem addrDepth_le_nodes (comp : ℕ → ℕ) (hcomp : ∀ k, comp k ≤ k) (n d : ℕ)
    (hd : d ≤ npd comp n) : d ≤ n :=
  le_trans hd (npd_le comp hcomp n)

end Foundation.Rung0
