# Formal Candidate Checker V3 Software Review — 2026-08-11

## Verdict

**PASS**, narrowly scoped to the disabled, creditless checker design submitted
for `LMWORK-0022`.

This verdict grants no theorem status, proof receipt, scientific evidence,
Living Mind rung credit, integration authority, or experiment authority. The
checker image remains uninstalled. Full scientific execution remains frozen
until the separately required OS-enforced worker boundary is implemented and
tested, in addition to the clean-`main` launch rule.

## Objects reviewed

- checker repair commit: `772178d3f9e2f87d8e4a71b560b85454d5090320`;
- exact-head submission authority: `1effb46a45a52734d922b8696e29705b6691ddc9`;
- submission event: `20260811T090259Z-LM-CORE-RIG-decision-eb8c180d6ada`;
- submission-event introduction commit: `805ff34374de6909a5dc029d2606eb4114ed7930`;
- checker: `experiments/lm_core/formalization/formal_candidate_checker.py`;
- tests: `experiments/lm_core/tests/test_formal_candidate.py`;
- scope documentation: `experiments/lm_core/command_center/README.md`.

The event and view commits after `772178d` do not alter the checker, its tests,
or its scope documentation.

## Independent attacks and findings

1. **Stale object precedence.** A same-named stale `.olean` was placed before
   the ordinary Lake base path. The checker still compiled and imported the
   fresh private object because it invokes the resolved Lean executable
   directly with the temporary candidate tree first. `Lean.findOLean` resolved
   to that physical private object, and its bytes were re-hashed after all
   declaration probes.
2. **Candidate-owned display command.** A candidate redefined ordinary
   `#print axioms` to claim that an axiom-dependent theorem had no axioms. The
   checker did not consume that command. Its unpredictable checker-defined
   command called `Lean.collectAxioms` and rejected the theorem.
3. **Quoted and partially parseable names.** The earlier parser accepted a
   quoted axiom by mistaking zero recognized names for a zero-axiom basis. The
   repaired probe emits an unpredictable declaration-specific axiom count.
   Quoted, hyphen-partial, quoted-component, and numeric-component names were
   all rejected when the complete-name parser could not account for the exact
   count.
4. **Imported declaration.** A declaration defined by an unselected imported
   module was rejected even though it was reachable through the selected
   imports.
5. **Diagnostic bounds.** Streaming capture accepted exactly 4096 bytes and
   terminated a child producing 4097 bytes, independently on stdout and
   stderr. It does not first buffer an unbounded child result.
6. **Result bound.** The final canonical result is measured against the sealed
   result-byte bound before any result file is published.

## Validation

- fresh formal-candidate review suite: 13/13 PASS;
- exact descendant focused formal/executor suite: 54/54 PASS;
- Foundation control-plane suite: 95/95 PASS;
- complete `experiments/lm_core/tests` suite: 264/264 PASS;
- pinned MCP control-plane integration: 1/1 PASS;
- `foundationctl check --strict`: PASS at 30 claims, 19 packets, 526 events,
  18 organs, and 263 Lean nodes before submission bookkeeping;
- generated views: CURRENT before submission bookkeeping.

## Residual boundary

Lean candidate compilation can execute elaborator code. This report does not
claim that an owner-writable pathname or same-UID process boundary makes such
execution trustworthy. Installing or running the checker requires the separate
reviewed execution image and OS boundary. Until then, the command center must
continue returning the explicit `checker_image_not_installed` state and every
formal result remains creditless.

No open punch remains inside the narrow checker-design claim.
