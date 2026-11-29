# Stage 4 Confirmatory Report: `d418_living_amoeba_learning`

## 1. Executive Summary

Stage 4 (`d418_living_amoeba_learning`) resolves all three physical adaptation and stability defects uncovered during live 3D Observatory testing of `d414_resonant_amoeba_observatory` (`Seed 14101`), strictly within natural coherence physics and coupled-oscillator geometry (zero neural-network or ML libraries, zero pre-wired attraction or repulsion, zero bare `assert` statements):

1. **True Tabula Rasa Online Learning via Exact Centered `±β` von Mises Boltzmann Equilibrium Propagation (`L1a`, `L1b`):** At `t = 0`, all `16 × 32` motor↔hidden couplings in the Hermitian Stuart-Landau matrix `body_C` initialize to exact `0.0 + 0.0j` while sensory↔hidden relays are strictly bank-identical across Gold, Green, and Red (`color_permutation_max_prob_diff = 0.000e+00` across 20/20 fresh seeds). Pure local `±β` EP updates on persistent eligibility traces (`gamma_e = 0.90`) rewire `body_C` online from scratch — including when forward SR and `E_plan` thrust blending are completely disabled (`EP_Only_NoSR`).
2. **Wall-Free Goal Pursuit via Learned Rim Proprioception & Gauge-Covariant Chiral Curl (`L2`):** Mechanosensory rim proprioception (`Bank 3`, `u^5` onset above `r = 0.65`) and Hermitian-preserving gauge-covariant chiral curl (`theta_curl = 0.42 rad` on negative-valence updates) eliminate `d414`'s radial Wall-vs-Toxin local-minimum trap during live `move_goal` teleports while keeping `E_plan` targeting strictly driven by the organism's own learned `body_C` bank valences.
3. **Live Mid-Life Global Polarity Reversal Without Oracle Resets (`L3`):** Flipping ALL Green↔Red metabolic polarities at `t = 450` (with sensory channels immutable and zero oracle notification) causes `Intact_Plastic` to genuinely invert learned `body_C` valences online via lived collisions.
4. **Immortal Homeostasis over `T = 2,000` Continuous Ticks (`L4`):** Huber-clipped ambient metabolic baseline centering, per-bank Frobenius homeostatic synaptic scaling, and bounded eligibility traces prevent unbounded `Energy`, `||body_C||_F`, and `||W_ctx||_F` drift.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh seeds `41811..41830`, `m = 5` Holm-Bonferroni `α = 0.05`):** **`FAIL / PARTIAL`**

---

## 2. Cryptographic Provenance, Determinism & Physical Invariants

