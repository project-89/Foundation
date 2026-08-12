# Formal declaration map — 2026-08-07

Status: **creditless index only**. This document and its generated map create no
claim, packet, organ status, experiment-rung status, frontier closure, capability,
or gate credit.

## Census

- Registered Lean declarations: **291**
  (290 proven, 1 assumed).
- Formal-frontier rows: **303**, including
  **12** exact claim/submission outputs not yet registered.
- Work status: `{"legacy_unlinked": 290, "mapped_complete": 13}`.
- Claim-link status: `{"claim_orphaned": 256, "exact_claim_linked": 47}`.
- Current packet-scope status: `{"unknown_no_candidate_source_binding": 290, "within_current_scope": 13}`.
- True credit bits: **0** (required to remain zero).
- Linked by at least one of all 30 current claim files: **47**
  unique declarations across 55 claim/declaration edges.
- Therefore unlinked by every claim: **243 proven + 1 assumed = 244**.
- Linked specifically by Living Mind claims: **45**
  unique declarations across 52 edges; **258**
  registered declarations have no Living Mind claim link.
- Exact claim joins mechanically map **45** declarations to at
  least one organ and **8** to at least one named coverage
  frontier.
- Experiment-rung mappings: **0**. The current inventory, claims, and architecture
  contain 54 rungs but no declaration-specific theorem-to-rung relation. Assigning a
  theorem to a rung by name or intuition would repeat the scope-promotion defect this
  index is meant to expose.

The earlier 207-proven-orphan baseline no longer matches these bound inputs: the current map has 243 proven and 1 assumed claim-orphans. That drift must be reviewed rather than silently normalized. For Living Mind claims alone, the current map leaves
258 declarations unlinked; 2 of those are linked only outside the Living Mind claim
family, through `PHY-WEIGHTED-VORTICITY-GRADIENT`.

## Mechanical boundary

The generator performs only exact joins already represented in machine sources:

1. declaration → claim through `formalization.lean_decls`;
2. claim → organ through exact equality with `organs[].claim_id`;
3. claim → frontier through exact equality with `coverage_frontier[].claim_id`.

Every row is present, including every unassigned row. Every credit flag is false.
The generator calls the same pure projector as `foundationctl`, then retains the
complete architecture/claim joins and offers `--check` byte equality for JSON, TSV,
and this report. It never reads the generated Living Mind inventory or this map as an
authority, so there is no generated-output cycle or competing ledger.

Run:

```sh
python3 experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py --check
```

The next lawful enrichment is to add reviewed, declaration-specific mapping edges to
an authority source. This index must not infer those edges from theorem names.
