# SSC controls: is structure-specific capital mapping-specific and learner-general? (pre-registration)

**Status:** frozen before the registered run. This is the follow-up that the SSC Decision (lmw2-79f10c9b, narrowed grant)
named.
- **P2-1:** SSC may be a near-built-in readout of EP training. There was no non-EP learner and no
  consistent-wrong-mapping control.

## Design (`ssc_controls.py`, `analyze_controls.py`)

- **Organism and config:** the v0.3 organism and registered v0.3 config (eta, episodes per cue, init scale); set A
  only.
- **Scope:** all 6 bodies × seeds 1–5 × four arms.
- **Arms:**
  - **native:** EP on the true rule.
  - **wrongmap:** EP on a fixed permuted rule, rule'(c) = (rule(c) + 1) mod 4.
  - **hebb:** clamped Hebbian (non-EP). Clamp the cue on P and drive the consequence on L at 16× clamp, settle, then
    C += eta_h⟨z zᴴ⟩ − eta_h·decay·C, projected. There is no free phase and no contrast. eta_h = 0.01.
  - **frozen:** no learning.
- **Measures:** at pre and after A, accuracy against the true rule and against rule', and SSC (`ssc.ssc_v03`, the
  registered instrument) against each.

## Tests (frozen)

| Test | Arm | Condition per body (needs ≥ 4/5 seeds) | Body set | Passes if |
|---|---|---|---|---|
| **S1 specificity** | wrongmap | dSSC_true < 0 AND dSSC_wrong > 0 | bodies where wrongmap learns (mean dacc_wrong ≥ 0.10) | ≥ 2/3 of those bodies |
| **S2 mirror** | native | dSSC_true > 0 AND dSSC_wrong < 0 | bodies where native learns | ≥ 2/3 |
| **S3 learner generality** | hebb | dSSC_true > frozen's AND dSSC_wrong < frozen's (same seed) | all bodies | ≥ 2/3 (direction only; no accuracy requirement) |

**Token:**

| Token | Condition |
|---|---|
| SSC_SPECIFIC_GENERAL | S1, S2 and S3 pass |
| SSC_SPECIFIC | S1 and S2 pass, S3 fails |
| SSC_NOT_SPECIFIC | S1 or S2 fails |

**Descriptive:** Spearman of dSSC_true against dacc_true over all runs, and within each learner type.

## Predictions (informed by dev; see disclosures)

- S1 and S2 pass. Dev: wrongmap −2.8/+11.4 (flat) and −7.2/+16.9 (modular); native the mirror image.
- **S3 uncertain.** Dev: Hebbian moved SSC in the right direction in both bodies (+0.3/−0.1 flat, +51.6/−25.3 modular),
  but learned weakly (accuracy +0.05 to +0.14).
- **Expected token:** SSC_SPECIFIC_GENERAL (P ≈ 0.5) or SSC_SPECIFIC (P ≈ 0.4).
- **Descriptive:** SSC magnitude dissociates from accuracy across learner types. Hebbian gives a large SSC at low
  accuracy, so the all-runs correlation is weaker than within EP.

## Dev disclosures

- Dev runs: flat-herm and modular-herm, seed 1, all four arms (8 of the 120 registered jobs).
- eta_h = 0.01 was the only Hebbian rate tried. It was not tuned.
- The permutation rule' and the 16× clamp were fixed by design.

## Claim ceiling

Instrument evidence only: whether SSC tracks which mapping is stored (specificity), and whether it does so for a non-EP
learner. It does not establish:
- that SSC measures capability (the dissociation is expected);
- that capital causes or is intelligence;
- a test of LMHYP-0031;
- any canon change.
