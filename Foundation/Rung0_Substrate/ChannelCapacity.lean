/-
Rung 0 (substrate) — the SHANNON / CHANNEL-CAPACITY face of the free-energy program: the LT-64/
67/68 information ridge, riding the kernel-certified Bessel tree (`Bessel.lean`, `BesselDeriv.lean`,
`EntropySpectrum.lean`, `R0Monotone.lean`, `CLR.lean`). Survey source:
`foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md` (Tier-1 shortlist; identities re-verified
numerically there to machine precision).

  C(β) = −log I₀(β) + β·R₀(β)            LT-64 Thm 2.1 (von Mises channel capacity)
       = log 2π − S_vM(β)                capacity = entropy DEFICIT from the uniform state
       = zpe(β) − β·(1 − R₀(β))          capacity on the certified LT-57 nodes (survey §3.2)
  dC/dβ = β·χ(β) > 0   for β > 0         (NOT R₀ — LT-78 Cor 9.2 kernel-refuted below)
  at the CLR fixed point R₀(K*) = 2K*/r:  V(K*)/η = C(K*) − (K*)²/r    LT-67 Thm 3.2
  S₂(K) = 2K − log I₀(2K) = C(2K) + 2K·(1 − R₀(2K))    LT-68 Thm 4.1 + Cor 4.2b

HONEST SCOPE / ERRATA RECORDED HERE (to propagate to the registry):
  • dC/dβ = β·χ, NOT R₀. LT-78 Cor 9.2 ("CLR equilibrium maximizes η·C_channel − λK²",
    `coulomb_gas_schwinger_correspondence.md:882-899`, labeled DERIVED there) rests on the wrong
    derivative dC/dK = R₀ and is FALSE — kernel-refuted by `channelCapacity_hasDerivAt`
    (survey ERROR 3). Consequently the capacity-as-CLR-objective claim is FALSE: the argmax of
    η·C − λK² sits at χ(K) = 2/r while the CLR equilibrium sits at R₀(K*) = 2K*/r — different
    points (K = 1.0937 vs K* = 2.1725 at r = 6, survey §3.5). Capacity RISES along any CLR
    segment with K̇ > 0 (dC/dβ > 0, `channelCapacity_deriv_pos`), but capacity is NOT the
    Lyapunov functional — the certified one is V = η[−c·log I₀ + K²/r] (`CLR.lean`).
  • LT-64 Cor 2.2's β→∞ limit "C → log 2π" is WRONG: capacity diverges ~ ½log(2πβ) − ½
    (survey ERROR 1; the corpus itself has the correct asymptote at LT-78 §9.1). The β→0 half,
    C → 0, is correct: `channelCapacity_zero`.
  • The engine's "Shannon-CLR" S_ij push is NOT Shannon-derived — it is Fiedler eigenvalue
    perturbation theory (LT-174); "Shannon" is a name inherited from LT-64's interpretive frame
    (K = channel SNR), not a Shannon-entropy derivation (survey §2, ERROR-adjacent finding).
  • The OPERATIONAL meaning of C — capacity (mutual-information optimum) of the additive von
    Mises noise channel on S¹ with uniform input — is carried corpus-side (LT-64 Thm 2.1,
    App A.1-A.2). Here C is DEFINED in its closed Bessel form, the `massGap`/`zpe` definitional
    pattern of `EntropySpectrum.lean`.
  • `renyi2`'s identification with −log Σₙ pₙ² (pₙ = Iₙ(K)/e^K) needs Parseval
    Σₙ Iₙ(K)² = I₀(2K) — CARRIED (survey Tier-2 item 8, not migrated); the def below is LT-68's
    Parseval-derived closed form, and the proven node is the ring identity linking it to C(2K).

