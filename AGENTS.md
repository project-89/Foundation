# Foundation guide for agents and collaborators

Start here for the mathematics, research records and experiments in Foundation.
Read the [operating protocol](docs/governance/AGENT.md) for governance, formal verification,
evidence promotion and control-plane work. See [Contributing](CONTRIBUTING.md)
for the public contribution process.

## Start with the shared standards

Foundation is the proof and research repository of [Coherence Lattice](https://github.com/project-89/coherence-lattice).
If the parent is missing, clone `project-89/coherence-lattice` separately when
you have access. Pull updates in your own clean parent checkout before coordinating
cross-repository work. Read its `AGENTS.md`, `INTELLIGENCE_CONJECTURE.md`,
`RUNGS_ARCHITECTURE.md`, `RESEARCH_METHODOLOGY.md`, `RESEARCH_BOARD.md`,
`PROGRAM_MAP.md` and `PAPER_PUBLISHING_PROTOCOL.md`. Initialize only the
repositories you need. For a standalone checkout, the public
[agent guide](https://coherence.greenloom.org/agents.txt),
[manifest](https://coherence.greenloom.org/.well-known/agent.json) and
[orientation](https://coherence.greenloom.org/llms.txt) provide ecosystem context.
The portal may describe a different pinned revision. Verify local claims here.

## Find the experiment before proposing another

Open the [experiment registry](experiments/registry.json) or the
[search guide](experiments/README.md). From the Foundation root, use Git and
Python to search this checkout without running experiments or installing packages.

```bash
python3 -I -S scripts/experiments.py
python3 -I -S scripts/experiments.py --search EXP-LP-099
python3 -I -S scripts/experiments.py --track organism --search d313
```

Follow the returned paths and line numbers. Read the protocol, controls, raw
results, failure records and review together. Record the revision and cite the
actual evidence. Registration alone establishes no outcome. An empty search
leaves older revisions, other repositories and unindexed file contents open.

| Question | Where to verify |
| --- | --- |
| Which results are formal? | [Compiled Lean registry](generated/registry.yaml), [axiom allowlist](AXIOM_ALLOWLIST.txt), [Lean imports](Foundation.lean) |
| Who owns a claim or packet? | [Program records and events](program/README.md), [current status](generated/program_status.md) |
| Which studies failed or were held? | [Organism results](experiments/lm_core/organism/RESULTS.md), [ledger](experiments/lm_core/organism/LEDGER.md), [physics record](experiments/lattice_physics/README.md) |
| Which Living Mind evidence has credit? | [Work registry](program/living_mind/work_registry.json), [evidence](program/living_mind/evidence.json), [inventory](generated/living_mind_inventory.json), [status](generated/living_mind_status.md) |
| Where are the numerical checks? | [Certificates](certs/) and [architecture](docs/architecture/ARCHITECTURE.md) |

For Living Mind, begin with [LIVING_MIND.md](docs/research/LIVING_MIND.md) and the
[research agent guide](experiments/lm_core/RESEARCH_AGENT_GUIDE.md).
Include the [historical all-ref audit](experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md)
in the prior-art sweep. Write the study's `PRIOR_ART.md` before registration.
Follow the guide through planning, execution and independent review.

## Scientific standards

Use physics, mathematics and geometry. Keep neural networks out of the physical
substrate. Oscillator motion changes coupling and changing coupling feeds back
into motion. State both dynamics explicitly. Use frozen bonds only as labeled
controls alongside the living law. Start from [MotherPrimitive](Foundation/Rung0_Substrate/MotherPrimitive.lean)
and [MotherSpine](Foundation/Rung0_Substrate/MotherSpine.lean). The matrix
bond energy specializes to the phase model at dimension one and the frame
model at dimension two. Check the precise hypotheses of each bridge.
Identify the applicable specialization, including transport, `CliffordMotherPrimitive`,
`CliffordCLR` and Coherence Capital where relevant.

Preserve the parent evidence labels exactly. Keep premise, scope, local status
and any imported assumption visible beside each claim.

| Label | Required distinction |
| --- | --- |
| `PROVEN (Lean 4)` | Kernel-checked theorem under its premises. Runtime conformance requires separate evidence. |
| `ALGEBRAIC IDENTITY` | Exact analytical equality, with numerical error reported separately. |
| `MEASURED (Audited)` | Preregistered endpoints, reproducible measurements, raw records and independent audit. |
| `PRELIMINARY / EXPLORATORY` | Early findings and candidate frameworks. |
| `HYPOTHESIS` | Falsifiable proposal with explicit rejection conditions. |
| `FALSIFIED / RETIRED` | Preserve negative, null, held and retired records with the actual reason and disposition. |

Follow the parent's research sequence and the applicable local protocol.

1. Ground the claim in existing mathematics. Explain how motion and evolving bonds affect free capital, costs and external work. Choose an independent outcome.
2. Preregister endpoints, selection budgets, seeds and rejection conditions. Lock the inputs before running.
3. Match resources and selection across arms. Include causal controls, the strongest plausible null and relevant frozen baselines.
4. Obtain a fresh adversarial review of reachable scientific failures. Bound pre-run review to an audit and fix check. Only a new consequential scientific defect warrants a third round.
5. Run deterministically from the recorded revision. Preserve scripts, inputs, hashes, figures, worktrees, audit logs and every raw result.
6. Obtain independent post-run review. Preserve negative results and disagreements alongside successes.
7. Lead reports with the question, outcome, mechanism and next test in plain language. Put numbers, identifiers and receipts below. Update the owning ledgers and coordinate publication separately.

## Work safely in Foundation

- Work from Foundation's Git root. Check the active branch, status and scope first.
  For managed work, run `./foundationctl check --strict`, `./foundationctl status`
  and `./foundationctl sessions`. Reserve nonoverlapping paths and record a handoff
  under [the operating protocol](docs/governance/AGENT.md). Keep peer checkouts read-only.
- Route shared mathematical requests and verified proof handoffs through the
  parent's `docs/FOUNDATION_LEAN_CLEARINGHOUSE_PROTOCOL.md`. Keep application
  glue with the domain owner. Keep worktrees outside the parent checkout.
- Never stage Foundation files from the parent. Change its submodule pin only
  when authorized. For an authorized portal refresh, run `make site-all` in
  the parent and include refreshed `site/src/data/*.json` with the pin.
- Never hand-edit generated views. Read current counts and assumptions from
  the registry for the revision being described. Require zero `sorry`, zero `admit`
  and no custom axioms. Only `propext`, `Classical.choice` and `Quot.sound`
  are allowed. Preserve rung dependencies and root classifications.

```bash
python3 -I -S scripts/experiments.py --check
python3 -I -S ci/verify_tracks.py --base main --plan
python3 -I -S ci/verify_tracks.py --track math
awk '/^  - decl:/ {decl=$3} /^    kind: assumed/ {print decl}' generated/registry.yaml
```

Use `documentation` for public guides, `organization` for navigation, or
`math`, `governance` and `living-mind` for focused research checks. Run only one
Lake build at a time. For manual regeneration use `lake --no-cache build`
and `lake --no-cache exe gen_views`. Changes to `Foundation/Meta.lean` trigger
a broad rebuild. Commit `Foundation.lean` before `./foundationctl render`, then
verify with `./foundationctl render --check`. Integration still requires the
[independent review gate](docs/REVIEW_GATE_PROTOCOL.md#which-checks-apply).
Readiness selects the profile from the diff and certified base. Use `--full`
for a release. Controller changes always require full review.

## Standing rules and known errata

1. **Directive #0 — Symmetric selection budgets & strongest nulls ([`AGENT.md`](docs/governance/AGENT.md) §0):** Never tune a mechanism while holding its control untuned. State every arm's selection budget before running, name and run the strongest plausible null, and preserve negative results, nulls, and refutations on equal footing with positives.
2. **Verify before asserting ([`AGENT.md`](docs/governance/AGENT.md) §5):** Confirm a file exists and read the actual artifact/data before citing paths, numbers, or claims. Never round `FRONTIER`, `EMPIRICAL`, or `IMPORTED` up to `PROVEN`.
3. **Never delete experiments, raw data, or historical archives:** Keep all experiment scripts, raw receipts, negative custody logs, and historical files intact for traceability.
4. **Zero local-path leaks:** Never commit absolute workstation or home-directory paths into tracked code, docs, or JSON artifacts; always use repository-relative paths.
5. **Known errata & retired mechanisms (`Tier D`) — inherit, never repeat ([`docs/ERRATA_2026-07-09.md`](docs/ERRATA_2026-07-09.md), [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md)):**
   - $R_0(2/\pi) = 0.30320246$, **not** `0.2975`.
   - `K_BKT = 2/π` is **`IMPORTED` / `.assumed`** (Kosterlitz marginality), **not** an autonomous CLR attractor; legacy `1/137.036` scalar-BKT derivation (`EXP-LP-033/034/035`), `[H-STIFF]`, rigid `334 fm` / `3D×1D` / fixed periodic 4D crystal gravity (`A_4/B_4/F_4`, `EXP-LP-037/042/043`), SPARC soliton EOS & `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′ (`EXP-LP-040/042`), and classical local hidden-variable Bell models (Modules 36 & 40) are **retired (`Tier D`)**.
   - **Nov 2025 `CGAT` (`Melt=0.33`, hardcoded `[0.72, 0.85]`) is RETIRED** — use zero-free-parameter `Spine.clr` + `Coherence Capital` (or smooth $C^1$ Stuart–Landau poise in Living Mind).
   - `T = 0` Equilibrium Propagation is Scellier–Bengio; our kernel-certified identity (`FiniteTempEP.lean`) is **finite-$T$ Gibbs EP** (conditional on Gibbs settling, not runtime conformance).
   - Separate the three rails and four physics tiers: (i) formal finite-$T$ EP / CLR math, (ii) Resonant Organism / Living Mind empirical capability, and (iii) 3D/4D lattice physics & emergent gravity (Candidate Framework, keeping **Tier A** metamaterials, **Tier B** real astrophysical data, **Tier C** speculative vacuum nulls, and **Tier D** retired paths strictly separated). Evidence for one never grants credit to another.
6. **Historical archives.** [`STATE.md`](docs/archive/STATE.md) (July 2026 snapshot) and [`SCAFFOLD_STATUS.md`](docs/archive/SCAFFOLD_STATUS.md) (June 2026 honesty ledger) live in `docs/archive/`. Older events retain the paths in use at the recorded commit. Read them strictly as historical archives, never as live status.

---

## Further reading

- **Overview & Direction:** [`README.md`](README.md) · [`VISION.md`](VISION.md) · [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) · [`STEWARDSHIP.md`](docs/governance/STEWARDSHIP.md)
- **Governance & Judgment:** [`AGENT.md`](docs/governance/AGENT.md) · [`LIVING_MIND.md`](docs/research/LIVING_MIND.md) · [`ARCHITECTURE.md`](docs/architecture/ARCHITECTURE.md) · [`docs/HANDOFF_JUDGMENT_2026-07-06.md`](docs/HANDOFF_JUDGMENT_2026-07-06.md)
- **Indexes:** [`experiments/README.md`](experiments/README.md) · [`docs/INDEX.md`](docs/INDEX.md) · [`docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md)
