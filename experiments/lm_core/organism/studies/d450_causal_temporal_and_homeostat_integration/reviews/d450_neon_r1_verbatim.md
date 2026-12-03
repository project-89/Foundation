# Senior Referee Forensic Audit (`Neon xhigh`) — Stage S10-B4 (`d450_causal_temporal_and_homeostat_integration`)

- **VERDICT:** **`MAJOR_REVISIONS`**
- **Counts:** **`1 Blocker / 1 Major / 4 Minors`** (`1B / 1M / 4m`)
- **Read-Only Audit Hygiene:** Verified `git status --short --ignored` clean and `0` `__pycache__` / `.pyc` files in the worktree before and after all live probes.

---

## Executive Summary
`d450` is **architecturally and forensically immaculate** on custody, cryptographic locking, `python3 == python3 -O` bit-exactness, exact `2^20` DP Wilcoxon/Holm/BH-FDR stats, AST/branch purity (`0` banned symbols in `d450_body.py`, `0` `If`/`IfExp`/`BoolOp`/`np.where` in `_run_cth4_arm`), and **`CTH-3` (`HOMEOSTAT-1/2`)** (which survived every hostile attack completely unscathed).

However, **live hostile probing uncovered 1 Blocker and 1 Major** that invalidate specific pre-registered empirical gates and headline attributions as currently locked:
1. **`B1` (Blocker — `CTH-2` & `CTH-4`):** `BeatTaggedTorus_Abelian`'s dev clock-period grid `cth2_beat_periods = (6.0, 8.0, 10.0, 12.0)` (`d450_probes.py:179`) is truncated far below the episode horizon (`cth2_t_max = 38`, `cth4_wire_stream_len = 28`), pinning the dev winner `P = 12.0` at the upper boundary. Without changing a single line of code, setting `P = 120..160` (still **100% strictly commuting Abelian**: `||[R1, R2]||_F = 6.755e-15`, `det = 1.000000000000`, AND strictly winning `DEV_SEEDS` `0.7267` vs `0.2750`!) raises `BeatTaggedTorus_Abelian` from `0.2583 -> 0.8294` (`n=10`, `0.8689` on `n=5`; Oracle Ridge `0.9889` at `P=160`) on `CTH-2` and from `0.6935 -> 0.9000` (`P=120`) / `0.9306` (`P=160`, margin `+0.0370`) on `CTH-4`, **breaking BOTH Empirical Gate 2 (`primary >= +0.15`, `vs_beat >= +0.20`, `s2_indep >= +0.20`) AND Empirical Gate 7 (`primary >= +0.12`, `vs_beat_torus >= +0.12`)**.
2. **`M1` (Major — `CTH-1`):** Because `_generate_cth1_variable_onset_stream` (`d450_probes.py:275-285`) enforces `forbid = {prev}` on all non-cue ticks, **`0 / 19,611`** non-decision ticks across 5 fresh seeds (`L = 32`) ever reach `s_coh > 0.01`. Consequently, the quintic Stuart-Landau bistable write-protected latch (`1 - occ`) is **never causally exercised** in `CTH-1` benchmark episodes: non-latched 2-tick resonance traces (`e <- rho * e + s_coh * phi_t`, `e <- (1-s_coh)*gamma*e + s_coh*phi_t`, and even threshold-free `max(<z_t, z_{t-1}>, 0)^8`) achieve **`0.9978–0.9983`** (`L32 = 1.0000`), tying `CommitSlot_ResonantLatch_EP` (`0.9992`).

---

## 1. Custody, Lock, Parity, Purity & Exact Stats — **PASS (`0` defects)**

- **Two-Commit Custody (`git log` & `git diff a855ded0e..HEAD`):**
  - Pre-fresh lock commit `a855ded0e0d59b604e67b518a8f4009052081c16` seals all 7 code files + 5 dev artifacts.
  - Fresh commit `b014ad03492907681e7a6b39b2f7ef5ca69fc8ac` touches **ONLY** the 4 fresh outputs: `REPORT.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d450.json`.
- **Cryptographic Lock (`run_d450.py --verify-lock`):** `verified: true`, `12/12`, `selection_sha256_verified: true`, `lock_sha256 = af7f99cedd2d27c16356c2e2ea6c9e91fd483c5496f84627dd168b13af58ee0a`.
- **Independent Fresh Seed `45030` Parity Re-Run (`python3 -I -B` vs `python3 -I -B -O` vs saved `results_d450.json`):**
  - `python3`    sha256: `80b6aa725db6a349a439c8c7e75a90ea4ed3b535a17e3af4cfee4d90b252c16a`
  - `python3 -O` sha256: `80b6aa725db6a349a439c8c7e75a90ea4ed3b535a17e3af4cfee4d90b252c16a`
  - Saved JSON   sha256: `80b6aa725db6a349a439c8c7e75a90ea4ed3b535a17e3af4cfee4d90b252c16a`
  - **Bit-exact 3-way match: `True`.**
