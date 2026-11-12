# Nested depth for the current organism: a measurement that means something, and first numbers

Research report, 2026-11-12. I made no edits or git writes to any repository and ran no organism. I opened no file under
`foundation-runs/d1235` or `foundation-runs/d1244`. A listing of the Foundation `studies/` code folder showed the folder
names `d1235_bridge` and `d1244_confirm`; I did not open them.

Scripts and outputs are in the scratch folder `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_plan/`
(file list in section 10). Every numeric run used numpy only, a single thread and `nice -n 15`, and finished in under
3 minutes.

**Evidence labels**
- PROVED: kernel-checked; where and by what is given.
- MEASURED: a data file is present and was traced.
- REPRODUCED: recomputed by my own script.
- DERIVED: informal mathematics.
- ASSERTED: stated without support.
- WRONG: with the reason.
- NOT FOUND: no data could be located.

**Short paths**
- `FD` = `/Users/parzival/workspace/foundation-lean-integrate2` (HEAD `0937df2aa`, 2026-11-12).
- `ORG` = `FD/experiments/lm_core/organism`.
- `FR` = `/Users/parzival/workspace/foundation-runs`.
- `DESIGN` = `FD/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`.

---

## 0. Answer in one page

1. **The object is the coupling field, read at the level of homes.**
   - The nodes are the slots in use.
   - The edges are the second-order coupling between two homes through each layer they share: sensory units (keys),
     mouth units (answers), both together (the whole body matrix C), bells (context rows) and the successor table.
   - Registers are never coupled to each other directly (`ORG/body.py:94`). This reduction is therefore the only way K
     relates one memory to another.
   - Both measures read this object (section 1). DERIVED.
2. **Candidate B, D_tree, passes every planted test in the organism's own format.**
   - D_tree is the depth of the tree of reproducible, separated clusters of the home graph:
     - separation is measured by a single-linkage lifetime ratio;
     - reproducibility is checked across two independent halves of the shared layer;
     - a level counts only where a cluster branches.
   - It reads **0** on identical homes (fully synchronised), random homes, birth-like keys, rings, tori, smooth continua,
     the complete graph and ER graphs. It also reads 0 under every bond-shuffle null: all 120 draws on the 24 planted
     cases that carry a null.
   - It reads **1** on flat modules, on modules in a background, and on a precision-only core/periphery.
   - It reads **2, 3 and 4** on planted trees of those depths when the separation ratio R is 1.5. With R = 2 a level
     whose own separation is under 2 drops out.
   - Its graded form D_tree_cont rises smoothly between those integers.
   - REPRODUCED (s07).
3. **Candidate A, D_spec, cannot read this organism.**
   - D_spec counts nested relaxation-rate tiers of the same graph (npd_defs' D_struct on the physical second-order
     coupling).
   - It reads 0 on "modules plus a background of singletons".
   - In a dense similarity hierarchy, the inner tiers are not separated in rate even when they are separated in
     similarity.
   - It is certified on coupling graphs (two modules 1, 4×4×4 hierarchy 2), but on the organism it reads 0 in keys and
     body in 20 of 20 organisms. It reads 0 or 1 in answers and rows. Its readings on the successor table are unstable
     (0 to 3).
   - REPRODUCED (s07, s08), DERIVED (section 2.2).
