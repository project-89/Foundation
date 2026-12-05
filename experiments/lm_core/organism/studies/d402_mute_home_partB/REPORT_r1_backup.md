# `d402_mute_home_partB` — Confirmatory Study of the `unit0_phasor` Bell-Readout Law

**Confirmatory Verdict:** **`PASS`** (Zero defects, zero inferiorities, zero inconclusives; primary Cohort 1 `n = 8` + Cohort 2 Fresh Gate `n = 16`, zero replacements, zero extensions).

---

## 1. Geometric Problem & Physical Law

In the Resonant Organism's two-unit register homes ($w = (w_0, w_1) \in \mathbb{C}^2 \setminus \{0\}$), the baseline `SoftCeilingBank` bell-readout law (`monopole`) drives the slow bank from the complex sum $w_0 + w_1$. Because phase-equivariant continuous maps from the normalized unit sphere $S^3$ to $\mathbb{C}$ descend along the Hopf fibration $S^3 \to S^2$ with nontrivial topology, any continuous $U(1)$-equivariant readout must vanish on a codimension-2 locus in $S^3$. For `monopole`, that zero locus is the anti-phase diagonal $\{w_0 = -w_1\}$: when two units in a carved home lock near relative phase $|\delta - \pi| \le 0.064\text{ rad}$, their monopole sum cancels and the slow bell collapses.

The candidate law `unit0_phasor` replaces the monopole sum with the phase-preserving single-unit phasor amplitude scaled by home power, $r_\text{home} \cdot (w_0 / |w_0|)$ (with exact radial magnitude $|w_0|$ tracked live as $r_0$), relocating the topological zero locus from the anti-phase diagonal $\{w_0 = -w_1\}$ to the single-unit extinction ray $\{w_0 = 0\}$ — a region dynamically repelled from lit Stuart-Landau register equilibria where both units carry finite amplitude. The phase-discarding law `power_ceiling` removes the topological singularity altogether by dropping complex phase and serves as the same-home upper-envelope physical normalizer in isolated probes.

This preregistered confirmatory study tests whether `unit0_phasor` eliminates anti-phase slow-bell collapse on fresh seeds while preserving non-inferiority on 32-back sequence recall, filler isolation, and Fresh Gate behavior, without triggering safety deterioration in read hygiene or shifting the non-band slow-bell scale.

---

## 2. Provenance, Blinding & Execution Record

| Field | Verified Value |
|---|---|
| Preregistration ID | `mute_home_partB_unit0_phasor_v4_locked` |
| Parent commit | `7f5b28658` |
| Single lock commit (`LOCK_SHA`) | `12e1fb544f565b57dac39b457bf78bc2e23fc0e2` |
| Stage 3 blinded exposure commit (`DESCENDANT_ALLOWLIST`: `LEDGER.md` + `exposure_only.json` only) | `9b0dee9b0f6677022298f11a5af4a6cfa009dfcc` |
| `exposure_only.json` SHA-256 | `8849aa9e2b015fd185bb872a7caa828b84cd9177dda14a4580cb090004506877` |
| `stage2_gate_confirmatory.json` SHA-256 | `20a6ba9a5c104b45c04219649b27b1e99c583a84ecab66505919daaca810585b` |
| `final_confirmatory_verdict.json` SHA-256 | `a7f019043c8c41ea9ff7064816bc549b33c9919020529001598f8225421153ca` |
| Pre-lock `joint_oc_decide.json` SHA-256 | `87c4ff7eb80a3e0eb98dbf98276d9055cfac300fefa462afe16854295fc84fb0` |
| Locked runtime environment | `ORGANISM_KERNEL=exact`, `SPARSE=0`, `NOISE_THREAD=0`, `HISTORY_VOCAB=16`, `optimize=0`, single-threaded BLAS/Numba |
| Stage 2 Fresh Gate (`2601–2616`, `n = 16`, 32 lives + 32 controls) | `2026-11-26T16:01:36Z` to `2026-11-26T19:10:30Z` (`3.13` CPU-h) |
| Stage 3/4 Cohort 1 Primary (`2801–2808`, `n = 8`, 16 full `d = 32, P = 256` lives + read-certs) | `2026-11-27T00:07:48Z` to `2026-11-28T04:24:12Z` (`108.19` CPU-h) |
| Pure law-trace verification (`code 0` on monopole, `code 1` on `unit0_phasor`) | **100% pure across all 16 Cohort 1 runs (>25.6M kernel calls) and all 64 Cohort 2 Gate runs** |
| Pre-lock joint OC (`n_mc = 4,000`, `M2` min Gate rung margin = `4.23` pooled SDs) | `P(PASS | equiv) = 0.9708`, `P(FAIL | Δ=0) = 0.0293`, all boundary `P(PASS | Δ=-m) <= 0.0500` |