- **Independent Exact `2^20` DP Wilcoxon + Holm + BH-FDR + Max `|r|` Recomputation (from `results_d450.json["per_seed"]`):**
  - `CTH-1 Primary`: mean `+0.321944`, `20/0/0`, `2/1048576 = 1.907349e-06`, Holm `7.629395e-06` (exact match).
  - `CTH-2 Primary`: mean `+0.411944`, `20/0/0`, `2/1048576 = 1.907349e-06`, Holm `7.629395e-06` (exact match).
  - `CTH-3 Primary`: mean `+0.655208`, `20/0/0`, `2/1048576 = 1.907349e-06`, Holm `7.629395e-06` (exact match).
  - `CTH-4 Primary`: mean `+0.256944`, `20/0/0`, `2/1048576 = 1.907349e-06`, Holm `7.629395e-06` (exact match).
  - `S1..S4 Secondary`: means `+0.482917`, `+0.688056`, `+0.650417`, `+0.879167`, all `20/0/0`, raw `p = 1.907349e-06`, BH `q = 1.907349e-06` (exact match).
  - Max Primary-Secondary `|r|`: `0.600077 < 0.80` (`CTH-1 Primary` vs `S1`, exact match).
- **Hostile AST & Purity Audit:**
  - `d450_body.py`: `0` banned hits (`argmax`/`argmin`/`argsort`/`sort`/`sorted`/`linalg`/`svd`/`eigh`/`eig`/`qr`/`cholesky`/`pinv`/`lstsq`/`solve`/`det`/`scipy`/`torch`/`jax`/`sklearn`/`pickle`). Manual audit of all 36 `If`/`IfExp`/`np.where` lines confirms `0` arm/regime/phase/temperature/`wire_mode` branches.
  - `_run_cth4_arm` (`d450_probes.py:1773-1892`): literal **`0` `ast.If`, `0` `ast.IfExp`, `0` `ast.BoolOp`, `0` `np.where`**, and `policy_fn` takes strictly `(R, nov)` (`0` `p_idx`).
- **Empirical Gate Falsifiability (`run_d450.py:97-106, 539-588`):** All `8` `empirical_gates` match `PREREG_LOCK.json` and enforce genuine behavioral thresholds, cleanly separated from all `17` deterministic `unit_checks`.

---

## 2. Detailed Findings (Exact Citations & Live Probe Outputs)

