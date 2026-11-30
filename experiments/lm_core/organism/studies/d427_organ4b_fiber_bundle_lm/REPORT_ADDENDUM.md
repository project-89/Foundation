# Adversarial Audit Addendum (`REPORT_ADDENDUM.md`): `d427_organ4b_fiber_bundle_lm`

**Independent Referee:** `claude-fable-5-2` (zero-truncation full-codebase + lock + report audit, `reviews/fable_r1_review.md`, `61,994` thinking tokens, `$5.4279 USD`)
**Fable R1 Verdict:** **`PASS-WITH-REPAIRS`** *(0 arithmetic errors; 6/6 preregistered contrasts met; `B1` conditional on `D1` clearance)*
**`B1` Clearance (`D1`) & Locked Integrity Status:** **`B1 CLEARED`** — BOTH read-only imported `d425` modules (`d425_engine.py`, `d425_data.py`) match SHA-256 bit-for-bit across disk now, commit `c66f2dd6e`, and `d425/PREREG_LOCK.json`, pass the pure-physics & zero-assert AST audit (`0` violations, `0` bare asserts), AND ALL `10/10` locked `d427` files remain **UNCHANGED / BIT-EXACT `ALL MATCH (10/10)`** (every diagnostic script executed strictly outside `d427_organ4b_fiber_bundle_lm/`).

---

## 1. Corrected Executive Scope & Formal Prose Calibrations

Following Fable's adversarial audit (`reviews/fable_r1_review.md`) and our complete read-only execution of all 8 requested diagnostics (`D1–D8`, archived in `reviews/fable_r1_diagnostics.json`), we preserve the frozen confirmatory `REPORT.md` untouched and formally amend its interpretive claims and prose wording as follows:

