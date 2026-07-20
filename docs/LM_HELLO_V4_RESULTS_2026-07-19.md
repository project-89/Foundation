# LM-HELLO v4 — RESULTS: N2 READS N1 (the N2-feasibility dual gate)

**Date:** 2026-07-20 (filename keeps the 07-19 arc date, matching the prereg's own filename — the
taskgate D-V4-1 precedent). **Status:** development-tier dual-gate readout per
`docs/LM_HELLO_V4_PREREG_2026-07-19.md` (committed `8471e3b` BEFORE any statistic ran). **No frozen
token; no EP learner was run** — Phase 2 is gated on a Phase-1 pass and the gate did not pass, exactly
as pre-committed. Rig: `experiments/lm_hello/lm_hello_v4.py` (NEW file; all prior lm_hello files
read-only, imported unmodified). Results: `lm_hello_v4_results.json`; logs `v4_phase1.log`,
`v4_rescue.log`; smoke `lm_hello_v4_smoke.json`. Runtime: Phase-1 grid 4474 s (~75 min) + rescue
6000 s (~100 min).

**Bottom line up front. THE GATE DID NOT PASS — and the failure is now LOCALIZED.** All six
pre-registered N2 configurations (G1–G6: pairlocal-content-K × Laplacian-normalized × bank/mixed
wires × 32/48 sites × β ∈ {4,8} × H2 ∈ {1.5,2.5}) are **`N2GATE-FAIL-INFEASIBLE`** on BIND3 (3 seeds,
leave-one-seed-out robust, every cell): BPTT **through the N2 settle with exact gradients** reaches
only 0.218–0.242 held-out vs the required `majority+0.15 = 0.388`. The two licensed overfit-rescue
re-runs at `n_train=1200` (G3, G5 — the two largest train−heldout gaps, cap 2, rule frozen in the
prereg) **fail harder** (0.200/0.217; train converges to a genuine 0.29–0.32 plateau) — ruling out
under-data/under-training as the explanation. **The disclosed post-hoc localization diagnostic then
shows every operand is ~perfectly decodable at N2's input** (v_k from N1's own fact-window state:
0.999–1.000; v_k from the 16-dim wire bank drive: 0.96–1.00, 3 seeds, all three facts) — so N1
encodes the operands, the per-site-drive wire delivers them intact, and **the wall is the k-ary
modular COMBINATION LEARNING inside the N2 settle itself**, not the instrument, not the wire, not
window selection (taskgate2), not value encoding (taskgate1). The frozen probes never saturate
(oracle_randN2 0.210–0.224, oracle_wire 0.205–0.224, both ≈ majority) — this is a pure feasibility
wall, the same leg that killed taskgate rounds 1–2, now surviving the strongest architectural
response the theory licenses.

---

## 1. Phase-1 gate table (BIND3; 3 seeds; frozen bars `MARGIN_FEAS = ROOM_MARGIN = 0.15`; majority
0.238, pooled 0.204, pooled_ok everywhere; required bptt ≥ 0.388)

| config | form (legality) | wire | N2 | β | H2 | **bptt** | bptt train | oracle_randN2 | oracle_wire | room | **TOKEN** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 | pairlocal (exact) | bank | 32 | 4 | 1.5 | **0.242** | 0.468 | 0.211 | 0.219 | +0.020 | N2GATE-FAIL-INFEASIBLE |
| G2 | pairlocal (exact) | bank | 48 | 4 | 1.5 | **0.231** | 0.477 | 0.224 | 0.224 | −0.001 | N2GATE-FAIL-INFEASIBLE |
| G3 | pairlocal (exact) | bank | 48 | 8 | 2.5 | **0.228** | 0.542 | 0.216 | 0.224 | +0.003 | N2GATE-FAIL-INFEASIBLE |
| G4 | laplacian (~2% bias, disclosed) | bank | 32 | 4 | 1.5 | **0.218** | 0.496 | 0.219 | 0.219 | −0.019 | N2GATE-FAIL-INFEASIBLE |
| G5 | laplacian (~2% bias, disclosed) | bank | 48 | 8 | 2.5 | **0.233** | 0.517 | 0.222 | 0.224 | +0.005 | N2GATE-FAIL-INFEASIBLE |
| G6 | pairlocal (exact) | mixed | 48 | 4 | 1.5 | **0.221** | 0.399 | 0.210 | 0.205 | +0.009 | N2GATE-FAIL-INFEASIBLE |

All six tokens are leave-one-seed-out robust (no flip on any config,
`lm_hello_v4_results.json` `VERDICT.leave_one_out`). Every arm within a config shares the identical
cached N1 states, wire, and N2 init draw (selection budget symmetric within configs; the grid itself
is the pre-registered feasibility search, disclosed as such).

