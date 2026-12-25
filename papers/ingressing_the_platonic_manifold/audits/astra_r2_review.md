# Independent Cold-Start Cross-Family Hostile Audit — Round 2 (`Astra xhigh`)

- **Reviewer:** `codex` / `gpt-6.3-astra` (`reasoningEffort: "xhigh"`, strictly independent cold-start cross-family referee; read-only)
- **Date:** `2026-12-25`
- **Scope:** Bounded Round 2 verification of all 17 `P1` and 3 `P2` Round 1 findings, regenerated PDFs (`LEVIN_BRIEFING_DOSSIER.pdf`, `main.pdf`), reference reconciliation, `reproduce.py` `-IB`/`-IBO` parity, and zero workstation-path leaks.
- **Archive Note:** Verbatim R2 audit output archived below with absolute local workstation filesystem prefixes converted strictly to repository-relative paths per the zero-path-leak custody policy. All remaining localized R2 items (`P1-8`, `P1-13`, and all 4 `P2` items) were subsequently remediated cleanly in the post-R2 closure edit before the local commit (per Astra's explicit disposition that no further general adversarial round is warranted).

---

# R2 VERDICT: REVISE

**0 P0 / 2 P1 / 4 P2**

## Story Emerging from the Data

The revisions substantially improved the scientific accuracy of both manuscripts. The mathematical claims now generally respect their assumptions, the molecular comparisons distinguish confirmed results from exploratory diagnostics, and the proposed biological measurements acknowledge their actual requirements.

Two material issues remain. The covariance argument still misidentifies which mathematical object must be antisymmetric, and several proposed experiments are described as preregistered without corresponding committed preregistrations.

Both documents are reproducible and readable. I found no workstation-path disclosure, corrupted receipt, or discrepancy in the underlying experimental results. The remaining corrections are localized. **No additional general adversarial review round is warranted.**

# Technical Details & Receipts

## 1. R1 Closure Matrix

Line references use `papers/ingressing_the_platonic_manifold/audits/astra_r1_review.md` and artifact keys `D` (`LEVIN_BRIEFING_DOSSIER.md`), `M` (`MANUSCRIPT.md`), `T` (`main.tex`), `B` (`references.bib`), `P` (`paper.json`), `A` (`THEOREM_CITATION_APPENDIX.md`), `R` (`reproduce.py`), and `I` (`receipts/foundation_theorem_inventory.json`).

| Finding | Status | Exact verification |
|---|---|---|
| P1-1 | CLOSED | D35,39. Signed bound, nonnegative overlap ordering and explicit tetrahedral witness correctly separated. |
| P1-2 | CLOSED | M47–51, T79–90, A23,91–97, I380–384. Three declarations, ODE assumptions, convexity, metric and discrete stabilization restored. |
| P1-3 | CLOSED | D135–137, M32,53–61, T62,104–113. Literature definition, strict-distribution identity, temperature conditions and conditional Gibbs bridge correct. |
| P1-4 | CLOSED | D137, M61, T108,113. Both instantaneous witnesses, opposite bond signs and distinct ascent dynamics verified. |
| P1-5 | CLOSED | D91, M70–73, T122. Reciprocal links, complementary transport block and continuous/discrete conclusions restored. |
| P1-6 | CLOSED | D19,77,95,149, M85,184, T129,181, P20,199. Stationarity, sufficient threshold, numerical saddle and biological hypothesis distinguished. |
| P1-7 | CLOSED | M104–105, T141. Heat-kernel ansatz, contact correction, fixed-area coupling and fixed-conformation comparison restored. |
| P1-8 | **OPEN — P1** | D124–125,148, M157–160,183–184, T157,181. Clinical verdicts and N4-L correct. N6-L retains a mathematical misstatement. |
| P1-9 | CLOSED | D126,167–169, M162,171, T157,174. Synthetic decay-time endpoint and reduced/full measurement requirements verified. |
| P1-10 | CLOSED | D50,145, M120,180, T149,181, P195. Confirmatory and diagnostic estimates, convergence subset, adjustments and local-frame attribution match source. |
| P1-11 | CLOSED | D18,52–61,146, M121–123,181, T150,181, P20,196. Evaluation arithmetic, individual/pair scoring, both static comparisons, tied controls and Qwen-specific result correct. |
| P1-12 | CLOSED | D115,147, M140,182, T154,181, P197. Both falsifications retained. Mechanisms explicitly hypothetical pending instrumentation. |
| P1-13 | **OPEN — P1** | D16,79,155–170, M6,128,145,167,200, T164–174,205, P182–191. Prospective results and audit hold restored. Preregistration status remains unsupported. |
| P1-14 | CLOSED | D107, M20, T55. Behavioral savings distinguished from the hypothesized storage mechanism (`PMID: 23821717`). |
| P1-15 | CLOSED | D78–79,210–211, M219–220, T55,205, B70–91. Both corrected records and charter errata verified against Whited & Levin (`PMID: 31442749`) and Durant et al. (`PMID: 28538159`). |
| P1-16 | CLOSED | D182, P174–175, A13, I7. Direct SHA-256 matches, including rendered dossier. |
| P1-17 | **OPEN — downgraded P2** | D20,109–114,160, M139, T154 correctly separate denominators. D80,197 retain incorrect probe labels. |
| P2-1 | CLOSED | M6, T39, P5,7. Canonical version `0.1.0`, editorial designation and draft status harmonized. |
| P2-2 | CLOSED | M188–194, T183–202, B1–151. Four-row falsification table and all 13 supplied DOI/arXiv identifiers visible in the PDF. |
| P2-3 | **OPEN — P2** | D8,68,103,174. Fast path and optional sections added, but advertised word count is materially understated. |

**16 of 20 findings fully closed.** One original material finding is downgraded to editorial severity. Two additional nonblocking observations are recorded below.

## 2. PDF, Reproducibility & Zero-Leak Check

- `LEVIN_BRIEFING_DOSSIER.pdf` (15 pp., 186,697 B, SHA-256 `70a9ca4fd4e4b4b8f9bf44902dff6361d205e31319c24ec96af11ad0cd012a66`): PASS. All 21 printed digests recovered correctly.
- `main.pdf` (9 pp., 453,424 B, SHA-256 `85886f24a42f1562569cad674651ac491f826792450cba429fb0ab76792e1588`): PASS. All 19 references and four falsification rows present.
- Offline reproduction: `python3 -I -B` and `python3 -I -B -O` on `reproduce.py` both exited `0` with byte-identical stdout (691 B, SHA-256 `eda498158676cb79af5b5c05263f56eb799bdd7e5e2b8539e031ad5e20a3e181`) and zero git diffs.
- Formal inventory & manifest: Foundation `e1b0a5c93` (`3,945` nodes, `3,944` proven, `1` assumed, `0` sorry), `29/29` module hashes, `252/252` unique proven declarations, `124/124` manifest theorem references, `3/3` manifest receipt hashes, `21/21` dossier receipt hashes, `bridge_audit.json` exact 64-hex `f33b8f1f24841db2997d4b05c118e2d4b258c21091f300ec55d1008da66c1085`.
- Independent leak verification: `10` text files, `2` raw PDFs, `41/41` dossier decoded streams, `59/59` manuscript decoded streams, `439` packed PDF objects, extracted text/metadata/outlines/annotations — **0 leaks**.

## 3. Remaining Findings

### P1-8 — Covariance-preserving drift is incorrectly characterized

**D124, M157, T157, A287, I2012.** `Foundation/Rung0_Substrate/GoCMeasurementInvarianceAndPoiseLaws.lean:1003` assumes $S^\top = -S$ and constructs the drift increment $\Delta A = S\Sigma^{-1}$, which is not itself skew-symmetric for anisotropic $\Sigma$.

**Required correction:** State that equal-time stationary covariance is unchanged under drift increments $\Delta A = S\Sigma^{-1}$ where $S$ is skew-symmetric ($S^\top = -S$). Preserve the generated appendix and inventory verbatim unless their upstream registry description is corrected.

### P1-13 — Preregistration is still presented as accomplished

**D79,157, M128,145,167, T168.** Sibling worktrees (`LP-02 @ 842f76cfbd`, `LP-03 @ c82a608693`, `LP-04 @ 0ccae2bee4`) do not yet contain committed experiment preregistrations.

**Required correction:** Use "proposed endpoints pending preregistration lock" until the corresponding committed records can be cited.

### P2 — Nonblocking observations

1. **P1-17 downgraded:** D80 and D197 still read `25/25 probes` — replace with `25/25 checks across 4 probes`.
2. **P2-3:** D8 advertises `~1,900` core words; the specified reading path contains `~3,585` source words (`3,647` PDF words) — shorten the path or correct the estimate.
3. **New P2 — PDF scan coverage:** `reproduce.py:466–481` skips dossier object 199 (an embedded font whose compressed payload ends with `\r`) because the stream regex consumes that byte — preserve the payload byte when handling stream delimiters.
4. **New P2 — Statistical wording:** `M148,191` and `T193` associate `p_Holm > 0.05` with equality — describe this as failure to establish superiority and retain the charter's non-positive-effect condition.

## 4. Final Disposition

**REVISE before external circulation. Maintain `status: "draft"`.** Correct the two material prose issues, reconcile the minor labels, regenerate the PDFs and repeat the existing deterministic checks. Preserve all original receipts and the archived R1 review. No further broad scientific audit is recommended.