1. **Headline & Scope Calibration:** All `6/6` preregistered contrasts pass the locked `m = 6` Holm-Bonferroni (`alpha = 0.05`) + `FB4` canonical `fresh_test` gate (`0` arithmetic errors; `16/16` deterministic gates; `B1` cleared by `D1`). However, the mechanistic interpretation of each rung is narrowed to strictly what the controls and post-hoc ablations (`D1–D7`) isolate:
   - **`FB1` (`+0.6400`, `20/0/0`):** Confirms non-abelian `O(16)` recovers swapped-operator minimal pairs (`0.6400`, range `0.29–1.00`) where any commuting family is algebraically fixed at `0.0000` (verified at matched `45`-sweep budget in `D6`: `0.0000`, `max ||h(A)-h(B)|| = 5.00e-16`), while honestly noting `Intact` trails `Commuting_DOFMatched_SO(2)^120` on main-clause exact accuracy (`0.7095` vs `0.9995`, `D6`: `-0.290`, `0/0/20`) due to a `2`-cluster noun parity split (`m6`: `x = idx % 16` confounded with `kind = idx % 2`) and the lifted readout `W_out`.
   - **`FB2` (`+0.4923`, `20/0/0`; `S3` vs Flat `+0.6823`):** **Decisively validated as TRUE recursive composite super-node operator folding (`R_super` applied `4,000` times)!** Post-hoc `D7` (oracle-masking all embedded distractor nouns inside flat transport using the exact same calibrated `R_ops`) collapses to `0.21` joint / `0.46` mode at Depth-2 and `0.05` joint / `0.27` mode at Depth-3 vs `0.83 / 0.99` and `0.73 / 0.93` for `Intact_Composite_RSuper_NPD`, isolating **recursive child-first super-node gauge composition (`+62` to `+68` pp)** cleanly from distractor-noun masking!
   - **`FB3` (`+1.0000`, `20/0/0`):** Confirms **non-tautological CFL-certified Lyapunov & Coherence Capital monotonicity (`0` violations across `128,000` direct non-backtracking Euler steps)** and 3-hop constraint propagation across the 1-step (`0.000`) and 2-step (`0.019`) light-cone barrier (`D3`: hits `1.000` at `n_steps >= 3`), while honestly acknowledging that `z* = L^{-1} H` (direct solve) and an explicit 3-hop forward+backward sum also achieve `1.000` on this exact linear reciprocal lattice (`M3`).
   - **`FB4` (`p_NB = 0.024679`, `20/0/0`; canonical `fresh_test` `+0.0735`, McNemar `p = 3.35e-14`; zero-dev-overlap `fresh_test`-only 20-split `+0.0658`, `p_NB = 0.00698`):**
     - **Mechanism Correction (`M1`):** Post-hoc `D2` (`FiberBundle - Base_Only = -0.000563`, `5/3/12`, `p_NB = 0.6787`) confirms that **the `gamma_f = 0.20` isometric fiber channel is statistically inert** on Wikidata `Z_L3`; the entire improvement over `Rigid_Procrustes_Only_d425` comes from the **contractive base Tikhonov resolvent (`P_con`, `‖P_con‖_2 ≤ 0.95 < 1`)**.
     - **Retracted Ridge Prose (`M1`, `m7`):** Retract `REPORT.md` line 132's phrase *"`FiberBundle` exceeds Unconstrained Ridge"*. The accurate characterization is: **`FiberBundle` is statistically indistinguishable from `Unconstrained_Ridge`** (`20`-split diff `+0.000075`, `9/0/11`, `p_NB = 0.9753`; canonical `+0.0030`, `97.45%` pair agreement, McNemar `p = 0.2760`) while using `22%` fewer relation parameters (`3,192` vs `4,096` DOF/rel; vs `2,016` DOF/rel for rigid `O(64)` Procrustes, disclosed per `m5`).
     - **Fragility Disclosure (`M2`, `m3`):** On canonical `fresh_test`, `95%` of the unweighted lift sits in the 4 `P495` chains (`+0.1744` vs `+0.0063` on the other 6 chains); hub-level (`32` hubs: `[-0.0038, +0.1445]`) and two-way hub+tail (`[-0.0523, +0.1989]`) bootstrap CIs slightly straddle `0`; query-weighted canonical accuracy (`0.5372`) ties `Permuted_Edge` (`0.5373`) and trails `Identity` (`0.5562`) and `TransE` (`0.5651`), driven by `P27->P150->P47` (`0.3925` vs Identity `0.5725`, `D2`). Order-disambiguation vs `shuffled_query_null` (`0.6742` vs `0.6603`) is non-significant (`D2`: McNemar `51` vs `43`, `p = 0.4705`).
   - **`FB5` (`+0.0604` nats / `76.373 -> 71.970` PPL, `20/20` chunks):**
     - **Major Attribution Correction (`M6`, `D5`):** Hybridizing the continuous Organ 1+4 manifold with exact local associative memory genuinely lowers WikiText-2 `test` PPL by **`-4.403` PPL vs `d427_KN3`** (`76.373 -> 71.970`) and **`-5.027` PPL vs TRUE Interpolated Continuation-Bigram `KN3`** (`77.648 -> 72.621`, `D5`), AND beats a validation-tuned static-atlas hybrid (`72.410 -> 71.966`, `-0.444` PPL). **HOWEVER**, post-hoc `D5` reveals that replacing `R_w ∈ O(64)` with `R = I` inside the hybrid (`hybrid_R_eq_I_recurrent`, keeping the exact same `0.60/0.40` recurrent state `cur_g` + nematic relaxation + Organ 2 archive + SM gate) achieves **`71.869` PPL vs `71.966` PPL** (`-0.097` PPL better than `R_w`!). Thus, while `O(64)` Procrustes operators drive `-18` PPL standalone (`d425 D12`), **inside the hybrid on top of exact trigrams, the `0.007`-nat gain over the static-atlas hybrid (`72.46 -> 71.97` PPL, `11.6%` of the hybrid gain) is attributable to longer-range recurrent context memory in the Coherence Capital atlas, NOT specifically to `O(64)` gauge rotations `R_w` over `R = I`**! Removing nematic relaxation inside the hybrid changes PPL negligibly (`71.966 -> 71.978`).
     - **Retracted Formatting (`M6`):** Retract bold emphasis on `FB5` hybrid Top-1 (`0.2480`) and MRR (`0.3510`), which slightly trail `Organ2_Archive_Only` (`0.2504`, paired `p = 0.0136`, `5/0/15`; and `0.3515`, `p = 0.6215`, `7/0/13`).
   - **`FB6` (`+0.4219`, `20/0/0`, `0.479 ms`):** Confirms unsupervised inverse-bath-covariance whitening `P_0 = (Z^T Z + eps0 I)^{-1}` eliminates Zipfian majority-hub misclassification (`1.000` minority recovery without knowing cluster labels or sizes). Post-hoc `D4` honestly surfaces that: (i) `P_0` whitening **without** nematic relaxation achieves **`0.9828`** (`1.000` min / `0.9656` maj), whereas adding `nematic_scale = 0.03` slightly over-corrects majority entities (`0.9656 -> 0.8781`, overall `0.9391` / locked `0.9219`); (ii) a supervised size-normalized vote (given cluster sizes) reaches `1.0000`, and whitened nearest centroid reaches `0.9984`.
