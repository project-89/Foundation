# Promotion Packet 4c: Tight-Tolerance `Q8` / `D4` / `SO(4)` Non-Abelian Centerpiece Factorial

**Directory:** `/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/`  
**Pre-registration lock:** `PREREG_LOCK.json` (`locked_at_utc = 2026-11-25T18:51:54Z`)  
**Fresh evaluation run:** `results.json` (`started_at_utc = 2026-11-25T18:52:03Z`, `finished_at_utc = 2026-11-25T19:29:11Z`, `2227.8 s`, lock verified at start and end)  
**Fresh sample:** `n = 15` brand-new unused fresh seeds (`311–325`), disjoint from Track 4a (`201–205`), Track 4b (`301–310`), and dev tuning (`101–105`).  
**Report provenance (`R2`):** All tables and headline claim numbers generated from disk by `generate_report.py`, with the subsets listed in `provenance_check.log` reconciled by assertion; remaining prose numbers audit-checked. All quantities not computed inside locked `run_centerpiece.py` are explicitly tagged **`[post-hoc]`**.  
**Physics protocol:** Pure classical damped inertial oscillator Equilibrium Propagation (NumPy + Numba), strictly binary reward `r ∈ {0, 1}`, zero target leakage, zero neural networks or backpropagation.

---

## 1. Executive Summary & Promotable Claim

> **Promotable Claim:** With matched EP gradients (all 9 cells trained real-batch `min_cos >= 0.993`) and `n = 15` fresh seeds under Holm correction (two-sided α = 0.05): on 12-pair $Q_8$, which is a single held-out design up to transposition (`2` masks across `30` splits) whose training data admit a Latin-consistent symmetric completion, `SO(4)`, `M_4(R)` (`R4`), and `U(1)^8` transports adopt a **coset-correct, sign-flipped, non-group completion** (`73.1–100.0%` swapped-order; `85–120/120` center×center flips). `U(2)` does so about half the time (`45.0–47.2%`; `59–61/120`), and `SU(2)` essentially never (`0.0–2.5%`; `<= 3/120`).
>
> This is a difference in *which* completion is adopted, not in how much of $Q_8$ is learned:
> - `SU2__R_lin` is **not above coset chance** (`0.181 [0.071, 0.291]` spans `0.25`, and is far below the `100%` coset accuracy a structure-free Latin solver attains).
> - Only `SU2__H_lin` and `U2__H_lin` have **95% CIs above `0.125`** (while `SU2__R_lin` `0.181` and `U2__R_lin` `0.167` also exceed `0.125` as point estimates).
> - No cell reaches the `0.500` Latin-completion baseline on 12-pair $Q_8$.
>
> **P2–P4 are robust. P1 is marginal** under the locked test (`holm_p = 0.048`; sign test `p = 0.27`; Pratt `p = 0.056`; LOO `p = 0.092` `[post-hoc]`, with under-fit `R4__R_lin` `train_acc = 0.789–0.830`).
>
> **P4** is a `15/15` `SU(2)`×`SO(4)` crossover (`+0.854`, `holm_p = 0.000244`). Its $D_4$ arm is fixed by representation theory (positive control). Its informative form is the **8-pair stratum**, where Latin constraints determine `>= 97.5%` of held-out labels in both groups (`97.5%` on $Q_8$, `99.2%` on $D_4$), so a wrong sign contradicts an entry already implied by Latin constraints. There (`[post-hoc]`), `SU2__R_lin` respects the implied sign on $Q_8$ (`99.5%`) more than on $D_4$ (`81.8%`), and `SO4__R_lin` shows the reverse (`51.0%` vs `98.4%`). `SO4__R_lin`'s selected config (`cfg 4`) was the best of three tested on $D_4$ in dev, where $D_4$ accuracy ranged `0.52–1.00` across configs (even the worst, `0.516`, stays well above `SU2__R_lin`'s fresh $D_4$ `0.182`).

Key verified findings:

1. **Track 4b Gradient-Fidelity Confound Closed:** Tightening relaxation (`PROD_TOL = 1e-6`, `PROD_BETA = 0.01`, `PROD_FREE_STEPS = PROD_NUDGE_STEPS = 2500`, `EVAL_TOL = 1e-6`, `EVAL_MAX_STEPS = 3000`) achieves trained real-batch finite-β EP gradcheck `min_cos >= 0.99317` across ALL 9 cells (`8/9` cells `>= 0.99975`; `R4__R_lin`: `0.99317` with `rel_err = 0.161` at Q8 sw200, `0.99995` with `rel_err = 0.010` at Q8 sw600, and `0.99887` with `rel_err = 0.052` at D4 sw600). Exact embedding-Gram normalization (`SU(2): 4×`, `U(2): 2×`, `SO(4)/R4: 1×`; `H_lin: 4×`, `R_lin: 1×`) equalizes ambient $M_4(\mathbb{R})$ step sizes across transports (while gradient fidelity itself comes strictly from the tighter `tol`, `beta`, and step budget).
2. **Primary Pre-Registered Holm Family (`P1–P4`, `n = 15`, 2-sided exact paired Wilcoxon):**
   - **P1** (`(SU2__R_lin − R4__R_lin)` on 12-pair $Q_8$): `+0.1354 ± 0.2262`, `95% t-CI [+0.010, +0.261]`, `9/15` pos / `4/15` neg / `2` tie, `p = 0.047852`, **`holm_p = 0.047852`** (`tie-perm p = 384/8192 = 0.046875` `[post-hoc]`) — **REJECT** *(marginal under locked test — see §4 sensitivity)*.
   - **P2** (`(SU2__H_lin − R4__H_lin)` on 12-pair $Q_8$): `+0.3104 ± 0.2147`, `95% t-CI [+0.192, +0.429]`, `13/15` pos / `0/15` neg / `2` tie, `p = 0.000244`, **`holm_p = 0.000732`** (`tie-perm p = 2/8192 = 0.000244` `[post-hoc]`) — **REJECT** *(robust)*.
   - **P3** (`(SU2__R_lin − SO4__R_lin)` on 12-pair $Q_8$ (subgroup restriction `SU(2) ⊂ SO(4)`)†): `+0.1458 ± 0.1989`, `95% t-CI [+0.036, +0.256]`, `12/15` pos / `1/15` neg / `2` tie, `p = 0.006104`, **`holm_p = 0.012207`** (`tie-perm p = 46/8192 = 0.005615` `[post-hoc]`) — **REJECT** *(robust)*.
   - **P4** (`[(SU2__R_lin − SO4__R_lin)_Q8] − [(SU2__R_lin − SO4__R_lin)_D4]` (overall balanced)): `+0.8542 ± 0.2333`, `95% t-CI [+0.725, +0.983]`, `15/15` pos / `0/15` neg / `0` tie, `p = 0.000061`, **`holm_p = 0.000244`** (`tie-perm p = 2/32768 = 0.000061` `[post-hoc]`) — **REJECT** *(robust)*.
