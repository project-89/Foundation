---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-005b-review-001
version: 1.1.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-005b-001
    relationship: audits
child_docs: []
related_docs:
  - doc_id: coherence-bridge-005-review-001
    relationship: extends

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-005B, adversarial audit, higher-statistics confirmation, Philox disjointness, Astra]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Record Astra R1 GO (0 P0, 0 P1) pre-run audit and resolution of four non-blocking P2 documentation notes prior to pre-run commit lock.
---

# CB-005B Pre-Run Review Log

## Inherited CB-005 Sign-Off

CB-005B imports the complete physics engine, Lean 4 formal proofs, builders, ledger checks, Holm-Bonferroni scorer, and `G1–G4`/`G6–G9` pre-admission gate thresholds directly and unmodified from CB-005 (`LOCK_HEAD = e9f560637043f7af15f7a9ee115d54dbd2e73c07`, which received unconditional Astra R3 `GO: 0 P0, 0 P1`), with one explicitly preregistered float64 numerical floor on `G5` reflection parity (`< 1e-9`).

## Delta Audited for CB-005B

1. Fresh disjoint Philox-4x32-10 namespace `0xCB5B` (`736` unique per-block confirmatory keys across Stages `1–4` + `1` key in Stage `0` + `8` keys in Stage `5` = `745` production keys; rehearsal strictly disjoint on Stages `90–95`, `101` keys, zero intersection with production or `0xCB05`).
2. Higher-statistics thermal schedules targeting CB-005's two single-block MC sampling scatter gates (`G3`: `1,440` near / `480` far snapshots/block + `8` static validation runs; `G4`: `M = 10` independent matched-Philox Pillar-1 sub-chains at `n_eq = 160, n_prod = 128` with conservative worst-case `max`/`min` error & `min_K` aggregation and ensemble-mean half-window stationarity; Pillar 2A: `M = 2` realizations × `2 × 2` Cartesian phases).
3. Zero changes to `RecoilBalance.lean`, `recoil_engine.py`, `recoil_calib.py`, `recoil_controls.py`, `recoil_ledger.py`, `recoil_score.py`, or `recoil_study.py`.
4. Pre-run disjoint stage `90–95` 2-block rehearsal (`812.3s`, projected `~24.5 min` for 16 blocks across 8 workers) passed `G1–G4` and `G6–G9` cleanly (`val_iso = 4.63% / 4.30%`, `val_ani = 0.51% / 0.49%`, `static = 6.09%`, `stat_mis = 7.85% / 1.27%`, `10/10` positive margins on both blocks), while revealing that `G5`'s `1e-10` reflection-parity ceiling sat inside IEEE-754 float64 13,824-site centroid subtraction roundoff (`dyB` abs diff `9.3e-15` ÷ `7.63e-5` = `1.22e-10`; `dPA`/`dPB` rel err `4.82e-13` / `8.91e-13`). Preregistered `G5` reflection-parity floor cleanly set to `< 1e-9` in `evaluate_gates_confirm` (delegating `G1–G4, G6–G9` identically to `recoil_study.evaluate_gates`).

## Astra Pre-Run R1 Audit (`GO — 0 P0, 0 P1`)

- **Disposition:** **`GO — proceed to the pre-run lock` (`0 P0`, `0 P1`, `4` non-blocking `P2` documentation/interpretation notes; no additional review round warranted).**
- **Audited pre-edit bundle SHA-256:** `9614b1f92e2f387f2d7633f4cf6fa2ee64c9bfa9312a09dfb886f916f2f5467d` (independently verified against `bundle()`).
- **Verified checks:** CB-005 invariance (`7/7` inherited files untouched), bundle seal (`12/12` files), exhaustive Philox key disjointness (`745` production vs `101` rehearsal vs `0xCB05`, zero overlap), Pillar 1 & Pillar 2A linear averaging with conservative worst-case safety extrema and all `640` live probe trajectories/block exercised, `G4` ensemble-mean half-window stationarity, `G5` strict `< 1e-9` boundary (~`7.63e-14` absolute centroid allowance), direct delegation of `G1–G4/G6–G9/H1–H10`, and deterministic replay readiness.
- **Resolution of non-blocking `P2` notes prior to lock:**
  1. *Randomness terminology:* Clarified in `cb-005b.md` that deterministic `G1` unit-test fixtures reuse fixed NumPy seed `505` (matching CB-005), while every Monte Carlo stream uses `0xCB5B` Philox keys.
  2. *Stationarity interpretation:* Clarified in `cb-005b.md` (and preserved in final reporting) that `G4` measures ensemble-mean half-window bowl stability across the `M = 10` independent sub-chains while individual single-chain fluctuations are archived transparently in `per_subchain_stat_mis`.
  3. *Documentation consistency:* Aligned introductory wording across `cb-005b.md`, `recoil_confirm_study.py` docstring, and `review-005b.md` to explicitly note the preregistered `G5 < 1e-9` float64 exception alongside zero changes to all physics, scoring, and `G1–G4/G6–G9/H1–H10` thresholds.
  4. *Numerical floor:* Confirmed `1.221e-10` relative (`9.3e-15` absolute) vs `< 1e-9` (`~7.63e-14` absolute) is a defensible float64 allowance.
