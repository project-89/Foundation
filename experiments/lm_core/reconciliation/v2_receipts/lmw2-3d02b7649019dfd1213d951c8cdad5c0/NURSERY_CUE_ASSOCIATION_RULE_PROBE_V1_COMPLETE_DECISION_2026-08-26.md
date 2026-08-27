# Nursery cue-association P2 rule probe V1 — Decision

Date: 2026-08-26 (America/Vancouver)  
Disposition: **COMPLETE**, at rung 0 only

## Ruling

The exact engineering evidence supports one bounded grant under
`nursery-cue-association-rule-probe-v1-source-qualification-and-protected-activation`:

1. seedless, deterministic, credit-false P2 rule localization for immutable
   summary SHA-256
   `43fe4ad8d23869080b62b7a6ad342ca776fedae3fce31a80c6fdbed9a9c41ac1`
   and first-true terminal `P2_RULE_TRANSIENT_LABEL_CHOICE_DOMINANT`; and
2. exact-byte qualification plus protected activation of the seven reviewed
   design, implementation, source-contract, and focused-test postimages named
   below.

The 95,391-byte diagnostic summary and the operational receipt remain
evidence. They are not activated source. This one COMPLETE Decision makes the
seven-source activation effective; no later receipt-only or activation-only
Work is required.

## Exact causal chain

- Work: `lmw2-3d02b7649019dfd1213d951c8cdad5c0`
- WorkSpec: `4d080fc4b2f01e5ec4d7eb351d18f4275c1d3809955424facb4ab388849670f6`, generation 0
- Candidate: `a10b89001efdd7240ce0c39f72de1b139636249196634b885b0119204efb1432`
- Candidate commit/tree: `f88a1360c4a6d5ec357b1a3e87163e865d268c25` / `4df1da1b1e8c763d579e256afcac819ecc2b4cb4`
- Software Review: `33b63087163daef1169072d6492c49cc0bccfb90c6cc44f3af100f0f0fff8b28`, `PASS` with no punches
- Closed reviewed integration tip/tree: `719f1efb5f5ddb938c0c760bae1a298230f41211` / `ca7f5c15b58c326234bf1658ced0134e2ca13bbc`

Those WorkSpec, Candidate, and Review digests are the complete direct causal
input set. The predecessor Decision, result digest, operational receipt,
producer wrapper, and custody events are transitive or evidentiary and are not
direct Decision causal inputs.

## Deterministic localization

The sealed result is `diagnostic_complete`, explicitly records
`scientific_credit: false`, uses zero perturbation and zero RNG calls, and does
not instantiate a scientific seed. Its frozen two-by-two comparison gives:

- transient running mean (`TRM`): fail;
- transient normalized least-mean-square (`TNLMS`): fail;
- completed-label running mean (`CRM`): pass; and
- completed-label normalized least-mean-square (`CNLMS`): pass.

TRM and CRM share the same running-mean aggregation and differ only in label
timing. TNLMS and CNLMS share the same normalized prediction-error update and
also differ only in label timing. Therefore completed-label timing is
sufficient to repair both aggregation arms on this exact vehicle, while NLMS
aggregation alone is not sufficient under transient labels. The passing
endpoint replay, completed-label, zero-A transport, ideal algebra, ideal shared
map, and ideal transport controls, together with reproduced transient-baseline
failure, authenticate this narrow first-true terminal.

This is deterministic P2 mechanism localization only. It is not a scientific
result, learned-recall success, frontier result, or generalization claim.

## Protected seven-source scope

The narrowed scope and the credit-effect scope use all seven WorkSpec read
paths and only these seven WorkSpec write paths:

1. `experiments/lm_core/nursery_cue_association_rule_probe_v1/README.md`
2. `experiments/lm_core/nursery_cue_association_rule_probe_v1/__init__.py`
3. `experiments/lm_core/nursery_cue_association_rule_probe_v1/model.py`
4. `experiments/lm_core/nursery_cue_association_rule_probe_v1/runner.py`
5. `experiments/lm_core/nursery_cue_association_rule_probe_v1/source_contract_check.py`
6. `experiments/lm_core/protocols/NURSERY_CUE_ASSOCIATION_RULE_PROBE_V1_DESIGN_2026-08-26.md`
7. `experiments/lm_core/tests/test_cue_association_rule_probe.py`

Their exact SHA-256 values are bound by Candidate inventory and reproduced by
the summary source manifest. The summary path and operational receipt root are
excluded from narrowed write scope because they remain evidence rather than
activated source. The seven source identities are bound to donor
`ea8b2a7c6deafba7bc9d5bcc0a10e3cdc8387993`, tree
`6e04784d7b396b7a830d2de68f8ea96f3c271b79`, and compact inventory
`73fcd00f659652805bbe2bbbde3f85c161241a47eab8af6dba87cb2be7d96cc4`.

## Hard boundary

Grant no scientific result or credit, fresh scientific seed access, learned
recall, frontier credit, P3-P5 generalization, capacity, growth, Nursery,
Living Mind, biology or biological memory, architecture, safety, promotion,
or capability credit. Grant no execution, retry, recovery, RunReceipt, result
publication, preserved-run access, lease, journal, incident, or publication-
fence authority.

This Decision has no correction edge and no supersession edge. Its integration
binding records the exact reviewed tip but grants no separate integration
credit. Adjudication was static: no test, checker, registered command,
dynamics, seed, CI, global validator, or source mutation was performed.

## Independence

The decision maker is distinct from the three direct causal principals:

- `codex-retention-builder-v1-4` / `20260827T021340Z-codex-retention-builder-v1-4-c142b5ef`
- `codex-retention-sensitivity-v12-author` / `20260827T021006Z-codex-retention-sensitivity-v12-author-f0e082d4`
- `fresh-lm-core-software-referee` / `20260827T021720Z-fresh-lm-core-software-referee-2c9923c1`

The Decision context is this report's SHA-256. Canonical settlement is
permitted only by a guarded clean fast-forward after the singular Decision
publication and durable adjudicator custody close.