**Blinding sequence verified:** Stage 2 Fresh Gate (`2601–2616`) ran first and returned `GATE_PASS_PROCEED_TO_COHORT1`. Cohort 1 primary (`2801–2808`) ran from an isolated detached worktree pinned to `12e1fb544`. Stage 3 `--exposure-only` computed monopole open-loop exposure strictly without evaluating `unit0_phasor` efficacy, found `exposure_met = True` (`9` monopole band homes across `5` lives, `7` collapsed `< 0.65`, exceeding the `>= 4 / >= 3 / >= 2` bar), and committed `exposure_only.json` + its SHA-256 in `LEDGER.md` (`9b0dee9b0`) prior to unblinding Stage 4.

---

## 3. Confirmatory Primary & Safety Results (`B1`–`B4`, `S8`)

### 3.1 Physical Mute-Home Rescue & Hopf-Singularity Telemetry (`B1` & `S8`)

- **`B1(i-OL)` — Open-loop swap on monopole-trained bodies (`k = 9` near-$\pi$ band homes across `5` lives):**
  - Under **`monopole`**: **`7 / 9` (`77.8%`) collapsed below `0.65`** of same-home `power_ceiling` (range `0.0818` to `0.8621`).
  - Under **`unit0_phasor`**: **`0 / 9` failures** (range **`0.8556` to `0.9988`**; exact one-sided 95% Clopper-Pearson upper bound on failure probability = **`0.2831`**).
- **`B1(i-CL-all)` — Isolated probes on candidate-trained bodies, all roles (`k' = 11` near-$\pi$ band homes across `6` lives):**
  - **`0 / 11` failures** (range **`0.9183` to `1.0272`** of same-home `power_ceiling`; exact one-sided 95% Clopper-Pearson upper bound = **`0.2384`**).
- **`B1(i-CL-ctx)` — Live closed-loop `pos==0` band context homes (`m = 2` homes, `0 / 2` failures — DESCRIPTIVE ONLY):**
  - `seed 2807`, `home 116` (`modal_pos0_cue = 2`, `|δ - π| = 0.026643 rad`): `slow_rel = 0.9549`, `read_rel = 1.0193`.
  - `seed 2808`, `home 19` (`modal_pos0_cue = 5`, `|δ - π| = 0.008168 rad`): `slow_rel = 1.2316`, `read_rel = 0.9847`.
  - **Preregistered scope boundary:** Because `m = 2 < 3` (the preregistered minimum `m >= 3` required for a confirmatory live closed-loop context claim), live closed-loop context rescue is reported transparently as descriptive evidence only and is **not** claimed as an established confirmatory result.
- **`B1(ii)` — Descriptive live Hopf-singularity $r_0 = |w_0|$ telemetry (`8` candidate lives, `1,081,235` total lit rows):**
  - Across all 8 candidate lives: `r0_p05` spans **`0.48427`–`0.48444`**, `r0_min` spans **`0.39723`–`0.45746`**, and **`frac_lt_025 = 0.000000`** on every single life (zero lit steps approached the `{w_0 = 0}` singularity).
