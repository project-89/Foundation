/-
Rung 0 -- fixed-budget cylinder compatibility for the stopped raw phase
generator of the size-parametric star-chain learner.

The observable carrier is the strict core `Fin (2 * radius + 1)`.  The extra
site in `PhaseState radius = Fin (2 * radius + 2)` is retained as a one-site
halo: a phase rate at the last core center reads that site, while a move of
the halo site itself is invisible to every core-cylinder observable.

This file compares only the terminal-gated raw physical phase generators at
one fixed record budget.  It does not compare normalized rows, direct-jump
kernels, full joint generators, selectors, path laws, or infinite-volume
processes.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization

namespace Foundation.Rung0

open scoped BigOperators

namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open FiniteGridDynkinMartingale
open DyadicKuramotoGeneratorDynkinBinding
open FiniteRecordBudgetAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics

noncomputable section

/-! ## A strict observable core and its one-site halo -/

/-- The observable coordinates strictly inside the right boundary of the
radius-`radius` star chain. -/
abbrev LocalVolumeCoreSite (radius : ℕ) := Fin (2 * radius + 1)

/-- Phase words seen by radius-`radius` cylinder observables. -/
abbrev LocalVolumeCorePhase (radius : ℕ) :=
  CyclicPhaseConfiguration (2 * radius + 1) (dyadicResolution 0)

/-- Include a strict core site into a larger physical volume. -/
def localVolumeCoreSiteEmbed {radius volume : ℕ} (h : radius < volume)
    (site : LocalVolumeCoreSite radius) : Site volume :=
  ⟨site.val, by omega⟩

@[simp]
theorem localVolumeCoreSiteEmbed_val {radius volume : ℕ}
    (h : radius < volume) (site : LocalVolumeCoreSite radius) :
    (localVolumeCoreSiteEmbed h site).val = site.val := rfl

theorem localVolumeCoreSiteEmbed_injective {radius volume : ℕ}
    (h : radius < volume) :
    Function.Injective (localVolumeCoreSiteEmbed h) := by
  intro left right heq
  apply Fin.ext
  exact congrArg (fun site : Site volume ↦ site.val) heq

@[simp]
theorem localVolumeCoreSiteEmbed_inj {radius volume : ℕ}
    (h : radius < volume) {left right : LocalVolumeCoreSite radius} :
    localVolumeCoreSiteEmbed h left = localVolumeCoreSiteEmbed h right ↔
      left = right :=
  (localVolumeCoreSiteEmbed_injective h).eq_iff

/-- The same strict core site, viewed in its full radius-`radius` halo. -/
def localVolumeCoreHaloEmbed {radius : ℕ}
    (site : LocalVolumeCoreSite radius) : Site radius :=
  ⟨site.val, by omega⟩

@[simp]
theorem localVolumeCoreHaloEmbed_val {radius : ℕ}
    (site : LocalVolumeCoreSite radius) :
    (localVolumeCoreHaloEmbed site).val = site.val := rfl

@[simp]
theorem localVolumeSiteEmbed_coreHalo {radius volume : ℕ}
    (h : radius < volume) (site : LocalVolumeCoreSite radius) :
    localVolumeSiteEmbed h.le (localVolumeCoreHaloEmbed site) =
      localVolumeCoreSiteEmbed h site := by
  apply Fin.ext
  rfl

/-- Include a strict core site/direction address into a larger volume. -/
def localVolumeCoreAddressEmbed {radius volume : ℕ} (h : radius < volume)
    (index : LocalVolumeCoreSite radius × Bool) : Site volume × Bool :=
  (localVolumeCoreSiteEmbed h index.1, index.2)

@[simp]
theorem localVolumeCoreAddressEmbed_fst {radius volume : ℕ}
    (h : radius < volume) (index : LocalVolumeCoreSite radius × Bool) :
    (localVolumeCoreAddressEmbed h index).1 =
      localVolumeCoreSiteEmbed h index.1 := rfl

@[simp]
theorem localVolumeCoreAddressEmbed_snd {radius volume : ℕ}
    (h : radius < volume) (index : LocalVolumeCoreSite radius × Bool) :
    (localVolumeCoreAddressEmbed h index).2 = index.2 := rfl

/-- Restrict a finite-volume phase word to the strict observable core. -/
def localVolumeCorePhaseRestrict {radius volume : ℕ} (h : radius < volume)
    (phase : PhaseState volume) : LocalVolumeCorePhase radius :=
  fun site ↦ phase (localVolumeCoreSiteEmbed h site)

/-- Lift a strict-core observable to a cylinder observable on one volume. -/
def localVolumeCoreObservable {radius volume : ℕ} (h : radius < volume)
    (observable : LocalVolumeCorePhase radius → ℝ) : PhaseState volume → ℝ :=
  fun phase ↦ observable (localVolumeCorePhaseRestrict h phase)

/-- Restrict a larger coupling field to the full `PhaseState radius` halo.
This is deliberately distinct from the smaller observable-core restriction. -/
def localVolumeCouplingRestrict {radius volume : ℕ} (h : radius ≤ volume)
    (field : CouplingField (2 * volume + 2)) :
    CouplingField (2 * radius + 2) :=
  fun left right ↦
    field (localVolumeSiteEmbed h left) (localVolumeSiteEmbed h right)

theorem localVolumeCorePhaseRestrict_eq_haloRestrict {radius volume : ℕ}
    (h : radius < volume) (phase : PhaseState volume) :
    localVolumeCorePhaseRestrict h phase =
      fun site ↦
        localVolumePhaseRestrict h.le phase (localVolumeCoreHaloEmbed site) := by
  rfl

/-- The strict core excludes the radius halo's right boundary. -/
theorem localVolumeCoreSiteEmbed_ne_haloRightBoundary {radius volume : ℕ}
    (h : radius < volume) (site : LocalVolumeCoreSite radius) :
    localVolumeCoreSiteEmbed h site ≠
      localVolumeSiteEmbed h.le (rightBoundary radius) := by
  intro heq
  have hval := congrArg Fin.val heq
  simp only [localVolumeCoreSiteEmbed_val, localVolumeSiteEmbed_val,
    rightBoundary] at hval
  omega

/-! ## Prefix geometry and the scheduled/actual halo field -/

/-- Include an old connector code without changing its numerical address. -/
def localVolumeConnectorEmbed {radius volume : ℕ} (h : radius ≤ volume)
    (connector : Connector radius) : Connector volume :=
  ⟨connector.val, by omega⟩

/-- Include an old task code without changing its numerical address. -/
def localVolumeTaskEmbed {radius volume : ℕ} (h : radius ≤ volume)
    (task : Task radius) : Task volume :=
  ⟨task.val, by omega⟩

/-- Include an old support-edge code into a larger star chain. -/
def localVolumeEdgeCodeEmbed {radius volume : ℕ} (h : radius ≤ volume) :
    EdgeCode radius → EdgeCode volume
  | .inl connector => .inl (localVolumeConnectorEmbed h connector)
  | .inr task => .inr (localVolumeTaskEmbed h task)

/-- Include an old schedule stage into a larger schedule. -/
def localVolumeStageEmbed {radius volume : ℕ} (h : radius ≤ volume)
    (stage : Stage radius) : Stage volume :=
  ⟨stage.val, by omega⟩

@[simp]
theorem localVolumeConnectorEmbed_val {radius volume : ℕ}
    (h : radius ≤ volume) (connector : Connector radius) :
    (localVolumeConnectorEmbed h connector).val = connector.val := rfl

@[simp]
theorem localVolumeTaskEmbed_val {radius volume : ℕ}
    (h : radius ≤ volume) (task : Task radius) :
    (localVolumeTaskEmbed h task).val = task.val := rfl

@[simp]
theorem localVolumeStageEmbed_val {radius volume : ℕ}
    (h : radius ≤ volume) (stage : Stage radius) :
    (localVolumeStageEmbed h stage).val = stage.val := rfl

