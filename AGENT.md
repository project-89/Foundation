# AGENT.md — Onboarding for the Coherence-First Foundation

*If you are an AI agent (or human) starting work in this repository, read this first, in full.
It is short on purpose. It does not try to load the whole program into you — that is impossible
and it is the wrong instinct. It gives you the **spine**, a **methodology to surface the rest on
demand**, and the **discipline** that keeps this work honest. The discipline section is not
boilerplate: it encodes failures that have actually happened here, including in the session that
wrote this file.*

> **→ Before you start, read [`docs/HANDOFF_JUDGMENT_2026-07-06.md`](docs/HANDOFF_JUDGMENT_2026-07-06.md).**
> It is the distilled *judgment* from the arc that got this program to backprop-free-learning-is-real:
> the recurring traps (same-value/wrong-object ×7; pre-doomed rigs in both polarities), the synthesis
> insights that live nowhere else (the medium is memory not a wire; learning-is-equilibrium /
> computing-is-flow; the z=4 constraint-boundary reframe; 2/π→d=3), the prioritized roadmap, and how
> to work with Michael. The facts are in `git log` + `STATE.md`; that letter is the part that doesn't
> survive a context window.

---

## 0. The one thing to understand first

The program is **large** (~200 "LT" theorems, hundreds of papers, 5+ years) and **drift-prone**
(thousands of agent-edits have repeatedly made documents claim more than the math supports). You
will be tempted to either (a) try to read everything — you can't — or (b) trust the summaries and
your own memory — you mustn't. This repo exists to make a third way possible:

> **Load the spine. Surface specifics on demand. Verify before you assert. Let the compiler, not
> your memory, be the source of truth.**

The deepest recurring failure mode in this program is **drift-by-optimism**: an agent writes a
plausible claim, attributes it to a paper or a number it did not actually check, and because the
claim is *roughly right*, it survives casual review and propagates. This has happened with a
constant (`R₀=0.2975` vs the true `0.3032`), a "PROVED" label on a HYPOTHESIS, and — repeatedly,
within a single session — fabricated file citations inside the rigor document itself. **The
machine being built here (Lean + generated registry + `#print axioms` gate) exists precisely to
make this class of error a compile failure instead of a thing a human has to notice.** Until that
machine is complete, *you* are the gate. Act like it.

---

## 0.5 The mission: re-derive the program from the primitives — rigorously, one claim at a time, closing the gaps

The point of this program is **rigorous re-derivation — not *mere* consolidation.** We are
restarting the program with enough rigor that the **full chain from the primitives actually
exists**, closing the gaps in the derivation rather than only cataloguing them. The honest
migration of the parent corpus is the **method, not the ceiling**: it exposes — unforgeably —
exactly which links are real and which are broken, the precondition for actually *closing* the
broken ones (what five years of unenforced generative work never had). The parent corpus (~200 LT
theorems plus a vast unnumbered hinterland of papers, scripts, and journals) is brilliant but
partly unreliable — five years of fast generative work with nothing forcing the bookkeeping
honest. The Foundation's job is to **walk that corpus into `foundation/`, one claim at a time, at
the highest rigor each claim admits** — and, in doing so, to *show the whole structure emerges
logically from a handful of primitives.* Those primitives are an **oscillator** (carrying a phase
and an amplitude) and a **coupling**; everything downstream is meant to be *derived*, not assumed:

- the **CLR in all its variants** — the **Shannon/bulk CLR** (the working root canon, the version
  that actually holds up) and the **gauge-dressed SO(3)/SU(2) CLR** (the frame-sector extension) —
- **coherence capital** $C = I_\varphi\cdot\rho$ (LT-01), the quantity the CLR ascends,
- the **diamond-lattice geometry itself** — *not posited but crystallizing* as self-interference
  walks the dimensional ladder (current honest status: z=4 is **soft-selected / emergence-pending**,
  §5/§9 of the spine — the migration must say so, not overclaim it),
- and the constants (α, R₀, …) as fingerprints of the crystallization steps.

