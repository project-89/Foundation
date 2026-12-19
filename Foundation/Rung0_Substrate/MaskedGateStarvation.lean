import Foundation.Meta
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/- One selected memory span. The finite set indexes included writes.
   The weights are durations, common to signed lag and squared response.
   The cue has already been measured. No desired partner enters the gate. -/
namespace Foundation.Rung0.MaskedGateStarvation
open scoped RealInnerProductSpace
noncomputable section

variable {ι E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  {s t : Finset ι} {w : ι → ℝ} {x : ι → E}

def gateTime (s : Finset ι) (w : ι → ℝ) := ∑ j ∈ s, w j

def gatePower (s : Finset ι) (w : ι → ℝ) (x : ι → E) :=
  ‖∑ j ∈ s, w j • x j‖ ^ 2

def gateNoise (s : Finset ι) (w : ι → ℝ) (x : ι → E) :=
  ∑ j ∈ s, w j * ‖x j‖ ^ 2

def lagApply (u v c : E) := ⟪v,c⟫ • u - ⟪u,c⟫ • v

/-- W = u vᵀ − v uᵀ. Swapping u and v gives the transpose. -/
theorem lag_transpose (u v c d : E) :
    ⟪c, lagApply v u d⟫ = ⟪lagApply u v c,d⟫ := by
  simp only [lagApply, inner_sub_right, inner_sub_left, real_inner_smul_left,
    real_inner_smul_right, real_inner_comm c v, real_inner_comm c u]
  ring

/-- Evaluate H and M at the measured cue. The second form need not
    measure duration. The power is gatePower with x j = W j c. -/
theorem lag_quadratic (s : Finset ι) (w : ι → ℝ) (u v b : ι → E) (c : E) :
    ⟪c, ∑ j ∈ s, w j • lagApply (v j) (u j) (lagApply (u j) (v j) c)⟫ =
      gateNoise s w (fun j => lagApply (u j) (v j) c) ∧
    ⟪c, ∑ j ∈ s, w j • (⟪b j,c⟫ • b j)⟫ = ∑ j ∈ s, w j * ⟪b j,c⟫ ^ 2 := by
  constructor
  · simp only [gateNoise, inner_sum, real_inner_smul_right, lag_transpose,
      real_inner_self_eq_norm_sq]
  · rw [inner_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [real_inner_smul_right, real_inner_smul_right, real_inner_comm c (b j), sq]

theorem gate_ticks (s : Finset ι) (h : ℝ) :
    gateTime s (fun _ => h) = h * s.card := by
  simp [gateTime, mul_comm]

omit [InnerProductSpace ℝ E] in
theorem gate_energy_nonneg (x : ι → E) (hw : ∀ j ∈ s, 0 ≤ w j) :
    0 ≤ gateNoise s w x :=
  Finset.sum_nonneg fun j hj => mul_nonneg (hw j hj) (sq_nonneg _)

/-- Weighted Cauchy-Schwarz. Equal nonzero responses attain the bound. -/
theorem gate_weighted_bound (x : ι → E) (hw : ∀ j ∈ s, 0 ≤ w j) :
    gatePower s w x ≤ gateTime s w * gateNoise s w x := by
  refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le s (fun j => w j • x j)) 2).trans ?_
  refine Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s hw
    (fun j hj => mul_nonneg (hw j hj) (sq_nonneg ‖x j‖)) (fun j hj => ?_)
  rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (hw j hj)]
  exact le_of_eq (by ring)

/-- An upper bound on the included duration, even equality, prevents
    the strict legacy opening. No division by the energy is needed. -/
theorem gate_starvation (x : ι → E) {τ : ℝ} (hw : ∀ j ∈ s, 0 ≤ w j)
    (short : gateTime s w ≤ τ) : ¬ τ * gateNoise s w x < gatePower s w x :=
  not_lt.mpr ((gate_weighted_bound x hw).trans
    (mul_le_mul_of_nonneg_right short (gate_energy_nonneg x hw)))