Cites: `foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md`; LT-64
`papers/current/lattice_theory/information_theoretic_bridge_theorem.md`; LT-67
`papers/current/lattice_theory/clr_potential_theory_barriers.md`; LT-68
`papers/current/lattice_theory/entanglement_spectral_entropy_theorem.md`; LT-78 refuted at
`papers/current/lattice_theory/coulomb_gas_schwinger_correspondence.md:882-899`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.CLR

namespace Foundation.Bessel
open Real Foundation.Meta

/-! ### The von Mises channel capacity (LT-64 Thm 2.1, closed Bessel form) -/

/-- **LT-64's von Mises channel capacity**, closed Bessel form:
`C(β) = −log I₀(β) + β·R₀(β)`. The operational content (this equals the mutual-information
optimum of the additive von Mises noise channel on S¹ with uniform input, LT-64 Thm 2.1
App A.1-A.2; survey re-verified vs direct MI quadrature to 6.7e-16) is carried corpus-side;
here the closed form is the DEFINITION — the `massGap`/`zpe` pattern. -/
noncomputable def channelCapacity (β : ℝ) : ℝ := -Real.log (I0 β) + β * R0 β

/-- The von Mises differential entropy, LT-64 form: `S_vM(β) = log(2π·I₀(β)) − β·R₀(β)`
(the Gibbs entropy of the von Mises state — the continuous instance of LT-18's
`gibbsEntropy = log Z − β⟨u⟩`, with `Z = 2π·I₀` and `⟨−cos⟩ = −R₀`). -/
noncomputable def vmEntropy (β : ℝ) : ℝ := Real.log (2 * π * I0 β) - β * R0 β

/-- **Capacity on the certified LT-57 nodes**: `C(β) = zpe(β) − β·(1 − R₀(β))` — channel
capacity is the zero-point energy minus β times the coherence deficit (survey §3.2's
observation; pure ring on the `zpe` definition). -/
theorem channelCapacity_eq_zpe_sub (β : ℝ) :
    channelCapacity β = zpe β - β * (1 - R0 β) := by
  unfold channelCapacity zpe
  ring

