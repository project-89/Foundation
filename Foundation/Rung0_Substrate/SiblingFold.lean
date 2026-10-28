/-
Rung 0 (a substrate design, stated over its own representation) — SIBLINGS AND FOLDS: MEMORIES THAT SHARE ONE KEY ARE
TOLD APART ONLY BY THEIR CONTEXT GAINS, SO EVERY SIBLING WHOSE GAIN REACHES bar / D LIGHTS BESIDE THE WINNER. FOLDING
THE SIBLINGS THAT AGREE INTO ONE MEMORY PER ANSWER GROUP LEAVES EXACTLY ONE LIT MEMORY IN EVERY CONTEXT WHEN
(2m - 1) μ < 1, BUT ONLY UNDER A GAIN THAT READS THE ROW AGAINST A BAR: THE DISTANCE GAIN TURNS A FOLDED MEMORY DOWN.

DESIGN 11.116-11.117. In the K-context world each target cue gathers about one memory per context, all keyed to the
same cue. Their key drive is one number D (about 31.5 x 0.71 at width 64); the context gain g (0.6 to 1.4) multiplies
it. DrivenLighting.lit_iff_drive (integrated) says a unit under inhibition I lights iff its drive beats r_th I; a lit
winner of power 6 inhibits at about 43. This module takes that bridge as a hypothesis (`hbridge`) so it compiles on its
own; on integration it is instantiated with lit_iff_drive.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `sibling_lights_iff`: a sibling at gain g lights iff g > bar / D. Gains alone decide which same-key memories light.
* `organism_ceiling`: with the organism's numbers bar / D lies between 1.01 and 1.02. A sibling at gain 1 (a blended or
  new row) sits within 1.1% of lighting, every sibling at gain 1.02 or more lights beside the winner, and strangers at
  the floor 0.6 are held out. With about one sibling per context, co-lighting grows with the number of contexts.
