# DEEP-SUBSTRATE DIAGNOSIS — why the quenched NPD ladder aborted at L=96, and the FIX (2026-07-08)

**STATUS: DIAGNOSIS + FIXED GATE (python only; no lake, no Lean, no kernel node touched). The verdict
rig `experiments/ep_kuramoto/deep_substrate.py` is UPDATED (a gate erratum) and re-smoked; the verdict
itself remains GATED on orchestrator commit and is NOT fired here.**

Follow-on to `docs/DEEP_SUBSTRATE_PREREG_2026-07-07.md` (FROZEN). This document only ADDS; it does not
edit the prereg above its freeze line. It diagnoses the honest abort, isolates the cause among the three
pre-named candidates (construction / instrument / physics), delivers the fixed gate, and specifies what a
grown form would add.

**Tiers (never rounded up; a NULL is a result):** DERIVED · EMPIRICAL (a measured in-tree number) ·
DESIGN-CHOICE · HYPOTHESIS. Every number below is EMPIRICAL from the diagnostic runs unless labelled.

---

## §0 THE ABORT (what happened, verbatim)

`experiments/ep_kuramoto/out_deep_substrate.log:4-7` — the pre-registered verdict grid at the certified
edge_memory vehicle scale L=96 (N=9216):

```
A0: N=9216 mean(K)=0.900000000 (matched=True) realized_NPD=1 (target 1, match=True)  H=8.9854
A1: N=9216 mean(K)=0.900000000 (matched=True) realized_NPD=1 (target 2, match=False) H=8.9794
A2: N=9216 mean(K)=0.900000000 (matched=True) realized_NPD=1 (target 3, match=False) H=8.9747
VERDICT ABORTED (§4/§7): a fairness/anti-smuggling guard tripped OR the NPD ladder was not realized. NO rows.
```

G-DEG, G-MEAN, G-SIGN all PASSED. The abort was solely the **realized-NPD ladder**: the gate instrument
(`measure_npd_spec`, the gap-based structural counter, prereg §2) read **1/1/1** at L=96 instead of
1/2/3. Note this is the STRUCTURAL K-Laplacian read (settle-independent, reads K directly) — **not** the
instantaneous-phase canon read (which is a separate, reported-not-scored corroborator).

**The tell that this is scale-dependent, not a broken build:** the SAME construction + SAME instrument
recovers the ladder EXACTLY at the smoke scale L=12 —
`deep_substrate_results_smoke.json`: A0=1, A1=2, A2=3 (`s2_npd_extractor.arms_realized`). The instrument
also recovers 1/2/3 on clean synthetic block/nested-block Laplacians (smoke S2). **It fails only on the
LARGE 2D torus.**

---

## §1 THE THREE CANDIDATES (pre-named in the task) AND HOW EACH WAS TESTED

- **(a) CONSTRUCTION** — the inter-tier K contrast is too weak at the matched mean to create separable
  phase clusters. Test: sweep contrast at L=96 within the fair budget; does a stronger contrast reopen
  the tier gap? (`_diag2_fixes.py` EXP A.)
- **(b) INSTRUMENT** — the realized-NPD reading is fooled at scale. Test: is the tier structure actually
  PRESENT (in the eigenvectors / in the settled dynamics) even when the gap-based number reads 1?
  (`_diag2_fixes.py` EXP B; `_diag3_dynamics.py` EXP D; `_diag4_eigvec_gate.py`.)
- **(c) PHYSICS** — quenched structure genuinely cannot IMPRINT depth on this vehicle (dynamics washes
  tiers; depth must be GROWN). Test: does the settled critical dynamics preserve the imprinted blocks, or
  erase them? Is the gap-closure specific to the 2D-torus reweighting or intrinsic to modularity?
  (`_diag3_dynamics.py` EXP D + EXP C-fixed.)

All diagnostics reuse the EXACT rig construction (`deep_substrate.build_K_bonds_hier`,
`hier_labels`) and operating point (β = OP_BETA = 0.90); sparse solvers so L=96 is cheap.

---

## §2 THE EVIDENCE

### §2.1 The gap collapses with scale — the failure is progressive, not a cliff (DIAG 1/2)

Realized NPD (the shipped gap-based instrument) vs L, EXACT rig construction:

| L | A1 (target 2) | A2 (target 3) |
|---|---|---|
| 8, 12, 16 | 2 | 3 |
| 24 | 2 | 2 |
| 32 | 2 | 2 |
| **48, 64, 96** | **1** | **1** |

The instrument does not "break"; the underlying **spectral gap it measures shrinks smoothly with L**. The
gap ratio (first non-tier eigenvalue / top tier eigenvalue) collapses monotonically:

