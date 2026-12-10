# AGENTS.md — Quick-Start Guide for the Coherence-First Foundation

> **Start here if you are an AI agent or new collaborator.**
> This file is the concise, current front door to `foundation/`.
> For the full scientific-method checklist, Directive #0, errata catalogue, and control-plane rules, read [`AGENT.md`](AGENT.md).
> For Living Mind work, start at [`LIVING_MIND.md`](LIVING_MIND.md) and [`experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](experiments/lm_core/RESEARCH_AGENT_GUIDE.md).

---

## 1. Core Paradigm & Philosophy

**"No AI, No Neural Networks, All Physics, Math & Geometry."**

We treat intelligence, memory, learning, and physical structure as **natural geometry** discovered analytically through coupled-oscillator coherence physics — not as neural-network model training.

- **Unified Mother Primitive** ([`Foundation/Rung0_Substrate/MotherPrimitive.lean`](Foundation/Rung0_Substrate/MotherPrimitive.lean) & [`MotherSpine.lean`](Foundation/Rung0_Substrate/MotherSpine.lean)): every substrate energy across Abelian $U(1)$, non-Abelian $SU(2)$/Lohe, gauge-twisted lattices, and Resonant Organism dynamics descends from one sesquilinear matrix-oscillator bond functional:
  $$
  H_G(U) = -\sum_{i,j} K_{ij}\,\mathrm{Re}\,\mathrm{Tr}\!\left(U_i^\dagger R_{ij} U_j\right), \qquad K_{ij} \ge 0,\quad R_{ji} = R_{ij}^\dagger
  $$
  - `d = 1` specializes to $U(1)$ phase dynamics (`Spine.energy`, `SpineGauge.twistedEnergy`, and the Resonant Organism Hermitian body energy).
  - `d = 2` specializes to $SU(2)$ / Lohe frame dynamics (`SpineSU2.su2Energy`, curved-link Yang–Mills, and non-Abelian gauge transport).
- **Zero-Free-Parameter Substrate Canon (`CliffordMotherPrimitive` + Unified `CliffordCLR` + `Coherence Capital` + Living Dynamic Vacuum):**
  > **PINNED REMINDER — ALWAYS A LIVING LATTICE (`dK/dt ≠ 0`):** All work in this program lives on a **living, self-adjusting coupled-oscillator lattice**, NOT a frozen static grid. Couplings $K_e$ evolve dynamically under our unified `CliffordMotherPrimitive` + alignment-coupled `CliffordCLR` (`K̇_e = η [c_e · R_G(K_e) − 2 K_e / r_e]`, effective coordination `r_eff = c_e · r_e`) and Coherence Capital ($C = I_\phi \cdot \rho$) in a living dynamic vacuum (and smooth $C^1$ two-mode Stuart–Landau poise in Living Mind). Never silently default to static/frozen uniform lattice equations ($dK/dt = 0$, fixed $c \equiv 1$, or uniform bulk=wall $K$) without explicitly labeling them as a static baseline control and testing the living CLR self-adjusted dynamics!
  - **The Nov 2025 `CGAT` controller (`Melt = 0.33`, hardcoded `[0.72, 0.85]` switches) is RETIRED** and must not be reintroduced in new experiments or Lean proofs.
- **Role of this repository:** `foundation/` is the curated, independently verifiable **proof spine and scientific court** of the Coherence Lattice program. It is its own git repository (also pinned as a submodule in parent workspaces) — **never stage `foundation/` as a raw blob from a parent repo**.

---

## 2. Authority Order (Anti-Drift Rule)

**Prose never grants credit or overrides machine records.** When any document disagrees with compiled or event-sourced records, the machine record wins:

1. **Lean 4 kernel & generated registry:** [`generated/registry.yaml`](generated/registry.yaml) — currently **3,022 registered nodes** (**3,021 `proven`**, **1 `.assumed`** definition `Foundation.Rung1.K_BKT = 2/π` in [`Foundation/Rung1_EM_2D/Critical.lean`](Foundation/Rung1_EM_2D/Critical.lean), **`0 sorry`**, **`0` custom axioms**; axiom basis $\subseteq$ `{propext, Classical.choice, Quot.sound}` per [`AXIOM_ALLOWLIST.txt`](AXIOM_ALLOWLIST.txt); rung-clean and root-flag checked).
2. **Program control graph:** `program/` and its rendered views [`generated/program_status.md`](generated/program_status.md) and [`generated/living_mind_status.md`](generated/living_mind_status.md), validated by `./foundationctl check --strict` (**31 claims**, **21 work packets**, **18 Living Mind organs**, **46 hypotheses**, **73 intake records**).
3. **Track empirical records:**
   - Resonant Organism & Living Mind: [`experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`](experiments/lm_core/nursery_gate_v0/v15/DESIGN.md), [`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md), and [`experiments/lm_core/organism/LEDGER.md`](experiments/lm_core/organism/LEDGER.md) (through `DESIGN 11.440` / `d463`).
   - 3D/4D Lattice Physics: [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md) (`EXP-LP-001`–`045`, Tier A/B/C/D adjudication, and companion verification JSONs).
