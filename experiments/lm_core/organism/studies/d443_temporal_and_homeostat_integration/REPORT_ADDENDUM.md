# Stage S10-B-v1 (`d443_temporal_and_homeostat_integration`) — Dual-Family Adversarial Audit Addendum

**OFFICIAL STATUS: `REJECTED / DIAGNOSTIC-ONLY (0/4 CONFIRMATORY CREDIT)`**

- **Audit Date:** 2026-12-03
- **Audited Commits:** Commit 1 pre-fresh lock `eeb38de0b` (`11/11` SHA-256 verified) | Commit 2 sealed fresh `n = 20` `21a2a7cd8`
- **External Referee (Family A — Claude Opus 5.5 `[1m]` `xhigh`):** **`MAJOR_REVISIONS` (`1B / 7M / 7m`)** — verbatim archive in [`reviews/opus_r1_review.md`](reviews/opus_r1_review.md)
- **Internal Referee (Family B — Cold-Start Live-Probing Neon `xhigh`):** **`MAJOR_REVISIONS` (`2B / 2M / 4m`)** — verbatim archive in [`reviews/neon_r1_review.md`](reviews/neon_r1_review.md)
- **Custody Rule:** Under the Dual-Family protocol, unanimous `MAJOR_REVISIONS` with verified physical-causality blockers (`B1`/`B2`) yields **0/4 confirmatory credit**. Zero locked code files or sealed fresh artifacts (`results_d443.json`, `audit_extract.json`, `REPORT.md`, `artifacts/py_pyo_parity.json`) have been edited; `run_d443.py --verify-lock` remains `11/11` intact.

---

## 1. Custody, Hygiene & Genuine Findings That Passed Cleanly

Both referees independently confirmed clean cryptographic custody and partial mathematical survival:
- `11/11` `PREREG_LOCK.json` files verified; Commit 1 contained `0` fresh files and Commit 2 added strictly the `4` fresh files.
- `0` bare `assert`s, `0` forbidden imports, `0` forbidden AST symbols (`argmax..solve` incl. `eigh`/`svd`/`qr`) and `0` `"argmax"` strings in `d443_body.py`; live `sys.setprofile` tracing full seed execution showed `0` runtime `pickle`/banned calls; seed disjointness clean across `43` prior stages.
- Bit-exact `python3 == python3 -O == results_d443.json`, bit-exact `2^20` DP Wilcoxon + Holm + BH-FDR + t-CIs, bit-exact dev grid reproduction (`selection_sha256 = 51e7c24efb0c...`), and exact EP & BPTT FD gradchecks (`cos = 1.000000000`, training-regime `>= 0.9999`).
- **Surviving diagnostic signals:** No un-gated trace caught `CommitSlot` on `TH-1` (`0.9994` vs. strengthened un-decayed sum `0.707` and reward-baseline EMA `0.734`), and `TH-3`'s 3-regime static `(T, h_bar)` trade-off impossibility survived a dense `272`-point static sweep (`<= 0.546`) and per-seed oracle static (`<= 0.604`).

---

## 2. Unanimous Dual-Family Blockers & Majors Refuting Confirmatory Credit

1. **Opus `B1` / Neon `B2` (`TH-4` Scripted Drift & Non-Causal Retention):** `AlwaysHot` erosion (`S6` & Gate 8 `hotDrop`) came from an external scripted branch on `mean T >= 0.35` outside Hot phases (`d443_probes.py:1185-1192`), NOT from oscillator equations; disabling that rule collapsed `S6` from `+0.6937` to **`+0.0000` (`0/20/0`)** and failed Gate 8. Likewise, `AbruptReset_NoHomeostat_Null` collapsed solely via a hardcoded `if arm == "AbruptReset_NoHomeostat_Null":` overwrite loop (`lines 1168-1175`), while truly disabling `smooth_damped_hbar_step` or `apply_answer_homeostasis_cap` yielded `0.000000` delta, and Day-2 writes went into free unscored slots with zero Day-1 interference.
2. **Opus `M5` / Neon `B1` (100% Inert `SO(64)` Wire):** `z_work` and `z_in_state` were write-only dead state never read by any scored output; zeroing `wire.q_in = 0` or setting `wire.q_in = I` reproduced `TH-1` and `TH-4` outputs bit-for-bit (`0.000000` delta).
3. **Opus `M1` & `M2` (`TH-1` Norm-Salience Shortcut & `TrueEMA` Grid Edge):** The cue/distractor norm gap (`d' = 6.6`) let a threshold-free `‖x‖^8`-weighted trace (no slot, no `θ`) score `1.000` vs. `0.9994`, while equal-norm cues/distractors dropped `CommitSlot` to `0.3455` (below `TrueEMA` `0.381`). `TrueEMA` hit its `ρ = 0.999` grid edge (extended un-decayed sum + baseline reached `0.734`).
4. **Opus `M3` / Neon `M2` (`TH-2` Working-Memory Confound & Inert `R_bind_so8`):** Giving EMA-credit the same gated working-memory latch scored `0.926` vs. `0.9325` (`~98%` of the gap was working-memory gating rather than credit assignment), and `R_bind_so8 = I` scored `0.9156` vs. `0.9141` (non-Abelian order-sensitivity untested).
5. **Opus `M4` (`TH-3` Planted Initial Phases):** `Cold` trials started with `N(0, 0.16)` phases while `Critical`/`Hot` started uniform; swapping synchronized initial phases into `Critical` caused `Endogenous` to misclassify `120/120` as `Cold` (`0.000` vs. oracle `1.000`).
6. **Opus `M7` (Gate Honesty):** 5 of 8 empirical gates contained construction-guaranteed clauses (scripted `AbruptReset`, `OneStep`/`OpenLoop` XOR inability, generator `d'=6.6` precision/recall, planted-phase regimes).

---

## 3. Mandatory Physical-Causality Requirements for Successor Integration Studies

Every successor integration study (`d444+`) must pass **5 mandatory pre-lock causality kill-tests on dev**:
1. **Zero scripted arm/regime/drift branches** inside physics or memory updates (all erosion/interference emerges purely from thermal noise inside the actual ODE/EP equations).
2. **Causal `SO(64)` wire kill-test:** zeroing/freezing `wire.q_in = I` MUST drop scored accuracy by `>= 25 pp`.
3. **Identical initial conditions** (uniform `[-π, π]` phases across all regimes in `HOMEOSTAT`, so `(R_probe, nov)` emerges strictly from steady vs. ambiguous vs. novel sensory stream dynamics!).
4. **Equal-norm (`‖x_cue‖ == ‖x_dist‖ == 1.0`) endogenous resonance gating + `2×2` (`WorkingMemory × Credit`) factorial + `ρ = 1.0`/baseline `TrueEMA` comparator** in `TEMPORAL`.
5. **Strict falsifiability** of every `empirical_gate` (all construction/analytic checks strictly in `unit_checks`).
