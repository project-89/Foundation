/-
Rung 0 (substrate) — LT-18 (Entropy Bridge Theorem), classical-thermodynamics CORE on a FINITE
ensemble. This is the honest, kernel-provable kernel of corpus
`papers/current/lattice_theory/canon/v4_2026-02-14/18_entropy_bridge_theorem.md`, Theorem 4.1:
  `dS_G/dβ = −β·Var_β[H/K] ≤ 0`  (Gibbs entropy decreases with inverse temperature).

THE PHYSICS. On a finite oscillator ensemble indexed by `ι`, with observable `u : ι → ℝ` (read
`u = −H/K`, the per-state "coherence"; corpus §4.1 sets `u(φ) = ∑ cos(φⱼ−φᵢ) = −H/K`) and inverse
temperature `β`, the Gibbs measure is `ρ_β(i) ∝ exp(β·u i)`. Define
  `Z(β)   = ∑ᵢ exp(β·u i)`                         (partition function),
  `⟨u⟩_β = (∑ᵢ u i·exp(β·u i)) / Z`               (Gibbs mean of the observable = `gibbsMean`),
  `⟨u²⟩_β = (∑ᵢ (u i)²·exp(β·u i)) / Z`            (`gibbsMean2`),
  `Var_β  = ⟨u²⟩ − ⟨u⟩²`                            (`gibbsVar`),
  `S_G(β) = ln Z(β) − β·⟨u⟩_β`                      (Gibbs entropy = `gibbsEntropy`).

WHAT IS PROVEN HERE (all `.proven`, kernel-certified, no sorry):
  • `gibbsZ_pos`              — `Z > 0` (positive ensemble).
  • `gibbsMean_hasDerivAt`    — THE FLUCTUATION IDENTITY `d⟨u⟩/dβ = Var_β` (exponential-family
                                first→second-moment law; corpus §4.1, `d⟨u⟩/dβ = ⟨u²⟩ − ⟨u⟩²`).
  • `gibbsVar_nonneg`         — `Var_β ≥ 0` via discrete Cauchy–Schwarz `⟨u⟩² ≤ ⟨u²⟩·Z/Z`.
  • `gibbsMean_monotone`      — order/coherence `⟨u⟩_β` RISES with `β` (temperature falls): the
                                content of corpus Theorem 4.2 (`dC/dβ = Var/|E| > 0`).
  • `gibbsEntropy_hasDerivAt` — Theorem 4.1's identity `dS_G/dβ = −β·Var_β`.
  • `gibbsEntropy_antitoneOn` — Theorem 4.1's conclusion: for `β ≥ 0`, `S_G` is ANTITONE (entropy
                                falls as inverse temperature rises), since `−β·Var ≤ 0`.

CARRIED PHYSICS (NOT migrated — these live in the corpus, not in this kernel file):
  • the CONTINUUM `T^N` (and `(S^{d-1})^N`) measure version — corpus §3, §12: same exponential-family
    identities on a compact-manifold Gibbs measure rather than a finite sum;
  • the SECTION-6 heat-capacity / susceptibility bounds `C_V = β²·Var`, `f'(C) = −β|E|`;
  • the SECTION-7 KL / log-Sobolev NON-EQUILIBRIUM extension (relative entropy, Csiszár–Kullback,
    exponential convergence to the Gibbs measure).
These are the honest scope boundary: the finite-ensemble identities below ARE the rigorous core; the
continuum and non-equilibrium upgrades are physics carried in the corpus, deliberately not formalized.

HONEST STATUS: `proven` (the finite-ensemble Gibbs fluctuation + entropy-monotonicity identities).
Cite corpus `18_entropy_bridge_theorem.md` Theorem 4.1 (and 4.2 for the coherence-monotone reading).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {ι : Type*} [Fintype ι] [Nonempty ι] (u : ι → ℝ)

/-- Partition function `Z(β) = ∑ᵢ exp(β·u i)` of the finite Gibbs ensemble (corpus §3.1). -/
noncomputable def gibbsZ (β : ℝ) : ℝ := ∑ i, Real.exp (β * u i)

/-- Gibbs mean `⟨u⟩_β = (∑ᵢ u i·exp(β·u i)) / Z(β)` of the observable `u = −H/K` (corpus §3.3). -/
noncomputable def gibbsMean (β : ℝ) : ℝ := (∑ i, u i * Real.exp (β * u i)) / gibbsZ u β