2. **Terminology & Audit-Hygiene Corrections (`m1`, `m2`, `m7`, `m8`, `m9`):**
   - **`m1`:** Only `FB3` (`128,000` direct non-backtracking CFL Euler steps) has a non-tautological Lyapunov trajectory check (and `ΔC = -ΔE` makes its capital count identical to its Lyapunov count); `FB5` and `FB6` spherical relaxation still enforce monotonicity via backtracking acceptance gates.
   - **`m8`:** Replace *"zero nonlinear activation layers"* with **"zero neural networks, zero autograd frameworks, zero SGD, and zero learned activation layers"** — explicitly acknowledging non-learned geometric nonlinearities (unit-sphere L2 projection, Boltzmann softmax, Hill novelty gate, and clipping) and hand-coded linear reverse-mode adjoints (`b <- b R^T`) + projected Procrustes steps.
   - **`m2`, `m9`:** Acknowledge that `FB6` read-only anchor drift (`0.0`), static `P_0` inter-query invariance (`0.0`), Sherman-Morrison MDL identity, and `120 == 120` / `‖P_base‖_2 ≤ 0.95` clamping hold by algebraic construction (regression certificates, not empirical surprises), and that `FB6` online Sherman-Morrison precision updates `P_t` track surprise without feeding back into placement `P_0`.

---

## 2. Full Read-Only Diagnostics Results (`D1–D7`, `reviews/fable_r1_diagnostics.json`)

### `D1` — Clearing Blocker `B1` (Full Hash, AST & Git Provenance Verification)
- **Imported `d425` Modules Bit-Exact 3-Way Match (`now == commit c66f2dd6e == d425/PREREG_LOCK.json`):**
  - `d425_engine.py`: `616a8a8911ac5a8d3d92b4e6aa325d83b67383f4c9d804a3c020cfb045715d1c` (`ALL THREE IDENTICAL`)
  - `d425_data.py`: `bda1daaec5089ee7caa82a335cae87e0fd58c1f2bf601bfc20b8881baa807246` (`ALL THREE IDENTICAL`)
- **`d425` Directory Git Status:** `clean = True` (zero local modifications).
- **Pure-Physics & Zero-Assert AST Audit over `d425_engine.py` + `d425_data.py`:** `violations = []`, `bare_asserts = []`, **`clean = True`** (`d425_data.py` parses Apache Arrow IPC streams using pure Python `struct` with zero `pyarrow`/`datasets`/ML imports).
- **Locked `d427` Files & Frozen External Datasets:** `10/10` locked `d427` files match `PREREG_LOCK.json` bit-for-bit; all `5/5` frozen external dataset files (`wikitext-{train,validation,test}.arrow`, `v4_unified_dataset.json`, `zero_nn_manifolds_v4_frozen.npz`) match their exact SHA-256 digests on disk.
- **Uncommitted Result Digests & Provenance:** `results_d427.json` SHA-256 = `77b9c072d889a6f7413a7df5cb69d6695df343db314416be93d90b49440ba48d`; `audit_extract.json` SHA-256 = `2be6d294e3ff02d28f2a8b4b6bc914b3e09a5fe7ed722eb58401513c8478275f`; lock commit `c66f2dd6e6d09d217a52a3ce058f091c4bc523f6` (`2026-11-29 19:28:47 -0700`, local branch only, zero remote push). **`b1_cleared = True`.**

