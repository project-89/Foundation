# Multi-band PAS energy bridge — fresh built-rig formal review

Verdict: **PASS**

Credit remains false.

This is a narrow formal-software verdict for `LMFORMAL-0009`. It grants no empirical, scientific,
adapter, integration, Living Mind, rung, claim, or capability credit.

## Bound candidate and custody

- Packet: `LM-CORE-RIG`
- Question: `FORMAL:PAS:MULTIBAND_PER_BAND_ENERGY_BRIDGE:V1`
- Reviewer role: `built_rig_referee` (`fresh-lm-core-software-referee`)
- Reviewer session: `20260812T104850Z-fresh-lm-core-software-referee-9e432b3d`
- Reviewed submitted HEAD: `056edab2a3f238cdcec8c4603645634197c30060`
- Reviewed submitted tree: `cf74423e5de132cd830ec7019a3a441754075ba7`
- Base: `c3f71361e0aafbd12e9c199f50b0f0b244e964cb`
- Source commit: `37432bc8da9b7fe0b72cd01882e3f93578bf1c7c`
- Source tree: `b1ae74f9ab41ca8b0740786f3d017d5176a302ef`
- Source path: `Foundation/Rung0_Substrate/PhaseAlignmentInstantiation.lean`
- Source blob: `adb58cb8714bfa8ab93739e1d88df92809fa6619`
- Source SHA-256 / bytes: `727728f0d6ca2ce73d8e5d07fb118d2edc732f8412b1b5fba812274001131a22` / `14901`
- Submission event: `20260812T104014Z-LM-CORE-RIG-decision-2951d2cf93b8`
- Submission event path: `program/events/20260812T104014Z-LM-CORE-RIG-decision-2951d2cf93b8.json`
- Submission event content SHA-256: `2951d2cf93b847e053875fc548212fe2b710a83f49df13e9f2c8c6c45da3e410`
- Submission introduction commit: `2bdc7bbcbb822c2bd8659da8a7f80961f07d84a6`
- Author handoff: `program/events/20260812T104024Z-LM-CORE-RIG-handoff-53177ae7fd11.json`

The worktree began clean at the exact requested HEAD. Git object inspection independently confirmed
the linear ancestry

`c3f7136... -> 37432bc... -> 2bdc7bb... -> 056edab...`.

The source commit changes only the Lean source. Its tree and path resolve to the blob above, and
`git hash-object` of the checked-out file returns that same blob. The source SHA-256 is identical at
the source commit and submitted HEAD; the two descendant commits do not change it. The submission
event was introduced exactly by `2bdc7bb...`, names `37432bc...` as its authority commit, records
`LMFORMAL-0009` as creditless and submitted, and its stable-JSON content digest recomputes exactly to
`2951d2cf...`. The handoff event was introduced exactly by `056edab...`, binds its payload to
`2bdc7bb...`, and its digest likewise recomputes to `53177ae7...`. These values agree with
`/tmp/LMFORMAL-0009-LIFECYCLE.state.json`.

## Source-faithful normalization

The preserved source object
`program/imports/living_mind/LMHI-PAS-INSTRUMENT-V1/objects/IMPQ-001.raw` is 19,577 bytes with
SHA-256 `d8866e4620ebb6bf6f553c6988695e0cb1bd735aa20647e16ccd5ce3bf51ce88`;
its Git blob hash independently recomputes to
`5a5297e4f3c4ae2fbb17df6a27a6ce17e8a03e3b`. Its multi-band branch computes, for every band `b`,

`s_b = abs(sum_i w_bi * exp(i * theta_bi)) / (sum_i w_bi + 1e-12)`

after applying the common optional active mask to both the numerator and denominator, then returns
the unweighted row mean `(sum_b s_b) / B`.

The Lean definitions preserve that order of operations. `pasPerBandScore` selects one row and calls
`pasSingleBand`; the latter retains that row's amplitude-derived weights, active mask, phasor sum,
and denominator regularizer. `pasMultiBand` then sums those already-normalized scores over
`Fin bands` and divides by `bands`. It does not pool amplitudes, weights, denominators, phasors, or
energies across bands. `pasInstrumentEpsilon = 1 / 10^12` is an exact real counterpart of the
source literal, not a float64 bit-equivalence assertion.

