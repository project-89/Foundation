# Independent Cold-Start Scientific Audit — R7 (`LP-01` Wave C.2: *The Platonic Manifold II* `v0.8.0` & Sequence-Blind 3D Protein Manifolds)

- **Auditor:** `GPT-6.3-Astra` (`codex`, `reasoningEffort: "xhigh"`, strictly read-only cold-start audit)
- **Target:** `project-89/Foundation` branch `papers/lp01-ingressing-platonic-manifold` (uncommitted Wave C.2 diff atop `ae4a61e3bf2c02ac557241684836838d7231d968`), cross-checked against `project-89/platonic-manifolds` commits `eea8d297` (*The Platonic Manifold II* `v0.8.0`) and `ec0c6a0b` (`PROT-P01`–`P08`)
- **Date:** `2026-12-31`
- **Verdict:** **`REVISE — 0 P0 / 6 P1 / 3 P2`** *(all 6 P1 and 3 P2 items subsequently remediated before lock)*

---

## Verbatim Audit Findings (Workstation Prefixes Normalized to Repo-Relative Paths)

**REVISE — 0 P0 / 6 P1 / 3 P2**

The molecular results reproduced successfully, and the protein experiments show genuine steering effects. The draft overstates how often steering reversed a model's default answer, how independently the protein results generalize, and what caused the improvement in biological writing. These are reporting corrections that can be made from the existing evidence. No additional experiment is required to resolve them.

### P1 — Scientific Corrections

1. **Correct answers were counted as default overrides.** Each model answered 11/12 correctly, including 6/6 already consistent with its default. Actual opposite-default overrides were **5/6 each, 10/12 combined**. Retain 22/24 as overall accuracy only. (`MANUSCRIPT.md:18`, `MANUSCRIPT.md:220`, `main.tex:308`, `LEVIN_BRIEFING_DOSSIER.md:37`, `paper.json:20`; ground truth: `platonic-manifolds/results/protein_fold_manifold/RESULTS.md:88–90`).
2. **Protein transfer requires supervised calibration.** The rotation is label-free, but the 67.5–75.0% classifier uses labeled calibration examples. The Stiefel steering arm also uses fold labels, and the pocket readout uses similarity-weighted labeled neighbors. Scope the zero-label and zero-weight language accordingly. (`MANUSCRIPT.md:220–222`, `main.tex:308–309`; ground truth: `run_llm_bridge_and_steering.py:331–344`, `run_part2_causal.py:214`, `run_scaled_writing.py:188–201`).
3. **The headline mixes pooled and unseen-superfamily results.** The significant 53.3%/56.7% result applies to All120, including 33 remote homologs. UnseenSF87 scored 46.0%/48.3%, with adjusted p-values 0.306/0.414 against amino-acid composition. Also correct P07's unseen comparison from 48.3% versus 38.3% to **48.3% versus 34.5%**. (`MANUSCRIPT.md:18`, `MANUSCRIPT.md:222`, `main.tex:70`, `paper.json:20`; ground truth: `protein_catalytic_domain/stage2_catalytic_writing_results.json:1034–1037`, `protein_surface_pocket/stage2_surface_pocket_results.json:1474–1641`).
4. **Protein counts were reported as superfamily counts.** Deduplicating the committed combined-arm hits gives **53/87 proteins across 46/73 distinct superfamilies**. The upstream prose contains the same counting error. (`MANUSCRIPT.md:222`, `main.tex:309`; ground truth: `protein_surface_pocket/stage2_surface_pocket_results.json:6688`).
5. **P06 confounds recentering with steering strength.** The intervention simultaneously changed gain from 0.60 to 0.70. The normalized translation on the sphere is also generally nonconformal. Attribute the improvement to the combined intervention and describe the writing gap as narrowed. The matched live arm retained 45.8% geometric accuracy versus 43.3% judged accuracy. (`MANUSCRIPT.md:221`, `main.tex:309`, `LEVIN_BRIEFING_DOSSIER.md:38`; ground truth: `run_equalized_basin_writing.py:103–107`, `228–239`).
6. **The raw-sequence negative exceeds the measurement.** All four depth comparisons check out. They establish weaker alignment at L75 under this probe. They cannot establish that text models categorically do not fold sequences or identify composition as the sole explanation. (`MANUSCRIPT.md:223`, `main.tex:310`, `LEVIN_BRIEFING_DOSSIER.md:39`, `paper.json:229`; ground truth: `protein_fold_manifold/stage2_part1_rigid_hub.json:463`).

