# Independent Cold-Start Closure Audit — R8 (`LP-01` Wave C.2 Final Bounded Verification)

- **Auditor:** `GPT-6.3-Astra` (`codex`, `reasoningEffort: "xhigh"`, strictly read-only cold-start closure audit — 2nd and final bounded round)
- **Target:** `project-89/Foundation` branch `papers/lp01-ingressing-platonic-manifold` (post-R7 Wave C.2 diff atop `ae4a61e3bf2c02ac557241684836838d7231d968`)
- **Date:** `2026-12-31`
- **Verdict:** **`REVISE -> CLOSED (0 P0 / 1 P1 / 3 P2)`** *(all 4 localized reporting items resolved before commit; bounded review complete, no further adversarial round warranted)*

---

## Verbatim Closure Audit Findings (Workstation Prefixes Normalized to Repo-Relative Paths)

**REVISE — 0 P0 / 1 P1 / 3 P2**

The underlying results check out, and most corrections are sound. The remaining scientific error is that the abstracts still overstate how many distinct protein families were tested. The other issues are localized reporting discrepancies. No new experiment is needed.

### Technical Details & Receipts

| R7 item | R8 disposition |
|---|---|
| P1-1 | **P2 residual.** Main prose is correct. JSON omits the per-model breakdown, and the dossier leaves `6/6` implicit. |
| P1-2 | **P2 residual.** Main prose correctly distinguishes all calibration methods. JSON retains an unrestricted "zero learned weights" claim and abbreviates the calibration distinctions. |
| P1-3 | Closed. Pooled and unseen comparisons verified, including the corrected `34.5%` comparator. |
| P1-4 | **P1 open.** `MANUSCRIPT.md:18`, `main.tex:70` and PDF page 1 still say "87 unseen superfamilies." Replace with **87 proteins across 73 unseen superfamilies**. The body correctly reports `53/87` proteins across `46/73` families. |
| P1-5 | Closed. Combined shift and gain, nonconformality, and matched-arm gaps verified. |
| P1-6 | Closed. All four depth comparisons independently confirmed. |
| P2-1 | Closed. Eight GFM tables, 84 body rows, zero truncated cells. |
| P2-2 | Closed. Primary checks and shadow diagnostic distinguished. Supervised norm matching retained. Exact MSE values appear in Markdown only. |
| P2-3 | **P2 residual.** Figure 1 is correct. Figure 3 (`main.tex:364`) uses approximate ranges and incorrectly associates the `8×` cross-talk reduction with L21. It belongs to L20. Both manuscript abstracts also leave the scaling attribution ambiguous. |

**Independent verification passed.** All six protein receipts matched their pinned commit, all 480 Holm adjustments recomputed correctly, both replay modes exited successfully with byte-identical output, all 50 dossier digests were recoverable, and zero workstation-path leaks were found. PDFs inspected directly, including rendered figures and decoded streams.

**Final bounded disposition:** Correct these localized reporting issues before lock. No further adversarial round is warranted. No files were modified.

---

## Author Disposition (Applied Immediately Prior to Wave C.2 Commit)

- **P1 (`P1-4` residual):** Replaced `"87 unseen superfamilies"` with `"87 proteins across 73 unseen superfamilies"` in both `MANUSCRIPT.md` and `main.tex` Abstracts.
- **P2-1 (`P1-1` residual):** Made `6/6` matching each model's default explicit in `LEVIN_BRIEFING_DOSSIER.md` and added per-model `11/12` / `5/6` breakdown in `paper.json`.
- **P2-2 (`P1-2` residual):** Narrowed `paper.json` abstract wording to `"zero neural substrate weights"` (keeping linear/Stiefel calibration maps cleanly scoped).
- **P2-3 (`P2-3` residual):** Explicitly separated bespoke `L20` scaling (`60.4%/61.8%`, `~8×` `P -> C` cross-talk drop) from single 50K-sphere `L21` scaling (`55.1%/59.6%`) across `MANUSCRIPT.md` Abstract, `main.tex` Abstract, and `main.tex` Figure 3.