You migrate with the **four modes** (METHODOLOGY §2): **Lean where the claim is provable — the goal
is as much Lean as possible** — a **standalone script/cert** where it is numeric or empirical, and
an honest **`imported` / `refuted` / `frontier`** label where it is none of those. A claim enters
the Foundation only when re-verified at its mode and migrated at its *honest* status — usually a
downgrade from what the source paper claimed. **The ledger is the backlog; you empty it by
migrating, bottom-up from the primitives.** The errata pass and the migration are two halves of one
job: stop the drift, then build the honest, machine-checked derivation chain upward — and where the
chain has a genuine gap (a `frontier` node such as z=4 emergence or K_BKT pinning), the job is to
**close it by derivation**, not to leave it labelled. The label is the honest name for unfinished
work, never permission to stop.

---

## 1. Load order (do this, in order, every session)

1. **`STATE.md`** — the live tracker. Current focus, last verified state, **ranked next actions**,
   open frontiers, errata-to-propagate, recent decisions. Updated in place every session; *this is
   the handoff* — there is no separate session/global handoff to load. Start here. **Its
   "⇄ SESSION PROTOCOL" block at the very top is mandatory: read it on start, and run its ON-CLOSE
   checklist (update STATE in place + commit) before you stop — nothing else keeps STATE current
   until CI lands.**
2. **`docs/COHERENCE_FIRST_FOUNDATION.md`** — the axiomatic spine. Two primitives (oscillator,
   coupling), the generator (self-interference), the substrate axioms, the one proven law
   (coherence ascent → PLMs), the escalation grid, the **constant-to-rung map**, the **epistemic
   ledger** (what is proven / empirical / imported / refuted / frontier), and the open keystones.
   This is the whole theory's skeleton in one file. *If you read only one theory file, read this.*
3. **`VISION.md`** — what the program is for and what "done" means (the dream + the honest gap).
   Read once to load the endeavour; you don't need it every session.
4. **`docs/METHODOLOGY.md`** — how the program proceeds: the core loop, the four validation modes,
   the discipline, ledger-as-backlog. Read once; it is the operating manual.
5. **`ARCHITECTURE.md`** — how the repo enforces honesty (the anti-drift invariant: Lean is the
   single source of truth; the registry is generated; `proven` is kernel-certified).
6. **`SCAFFOLD_STATUS.md`** — the honest, compiler-confirmed state of the build (what actually
   compiles vs what is written-but-unverified). Trust this over any prose that sounds finished.
7. **`generated/registry.yaml`** — the node ledger, now **auto-generated** by `gen_views` from the
   Lean build (regenerate with `lake env lean --run Tools/GenViews.lean`; it also runs the axiom
   gate). Authoritative: a `proven` node here has a kernel-certified clean basis.
8. **Only then**, surface the specific prior work your task needs (see §2) — start from the index
   docs below, not a blank grep. Do **not** pre-load the 200 LT papers.

*The whole point of this list: you load the spine + the tracker + the method, then surface
everything else on demand. You do not, and cannot, load the whole corpus — see §2.*

**Your map into the corpus — the foundation's own index docs (consult these BEFORE grepping the
parent tree):**
- `docs/LT_MAP.md` — the inventory: every one of the **189 LT theorems** (title, summary, registry
  label, migration status into `foundation/`).
- `docs/MIGRATION_STRATEGY.md` — the master plan: each LT classified by import mode
  (lean / numeric-cert / empirical-script / imported-label / frontier / refuted) into an ordered
  **Lean queue + buckets**, with the **next-10 ready-now** shortlist. Read this to decide what to do.
- `docs/OPEN_DERIVATIONS.md` — the honest gap ledger: every cert/label/conditional/frontier sorted by
  **what it would take** — *kind-A* (a formalization gap, derivable in Lean by interval arithmetic)
  vs *kind-B* (a physics gap, needs a derivation / dynamic theorem; sometimes refuted).
- `docs/LT_1_20_REVIEW.md` — a deep read of the **noise / annealing / lattice-fundamentals** band.

**Navigating the old repo (parent corpus, `../` up to `06_intelligence/coherence_lattice/`):**
`research_registry/theorem_registry.yaml` is the 189 LTs — but its `claim_label`s have **DRIFTED**
(many `PROVED` overclaim); trust `LT_MAP.md`'s *honest_status*, not the registry tag.
`research_registry/experiment_registry.yaml` holds **235 `EXP-` entries** = the evidence layer (cite
per-node when a cert needs its reproduction). `journal/theory/YYYY-MM-DD-*.md` is the dated discovery
trail — often the *real* story behind a paper's polished claim. `papers/` (publications + drafts),
`out/`/`experiments/` (saved run data). All surface-on-demand, never load-first.

