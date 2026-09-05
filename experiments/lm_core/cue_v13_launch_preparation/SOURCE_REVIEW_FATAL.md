# Independent V1.3 source-admissibility review — FATAL

Reviewer: `cue_v13_source_review`, separate agent context from the launch owner.
Reviewed main: `a9be0b619ee46ae2572164fbdc09bfc6dee1f81a`.
Reviewed tree: `19f84d0771e3e42c19c0ff1ab5b5a7d843c50b51`.
This is a transcription of an advisory source review, not a canonical
published Work Review, scientific replication, or integration Decision.

## F1 — perfect null ties can pass learned-specificity gates

The inherited `transport_summary` in
`experiments/lm_core/nursery_cue_association_frontier_v1/model.py:483`
computes `1 - cue_error / max(null_error, 1e-15)` separately against learned-
no-cue and untrained comparators. Both median advantages must reach 0.30.
When all three arms tie below the floor, the safeguard manufactures advantage:

| Identical error in every arm | Both advantages | Entry and retained entry |
|---|---:|---|
| 0 | 1 | PASS |
| 1e-16 | 0.9 | PASS |
| 7e-16 | 0.30000000000000004 | PASS |
| 1e-15 | 0 | FAIL |
| 0.1 | 0 | FAIL |

The independently executed minimal pure fixture was:

```python
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import model
tied = [{"requested_output_correct": True, "output_requested_error": 0.0}
        for _ in range(4)]
row = model.transport_summary(tied, tied, tied, tied)
# Both advantages are 1.0; entry_passed and retained_entry_passed are True.
```

V1.3 directly aliases this function. Its validator delegates non-oracle
summaries to the inherited validator, which calls the same function at
`nursery_cue_association_frontier_v1/validate_results.py:261`. Independent
oracle arithmetic therefore does not protect the learned predicate.

This is not evidence that a scientific corpus triggered the defect. The
reviewer's bounded historical read found no V1.2 P2-P5 cue errors below the
floor: minima were approximately 8.42e-15 learned, 2.03e-8 learned-no-cue,
and 0.06949 untrained. This narrows demonstrated harm without repairing the
predicate or establishing safety for the unexecuted cohort. No earlier
scientific disposition is changed by this report.

Disposition: block source admissibility pending an explicit, narrowly
versioned gate-amendment decision. Do not silently change V1.3's frozen learned
gates, reinterpret a future positive token, or consume the cohort to see
whether the defect happens to trigger.

## Surviving checks

- Oracle correction PASS: 1,944 pure cases covered sample counts 1-4,
  correctness counts, error boundaries, and hostile comparator errors;
  production and independently written oracle arithmetic agreed exactly.
- Change isolation PASS: a hand-built four-unit, P1-P5 fixture changed exactly
  111 permitted paths (oracle summaries, derived booleans, terminal). Input
  and opaque learned/training data remained unchanged.
- Failure propagation PASS: one failed release receipt in the final seed's
  P5 target produced `CUE_ASSOCIATION_ORACLE_NO_RELEASE_RETENTION`.
- Independent oracle validator PASS: production oracle adjudication was
  mocked fatal; independent validation still worked and rejected corrupted
  oracle booleans, fidelity, and relative diagnostic.
- Above-floor learned null discrimination: ties and better nulls vetoed
  entry. Wrong-cue correctness 2/4 failed, and 1/4 passed as frozen. F1 remains
  fatal below the floor.
- Source-only preregistration identity PASS: distinct textual seeds and new
  protocol namespace, with predecessor pooling/support expressly forbidden.
- Old negative preserved: V1.2 result SHA-256
  `772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241`,
  terminal `CUE_ASSOCIATION_ORACLE_NO_ENTRY`.

Learned-no-cue retains the target-bearing mixed initial source state and
learned association while removing sustained cue drive. It is a strong null
for incremental pulse benefit in this exact initialization, not an
information-free or arbitrary-cue recall control. Preserve that ceiling.

## Source identities and limits

| Source | SHA-256 |
|---|---|
| V1.3 model | eefef7d1b6f854177be9fb4f7680e08e414b90c14c404c56166a9049cd1562c1 |
| V1.3 runner | 25fb1c6c5b2b56867ba08a4722c118afc15baae09c7fde0a265e429a821e4cc0 |
| V1.3 validator | 95ea53e1ff71e73ee7317f8d7beaa72d6b9d92147790eeb11583b4c952e52ec3 |
| V1.3 preregistration | 235ef403d80aa6afad4552b1302c5f075925fa0176347526f3926ff3b0570dc0 |
| V1.3 design | 7274c5a9c0559de98ee8d5dd1ccc779ac34a31afc0020c62eb7c53508e516fbb |
| V1.2 model | fd779322fd53fa570f9dafe61fc023c73296665f90f766cbd5236861baaa7dbe |
| V1.2 runner | efc00211ee22a12fd2a83af8dbd43ce1c924e8b79824eb7fb92fe4a6c01f6643 |
| V1.2 validator | b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2 |

Read-only source review and bounded pure probes only. No source changes,
scientific seed conversion, RNG, simulation, qualification-suite rerun,
full CI, or Lean. Contract/scientific source admissibility remains FATAL,
despite the successful oracle-specific correction.