- **`B1(iii) / S8` — Non-band `pos==0` context slow-bell scale guard:**
  - Pooled relative difference: **`0.42%`** (`0.00424` vs `<= 10%` bar).
  - Per-life relative differences: `0.12%`–`5.24%` (**`0 / 8`** exceeding `20%`).

### 3.2 Confirmatory Paired Endpoint Summary (`B2`, `B3`, `B4`)

| Endpoint | Prereg Role | `n` | Margin `m` | Mean `Δ` (`unit0 - mono`) | SD `Δ` | 95% t-CI | Exact Sign-Flip `p_ni_1s` | Exact Sign-Flip `p_inf_1s` | Secondary Wilcoxon `p_ni_1s` | Outcome |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| **`B2` `eval.target`** | Primary NI | 8 | `0.020` | `-0.001953` | `0.005162` | `[-0.006268, +0.002362]` | `0.003906` | `1.000000` | `0.003906` | **PASS NI** |
| **`B3` `share_no_filler_lit`** | Primary NI | 8 | `0.020` | `+0.000000` | `0.000000` | `[+0.000000, +0.000000]` | `0.003906` | `1.000000` | `0.003906` | **PASS NI** |
| `B3` `-share_other_lit_at_end` | Safety-only (`R3`/`T1`) | 8 | `0.100` | `+0.025938` | `0.082078` | `[-0.042681, +0.094557]` | `0.007812` | `0.996094` | `0.007812` | PASS SAFETY *(see `T1`)* |
| `B3` `share_certified` | Safety-only (`R3`/`T1`) | 8 | `0.100` | `+0.000984` | `0.046440` | `[-0.037840, +0.039809]` | `0.003906` | `1.000000` | `0.003906` | PASS SAFETY *(see `T1`)* |
| **`B4` Gate `train_success_B`** | Primary NI | 16 | `0.020` | `+0.001085` | `0.003522` | `[-0.000792, +0.002962]` | `0.000015` | `1.000000` | `0.000015` | **PASS NI** (`16/16` R1–R5) |
| **`B4` Gate `-leak_eval`** | Primary NI | 16 | `0.020` | `+0.000267` | `0.001251` | `[-0.000399, +0.000934]` | `0.000015` | `1.000000` | `0.000015` | **PASS NI** (`0` discordant) |

> **Preregistered `T1` Read-Hygiene Statement (verbatim):** Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. Non-inferiority is not established. Point estimates and 95% CIs are reported.

*(Note: Although both safety-only read-hygiene endpoints also yielded nominal one-sided sign-flip `p_ni <= 0.0078` at `m = 0.10`, we strictly preserve the preregistered `R3`/`T1` safety-only interpretation and do not retroactively upgrade them to NI claims.)*

---

## 4. Per-Home Physical Tables (`B1(i-OL)` and `B1(i-CL-all)`)

### 4.1 `B1(i-OL)` Open-Loop Swap on Monopole-Trained Bodies (`k = 9`)

| Seed | Home | Role | `|δ - π|` (rad) | `power_ceiling` | `monopole` | `mono / power` | `unit0_phasor` | `unit0 / power` |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `2801` | `88` | `filler` | `0.051915` | `4.1314` | `3.1893` | `0.7720` | `4.1237` | **`0.9982`** |
| `2803` | `46` | `target` | `0.013390` | `3.6724` | `0.3004` | `0.0818` | `3.5934` | **`0.9785`** |
| `2803` | `67` | `filler` | `0.060456` | `4.3569` | `3.7561` | `0.8621` | `4.2691` | **`0.9798`** |
| `2803` | `98` | `target` | `0.011491` | `3.6843` | `0.6647` | `0.1804` | `3.6799` | **`0.9988`** |
| `2803` | `123` | `filler` | `0.028621` | `4.4933` | `2.1908` | `0.4876` | `4.2755` | **`0.9515`** |
| `2805` | `16` | `target` | `0.011583` | `3.6907` | `0.8821` | `0.2390` | `3.6398` | **`0.9862`** |
| `2807` | `67` | `target` | `0.048965` | `4.0057` | `2.2144` | `0.5528` | `3.4275` | **`0.8556`** |
| `2807` | `116` | `context` | `0.018453` | `5.1438` | `2.1917` | `0.4261` | `4.8245` | **`0.9379`** |
| `2808` | `19` | `context` | `0.007702` | `5.0374` | `1.1382` | `0.2260` | `5.0299` | **`0.9985`** |