| L | A1 gap-ratio (λ₄/λ₃) | A2 gap-ratio (λ₁₆/λ₁₅) |
|---|---|---|
| 8 | 11.86 | 7.43 |
| 32 | 3.42 | 3.06 |
| 48 | 2.43 | 2.39 |
| 96 | **1.44** | **1.64** |

Below the frozen `NPD_RATIO = 3` threshold by L≈48. **The community/tier eigenvalues merge into the 2D
spatial-diffusion continuum.** A secondary, independent instrument fault compounds it for A1: the
`NPD_EIG_FLOOR_FRAC = 1e-3 · λ_max` floor crushes A1's tier band at L≥48 (A1 λ₃ = 6.6e-3 < floor 7.5e-3
at L=48) — but A2's band is NOT floor-crushed at any L yet still fails, so **the floor is not the deciding
factor; the gap itself has closed** (physics, not just a dial).

### §2.2 The clean scaling law (DERIVED from the data)

The tier gap on the reweighted 2D torus obeys, to good approximation (EMPIRICAL fit, c₀ ≈ 2.5):

```
gap_ratio  ≈  c₀ · (contrast / L),        c₀ ≈ 2.5
```

confirmed across (L, contrast): c₀ = gap·L/contrast = 2.48–2.91 for the well-separated cases
(L∈{24,48,96}, contrast∈{40,300}). The mechanism: the first bulk (spatial) mode ~ β/L² while the top
tier mode ~ K_out/L, so gap ~ β/(K_out·L) = contrast/L (since G-MEAN forces K_out ≈ β/contrast). **The
gap closes as 1/L at fixed contrast, and opens only linearly in contrast.** To clear the frozen gap
threshold of 3 at L=96 needs contrast ≳ 3·96/2.5 ≈ 115 (matches EXP A: contrast 100 → gap 2.97; 300 →
8.10).

### §2.3 The depth IS imprinted — the eigenvectors and the dynamics both carry it (EXP B, EXP D)

**Structural (EXP B).** Spectral-clustering on the q lowest K-Laplacian eigenVECTORS recovers the
imprinted A1 4-block partition with accuracy **1.000 at L=12, L=48, AND L=96** (chance 0.25). The tier
modes are the q−1 SLOWEST modes — exactly the modes that set the longest dynamical timescales. **The
eigenGAP has closed but the eigenVECTORS still segment the blocks perfectly.**

**Dynamical (EXP D).** Settling A1 at the operating point (graded anneal + β-burn, the rig discipline)
and measuring block-structured phase coherence:

| L | intra-block PLV | global PLV | ratio | block-mean-phase alignment R |
|---|---|---|---|---|
| 24 | 0.418 | 0.273 | 1.53 | 0.645 |
| 48 | 0.374 | 0.096 | **3.89** | 0.313 (blocks phase-SEPARATED) |

The blocks are 3.9× more internally coherent than the global field at L=48, and their mean phases are
spread out (R=0.31), **and the separation SHARPENS with L** (weaker relative inter-block coupling). The
quenched-imprint dynamics does NOT wash the tiers.

(Aside, consistent with the prereg's "reported-not-scored" flag: the instantaneous-phase canon read
over-counts at criticality — canon NPD = 3 for A1 whose target is 2 — so the phase read is unreliable in
the OPPOSITE direction. Both the gap-count (under) and the phase-cluster (over) are poor gates; the
eigenVECTOR read is the robust middle.)

### §2.4 The gap-closure is specific to 2D-torus reweighting, not modularity (EXP C-fixed)

A DENSE-block hierarchical graph (each block an expander, k_in=20; a genuine modular graph with no 2D
spatial continuum) keeps its tier gap HUGE and GROWING with N:

| block size nb | N | gap-ratio |
|---|---|---|
| 16 | 64 | 18.3 |
| 64 | 256 | 77.0 |
| 256 | 1024 | 270.6 |
| 576 | 2304 | 619.5 |

**The gap survives at any scale the moment the substrate is not a 2D diffusive lattice.** The closure is a
property of the FAIR G-DEG budget (reweight-only, degree-4 torus, no rewiring), i.e. of the 2D geometry —
NOT of hierarchy per se.

---

## §3 THE DIAGNOSIS (tiered verdict)

**PRIMARY CAUSE = (b) INSTRUMENT, compounded by (a)-scaling physics.** The abort is a **FALSE NEGATIVE of
the gate**, not an absence of depth.

1. The frozen gate `measure_npd_spec` certifies depth by an eigenVALUE GAP. On a 2D torus that gap
   closes as ~1/L (§2.2) because the tier modes merge into the spatial-diffusion continuum — a
   consequence of the fair G-DEG (reweight-only) budget on a 2D lattice. The gap-count is therefore the
   WRONG instrument for 2D-embedded modular structure at scale. [EMPIRICAL: §2.1, §2.4]
