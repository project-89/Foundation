/-
Rung 0 (substrate) — LEARNING-LAW INTAKE CANDIDATE (A): THE NULL-BROADCAST THEOREM.

THE STATEMENT. On an XY/Kuramoto substrate the eligibility trace of a bond is EXACTLY ANTISYMMETRIC in
(i,j) — it is built by a leaky recursion from the bond torque `f_ij = sin(θ_i − θ_j) = −f_ji` — while the
trainable couplings (S, a) live in the SYMMETRIC subspace. A three-factor update `Δp_ij = L_ij · e_ij`
gated by a BOND-SYMMETRIC learning signal `L_ij = L_ji` (in particular a global scalar reward broadcast,
the dopamine-like / neuromodulatory channel) is therefore itself antisymmetric, and its projection onto
the trainable symmetric subspace is IDENTICALLY ZERO — not small, not noisy: zero. A scalar broadcast
carries zero information to a symmetric coupling on this substrate; error delivery must be per-site and
DIFFERENCED ACROSS THE BOND.

WHY / LOAD-BEARING STEP. `symUpdate_broadcast_null` (and its scalar specialisation
`symUpdate_globalScalar_null`) — the ZERO PROJECTION. The decomposition of a matrix into symmetric +
antisymmetric parts, and the antisymmetry of the product itself, are NOT the claim; they are the setup.
The trap avoided in the other direction is VACUITY: a theorem that only says "some signals are killed"
would be worthless if ALL signals were killed. `symUpdate_differenced_active` supplies the complement —
a per-site differenced (bond-ANTIsymmetric) signal `L_ij = δ_i − δ_j` provably has NONZERO symmetric
part on a witness — so the theorem separates the two error-delivery channels rather than trivialising
both. The antisymmetry hypothesis is itself DERIVED, not assumed: `eligibility_antisym` proves it by
induction over the leaky trace recursion from `xyDrive_antisym`.

SCOPE — what this node does NOT claim. It is pure linear algebra over the substrate's bond-index
structure plus the exact antisymmetry of the XY drive. It says NOTHING about whether the surviving
(differenced) learning signal yields a useful descent direction, about the alignment of the trace law
with the exact gradient (measured, not proven: cos_S = +0.344), or about the truncation error of the
diagonal/leak approximation to the forward (RTRL) factorization. Those are separate, open.

