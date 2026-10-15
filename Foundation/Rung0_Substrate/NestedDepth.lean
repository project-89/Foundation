/-
Rung 0 (substrate) — NESTED PLM DEPTH (NPD) as a kernel object: the coherence-gated,
connected-component, recursive coarse-graining depth of a finite graph.

WHY NPD IS CENTRAL (2026-07-07 reframe). NPD counts the nested spectral/coherence tiers the
coupling structure carries — how many levels of clusters-within-clusters the substrate holds.
Every routing verdict to date ran on FLAT substrates (NPD≈1–2), and d′≈1.0 IS the statement
"one distinguishable mode-class"; a deep-NPD substrate has a TREE of distinguishable basins — a
native hierarchical ADDRESS SPACE (the missing pattern-separation / dentate-gyrus function)
arising from STRUCTURE, not from an encoder. This file makes NPD a real Lean object with the
basic theorems that qualify it as one: termination, the split characterisation, τ-monotonicity,
the disjoint-union split, and the trivial bounds.

SAME-OBJECT DISCIPLINE (the kernel object matches the INSTRUMENT, not an idealised cousin).
The instrument is `compute_NPD_canon` (coherence_lattice/metrics/canon_metrics.py:291), Def 1.7.
Read verbatim, at each level it:
  1. gates edges by COHERENCE:  `plm_adj = adj & (cos(Δθ) ≥ τ_PLM)`  (canon_metrics.py:353,395);
  2. finds CONNECTED COMPONENTS of the gated graph (`find_components`, BFS — :356);
  3. STOPS if `n_clusters < 2`  (fully coherent → a single block; :400);
  4. otherwise COARSENS each component to a super-node and recurses, STOPPING if the coarse
     graph did not shrink (`n_clusters == current_n`; :448).
So the instrument is NOT a spectral BIPARTITION (the "recursive spectral bipartition depth"
gloss is the idealised cousin): it is a MULTI-WAY, connected-component, coherence-gated
coarse-graining. Two consequences we honour here rather than an idealised alternative:
  • the split at each level is `#components ≥ 2` (multi-way), so the honest depth bound is `≤ N`,
    NOT `log₂ N` (log₂N would require balanced bipartition, which the instrument never does);
  • the gate is the PLM coherence threshold, decalibrated to τ* := R₀(K_BKT) = R₀(2/π) =
    0.30320246 — the value the keystone freeze-gate installed when it CAUGHT the stale 0.7
    (spectral.rs TAU_PLM 0.3→0.30320246, LT-03; certs/lt03_decalibration/decalibration_cert.py).
    (canon_metrics.py's own default arg is STILL the pre-decalibration `tau_PLM=0.7` at :293,546
    — a stale literal flagged in docs/NPD_LEAN_2026-07-07.md; the decalibrated τ* is what ties to
    the substrate physics below.)