@[simp]
theorem localVolumeSiteEmbed_connectorLeft {radius volume : ℕ}
    (h : radius ≤ volume) (connector : Connector radius) :
    localVolumeSiteEmbed h (connectorLeft connector) =
      connectorLeft (localVolumeConnectorEmbed h connector) := by
  apply Fin.ext
  rfl

@[simp]
theorem localVolumeSiteEmbed_connectorRight {radius volume : ℕ}
    (h : radius ≤ volume) (connector : Connector radius) :
    localVolumeSiteEmbed h (connectorRight connector) =
      connectorRight (localVolumeConnectorEmbed h connector) := by
  apply Fin.ext
  rfl

@[simp]
theorem localVolumeSiteEmbed_center {radius volume : ℕ}
    (h : radius ≤ volume) (task : Task radius) :
    localVolumeSiteEmbed h (center task) =
      center (localVolumeTaskEmbed h task) := by
  apply Fin.ext
  rfl

@[simp]
theorem localVolumeSiteEmbed_spoke {radius volume : ℕ}
    (h : radius ≤ volume) (task : Task radius) :
    localVolumeSiteEmbed h (spoke task) =
      spoke (localVolumeTaskEmbed h task) := by
  apply Fin.ext
  rfl

@[simp]
theorem localVolume_edgeOf_embed {radius volume : ℕ}
    (h : radius ≤ volume) (code : EdgeCode radius) :
    Sym2.map (localVolumeSiteEmbed h) (edgeOf code) =
      edgeOf (localVolumeEdgeCodeEmbed h code) := by
  rcases code with connector | task
  · simp [edgeOf, localVolumeEdgeCodeEmbed]
  · simp [edgeOf, localVolumeEdgeCodeEmbed]

/-- The old physical prefix is an induced subgraph of every larger star
chain.  The larger chain adds edges at the old right boundary, but never an
edge between two already-old sites. -/
theorem localVolume_supportGraph_embed_adj_iff {radius volume : ℕ}
    (h : radius ≤ volume) (left right : Site radius) :
    (supportGraph volume).Adj
        (localVolumeSiteEmbed h left) (localVolumeSiteEmbed h right) ↔
      (supportGraph radius).Adj left right := by
  classical
  constructor
  · intro hadj
    rw [supportGraph, SimpleGraph.fromEdgeSet_adj] at hadj
    rcases hadj with ⟨⟨code, hcode⟩, hne⟩
    rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    rcases code with connector | task
    · rcases Sym2.eq_iff.mp hcode with hdirect | hreverse
      · have hbound : connector.val < radius + 1 := by
          have hval := congrArg
            (fun site : Site volume ↦ site.val) hdirect.2
          simp only [connectorRight, localVolumeSiteEmbed_val] at hval
          exact Nat.lt_succ_iff.mpr (by omega)
        let oldConnector : Connector radius := ⟨connector.val, hbound⟩
        refine ⟨⟨Sum.inl oldConnector, ?_⟩, ?_⟩
        · apply Sym2.eq_iff.mpr
          apply Or.inl
          constructor
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hdirect.1
            simpa [oldConnector, connectorLeft] using hval
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hdirect.2
            simpa [oldConnector, connectorRight] using hval
        · intro heq
          apply hne
          exact congrArg (localVolumeSiteEmbed h) heq
      · have hbound : connector.val < radius + 1 := by
          have hval := congrArg
            (fun site : Site volume ↦ site.val) hreverse.1
          simp only [connectorLeft, localVolumeSiteEmbed_val] at hval
          have hrightVal := congrArg
            (fun site : Site volume ↦ site.val) hreverse.2
          simp only [connectorRight, localVolumeSiteEmbed_val] at hrightVal
          exact Nat.lt_succ_iff.mpr (by omega)
        let oldConnector : Connector radius := ⟨connector.val, hbound⟩
        refine ⟨⟨Sum.inl oldConnector, ?_⟩, ?_⟩
        · apply Sym2.eq_iff.mpr
          apply Or.inr
          constructor
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hreverse.1
            simpa [oldConnector, connectorLeft] using hval
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hreverse.2
            simpa [oldConnector, connectorRight] using hval
        · intro heq
          apply hne
          exact congrArg (localVolumeSiteEmbed h) heq
    · rcases Sym2.eq_iff.mp hcode with hdirect | hreverse
      · have hbound : task.val < radius := by
          have hval := congrArg
            (fun site : Site volume ↦ site.val) hdirect.2
          simp only [spoke, localVolumeSiteEmbed_val] at hval
          omega
        let oldTask : Task radius := ⟨task.val, hbound⟩
        refine ⟨⟨Sum.inr oldTask, ?_⟩, ?_⟩
        · apply Sym2.eq_iff.mpr
          apply Or.inl
          constructor
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hdirect.1
            simpa [oldTask, center] using hval
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hdirect.2
            simpa [oldTask, spoke] using hval
        · intro heq
          apply hne
          exact congrArg (localVolumeSiteEmbed h) heq
      · have hbound : task.val < radius := by
          have hval := congrArg
            (fun site : Site volume ↦ site.val) hreverse.1
          simp only [center, localVolumeSiteEmbed_val] at hval
          have hspokeVal := congrArg
            (fun site : Site volume ↦ site.val) hreverse.2
          simp only [spoke, localVolumeSiteEmbed_val] at hspokeVal
          omega
        let oldTask : Task radius := ⟨task.val, hbound⟩
        refine ⟨⟨Sum.inr oldTask, ?_⟩, ?_⟩
        · apply Sym2.eq_iff.mpr
          apply Or.inr
          constructor
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hreverse.1
            simpa [oldTask, center] using hval
          · apply Fin.ext
            have hval := congrArg
              (fun site : Site volume ↦ site.val) hreverse.2
            simpa [oldTask, spoke] using hval
        · intro heq
          apply hne
          exact congrArg (localVolumeSiteEmbed h) heq
  · intro hadj
    rw [supportGraph, SimpleGraph.fromEdgeSet_adj] at hadj
    rcases hadj with ⟨⟨code, hcode⟩, hne⟩
    rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    refine ⟨⟨localVolumeEdgeCodeEmbed h code, ?_⟩, ?_⟩
    · rw [← localVolume_edgeOf_embed]
      simpa using congrArg (Sym2.map (localVolumeSiteEmbed h)) hcode
    · intro heq
      apply hne
      apply Fin.ext
      exact congrArg (fun site : Site volume ↦ site.val) heq

@[simp]
theorem localVolume_connectorLevelAt_embed {radius volume : ℕ}
    (h : radius ≤ volume) (stage : Stage radius)
    (connector : Connector radius) :
    connectorLevelAt (localVolumeStageEmbed h stage)
        (localVolumeConnectorEmbed h connector) =
      connectorLevelAt stage connector := by
  simp [connectorLevelAt, localVolumeStageEmbed,
    localVolumeConnectorEmbed]

@[simp]
theorem localVolume_privateLevelAt_embed {radius volume : ℕ}
    (h : radius ≤ volume) (stage : Stage radius) (task : Task radius) :
    privateLevelAt (localVolumeStageEmbed h stage)
        (localVolumeTaskEmbed h task) =
      privateLevelAt stage task := by
  simp [privateLevelAt, localVolumeStageEmbed, localVolumeTaskEmbed]

@[simp]
theorem localVolume_scheduledEdgeLevel_embed {radius volume : ℕ}
    (h : radius ≤ volume) (stage : Stage radius) (code : EdgeCode radius) :
    scheduledEdgeLevel (localVolumeStageEmbed h stage)
        (localVolumeEdgeCodeEmbed h code) =
      scheduledEdgeLevel stage code := by
  rcases code with connector | task
  · simp [scheduledEdgeLevel, localVolumeEdgeCodeEmbed,
      localVolume_connectorLevelAt_embed h stage connector]
  · simp [scheduledEdgeLevel, localVolumeEdgeCodeEmbed,
      localVolume_privateLevelAt_embed h stage task]