4. **Operating protocol & synthesis:** [`AGENT.md`](AGENT.md) (full governance & Directive #0; note its §6 node count `189` is a preserved July 2026 snapshot — always read live counts from `generated/registry.yaml`) and [`docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md).

---

## 3. Repository & Active Research Tracks Map

| Track / Directory | Scope & Current State (2026-12-05) | Primary Entry Point |
|---|---|---|
| **`Foundation/`** | **532** `.lean` files (**388,310** lines), all transitively imported by [`Foundation.lean`](Foundation.lean): `Rung0_Substrate/` (499 files, 2,836 nodes — MotherPrimitive/Spine, CLR, Bessel, EP, runtime bridge, Acoustic Oscillator Synthesis, Platonic/Lohe/FoldCore, GoC & BCI laws, causal Minkowski Modules 28 & 29A, Resonant Organism Waves), `Rung1_EM_2D/` (1 file, 2 nodes), `Rung2_Matter_3D/` (28 files, 184 nodes — Diamond/Dirac/Simplex + Modules `29B, 32–47`, all Referee `PASS`, moving Rung 2 from `0 → 11` `.rooted` Mother-Primitive bridges via **Module 46 `MotherPrimitivePhysicsBridges.lean`** [8 `.rooted`] & **Module 47 `SimplexProjectorAndLiquidCrystalGravity.lean`** [3 `.rooted` + 1 `.mathematics`, zero free parameters]), `Upstream/` (2 files). | [`generated/registry.yaml`](generated/registry.yaml), [`ARCHITECTURE.md`](ARCHITECTURE.md), [`docs/INDEX.md`](docs/INDEX.md) |
| **`experiments/lm_core/organism/`** | **Active — Resonant Organism & Living Mind.** Continuous Stuart–Landau oscillator substrate, Gate battery, Stage 1–3 closure, `d402_mute_home_partB` confirmatory `PASS` (`unit0_phasor`), and Embodied Frontier / Stages S0–S23 (`d411–d463`, including `d463` `LANGUAGE-3: PASS` and immutable negative custody on rejected stages). | [`experiments/lm_core/organism/README.md`](experiments/lm_core/organism/README.md), [`RESULTS.md`](experiments/lm_core/organism/RESULTS.md), [`LEDGER.md`](experiments/lm_core/organism/LEDGER.md) |
| **`experiments/lattice_physics/`** | **Active — 3D/4D Lattice Physics & Emergent Gravity (Candidate Framework, NOT "Solved Quantum Gravity").** `EXP-LP-001`–`045`, 4 core engines, JSON receipts in `results/kz_pilot_2026-12-01/`, 53 figures (`fig1`–`fig53`), 4 watertight 3D-printable `.STL` Zero-Kleinman analog-GR acoustic metamaterials (`EXP-LP-025`), and 3 zero-CDN viewers (`webgpu_cosmos/`, `webgpu_universe/`, `metamaterial_viewer/`). Strict **Tier A** (classical wave/metamaterial) / **Tier B** (real DESI, Planck/ACT/LiteBIRD, LIGO/GWOSC, LHAASO, SPARC data) / **Tier C** (speculative vacuum nulls) / **Tier D** (retired ledger) separation. Companion to Modules `28, 29A, 29B, 32–47`. | [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md), [`docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md`](docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md), [`docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md) |
| **`experiments/lm_core/`** | Modular Living Mind bench (`rig.py`), `researchctl` manifests/hypotheses, frozen `nursery_gate_v0/v15/`, `formalization/`, `theory/driven_lattice/`, `ssc/`, `tests/`. | [`LIVING_MIND.md`](LIVING_MIND.md), [`experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](experiments/lm_core/RESEARCH_AGENT_GUIDE.md) |
| **Other `experiments/`** | Specialized & historical tracks (`ep_kuramoto/`, `ep_vehicle/`, `lm_hello/`, `n2_strict_minima/`, `attention_correspondence/`, `shannon_checks.py`). | [`experiments/README.md`](experiments/README.md) |
| **`certs/`** | **15** standalone Python/NumPy numeric & empirical certificates (`R0_value`, `alpha_readout`, `clr_repulsion`, `finite_gibbs_ep`, `binding_verdict`, `z4_capital`, etc.). Zero dependency on the Rust engine. | [`ARCHITECTURE.md`](ARCHITECTURE.md) §3a |
| **`program/` & `generated/`** | Machine-validated claims, packets, Living Mind architecture, append-only events, and auto-generated views (never hand-edit `generated/`). | [`program/README.md`](program/README.md), [`generated/program_status.md`](generated/program_status.md) |
| **`docs/`** | **300** indexed top-level theory spines, blueprints, errata, preregistrations, adversarial audits (plus `INDEX.md`) + **14** subdirectories (`reviews/`, `audits/`, `referee_transcripts/`, `intake/`, `living_mind_paper/`, `EP_RUNTIME_BRIDGE_*`). | [`docs/INDEX.md`](docs/INDEX.md), [`docs/COHERENCE_FIRST_FOUNDATION.md`](docs/COHERENCE_FIRST_FOUNDATION.md) |

---

## 4. Essential Commands

```bash
# 1. Control-plane & status checks (fast, run at session start)
./foundationctl check --strict
./foundationctl status
./foundationctl sessions
./researchctl hypotheses --check --json
./researchctl intake check --json

# 2. Lean 4 build & registry regeneration (ONE lake build at a time!)
lake --no-cache build
lake --no-cache exe gen_views           # prefer native binary over interpreted `lean --run`
git diff --exit-code generated/registry.yaml

# 3. Refresh program views (commit Foundation.lean FIRST before running render)
./foundationctl render
./foundationctl render --check

# 4. Living Mind status check & test suite
python3 experiments/lm_core/render_status.py --check
python3 -m unittest discover -s tests -p 'test_foundationctl*.py'
```

> **Build-performance notes:**
> - **Never run concurrent `lake` builds** (`lake` holds a build lock).
> - **Use compiled `lake --no-cache exe gen_views`**, not interpreted `lake env lean --run Tools/GenViews.lean` (interpreted mode stalls at 3,000+ nodes).
> - **Do not touch `Foundation/Meta.lean`** unless strictly necessary — all 530 modules import it, forcing a full ~20-minute rebuild.
> - **Always commit `Foundation.lean` before `./foundationctl render`**, which verifies `Foundation.lean` against `HEAD`.

---

## 5. Non-Negotiable Epistemic & Repo Rules

1. **Directive #0 — Symmetric selection budgets & strongest nulls ([`AGENT.md`](AGENT.md) §0):** Never tune a mechanism while holding its control untuned. State every arm's selection budget before running, name and run the strongest plausible null, and preserve negative results, nulls, and refutations on equal footing with positives.
2. **Verify before asserting ([`AGENT.md`](AGENT.md) §5):** Confirm a file exists and read the actual artifact/data before citing paths, numbers, or claims. Never round `FRONTIER`, `EMPIRICAL`, or `IMPORTED` up to `PROVEN`.
3. **Never delete experiments, raw data, or historical archives:** Keep all experiment scripts, raw receipts, negative custody logs, and historical files intact for traceability.
4. **Zero local-path leaks:** Never commit absolute workstation or home-directory paths into tracked code, docs, or JSON artifacts; always use repository-relative paths.
5. **Known errata & retired mechanisms (`Tier D`) — inherit, never repeat ([`docs/ERRATA_2026-07-09.md`](docs/ERRATA_2026-07-09.md), [`experiments/lattice_physics/README.md`](experiments/lattice_physics/README.md)):**
   - $R_0(2/\pi) = 0.30320246$, **not** `0.2975`.
   - `K_BKT = 2/π` is **`IMPORTED` / `.assumed`** (Kosterlitz marginality), **not** an autonomous CLR attractor; legacy `1/137.036` scalar-BKT derivation (`EXP-LP-033/034/035`), `[H-STIFF]`, rigid `334 fm` / `3D×1D` / fixed periodic 4D crystal gravity (`A_4/B_4/F_4`, `EXP-LP-037/042/043`), SPARC soliton EOS & `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′ (`EXP-LP-040/042`), and classical local hidden-variable Bell models (Modules 36 & 40) are **retired (`Tier D`)**.
   - **Nov 2025 `CGAT` (`Melt=0.33`, hardcoded `[0.72, 0.85]`) is RETIRED** — use zero-free-parameter `Spine.clr` + `Coherence Capital` (or smooth $C^1$ Stuart–Landau poise in Living Mind).
   - `T = 0` Equilibrium Propagation is Scellier–Bengio; our kernel-certified identity (`FiniteTempEP.lean`) is **finite-$T$ Gibbs EP** (conditional on Gibbs settling, not runtime conformance).
   - Separate the three rails and four physics tiers: (i) formal finite-$T$ EP / CLR math, (ii) Resonant Organism / Living Mind empirical capability, and (iii) 3D/4D lattice physics & emergent gravity (Candidate Framework, keeping **Tier A** metamaterials, **Tier B** real astrophysical data, **Tier C** speculative vacuum nulls, and **Tier D** retired paths strictly separated). Evidence for one never grants credit to another.
6. **Root archive files:** [`STATE.md`](STATE.md) (July 2026 snapshot) and [`SCAFFOLD_STATUS.md`](SCAFFOLD_STATUS.md) (June 2026 honesty ledger) remain in the repository root because `program/` references them. Read them strictly as historical archives, never as live status.

---

## 6. Key Reading Links

- **Overview & Direction:** [`README.md`](README.md) · [`VISION.md`](VISION.md) · [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) · [`STEWARDSHIP.md`](STEWARDSHIP.md)
- **Governance & Judgment:** [`AGENT.md`](AGENT.md) · [`LIVING_MIND.md`](LIVING_MIND.md) · [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`docs/HANDOFF_JUDGMENT_2026-07-06.md`](docs/HANDOFF_JUDGMENT_2026-07-06.md)
- **Indexes:** [`experiments/README.md`](experiments/README.md) · [`docs/INDEX.md`](docs/INDEX.md) · [`docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md)