/-- One response on every included slot, a stronger premise than
    collinearity. No assumptions about excluded slots are needed. -/
theorem gate_constant {z : E} (same : ∀ j ∈ s, x j = z) (w : ι → ℝ) :
    gatePower s w x = gateTime s w ^ 2 * ‖z‖ ^ 2 ∧
    gateNoise s w x = gateTime s w * ‖z‖ ^ 2 := by
  have a : (∑ j ∈ s, w j • x j) = gateTime s w • z := by
    rw [gateTime, Finset.sum_smul]
    exact Finset.sum_congr rfl fun j hj => by rw [same j hj]
  constructor
  · rw [gatePower, a, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
  · rw [gateNoise, gateTime, Finset.sum_mul]
    exact Finset.sum_congr rfl fun j hj => by rw [same j hj]

/-- Masking equal responses gives quadratic power loss, linear energy
    loss and a linear decline of the unnormalized ratio. -/
theorem gate_uniform_decay {z : E} {p : ℝ} (keep : t ⊆ s) (same : ∀ j ∈ s, x j = z)
    (hw : ∀ j ∈ s, 0 ≤ w j) (hp : 0 < p) (hp1 : p ≤ 1)
    (fraction : gateTime t w = p * gateTime s w) :
    gatePower t w x = p ^ 2 * gatePower s w x ∧
    gateNoise t w x = p * gateNoise s w x ∧ gateNoise t w x ≤ gateNoise s w x ∧
    gatePower t w x / gateNoise t w x = p * (gatePower s w x / gateNoise s w x) := by
  obtain ⟨ps,ns⟩ := gate_constant same w
  obtain ⟨pt,nt⟩ := gate_constant (s := t) (x := x) (z := z)
    (fun j hj => same j (keep hj)) w
  have power : gatePower t w x = p ^ 2 * gatePower s w x := by rw [pt, fraction, ps]; ring
  have noise : gateNoise t w x = p * gateNoise s w x := by rw [nt, fraction, ns]; ring
  refine ⟨power, noise, noise.le.trans (mul_le_of_le_one_left (gate_energy_nonneg x hw) hp1), ?_⟩
  rw [power, noise, sq, mul_assoc, mul_div_mul_left _ _ hp.ne', mul_div_assoc]

/-- A common scale on every velocity and a common duty fraction on the
    two moments act independently. Lean division sets a null ratio to 0. -/
def gateRho (T P N : ℝ) := P / (T * N)

def gateAccept (c₀ mMin T P N m : ℝ) : Prop :=
  mMin ≤ m ∧ 0 < T ∧ 0 < N ∧ c₀ * T * N < P

theorem gate_rho_bounds (x : ι → E) (hw : ∀ j ∈ s, 0 ≤ w j) :
    gateRho (gateTime s w) (gatePower s w x) (gateNoise s w x) ∈ Set.Icc (0 : ℝ) 1 := by
  have hn := gate_energy_nonneg x hw
  have ht : 0 ≤ gateTime s w := Finset.sum_nonneg hw
  have den := mul_nonneg ht hn
  refine ⟨div_nonneg (sq_nonneg _) den, ?_⟩
  rcases den.eq_or_lt with h|h
  · simp [gateRho, ← h]
  · exact (div_le_iff₀ h).mpr (by rw [one_mul]; exact gate_weighted_bound x hw)

variable {c₀ mMin T P N m p a : ℝ}

theorem gate_cut_iff (ht : 0 < T) (hn : 0 < N) :
    gateAccept c₀ mMin T P N m ↔ mMin ≤ m ∧ c₀ < gateRho T P N := by
  simp only [gateAccept, ht, hn, true_and, gateRho, lt_div_iff₀ (mul_pos ht hn), mul_assoc]

theorem gate_scale_duty (hp : 0 < p) (ha : a ≠ 0) (T P N : ℝ) :
    gateRho (p*T) ((p*a)^2*P) (p*a^2*N) = gateRho T P N := by
  unfold gateRho
  rw [show (p*T)*(p*a^2*N) = (p*a)^2*(T*N) by ring,
    mul_div_mul_left _ _ (pow_ne_zero 2 (mul_ne_zero hp.ne' ha))]

/-- Absolute support is an independent veto. The two masses may differ
    but must be on the same side of the floor, for the same chosen span. -/
theorem gate_supported_invariance {m' : ℝ} (hp : 0 < p) (ha : a ≠ 0)
    (floor : mMin ≤ m' ↔ mMin ≤ m) :
    gateAccept c₀ mMin (p*T) ((p*a)^2*P) (p*a^2*N) m' ↔ gateAccept c₀ mMin T P N m := by
  have ht := mul_pos hp (sq_pos_of_ne_zero ha)
  have hc := sq_pos_of_ne_zero (mul_ne_zero hp.ne' ha)
  rw [gateAccept, gateAccept, floor, mul_pos_iff_of_pos_left hp, mul_pos_iff_of_pos_left ht,
    show c₀ * (p*T) * (p*a^2*N) = (p*a)^2*(c₀*T*N) by ring, mul_lt_mul_iff_right₀ hc]

theorem gate_aligned_invariance {z : E} {m' : ℝ} (keep : t ⊆ s)
    (same : ∀ j ∈ s, x j = z) (hw : ∀ j ∈ s, 0 ≤ w j)
    (hp : 0 < p) (hp1 : p ≤ 1) (fraction : gateTime t w = p * gateTime s w)
    (floor : mMin ≤ m' ↔ mMin ≤ m) :
    gateAccept c₀ mMin (gateTime t w) (gatePower t w x) (gateNoise t w x) m' ↔
    gateAccept c₀ mMin (gateTime s w) (gatePower s w x) (gateNoise s w x) m := by
  obtain ⟨power,noise,_⟩ := gate_uniform_decay keep same hw hp hp1 fraction
  rw [power, noise, fraction]
  simpa only [mul_one, one_pow] using
    (gate_supported_invariance (T := gateTime s w) (P := gatePower s w x)
      (N := gateNoise s w x) hp one_ne_zero floor (c₀ := c₀))

theorem gate_zero_rejected (hc : 0 ≤ c₀) (T N m mMin : ℝ) :
    ¬gateAccept c₀ mMin T 0 N m := by
  rintro ⟨_,ht,hn,h⟩
  exact (not_lt.mpr (mul_nonneg (mul_nonneg hc ht.le) hn.le)) h

theorem gate_cancellation (hc : 0 ≤ c₀) (zero : (∑ j ∈ s, w j • x j) = 0) (m mMin : ℝ) :
    ¬gateAccept c₀ mMin (gateTime s w) (gatePower s w x) (gateNoise s w x) m := by
  rw [gatePower, zero, norm_zero, zero_pow (by decide : 2 ≠ 0)]
  exact gate_zero_rejected hc _ _ _ _

/-- Halve an aligned two-tick record. Coherence stays at one but a
    floor of one switches support off. Cue mass cannot replace time. -/
theorem gate_mass_obstruction :
    gateRho 2 4 2 = 1 ∧ gateRho 1 1 1 = 1 ∧
    gateAccept (1/2) 1 2 4 2 (3/2) ∧ ¬gateAccept (1/2) 1 1 1 1 (3/4) ∧
    1 < gateRho (3/2) 4 2 := by
  norm_num [gateAccept, gateRho]

/-- A duration-weighted mean of equal nonzero increments actually
    reaches the top of the coherence scale, even for very short spans. -/
theorem gate_aligned_open {z : E} (same : ∀ j ∈ s, x j = z) (hz : z ≠ 0)
    (time : 0 < gateTime s w) (support : mMin ≤ m) (cut : c₀ < 1) :
    gateRho (gateTime s w) (gatePower s w x) (gateNoise s w x) = 1 ∧
    gateAccept c₀ mMin (gateTime s w) (gatePower s w x) (gateNoise s w x) m := by
  have hz' := sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hz)
  obtain ⟨power, noise⟩ := gate_constant same w
  have hn : 0 < gateNoise s w x := noise.symm ▸ mul_pos time hz'
  have exactScore : gateRho (gateTime s w) (gatePower s w x) (gateNoise s w x) = 1 := by
    rw [gateRho, power, noise, ← mul_assoc, ← sq, div_self (by positivity)]
  rw [gate_cut_iff time hn, exactScore]
  exact ⟨rfl,support,cut⟩

/-- For the same selected span, matching the full-duration legacy
    threshold relaxes it to the duty fraction times the old value. -/
theorem gate_duration_reference {L τ : ℝ} (hl : 0 < L) :
    gateAccept (τ/L) mMin (p*L) P N m ↔
      mMin ≤ m ∧ 0 < p ∧ 0 < N ∧ p*τ*N < P := by
  rw [gateAccept, mul_pos_iff_of_pos_right hl,
    show τ / L * (p * L) = p * τ by field_simp]

/-- A single cutoff cannot accept a weaker supported positive while
    excluding a stronger supported null, regardless of its origin. -/
theorem gate_order_obstruction {T' P' N' m' : ℝ}
    (offer : gateAccept c₀ mMin T P N m) (time : 0 < T') (noise : 0 < N')
    (support : mMin ≤ m') (ordered : gateRho T P N ≤ gateRho T' P' N') :
    gateAccept c₀ mMin T' P' N' m' := by
  have hit := ((gate_cut_iff offer.2.1 offer.2.2.1).mp offer).2
  exact (gate_cut_iff time noise).mpr ⟨support, hit.trans_le ordered⟩

/-- Optional expansion on the *same* trace. The fallback witness cannot
    override support. To prevent a new null opening one must eliminate
    the witness on the newly admitted band, not on all histories. -/
def gateExtension (τ c₀ mMin T P N m : ℝ) (witness : Prop) : Prop :=
  (mMin ≤ m ∧ τ * max 0 N < P) ∨ (gateAccept c₀ mMin T P N m ∧ witness)

theorem gate_extension_safe {τ : ℝ} {witness : Prop}
    (exclude : τ * max 0 N ≥ P → gateAccept c₀ mMin T P N m → ¬witness) :
    gateExtension τ c₀ mMin T P N m witness ↔ mMin ≤ m ∧ τ * max 0 N < P := by
  refine ⟨?_, Or.inl⟩
  rintro (ok | ⟨new,hit⟩)
  · exact ok
  · exact ⟨new.1, lt_of_not_ge fun h => exclude h new hit⟩

end

open Foundation.Meta

def node_lag_transpose : NodeMeta :=
  { decl := ``lag_transpose, rung := 0, kind := .proven, root := .mathematics,
    title := "Exchanging lag inputs gives the transpose",
    paper := "MaskedGateStarvation.lean" }

def node_lag_quadratic : NodeMeta :=
  { decl := ``lag_quadratic, rung := 0, kind := .proven, root := .mathematics,
    title := "The lag Gram response recovers weighted squared response",
    paper := "MaskedGateStarvation.lean" }

def node_gate_ticks : NodeMeta :=
  { decl := ``gate_ticks, rung := 0, kind := .proven, root := .mathematics,
    title := "Constant tick weights integrate to duration",
    paper := "MaskedGateStarvation.lean" }

def node_gate_energy_nonneg : NodeMeta :=
  { decl := ``gate_energy_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "Nonnegative durations give nonnegative noise energy",
    paper := "MaskedGateStarvation.lean" }

def node_gate_weighted_bound : NodeMeta :=
  { decl := ``gate_weighted_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Squared integrated response is bounded by duration times energy",
    paper := "MaskedGateStarvation.lean" }

def node_gate_starvation : NodeMeta :=
  { decl := ``gate_starvation, rung := 0, kind := .proven, root := .mathematics,
    title := "Insufficient duration rules out a strict unnormalized power test",
    paper := "MaskedGateStarvation.lean" }

def node_gate_constant : NodeMeta :=
  { decl := ``gate_constant, rung := 0, kind := .proven, root := .mathematics,
    title := "Common increments determine both response moments",
    paper := "MaskedGateStarvation.lean" }

def node_gate_uniform_decay : NodeMeta :=
  { decl := ``gate_uniform_decay, rung := 0, kind := .proven, root := .mathematics,
    title := "Uniform duty reduction attenuates the unnormalized ratio",
    paper := "MaskedGateStarvation.lean" }

def node_gate_rho_bounds : NodeMeta :=
  { decl := ``gate_rho_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "The normalized response lies in the unit interval",
    paper := "MaskedGateStarvation.lean" }

def node_gate_cut_iff : NodeMeta :=
  { decl := ``gate_cut_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "At positive duration and energy the cutoff is a normalized ratio test",
    paper := "MaskedGateStarvation.lean" }

def node_gate_scale_duty : NodeMeta :=
  { decl := ``gate_scale_duty, rung := 0, kind := .proven, root := .mathematics,
    title := "Common scale and positive duty changes preserve the normalized ratio",
    paper := "MaskedGateStarvation.lean" }

def node_gate_supported_invariance : NodeMeta :=
  { decl := ``gate_supported_invariance, rung := 0, kind := .proven, root := .mathematics,
    title := "Supported rescaling leaves the gate decision unchanged",
    paper := "MaskedGateStarvation.lean" }

def node_gate_aligned_invariance : NodeMeta :=
  { decl := ``gate_aligned_invariance, rung := 0, kind := .proven, root := .mathematics,
    title := "Aligned support restriction preserves the decision above the mass floor",
    paper := "MaskedGateStarvation.lean" }

def node_gate_zero_rejected : NodeMeta :=
  { decl := ``gate_zero_rejected, rung := 0, kind := .proven, root := .mathematics,
    title := "Zero response power cannot pass a nonnegative threshold",
    paper := "MaskedGateStarvation.lean" }

def node_gate_cancellation : NodeMeta :=
  { decl := ``gate_cancellation, rung := 0, kind := .proven, root := .mathematics,
    title := "Complete signed cancellation shuts the gate",
    paper := "MaskedGateStarvation.lean" }

def node_gate_mass_obstruction : NodeMeta :=
  { decl := ``gate_mass_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "A mass floor can break invariance under shorter exposure",
    paper := "MaskedGateStarvation.lean" }

def node_gate_aligned_open : NodeMeta :=
  { decl := ``gate_aligned_open, rung := 0, kind := .proven, root := .mathematics,
    title := "A supported constant signal attains unit coherence",
    paper := "MaskedGateStarvation.lean" }

def node_gate_duration_reference : NodeMeta :=
  { decl := ``gate_duration_reference, rung := 0, kind := .proven, root := .mathematics,
    title := "A duration reference rescales the raw power threshold",
    paper := "MaskedGateStarvation.lean" }

def node_gate_order_obstruction : NodeMeta :=
  { decl := ``gate_order_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "A dominating supported null defeats a single threshold",
    paper := "MaskedGateStarvation.lean" }

def node_gate_extension_safe : NodeMeta :=
  { decl := ``gate_extension_safe, rung := 0, kind := .proven, root := .mathematics,
    title := "An auxiliary witness adds no acceptance when excluded on the added band",
    paper := "MaskedGateStarvation.lean" }

end Foundation.Rung0.MaskedGateStarvation