/-- Every scheduled field restricts exactly to the old full halo at the same
stage. -/
theorem localVolumeCouplingRestrict_scheduledField {radius volume : ℕ}
    (h : radius ≤ volume) (stage : Stage radius) :
    localVolumeCouplingRestrict h
        (scheduledField (localVolumeStageEmbed h stage)) =
      scheduledField stage := by
  classical
  funext left right
  by_cases hadj : (supportGraph radius).Adj left right
  · rw [supportGraph, SimpleGraph.fromEdgeSet_adj] at hadj
    rcases hadj with ⟨⟨code, hcode⟩, _hne⟩
    have hsmall : edgeCodeAt s(left, right) = some code :=
      (edgeCodeAt_eq_some_iff s(left, right) code).mpr hcode
    have hlarge : edgeCodeAt
        s(localVolumeSiteEmbed h left, localVolumeSiteEmbed h right) =
        some (localVolumeEdgeCodeEmbed h code) := by
      apply (edgeCodeAt_eq_some_iff _ _).mpr
      rw [← localVolume_edgeOf_embed]
      simpa using congrArg (Sym2.map (localVolumeSiteEmbed h)) hcode
    simp [localVolumeCouplingRestrict, scheduledField, edgeField,
      hsmall, hlarge]
  · have hlargeAdj : ¬ (supportGraph volume).Adj
        (localVolumeSiteEmbed h left) (localVolumeSiteEmbed h right) := by
      intro hlarge
      exact hadj ((localVolume_supportGraph_embed_adj_iff h left right).mp hlarge)
    change edgeField (scheduledEdgeLevel (localVolumeStageEmbed h stage))
        (localVolumeSiteEmbed h left) (localVolumeSiteEmbed h right) =
      edgeField (scheduledEdgeLevel stage) left right
    rw [edgeField_eq_zero_of_not_adj _ _ _ hlargeAdj,
      edgeField_eq_zero_of_not_adj _ _ _ hadj]

/-- The selector-generated actual field has the same full-halo restriction
at every stage not beyond the radius. -/
theorem localVolumeCouplingRestrict_actualField {radius volume time : ℕ}
    (h : radius ≤ volume) (htime : time ≤ radius) :
    localVolumeCouplingRestrict h (actualField volume time) =
      actualField radius time := by
  let oldStage : Stage radius := ⟨time, by omega⟩
  have hlargeTime : time ≤ volume := htime.trans h
  rw [actualField_eq_scheduledField_nat hlargeTime,
    actualField_eq_scheduledField_nat htime]
  change localVolumeCouplingRestrict h
      (scheduledField (localVolumeStageEmbed h oldStage)) =
    scheduledField oldStage
  exact localVolumeCouplingRestrict_scheduledField h oldStage

/-- An actual-field bond from the strict core to a site beyond the full halo
is exactly zero.  This is the support fact used to kill every outer incident
summand rather than silently truncating the energy. -/
theorem actualField_core_outsideHalo_eq_zero
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (core : LocalVolumeCoreSite radius) (outside : Site volume)
    (houtside : 2 * radius + 2 ≤ outside.val) :
    actualField volume time (localVolumeCoreSiteEmbed h core) outside = 0 := by
  classical
  have hnotadj : ¬ (supportGraph volume).Adj
      (localVolumeCoreSiteEmbed h core) outside := by
    intro hadj
    rw [supportGraph, SimpleGraph.fromEdgeSet_adj] at hadj
    rcases hadj with ⟨⟨code, hcode⟩, _hne⟩
    rcases code with connector | task
    · rcases Sym2.eq_iff.mp hcode with hdirect | hreverse
      · have hleft := congrArg (fun site : Site volume ↦ site.val) hdirect.1
        have hright := congrArg (fun site : Site volume ↦ site.val) hdirect.2
        simp only [connectorLeft, connectorRight,
          localVolumeCoreSiteEmbed_val] at hleft hright
        omega
      · have hleft := congrArg (fun site : Site volume ↦ site.val) hreverse.1
        have hright := congrArg (fun site : Site volume ↦ site.val) hreverse.2
        simp only [connectorLeft, connectorRight,
          localVolumeCoreSiteEmbed_val] at hleft hright
        omega
    · rcases Sym2.eq_iff.mp hcode with hdirect | hreverse
      · have hcenter := congrArg (fun site : Site volume ↦ site.val) hdirect.1
        have hspoke := congrArg (fun site : Site volume ↦ site.val) hdirect.2
        simp only [center, spoke, localVolumeCoreSiteEmbed_val] at hcenter hspoke
        omega
      · have hcenter := congrArg (fun site : Site volume ↦ site.val) hreverse.1
        have hspoke := congrArg (fun site : Site volume ↦ site.val) hreverse.2
        simp only [center, spoke, localVolumeCoreSiteEmbed_val] at hcenter hspoke
        omega
  have htimeVolume : time ≤ volume := htime.trans h.le
  rw [actualField_eq_scheduledField_nat htimeVolume]
  exact edgeField_eq_zero_of_not_adj _ _ _ hnotadj

theorem actualField_outsideHalo_core_eq_zero
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (core : LocalVolumeCoreSite radius) (outside : Site volume)
    (houtside : 2 * radius + 2 ≤ outside.val) :
    actualField volume time outside (localVolumeCoreSiteEmbed h core) = 0 := by
  rw [actualField_symmetric (htime.trans h.le)]
  exact actualField_core_outsideHalo_eq_zero h htime core outside houtside

/-! ## Exact finite-sum transport through the halo prefix -/

