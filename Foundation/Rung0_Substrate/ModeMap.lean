/-
Rung 0 (substrate) — LT-15 (Mode Extraction Theorem), PLM-FINGERPRINT kernel on finite
cluster-phase vectors. This is the honest, kernel-provable core of corpus
`papers/current/lattice_theory/canon/v4_2026-02-14/15_mode_extraction_theorem.md`.

THE PHYSICS. A phase-locked mode (PLM) with `m` clusters carries a mode fingerprint (corpus
Definition 2.3(c)): the k-th Fourier coefficient of the cluster phase-difference distribution,
  `c_k(Φ) = (1/(m(m−1))) ∑_{α≠β} exp(i·k·(Φ_α − Φ_β))`.
The fingerprint is what makes the mode extraction map `Mu` a stable readout of the substrate: it
is (i) Lipschitz in the cluster phases, (ii) invariant under a global phase rotation (gauge), and
(iii) invariant under cluster relabeling. Those three facts are self-contained finite mathematics —
no slow manifold, no spectral machinery — and they are migrated here in full.

WHAT IS PROVEN HERE (all `.proven`, kernel-certified, no sorry):
  • `expI_dist_le`               — the chord bound `|e^{ikθ} − e^{ikθ'}| ≤ k·|θ − θ'|`, the kernel
                                   of corpus Theorem 3.3's mean-value step.
  • `plmFingerprint_lipschitz`   — corpus THEOREM 3.3 (fingerprint Lipschitz bound):
                                   `|c_k(Φ) − c_k(Φ')| ≤ k·2·δ` when every cluster phase moves by
                                   at most `δ` (per-pair difference `|ΔΦ_{αβ} − ΔΦ'_{αβ}| ≤ 2δ`,
                                   matching the doc's `k·‖ΔΦ − ΔΦ'‖_∞` form).
  • `plmFingerprint_phase_shift` — corpus COROLLARY 8.2: gauge invariance, `c_k(Φ + c) = c_k(Φ)`.
  • `plmFingerprint_perm`        — corpus COROLLARY 8.3 (fingerprint component): relabeling the
                                   clusters by any permutation leaves the fingerprint unchanged.

CARRIED PHYSICS (NOT migrated — named, honest scope boundary):
  • THEOREM 3.2 (frequency Lipschitz bound) — BLOCKED on Weyl's eigenvalue perturbation inequality
    `|λ_i(A) − λ_i(B)| ≤ ‖A − B‖_op`, which is ABSENT from mathlib (no Weyl, no Courant–Fischer
    min-max characterization — verified 2026-06-24). This is a real, upstreamable formalization
    gap (like LaSalle was), not a weakness of the corpus proof.
  • Proposition 3.1 (occupancy local constancy) — conditional on the threshold margin S1 and the
    slow manifold `M_m`.
  • Theorem 4.1 (identifiability) — needs the coarsened-graph / `M_m` machinery.
  • Theorem 5.2 (empirical consistency) — ergodic CLT; proof sketch in corpus.
  • Theorem 8.1 (universality) — rides the manifold paper.
  • `M_m` itself is the LT-14 Fenichel frontier.

HONEST STATUS: `proven` (the fingerprint kernel: Lipschitz stability + gauge and relabeling
invariance on finite cluster-phase vectors). Cite corpus `15_mode_extraction_theorem.md`
Theorem 3.3, Corollaries 8.2/8.3; Theorem 3.2 is the named Weyl gap.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {m : ℕ}

/-- The PLM mode fingerprint (corpus LT-15 Definition 2.3(c)): the k-th Fourier coefficient of the
cluster phase-difference distribution, `c_k(Φ) = (1/(m(m−1))) ∑_{α≠β} exp(i·k·(Φ_α − Φ_β))`.
(For the degenerate cases `m ∈ {0,1}` the normalizer is `(0:ℂ)⁻¹ = 0` and the off-diagonal sum is
empty, so the fingerprint is `0` — harmless.) -/
noncomputable def plmFingerprint (k : ℕ) (Φ : Fin m → ℝ) : ℂ :=
  ((m * (m - 1) : ℕ) : ℂ)⁻¹ *
    ∑ p ∈ Finset.univ.offDiag, Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))

/-- **The chord bound** — `|e^{ikθ} − e^{ikθ'}| ≤ k·|θ − θ'|`: the kernel of corpus LT-15
Theorem 3.3's mean-value step. Factor out `e^{ikθ'}` (unit modulus) and bound the remaining
`|e^{ik(θ−θ')} − 1|` by the arc length `k·|θ − θ'|`. -/
theorem expI_dist_le (k : ℕ) (θ θ' : ℝ) :
    ‖Complex.exp (Complex.I * (k * θ)) - Complex.exp (Complex.I * (k * θ'))‖ ≤ k * |θ - θ'| := by
  -- Rearrange both exponents around the pivot `I·(k·θ' : ℝ)`.
  have h1 : Complex.I * (k * θ)
      = Complex.I * ((k * θ' : ℝ) : ℂ) + Complex.I * ((k * (θ - θ') : ℝ) : ℂ) := by
    push_cast; ring
  have h2 : Complex.I * (k * θ') = Complex.I * ((k * θ' : ℝ) : ℂ) := by
    push_cast; ring
  rw [h1, h2, Complex.exp_add, ← mul_sub_one, norm_mul, Complex.norm_exp_I_mul_ofReal, one_mul]
  -- `‖exp(I·x) − 1‖ ≤ ‖x‖` with `x = k·(θ − θ')`.
  refine Real.norm_exp_I_mul_ofReal_sub_one_le.trans (le_of_eq ?_)
  rw [Real.norm_eq_abs, abs_mul, Nat.abs_cast]

/-- **Corpus LT-15 Corollary 8.2 (gauge invariance)** — the fingerprint is invariant under a global
phase rotation: `c_k(Φ + c) = c_k(Φ)`. The shift cancels in every pairwise difference. -/
theorem plmFingerprint_phase_shift (k : ℕ) (Φ : Fin m → ℝ) (c : ℝ) :
    plmFingerprint k (fun α => Φ α + c) = plmFingerprint k Φ := by
  unfold plmFingerprint
  congr 1
  refine Finset.sum_congr rfl fun p _ => ?_
  congr 1
  push_cast
  ring

/-- **Corpus LT-15 Corollary 8.3 (fingerprint component)** — relabeling the clusters by any
permutation `σ` leaves the fingerprint unchanged: `c_k(Φ ∘ σ) = c_k(Φ)`. Reindex the off-diagonal
sum by `p ↦ (σ p.1, σ p.2)`, a bijection of the `α ≠ β` pairs. -/
theorem plmFingerprint_perm (k : ℕ) (Φ : Fin m → ℝ) (σ : Equiv.Perm (Fin m)) :
    plmFingerprint k (Φ ∘ σ) = plmFingerprint k Φ := by
  unfold plmFingerprint
  congr 1
  refine Finset.sum_equiv (σ.prodCongr σ) (fun p => ?_) (fun p _ => ?_)
  · simp [Finset.mem_offDiag]
  · simp [Equiv.prodCongr_apply, Function.comp]

/-- **Corpus LT-15 Theorem 3.3 (fingerprint Lipschitz bound)** — if every cluster phase moves by at
most `δ`, the fingerprint moves by at most `k·(2δ)`:
`‖c_k(Φ) − c_k(Φ')‖ ≤ k·2·sup_α|Φ_α − Φ'_α|`. Per pair, the phase-difference perturbation obeys
`|(Φ_α − Φ_β) − (Φ'_α − Φ'_β)| ≤ |Φ_α − Φ'_α| + |Φ_β − Φ'_β| ≤ 2δ` (the doc's `‖ΔΦ − ΔΦ'‖_∞`
form); the chord bound `expI_dist_le` and averaging over the `m(m−1)` pairs finish it. -/
theorem plmFingerprint_lipschitz (k : ℕ) (hm : 2 ≤ m) (Φ Φ' : Fin m → ℝ) (δ : ℝ)
    (hδ : ∀ α, |Φ α - Φ' α| ≤ δ) :
    ‖plmFingerprint k Φ - plmFingerprint k Φ'‖ ≤ k * (2 * δ) := by
  have hδ0 : 0 ≤ δ := (abs_nonneg _).trans (hδ ⟨0, by omega⟩)
  -- The normalizer is positive: `m ≥ 2 → m·(m−1) ≥ 2 > 0`.
  have hMpos : 0 < m * (m - 1) := by
    have h1 : 1 ≤ m - 1 := by omega
    calc 0 < 2 * 1 := by norm_num
      _ ≤ m * (m - 1) := Nat.mul_le_mul hm h1
  have hMR : (0 : ℝ) < ((m * (m - 1) : ℕ) : ℝ) := by exact_mod_cast hMpos
  -- (a) Pull the difference inside: `c_k(Φ) − c_k(Φ') = M⁻¹ · ∑ (exp − exp)`.
  have hdiff : plmFingerprint k Φ - plmFingerprint k Φ'
      = ((m * (m - 1) : ℕ) : ℂ)⁻¹ *
          ∑ p ∈ Finset.univ.offDiag,
            (Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))
              - Complex.exp (Complex.I * (k * (Φ' p.1 - Φ' p.2)))) := by
    unfold plmFingerprint
    rw [Finset.sum_sub_distrib, mul_sub]
  -- (c) Per-term bound: chord bound + the `2δ` pair-perturbation bound.
  have hterm : ∀ p ∈ (Finset.univ : Finset (Fin m)).offDiag,
      ‖Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))
        - Complex.exp (Complex.I * (k * (Φ' p.1 - Φ' p.2)))‖ ≤ k * (2 * δ) := by
    intro p _
    have hchord := expI_dist_le k (Φ p.1 - Φ p.2) (Φ' p.1 - Φ' p.2)
    push_cast at hchord
    refine hchord.trans ?_
    have h2δ : |(Φ p.1 - Φ p.2) - (Φ' p.1 - Φ' p.2)| ≤ 2 * δ := by
      have hr : (Φ p.1 - Φ p.2) - (Φ' p.1 - Φ' p.2)
          = (Φ p.1 - Φ' p.1) - (Φ p.2 - Φ' p.2) := by ring
      rw [hr]
      calc |(Φ p.1 - Φ' p.1) - (Φ p.2 - Φ' p.2)|
          ≤ |Φ p.1 - Φ' p.1| + |Φ p.2 - Φ' p.2| := abs_sub _ _
        _ ≤ δ + δ := add_le_add (hδ _) (hδ _)
        _ = 2 * δ := by ring
    exact mul_le_mul_of_nonneg_left h2δ (Nat.cast_nonneg k)
  -- (d) Sum the constant bound over the `m·m − m = m·(m−1)` off-diagonal pairs.
  have hcard : ((Finset.univ : Finset (Fin m)).offDiag).card = m * (m - 1) := by
    rw [Finset.offDiag_card, Finset.card_univ, Fintype.card_fin, Nat.mul_sub, mul_one]
  have hsum : ‖∑ p ∈ Finset.univ.offDiag,
      (Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))
        - Complex.exp (Complex.I * (k * (Φ' p.1 - Φ' p.2))))‖
      ≤ ((m * (m - 1) : ℕ) : ℝ) * (k * (2 * δ)) := by
    refine (norm_sum_le _ _).trans ?_
    calc ∑ p ∈ Finset.univ.offDiag,
        ‖Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))
          - Complex.exp (Complex.I * (k * (Φ' p.1 - Φ' p.2)))‖
        ≤ ∑ _p ∈ (Finset.univ : Finset (Fin m)).offDiag, (k : ℝ) * (2 * δ) :=
          Finset.sum_le_sum hterm
      _ = ((m * (m - 1) : ℕ) : ℝ) * (k * (2 * δ)) := by
          rw [Finset.sum_const, nsmul_eq_mul, hcard]
  -- (e) Cancel the normalizer.
  rw [hdiff, norm_mul, norm_inv]
  have hnorm : ‖((m * (m - 1) : ℕ) : ℂ)‖ = ((m * (m - 1) : ℕ) : ℝ) := by simp
  rw [hnorm]
  calc (((m * (m - 1) : ℕ) : ℝ))⁻¹ * ‖∑ p ∈ Finset.univ.offDiag,
        (Complex.exp (Complex.I * (k * (Φ p.1 - Φ p.2)))
          - Complex.exp (Complex.I * (k * (Φ' p.1 - Φ' p.2))))‖
      ≤ (((m * (m - 1) : ℕ) : ℝ))⁻¹ * (((m * (m - 1) : ℕ) : ℝ) * (k * (2 * δ))) :=
        mul_le_mul_of_nonneg_left hsum (inv_nonneg.mpr hMR.le)
    _ = k * (2 * δ) := inv_mul_cancel_left₀ hMR.ne' _

