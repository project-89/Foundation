# Living Mind core rig

Status: **development scaffold**. This directory grants no claim, capability,
packet promotion, or architecture-rung credit.

This is the one modular bench for the Living Mind program. It starts with the
boring bones that keep future experiments honest:

- deterministic, independently keyed random streams;
- one feature flag and one owned state namespace per architecture organ;
- a strict C0-C5 state-event trace with sequence, state, and read-from parents;
- narrow owner-bound adapter ports and immutable cross-organ read grants;
- a fail-closed organ registry (17 no-op, BODY wired) plus a separate, still empty
  mechanism evidence ledger; and
- a generated status board.

Seventeen of the eighteen organ adapters are still intentionally no-ops; they
prove harness behavior, not mind behavior. **BODY is the exception and is now
wired.** `U1FormulaAdapter` supplies the reviewed mathematical seam -- float64
evaluations of the pinned Foundation Kuramoto energy, gradient, reciprocal
runtime drift, and mandatory factor-two normalization -- and
`u1_substrate_seam` now drives it under the scheduler on C0 with a
deterministic finite-step integrator, so the substrate state evolves.

**Read the tier honestly.** BODY carries
`post_hoc_development_diagnostic_unpreregistered`, NOT a demonstration. The
2026-08-05 review returned FATAL for the demonstration claim and PASS for the
mathematics: the preregistration was not committed before the results, and the
stepping is transcribed rather than causally traced (zero `state_read` events,
zero data parents, and fully resealed forged trajectories still validate). The
numbers are real and independently replayed; the court has not yet witnessed
them being produced. See `dev/SUBSTRATE_SEAM_CORRECTION_2026-08-05.md`. A
replacement experiment must be preregistered ALONE, step causally from exact
inputs, retain raw records, and reject resealed forgeries. Scientific backend,
connection, carrier, teacher, and oracle selectors therefore still fail with
`UNIMPLEMENTED_CONTROL`; they never silently no-op. Existing U(1), SU(2),
connection, carrier, learning, and closed-loop mechanisms enter one at a time
from exact reviewed Foundation objects.
Historical Wayfaring results remain `not_imported` until they cross with an
exact provenance record and fresh scope review.

The adapter port is a scientific capability boundary, not an operating-system
sandbox. Reviewed same-process adapters receive only their own port, but
hostile Python can use reflection, monkeypatching, files, environment, or
network. Untrusted mechanisms require a separately governed process boundary;
truth-severance and carrier-corruption controls remain mandatory even then.
Evaluator/world truth must live outside agent state and is never serialized as
an agent namespace.

## Safe commands

Set `FOUNDATION_PYTHON` to the pinned Foundation certificate interpreter (a
standalone checkout normally uses `.venv/bin/python`):

```bash
FOUNDATION_PYTHON=${FOUNDATION_PYTHON:-.venv/bin/python}
"$FOUNDATION_PYTHON" experiments/lm_core/rig.py --self-test
"$FOUNDATION_PYTHON" -m unittest discover -s experiments/lm_core/tests -v
"$FOUNDATION_PYTHON" experiments/lm_core/render_status.py --check
"$FOUNDATION_PYTHON" experiments/lm_core/rig.py \
  --root-seed 1729 \
  --enable BODY --enable RETENTION \
  --steps 2
```

The scaffold is stdout-only. Receipt-bound, crash-safe artifact publication is
deferred until the experiment-record lifecycle is reviewed; redirecting stdout
does not create evidence.

No command here executes the quarantined semantic surface or N2.