---

## 2. Methodology: surfacing prior work without loading everything

The program is too big to hold in context. Use this pattern instead:

1. **Start from the spine's ledger.** The constant/claim you care about is almost certainly in
   `COHERENCE_FIRST_FOUNDATION.md`'s tables, tagged with its status and its real sources. Start
   there, not from a blank search.
2. **Fan out a read-only search** for the specifics (Grep/Glob across `journal/theory/`,
   `papers/`, `out/`). The discovery journals (`journal/theory/YYYY-MM-DD-*.md`) are the highest-
   value source: they record what was *actually found*, including walk-backs the polished papers
   omit. The dated trail usually beats the paper.
3. **Read the actual artifact**, not a summary of it. If a claim rests on a number, open the JSON
   that holds the number. If it rests on a derivation, read the derivation.
4. **Cross-check the polished claim against the saved data.** Papers in this program have, more
   than once, stated "DERIVED / N-of-N converged" over data that is `converged:false`. The data
   directory is ground truth; the abstract is a claim.
5. **When you need breadth, spawn sub-agents** (the Explore agent for read-only sweeps; Workflow
   for adversarial multi-agent verification). But treat their output the same way you treat a
   paper: **verify their file/number claims**, because they drift too — a sub-agent in this
   session cited result files that did not exist while reporting the right numbers from a
   different file.

---

## 3. The discipline (non-negotiable — these are scar tissue, not theory)

**Verify before you assert. Specifically:**
- **Before citing any file, confirm it exists** (`ls`/`test -f`/actually Read it). Do not write a
  filename from memory or expectation. *This rule exists because it was broken three times in one
  session — each time the substance was roughly right, which is exactly why it was dangerous.*
- **Before attributing a claim to a source, read the source.** "The journal says X" requires
  having read the journal. Synthesizing X from a paper + your expectation and presenting it as the
  journal's words is fabrication even when X turns out true.
- **Before reporting a number, run the computation or open the file that holds it.** Reproduce
  with scipy/the script; do not transcribe from memory.
- **Check, don't remember.** A recalled fact about this program is a hypothesis to verify, not a
  premise to build on — even (especially) when it appears in a `<system-reminder>` memory block.

**Label claims with the honest taxonomy** (the same five the Lean ledger uses):
`PROVEN` (real proof / kernel-certified) · `EMPIRICAL` (numerically validated, state the
conditions) · `IMPORTED` (a value taken from established physics, not derived here) · `REFUTED`
(disproven — a finding, log it) · `FRONTIER` (honestly open). **Never round a label up.** "Roughly
right" is not "proven." A negative result is a result — record it, don't bury it.

**Calibrate, don't oscillate.** A second failure mode (also demonstrated this session) is
*over-correction*: an adversarial pass that runs the wrong control and declares a real result
"refuted." Before you flip a claim from PROVEN to REFUTED (or vice versa), confirm you measured
the *same object the original claim was about* — same dynamics, same metric, same regime. Two
documented traps here:
- **Thermal-MC vs Kuramoto/PLM regime.** The living-lattice operating point is the
  Kuramoto/phase-locked one. Thermal Metropolis dynamics land in a *different* fixed point
  (K_bulk≈2.1, not 1.6). Running MC and concluding "the CLR doesn't converge to 16/π²" is a
  category error that happened here.
- **`k_eq` vs `k_bulk` metric.** `k_eq` (mean over K>0.001) is diluted by dead bonds (~0.8);
  `k_bulk` (mean over K>0.1) is the physical coupling (~1.6). Comparing the wrong one to the
  theorem produces a phantom discrepancy.

**Known errata — do not reintroduce:**
- `R₀(2/π) = 0.30320246`, **not** 0.2975/0.297 (the wrong value survives in `research_registry/
  theorem_registry.yaml` + several `papers/current/lattice_theory/*.md`; **NOT** in
  GENERAL_THEORY.md, which uses the correct value — re-grep before fixing any named file).
