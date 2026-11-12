# NPD in Lean: what is proved, what the canon claims, and what theorem could be true

Research report, 2026-11-12. Scope: nested depth (NPD) as the Lean library states it, set against the canon papers and the code that measures it. Read-only on every repository. Scratch work, scripts and outputs are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_lean/`.

Trees read:
- Foundation worktree `/Users/parzival/workspace/foundation-lean-integrate2`, detached at `3110f22a9` (2026-11-11).
- Parent corpus `.../wayfaring/06_intelligence/coherence_lattice`. The repository root is `wayfaring`, at `149e089a3` (2026-11-10). The v4 canon was last touched on 2026-02-18 (`dbe4dfdd6`).

Evidence labels: PROVED (kernel-checked; where, by what), MEASURED (data file present and traced), REPRODUCED (my own script or scratch Lean in the scratch folder), DERIVED (informal mathematics, given here), ASSERTED, WRONG (with the reason), NOT FOUND.

---

## 0. Summary

1. **The Lean NPD is only a combinatorial recursion.** `npd comp n` (`NestedDepth.lean:198`) counts the levels of a strictly shrinking sequence of component counts. It has no theorem about dynamics, learning or time. Every proved fact falls into one of four groups: level-local graph facts (gate, split, cut, threshold monotonicity), bounds (`npd ≤ n`, `npd = 0 ⟺ top level does not split`), the shatter defect and its repair (`npdProgress`), and quotient algebra (`NPDGeometricCoarsening`, `FoldRuntimeNPDComposition`). PROVED (files listed in §1).
2. **No Lean theorem says that depth rises under learning.** The capital theorems that carry a depth factor receive depth as a supplied natural number: a hierarchy level index, a structure field, or a protected rank. None receives the depth of a measured state, and continuous capital ascent holds depth fixed. PROVED, by reading the statements (§1.4).
3. **The canon's "NPD grows under plasticity" chain is broken at its first lemma.** Lemma B1 (`04_npd_spectral_theorem.md:136-195`) claims that K_intra/K_inter rises monotonically. Take the lemma's own bounds as equalities: the ratio rises, then returns to 1. WRONG (DERIVED, and REPRODUCED in s2.E). Lemma B3's proof step is invalid too: a monotone lower bound does not make the gap monotone. §2.
4. **Merging is the event Prop 4.2 counts as an increment, and it lowers canonical depth.** Take two clusters that align into one, which is Prop 4.2's own boundary case. Canonical structural depth falls from 2 to 1 (Lean witness, scratch `merge_lowers_canon_depth`). On the real instrument it falls from 2 to 0 (s1.C). REFUTED.
5. **Canonical NPD obeys neither the log bound nor threshold monotonicity.** A zigzag phase chain on a path reads `N − 2`, which is 62 at N = 64; the log bound gives `floor(log₂ N)` = 6. This contradicts `05_npd_growth_rate.md:271`. On the same chain, NPD falls from 14 to 1 when τ_PLM rises from 0.5 to 0.7. That contradicts the "TRUE physically" depth-monotonicity note (`docs/NPD_LEAN_2026-07-07.md:160`) and the Lean docstrings at `NestedDepth.lean:107,165`. REPRODUCED (s1.A, s1.B). The halving clause of canon Lemma 1.8 is true. I proved it on `npd` (scratch `npd_le_log_of_halving`).
6. **The Lean `npd` matches only the canon instrument's control flow.** It is the PAS-free control flow of `compute_NPD_canon` and upper-bounds that instrument: 0 violations in 4000 random trials (REPRODUCED). It does not formalize the coarsening geometry. No other instrument in use computes this object: Meter v2 `NPD_ms`, Rust `npd.rs`, canon Def 3.3, and the deep-NPD script all differ. §3.
7. **A clean, provable target exists, but it copies depth from the world rather than creating it.** Under linear Hebbian learning on tree-structured input correlations, every tree level appears exactly as a gated component partition of K, in a threshold window that widens strictly with training. No other partition ever appears. Two kernel pieces of this are now checked in scratch (`splits_affine`, `reachable_iff_same_block`, `hebbB_strictMono`). The spectral tiers and the Gaussian thermal phase variance carry the same tree in closed form (DERIVED, numerically REPRODUCED). The canonical phase-snapshot NPD cannot be the theorem's object, because a synchronized snapshot reads 0 whatever the couplings (scratch `npd_zero_of_synchronized`). §4.

---

## 1. Every Lean file that defines or reasons about nested depth

Search: `grep -ril` for npd, nested, depth, splits, partition and shatter over `Foundation/`, plus the four named declarations. All files below are imported by `Foundation.lean`, hence CI-built, unless marked otherwise.

### 1.1 `NestedDepth.lean`: the NPD object (first 2026-07-08 `36e2819fc`, last 2026-10-14)

Definitions (quoted):

```lean
def CoherentBond (adj : ι → ι → Prop) (w : ι → ι → ℝ) (τ : ℝ) (i j : ι) : Prop :=
  adj i j ∧ τ ≤ w i j                                                     -- :103
def CoherentConnected (adj) (w) (τ) : Prop :=
  ∀ i j : ι, Relation.ReflTransGen (CoherentBond adj w τ) i j            -- :113
def Splits (adj) (w) (τ) : Prop :=
  ∃ i j : ι, ¬ Relation.ReflTransGen (CoherentBond adj w τ) i j          -- :118