### P2 — Precision and Presentation

- `MANUSCRIPT.md:93` has a **pre-existing** GFM truncation. Unescaped absolute-value bars (`|b_\ell|^2`) split the five-column row into seven fields, dropping the final two intended cells. The dossier passes.
- `MANUSCRIPT.md:195` and `main.tex:300` should distinguish the three failed primary `G_CLR` checks from the additional failed shadow diagnostic. Explicitly retain supervised norm matching in TeX.
- `main.tex:122` and `main.tex:364` should distinguish bespoke-map scaling (`60.42%`/`61.83%`) from single-sphere scaling (`55.08%`/`59.58%`).

### Verification Completed

| Check | Result |
|---|---|
| Molecular `eea8d297` | PASS — 36/36 manifest hashes, 12/12 raw NPZ replays, exact regenerated evidence |
| Molecular tiers and principal numerical disclosures | PASS — 16 formal declarations, audited E7c, preliminary later studies |
| Protein `ec0c6a0b` | All six requested receipts matched Git and disk. All 480 P08 Holm-adjusted contrasts recomputed correctly |
| Protein negative disclosures | Present across all four source files, subject to P1 scope corrections |
| Standalone protein manuscript / independent audit | Correctly disclosed as pending |
| P09 leakage | None found |
| Appendix B.1 | 49 directly verified digests plus the expected embedded frozen-manifest digest |
| PDFs | Both inspected. All 50 dossier digests recoverable, zero out-of-page text bounds |
| LP-01 reproduction | `-IB` and `-IBO` both exit 0, identical output |
| Workstation path leaks | Zero |

---

## Author Disposition (Applied Prior to Wave C.2 Commit)

- **P1-1 (`11/12` / `22/24` overall vs. `5/6` / `10/12` opposite-default overrides):** Fixed across `MANUSCRIPT.md`, `main.tex`, `LEVIN_BRIEFING_DOSSIER.md`, and `paper.json`.
- **P1-2 (Supervised calibration scope):** Explicitly distinguished fold-label-free $O(16)$ rotations from the supervised calibration linear probe (`67.5%–75.0%`), fold-label-calibrated Stiefel readout (`rigid_stiefel_live`), and similarity-weighted labeled-neighbor k-NN (`eq_surfpkt_raw_nw15`, no trained projection matrix) across all four files.
- **P1-3 (Pooled `All120` vs. `UnseenSF87` separation & `PROT-P07` `48.3%` vs. `34.5%`):** Separated `All120` (`53.3% RUB / 56.7% JDG`, beating `aacomp20d` at $p_{\mathrm{Holm}} < 0.05$) from `UnseenSF87` (`46.0% RUB / 48.3% JDG`, $p_{\mathrm{Holm}} = 0.306/0.414$) in Abstracts and prose, and corrected `PROT-P07`'s `UnseenSF87` `aacomp20d` comparator from `38.3%` to `34.5%`.
- **P1-4 (`53/87` proteins across `46/73` distinct unseen superfamilies):** Verified directly by deduplicating `superfamily_id` on `stage2_surface_pocket_results.json` and corrected in `MANUSCRIPT.md` and `main.tex`.
- **P1-5 (`PROT-P06` combined shift+gain non-conformal intervention & narrowed gap):** Replaced "conformal" with "renormalized spherical origin-shift + gain (`0.60 -> 0.70`) recalibration (generally non-conformal)" and described the geometry-to-writing gap as narrowed (`0.0 pp` on raw-ridge blind judging; matched live arm `45.8%` geometric vs. `43.3%` judged).
- **P1-6 (Raw-sequence `L0 > L75` scope):** Narrowed across all four files strictly to what `PROT-P01` measured (weaker deep `L75` linear/orthogonal fold alignment than `L0_mean` under this rigid $O(16)$ probe across `4/4` models).
- **P2-1..3:** Replaced bare `|b_\ell|^2` with `\lvert b_\ell\rvert^2` in `MANUSCRIPT.md:93` (eliminating the pre-existing GFM table truncation), separated `2/5` passing / `3/5` failing primary `G_CLR` checks from the additional failed shadow-MSE diagnostic plus retained "supervised ridge-derived norm matching" in `main.tex`, and separated bespoke `L20` (`60.4%/61.8%`) from 50K-sphere `L21` (`55.1%/59.6%`) scaling in `main.tex` Figures 1 and 3.
