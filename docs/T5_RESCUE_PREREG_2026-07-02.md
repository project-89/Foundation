# T5 RESCUE PRE-REGISTRATION: amplitude-as-precision under heteroscedastic input

**Status:** EXECUTED 2026-07-02 — §4's frozen protocol was written BEFORE its run (smoke 4.8 s,
verdict run 14.5 s, same day), and the verdict is in §7: **BRANCH 5, PRECISION DIES** (robust on the
untouched seeds). §3 is a verdict RECORD of runs that already executed under their own earlier
locks — nothing in §3 was re-registered. §1–6 are frozen text; results were appended as §7 only.
**Script:** `experiments/coherence_head/exp96/96_amp_differentiation_clean.py --mode svo-precision`
**Rig-side prereg (locked before its runs):** `experiments/coherence_head/exp96/EXP_AMP_PRECISION_SPEC_2026-07-02.md`
**Instrument standard:** `lattice_engine/docs/CLEAN_RIG_STANDARD.md` (checklist enumerated in §5)
**House style:** follows `foundation/docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` §4 (disclosure-first,
frozen thresholds, both-way falsifiers, AMBIGUOUS never relabeled PASS).

---

## 1. Hypothesis (T5, from `LEARNING_THERMODYNAMICS_2026-07-02.md:68-79`)

**Amplitude = precision.** In the von Mises generative reading, amplitude is circular precision
(concentration κ); stationarity of F gives the fixed point `a* = R₀⁻¹(r)`, of which Axiom 6's
relaxation law is the linearization. The engine's amplitude law is
`da/dt = γ(r_local − a)` — verified at `lattice_engine/src/kuramoto.rs:164`
(`let da = gamma * (r_local[i] - phase.amplitude[i]);`) and, in the exp96 rig, at
`96_amp_differentiation_clean.py:70` (`new_amp = amplitude + self.dt * self.gamma_a * (r − amplitude)`,
γ_a learnable, init 0.5, self-anchored **causal** resonance r).

**The prediction that makes T5 falsifiable here:** precision weighting is vacuous on homoscedastic
input — so WS2-B's AMP-NEUTRAL null (−0.47 pt TinyStories, `results_amp_2026-07-01.json`;
Δ = +1.09 pt < 5 on SVO held-out-PAIR, `results_svo_2026-07-01.json`) is a *prediction* of T5, not
an excuse. Conversely, under **heteroscedastic** input (per-slot reliability differences), the
amplitude field MUST bind: AMP-on must beat AMP-off on the noisy arm, with the signature
**a tracks local reliability** (settled a lower at unreliable slots). If amplitude stays inert on
its own predicted home turf, the precision reading is dead.

## 2. Chronology disclosure (what has already been seen; what is still blind)

Per the keystone-prereg discipline (§4.1 there): every run that has already executed is disclosed
here with its lock, and no post-hoc registration is claimed for it.

| When (mtime) | What | Lock status |
|---|---|---|
| 2026-07-01 23:21 | WS2-B full run (SVO + TinyStories) | locked by `EXP_AMP_DIFFERENTIATION_SPEC_2026-07-01.md` before run |
| 2026-07-02 ~00:0x | T5 v1 smoke (subject-corruption design) | locked by `EXP_AMP_PRECISION_SPEC_2026-07-02.md` §1–6; smoke FAILED its own manipulation check structurally (spec §7 records it) |
| 2026-07-02 (pre-full-run) | v2 redesign (majority-verb) written into spec §7 | open deviation, before the full run |
| 2026-07-02 00:20 | v2 PILOT, 1 seed × 5 epochs (`results_amp_precision_2026-07-02_quick.json`) | labeled quick/pilot; **seen** |
| 2026-07-02 00:21 | v2 FULL, 3 seeds × 30 epochs (`results_amp_precision_2026-07-02.json`) | verdict under the locked v2 rule; **seen** |

**What is genuinely blind:** seeds 43 and 44 at the 5-epoch operating point (the only operating
point where the manipulation check has ever passed — see §3.3). No run at that point with those
seeds exists anywhere on disk. That cell is what §4 freezes. Seed 42 at 5 epochs is the pilot and
is NOT blind; the §4 rule handles it explicitly.

## 3. Record of the executed runs (verdicts computed from raw artifacts, not transcribed)