def npd (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if 2 ≤ comp n then
    if h : comp n < n then 1 + npd comp (comp n) else 1
  else 0                                                                  -- :198
```

`w` is any real weight. Only the docstring says it stands for cos(θᵢ − θⱼ).

| Theorem (line) | Exact statement (abridged binders) | Meaning | Label |
|---|---|---|---|
| `reflTransGen_mono` :87 | `(∀ a b, r a b → s a b) → ReflTransGen r a b → ReflTransGen s a b` | reachability is monotone in the step relation | PROVED |
| `coherentBond_antitone` :108 | `τ' ≤ τ → CoherentBond adj w τ i j → CoherentBond adj w τ' i j` | a lower gate keeps every bond | PROVED |
| `splits_iff_not_connected` :122 | `Splits adj w τ ↔ ¬ CoherentConnected adj w τ` | a split means more than one gated component | PROVED |
| `not_splits_of_coherent` :138 | `(∀ i j, adj i j → τ ≤ w i j) → (∀ i j, ReflTransGen adj i j) → ¬ Splits adj w τ` | if every base bond passes the gate on a connected base graph, there is no split | PROVED |
| `exists_incoherent_bond_of_splits` :148 | `(∀ i j, ReflTransGen adj i j) → Splits adj w τ → ∃ i j, adj i j ∧ w i j < τ` | a split on a connected graph needs a failing bond | PROVED |
| `coherentConnected_antitone` :158 | `τ' ≤ τ → CoherentConnected adj w τ → CoherentConnected adj w τ'` | connected at a high gate implies connected at a lower one | PROVED |
| `splits_mono` :166 | `τ' ≤ τ → Splits adj w τ' → Splits adj w τ` | a split at a low gate persists at a higher one, for one level | PROVED |
| `splits_of_cut` :176 | `(∀ i j, adj i j → (P i ↔ P j)) → P a → ¬ P b → Splits adj w τ` | a base-graph cut splits at every τ | PROVED |
| `npd_eq_zero_of_lt_two` :207 | `comp n < 2 → npd comp n = 0` | | PROVED |
| `npd_eq_zero_of_size_lt_two` :212 | `(∀ n, comp n ≤ n) → n < 2 → npd comp n = 0` | | PROVED |
| `one_le_npd_of_split` :219 | `2 ≤ comp n → 1 ≤ npd comp n` | | PROVED |
| `npd_eq_zero_iff` :224 | `npd comp n = 0 ↔ comp n < 2` | depth 0 exactly when the top level does not split | PROVED |
| `npd_le` :238 | `(∀ n, comp n ≤ n) → npd comp n ≤ n` | depth is at most the node count, not log₂ | PROVED |

Docstring claims in this file that the theorems do not support:
- `:107` says `coherentBond_antitone` is "the edge-set half of 'weaker threshold ⇒ no deeper'". `:165` says `splits_mono` is "the level-local content of 'NPD is monotone non-decreasing in τ'". The level-local theorems are right. Depth-level monotonicity in τ is false (§2.3). WRONG as a gloss.
- `:133-137` ties `not_splits_of_coherent` to the GroundedLaplacian PD block. The theorem is pure graph reachability and has no Hessian content. The tie is ASSERTED narrative.
- `:58-62` claims "NPD_instrument ≤ npd_structural". This is DERIVED below and REPRODUCED in §3. "The PAS gate only removes levels" is loose: the instrument keeps the deepest qualifying level index (overwrite at `canon_metrics.py:452-453`), so a lower failing level is still inside the count.
- The line references to `canon_metrics.py` are stale. `:291/:353/:400/:416/:448` are now `:324/:389/:436/:452/:484`, after the 2026-08-12 edit `30075d04d`. This is minor.

### 1.2 `NestedDepthProgress.lean`: the shatter defect and its repair (2026-09-29 `64c4a0733`, merged 2026-10-14)

```lean
def npdProgress (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if h : 2 ≤ comp n ∧ comp n < n then 1 + npdProgress comp (comp n) else 0   -- :34
def shatterEnd (comp : ℕ → ℕ) (n : ℕ) : ℕ :=
  if 2 ≤ comp n then (if h : comp n < n then shatterEnd comp (comp n) else 1) else 0  -- :41
def twoCliques (n : ℕ) : ℕ := if n = 12 then 2 else n                          -- :98
def twoNodes (n : ℕ) : ℕ := n                                                  -- :101
```

| Theorem (line) | Statement | Meaning | Label |
|---|---|---|---|
| `shatterEnd_le_one` :48 | `shatterEnd comp n ≤ 1` | | PROVED |
| `npd_eq_npdProgress_add_shatterEnd` :58 | `npd comp n = npdProgress comp n + shatterEnd comp n` | canon depth = genuine coarsening levels + a 0/1 terminal "split without coarsening" | PROVED |
| `npdProgress_le_npd` :79, `npd_le_npdProgress_add_one` :83 | `npdProgress ≤ npd ≤ npdProgress + 1` | the repair differs by at most one | PROVED |
| `npd_eq_one_of_shatter` :88 | `2 ≤ comp n → comp n = n → npd comp n = 1` | a fully shattered, cluster-free level reads depth 1 | PROVED |
| `npdProgress_eq_zero_of_shatter` :93 | `comp n = n → npdProgress comp n = 0` | | PROVED |
| `npd_twoCliques` :103 / `npdProgress_twoCliques` :109 | `npd twoCliques 12 = 2`, `npdProgress twoCliques 12 = 1` | two unmerged cliques read 2 (canon) and 1 (progress) | PROVED |
| `npd_twoNodes` :115 / `npdProgress_twoNodes` :117 | `= 1`, `= 0` | the same two units as single nodes read 1 and 0: canon depth depends on representation | PROVED |

Not imported by any other Lean file. Its `npdProgress` is used nowhere else.

### 1.3 Quotient and hierarchy files

- **`NPDGeometricCoarsening.lean`** (2026-08-27 `2ee780b40`).
  - `NPDGeometricLevel child parent` (:25) bundles `adj`, `coherence`, `threshold`, a surjective `parentOf`, and `same_parent_iff_reachable : parentOf a = parentOf b ↔ ReflTransGen (CoherentBond adj coherence threshold) a b`, an exact component assignment.
  - `NPDGeometricComponentSystem` (:46) is `componentCount : ℕ → ℕ` together with `level : ∀ n, NPDGeometricLevel n (componentCount n)`.
  - Theorems: `parent_le_child` :37 (`parent ≤ child`); `componentCount_le` :52; `npd_eq_zero_of_coherentConnected` :59 (an exactly connected level gives `npd = 0`); `one_le_npd_of_splits` :78 (an exact split gives `npd ≥ 1`).
  - `NPDDirectedOscillatorLevel` (:97) adds mass, phase and directed coupling, with `adj ↔ coupling ≠ 0 either way` and `coherence = cos(phase a − phase b)`.
  - `npdFold_locked_directed_aggregation` :111, `npdFold_locked_autonomous_of_lumpable` :126 and `npdFold_approx_directed_aggregation` :142 are quotient-dynamics identities and error bounds. `NPDDirectedGeometricProcess` (:163) links sizes (`activeSize_succ`) and links mass and coupling across levels. Its coarse phase is a free family tied to the children only by `ApproximatelyLocked` with an arbitrary radius.
  - PROVED. **What it does not do:** no field forces level `componentCount n` to be the coarsening of level `n`. The coarse phase is not the instrument's circular mean, and the coarse adjacency is coupling support, not "any base edge" (§3).
- **`NestedFoldComplexity.lean`** (2026-08-27).
  - `FiniteRootedHierarchy` :30 is a rooted tree given by parent maps.
  - `balanced_leafCount_sandwich` :189: `cMin^depth ≤ leaves ≤ cMax^depth`. `balanced_depth_log_sandwich` :203: `Nat.clog cMax leaves ≤ depth ≤ Nat.log cMin leaves`.
  - `GeometricContraction` :221 and `contraction_depth_le_log` :259: if `c·size(l+1) ≤ size l` and the terminal level is nonempty, then `depth ≤ Nat.log c (size 0)`.
  - The traversal-work and top-one stability theorems are about retrieval, not depth growth. PROVED.
- **`NestedAddressCount.lean`** (2026-08-25).
  - `addrCount m d = ∏ ℓ<d, m ℓ` (:20); `addrCount_succ` :24; `addrCount_uniform` (`= M^d`) :29.
  - `addrDepth_le_nodes` :35: `d ≤ npd comp n → d ≤ n`. Representation counting only, as its header says. PROVED.
- **`FoldRuntimeNPDComposition.lean`** (2026-08-27). Archive, mass and recovery facts on a supplied `NPDDirectedGeometricProcess`. Its depth is that structure's `depth` field. No depth theorem. PROVED.
- **`SpatialTemporalMemoryBridge.lean`**. `recursivePhaseDepthOfNPD := ⟨npd components nodes⟩` (:218) and `_le` (:221) type the depth as its own coordinate. `forgetConnectedTaskSignal_not_injective` (:267): the carrier coordinates, NPD included, do not determine the task signal. PROVED. In words, NPD is not a readout.

### 1.4 Capital files: where depth enters, and what kind of number it is

- `Capital.lean:36` `capital Iφ ρ := Iφ * ρ`. The ρ with `(1 + β·NPD)` appears only in the docstring (`:17`). PROVED (algebra only).
- `UniversalCoherenceProduction.lean`:
  - `depthMultiplier β d := 1 + β·d` (:49), `nestedStructuralRichness base β d := base·(1+β·d)` (:54), and `npdStructuralRichness ... comp n := nestedStructuralRichness (active·meanCoupling·feedback) β (npd comp n)` (:58). The last is the only definition that feeds the real `npd` into capital. Its only theorem is nonnegativity (:86, :117).
  - `nestedCapital_mono` :128: alignment, base and depth each nondecreasing implies capital nondecreasing. The node title says it "does not assert raw NPD monotonicity" (:552).
  - Header lines 9-17 disclaim dynamics and differentiable depth, and deny that the structural recursion is the PAS-gated instrument. PROVED.
- `OscillatoryStructuralCapitalGrowth.lean`:
  - `hierarchyCapitalAt ... level := nestedCapital (alignment at level) base β level` (:79-84). **The depth argument is the hierarchy level index, not `npd` of anything.**
  - `AdmissibleNPDStructuralBoundary` (:87) has `energyNonincrease` as a structure field (:98). `npdBoundary_capitalNondecreasing` (:142) follows from that field plus `(1+β·d)` being monotone in `d`. The strict versions are :154 and :193.
  - `depthIncrease_alone_does_not_force_capitalGrowth` (:223) is `nestedCapital 1 1 1 0 > nestedCapital 0 1 1 1`, that is 1 > 0: alignment dropping to 0 erases the depth dividend. `zeroBeta_depthIncrease_preserves_nestedCapital` (:231) says that with β = 0 depth adds nothing.
  - PROVED. In words: "depth increases" is supplied by stepping to the next stored level. It is never derived.
- Elsewhere the depth slot receives:
  - `structuralDepth : ℕ`, a field (`OscillatorLearningRealizationBridge.lean:151`; set to `1` in `ExplicitOscillatorLearningWitness.lean:330`);
  - `stateDepth`, bound to a supplied hierarchy's `depth` field (`OscillatorySystemRealization.lean:619,628`);
  - a fixed depth along trajectories (`fixedHierarchyDepth`, `OscillatoryCoherenceCapitalGrowth.lean:486,527`);
  - `Module.finrank` of a protected subspace (`ProtectedSubspaceGrowth.lean:172`). Here "depth" is a rank.
  - PROVED by reading. The upshot: no Lean theorem has the form "under dynamics or learning X, the measured nested depth of the state increases".

### 1.5 `CoherencePartition.lean` (not in the library)

The file is absent from integrate2, from the registry and from git history. It exists only as an untracked file, identical (md5 `d697ddd…`), in `/Users/parzival/workspace/foundation-lean-check/Foundation/Rung0_Substrate/` (2026-10-19 15:56) and in `foundation-v08`. Earlier notes said its kernel status "rests on docstrings" (`.../reviews/2026-10-28_context_sharing/research_swarm.json:401`). I compiled a byte-identical copy against integrate2's Mathlib. It builds with only the three standard axioms; output is in `coherence_partition_copy/compile_output.txt`. REPRODUCED.

Key statements:
- `union_deficit` (:94): `‖Σ_{S∪T}‖² − pureLevel ρ |S∪T| = (‖Σ_S‖² − pureLevel ρ |S|) + (‖Σ_T‖² − pureLevel ρ |T|) + 2(⟪Σ_S,Σ_T⟫ − |S||T|ρ)` for disjoint S, T, with `pureLevel ρ n = n(1+(n−1)ρ)`.
- `union_pure_iff_cross` (:105): with both parts pure, the union is pure exactly when the cross inner product equals `|S||T|ρ`.
- `lopsided_cotenant_passes_tier` (:170): a numerical counterexample to cross-overlap merging.
- `familywise_world_le` (:240): the Basel split budget.

It is controller mathematics about resultants of unit vectors. It says nothing about NPD directly, but §4 uses it.

---

## 2. Canon NPD claims: proved, refuted or untouched

Canon v4 (`papers/current/lattice_theory/canon/v4_2026-02-14/`). The status of each claim refers to the canonical recursive object (Def 1.7, as the code computes it) unless the claim names another.

| Claim (file:line) | Status | Evidence |
|---|---|---|
| Def 1.7 as written: `PAS^(k) = |(1/|V^(k)|) Σ a_α/A_total e^{iφ_α}|` and `NPD = max{0 ≤ k < k_stop : …}` (01:109,116) | **WRONG as written** | The double normalization gives PAS^(k) ≤ 1/\|V^(k)\| ≤ 1/2 whenever M_k ≥ 2, so at τ_PAS = 0.5 or 0.75 NPD is 0 for every state. `max k` is a 0-based index, so one qualifying level reads 0. The code has neither defect: it uses `|Σσe^{iθ}|/Σσ` and `npd = level+1` (`canon_metrics.py:441,453`). Lean mirrors the code. DERIVED. |
| Lemma 1.8: terminates; NPD ≤ N−1; ≤ floor(log₂N) if every step halves (01:120-135) | **PROVED** (structural part) | `npd_le` (NestedDepth.lean:238) gives ≤ n. The halving clause is my scratch `npd_le_log_of_halving` (ScratchNPD.lean; standard axioms only), and in generic form `contraction_depth_le_log` (NestedFoldComplexity.lean:259). N−1 instead of N is not stated in Lean but follows. |
| "NPD ≤ floor(log₂N) (Lemma 1.8)" with no halving hypothesis (05:271; also `k_max = floor(log₂N)` at 05:191) | **REFUTED** | Lean: `log_bound_fails_without_halving` gives `Nat.log 2 16 < npd pred1 16 = 14` (scratch). Geometric: a zigzag-phase path makes the real instrument read N−2 (8→6, 16→14, 64→62), against floor(log₂N) = 3, 4, 6 (s1.A). REPRODUCED. True only for the deep-NPD script's instrument, whose minimum cluster size of 2 forces halving (§3). |
| Prop 4.1: if H_S has a coherent local minimum then "S forms a PLM cluster" (01:345-362) | **UNTOUCHED**; slightly overstated | No Lean. Coherence of S's internal edges only places S inside one component (`not_splits_of_coherent` restricted to S). S is a cluster only if its outgoing edges fail the gate. DERIVED. |
| Prop 4.2: two clusters whose coarse phases align give NPD(t*) ≥ k+1 (01:366-395) | **REFUTED at its boundary case** (exactly two clusters) | Lean: `npd twoCliques 12 = 2`, while the merged map (12→2→1) gives `npd = 1` (scratch `merge_lowers_canon_depth`). Progress depth is 1 in both cases (`npdProgress_twoCliquesMerged`). Instrument: two 6-cliques read NPD 2 at an 80-100° offset and 0 once aligned (s1.C). REPRODUCED. Proof step 3 ("two such clusters… M_{k+1} ≥ 2") is a non sequitur: aligning α and β merges them and lowers M_{k+1}. |
| Cor 4.3: ΔNPD = 1 raises ρ by (1+β(k+1))/(1+βk), other factors held (01:412-418) | **PROVED** (trivial algebra) | `npdBoundary_richnessStrict` (OscillatoryStructuralCapitalGrowth.lean:180), `nestedStructuralRichness_mono` (UCP:94). The hostile control at :223 shows that without "other factors held" capital can fall. |
| Thm 6.2: gradient descent goes to full sync, I=1 and NPD=0 (01:582-603) | **PROVED** for the depth step only | Step 3 (sync ⇒ M₀ = 1 ⇒ NPD = 0) is `not_splits_of_coherent`, made explicit as scratch `npd_zero_of_synchronized`. "Trajectories generically converge to the synchronized global minimum" is not in Lean. Lean has convergence to the critical set (Capital.lean:21-24 names `kuramoto_converges_to_PLMs`). |
| Table row "NPD↑ with learning — Derived theorem" (01:1156); "NPD is now a theorem" (01:1180; 04:589) | **WRONG** | The chain fails at B1 (next row). No Lean theorem exists (§1.4). The canonical NPD falls to 0 under the joint learning flow: MEASURED (`experiments/lm_core/theory/joint_ascent/npd_dynamics.log:1-3`, 2026-09-28: final NPD 0 in 7/8 deterministic and 8/8 thermal seeds; with module-wise heterogeneous frequencies (±0.6), 4/8 seeds end at NPD 2, which is the regime in which phase-snapshot depth survives) and REPRODUCED (s2.E2: NPD 2→0 by t = 20, K ratio peaks at 1.008 and returns to 1.000). |
| Lemma B1(iii): K_intra/K_inter monotonically non-decreasing whenever τ_PLM > τ_cross and K < K_max; "any τ_PLM > τ_cross suffices" (04:136-195) | **WRONG** | The lemma's bounds as equalities (intra eligibility 1, cross 0.25, Kmax 10, K0 2, η 1) give K_in/K_out = 1 → 1.872 (t≈1.01) → 1.04 (t=12) → 1.00004 (t=40), strictly decreasing after the peak while both K < K_max (s2.E). REPRODUCED. Cause: the proof compares absolute rates. The true condition compares relative rates, τ_PLM/τ_cross > (σ_max/σ_min)²·[(K_max−K_out)/K_out]/[(K_max−K_in)/K_in], whose right side → ∞ as K_in → K_max (DERIVED). Whenever cross eligibility stays bounded below by a positive constant, K_out → K_max and the ratio → 1. The canon's own data agree: "K_ratio ~ 1.01-1.03" (04:633), "ratios remained near 1.0" (06:566-567). |
| Lemma B2: eigenvalue splitting, gap ≥ K_intra·μ_min − ε·ν (04:199-261) | **DERIVED** (standard first-order perturbation; Weyl, Davis–Kahan) | Not in Lean. Step 5 uses ν_{m−1} where Weyl needs ‖εL'_inter‖. This is minor. |
| Lemma B3: gap non-decreasing (04:272-287) | **WRONG** as a proof | A monotone lower bound does not make the gap monotone, and the factor (μ_min − (K_inter/K_intra)ν) can be negative. Its premise (B1) is false. |
| Lemma B4: Schur complement = coarsened Laplacian (04:291-315) | **DERIVED** to leading order | Mixes the projection PᵀLP with the Kron/Schur reduction, which agree only as ε → 0. The only Lean seed is the 3-unit Kron reduction `aEff = a + bc/(b+c)` (TriangleSeed.lean, 2026-11-10). |
| Lemma B5, Thm 5.1 Parts III-IV (04:319-387) | **ASSERTED** | No proof beyond citation of a constant. |
| Thm 6.1: NPD_spec = NPD_rec (04:456-492) | **ASSERTED; contradicted by the canon's own data** | 04:629-656 (NPD_spec 0 while NPD_rec 1); 06:566-580 (NPD from transient noise, not spectral tiers). Lean explicitly calls the spectral object different (NestedDepth.lean:70-72). |
| Def 3.3: spectral NPD by jump ratios λ_{k+1}/λ_k ≥ 1.5 (04:98-130) | Definition, **not invariant** under the uniform part of Hebbian learning | Tree couplings give distinct eigenvalues (1.6, 3.2, 4.0) with ratios 2.0 and 1.25. Adding 0.5·J shifts them to (5.6, 7.2, 8.0) with ratios 1.29 and 1.11, both below 1.5, so NPD_spec falls although the tree and the absolute gaps are unchanged (s2.H). REPRODUCED. |
| Thm 3.1: inter-cluster coupling growth rate (05:96-118) | **DERIVED** (a sum of per-edge lower bounds; correct under its hypotheses) | Not in Lean. |
| Thms 4.1 and 5.1: NPD increment time and time-average growth (05:146-215) | **ASSERTED** | They assume that enough inter-cluster coupling produces an increment, which is the merge premise refuted above. |
| Prop 7.1, Cor 7.2: ceiling NPD_max(kNN k=4) = 1 (05:411-436; 06:299-327) | **WRONG** as a prediction (canon's own data) | 06:529 reports NPD 2 on kNN k=4 ("prediction was wrong", 06:574). |
| Deep NPD Thm 4.1: NPD grows to HC(G) (06:269-430) | **ASSERTED** | Lemma 3.2 restates B1's monotone ratio (06:137). Lemma 3.3's own bound gives ⟨cos⟩ ≈ 0.27 < τ (06:181-184) and then hand-waves. Step 4 assumes NPD_rec = 2. Experimental table (06:527-537): 2 of 7 predictions failed (k=4 exceeded, k=16 short). It was measured with a different instrument (§3), on noise transients (06:566-572). The repo's `deep_npd_results.json` (494 bytes, 2026-02-10) is truncated after the first topology, mid-object at `"band_exists":`, so only the kNN k=4 row has a data file. MEASURED claim, data file NOT FOUND for 6 of 7 rows. |
| Cor 7.3: NPD(z) = m − 1 for m PLM clusters; "NPD increments … when a cluster splits" (14:760-781) | **WRONG** | Contradicts Def 1.7, which counts levels, not clusters, and the canon's own data: 10 clusters, NPD 1 (05:365). It also contradicts Prop 4.2, which places the increment at a merge, not a split. |

Two further refutations of Lean-side notes:
- **Depth is not monotone in τ.** `docs/NPD_LEAN_2026-07-07.md:160` says "Depth-level τ-monotonicity … TRUE physically". On the N = 16 zigzag chain the instrument reads NPD 0, 14, 14, 14, 14, 1, 1, 1 at τ_PLM = 0, 0.2, 0.303, 0.4, 0.5, 0.7, 0.9, 0.99 (s1.B). Raising τ from 0.5 to 0.7 lowers depth from 14 to 1. REPRODUCED. WRONG.
- **The spectral clamp has moved again.** `NPD_COMPLETE_2026-07-07.md:24-32` says the `.min(5)` clamp is live in `npd.rs:244`. The current `npd.rs` (2026-08-12 `912af13ad`) is uncapped, and the clamp survives only as the named variant `measure_npd_spec_v3_capped5` (`npd.rs:223,266-273`). MEASURED from source. That note is stale.

---

## 3. Is the Lean object the object the code measures?

| Instrument (code) | What it reads | Same as Lean `npd`? | Label |
|---|---|---|---|
| `compute_NPD_canon` (`coherence_lattice/metrics/canon_metrics.py:324-493`, 2026-08-12) | instantaneous phases, fixed adjacency, active mask; per level: cos gate τ_PLM = 0.30320246 (:41), BFS components (:392), stop if < 2 (:436), global PAS (:441), `npd = level+1` if ≥2 clusters and PAS ≥ τ_PAS (:452-453), σ-weighted circular-mean coarsening and "any edge" adjacency (:457-481), stop if no reduction (:484) | **Same control flow, PAS removed.** Every descent visits strictly decreasing sizes, so a `comp` map encodes it exactly, and Lean `npd` equals the instrument's structural count, shatter level included. The PAS-gated reading is ≤ structural. **Not formalized:** the coarsening geometry (nothing ties level k+1's graph to level k's means); the active mask; the multi-band circular mean. **K does not enter at all:** NPD is a function of (θ, a, adj) only. | DERIVED; inequality REPRODUCED (s1.D: 0 violations in 4000 random graphs and states). The terminal level was a shatter in 2526/4000 random states. |
| Meter v2 `npd_ms` (`experiments/lm_core/meter_v2/meter_v2.py:64-82`, 2026-09-29) | ensemble phase consistency (PPC over ≥128 settles), UPGMA, plateaus with 2 ≤ c < n and width ≥ 0.15 | **No.** It shares only the `npdProgress` guard. Any strictly decreasing plateau sequence can be written as a `comp` map, so NPD_ms = `npdProgress` of its own plateau map, but that is an encoding, not a theorem. The geometry is not formalized (NestedDepthProgress.lean:19-22 says so). | DERIVED |
| `measure_npd_spec_v3` (`lattice_engine/src/npd.rs:234`, 2026-08-12) | K-Laplacian eigengaps, `1 + #gaps` with gap > 10·median and > 0.3·max | **No.** Disclaimed at NestedDepth.lean:70-72. | MEASURED (source) |
| canon Def 3.3 spectral NPD (04:98-130) | eigenvalue jump ratios relative to a uniform baseline | **No.** Also differs from npd.rs. | DERIVED |
| `deep_npd_experiment.compute_npd` (`experiments/lattice_theory/deep_npd_experiment.py:224-294`, 2026-02-10), the source of the "NPD = 3 on grids" table | phase-difference **angle** < 0.3 rad (cos ≥ 0.955, not the cosine threshold 0.3), minimum cluster size 2 with orphans reassigned (default to cluster 0), per-cluster weighted PAS ≥ 0.75, **stops** at the first failing level, at most log₂N + 2 levels | **No.** It cannot shatter, and minimum size 2 forces halving, so log₂N holds for this instrument only. | DERIVED from source |
| `anatomy.py` NPD_rec (per NPD_COMPLETE §1.3) | phase histogram | not read this pass; per that audit, not this object | ASSERTED (by that audit) |
| Lean capital "depth" slots (§1.4) | level index, field, rank | **No.** Only `npdStructuralRichness` takes `npd comp n`, and it has only a nonnegativity theorem. | PROVED by reading |

Measured context, briefly; the measurement researchers own it:
- Meter v2 registered analysis (`.../meter_v2_registered/analysis.json`, 2026-09-29): `cue:NPD_ms` T1 0/6 units and `cue:Q_NPD_canon` identically 0 in v0.3. NPD_ms occupancy is 0-1.2 with no learning trend, and shuffled controls equal or exceed native. MEASURED.

Answer to (2): the Lean `npd` is the canon instrument's PAS-free recursion, as an abstract count over component numbers. It is not formalized geometry, and no measured NPD in current use, Meter v2 or Rust, is that object.

---

## 4. What theorem could make "nested depth rises under learning" true?

### 4.1 What rules out the canonical phase-snapshot NPD as the object

- **A synchronized snapshot has depth 0 whatever the couplings.** Scratch `npd_zero_of_synchronized`: if coherence is `cos(θa − θb)`, all θ are equal, τ ≤ 1 and the base graph is connected, then `npd system.componentCount n = 0`. PROVED (scratch). With canon Thm 6.2, any learning that drives a connected positive-coupling system toward synchrony drives canonical NPD to 0. This is MEASURED in npd_dynamics.log and REPRODUCED in s2.E2.
- **Canonical depth is non-monotone in exactly the wrong events.** Merging lowers it (§2). Shattering adds a level (`npd_eq_one_of_shatter`). A snowball chain with no modules reads N−2 (s1.A). REPRODUCED.
- **In a thermal state it reads fragmentation, not the tree.** On an 8-unit, 3-level coupling tree (K = 0.02/0.3/3.0 across/quad/pair), Langevin at D = 0.5 gives NPD_ms = 2, recovering the tree exactly (4 pairs, then 2 quads). The canonical snapshot reads NPD 0 in 240/256 samples. All 16 nonzero readings are 2, meaning "two halves, then shatter", which never sees the pairs (s3). At D ≤ 0.2 even NPD_ms reads 0-1, so a temperature window is needed. REPRODUCED.

So the theorem's object should be the coupling field's hierarchy, or a correlation (ensemble) readout of it, counted with `npdProgress` and not `npd`.

### 4.2 The candidate: T1, Hebbian copying of a tree

**Hypotheses.**
- V is finite with n = |V| ≥ 2, and `adj` is a base graph.
- A chain of partitions P₀ = {V} ≻ P₁ ≻ … ≻ P_L = singletons, the world's tree. `NestedFoldComplexity.FiniteRootedHierarchy` can carry it. Every block of every P_ℓ is connected by `adj` edges inside it.
- An input correlation C that is ultrametric for the chain on `adj` edges: C_ij = c_{ℓ(i,j)}, where ℓ(i,j) is the deepest level at which i and j share a block, and c₀ < c₁ < … < c_{L−1}.
- Learning K_{t+1} = (1−λ)K_t + ηC on `adj`, with K₀ constant, η > 0 and 0 < λ < 1.

**Conclusions.**
- (a) **Form.** K_t = a_t + b_t·C on `adj`, with a_t = (1−λ)^t k₀ and b_t from b₀ = 0, b_{t+1} = (1−λ)b_t + η.
- (b) **Exact levels.** For every t ≥ 1, every 1 ≤ ℓ ≤ L−1 and every τ ∈ (a_t + b_t c_{ℓ−1}, a_t + b_t c_ℓ], the gated components of K_t at τ are exactly the blocks of P_ℓ. This is an `NPDGeometricLevel n |P_ℓ|` with `parentOf` = block map.
- (c) **Cap.** No threshold produces any partition other than P₀…P_L.
- (d) **Rise.** The window widths b_t(c_ℓ − c_{ℓ−1}) are strictly increasing in t. So the γ-resolved progress depth D_γ(K_t) = #{ℓ ∈ 1..L−1 : b_t(c_ℓ − c_{ℓ−1}) ≥ γ} is nondecreasing and converges to #{ℓ : (η/λ)(c_ℓ − c_{ℓ−1}) ≥ γ} ≤ L−1.

**What is checked already** (scratch, standard axioms only):
- `splits_affine` and `coherentBond_affine`: `Splits adj (a + b·C) τ ↔ Splits adj C ((τ−a)/b)` for b > 0. This is the cap: learning of this form only slides along C's own filtration.
- `reachable_iff_same_block`: in-block bonds pass, cross-block bonds fail and blocks are internally connected, so gated reachability is exactly "same block". This is (b) given (a).
- `hebb_affine`: the step keeps the form a + b·C.
- `hebbB_succ_sub` (b_{t+1} − b_t = η(1−λ)^t) and `hebbB_strictMono`: the rise.

The missing assembly is bookkeeping: map the windows to a `comp` map and show `npdProgress comp n = D_γ`. A flat world (C constant) gives depth 0 for all t, by `splits_affine`. That is the honest content: **learning copies the world's depth; it does not create depth.** DERIVED, with kernel pieces REPRODUCED.

### 4.3 Companion results that carry the same tree (DERIVED; numbers REPRODUCED)

- **T3, spectral tiers.** For a balanced tree with block sizes s_ℓ and complete base graph, L_K is diagonalized by the tree's Haar vectors. The nonzero eigenvalues are λ_ℓ = Σ_{ℓ'<ℓ}(s_{ℓ'−1} − s_{ℓ'})c_{ℓ'} + s_{ℓ−1}c_ℓ, with gaps λ_{ℓ+1} − λ_ℓ = s_ℓ(c_{ℓ+1} − c_ℓ). Check: c = (0.2, 0.6, 1.0) and s = (8, 4, 2, 1) give (1.6, 3.2, 4.0), as computed numerically in s2.G. Under T1, λ_ℓ(t) = n·a_t + b_t·λ_ℓ(C). Gap-based tier counts rise with b_t; ratio-based ones (Def 3.3) can fall (s2.H). These tiers are relaxation rates, a ladder of timescales: the substrate-made version of the hand-built band ladder in AdaptationHorizon/DepthLaw. That is the H-MEM bridge, unproved.
- **T2, thermal readout (Gaussian regime).** Var(φᵢ − φⱼ) = D·R_eff(i,j), with R_eff(i,j) = 2/(s_{m+1}λ_{m+1}) + Σ_{ℓ≥m+2} 2(1/s_ℓ − 1/s_{ℓ−1})/λ_ℓ for LCA depth m. It decreases strictly in m exactly when c is strictly increasing, since R(m) − R(m+1) = (2/s_{m+1})(1/λ_{m+1} − 1/λ_{m+2}). Values 0.5, 0.5625 and 0.71875 match s2.G. So an ensemble readout recovers the tree inside a temperature window (s3). The canonical snapshot does not.
- **T1-EP, the learning rule the organism actually uses.** For a finite-configuration Gibbs family, the EP/likelihood step K += η(⟨A⟩_world − ⟨A⟩_model) is a gradient. `gibbsMetric_response` makes the gradient of a mean β times the covariance, so the log-likelihood's Hessian is −β² times the `GibbsMetric` covariance, which is PSD by `gibbsMetric_form_nonneg`. The likelihood is concave, and a realizable optimum matches the model's coherences to the world's: tree in, tree out. Monotone rise is not guaranteed along the path, only the endpoint depth.

### 4.4 Which existing Lean pieces carry these

| Piece | What it gives | Role | Gap |
|---|---|---|---|
| `NestedDepth` Layer A (`CoherentBond` with generic `w`, `splits_mono`, `splits_of_cut`) | gate, filtration and cut facts for any weight, coupling included | T1 (b), (c) | none; usable as is |
| `NPDGeometricLevel` (`NPDGeometricCoarsening.lean:25`) | the exact component-assignment interface | T1 (b) output type | a constructor from blocks (scratch `reachable_iff_same_block` is the core) |
| `NestedDepthProgress.npdProgress` | the right count: no shatter defect, one count per coarsening | T1 (d) | the plateau-to-`comp` assembly |
| `NestedFoldComplexity.FiniteRootedHierarchy` and the log sandwiches | the world's tree as an object; depth versus leaf-count bounds | T1 hypotheses; a balanced-tree ceiling | link from parent maps to partitions P_ℓ |
| `GibbsMetric` (2026-11-10): `gibbsMetric_form_nonneg` :160, `gibbsMetric_response` :179, `gibbsCov_prod_cross` :251, `tree_metric_offdiag` :326, `gibbsCov_unit_out` :382 | Fisher PSD (concavity of EP learning); the gradient is a covariance; exactly zero cross-covariance between blocks that share nothing; summing out a unit as a law of total covariance (coarse-graining) | T1-EP; T2 anchor at zero cross-coupling; T2 first-order response | finite configurations only; no Laplacian pseudo-inverse or R_eff in Lean |
| `TriangleSeed` (2026-11-10): `aEff = a + bc/(b+c)`, `tau_eq_mul_aEff` | 3-unit Kron reduction at low temperature: the seed of Lemma B4 and of R_eff | T2/T3 coarse-graining step | general Kron/Schur reduction |
| `CoherencePartition` (untracked; compiles) `union_deficit`, `union_pure_iff_cross` | exact additive test of whether a merge of two populations is "one tune" | readout-side level test for an agglomerative hierarchy on resultants (ensemble version of T2) | not in the library; equicorrelated block model only |
| `FamilyLottery` (2026-11-09) | birth and stray counts per class under a settle lottery | **does not carry nested depth**: it counts homes in one flat family | n/a |
| `AdaptationHorizon`, `DepthLaw` (`per_band_reach`, `bands_for_depth`) | "depth" = presentations back (temporal lag); one band per factor 3 | the reading side of T3/H-MEM, if the substrate's tiers supply the band clocks | different object from NPD; do not conflate |

### 4.5 Recommendation, briefly

Aim for T1 stated with `npdProgress` on the coupling field. The kernel core is already checked in scratch, so this is a small file. Then T3 (Haar diagonalization of tree Laplacians) and T2 (R_eff ordering) as the bridge to anything measured. Treat the canonical phase-snapshot NPD as retired for this purpose, and the canon's B1→B3→Thm 5.1→deep-NPD chain as refuted, not merely unproved. The open scientific question that no theorem in reach answers is whether depth can be **created** from a flat world. For example, can heterogeneous frequencies or a symmetry-breaking learning rule grow a tree that the inputs do not contain? Everything proved or provable here says depth is **copied**.

---

## 5. Files produced (scratch folder `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_lean/`)

- `ScratchNPD.lean` with `ScratchNPD_output.txt`: `npd_le_log_of_halving`, `npd_pred_chain`, `log_bound_fails_without_halving`, `npd_twoCliquesMerged`, `merge_lowers_canon_depth`, `npdProgress_twoCliquesMerged`, `npd_zero_of_synchronized`, `coherentBond_affine`, `splits_affine`. All compile against integrate2 with `[propext, Classical.choice, Quot.sound]`.
- `ScratchNPD2.lean` with `ScratchNPD2_output.txt`: `reachable_iff_same_block`, `hebb_affine`, `hebbB`, `hebbB_succ_sub`, `hebbB_strictMono`; same axioms.
- `coherence_partition_copy/` holds a byte-identical copy of the untracked `CoherencePartition.lean`, with `#print axioms` appended, and its compile output.
- `s1_canon_instrument_checks.py` with `s1_output.txt`: snowball chain, τ sweep, two cliques, random structural-vs-canon test. The read-only import of `canon_metrics.py` is run with `-B`.
- `s2_learning_and_depth.py` with `s2_output.txt`: the Lemma B1 counterexample, joint-flow erasure, T1 Hebbian depth, spin-wave R_eff, Def 3.3 shift.
- `s3_thermal_readout.py` with `s3_output.txt`: thermal readout by NPD_ms versus canon snapshots. Its read-only import of `meter_v2.py` is run with `-B`.

All Python runs used numpy only, single thread, under `nice`, each under 25 s. No organism code was run.
