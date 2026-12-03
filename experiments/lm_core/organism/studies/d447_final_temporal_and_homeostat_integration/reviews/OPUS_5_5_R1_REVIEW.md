# d447 referee report (Stage S10-B3): REJECT, 3 Blockers / 3 Majors / 8 Minors

The custody, determinism and statistics are clean and I reproduced all of them. The rejection is about attribution. For each of the three mechanisms d447 credits, a simpler comparator matched it on the 20 fresh seeds:

- **PacemakerCycle latch (FTH-1):** a literal `t==0` mask gives identical results.
- **Non-Abelian wire (FTH-2, FTH-4):** a strictly commuting wire that uses the clock's two beats closes the gap.
- **Endogenous sensing (FTH-3, FTH-4):** a stateless input feature, or an open-loop schedule with the correct phase order, ties the selector.

Nothing in the repo was modified; every probe ran in memory.

## 0. Custody, determinism and statistics: all pass

- **Commits:** HEAD is `bac8d157`. Commit 2 adds exactly the 4 fresh files (`REPORT.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d447.json`). The lock commit `c0130523` adds the 12 code and dev files. The worktree is clean.
- **Lock:** `--verify-lock` returns `verified: true, 11/11`, `selection_sha256 = 487222…`, `lock_sha256 = 0d4e60…`.
- **Live re-run of seed 44730:** `python3` and `python3 -O` both hash to `c276d606…`. All 8 contrasts match the sealed row exactly. The full-row hash differs only because the pooled run stored `body_unit_checks = None`.
- **Statistics:** I recomputed everything independently, including brute-force enumeration of all 2^20 sign patterns.
  - Each contrast is 20/0/0, two-sided `p = 1.907e-06`.
  - Holm-adjusted: `7.63e-06` ×4. BH: `1.91e-06` ×4.
  - Max primary–secondary `|r| = 0.618`.
  - All of this matches `REPORT.md`.
- **Seed disjointness:** clean. The six grep hits for 44711–44730 in other studies are float substrings such as `0.44725`, not seeds.

## 1. Blockers

### B1 — FTH-1: the PacemakerCycle latch is exactly a `t==0` mask

- **Why it is input-blind:** the gate reads only `s_drv = ||x_t||²` (`d447_body.py:546-549`). Every input has unit norm, so `s_drv ≡ 1` and the gate depends only on tick count since the episode reset.
- **The unit check already says so:** `d447_body.py:1145` requires gate ≥ 0.99 at t=0 and ≤ 0.01 afterwards on *random* inputs. The reported "prec/rec/F1 = 1.000" (`REPORT.md:41`) restates that check; it is not a finding.
- **Probe, input-independence:** the gate on a pure-noise stream and on a constant-cue stream differs by exactly `0.0` at every tick.
- **Probe, replace the latch with a literal mask** (`gate = 1[r_latch == 0]`) on fresh seeds 44711–44716: CommitSlot accuracy changes by `Δ = 0.0000` on every seed (e.g. 0.9972/0.9972, 0.9389/0.9389).
- **The real asymmetry is knowledge of the decision tick:**
  - The cue is always at t=0 (`d447_probes.py:236`) and the action is hard-coded at `t == 0` (`:328-329`). `BPTT_Oracle_Ref` also gets `t_decision=0` (`:376`).
  - Inputs are i.i.d. across ticks, so no time-blind arm can locate t=0. The best baselines are TrueEMA (wins 9 of 20 seeds) and SubspacePow8 (11 of 20).
  - A fair comparator — any eligibility trace reset at the commit tick — *is* CommitSlot.
- **What FTH-1 and S1 actually measure:** REINFORCE with correct action-tick eligibility vs time-blurred eligibility. That comparison favours CommitSlot by construction and says nothing about a PacemakerCycle.

### B2 — FTH-2 and FTH-4: non-Abelian necessity is falsified

- **The locked Abelian arm cannot represent order, by algebra:**
  - FTH-2: `||z_AB − z_BA|| = 3.9e-15`.
  - FTH-4: `||k_AB − k_BA|| ≈ 1.5e-15`, so the two keys are duplicates. That fixes Abelian sequence recall at 0 and Day-1 retention at 0.5 by construction.
  - The arm also throws away the clock's beat identity: the body computes `w1` and `w2` separately (`d447_body.py:581-582`), then collapses them to `g_wire = w1 + w2` (`:583`).
