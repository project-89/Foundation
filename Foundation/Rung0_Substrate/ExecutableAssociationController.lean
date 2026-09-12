/- SH06: executable measured port, SH05 controller and logical checkpoint.
The external measurement error is a premise, not a Float.sin certificate.
Pure sequential state transitions are not OS isolation or unforgeable custody. -/
import Foundation.Rung0_Substrate.ExecutableAssociationKernel
import Foundation.Rung0_Substrate.ContinualAssociationControls

namespace Foundation.Rung0.ExecutableAssociationController

open BoundedLocalAssociationLearning

namespace E
export ExecutableAssociationKernel (alignment predict train guardedTrain)
end E
namespace C
export ContinualAssociationControls (Control)
end C

/-- A bounded signed sine sample, offset by 65536. -/
abbrev Sample := Fin 131073

noncomputable def measured (q : Sample) : ℝ := ((q.val : ℝ) - 65536) / 65536

def sense (q : Sample) : Option Cell :=
  if q.val < 49152 then some 0 else if 81920 < q.val then some 1 else none

theorem sense_measured_cue (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (q : Sample)
    (hq : |measured q - (NoisyOscillatorCueReadout.cue i e).phase.sin| ≤ 1/16) :
    sense q = some i := by
  have hm := NoisyOscillatorCueReadout.selection_margin i e he
  have h := abs_le.mp hq
  fin_cases i
  · norm_num [NoisyOscillatorCueReadout.margin] at hm
    have ht : q.val < 49152 := by
      have hr : (q.val : ℝ) < 49152 := by
        dsimp [measured] at h
        linarith
      exact_mod_cast hr
    simp only [sense, if_pos ht]
    rfl
  · norm_num [NoisyOscillatorCueReadout.margin] at hm
    have ht : 81920 < q.val := by
      have hr : (81920 : ℝ) < q.val := by
        dsimp [measured] at h
        linarith
      exact_mod_cast hr
    have hn : ¬ q.val < 49152 := by omega
    simp only [sense, if_neg hn, if_pos ht]
    rfl

theorem sense_refines (i : Cell) (e : ℝ) (he : |e| ≤ 1/16) (q : Sample)
    (hq : |measured q - (NoisyOscillatorCueReadout.cue i e).phase.sin| ≤ 1/16) :
    sense q = NoisyOscillatorCueReadout.sense (NoisyOscillatorCueReadout.cue i e) := by
  rw [sense_measured_cue i e he q hq, NoisyOscillatorCueReadout.sense_cue i e he]

def read (k : State) (q : Sample) (c : Bool) (w : Fin 6 → Innovation) : Option Bool :=
  match sense q with
  | none => none
  | some i => some (E.alignment c (E.predict (k i) c w))

theorem read_refines (k : State) (i : Cell) (e : ℝ) (he : |e| ≤ 1/16)
    (q : Sample) (hq : |measured q - (NoisyOscillatorCueReadout.cue i e).phase.sin| ≤ 1/16)
    (c : Bool) (w : Fin 6 → Innovation) :
    read k q c w = NoisyOscillatorCueReadout.read k (NoisyOscillatorCueReadout.cue i e) c w := by
  rw [NoisyOscillatorCueReadout.read_refines k i e he]
  simp only [read, sense_measured_cue i e he q hq,
    ObservedSuccessorAssociationLearning.readSuccessor,
    ObservedSuccessorAssociationLearning.address_symbol]
  rfl

def emptyControl : C.Control := {}

/-- Low-level functional grant, not an externally trusted authority token. -/
def grant (port : Option Cell) (prediction : Option Bool) (outcome : Bool) : C.Control :=
  match port, prediction with
  | some i, some p =>
    if i = 0 ∧ p ≠ outcome then
      { decoded := some i, prediction := some p, observed := some outcome,
        permitted := true, remaining := 8 }
    else emptyControl
  | _, _ => emptyControl

theorem grant_refines (i : Cell) (e : ℝ) (he : |e| ≤ 1/16)
    (q : Sample) (hq : |measured q - (NoisyOscillatorCueReadout.cue i e).phase.sin| ≤ 1/16)
    (p : Option Bool) (y : Bool) :
    grant (sense q) p y =
      ContinualAssociationControls.grant (NoisyOscillatorCueReadout.cue i e) p y := by
  rw [sense_refines i e he q hq]
  rfl

def tick (k : State) (c : C.Control) (w : TrainingWords) : State × C.Control :=
  if c.permitted ∧ 0 < c.remaining.val then
    match c.decoded, c.observed with
    | some i, some y =>
      if i = 0 then
        let flag := decide (32768 < |E.train k i false (E.alignment y false) w i|)
        let next : C.Control := if c.remaining.val = 1 then { saturation := flag }
          else { c with remaining := ⟨c.remaining.val-1, by have h := c.remaining.isLt; omega⟩,
                        saturation := flag }
        (E.guardedTrain k i false (E.alignment y false) w, next)
      else (k, emptyControl)
    | _, _ => (k, emptyControl)
  else (k, emptyControl)

/-- Force the two current coordinates before retaining another transition. -/
@[noinline] def materialize (k : State) : ℤ × ℤ := (k 0, k 1)

def expand (p : ℤ × ℤ) : State := fun i => if i = 0 then p.1 else p.2

theorem expand_materialize (k : State) : expand (materialize k) = k := by
  funext i
  fin_cases i <;> rfl

def series : (n : Nat) → State → C.Control → ContinualAssociationLineage.Tape n → State × C.Control
  | 0, k, c, _ => (k, c)
  | n+1, k, c, w =>
    let next := tick k c w.1
    series n (expand (materialize next.1)) next.2 w.2

theorem tick_refines (k : State) (c : C.Control) (w : TrainingWords) :
    tick k c w = ContinualAssociationControls.writeTick k c w := rfl

theorem series_refines (n : Nat) (k : State) (c : C.Control)
    (w : ContinualAssociationLineage.Tape n) :
    series n k c w = ContinualAssociationControls.writeSeries n k c w := by
  induction n generalizing k c with
  | zero => rfl
  | succ n ih =>
    simp only [series, expand_materialize, ContinualAssociationControls.writeSeries, tick_refines]
    exact ih _ _ w.2

theorem tick_initial (k : State) (hk : Initial k) (c : C.Control) (w : TrainingWords) :
    Initial (tick k c w).1 := ContinualAssociationControls.tick_initial k hk c w

theorem tick_protected (k : State) (c : C.Control) (w : TrainingWords) :
    (tick k c w).1 1 = k 1 := ContinualAssociationControls.tick_B_exact k c w

theorem series_initial (n : Nat) (k : State) (hk : Initial k) (c : C.Control)
    (w : ContinualAssociationLineage.Tape n) : Initial (series n k c w).1 := by
  rw [series_refines]
  exact ContinualAssociationControls.series_initial n k hk c w

theorem series_protected (n : Nat) (k : State) (c : C.Control)
    (w : ContinualAssociationLineage.Tape n) : (series n k c w).1 1 = k 1 := by
  rw [series_refines]
  exact ContinualAssociationControls.series_B_exact n k c w

theorem eight_consumes (k : State) (y : Bool) (w : ContinualAssociationLineage.Tape 8) :
    let s := series 8 k (grant (some 0) (some (!y)) y) w
    s.2.permitted = false ∧ s.2.remaining = 0 ∧ s.2.decoded = none ∧
      s.2.observed = none ∧ s.2.prediction = none := by
  have hg : grant (some 0) (some (!y)) y = ContinualAssociationControls.fullPermission y := by
    cases y <;> rfl
  dsimp only
  rw [hg, series_refines]
  exact ContinualAssociationControls.permission_consumed k y w

structure Runtime where
  memory : State
  pending : Option (Cell × Bool)
  control : C.Control

def fresh (k : State) : Runtime := ⟨k, none, emptyControl⟩

def busy (s : Runtime) : Bool := s.pending.isSome || s.control.permitted

/-- No externally supplied prediction, truth map, outcome or task index. -/
def query (s : Runtime) (q : Sample) (c : Bool) (w : Fin 6 → Innovation) : Runtime × Option Bool :=
  if busy s then (s, none) else
    match sense q with
    | none => (s, none)
    | some i =>
      let p := E.alignment c (E.predict (s.memory i) c w)
      ({s with pending := some (i, p)}, some p)

def observe (s : Runtime) (y : Bool) : Runtime :=
  match s.pending with
  | none => s
  | some (i, p) => {s with pending := none, control := grant (some i) (some p) y}

def advance (s : Runtime) (w : TrainingWords) : Runtime :=
  let t := tick s.memory s.control w
  {s with memory := t.1, control := t.2}

theorem query_memory (s : Runtime) (q : Sample) (c : Bool) (w : Fin 6 → Innovation) :
    (query s q c w).1.memory = s.memory := by
  unfold query
  split
  · rfl
  · split <;> rfl

theorem query_refused (s : Runtime) (h : busy s = true) (q : Sample) (c : Bool)
    (w : Fin 6 → Innovation) : query s q c w = (s, none) := by simp [query, h]

theorem query_own_latch (s : Runtime) (h : busy s = false) (q : Sample)
    (i : Cell) (hi : sense q = some i) (c : Bool) (w : Fin 6 → Innovation) :
    query s q c w =
      ({s with pending := some (i, E.alignment c (E.predict (s.memory i) c w))},
        some (E.alignment c (E.predict (s.memory i) c w))) := by simp [query, h, hi]

theorem query_output (s : Runtime) (h : busy s = false) (q : Sample) (c : Bool)
    (w : Fin 6 → Innovation) : (query s q c w).2 = read s.memory q c w := by
  simp only [query, read, h, Bool.false_eq_true, ↓reduceIte]
  cases sense q <;> rfl

theorem observe_memory (s : Runtime) (y : Bool) : (observe s y).memory = s.memory := by
  unfold observe
  split <;> rfl

theorem observe_consumes (s : Runtime) (y : Bool) : (observe s y).pending = none := by
  cases h : s.pending with
  | none => simp [observe, h]
  | some p => cases p; simp [observe, h]

theorem observe_absent (s : Runtime) (h : s.pending = none) (y : Bool) : observe s y = s := by
  simp [observe, h]

theorem observe_once (s : Runtime) (y z : Bool) : observe (observe s y) z = observe s y :=
  observe_absent _ (observe_consumes s y) z

theorem query_observe_grant (s : Runtime) (h : busy s = false) (q : Sample)
    (i : Cell) (hi : sense q = some i) (c : Bool) (w : Fin 6 → Innovation) (y : Bool) :
    (observe (query s q c w).1 y).control =
      grant (some i) (some (E.alignment c (E.predict (s.memory i) c w))) y := by
  rw [query_own_latch s h q i hi c w]
  rfl

theorem advance_initial (s : Runtime) (h : Initial s.memory) (w : TrainingWords) :
    Initial (advance s w).memory := tick_initial s.memory h s.control w

theorem advance_protected (s : Runtime) (w : TrainingWords) :
    (advance s w).memory 1 = s.memory 1 := tick_protected s.memory s.control w

/-- Exactly SH05's logical 34-bit wire. Not bytes or an OS checkpoint. -/
abbrev Wire := Fin (2^34)

def pack (k : State) (hk : Initial k) : RepeatedAssociationAdmission.Stored := fun i =>
  ⟨(k i + 32768).toNat, by have h := abs_le.mp (hk i); omega⟩

def unpack (s : RepeatedAssociationAdmission.Stored) : State := fun i => (s i : Nat) - (32768 : ℤ)

def encodeStored (s : RepeatedAssociationAdmission.Stored) : Wire :=
  ⟨(s 0 : Nat)*131072+(s 1 : Nat), by
    have h0 := (s 0).isLt
    have h1 := (s 1).isLt
    norm_num
    omega⟩

def decodeWire (w : Wire) : Option RepeatedAssociationAdmission.Stored :=
  if h : w.val/131072 < 65537 ∧ w.val%131072 < 65537 then
    some (fun i => if i = 0 then ⟨w.val/131072,h.1⟩ else ⟨w.val%131072,h.2⟩)
  else none

def checkpoint (k : State) (hk : Initial k) : Wire := encodeStored (pack k hk)

def restart (k : State) (hk : Initial k) : Option Runtime :=
  (decodeWire (checkpoint k hk)).map (fun p => fresh (unpack p))

theorem pack_refines (k : State) (hk : Initial k) :
    pack k hk = RepeatedAssociationAdmission.pack k hk := rfl

theorem unpack_refines (s : RepeatedAssociationAdmission.Stored) :
    unpack s = RepeatedAssociationAdmission.unpack s := rfl

theorem encode_refines (s : RepeatedAssociationAdmission.Stored) :
    encodeStored s = ContinualAssociationControls.encodeStored s := rfl

theorem decode_refines (w : Wire) : decodeWire w = ContinualAssociationControls.decodeWire w := rfl

theorem decode_accepts_iff (w : Wire) :
    (decodeWire w).isSome = true ↔ w.val/131072 < 65537 ∧ w.val%131072 < 65537 := by
  unfold decodeWire
  split <;> simp_all

theorem wire_round_trip (s : RepeatedAssociationAdmission.Stored) :
    decodeWire (encodeStored s) = some s := ContinualAssociationControls.wire_round_trip s

theorem restart_exact (k : State) (hk : Initial k) : restart k hk = some (fresh k) := by
  simp only [restart, checkpoint, wire_round_trip, Option.map_some]
  rw [pack_refines, unpack_refines, RepeatedAssociationAdmission.unpack_pack]

theorem restart_clears (k : State) (hk : Initial k) :
    (restart k hk).map (fun s => (s.pending, s.control)) = some (none, emptyControl) := by
  rw [restart_exact]
  rfl

end Foundation.Rung0.ExecutableAssociationController
