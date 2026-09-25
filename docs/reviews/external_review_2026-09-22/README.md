# External review, 2026-09-22 to 2026-09-25 (Claude session): creditless, unadjudicated

These reports were produced in one Claude Code session at Michael's request. They are **inputs
for adjudication, not Foundation decisions**. They grant no credit and change no claim, rung or
hypothesis state. Paths inside the reports refer to the session's original scratch locations; the
code and results were moved into this repository as listed below.

| Folder | Contents |
|---|---|
| `foundations/` | Four audits: Lean integrity (`A_lean.md`), physics and first principles (`B_physics.md`), learning core (`C_learning.md`), program trajectory (`D_trajectory.md`) |
| `inventory/` | Lean inventories (`L1_outside_lib.md`: snapshot lineage; `L2_foundation_lib.md`: library clusters and gaps) and the history of in-loop learning attempts (`H_history.md`) |
| `gapmap/` | `MIND_GAP_MAP.md`: all 213 architecture rows mapped to formal and empirical status |
| `compression/` | Compression review (July corpus), Fold R-series review, value inventory. **Fold-KV is INTERNAL / pre-patent-filing**, so do not copy these files to any public place. |

Related work moved into the repository:
- `experiments/lm_core/negentropy_loop_stage1/`: the stage-1 local-learning experiment (code, frozen
  preregistration, results, `results/analysis/STAGE1_RESULTS.md`).
- `experiments/lm_core/formalization/coherence_contrast_kl/`: the Lean candidate F1 (coherence
  contrast = exact KL gradient, finite case). It compiles against Foundation main on the three
  standard axioms, and the referee verdict was PASS-WITH-FIXES. It is **not** imported into
  `Foundation.lean` or registered.
- `experiments/lm_core/nursery_gate_v0/`: organism v0 plus Growth Gate milestone 1.
