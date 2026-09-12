/-
SH06 first executable implementation link. Safe arbitrary-precision integer
code, pointwise refined to the SH01 sampler and SH05 guarded proposal.
No transformer, continuous-flow, native scientific or fixed-width runtime claim.
-/
import Foundation.Rung0_Substrate.RepeatedAssociationAdmission

namespace Foundation.Rung0.ExecutableAssociationKernel

open BoundedLocalAssociationLearning

def signZ (b : Bool) : ℤ := if b then 1 else -1

def polynomialNum (a : ℤ) : ℤ :=
  ∑ j ∈ Finset.range 13, ((Nat.factorial 12 / Nat.factorial j : ℕ) : ℤ) *
    a^j * 65536^(12-j)

def polynomialDen : ℤ := (Nat.factorial 12 : ℤ) * 65536^12

def cutoff (a : ℤ) : ℤ :=
  65536 * polynomialNum a / (polynomialDen + polynomialNum a)

def resample (a : ℤ) (u : Fin 65536) : Bool := decide ((u.val : ℤ) < cutoff a)

def lazyStep (a : ℤ) (s : Bool) (w : Innovation) : Bool :=
  if w.1 then s else resample a w.2

def replay (a : ℤ) (s : Bool) (words : List Innovation) : Bool :=
  words.foldl (lazyStep a) s

def endpoint (a : ℤ) (words : Fin 6 → Innovation) : Bool :=
  replay a true (List.ofFn words)

def alignment (c s : Bool) : Bool := c == s

def trainingArgument (k : ℤ) (c y plus : Bool) : ℤ :=
  k * signZ c + 32768 * signZ plus * signZ y

def trainingObservations (k : ℤ) (c y plus : Bool)
    (words : Fin 16384 → Fin 6 → Innovation) : Observations :=
  -- The branch argument is constant across all trials. Share its exact cutoff;
  -- the refinement below still checks against the original unshared sampler.
  let threshold := cutoff (trainingArgument k c y plus)
  fun j => alignment c ((List.ofFn (words j)).foldl
    (fun s w => if w.1 then s else decide ((w.2.val : ℤ) < threshold)) true)

def total (o : Observations) : ℤ := ∑ j, signZ (o j)

def write (k : State) (i : Cell) (m p : Observations) : State :=
  Function.update k i (k i - (total m - total p))

def train (k : State) (i : Cell) (c y : Bool) (words : TrainingWords) : State :=
  write k i (trainingObservations (k i) c y false (words false))
    (trainingObservations (k i) c y true (words true))

def guardedTrain (k : State) (i : Cell) (c y : Bool) (words : TrainingWords) : State :=
  let p := train k i c y words
  if |p i| ≤ 32768 then p else k

def predict (k : ℤ) (c : Bool) (w : Fin 6 → Innovation) : Bool :=
  endpoint (k * signZ c) w

theorem polynomial_refines (a : ℤ) :
    polynomialNum a = BoundedLocalAssociationLearning.polynomialNum a := rfl

theorem cutoff_refines (a : ℤ) :
    cutoff a = BoundedLocalAssociationLearning.cutoff a := rfl

theorem step_refines (a : ℤ) (s : Bool) (w : Innovation) :
    lazyStep a s w = BoundedLocalAssociationLearning.lazyStep a s w := rfl

theorem replay_refines (a : ℤ) (s : Bool) (w : List Innovation) :
    replay a s w = BoundedLocalAssociationLearning.replay a s w := rfl

theorem endpoint_refines (a : ℤ) (w : Fin 6 → Innovation) :
    endpoint a w = BoundedLocalAssociationLearning.endpoint a w := rfl

theorem observations_refine (k : ℤ) (c y plus : Bool)
    (w : Fin 16384 → Fin 6 → Innovation) :
    trainingObservations k c y plus w =
      BoundedLocalAssociationLearning.trainingObservations k c y plus w := rfl

theorem total_refines (o : Observations) :
    total o = BoundedLocalAssociationLearning.total o := rfl

