# Living Mind — canonical doorway

This file is the sole human entry point for Living Mind work in Foundation. It
contains no hand-maintained status, counts, verdicts, or capability claims.
Those belong to the machine records below. If another document disagrees with
them, the machine record wins and the prose is stale.

## Command center

Research is intentionally paused while the provider-neutral command-center MVP
is stabilized. Durable questions, dependencies, scopes, stop conditions, and
registered commands live in
[`program/living_mind/work_registry.json`](program/living_mind/work_registry.json).
Live ownership remains in the existing Foundation coordination bus and never
becomes scientific evidence.

Workers begin here, not by sweeping the filesystem from memory:

```bash
./foundationctl lm-work-list --json
./foundationctl lm-work-show --work LMWORK-0001 --json
./foundationctl lm-context --work LMWORK-0001 --expect-head "$(git rev-parse HEAD)" --json
```

The content-addressed context includes the whole architecture census, focused
evidence plus bidirectional correction/retraction closure, exact claims,
unlinked formal context with its real zero-credit mapping, mechanism defects,
packet boundaries, and registered commands. Parallax may schedule workers;
Foundation remains the sole authority. Embeddings may later help recall but can
never decide truth, status, credit, or permission.

The local stdio MCP facade is documented at
[`experiments/lm_core/command_center/README.md`](experiments/lm_core/command_center/README.md).
Its first version brokers bounded reads, literal search, text patches, and
a journaled, creditless work submission. Worker command execution is disabled:
running mutable worktree Python was rejected as an authority escape. A worker
can submit work but cannot mark it complete. Validation and scientific runners,
review, adjudication, and promotion remain disabled until separate trusted
surfaces pass adversarial review.

## Stabilization freeze

Living Mind research is paused while the multi-agent operating spine is sealed.
No new experiment or formalization should start from prose memory, a provider
session, or a side repository. The current stabilization order is:

1. seal the seven-tool worker MCP broker and its trusted Claude launcher;
2. add distinct review/adjudication and OS-confined execution surfaces;
3. generate one queue and capability board from registered work and evidence;
4. add embeddings only as recall candidates whose source objects are resolved
   through Foundation; and
5. resume parallel exploration from registered questions, with convergence
   lanes promoting only reviewed artifacts into evidence, certificates, or Lean.

Codex remains the trusted coordinator until an external boundary can remove its
ambient native tools. Claude workers may enter only through the fixed MCP-only
launcher. Provider session memory is never authority.

## Read in this order

1. **Vision and mechanism topology:**
   [`program/architecture/living_mind.json`](program/architecture/living_mind.json)
   defines the north star, organs, interfaces, clocks, dependencies, ablations,
   and experiment rungs. It is the only architecture namespace.
2. **Formal mathematics:** [`generated/registry.yaml`](generated/registry.yaml)
   is generated from compiled Lean declarations. It decides what is proved,
   assumed, empirical, numeric, or frontier; prose never upgrades it.
3. **Evidence ledger:**
   [`program/living_mind/evidence.json`](program/living_mind/evidence.json)
   binds evidence to the architecture. An artifact that is merely found in Git
   or mentioned in a document has no credit until it has an accepted edge here.
4. **Historical custody and reconciliation:**
   [`program/imports/living_mind/`](program/imports/living_mind/) preserves exact
   off-main and external Git objects inside Foundation without granting them
   authority. The current corrected reconciliation, its reproducible builder,
   and its scope report live under
   [`experiments/lm_core/reconciliation/`](experiments/lm_core/reconciliation/).
   Imported bytes are evidence to adjudicate, never promotion by relocation.
5. **Formal declaration crosswalk:**
   [`experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`](experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json)
   accounts for every registered Lean declaration and records only mechanically
   supported claim, organ, and frontier links. An unlinked theorem remains a
   theorem; it does not silently become a Living Mind capability claim.
6. **Claims and lifecycle:** [`program/claims/`](program/claims/) defines exact
   claims; [`program/packets/`](program/packets/) and
   [`program/events/`](program/events/) record authorization, custody, review,
   and transitions. These layers do not borrow authority from one another.
7. **Executable development bench:**
   [`experiments/lm_core/README.md`](experiments/lm_core/README.md) describes the
   modular rig. Its local mechanism registry and evidence ledger are
   development instruments, not the program-wide authority.
8. **Generated current views:**
   [`generated/living_mind_status.md`](generated/living_mind_status.md) and
   [`generated/living_mind_inventory.json`](generated/living_mind_inventory.json)
   are disposable renderings of the sources above. Regenerate them; never hand
   repair them.
9. **Historical discovery audit:**
   [`experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md`](experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md)
   and its [`manifest.json`](experiments/lm_core/audit/manifest.json) inventory
   off-main and dangling work. Discovery is creditless: the audit is a map of
   the heap, not a promotion ceremony.

## Authority precedence

When two records appear to conflict, use this precedence and stop rather than
silently reconciling them:

1. Git object identity and the compiled Lean environment.
2. Validated architecture, evidence, claim, packet, and immutable event records.
3. Generated views produced from those records.
4. Exact preregistrations, raw artifacts, and independent reviews at their
   declared scope.
5. Development registries and dated audit snapshots.
6. Narrative documents, chat handoffs, and remembered results.

Higher precedence does not make a broader claim. A theorem is not a runtime
demonstration; a demonstration is not independent validation; validation is not
integration; integration is not a closed rung. These states remain separate.

## Rules that prevent drift

- Every Living Mind artifact names an existing architecture organ/rung or is
  explicitly unassigned.
- Every evidence edge is typed (`supports`, `contradicts`, `refutes`, `limits`,
  `instrument_only`, `corrects`, `supersedes`, or `retracts`) and content-bound
  to exact bytes.
- Preregistration chronology is derived from the preserved Git graph, not prose.
  `same_commit`, `absent`, and `partially_witnessed` evidence may remain useful
  development history but cannot masquerade as a witnessed demonstration.
- External or off-main objects enter through a non-promoting custody capsule and
  receipt. Moving bytes into Foundation never grants scientific or lifecycle
  credit.
- Negative results, retractions, instrument defects, and narrowing reviews are
  first-class evidence and may not be deleted by a later positive result.
- Status boards are generated. Human documents link to them and do not mirror
  their numbers.
- Searches that miss an artifact report their exact ref/object scope; absence
  from one checkout is never absence from Foundation.
- New experiments begin only after checking the central ledger and all-ref
  audit for prior work on the same mechanism.

## Working commands

```bash
./foundationctl check --strict
./foundationctl status
./foundationctl next --lane living_mind
./foundationctl render --check
```

The doorway stays still. The records behind it move.