### 4.2 `B1(i-CL-all)` Isolated Probes on Candidate-Trained Bodies (`k' = 11`)

| Seed | Home | Role | `|δ - π|` (rad) | `power_ceiling` | `unit0_phasor` | `unit0 / power` |
|---:|---:|---|---:|---:|---:|---:|
| `2801` | `88` | `filler` | `0.058302` | `4.4378` | `4.4405` | **`1.0006`** |
| `2803` | `67` | `filler` | `0.061197` | `4.2815` | `4.1961` | **`0.9800`** |
| `2803` | `123` | `filler` | `0.035314` | `5.0715` | `4.8116` | **`0.9488`** |
| `2804` | `62` | `target` | `0.004842` | `3.9697` | `4.0363` | **`1.0168`** |
| `2806` | `24` | `target` | `0.021590` | `3.6154` | `3.3201` | **`0.9183`** |
| `2806` | `73` | `target` | `0.053475` | `5.0750` | `5.0695` | **`0.9989`** |
| `2806` | `112` | `target` | `0.025319` | `3.4757` | `3.5701` | **`1.0272`** |
| `2807` | `38` | `target` | `0.038341` | `3.7352` | `3.7237` | **`0.9969`** |
| `2807` | `116` | `context` | `0.026643` | `4.8387` | `4.6545` | **`0.9619`** |
| `2808` | `19` | `context` | `0.008168` | `4.9488` | `4.9685` | **`1.0040`** |
| `2808` | `117` | `target` | `0.029561` | `3.6799` | `3.6623` | **`0.9952`** |

---

## 5. Per-Seed Confirmatory Tables

### 5.1 Cohort 1 Primary (`d = 32, P = 256`, seeds `2801–2808`, `n = 8`)

| Seed | `eval` (mono / unit0 / `Δ`) | Nulls max (`shuf`/`froz`) | `no_filler` (m/u) | `other_end` (m / u / `-Δ`) | `certified` (m / u / `Δ`) | `S8` `|rel diff|` | `r0_p05` / `r0_min` |
|---:|---|---:|---|---:|---:|---:|---|
| `2801` | `0.9922` / `0.9922` / `+0.0000` | `0.2682` | `1.000` / `1.000` | `0.0182` / `0.0314` / `-0.0132` | `0.9164` / `0.9731` / `+0.0567` | `3.17%` | `0.4844` / `0.4238` |
| `2802` | `0.9948` / `0.9844` / `-0.0104` | `0.2682` | `1.000` / `1.000` | `0.1168` / `0.1348` / `-0.0180` | `0.9036` / `0.8739` / `-0.0296` | `1.36%` | `0.4843` / `0.3993` |
| `2803` | `0.9896` / `0.9818` / `-0.0078` | `0.2630` | `1.000` / `1.000` | `0.1523` / `0.2657` / `-0.1134` | `0.8874` / `0.8322` / `-0.0552` | `0.72%` | `0.4843` / `0.4153` |
| `2804` | `0.9922` / `0.9922` / `+0.0000` | `0.2448` | `1.000` / `1.000` | `0.1622` / `0.0429` / `+0.1193` | `0.9459` / `0.9619` / `+0.0160` | `0.12%` | `0.4844` / `0.3972` |
| `2805` | `0.9896` / `0.9948` / `+0.0052` | `0.2344` | `1.000` / `1.000` | `0.0863` / `0.0135` / `+0.0728` | `0.9645` / `0.9775` / `+0.0130` | `5.24%` | `0.4844` / `0.4156` |
| `2806` | `0.9844` / `0.9818` / `-0.0026` | `0.2734` | `1.000` / `1.000` | `0.0751` / `0.1018` / `-0.0267` | `0.9842` / `0.9222` / `-0.0620` | `3.71%` | `0.4843` / `0.4161` |
| `2807` | `0.9896` / `0.9922` / `+0.0026` | `0.2734` | `1.000` / `1.000` | `0.0809` / `0.0149` / `+0.0661` | `0.9711` / `0.9802` / `+0.0091` | `2.74%` | `0.4844` / `0.4561` |
| `2808` | `0.9870` / `0.9844` / `-0.0026` | `0.2552` | `1.000` / `1.000` | `0.1300` / `0.0093` / `+0.1207` | `0.9400` / `1.0000` / `+0.0600` | `0.95%` | `0.4844` / `0.4575` |

