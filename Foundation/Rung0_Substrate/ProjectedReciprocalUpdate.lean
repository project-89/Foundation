/-
Rung 0 (substrate) — exact-real contract for one projected reciprocal fast-field write.

The runtime decomposition is `K_total = K_slow + K_fast`.  A centered two-phase
measurement proposes

    gradient = (cosMinus - cosPlus) / (2 * beta)
    delta    = -eta * gradient

and the writer projects the *total* before storing a new fast residual:

    rawFast       = K_fast + delta
    rawTotal      = K_slow + rawFast
    projected     = max lower (min upper rawTotal)
    K_fast'       = projected - K_slow.

This module deliberately models the operation order visible at the source boundary,
although associativity makes some parenthesization immaterial over `Real`.  It proves
the bounded total, inactive identity, pair reciprocity, and the exact write set under
strong componentwise reciprocal premises.

HONEST SCOPE: these are exact-real conditional theorems.  They do not verify IEEE-754
rounding, Rust compilation, a production engine integration, measurement accuracy,
settling, scheduling, retention, language, or a living mind.  The adjacent standalone
Rust candidate and Python certificate test a fixed finite binary32 conformance domain;
they are not imported into Lean's kernel.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

noncomputable section

/-- Valid decoded scalar configuration for the projected reciprocal transaction. -/
structure ProjectedReciprocalConfig where
  inverseTemperature : ℝ
  learningRate : ℝ
  lowerBound : ℝ
  upperBound : ℝ
  inverseTemperature_pos : 0 < inverseTemperature
  learningRate_pos : 0 < learningRate
  bounds_ordered : lowerBound < upperBound

/-- A directed-half-edge state at the transaction boundary.  `frozen` stands for every
block that this writer may observe or carry but may not mutate.  Componentwise equality
across `reverse` is stronger than equality of already-clamped totals; rail saturation
must not conceal asymmetric raw fields. -/
structure ProjectedReciprocalState (Edge : Type*) (Frozen : Type*) where
  frozen : Frozen
  reverse : Edge → Edge
  active : Edge → Bool
  slow : Edge → ℝ
  fast : Edge → ℝ
  cosMinus : Edge → ℝ
  cosPlus : Edge → ℝ
  reverse_involutive : Function.Involutive reverse
  reverse_fixedPointFree : ∀ e, reverse e ≠ e
  active_reciprocal : ∀ e, active (reverse e) = active e
  slow_reciprocal : ∀ e, slow (reverse e) = slow e
  fast_reciprocal : ∀ e, fast (reverse e) = fast e
  cosMinus_reciprocal : ∀ e, cosMinus (reverse e) = cosMinus e
  cosPlus_reciprocal : ∀ e, cosPlus (reverse e) = cosPlus e

/-- Centered local contrast used by the transaction contract. -/
def projectedReciprocalGradient
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  (s.cosMinus e - s.cosPlus e) / (2 * cfg.inverseTemperature)

/-- Descending fast-field increment. -/
def projectedReciprocalDelta
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  -cfg.learningRate * projectedReciprocalGradient cfg s e

/-- First source-order arithmetic stage: add the delta to the fast residual. -/
def projectedReciprocalRawFast
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  s.fast e + projectedReciprocalDelta cfg s e

/-- Second source-order stage: reconstruct the unprojected physical total. -/
def projectedReciprocalRawTotal
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  s.slow e + projectedReciprocalRawFast cfg s e

/-- Project the physical total, not the stored fast residual. -/
def projectedReciprocalTotal
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  max cfg.lowerBound (min cfg.upperBound (projectedReciprocalRawTotal cfg s e))

/-- Active edges store the projected total relative to their frozen slow component;
inactive edges are bit-carrier analogues and remain mathematically unchanged. -/
def projectedReciprocalCommittedFast
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) : ℝ :=
  if s.active e then projectedReciprocalTotal cfg s e - s.slow e else s.fast e

theorem projectedReciprocalGradient_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalGradient cfg s (s.reverse e) =
      projectedReciprocalGradient cfg s e := by
  simp [projectedReciprocalGradient, s.cosMinus_reciprocal e,
    s.cosPlus_reciprocal e]

theorem projectedReciprocalDelta_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalDelta cfg s (s.reverse e) =
      projectedReciprocalDelta cfg s e := by
  simp [projectedReciprocalDelta, projectedReciprocalGradient_reverse]

theorem projectedReciprocalRawFast_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalRawFast cfg s (s.reverse e) =
      projectedReciprocalRawFast cfg s e := by
  simp [projectedReciprocalRawFast, s.fast_reciprocal e,
    projectedReciprocalDelta_reverse]

theorem projectedReciprocalRawTotal_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalRawTotal cfg s (s.reverse e) =
      projectedReciprocalRawTotal cfg s e := by
  simp [projectedReciprocalRawTotal, s.slow_reciprocal e,
    projectedReciprocalRawFast_reverse]

theorem projectedReciprocalTotal_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalTotal cfg s (s.reverse e) =
      projectedReciprocalTotal cfg s e := by
  simp [projectedReciprocalTotal, projectedReciprocalRawTotal_reverse]

