# METHODOLOGY — How the Foundation Program Proceeds

*The working method for sifting a five-year scattered corpus into an honest, machine-checked
derivation chain — designed to survive hundreds of agent-sessions without drifting. If `VISION.md`
is the why and `COHERENCE_FIRST_FOUNDATION.md` is the what, this is the how.*

---

## 1. The core loop (one finding at a time)

The corpus is too large to hold in one context and too scattered to migrate in bulk. So the
program runs as a single repeated loop over individual findings, bottom-up:

```
  1. FIND      a claim anywhere in the corpus (paper / experiment / script / journal / registry)
  2. IDENTIFY  what it ACTUALLY claims (not what the abstract says — read the artifact)
  3. PLACE     it in the dependency tree (which rung; what it depends on; do those have homes yet?)
  4. VERIFY    at the rigor level it admits — Lean / numeric cert / reproduced run / imported label
  5. MIGRATE   it into the Foundation at its HONEST status (often a downgrade from the claim)
  6. SURFACE   its open dependencies as new FRONTIER nodes (they become the next tasks)
```

Two properties make this tractable and drift-proof:

- **Bottom-up, not flat.** You are not facing 200+ findings as a pile. You fill a proof tree from
  the primitive upward; a finding migrates only once its dependencies have landing spots. The
  structure tells you what is next. (You cannot certify `zη=1` before `η` and `K_BKT` are placed;
  you cannot state `g=2` before the Clifford grading is in.)
- **Tasks are derived, not authored.** Every `FRONTIER` node is an open task; every
  `EMPIRICAL-conditional` node is a "promote me"; every recorded erratum is a "propagate me." The
  backlog falls out of the rigor state and *empties itself* when a node is proven. There is no
  separate roadmap to keep in sync — the ledger **is** the roadmap (see §4).

## 2. The four validation modes (pick the one the claim admits)

Do **not** try to Lean everything; most of the corpus is not theorem-shaped. Match the mode to
the claim:

| If the claim is… | Validate by… | Lands as |
|---|---|---|
| pure derivation / algebra / finite combinatorics | a Lean `theorem` (mathlib-only spine) | `proven` |
| a constant (α, G, g, R₀, a mass, a ratio) | a standalone numeric cert, re-derived from inputs, interval-checked | `numeric` |
| a simulation / measurement result | a reproduced run: from scratch, multi-seed, convergence + regime stated | `empirical` |
| a value taken from established physics | label it imported; cite the physics; do not claim to derive it | `imported` |
| disproven on inspection | record the negative result with its evidence | `refuted` |
| genuinely open | state it as a frontier with its falsifier | `frontier` |

The mode is part of the migration. A claim does not enter the Foundation until it has a mode and
a passing check at that mode.

## 3. The discipline (non-negotiable — this is what prevents drift)

The deepest failure mode of the parent program, and of agents working on *this* one, is
**drift-by-optimism**: writing a plausible claim, attributing it to a source or number not
actually checked, and — because it is *roughly right* — having it survive review and propagate.
This has happened with constants, with `PROVED` labels, and repeatedly with **fabricated file
citations inside the rigor documents themselves**, caught only by `ls`/`test -f`. Until CI
enforces it, **you are the gate.**

- **Confirm a file exists before citing it.** `ls` / `test -f` / Read it. Never write a path from
  memory or expectation.
- **Read a source before attributing a claim to it.** "The journal says X" requires having read
  the journal. Synthesizing X from a paper + your expectation and presenting it as the source's
  words is fabrication *even when X is true.*
- **Run the computation before reporting a number.** Reproduce it; do not transcribe from memory.
- **Check, don't remember.** A recalled fact about this program — including one in a
  `<system-reminder>` memory block — is a hypothesis to verify, not a premise to build on.
- **Never round a label up.** "Roughly right" ≠ "proven." `EMPIRICAL` ≠ `DERIVED`. State the
  regime and the conditions. A negative result is a result — record it, don't bury it.
- **Calibrate; don't over-correct.** A second failure mode is the adversarial pass that runs the
  *wrong control* and declares a real result refuted. Before flipping a label (PROVEN↔REFUTED),
  confirm you measured *the same object the claim was about* — same dynamics, same metric, same
  regime. Documented traps: thermal-MC vs Kuramoto/PLM regime (lands at ~2.1 vs ~1.6); `k_eq`
  (≈0.8, dead-bond-diluted) vs `k_bulk` (≈1.6, physical).

## 4. Tracking: one synthesis, two generated ledgers, packet-as-work

`foundation/STATE.md` remains the compact scientific synthesis and is updated in place. It is not
asked to serialize dozens of simultaneous workers. Machine-current operations live in atomic
`program/claims/*.json`, `program/packets/*.json`, and `program/architecture/living_mind.json`;
`./foundationctl render` generates the compact status/graph views. Immutable packet events preserve
handoffs and artifact receipts. There are no free-floating narrative session capsules and no chat-only
decisions: every durable handoff names a packet, actor, commit, validation, next actions, and dirty paths.

The **scientific backlog is the epistemic ledger** in the compiled `generated/registry.yaml` plus the
atomic claim graph. The **execution backlog** is derived from packet dependencies and stages. You do
not maintain a parallel prose roadmap:

- `frontier` node → an open research task
- `empirical` / `imported` node → a "promote me if a stronger mode is reachable" task
- recorded erratum not yet propagated → a "propagate me into the source paper/registry" task
- dependency-unblocked packet → the next legal unit of work (`./foundationctl next`)

When a node is proven or a packet lands a verdict, the generated views change automatically. Claims
do not become proven merely because a packet completes; an adjudicated promotion must link the exact
Lean declaration, cert, or frozen empirical artifact.

## 5. The session shape

For a new bounded experiment, use the shorter provider-neutral loop in
[`../experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](../experiments/lm_core/RESEARCH_AGENT_GUIDE.md):
register a concise manifest, plan, run once, and independently review. The full
packet/session shape below is for migration, authority edits, and lifecycle
promotion; it should not be expanded inside an ordinary experiment review.

```
  start  → read AGENT.md → STATE.md → foundationctl status/sessions
  claim  → session-start on one packet + non-overlapping write scope in a worktree
  pick   → from foundationctl next (frontier/promote/errata packets)
  work   → run the core loop (§1), verifying at the right mode (§2), with the discipline (§3)
  record → artifact receipt + packet transition + immutable handoff event
  check  → no ghost citations; every new claim has a passing cert at its mode
  commit → message states what was verified vs claimed; update STATE synthesis only when warranted
```

No global handoff to author. The next agent reads AGENT.md → STATE.md and picks a ranked task.

## 6. What "rigorous" buys, and what it does not

Lean makes `proven` unforgeable and makes the dependency structure non-drifting (a deleted node
breaks its dependents' compile; `#print axioms` certifies the axiom basis). It does **not**
validate the physics of the *imported* and *empirical* layers — those are carried by certs and
honest labels. The goal is not "everything in Lean"; it is **"every claim re-verified at the
rigor it admits, with Lean certifying the spine and nothing labeled above what it earned."** That
is the standard the whole program is held to, and it is the standard that makes the dream —
parameter-free physics with its work shown — into something a stranger can check rather than
something they must trust.
