# RR03-B1 controller and persistent mission candidate

See [CONTRACT.md](CONTRACT.md), committed before implementation. Architecture
unassigned. No model, pilot or scientific run is provided by this package.

- `controller.py`: continuing observation permission, signed public cues and
  exactly charged knownness. Checkpoint size is
  `18 + 3 * dimension + ceil(atom_universe / 8)` bytes. Python objects, caller
  tapes and transient costs are additional, not bounded by that formula.
- `missions.py`: evaluator-only persistent single-agent mission execution and
  complete transition replay. The initial world, intervening events and mission
  census must be bound separately to a frozen experiment. Not a worker API.
- `BankController.lean`: 16 theorem candidates using the imported guarded
  primitive. Source-only until a separate registered formal qualification.
- `formal_check.py`: separately registered bounded formal launcher, reusing
  the unchanged accepted cache restoration and process supervisor. See
  [FORMAL_QUALIFICATION.md](FORMAL_QUALIFICATION.md) for the exact boundary.
- `test_controller.py`, `test_missions.py`: 34 planted machinery tests; the
  source qualification also runs all 42 inherited A fixtures, 76 total.

Readouts still use the exact 8192 six-step sampled endpoints. The own-observation
policy can be wrong if those samples mislead it. A seen bit indicates prior
observation, not confidence, successful storage or an independently verified
fact. Equal cues remain indistinguishable for value readout even with distinct
knownness bits. The finite bitset may dominate small bank costs; controls may
use that same budget more effectively. No comparative advantage is claimed.

The controller is Boolean-atom only. Historical/value/unknown semantics,
interpretation, common controls, genuine process restart, sampled-margin
derivation and full implementation-to-Lean translation remain later B work.