### BLOCKER `B1` — Boundary-Truncated `BeatTaggedTorus_Abelian` Period Grid Breaks `CTH-2` (`S2`, Gate 2) and `CTH-4` (Gate 7)
- **Locations:** `d450_probes.py:179` (`cth2_beat_periods = (6.0, 8.0, 10.0, 12.0)`), `d450_body.py:318-341, 628-650` (`transport_beat_torus_batch`, `phi_clk = float(tt) * omega_clk`), `d450_probes.py:907-911, 1606-1609, 2052-2053`, `artifacts/dev_selected_hyperparams.json:78-84`, `run_d450.py:99, 104`.
- **Root Cause:** `BeatTaggedTorus_Abelian` resets its external harmonic clock phase to `phi_clk(0) = 0` at `t = 0`. Restricting `beat_period` to `<= 12.0 << t_max = 38` forces rapid phase wrapping across jittered arrival times (`t_1 in 1..4`, gaps `3..9`), artificially collapsing the comparator to `0.2583` (`CTH-2`) and `0.6935` (`CTH-4`). Expanding `P` past the upper grid boundary (`P = 120..160 > 2*t_max`) makes `phi_clk(t)` monotonic across the episode — remaining **strictly Abelian** (`||[R1, R2]||_F = 6.755e-15`) while encoding event order via wall-clock phase.
- **Live Probe Outputs (exact existing comparator code, zero edits):**
  - **Algebraic check (`P = 120`):** `||[R1, R2]||_F = 6.755e-15`, `orth = 5.993e-15`, `det = 1.000000000000`.
  - **`DEV_SEEDS` (`n = 5`) selection check:** `P = 12 -> 0.2750` vs **`P = 120 -> 0.7267`** (would be selected on dev automatically!).
  - **`CTH-2` slow-clock sweep (`FRESH_SEEDS[:5]`, `eta = 180`):**
    - `P = 6.0`: `0.1711` | `P = 12.0` *(locked grid edge)*: `0.2889` | `P = 24.0`: `0.4878` | `P = 40.0`: `0.6211` | `P = 80.0`: `0.7722` | **`P = 120.0`: `0.8689` (`[0.7944, 0.9500]`)** | `P = 160.0`: `0.8011` | `P = 240.0`: `0.7122`.
  - **`CTH-2` Fresh (`n = 10`, `P = 120` vs `NonAbelian_StationaryS3`):**
    - `BeatTaggedTorus_Abelian (P=120)`: `test_acc = 0.8294`, `S2_indep = 0.8389`.
    - `NonAbelian_StationaryS3`: `test_acc = 0.9372`, `S2_indep = 0.9344`.
    - Margin collapses from `+0.6853` (`S2 = +0.6881`) to **`+0.1078`** (`S2 = +0.0956`, `8/10` wins) — **FAILS Empirical Gate 2** (`primary >= +0.15`, `vs_beat >= +0.20`, `s2_indep >= +0.20`).
  - **Information-theoretic Oracle Ridge readout ceiling (`FRESH_SEEDS[:3]`, 600 train / 300 test):**
    - `NonAbelian`: `1.0000` | **`BeatTorus_P160`: `0.9889`** | `BeatTorus_P240`: `0.9711` | `BeatTorus_P12`: `0.5022` | `AbelianStationary`: `0.4811` (1-NN: `0.5133`, multiset-twin acc: `1.0000`) | `AdditiveSlotWM_with_bias`: `0.5056`.
    - **Random initial phase ablation (`phi_0 ~ Uniform[0, 2*pi)`):** `BeatTorus_P120` Oracle Ridge drops from `0.9889 -> 0.6367`, proving `P=120..160`'s power stems from the `t=0` clock reset breaking time-translation invariance.
  - **`CTH-4` Fresh (`n = 10`, `Endogenous_HiddenSchedule_NonAbelian = 0.9676`):**
    - `BeatTaggedTorus_Abelian_CTH4 (P=120)`: **`0.9000`** (`seq = 0.7667`), margin **`+0.0676`** (`10/0/0`).
    - `BeatTaggedTorus_Abelian_CTH4 (P=160)`: **`0.9306`** (`seq = 0.8167`, `d1 = 0.9167`), margin **`+0.0370`** (`min = +0.0000`, `8/2/0`) — **FAILS Empirical Gate 7** (`primary >= +0.12`, `vs_beat_torus >= +0.12`).
- **Required Fix:** Either (a) enforce true time-translation invariance on `BeatTaggedTorus_Abelian` via random per-episode initial phase `phi_0 ~ Uniform[0, 2*pi)` AND expand `cth2_beat_periods` to include slow clocks (e.g., `(6, 12, 24, 60, 120, 160)`), OR (b) explicitly restrict `CTH-2`/`CTH-4`/`S2`/Gates 2 & 7 to **stationary (clock-free)** commuting comparators (`AbelianNonIdWire_Stationary`, `AdditiveSlotWM`), where the `<= 0.50` multiset ceiling is mathematically airtight.

---

