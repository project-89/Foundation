# Nursery Growth Gate v1 — preregistration review

Date: 2026-08-11  
Reviewer actor: `fresh-lm-core-contract-referee`  
Reviewed base: `a5c4a26690d6a42819bb3ff4d31badcefd1b92eb`  
Reviewed artifact: `experiments/lm_core/protocols/NURSERY_GROWTH_GATE_V1.md`  
Artifact SHA-256: `47fdc0b4fcea3b721bbf1fa45eb75909d808ee1cdbf38ef35738fc7123d355aa`  
Artifact size: 59,262 bytes / 960 lines  
Verdict: **PASS**

## Scope

This is a design-only preregistration review. PASS makes the frozen protocol eligible for a separately reviewed implementation. It does not authorize execution and grants no mechanism, integration, rung, evidence, or capability credit.

## Load-bearing checks

- The main organism lineage terminates at `S_ABR`. A, restart, AB, revision, and transfer scores are closed, one-query sibling forks; no scoring fork rejoins or advances the organism and no scoring-produced `S_final` exists.
- The eight world cells split mechanically into one changed revision cell, four unchanged revision cells, and three transfer-only cells. The sets are pairwise disjoint and exhaustive for either permitted private revision target.
- Every scoring fork hard-disables all durable writes, including BODY, RETENTION, TEMPORAL, ARCHIVE, policy, maintenance, rehearsal, and adapter-owned state.
- Query order is frozen but hidden from the organism. Each score begins from its named checkpoint, consumes one query, and cannot parent or select another score.
- The shuffled-outcome control is one persistent lineage over exactly the A, B, and revision phases, with fixed phase sizes `16/8/16` and fixed within-phase rotation.
- The revision support set is derived and sealed before private target release, target-independent, nonempty, and a strict subset of durable state. A successful revision also requires a nonempty actual main/twin delta contained in that set.
- The naive checkpoint, real process restart, state projections, nuisance-stream yoking, private world mappings, mismatch-parented revision, matched no-change twin, evaluator complement, carrier reset, lookup denial, and enabled/disabled organism profile are explicit.
- `INVALID_LINEAGE` precedes `RUN_INVALID`; the latter explicitly excludes already-matched lineage faults. The verdict predicates are reachable and nonoverlapping under first-match precedence.

## Hostile review history

The review exercised successive contradiction checks rather than accepting a green narrative. Earlier drafts were rejected for overlapping revision/transfer cohorts, writable scoring forks, incomplete shuffle coverage, vacuous locality, a scoring-created main-line successor, and overlapping invalidity tokens. The final bytes above close each defect without changing the scientific question.

## Remaining hard stops

Before any execution, a future builder must supply the hostile OS boundary, complete schema/profile, non-noop adapters, lawful delayed-credit and carrier paths, independent walkers, exact implementation and command binding, and a distinct built-software review. Failure of any prerequisite is a gate-failing outcome, not permission to improvise.

