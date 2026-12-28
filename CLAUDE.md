# CLAUDE.md — Claude Code / Harness Entry Point

Read [`AGENTS.md`](AGENTS.md) first for the concise 1-page repository map, core paradigm (*"No AI, No Neural Networks, All Physics, Math & Geometry"*), active research tracks (`Foundation/`, `experiments/lm_core/organism/`, `experiments/lattice_physics/`), and live verification commands.

Then consult [`AGENT.md`](docs/governance/AGENT.md) for the full governance protocol, Directive #0 (symmetric selection budgets & strongest nulls), errata E1–E11, and control-plane rules.

## Authority & Quick Commands

Prose never overrides compiled or event-sourced machine records (`generated/registry.yaml`, `generated/program_status.md`, `program/`, and track lab ledgers).

```bash
./foundationctl check --strict
./foundationctl status
lake --no-cache build                    # one lake build at a time
lake --no-cache exe gen_views            # compiled native binary (avoid interpreted lean --run)
python3 experiments/lm_core/render_status.py --check
```

## Hard Guardrails

- **Zero-free-parameter canon:** anchor new work in `MotherPrimitive` + `Spine.clr` + `Coherence Capital` + Living Dynamic Vacuum (and smooth $C^1$ Stuart–Landau poise in Living Mind); the Nov 2025 `CGAT` controller (`Melt=0.33`, hardcoded `[0.72, 0.85]`) is **RETIRED**.
- **Honest epistemic separation:** emergent gravity is a **Candidate Framework**, not "Solved Quantum Gravity"; keep Tier A (metamaterials), Tier B (real astrophysical data), Tier C (speculative nulls), and Tier D (retired ledger) strictly separated.
- **Never delete** experiment scripts, raw data, JSON/NPZ/HDF5/STL receipts, figures, or negative-custody logs.
- **Zero local-path leaks:** never commit absolute workstation or home-directory paths into tracked code, docs, or JSON artifacts; use repo-relative paths.
- **Standalone git repo:** never stage `foundation/` from a parent workspace; commit `Foundation.lean` before running `./foundationctl render`.
- **Verify before asserting:** read files and data before citing paths, counts, or claims; preserve negatives and scope limits on equal footing with positives.
