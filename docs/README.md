# Foundation research and documentation

| Read about | Start here |
| --- | --- |
| Research directions | [Roadmap](roadmap/ROADMAP_BEGINNING_TO_MIND.md) · [Open problems](../OPEN_PROBLEMS.md) |
| Formal foundations | [Architecture](architecture/ARCHITECTURE.md) · [Compiled registry](../generated/registry.yaml) |
| Experiments | [Search by question or study](../experiments/README.md#search-the-registry) · [Living Mind](research/LIVING_MIND.md) |
| How we work | [Operating protocol](governance/AGENT.md) · [Stewardship](governance/STEWARDSHIP.md) · [Agent guide](../AGENTS.md) |
| Historical snapshots | [June scaffold ledger](archive/SCAFFOLD_STATUS.md) · [July synthesis](archive/STATE.md) |
| Topics and corrections | [Document index](INDEX.md) · [Current program status](../generated/program_status.md) |

Historical citations use the filenames at the revision where they were recorded.
The pages above give current locations.

For current experiment design and execution, start at
[`../experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](../experiments/lm_core/RESEARCH_AGENT_GUIDE.md).
Individual experiment specs in this directory are inputs or history; they do not
override a registered WorkSpec or current runtime receipt.

The axiomatic spine and (incoming) migrated papers for the coherence-first
derivation chain. As papers are cleaned, corrected, and reconciled against the
Lean ledger, their canonical copies move here.

## Canonical documents

- **`HERMES_PSYCHE_FOUNDATION_RESEARCH_COLLECTIVE_DESIGN_2026-08-10.md`** —
  non-authoritative implementation design for the person-scoped Psyche layer,
  Hermes coordination layer, and Foundation court. Its rollout/status prose is
  advisory; Git objects and Foundation machine records remain authoritative.

- **`COHERENCE_FIRST_FOUNDATION.md`** — the axiomatic spine: the two primitives,
  the generator (self-interference), the substrate axioms, the one proven law
  (coherence ascent), the escalation grid, the constant-to-rung map, the
  epistemic ledger, and the open keystones. **This is now the canonical copy.**
  (A working copy still exists at
  `papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md` in the parent
  research tree; treat the foundation-repo copy as authoritative and let the
  parent copy be retired/superseded as the migration proceeds.)

## Verified findings folded into the spine (with receipts)

As of 2026-05-30, the spine records these *checked-not-remembered* results:

- **α skeleton** independently reproduced to claimed digits; `R₀(2/π)=0.30320246`
  (the `0.2975` in GENERAL_THEORY / LM-23 §82 is a confirmed erratum).
- **z=4 is soft-selected, not forced** — the maximally-symmetric Dirac-protected
  R³-spanning coordination; no fully-internal derivation survives (Route C
  refuted; the single-angle clause is the open keystone).
- **K_BKT = 2/π is an IMPORTED Kosterlitz marginality constant, not a CLR
  dynamical output** — the "CLR self-tunes to 2/π" claim is **REFUTED** under any
  single-λ functional (BKT essential-singularity flatness + wrong-sign cliff +
  flat-profile seeded-vortex simulation). The "1.59/1.64 bracketing 16/π²"
  evidence has no saved artifact (one cherry-picked untargeted run). Certs:
  `papers/publication/clr_bkt_soc/{diag2.py, vortex_necessity_control.py,
  clr_vortex_kbulk_cert.py}`, `out/keystone2_*.py`.
- Consequence: α is **"137.036 from one imported critical value (2/π) + the
  forced lattice skeleton,"** not "from zero free parameters."

These are the kind of corrections the whole repo exists to enforce: the rigor
layer caught them before they propagated as theorems. They will become typed
Lean ledger nodes (proven / imported / refuted / frontier) as the migration
proceeds.