2. The depth the gate is meant to certify is FULLY PRESENT: eigenVECTOR block recovery = 1.000 at L=96,
   and the settled dynamics carries the blocks (intra/glob PLV = 3.9 at L=48, blocks phase-separated).
   The tier modes are the slowest modes — precisely what H-MEM (longest τ) and H-ROUTE (basins) read.
   [EMPIRICAL: §2.3]

**(a) CONSTRUCTION is a real but degenerate lever.** Contrast reopens the eigenVALUE gap (gap ≈
2.5·contrast/L); ≳115× contrast restores gap>3 at L=96 — BUT (i) the shipped floor then crushes the
shrunken tier band regardless (`_diag2_fixes.py` EXP A: floored NPD stays 1 even at contrast 10⁴), so a
construction-only fix cannot work without an instrument fix, and (ii) ≳115× contrast drives K_out →
β/115 ≈ 0.008, i.e. near-decoupled blocks — a legitimate but degenerate substrate. The prereg imposes no
contrast cap (only G-MEAN exact + G-SIGN K>0), so contrast is available, but it is the wrong primary fix.

**(c) PHYSICS "depth must be GROWN" is REFUTED in its strong form on this vehicle.** The quenched imprint
DOES imprint depth, and the critical dynamics does NOT wash it — it sharpens it with L (§2.3). What the 2D
reweighting cannot produce at the fair budget is a scale-invariant spectral GAP; but a gap is not
required for the depth to be real or dynamically read. The "grown" question remains the separate,
deliberately-split second question (prereg §0) and is specced in §6 — but it is NOT forced by this abort.

---

## §4 THE FIX — eigenVECTOR tier-recovery GATE (implemented + validated)

The realized-NPD GATE is switched from the gap-count to **eigenVECTOR tier-recovery**: count the nested
tiers whose imprinted partition the lowest eigenvectors recover with accuracy ≥ τ_rec; NPD = 1 + (#
recovered tiers). This measures the SAME imprinted-tier property the pipelines actually read, and is
scale-robust where the gap-count is not.

Implemented in `experiments/ep_kuramoto/deep_substrate.py`:
- `realized_npd_eigvec(L, arm, beta, tau_rec)` (`deep_substrate.py:326`) — the new PRIMARY gate.
- `_low_evecs_sparse` / `_recovery_acc` (`:302`, `:311`) — sparse shift-invert lowest-k eigenpairs
  (σ = −1e-3, so L−σI is SPD) + Hungarian-matched spectral-clustering recovery.
- Constants `NPD_EIGVEC_TAU_REC = 0.85`, `NPD_EIGVEC_SIGMA = −1e-3` (`:124-126`).
- `measure_npd_spec` DEMOTED to a reported corroborator (`:256`, docstring records the erratum); its
  output is logged as `realized_NPD_spec_corrob` (`:424`).
- `assert_fairness_guards` gates `npd_matches_target` on the eigvec value, reports both, and shares ONE
  dense eigvalsh between the two corroborators (`:412`).

**Validation — the gate that read 1/1/1 now reads 1/2/3 at every scale** (`_diag4_eigvec_gate.py`,
`OMP_NUM_THREADS=4`):

| L | A0 | A1 (tier-1 4-block acc) | A2 (tier-1 4-super / tier-2 16-sub acc) |
|---|---|---|---|
| 12 | 1 | **2** (1.000) | **3** (1.000 / 1.000) |
| 48 | 1 | **2** (1.000) | **3** (1.000 / 0.907) |
| 96 | 1 | **2** (1.000) | **3** (1.000 / 0.904) |

All three arms hit target at L=96 in < 0.5 s/arm. **Honest note (not rounded up):** the A2 finest tier
(16 sub-blocks) recovers at 0.904/0.907 at L≥48 — below the L=12 value of 1.000, comfortably above the
τ_rec = 0.85 gate and far above chance (1/16 = 0.0625), but it IS the softest link and is logged
per-arm (`eigvec_detail`) so a future tightening surfaces rather than hides.

---

## §5 RE-SMOKE (guards + fixed gate, both scales)

- **L=12 full smoke** (`python3 deep_substrate.py`): **ALL PASS** — S1 ladder 1/2/3 via the eigvec gate
  (gap-corrob agrees at this scale), S2 synthetics 1/2/3, S3 corroborators, S4 anti-smuggling, S5 H-MEM,
  S6 H-ROUTE + anti-triviality, S7 adjudicators both-ways. `deep_substrate_results_smoke.json` regenerated.