/-! ### Node records (LT-15 Mode Extraction, fingerprint kernel; Rung 0) -/

/-- Theorem 3.3's Lipschitz mechanism: the fingerprint is stable under phase perturbation. -/
def node_plmFingerprint_lipschitz : NodeMeta :=
  { decl := ``plmFingerprint_lipschitz, rung := 0, kind := .proven, root := .controller,
    title := "LT-15 Thm 3.3 kernel — PLM fingerprint is Lipschitz in cluster phases, |c_k(Φ)−c_k(Φ')| ≤ k·2·sup|ΦΔ|",
    paper := "corpus 15_mode_extraction_theorem.md Thm 3.3 (fingerprint Lipschitz; chord bound + 2δ pair perturbation). Thm 3.2 (frequency Lipschitz) NOT migrated: blocked on Weyl's eigenvalue perturbation inequality, absent from mathlib (no Weyl, no Courant–Fischer) — named formalization gap" }

/-- Corollary 8.2: gauge invariance of the fingerprint. -/
def node_plmFingerprint_phase_shift : NodeMeta :=
  { decl := ``plmFingerprint_phase_shift, rung := 0, kind := .proven, root := .controller,
    title := "LT-15 Cor 8.2: gauge invariance under global phase rotation — c_k(Φ+c) = c_k(Φ)",
    paper := "corpus 15_mode_extraction_theorem.md Cor 8.2 (Mu invariant under global phase shift; fingerprint component proven here)" }

/-- Corollary 8.3 (fingerprint component): cluster-relabeling invariance. -/
def node_plmFingerprint_perm : NodeMeta :=
  { decl := ``plmFingerprint_perm, rung := 0, kind := .proven, root := .controller,
    title := "LT-15 Cor 8.3: cluster-relabeling invariance — c_k(Φ∘σ) = c_k(Φ) for any permutation σ",
    paper := "corpus 15_mode_extraction_theorem.md Cor 8.3 (Mu equivariant under oscillator permutations; fingerprint component proven here)" }

end Foundation.Rung0
