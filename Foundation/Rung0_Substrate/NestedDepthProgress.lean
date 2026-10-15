/-
Rung 0 (substrate) — PROGRESS-ONLY NESTED DEPTH: the minimal repair of the canon NPD recursion's
non-progressing-level defect (Meter v2, 2026-09-29).

THE DEFECT (kernel-certified here, not asserted). `NestedDepth.npd` mirrors `compute_NPD_canon` exactly,
including its branch `2 ≤ comp n, comp n = n → 1`: a level that splits into ≥ 2 components but does NOT
coarsen (every component a single node) still counts one level of depth. Consequences:
  • a fully shattered level (every node its own component, no coherent cluster at all) reads depth 1
    (`npd_eq_one_of_shatter`);
  • the reading depends on representation: two coherent cliques whose super-nodes do not merge read depth 2
    (the clique level plus a non-progressing super-node level), while the same two units as single nodes read
    depth 1 (`npd_twoCliques`, `npd_twoNodes`).
THE REPAIR. `npdProgress` counts a level only when it genuinely coarsens (2 ≤ comp n < n). Proven here:
  • `npd_eq_npdProgress_add_shatterEnd`: canon depth = progress depth + a 0/1 terminal non-progressing count;
  • `npdProgress_le_npd` and `npd_le_npdProgress_add_one`: the repair differs from canon by at most one level;
  • `npdProgress_eq_zero_of_shatter`: a fully shattered level has progress depth 0 (canon: 1);
  • representation witnesses: two cliques and two single nodes both read progress depth one less than canon
    (`npdProgress_twoCliques` = 1, `npdProgress_twoNodes` = 0).
SCOPE. Layer B (the combinatorial recursion over the component-count function) only, like NestedDepth.lean.
The Meter v2 multiscale instrument NPD_ms (experiments/lm_core/meter_v2/meter_v2.py: plateaus of an
average-linkage hierarchy of the debiased phase-consistency matrix) counts only genuinely coarsening plateaus
(2 ≤ c < n), the same guard proved here; its geometric construction is not formalised.
HONEST STATUS: `proven` (no proof escapes; axiom basis = the blessed three).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.NestedDepth

namespace Foundation.Rung0
open Foundation.Meta