/-- Gibbs second moment `⟨u²⟩_β = (∑ᵢ (u i)²·exp(β·u i)) / Z(β)`. -/
noncomputable def gibbsMean2 (β : ℝ) : ℝ := (∑ i, (u i)^2 * Real.exp (β * u i)) / gibbsZ u β

/-- Gibbs variance `Var_β[u] = ⟨u²⟩_β − ⟨u⟩_β²` (the fluctuation; corpus §4.1). -/
noncomputable def gibbsVar (β : ℝ) : ℝ := gibbsMean2 u β - (gibbsMean u β)^2

/-- Gibbs entropy `S_G(β) = ln Z(β) − β·⟨u⟩_β` (corpus Definition 3.2, second form). -/
noncomputable def gibbsEntropy (β : ℝ) : ℝ := Real.log (gibbsZ u β) - β * gibbsMean u β

/-- **The partition function is positive**, `Z(β) > 0`: a sum over a nonempty finite ensemble of
strictly positive Boltzmann weights `exp(β·u i) > 0`. -/
theorem gibbsZ_pos (β : ℝ) : 0 < gibbsZ u β := by
  unfold gibbsZ
  exact Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty

/-- **The Gibbs fluctuation identity** — `d⟨u⟩/dβ = Var_β[u]`. The exponential-family law that the
derivative of the first moment equals the second cumulant (variance). This is the engine of the whole
entropy bridge (corpus §4.1: `d⟨u⟩/dβ = ⟨u²⟩ − ⟨u⟩²`). -/
theorem gibbsMean_hasDerivAt (β : ℝ) :
    HasDerivAt (gibbsMean u) (gibbsVar u β) β := by
  -- Each Boltzmann weight differentiates to `exp(β·u i)·u i`.
  have hexp : ∀ i, HasDerivAt (fun b => Real.exp (b * u i)) (Real.exp (β * u i) * u i) β :=
    fun i => by simpa using ((hasDerivAt_id β).mul_const (u i)).exp
  -- `Z` has derivative `∑ u i·exp(β·u i)` (= the numerator of `⟨u⟩`); call it `den'`.
  have hden : HasDerivAt (gibbsZ u) (∑ i, u i * Real.exp (β * u i)) β := by
    show HasDerivAt (fun b => ∑ i, Real.exp (b * u i)) _ β
    exact HasDerivAt.fun_sum (fun i _ => by simpa [mul_comm] using hexp i)
  -- The numerator `∑ u i·exp(β·u i)` has derivative `∑ (u i)²·exp(β·u i)`.
  have hnum : HasDerivAt (fun b => ∑ i, u i * Real.exp (b * u i))
      (∑ i, (u i)^2 * Real.exp (β * u i)) β :=
    HasDerivAt.fun_sum (fun i _ => by
      have := (hexp i).const_mul (u i)
      simpa [mul_comm, mul_left_comm, pow_two, mul_assoc] using this)
  -- Quotient rule: `⟨u⟩ = num/Z`.
  have hdiv := hnum.div hden (gibbsZ_pos u β).ne'
  convert hdiv using 1
  -- Identify `Var_β = (num'·Z − num²)/Z²` (note the quotient-rule `den' = num` literally).
  unfold gibbsVar gibbsMean2 gibbsMean gibbsZ
  field_simp
  have hcomm : ∀ x : ι, Real.exp (u x * β) = Real.exp (β * u x) := fun x => by rw [mul_comm]
  simp only [hcomm]
  ring