- **Probe, beat-tagged commuting torus wire:**
  - Construction: shared frame `U_0`, with a different angle map on beat 2. It is strictly commuting: `||[R1(A), R2(B)]||_F = 6.8e-15` with `||R − I|| = 8.16`.
  - Tuning: same η grid on dev seeds 44701–44705 (dev score 0.952 vs the locked GatedWire's 0.968).

| 20 fresh seeds | All-4 accuracy | AB/BA accuracy | FTH-4 joint score | FTH-4 sequence recall |
|---|---:|---:|---:|---:|
| `GatedWire` / Endogenous, non-Abelian (locked) | 0.9659 | 0.9597 | 0.9618 | 0.9833 |
| **Beat-tagged torus, Abelian (probe)** | **0.9472** | **0.9572** | **0.9604** | **0.9625** |
| `AbelianNonIdWire` (locked) | 0.6775 | 0.4731 | 0.7132 | 0.0000 |

- **Effect on the claims:**
  - S2 margin drops from +0.487 to **+0.0025** (W/T/L 11/5/4).
  - The FTH-2 margin vs the Abelian comparator drops from +0.288 to **+0.019** (12/2/6).
  - FTH-4 vs Abelian drops from +0.249 to **+0.0014** (6/11/3).
  - The gate conditions `vs_abelian ≥ 0.15` and `abba ≥ 0.30` would fail.
  - I also tried a beat-tagged *additive* slot memory. It scored lower (0.651), so the clock's beat identity alone is not enough. The random rotation feature map is doing work too, but non-commutativity is not what that work depends on.

### B3 — FTH-3 and FTH-4: endogenous closed-loop sensing adds nothing

- **FTH-3, stateless selector probe:**
  - Feature: the top-1 cosine between one raw probe sample and the stored keys, with no oscillator settling (centroids 0.710 / 0.932 / 0.999).
  - Label-free 1D 3-means on dev gives 100% purity: counts by regime are 120/0/0, 0/120/0, 0/0/120.
  - The same unlabeled plateau-medoid calibration returns the **identical** three points: (0, 0.46), (0, 0.85), (0.9, 0.8).
  - Fresh joint score: **stateless 0.9738 vs Endogenous 0.9735**. Endogenous wins 0 seeds (W/T/L 0/19/1).
  - The regimes are separable from x against the bank without any dynamics (`d447_probes.py:910-948`). The `(R_probe, nov)` settle is genuinely dynamical but contributes nothing.
- **FTH-4, correct-phase open-loop probe:**
  - The phase schedule `(Cold, Seq, Hot, Cold)×2` is fixed and the same for every seed (`:1292`). The locked open-loop null is deliberately shifted by one phase (`:1642`).
  - With the phases in the correct order and no sensing: **0.9639 vs Endogenous 0.9618** (W/T/L 0/16/4).
  - I asked for the wrong-phase null in d445 (M5). It is a valid null, but it does not show that closed-loop sensing is needed; the correct-phase schedule shows it isn't.
- **What survives:** static is genuinely incapable. A 440-point fine-grid per-seed oracle static (T 0–1.4, h̄ 0.2–0.96) tops out at 0.5917 and 0.6083. So "an adaptive operating point beats any single static point" holds; "endogenous dynamical C4" does not.

## 2. Majors

- **M1 — FTH-2 clock period is set by the harness from the task.** `omega_pm = 2π/t_c2` (`d447_probes.py:576, 640`), so the beats land exactly at t=0 and t=7. Nothing entrains the "intrinsic period", and there is no jittered-spacing test. Both TEMPORAL rungs therefore run on oracle timing.
- **M2 — The "zero tautologies" gate label is wrong** (`run_d447.py:93`). These components are guaranteed by construction:
  - G1: latch ≡ mask.
  - G2 `abba`, S2, G8 `seq_abba`: Abelian is algebraically order-blind or has duplicate keys; Abelian Day-1 = 0.5.
  - S3: the static minimum cell is structurally 0.0 (Cold), so S3 just equals Endogenous's worst cell.
  - G7's "closed_loop" category is tested only against the mis-phased null.
- **M3 — S4's mechanism is mislabelled.** "Langevin key drift" (`d447_body.py:1029-1030`) is contradicted by measurement on seeds 44711–44714:
  - AlwaysHot's mature Day-1 keys keep cos ≥ **0.999**; Endogenous drifts more (0.989).
  - Every Day-1 failure is an immature slot cloning a sequence-slot concept (6–10 clones per seed). Both light up and fail the exactly-one-lit rule (`d447_probes.py:1582`).
  - The dynamics are real, not a scripted loop. But this is over-imprinting causing retrieval ambiguity, not erosion of stored content.

## 3. Minors

- **m1 — Branch audit has coverage holes** (`check_seed_disjointness.py:203-222`). It only scans `ast.If` and only `>=` comparisons, so these get through:
  - an arm-mode `IfExp` in the body (`d447_body.py:298`, `wire_mode=="abelian"`);
  - `if t_val > 0.0` temperature branches (`:871`, `:988`). These are numerically benign.
  - `_run_fth4_arm` itself does have 0 `if`s; arm differences enter only through `policy_fn` closures and `wire_mode`.
- **m2 —** `policy_fn` receives the phase index `p_idx` for every arm (`:1462`). Endogenous ignores it (verified); remove it from the Endogenous interface anyway.
- **m3 —** Hot's initial amplitudes are regime-specific across all oscillators: background 0.03 vs 0.14 (`:939-940`), not just the stale attractor.
- **m4 —** "ZERO regime labels" is overstated: the calibration reward is the regime-specific scorer (`:1847`).
- **m5 —** `AnswerHomeostasis` is not load-bearing: NoCap 0.9622 vs capped 0.9618.
- **m6 —** The "SO(64) rotation-invariance" check passes trivially because the gate reads only `||x||² ≡ 1`.
- **m7 —** `EMAWM_GatedCredit` uses an ungated working memory, so same-distribution distractors overwrite it. It is a strawman "pure WM" comparator.
- **m8 —** The FTH-4 evaluation point is Endogenous's own Crit cluster point. It is applied uniformly to all arms, but it comes from Endogenous's calibration.

## 4. What each rung can claim

| Rung | Survives (scoped) | Not established |
|---|---|---|
| FTH-1 | Local EP eligibility latched at the decision tick ≈ the BPTT ceiling (0.969) and beats time-blind EMA up to L=32, given oracle decision timing | Any PacemakerCycle / TEMPORAL-1/2 onset-detection credit |
| FTH-2 | A clock-gated, cue-driven 2-hop rotation wire with gated credit solves the 2×2 order task (0.966) | Non-Abelian / S₃ necessity; a learned or intrinsic clock |
| FTH-3 | Regime-adaptive operating points beat every static point (oracle ≤ 0.61), with zero-retune transfer to M=256 and robustness to the phase swap | "Endogenous dynamical (R_probe, nov)" sensing beyond a stateless familiarity readout |
| FTH-4 | Phase-appropriate operating points give a strong two-cycle life (utility 0.92 / Day-1 1.00 / Day-2 0.97) vs static and always-hot | Closed-loop necessity; non-Abelian necessity; Langevin erosion as the S4 mechanism |

## 5. Cures required before resubmitting

- **Pre-register the new comparators:**
  - `LiteralT0Mask_EP` and `CommitTickEMA` (FTH-1);
  - `BeatTaggedTorus_Abelian` and `AdditiveSlotWM` (FTH-2/4);
  - `StatelessFamiliarity_Selector` (FTH-3/4);
  - `OpenLoop_CorrectPhase_DevFit` (FTH-4).
- **Redesign the tasks so the mechanisms are actually needed:**
  - FTH-1: variable cue onset that must be detected from the input's content.
  - FTH-2/4: jittered cue spacing, with a clock period that is entrained rather than set by the harness.
  - FTH-3: regimes with matched input–bank similarity profiles, so the regime is visible only in internal state.
  - FTH-4: randomized, hidden phase schedules.
- **Fix the paperwork:** reclassify the gates listed in M2, and rename S4 to describe over-imprinting.