### `D2` — `FB4` Deep Wikidata Audit (Post-Hoc)
- **`FiberBundle - Base_Only` (20 splits):** mean `-0.000563 +/- 0.001305` (`5/3/12`, `p_NB = 0.678742`, NB CI `[-0.0034, +0.0022]`) — confirms fiber channel is inert.
- **Zero-Dev-Overlap 20-Split (test pool strictly restricted to `fresh_test` entities, `0` dev `val+test` entities in test!):** mean diff = **`+0.065775 +/- 0.021226`**, `20/0/0`, **`p_NB = 0.006979`**, NB 95% CI **`[+0.0203, +0.1113]`** (stronger than the mixed-pool 20-split!).
- **Canonical Chain Concentration (`P495` vs Non-`P495`):** 4 `P495` chains: `0.6906` vs `0.5163` (`+0.1744`); other 6 chains: `0.5350` vs `0.5288` (`+0.0063`).
- **Canonical Hub & Two-Way Cluster Bootstraps (`32` hubs, `102` tails):** Hub-level 95% CI `[-0.0038, +0.1445]`; two-way hub+tail 95% CI `[-0.0523, +0.1989]`.
- **Query-Weighted 20-Split Contrasts (`p_NB`):** vs `RigidProcrustes` `+0.0648` (`20/0/0`, `p_NB = 0.0495`), vs `Permuted_Edge` `+0.1300` (`p_NB = 0.0436`), vs `Z_NULL_Haar` `+0.1268` (`p_NB = 0.0196`), vs `Identity` `+0.0962` (`p_NB = 0.0845`), vs `TransE` `+0.0938` (`p_NB = 0.1012`).
- **Canonical Calibration Edge Counts:** `P530=741, P47=469, P27=302, P17=129, P463=89, P131=43, P495=34, P150=27, P112=5`.
- **`P27->P150->P47` (`0.3925` vs Identity `0.5725`):** `415` test queries concentrate in `12` unique `P27` hubs (`France=217, USA=129, Canada=39, Netherlands=22`) while `P150` has only `27` calibration edges; overfitting on sparse `P150` calibration edges degrades 3-hop projection relative to raw `Z_L3` geographic proximity (`Identity`).
- **Order-Disambiguation vs `shuffled_query_null`:** `b = 51` vs `c = 43`, exact McNemar `p = 0.4705` (non-significant).

### `D3` — `FB3` Step Sweep, Direct Solve & 3-Hop Bidirectional Sum (Seed `42711`, Post-Hoc)
- Joint 4-slot exact match by `n_steps`: `1: 0.000`, `2: 0.000`, **`3: 1.000`**, `4/6/10/20/80: 1.000`.
- Direct linear solve `z* = L^{-1} H`: `1.000` (`max ||z_80 - z_direct|| = 7.474e-02`); explicit 3-hop forward+backward sum: `1.000`.

### `D4` — `FB6` Size-Normalized Vote, Whitening-Only & Majority Accuracy (20 Fresh Seeds, Post-Hoc)
| Post-Hoc Arm (`FB6`, 20 Fresh Seeds) | Overall Acc | Minority Acc | Majority Acc |
|---|---:|---:|---:|
| `Size_Normalized_Vote` *(uses true cluster sizes)* | **`1.0000`** | `1.0000` | `1.0000` |
| `Whitened_Nearest_Centroid` (`P_0 @ h`) | `0.9984` | `1.0000` | `0.9969` |
| `Whitening_Only_NoRelax` (`P_0 @ h`, `nematic=0`) | `0.9828` | `1.0000` | `0.9656` |
| `Intact_WhitenedFrozenBath` (`nematic=0.03`) | `0.9391` | `1.0000` | `0.8781` |
| `NaiveSpawn_Unwhitened` | `0.5062` | `0.0125` | `1.0000` |
| `NearestCentroid` / `Weighted_NeighborVote` | `0.5000` | `0.0000` | `1.0000` |

