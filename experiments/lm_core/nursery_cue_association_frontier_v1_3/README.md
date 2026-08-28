# Nursery Cue-Association Frontier V1.3

V1.3 is the smallest honest successor to V1.2. The carrier, dynamics, trainer,
arms, learned transport gates, aggregation, and eleven-token terminal order are
the exact predecessor objects. Fresh textual seeds are committed under a new
protocol identity. The sole semantic delta is the target-specific oracle gate:

- cue entry requires fidelity at least `0.75` and median requested-output error
  at most `0.25`;
- release requires fidelity at least `0.75`, median requested-output error at
  most `0.25`, and cue-to-release fidelity drop at most `0.05`;
- retained entry is the conjunction of cue entry and release;
- the oracle-versus-learned-no-cue ratio is retained as a diagnostic and has no
  path into a gate or terminal.

The V1.2 result SHA-256
`772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241`
remains a valid negative result. Its 160/160 physical oracle cue and release
trials, 56/56 absolute oracle target passes, and 2/56 old relative-gate passes
falsify the old control rule. Because V1.3 was designed after seeing that
cohort, those observations are provenance only and can never count as V1.3
support.

The runner delegates the unchanged simulation to V1.2 and then replaces only
oracle target summaries, their two derived control booleans, and the terminal.
The validator independently recomputes the absolute oracle arithmetic while
continuing to use the exact V1.2 learned gates for every non-oracle arm.

Source qualification is intentionally dry:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_frontier_v1_3/source_contract_check.py
```

It runs static and pure-arithmetic hostiles only. This source donor is not
registered, creates no governance objects, converts no scientific seed, calls
no scientific RNG, runs no synthetic or governed assay, and creates no lease or
result directory. A future execution requires separate authority and review.
