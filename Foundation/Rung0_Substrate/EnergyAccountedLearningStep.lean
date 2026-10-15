/-
Rung 0 scratch — typed finite energy/work accounting for a physical Nursery step.

Every ledger entry is an externally supplied measured or bounded quantity at a frozen system
boundary.  The theorems below perform exact accounting only; they do not identify mathematical
norms with joules, heat, free energy, entropy production, or a Landauer minimum.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.RegularizedProtectedInnovation

namespace Foundation.Rung0.PhysicalNursery

open Foundation.Meta
open scoped BigOperators

/-- Explicit energy ledger for one physical learning transaction. -/
structure LearningEnergyLedger where
  actuation : ℝ
  sensing : ℝ
  computation : ℝ
  storage : ℝ
  dissipation : ℝ
  calibration : ℝ
  rollback : ℝ
  recovery : ℝ
  nonnegative :
    0 ≤ actuation ∧ 0 ≤ sensing ∧ 0 ≤ computation ∧ 0 ≤ storage ∧
      0 ≤ dissipation ∧ 0 ≤ calibration ∧ 0 ≤ rollback ∧ 0 ≤ recovery

def LearningEnergyLedger.total (ledger : LearningEnergyLedger) : ℝ :=
  ledger.actuation + ledger.sensing + ledger.computation + ledger.storage +
    ledger.dissipation + ledger.calibration + ledger.rollback + ledger.recovery

theorem LearningEnergyLedger.total_nonnegative (ledger : LearningEnergyLedger) :
    0 ≤ ledger.total := by
  rcases ledger.nonnegative with ⟨ha, hs, hc, hst, hd, hcal, hr, hrec⟩
  unfold LearningEnergyLedger.total
  positivity

/-- A one-step wall-boundary energy receipt. -/
structure EnergyAccountedStep where
  ledger : LearningEnergyLedger
  budget : ℝ
  budget_nonnegative : 0 ≤ budget
  withinBudget : ledger.total ≤ budget

/-- Accumulated finite-horizon work at the same frozen accounting boundary. -/
def accumulatedWork (work : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑ n ∈ Finset.range N, work n

/-- The finite sum of state-energy increments telescopes exactly. -/
theorem energyChange_eq_sum_increments
    {S : Type*} (energy : S → ℝ) (run : ℕ → S) (N : ℕ) :
    energy (run N) - energy (run 0) =
      ∑ n ∈ Finset.range N, (energy (run (n + 1)) - energy (run n)) := by
  induction N with
  | zero => simp
  | succ N ih =>
      rw [Finset.sum_range_succ, ← ih]
      ring

/-- Per-step energy increments bounded by the declared ledger imply a finite accumulated bound. -/
theorem energyChange_le_accumulatedLedger
    {S : Type*} (energy : S → ℝ) (run : ℕ → S)
    (ledger : ℕ → LearningEnergyLedger) (N : ℕ)
    (hstep : ∀ n < N,
      energy (run (n + 1)) - energy (run n) ≤ (ledger n).total) :
    energy (run N) - energy (run 0) ≤
      accumulatedWork (fun n => (ledger n).total) N := by
  rw [energyChange_eq_sum_increments energy run N]
  unfold accumulatedWork
  exact Finset.sum_le_sum fun n hn => hstep n (Finset.mem_range.mp hn)

/-- Per-step budget receipts compose additively over a finite experiment. -/
theorem accumulatedLedger_le_accumulatedBudget
    (receipt : ℕ → EnergyAccountedStep) (N : ℕ) :
    accumulatedWork (fun n => (receipt n).ledger.total) N ≤
      accumulatedWork (fun n => (receipt n).budget) N := by
  unfold accumulatedWork
  exact Finset.sum_le_sum fun n _ => (receipt n).withinBudget

/-- A physical-work overhead bound accumulates additively; correlations or stochastic
cancellation are neither assumed nor claimed. -/
theorem accumulatedPhysicalWork_le_ideal_add_bridge
    (idealWork physicalWork bridgeWork : ℕ → ℝ) (N : ℕ)
    (hstep : ∀ n < N, physicalWork n ≤ idealWork n + bridgeWork n) :
    accumulatedWork physicalWork N ≤
      accumulatedWork idealWork N + accumulatedWork bridgeWork N := by
  unfold accumulatedWork
  calc
    ∑ n ∈ Finset.range N, physicalWork n ≤
        ∑ n ∈ Finset.range N, (idealWork n + bridgeWork n) :=
      Finset.sum_le_sum fun n hn => hstep n (Finset.mem_range.mp hn)
    _ = (∑ n ∈ Finset.range N, idealWork n) +
          ∑ n ∈ Finset.range N, bridgeWork n := Finset.sum_add_distrib

/-! ## Bounded theorem-graph surface -/

def node_energyChange_le_accumulatedLedger : NodeMeta :=
  { decl := ``energyChange_le_accumulatedLedger
    rung := 0
    kind := .proven
    root := .controller
    imports := ["receipt: PhysicalNursery.LearningEnergyLedger"]
    title := "FINITE ENERGY LEDGER BOUND: supplied per-step state-energy bounds telescope beneath accumulated declared ledger totals; entries are abstract accounting values, not heat, free energy, entropy, or Landauer cost"
    paper := "EnergyAccountedLearningStep.lean; frozen-boundary accounting only" }

end Foundation.Rung0.PhysicalNursery
