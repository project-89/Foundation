# Formal declaration map — 2026-08-07

Status: **creditless index only**. This document and its generated map create no
claim, packet, organ status, experiment-rung status, frontier closure, capability,
or gate credit.

## Census

- Registered Lean declarations: **255**
  (254 proven, 1 assumed).
- Linked by at least one of all 30 current claim files: **47**
  unique declarations across 55 claim/declaration edges.
- Therefore unlinked by every claim: **207 proven + 1 assumed = 208**.
- Linked specifically by Living Mind claims: **45**
  unique declarations across 52 edges; **210**
  registered declarations have no Living Mind claim link.
- Exact claim joins mechanically map **45** declarations to at
  least one organ and **8** to at least one named coverage
  frontier.
- Experiment-rung mappings: **0**. The current inventory, claims, and architecture
  contain 54 rungs but no declaration-specific theorem-to-rung relation. Assigning a
  theorem to a rung by name or intuition would repeat the scope-promotion defect this
  index is meant to expose.

The previously reported “207 claim-orphaned declarations” is correct for the
**proven** subset. The complete current denominator is 255,
so the exact unlinked total is 207 proven declarations plus the single assumption
`Foundation.Rung1.K_BKT`. For Living Mind claims alone, the current map leaves
210 declarations unlinked; 2 of those are linked only outside the Living Mind claim
family, through `PHY-WEIGHTED-VORTICITY-GRADIENT`.

## Mechanical boundary

The generator performs only exact joins already represented in machine sources:

1. declaration → claim through `formalization.lean_decls`;
2. claim → organ through exact equality with `organs[].claim_id`;
3. claim → frontier through exact equality with `coverage_frontier[].claim_id`.

Every row is present, including every unassigned row. Every credit flag is false.
The generator binds the exact consumed declaration projection plus the complete
architecture and claim-file bytes, cross-checks the generated Living Mind claim join
against the claim files, and offers `--check` byte equality for both JSON and TSV
outputs plus this report. It deliberately does not bind unrelated sections of the
generated inventory, avoiding a future cycle when the inventory catalogs this map.

Run:

```sh
python3 experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py --check
```

The next lawful enrichment is to add reviewed, declaration-specific mapping edges to
an authority source. This index must not infer those edges from theorem names.