/-- Strong reciprocal premises make the planned fast residual exactly reciprocal. -/
theorem projectedReciprocalCommittedFast_reverse
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    projectedReciprocalCommittedFast cfg s (s.reverse e) =
      projectedReciprocalCommittedFast cfg s e := by
  simp [projectedReciprocalCommittedFast, s.active_reciprocal e,
    projectedReciprocalTotal_reverse, s.slow_reciprocal e,
    s.fast_reciprocal e]

/-- The decoded transaction replaces only `fast`; all other fields are carried exactly. -/
def applyProjectedReciprocalUpdate
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) :
    ProjectedReciprocalState Edge Frozen :=
  { s with
    fast := projectedReciprocalCommittedFast cfg s
    fast_reciprocal := projectedReciprocalCommittedFast_reverse cfg s }

/-- Inactive half-edges are unchanged. -/
theorem applyProjectedReciprocalUpdate_inactive
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge)
    (h : s.active e = false) :
    (applyProjectedReciprocalUpdate cfg s).fast e = s.fast e := by
  simp [applyProjectedReciprocalUpdate, projectedReciprocalCommittedFast, h]

/-- On an active edge, reconstructing slow plus the stored residual yields the exact
projected total. -/
theorem applyProjectedReciprocalUpdate_total_eq
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge)
    (h : s.active e = true) :
    (applyProjectedReciprocalUpdate cfg s).slow e +
        (applyProjectedReciprocalUpdate cfg s).fast e =
      projectedReciprocalTotal cfg s e := by
  simp [applyProjectedReciprocalUpdate, projectedReciprocalCommittedFast, h]

/-- The reconstructed active total respects both declared rails. -/
theorem applyProjectedReciprocalUpdate_total_bounds
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge)
    (h : s.active e = true) :
    cfg.lowerBound ≤
        (applyProjectedReciprocalUpdate cfg s).slow e +
          (applyProjectedReciprocalUpdate cfg s).fast e ∧
      (applyProjectedReciprocalUpdate cfg s).slow e +
          (applyProjectedReciprocalUpdate cfg s).fast e ≤ cfg.upperBound := by
  rw [applyProjectedReciprocalUpdate_total_eq cfg s e h]
  constructor
  · exact le_max_left _ _
  · exact max_le cfg.bounds_ordered.le (min_le_left _ _)

/-- Exact write-set theorem: the frozen payload, topology, activity, slow field, and
both measurement fields survive definitionally.  Only `fast` is replaced. -/
theorem applyProjectedReciprocalUpdate_write_set
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) :
    (applyProjectedReciprocalUpdate cfg s).frozen = s.frozen ∧
    (applyProjectedReciprocalUpdate cfg s).reverse = s.reverse ∧
    (applyProjectedReciprocalUpdate cfg s).active = s.active ∧
    (applyProjectedReciprocalUpdate cfg s).slow = s.slow ∧
    (applyProjectedReciprocalUpdate cfg s).cosMinus = s.cosMinus ∧
    (applyProjectedReciprocalUpdate cfg s).cosPlus = s.cosPlus := by
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- The post-state fast field remains exactly reciprocal. -/
theorem applyProjectedReciprocalUpdate_preserves_reciprocity
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) (e : Edge) :
    (applyProjectedReciprocalUpdate cfg s).fast
        ((applyProjectedReciprocalUpdate cfg s).reverse e) =
      (applyProjectedReciprocalUpdate cfg s).fast e :=
  (applyProjectedReciprocalUpdate cfg s).fast_reciprocal e

/-! ### Node records — conditional exact-real projected transaction contract. -/

def node_applyProjectedReciprocalUpdate_total_bounds : NodeMeta :=
  { decl := ``applyProjectedReciprocalUpdate_total_bounds
    rung := 0
    kind := .proven
    root := .controller
    title := "PROJECTED RECIPROCAL TOTAL (EXACT REAL, CONDITIONAL): after an active update, slow plus the stored fast residual equals the projected physical total and lies within both rails; no IEEE-754 or engine-integration claim"
    paper := "docs/EP_RUNTIME_BRIDGE_PROJECTED_RECIPROCAL_2026-07-17.md sections 3-7" }

def node_applyProjectedReciprocalUpdate_write_set : NodeMeta :=
  { decl := ``applyProjectedReciprocalUpdate_write_set
    rung := 0
    kind := .proven
    root := .controller
    title := "PROJECTED RECIPROCAL WRITE SET (EXACT REAL): the isolated decoded transaction changes only the fast residual; frozen payload, topology, activity, slow field, and measurements are carried exactly"
    paper := "docs/EP_RUNTIME_BRIDGE_PROJECTED_RECIPROCAL_2026-07-17.md sections 3-7" }

def node_applyProjectedReciprocalUpdate_preserves_reciprocity : NodeMeta :=
  { decl := ``applyProjectedReciprocalUpdate_preserves_reciprocity
    rung := 0
    kind := .proven
    root := .controller
    title := "PROJECTED RECIPROCAL PAIR PRESERVATION (EXACT REAL, CONDITIONAL): exact componentwise reciprocal slow/fast/measurement inputs and reverse-closed activity imply an exactly reciprocal fast output; clamped-total equality alone is insufficient"
    paper := "docs/EP_RUNTIME_BRIDGE_PROJECTED_RECIPROCAL_2026-07-17.md sections 3-7" }

end

end Foundation.Rung0