/-- **Progress-only structural depth.** A level counts only if it genuinely coarsens: at least two components
(`2 ≤ comp n`) AND fewer components than nodes (`comp n < n`). -/
def npdProgress (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if h : 2 ≤ comp n ∧ comp n < n then 1 + npdProgress comp (comp n) else 0
termination_by n
decreasing_by exact h.2

/-- **Terminal non-progressing count.** `1` iff the canon descent stops at a level that splits without
coarsening (`2 ≤ comp = n`), else `0`. -/
def shatterEnd (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if 2 ≤ comp n then
    if h : comp n < n then shatterEnd comp (comp n) else 1
  else 0
termination_by n
decreasing_by exact h

theorem shatterEnd_le_one (comp : ℕ → ℕ) (n : ℕ) : shatterEnd comp n ≤ 1 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rw [shatterEnd]
    split_ifs with h2 hlt
    · exact ih _ hlt
    · exact le_refl _
    · exact Nat.zero_le _

/-- **The defect, decomposed.** Canon depth = progress-only depth + the terminal non-progressing count. -/
theorem npd_eq_npdProgress_add_shatterEnd (comp : ℕ → ℕ) (n : ℕ) :
    npd comp n = npdProgress comp n + shatterEnd comp n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h2 : 2 ≤ comp n
    · by_cases hlt : comp n < n
      · have e1 : npd comp n = 1 + npd comp (comp n) := by rw [npd, if_pos h2, dif_pos hlt]
        have e2 : npdProgress comp n = 1 + npdProgress comp (comp n) := by
          rw [npdProgress, dif_pos ⟨h2, hlt⟩]
        have e3 : shatterEnd comp n = shatterEnd comp (comp n) := by rw [shatterEnd, if_pos h2, dif_pos hlt]
        rw [e1, e2, e3, ih _ hlt]; omega
      · have e1 : npd comp n = 1 := by rw [npd, if_pos h2, dif_neg hlt]
        have e2 : npdProgress comp n = 0 := by rw [npdProgress, dif_neg (fun h => hlt h.2)]
        have e3 : shatterEnd comp n = 1 := by rw [shatterEnd, if_pos h2, dif_neg hlt]
        rw [e1, e2, e3]
    · have e1 : npd comp n = 0 := by rw [npd, if_neg h2]
      have e2 : npdProgress comp n = 0 := by rw [npdProgress, dif_neg (fun h => h2 h.1)]
      have e3 : shatterEnd comp n = 0 := by rw [shatterEnd, if_neg h2]
      rw [e1, e2, e3]

/-- The repair never exceeds canon. -/
theorem npdProgress_le_npd (comp : ℕ → ℕ) (n : ℕ) : npdProgress comp n ≤ npd comp n := by
  rw [npd_eq_npdProgress_add_shatterEnd]; omega

/-- The repair is at most one level below canon. -/
theorem npd_le_npdProgress_add_one (comp : ℕ → ℕ) (n : ℕ) : npd comp n ≤ npdProgress comp n + 1 := by
  have := shatterEnd_le_one comp n
  rw [npd_eq_npdProgress_add_shatterEnd]; omega

/-- **Canon counts a non-coarsening split as one level**: a fully shattered level reads depth 1. -/
theorem npd_eq_one_of_shatter (comp : ℕ → ℕ) (n : ℕ) (h2 : 2 ≤ comp n) (h : comp n = n) :
    npd comp n = 1 := by
  rw [npd, if_pos h2, dif_neg (by omega)]

/-- **The repair reads a fully shattered level as depth 0.** -/
theorem npdProgress_eq_zero_of_shatter (comp : ℕ → ℕ) (n : ℕ) (h : comp n = n) :
    npdProgress comp n = 0 := by
  rw [npdProgress, dif_neg (by omega)]

/-- Component counts of two coherent 6-cliques whose super-nodes do not merge (12 → 2 → 2). -/
def twoCliques (n : ℕ) : ℕ := if n = 12 then 2 else n

/-- Component counts of the same two units as single nodes (2 → 2). -/
def twoNodes (n : ℕ) : ℕ := n

theorem npd_twoCliques : npd twoCliques 12 = 2 := by
  have h2 : npd twoCliques 2 = 1 := npd_eq_one_of_shatter twoCliques 2 (by decide) (by decide)
  rw [npd, if_pos (by decide), dif_pos (by decide)]
  show 1 + npd twoCliques 2 = 2
  rw [h2]

theorem npdProgress_twoCliques : npdProgress twoCliques 12 = 1 := by
  have h2 : npdProgress twoCliques 2 = 0 := npdProgress_eq_zero_of_shatter twoCliques 2 (by decide)
  rw [npdProgress, dif_pos (by decide)]
  show 1 + npdProgress twoCliques 2 = 1
  rw [h2]

theorem npd_twoNodes : npd twoNodes 2 = 1 := npd_eq_one_of_shatter twoNodes 2 (by decide) (by decide)

theorem npdProgress_twoNodes : npdProgress twoNodes 2 = 0 :=
  npdProgress_eq_zero_of_shatter twoNodes 2 (by decide)

/-! ### Node records (NPD progress repair; Rung 0) -/

/-- The canon/progress decomposition. -/
def node_npd_eq_npdProgress_add_shatterEnd : NodeMeta :=
  { decl := ``npd_eq_npdProgress_add_shatterEnd, rung := 0, kind := .proven, root := .mathematics,
    title := "NPD defect decomposed: canon structural depth npd = progress-only depth npdProgress (count a level only if it genuinely coarsens, 2 ≤ comp n < n) + a 0/1 terminal count of a level that splits without coarsening; so canon over-counts by at most one level (npdProgress_le_npd, npd_le_npdProgress_add_one)",
    paper := "experiments/lm_core/meter_v2/PREREG.md (Meter v2); mirrors compute_NPD_canon's level count before its no-reduction break (canon_metrics.py:452-453 vs :484-486)" }

/-- Canon counts a fully shattered level as depth 1. -/
def node_npd_eq_one_of_shatter : NodeMeta :=
  { decl := ``npd_eq_one_of_shatter, rung := 0, kind := .proven, root := .mathematics,
    title := "NPD defect, kernel-certified: a level that splits into ≥2 components without coarsening (every component a single node) reads canon depth 1 — including the fully shattered, cluster-free state",
    paper := "experiments/lm_core/meter_v2/PREREG.md; theory/joint_ascent/npd_dynamics.log instrument check" }

/-- The repair reads a fully shattered level as depth 0. -/
def node_npdProgress_eq_zero_of_shatter : NodeMeta :=
  { decl := ``npdProgress_eq_zero_of_shatter, rung := 0, kind := .proven, root := .mathematics,
    title := "NPD progress repair: a non-coarsening level (comp n = n) has progress depth 0 — no coherent cluster, no depth",
    paper := "experiments/lm_core/meter_v2/PREREG.md; the NPD_ms guard 2 ≤ c < n (meter_v2.py)" }

/-- Representation dependence of canon depth (two cliques vs two nodes). -/
def node_npd_twoCliques : NodeMeta :=
  { decl := ``npd_twoCliques, rung := 0, kind := .proven, root := .mathematics,
    title := "NPD representation defect witness: two coherent cliques whose super-nodes do not merge (component counts 12 → 2 → 2) read canon depth 2, while the same two units as single nodes read 1 (npd_twoNodes); progress depth reads 1 and 0 (npdProgress_twoCliques, npdProgress_twoNodes)",
    paper := "experiments/lm_core/theory/joint_ascent/npd_dynamics.log (static instrument check: size-1 modules NPD 1, size-2/6 modules NPD 2 at an 85° lag)" }

end Foundation.Rung0
