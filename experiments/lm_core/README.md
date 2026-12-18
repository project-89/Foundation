# Living Mind core rig

Status: **development scaffold**. This directory grants no claim, capability,
packet promotion, or architecture-rung credit.

Program-wide Living Mind status lives at [`../../docs/research/LIVING_MIND.md`](../../docs/research/LIVING_MIND.md),
not in this directory. This README describes the bench and its implementation
boundary only.

Agents designing or running a new experiment should start with the concise
[`RESEARCH_AGENT_GUIDE.md`](RESEARCH_AGENT_GUIDE.md), not reverse-engineer the
bench or legacy command-center documentation. Registration and bounded
execution use the provider-neutral `../../researchctl` entry point.

This is the one modular bench for the Living Mind program. It starts with the
boring bones that keep future experiments honest:

- deterministic, independently keyed random streams;
- one feature flag and one owned state namespace per architecture organ;
- a strict C0-C5 state-event trace with sequence, state, and read-from parents;
- narrow owner-bound adapter ports and immutable cross-organ read grants;
- a fail-closed organ registry (17 no-op, BODY wired) plus an immutable local
  execution ledger; and
- an implementation-only compatibility board. The canonical evidence board is
  generated at `generated/living_mind_status.md`.

Seventeen of the eighteen organ adapters are still intentionally no-ops; they
prove harness behavior, not mind behavior. **BODY is the exception and is now
wired.** `U1FormulaAdapter` supplies the reviewed mathematical seam -- float64
evaluations of the pinned Foundation Kuramoto energy, gradient, reciprocal
runtime drift, and mandatory factor-two normalization -- and
`u1_substrate_seam` now drives it under the scheduler on C0 with a
deterministic finite-step integrator, so the substrate state evolves.

**Read the tier honestly.** The original 2026-08-05 transcribed BODY run remains
retracted as an unpreregistered diagnostic. Its replacement was preregistered
in an earlier commit, recorded each predecessor and coupling read, retained raw
records, rejected all six resealed forgery classes, and received a fresh
documentary results review, PASS-WITH-NARROWING. BODY therefore has one
development demonstration. Foundation independent validation remains open; it
is not integrated, closes no rung, and proves no useful task or multi-organ
behavior. See the central evidence record rather than inferring status from
these local files. Scientific connection, carrier, teacher, and oracle
selectors still fail with `UNIMPLEMENTED_CONTROL`; they never silently no-op.
Existing U(1), SU(2), connection, carrier, learning, and closed-loop mechanisms
enter one at a time from exact reviewed Foundation objects.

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