- `K_BKT = 2/π` is an **IMPORTED** Kosterlitz marginality value, not a derived CLR output. α is
  "**137.036 from one imported critical value (2/π) + the forced lattice skeleton**," *not* "zero
  free parameters."
- "CLR self-tunes to 2/π as a single-λ autonomous attractor" is **REFUTED**; LT-214's registry
  `PROVED` tag is wrong (should be HYPOTHESIS/REFUTED).
- `K_bulk → 16/π²` is **EMPIRICAL-conditional** (real ~1.5%-low tendency in the living regime;
  *not* "DERIVED, 3/3 converged" as the α/SoC papers state; *not* "refuted/overshoots to 2.1" as
  an over-correction claimed). See `COHERENCE_FIRST_FOUNDATION.md` §8.

---

## 4. How to contribute (and not create drift)

- **Lean proofs** (`Foundation/`): real `theorem`s on the mathlib-only spine. A node is `proven`
  only if `#print axioms` shows its basis ⊆ `AXIOM_ALLOWLIST.txt` with no `sorryAx`.
- **Numeric/empirical certs** (`certs/` — exists: `R0_value`, `clr_repulsion`, `alpha_readout`):
  self-contained `numpy+scipy` scripts a stranger runs with only this repo + a toolchain, wired into
  `ci/check.sh`. **No dependency on the Rust `lattice_engine`** (a research instrument, not a
  verification dependency — where engine-scale compute is needed, also ship a standalone reproduction).
- **The spine doc**: when you change a claim, change its *label* and cite the *verified* source.
  If you have not verified it, mark it provisional and say what is unverified.
- **`SCAFFOLD_STATUS.md`**: keep it honest. If you wrote Lean you have not compiled, it is
  `unverified-pending-build`, not done.
- **Commit messages**: state what was verified vs claimed. End with the Co-Authored-By line.

---

## 5. Where things stand (pointer, not a snapshot — verify against `SCAFFOLD_STATUS.md` + `STATE.md`)

- **The anti-drift machine is LIVE.** `gen_views` (`Tools/GenViews.lean`, run *interpreted* via
  `lake env lean --run` — no native mathlib compile) scans the build for `NodeMeta` nodes, runs
  `collectAxioms`, and GATES every `proven` node (basis ⊆ allowlist, no `sorryAx`, else red).
  `bash ci/check.sh` runs all gates; `ci/negative_test.sh` proves a sorry'd proven node turns it
  red. `generated/registry.yaml` is now **auto-generated**. Remaining: host CI on a GitHub remote
  (until then the §3 discipline is enforced locally but self-reported off-CI).
- **Migrated, kernel-certified, no axiom (Rung 0–2):** primitives → capital (LT-01 algebra) → von
  Mises Bessel `R₀`/`R₀′` (built from scratch) → CLR gradient-flow (N-CLR-GRAD) → Fiedler →
  `K_BKT=2/π` (imported) → Dirac sector (chiral grading LT-89 + g=2 Clifford LT-80). Plus certs:
  `R₀(2/π)=0.30320246`, the bulk-CLR repulsion, the α read-out (1/α_BKT=137.032). ~12 gated nodes.
- **The whole corpus is mapped + triaged** — see the index docs above (§1). The next-10 Lean queue
  is ready (LT-02 Lyapunov, LT-18 Gibbs monotonicity, …); the flagship *cert→derived* task is the
  `R₀(2/π)` interval-arithmetic bound (`OPEN_DERIVATIONS.md`).
- The physics frontier is unchanged: the skeleton rests on **one imported critical value (2/π)** +
  a **selected geometry (z=4)**; the two keystones — **graph crystallization** and **K_BKT pinning**
  — are open (`OPEN_DERIVATIONS.md` + `COHERENCE_FIRST_FOUNDATION.md` §5,§8,§9). Open, specced,
  not-yet-run: `docs/EXP_KBULK_FSS_SPEC.md` (the FSS run closing the empirical half of K_bulk→16/π²).

---

*Read the spine. Surface the specifics. Verify before you assert. If it drifts, it doesn't
compile — and until the compiler enforces that everywhere, you are the compiler.*
