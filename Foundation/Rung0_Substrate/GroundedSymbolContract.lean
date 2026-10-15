/-
# Grounded-symbol conditional consequences (preparatory candidate)

This file is generic and conditional.  It proves only the five consequences
named C1--C5 in `GROUNDED_SYMBOL_CONTRACT_V1.md`; it does not assert that any
current carrier, adapter, experiment, or language model realizes the premises.
-/

import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

open Foundation.Meta

/-! ## Shared types -/

/-- A returned plan is explicitly nonempty; unreachable inputs use `Option.none`. -/
abbrev GroundedPlan (Action : Type*) := {u : List Action // u ≠ []}

/-- Effect-level behavior deliberately excludes action names. -/
structure GroundedEffect (WorldPath SensorPath Consequence : Type*) where
  worldPath : WorldPath
  sensorPath : SensorPath
  consequence : Consequence
  deriving DecidableEq

/-- The fixed-core observable used by surface replacement. -/
structure GroundedCoreBehavior (CarrierTrace ActionSelection WorldConsequence : Type*) where
  carrierTrace : CarrierTrace
  actionSelection : ActionSelection
  worldConsequence : WorldConsequence
  deriving DecidableEq

/-! ## C1: exact fibers descend to a quotient -/

/-- Generic physical abstraction data.  Both nondegeneracy witnesses are
fields because equality-only memorization and a universal one-class quotient
are outside the contract. -/
structure GroundedAbstraction (Carrier Symbol : Type*) where
  admissible : Set Carrier
  physicalSetoid : Setoid admissible
  pi : admissible → Symbol
  fiber_exact : ∀ x y, pi x = pi y ↔ physicalSetoid.r x y
  abstraction_witness : ∃ x y : admissible, x ≠ y ∧ physicalSetoid.r x y
  discrimination_witness : ∃ x y : admissible, ¬ physicalSetoid.r x y

namespace GroundedAbstraction

variable {Carrier Symbol : Type*} (G : GroundedAbstraction Carrier Symbol)

/-- The representative-independent abstraction on physical classes. -/
def piBar : Quotient G.physicalSetoid → Symbol :=
  Quotient.lift G.pi (fun x y hxy => (G.fiber_exact x y).2 hxy)

@[simp] theorem piBar_mk (x : G.admissible) :
    G.piBar (Quotient.mk G.physicalSetoid x) = G.pi x := rfl

end GroundedAbstraction

/-- **C1.** Exact fibers give a unique injective map on physical equivalence
classes.  Both intended nondegeneracy witnesses are retained in the result. -/
theorem groundedSymbol_abstraction_descends
    {Carrier Symbol : Type*} (G : GroundedAbstraction Carrier Symbol) :
    (∃ x y : G.admissible, x ≠ y ∧ G.physicalSetoid.r x y) ∧
    (∃ x y : G.admissible, ¬ G.physicalSetoid.r x y) ∧
      ∃! f : Quotient G.physicalSetoid → Symbol,
        Function.Injective f ∧
          ∀ x : G.admissible, f (Quotient.mk G.physicalSetoid x) = G.pi x := by
  have hinj : Function.Injective G.piBar := by
    intro q r hqr
    refine Quotient.inductionOn₂ q r ?_ hqr
    intro x y hxy
    apply Quotient.sound
    apply (G.fiber_exact x y).1
    simpa using hxy
  refine ⟨G.abstraction_witness, G.discrimination_witness, G.piBar, ⟨hinj, ?_⟩, ?_⟩
  · exact G.piBar_mk
  · intro f hf
    funext q
    refine Quotient.inductionOn q ?_
    intro x
    simpa using hf.2 x

/-! ## C2: partial return on the exact reachable domain -/

/-- Generic return data.  `rho` is partial, and `domain_exact` prevents an
arbitrary default from being smuggled into unreachable inputs. -/
structure GroundedReturn
    (Carrier PublicHistory World Action Consequence : Type*) where
  carrierSetoid : Setoid Carrier
  canReturn : Carrier → PublicHistory → Prop
  rho : Carrier → PublicHistory → Option (GroundedPlan Action)
  compatibleWorld : PublicHistory → World → Prop
  execute : World → GroundedPlan Action → Option Consequence
  goal : Carrier → World → Consequence → Prop
  domain_exact : ∀ x o, (rho x o).isSome ↔ canReturn x o
  return_correct : ∀ {x o u}, rho x o = some u →
    ∀ w, compatibleWorld o w →
      ∃ z, execute w u = some z ∧ goal x w z
  class_return : ∀ {x y o}, carrierSetoid.r x y → rho x o = rho y o

namespace GroundedReturn

variable {Carrier PublicHistory World Action Consequence : Type*}
    (G : GroundedReturn Carrier PublicHistory World Action Consequence)

/-- The exact-domain helper: no result is available outside `CanReturn`. -/
theorem rho_eq_none_iff_not_canReturn (x : Carrier) (o : PublicHistory) :
  G.rho x o = none ↔ ¬ G.canReturn x o := by
  rw [← not_congr (G.domain_exact x o)]
  cases G.rho x o <;> simp

end GroundedReturn

/-- **C2.** Equivalent carriers on a reachable pair return the same nonempty
plan, and that plan has a certified consequence for each carrier. -/
theorem groundedSymbol_return_class_invariant
    {Carrier PublicHistory World Action Consequence : Type*}
    (G : GroundedReturn Carrier PublicHistory World Action Consequence)
    {x y : Carrier} {o : PublicHistory}
    (hxy : G.carrierSetoid.r x y) (hx : G.canReturn x o) :
    ∃ u : GroundedPlan Action,
      G.rho x o = some u ∧ G.rho y o = some u ∧
      ∀ w, G.compatibleWorld o w →
        ∃ z, G.execute w u = some z ∧ G.goal x w z ∧ G.goal y w z := by
  have hsome : (G.rho x o).isSome := (G.domain_exact x o).2 hx
  cases hrx : G.rho x o with
  | none => simp [hrx] at hsome
  | some u =>
      have hry : G.rho y o = some u := by
        calc
          G.rho y o = G.rho x o := (G.class_return hxy).symm
          _ = some u := hrx
      refine ⟨u, rfl, hry, ?_⟩
      intro w hw
      obtain ⟨zx, hex, hgx⟩ := G.return_correct hrx w hw
      obtain ⟨zy, hey, hgy⟩ := G.return_correct hry w hw
      have hzy : zx = zy := Option.some.inj (hex.symm.trans hey)
      subst zy
      exact ⟨zx, hex, hgx, hgy⟩

/-! ## C3: effect-level ordered composition -/

/-- Generic prefix-fold composition.  `effect` contains no action identifier,
so its order witness must differ in world path, public sensor path, or private
consequence. -/
structure GroundedComposition
    (Symbol Carrier Omega WorldPath SensorPath Consequence : Type*) where
  carrierSetoid : Setoid Carrier
  pi : Carrier → Symbol
  pi_fiber : ∀ x y, pi x = pi y ↔ carrierSetoid.r x y
  eta : Symbol → Carrier
  extend : Carrier → Symbol → Carrier
  diamond : Symbol → Symbol → Symbol
  kappa : List Symbol → Carrier
  compose : List Symbol → Symbol
  kappa_singleton : ∀ s, kappa [s] = eta s
  kappa_snoc : ∀ q s, q ≠ [] → kappa (q ++ [s]) = extend (kappa q) s
  compose_singleton : ∀ s, compose [s] = s
  compose_snoc : ∀ q s, q ≠ [] → compose (q ++ [s]) = diamond (compose q) s
  prefix_bind : ∀ q, q ≠ [] → pi (kappa q) = compose q
  effect : List Symbol → Omega → GroundedEffect WorldPath SensorPath Consequence
  compose_fiber : ∀ q r, q ≠ [] → r ≠ [] →
    (compose q = compose r ↔ ∀ ω, effect q ω = effect r ω)

/-- A small signature tripwire: changing the order witness back to action IDs
is a statement mutation, not a harmless implementation refactor. -/
private def groundedComposition_effectLevel
    {Symbol Carrier Omega WorldPath SensorPath Consequence : Type*}
    (G : GroundedComposition Symbol Carrier Omega WorldPath SensorPath Consequence)
    (q : List Symbol) (ω : Omega) :
    GroundedEffect WorldPath SensorPath Consequence := G.effect q ω

/-- **C3.** A common-world effect witness makes the two prefix folds physically
and symbolically distinct.  The explicit pair equations keep both folds
load-bearing rather than letting the fiber law do all the work. -/
theorem groundedSymbol_ordered_composition_distinct
    {Symbol Carrier Omega WorldPath SensorPath Consequence : Type*}
    (G : GroundedComposition Symbol Carrier Omega WorldPath SensorPath Consequence)
    (s t : Symbol) (ω : Omega)
    (horder : G.effect [s, t] ω ≠ G.effect [t, s] ω) :
    G.kappa [s, t] = G.extend (G.eta s) t ∧
    G.kappa [t, s] = G.extend (G.eta t) s ∧
    G.compose [s, t] = G.diamond s t ∧
    G.compose [t, s] = G.diamond t s ∧
    G.compose [s, t] ≠ G.compose [t, s] ∧
    G.diamond s t ≠ G.diamond t s ∧
    ¬ G.carrierSetoid.r (G.kappa [s, t]) (G.kappa [t, s]) := by
  have hkst : G.kappa [s, t] = G.extend (G.eta s) t := by
    calc
      G.kappa [s, t] = G.extend (G.kappa [s]) t := G.kappa_snoc [s] t (by simp)
      _ = G.extend (G.eta s) t := by rw [G.kappa_singleton]
  have hkts : G.kappa [t, s] = G.extend (G.eta t) s := by
    calc
      G.kappa [t, s] = G.extend (G.kappa [t]) s := G.kappa_snoc [t] s (by simp)
      _ = G.extend (G.eta t) s := by rw [G.kappa_singleton]
  have hcst : G.compose [s, t] = G.diamond s t := by
    calc
      G.compose [s, t] = G.diamond (G.compose [s]) t := G.compose_snoc [s] t (by simp)
      _ = G.diamond s t := by rw [G.compose_singleton]
  have hcts : G.compose [t, s] = G.diamond t s := by
    calc
      G.compose [t, s] = G.diamond (G.compose [t]) s := G.compose_snoc [t] s (by simp)
      _ = G.diamond t s := by rw [G.compose_singleton]
  have hcompose : G.compose [s, t] ≠ G.compose [t, s] := by
    intro h
    exact horder ((G.compose_fiber [s, t] [t, s] (by simp) (by simp)).1 h ω)
  have hdiamond : G.diamond s t ≠ G.diamond t s := by
    simpa [hcst, hcts] using hcompose
  have hclass : ¬ G.carrierSetoid.r (G.kappa [s, t]) (G.kappa [t, s]) := by
    intro hrel
    have hpi : G.pi (G.kappa [s, t]) = G.pi (G.kappa [t, s]) :=
      (G.pi_fiber _ _).2 hrel
    apply hcompose
    simpa [G.prefix_bind [s, t] (by simp), G.prefix_bind [t, s] (by simp)] using hpi
  exact ⟨hkst, hkts, hcst, hcts, hcompose, hdiamond, hclass⟩

/-! ## C4: exact support and protected revision -/

/-- Generic local revision data.  The support is both nonempty and proper,
and operational effectiveness is separate from mere metadata change. -/
structure GroundedRevision
    (Class Word ClassView RestartView CarrierTrace Behavior : Type*)
    [DecidableEq Class] where
  support : Finset Class
  oldView : Class → ClassView
  newView : Class → ClassView
  oldRestartView : Class → RestartView
  newRestartView : Class → RestartView
  wordClasses : Word → Finset Class
  oldTrace : Word → CarrierTrace
  newTrace : Word → CarrierTrace
  oldWordBehavior : Word → Behavior
  newWordBehavior : Word → Behavior
  oldClassBehavior : Class → Behavior
  newClassBehavior : Class → Behavior
  support_nonempty : support.Nonempty
  protected_nonempty : ∃ q, q ∉ support
  support_exact : ∀ q, q ∈ support ↔ oldView q ≠ newView q
  restart_local : ∀ q, q ∉ support → oldRestartView q = newRestartView q
  protected_word_local : ∀ w, (∀ q ∈ wordClasses w, q ∉ support) →
    oldTrace w = newTrace w ∧ oldWordBehavior w = newWordBehavior w
  effective : ∃ q, q ∈ support ∧ oldClassBehavior q ≠ newClassBehavior q

/-- **C4.** Exact nonempty proper support preserves all protected views,
restart views, carrier traces, and behavior, while an inside-support behavior
really changes. -/
theorem groundedSymbol_revision_preserves_protected
    {Class Word ClassView RestartView CarrierTrace Behavior : Type*}
    [DecidableEq Class]
    (G : GroundedRevision Class Word ClassView RestartView CarrierTrace Behavior) :
    G.support.Nonempty ∧
    (∃ q, q ∉ G.support) ∧
    (∀ q, q ∉ G.support →
      G.oldView q = G.newView q ∧ G.oldRestartView q = G.newRestartView q) ∧
    (∀ w, (∀ q ∈ G.wordClasses w, q ∉ G.support) →
      G.oldTrace w = G.newTrace w ∧
      G.oldWordBehavior w = G.newWordBehavior w) ∧
    ∃ q, q ∈ G.support ∧ G.oldClassBehavior q ≠ G.newClassBehavior q := by
  refine ⟨G.support_nonempty, G.protected_nonempty, ?_, G.protected_word_local, G.effective⟩
  intro q hq
  constructor
  · by_contra hne
    exact hq ((G.support_exact q).2 hne)
  · exact G.restart_local q hq

/-! ## C5: fixed-core surface replacement -/

/-- Generic removable-surface contract.  The type of `coreRun` has no surface
index or surface form, making fixed-core independence visible in the theorem
surface instead of hiding it in prose. -/
structure GroundedSurface
    (SurfaceIndex : Type*) (SurfaceForm : SurfaceIndex → Type*)
    (Word CoreBehavior : Type*) where
  surfaceLanguage : Set Word
  hear : (i : SurfaceIndex) → SurfaceForm i → Option Word
  say : (i : SurfaceIndex) → Word → Option (SurfaceForm i)
  coreRun : Word → CoreBehavior
  surfaceRun : (i : SurfaceIndex) → SurfaceForm i → Option CoreBehavior
  retraction : ∀ i q, q ∈ surfaceLanguage →
    ∃ z, say i q = some z ∧ hear i z = some q
  surface_invariant : ∀ i z q, hear i z = some q →
    surfaceRun i z = some (coreRun q)

/-- **C5.** Two competent surfaces can render differently, but after decoding
the same internal word they execute the same fixed physical core. -/
theorem groundedSymbol_surface_replacement_transparent
    {SurfaceIndex : Type*} {SurfaceForm : SurfaceIndex → Type*}
    {Word CarrierTrace ActionSelection WorldConsequence : Type*}
    (G : GroundedSurface SurfaceIndex SurfaceForm Word
      (GroundedCoreBehavior CarrierTrace ActionSelection WorldConsequence))
    (i j : SurfaceIndex) (q : Word) (hq : q ∈ G.surfaceLanguage) :
    ∃ (zi : SurfaceForm i) (zj : SurfaceForm j),
      G.say i q = some zi ∧ G.hear i zi = some q ∧
      G.say j q = some zj ∧ G.hear j zj = some q ∧
      G.surfaceRun i zi = some (G.coreRun q) ∧
      G.surfaceRun j zj = some (G.coreRun q) ∧
      G.surfaceRun i zi = G.surfaceRun j zj := by
  obtain ⟨zi, hsayi, ihear⟩ := G.retraction i q hq
  obtain ⟨zj, hsayj, jhear⟩ := G.retraction j q hq
  have hirun := G.surface_invariant i zi q ihear
  have hjrun := G.surface_invariant j zj q jhear
  exact ⟨zi, zj, hsayi, ihear, hsayj, jhear, hirun, hjrun, hirun.trans hjrun.symm⟩

/-! ## Exactly five creditless Rung-0 registry candidates -/

def node_groundedSymbol_abstraction_descends : NodeMeta :=
  { decl := ``groundedSymbol_abstraction_descends, rung := 0, kind := .proven, root := .controller,
    title := "GROUNDED SYMBOL C1 — exact abstraction fibers induce a unique injective quotient map; representative choice is irrelevant",
    paper := "experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md §7" }

def node_groundedSymbol_return_class_invariant : NodeMeta :=
  { decl := ``groundedSymbol_return_class_invariant, rung := 0, kind := .proven, root := .controller,
    title := "GROUNDED SYMBOL C2 — on the exact reachable domain, equivalent carriers return one common nonempty action plan with certified consequences",
    paper := "experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md §7" }

def node_groundedSymbol_ordered_composition_distinct : NodeMeta :=
  { decl := ``groundedSymbol_ordered_composition_distinct, rung := 0, kind := .proven, root := .controller,
    title := "GROUNDED SYMBOL C3 — a common-world effect witness forces ordered prefix folds to have distinct composed symbols and carrier classes",
    paper := "experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md §7" }

def node_groundedSymbol_revision_preserves_protected : NodeMeta :=
  { decl := ``groundedSymbol_revision_preserves_protected, rung := 0, kind := .proven, root := .controller,
    title := "GROUNDED SYMBOL C4 — a nonempty proper exact revision support changes inside while preserving every protected class and word through restart",
    paper := "experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md §7" }

def node_groundedSymbol_surface_replacement_transparent : NodeMeta :=
  { decl := ``groundedSymbol_surface_replacement_transparent, rung := 0, kind := .proven, root := .controller,
    title := "GROUNDED SYMBOL C5 — competent surface replacement preserves fixed-core carrier, action, and world behavior for the same internal word",
    paper := "experiments/lm_core/formalization/GROUNDED_SYMBOL_CONTRACT_V1.md §7" }

end Foundation.Rung0