### MAJOR `M1` — `CTH-1` Never Exercises Bistable Write-Protection (`1 - occ`); Non-Latched 2-Tick Resonance Traces Tie at `0.998`
- **Locations:** `d450_probes.py:275-285` (`forbid = {prev}` prevents any non-cue persistence), `d450_probes.py:464-499`, `d450_body.py:570-601, 1148-1187`, `PROTOCOL.md:6`, `REPORT.md:32, 39-51`.
- **Root Cause:** `CTH-1` genuinely cures `d447 B1` (`t_cue ~ Uniform{2..10}`, `max | ||x_t|| - 1 | = 2.22e-16`, identical 1-tick marginal: `sub_norm` `0.9331 +- 0.0344` vs `0.9359 +- 0.0338`, `LiteralT0Mask = 0.2246`, `SubspacePow8 = 0.5324`, `TrueEMA = 0.5722`, and even sweeping `CommitTickEMA` `eta` up to `30,000` caps at `0.6200`). **However**, because no distractor ever repeats for 2 ticks, **`0 / 19,611`** non-decision ticks (`5` fresh seeds, `L = 32`) have `s_coh > 0.01`. Thus `CommitSlot_ResonantLatch_EP`'s quintic bistable latch (`r_latch`, `1 - occ`) is never challenged in `CTH-1` benchmark episodes — only in the 3-stream unit check (`d450_body.py:1155`).
- **Live Probe Outputs (`FRESH_SEEDS[:5]`, `L in {8, 16, 32}`):**
  - `nonlatched_scoh_ema` (`e <- 0.985*e + s_coh*phi_t`, ZERO latch/occ): `L8=1.0000, L16=0.9933, L32=1.0000`, **mean `0.9978`** (identical at `rho=1.0`).
  - `nonlatched_scoh_reset` (`e <- (1-s_coh)*gamma*e + s_coh*phi_t`, ZERO latch/occ): **mean `0.9978`**.
  - `nonlatched_rcoh_pow8_ema` (`e <- 0.985*e + max(<z_t, z_{t-1}>, 0)^8 * phi_t`, ZERO sigmoid/latch): `L8=1.0000, L16=0.9950, L32=1.0000`, **mean `0.9983`**.
  - Official `CommitTickEMA_DevTuned` extreme `eta` sweep (`rho=1.0`, `eta=64..30000`): peaks at `0.6200` (`eta=320`), dropping to `0.4250` (`eta=30000`) — confirming unweighted post-commit EMA genuinely fails.
  - **Constructive Decoy Stress-Test (`FRESH_SEEDS[:3]`, `L = 16`, injecting ONE post-cue persistent decoy at `t_dec + 4, t_dec + 5`):**
    - `CommitSlot_ResonantLatch`: **`acc_at_dec = 1.0000, self_latched = 1.0000`**
    - `nonlatched_scoh_reset`: collapses to **`0.3833`**
    - `nonlatched_scoh_ema`: drops to `0.9250`
- **Required Fix:** Either inject post-cue persistent decoy(s) into `CTH-1` episodes and add `NonLatched_SCohReset` as a pre-registered comparator (making bistable write-protection `(1 - occ)` causally necessary!), OR explicitly rescope `CTH-1`'s claim to 2-tick temporal-persistence gating (noting write-protection is verified only in unit checks).

---

### MINORS (`4`)
1. **`m1` (`CTH-4` Partial Subspace/Key-ID Leakage Beyond Matched `(top1, top2)` — `d450_probes.py:1597-1636, 1655-1709`):** Unlike `CTH-3` (100% matched full `(x, K)` distribution), `CTH-4` matches `(top1, top2)` (`0.739/0.580`) across phases, but `e_outer = ||x[:16]||^2` (`Cold=0.9056, Crit=0.3585, Hot=0.6309` bimodal) and `top3` (`0.0199 / 0.1920 / 0.1051`) differ across phases. Live test (`FRESH_SEEDS[:5]`): `e_outer`-only stateless policy reaches `joint = 0.5556` (5-fold CV `SortedTop4+SubspaceEnergy` 1-NN = `0.5000`); even an oracle Cold-pair-ID cheat (`is_cold_pair + e_outer`, 1-NN = `0.7667`) reaches `0.7611` — still `0.20` below `Endogenous` (`0.9616`). Scope `CTH-4`'s matched-profile claim specifically to `(top1, top2)` rather than full-vector `(x, K)` indistinguishability.
2. **`m2` (`CTH-3` `Cold` vs `Crit` Separation Relies on Initial Phase Coherence `theta_0` — `d450_probes.py:1133-1137`, `d450_body.py:1281-1303`):** Live identical-`theta_0` counterfactual (seed `45011`): `Hot_StaleEscape` separates purely dynamically from amplitude even under locked `theta_0` (`R_probe = 0.0353, nov_probe = 1.3851`), whereas `Critical_RivalDisambig` given Cold's locked `theta_0` gives `R_probe = 0.9326, nov_probe = 0.3674` (matching `Cold`'s `0.9364, 0.3684`). Physically sensible for held phase-locked memory vs uncommitted quiet bank; note explicitly in `CTH-3` scope (unit check lines 1281-1303 tests `Hot` vs `Cold` under shared `th_same`, not `Crit` vs `Cold`).
3. **`m3` (`CTH-2` `AdditiveSlotWM` Depressed Below Multiset Ceiling by Zero Biases — `d450_probes.py:816-818, 984`):** Because `b_h = b_y = 0` are never updated, the odd EP readout cannot separate `q(A)+q(B)` inside the positive cone of `2q(A)+q(B)` and `q(A)+2q(B)`, giving `0.2414` vs its true Oracle Ridge (with bias) multiset ceiling `0.5056` (still `0.44` below `NonAbelian` `0.9436`).
4. **`m4` (`CTH-4` `AbelianNonIdWire_Stationary` Zero-Noise Twin Symmetry — `d450_probes.py:1603-1612, 1857-1865`):** Because `world_ab` has bit-identical sequence key twins (`cos = 1.000000` for `AB/BA, AAB/BAA, ABB/BBA`) and runs `Crit` and Day-1 eval at `T = 0.0`, twin slots co-ignite symmetrically (`n_lit = 2`), yielding `seq = 0.0083`, `d1 = 0.500`, and late-phase `nov_p > 1.0` hot-trigger collisions (`seed 45013` trials 24–29: `nov_p = 1.07..1.25`), rather than ~`0.50` random tie-breaking (joint ceiling `~0.84`, still well below Endogenous `0.9616`).