/-- The full radius-`radius` halo is exactly the numerical prefix of every
larger site carrier. -/
def localVolumeSitePrefixEquiv {radius volume : ℕ} (h : radius ≤ volume) :
    Site radius ≃ {site : Site volume // site.val < 2 * radius + 2} where
  toFun site := ⟨localVolumeSiteEmbed h site, by
    change site.val < 2 * radius + 2
    exact site.isLt⟩
  invFun site := ⟨site.1.val, site.2⟩
  left_inv site := by
    apply Fin.ext
    rfl
  right_inv site := by
    apply Subtype.ext
    apply Fin.ext
    rfl

/-- A finite sum whose summands vanish beyond the halo is literally the
corresponding radius-halo sum. -/
theorem localVolume_sum_eq_haloSum_of_outside_zero
    {radius volume : ℕ} (h : radius ≤ volume) (summand : Site volume → ℝ)
    (hzero : ∀ site, 2 * radius + 2 ≤ site.val → summand site = 0) :
    (∑ site : Site volume, summand site) =
      ∑ site : Site radius, summand (localVolumeSiteEmbed h site) := by
  classical
  have hsplit := Fintype.sum_subtype_add_sum_subtype
    (fun site : Site volume ↦ site.val < 2 * radius + 2) summand
  have houtside :
      (∑ site : {site : Site volume //
          ¬ site.val < 2 * radius + 2}, summand site) = 0 := by
    apply Fintype.sum_eq_zero
    intro site
    exact hzero site.1 (Nat.le_of_not_gt site.2)
  have hprefix :
      (∑ site : {site : Site volume // site.val < 2 * radius + 2},
          summand site) =
        ∑ site : Site radius, summand (localVolumeSiteEmbed h site) := by
    exact (Equiv.sum_comp (localVolumeSitePrefixEquiv h)
      (fun site ↦ summand site)).symm
  rw [houtside, add_zero] at hsplit
  exact hsplit.symm.trans hprefix

/-- The strict observable core is exactly the shorter numerical prefix of a
larger site carrier.  Unlike `localVolumeSitePrefixEquiv`, this equivalence
does not include the one-site halo. -/
def localVolumeCoreSitePrefixEquiv {radius volume : ℕ} (h : radius < volume) :
    LocalVolumeCoreSite radius ≃
      {site : Site volume // site.val < 2 * radius + 1} where
  toFun site := ⟨localVolumeCoreSiteEmbed h site, by simpa using site.isLt⟩
  invFun site := ⟨site.1.val, site.2⟩
  left_inv site := by
    apply Fin.ext
    rfl
  right_inv site := by
    apply Subtype.ext
    apply Fin.ext
    rfl

/-- Core-tail analogue of the halo sum lemma.  This is the exact reindexing
used below after moves at the halo and all farther sites have been shown
invisible to a strict-core cylinder observable. -/
theorem localVolume_sum_eq_coreSum_of_outside_zero
    {radius volume : ℕ} (h : radius < volume) (summand : Site volume → ℝ)
    (hzero : ∀ site, 2 * radius + 1 ≤ site.val → summand site = 0) :
    (∑ site : Site volume, summand site) =
      ∑ site : LocalVolumeCoreSite radius,
        summand (localVolumeCoreSiteEmbed h site) := by
  classical
  have hsplit := Fintype.sum_subtype_add_sum_subtype
    (fun site : Site volume ↦ site.val < 2 * radius + 1) summand
  have houtside :
      (∑ site : {site : Site volume //
          ¬ site.val < 2 * radius + 1}, summand site) = 0 := by
    apply Fintype.sum_eq_zero
    intro site
    exact hzero site.1 (Nat.le_of_not_gt site.2)
  have hprefix :
      (∑ site : {site : Site volume // site.val < 2 * radius + 1},
          summand site) =
        ∑ site : LocalVolumeCoreSite radius,
          summand (localVolumeCoreSiteEmbed h site) := by
    exact (Equiv.sum_comp (localVolumeCoreSitePrefixEquiv h)
      (fun site ↦ summand site)).symm
  rw [houtside, add_zero] at hsplit
  exact hsplit.symm.trans hprefix

@[simp]
theorem localVolumeSiteEmbed_inj {radius volume : ℕ}
    (h : radius ≤ volume) {left right : Site radius} :
    localVolumeSiteEmbed h left = localVolumeSiteEmbed h right ↔ left = right := by
  constructor
  · intro heq
    apply Fin.ext
    exact congrArg (fun site : Site volume ↦ site.val) heq
  · exact congrArg (localVolumeSiteEmbed h)

/-- Core addresses commute with restriction to the full one-site halo. -/
@[simp]
theorem localVolumePhaseRestrict_coreIndexedNeighbor
    {radius volume : ℕ} (h : radius < volume)
    (phase : PhaseState volume)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumePhaseRestrict h.le
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeCoreAddressEmbed h index)) =
      indexedCyclicNeighbor (dyadicResolution_positive 0)
        (localVolumePhaseRestrict h.le phase)
        (localVolumeCoreHaloEmbed index.1, index.2) := by
  funext site
  rcases index with ⟨moved, direction⟩
  have hembed : localVolumeCoreSiteEmbed h moved =
      localVolumeSiteEmbed h.le (localVolumeCoreHaloEmbed moved) := by
    symm
    exact localVolumeSiteEmbed_coreHalo h moved
  by_cases hsite : site = localVolumeCoreHaloEmbed moved
  · subst site
    cases direction <;>
      simp [localVolumePhaseRestrict, localVolumeCoreAddressEmbed,
        indexedCyclicNeighbor, cyclicForwardConfiguration,
        cyclicBackwardConfiguration, hembed]
  · have hne : localVolumeSiteEmbed h.le site ≠
        localVolumeCoreSiteEmbed h moved := by
      intro heq
      apply hsite
      apply Fin.ext
      exact congrArg (fun embedded : Site volume ↦ embedded.val)
        (heq.trans hembed)
    cases direction <;>
      simp [localVolumePhaseRestrict, localVolumeCoreAddressEmbed,
        indexedCyclicNeighbor, cyclicForwardConfiguration,
        cyclicBackwardConfiguration, hsite, hne]

/-! ## Indexed moves seen and hidden by a core cylinder -/

@[simp]
theorem localVolumeCorePhaseRestrict_indexedNeighbor
    {radius volume : ℕ} (h : radius < volume)
    (phase : PhaseState volume)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeCorePhaseRestrict h
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeCoreAddressEmbed h index)) =
      indexedCyclicNeighbor (dyadicResolution_positive 0)
        (localVolumeCorePhaseRestrict h phase) index := by
  funext site
  rcases index with ⟨moved, direction⟩
  cases direction <;>
    simp [localVolumeCorePhaseRestrict, localVolumeCoreAddressEmbed,
      indexedCyclicNeighbor, cyclicForwardConfiguration,
      cyclicBackwardConfiguration, Function.update_apply]

theorem localVolumeCorePhaseRestrict_indexedNeighbor_of_outside
    {radius volume : ℕ} (h : radius < volume)
    (phase : PhaseState volume) (index : Site volume × Bool)
    (houtside : 2 * radius + 1 ≤ index.1.val) :
    localVolumeCorePhaseRestrict h
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) =
      localVolumeCorePhaseRestrict h phase := by
  funext site
  have hne : localVolumeCoreSiteEmbed h site ≠ index.1 := by
    intro heq
    have hval := congrArg Fin.val heq
    simp only [localVolumeCoreSiteEmbed_val] at hval
    omega
  rcases index with ⟨moved, direction⟩
  cases direction <;>
    simp [localVolumeCorePhaseRestrict, indexedCyclicNeighbor,
      cyclicForwardConfiguration, cyclicBackwardConfiguration, hne]

theorem localVolumeCoreObservable_indexedNeighbor_of_outside
    {radius volume : ℕ} (h : radius < volume)
    (observable : LocalVolumeCorePhase radius → ℝ)
    (phase : PhaseState volume) (index : Site volume × Bool)
    (houtside : 2 * radius + 1 ≤ index.1.val) :
    localVolumeCoreObservable h observable
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) =
      localVolumeCoreObservable h observable phase := by
  change observable
      (localVolumeCorePhaseRestrict h
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index)) =
    observable (localVolumeCorePhaseRestrict h phase)
  rw [localVolumeCorePhaseRestrict_indexedNeighbor_of_outside h phase index houtside]

/-! ## Incident-energy transport through the one-site halo -/

/-- The exact ordered-pair summand left by the incident-energy identity for
one addressed move under an actual field. -/
noncomputable def localVolumeActualIncidentSummand (volume time : ℕ)
    (phase : PhaseState volume) (index : Site volume × Bool)
    (left right : Site volume) : ℝ :=
  if left = index.1 ∨ right = index.1 then
    actualField volume time left right *
      (Real.cos
          (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase left -
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase right) -
        Real.cos
          (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
              (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) left -
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
              (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) right))
  else 0

/-- Phase48's exact incident identity specialized to an actual field and an
indexed cyclic proposal. -/
theorem localVolumeAddressedEnergyIncrement_actualField_eq_incident
    (volume time : ℕ) (phase : PhaseState volume)
    (index : Site volume × Bool) :
    localVolumeAddressedEnergyIncrement volume (actualField volume time)
        phase index =
      ∑ left : Site volume, ∑ right : Site volume,
        localVolumeActualIncidentSummand volume time phase index left right := by
  have hother : ∀ other, other ≠ index.1 →
      phase other =
        indexedCyclicNeighbor (dyadicResolution_positive 0) phase index other := by
    intro other hne
    rcases index with ⟨moved, direction⟩
    cases direction <;>
      simp [indexedCyclicNeighbor, cyclicForwardConfiguration,
        cyclicBackwardConfiguration, Function.update_of_ne hne]
  rw [localVolumeAddressedEnergyIncrement,
    finiteKuramotoEnergy_sub_eq_incident
      (actualField volume time) (cyclicPhaseValue (dyadicResolution 0))
      phase
      (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index)
      index.1 hother]
  rfl

