# Stage-1 run: decisions fixed before the full run

Written 2026-09-22, before any full-run result exists. Scope: a creditless development run, not a
Foundation-registered experiment. The design is `../design/NEGENTROPY_LOOP_DESIGN_DRAFT.md`.

## Deviations from the draft, accepted as defaults

1. **Complex couplings in the A1 family.** A1 uses K·cos + L·sin bonds, the same local contrast law
   (still the exact KL gradient; this is the directional-unit Boltzmann machine with complex weights).
   The cos-only rule cannot represent random-phase prototypes.
2. **Bias fields.** Bias fields are bonds to two oscillators permanently clamped at 0 and π/2. Without
   them every model marginal is uniform.
3. **Predict protocol.** Prediction is a Rao-Blackwellised average of exact 1-D conditionals, shared
   by all energy-based arms.
4. **G heat matching.** G uses heat-feedback matching. The literal norm-matched random update
   dissipates 9–12× A1's heat, so it is not a heat-matched control.
5. **Tied selection.** G and I_shuffled are tied to A1_replica's selected hyperparameters, so that the
   heat reference is exact. `--untie` is a later sensitivity check.
6. **Selection targets.** T2 selects on the mean validation score over its 4 evaluation points. T3
   selects on in-distribution validation only.

## Run settings

- **Main run:** `--task T1,T2,T3 --k 4 --seeds 3 --stream-len 3000 --workers 8`.
  - k=4 is a strict prefix of k=6 for every arm, so budgets stay symmetric.
  - B_precise is not tied: it keeps its own selection budget.
- **Memory-matched KV run:** `--arms F_kv --kv-capacity 456` (456 × 6 bytes = 2736 bytes = A1's
  coupling storage), with the same tasks, k and seeds.
  - F's 3360-byte bandwidth-selection table is not counted, and this is stated.
  - The default F_kv run (whole stream stored, about 18 KB) is kept as the *strongest* null.

## Feasibility screen (T0), read before this run

The KV store reaches within 0.02–0.035 bits of the Bayes ceiling on T1 validation, over 3 world seeds.

- **T1 can test** whether local learning works at all, the thermodynamic rules (5, G versus A1) and
  the H prediction (rule 7).
- **T1 cannot test** substrate value against lookup (rule 4). Rule 4 is therefore read on T2
  (continual) and T3 (held-out composition) only.
- Any harder T1 variant will be declared in a separate note *before* it is run. It will apply to all
  arms, keep KV as the strongest null, and never be tuned on results from this run.

## Decision rules

These are the draft's section 6 rules, with the following wording fixed:

- **Instrument gate.**
  - The runner's "efficiency" is ln2·bits / (dS_med per sample). It is *not* the Goldt–Seifert η:
    ΔS_sys is unmeasured and it is not bounded by 1.
  - The "η ≤ 1" gate therefore cannot be applied in stage 1.
  - The instrument gate is instead the first-law closure (closure_rel < 1e-2 for every oscillator arm)
    together with the validation tests passing.
- **Rule 5 (negentropy ≠ intelligence).** A1_replica's test bits must exceed G's by more than 2
  combined standard errors at matched heat (|Q_G/Q_A1 − 1| < 0.05).
- **Rule 7 (native CLR).** H is predicted to carry no predictive information (test bits ≤ 0 against
  the prior), consistent with `one_drift_forbids_two_distinct_targets`.
- **Rule 2 (periodicity).** A1_replica against C_gaussian_twin, per task. "Periodicity decorative"
  holds on a task when C ≥ A1 − 2 standard errors.
- **Rule 4 (substrate value).** Read on T2 and T3 only, against D, E_signed, E_pos, F_kv (full) and
  F_kv (memory-matched).
- **Reporting.** Every arm's result is reported, whatever it says about the thesis.
