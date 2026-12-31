# `experiments/` — Empirical Research Tracks in Foundation

The studies here range from short exploratory probes to preregistered tests
with independent audits. Start with a [research question](../README.md#explore-the-experiments)
or search for a study below. Check its controls and verdict before citing it.
Preserve scripts, raw evidence and rejected runs.

For agent onboarding, read [AGENTS.md](../AGENTS.md) and the
[operating protocol](../docs/governance/AGENT.md). For Living Mind work, follow
the [research agent guide](lm_core/RESEARCH_AGENT_GUIDE.md).

## Search the registry

The [experiment registry](registry.json) maps research tracks to their guides,
ledgers and source files. Run the [read-only search](../scripts/experiments.py)
from the Foundation root with Python and Git. Results are JSON.

```bash
python3 -I -S scripts/experiments.py
python3 -I -S scripts/experiments.py --search EXP-LP-099
python3 -I -S scripts/experiments.py --track organism --search d313
python3 -I -S scripts/experiments.py --track living-mind --search SH06_FULL_RIG_TERMINAL_CORRECTION_AND_PROVISIONING_001
python3 -I -S scripts/experiments.py --track shannon --files
```

- Search matches tracked paths, legacy aliases, Markdown guide lines and Living Mind
  manifest questions, display IDs and claim IDs. Case, punctuation and spaces are
  ignored. Each guide shows up to five matching line numbers. Use `--limit 0`
  for all matching files. Open the linked sources to check the context.
- Counts include supporting files. Multiple protocols or files can describe one
  study. A manifest may describe a proposal. Only the original ledger, raw evidence
  and review establish what happened. Follow the registry's `authority` links.
- The scope is the current tracked experiment tree. Search does not read arbitrary
  raw payloads, run stored commands or sweep history. Check the
  [Living Mind prior-art protocol](lm_core/RESEARCH_AGENT_GUIDE.md) before registering.
- To add a track, give it a unique `id`, a `title`, a repository-relative `root`
  and `read` paths. Add `aliases` for historical filenames as needed. The most
  specific root owns each tracked path under this directory, excluding this guide
  and the registry. New files within an existing root appear once staged.
  Run `python3 -I -S scripts/experiments.py --check` to validate coverage and links.

## 1. Historical track overview

The ranges and milestones below describe an earlier snapshot. Use the registry
above and the source ledgers to find later studies and corrections.

### 1.1 Resonant Organism & Living Mind (`lm_core/organism/` & `lm_core/`)

The primary cognitive-substrate track testing continuous Stuart–Landau oscillators
learning from reward alone, plus the modular Living Mind bench and unified frontier
studies (`DESIGN 11.1`–`11.440`, `d264`–`d463`).

| Location | Contents & Role | Entry Point |
|---|---|---|
| [`lm_core/organism/`](lm_core/organism/) | Readable Resonant Organism (`body.py`, `dynamics.py`, `organism.py`), Gate battery, 64-oscillator pacemaker, `fast_lattice/` prototype, `d402_mute_home_partB` confirmatory `PASS`, and Embodied/Unified Frontier studies (`d411`–`d463`, including `d463` `LANGUAGE-3: PASS` and immutable `0`-credit negative custody on rejected stages). | [`lm_core/organism/README.md`](lm_core/organism/README.md) · [`RESULTS.md`](lm_core/organism/RESULTS.md) · [`LEDGER.md`](lm_core/organism/LEDGER.md) |
| [`lm_core/nursery_gate_v0/`](lm_core/nursery_gate_v0/) | Frozen historical `v15` baseline (`v15/`), [`RESONANT_ORGANISM.md`](lm_core/nursery_gate_v0/v15/RESONANT_ORGANISM.md), and the complete chronological lab record [`DESIGN.md`](lm_core/nursery_gate_v0/v15/DESIGN.md). | [`lm_core/nursery_gate_v0/v15/DESIGN.md`](lm_core/nursery_gate_v0/v15/DESIGN.md) |
| [`lm_core/`](lm_core/) | Modular Living Mind rig (`rig.py`, `adapters/`, `tests/`), `researchctl` manifests & hypotheses (`hypotheses/`, `research_manifests/`), `command_center/`, `formalization/`, `reconciliation/`, `substrate_hybrid/`, `theory/driven_lattice/`, and `ssc/`. | [`lm_core/README.md`](lm_core/README.md) · [`lm_core/RESEARCH_AGENT_GUIDE.md`](lm_core/RESEARCH_AGENT_GUIDE.md) · [`../docs/research/LIVING_MIND.md`](../docs/research/LIVING_MIND.md) |

### 1.2 3D/4D Lattice Physics & Emergent Quantum Gravity (`lattice_physics/`)

**Status: Candidate Framework, NOT "Solved Quantum Gravity."** Computational physics
companion to causal Minkowski Modules `28, 29A` (Rung 0) and the Rung-2 physics
& Mother-Primitive bridge tower (Modules `29B, 32–47`, all Referee `PASS`, `0 → 11`
`.rooted` bridges via Modules 46–47), anchored strictly in zero-free-parameter
`MotherPrimitive` + `Spine.clr` (`CLR`) + `Coherence Capital` + the Living Dynamic
Vacuum (**Nov 2025 `CGAT` controller is RETIRED**).

- **Suite inventory (`EXP-LP-001`–`045`):** 4 core engines (`diamond_lattice.py`, `inertial_clr_engine.py`, `su2_gauge_engine.py`, `su2_adjoint_skyrme_engine.py`) + `verify_lean_correspondence.py`, tracked JSON receipts in `results/kz_pilot_2026-12-01/`, 53 figures (`fig1`–`fig53`, locally cached), 4 watertight 3D-printable `.STL` Zero-Kleinman analog-GR acoustic metamaterial models (`EXP-LP-025`), and 3 zero-CDN interactive viewers (`webgpu_cosmos/`, `webgpu_universe/`, `metamaterial_viewer/`).
- **Strict Tier separation:**
  - **Tier A (Classical Wave / Metamaterial Hardware):** `EXP-LP-025` Zero-Kleinman NN+NNN 3D-printable `.STL` analog-GR acoustic metamaterials + BOM ([`../docs/PHASE3_ZERO_KLEINMAN_ANALOG_GR_HARDWARE_SPEC_2026-12-03.md`](../docs/PHASE3_ZERO_KLEINMAN_ANALOG_GR_HARDWARE_SPEC_2026-12-03.md)).
  - **Tier B (Real Open-Access Astrophysical Data):** DESI DR2 + SN/lensing $F(K)R$ cosmology (`EXP-LP-023b–e`), `E=12, N=0` cosmic birefringence + LiteBIRD `0.61–0.63` & LHAASO (`EXP-LP-031/039`), LIGO/GWOSC O1–O4 ringdown & `11.8%` Boltzmann echo window (`EXP-LP-024/026/026b/027A/032`), and 175-galaxy SPARC RAR audit (`EXP-LP-030/038`).
  - **Tier C (Speculative Vacuum-Coupling Null Tests):** strict blind, equal-heat, equal-power null protocols only.
  - **Tier D (Explicitly Retired Ledger — preserved permanently):** legacy `1/137.036` scalar-BKT derivation (`EXP-LP-033/034/035`), `[H-STIFF]`, rigid `334 fm` / `3D×1D` / fixed periodic 4D crystal gravity (`A_4/B_4/F_4` `5–34%` graviton birefringence, `EXP-LP-037/042/043`), SPARC soliton EOS & `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′ (`EXP-LP-040/042`), and classical local hidden-variable Bell models (Modules 36 & 40).
- **Large local caches:** raw GWOSC/LIGO/cosmology/SPARC data caches, `.STL` binaries, `.npz` field dumps, and `.png` renders stay preserved on disk and are ignored in [`../.gitignore`](../.gitignore) so `git status` stays clean without ever deleting data.
- **Entry points:** [`lattice_physics/README.md`](lattice_physics/README.md), [`../docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md`](../docs/COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md), and [`../docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md`](../docs/MOTHER_PRIMITIVES_PARADIGM_AND_RECENT_LEDGER_2026-12-04.md).

---

## 2. Specialized & Historical Tracks (Preserved for Audit & Traceability)

| Directory / File | Contents & Status | Notes / Documentation |
|---|---|---|
| [`lm_core/theory/driven_lattice/`](lm_core/theory/driven_lattice/) | Exploratory driven-lattice / non-equilibrium negentropy probes (`2026-09-29`, creditless). | [`lm_core/theory/driven_lattice/README.md`](lm_core/theory/driven_lattice/README.md) |
| [`lm_core/formalization/`](lm_core/formalization/) | Formal-candidate checking tools, phase-51 infinite-volume invocation records, and reconciliation harnesses. | Controlled via `foundationctl` / [`../docs/research/LIVING_MIND.md`](../docs/research/LIVING_MIND.md) |
| [`lm_core/ssc/`](lm_core/ssc/) | Secondary substrate / `M_SERIES` development receipts & scripts (creditless dev custody). | Archived dev receipts |
| [`n2_strict_minima/`](n2_strict_minima/) | Exact-rational C9 strict-minimum instrument fixtures, `reject_*.json` mutation tests, and `countermodel_*.json` negative witnesses (instrument regression only; zero C9 feasibility credit). | [`n2_strict_minima/README.md`](n2_strict_minima/README.md) |
| [`ep_kuramoto/`](ep_kuramoto/) | Historical July 2026 Kuramoto Equilibrium Propagation, routing, readout, binding, and `2/π` probes (217 files, incl. the 9 routing negatives and `BINDING-SURVIVES-RESERVOIR` controls). | Preregs & errata in [`../docs/ERRATA_2026-07-09.md`](../docs/ERRATA_2026-07-09.md) & [`../docs/INDEX.md`](../docs/INDEX.md) |
| [`ep_vehicle/`](ep_vehicle/) | Historical July 2026 basin-credit, coherence-gate, critical-carry, and omega-vehicle experiments (24 files). | Summarized in [`../docs/archive/STATE.md`](../docs/archive/STATE.md) & [`../docs/governance/AGENT.md`](../docs/governance/AGENT.md) §1 |
| [`lm_hello/`](lm_hello/) | Historical July 2026 `LM-HELLO` v1–v4 gradcheck, calibration, and depth-grid runs & logs (56 files). | Referee reports in [`../docs/REFEREE_LM_HELLO_2026-07-18.md`](../docs/REFEREE_LM_HELLO_2026-07-18.md) & [`../docs/REFEREE_LM_HELLO_V3_2026-07-18.md`](../docs/REFEREE_LM_HELLO_V3_2026-07-18.md) |
| [`attention_correspondence/`](attention_correspondence/) | Exploratory July 2026 plausibility probe comparing one attention update against one Kuramoto coupling-relaxation step (`attention_correspondence_probe.py`). | Prereg in [`../docs/ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md`](../docs/ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md) |
| [`shannon_checks.py`](shannon_checks.py) | Standalone July 2026 numeric check of LT-64 / LT-67 / LT-68 Shannon/von Mises identities. | Survey in [`../docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md`](../docs/SHANNON_INFORMATION_SURVEY_2026-07-03.md) |

---

## 3. Standing Experimental Discipline

Before launching or modifying any experiment here:

1. **Symmetric selection budgets ([`../docs/governance/AGENT.md`](../docs/governance/AGENT.md) §0):** either both the proposed mechanism and its control get tuned on held-out data, or neither does; declare every arm's budget before running.
2. **Name and run the strongest plausible null:** treat clean visual/numeric results as a prompt to search for the missing null or confound.
3. **Never delete historical scripts, raw JSONs, or rejected runs:** failed preregistrations and `0`-credit rejections are first-class scientific custody.
4. **Keep local machine paths out of tracked files:** store repository-relative paths in configs, manifests, and reports (zero absolute workstation or home-directory path leaks).
5. **Distinguish verification from research:** standalone certificates live in [`../certs/`](../certs/) (no Rust engine dependency); formal proofs live in [`../Foundation/`](../Foundation/).

## Coherence Bridge & Oscillator Bench (`experiments/coherence_bridge/`)

- **Track ID:** `coherence-bridge` (`CB-001`–`CB-016`, 47 preregistered stages + dual-track Oscillator Bench `v4.0.3`)
- **Formal Companion Spine:** `Foundation/Rung4_Gravity_DynK/CoherenceBridge/` (67 Lean 4 modules: 24 `Core` + 43 `SlabControl`, `0 sorry`, standard axioms only)
- **Papers & Roadmap:** `papers/07h_living_coherence_bridge_and_active_control/` (Paper 07H, `CB-001`–`CB-011`), `papers/07i_living_gravity_frontier_cb012a_cb016/` (Paper 07I, `CB-012A`–`CB-016` + Bench `v4.0.3`), and `docs/REPULSIVE_GRAVITY_FRONTIER_BLUEPRINT_2026-12-20.md`.