/-- **The Gibbs variance is nonnegative**, `Var_β[u] ≥ 0` — discrete Cauchy–Schwarz. With weights
`wᵢ = exp(β·u i) > 0`, `(∑ uᵢwᵢ)² ≤ (∑ uᵢ²wᵢ)(∑ wᵢ)`, i.e. `num² ≤ ⟨u²⟩-numerator · Z`, so
`Var = (num'·Z − num²)/Z² ≥ 0`. -/
theorem gibbsVar_nonneg (β : ℝ) : 0 ≤ gibbsVar u β := by
  set Z := gibbsZ u β with hZ
  have hZpos : 0 < Z := gibbsZ_pos u β
  -- Cauchy–Schwarz on `fun i => u i·√wᵢ` and `fun i => √wᵢ`, with `wᵢ = exp(β·u i)`.
  have hCS := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun i => u i * Real.sqrt (Real.exp (β * u i)))
    (fun i => Real.sqrt (Real.exp (β * u i)))
  -- Simplify each factor using `√w·√w = w` and `(√w)² = w`.
  have hkey : (∑ i, u i * Real.exp (β * u i))^2
      ≤ (∑ i, (u i)^2 * Real.exp (β * u i)) * Z := by
    have e1 : ∀ i : ι, (u i * Real.sqrt (Real.exp (β * u i))) * Real.sqrt (Real.exp (β * u i))
        = u i * Real.exp (β * u i) := by
      intro i
      rw [mul_assoc, Real.mul_self_sqrt (Real.exp_pos _).le]
    have e2 : ∀ i : ι, (u i * Real.sqrt (Real.exp (β * u i)))^2 = (u i)^2 * Real.exp (β * u i) := by
      intro i
      rw [mul_pow, Real.sq_sqrt (Real.exp_pos _).le]
    have e3 : ∀ i : ι, (Real.sqrt (Real.exp (β * u i)))^2 = Real.exp (β * u i) := by
      intro i
      rw [Real.sq_sqrt (Real.exp_pos _).le]
    simp only [e1, e2, e3] at hCS
    rw [hZ]
    unfold gibbsZ
    exact hCS
  -- `Var = (num'·Z − num²)/Z²`, a nonneg / positive quotient.
  have hvar_eq : gibbsVar u β =
      ((∑ i, (u i)^2 * Real.exp (β * u i)) * Z - (∑ i, u i * Real.exp (β * u i))^2) / Z^2 := by
    unfold gibbsVar gibbsMean2 gibbsMean
    rw [hZ]
    unfold gibbsZ
    field_simp
    have hcomm : ∀ x : ι, Real.exp (u x * β) = Real.exp (β * u x) := fun x => by rw [mul_comm]
    simp only [hcomm]
    ring
  rw [hvar_eq]
  apply div_nonneg
  · linarith [hkey]
  · positivity

/-- **Order/coherence is monotone in `β`** — `⟨u⟩_β` rises as inverse temperature rises (temperature
falls). This is the content of corpus Theorem 4.2 (`dC/dβ = Var/|E| > 0`): with `u = −H/K`, the
expected coherence is increasing in `β`. Proof: `d⟨u⟩/dβ = Var ≥ 0`. -/
theorem gibbsMean_monotone : Monotone (gibbsMean u) := by
  apply monotone_of_deriv_nonneg (fun β => (gibbsMean_hasDerivAt u β).differentiableAt)
  intro β
  rw [(gibbsMean_hasDerivAt u β).deriv]
  exact gibbsVar_nonneg u β

/-- **Theorem 4.1's identity** — `dS_G/dβ = −β·Var_β[u]`. Differentiating `S_G = ln Z − β·⟨u⟩`:
`d(ln Z)/dβ = ⟨u⟩` cancels against the `−⟨u⟩` from the product rule on `β·⟨u⟩`, leaving `−β·Var`. -/
theorem gibbsEntropy_hasDerivAt (β : ℝ) :
    HasDerivAt (gibbsEntropy u) (-β * gibbsVar u β) β := by
  -- `d(ln Z)/dβ = (∑ u·exp)/Z = ⟨u⟩`.
  have hden : HasDerivAt (gibbsZ u) (∑ i, u i * Real.exp (β * u i)) β := by
    show HasDerivAt (fun b => ∑ i, Real.exp (b * u i)) _ β
    exact HasDerivAt.fun_sum (fun i _ => by
      simpa [mul_comm] using (((hasDerivAt_id β).mul_const (u i)).exp))
  have hlog : HasDerivAt (fun b => Real.log (gibbsZ u b)) (gibbsMean u β) β := by
    have := hden.log (gibbsZ_pos u β).ne'
    simpa [gibbsMean] using this
  -- product rule on `β·⟨u⟩`: derivative `1·⟨u⟩ + β·Var = ⟨u⟩ + β·Var`.
  have hβm : HasDerivAt (fun b => b * gibbsMean u b)
      (gibbsMean u β + β * gibbsVar u β) β := by
    have := (hasDerivAt_id β).fun_mul (gibbsMean_hasDerivAt u β)
    simpa [mul_comm] using this
  have hsub := hlog.sub hβm
  convert hsub using 1
  ring

