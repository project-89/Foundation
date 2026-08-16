# Minimum viable research runtime

`researchctl` is a deliberately small operational layer over `foundationctl`.
Foundation remains the system of record; this layer decides how much autonomy a
coordinator may exercise without changing the activation-bound authority kernel.

The defaults are intentionally boring:

- `researchctl hypotheses` validates and lists the domain/subdomain hypothesis
  spine. Hypothesis state is reviewed synthesis, never a side effect of command
  exit status. New registrations use manifest schema v2 and name exactly one
  primary hypothesis plus any secondary test, control, replication, instrument,
  discriminator, formalization, or verification links. Historical v1 manifests
  remain readable but cannot be newly registered.
- `researchctl register MANIFEST` compiles the concise, closed
  [`research_manifest.schema.json`](research_manifest.schema.json) input into a
  full v2 WorkSpec. It derives identity, custody roles, safe environment, and a
  dedicated receipt root; `--dry-run` changes nothing.
  Registration may be invoked from an agent worktree: manifest bytes come from
  that caller, while authority, publication, and fast-forward use the one clean
  symbolic-main worktree. Referenced experiment source must already exist on
  that clean main snapshot.
- `researchctl plan` selects nothing. Use `--work ID` for one explicit item or
  `--auto` to opt into at most three ready items.
- After compatibility release, the planner reapplies global, resource-class,
  and concurrency-group limits. Unknown custom groups default to one lane, so
  compatibility cannot smuggle duplicate or heavy work around capacity.
- Frozen legacy rows are historical provenance, not permanent occupancy. The
  planner releases a row with no live, unexpired legacy claim; a live claim
  restores its exact conflict. Malformed claim state fails closed.
- `researchctl review-budget --work ID --kind software --check` permits one
  initial review and one correction. It exits `42` when that budget is spent.
- `researchctl withdraw` records an append-only operational stop before a
  Candidate exists. `resume` appends a new state; it never deletes the scar.
- Operational withdrawal does not pretend to be a scientific Decision. It
  suppresses dispatch while preserving Foundation's authority boundary.

Typical use:

```console
./researchctl hypotheses --domain living_mind --state open --json
./researchctl hypotheses --id LMHYP-0004 --json
./researchctl register experiments/my_probe/experiment.json --dry-run --json
./researchctl register experiments/my_probe/experiment.json --json
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef \
  --acknowledge-grandfather
./researchctl plan --auto --max-auto 2
./researchctl review-budget --work lmw2-0123456789abcdef0123456789abcdef \
  --kind software --check
./researchctl withdraw --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "pre-candidate contract is impossible"
./researchctl resume --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "replacement contract is registered"
```

This remains an operational layer rather than a second authority kernel. The
one-shot broker establishes normal Foundation custody, runs one exact command,
and writes an operational receipt. For a single-command WorkSpec with exactly
one dedicated receipt write root, it also seals the source and receipt in a
Foundation Candidate and publishes that Candidate before producer custody
closes. A failed command gets an honest red Candidate so an independent software
reviewer can issue FATAL. Use `--no-seal-candidate` only for an explicitly
operational probe. If the actual sanitized environment does not reproduce the
registered environment digest, execution remains operational evidence and the
Candidate is explicitly deferred.

```console
./researchctl run --work WORK_ID --command COMMAND_ID --timeout 900
./researchctl status --work WORK_ID --json
./researchctl stop --work WORK_ID --actor coordinator --reason "operator stop"
```

Each run gets an isolated branch/worktree, a normal Foundation builder session,
and a v2 running-activity record. It never retries unless `--allow-new-attempt` is
explicit. A later `main` commit does not reset that one-shot rule, and automatic
planning suppresses work with an existing command receipt. Output defaults to
16 MiB per stream, free disk defaults to 5 GiB, and
timeouts are mandatory. Run worktrees are preserved because they may contain
experimental data. Full CI remains reserved for release, authority, recovery, or
explicit forensic gates; focused experiment checks remain the default.

Formalization runs use a separate resource class. Before opening producer
custody, the broker verifies canonical `.lake` with `ci/lean_cache.py`, creates a
copy-on-write clone in the isolated worktree, and verifies that clone again.
Formal manifests separately bind the login-home Elan toolchain while keeping the
child's ordinary `HOME` sanitized; non-formal environment identities do not
change.
There is no physical 13 GiB copy fallback and no network fallback. A missing,
stale, or non-cloneable cache stops at preflight without spending command custody.
The formal source itself must already be present in the registered clean-main
snapshot; agent authoring remains an ordinary, separately scoped engineering
step before registration.

Successful registration worktrees are different: they contain only bytes that
have already been committed and fast-forwarded to `main`, so the registrar
removes its own temporary worktree and branch. A failed registration worktree is
preserved and reported for diagnosis. Registration never deletes experiment run
worktrees or their data.

The deliberate MVP boundary is narrow. The concise manifest therefore exposes
one top-level command. That driver may perform a complete multi-step experiment;
the boundary gives the run one timeout, receipt, and Candidate. Legacy
multi-command WorkSpecs are executed one command at a time but
their Candidate seal is deferred until a group executor can place every focused
receipt in one Git tree. Review and Decision remain separate custody: the
producer cannot review or approve its own Candidate. `researchctl status --json`
reports whether the Candidate was published, deferred, or failed.

Scientific registration is accepted so protocols can be queued, but autonomous
scientific completion is not yet end-to-end: immutable scientific RunReceipt,
independent Review publication, and Decision/adjudication are still manual
Foundation steps. Toy, engineering, and focused formal experiments are not
blocked by that missing promotion automation.