## 2. The licensed rescue (prereg §4 contingency; run because every config showed the overfit
signature train ≈ 0.40–0.60 vs held-out ≈ chance)

Qualifying (mean train−heldout gap ≥ 0.25): G3 (0.315), G5 (0.283), G4 (0.279). Cap = 2; frozen rule
= two largest gaps → **G3, G5** (recorded in `rescue_selection`; G4's exclusion is the cap operating,
disclosed — its gap trails G5 by 0.004 and its form (laplacian) is covered by G5).

| config | n_train | **bptt** | bptt per-seed | train per-seed | oracle_randN2 | oracle_wire | room | **TOKEN** |
|---|---|---|---|---|---|---|---|---|
| G3-R1200 | 1200 | **0.200** | [.172,.197,.231] | [.286,.289,.312] | 0.208 | 0.217 | −0.019 | N2GATE-FAIL-INFEASIBLE |
| G5-R1200 | 1200 | **0.217** | [.192,.219,.239] | [.323,.316,.312] | 0.217 | 0.217 | −0.005 | N2GATE-FAIL-INFEASIBLE |

With 4.6× the data, train accuracy **converges to a genuine plateau at 0.29–0.32** (above chance 0.20,
far below feasibility) and held-out sits at/below majority — the 260-example train accuracies of
0.4–0.6 were memorization, and **more data makes the held-out number worse, not better**. This is
byte-for-byte the taskgate-round-1 §2.1 pattern (train 0.327 / held-out 0.210 at 1200), now
reproduced THROUGH an N2 settle. Leave-one-seed-out robust on both rescue cells.
**RESCUE WINNER: NONE — Phase 2 does not run** (the pre-registered STOP).

## 3. The localization diagnostic (disclosed post-hoc, non-gating; run AFTER the gate tokens were
final, numbers transcribed verbatim from the run)

Is each operand even present at N2's input? Logistic oracle on cached data, per fact k, 3 seeds
(scratch script importing the rig read-only; `oracle_logistic` convention, chance 0.20):

| fact k | v_k from N1's fact-window state x_k (72 dims) | v_k from its G1 wire bank drive [cos ψ, sin ψ] (16 dims) |
|---|---|---|
| 0 | **1.000** [1.0, 1.0, 1.0] | **1.000** [1.0, 1.0, 1.0] |
| 1 | **1.000** [1.0, 1.0, 1.0] | **0.961** [.939, .997, .947] |
| 2 | **0.999** [1.0, 1.0, .997] | **0.983** [.994, 1.0, .956] |

**Reading:** (i) N1's frozen flux carries each fact's value essentially perfectly at that fact's own
window — consistent with v3's per-site-family saturation finding, and directly refuting any
instrument-side explanation of the gate failure. (ii) The fixed random per-site-drive wire preserves
the operands almost losslessly into N2's drive fields. (iii) Therefore the failure is **inside the
combination step itself**: with all three operands cleanly presented on separate banks, 400 epochs of
exact-gradient training through the settle cannot make the substrate COMPUTE `(v_0 + 2v_1 + 3v_2)
mod 5` in a held-out-generalizing way. The linear-readability wall of taskgate2 §5.1 is thereby
SHARPENED, not merely confirmed: it is not "a linear decoder cannot realize the modular sum" alone —
**a trainable nonlinear equilibrium combiner of this family (content-K Kuramoto settle, either
legality form, either wiring, both sizes) also fails to LEARN it under exact gradients at this
scale**, while partially fitting it in-sample (0.29–0.32 > chance).

## 4. Verdict and what it means

**Per the prereg §8: the decisive negative is the headline.** The N2-reads-N1 combination step —
the quadruply-motivated architecture (theorem-forced symmetric learner + per-site-drive wire;
steering-organ §6; freeze-N1/learn-elsewhere; the taskgate2-named fix) — **is not BPTT-feasible on
BIND3 over this design space**: {pairlocal exact-legal content-K, Laplacian-normalized near-legal
content-K} × {per-fact-bank, mixed} wires × {32, 48} sites × {β 4, 8} × {H2 1.5, 2.5} × {260, 1200}
training examples. Since certified EP cannot beat the exact-gradient ceiling on the same
architecture, running Phase 2 would have measured nothing; the discipline held.

**What this does and does not kill:**
- It does NOT touch the steering-organ theory (OVERLAY §6): the EP-legality argument (FiniteTempEP +
  Cancellation + CONTENT_K) stands; what failed is a specific *task-realization* of the combination
  hypothesis — a k-ary modular sum computed spatially in one N2 settle from drive-presented operands.