/-- **LT-18 Theorem 4.1 (finite-ensemble form): entropy is antitone in `β` for `β ≥ 0`.** On
`Set.Ici 0` the Gibbs entropy `S_G` is ANTITONE: as the inverse temperature `β` rises (temperature
falls), the entropy falls. Proof: the derivative `dS_G/dβ = −β·Var_β` is `≤ 0` whenever `β ≥ 0`
(both `β` and `Var_β` nonnegative). -/
theorem gibbsEntropy_antitoneOn : AntitoneOn (gibbsEntropy u) (Set.Ici 0) := by
  apply antitoneOn_of_deriv_nonpos (convex_Ici 0)
  · -- continuous on `Ici 0` (in fact everywhere): it is differentiable everywhere.
    exact fun β _ => ((gibbsEntropy_hasDerivAt u β).continuousAt).continuousWithinAt
  · exact fun β _ => (gibbsEntropy_hasDerivAt u β).differentiableAt.differentiableWithinAt
  · intro β hβ
    rw [interior_Ici] at hβ
    rw [(gibbsEntropy_hasDerivAt u β).deriv]
    have : (0:ℝ) ≤ β := le_of_lt hβ
    have hv : 0 ≤ gibbsVar u β := gibbsVar_nonneg u β
    nlinarith [this, hv]

/-! ### Node records (LT-18 Entropy Bridge, classical core; Rung 0) -/

/-- The Gibbs fluctuation identity `d⟨u⟩/dβ = Var` — the exponential-family engine of LT-18. -/
def node_gibbsMean_hasDerivAt : NodeMeta :=
  { decl := ``gibbsMean_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-18 fluctuation identity (finite ensemble): d⟨u⟩_β/dβ = Var_β[u] (exponential-family first→second moment law); engine of the entropy bridge",
    paper := "corpus 18_entropy_bridge_theorem.md §4.1 (d⟨u⟩/dβ = ⟨u²⟩−⟨u⟩²)" }

/-- Nonnegativity of the Gibbs variance via discrete Cauchy–Schwarz. -/
def node_gibbsVar_nonneg : NodeMeta :=
  { decl := ``gibbsVar_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-18 (finite ensemble): Gibbs variance Var_β[u] ≥ 0 via discrete Cauchy–Schwarz ⟨u⟩² ≤ ⟨u²⟩·Z/Z",
    paper := "corpus 18_entropy_bridge_theorem.md §4.1 (Var ≥ 0, nonneg fluctuation)" }

/-- Coherence/order monotone in β — the content of corpus Theorem 4.2. -/
def node_gibbsMean_monotone : NodeMeta :=
  { decl := ``gibbsMean_monotone, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-18 Thm 4.2 (finite ensemble): expected coherence ⟨u⟩_β is MONOTONE increasing in β (order rises as temperature falls); from d⟨u⟩/dβ = Var ≥ 0",
    paper := "corpus 18_entropy_bridge_theorem.md Thm 4.2 (dC/dβ = Var/|E| > 0)" }

/-- Theorem 4.1's entropy-derivative identity `dS_G/dβ = −β·Var`. -/
def node_gibbsEntropy_hasDerivAt : NodeMeta :=
  { decl := ``gibbsEntropy_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-18 Thm 4.1 identity (finite ensemble): dS_G/dβ = −β·Var_β[u] (S_G = ln Z − β⟨u⟩, ln-Z derivative cancels the product-rule mean term)",
    paper := "corpus 18_entropy_bridge_theorem.md Thm 4.1 (dS_G/dβ = −β·Var[H/K])" }

/-- Theorem 4.1's conclusion: entropy antitone in β for β ≥ 0. -/
def node_gibbsEntropy_antitoneOn : NodeMeta :=
  { decl := ``gibbsEntropy_antitoneOn, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-18 Thm 4.1 (finite ensemble): Gibbs entropy S_G is ANTITONE on β ≥ 0 (dS_G/dβ = −β·Var ≤ 0; entropy falls as inverse temperature rises)",
    paper := "corpus 18_entropy_bridge_theorem.md Thm 4.1 (dS_G/dβ = −β·Var ≤ 0); continuum T^N + §6 heat-capacity + §7 KL extension are carried physics, not migrated" }

end Foundation.Rung0