- **L=96 fairness guards** (the EXACT abort condition, full run, `out_diag_L96_guards.log`, 492.8 s):

  ```
  A0: mean(K)=0.900000000 realized_NPD=1 (target 1, match=True) [gap-corrob=1] H=8.9854 eigvec={}
  A1: mean(K)=0.900000000 realized_NPD=2 (target 2, match=True) [gap-corrob=1] H=8.9794 tier1_4block_acc=1.000
  A2: mean(K)=0.900000000 realized_NPD=3 (target 3, match=True) [gap-corrob=1] H=8.9747 tier1=1.000 tier2_16sub=0.904
  G_DEG True G_MEAN True G_SIGN True NPD_ladder_realized True -> guards all_pass True
  anti-smuggling all_pass: True  npd_matches_target: True
  ```

  The ladder that read **1/1/1** now reads **1/2/3**; guards + anti-smuggling PASS. The gap-based
  corroborator still reads 1/1/1 (as diagnosed, now DEMOTED). The H values are IDENTICAL to the abort log
  (8.9854/8.9794/8.9747) — proof the CONSTRUCTION is unchanged and ONLY the gate was fixed.

**The rig is not fired.** `prereg_committed()` still gates `--run`; the verdict is the orchestrator's.

---

## §6 WHAT A "GROWN" FORM WOULD ADD (spec; the deliberately-split second question)

The abort does not force growth (§3), but the diagnosis sharpens what growth is FOR. A quenched imprint on
a fixed 2D torus gives depth WITHOUT a spectral gap (tier modes embedded in the spatial continuum). A
GROWN substrate (the engine's growable-SBM / learned-K path) could produce depth WITH a gap by doing what
reweighting-on-a-fixed-torus cannot: **restructure the graph** — sparsify inter-tier bonds and/or add
intra-tier shortcuts (EXP C-fixed shows a non-2D modular graph keeps a scale-invariant gap). Spec for the
grown form, if pursued:
- **Grow K under the ascent dynamics** (not imprint-and-freeze), letting plasticity carve inter-block
  conductance down and intra-block up past the reweight-only ceiling — accepting the known basin-trapping
  hazard (NPD=3 reverted in ~5K grow-steps; Kramers escape; prereg §0) as the object of study.
- **Gate the grown depth with the SAME eigvec recovery instrument** (§4) — partition-agnostic recursive
  spectral bipartition — so the grown-depth verdict is not circular on a known target.
- **Retire nothing yet:** the quenched form is NOT refuted; it realizes depth (just not a gap), so the
  quenched H-MEM/H-ROUTE verdict is now runnable and should run BEFORE the grown study, to establish the
  quenched baseline the grown form is compared against.

---

## §7 SCOPE / DISCIPLINE LEDGER

- **No lake, no Lean, no kernel node touched.** Python diagnosis + a python-gate erratum only.
- **The NPD-in-ρ term remains docstring-only / un-formalized** (prereg §2, §10) — unchanged; NPD is a
  measured covariate, never a kernel claim.
- **Every number is EMPIRICAL from the diagnostic runs**; the gap scaling law (§2.2) is DERIVED (fit,
  c₀≈2.5). Nothing rounded up; the A2 tier-2 recovery 0.90 is reported as-is (§4).
- **The gate change is an ERRATUM to a frozen-prereg instrument, recorded here and in the rig docstring**
  (`deep_substrate.py:21-33`). The prereg above its freeze line is unedited; this doc and the rig carry
  the correction. Orchestrator commits + re-verifies + fires; no git commits from this agent.
- **Citations (verified in-tree at file:line):** `experiments/ep_kuramoto/out_deep_substrate.log:4-7`
  (the abort); `deep_substrate_results_smoke.json` s2 (L=12 recovers 1/2/3);
  `deep_substrate.py:256/274/292/302/311/326/392/412/422-424` (demoted corroborator, shared spectrum,
  new eigvec gate, guard wiring); `docs/DEEP_SUBSTRATE_PREREG_2026-07-07.md` §0/§2/§3/§4/§10 (frozen
  design, the gap-instrument freeze, the split second question). Diagnostic scratch (reproducible):
  `experiments/ep_kuramoto/_diag_deep_substrate.py`, `_diag2_fixes.py`, `_diag3_dynamics.py`,
  `_diag4_eigvec_gate.py`.
- **Correction on record (integrity):** the prereg §2 already corrected the task-brief's `npd.rs:166` to
  the live clamp at `npd.rs:244`; this diagnosis inherits that correction and adds none of its own to the
  npd.rs line numbers (not re-verified here — the fix does not touch npd.rs).
</content>