THE TWO LAYERS (both kernel-certified here; the seam is stated, not smuggled).
  LAYER A — the LEVEL-LOCAL coherence graph (the single-split criterion). On a finite vertex set
    with base adjacency `adj` and a coherence weight `w` (the surrogate for cos(θ_i−θ_j)), the gate
    `CoherentBond adj w τ i j := adj i j ∧ τ ≤ w i j` reproduces `plm_adj` EXACTLY. Connectivity is
    genuine reachability (`Relation.ReflTransGen` — the same idiom as GroundedLaplacian.lean), and a
    level SPLITS iff the gated graph is not reachability-connected (≥ 2 components). We prove:
    the gate is antitone in τ; a τ-coherent connected graph does NOT split (`not_splits_of_coherent`
    — this is the NPD=0 anchor and the tie to the GroundedLaplacian PD certificate: a τ*-coherent
    bond has cos ≥ R₀(2/π) > 0, the single grounded block whose clamped Hessian is positive
    definite, so it has no zero mode to fall apart along); splitting forces an incoherent cut
    (`exists_incoherent_bond_of_splits`); splitting is monotone in τ (`splits_mono`); and a genuine
    graph cut always splits, at every τ (`splits_of_cut` — the disjoint-union theorem).
  LAYER B — the DEPTH recursion. Given the per-level component count `comp : ℕ → ℕ` (the
    instrument's `n_clusters` as a function of the current size, contract `comp n ≤ n` = "#components
    ≤ #nodes"), `npd comp n` descends exactly on the instrument's control flow:
      comp n < 2            → 0                 (level does not split — instrument break at :400)
      2 ≤ comp n, comp n = n → 1                (shatters to singletons, no reduction — break :448)
      2 ≤ comp n, comp n < n → 1 + npd (comp n) (genuine coarsening — recurse).
    We prove it terminates (well-founded on the size, the strict-reduction guard is the decrease),
    that `npd comp n ≤ n` (the ≤ N bound), and that `npd comp n = 0 ↔ comp n < 2` (the NPD=0/1
    characterisation: depth 0 ⟺ the top level does not split).

HONEST SCOPE — what is KERNEL vs DEFERRED (see docs/NPD_LEAN_2026-07-07.md).
  DEFERRED (stated, not proved here):
  • The PAS acceptance gate. The instrument counts a descended level only if additionally
    `pas ≥ τ_PAS` (:416), and records `npd = level+1` with overwrite semantics. Our `npd` is the
    STRUCTURAL descent depth, which UPPER-BOUNDS the instrument's PAS-gated value
    (NPD_instrument ≤ npd_structural): the PAS gate only removes levels. The geometry-dependent PAS
    filter is a per-level acceptance predicate, deferred.
  • The geometric coarsening operator (amplitude-weighted circular mean phase + inter-cluster
    adjacency, :421–445) that produces the next level's `comp` from the actual super-node graph.
    Layer B abstracts this into the size-contract `comp n ≤ n`; tying `comp` to an in-Lean
    coarsening functor needs a component-count `Fintype`-quotient not built here.
  • The exact disjoint-union DEPTH formula NPD(G⊔H)=1+max(…): needs the full geometric recursion.
    We land the true, level-local `splits_of_cut` (a cut splits at every τ) and the depth corollary
    `one_le_npd_of_split` (a splitting top ⇒ depth ≥ 1).
  • The spectral/Fiedler version `measure_npd_spec_v3` (lattice_engine/src/npd.rs) — eigengap
    counting with the historical `.min(5)` clamp scar — is a DIFFERENT instrument (the idealised
    spectral cousin), not the object formalised here.

HONEST STATUS: `proven` (all nodes kernel-certified, no sorry; axiom basis = the blessed three).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-! ### A reachability-monotonicity helper (self-contained, repo idiom) -/

/-- Reachability is monotone in the step relation: if every `r`-step is an `s`-step, then every
`r`-reachability is an `s`-reachability. (Local restatement so the file does not depend on the
exact Mathlib `ReflTransGen.mono` signature.) -/
theorem reflTransGen_mono {ι : Type*} {r s : ι → ι → Prop}
    (hrs : ∀ a b, r a b → s a b) {a b : ι} (h : Relation.ReflTransGen r a b) :
    Relation.ReflTransGen s a b := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hstep ih => exact ih.tail (hrs _ _ hstep)

/-! ### LAYER A — the level-local coherence graph (the single-split criterion) -/

section CoherenceGraph

variable {ι : Type*}

/-- **The coherence gate** — mirrors `plm_adj = adj & (cos(Δθ) ≥ τ_PLM)` (canon_metrics.py:353).
A bond is coherent at threshold `τ` iff it is a base edge AND its coherence weight `w` (the
surrogate for `cos(θ_i − θ_j)`) is at least `τ`. -/
def CoherentBond (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) (i j : ι) : Prop :=
  adj i j ∧ τ ≤ w i j

/-- **The gate is antitone in τ**: lowering the threshold keeps every coherent bond. This is the
edge-set half of "weaker threshold ⇒ no deeper" — a lower `τ` can only ADD gated edges. -/
theorem coherentBond_antitone (adj : ι → ι → Prop) (w : ι → ι → ℝ) {τ τ' : ℝ} (hτ : τ' ≤ τ)
    {i j : ι} (h : CoherentBond adj w τ i j) : CoherentBond adj w τ' i j :=
  ⟨h.1, le_trans hτ h.2⟩

/-- **Coherence-connected**: every pair is joined by a chain of coherent bonds (one component). -/
def CoherentConnected (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) : Prop :=
  ∀ i j : ι, Relation.ReflTransGen (CoherentBond adj w τ) i j

/-- **The level splits** iff the gated graph is NOT coherence-connected — i.e. some pair is
unreachable through coherent bonds (≥ 2 connected components, the instrument's `n_clusters ≥ 2`). -/
def Splits (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) : Prop :=
  ∃ i j : ι, ¬ Relation.ReflTransGen (CoherentBond adj w τ) i j

/-- Splitting is exactly the failure of coherence-connectedness. -/
theorem splits_iff_not_connected (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) :
    Splits adj w τ ↔ ¬ CoherentConnected adj w τ := by
  constructor
  · rintro ⟨i, j, hij⟩ hconn; exact hij (hconn i j)
  · intro h
    by_contra hns
    apply h
    intro i j
    by_contra hij
    exact hns ⟨i, j, hij⟩

/-- **NPD = 0 anchor — a τ-coherent connected graph does not split.** If every base edge is
coherent (`w ≥ τ` on `adj`) and the base graph is reachability-connected, then the gated graph is
coherence-connected, so it does NOT split. This is the tie to the GroundedLaplacian PD certificate:
at `τ = τ* = R₀(2/π)`, coherence forces `cos ≥ R₀(2/π) > 0` (BandEdge.tau_star_coherent_pos), the
single grounded block whose clamped Hessian is positive definite — no zero mode to split along. -/
theorem not_splits_of_coherent (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ)
    (hcoh : ∀ i j, adj i j → τ ≤ w i j)
    (hconn : ∀ i j, Relation.ReflTransGen adj i j) :
    ¬ Splits adj w τ := by
  rw [splits_iff_not_connected, not_not]
  intro i j
  exact reflTransGen_mono (fun a b hab => ⟨hab, hcoh a b hab⟩) (hconn i j)

/-- **Splitting forces an incoherent cut** (converse of the anchor): if the base graph is connected
yet the coherence graph splits, some base edge fails the gate (`w < τ`). -/
theorem exists_incoherent_bond_of_splits (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ)
    (hconn : ∀ i j, Relation.ReflTransGen adj i j) (hsplit : Splits adj w τ) :
    ∃ i j, adj i j ∧ w i j < τ := by
  by_contra hno
  refine not_splits_of_coherent adj w τ (fun i j hadj => ?_) hconn hsplit
  by_contra hlt
  exact hno ⟨i, j, hadj, not_le.mp hlt⟩

/-- Coherence-connectedness is antitone in τ: connected at a stronger threshold ⇒ connected at any
weaker one (more gated edges can only join more). -/
theorem coherentConnected_antitone (adj : ι → ι → Prop) (w : ι → ι → ℝ) {τ τ' : ℝ} (hτ : τ' ≤ τ)
    (h : CoherentConnected adj w τ) : CoherentConnected adj w τ' :=
  fun i j => reflTransGen_mono (fun _ _ hab => coherentBond_antitone adj w hτ hab) (h i j)

/-- **τ-monotonicity of splitting (weaker threshold ⇒ no deeper).** If a graph splits at the WEAKER
threshold `τ'` it also splits at the STRONGER `τ ≥ τ'`: removing gated edges cannot re-connect a
disconnected graph. Contrapositive of `coherentConnected_antitone`; the level-local content of
"NPD is monotone non-decreasing in τ". -/
theorem splits_mono (adj : ι → ι → Prop) (w : ι → ι → ℝ) {τ τ' : ℝ} (hτ : τ' ≤ τ)
    (h : Splits adj w τ') : Splits adj w τ := by
  rw [splits_iff_not_connected] at h ⊢
  exact fun hc => h (coherentConnected_antitone adj w hτ hc)

/-- **Disjoint union splits at every τ.** If the vertices carry a two-part label `P` that no base
edge crosses (`adj i j → (P i ↔ P j)`) and both parts are inhabited (`a` with `P a`, `b` with
`¬P b`), then the graph splits at every threshold: coherent reachability preserves `P`, so `a` can
never reach `b`. This is the honest, level-local disjoint-union theorem (the exact depth formula
NPD(G⊔H)=1+max(…) needs the full geometric recursion; see the module header). -/
theorem splits_of_cut (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) (P : ι → Prop)
    (hcut : ∀ i j, adj i j → (P i ↔ P j)) (a b : ι) (ha : P a) (hb : ¬ P b) :
    Splits adj w τ := by
  refine ⟨a, b, ?_⟩
  intro hpath
  have hinv : ∀ x y, Relation.ReflTransGen (CoherentBond adj w τ) x y → (P x ↔ P y) := by
    intro x y hxy
    induction hxy with
    | refl => exact Iff.rfl
    | tail _ hstep ih => exact ih.trans (hcut _ _ hstep.1)
  exact hb ((hinv a b hpath).mp ha)

end CoherenceGraph

/-! ### LAYER B — the depth recursion (termination, bounds, NPD=0/1 characterisation) -/

/-- **Nested PLM Depth (structural descent depth).** `comp n` is the number of coherence
components of the current `n`-node coarse graph (the instrument's `n_clusters`). `npd comp n`
descends exactly on the instrument's control flow: stop at `comp n < 2` (the level did not split),
count `1` at `comp n = n` (shatter to singletons, no reduction), and `1 + npd (comp n)` at a
genuine reduction `2 ≤ comp n < n`. Well-founded on the size; the strict-reduction guard `h` is the
decrease. -/
def npd (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if 2 ≤ comp n then
    if h : comp n < n then 1 + npd comp (comp n) else 1
  else 0
termination_by n
decreasing_by exact h

/-- **NPD = 0 when the top level does not split** (`comp n < 2`): fewer than two components is a
single coherent block — the instrument's `if n_clusters < 2: break` with `npd = 0`. -/
theorem npd_eq_zero_of_lt_two (comp : ℕ → ℕ) (n : ℕ) (h : comp n < 2) : npd comp n = 0 := by
  rw [npd, if_neg (show ¬ 2 ≤ comp n by omega)]

/-- **Trivial (degenerate) base case**: with the instrument contract `comp n ≤ n`, any graph with
`< 2` nodes has depth 0 — the instrument's `if n_active < 2: return 0`. -/
theorem npd_eq_zero_of_size_lt_two (comp : ℕ → ℕ) (hcomp : ∀ n, comp n ≤ n) (n : ℕ) (hn : n < 2) :
    npd comp n = 0 :=
  npd_eq_zero_of_lt_two comp n (lt_of_le_of_lt (hcomp n) hn)

/-- **A splitting top level has depth ≥ 1** (`2 ≤ comp n`): the "1" side of the NPD=0/1
characterisation, and the depth corollary of `splits_of_cut` (a disjoint union splits, so its
depth is ≥ 1). -/
theorem one_le_npd_of_split (comp : ℕ → ℕ) (n : ℕ) (h : 2 ≤ comp n) : 1 ≤ npd comp n := by
  rw [npd, if_pos h]
  split_ifs <;> omega

/-- **NPD = 0 ⟺ the top level does not split** (`comp n < 2`): the full NPD=0/1 characterisation. -/
theorem npd_eq_zero_iff (comp : ℕ → ℕ) (n : ℕ) : npd comp n = 0 ↔ comp n < 2 := by
  constructor
  · intro h0
    by_contra hc
    rw [not_lt] at hc
    have := one_le_npd_of_split comp n hc
    omega
  · exact npd_eq_zero_of_lt_two comp n

/-- **Termination bound: `npd comp n ≤ n`** (the ≤ N bound). Under the instrument contract
`comp n ≤ n` (#components ≤ #nodes), the descent depth never exceeds the node count — the honest
multi-way analogue of "depth ≤ N" (NOT `log₂ N`, since the instrument splits into ALL components
per level, not a balanced two). Proof: strong induction on `n`; each genuine level costs `1` and
strictly reduces the size. -/
theorem npd_le (comp : ℕ → ℕ) (hcomp : ∀ n, comp n ≤ n) (n : ℕ) : npd comp n ≤ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rw [npd]
    split_ifs with h2 hlt
    · have := ih (comp n) hlt
      omega
    · have := hcomp n
      omega
    · omega

/-! ### Node records (NPD kernel; Rung 0) -/

/-- Level-local NPD=0 anchor: a τ-coherent connected graph does not split. -/
def node_not_splits_of_coherent : NodeMeta :=
  { decl := ``not_splits_of_coherent, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD single-split anchor: a τ-coherent connected graph does NOT split (every base edge coherent w≥τ + base graph reachability-connected ⇒ the coherence-gated graph is one component) — the NPD=0 side and the tie to the GroundedLaplacian PD block (τ*=R₀(2/π) ⇒ cos>0)",
    paper := "foundation/docs/NPD_LEAN_2026-07-07.md §A; mirrors compute_NPD_canon plm_adj gate (canon_metrics.py:353); ties GroundedLaplacian.lean / BandEdge.tau_star_coherent_pos" }

/-- τ-monotonicity of splitting: split at the weaker threshold ⇒ split at the stronger. -/
def node_splits_mono : NodeMeta :=
  { decl := ``splits_mono, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD τ-monotonicity (weaker threshold ⇒ no deeper): if the coherence graph splits at τ' it splits at every τ ≥ τ' — removing gated edges cannot reconnect (contrapositive of coherentConnected_antitone); the level-local content of NPD non-decreasing in τ_PLM",
    paper := "foundation/docs/NPD_LEAN_2026-07-07.md §A; matches the tau_PLM monotonicity of compute_NPD_canon (canon_metrics.py:395)" }

/-- Disjoint-union split: a graph with an uncrossed two-part label splits at every τ. -/
def node_splits_of_cut : NodeMeta :=
  { decl := ``splits_of_cut, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD disjoint-union theorem: a base-edge-respecting two-part label with both parts inhabited ⇒ the coherence graph splits at EVERY τ (coherent reachability preserves the label) — the honest level-local G⊔H fact; the exact depth formula NPD(G⊔H)=1+max is deferred to the full geometric recursion",
    paper := "foundation/docs/NPD_LEAN_2026-07-07.md §A (disjoint union)" }

/-- The depth recursion terminates with `npd comp n ≤ n` (the ≤ N bound). -/
def node_npd_le : NodeMeta :=
  { decl := ``npd_le, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD termination + bound: the coherence-gated coarse-graining descent terminates and npd comp n ≤ n under the contract comp n ≤ n (#components ≤ #nodes) — the multi-way ≤ N bound (NOT log₂N: the instrument splits into ALL components per level, not a balanced two)",
    paper := "foundation/docs/NPD_LEAN_2026-07-07.md §B; mirrors compute_NPD_canon recursion + break conditions (canon_metrics.py:391,400,448)" }

/-- The NPD=0/1 characterisation: depth 0 ⟺ the top level does not split. -/
def node_npd_eq_zero_iff : NodeMeta :=
  { decl := ``npd_eq_zero_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD=0/1 characterisation: npd comp n = 0 ⟺ comp n < 2 (the top level does not split); a splitting top (comp n ≥ 2) has depth ≥ 1 — matches the instrument's n_clusters<2 break (npd=0) and n_clusters≥2 count",
    paper := "foundation/docs/NPD_LEAN_2026-07-07.md §B; compute_NPD_canon (canon_metrics.py:400,416)" }

end Foundation.Rung0