/-- **Capacity = entropy deficit from uniform** (LT-64 Thm 2.1's proof line):
`C(β) = log 2π − S_vM(β)` — capacity is exactly how far the von Mises state's entropy has
fallen below the uniform (β = 0) state's `log 2π`. -/
theorem channelCapacity_eq_entropy_deficit (β : ℝ) :
    channelCapacity β = Real.log (2 * π) - vmEntropy β := by
  unfold channelCapacity vmEntropy
  rw [Real.log_mul (by positivity) (I0_pos β).ne']
  ring

/-- `C(0) = 0`: no coupling, no capacity — the CORRECT half of LT-64 Cor 2.2 (its β→∞ half,
"C → log 2π", is WRONG: capacity diverges ~ ½log(2πβ) − ½; survey ERROR 1). -/
theorem channelCapacity_zero : channelCapacity 0 = 0 := by
  unfold channelCapacity
  rw [I0_zero, Real.log_one]
  ring

/-! ### The capacity derivative: dC/dβ = β·χ — kernel-refutes LT-78 Cor 9.2 -/

/-- **The capacity slope is β × susceptibility**: `dC/dβ = β·χ(β) = β·(1 − R₀² − R₀/β)`.
Proof: `d(−log I₀) = −R₀` (`hasDerivAt_log_I0`) + product rule on `β·R₀`
(`hasDerivAt_R0`); the `−R₀ + R₀` cancellation leaves exactly `β·R₀′ = β·χ`.

**This KERNEL-REFUTES LT-78 Cor 9.2** (`coulomb_gas_schwinger_correspondence.md:882-899`,
labeled DERIVED there): its claim rests on `dC_channel/dK = R₀`, which is FALSE — the correct
derivative is `β·χ` (survey ERROR 3), and with it the "CLR equilibrium maximizes
η·C_channel − λK²" corollary collapses (argmax at χ(K) = 2/r ≠ CLR fixed point R₀(K*) = 2K*/r;
K = 1.0937 vs K* = 2.1725 at r = 6). NOTE also LT-64 Cor 2.2's β→∞ limit "C → log 2π" is wrong
(capacity diverges ~ ½log(2πβ) − ½; survey ERROR 1) — both errata to propagate to the registry,
recorded here. This also retires LT-64 §8's "prove dC_channel/dK" roadmap item. -/
theorem channelCapacity_hasDerivAt (β : ℝ) (hβ : β ≠ 0) :
    HasDerivAt channelCapacity (β * (1 - R0 β ^ 2 - R0 β / β)) β := by
  have h1 : HasDerivAt (fun k => -Real.log (I0 k)) (-(R0 β)) β :=
    (hasDerivAt_log_I0 β).neg
  have h2 : HasDerivAt (fun k : ℝ => k * R0 k)
      (1 * R0 β + β * (1 - R0 β ^ 2 - R0 β / β)) β :=
    (hasDerivAt_id' (x := β)).mul (hasDerivAt_R0 β hβ)
  have h := h1.add h2
  have heq : -(R0 β) + (1 * R0 β + β * (1 - R0 β ^ 2 - R0 β / β))
      = β * (1 - R0 β ^ 2 - R0 β / β) := by ring
  rw [heq] at h
  show HasDerivAt (fun k => -Real.log (I0 k) + k * R0 k)
    (β * (1 - R0 β ^ 2 - R0 β / β)) β
  exact h

/-- **Capacity is strictly increasing in coupling**: `dC/dβ = β·χ > 0` for `β > 0` — rides
`R0_deriv_pos` (χ > 0, von Mises variance positivity). So capacity rises along any CLR
trajectory segment with K̇ > 0 — but capacity is NOT the CLR's Lyapunov functional
(see the module header erratum on LT-78 Cor 9.2). -/
theorem channelCapacity_deriv_pos (β : ℝ) (hβ : 0 < β) :
    0 < β * (1 - R0 β ^ 2 - R0 β / β) :=
  mul_pos hβ (R0_deriv_pos β hβ)

/-! ### The information decomposition at the CLR fixed point (LT-67 Thm 3.2) -/

/-- **LT-67 Thm 3.2 (Information Decomposition), conditional form**: AT the CLR fixed point
`R₀(K) = 2K/r`, the certified CLR potential (`CLR.lean`'s `vonMisesPotential`, full alignment
`c = 1`) decomposes as `V(K)/η = C(K) − K²/r` — the learning rule's Lyapunov VALUE at
equilibrium is exactly channel capacity minus the resource (coupling) cost. This is the ONLY
correct corpus link between the certified CLR potential and channel capacity: an *accounting*
of the equilibrium potential in information units, NOT an optimization claim (the optimization
version, LT-78 Cor 9.2, is refuted — see `channelCapacity_hasDerivAt`). Survey re-verified to
≤ 9.7e-14 at r ∈ {4.5, 5, 6, 8}. -/
theorem clrPotential_eq_capacity_sub (η r K : ℝ) (hη : η ≠ 0)
    (hFP : R0 K = 2 * K / r) :
    Foundation.Rung0.vonMisesPotential η r 1 K / η = channelCapacity K - K ^ 2 / r := by
  unfold Foundation.Rung0.vonMisesPotential channelCapacity
  rw [hFP, mul_div_cancel_left₀ _ hη]
  ring

/-! ### Rényi-2 / Parseval form (LT-68 Thm 4.1 + Cor 4.2b) -/

/-- LT-68's Rényi-2 spectral entropy in its **Parseval-derived closed form**
`S₂(K) = 2K − log I₀(2K)` (LT-68 Thm 4.1). The identification with `−log Σₙ pₙ²` for the
Bessel spectral distribution `pₙ = Iₙ(K)/e^K` needs Parseval `Σₙ Iₙ(K)² = I₀(2K)` — CARRIED
(survey Tier-2 item 8); here the closed form is the definition. -/
noncomputable def renyi2 (K : ℝ) : ℝ := 2 * K - Real.log (I0 (2 * K))

/-- **LT-68 Cor 4.2b**: `S₂(K) = C(2K) + 2K·(1 − R₀(2K))` — Rényi-2 purity is channel capacity
at DOUBLED coupling plus 2K times the coherence deficit at 2K (exact algebra; survey
re-verified to ≤ 4.4e-16). Equivalently, via `channelCapacity_eq_zpe_sub`: `S₂(K) = zpe(2K)` —
the Rényi-2 entropy IS the zero-point energy at doubled coupling. -/
theorem renyi2_eq_capacity_add (K : ℝ) :
    renyi2 K = channelCapacity (2 * K) + 2 * K * (1 - R0 (2 * K)) := by
  unfold renyi2 channelCapacity
  ring

/-! ### Node records (Shannon/channel-capacity face; Rung 0) -/

/-- Capacity = entropy deficit from uniform (LT-64 Thm 2.1's content, definitional bridge). -/
def node_capacity_entropy_deficit : NodeMeta :=
  { decl := ``channelCapacity_eq_entropy_deficit, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-64 Thm 2.1 (bridge): C(β) = log 2π − S_vM(β) — capacity is the entropy deficit from uniform; also C = zpe − β(1−R₀) on the LT-57 nodes (channelCapacity_eq_zpe_sub) and C(0)=0 (the correct half of Cor 2.2; its β→∞ half is WRONG, survey ERROR 1)",
    paper := "corpus information_theoretic_bridge_theorem.md Thm 2.1 (operational MI meaning carried); foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md §3.2, Tier-1 items 1+3" }

/-- The capacity derivative node — the LT-78 refutation. -/
def node_channelCapacity_deriv : NodeMeta :=
  { decl := ``channelCapacity_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "dC/dβ = β·χ > 0 — kernel-refutes LT-78 Cor 9.2's dC/dK=R₀ (capacity-as-CLR-objective FALSE: argmax χ=2/r ≠ CLR fixed point R₀=2K/r); positivity corollary channelCapacity_deriv_pos rides R0_deriv_pos; retires LT-64 §8 roadmap item",
    paper := "coulomb_gas_schwinger_correspondence.md:882-899 REFUTED; information_theoretic_bridge_theorem.md §8; foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md ERROR 3 + §3.4, Tier-1 item 2" }

/-- The LT-67 Thm 3.2 information decomposition at the CLR fixed point. -/
def node_clrPotential_capacity_decomp : NodeMeta :=
  { decl := ``clrPotential_eq_capacity_sub, rung := 0, kind := .proven, root := .rooted,
    title := "at the CLR fixed point: certified potential = channel capacity − resource cost (LT-67 Thm 3.2 conditional): R₀(K)=2K/r ⊢ V(K)/η = C(K) − K²/r — the ONLY correct corpus capacity↔CLR link, an accounting identity not an optimization claim",
    paper := "corpus clr_potential_theory_barriers.md Thm 3.2; ties to the certified CLR.lean vonMisesPotential (c=1); foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md §3.5, Tier-1 item 4" }

/-- LT-68 Cor 4.2b — Rényi-2 ↔ capacity at doubled coupling. -/
def node_renyi2_capacity : NodeMeta :=
  { decl := ``renyi2_eq_capacity_add, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-68 Cor 4.2b: S₂(K) = C(2K) + 2K(1−R₀(2K)) (= zpe(2K)) — Rényi-2 purity is capacity at doubled coupling plus the coherence-deficit term; S₂'s Parseval identification −log Σpₙ² is CARRIED (Σ Iₙ² = I₀(2K) not migrated)",
    paper := "corpus entanglement_spectral_entropy_theorem.md Thm 4.1 + Cor 4.2b; foundation/docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md Tier-1 item 5 (Parseval = Tier-2 item 8)" }

end Foundation.Bessel