3. **Subgroup Restriction Inside Compact Lie Groups (`SU(2) ⊂ SO(4)`):** Compact `SO(4)` (`min det = 1.000000`, `wd_op = 0`, `cos = 1.00000`, $Q_8$ overall `train_acc = 0.997` for `SO4__H_lin` and `1.000` for `SO4__R_lin`) contains `SU(2)_L` (hence faithful $Q_8$) and also faithful $D_4$ via $\rho \oplus \rho$ (whereas $D_4$ does not embed faithfully in `SU(2)`). Yet `SO(4)` achieves `100.0%` coset accuracy on 12-pair $Q_8$ while flipping the central sign on `480/480` (`SO4__H_lin`) and `463/480` (`SO4__R_lin`) items (including `120/120` and `112/120` center×center `1·1 = −1` flips). Conversely, `SO(4)` reaches `0.814` (`H_lin`) and `0.722` (`R_lin`) overall on $D_4$. Compactness alone does not prevent 12-pair $Q_8$ sign collapse.
4. **Coset vs. Sign Decomposition Reframing (`M3`, `R1`):** On 12-pair $Q_8$, `P1` and `P3` measure that `SU(2)` never adopts the sign-flipped completion at `R_lin` (`0/360`) and essentially never at `H_lin` (`9/360`) — **not** that `SU2__R_lin` learns more of $Q_8$'s quotient structure (`SU2__R_lin` coset accuracy is `0.181 [0.071, 0.291]`, not above `0.25` coset chance and far below the `100%` coset accuracy of both `SO(4)` and a structure-free Latin solver). Meanwhile, `U2__H_lin` (compact Lie group containing `SU(2)`) reaches the highest overall $Q_8$ accuracy (`0.582`), and `U2__R_lin` (`0.167`) is statistically indistinguishable from `SU2__R_lin` (`0.181`, `p = 0.787` `[exploratory]`) on 12-pair $Q_8$.
5. **Mechanism Status (`M5`, `M6`):** Two competing accounts for why `SU(2)` resists the 12-pair $Q_8$ shortcut remain open: **(a) maximal-torus rank capacity** (`rank(SU(2)) = 1` gives `4` commuting phases across `4` channels vs `rank(U(2)) = rank(SO(4)) = 2` giving `8 = U1_ch8` commuting phases — an untested confound that alone cannot explain why `U(2)` has `45.0–47.2%` swapped-order vs `SO(4)` `97.5–100.0%`) and **(b) subgroup geometry / Frobenius–Schur structure**. Separating them requires a future pre-registered rank-matched control (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`). On 12-pair $D_4$, `SU(2)`'s homomorphism destruction (`opt_anti = 0.939–0.955` vs `0.558` for `SO4__H_lin`) and wrong-coset scatter (`axis = 0.121–0.277`) are **consistent with Opus MF-3** (not an independent confirmation, since the $D_4$ obstruction is algebraically predetermined).

---

## 2. Experimental Design, Dev Selection & `SO(4)` Sensitivity (`M8`, `M9`, `R4`)

All 8 factorial cells share the exact same state space (`n_ch = 4` channels of $\mathbb{R}^4$, `D_T2 = 16`, `D_mouth = 32`), identical $\mathbb{R}^4$-norm quartic Landau potential ($\mu = -0.35, g = -1.0$), identical shared orthonormal $\mathbb{R}^{32}$ codebook per seed, and bit-for-bit identical Numba damped inertial oscillator relaxation kernel (`_nb_relax_r4_unified`). Left-input states $u(g_1)$ live on $S^3$ (`3` DOF/sym-ch) identically across `{SU2, U2, SO4}` and in $\mathbb{R}^4$ (`4` DOF/sym-ch) for `R4`. Transport operators form a strictly nested hierarchy in $M_4(\mathbb{R})$:

$$\Phi_{\mathbb{C}}(\Psi(SU(2)))\;[3] \;\subset\; \Phi_{\mathbb{C}}(U(2))\;[4] \;\subset\; SO(4)\;[6] \;\subset\; M_4(\mathbb{R})\;[16].$$

`SO(4)` is initialized Haar-uniformly on $SO(4)$ (`det = +1`), projected via $\frac{1}{2}(G - M G^T M)$, and retracted via Kabsch/SVD polar projection (`min det = 1.000000` across all `330` `SO4` episodes). `R4` starts from the same Haar $SO(4)$ distribution and evolves freely in $M_4(\mathbb{R})$ (with optional `wd_op`).

**Readout alignment disclosure (`M9`):** `R_lin` (`M_4(R)` blocks, `512` params) is the representation-neutral readout. **`H_lin` is NOT neutral**: its blocks use the quaternion algebra $\Phi_{\mathbb{C}}(\Psi(\mathbb{H}))$ in the *exact same embedding* as `SU(2)` transport, making `SU2__H_lin` a quaternion-native architecture (so `P2` compares a quaternion-native cell against `R4__H_lin`, whereas `P1`, `P3`, and `P4` hold the neutral readout `R_lin` fixed).

**Split-mask structure (`[post-hoc]`):** Across the `15` fresh seeds (`30` splits/stratum), `8-pair` masks are nearly all distinct (`Q8: 30/30`, `D4: 29/30`), whereas `12-pair` masks take only **`2` distinct patterns on $Q_8$ and `2` on $D_4$** — verified programmatically to be exact transposes of each other on both groups, with verified per-seed unique mask count `[2]` ($Q_8$) and `[2]` ($D_4$). Thus P1–P3 generalize over seeds, codebooks, initializations, and stochastic trajectories, but rest on a single held-out 12-pair design up to transposition.

### 2A. Frozen Dev-Selected Hyperparameters (`dev_sweep.json`, strictly dev seeds `101–105`, $Q_8$ only)

Selection rule (hashed `dev_sweep.py`): Stage 1 evaluated every grid config on dev seeds `101–103` (`1× 8-pair + 1× 12-pair` $Q_8$) and disqualified configs with dev-101 12-pair real-batch trained gradcheck `min_cos < 0.99`; Stage 2 expanded the top 2 passing configs to dev seeds `101–105`, ranking by `(mean_ho, mean_ho_12pair, mean_rev_both, mean_tr)` (note: this rule did not enforce a `train_acc` floor, which allowed under-fit `R4__R_lin` `cfg 6` to win). *Comment nit disclosure:* a code comment in hashed `dev_sweep.py` states the `R4` `lr_op` grid ends at `2.50`; the actual grid maximum in `dev_sweep.py` / `dev_sweep.json` is `2.40` (5.33× over the `0.45` minimum). All cells used `sweeps = 600`, `beta = 0.01`, `neg_scale = 0.35`.

| Cell | `op_dof` | `w_params` | `gram_R / gram_W` | `cfg` | `lr_W` | `lr_op` | `wd_W` | `wd_op` | `temp` | Dev5 $Q_8$ (8p / 12p) | Dev5 `tr` | Dev101 `min_cos` |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| `SU2__H_lin` | 192 | 128 | 4 / 4 | 0 | 0.45 | 1.00 | 0.015 | 0.00 | 0.10 | 0.637 (0.900 / 0.375) | 0.985 | 0.99999 |
| `SU2__R_lin` | 192 | 512 | 4 / 1 | 5 | 0.16 | 2.20 | 0.050 | 0.00 | 0.12 | 0.562 (0.825 / 0.300) | 0.985 | 1.00000 |
| `SO4__H_lin` | 288 | 128 | 1 / 4 | 2 | 0.40 | 3.00 | 0.020 | 0.00 | 0.10 | 0.350 (0.700 / 0.000) | 1.000 | 1.00000 |
| `SO4__R_lin` | 288 | 512 | 1 / 1 | 4 | 0.08 | 5.20 | 0.100 | 0.00 | 0.10 | 0.275 (0.550 / 0.000) | 1.000 | 1.00000 |
| `U2__H_lin` | 224 | 128 | 2 / 4 | 5 | 0.55 | 2.40 | 0.010 | 0.00 | 0.12 | 0.575 (0.925 / 0.225) | 0.996 | 0.99999 |
| `U2__R_lin` | 224 | 512 | 2 / 1 | 5 | 0.16 | 2.20 | 0.050 | 0.00 | 0.12 | 0.487 (0.900 / 0.075) | 0.979 | 1.00000 |
| `R4__H_lin` | 640 | 128 | 1 / 4 | 1 | 0.45 | 0.70 | 0.020 | 0.04 | 0.10 | 0.306 (0.588 / 0.025) | 0.952 | 0.99994 |
| `R4__R_lin` | 640 | 512 | 1 / 1 | 6 | 0.14 | 1.20 | 0.060 | 0.03 | 0.12 | 0.331 (0.650 / 0.013) | 0.896 | 0.99996 |
| `U1_ch8` | 128 | 256 | 1 / 1 | 2 | 0.10 | 1.80 | 0.100 | 0.00 | 0.10 | 0.406 (0.812 / 0.000) | 1.000 | 1.00000 |

### 2B. `SO(4)` Dev Hyperparameter Sensitivity: $Q_8$ AND $D_4$ (`M8`, `R4`, directly from `dev_sweep.json['cells']`)

**Grid-corner disclosure (`M8`):** `SO4__R_lin` selected `cfg 4`, which sits at a grid corner on **three axes** (`lr_op = 5.20` max, `lr_W = 0.08` min, `wd_W = 0.100` max). On $Q_8$ (dev seeds `101–103`), **every single `SO(4)` configuration across the entire 5.2× `lr_op` range (`1.00–5.20`) achieved `tr >= 0.972`, `cos >= 0.999940` (`0.99994` rounded), and collapsed on 12-pair $Q_8$ (`ho12 = 0.000–0.062`, `comm12 = 0.806–1.000`)**:

#### `SO(4)` $Q_8$ Dev Grid (dev seeds `101–103`, all 6 configs per cell)

| Cell | `cfg` | Selected? | `lr_W` | `lr_op` | `wd_W` | `temp` | Dev3 `8-pair` | Dev3 `12-pair` | Dev3 `comm12` | Dev3 `tr` | Dev101 `min_cos` |
|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SO4__H_lin` | 0 | no | 0.45 | 1.00 | 0.015 | 0.10 | 0.250 | 0.000 | 0.972 | 0.983 | 0.99994 |
| `SO4__H_lin` | 1 | no | 0.40 | 1.80 | 0.020 | 0.10 | 0.500 | 0.000 | 1.000 | 0.986 | 1.00000 |
| `SO4__H_lin` | 2 | **YES** | 0.40 | 3.00 | 0.020 | 0.10 | 0.667 | 0.000 | 1.000 | 1.000 | 1.00000 |
| `SO4__H_lin` | 3 | no | 0.50 | 4.20 | 0.015 | 0.10 | 0.479 | 0.000 | 1.000 | 0.997 | 1.00000 |
| `SO4__H_lin` | 4 | no | 0.32 | 5.20 | 0.025 | 0.10 | 0.354 | 0.000 | 1.000 | 0.972 | 1.00000 |
| `SO4__H_lin` | 5 | no | 0.55 | 2.40 | 0.010 | 0.12 | 0.500 | 0.000 | 1.000 | 0.990 | 1.00000 |
| `SO4__R_lin` | 0 | no | 0.14 | 1.00 | 0.060 | 0.10 | 0.250 | 0.000 | 0.889 | 0.997 | 1.00000 |
| `SO4__R_lin` | 1 | no | 0.12 | 1.80 | 0.080 | 0.10 | 0.208 | 0.062 | 0.806 | 1.000 | 1.00000 |
| `SO4__R_lin` | 2 | no | 0.12 | 3.00 | 0.080 | 0.10 | 0.396 | 0.042 | 0.917 | 1.000 | 1.00000 |
| `SO4__R_lin` | 3 | no | 0.10 | 4.20 | 0.080 | 0.10 | 0.458 | 0.042 | 1.000 | 1.000 | 1.00000 |
| `SO4__R_lin` | 4 | **YES** | 0.08 | 5.20 | 0.100 | 0.10 | 0.521 | 0.000 | 1.000 | 1.000 | 1.00000 |
| `SO4__R_lin` | 5 | no | 0.16 | 2.20 | 0.050 | 0.12 | 0.333 | 0.000 | 0.972 | 1.000 | 1.00000 |

#### `SO(4)` $D_4$ Dev Sensitivity (`R4`, dev seeds `101–102`, all 3 tested configs per cell from `d4_dev_sensitivity_sf3`)

**$D_4$ configuration dependence disclosure (`R4`):** Hyperparameters were selected on $Q_8$ only (so there is no $D_4$ selection bias), but `SO(4)`'s $D_4$ magnitude depends substantially on configuration: for `SO4__R_lin`, the $Q_8$-selected corner `cfg 4` happened to be the best of the 3 configs tested on $D_4$ in dev (`1.000` vs `0.688` for `cfg 5` and `0.516` for `cfg 0`), whereas for `SO4__H_lin` the $Q_8$ winner `cfg 2` (`0.750`) trailed `cfg 5` (`1.000`). Crucially, P4's sign is unaffected: even the worst `SO4__R_lin` dev config (`0.516`) stays well above `SU2__R_lin`'s fresh $D_4$ score (`0.182`).

| Cell | `cfg` | Q8 Winner? | `lr_W` | `lr_op` | `wd_W` | `temp` | Dev2 $D_4$ Overall | Dev2 $D_4$ `8-pair` | Dev2 $D_4$ `12-pair` | Dev2 $D_4$ `tr` |
|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SO4__H_lin` | 0 | no | 0.45 | 1.00 | 0.015 | 0.10 | 0.672 | 0.750 | 0.594 | 0.995 |
| `SO4__H_lin` | 2 | **YES** | 0.40 | 3.00 | 0.020 | 0.10 | 0.750 | 0.969 | 0.531 | 1.000 |
| `SO4__H_lin` | 5 | no | 0.55 | 2.40 | 0.010 | 0.12 | 1.000 | 1.000 | 1.000 | 1.000 |
| `SO4__R_lin` | 0 | no | 0.14 | 1.00 | 0.060 | 0.10 | 0.516 | 0.625 | 0.406 | 0.995 |
| `SO4__R_lin` | 4 | **YES** | 0.08 | 5.20 | 0.100 | 0.10 | 1.000 | 1.000 | 1.000 | 1.000 |
| `SO4__R_lin` | 5 | no | 0.16 | 2.20 | 0.050 | 0.12 | 0.688 | 0.875 | 0.500 | 1.000 |

**`R4` dev `lr_op` & `wd_op` sensitivity (`SF-2`):** Across all 7 configs spanning `lr_op ∈ [0.45, 2.40]` on dev seeds `101–103`, `R4__R_lin` never exceeded `0.125` on 12-pair $Q_8$ (`comm12 = 0.583–0.917`), and with `wd_op = 0.00` (`cfg 5`, `cos = 1.00000`), `R4__R_lin` scored `0.042` (`tr = 1.000`) and `R4__H_lin` scored `0.062` (`tr = 0.955`) on 12-pair $Q_8$.

---

## 3. Gradient-Fidelity & Relaxation Convergence Verification (All 9 Cells)

Exact finite-difference EP gradchecks (`12` random tangent directions per block `W`, `U_tan`, `R_tan`) were evaluated at untrained init (`ideal` $\beta=10^{-3}, \text{tol}=10^{-12}$ and `prod` $\beta=0.01, \text{tol}=10^{-6}$), on a **real 48-pair training batch** of fresh seed `311` 12-pair $Q_8$ at sweep 200 (`prod`) and sweep 600 (`ideal` + `prod`), and on a **real 48-pair training batch** of fresh seed `311` 12-pair $D_4$ at sweep 600 (`prod`).

| Cell | Init `id` cos | Init `pr` cos (rel) | Q8 12p sw200 `pr` cos (rel) | Q8 12p sw600 `id` cos | Q8 12p sw600 `pr` cos (rel) | D4 12p sw600 `pr` cos (rel) | Max `p95_nudge` | Max `max_nudge` (`eps>1e-6`) `[post-hoc]` | Max `eval_res` | `R4` clips |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 1.00000 | 1.00000 (0.002) | 1.00000 (0.002) | 1.00000 | 1.00000 (0.003) | 1.00000 (0.002) | 1.0e-06 | 1.0e-06 (0/165) | 1.0e-06 | 0 |
| `SU2__R_lin` | 1.00000 | 1.00000 (0.002) | 1.00000 (0.002) | 1.00000 | 1.00000 (0.001) | 1.00000 (0.001) | 1.0e-06 | 5.9e-03 (44/165) | 1.0e-06 | 0 |
| `SO4__H_lin` | 1.00000 | 1.00000 (0.001) | 1.00000 (0.001) | 1.00000 | 1.00000 (0.001) | 1.00000 (0.001) | 1.0e-06 | 1.0e-06 (0/165) | 1.0e-06 | 0 |
| `SO4__R_lin` | 1.00000 | 1.00000 (0.002) | 1.00000 (0.001) | 1.00000 | 1.00000 (0.003) | 1.00000 (0.002) | 1.0e-06 | 2.2e-05 (4/165) | 1.0e-06 | 0 |
| `U2__H_lin` | 1.00000 | 1.00000 (0.001) | 1.00000 (0.001) | 1.00000 | 0.99997 (0.010) | 1.00000 (0.001) | 1.0e-06 | 1.0e-06 (0/165) | 1.0e-06 | 0 |
| `U2__R_lin` | 1.00000 | 1.00000 (0.001) | 0.99999 (0.004) | 1.00000 | 1.00000 (0.002) | 1.00000 (0.001) | 1.0e-06 | 2.3e-03 (43/165) | 1.0e-06 | 0 |
| `R4__H_lin` | 1.00000 | 1.00000 (0.003) | 0.99975 (0.023) | 1.00000 | 0.99975 (0.024) | 0.99999 (0.007) | 1.0e-06 | 8.7e-03 (165/165) | 3.0e-05* | 0 |
| `R4__R_lin` | 1.00000 | 1.00000 (0.001) | 0.99317 (0.161) | 1.00000 | 0.99995 (0.010) | 0.99887 (0.052) | 1.0e-06 | 2.3e-02 (162/165) | 1.0e-06 | 0 |
| `U1_ch8` | 1.00000 | 1.00000 (0.001) | 1.00000 (0.003) | 1.00000 | 1.00000 (0.002) | 1.00000 (0.001) | 1.0e-06 | 2.4e-06 (1/165) | 1.0e-06 | 0 |

**Honest convergence disclosures (`SF-5`, `M2`):**
- **Gradcheck scope & `rel_err`:** Each cell has 1 checkpoint per sweep (`seed 311, split 2`, 12 directions/block). At `R4__R_lin` Q8 sw200, `min_cos = 0.99317` carries `max rel_err = 0.161` (`W` block `rel_err = 0.104`), dropping to `0.010` at Q8 sw600 (`0.99887`, `rel_err = 0.052` at D4 sw600). All compact arms (`SU2`, `SO4`, `U2`, `U1`) stay at `rel_err <= 0.010` everywhere.
- **Training residuals (`p95` vs per-episode `max`, `[post-hoc]`):** Across all `1,485` fresh episodes, `p95_free_res` and `p95_nudge_res` are `<= 1.0e-6` in **100%** of episodes (bounding the share of exceeding sweeps at `<= 5%` per episode; per-sweep cap-hit counts were not separately logged). Per-episode `max_nudge_res > 1e-6` occurs in `0/165` episodes for `SU2__H_lin`, `SO4__H_lin`, and `U2__H_lin`; `1/165` (`2.4e-06`) for `U1_ch8`; `4/165` (`2.2e-05`) for `SO4__R_lin`; `43/165` (`2.3e-03`) for `U2__R_lin`; `44/165` (`5.9e-03`) for `SU2__R_lin`; **`162/165` (`2.3e-02`) for `R4__R_lin`**; and **`165/165` (`8.7e-03`) for `R4__H_lin`**.
- **Eval-cap hits (`*`, `[post-hoc]`):** `8/9` cells converged `<= 1.0e-6` on 100% of eval calls. `R4__H_lin` hit `EVAL_MAX_STEPS = 3000` on `3/60` $Q_8$ splits (`max = 3.01e-05`) and `1/60` $D_4$ splits (`max = 1.35e-06`); this is immaterial to `P2` (`13/0/2` signs, `R4__H_lin <= 0.125` on every seed). `R4` spectral clipping never triggered (`0` hits; max spectral norm `1.664 < 4.0`).

---

## 4. Primary Pre-Registered Holm-Bonferroni Results & P1 Sensitivity (`M1`, `M4`, `M5`, `M6`)

Unit of analysis: independent fresh seed mean (`n = 15`, seeds `311–325`). Locked primary test: exact **two-sided** paired Wilcoxon signed-rank test (`zero_method='wilcox'`, `method='exact'`), Holm-Bonferroni corrected across `m = 4` contrasts at α = 0.05. Confidence intervals: seed-level Student-t 95% CI (`df = 14`) only. All primary statistics below were independently re-derived from per-seed `summary` vectors inside `generate_report.py` and verified to `< 1e-12`.

| ID | Pre-Registered Contrast | Mean Diff ± SD | Median [IQR] | Seed 95% t-CI | + / − / 0 | `W` | Locked `p` | Holm `p` | Reject | Status |
|---|---|---:|:---:|:---:|:---:|---:|---:|---:|:---:|---|
| **P1** | `(SU2__R_lin − R4__R_lin)` on 12-pair $Q_8$ | `+0.1354 ± 0.2262` | `+0.0625 [-0.0156, +0.2969]` | `[+0.0102, +0.2607]` | `9 / 4 / 2` | `17.0` | `0.047852` | **`0.047852`** | **YES** | **Marginal** (see below) |
| **P2** | `(SU2__H_lin − R4__H_lin)` on 12-pair $Q_8$ | `+0.3104 ± 0.2147` | `+0.3125 [+0.1562, +0.4375]` | `[+0.1915, +0.4293]` | `13 / 0 / 2` | `0.0` | `0.000244` | **`0.000732`** | **YES** | **Robust** |
| **P3** | `(SU2__R_lin − SO4__R_lin)` on 12-pair $Q_8$ (subgroup restriction `SU(2) ⊂ SO(4)`)† | `+0.1458 ± 0.1989` | `+0.0625 [+0.0312, +0.2812]` | `[+0.0357, +0.2560]` | `12 / 1 / 2` | `8.0` | `0.006104` | **`0.012207`** | **YES** | **Robust** |
| **P4** | `[(SU2__R_lin − SO4__R_lin)_Q8] − [(SU2__R_lin − SO4__R_lin)_D4]` (overall balanced) | `+0.8542 ± 0.2333` | `+0.8750 [+0.6641, +1.0391]` | `[+0.7250, +0.9834]` | `15 / 0 / 0` | `0.0` | `0.000061` | **`0.000244`** | **YES** | **Robust** |

*†P3 relabeling footnote:* In `PREREG_LOCK.json`, P3 was titled "Lie-Group vs Compactness on Q8 12-pair at fixed R_lin (SU2 vs SO4)". Because `SU(2)` and `SO(4)` are both compact Lie groups, this report relabels P3 as "subgroup restriction within compact Lie groups (`SU(2) ⊂ SO(4)`)"; the mathematical contrast `(SU2__R_lin − SO4__R_lin)` on 12-pair $Q_8$ is completely unchanged.

### 4A. Tie-Handling & Fragility Sensitivity Suite (`M4`, `[post-hoc]`)

SciPy's `wilcoxon(..., method='exact')` drops zero differences and computes exact p-values against the no-ties null, even though seed means lie on multiples of `1/32` and have ties. Below we report the **exact tie-corrected permutation p-value** (enumerating all $2^{n_{\text{nz}}}$ sign assignments on the tied rank vector), exact two-sided sign test, Pratt zero-handling test, paired Student-t test, and worst leave-one-seed-out (LOO) exact Wilcoxon p-value:

| ID | Tie-corrected exact perm `p` | Sign test `p` | Pratt zero `p` | Paired t-test `p` | Worst LOO exact `p` |
|---|---:|---:|---:|---:|---|
| **P1** | `384/8192 = 0.046875` | `0.2668` | `0.05623` | `0.03603` | `0.09229` (tied across 5 seeds: `311` (+0.500), `315` (+0.500), `318` (+0.219), `321` (+0.375), `324` (+0.469)) |
| **P2** | `2/8192 = 0.000244` | `0.0002` | `0.00086` | `0.00007` | `0.00049` (tied across all 13 positive seeds) |
| **P3** | `46/8192 = 0.005615` | `0.0034` | `0.00567` | `0.01313` | `0.01221` (tied across 5 seeds: `311` (+0.500), `315` (+0.344), `318` (+0.219), `321` (+0.344), `324` (+0.531)) |
| **P4** | `2/32768 = 0.000061` | `0.0001` | `0.00065` | `0.00000` | `0.00012` (tied across all 15 positive seeds) |

**Why P1 is explicitly labeled marginal (`M4`):** P1 clears Holm α = 0.05 by only `0.0021` (`holm_p = 0.0479`; tie-corrected permutation `p = 0.0469`). Under the sign test (`9` vs `4`, `p = 0.2668`), Pratt zero-handling (`p = 0.05623`), or dropping **any of 5 tied seeds** (`311`, `315`, `318`, `321`, `324`; LOO `p = 0.09229`), P1 becomes non-significant. Moreover, P1's comparator `R4__R_lin` is under-fit (`train_acc = 0.789` on $Q_8$ overall, `0.830` on 12-pair $Q_8$, `0.603` on random table). **P3** (`SU2__R_lin − SO4__R_lin`, `SO4__R_lin` `train_acc = 1.000`, `cos = 1.00000`, `holm_p = 0.0122`, `12/1/2` signs) is the strictly cleaner and stronger neutral-readout test.

### 4B. Arm Decomposition & Interpretation of P4 (`M6`, `[exploratory]`)

**Algebraic predetermination of the $D_4$ arm (`M6`):** Because $s$ and $sr$ are involutions in $D_4$ and $-I$ is $SU(2)$'s unique involution, every homomorphism $D_4 \to SU(2)$ sends both generators into $\{\pm I\}$ and therefore factors through the abelianization $D_4 / Z(D_4)$ with image in $\{\pm I\}^n$; $SU(2)^n$ cannot faithfully carry $D_4$'s central sign. Consequently, **P4 is NOT a symmetric double dissociation with two unconstrained arms — it is a robust `15/15` `SU(2)`-vs-`SO(4)` crossover whose $D_4$ arm is the algebraically expected positive control and whose informative empirical arm is $Q_8$.**

| `SU2 vs SO4` Decomposition (`[exploratory]`) | Mean Diff ± SD | Seed 95% t-CI | + / − / 0 | Two-sided `p` | BH-FDR `q` (39 tests) `[post-hoc]` |
|---|---:|:---:|:---:|---:|---:|
| P4 $Q_8$ arm (overall, `R_lin`): `SU2__R_lin − SO4__R_lin` | `+0.3146 ± 0.1137` | `[+0.252, +0.378]` | `15 / 0 / 0` | `0.000061` | `0.000149` |
| P4 $D_4$ arm (overall, `R_lin`, positive control): `SU2__R_lin − SO4__R_lin` | `-0.5396 ± 0.2382` | `[-0.671, -0.408]` | `0 / 15 / 0` | `0.000061` | `0.000149` |
| P4 stratified `8-pair` (`R_lin`) | `+1.0354 ± 0.2119` | `[+0.918, +1.153]` | `15 / 0 / 0` | `0.000061` | `0.000149` |
| P4 stratified `12-pair` (`R_lin`) | `+0.6729 ± 0.3457` | `[+0.481, +0.864]` | `15 / 0 / 0` | `0.000061` | `0.000149` |
| Mirror at `H_lin`: `[(SU2 − SO4)_Q8] − [(SU2 − SO4)_D4]` | `+0.9458 ± 0.2604` | `[+0.802, +1.090]` | `15 / 0 / 0` | `0.000061` | `0.000149` |
| Mirror `H_lin` $Q_8$ 12-pair: `SU2__H_lin − SO4__H_lin` | `+0.3479 ± 0.2093` | `[+0.232, +0.464]` | `14 / 0 / 1` | `0.000122` | `0.000264` |
| Mirror `H_lin` $D_4$ overall: `SU2__H_lin − SO4__H_lin` | `-0.7365 ± 0.1853` | `[-0.839, -0.634]` | `0 / 15 / 0` | `0.000061` | `0.000149` |
| Marginal `{H_lin, R_lin}` crossover `SU2 vs SO4` | `+0.9000 ± 0.1563` | `[+0.813, +0.987]` | `15 / 0 / 0` | `0.000061` | `0.000149` |

---

## 5. Full 4×2 Factorial + `U1_ch8` Accuracy & Deterministic Baselines (`M1`, `M7`, `M9`, `R3`)

All accuracy values are seed-level means with unconstrained seed-level Student-t 95% CIs (`df = 14`; unconstrained symmetric t-CIs near `0` or `1` can mathematically extend slightly outside `[0, 1]` and are shown unclipped for exact reproducibility against `results.json`).

| Cell | $Q_8$ Overall | $Q_8$ 8-pair | $Q_8$ 12-pair | $D_4$ Overall | $D_4$ 8-pair | $D_4$ 12-pair | $\mathbb{Z}_4 \times \mathbb{Z}_2$ | Random 8×8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | `0.515 [0.433, 0.596]` | `0.681 [0.583, 0.779]` | `0.348 [0.232, 0.464]` | `0.077 [0.047, 0.107]` | `0.129 [0.080, 0.178]` | `0.025 [-0.003, 0.053]` | `0.494 [0.354, 0.633]` | `0.129 [0.091, 0.167]` |
| `SU2__R_lin` | `0.548 [0.493, 0.603]` | `0.915 [0.871, 0.958]` | `0.181 [0.071, 0.291]` | `0.182 [0.138, 0.226]` | `0.365 [0.277, 0.453]` | `0.000 [0.000, 0.000]` | `0.740 [0.628, 0.851]` | `0.154 [0.132, 0.176]` |
| `SO4__H_lin` | `0.305 [0.264, 0.346]` | `0.610 [0.528, 0.693]` | `0.000 [0.000, 0.000]` | `0.814 [0.724, 0.903]` | `0.956 [0.917, 0.995]` | `0.671 [0.518, 0.824]` | `0.946 [0.892, 1.000]` | `0.142 [0.078, 0.205]` |
| `SO4__R_lin` | `0.233 [0.201, 0.266]` | `0.431 [0.369, 0.494]` | `0.035 [0.002, 0.069]` | `0.722 [0.614, 0.829]` | `0.917 [0.856, 0.978]` | `0.527 [0.354, 0.700]` | `0.812 [0.710, 0.915]` | `0.138 [0.090, 0.185]` |
| `U2__H_lin` | `0.582 [0.514, 0.650]` | `0.898 [0.831, 0.965]` | `0.267 [0.152, 0.381]` | `0.479 [0.400, 0.559]` | `0.806 [0.718, 0.895]` | `0.152 [0.052, 0.253]` | `0.963 [0.932, 0.993]` | `0.092 [0.055, 0.128]` |
| `U2__R_lin` | `0.441 [0.354, 0.527]` | `0.715 [0.620, 0.809]` | `0.167 [0.060, 0.273]` | `0.447 [0.374, 0.519]` | `0.781 [0.706, 0.857]` | `0.113 [-0.002, 0.227]` | `0.896 [0.831, 0.960]` | `0.125 [0.066, 0.184]` |
| `R4__H_lin` | `0.317 [0.280, 0.353]` | `0.596 [0.519, 0.673]` | `0.037 [0.012, 0.063]` | `0.668 [0.580, 0.755]` | `0.852 [0.791, 0.913]` | `0.483 [0.329, 0.637]` | `0.802 [0.744, 0.860]` | `0.154 [0.104, 0.205]` |
| `R4__R_lin` | `0.285 [0.239, 0.331]` | `0.525 [0.454, 0.596]` | `0.046 [0.012, 0.080]` | `0.591 [0.491, 0.690]` | `0.715 [0.632, 0.797]` | `0.467 [0.326, 0.608]` | `0.721 [0.618, 0.824]` | `0.133 [0.092, 0.174]` |
| `U1_ch8` | `0.314 [0.260, 0.367]` | `0.623 [0.517, 0.728]` | `0.004 [-0.005, 0.013]` | `0.352 [0.310, 0.394]` | `0.702 [0.617, 0.788]` | `0.002 [-0.002, 0.007]` | `0.950 [0.880, 1.020]` | `0.154 [0.107, 0.201]` |

### 5A. Per-Split Deterministic Baselines — Why Naive `0.125` Is Not the No-Structure Null (`M7`, `R3`, `[post-hoc]`)

Naive uniform guessing (`1/8 = 0.125`) is **not** an adequate structural null on balanced Latin-square Cayley tables (all 5-field split fingerprints cross-checked against `raw_runs` split metadata, and 100% Latin coset determination on 12-pair asserted directly for both $Q_8$ and $D_4$):

| Baseline (zero group structure) | $Q_8$ 8-pair | $Q_8$ 12-pair | $D_4$ 8-pair | $D_4$ 12-pair | Interpretation |
|---|---:|---:|---:|---:|---|
| Row/column frequency memorizer | `0.000` | `0.000` | `0.000` | `0.000` | True held-out label never appears in same training row or col (`SU2__R_lin = 0/480` on 12p $D_4$ matches this fingerprint). |
| Latin-square uniquely forced cells | `0.9750` | `0.0000` | `0.9917` | `0.0000` | Naked-single Latin propagation alone fixes `97.5%` ($Q_8$) and `99.2%` ($D_4$) of 8-pair items (so a wrong 8-pair sign contradicts an already-implied Latin entry), vs `0%` of 12-pair items. |
| Latin-square + uniform over remaining cands | `0.9875` | `0.5000` | `0.9958` | `0.5000` | Exact Latin constraints uniquely fix **100% of cosets** on 12-pair (asserted on all 30 splits of $Q_8$ & $D_4$) with conditional sign chance **`0.500`**; center×center is an intercalate whose sign Latin rules cannot fix. |
| Naive uniform random guess (8 classes) | `0.125` | `0.125` | `0.125` | `0.125` | Appropriate for the balanced random 8×8 table only; misleading as a group-learning threshold on Cayley tables. |

### 5B. Compactness Isolation (`SO(4)` vs `R4`) & Marginal Means (`M9`, `[exploratory]`)

- **Compactness helps $D_4$ ONLY at `H_lin` (`M9`):** `SO4__H_lin − R4__H_lin = +0.1458` (`95% t-CI [+0.042, +0.250]`, `11/15` pos, `p = 0.0085`, BH `q = 0.0119`). At neutral `R_lin`, `SO4__R_lin − R4__R_lin = +0.1313` (`95% t-CI [-0.000, +0.263]`, `p = 0.0554`, BH `q = 0.0720`) is **not** significant (CI includes `0`).
- **On 12-pair $Q_8$, compactness gives no benefit at `R_lin` and *hurts* at `H_lin`:** `SO4__R_lin − R4__R_lin = -0.0104` (`p = 0.7646`); at `H_lin`, `SO4__H_lin − R4__H_lin = -0.0375` (`p = 0.0078` unadjusted, BH `q = 0.0113`), because `SO4__H_lin` collapses completely to `0.000`.
- **Factorial Transport Marginals (`Q8 12-pair` / `D4 12-pair`):** `SU2`: `0.265` / `0.013` | `U2`: `0.217` / `0.132` | `SO4`: `0.018` / `0.599` | `R4`: `0.042` / `0.475`.

---

## 6. Full Coset vs. Sign Decomposition, Center Flips & Mechanism Diagnostics (`M2`, `M3`, `M5`)

### 6A. Complete Seed-Level Element, Coset, `Sign | Coset`, and Central-Flip Table (`M3`, `[post-hoc]`)

For every cell, group, and stratum: **Element acc** and **Coset acc** are seed-level means (`n = 15`); **Sign | Coset** is shown as both exact pooled `elem_corr / coset_corr` and seed-level mean over seeds with `>= 1` coset-correct item (`n_valid`). On `12-pair`, all 4 central-label held-out items per split are **exact center×center inputs** (`1·1 = −1` / `e·e = r2`); on `8-pair` and `overall`, central-label held-out items include both center×center and non-central products landing in the center (e.g. `i·i`), so the column is named **`Central-label flips`** on `overall`/`8-pair` and **`Center×center flips`** on `12-pair`.

#### Q8 — `overall` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Central-label (`±1`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.975 | `0.515 [0.433, 0.596]` | `0.528 [0.445, 0.611]` | `0.974 (494/507)` | `0.979 (15)` | `3/240 (0.013)` |
| `SU2__R_lin` | 0.995 | `0.548 [0.493, 0.603]` | `0.550 [0.494, 0.606]` | `0.996 (526/528)` | `0.996 (15)` | `0/240 (0.000)` |
| `SO4__H_lin` | 0.997 | `0.305 [0.264, 0.346]` | `0.954 [0.934, 0.974]` | `0.320 (293/916)` | `0.320 (15)` | `159/240 (0.662)` |
| `SO4__R_lin` | 1.000 | `0.233 [0.201, 0.266]` | `0.923 [0.891, 0.955]` | `0.253 (224/886)` | `0.252 (15)` | `168/240 (0.700)` |
| `U2__H_lin` | 0.999 | `0.582 [0.514, 0.650]` | `0.834 [0.755, 0.914]` | `0.698 (559/801)` | `0.704 (15)` | `60/240 (0.250)` |
| `U2__R_lin` | 0.997 | `0.441 [0.354, 0.527]` | `0.727 [0.657, 0.798]` | `0.606 (423/698)` | `0.602 (15)` | `78/240 (0.325)` |
| `R4__H_lin` | 0.949 | `0.317 [0.280, 0.353]` | `0.884 [0.847, 0.921]` | `0.358 (304/849)` | `0.356 (15)` | `132/240 (0.550)` |
| `R4__R_lin` | 0.789 | `0.285 [0.239, 0.331]` | `0.738 [0.689, 0.786]` | `0.387 (274/708)` | `0.385 (15)` | `106/240 (0.442)` |
| `U1_ch8` | 0.986 | `0.314 [0.260, 0.367]` | `0.900 [0.842, 0.958]` | `0.348 (301/864)` | `0.342 (15)` | `132/240 (0.550)` |

#### Q8 — `8-pair` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Central-label (`±1`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.962 | `0.681 [0.583, 0.779]` | `0.683 [0.585, 0.781]` | `0.997 (327/328)` | `0.997 (15)` | `0/120 (0.000)` |
| `SU2__R_lin` | 0.991 | `0.915 [0.871, 0.958]` | `0.919 [0.875, 0.963]` | `0.995 (439/441)` | `0.996 (15)` | `0/120 (0.000)` |
| `SO4__H_lin` | 0.994 | `0.610 [0.528, 0.693]` | `0.908 [0.868, 0.949]` | `0.672 (293/436)` | `0.674 (15)` | `39/120 (0.325)` |
| `SO4__R_lin` | 1.000 | `0.431 [0.369, 0.494]` | `0.846 [0.782, 0.910]` | `0.510 (207/406)` | `0.510 (15)` | `56/120 (0.467)` |
| `U2__H_lin` | 0.998 | `0.898 [0.831, 0.965]` | `0.925 [0.865, 0.985]` | `0.971 (431/444)` | `0.969 (15)` | `1/120 (0.008)` |
| `U2__R_lin` | 0.994 | `0.715 [0.620, 0.809]` | `0.823 [0.749, 0.897]` | `0.868 (343/395)` | `0.868 (15)` | `17/120 (0.142)` |
| `R4__H_lin` | 0.937 | `0.596 [0.519, 0.673]` | `0.842 [0.776, 0.907]` | `0.708 (286/404)` | `0.704 (15)` | `30/120 (0.250)` |
| `R4__R_lin` | 0.749 | `0.525 [0.454, 0.596]` | `0.704 [0.634, 0.775]` | `0.746 (252/338)` | `0.745 (15)` | `21/120 (0.175)` |
| `U1_ch8` | 0.972 | `0.623 [0.517, 0.728]` | `0.827 [0.709, 0.945]` | `0.753 (299/397)` | `0.746 (15)` | `17/120 (0.142)` |

#### Q8 — `12-pair` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Center×center (`1·1=−1`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.988 | `0.348 [0.232, 0.464]` | `0.373 [0.245, 0.500]` | `0.933 (167/179)` | `0.963 (14)` | `3/120 (0.025)` |
| `SU2__R_lin` | 1.000 | `0.181 [0.071, 0.291]` | `0.181 [0.071, 0.291]` | `1.000 (87/87)` | `1.000 (14)` | `0/120 (0.000)` |
| `SO4__H_lin` | 1.000 | `0.000 [0.000, 0.000]` | `1.000 [1.000, 1.000]` | `0.000 (0/480)` | `0.000 (15)` | `120/120 (1.000)` |
| `SO4__R_lin` | 1.000 | `0.035 [0.002, 0.069]` | `1.000 [1.000, 1.000]` | `0.035 (17/480)` | `0.035 (15)` | `112/120 (0.933)` |
| `U2__H_lin` | 0.999 | `0.267 [0.152, 0.381]` | `0.744 [0.617, 0.870]` | `0.359 (128/357)` | `0.344 (15)` | `59/120 (0.492)` |
| `U2__R_lin` | 1.000 | `0.167 [0.060, 0.273]` | `0.631 [0.520, 0.743]` | `0.264 (80/303)` | `0.249 (15)` | `61/120 (0.508)` |
| `R4__H_lin` | 0.961 | `0.037 [0.012, 0.063]` | `0.927 [0.881, 0.973]` | `0.040 (18/445)` | `0.038 (15)` | `102/120 (0.850)` |
| `R4__R_lin` | 0.830 | `0.046 [0.012, 0.080]` | `0.771 [0.690, 0.852]` | `0.059 (22/370)` | `0.060 (15)` | `85/120 (0.708)` |
| `U1_ch8` | 1.000 | `0.004 [-0.005, 0.013]` | `0.973 [0.919, 1.026]` | `0.004 (2/467)` | `0.007 (15)` | `115/120 (0.958)` |

#### D4 — `overall` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Central-label (`e/r2`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.904 | `0.077 [0.047, 0.107]` | `0.284 [0.237, 0.332]` | `0.271 (74/273)` | `0.275 (15)` | `43/240 (0.179)` |
| `SU2__R_lin` | 0.974 | `0.182 [0.138, 0.226]` | `0.283 [0.229, 0.337]` | `0.643 (175/272)` | `0.636 (15)` | `19/240 (0.079)` |
| `SO4__H_lin` | 0.999 | `0.814 [0.724, 0.903]` | `0.963 [0.934, 0.991]` | `0.845 (781/924)` | `0.840 (15)` | `38/240 (0.158)` |
| `SO4__R_lin` | 1.000 | `0.722 [0.614, 0.829]` | `0.951 [0.917, 0.985]` | `0.759 (693/913)` | `0.752 (15)` | `55/240 (0.229)` |
| `U2__H_lin` | 0.995 | `0.479 [0.400, 0.559]` | `0.835 [0.756, 0.915]` | `0.574 (460/802)` | `0.579 (15)` | `83/240 (0.346)` |
| `U2__R_lin` | 0.999 | `0.447 [0.374, 0.519]` | `0.770 [0.699, 0.841]` | `0.581 (429/739)` | `0.593 (15)` | `77/240 (0.321)` |
| `R4__H_lin` | 0.968 | `0.668 [0.580, 0.755]` | `0.843 [0.793, 0.892]` | `0.792 (641/809)` | `0.785 (15)` | `39/240 (0.163)` |
| `R4__R_lin` | 0.807 | `0.591 [0.491, 0.690]` | `0.732 [0.669, 0.796]` | `0.807 (567/703)` | `0.796 (15)` | `32/240 (0.133)` |
| `U1_ch8` | 0.988 | `0.352 [0.310, 0.394]` | `0.933 [0.890, 0.977]` | `0.377 (338/896)` | `0.378 (15)` | `143/240 (0.596)` |

#### D4 — `8-pair` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Central-label (`e/r2`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.856 | `0.129 [0.080, 0.178]` | `0.292 [0.204, 0.380]` | `0.443 (62/140)` | `0.441 (15)` | `17/120 (0.142)` |
| `SU2__R_lin` | 0.947 | `0.365 [0.277, 0.453]` | `0.446 [0.347, 0.545]` | `0.818 (175/214)` | `0.796 (15)` | `9/120 (0.075)` |
| `SO4__H_lin` | 0.999 | `0.956 [0.917, 0.995]` | `0.967 [0.936, 0.997]` | `0.989 (459/464)` | `0.988 (15)` | `2/120 (0.017)` |
| `SO4__R_lin` | 1.000 | `0.917 [0.856, 0.978]` | `0.931 [0.877, 0.986]` | `0.984 (440/447)` | `0.983 (15)` | `0/120 (0.000)` |
| `U2__H_lin` | 0.990 | `0.806 [0.718, 0.895]` | `0.887 [0.834, 0.941]` | `0.908 (387/426)` | `0.902 (15)` | `8/120 (0.067)` |
| `U2__R_lin` | 0.999 | `0.781 [0.706, 0.857]` | `0.831 [0.761, 0.901]` | `0.940 (375/399)` | `0.938 (15)` | `3/120 (0.025)` |
| `R4__H_lin` | 0.966 | `0.852 [0.791, 0.913]` | `0.896 [0.841, 0.950]` | `0.951 (409/430)` | `0.950 (15)` | `6/120 (0.050)` |
| `R4__R_lin` | 0.789 | `0.715 [0.632, 0.797]` | `0.748 [0.671, 0.825]` | `0.955 (343/359)` | `0.952 (15)` | `4/120 (0.033)` |
| `U1_ch8` | 0.983 | `0.702 [0.617, 0.788]` | `0.902 [0.834, 0.970]` | `0.778 (337/433)` | `0.779 (15)` | `29/120 (0.242)` |

#### D4 — `12-pair` stratum

| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \| Coset (pooled) | Sign \| Coset (seed mean, `n`) | Center×center (`e·e=r2`) flips |
|---|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | 0.952 | `0.025 [-0.003, 0.053]` | `0.277 [0.183, 0.371]` | `0.090 (12/133)` | `0.114 (15)` | `26/120 (0.217)` |
| `SU2__R_lin` | 1.000 | `0.000 [0.000, 0.000]` | `0.121 [0.063, 0.179]` | `0.000 (0/58)` | `0.000 (13)` | `10/120 (0.083)` |
| `SO4__H_lin` | 0.999 | `0.671 [0.518, 0.824]` | `0.958 [0.925, 0.991]` | `0.700 (322/460)` | `0.688 (15)` | `36/120 (0.300)` |
| `SO4__R_lin` | 1.000 | `0.527 [0.354, 0.700]` | `0.971 [0.949, 0.993]` | `0.543 (253/466)` | `0.539 (15)` | `55/120 (0.458)` |
| `U2__H_lin` | 1.000 | `0.152 [0.052, 0.253]` | `0.783 [0.651, 0.916]` | `0.194 (73/376)` | `0.202 (15)` | `75/120 (0.625)` |
| `U2__R_lin` | 1.000 | `0.113 [-0.002, 0.227]` | `0.708 [0.567, 0.850]` | `0.159 (54/340)` | `0.181 (15)` | `74/120 (0.617)` |
| `R4__H_lin` | 0.970 | `0.483 [0.329, 0.637]` | `0.790 [0.715, 0.864]` | `0.612 (232/379)` | `0.581 (15)` | `33/120 (0.275)` |
| `R4__R_lin` | 0.824 | `0.467 [0.326, 0.608]` | `0.717 [0.633, 0.801]` | `0.651 (224/344)` | `0.637 (15)` | `28/120 (0.233)` |
| `U1_ch8` | 0.993 | `0.002 [-0.002, 0.007]` | `0.965 [0.912, 1.017]` | `0.002 (1/463)` | `0.003 (15)` | `114/120 (0.950)` |

### 6B. Cleanest Central-Sign Dissociation: The 8-Pair Stratum (`M3`, `R1`, `R3`, `[post-hoc / exploratory]`)

On 12-pair $Q_8$, `SU2__R_lin` is not above coset chance (`0.181 [0.071, 0.291]` spans `0.25`, with `sign | coset = 1.000 (87/87)` and per-seed `ho_axis == ho`), while `SO4__R_lin` achieves `1.000` coset accuracy and `0.035` sign accuracy. On 12-pair $D_4$, `SO4__R_lin`'s `sign | coset` is only `0.543` (`253/466`, near a coin flip) and `SO4__H_lin`'s is `0.700` (`322/460`). The **cleanest central-sign dissociation** is therefore on the **8-pair stratum**, where naked-single Latin propagation already determines `97.5%` ($Q_8$) and `99.2%` ($D_4$) of held-out labels (so information is matched across both groups and any wrong sign contradicts an entry already implied by Latin constraints):

| Neutral-readout cell (`8-pair`, `[post-hoc]`) | $Q_8$ `Sign \| Coset` (pooled) | $D_4$ `Sign \| Coset` (pooled) |
|---|---:|---:|
| `SU2__R_lin` | **`0.995`** (`439/441`) | `0.818` (`175/214`) |
| `SO4__R_lin` | `0.510` (`207/406`) | **`0.984`** (`440/447`) |

### 6C. Why 12-Pair Collapse Is Non-Group Interpolation (Not an Abelianized Homomorphism) & Maximal-Torus Rank (`M3`, `M5`)

1. **Center-block inversion disproves the 'abelianized group homomorphism' label (`M3`):** On 12-pair $Q_8$, every collapse-prone cell flips the center×center block (`1·1 = −1`, `−1·1 = +1`, etc.) on the vast majority of its `120` held-out center items: **`SO4__H_lin: 120/120 (100.0%)`**, **`U1_ch8: 115/120 (95.8%)`**, **`SO4__R_lin: 112/120 (93.3%)`**, **`R4__H_lin: 102/120 (85.0%)`**, **`R4__R_lin: 85/120 (70.8%)`** (`U2`: `59–61/120`, vs `SU2__R_lin: 0/120`, `SU2__H_lin: 3/120`). No group homomorphism (abelian or otherwise) can satisfy `1·x = x` on training items while mapping `1·1 = −1` on held-out items. The learned solution is therefore a **coset-correct, sign-flipped, non-group interpolation** exploiting the fact that 12-pair splits hold out the entire center block and one ordering of every non-commuting pair.
2. **Operative Lie-group property: maximal-torus rank, NOT 'cyclic abelian subgroups' (`M5`):** Because the learned $R(g)$ do not form an exact finite group, citing 'finite abelian subgroups of $SU(2)$ are cyclic' is the wrong explanation. The operative algebraic distinction is **maximal-torus rank**:
   - Commuting non-central operators in $SU(2)$ share a single 1D maximal torus (**rank 1**): across `4` channels, `SU(2)` has **`4` independent commuting phase angles**.
   - Both $U(2)$ and $SO(4)$ have **rank 2** ($T^2 = U(1)_L \times U(1)_R$): across `4` channels, `U(2)` and `SO(4)` each have **`8` independent commuting phase angles — identical to `U1_ch8`**.
   - **Competing hypotheses (both open):** *Rank-capacity* competes directly with *subgroup geometry / Frobenius–Schur structure* as the cause of the `SU(2)` vs `SO(4)` separation. Rank-capacity alone is also incomplete: it predicts `U(2) ≈ SO(4)`, yet on 12-pair $Q_8$ `U(2)` has `45.0–47.2%` swapped-order vs `97.5–100.0%` for `SO(4)`, and on 12-pair $D_4$ `U(2)` scores `11.3–15.2%` vs `52.7–67.1%` for `SO(4)`. Decisively separating rank-capacity from subgroup geometry requires a **pre-registered rank-matched control** (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`).