/-- Every incident summand with a left coordinate beyond the halo vanishes.
The only potentially incident branch is killed by the explicitly proved
outside-to-core field zero. -/
theorem localVolumeActualIncidentSummand_eq_zero_of_left_outsideHalo
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (phase : PhaseState volume) (index : LocalVolumeCoreSite radius × Bool)
    (left right : Site volume) (hleft : 2 * radius + 2 ≤ left.val) :
    localVolumeActualIncidentSummand volume time phase
        (localVolumeCoreAddressEmbed h index) left right = 0 := by
  classical
  unfold localVolumeActualIncidentSummand
  simp only [localVolumeCoreAddressEmbed_fst]
  by_cases hincident :
      left = localVolumeCoreSiteEmbed h index.1 ∨
        right = localVolumeCoreSiteEmbed h index.1
  · rw [if_pos hincident]
    rcases hincident with hleftCore | hrightCore
    · have hval := congrArg (fun site : Site volume ↦ site.val) hleftCore
      simp only [localVolumeCoreSiteEmbed_val] at hval
      omega
    · subst right
      rw [actualField_outsideHalo_core_eq_zero h htime index.1 left hleft]
      simp
  · rw [if_neg hincident]

/-- Every incident summand with a right coordinate beyond the halo vanishes. -/
theorem localVolumeActualIncidentSummand_eq_zero_of_right_outsideHalo
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (phase : PhaseState volume) (index : LocalVolumeCoreSite radius × Bool)
    (left right : Site volume) (hright : 2 * radius + 2 ≤ right.val) :
    localVolumeActualIncidentSummand volume time phase
        (localVolumeCoreAddressEmbed h index) left right = 0 := by
  classical
  unfold localVolumeActualIncidentSummand
  simp only [localVolumeCoreAddressEmbed_fst]
  by_cases hincident :
      left = localVolumeCoreSiteEmbed h index.1 ∨
        right = localVolumeCoreSiteEmbed h index.1
  · rw [if_pos hincident]
    rcases hincident with hleftCore | hrightCore
    · subst left
      rw [actualField_core_outsideHalo_eq_zero h htime index.1 right hright]
      simp
    · have hval := congrArg (fun site : Site volume ↦ site.val) hrightCore
      simp only [localVolumeCoreSiteEmbed_val] at hval
      omega
  · rw [if_neg hincident]

/-- On two embedded halo coordinates, the entire incident summand is the
radius-`radius` summand.  This transports both the actual field and the moved
phase word, not merely the support indicator. -/
theorem localVolumeActualIncidentSummand_embed_eq
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (phase : PhaseState volume) (index : LocalVolumeCoreSite radius × Bool)
    (left right : Site radius) :
    localVolumeActualIncidentSummand volume time phase
        (localVolumeCoreAddressEmbed h index)
        (localVolumeSiteEmbed h.le left) (localVolumeSiteEmbed h.le right) =
      localVolumeActualIncidentSummand radius time
        (localVolumePhaseRestrict h.le phase)
        (localVolumeCoreHaloEmbed index.1, index.2) left right := by
  classical
  have hfield := congrFun
    (congrFun (localVolumeCouplingRestrict_actualField h.le htime) left) right
  change actualField volume time
      (localVolumeSiteEmbed h.le left) (localVolumeSiteEmbed h.le right) =
    actualField radius time left right at hfield
  have hafter := localVolumePhaseRestrict_coreIndexedNeighbor h phase index
  have hafter_apply (site : Site radius) :
      indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeCoreAddressEmbed h index)
          (localVolumeSiteEmbed h.le site) =
        indexedCyclicNeighbor (dyadicResolution_positive 0)
          (localVolumePhaseRestrict h.le phase)
          (localVolumeCoreHaloEmbed index.1, index.2) site := by
    exact congrFun hafter site
  have hincident :
      (localVolumeSiteEmbed h.le left = localVolumeCoreSiteEmbed h index.1 ∨
          localVolumeSiteEmbed h.le right = localVolumeCoreSiteEmbed h index.1) ↔
        (left = localVolumeCoreHaloEmbed index.1 ∨
          right = localVolumeCoreHaloEmbed index.1) := by
    rw [← localVolumeSiteEmbed_coreHalo h index.1]
    simp only [localVolumeSiteEmbed_inj]
  unfold localVolumeActualIncidentSummand
  simp only [localVolumeCoreAddressEmbed_fst]
  by_cases hcore : left = localVolumeCoreHaloEmbed index.1 ∨
      right = localVolumeCoreHaloEmbed index.1
  · rw [if_pos (hincident.mpr hcore), if_pos hcore, hfield]
    simp only [finitePhaseVector, localVolumePhaseRestrict]
    rw [hafter_apply left, hafter_apply right]
  · rw [if_neg (fun hbad ↦ hcore (hincident.mp hbad)), if_neg hcore]

/-- The complete ambient incident sum at a core address is exactly the
radius-halo incident sum; both ambient coordinates are split explicitly and
all complement summands are discharged by the two zero theorems above. -/
theorem localVolumeActualIncidentSum_eq_radius
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (phase : PhaseState volume) (index : LocalVolumeCoreSite radius × Bool) :
    (∑ left : Site volume, ∑ right : Site volume,
        localVolumeActualIncidentSummand volume time phase
          (localVolumeCoreAddressEmbed h index) left right) =
      ∑ left : Site radius, ∑ right : Site radius,
        localVolumeActualIncidentSummand radius time
          (localVolumePhaseRestrict h.le phase)
          (localVolumeCoreHaloEmbed index.1, index.2) left right := by
  calc
    (∑ left : Site volume, ∑ right : Site volume,
        localVolumeActualIncidentSummand volume time phase
          (localVolumeCoreAddressEmbed h index) left right) =
        ∑ left : Site radius, ∑ right : Site volume,
          localVolumeActualIncidentSummand volume time phase
            (localVolumeCoreAddressEmbed h index)
            (localVolumeSiteEmbed h.le left) right := by
      apply localVolume_sum_eq_haloSum_of_outside_zero h.le
      intro left hleft
      apply Fintype.sum_eq_zero
      intro right
      exact localVolumeActualIncidentSummand_eq_zero_of_left_outsideHalo
        h htime phase index left right hleft
    _ = ∑ left : Site radius, ∑ right : Site radius,
        localVolumeActualIncidentSummand volume time phase
          (localVolumeCoreAddressEmbed h index)
          (localVolumeSiteEmbed h.le left) (localVolumeSiteEmbed h.le right) := by
      apply Fintype.sum_congr
      intro left
      apply localVolume_sum_eq_haloSum_of_outside_zero h.le
      intro right hright
      exact localVolumeActualIncidentSummand_eq_zero_of_right_outsideHalo
        h htime phase index (localVolumeSiteEmbed h.le left) right hright
    _ = ∑ left : Site radius, ∑ right : Site radius,
        localVolumeActualIncidentSummand radius time
          (localVolumePhaseRestrict h.le phase)
          (localVolumeCoreHaloEmbed index.1, index.2) left right := by
      apply Fintype.sum_congr
      intro left
      apply Fintype.sum_congr
      intro right
      exact localVolumeActualIncidentSummand_embed_eq
        h htime phase index left right

