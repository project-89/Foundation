# Nursery PLM Write–Readout Bridge V1 diagnostic — Decision

Disposition: **COMPLETE**, at the exact credit-false engineering ceiling only.

Work: `lmw2-77dfedf70dcc9e00448fd4ada90abd6e`  
WorkSpec: `17a8706f82a386741efb4553398e89d9afcb986b52657d69569ef71813be6cc5`  
Candidate: `3c1d0f009b3253ee7db5192d8be17e743720d4714cf809a23145c80d67f944db`  
Software Review: `9da45078786781067b0fe32aa3015cf24c4f1aa12d2884ae57d7e290a3e9c7d5` (`PASS`, zero punches)

## Adjudication

The frozen terminal result is `WRITE_ESTIMATOR_SETTLING_BOTTLENECK`, with no secondary token. The
assay's arithmetic decoder sentinel passed 128/128 trials in each code geometry and its global
minimum winning margin was `0.5997410221`, so invalid decoding is not the first failure. The next
ordered gate fails decisively: on the two primary deep-sparse, balanced-harmonic seeds, the cosine
agreement between the 856-step and 1712-step contrast estimates was `0.1446510845` and
`0.4075957629`. Both are below the frozen `0.80` threshold. The write estimate therefore has not
settled sufficiently to support a downstream acquisition claim.

The paired direction evidence is useful but remains diagnostic. The EP-descent-positive update moved
intended-state energy by `-2.3940769812`, while the legacy-negative update moved it by
`+1.4578831896`, a separation of `3.8519601708`. This is strong motivation to repair the settling
estimator and repeat a newly registered test; it is not evidence that a converged EP write was
installed. Likewise, the corrected arm's source-cued terminal output-centroid fidelity
(`0.9166666667`) and template fidelity (`0.9270833333`) show that the output/readout boundary can carry
substantial address information in this finite vehicle, but they cannot outrank the earlier failed
gate. The planted written-over-unwritten error advantage was only `0.0578503081`, below the frozen
10% basin criterion in any case.

The bottleneck is thus upstream of the lawful target-template decoder: the contrast estimator is
being sampled before its free/nudged statistics agree across settling depth. The next experiment may
change estimator convergence/settling and then re-test the sign under a fresh registration. This
Decision does not authorize that execution.

## Credit boundary

The sole granted scope is the WorkSpec's Rung-0, credit-false finite mechanism localization. The
downstream sign, basin, cue, centroid, and template measurements are retained as bounded engineering
diagnostics only. They grant no scientific result and no generic NPD, storage-capacity,
topology-invariant memory, self-growth, Nursery, Living Mind, biological-memory, architecture-rung,
or capability credit.

The exact Candidate bytes and compact result are integrated through the independently published
software Review tip `fe05a606056af509b6d781aeb1ed235c9fdffdec` / tree
`348cbee0f33be5e787f4938ec5273ba67cdc7bff`. This decision-maker did not rerun tests, frozen seeds,
dynamics, CI, or a global validator.