For each band, the existing source-bound single-band theorem gives

`s_b^2 = -H_b / (S_b + eps)^2`,

where `H_b` is the ordered-pair Kuramoto energy for the explicitly theorem-chosen rank-one coupling
`K_b(i,j) = w_bi * w_bj`, including diagonal terms, and `S_b = sum_i w_bi`. The source does not
construct that coupling; the candidate continues to say so.

## Five-theorem audit

1. `pasPerBandScore_sq_eq_normalizedEnergy` is a direct specialization of the existing
   single-band bridge and keeps the selected band's own amplitude, phase, mask, and denominator.
2. `pasPerBand_mean_sq_eq_mean_normalizedEnergy` sums that coordinate identity and divides both
   sides by the same nonzero finite band count. It proves a mean-square identity, not a claim about
   the square of the source mean.
3. `pasMultiBand_sq_le_mean_normalizedEnergy` uses the finite Cauchy--Schwarz inequality
   `(sum_b s_b)^2 <= B * sum_b s_b^2`. `NeZero bands` yields `B > 0`, so division is legitimate and
   the resulting direction is exactly `(mean_b s_b)^2 <= mean_b(s_b^2)`. It does not redefine PAS
   as an RMS or assert equality.
4. `pasTwoBand_globalDenominator_collapse_counterexample` evaluates an exact two-band, one-site
   witness at `eps = 1`: the source mean squared is `1/36`, while the explicitly defined pooled
   shortcut is `1/25`.
5. `deployedPasTwoBand_globalDenominator_collapse_counterexample` proves the same specific pooled
   equality false at the exact deployed real epsilon `1 / 10^12`.

The counterexamples refute only

`-(sum_b H_b) / (sum_b (S_b + eps))^2`.

They do not claim that every imaginable global encoding is impossible.

## Independent mechanical checks

- Direct elaboration with
  `lake env lean Foundation/Rung0_Substrate/PhaseAlignmentInstantiation.lean` exited `0` with no
  diagnostics.
- `lake build Foundation.Rung0_Substrate.PhaseAlignmentInstantiation` completed successfully:
  8,497 of 8,497 jobs. The only messages were two pre-existing deprecation warnings in
  `Kuramoto.lean`.
- A committed-byte audit file whose first 14,901 bytes hash exactly to the reviewed source was
  elaborated with `#print axioms` for all five new theorem declarations. Every declaration reports
  exactly `propext`, `Classical.choice`, and `Quot.sound`; no `sorryAx`, `sorry`, `admit`, or added
  axiom is present.
- Frozen mutation
  `/tmp/PhaseAlignmentInstantiation.LMFORMAL-0009.mutation-pooled-eps1.lean`, SHA-256
  `a3a1e70e041eeaca3f6f68f0602f55df48fa446d8211965a7833919541fd0e63`, exited `1` at the false
  pooled equality with the residual goal `False`.
- Frozen mutation
  `/tmp/PhaseAlignmentInstantiation.LMFORMAL-0009.mutation-pooled-deployed.lean`, SHA-256
  `ea2443a65bae454e15d0942353bd764bb875c65b43bcf4fc8e66d9df74a78624`, also exited `1` at the
  false pooled equality with the residual goal `False`.
- `./foundationctl check --strict` passed at the reviewed HEAD: 30 claims, 19 packets, 782 events,
  18 organs, and 283 Lean nodes.

## Scope and disposition

PASS applies only to the exact-real algebra in the five declarations above and to the honesty of
their narrow metadata. It proves no float64 bit identity, empirical fit, scientific mechanism,
cross-band dynamics, deployed rank-one coupling, adapter behavior, integration, Living Mind
operation, rung transition, or capability. Import convergence into `Foundation.lean`, generated
registry changes, queue adjudication, and every broader interpretation remain separate work for a
distinct authorized role.

The submitted candidate is sound for creditless completion of `LMFORMAL-0009`.