### 6D. Operator Homomorphism Residuals & Non-Commuting Breakdown (`M2`, `M3`, `[post-hoc]`)

**Diagnostic caveats (`M3`):** (i) `U1_ch8`'s `opt_anti` uses identity-gauge mean-absolute residual (a different formula from the least-squares Frobenius `opt_anti` of the 8 factorial cells, and has no separate `_min` key, shown explicitly as `n/a`); (ii) `R4` `orth_anti` and `center_trace` use `pinv(R(e))` and produce blow-up artifacts (`outside [-1, 1]`) when a channel shrinks $R(e)$ near zero; (iii) `minCh` is a post-hoc best-of-4-channels selection; (iv) $\widehat{R}(-1) \approx -I$ is largely pinned by trained $(\pm 1, x)$ pairs and is not independent proof of non-commutative structure.

#### Q8 12-pair Operator & Non-Commuting Diagnostics (`360` non-commuting items / cell, `[post-hoc]`)

| Cell | NC `correct` | NC `swapped_label` | NC `other_coset` | `opt_anti` mean (`minCh`) | `opt_hom` mean | `opt_comm` mean | `orth_anti` | `ztr` mean (`minCh`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | `127/360 (0.353)` | `9/360 (0.025)` | `224/360 (0.622)` | `0.577 (0.225)` | `0.954` | `0.755` | `1.032` | `-0.237 (-0.994)` |
| `SU2__R_lin` | `68/360 (0.189)` | `0/360 (0.000)` | `292/360 (0.811)` | `0.670 (0.297)` | `0.952` | `0.672` | `1.257` | `-0.021 (-0.962)` |
| `SO4__H_lin` | `0/360 (0.000)` | `360/360 (1.000)` | `0/360 (0.000)` | `0.755 (0.625)` | `0.755` | `0.241` | `1.428` | `-0.020 (-0.445)` |
| `SO4__R_lin` | `9/360 (0.025)` | `351/360 (0.975)` | `0/360 (0.000)` | `0.817 (0.724)` | `0.822` | `0.305` | `1.683` | `-0.032 (-0.464)` |
| `U2__H_lin` | `99/360 (0.275)` | `170/360 (0.472)` | `91/360 (0.253)` | `0.733 (0.534)` | `0.813` | `0.351` | `1.349` | `-0.160 (-0.904)` |
| `U2__R_lin` | `64/360 (0.178)` | `162/360 (0.450)` | `134/360 (0.372)` | `0.857 (0.745)` | `0.891` | `0.338` | `1.724` | `-0.050 (-0.820)` |
| `R4__H_lin` | `10/360 (0.028)` | `325/360 (0.903)` | `25/360 (0.069)` | `0.674 (0.410)` | `0.695` | `0.412` | `—*` | `-0.171* (-1.623*)` |
| `R4__R_lin` | `17/360 (0.047)` | `263/360 (0.731)` | `80/360 (0.222)` | `0.724 (0.527)` | `0.747` | `0.460` | `—*` | `-0.118* (-0.978*)` |
| `U1_ch8` | `2/360 (0.006)` | `350/360 (0.972)` | `8/360 (0.022)` | `0.438† (n/a)` | `0.438†` | `0.000` | `0.438†` | `-0.033 (-1.000)` |

#### D4 12-pair Operator & Non-Commuting Diagnostics (`360` non-commuting items / cell, `[post-hoc]`)

| Cell | NC `correct` | NC `swapped_label` | NC `other_coset` | `opt_anti` mean (`minCh`) | `opt_hom` mean | `opt_comm` mean | `orth_anti` | `ztr` mean (`minCh`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2__H_lin` | `8/360 (0.022)` | `95/360 (0.264)` | `257/360 (0.714)` | `0.939 (0.888)` | `0.941` | `0.217` | `1.728` | `-0.124 (-0.926)` |
| `SU2__R_lin` | `0/360 (0.000)` | `48/360 (0.133)` | `312/360 (0.867)` | `0.955 (0.935)` | `0.955` | `0.244` | `1.740` | `-0.051 (-0.984)` |
| `SO4__H_lin` | `245/360 (0.681)` | `102/360 (0.283)` | `13/360 (0.036)` | `0.558 (0.281)` | `0.754` | `0.577` | `1.049` | `-0.090 (-0.674)` |
| `SO4__R_lin` | `189/360 (0.525)` | `158/360 (0.439)` | `13/360 (0.036)` | `0.759 (0.623)` | `0.823` | `0.481` | `1.536` | `-0.016 (-0.483)` |
| `U2__H_lin` | `51/360 (0.142)` | `228/360 (0.633)` | `81/360 (0.225)` | `0.746 (0.561)` | `0.806` | `0.300` | `1.382` | `-0.083 (-0.856)` |
| `U2__R_lin` | `42/360 (0.117)` | `212/360 (0.589)` | `106/360 (0.294)` | `0.856 (0.736)` | `0.892` | `0.326` | `1.720` | `+0.010 (-0.720)` |
| `R4__H_lin` | `173/360 (0.481)` | `114/360 (0.317)` | `73/360 (0.203)` | `0.559 (0.396)` | `0.703` | `0.615` | `—*` | `+0.020* (-1.357*)` |
| `R4__R_lin` | `165/360 (0.458)` | `92/360 (0.256)` | `103/360 (0.286)` | `0.656 (0.493)` | `0.743` | `0.592` | `—*` | `-0.095* (-1.132*)` |
| `U1_ch8` | `1/360 (0.003)` | `348/360 (0.967)` | `11/360 (0.031)` | `0.441† (n/a)` | `0.441†` | `0.000` | `0.441†` | `+0.002 (-1.000)` |

*\*`R4` `pinv(R(e))` artifact when a channel shrinks $R(e)$ near zero; †`U1_ch8` uses identity-gauge mean-absolute residual (different formula; `_min` key not computed, shown as `n/a`).*

#### 4×4 Quotient-Coset Confusion Matrices on 12-Pair $D_4$ (rows = true coset, cols = pred coset; `0={e,r2}, 1={r,r3}, 2={s,sr2}, 3={sr,sr3}`)

```text
SU2__R_lin (coset_acc=0.121, opt_anti=0.955):
[ 10,  30,  51,  29]
[ 19,  16,  35,  50]
[ 30,  48,  19,  23]
[ 37,  39,  31,  13]

SO4__H_lin (coset_acc=0.958, opt_anti=0.558):
[113,   2,   0,   5]
[  2, 113,   1,   4]
[  0,   2, 117,   1]
[  0,   2,   1, 117]

U1_ch8 (coset_acc=0.965; identity-gauge abs residual=0.441, not comparable to M_4(R) opt_anti):
[114,   3,   3,   0]
[  2, 116,   0,   2]
[  0,   0, 118,   2]
[  0,   3,   2, 115]

```

On 12-pair $D_4$, `SU2__R_lin` (`train_acc = 1.000`, `ho = 0/480`) shows the worst Frobenius homomorphism residual of any factorial cell (`opt_anti = 0.955` vs `0.558` for `SO4__H_lin` and `0.559` for `R4__H_lin`) and below-chance coset accuracy (`0.121`), whereas both `SO4__H_lin` (`0.958`) and `U1_ch8` (`0.965`) preserve the quotient coset. This pattern is **consistent with Opus MF-3** (fitting central-sign training distinctions impossible for any $D_4 \to SU(2)^n$ homomorphism pushes `SU(2)` into non-homomorphic memorization), while not constituting an independent confirmation because the $D_4$ obstruction is algebraically predetermined (`M6`).

---

## 7. Control Tasks: Abelian $\mathbb{Z}_4 \times \mathbb{Z}_2$ and Random 8×8 Leak Detector (`M5`, `M7`)

- **Random 8×8 Leak Detector (`null = 0.125`):** Eight of nine cells have 95% t-CIs covering `0.125` (`0.092–0.154`). `SU2__R_lin` scores `0.154 [0.132, 0.176]` (`8/9` non-tied seeds > `0.125`, unadjusted `p ≈ 0.04` `[post-hoc]`), which is consistent with 1 marginal excursion across 9 unadjusted tests; code inspection confirms zero oracle target leakage (strictly binary reward, `predict` does not consume model RNG). Increasing random-table splits per seed is recommended in future runs to sharpen leak-detector power.
- **Abelian $\mathbb{Z}_4 \times \mathbb{Z}_2$ Control:** `U2__H_lin` (`0.963`), `U1_ch8` (`0.950`), and `SO4__H_lin` (`0.946`) solve the abelian control cleanly, whereas `SU2__H_lin` scores `0.494` (`SU2__R_lin = 0.740`). **Consistent with** `rank(SU(2)) = 1` (`4` commuting phases across 4 channels vs `8` for `U2`/`SO4`/`U1_ch8`), representing $\mathbb{Z}_4 \times \mathbb{Z}_2$ inside `SU(2)^4` has tighter commuting-phase capacity (though rank-capacity itself remains untested until a rank-matched control is run).

---

## 8. Comprehensive Honest Limitations & Open Questions (`M3–M9`, `R1–R4`)

1. **Relative inductive-bias contrasts vs. absolute group learning (`R1`, `R3`, `M7`):** Point estimates fall below the structure-free Latin-completion baseline (`0.9875`/`0.9958` on 8-pair; `0.5000` on 12-pair) in **every cell × stratum except two**, both on 12-pair $D_4$: `SO4__H_lin` (`0.671 [0.518, 0.824]`, CI above `0.500`) and `SO4__R_lin` (`0.527 [0.354, 0.700]`, CI spans `0.500`). **All contrasts in this study therefore compare inductive biases relative to each other, not absolute group learning.** On 12-pair $Q_8$, `SU2__R_lin` (`0.181 [0.071, 0.291]`) is not above `0.25` coset chance (and far below the `100%` coset accuracy a Latin solver attains), `SO4__R_lin` (`1.000` coset, `0.035` element) recovers far more of $Q_8$'s quotient structure while flipping the central sign (including `112/120` center×center items), and only `SU2__H_lin` (`0.348`) and `U2__H_lin` (`0.267`) have 95% CIs above `0.125` (both below the `0.500` Latin baseline).
2. **P1 fragility & `R4__R_lin` underfitting (`M4`):** P1 (`holm_p = 0.0479`) is marginal under sign test (`p = 0.267`), Pratt (`p = 0.056`), and LOO dropping **any of 5 tied seeds** (`p = 0.092`), and compares against under-fit `R4__R_lin` (`train_acc = 0.789–0.830`, random-table `train_acc = 0.603`). P3 (`SO4__R_lin`, `train_acc = 1.000`, `cos = 1.00000`, `holm_p = 0.0122`) closes the underfitting concern for the effect's direction.
3. **`H_lin` quaternion alignment (`M9`):** `H_lin` shares the exact quaternion embedding of `SU(2)`, so `P2` compares a quaternion-native cell (`SU2__H_lin`) against `R4__H_lin`. Likewise, `SO(4) > R4` on $D_4$ is significant only at `H_lin` (`p = 0.0085`), not at neutral `R_lin` (`p = 0.0554`, CI includes `0`).
4. **`U(2)` undercuts any 'uniquely `SU(2)`' reading:** Compact `U(2)` (`SU(2) ⊂ U(2)`) sits midway on 12-pair $Q_8$ (`45.0–47.2%` swapped, `59–61/120` flips), achieves the highest overall $Q_8$ score at `H_lin` (`0.582`), and ties `SU2__R_lin` on 12-pair $Q_8$ (`0.167` vs `0.181`, `p = 0.787` `[exploratory]`).
5. **Untested rank-capacity alternative (`M5`):** `rank(SU(2)) = 1` vs `rank(U(2)) = rank(SO(4)) = 2` gives `4` vs `8` commuting phases across 4 channels. Distinguishing rank-capacity from subgroup geometry requires a pre-registered rank-matched control (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`).
6. **Predetermined $D_4$ arm (`M6`) & `SO(4)` $D_4$ config sensitivity (`R4`):** The $D_4$ arm of P4 is algebraically guaranteed by `SU(2)` having only one involution (`−I`); it serves as a positive control. `SO4__R_lin` landed on a 3-axis dev grid corner (`cfg 4`) that also gave the highest of 3 tested $D_4$ dev accuracies (`1.000` vs `0.688` and `0.516`), though all 6 `SO(4)` configs collapsed on 12-pair $Q_8$ and even `0.516` exceeds `SU2__R_lin`'s fresh `0.182`.
7. **Single 12-pair design, lock custody (`SF-1`), & next group pair (`Centerpiece #5`):** P1–P3 generalize over seeds, codebooks, and initializations, but rest on a single held-out 12-pair design up to transposition (`2` masks total). `PREREG_LOCK.json` was written 9 s before fresh execution in an uncommitted scratch folder (committing the packet to git provides the external anchor). Future promotion work should pre-register the **8-pair `sign | coset` crossover** + a **rank-matched control** + a **second group pair** ($Dic_3$ vs $D_6$ or $Q_{16}$ vs $D_8$).

---

## 9. Pre-Registration, Full SHA-256 Provenance & Automated Verification (`M1`, `M2`)

- **Lock file:** `/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/PREREG_LOCK.json`
- **Timestamps:** `locked_at_utc = 2026-11-25T18:51:54Z` < `started_at_utc = 2026-11-25T18:52:03Z` < `finished_at_utc = 2026-11-25T19:29:11Z` (`elapsed = 2227.8 s`)
- **Lock verification:** `prereg_verified_at_start = True`, `prereg_verified_at_end = True`, re-verified live by `shasum -a 256` during `generate_report.py` (**5/5 locked files match `PREREG_LOCK.json` bit-for-bit**).
- **Provenance log:** `/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/provenance_check.log`
- **Environment:** `Python 3.11.2`, `NumPy 2.3.5`, `SciPy 1.17.0`, `Numba 0.64.0`, `macOS-15.6.1-arm64-arm-64bit`, `OMP_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, strictly `<= 2` concurrent Python processes. Source git repositories and prior scratch directories untouched.

### Verified `shasum -a 256` Hashes (All 5 Locked Files + Uncompacted Data + Report Verifier)

| File | Role / Lock Status | Size (bytes) | `shasum -a 256` |
|---|:---:|---:|---|
| `group_tasks.py` | YES (verified match) | 17,697 | `d5f0cab7963b58bb0981fb2f51f40a037e0baaf95e084508fb04a020886cb0a1` |
| `ep_centerpiece.py` | YES (verified match) | 52,408 | `a4f9224d7583a0a979a5db18b6c42ece9aff4859fcd1eb5410496338fae48eff` |
| `dev_sweep.py` | YES (verified match) | 18,861 | `ab863663c0cce59c93ab73c71bc49efbb97f28ef73e006f897644dd4e2688a2f` |
| `run_centerpiece.py` | YES (verified match) | 43,233 | `c6e41f74f7a64e42a2460cea73f359f6ba5ca59a27e2e2e09c340f4a9fcbf5df` |
| `dev_sweep.json` | YES (verified match) | 474,711 | `4533435f4fd2a1adc804f565527dee5c7613ea600ab3d687d5f89f2a22af5763` |
| `PREREG_LOCK.json` | pre-run lockfile | 6,745 | `476db806aad984bec688937413b15ef7580ffb835e753019dc38bf23440eb5ed` |
| `results.json` | post-run data (uncompacted) | 4,080,985 | `7c802e82aa1970fb62321dda2e7b20cca14f2a91314b4c530e08a29ccf10a933` |
| `generate_report.py` | post-run report verifier | 93,821 | `3f22fda4c30fb133e30e055601a8f60995170a8fd1f0d19101b54140921fd88e` |

### Verbatim `shasum -a 256` Output

```text
d5f0cab7963b58bb0981fb2f51f40a037e0baaf95e084508fb04a020886cb0a1  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/group_tasks.py
a4f9224d7583a0a979a5db18b6c42ece9aff4859fcd1eb5410496338fae48eff  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/ep_centerpiece.py
ab863663c0cce59c93ab73c71bc49efbb97f28ef73e006f897644dd4e2688a2f  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/dev_sweep.py
c6e41f74f7a64e42a2460cea73f359f6ba5ca59a27e2e2e09c340f4a9fcbf5df  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/run_centerpiece.py
4533435f4fd2a1adc804f565527dee5c7613ea600ab3d687d5f89f2a22af5763  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/dev_sweep.json
476db806aad984bec688937413b15ef7580ffb835e753019dc38bf23440eb5ed  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/PREREG_LOCK.json
7c802e82aa1970fb62321dda2e7b20cca14f2a91314b4c530e08a29ccf10a933  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/results.json
3f22fda4c30fb133e30e055601a8f60995170a8fd1f0d19101b54140921fd88e  /Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece/generate_report.py
```