### 3.1 WS2-B (context): AMP NEUTRAL / DYNAMICS SUFFICE
Held-out-PAIR pair-ranking, mean over seeds {42,43,44} (per-seed values from
`out/exp96_pure_lattice/results_svo_2026-07-01.json`): s0 50.00 (structural chance floor held),
s3 87.98 (seed sd 2.85), s3-amp 89.08 (sd 3.44), transformer 98.42. Δ_amp = +1.09 < 5 →
**DYNAMICS SUFFICE** (locked rule §3 of the WS2-B spec). TinyStories Δ_amp = −0.47 pt → AMP NEUTRAL.
[EMPIRICAL, rig-clean, scope: this corpus/rig family.]

### 3.2 T5 v1 (subject corruption): manipulation structurally ineffective
Corrupting a task-irrelevant slot *helped* the amplitude-free arm (het/s3 82.4 vs homo/s3 77.0 at
5 epochs — subject-invariance augmentation), and no suppression signature. Recorded in spec §7.
Lesson (general): heteroscedasticity only creates selection pressure for precision if the corrupted
slot is **load-bearing and actively misleading**. [EMPIRICAL, pilot-scale.]

### 3.3 T5 v2 (majority-verb, the locked 2×2) — the executed verdict
Design: `the <s> <v1> <v2> <v3> the <o> .`, redundant category signal; corruption replaces ONE verb
slot with a verb from a different category (lexically normal, actively misleading; reliability
inferable only in context → static/embedding precision cannot solve it). p_train = 0.5; het eval =
all instances corrupted. 2×2: {homo, het} × {s3, s3-amp}, seeds {42,43,44}.