/-- A core-addressed actual-field energy increment in any larger volume is
exactly the corresponding increment in the radius halo. -/
theorem localVolumeAddressedEnergyIncrement_eq_radius
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius)
    (phase : PhaseState volume) (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeAddressedEnergyIncrement volume (actualField volume time) phase
        (localVolumeCoreAddressEmbed h index) =
      localVolumeAddressedEnergyIncrement radius (actualField radius time)
        (localVolumePhaseRestrict h.le phase)
        (localVolumeCoreHaloEmbed index.1, index.2) := by
  rw [localVolumeAddressedEnergyIncrement_actualField_eq_incident,
    localVolumeAddressedEnergyIncrement_actualField_eq_incident]
  exact localVolumeActualIncidentSum_eq_radius h htime phase index

/-- Two finite volumes have the same actual-field energy increment at every
strict-core address whenever their full radius halo phase words agree. -/
theorem localVolumeAddressedEnergyIncrement_core_eq
    {radius innerVolume outerVolume time : ℕ}
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (htime : time ≤ radius)
    (innerPhase : PhaseState innerVolume) (outerPhase : PhaseState outerVolume)
    (hphase : localVolumePhaseRestrict hinner.le innerPhase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerPhase)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeAddressedEnergyIncrement innerVolume
        (actualField innerVolume time) innerPhase
        (localVolumeCoreAddressEmbed hinner index) =
      localVolumeAddressedEnergyIncrement outerVolume
        (actualField outerVolume time) outerPhase
        (localVolumeCoreAddressEmbed (hinner.trans_le houter) index) := by
  rw [localVolumeAddressedEnergyIncrement_eq_radius hinner htime,
    localVolumeAddressedEnergyIncrement_eq_radius
      (hinner.trans_le houter) htime, hphase]

/-- The exact thermal raw rate inherits the same core compatibility. -/
theorem localVolumeAddressedRawRate_core_eq
    {radius innerVolume outerVolume time : ℕ}
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (htime : time ≤ radius)
    (innerPhase : PhaseState innerVolume) (outerPhase : PhaseState outerVolume)
    (hphase : localVolumePhaseRestrict hinner.le innerPhase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerPhase)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeAddressedRawRate innerVolume (actualField innerVolume time)
        innerPhase (localVolumeCoreAddressEmbed hinner index) =
      localVolumeAddressedRawRate outerVolume (actualField outerVolume time)
        outerPhase
        (localVolumeCoreAddressEmbed (hinner.trans_le houter) index) := by
  rw [localVolumeAddressedRawRate_eq, localVolumeAddressedRawRate_eq,
    localVolumeAddressedEnergyIncrement_core_eq
      hinner houter htime innerPhase outerPhase hphase index]

/-! ## The raw generator on a strict-core cylinder -/

/-- The all-destination sparse generator of a strict-core cylinder is exactly
the sum over strict-core sites and the two cyclic directions.  Moves of the
one-site halo itself, and every farther move, have already disappeared by
observable cancellation; no rate normalization or controller enters. -/
theorem localVolumeRawPhaseGenerator_coreCylinder_eq
    {radius volume : ℕ} (h : radius < volume)
    (field : CouplingField (2 * volume + 2))
    (phase : PhaseState volume)
    (observable : LocalVolumeCorePhase radius → ℝ) :
    FiniteGridDynkinMartingale.rateGenerator (physicalRates field)
        (localVolumeCoreObservable h observable) phase =
      ∑ index : LocalVolumeCoreSite radius × Bool,
        localVolumeAddressedRawRate volume field phase
            (localVolumeCoreAddressEmbed h index) *
          (observable
              (indexedCyclicNeighbor (dyadicResolution_positive 0)
                (localVolumeCorePhaseRestrict h phase) index) -
            observable (localVolumeCorePhaseRestrict h phase)) := by
  classical
  rw [physicalRates,
    cyclicSparseRateGenerator_eq_indexedNeighbors
      (by norm_num [dyadicResolution]) 1 1 field (by norm_num) (by norm_num)]
  rw [Fintype.sum_prod_type]
  rw [localVolume_sum_eq_coreSum_of_outside_zero h]
  · rw [Fintype.sum_prod_type]
    apply Fintype.sum_congr
    intro site
    apply Fintype.sum_congr
    intro direction
    have hmove := localVolumeCorePhaseRestrict_indexedNeighbor
      h phase (site, direction)
    change localVolumeCorePhaseRestrict h
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeCoreSiteEmbed h site, direction)) =
      indexedCyclicNeighbor (dyadicResolution_positive 0)
        (localVolumeCorePhaseRestrict h phase) (site, direction) at hmove
    simp only [localVolumeCoreObservable, localVolumeCoreAddressEmbed,
      localVolumeAddressedRawRate, physicalRates]
    rw [hmove]
  · intro site houtside
    apply Fintype.sum_eq_zero
    intro direction
    rw [localVolumeCoreObservable_indexedNeighbor_of_outside
      h observable phase (site, direction) houtside]
    simp

/-! ## Fixed-budget adapted states and a genuinely stopped raw generator -/

/-- Adaptedness with the physical volume and raw-record budget separated. -/
def LocalVolumeActualFieldAdapted (volume budget : ℕ)
    (state : LocalVolumeBudgetState volume budget) : Prop :=
  preCoupling (localJointLaw volume) state =
    actualField volume state.history.count

/-- At one fixed budget, adapted core-address rates agree across two larger
volumes whose halo phase words agree.  The history count is the common
physical schedule time, and `budget ≤ radius` keeps it inside the proved
field prefix. -/
theorem localVolumeBudgetAddressedRawRate_core_eq
    {radius innerVolume outerVolume budget : ℕ}
    (hbudget : budget ≤ radius)
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (innerState : LocalVolumeBudgetState innerVolume budget)
    (outerState : LocalVolumeBudgetState outerVolume budget)
    (hcount : innerState.history.count = outerState.history.count)
    (hinnerAdapted : LocalVolumeActualFieldAdapted innerVolume budget innerState)
    (houterAdapted : LocalVolumeActualFieldAdapted outerVolume budget outerState)
    (hphase : localVolumePhaseRestrict hinner.le innerState.phase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerState.phase)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeBudgetAddressedRawRate innerState
        (localVolumeCoreAddressEmbed hinner index) =
      localVolumeBudgetAddressedRawRate outerState
        (localVolumeCoreAddressEmbed (hinner.trans_le houter) index) := by
  have htime : innerState.history.count ≤ radius :=
    (ExactHistory.count_le_budget innerState.history).trans hbudget
  unfold localVolumeBudgetAddressedRawRate
  rw [hinnerAdapted, houterAdapted, ← hcount]
  exact localVolumeAddressedRawRate_core_eq
    hinner houter htime innerState.phase outerState.phase hphase index

/-- The raw physical phase generator, stopped solely by exact-history
capacity.  No selector, admissibility gate, row normalization, or joint-state
pushforward enters this definition. -/
noncomputable def localVolumeStoppedRawPhaseGenerator {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget)
    (observable : PhaseState volume → ℝ) : ℝ := by
  classical
  exact if state.history.Terminal then 0
    else
      FiniteGridDynkinMartingale.rateGenerator
        (physicalRates (preCoupling (localJointLaw volume) state))
        observable state.phase

@[simp]
theorem localVolumeStoppedRawPhaseGenerator_of_terminal {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget)
    (observable : PhaseState volume → ℝ)
    (hterminal : state.history.Terminal) :
    localVolumeStoppedRawPhaseGenerator state observable = 0 := by
  classical
  simp [localVolumeStoppedRawPhaseGenerator, hterminal]

theorem localVolumeStoppedRawPhaseGenerator_of_active {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget)
    (observable : PhaseState volume → ℝ)
    (hactive : ¬ state.history.Terminal) :
    localVolumeStoppedRawPhaseGenerator state observable =
      FiniteGridDynkinMartingale.rateGenerator
        (physicalRates (preCoupling (localJointLaw volume) state))
        observable state.phase := by
  classical
  simp [localVolumeStoppedRawPhaseGenerator, hactive]