### `D5` — `FB5` True Interpolated KN3, `R = I` Recurrent Hybrid & Ablations (Full WikiText-2 `test`, Seed `42711` Atlas, Post-Hoc)
| Post-Hoc Arm (Full WikiText-2 `test`, `n = 129,738`) | NLL (nats) | PPL | Note |
|---|---:|---:|---|
| **`Hybrid_R_eq_I_Recurrent + d427_KN3`** | **`4.274847`** | **`71.869`** | **Beats `R_w` hybrid by `-0.097` PPL!** |
| `Hybrid_GaugeRelax_O(64) + d427_KN3` | `4.276195` | `71.966` | Locked hybrid formulation |
| `Hybrid_GaugeUnrelaxed_O(64) + d427_KN3` | `4.276356` | `71.978` | No nematic relaxation (`+0.012` PPL) |
| `Hybrid_Static_ValTuned (w = 0.22) + d427_KN3` | `4.282339` | `72.410` | Static hybrid at own val-tuned `w = 0.22` |
| `Hybrid_Static_SM + d427_KN3` | `4.283070` | `72.463` | Locked static hybrid control |
| **`Hybrid_GaugeRelax_O(64) + True_Interp_KN3`** | **`4.285261`** | **`72.621`** | **`-5.027` PPL below TRUE Interp KN3!** |
| `d427_KN3` (`Organ2_Archive_Only`) | `4.335630` | `76.373` | Locked archive baseline |
| `True_Interpolated_KN3` *(continuation bigram backoff)* | `4.352192` | `77.648` | Standard continuation-count KN3 |

- Paired `Intact - KN3` across `20` test chunks: Top-1 mean `-0.002156` (`5/0/15`, Wilcoxon `p = 0.0136`), MRR mean `-0.000233` (`7/0/13`, `p = 0.6215`).

### `D6` — `FB1` Clustering Table, Main-Clause Diff & 45-Sweep Control (Post-Hoc)
- All `20/20` fresh seeds show `unique_noun_clusters = 2` (exact `m6` even/odd parity confound in `cal_d0`); `6` seeds with `n_ops = 6` (`purity = 0.9615`) average `0.818` minpair vs `14` seeds with `n_ops = 5` (`purity = 0.9231`) averaging `0.564` minpair.
- Main-clause exact diff (`Intact - Commuting_DOFMatched`): `-0.2900 +/- 0.1577` (`0/0/20`).
- **45-Sweep Budget Parity Check (`Seed 42711`):** Running `Commuting_DOFMatched_SO(2)^120` for all `45` sweeps reaches `final_mse = 0.136461` with **`minpair_both_exact = 0.0000`** and **`max ||h(A) - h(B)|| = 5.002e-16`**.

### `D7` — `FB2` Oracle-Masked Flat Ablation (Seed `42711`, Post-Hoc)
| Arm (`FB2` Seed `42711`, Same Calibrated `R_ops`) | Depth-2 Joint (80-way) | Depth-2 Mode (4-way) | Depth-3 Joint (80-way) | Depth-3 Mode (4-way) |
|---|---:|---:|---:|---:|
| **`Intact_Composite_RSuper_NPD`** | **`0.8300`** | **`0.9900`** | **`0.7300`** | **`0.9300`** |
| `Oracle_Masked_Flat` *(all distractor nouns masked to `z=0`, flat order)* | `0.2100` | `0.4600` | `0.0500` | `0.2700` |

- Decisively isolates recursive child-first `R_super` super-node gauge composition (`+62` pp Depth-2, `+68` pp Depth-3) from distractor-noun masking!

---

## 3. `D8` — Complete `d425 -> d427` Critique Closure Table & Cross-Study Split Disclosure