**Full run (30 epochs), from `results_amp_precision_2026-07-02.json`:**
cells homo/s3 = 100.00, homo/s3-amp = 100.00, het/s3 = 99.52, het/s3-amp = 99.52 (per-seed sd 0.15).
Manipulation drop = 0.48 pt < 3 → the locked v2 rule fires its named branch:
**PHASE-MAJORITY ROBUSTNESS** — at full training the settling dynamics natively resist the
misleading minority verb (Kuramoto attraction to the agreeing cluster); nothing is left for
amplitude to rescue. Suppression signature ABSENT (a_clean − a_corrupt = −0.0087; the corrupted
slot's settled amplitude was slightly HIGHER). [EMPIRICAL, verdict called by the locked rule.]

**Pilot (5 epochs, seed 42 only), from `results_amp_precision_2026-07-02_quick.json`:**
manipulation drop 4.60 ≥ 3 (check PASSES — the only operating point where it ever has);
Δ_het = −0.39 < rescue bar max(2, 2.30); signature absent (−0.0105).
Pattern = PRECISION DIES, **but n=1, pilot-labeled — not a verdict.**

### 3.4 The evidential gap this document closes
At 30 epochs the task saturates (homo cells at exactly 100.0) and the manipulation check fails —
so the executed full run closed via the robustness branch and **the PRECISION-DIES branch has never
been reached at verdict strength.** The decisive T5 question — *given demonstrably effective
heteroscedastic pressure, does amplitude bind?* — currently has an n=1 answer. §4 converts it to a
3-seed pre-registered verdict at the operating point where the pressure demonstrably bites.

## 4. FROZEN PROTOCOL — the mid-training-window verdict run (blind cell)

### 4.1 Manipulation (unchanged from the locked v2 design)
Identical corpus generator, corruption operator, splits, arms, optimizer, and code path as §3.3
(`run_svo_precision`, `96_amp_differentiation_clean.py:324-410`). The ONLY changes from the
executed full run: `epochs = 5` (the window where the manipulation check passed in the pilot) and
seeds {42, 43, 44}. Rig patch adds `--epochs/--seeds/--out-tag` overrides and per-slot resonance
telemetry (r at corrupted vs clean verb slots) — diagnostics only, no change to training,
evaluation, or the verdict path; defaults leave all prior modes bit-identical.

### 4.2 Arms and cells
2×2 × 3 seeds = 12 trainings: {homoscedastic (clean), heteroscedastic (1 misleading verb/sentence,
p_train 0.5, het eval fully corrupted)} × {s3 (AMP-off), s3-amp (AMP-on)}. AMP on/off is the model
class (`CausalLatticeLM` vs `AmpCausalLatticeLM`, `96_amp_differentiation_clean.py:46`); everything
else shared.

### 4.3 Observables and FROZEN thresholds
Metric: held-out-PAIR legality pair-ranking (chance 50), means over the 3 seeds.

- **Gate W (manipulation effective at the window):** drop_w = m(homo/s3) − m(het/s3) ≥ **3.0 pt**
  (inherited unchanged from the locked v2 rule).
- **PRIMARY:** Δ_het = m(het/s3-amp) − m(het/s3). **Rescue bar B = max(2.0, 0.5·drop_w)** —
  inherited verbatim from the locked v2 rule (spec §7; implemented at
  `96_amp_differentiation_clean.py:385`). *Justification against the measured noise floor:* WS2-B's
  seed-level sd on this metric family is 2.85–3.44 pt (§3.1) at 30 epochs on the harder 1-verb task;
  the executed 2×2 at 30 epochs shows sd 0.15 pt. B ≥ 2.0 therefore sits well above the observed
  within-design seed noise (0.15) while acknowledging the family-level 3 pt scale; the 0.5·drop_w
  term makes the bar scale with the actual induced loss (the pilot's drop 4.6 → B = 2.3).
- **Homoscedastic control:** |Δ_homo| < 5 pt (must replicate WS2-B's amp-neutrality).
- **SIGNATURE (a tracks reliability, mandatory for a positive):** mean over seeds of
  a(clean verb slots) − a(corrupted verb slot) > **0.01** in the het/s3-amp arm (settled amplitudes,
  `verb_slot_amp_stats`). *Known mechanical ceiling, stated in advance:* with 3 settling steps,
  dt = 0.1, γ_a ≈ 0.5, a can move only ≈ 15% of (r − a) per forward pass — the signature threshold
  is small for this reason; a rescue claimed without the signature is not precision.
- **Secondary (diagnostic, non-verdict):** per-slot resonance r at corrupted vs clean slots —
  localizes a failure: r blind to dissonance (sensor failure) vs r sees it but a doesn't move
  (actuator too slow) vs a moves but doesn't help (readout indifference).

### 4.4 Decision rule (frozen; called by the numbers)
1. **Gate W fails (drop_w < 3):** **WINDOW UNINFORMATIVE** — the manipulation is only transiently
   effective and the design closes on §3.3's PHASE-MAJORITY ROBUSTNESS branch; amplitude was never
   given a live target on this design. T5 remains unrescued-and-unkilled on THIS design; any further
   attempt requires a new design and a new prereg. (This outcome is reported as-is; it is NOT
   PRECISION DIES.)
2. Gate W passes and **Δ_het ≥ B AND |Δ_homo| < 5 AND signature > 0.01:** **PRECISION RESCUED
   (window-scoped)** — the amplitude sector reopens with a defined function; T5 → theorem track
   (a* = R₀⁻¹(r) derivation + `R₀` strict-monotonicity Lean node); a full-training follow-up on a
   non-saturating task becomes the next required test (this verdict's scope is the mid-training
   window ONLY — Clean Rig rule 10).
3. Gate W passes, Δ_het ≥ B, signature absent: **AMP WINS WITHOUT SUPPRESSION SIGNATURE** — not
   precision; investigate before any credit.
4. Gate W passes, Δ_het ≥ B, Δ_homo ≥ 5: **NOT PRECISION** (helps everywhere) — rig delta;
   investigate.
5. Gate W passes and **Δ_het < B:** **PRECISION DIES** — no rescue on T5's own predicted home turf
   at an operating point where the heteroscedastic pressure demonstrably bites (3-seed verdict
   strength). The amplitude sector closes at "decorative" for this rig family; the T5 derivation
   loses its empirical motivation (the a* = R₀⁻¹(r) fixed point may still be written as theory, but
   it no longer converts the WS2-B null into a prediction *of anything observed to matter*).

**Seed-42 handling (the pilot leak):** the seed-42 leg replicates the pilot bit-for-bit up to MPS
nondeterminism (same code path, same rngs) and is disclosed as SEEN. **Robustness gate:** the fired
branch must be unchanged when computed on the untouched seeds {43, 44} alone; if the branch flips
without seed 42, the verdict is **AMBIGUOUS** — reported loudly, never relabeled.

**Falsifiers both ways, verbatim commitment:** a branch-5 outcome kills the precision reading of
amplitude on this rig family (a negative result is a result and will be recorded in the foundation
ledger as such); a branch-2 outcome commits the program to the a*-fixed-point derivation and a
scaling follow-up — not to a victory lap.

### 4.5 Budget / seeds / abort criteria
12 trainings × 5 epochs on a 40-word, ~2.3K-sentence corpus (MPS). The executed 30-epoch version
of the identical loop completed in minutes; estimate ≤ 10 min wall-clock (measured by a 1-epoch
smoke before the verdict run; if the smoke projects > 3 h, the run is staged, not executed).
Smoke run (`--out-tag smoke`, 1 seed × 1 epoch) is harness-proof only, never interpreted.
Abort: any no-leak assertion failure aborts the run (rig is dirty), any NaN/divergence in training
reported and the affected cell re-run once with the same seed before declaring AMBIGUOUS.

## 5. Clean Rig checklist (all 10, per the standard)

1. **Held-out split** — eval on held-out (subject, object, category) combinations (~25%), split
   before training inside `make_majority_corpus`; never seen at any corruption rate.
2. **Causal masking** — K strictly lower-triangular (`compute_K_matrix`, base rig); mechanical
   no-leak assertion runs per arm per seed INCLUDING the amp arm (r could leak; gated).
3. **Leakage gate** — corruption replacements drawn independently of the triple; corrupted verbs
   carry no information about the legal object. s0's structural chance floor was verified in WS2-B
   (50.00 exactly, §3.1).
4. **Cross-distribution validity** — held-out combinations are held-out rule instantiations;
   scope stays "this corpus family" (rule 10 applied in §4.4 branch 2).
5. **Confound ablations** — the 2×2 IS the confound control (homoscedastic row = amp-effect
   without noise; s3 column = noise-effect without amp); corruption vocabulary ⊂ existing verb
   vocabulary (no new tokens).
6. **Live-critical substrate** — n/a: standalone rig, no L1 substrate; nothing here measures the
   living loop (reason stated, not waved).
7. **Measure the intermediate** — mandatory suppression signature + per-slot resonance telemetry
   (§4.3); a positive without the intermediate signature cannot fire branch 2.
8. **Pre-registered decision rule** — §4.4, thresholds frozen in §4.3, falsifiers both ways,
   seed-noise band measured not assumed (§4.3), robustness gate against the disclosed pilot leak.
9. **Methodology-depth citation** — every number in §3 recomputed from the raw JSONs on 2026-07-02,
   file paths given; rig code read (`96_amp_differentiation_clean.py`, `96_pure_lattice_lm_clean.py`,
   `kuramoto.rs:154-166`).
10. **Scope at gate width** — all verdict branches carry their scope in the sentence (window-scoped,
    rig-family-scoped, design-scoped).

## 6. Outputs

- Verdict run: `out/exp96_pure_lattice/results_amp_precision_2026-07-02_window.json` + log.
- Smoke: `out/exp96_pure_lattice/results_amp_precision_2026-07-02_smoke.json` (harness-proof only).
- This document gains a **§7 RESULTS** appendix after the run — appended, never edited into §4.

---

## 7. RESULTS (appended 2026-07-02, after the frozen run; §1–6 untouched)

**Run:** `python3 96_amp_differentiation_clean.py --mode svo-precision --seeds 42,43,44 --epochs 5
--out-tag window` — 14.5 s wall-clock (MPS). Smoke (harness-proof, 1 seed × 1 epoch): 4.8 s, all
no-leak assertions passed, telemetry fields present. Artifacts:
`out/exp96_pure_lattice/results_amp_precision_2026-07-02_window.json` (+ `_smoke.json`,
`amp_precision_window_2026-07-02.log`).

**Numbers (held-out-PAIR pair-rank; per-seed 42/43/44):**
homo/s3 = 100.000/100.000/100.000 · homo/s3-amp = 100.000/98.958/99.957 ·
het/s3 = 95.399/94.010/92.708 (sd 1.35) · het/s3-amp = 95.009/89.149/93.880 (sd 3.11).

**Frozen rule (§4.4), computed independently from the raw JSON:**
- **Gate W: PASS** — drop_w = 5.96 pt ≥ 3. The heteroscedastic pressure demonstrably bites at this
  window, at 3-seed strength (the condition §3.4 said had never been met at verdict strength).
- **PRIMARY: Δ_het = −1.36 pt** vs rescue bar B = max(2.0, 0.5·5.96) = 2.98 → **no rescue**; the
  amplitude arm is directionally WORSE on the heteroscedastic cell.
- Homoscedastic control: Δ_homo = −0.36 (|·| < 5 — WS2-B amp-neutrality replicates).
- **Signature ABSENT:** a(clean) − a(corrupted) = **−0.0084** (the corrupted slot's settled
  amplitude is slightly HIGHER). Amplitude does not track reliability.
- **BRANCH 5 — PRECISION DIES.**
- **Robustness gate (untouched seeds {43,44} only): same branch** — drop_w 6.64, Δ_het −1.85 <
  B 3.32, signature −0.0073. CONSISTENT; not AMBIGUOUS. Seed-42 leg reproduced the disclosed
  pilot exactly on all behavioral metrics (pair-rank/top1 float-equal: 95.3993/95.0087) and to
  2.5e-9 on amplitude telemetry (MPS last-bit nondeterminism) — determinism of the code path
  verified, not assumed.
- The rig's in-run verdict (locked v2 rule) fired the same branch independently.

**Secondary diagnostic (§4.3, mechanism localization):** r(clean) − r(corrupted) = **+0.0095**
(+0.0105 on blind seeds) — the resonance *sensor* does weakly register the dissonance (~1.6% on the
r scale), but settled amplitude moves the WRONG way (a_sig < 0): the embedding-derived initial
amplitude of the corrupting token swamps the ≤15%-per-forward-pass relaxation toward r (§4.3's
pre-stated mechanical ceiling). Localization: not sensor-blindness — actuator too weak relative to
static magnitudes, and even the induced differences have no behavioral benefit (Δ_het < 0).

**Verdict, at gate width (Clean Rig rule 10):** [EMPIRICAL, 3 seeds, pre-registered]
**Amplitude-as-precision (T5) is REFUTED on this rig family** — on its own predicted home turf
(effective heteroscedastic input, verified by Gate W), with the homoscedastic control replicating
the WS2-B null, the amplitude field neither improves behavior nor tracks reliability. Combined with
§3.3 (30-epoch: PHASE-MAJORITY ROBUSTNESS — settling alone absorbs the misleading minority) and
§3.1 (WS2-B: AMP NEUTRAL / DYNAMICS SUFFICE), the amplitude sector of the exp96 lattice family
closes at **"decorative"**: per the §4.4 branch-5 verbatim commitment, the a\* = R₀⁻¹(r) fixed-point
derivation loses its empirical motivation (it converted the WS2-B null into a prediction, but the
same theory's positive prediction — binding under heteroscedasticity — has now failed at verdict
strength). The theory may still be written as mathematics; it no longer has an observed function to
explain in this rig.

**Scope limits (honest, not softening):** (i) this rig's actuator is weak by construction
(3 settling steps × dt 0.1 × γ_a≈0.5 ⇒ ≤15% relaxation per pass; γ_a IS learnable and training did
not choose to grow it — but a rig with deeper settling or a-persistent-across-tokens dynamics is a
different family and would need its own prereg); (ii) the corruption is single-token contextual
dissonance against a redundant majority — other unreliability structures (e.g. graded per-slot
noise, temporally persistent unreliability) are untested; (iii) mid-training window (5 epochs) —
at 30 epochs the design saturates and the question is unposeable on this corpus (§3.3). A future
T5 defense must name which of (i)–(iii) it attacks and pre-register accordingly; absent that, the
default standing of amplitude dynamics in this program is decorative.

---

## ERRATA (appended 2026-07-03, adversarial-referee pass — outside all frozen sections)

1. **§1 (:18-19) "of which Axiom 6's relaxation law is the linearization" is SUPERSEDED** by the
   sibling derivation (`T5_AMPLITUDE_PRECISION_2026-07-02.md` §2-3, cert-verified): Axiom 6's law
   `ȧ = γ(r·ā − a)` is NOT a linearization of the licensed dynamics — it provably COLLAPSES
   (d(ā)/dt = γā(mean r − 1); no heterogeneous interior fixed point) and is REPLACED. The rig's
   law `ȧ = γ(r − a)` (the one this experiment actually toggles) is the exact Fisher-metric flow
   of the same free energy in mean-resultant units — so the experiment tested the RIGHT law; the
   sentence merely misattributed its pedigree. No verdict quantity is affected.
2. **§5 (:114-115) line-number correction:** the rescue-bar implementation is at
   `96_amp_differentiation_clean.py:397` (not :385).
3. **Process note for the ledger:** the §1-6 freeze-before-run of THIS doc cannot be
   independently proven from disk (file untracked in git at run time; §7 append moved mtime).
   The frozen decision rule itself pre-dates this session (prior session's spec v2 lock,
   disclosed in §2), and the referee independently re-ran the full 12-training protocol with
   identical cells. ADOPTED PROCESS FIX going forward: preregs are git-committed BEFORE any
   verdict run, so freeze-order is provable from history.