* `fold_owner`: contexts with unit readings and pairwise overlaps at most μ ≥ 0, split into disjoint groups of at most
  m (one memory per group, its row the sum of its group's readings, as ContextCapacity.groupRow). In a context of
  group j, j's row reads at least 1 - (m - 1) μ, every other group's row at most m μ, and (2m - 1) μ < 1 puts a bar
  between them.
* `fold_lights_one`, `folded_bank_lights_one`: with a gain that is at least hi above a bar θ and at most lo below it,
  hi D > bar >= lo D: in every context the group's owner lights and every other sibling is held out.
* `fold_read_orthonormal`, `distance_penalizes_fold`: with orthonormal readings the group row has squared length m and
  reads 1 in each member, so its unit-length version reads 1 / √m; for m >= 3, 1 - 1/√m > 2/5, the distance gain's
  dead zone (FG: gain_dead 0.4). The distance gain therefore turns a folded memory of 3 or more contexts DOWN in its
  own contexts; a fold needs a gain that reads the row against a bar.

SCOPE: steady states (the bridge's scope: no noise, no transient race); readings of the bank as fixed unit vectors;
groups given (how a memory comes to own its group is the experiment's question, d345). The numbers are the 11.63
derivation's (drive per match, inhibition at power 6), to be checked against the d345a trace.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SiblingFold

open Foundation.Meta

/-! ## Siblings: gains alone decide -/

/-- **A SIBLING LIGHTS IFF ITS GAIN BEATS bar / D.** Given the bridge (lit iff the drive beats `bar`), a memory whose
drive is `g D` (a shared key drive `D > 0` times its context gain `g`) lights iff `g > bar / D`. -/
theorem sibling_lights_iff {bar D g : ℝ} (lit : ℝ → Prop) (hbridge : ∀ h, lit h ↔ bar < h) (hD : 0 < D) :
    lit (g * D) ↔ bar / D < g := by
  rw [hbridge, div_lt_iff₀ hD]

/-- **THE ORGANISM'S SIBLING CEILING.** `bar = r_th I = 0.5257 x 43`, `D = 31.5 x 0.71`: `bar / D` lies between 1.01 and
1.02; the gain floor 0.6 holds a sibling out and the ceiling 1.4 lights it. -/
theorem organism_ceiling :
    (1.01 : ℝ) < 0.5257 * 43 / (31.5 * 0.71) ∧ 0.5257 * 43 / (31.5 * 0.71) < (1.02 : ℝ) ∧
    (3 / 5 : ℝ) * (31.5 * 0.71) < 0.5257 * 43 ∧ 0.5257 * 43 < (7 / 5 : ℝ) * (31.5 * 0.71) := by
  norm_num

/-! ## Folds: one memory per answer group -/

variable {K D : ℕ}

/-- Overlap of two context readings (as ContextCapacity.ov). -/
def ov (x y : Fin D → ℝ) : ℝ := ∑ a, x a * y a

/-- The sum of a group's readings (as ContextCapacity.groupRow). -/
def groupRow (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) : Fin D → ℝ := fun a => ∑ j ∈ G, x j a

theorem ov_groupRow (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (y : Fin D → ℝ) :
    ov (groupRow x G) y = ∑ j ∈ G, ov (x j) y := by
  unfold ov groupRow
  simp_rw [Finset.sum_mul]
  exact Finset.sum_comm

theorem ov_right_groupRow (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (y : Fin D → ℝ) :
    ov y (groupRow x G) = ∑ j ∈ G, ov y (x j) := by
  unfold ov groupRow
  simp_rw [Finset.mul_sum]
  exact Finset.sum_comm

/-- The group margin (as ContextCapacity.group_margin): the group's row reads at least `1 - (|G| - 1) μ` in members and
at most `|G| μ` in non-members. -/
theorem group_margin (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (μ : ℝ)
    (hunit : ∀ i, ov (x i) (x i) = 1) (hμ : ∀ i j, i ≠ j → |ov (x i) (x j)| ≤ μ) :
    (∀ i ∈ G, 1 - ((G.card : ℝ) - 1) * μ ≤ ov (groupRow x G) (x i)) ∧
    (∀ i, i ∉ G → ov (groupRow x G) (x i) ≤ (G.card : ℝ) * μ) := by
  constructor
  · intro i hi
    rw [ov_groupRow, ← Finset.add_sum_erase _ _ hi, hunit i]
    have hlow : ∀ j ∈ G.erase i, -μ ≤ ov (x j) (x i) := fun j hj => by
      have h := hμ j i (Finset.ne_of_mem_erase hj)
      linarith [neg_abs_le (ov (x j) (x i))]
    have hs := Finset.sum_le_sum hlow
    rw [Finset.sum_const, Finset.card_erase_of_mem hi, nsmul_eq_mul] at hs
    have hc : (((G.card - 1 : ℕ)) : ℝ) = (G.card : ℝ) - 1 := by
      rw [Nat.cast_sub (Finset.card_pos.mpr ⟨i, hi⟩)]
      simp
    rw [hc] at hs
    linarith
  · intro i hi
    rw [ov_groupRow]
    have hup : ∀ j ∈ G, ov (x j) (x i) ≤ μ := fun j hj => by
      have h := hμ j i (fun h => hi (h ▸ hj))
      linarith [le_abs_self (ov (x j) (x i))]
    have hs := Finset.sum_le_sum hup
    rw [Finset.sum_const, nsmul_eq_mul] at hs
    linarith

/-- **ONE OWNER PER CONTEXT.** Disjoint groups of at most `m` contexts, one row per group. In a context of group `j`,
`j`'s row reads at least `1 - (m - 1) μ`, every other group's row at most `m μ`, and `(2m - 1) μ < 1` separates them. -/
theorem fold_owner (x : Fin K → Fin D → ℝ) {A : ℕ} (G : Fin A → Finset (Fin K)) (μ : ℝ) (m : ℕ)
    (hunit : ∀ i, ov (x i) (x i) = 1) (hμ : ∀ i j, i ≠ j → |ov (x i) (x j)| ≤ μ) (hμ0 : 0 ≤ μ)
    (hdisj : ∀ j l, j ≠ l → Disjoint (G j) (G l)) (hcard : ∀ j, (G j).card ≤ m)
    (hsep : (2 * (m : ℝ) - 1) * μ < 1) (j : Fin A) (k : Fin K) (hk : k ∈ G j) :
    (m : ℝ) * μ < 1 - ((m : ℝ) - 1) * μ ∧ 1 - ((m : ℝ) - 1) * μ ≤ ov (groupRow x (G j)) (x k) ∧
    ∀ l, l ≠ j → ov (groupRow x (G l)) (x k) ≤ (m : ℝ) * μ := by
  refine ⟨by linarith, ?_, ?_⟩
  · have h1 := (group_margin x (G j) μ hunit hμ).1 k hk
    have hc : ((G j).card : ℝ) ≤ m := by exact_mod_cast hcard j
    nlinarith
  · intro l hl
    have hk' : k ∉ G l := fun h => Finset.disjoint_left.mp (hdisj j l (Ne.symm hl)) hk h
    have h2 := (group_margin x (G l) μ hunit hμ).2 k hk'
    have hc : ((G l).card : ℝ) ≤ m := by exact_mod_cast hcard l
    nlinarith

/-- **A BAR-READING GAIN LIGHTS EXACTLY THE OWNER.** A gain at least `hi` at reads `>= θ` and at most `lo` below `θ`,
with `hi D > bar >= lo D`: the owner (read `>= θ`) lights and every sibling reading below `θ` is held out. -/
theorem fold_lights_one {ι : Type*} {bar Dk θ lo hi : ℝ} (lit : ℝ → Prop) (hbridge : ∀ h, lit h ↔ bar < h)
    (gain : ℝ → ℝ) (hhi : ∀ r, θ ≤ r → hi ≤ gain r) (hlo : ∀ r, r < θ → gain r ≤ lo)
    (hD : 0 < Dk) (howner : bar < hi * Dk) (hheld : lo * Dk ≤ bar)
    (rown : ℝ) (rothers : ι → ℝ) (hown : θ ≤ rown) (hoth : ∀ l, rothers l < θ) :
    lit (gain rown * Dk) ∧ ∀ l, ¬ lit (gain (rothers l) * Dk) := by
  constructor
  · rw [hbridge]
    have := mul_le_mul_of_nonneg_right (hhi rown hown) hD.le
    linarith
  · intro l
    rw [hbridge, not_lt]
    have := mul_le_mul_of_nonneg_right (hlo _ (hoth l)) hD.le
    linarith

/-- **A FOLDED BANK LIGHTS ONE MEMORY PER CONTEXT.** Groups as in `fold_owner`, a bar `θ` with `m μ < θ <= 1 - (m - 1) μ`,
and a bar-reading gain as in `fold_lights_one`: in a context of group `j`, `j`'s memory lights and every other group's
memory for the same cue is held out. -/
theorem folded_bank_lights_one (x : Fin K → Fin D → ℝ) {A : ℕ} (G : Fin A → Finset (Fin K)) (μ : ℝ) (m : ℕ)
    (hunit : ∀ i, ov (x i) (x i) = 1) (hμ : ∀ i j, i ≠ j → |ov (x i) (x j)| ≤ μ) (hμ0 : 0 ≤ μ)
    (hdisj : ∀ j l, j ≠ l → Disjoint (G j) (G l)) (hcard : ∀ j, (G j).card ≤ m)
    (hsep : (2 * (m : ℝ) - 1) * μ < 1) {bar Dk θ lo hi : ℝ} (lit : ℝ → Prop) (hbridge : ∀ h, lit h ↔ bar < h)
    (gain : ℝ → ℝ) (hhi : ∀ r, θ ≤ r → hi ≤ gain r) (hlo : ∀ r, r < θ → gain r ≤ lo)
    (hθlo : (m : ℝ) * μ < θ) (hθhi : θ ≤ 1 - ((m : ℝ) - 1) * μ)
    (hD : 0 < Dk) (howner : bar < hi * Dk) (hheld : lo * Dk ≤ bar) (j : Fin A) (k : Fin K) (hk : k ∈ G j) :
    lit (gain (ov (groupRow x (G j)) (x k)) * Dk) ∧
      ∀ l : {l : Fin A // l ≠ j}, ¬ lit (gain (ov (groupRow x (G l.1)) (x k)) * Dk) := by
  obtain ⟨_, hown, hoth⟩ := fold_owner x G μ m hunit hμ hμ0 hdisj hcard hsep j k hk
  exact fold_lights_one lit hbridge gain hhi hlo hD howner hheld _
    (fun l : {l : Fin A // l ≠ j} => ov (groupRow x (G l.1)) (x k)) (by linarith)
    (fun l => lt_of_le_of_lt (hoth l.1 l.2) hθlo)

/-- The organism's fold numbers: at the gain floor 3/5 a non-owner is held out, at 7/5 the owner lights (the same
constants as `organism_ceiling`), and groups of 8 need `μ < 1/15`. -/
theorem organism_fold :
    (3 / 5 : ℝ) * (31.5 * 0.71) ≤ 0.5257 * 43 ∧ 0.5257 * 43 < (7 / 5 : ℝ) * (31.5 * 0.71) ∧
    ∀ μ : ℝ, 0 ≤ μ → μ < 1 / 15 → (2 * (8 : ℝ) - 1) * μ < 1 := by
  refine ⟨by norm_num, by norm_num, fun μ _ h => by linarith⟩

/-! ## Why the distance gain cannot fold -/

/-- With orthonormal readings, a group's row reads 1 in each member and has squared length `|G|`. -/
theorem fold_read_orthonormal (x : Fin K → Fin D → ℝ) (G : Finset (Fin K))
    (horth : ∀ i j, ov (x i) (x j) = if i = j then 1 else 0) :
    (∀ i ∈ G, ov (groupRow x G) (x i) = 1) ∧ ov (groupRow x G) (groupRow x G) = G.card := by
  have hread : ∀ i ∈ G, ov (groupRow x G) (x i) = 1 := by
    intro i hi
    rw [ov_groupRow, Finset.sum_eq_single_of_mem i hi]
    · rw [horth]; simp
    · intro j _ hji
      rw [horth]; simp [hji]
  refine ⟨hread, ?_⟩
  rw [ov_right_groupRow]
  rw [Finset.sum_congr rfl hread]
  simp

/-- **THE DISTANCE GAIN TURNS A FOLD DOWN.** A unit-length row over `m >= 3` orthonormal members reads `1/√m` in each
(from `fold_read_orthonormal`, scaling by `1/√m`), so its distance `1 - 1/√m` exceeds the dead zone `2/5`. -/
theorem distance_penalizes_fold (m : ℝ) (hm : 3 ≤ m) : (2 / 5 : ℝ) < 1 - 1 / √m := by
  have h3 : (5 / 3 : ℝ) < √m := by
    rw [show (5 / 3 : ℝ) = √((5 / 3) ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
    exact Real.sqrt_lt_sqrt (by norm_num) (by nlinarith)
  have hpos : 0 < √m := by linarith
  have : 1 / √m < 3 / 5 := by
    rw [div_lt_div_iff₀ hpos (by norm_num)]
    linarith
  linarith

/-! ## Bounded theorem-graph surface -/

def node_sibling_lights_iff : NodeMeta :=
  { decl := ``sibling_lights_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Memories sharing one key are told apart only by their gains: a sibling lights iff its gain beats bar / D",
    paper := "SiblingFold.lean" }

def node_organism_ceiling : NodeMeta :=
  { decl := ``organism_ceiling, rung := 0, kind := .proven, root := .mathematics,
    title := "With the organism's numbers a same-key sibling lights at gain 1.02 or more and sits within 1.1% of lighting at gain 1",
    paper := "SiblingFold.lean" }

def node_folded_bank_lights_one : NodeMeta :=
  { decl := ``folded_bank_lights_one, rung := 0, kind := .proven, root := .mathematics,
    title := "One memory per answer group, rows the groups' sums and a bar-reading gain: when (2m - 1) mu < 1 exactly one memory per cue lights in every context",
    paper := "SiblingFold.lean" }

def node_distance_penalizes_fold : NodeMeta :=
  { decl := ``distance_penalizes_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "The distance gain turns a folded memory of three or more orthonormal contexts down in its own contexts",
    paper := "SiblingFold.lean" }

end Foundation.Rung0.SiblingFold