theorem train_refines (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    train k i c y w = BoundedLocalAssociationLearning.train k i c y w := rfl

theorem guarded_refines (k : State) (i : Cell) (c y : Bool) (w : TrainingWords) :
    guardedTrain k i c y w = RepeatedAssociationAdmission.guardedTrain k i c y w := rfl

theorem predict_refines (k : ℤ) (c : Bool) (w : Fin 6 → Innovation) :
    predict k c w = BoundedLocalAssociationLearning.predict k c w := rfl

theorem initial_preserved (k : State) (hk : Initial k) (i : Cell)
    (c y : Bool) (w : TrainingWords) : Initial (guardedTrain k i c y w) := by
  rw [guarded_refines]
  exact RepeatedAssociationAdmission.initial_all_paths k hk i c y w

theorem other_preserved (k : State) (i j : Cell) (h : j ≠ i)
    (c y : Bool) (w : TrainingWords) : guardedTrain k i c y w j = k j := by
  rw [guarded_refines]
  exact RepeatedAssociationAdmission.other_coordinate k i j h c y w

theorem accepted_exact (k : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : |train k i c y w i| ≤ 32768) : guardedTrain k i c y w = train k i c y w :=
  if_pos h

theorem rejected_exact (k : State) (i : Cell) (c y : Bool) (w : TrainingWords)
    (h : ¬ |train k i c y w i| ≤ 32768) : guardedTrain k i c y w = k :=
  if_neg h

/-- Supplied observation/tape inputs, not a task truth map or an evaluator. -/
structure Input where
  cell : Cell
  cue : Bool
  outcome : Bool
  words : TrainingWords

def step (k : State) (x : Input) : State := guardedTrain k x.cell x.cue x.outcome x.words

def run (k : State) (xs : List Input) : State := xs.foldl step k

theorem run_refines (k : State) (xs : List Input) :
    run k xs = xs.foldl (fun s x =>
      RepeatedAssociationAdmission.guardedTrain s x.cell x.cue x.outcome x.words) k := rfl

theorem run_initial (xs : List Input) (k : State) (hk : Initial k) :
    Initial (run k xs) := by
  induction xs generalizing k with
  | nil => exact hk
  | cons x xs ih =>
    exact ih (step k x) (initial_preserved k hk x.cell x.cue x.outcome x.words)

/-- Ordered SH05 offset coordinates. Logical integers, not byte storage. -/
abbrev Wire := ℤ × ℤ

def encode (k : State) : Wire := (k 0 + 32768, k 1 + 32768)

def ValidWire (w : Wire) : Prop :=
  0 ≤ w.1 ∧ w.1 ≤ 65536 ∧ 0 ≤ w.2 ∧ w.2 ≤ 65536

instance (w : Wire) : Decidable (ValidWire w) := inferInstanceAs
  (Decidable (0 ≤ w.1 ∧ w.1 ≤ 65536 ∧ 0 ≤ w.2 ∧ w.2 ≤ 65536))

def wireState (w : Wire) : State :=
  fun i => (if i = 0 then w.1 else w.2) - 32768

def decodeWire (w : Wire) : Option State :=
  if ValidWire w then some (wireState w) else none

theorem decode_accepts_iff (w : Wire) : decodeWire w ≠ none ↔ ValidWire w := by
  by_cases h : ValidWire w <;> simp [decodeWire, h]

theorem encode_refines_pack (k : State) (hk : Initial k) :
    encode k = (Int.ofNat (RepeatedAssociationAdmission.pack k hk 0).val,
      Int.ofNat (RepeatedAssociationAdmission.pack k hk 1).val) := by
  have h0 := abs_le.mp (hk 0)
  have h1 := abs_le.mp (hk 1)
  simp only [encode, RepeatedAssociationAdmission.pack, Int.ofNat_eq_coe]
  congr 1 <;> omega

theorem decode_refines_unpack (s : RepeatedAssociationAdmission.Stored) :
    decodeWire (Int.ofNat (s 0).val, Int.ofNat (s 1).val) =
      some (RepeatedAssociationAdmission.unpack s) := by
  have h0 := (s 0).isLt
  have h1 := (s 1).isLt
  have hv : ValidWire (Int.ofNat (s 0).val, Int.ofNat (s 1).val) := by
    simp only [ValidWire, Int.ofNat_eq_coe]
    omega
  simp only [decodeWire, if_pos hv]
  congr 1
  funext i
  fin_cases i <;> simp [wireState, RepeatedAssociationAdmission.unpack]

theorem decode_encode (k : State) (hk : Initial k) : decodeWire (encode k) = some k := by
  rw [encode_refines_pack k hk, decode_refines_unpack,
    RepeatedAssociationAdmission.unpack_pack]

theorem decoded_initial (w : Wire) (k : State) (h : decodeWire w = some k) :
    Initial k := by
  by_cases hv : ValidWire w
  · simp only [decodeWire, if_pos hv, Option.some.injEq] at h
    subst k
    intro i
    rcases hv with ⟨h0, h1, h2, h3⟩
    fin_cases i <;> simp only [wireState, Fin.isValue, ↓reduceIte, Fin.reduceEq] <;>
      apply abs_le.mpr <;> constructor <;> omega
  · simp [decodeWire, hv] at h

end Foundation.Rung0.ExecutableAssociationKernel