/-- For any fixed-budget state, the raw generator acting on a strict-core
cylinder has the explicit core-address expression.  This theorem still
concerns the raw phase generator; adaptedness enters only when the rates of
two volumes are compared, and stopping is handled separately below. -/
theorem localVolumeRawPhaseGenerator_coreCylinder_state_eq
    {radius volume budget : ℕ} (h : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (observable : LocalVolumeCorePhase radius → ℝ) :
    FiniteGridDynkinMartingale.rateGenerator
        (physicalRates (preCoupling (localJointLaw volume) state))
        (localVolumeCoreObservable h observable) state.phase =
      ∑ index : LocalVolumeCoreSite radius × Bool,
        localVolumeBudgetAddressedRawRate state
            (localVolumeCoreAddressEmbed h index) *
          (observable
              (indexedCyclicNeighbor (dyadicResolution_positive 0)
                (localVolumeCorePhaseRestrict h state.phase) index) -
            observable (localVolumeCorePhaseRestrict h state.phase)) := by
  exact localVolumeRawPhaseGenerator_coreCylinder_eq h
    (preCoupling (localJointLaw volume) state) state.phase observable

/-- Fixed-record-budget cylinder compatibility for the terminal-gated raw
physical PHASE generator.  Both finite volumes are mediated through the
radius halo.  The theorem deliberately says nothing about selectors,
normalized rows, joint-state updates, or process laws. -/
theorem localVolumeStoppedRawPhaseGenerator_coreCylinder_compatible
    {radius innerVolume outerVolume budget : ℕ}
    (hbudget : budget ≤ radius)
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (innerState : LocalVolumeBudgetState innerVolume budget)
    (outerState : LocalVolumeBudgetState outerVolume budget)
    (hcount : innerState.history.count = outerState.history.count)
    (hinnerAdapted : LocalVolumeActualFieldAdapted innerVolume budget innerState)
    (houterAdapted : LocalVolumeActualFieldAdapted outerVolume budget outerState)
    (hphase : localVolumePhaseRestrict hinner.le innerState.phase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerState.phase)
    (observable : LocalVolumeCorePhase radius → ℝ) :
    localVolumeStoppedRawPhaseGenerator innerState
        (localVolumeCoreObservable hinner observable) =
      localVolumeStoppedRawPhaseGenerator outerState
        (localVolumeCoreObservable (hinner.trans_le houter) observable) := by
  classical
  have hterminal : innerState.history.Terminal ↔
      outerState.history.Terminal := by
    change innerState.history.count = budget ↔
      outerState.history.count = budget
    rw [hcount]
  have hcorePhase : localVolumeCorePhaseRestrict hinner innerState.phase =
      localVolumeCorePhaseRestrict (hinner.trans_le houter)
        outerState.phase := by
    funext site
    have hsite := congrFun hphase (localVolumeCoreHaloEmbed site)
    change innerState.phase (localVolumeCoreSiteEmbed hinner site) =
      outerState.phase
        (localVolumeCoreSiteEmbed (hinner.trans_le houter) site)
    rw [← localVolumeSiteEmbed_coreHalo hinner site,
      ← localVolumeSiteEmbed_coreHalo (hinner.trans_le houter) site]
    exact hsite
  by_cases hinnerTerminal : innerState.history.Terminal
  · have houterTerminal := hterminal.mp hinnerTerminal
    rw [localVolumeStoppedRawPhaseGenerator_of_terminal
      innerState _ hinnerTerminal,
      localVolumeStoppedRawPhaseGenerator_of_terminal
        outerState _ houterTerminal]
  · have houterActive : ¬ outerState.history.Terminal := by
      intro hbad
      exact hinnerTerminal (hterminal.mpr hbad)
    rw [localVolumeStoppedRawPhaseGenerator_of_active
      innerState _ hinnerTerminal,
      localVolumeStoppedRawPhaseGenerator_of_active
        outerState _ houterActive,
      localVolumeRawPhaseGenerator_coreCylinder_state_eq
        hinner innerState observable,
      localVolumeRawPhaseGenerator_coreCylinder_state_eq
        (hinner.trans_le houter) outerState observable]
    apply Fintype.sum_congr
    intro index
    rw [localVolumeBudgetAddressedRawRate_core_eq
      hbudget hinner houter innerState outerState hcount
      hinnerAdapted houterAdapted hphase index, hcorePhase]

/-! ## Sharp geometry and stopping fences -/

/-- The excluded halo endpoint changes geometric role under volume growth:
the radius right boundary is the next task center in every larger volume. -/
theorem localVolumeHaloRightBoundary_embed_eq_nextCenter
    {radius volume : ℕ} (h : radius < volume) :
    localVolumeSiteEmbed h.le (rightBoundary radius) =
      center (⟨radius, h⟩ : Task volume) := by
  apply Fin.ext
  rfl

/-- Before the radius budget can be exhausted, the embedded old right
boundary has a strictly positive bond to the next task's fresh spoke, which
lies just beyond the radius halo.  This is the concrete rate-dependence fence
behind the one-site halo: the full old prefix is not closed under its new
ambient incident geometry. -/
theorem actualField_haloRightBoundary_freshSpoke_positive
    {radius volume time : ℕ} (h : radius < volume) (htime : time ≤ radius) :
    0 < actualField volume time
      (localVolumeSiteEmbed h.le (rightBoundary radius))
      (spoke (⟨radius, h⟩ : Task volume)) := by
  rw [localVolumeHaloRightBoundary_embed_eq_nextCenter h,
    actualField_eq_scheduledField_nat (htime.trans h.le),
    scheduledField_private]
  simpa [privateLevelAt, Nat.not_lt.mpr htime] using
    taskBaseNat_positive radius

/-- A phase move at the halo endpoint is visible to the full halo
restriction.  Thus the strict core cannot honestly be replaced by the whole
`PhaseState radius` prefix in the outside-move cancellation theorem. -/
theorem localVolumePhaseRestrict_haloRightBoundary_forward_ne
    {radius volume : ℕ} (h : radius < volume) (phase : PhaseState volume) :
    localVolumePhaseRestrict h.le
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeSiteEmbed h.le (rightBoundary radius), true)) ≠
      localVolumePhaseRestrict h.le phase := by
  intro heq
  have hpoint := congrFun heq (rightBoundary radius)
  have hbad : cyclicSucc (dyadicResolution_positive 0)
      (phase (localVolumeSiteEmbed h.le (rightBoundary radius))) =
        phase (localVolumeSiteEmbed h.le (rightBoundary radius)) := by
    simpa [localVolumePhaseRestrict, indexedCyclicNeighbor,
      cyclicForwardConfiguration] using hpoint
  exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) _ hbad

/-- Root history and an arbitrary phase, with physical volume and record
budget kept separate. -/
def localVolumeRootState (volume budget : ℕ) (phase : PhaseState volume) :
    LocalVolumeBudgetState volume budget where
  history := ExactHistory.root
  phase := phase

@[simp]
theorem localVolumeRootState_count (volume budget : ℕ)
    (phase : PhaseState volume) :
    (localVolumeRootState volume budget phase).history.count = 0 := rfl

/-- Every root state decodes the stage-zero actual field, independently of
its phase and record budget. -/
theorem localVolumeRootState_actualFieldAdapted (volume budget : ℕ)
    (phase : PhaseState volume) :
    LocalVolumeActualFieldAdapted volume budget
      (localVolumeRootState volume budget phase) := by
  change initialCoupling volume = actualField volume 0
  rfl

/-- With zero record capacity the physical generator is stopped even though,
at positive volume, the decoded stage-zero field still selects task zero.
This is an explicit fence between the terminal gate and policy evaluation. -/
theorem localVolumeBudgetZero_stopped_but_policy_present
    (volume : ℕ) (hvolume : 0 < volume) (phase : PhaseState volume)
    (observable : PhaseState volume → ℝ) :
    let state := localVolumeRootState volume 0 phase
    state.history.Terminal ∧
      policyAt (localJointLaw volume) state =
        some (⟨0, hvolume⟩ : Task volume) ∧
      localVolumeStoppedRawPhaseGenerator state observable = 0 := by
  dsimp only
  have hterminal :
      (localVolumeRootState volume 0 phase).history.Terminal :=
    ExactHistory.terminal_budget_zero _
  refine ⟨hterminal, ?_,
    localVolumeStoppedRawPhaseGenerator_of_terminal _ _ hterminal⟩
  change selectUniqueHot (initialCoupling volume) =
    some (⟨0, hvolume⟩ : Task volume)
  change selectUniqueHot (actualField volume 0) =
    some (⟨0, hvolume⟩ : Task volume)
  exact actual_selection (⟨0, hvolume⟩ : Task volume)

/-! ## Active positive regression -/

/-- Zero phase on the strict observable core. -/
def localVolumeCoreZeroPhase (radius : ℕ) : LocalVolumeCorePhase radius :=
  fun _ ↦ phaseZero

/-- A fixed genuine strict-core address, available even at radius zero. -/
def localVolumeCoreFirstForwardIndex (radius : ℕ) :
    LocalVolumeCoreSite radius × Bool :=
  (⟨0, by omega⟩, true)