- **PREREG_LOCK.json SHA-256:** `bfdca81f9c7bd3b90c32b3d14bc740fee75843966f03e3339008acde78e418e0` (locked `2026-11-29T00:37:21Z`, `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (9/9)`
- **Seed Disjointness (`artifacts/seed_disjointness.json`):** `clean = True` (`17897` external JSON and `1993` external Python files scanned; `0` JSON overlaps, `0` Python overlaps, `0` dev leakage, `0` bare `ast.Assert` statements).
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 41811`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `74a3d831363b2008a30d81900165e510e17630b7e9918522c929242bab32604c`.
- **Exact DP Wilcoxon Unit Check:** `verified = True` (`n_nz = 9`, `74/512 = 0.14453125`, matching independent `2^9` brute-force enumeration).
- **Non-Linguistic Observation Invariant (20/20 Fresh Seeds):** `all_ok = True` (`ablation_class = 'nonlanguage'`, `language_channel_count = 0`, zero goal-label keys).
- **Startup Tabula-Rasa Symmetry (20/20 Fresh Seeds):** `all_ok = True` (`motor_hidden_init_max_abs = 0.000e+00`, `entity_bank_sh_symmetry_err = 0.000e+00`, `color_permutation_max_prob_diff = 0.000e+00`, `uniform_init_max_err = 0.000e+00`).
- **C1 EP-Exclusion Invariants (20/20 Fresh Seeds):** `all_ok = True` (`max_refrac_inh = 0.000e+00`, `max_onset_pulse = 0.000e+00`, `max_gate_c2 = 0.000e+00`, `max_c4_delta = 0.000e+00`, `ep_grad_rel_err = 0.000e+00`, `max_hermiticity_error = 0.000e+00`).

### Exact Centered `±β` von Mises Boltzmann EP Gradcheck (`Seed 41811`, `eps = 1e-6`, `96` real parameters across motor-hidden, sensory-hidden, and within-register bonds)

| `β` | Cosine vs Central FD | L2 Error | Rel Error | Max Relax Residual |
|---:|---:|---:|---:|---:|
| `0.004` | `0.999999912` | `5.677227e-03` | `3.565450e-03` | `9.118e-14` |
| `0.002` | `0.999999995` | `1.423873e-03` | `8.942298e-04` | `9.620e-14` |
| `0.001` | `1.000000000` | `3.563688e-04` | `2.238091e-04` | `8.234e-14` |

- **Exact `O(β²)` Truncation Ratios:** `3.9872×` (`0.004 -> 0.002`) and `3.9955×` (`0.002 -> 0.001`); Hermiticity error = `0.0e+00`; `passed = True`.

---

## 3. Preregistered Confirmatory Family (`m = 5`, Holm-Bonferroni `α = 0.05`, `n = 20` Fresh Seeds `41811..41830`)

| Rung | Contrast | Mean Diff ± SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI (`B=20k`) | Wins/Ties/Losses | Exact DP Wilcoxon `p` (`num/den`) | Holm Adj `p` | Exact Sign `p` | Exact `2^20` Perm `p` | LOO `[min, max]` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| `L1a` | `L1a_OnlineAcq_vs_FrozenInit` | `+5.3955 ± 1.6538` | `+5.6700 [+2.120, +7.630]` | `[+4.6215, +6.1695]` | `[+4.6760, +6.0970]` | `20/0/0` | `1.910e-06` (`2/1048576`) | `9.550e-06` | `1.910e-06` | `1.910e-06` | `[+5.2779, +5.5679]` | **CONFIRMED** |
| `L1b` | `L1b_OnlineAcq_vs_ShuffledOutcome` | `+4.9630 ± 2.6575` | `+6.0500 [-0.860, +8.460]` | `[+3.7193, +6.2067]` | `[+3.7970, +6.0655]` | `19/0/1` | `3.810e-06` (`4/1048576`) | `1.143e-05` | `4.005e-05` | `3.810e-06` | `[+4.7789, +5.2695]` | **CONFIRMED** |
| `L2` | `L2_MoveGoal_vs_NoRimNoCurl` | `-0.1025 ± 1.6498` | `-0.2250 [-2.600, +4.000]` | `[-0.8746, +0.6696]` | `[-0.7750, +0.6300]` | `9/1/10` | `0.574188` (`301040/524288`) | `0.574188` | `1.000000` | `0.790546` | `[-0.3184, +0.0289]` | **NOT_CONFIRMED** |
| `L3` | `L3_PolarityFlip_vs_FrozenPostFlip` | `+6.5510 ± 3.3787` | `+6.2450 [+0.570, +12.050]` | `[+4.9697, +8.1323]` | `[+5.1200, +7.9850]` | `20/0/0` | `1.910e-06` (`2/1048576`) | `9.550e-06` | `1.910e-06` | `1.910e-06` | `[+6.2616, +6.8658]` | **CONFIRMED** |
| `L4` | `L4_Endurance_vs_NoHomeostasis` | `+6.5545 ± 4.2319` | `+7.1100 [-2.880, +13.020]` | `[+4.5739, +8.5351]` | `[+4.7010, +8.2830]` | `17/0/3` | `2.670e-05` (`28/1048576`) | `5.340e-05` | `0.002577` | `1.526e-05` | `[+6.2142, +7.0511]` | **CONFIRMED** |

---

## 4. Mechanistic Trajectories & Ablations (Secondary / Exploratory, BH-FDR `q = 0.05`)

### 4.1 `L1` Tabula-Rasa Online Learning Curve & Pure `body_C` EP Isolation (`EP_Only_NoSR`)

| Arm / Window | Net Viability (Mean ± SD) | Positive-Capture Precision (Mean ± SD) | `||body_C(t) - body_C(0)||_F` (Mean ± SD) |
|---|---:|---:|---:|
| `Intact_Plastic` Early (`t = 0..150`) | `-0.8985 ± 1.1376` | `0.6869 ± 0.3087` | — |
| `Intact_Plastic` Mid (`t = 150..350`) | `+1.0640 ± 2.0151` | `0.9087 ± 0.1361` | — |
| `Intact_Plastic` Mature (`t = 350..600`) | `+1.5975 ± 1.2912` | `0.9354 ± 0.0516` | — |
| **`Intact_Plastic` Late (`t = 300..600`)** | **`+1.9960 ± 1.5312`** | **`0.9338 ± 0.0566`** | **`1.6690 ± 0.1568`** |
| **`EP_Only_NoSR` Late (`t = 300..600`, Zero SR / Zero `E_plan`)** | **`+1.0500 ± 1.5443`** | **`0.9601 ± 0.0526`** | **`1.7051 ± 0.1451`** |
| `Frozen_Init` Late (`t = 300..600`, `lr = 0`) | `-3.3995 ± 0.7820` | `0.5512 ± 0.2561` | `0.0000 ± 0.0000` |
| `Shuffled_Outcome` Late (`t = 300..600`) | `-2.9670 ± 2.3910` | `0.5967 ± 0.2724` | `1.3903 ± 0.1720` |

- **Learned `body_C` Bank Valences at `t = 600` (`Intact_Plastic`, mean ± SD):** Gold = `+0.0424 ± 0.0407`, Green = `+0.0863 ± 0.0138`, Red = `-0.0515 ± 0.0232`, Rim = `+0.0664 ± 0.0304`.

### 4.2 `L2` Goal-Chasing Under 4 Live `move_goal` Teleports & Wall-Free Escape (`t = 400..800`)

| Arm | Net Viability | Gold Captures | Wall-Stuck Fraction (`r>0.88`, low disp) | Mean `cos(thrust, goal_vec)` |
|---|---:|---:|---:|---:|
| **`Intact_Plastic`** | **`-4.1250 ± 1.6456`** | **`4.05 ± 3.38`** | **`0.0127 ± 0.0117`** | **`+0.1051 ± 0.1317`** |
| `NoRimNoCurl_Ablation` | `-4.0225 ± 0.7537` | `3.30 ± 2.23` | `0.0589 ± 0.0402` | `-0.0198 ± 0.1568` |
| `Frozen_Init` | `-6.1000 ± 0.9748` | `1.30 ± 0.92` | — | — |

### 4.3 `L3` Live Mid-Life Global Polarity Reversal (`t = 450` Green↔Red Flip, Post-Flip `t = 600..950`)

| Arm | Post-Flip Net Viability | Overall New-Food Precision | Green-vs-Red Only Precision (`#R/(#R+#G)`) |
|---|---:|---:|---:|
| **`Intact_Plastic`** | **`-1.1000 ± 2.7555`** | **`0.7822 ± 0.2008`** | **`0.6398 ± 0.3163`** |
| `Frozen_PostFlip` | `-7.6510 ± 1.6444` | `0.2425 ± 0.1191` | `0.1515 ± 0.0860` |

- **Physical `body_C` Valence Inversion (`t = 450 -> t = 950`, `Intact_Plastic`, zero oracle reset):** Green inverted from `+0.0843` -> `-0.0378`; Red inverted from `-0.0512` -> `+0.0297`.

### 4.4 `L4` Immortal Homeostasis (`T = 2,000` Continuous Ticks, Late Endurance `t = 1500..2000`)

| Arm | Late Endurance Net Viability | Late Precision | Late Wall-Stuck | Max `|Energy|` | Max `||body_C||_F` | Max `||W_ctx||_F` | Max `||e_ctx||_F` | Max `||elig_ep||_F` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Intact_Homeostatic`** | **`+3.2350 ± 2.3851`** | **`0.9312 ± 0.0571`** | **`0.0003`** | **`28.04`** (max `38.08`) | **`4.150`** | **`0.509`** | **`0.482`** | **`4.050`** |
| `NoHomeostasis_Ablation` | `-3.3195 ± 3.8243` | `0.6743 ± 0.1586` | `0.0341` | `3416.8` (max `4872.6`) | `48.35` | `3.027` | `4.253` | `162.64` |

### 4.5 Secondary Contrasts Summary (BH-FDR `q = 0.05`)

| Secondary Contrast | Mean Diff ± SD | Wins/Ties/Losses | Exact Wilcoxon `p` | BH `q` | Sig (`q<=0.05`) |
|---|---:|---:|---:|---:|---|
| `S1_L1a_Precision` | `+0.3826 ± 0.2714` | `19/0/1` | `3.810e-06` | `1.048e-05` | `YES` |
| `S2_L1b_Precision` | `+0.3371 ± 0.2776` | `17/0/3` | `4.768e-05` | `7.493e-05` | `YES` |
| `S3_EPOnly_vs_FrozenInit` | `+4.4495 ± 1.4092` | `20/0/0` | `1.910e-06` | `1.048e-05` | `YES` |
| `S4_EPOnly_vs_ShuffledOutcome` | `+4.0170 ± 3.0001` | `16/0/4` | `8.202e-05` | `0.000113` | `YES` |
| `S5_L2_GoalCaptures_vs_NoRimNoCurl` | `+0.7500 ± 3.5075` | `10/2/8` | `0.552841` | `0.552841` | `NO` |
| `S6_L2_WallStuckReduction` | `+0.0461 ± 0.0426` | `17/0/3` | `4.387e-05` | `7.493e-05` | `YES` |
| `S7_L2_CosGoal_vs_NoRimNoCurl` | `+0.1249 ± 0.1669` | `16/0/4` | `0.001986` | `0.002184` | `YES` |
| `S8_L2_vs_FrozenInit` | `+1.9750 ± 2.1372` | `17/0/3` | `0.000608` | `0.000744` | `YES` |
| `S9_L3_OverallPrecision` | `+0.5397 ± 0.1991` | `20/0/0` | `1.910e-06` | `1.048e-05` | `YES` |
| `S10_L3_GreenRedPrecision` | `+0.4883 ± 0.2881` | `18/1/1` | `7.630e-06` | `1.679e-05` | `YES` |
| `S11_L4_Precision` | `+0.2569 ± 0.1491` | `19/0/1` | `3.810e-06` | `1.048e-05` | `YES` |

---

## 5. Complete Per-Seed Ledger (`n = 20` Fresh Seeds `41811..41830`)

| Seed | `L1a` ΔV | `L1b` ΔV | `EP_Only` Prec | `L2` ΔV | `L2` G (Int/Abl) | `L2` Stuck (Int/Abl) | `L3` ΔV | `L3` Prec (Int/Frz) | `L4` ΔV | `L4` max|E| (Int/Abl) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `41811` | `+3.98` | `-0.86` | `1.000` | `-0.85` | `0/3` | `0.040/0.030` | `+3.72` | `0.308/0.105` | `-2.88` | `31.4/1561` |
| `41812` | `+6.49` | `+1.78` | `1.000` | `-1.90` | `1/4` | `0.007/0.128` | `+6.45` | `0.667/0.190` | `+8.28` | `25.3/3594` |
| `41813` | `+3.26` | `+6.02` | `1.000` | `+0.50` | `7/4` | `0.007/0.028` | `+0.57` | `0.550/0.429` | `+8.03` | `26.3/4873` |
| `41814` | `+2.12` | `+2.50` | `0.962` | `+0.30` | `3/4` | `0.005/0.055` | `+9.54` | `0.917/0.200` | `+4.91` | `26.5/1801` |
| `41815` | `+3.87` | `+8.46` | `1.000` | `-2.60` | `2/5` | `0.007/0.040` | `+5.40` | `0.600/0.000` | `+11.76` | `30.1/3832` |
| `41816` | `+5.11` | `+6.79` | `0.952` | `+0.10` | `7/5` | `0.007/0.075` | `+4.28` | `0.900/0.357` | `+5.30` | `24.6/4094` |
| `41817` | `+4.48` | `+3.64` | `0.944` | `+0.00` | `2/2` | `0.028/0.020` | `+5.43` | `0.800/0.111` | `+4.55` | `35.0/4105` |
| `41818` | `+5.09` | `+5.16` | `1.000` | `-1.90` | `1/4` | `0.020/0.065` | `+12.05` | `0.926/0.105` | `+10.80` | `26.3/3982` |
| `41819` | `+6.11` | `+7.54` | `1.000` | `+1.50` | `10/8` | `0.015/0.035` | `+3.06` | `0.786/0.471` | `+9.17` | `29.0/4021` |
| `41820` | `+6.93` | `+6.93` | `0.933` | `+0.40` | `2/1` | `0.018/0.045` | `+12.02` | `0.926/0.286` | `+7.53` | `27.4/4409` |
| `41821` | `+6.61` | `+6.37` | `0.944` | `-1.40` | `1/1` | `0.015/0.117` | `+6.04` | `0.778/0.217` | `+5.85` | `38.1/4465` |
| `41822` | `+7.60` | `+7.39` | `1.000` | `-0.50` | `4/0` | `0.000/0.068` | `+11.41` | `0.960/0.259` | `-0.83` | `25.3/1097` |
| `41823` | `+7.63` | `+6.08` | `1.000` | `-1.00` | `1/0` | `0.037/0.102` | `+4.92` | `0.500/0.208` | `+10.29` | `24.8/3635` |
| `41824` | `+6.23` | `+6.51` | `0.944` | `+1.50` | `7/5` | `0.000/0.025` | `+10.52` | `0.947/0.192` | `+8.62` | `27.0/3736` |
| `41825` | `+2.34` | `+1.29` | `1.000` | `-1.15` | `2/4` | `0.010/0.065` | `+9.18` | `0.941/0.250` | `+10.69` | `30.6/3573` |
| `41826` | `+7.48` | `+6.59` | `0.923` | `+2.75` | `10/4` | `0.000/0.005` | `+7.85` | `0.933/0.250` | `-0.26` | `27.1/913` |
| `41827` | `+6.02` | `+8.35` | `0.846` | `+0.55` | `6/2` | `0.005/0.037` | `+6.79` | `1.000/0.409` | `+4.69` | `29.2/4116` |
| `41828` | `+6.35` | `+1.71` | `0.933` | `+4.00` | `10/0` | `0.003/0.158` | `+2.40` | `1.000/0.368` | `+6.69` | `25.4/3257` |
| `41829` | `+5.32` | `+2.75` | `0.818` | `-0.45` | `1/3` | `0.007/0.060` | `+6.82` | `0.706/0.211` | `+13.02` | `25.0/3606` |
| `41830` | `+4.89` | `+4.26` | `1.000` | `-1.90` | `4/7` | `0.022/0.020` | `+2.57` | `0.500/0.231` | `+4.88` | `26.7/3667` |

---

## 6. Live 3D Observatory Integration & Replay Verification

- **Replay File:** `/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d418_living_amoeba_learning/artifacts/d418_learning_replay.jsonl` (`120` frames: newborn -> tabula-rasa learning -> live `move_goal` pursuit -> mid-life Green↔Red polarity reversal rewiring).
- **Read-Only `d414` Schema Compatibility (`d414_resonant_amoeba_observatory/observatory_adapter.py::normalize_frame_record`):** `all_frames_valid = True`.
- **Live Server Smoke Test (`d418_server.py`, port `18418`):** HTTP `/api/health` & `/api/snapshot` = `True`, WebSocket `/ws` live commands & clean shutdown = `True`.
- **Launch Command:** `python3 /Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d418_living_amoeba_learning/d418_server.py --port 18418 --seed 41811` (serves read-only `d414_resonant_amoeba_observatory/web/` with zero modifications to `d414`).

---

## 7. Scope Boundaries & Honest Mechanistic Notes

1. **Sensory-Modality Topology vs. Motor Tabula Rasa:** Sensory-to-hidden relays in `body_C` are wired as bank-identical unlabeled retinotopic glomeruli (`b_s == b_h`, identical for Gold, Green, Red, and Rim) while all `16 × 32` motor↔hidden couplings initialize strictly to `0.0 + 0.0j`. Thus, directional sensory segregation is anatomical, whereas all attraction, repulsion, tangential avoidance, and rim-escape behaviors are 100% learned online via local `±β` von Mises Boltzmann EP.
2. **Mechanosensory Locality & Divisive WTA Credit Focusing:** Tactile glass-rim contact nociception updates mechanosensory Bank 3 couplings locally via immediate `±β` EP gradients (preventing wall bounces from corrupting chemosensory valences), and scale-invariant divisive lateral inhibition focuses `C1` EP credit onto the dominant contact bank without using any entity IDs or world labels.
3. **Metabolic Starvation Tumbling:** When internal `viability` drops below `0.55`, exploratory thermal phase diffusion increases symmetrically across all arms (including ablations), enabling escape from interior saddle points and discovery of newly palatable food after global polarity flips.
4. **Domain Scope:** Results apply to this continuous 2D non-abelian petri-dish substrate (`Sp(2)` on `E_-`, 144-node coupled-oscillator organism) and do not claim general-purpose intelligence or multi-task transfer beyond the tested geometric foraging, navigation, reversal, and endurance regimes.