---

## 3. Exact Per-Rung Scoping Assessment (`CTH-1 .. CTH-4`)

| Rung | Current Status | What Is Genuinely & Rigorously Proved | What Needs Revision / Exact Scope |
|---|---|---|---|
| **`CTH-1`** (`TEMPORAL-1/2`) | **MAJOR (`M1`)** | Variable hidden `t_cue ~ {2..10}`, exact `||x||==1`, matched 1-tick marginals; local 2-tick temporal resonance gating decisively defeats `LiteralT0Mask` (`+0.775`), `SubspacePow8` (`+0.467`), `TrueEMA` (`+0.427`), and unweighted `CommitTickEMA` (`+0.392`, even up to `eta=30000`). | Add post-cue persistent decoys + `NonLatched_SCohReset` comparator to causally earn the bistable write-protected latch `(1 - occ)` claim (verified live: `1.000` vs `0.383` under 1 decoy), OR scope strictly to 2-tick persistence gating. |
| **`CTH-2`** (`TEMPORAL-3`) | **BLOCKER (`B1`) + Minor (`m3`)** | Strictly stationary (clock-free) non-Abelian `SO(64)` gauge wire (`0.9436`, single scalar `g_event(t)`, zero `omega_pm`/beat tags) genuinely beats ALL stationary commuting wires (`AbelianStationary = 0.439`, `AdditiveSlotWM = 0.241`, exact `<= 0.50` ceiling verified live via 1-NN `0.513` & Oracle Ridge `0.506`) and `EMACredit` (`0.490`). | Truncated `cth2_beat_periods = (6..12)` hid slow-clock `BeatTaggedTorus_Abelian` (`P=120 -> 0.8294` fresh / `0.7267` dev; Oracle Ridge `0.9889` at `P=160`), breaking `S2` & Gate 2. Fix via random `phi_0 ~ U[0, 2pi)` + untruncated period grid, or restrict comparators honestly to clock-free stationary wires. |
| **`CTH-3`** (`HOMEOSTAT-1/2`) | **APPROVE** (`m2` scope note only) | **Unbreakable.** Strict NO-REWIND (`||amp_after - amp_init|| = 1.01..2.36`), 100% matched full `(x, K)` distribution (7-feature stateless 5-fold CV: Ridge `0.3611`, 1-NN `0.3000`), dense 441-pt fine continuous static `(T, h_bar)` ceiling `0.3750` (`M=64`) / `0.3361` (`M=256`) (min-regime `<= 0.042`), generic data-blind 3-means inits reproduce exact `0.9889` purity clusters (`25/30` random Forgy inits `>= 0.98`), zero-retune `M=256` transfer `0.9617`. | Note `m2` transparently: `Hot` separates purely dynamically from amplitude even under shared `theta_0`, while `Cold` vs `Crit` separates via `R_probe` from coherent vs incoherent initial phase state `theta_0`. |
| **`CTH-4`** (`HOMEOSTAT-3`) | **BLOCKER (`B1`) + Minors (`m1, m4`)** | Immaculate `0`-branch `_run_cth4_arm`, `0` `p_idx` in `policy_fn`, randomized hidden schedules (`16/20` unique; all tested open-loop schedules `<= 0.439`), NO-REWIND, matched `(top1, top2)`, genuine thermally-nucleated over-imprinting clone protection (`S4 = +0.879`), and strong defeat of `OpenLoop`, `Stateless` (even oracle Cold-pair cheat `<= 0.761`), `Static`, `AlwaysHot`, and `AbelianStationary`. | Inherits `B1` from `CTH-2`: `BeatTaggedTorus_Abelian_CTH4` at `P=160` jumps to `0.9306` (`seq = 0.8167`, margin `+0.0370`), breaking Gate 7 (`primary >= +0.12, vs_beat_torus >= +0.12`). Fix alongside `B1` and add minor scoping notes `m1, m4`. |