/-- The corresponding one-coordinate forward neighbor of the core-zero
phase. -/
def localVolumeCoreFirstForwardTarget (radius : ℕ) :
    LocalVolumeCorePhase radius :=
  indexedCyclicNeighbor (dyadicResolution_positive 0)
    (localVolumeCoreZeroPhase radius)
    (localVolumeCoreFirstForwardIndex radius)

/-- A nonnegative atom observable that is one exactly at the fixed forward
target and zero elsewhere. -/
def localVolumeCoreForwardAtomObservable (radius : ℕ) :
    LocalVolumeCorePhase radius → ℝ :=
  fun phase ↦ if phase = localVolumeCoreFirstForwardTarget radius then 1 else 0

theorem localVolumeCoreZeroPhase_ne_firstForwardTarget (radius : ℕ) :
    localVolumeCoreZeroPhase radius ≠
      localVolumeCoreFirstForwardTarget radius := by
  have hmove := indexedCyclicNeighbor_allowed
    (by norm_num [dyadicResolution]) (localVolumeCoreZeroPhase radius)
      (localVolumeCoreFirstForwardIndex radius)
  obtain ⟨_site, hne, _neighbor, _other⟩ := hmove
  simpa [localVolumeCoreFirstForwardTarget] using hne

@[simp]
theorem localVolumeCoreForwardAtomObservable_zero (radius : ℕ) :
    localVolumeCoreForwardAtomObservable radius
      (localVolumeCoreZeroPhase radius) = 0 := by
  simp [localVolumeCoreForwardAtomObservable,
    localVolumeCoreZeroPhase_ne_firstForwardTarget]

@[simp]
theorem localVolumeCoreForwardAtomObservable_target (radius : ℕ) :
    localVolumeCoreForwardAtomObservable radius
      (localVolumeCoreFirstForwardTarget radius) = 1 := by
  simp [localVolumeCoreForwardAtomObservable]

@[simp]
theorem localVolumeCorePhaseRestrict_zeroPhase
    {radius volume : ℕ} (h : radius < volume) :
    localVolumeCorePhaseRestrict h (zeroPhase volume) =
      localVolumeCoreZeroPhase radius := rfl

/-- At any positive record budget, the zero-phase root has a strictly
positive stopped raw generator against the forward-target atom observable.
The witness is one named core move; all other terms are merely nonnegative. -/
theorem localVolumeRoot_stoppedRawPhaseGenerator_forwardAtom_positive
    {radius volume budget : ℕ} (h : radius < volume) (hbudget : 0 < budget) :
    0 < localVolumeStoppedRawPhaseGenerator
      (localVolumeRootState volume budget (zeroPhase volume))
      (localVolumeCoreObservable h
        (localVolumeCoreForwardAtomObservable radius)) := by
  classical
  let state : LocalVolumeBudgetState volume budget :=
    localVolumeRootState volume budget (zeroPhase volume)
  have hactive : ¬ state.history.Terminal := by
    change ¬ 0 = budget
    omega
  rw [localVolumeStoppedRawPhaseGenerator_of_active state _ hactive,
    localVolumeRawPhaseGenerator_coreCylinder_state_eq]
  have hrate (index : LocalVolumeCoreSite radius × Bool) :
      0 < localVolumeBudgetAddressedRawRate state
        (localVolumeCoreAddressEmbed h index) := by
    unfold localVolumeBudgetAddressedRawRate
    exact localVolumeAddressedRawRate_positive volume _ _ _
  have hnonnegative (index : LocalVolumeCoreSite radius × Bool) :
      0 ≤ localVolumeBudgetAddressedRawRate state
          (localVolumeCoreAddressEmbed h index) *
        (localVolumeCoreForwardAtomObservable radius
            (indexedCyclicNeighbor (dyadicResolution_positive 0)
              (localVolumeCorePhaseRestrict h state.phase) index) -
          localVolumeCoreForwardAtomObservable radius
            (localVolumeCorePhaseRestrict h state.phase)) := by
    have hsource : localVolumeCorePhaseRestrict h state.phase =
        localVolumeCoreZeroPhase radius := rfl
    rw [hsource, localVolumeCoreForwardAtomObservable_zero]
    apply mul_nonneg (le_of_lt (hrate index))
    simp only [sub_zero]
    unfold localVolumeCoreForwardAtomObservable
    split <;> norm_num
  apply Finset.sum_pos'
  · intro index _hindex
    exact hnonnegative index
  · refine ⟨localVolumeCoreFirstForwardIndex radius,
      Finset.mem_univ _, ?_⟩
    have hsource : localVolumeCorePhaseRestrict h state.phase =
        localVolumeCoreZeroPhase radius := rfl
    rw [hsource]
    change 0 < localVolumeBudgetAddressedRawRate state
        (localVolumeCoreAddressEmbed h
          (localVolumeCoreFirstForwardIndex radius)) *
      (localVolumeCoreForwardAtomObservable radius
          (localVolumeCoreFirstForwardTarget radius) -
        localVolumeCoreForwardAtomObservable radius
          (localVolumeCoreZeroPhase radius))
    rw [localVolumeCoreForwardAtomObservable_target,
      localVolumeCoreForwardAtomObservable_zero, sub_zero, mul_one]
    exact hrate (localVolumeCoreFirstForwardIndex radius)

/-- Literal requested regression: budget one, radius one, and physical
volumes two and three have the same stopped raw strict-core generator
evaluation on the named forward-atom observable, and that common active
evaluation is strictly positive. -/
theorem localVolumeBudgetOneRadiusOne_two_three_generator_regression :
    let innerState := localVolumeRootState 2 1 (zeroPhase 2)
    let outerState := localVolumeRootState 3 1 (zeroPhase 3)
    let observable := localVolumeCoreForwardAtomObservable 1
    localVolumeStoppedRawPhaseGenerator innerState
        (localVolumeCoreObservable (by omega : 1 < 2) observable) =
      localVolumeStoppedRawPhaseGenerator outerState
        (localVolumeCoreObservable (by omega : 1 < 3) observable) ∧
    0 < localVolumeStoppedRawPhaseGenerator innerState
        (localVolumeCoreObservable (by omega : 1 < 2) observable) := by
  dsimp only
  constructor
  · apply localVolumeStoppedRawPhaseGenerator_coreCylinder_compatible
      (by omega : 1 ≤ 1) (by omega : 1 < 2) (by omega : 2 ≤ 3)
    · rfl
    · exact localVolumeRootState_actualFieldAdapted 2 1 (zeroPhase 2)
    · exact localVolumeRootState_actualFieldAdapted 3 1 (zeroPhase 3)
    · rfl
  · exact localVolumeRoot_stoppedRawPhaseGenerator_forwardAtom_positive
      (by omega : 1 < 2) (by omega : 0 < 1)

/-- Exact scope fence for the fixed-budget compatibility theorem. -/
def localFixedBudgetCylinderCompatibilityScope : String :=
  "For one fixed raw-record budget with budget <= radius < innerVolume <= " ++
  "outerVolume, equal history counts, actual-field adapted states, and equal " ++
  "radius-halo phase restrictions imply equality of the terminal-gated raw " ++
  "physical PHASE generators on observables carried by Fin (2*radius+1).  " ++
  "The proof reindexes the complete sparse generator, explicitly kills all " ++
  "moves outside the strict core by observable cancellation, and transports " ++
  "each surviving actual-field incident energy/rate through the one-site " ++
  "halo.  The halo endpoint becomes the next ambient task center, sees a " ++
  "positive outside-halo spoke bond, and is therefore deliberately excluded " ++
  "from the observable carrier.  Budget zero is stopped although its policy " ++
  "still selects task zero; budget one/radius one/volumes two-to-three give " ++
  "a common generator evaluation on the named forward-atom observable that " ++
  "is strictly positive.  No normalized row or PMF family, kernel, full joint " ++
  "generator or restriction map, arbitrary selector or guard compatibility, " ++
  "cross-budget claim, globally defined restriction-compatible generator " ++
  "family, projective process, infinite-volume law, semigroup, cadlag, Feller, " ++
  "nonexplosion, convergence, thermodynamic limit, runtime claim, or " ++
  "architecture credit is asserted."

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
