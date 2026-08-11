# PAS instrument-to-Kuramoto bridge — independent software review

Verdict: **PASS**

Work item: `LMFORMAL-0001`  
Candidate commit: `eb252218b1c15ea41844ad300f2792a690810a02`  
Submission event: `20260811T191709Z-LM-CORE-RIG-decision-d25f47b56564`  
Candidate path: `Foundation/Rung0_Substrate/PhaseAlignmentInstantiation.lean`  
Candidate SHA-256 / bytes: `30e640f786283d16d4664cbfcdaec9f7cd8c3199f8340553166137b8b8740950` / `7352`  
Supported import receipt: `20260811T192747Z-LM-CORE-RIG-artifact-c65fa2c377f4`

The reviewer did not author the candidate or import request, and performed no scientific run.

## Source custody

`LMHI-PAS-INSTRUMENT-V1` preserves the exact `WAYFARING` source object:

- root commit `8815f291814c23ed45103d26e5bf891e0461b5bc`;
- canonical commit `a6cdaa1f1bcdd1a4594b67ca41963e502e216a7c`;
- path `06_intelligence/coherence_lattice/coherence_lattice/metrics/canon_metrics.py`;
- blob `5a5297e4f3c4ae2fbb17df6a27a6ce17e8a03e3b`;
- SHA-256 `d8866e4620ebb6bf6f553c6988695e0cb1bd735aa20647e16ccd5ce3bf51ce88`, `19577` bytes.

The captured bytes state:

```text
soft_activation(a,tau) = a^2 / (a^2 + tau^2 + 1e-12)
I_phase = abs(sum_i soft_activation(a_i,tau) * exp(i*theta_i))
          / (sum_i soft_activation(a_i,tau) + 1e-12)
```

The optional mask restricts both numerator and denominator. The multi-band branch computes this value row by row and takes an unweighted mean. The import is explicitly non-promoting and grants no empirical or capability credit.

## Formal result

The Lean file represents all consumed conventions directly:

- the source regularizer is the exact real `1/10^12`;
- amplitudes enter through the exact-real soft activation;
- masked-out sites receive zero weight;
- the single-band phasor uses the full weighted complex sum;
- the chosen rank-one coupling is `K_ij = w_i w_j` over ordered pairs including the diagonal;
- the multi-band unweighted mean is defined but is not falsely identified with one global energy.

`pasWeightedPhasor_norm_sq` proves the full ordered-pair cosine expansion. `pasSingleBand_sq_eq_neg_kuramotoEnergy` then proves the normalized negative-energy identity for the explicitly chosen coupling, and `deployedPasSingleBand_sq_eq_neg_kuramotoEnergy` instantiates the source epsilon.

The coupling is theorem-chosen rather than source-constructed, and the file says so. It does not claim float-level equivalence, empirical validity, capital ascent, adapter integration, or Living Mind credit.

## Mechanical checks

- direct Lean compilation passed against the current pinned toolchain and warm dependency cache;
- all new theorems use only `propext`, `Classical.choice`, and `Quot.sound`;
- mutation of amplitude dependence or the normalization/epsilon structure breaks the proof;
- source blob, byte count, SHA-256, canonical reachability, and full Git proof closure validate under `foundationctl check --strict`.

The prior source-custody punch is closed. The candidate is suitable for creditless work completion and a later, distinct registry/convergence step.