4. **What the organism has is one level of modules, made by learning.**
   - I measured 20 saved organisms: 1, 16, 24, 32 and 64 back; 768 to 32,768 trials; 2 to 4 seeds per cell.
   - D_tree is **0 at birth in all 20**, from the saved birth couplings.
   - It is **≥ 1 in keys, answers, body and rows of all 20 trained organisms** at R = 2.
   - The bond-shuffle null reads 0 in 598 of 600 draws.
   - The modules are the world's own partitions: cue families in the keys, action groups in the answers, and class rows
     shared by both targets in the context rows (11.218's tetrahedron).
   - MEASURED (saved files), REPRODUCED.
5. **Nested depth of 2 is present only weakly, in two places.**
   - **Context rows: class ⊃ target.** A class's rows split by target. The target part is 1.4–7.7% of a row's power and
     is reproducible across independent halves of the homes (r = 0.2–0.9).
     - The sub-level's separation ratio is mostly between 1.5 and 3.
     - D_tree(rows) is therefore ≥ 2 at R = 1.5 in 19 of 20 organisms (3 in one), 2 at R = 2 in 5 of 20, and 1 at
       R = 3 in 19 of 20.
     - Graded D_tree_cont(rows) is 1.35–2.02.
   - **Keys of 2 of the 4 one-back organisms** (D_tree 2 at every R). In 2 of the 6 one-back families examined
     (PG_K32_1401–1403), the tiny residual of the family key (≤ 1.4% of its power) clusters by class (p ≤ 0.001). Its
     cause is not identified.
   - Elsewhere the within-family key structure is a precision gradient that follows the key-wear law: precision tracks
     log(wins) with r ≥ 0.45 in 16 of 20 families. The branching rule rightly does not count it.
   - REPRODUCED (s06, s08).
6. **Nested depth does not grow with context depth.**
   - Rows D_tree_cont at equal training (P256) is 1.71 at 16 back, 1.55 at 24 and 1.72 at 32.
   - At 64 back (P120) it is 1.88 and 1.55.
   - Keys, answers and body read 1.0 at every depth.
   - The context is read in the bell band whose time scale matches the lag: the fastest band at 1 back, band 3 of 6 at
     16–32 back, band 4 at 64 back.
   - Adjacent heavy bands carry *the same* partition (adjusted Rand index 0.74–1.0), not a coarser and a finer one.
     The band ladder is a temporal address, not a nesting.
   - MEASURED and REPRODUCED (s08, s09).
7. **Nested depth may rise slightly with training, and only in the rows.**
   - The seed-matched pairs are:
     - 16 back, seed 105: P48 → P256, 1.40 → 1.59 and 1.72;
     - 32 back, seed 105: P256 → P512, 1.75 and 1.86 → 2.00;
     - 32 back, seed 106: P256 → P512, 1.56 → 1.92.
   - All three pairs rise, by 0.14–0.36. That is the same size as the path-to-path range inside a cell (0.24 at 16
     back and 0.30 at 32 back, both at P256).
   - The rise is the class ⊃ target sub-level sharpening (its separation ratio grows). The target part of the rows does
     not grow (0.053 → 0.051 on seed 105).
   - There are three pairs and one to three organisms per cell. This is a lead, not a result. REPRODUCED.

**Recommendation (section 8).** Do not put a depth factor into the one-function law yet.
- The organism's robust nested depth is 1 everywhere, so (1 + β·D) would be a constant.
- If a "complexity" term is wanted, **D_tree_cont on the coupling field** (per channel, rows first) is the measure that
  can carry the word. It is certified, nulled, swept over its threshold and graded.
- Present it as **copied depth**. Everything measured here, and npd_lean's T1, says learning copies the world's tree.
  Nothing here shows depth being created.
- The preregistration draft in section 7 states the census the lead can run on every saved organism.

---

## 1. The object: what in the current organism could be nested

### 1.1 The organism's coupling field (read from code)

**The unit list** is [sensory (width) | mouth (width) | registers × 2 hidden units] (`ORG/body.py:31-34`).

**The matrix C** is Hermitian and complex. Only these blocks are allowed (`body.py:80-100`):
- keys, sensory↔hidden (`body.py:70`);
- answers, hidden↔mouth (`body.py:73`);
- the bond inside a register.

Register↔register coupling is forbidden (`body.py:94`).

**At birth** only the keys are nonzero, random, with spread 0.3 (`body.py:104-110`). A copy is kept as
`filing.birth_couplings` (`ORG/filing.py:168`).

**Two further learned blocks.**
- **Context rows** `body.ctx_w` (registers × bells). There are 768 bells: 6 bands × 128 slots. `substrate.bank_slot`
  gives each bell's slot and `substrate.bank_rate` its band. The study code reads these at
  `ORG/studies/d1218_shape/shape_probe.py:498-505`.
- **The successor table** `body.sup` (registers × registers). It is a delta rule from the fast bells' strikes to the
  next home (`ORG/organism.py:2097-2110`). It is the one learned home→home coupling.

MEASURED (code read).

### 1.2 The home graph (DERIVED)

**Second-order coupling.** Two homes interact only through a layer they both couple to. Take a layer with units s and
register blocks X_m (2 × f). Its second-order effective coupling between registers m and n is Σ_s C[m,s] C[s,n]. Its
size, taken over the 2 × 2 unit block, is

  G[m, n] = ‖X_m X_nᴴ‖_F.

This is the Kron/Schur reduction to second order with unit stiffness: the many-unit version of TriangleSeed's
`aEff = a + bc/(b+c)`. It is phase-invariant, which it must be (`body.py:21-25`). The normalised form is

  S[m, n] = G[m, n] / √(G[m, m] G[n, n]) ∈ [0, 1].

S = 1 means the two homes are made of the same couplings up to a phase.

**Channels.**

| Channel | Shared layer (features) | Meaning |
|---|---|---|
| keys | 64 sensory units, complex | which cue lights the home |
| answers | 64 mouth units, complex | what the home says |
| body | both IO layers, 128 | the Kron reduction of the whole C onto the homes |
| rows | 768 bells, real | which earlier homes it listens for, in which band |
| sup | the homes themselves | what follows the home |
| birth | sensory at birth | the birth keys; answers and rows are zero at birth |

### 1.3 Why not the older objects

- **Phase snapshots** read fragmentation, not nesting. In this body they read 0 or 2 by construction (npd_measured §4).
- **NPD_ms** needs settles. Running the organism was not allowed, and NPD_ms has a ring false positive (npd_defs §5.9).
- The coupling field is where learning writes, so a depth of nested coupling must be read there.

The cost of this choice is that D_tree and D_spec say nothing about dynamics or function (section 9).

---

## 2. The two candidates

### 2.1 Candidate B, D_tree: the tree of reproducible, separated, branching clusters

Code: `npd_plan/scripts/measures.py` (`single_linkage`, `separated`, `branching_depth`, `d_tree_multi_from_pairs`).

**Definition.**

1. **Two independent estimates.** Split the shared layer's features at random into halves A and B. G is a sum over the
   layer's units, so S_A and S_B are two independent estimates of the same similarity.
2. **Separation.** On each half, build the single-linkage dendrogram of d = 1 − S. A cluster v with 2 ≤ |v| < n has
   lifetime ratio

   ρ(v) = gap(v) / bottleneck(v),

   where gap is the smallest distance from v to any outside node and bottleneck is the largest edge of v's minimum
   spanning tree.
   - v is **separated at R** if ρ(v) ≥ R.
   - Identical members (bottleneck 0) with a positive gap count as ρ = ∞.
   - A cluster that joins its parent at distance 0 is not separated.
3. **Reproducibility.** A separated cluster of A counts if B has a separated cluster with Jaccard overlap ≥ J. Node
   labels are shuffled before each clustering, so exact ties are broken at random and cannot reproduce.
4. **Depth.** D_tree is the depth of the laminar family of reproducible separated clusters. A step counts only where a
   cluster **branches**, that is, holds at least two disjoint sub-clusters. Top-level clusters count with no
   condition. The value reported is the median over 10 random halvings.
5. **Graded form D_tree_cont.** Use the same tree, built at R_min = 1.5. Each counted level weighs
   min(1, ln ρ / ln R₀) with R₀ = 4. A cluster with a single sub-cluster takes the larger of its own weight and its
   child's.

**Parameters.**
- Primary: R = 2, J = 0.9, 10 halvings.
- Reported across R ∈ {1.5, 2, 3, 4} and J ∈ {0.8, 0.9}.
- R is scale-free (a ratio of distances), so one value means the same thing at every level.

**What each part buys.**
- The ratio is scale-free.
- Single linkage makes ρ ≈ 1 on any continuum, so rings and tori read 0. Average-linkage height ratios did not do
  this (s01: the ring read 2).
- Reproducibility removes noise clusters.
- The branching rule stops a tight core inside a loose shell from counting as a level (s06 A: such a family read 2
  before the rule and 1 after).
- The branching rule is the analogue of Lean's `npdProgress` guard "2 ≤ comp n < n" (`FD/Foundation/Rung0_Substrate/NestedDepthProgress.lean:34`).
  A level must both split and coarsen.

**Invariances.**
- Global phase, and each home's own phase.
- Each home's scale, because S is normalised.
- Relabelling.
- Representation: a home of two identical units equals one unit.

**Cost.** O(n²f) for the Grams and O(n² log n) per dendrogram. With n = 48–97 homes it takes 1–4 s per channel.

**How the rule was arrived at.** This must be stated (labels: REPRODUCED for each step).
- s01 used UPGMA height ratios. A smooth ring read 2.
- s01b used gap over nearest-neighbour spacing. Unions of modules were counted as modules: flat 4 read 2, tree 2×3×4
  read 5.
- s01c and the first organism pass (s05) used the single-linkage ratio with longest chains. In the organisms, keys read
  depth 3–5, and s06 showed that most of that was a precision gradient. The core/periphery plant reproduced the
  artifact (D = 2).
- **The branching rule was then added, after the organisms had been read.** Certification was re-run with it (s07)
  and every organism was re-measured (s08).
- The numbers in sections 3–5 are s07/s08. The earlier outputs are kept. Because the rule was chosen after seeing
  organism data, these 20 organisms are a development set. The preregistration in section 7 judges the census on the
  organisms not used here.

### 2.2 Candidate A, D_spec: nested relaxation-rate tiers

**Definition.** npd_defs' D_struct (`research_2026-11-12/npd_defs/candidates.py:32-85`, imported read-only), run on
the physical second-order coupling G:
- normalised Laplacian;
- a candidate scale m where λ_{m+1} ≥ R λ_m;
- clusterable when k-means on the slow modes reaches between-share ≥ 0.9;
- partitions nested at ≥ 0.95;
- longest chain.

The graded form is npd_defs' D_cont. Two sensitivities are reported: D_spec on S² at R = 2, and, for sup, D_spec on
the direct coupling |sup| + |sup|ᵀ.

**Why it fails on this organism (DERIVED, checked in s03).**
- **Rates are compressed in a dense graph.** Take a two-level block hierarchy on a complete graph: n nodes, families of
  s_fam, units of s_unit, couplings c₀ < c₁ < c₂ across families, across units and within units. Its Laplacian
  eigenvalues are:
  - family contrasts: n·c₀;
  - unit contrasts within a family: (n − s_fam)·c₀ + s_fam·c₁;
  - modes within a unit: (n − s_fam)·c₀ + (s_fam − s_unit)·c₁ + s_unit·c₂.

  A mode's rate is set by block sizes times couplings, not by the couplings alone.
  - With similarities (0.1, 0.4, 0.9) and sizes (64, 32, 8), the tiers are 6.4, 16.0 and 20.0. The inner ratio is
    1.25, although the similarity levels are well separated.
  - s03 measured this on a planted 2×4 tree. On S the normalised-Laplacian eigenvalues were 0.94–0.97 against 1.03;
    on S² they were 0.83–0.89 against 1.04. No rate-ratio threshold of 1.5 or more can see that inner level.
  - Nested *similarity* (what homes are made of) and nested *time scales* (how fast they relax together) are different
    objects. They coincide only when inner couplings exceed outer ones by more than the outer/inner block-size ratio.
- **Modules plus background.** D_struct needs the whole graph partitioned into m clusters. A background of singletons
  (each context home is a cue of its own) is not clusterable, so two families among 32 context homes read 0 (s07).

### 2.3 Nulls

- **Bond shuffle (primary).** Each home's bonds are permuted over the features, with the same permutation for its two
  units. Each home keeps its values and norm; alignment between homes is destroyed. This is "the same couplings with
  shuffled bonds". 5 draws per case and channel (6 halvings for D_tree).
- **Strength-preserving rewiring** of the similarity graph by double swaps. It keeps each home's strength. For D_tree,
  each half gets an independent swap sequence; one shared sequence plants shared structure and reads 1–3 (s01c), so it
  is not a valid null. This null reads 1 in a minority of draws on several plants (section 3), because strength
  heterogeneity is itself structure to D_tree. I treat it as a weaker, secondary null.
- **Birth.** The same homes' couplings at birth.

---

## 3. Certification on planted examples (REPRODUCED, `s07_certify.out`)

**The planted homes** are in the organism's format: n homes × 2 units × f = 64 complex features. Each home's two units
hold one vector up to a random complex factor, as the trained organism's one-bond share ≈ 1 has it, plus noise.

**Nested trees.** A home is Σ_ℓ w_ℓ · code(its block at level ℓ), with random phase codes. Leaf blocks hold 3–16
copies.

**Organism-like plant.**
- Two families with key = target code. Each has four class units of 1–5 copies, whose answer is the action code.
- Three weak-mixed-answer "dark" homes per family.
- 32 context homes with their own keys and rule answers.

**Graphs.** For the plain-graph rows, D_spec reads K itself and D_tree reads the rows of K as profiles.

In the table, "D_tree" is J = 0.9 at R = 1.5/2/3/4, with D_tree_cont in brackets. "D_spec" is on G at
R = 1.5/2/3/4, with D_spec_cont in brackets.

| Planted case | Expected | D_tree | D_spec | Bond-shuffle null (D_tree, D_spec) |
|---|---|---|---|---|
| identical homes (sync) | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| sync + noise 0.05 | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| random homes (birth-like) | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| smooth ring | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| ring, sharper decay | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| smooth 8×8 torus | 0 | 0/0/0/0 (0) | 0/0/0/0 | 0, 0 |
| flat 4 × 16, noise 0.3 | 1 | 1/1/1/1 (1.00) | 1/0/0/0 (0.49) | 0, 0 |
| 2 blocks + 32 singletons | 1 | 1/1/1/1 (1.00) | **0/0/0/0** | 0, 0 |
| core/periphery (precision only) | 1 | 1/1/1/1 (1.00) | 0/0/0/0 | 0, 0 |
| tree 2×4, noise 0.3 | 2 | 2/2/1/1 (1.60) | 1/0/0/0 (0.45) | 0, 0 |
| tree 2×4, noise 0.1 / 0.6 / 1.0 | 2 | 2/2/1/1, 2/1/0/0, 1/0/0/0 | 1/1/1/0, 1/1/1/0, 1/1/0/0 | – |
| tree 2×4, inner weight 0.3 / 0.15 | 2 | 2/2/2/2 (2.00) both | 1/1/1/1 | – |
| tree 2×3×4 | 3 | 3/2/1/1 (2.30) | 1/1/0/0 | 0, 0 |
| tree 2×2×2×2 | 4 | 4/3/1/1 (2.64) | 1/1/0/0 | 0, 0 |
| organism-like, keys + answers | 2 | 2/2/1/1 (1.80) | **0/0/0/0** | 0, 0 |
| organism-like, keys only | 1 | 1/1/1/1 | 0/0/0/0 | 0, 0 |
| organism-like, answers only | 1 | 1/1/1/1 | 1/0/0/0 | 0, 0 |
| product 2 targets × 4 actions (a cross, not a tree) | 1 | 1/1/1/1 | 1/0/0/0 | 0, 0 |
| product, key weight 2 (target-first tree) | 2 | 2/2/2/1 (2.00) | 1/1/1/1 | 0, 0 |
| graph: complete; ER(64, 0.15); ring k = 4 | 0 | 0 | 0 | 0, 0 |
| graph: 8×8 torus | 0 | 1/0/0/0 (0.50) | 0 | 0, 0 |
| graph: two modules (1 / .05) | 1 | 1/1/1/1 | 1/1/1/1 | 0, 0 |
| graph: 4×4×4 (1 / .02 / .0005) | 2 | 1/0/0/0 | **2/2/2/2** | 0, 0 |
| graph: 4×4×4 (1 / .1 / .01) | 2 | 1/0/0/0 | 2/2/1/0 (1.57) | 0, 0 |

**The bond-shuffle null** read 0 in every draw of every planted case for both measures.

**The rewiring null** read 0 for D_spec everywhere. For D_tree it read 1 in some draws:

| Case | Draws reading 1 (of 5) |
|---|---|
| ring, sharper decay | 4 |
| core/periphery | 3 |
| tree 2×3×4 | 1 |
| 2 blocks + 32 singletons | 1 |
| two modules | 1 |
| each organism-like plant | 1 |

**Reading.**
- D_tree meets the requirements on profile data:
  - zero for sync, random and continua;
  - 1 for flat modules;
  - it rises with planted depth;
  - its threshold dependence is shown, and the graded form is monotone in depth;
  - the matched null reads 0.
- **R = 2 undercounts a level whose own lifetime ratio is under 2.** Here the 2×3×4 and 2⁴ plants have inner ratios
  of about 2.3–3.4, which pass R = 2 only partly; that level then needs R = 1.5. This is why the graded form and the R
  sweep must be reported with the integer.
- D_tree applied to a plain graph's adjacency rows is not its object: two-step neighbourhoods blur a hierarchy of
  graphs. D_spec is the measure for plain coupling graphs.
- D_spec does what it should on coupling graphs. It reads 0 on modules in a background, which is the organism's
  situation.

---

## 4. The saved organisms

### 4.1 What was read

The loader is `npd_plan/scripts/stubload.py`.
- It unpickles `*.final.pkl` with every organism class replaced by an inert stub, so no organism code is imported.
  The studies' own loader imports `lm_core.organism.gate` (`shape_probe.py:626-634`).
- It reads `body.C`, `body.ctx_w`, `body.sup`, `substrate.bank_slot`, `substrate.bank_rate`, `filing.in_use` and
  `filing.birth_couplings`.

Labels follow the study rules (`shape_probe.py:134-157`; `d1224_copies/copies_count.py:25-61`):
- cue: the cue the home won most;
- family: at least 2 target wins;
- class: the context class it most often answered right;
- live/dark: own-class mean match ≥ +0.30 or ≤ −0.15 at the last evaluation.

**Check.** On PG_K32_1401 my labels give 15 dark and 33 live family homes. 11.218 counts 5 + 10 dark
(`DESIGN:23809`). MEASURED, matches.

| Cell | Organisms | Back | Trials (P) | Target accuracy |
|---|---|---|---|---|
| physics gate (K = 32) | PG_K32_1401–1404 (`FR/d1215/runs_pg`) | 1 | 32,768 | 0.994–1.000 |
| early stage | S3_D16_P48_105 (`FR/d1215/smoke3`; arm identical to the ladder by its `extra` dict) | 16 | 768 (P48) | 0.664 |
| ladder | L16_105_t0, L16_105_t1, L16_106_t0; L24_105_t0, L24_106_t0; L32_105_t0, L32_105_t1, L32_106_t0 (`FR/d1215/runs_ks`) | 16, 24, 32 | 4,096 (P256) | 0.987–0.997 |
| long | HZ32_105_t3, HZ32_106_t3 (`FR/d1215/runs_ks`) | 32 | 8,192 (P512) | 0.990 |
| 64 back | C64d_105_t0, C64d_106_t0, C64f_1301–1303 (`FR/d1215/runs64_ks`) | 64 | 1,920 (P120) | 0.672–0.969 |

Training stages with couplings are limited to **birth**, **P48**, **P256** and **P512**. Every saved organism is an
end-of-run state; the traces hold evaluations at checkpoints but no couplings. The extracted arrays are in
`npd_plan/org/*.npz`.

### 4.2 D_tree by channel (REPRODUCED, `s10_table.out`)

Cells show D_tree at J = 0.9 for R = 1.5/2/3/4, with D_tree_cont in brackets.

| Organism | Back | Homes | keys | answers | body | rows | sup | birth |
|---|---|---|---|---|---|---|---|---|
| PG_K32_1401 | 1 | 84 | 2/1/1/1 (1.35) | 1/1/1/1 (1.00) | 2/1/1/1 (1.59) | 2/1/1/1 (1.73) | 1/0/0/0 (0.93) | 0 |
| PG_K32_1402 | 1 | 85 | **2/2/2/2** (1.69) | 1/1/1/1 | 2/1/1/0 (1.71) | **2/2/2/1** (2.00) | 1/1/0/0 (0.77) | 0 |
| PG_K32_1403 | 1 | 77 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 (1.00) | 1/1/1/0 | 0 |
| PG_K32_1404 | 1 | 86 | **2/2/2/2** (2.00) | 1/1/1/1 | 2/1/1/1 (1.67) | 2/1/1/1 (1.69) | 1/0/0/0 (0.55) | 0 |
| S3_D16_P48_105 | 16 | 48 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 2/1/1/0 (1.40) | 1/1/1/0 | 0 |
| L16_105_t0 | 16 | 53 | 1/1/1/1 | 1/1/1/1 | 1/1/1/0 (0.99) | 2/1/1/1 (1.59) | 1/1/0/0 | 0 |
| L16_105_t1 | 16 | 62 | 1/1/1/1 | 1/1/1/1 | 2/1/1/1 (1.40) | 2/2/1/1 (1.72) | 1/1/1/0 | 0 |
| L16_106_t0 | 16 | 67 | 1/1/1/1 | 1/1/1/0 | 1/1/1/1 | 2/2/1/1 (1.83) | 1/1/0/0 | 0 |
| L24_105_t0 | 24 | 63 | 1/1/1/1 | 1/1/1/1 | 1/1/1/0 | 2/1/1/1 (1.66) | 1/1/1/1 | 0 |
| L24_106_t0 | 24 | 81 | 1/1/1/1 | 1/1/1/1 | 2/1/1/1 (1.00) | 2/1/1/1 (1.45) | 1/0/0/0 (0.67) | 0 |
| L32_105_t0 | 32 | 70 | 1/1/1/1 | 1/1/1/0 | 1/1/1/0 | 2/1/1/1 (1.75) | 1/1/1/0 | 0 |
| L32_105_t1 | 32 | 71 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 2/1/1/1 (1.86) | 1/1/1/1 | 0 |
| L32_106_t0 | 32 | 71 | 1/1/1/1 | 1/1/1/1 | 1/1/1/0 | 2/1/1/1 (1.56) | 0/0/0/0 (0.50) | 0 |
| HZ32_105_t3 | 32 | 66 | 1/1/1/1 | 1/1/1/1 | 2/1/1/0 (1.48) | 2/2/1/1 (2.00) | 1/1/1/0 | 0 |
| HZ32_106_t3 | 32 | 97 | 1/1/1/1 | 1/1/1/1 | 2/1/1/0 (1.25) | 2/2/1/1 (1.92) | 1/0/0/0 (0.53) | 0 |
| C64d_105_t0 | 64 | 67 | 1/1/1/1 | 1/1/1/1 | 1/1/1/1 | 2/1/1/1 (1.75) | 1/1/1/1 | 0 |
| C64d_106_t0 | 64 | 65 | 1/1/1/1 | 1/1/1/1 | 1/1/1/0 | 2/1/1/1 (2.02) | 1/1/1/1 | 0 |
| C64f_1301 | 64 | 66 | 1/1/1/1 | 1/1/1/1 | 1/1/1/0 | 2/1/1/1 (1.35) | 1/1/1/0 | 0 |
| C64f_1302 | 64 | 74 | 1/1/0/0 (0.87) | 1/1/1/1 | 1/1/0/0 (0.83) | 2/1/1/1 (1.46) | 1/1/0/0 | 0 |
| C64f_1303 | 64 | 69 | 1/1/1/0 (0.99) | 1/1/1/1 | 1/1/1/0 (0.96) | 3/1/1/1 (1.85) | 1/1/1/1 | 0 |

**Birth reads 0 in all 20 organisms.**

**Bond-shuffle null** (5 draws per organism and channel, R = 2):
- D_tree reads 0 in 598 of 600 draws: one 0.5 and one 1, both in sup.
- D_spec reads 0 in 594 of 600: PG_K32_1403 rows in 4 draws, and sup in 2.

MEASURED (saved couplings) and REPRODUCED (`s08a–e.json`).

### 4.3 D_spec by channel (REPRODUCED)

| Channel | D_spec on G at R = 2 over the 20 organisms |
|---|---|
| keys | 0 in 20 |
| body | 0 in 20 |
| birth | 0 in 20 |
| answers | 1 in 12, 0 in 8 |
| rows | 1 in 16, 0 in 4 |
| sup (profile Gram) | 0–3 (R = 1.5: 0–3; R = 3: 0–2) |
| direct \|sup\| | 0 or 1 (2 once at R = 1.5) |

The full table is in `s10_table.out`. This is section 2.2's limit, seen in the organism: the families are modules in a
background of single-cue homes.

### 4.4 What the levels are made of

**Level 1** is the world's own partitions. It is labelled by composition of the reproducible clusters (`s05*.json` and
`s08*.json`, field `reproducible_clusters_R2_split0`).