- It KILLS (at dev tier, this design space) the specific hope that "a second settle = the missing
  combination mechanism" for BindTask-style k-ary modular binding. Three independent walls now align:
  linear decoders fail (taskgate 1–2), a settling nonlinear combiner fails to learn (this gate), and
  the wave-1 CSP binding lift does not transfer to this harness (taskgate 2). The BindTask
  family/flux-classification harness itself is now the leading suspect — its label is a *group
  operation* (mod-C sum), the known-hardest function class for gradient learners (the grokking
  regime), and nothing in the substrate family is group-structured.
- Honest scope caveats (named, not tested): BPTT budget was frozen at 400 epochs — grokking-type
  delayed generalization at 10–100× epochs is not excluded; the wire windows are human-authored
  (fact_pos); the N2 readout is one terminal settle (no sequential/recurrent N2); Adam on a settle
  can under-optimize (the bimodal-BPTT weakness the v3 referee already flagged).

**Recommended next moves (for the orchestrator; none started here):**
1. **Change the task, keep the architecture.** The gate machinery is now built and cheap. Run the
   same dual gate on a NON-group-structured genuinely-joint label (e.g. a random balanced 2-ary→3-ary
   LUT composition, or the CSP joint-relaxation task ported natively) before concluding anything
   about N2-reads-N1 in general. If feasibility opens there, Phase 2 (the certified EP arms, already
   implemented and smoke-tested in this rig) runs unchanged.
2. **If mod-C is the point, give N2 group structure**: ring-phase operand encoding at the WIRE
   (ψ ∝ 2π w_k v_k/C directly — testable with the existing wire slot) makes the modular sum a phase
   ADDITION the substrate natively supports; that is a different, sharper hypothesis about WHERE the
   group structure must live (in the wire's code, not the learner).
3. A fresh FATAL-capable referee for this scout thread before any freeze-tier claim.

## 5. R1–R7 / discipline accounting

R1 balance: exact (BindTask group-theoretic, inherited). R2 majority anchor: recomputed per seed
(0.225–0.253). R3 collapse guard: no arm collapsed (bptt pred_max ≤ ~0.5; oracle diags normal).
R4 feasibility gate: the Phase-1 bar itself (majority+0.15), never reached. R5 floor:
max(majority, pooled) = 0.238, pooled_ok everywhere. R6 gradchecks at config: mouth closed form
PROVEN-exact (cos 1.000000, resid 1.8e-11, null 3.2e-19); K-EP contrast direction check cos_S=0.636 /
cos_a=0.598 (smoke scale; the full at-config recheck is wired into `--phase2` and was correctly never
reached). Torch/numpy settle parity: 1.1e-16 (pairlocal) / 8.9e-16 (laplacian). R7: machine tokens
emitted by the adjudicator (`v4g.gate_token` reused verbatim, oracle slot = max of the two frozen
probes — stricter than round 1's single-probe room).

## 6. Disclosed deviations (none is a bar change or a seed reroll)

- **Dev-1:** the rescue-selection rule instantiation ("two largest gaps") — the prereg fixed the cap
  (2) and the trigger (gap ≥ 0.25) but not the tie-break among 3 qualifiers; the rule chosen is
  recorded in-band (`rescue_selection.rule`) and G4's exclusion is disclosed (§2).
- **Dev-2:** the §3 localization diagnostic is post-hoc and non-gating (run after all gate tokens
  were final), from a scratch script (not committed; numbers transcribed verbatim) — the
  taskgate-§2 precedent for supplementary diagnostics, named per CLEAN_RIG discipline.
- **Dev-3:** `--rescue` was added to the rig AFTER the base grid completed (commit `30edcd0`),
  implementing the prereg §4 contingency exactly as written; the base-grid code paths were not
  touched (git diff is additive).
- The double `RESCUE WINNER` / duplicated per-seed log lines in `v4_rescue.log` are an artifact of
  checkpoint-resume printing, not double runs (the JSON holds exactly 3 per-seed records per cell).

## 7. Files

- Prereg: `docs/LM_HELLO_V4_PREREG_2026-07-19.md` (§10 appended with this summary).
- Rig: `experiments/lm_hello/lm_hello_v4.py`.
- Results: `experiments/lm_hello/lm_hello_v4_results.json` (grid + rescues + selection record).
- Smoke: `experiments/lm_hello/lm_hello_v4_smoke.json`. Logs: `v4_phase1.log`, `v4_rescue.log`.
- N1 caches / checkpoints: `experiments/lm_hello/v4_ckpt/` (untracked, regenerable).
- Read-only reused: `lm_hello_v3.py`, `lm_hello_v4_taskgate.py`, `ear_mouth_training.py`.