Source: `TRACE_LAW_DERIVATION_2026-07-20.md` §2.1–§2.3, §4.2 and `TRACE_LAW_RESULTS_2026-07-20.md`
verdict (c) (numerically verified there at `max|e + eᵀ| = 0.00e+00`, symmetrized update norm exactly 0).
Companion intake doc: `LEARNING_LAW_LEAN_INTAKE_2026-07-20.md`.
HONEST STATUS: `proven` (kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.Cancellation

namespace Foundation.Rung0
open Foundation.Meta

/-- A bond array is *bond-antisymmetric* when swapping the endpoints flips the sign. -/
def BondAntisym {n : ℕ} (X : Fin n → Fin n → ℝ) : Prop := ∀ i j, X j i = -X i j

/-- A bond array is *bond-symmetric* when it is invariant under swapping the endpoints. The trainable
couplings `S`, `a` of the substrate live here, and so does any global scalar broadcast. -/
def BondSym {n : ℕ} (X : Fin n → Fin n → ℝ) : Prop := ∀ i j, X j i = X i j

-- The projection onto the symmetric subspace — the only physically realisable part of an update to a
-- symmetric coupling — is the FROZEN `Foundation.Rung0.symPart` from `Cancellation.lean`, REUSED here
-- (not redefined): `symPart K i j = (K i j + K j i)/2`. This makes the vendored Cancellation import a
-- load-bearing dependency edge.

/-! ### The drive and the trace are antisymmetric (derived, not assumed). -/

/-- The XY/Kuramoto bond torque `f_ij = sin(θ_i − θ_j)` is bond-antisymmetric. -/
theorem xyDrive_antisym {n : ℕ} (θ : Fin n → ℝ) :
    BondAntisym (fun i j => Real.sin (θ i - θ j)) := by
  intro i j
  simpa using Real.sin_neg (θ i - θ j) ▸ congrArg Real.sin (neg_sub (θ i) (θ j)).symm

/-- The gated drive `f^a_ij = exp(β(cos(θ_i−θ_j) − 1))·sin(θ_i−θ_j)` is also bond-antisymmetric: the
gate is an even function of the phase difference, the torque is odd. -/
theorem xyGatedDrive_antisym {n : ℕ} (β : ℝ) (θ : Fin n → ℝ) :
    BondAntisym (fun i j =>
      Real.exp (β * (Real.cos (θ i - θ j) - 1)) * Real.sin (θ i - θ j)) := by
  intro i j
  have hc : Real.cos (θ j - θ i) = Real.cos (θ i - θ j) := by
    rw [← neg_sub (θ i) (θ j), Real.cos_neg]
  have hs : Real.sin (θ j - θ i) = -Real.sin (θ i - θ j) := by
    rw [← neg_sub (θ i) (θ j), Real.sin_neg]
  simp only [hc, hs]
  ring

/-- The eligibility trace: the leaky (diagonal-truncated forward/RTRL) recursion
`e(t+1) = κ·e(t) + (−η)·f(t)`, `e(0) = 0`. -/
noncomputable def eligibility {n : ℕ} (κ η : ℝ) (f : ℕ → Fin n → Fin n → ℝ) : ℕ → Fin n → Fin n → ℝ
  | 0 => fun _ _ => 0
  | t + 1 => fun i j => κ * eligibility κ η f t i j + (-η) * f t i j

/-- **The trace inherits the drive's antisymmetry, at every time.** Induction over the recursion:
antisymmetry is preserved by the scalar leak and by adding an antisymmetric drive. -/
theorem eligibility_antisym {n : ℕ} (κ η : ℝ) (f : ℕ → Fin n → Fin n → ℝ)
    (hf : ∀ t, BondAntisym (f t)) : ∀ t, BondAntisym (eligibility κ η f t) := by
  intro t
  induction t with
  | zero => intro i j; simp [eligibility]
  | succ t ih =>
      intro i j
      simp only [eligibility]
      rw [ih i j, hf t i j]
      ring

/-! ### The null-broadcast theorem. -/

/-- A bond-antisymmetric array has zero symmetric part. (Setup, not the claim.) -/
theorem symPart_eq_zero_of_antisym {n : ℕ} {X : Fin n → Fin n → ℝ} (hX : BondAntisym X) :
    symPart X = fun _ _ => 0 := by
  funext i j
  simp only [symPart, hX i j]
  ring

/-- **THE LOAD-BEARING THEOREM (null broadcast).** If the eligibility trace `e` is bond-antisymmetric
and the learning signal `L` is bond-symmetric, then the three-factor update `Δ_ij = L_ij · e_ij` has
IDENTICALLY ZERO projection onto the trainable symmetric subspace — for EVERY such `L` and `e`, with no
smallness or genericity hypothesis, and in particular however large `e` is. -/
theorem symUpdate_broadcast_null {n : ℕ} {e L : Fin n → Fin n → ℝ}
    (he : BondAntisym e) (hL : BondSym L) :
    symPart (fun i j => L i j * e i j) = fun _ _ => 0 := by
  refine symPart_eq_zero_of_antisym ?_
  intro i j
  simp only [hL i j, he i j]
  ring

/-- **Scalar-broadcast specialisation (the dopamine-like / neuromodulatory channel).** A single global
reward scalar `r` per example delivers zero symmetric update, whatever the trace. -/
theorem symUpdate_globalScalar_null {n : ℕ} {e : Fin n → Fin n → ℝ} (he : BondAntisym e) (r : ℝ) :
    symPart (fun i j => r * e i j) = fun _ _ => 0 :=
  symUpdate_broadcast_null he (fun _ _ => rfl)

/-- **End-to-end substrate instance.** Composed with the derivation: the trace built by the leaky
recursion from the XY torque, gated by a global scalar, is null on the symmetric couplings. -/
theorem traceLaw_globalScalar_null {n : ℕ} (κ η r : ℝ) (θ : ℕ → Fin n → ℝ) (T : ℕ) :
    symPart (fun i j => r * eligibility κ η (fun t i j => Real.sin (θ t i - θ t j)) T i j)
      = fun _ _ => 0 :=
  symUpdate_globalScalar_null
    (eligibility_antisym κ η _ (fun t => xyDrive_antisym (θ t)) T) r

/-! ### The complement: the differenced (per-site) channel is NOT null. -/

/-- **Non-vacuity / the surviving channel.** A per-site error DIFFERENCED ACROSS THE BOND,
`L_ij = δ_i − δ_j` (bond-ANTIsymmetric), gates the antisymmetric trace into a genuinely nonzero
symmetric update. Witness on `Fin 2`: `δ = (1,0)`, `e_01 = 1 = −e_10`, giving `symPart Δ 0 1 = 1`.
Without this leg the null theorem would be an artefact of killing all signals. -/
theorem symUpdate_differenced_active :
    ∃ (δ : Fin 2 → ℝ) (e : Fin 2 → Fin 2 → ℝ), BondAntisym e ∧
      symPart (fun i j => (δ i - δ j) * e i j) ≠ fun _ _ => 0 := by
  refine ⟨![1, 0], ![![0, 1], ![-1, 0]], ?_, ?_⟩
  · intro i j; fin_cases i <;> fin_cases j <;> norm_num
  · intro h
    have := congrFun (congrFun h 0) 1
    norm_num [symPart] at this

/-! ### ROOTING TO THE ACTUAL SUBSTRATE FORCE (`kuramotoGrad`). -/

-- The null-broadcast theorem above lives at the level of the symmetric-subspace PROJECTION (`symPart`).
-- We now root it to the ACTUAL Kuramoto force `kuramotoGrad` (Kuramoto.lean): the substrate's force reads
-- ONLY the symmetric part of a coupling (`kuramotoGrad_eq_symPart`, Cancellation.lean, itself rooted in
-- `kuramotoGrad`), so a broadcast update whose symmetric projection is null exerts LITERALLY ZERO FORCE
-- on the oscillators — not merely "no symmetric-subspace component". This turns the linear-algebra null
-- result into a statement about the real phase dynamics `φ̇ = −kuramotoGrad`.

/-- **NULL BROADCAST ⇒ ZERO SUBSTRATE FORCE (rooted).** A three-factor update `Δ_ij = L_ij · e_ij` with an
antisymmetric trace `e` and a bond-symmetric (in particular global-scalar) learning signal `L`, viewed as
a coupling, exerts IDENTICALLY ZERO Kuramoto force: `kuramotoGrad Δ φ = 0` at every configuration `φ`.
Load-bearing chain: the force sees only `symPart Δ` (`kuramotoGrad_eq_symPart`), and `symPart Δ = 0`
(`symUpdate_broadcast_null`). So the "global scalar is inert" statement is about the ACTUAL substrate
`kuramotoGrad`, not just its symmetric-subspace projection. -/
theorem broadcast_kuramotoGrad_null {n : ℕ} {e L : Fin n → Fin n → ℝ}
    (he : BondAntisym e) (hL : BondSym L) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad (fun i j => L i j * e i j) φ = 0 := by
  rw [kuramotoGrad_eq_symPart, symUpdate_broadcast_null he hL]
  simp [kuramotoGrad]

/-- **Scalar-broadcast force nullity (the neuromodulatory channel exerts no force).** A single global
reward scalar `r` gating any antisymmetric trace, as a coupling, exerts zero Kuramoto force. -/
theorem broadcast_globalScalar_kuramotoGrad_null {n : ℕ} {e : Fin n → Fin n → ℝ}
    (he : BondAntisym e) (r : ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad (fun i j => r * e i j) φ = 0 :=
  broadcast_kuramotoGrad_null he (fun _ _ => rfl) φ

/-- **End-to-end substrate force nullity (rooted, hypothesis DERIVED).** The eligibility trace built by
the leaky recursion from the XY torque `sin(θ_i−θ_j)` (whose antisymmetry is DERIVED, not assumed —
`eligibility_antisym` ∘ `xyDrive_antisym`), gated by a global scalar, exerts ZERO Kuramoto force on the
oscillators. This is the null-broadcast law stated on the real phase dynamics `φ̇ = −kuramotoGrad`. -/
theorem traceLaw_globalScalar_kuramotoGrad_null {n : ℕ} (κ η r : ℝ) (θ : ℕ → Fin n → ℝ) (T : ℕ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad
        (fun i j => r * eligibility κ η (fun t i j => Real.sin (θ t i - θ t j)) T i j) φ = 0 :=
  broadcast_globalScalar_kuramotoGrad_null
    (eligibility_antisym κ η _ (fun t => xyDrive_antisym (θ t)) T) r φ

/-- Registry record. -/
def node_symUpdate_broadcast_null : NodeMeta :=
  { decl := ``symUpdate_broadcast_null, rung := 0, kind := .proven, root := .mathematics,
    title := "NULL-BROADCAST: eligibility antisymmetric in (i,j) + bond-symmetric (in particular global-scalar) learning signal ⇒ the projection of the three-factor update onto the SYMMETRIC trainable couplings is IDENTICALLY ZERO (the zero projection is the claim, not the sym/antisym decomposition)",
    paper := "TRACE_LAW_DERIVATION_2026-07-20.md §2.1/§4.2; TRACE_LAW_RESULTS_2026-07-20.md verdict (c)" }

def node_symUpdate_differenced_active : NodeMeta :=
  { decl := ``symUpdate_differenced_active, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-VACUITY COMPLEMENT: a per-site error DIFFERENCED across the bond (L_ij = δ_i − δ_j) has NONZERO symmetric part — the null theorem separates the two error-delivery channels rather than killing both",
    paper := "TRACE_LAW_RESULTS_2026-07-20.md verdict (c)" }

def node_eligibility_antisym : NodeMeta :=
  { decl := ``eligibility_antisym, rung := 0, kind := .proven, root := .mathematics,
    title := "The leaky eligibility recursion e(t+1)=κe(t)−ηf(t) preserves bond-antisymmetry at every time — the null theorem's hypothesis is DERIVED from the XY torque, not assumed",
    paper := "TRACE_LAW_DERIVATION_2026-07-20.md §2.2" }

def node_broadcast_kuramotoGrad_null : NodeMeta :=
  { decl := ``broadcast_kuramotoGrad_null, rung := 0, kind := .proven, root := .rooted,
    title := "NULL BROADCAST ⇒ ZERO SUBSTRATE FORCE (rooted to kuramotoGrad): a bond-symmetric-gated antisymmetric-trace update exerts IDENTICALLY ZERO Kuramoto force kuramotoGrad Δ φ = 0 — via kuramotoGrad_eq_symPart (force sees only symPart) + symUpdate_broadcast_null (symPart = 0); the null result on the REAL phase dynamics φ̇=−kuramotoGrad, not just the symmetric-subspace projection",
    paper := "roots symUpdate_broadcast_null on kuramotoGrad via Cancellation.kuramotoGrad_eq_symPart; TRACE_LAW_DERIVATION_2026-07-20.md §2.1/§4.2" }

def node_traceLaw_globalScalar_kuramotoGrad_null : NodeMeta :=
  { decl := ``traceLaw_globalScalar_kuramotoGrad_null, rung := 0, kind := .proven, root := .rooted,
    title := "END-TO-END SUBSTRATE FORCE NULLITY (rooted): the XY-torque eligibility trace (antisymmetry DERIVED via eligibility_antisym∘xyDrive_antisym), gated by a global scalar, exerts ZERO Kuramoto force on the oscillators",
    paper := "eligibility_antisym + broadcast_kuramotoGrad_null; TRACE_LAW_RESULTS_2026-07-20.md verdict (c)" }

end Foundation.Rung0