| Channel | What a top-level cluster is |
|---|---|
| keys | a target family (one key per family: 11.218's codebook) |
| answers | an action group: context and filler homes of an action together with the family units that answer it |
| rows | a class: the live family homes of class j under both targets (11.218: same-class rows across targets have cosine 0.954–0.978) |
| body | a family, or a (target, class) unit. Target × action is a cross, and the plant shows a cross reads 1 (section 3) |

REPRODUCED.

**Level 2 in the rows is class ⊃ target** (s06 C). Columns: cosines of live family rows; the target part's share of a
class row's power; the correlation of the target difference between two halves of each unit's homes.

| Organism | Same class, same target | Same class, other target | Other class | Target part share | Reliability |
|---|---|---|---|---|---|
| PG_K32_1401 | 0.988 | 0.969 | −0.275 | 0.020 | 0.24, 0.90, 0.45, 0.33 |
| PG_K32_1402 | 0.912 | 0.883 | −0.282 | 0.052 | 0.57, 0.42, 0.20 |
| PG_K32_1403 | 0.985 | 0.977 | −0.190 | 0.014 | 0.46, 0.36, 0.47, 0.29 |
| L16_105_t0 | 0.971 | 0.927 | −0.273 | 0.060 | 0.62, 0.60, 0.74 |
| L32_105_t0 | 0.974 | 0.939 | −0.290 | 0.053 | 0.73, 0.77 |
| L32_106_t0 | 0.884 | 0.873 | −0.259 | 0.077 | 0.52, 0.65, 0.55, 0.21 |
| HZ32_105_t3 | 0.980 | 0.934 | −0.277 | 0.051 | 0.71, 0.74, 0.78, 0.85 |
| C64d_105_t0 | 0.973 | 0.916 | −0.295 | 0.072 | 0.67, 0.51 |
| C64f_1301 | 0.958 | 0.923 | −0.298 | 0.062 | 0.36, 0.53 |

- A class row carries a small, reproducible target-specific part: 1.4–7.7% of its power.
- Its separation is weak, with lifetime ratio mostly 1.5–3. So it counts at R = 1.5, partly at R = 2, and not at
  R = 3.
- The world's rule is (class, target) → action. The rows copy the class strongly and the target weakly.

REPRODUCED.

**Level 2 in the keys is mostly not content** (s06 B). Inside each target family I took the key centre (top
eigenvector), each home's precision a = |⟨v_h, centre⟩| and its residual.

*Precision.*
- a correlates with log(training wins), r ≥ 0.45, in 16 of 20 families (r = 0.47–0.87).
- Live homes are more precise than dark ones (for example 0.982 against 0.936 on L32_105_t0, target 8).
- This is the key-wear law (11.230): a key is the average of its hearings.
- Before the branching rule, D_tree counted this core/periphery as depth 3–5 (s05). After it, D_tree counts it as
  depth 1.

*Class in the residual.* The residual clusters by class in 2 of 20 families, both one-back:

| Family | Residual class gap | Permutation p | Residual share of key power |
|---|---|---|---|
| PG_K32_1401, target 33 | 0.237 | 0.001 | ≈ 0.4% (precision 0.998) |
| PG_K32_1402, target 32 | 0.088 | < 0.0005 | ≈ 1.4% |

- In the other 18 families, p ≥ 0.17.
- The class residual does not point toward the class's context homes' keys: 0.123 vs 0.116 and 0.128 vs 0.120 for
  own vs other class, with only 0.45 and 0.59 of homes on the own side. So it is not context leaking into the key
  through the sensory layer.
- Its cause is not identified. A lineage effect (copies of a unit born from one another by sibling search) is my
  guess: ASSERTED, not tested.
- This is what D_tree = 2 at every R in PG_K32_1402 and 1404 keys reads. 1404 was not in s06, so that attribution is
  inferred there.

**The bell bands hold an address, not a nesting** (s09). Each column is the share of family-row power in that band;
band 0 is the fastest (rate 0.0303), band 5 the slowest (rate 0.000125); the bands are a factor 3 apart.

| Organism | Band 0 | Band 1 | Band 2 | Band 3 | Band 4 | Band 5 |
|---|---|---|---|---|---|---|
| PG_K32_1401 (1 back) | **0.868** | 0.060 | 0.018 | 0.011 | 0.014 | 0.028 |
| L16_105_t0 (16 back) | 0.013 | 0.012 | 0.250 | **0.534** | 0.127 | 0.064 |
| L32_105_t0 (32 back) | 0.011 | 0.011 | 0.012 | **0.543** | 0.321 | 0.103 |
| HZ32_105_t3 (32 back, P512) | 0.012 | 0.010 | 0.010 | **0.618** | 0.255 | 0.094 |
| C64d_105_t0 (64 back) | 0.008 | 0.009 | 0.011 | 0.014 | **0.729** | 0.229 |
| C64f_1301 (64 back) | 0.011 | 0.013 | 0.012 | 0.015 | **0.684** | 0.264 |

- Inside each band, D_tree of the rows is 1. The exceptions are 2 in two bands of HZ32_105_t3, 1.5 in one band of
  C64d_105_t0, and 0.5 in the near-empty fastest band of L16_105_t0 and L32_105_t0.
- The two heaviest adjacent bands carry the same partition: adjusted Rand index 1.00 between bands 3 and 4 of L32,
  1.00 between 4 and 5 of HZ32, and 0.74 between 4 and 5 of C64d.
- There is no slow-coarse / fast-fine pair. The conceptual NPD of the 2025 chat ("each faster PLM sits under a slower
  PLM", npd_defs T0) is **not present** in the context store as built.

REPRODUCED.

### 4.5 Depth and training (REPRODUCED; cell means with the range in brackets)

| Cell | n | keys cont | answers cont | body cont | rows cont | rows D_tree at R = 2 | rows D_tree at R = 3 | birth |
|---|---|---|---|---|---|---|---|---|
| 1 back, P512 (PG) | 4 | 1.51 (1.00–2.00) | 1.00 | 1.49 (1.00–1.71) | 1.61 (1.00–2.00) | 1, 2, 1, 1 | 1, 2, 1, 1 | 0 |
| 16 back, P48 | 1 | 1.00 | 1.00 | 1.00 | 1.40 | 1 | 1 | 0 |
| 16 back, P256 | 3 | 1.00 | 1.00 | 1.13 (0.99–1.40) | 1.71 (1.59–1.83) | 1, 2, 2 | 1, 1, 1 | 0 |
| 24 back, P256 | 2 | 1.00 | 1.00 | 1.00 | 1.55 (1.45–1.66) | 1, 1 | 1, 1 | 0 |
| 32 back, P256 | 3 | 1.00 | 0.99 | 0.99 | 1.72 (1.56–1.86) | 1, 1, 1 | 1, 1, 1 | 0 |
| 32 back, P512 | 2 | 1.00 | 1.00 | 1.36 (1.25–1.48) | 1.96 (1.92–2.00) | 2, 2 | 1, 1 | 0 |
| 64 back, P120, dev seeds | 2 | 1.00 | 1.00 | 1.00 | 1.88 (1.75–2.02) | 1, 1 | 1, 1 | 0 |
| 64 back, P120, fresh seeds | 3 | 0.95 (0.87–1.00) | 1.00 | 0.93 (0.83–1.00) | 1.55 (1.35–1.85) | 1, 1, 1 | 1, 1, 1 | 0 |

---

## 5. The questions, answered

| Question | Answer | Label |
|---|---|---|
| Is there structure in the coupling field? | Yes. One level of modules in every learned channel of every trained organism, absent at birth and in the null | MEASURED, REPRODUCED |
| Is there *nested* depth (≥ 2)? | Weakly, in two places. Rows: class ⊃ target, ratio 1.5–3, target part 1.4–7.7% of power. Keys of 2 of 4 one-back organisms: a class-correlated residual of ≤ 1.4% of key power, cause unknown. At R = 3, depth 2 appears in 3 of 100 trained (organism, channel) cells (PG_K32_1402 keys and rows, PG_K32_1404 keys); at R = 4, in 2 (the same two keys) | REPRODUCED |
| Does it grow with learning? | Birth → trained: 0 → 1 in all channels, the copying of the world's partitions. Beyond that, rows D_tree_cont rises in 3 of 3 seed-matched pairs (P48 → P256 at 16 back; P256 → P512 at 32 back, two seeds) by 0.14–0.36, as the class ⊃ target sub-level sharpens. The rise is no larger than the path-to-path range inside a cell, and there are too few pairs to claim it | REPRODUCED (lead) |
| Does it grow with context depth? | No. Rows cont at P256 is 1.71 / 1.55 / 1.72 at 16 / 24 / 32 back. Keys, answers and body are 1.0 at every depth. Context is read in the band that matches the lag; adjacent bands repeat one partition | REPRODUCED |
| Does depth beyond the world's appear? | No. Every level found is a partition in the world's rule (cue, action, class, target) or a precision gradient | REPRODUCED |
| Does D_spec (nested time scales) see anything? | 0 in keys and body, 0–1 in answers and rows, 0–3 (unstable) on the successor profiles, 0–1 on the direct successor coupling. The organism has no separated relaxation tiers among its homes, and has no direct home coupling apart from sup | REPRODUCED |

**How this fits the three earlier reports.**
- Canon NPD reads 0 in this body for mechanical reasons (npd_measured §4). My D_tree reads 1 because it reads the
  coupling field, not a phase snapshot.
- NPD_ms reported "built-in modules plus plasticity". Here the modules are learned (birth 0) and nulled (bond shuffle 0).
- npd_lean's T1 says Hebbian learning on tree-structured input correlations reproduces the input tree and nothing
  else. That is DERIVED, with kernel pieces PROVED in scratch.
- The organism data agree with T1 in the only way they can: the levels found are the world's. This is consistent; it
  is not a test, since no world with a deeper tree was run.

---

## 6. Limits of what was done

- **Development set, post hoc rule.** All 20 organisms were seen before the branching rule was added (section 2.1).
  The numbers in section 4 are therefore development numbers.
- **Coverage.** One to four organisms per cell; one early stage (P48, 16 back); two late stages (P512, 32 back).
  Not read: the other L*_t2 paths, C64f_1304–1308, KL32, KG16, HZ32_t4 and the smoke runs other than S3.
- **What is not measured.** The functional checkpoint trajectory: the traces' `ck{P}_match` and `ck{P}_reading` were
  not used. The measures are structural; they say nothing about dynamics, function or capital.
- **The home graph.** Second-order coupling with unit stiffness through each layer is a modelling choice, and it is
  DERIVED. Sensory units are clamped during cues, so the keys channel describes structure, not an interaction that
  runs during a cue.
- **The cause of the class residual** in two one-back families is open.

---

## 7. Preregistration draft: NPD-P1, a passive census of nested depth on every saved organism

To be committed before any value is read. Development; no organism is run.

**Purpose.** Measure, on every saved final organism, whether the coupling field holds nested structure, and whether
its depth changes with training length and with context depth. Use a frozen instrument and matched nulls.

**Instrument (frozen at a commit hash before reading).**
- Code: `npd_plan/scripts/measures.py`, `stubload.py`, `s04_extract.py` and `s05_organisms.py` (copied into a study
  folder `studies/d12xx_npd/`). Exact commands, seeds and the sha256 of each file are written into the prereg.
- Primary measure: D_tree with R = 2, J = 0.9, 10 feature halvings (seed 7), and the branching rule. Graded:
  D_tree_cont with R_min = 1.5, R₀ = 4.
- Reported beside it: R ∈ {1.5, 3, 4}; J = 0.8.
- Secondary measure: D_spec on G, R ∈ {1.5, 2, 3, 4}, β_min 0.9, nest_min 0.95.
- Channels: keys, answers, body, rows, sup, birth (section 1.2), on the slots in use.
- Labels as in section 4.1.

**Population.**
- Every `*.final.pkl` under `FR/d1215/{runs_pg, runs_ks, runs64_ks, smoke, smoke2, smoke3, pg_smoke}` and
  `FR/d1233/{runs, smoke}`.
- Also any later run directory whose runs are finished: its `.json` is written and its log ends.
- Excluded: `FR/d1235` and `FR/d1244` until they are released.
- A manifest of paths and sha256 hashes is committed first.
- **Development set:** the 20 organisms of this report. **Judged set:** the rest.

**Nulls.**
- Bond shuffle: 20 draws per organism and channel.
- Strength-preserving rewiring: 10 draws, D_spec only; independent swap sequences per half for D_tree, reported but
  not judged.
- Birth couplings.

**Lines.** Judged on the judged set; development values in brackets.

| Line | Statement | Holds if (development value) |
|---|---|---|
| Z1 | Birth reads zero | D_tree = 0 in every organism's birth channel (20/20) |
| Z2 | Nulls read zero | For each channel, ≥ 95% of bond-shuffle draws give D_tree(R = 2) = 0 (598/600 pooled) |
| M1 | Learned modules | D_tree(R = 2) ≥ 1 in keys, answers and rows of every organism with eval target ≥ 0.6 (20/20) |
| N1 | Nesting is rare and weak | Share of (organism, channel ∈ {keys, answers, body, rows}) cells with D_tree(R = 3) ≥ 2 is ≤ 0.10 (3/80) |
| N2 | Rows carry the second level | Median rows D_tree_cont ≥ 1.3, and rows D_tree(R = 1.5) ≥ 2 in ≥ 80% of organisms (19/20) |
| C1 | No growth with context depth | Among organisms at P256, Spearman ρ between back (16, 24, 32) and rows D_tree_cont has a two-sided permutation p > 0.05 (cells 1.71 / 1.55 / 1.72). The 64-back organisms (P120) are reported apart, not pooled |
| T1 | Growth with training (rows) | In every seed-matched pair at equal back and different P, the later stage's rows D_tree_cont is higher in ≥ 80% of pairs, and the mean rise exceeds twice the path SD within cells (3/3 pairs, +0.14 to +0.36; development within-cell range 0.24–0.30, so this line is not expected to be easy) |
| S1 | D_spec cannot read modules in a background | D_spec(G, R = 2) = 0 in keys and body of ≥ 90% of organisms (40/40) |

**Secondary, reported without lines.**
- The composition of every level (top clusters by kind, family, class and cue).
- s06-type analyses per family: precision against log(wins), residual class gap with permutation p, the rows'
  target part and its reliability.
- The cross-band partitions (s09).
- The 11.218 cross-check: dark and live counts against the published counts where they exist.

**Decision rules.**
- A line that fails is reported as failed. No re-seeding, no new metric and no new parameter for that census (per the
  standing rule: controls before claims).
- If Z1 or Z2 fails, no other line is read.
- If M1 fails, the organisms that fail it are listed with their accuracy.
- If T1 holds, it licenses a *prereg* of a training-trajectory study. That study needs the organism to save couplings
  at checkpoints, which is not passive.

**Not claimed by any outcome.**
- Anything about dynamics, function, capital or consciousness.
- That depth is created rather than copied.
- That any of this is NPD in the canon's sense. The canon's NPD is a different object (npd_defs).

**Follow-up (not passive, for a later prereg).** This is the T1 test.
- **World.** A world whose rule has a planted two-level class tree, for example 16 contexts in 2 super-classes × 4
  classes, with actions determined at both levels.
- **Arms.** A flat-rule control arm.
- **Prediction.**
  - Rows D_tree(R = 3) = 2 in the tree arm and 1 in the flat arm, if learning copies depth.
  - Any reading above the world's depth would be the first evidence of depth being *created*.

---

## 8. Recommendation: which measure should carry "complexity" in the one-function law

1. **D_tree_cont should carry "complexity", if anything does.**
   - It is read from the coupling field K, which is the law's own variable. Its parts are:
     - the homes' second-order couplings through each shared layer;
     - a scale-free lifetime ratio;
     - reproducibility across independent halves of the layer;
     - the branching rule.
   - Its zero is meaningful: identical, random, birth, continuum and null all read 0.
   - It is graded. It is piecewise smooth in K, and changes non-smoothly only where a cluster appears or vanishes. A law
     that uses it must book those changes as jumps (npd_defs §5.10).
   - It reports a vector by channel, so the law must say which channel. On the present organism only the rows channel
     varies between organisms.
2. **D_spec should not carry it for this organism.**
   - Nested relaxation tiers are a different object. They are the right object for substrates with direct home-to-home
     coupling, and for the spectral side of npd_lean's T3.
   - The current body has no direct home-to-home coupling apart from `sup`, and reads 0 on its modules.
   - Keep D_spec as the time-scale reading. Do not use it as "complexity".
3. **Do not add a (1 + β·D) factor to the law now.**
   - On the present organisms, robust D is 1 everywhere. The graded value varies only through the rows' weak second
     level (1.0–2.0).
   - A depth factor would be close to a constant, with nothing to test.
   - The capital law's other factors carry the learning signal.
4. **Present it as copied depth.**
   - Everything here, and npd_lean's T1, says the organism's depth equals at most its world's depth.
   - The meaningful scientific question is the follow-up in section 7: does D_tree track a planted world tree, and can
     it ever exceed it?
5. **For Lean.**
   - D_tree is a finite combinatorial object: a laminar family selected by a ratio, counted by branching.
   - Its counting rule is the `npdProgress` guard (`NestedDepthProgress.lean:34`). Its selection rule replaces the
     cosine gate of `NestedDepth.lean` with a lifetime ratio.
   - npd_lean's scratch lemmas (`splits_affine`, `reachable_iff_same_block`, `hebbB_strictMono`) are the natural route
     to "Hebbian learning on a tree world gives D_tree = tree depth".
   - None of this is in Lean yet (NOT FOUND).

---

## 9. Claims audit for this report

| Claim | Label | Where |
|---|---|---|
| Registers are never directly coupled; only sup couples homes | MEASURED (code) | `ORG/body.py:94`; `ORG/organism.py:2097-2110` |
| The second-order home coupling is G = ‖X_m X_nᴴ‖_F | DERIVED | section 1.2 |
| D_tree certified: 0 / 1 / 2 / 3 / 4 on planted cases; nulls 0 | REPRODUCED | `s07_certify.out` |
| D_tree undercounts levels with ratio < R | REPRODUCED | `s07_certify.out` (2×3×4 and 2⁴ rows) |
| D_spec reads 0 on modules plus a background | REPRODUCED, DERIVED | s07; section 2.2 |
| Birth 0 and trained ≥ 1 in 20/20 organisms | MEASURED, REPRODUCED | `s08a–e.json` |
| Bond-shuffle null 598/600 zero | REPRODUCED | `s10_table.out` |
| Rows level 2 = class ⊃ target, 1.4–7.7% of power, reproducible | REPRODUCED | `s06_what_nests.out` |
| Within-family key structure is mostly precision (16/20 families r ≥ 0.45) | REPRODUCED | `s06_what_nests.out` |
| Class residual in 2 one-back families, cause unknown | REPRODUCED (effect), ASSERTED (lineage guess) | s06 B |
| No growth with context depth | REPRODUCED (n = 2–3 per cell) | section 4.5 |
| Rows depth rises with training | REPRODUCED in 3/3 pairs; not established | section 4.5 |
| No cross-band nesting; context read in the lag-matched band | REPRODUCED | `s09_bands.out` |
| Labels match 11.218 (PG_K32_1401: 15 dark) | MEASURED | `s04_extract.out`; `DESIGN:23809` |

---

## 10. Files

All paths are under `/Users/parzival/workspace/foundation-runs/research_2026-11-12/npd_plan/`.

**Code** (`scripts/`)

| File | What it is |
|---|---|
| `stubload.py` | Read-only unpickler with no organism import |
| `measures.py` | The home graph, D_tree, D_spec and the nulls (final rule; its header records the rule's history) |
| `planted.py` | Planted homes |
| `s04_extract.py` | Coupling blocks and labels → `org/*.npz`, `org/summary.json` |
| `s05_organisms.py` | Both measures by channel, with nulls |
| `s06_what_nests.py` | Core/periphery plant; keys within families; rows class ⊃ target |
| `s07_certify.py` | Final certification |
| `s09_bands.py` | Cross-band nesting |
| `s10_table.py` | Tables |
| `s00_probe_pickle.py`, `s01*_certify.py`, `s02_detail.py`, `s03_spec_debug.py` | Development steps |

**Outputs**
- `s07_certify.out` / `.json`: certification (final).
- `s08a–e.out` / `.json`: organisms (final).
- `s10_table.out`: tables.
- `s06_what_nests.out` / `.json`.
- `s09_bands.out` / `.json`.
- `s04_extract.out`.
- Development outputs: `s00`, `s01*`, `s02`, `s03`, `s05*`. These were made with earlier versions of the D_tree rule
  (see the `measures.py` header). s05 can be re-run with `BRANCHING = False`. The UPGMA-ratio and gap/nearest-neighbour
  versions of s01/s01b are kept as output only.