### 5.2 Cohort 2 Fresh Gate (`FCXP0KSL`, `R = 64, W = 64`, `per_cue = 96, eval_reps = 24`, seeds `2601–2616`, `n = 16`)

| Seed | `R1–R5` (mono / unit0) | `train_success_B` (mono / unit0 / `Δ`) | `leak_eval` (mono / unit0 / `-Δ`) |
|---:|---|---|---|
| `2601` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.106557` / `0.105949` / `+0.000608` |
| `2602` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.096205` / `0.096516` / `-0.000311` |
| `2603` | PASS / PASS | `0.984375` / `0.984375` / `+0.000000` | `0.132346` / `0.128994` / `+0.003352` |
| `2604` | PASS / PASS | `0.984375` / `0.984375` / `+0.000000` | `0.101277` / `0.102627` / `-0.001350` |
| `2605` | PASS / PASS | `0.968750` / `0.972222` / `+0.003472` | `0.121589` / `0.119738` / `+0.001851` |
| `2606` | PASS / PASS | `0.982639` / `0.982639` / `+0.000000` | `0.102348` / `0.100807` / `+0.001541` |
| `2607` | PASS / PASS | `0.977431` / `0.991319` / `+0.013889` | `0.101827` / `0.101591` / `+0.000235` |
| `2608` | PASS / PASS | `0.977431` / `0.977431` / `+0.000000` | `0.106426` / `0.106595` / `-0.000169` |
| `2609` | PASS / PASS | `0.975694` / `0.975694` / `+0.000000` | `0.102169` / `0.101841` / `+0.000328` |
| `2610` | PASS / PASS | `0.989583` / `0.989583` / `+0.000000` | `0.096212` / `0.095853` / `+0.000359` |
| `2611` | PASS / PASS | `0.972222` / `0.972222` / `+0.000000` | `0.100817` / `0.100242` / `+0.000575` |
| `2612` | PASS / PASS | `0.975694` / `0.975694` / `+0.000000` | `0.107371` / `0.108016` / `-0.000645` |
| `2613` | PASS / PASS | `0.968750` / `0.968750` / `+0.000000` | `0.111376` / `0.111252` / `+0.000124` |
| `2614` | PASS / PASS | `0.980903` / `0.980903` / `+0.000000` | `0.105557` / `0.105301` / `+0.000256` |
| `2615` | PASS / PASS | `0.973958` / `0.973958` / `+0.000000` | `0.099440` / `0.101411` / `-0.001971` |
| `2616` | PASS / PASS | `0.982639` / `0.982639` / `+0.000000` | `0.104441` / `0.104946` / `-0.000505` |

