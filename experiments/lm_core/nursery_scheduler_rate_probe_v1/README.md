# Nursery scheduler/rate probe V1

An exact-rational, seedless **developer instrument**, not a learning experiment.
It checks event selection, total-rate clock scaling, projected channel
multiplicity, absorption, and event-boundary replay. It deliberately has no
learner, RNG, stochastic event source, physical rate provider, or main mutation.

The implementation consumes public fixture rates and supplied hazard/mark
pairs. Multiplying all rates by five must preserve event choices and divide
elapsed time by five. Adding outside channels can alter the probability of
choosing a core event without altering that core event's raw intensity. Treating
normalized probabilities as raw rates fails that distinction.

## Development custody

- Contract-only freeze: `5839ca61` ([PROTOCOL.md](PROTOCOL.md)).
- Initial implementation/test commit: `9e626e5c`.
- Initial source tree: `c975558464effcc7136d0871a00ebbb9cc2563dc`.
- One initial developer suite: 10 tests PASS, 0.056 seconds, exact repository
  research Python 3.12.11. No scientific RNG or cohort was used.
- Independent review is a separate report; it does not convert this into a
  registered qualification or an accepted scientific result.

The developer check command is:

```sh
bash experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_scheduler_rate_probe_v1/test_scheduler.py
```

Do not use this command as an experiment-launch bypass. No manifest has been
registered and no governed experiment has run. Future qualification requires
source adoption, a scoped manifest, and ordinary `researchctl` registration.

## Restart boundary — what passed and what did not

The fixture replay serializes elapsed time, a consumed-row offset, and the
exact tape digest. A fresh interpreter can resume at the same event boundary;
the loader recomputes the prefix and rejects inconsistent checkpoints. The
tape is bounded to 64 rows and each row to 32 channels. The checkpoint hash is
a consistency binding, not an authentication or hostile-worker boundary.

This is **not** the Nursery Growth Gate's ungraceful process kill, complete
organism checkpoint, OS isolation, atomic/fsynced persistence, semantic RNG,
or retained learning. Its supplied full tape and stateful offset belong only
to this public fixture harness, not to organism-visible memory or the future
Growth Gate nuisance source.

## Next integration seam

See [LEARNER_CONNECTION.md](LEARNER_CONNECTION.md). The already reviewed finite
bridge stays unchanged on its existing integration branch. This probe does
not import it, weaken its source pins, or reuse its earlier assay receipts.
The next connected instrument must compute real rates from the actual decoded
field and phase before any scientific learning claim is available.