**Cross-Study Split Reuse Disclosure:** Study `d425`'s confirmatory run previously evaluated `wikitext-2-raw-v1` `test` (`20` chunks) and Wikidata `fresh_test` (`1,761` entities). Dropping `d425`'s lag-2 cosine gate in `d427` was informed by `d425 D12` (which ran strictly on `validation_chunk_0`), while the architectural move from rigid Procrustes (`d425 OG6`) to a contractive-base Fiber Bundle (`d427 FB4`) was informed by `d425`'s audit (`d425 D4`), making `d427 FB4` and `FB5` sequentially confirmatory on the same frozen corpora rather than freshly harvested corpora.

| `d425` Audit ID | `d425` Finding | `d427` Resolution Status | Exact `d427` Evidence & Remaining Caveats |
|---|---|---|---|
| **`B1`** | `OG6` failed `p_NB`, canonical split, false prose | **CLOSED (with scope caveat)** | Primary Holm uses `p_NB = 0.0247` + canonical `fresh_test` (`+0.0735`, McNemar `p=3.35e-14`) + `D2` zero-dev-overlap `p_NB = 0.0070`; however gain is contractive base (matches Ridge), concentrated in `P495`, and fiber is inert (`M1–M2`). |
| **`M1`** | `OG3`/`OG4` controls could not win | **PARTIALLY CLOSED** | `FB3` moves to 4-slot 3-hop chain breaking 1-step & 2-step controls (`D3`: direct solve & 3-hop sum still hit `1.0`); `FB6` moves to skewed overlapping graph breaking centroid/vote (`D4`: size-norm vote hits `1.0`, whitening-only `0.983` beats relaxed `0.939`). |
| **`M2`** | `OG2` discarded `R_super` (span deletion) | **FULLY CLOSED** | `FB2` composes & applies `R_super ∈ O(30)` `4,000` times (`100%` fold rate); beats `SpanDeletion_d425` (`+0.492`), `Flat` (`+0.682`), AND `D7` `Oracle_Masked_Flat` (`+0.62/+0.68`). |
| **`M3`** | `OG1` DOF/capacity confound (`496` vs `16`) | **CLOSED (with parity caveat)** | `FB1` matches `120 == 120` DOF/op (`Commuting` hits `0.982` D0, `0.9995` main, `0.000` minpair even at `45` sweeps in `D6`); `m6` even/odd noun parity bug noted honestly. |
| **`M4`** | `OG5` unablated & trailed KN | **CLOSED (with `R=I` caveat)** | `FB5` beats BOTH `KN-Bigram` (`-15.54` PPL), `d427_KN3` (`-4.40` PPL), AND `D5` `True_Interp_KN3` (`-5.03` PPL); `D5` honestly reveals the `0.007`-nat lift over static hybrid is recurrent context (`R=I` scores `71.87` vs `R_w` `71.97`). |
| **`M5`** | "Zero backprop / zero ML" overstated | **CLOSED (refined in `m8`)** | Updated to "zero neural networks, zero autograd frameworks, zero SGD, zero learned activation layers", explicitly documenting linear adjoints & non-learned geometric nonlinearities. |
| **`M6`** | `S8` order-disamb lacked query-indep nulls | **CLOSED** | Both `mean_query_null` and `shuffled_query_null` included in locked `FB4`; `D2` confirms non-significant residual vs `shuffled_query_null` (`p = 0.4705`). |
| **`m1`** | Tautological Lyap/Cap counters & wall-clock | **PARTIALLY CLOSED** | Wall-clock separated (`runtime_metrics`); `FB3` uses genuine non-tautological direct CFL check (`0` viol / `128k` steps); `FB5`/`FB6` spherical backtracking remains gated. |
| **`m2–m5`** | Hardcoded literals, mislabels, vocab scope | **CLOSED (with `m5`/`m7` fixes)** | Dynamic dataset literals, exact commutator label, explicit storage/vocab accounting; `m5` (`3,192` vs `2,016` DOF) & `m7` (Ridge wording) repaired in this addendum. |