---

## 6. Non-Confirmatory Pre-Cohort-1 Dev Check (`R13(b)` Seed `1303`, `d = 32, P = 256`)

Prior to launching Cohort 1, a single full-scale `unit0_phasor` development life on archived seed `1303` (`P = 256`, `6.74` CPU-h; **strictly dev-only, excluded from all confirmatory analyses**) verified candidate-body behavior against archived `A32l_1303`: `eval.target = 0.9974` vs `0.9818`, `B1(i-CL-all)` ratio = `1.0116` on its natural `0.86°` anti-phase context home (`home 102`), live `B1(i-CL-ctx)` `slow_rel = 0.8850` / `read_rel = 0.9671`, `r0_min = 0.4467` across `135,122` lit rows (`0` below `0.25`), and `S8` non-band slow median difference = `0.59%`.

---

## 7. Scope: What Is Shown vs. What Is Not Shown

### What IS Shown (Confirmatory, Within Locked Scope)
1. **Physical anti-phase bell rescue (`B1(i-OL)` and `B1(i-CL-all)`):** In the standing Resonant Organism configuration (`write_keys="none"`, `context_mode="gain"`, `bank_source="slots"`, `write_gate="bells"`, `read_phase=False`, `KERNEL="exact"`, `SPARSE=0`, `NOISE_THREAD=0`, no pacemaker), `unit0_phasor` eliminates slow-bell collapse open-loop on monopole-trained bodies (`0 / 9` failures vs `7 / 9` collapsed under `monopole`; 95% Clopper-Pearson upper bound `0.2831`) and in isolated probes of candidate-trained bodies (`0 / 11` failures; 95% Clopper-Pearson upper bound `0.2384`).
2. **Non-band scale preservation (`S8`) & Hopf singularity avoidance (`B1(ii)`):** Non-band `pos==0` context slow-bell median matches `monopole` within `0.42%` pooled (`0 / 8` lives exceeding `20%`), and across `1,081,235` live lit rows on all 8 candidate lives, `min |w_0| >= 0.3972` (`0` steps `< 0.25`).
3. **Non-inferiority on primary behavioral, filler-isolation, and Gate endpoints (`B2`, `B3`, `B4`):** 32-back sequence recall (`B2`, `m = 0.02`, `p_ni = 0.003906`), filler isolation (`B3 share_no_filler_lit = 1.000` on all 16 lives, `m = 0.02`, `p_ni = 0.003906`), and Fresh Gate `FCXP0KSL` (`16/16` R1–R5 on both arms; `train_success_B` `p_ni = 1.5e-5`, `-leak_eval` `p_ni = 1.5e-5` at `m = 0.02`) are non-inferior.
4. **Read-hygiene safety (`B3` safety-only):** Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. Non-inferiority is not established. Point estimates and 95% CIs are reported.

### What Is NOT Shown (Explicit Boundaries)
1. **Live closed-loop `pos==0` band context rescue (`B1(i-CL-ctx)`):** Only `m = 2` natural candidate `pos==0` band context homes occurred in the 8 primary lives (`0 / 2` failures: `slow_rel = 0.955 / 1.232`, `read_rel = 1.019 / 0.985`), below the preregistered `m >= 3` threshold for a confirmatory closed-loop claim.
2. **No superiority claim** on sequence recall, read-cert hygiene, or Gate behavior.
3. **No separation of `unit0_phasor` complex phase from phase-discarding `power_ceiling`** (since `read_phase=False` in the standing configuration).
4. **Does not extend outside locked scope:** excludes `write_keys="all"`, `read_phase=True` / `phase_bells` / `phase_tick` / `gate_phase` / `bell_omega`, pacemaker (deferred to reserved seeds `2701–2708`), and fastmath/sparse kernels.
5. **Does not claim that mute homes affect aggregate task behavior** (the test establishes physical rescue + behavioral non-inferiority).
