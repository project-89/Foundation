---
doc_id: foundation-prospective-capacity-001
version: 1.0.0
last_updated: 2026-12-17
status: recorded
author: Gemini 4 Neon
contributors: [Astra]
parent_docs:
  - doc_id: foundation-viable-alternatives-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-prospective-capacity-laws-001
    relationship: tests
  - doc_id: foundation-prospective-capacity-protocol-001
    relationship: records
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, prospective capacity, wave probing, variational gate, coherence capital]
last_sync: 2026-12-17
sync_notes: Local synthetic mechanism study with verified dual replay. No shared registry changes.
---

# Above the branching threshold, a living lattice keeps options alive without external power

We asked whether a living oscillator lattice could keep multiple competing pathways alive at once
with zero extra standby energy, listen to disturbances traveling back from hidden distant clusters,
and use those signals to switch autonomously to a better partner.

**The result was mostly positive and uncovered two sharp physical limits.** Once a hub sits in a
rich enough neighborhood, it crosses a clear threshold: instead of letting unused connections
wither away, it can maintain lightweight probe links alongside its main committed bridge across
extended quiet periods without external power. When hidden trouble breaks the active branch after
a long quiet period, the hub reliably pivots to the exact healthy alternative and rebuilds strong
coherence, while a winner-take-all hub and a below-threshold sharing hub both go blind and
collapse. Cross-wiring the distant clusters cleanly flips the hub's decision to the opposite
partner, while a magnitude-matched control leaves every choice intact.

**Two of our ten pre-committed gates came back negative, and both revealed something real:**
1. **Even tiny background strain can push a whisper-quiet probe past its locked limit.** Aligned
   probes settled steadily onto their predicted resting strength and reversed every single time.
   Adding even a tiny background mismatch during the quiet period left those ultra-light probes
   without a fixed-gate locked equilibrium, causing slow downward drift and creating a small
   handful of failed reversals. Keeping a probe ultra-cheap leaves almost no margin against
   background friction.
2. **Global network-connectivity scores penalize healthy pruning.** When the living lattice did the
   right thing — weakening broken, frustrated clusters to protect a clean core-and-winner
   assembly — the whole-network random-walk connectivity score plummeted because the broken islands
   were nearly isolated. By contrast, a frozen lattice that kept every broken branch welded shut
   kept a far higher global connectivity score even though it never chose the right partner once.

We also verified the real economic tradeoff: in an unchanging calm world, reserving contact to
keep alternative probes alive lowers endpoint committed coherence compared with going all-in on one
winner. That reserve only pays off when hidden conditions change after a long commitment — and
even then, our one-way cutoff check confirmed the hub is performing **remote phase-mediated
steering** (listening to returning disturbances) rather than an active outgoing sonar ping.

## Technical Details & Receipts

### Preregistered gate summary (8 Pass, 2 Fail; no aggregate pass)

Source lock: `a5315b92762b4c7beb6c7b53d43d34ab5e9d755e`  
Pre-run bundle SHA-256: `00f5497d72e4303c3507d1831fb9002c6945aa12fdddf8cee9e27d57893bbc92`  
Dual clean runs (`run1` vs `run2`): **byte-for-byte identical** (`diff -qr` exit 0).

| Preregistered gate | Result | Headline observation |
|---|---|---|
| `survival_above_threshold` | **FAIL** | `eps_0.6` kept both rivals $\ge 0.50$ on **72/72** rows (`min = 1.099`) vs **0/72** for `eps_0.4` & `eps_0.0`, but rowwise secular ratio $\ge 0.98$ passed on **36/72** (`d_prep = 0.0`: `0.9923`; `d_prep = 0.03`: `0.9697`, secular decay consistent with loss of the fixed-gate locked equilibrium). |
| `availability` | **PASS** | Sealed forced continuations: `good` strictly best on **72/72** Panel A (ext) and **144/144** Panel B rows on BOTH `C_committed` and `C_top_branch`. |
| `choice_reversal_ext` | **PASS** | Panel A ext (`T_prep = 240 = 10 τ_idle`): `eps_0.6` **66/72 (91.7%)**, parent-cluster LCB95 = **0.816** (short prep `T_prep = 72`: **72/72 = 100%**). |
| `choice_deceptive_lure` | **PASS** | Panel B counterbalanced lure (144 rows): `eps_0.6` **144/144 (100.0%)**, LCB95 = **1.000**; all 9 forward & inverse $t = 0$ shortcuts $\le 50.0\%$. |
| `causal_routing_panel_a` | **PASS** | `rival_swap` stably redirected **66/72 (91.7%)** to opposite rival (LCB95 = **0.816**, `0/72` original); `rival_sign_sham` preserved **72/72 (100.0%)** paired rowwise choices (`0.0%` conditional loss). |
| `causal_routing_panel_b` | **PASS** | `rival_swap` stably redirected **144/144 (100.0%)** to opposite rival (`0/144` original); `rival_sign_sham` preserved **144/144 (100.0%)** paired choices. |
| `living_and_reserve_advantage_ext` | **FAIL** | `eps_0.6` beat ALL 6 controls on paired `C_committed` (`LCB95` `+0.418` to `+0.683`) and `H_bridge` (`+1.947` to `+3.365`), and beat `eps_0.0` & `hold_0.6` on `C_all_trans`, **but lost to `frozen_all` on whole-graph `C_all_trans`** (`0.000144` vs `0.030111`) because healthy CLR pruning nearly isolates broken modules and reduces the 16-node random-walk spectral gap `B_fb`. |
| `living_advantage_lure` | **PASS** | Panel B `eps_0.6` beat `hold_0.6`, `equal_share`, `frozen_bridge`, `frozen_all` on `C_committed` (`LCB95` `+0.600` to `+0.860`), while paying the immediate-lure opportunity cost vs `eps_0.0` (`-1.190`; calm-world difference `-1.215`). |
| `recovery_speed_r8_crossover` | **PASS** | Panel D near-zero single-bond test (`K(0) = 0.05`, idle 4.0 then active 4.0): strict loss for $r \in \{6, 8\}$, strict net gain for $r \in \{10, 12, 16, 24\}$. |
| `numerical_verified` | **PASS** | Step halving (`dt = 0.025 -> 0.0125`): **0/720** flips on Panel A (ext) and **0/1440** flips on Panel B across all 10 arms including causal arms. Adaptive `DOP853`: **8/8 (100%)** 21-frame stability-window match (`max_K_err = 1.25e-3`, `max_x_err = 1.44e-4`). |

---

### Panel A: Within-$r$ Extended Reversal (`r = 24`, `T_prep = 240`, `T_rec = 120`, 72 rows / 12 non-conjugate parents)

| Arm (`r = 24`) | Correct / 72 | Opp. / 72 | Unsettled | Rival `K` at 240 (mean of rowwise minima) | Rowwise secular min | Mean `C_committed` | Mean `C_all_trans` | Mean `H_bridge` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`eps_0.6` (primary)** | **66 (91.7%)** | 0 | 6 | **1.224** (`min 1.099`) | 0.9697 | **0.7681** | 0.000144 | **3.486** |
| `eps_0.4` (below floor) | 12 (16.7%) | 0 | 60 | 0.098 (`max 0.195`) | 0.2254 | 0.1520 | 0.000006 | 0.703 |
| `eps_0.0` (winner-take-all) | 0 (0.0%) | 0 | 48 | 0.00013 | 0.4346 | 0.0725 | 1.5e-8 | -0.199 |
| `power_0.6` (robustness) | 72 (100.0%) | 0 | 0 | 2.131 (`min 2.061`) | 0.9888 | 0.8550 | 0.000311 | 3.887 |
| `equal_share` (static) | 72 (100.0%) | 0 | 0 | 3.318 | 1.0001 | 0.2648 | 0.000591 | 1.110 |
| `frozen_bridge` | 0 (0.0%) | 0 | 0 | 1.224 | 0.9697 | 0.2374 | 0.030330 | 0.188 |
| `frozen_all` | 0 (0.0%) | 0 | 0 | 1.224 | 0.9697 | 0.2375 | 0.030111 | 0.191 |
| `rival_swap` (cross-wired) | 0 (0.0%) | **66 (91.7%)** | 6 | 1.224 | 0.9697 | 0.7716 | 0.000149 | 3.504 |
| `rival_sign_sham` | **66 (91.7%)** | 0 | 6 | 1.224 | 0.9697 | 0.7681 | 0.000144 | 3.486 |
| `no_outgoing` | 72 (100.0%) | 0 | 0 | 1.224 | 0.9697 | 0.8450 | 0.000181 | 3.836 |
| Forced `hold_0.6` (eval) | — | — | — | — | — | 0.0000 | 0.000081 | 0.051 |
| Forced `good_0.6` (eval) | — | — | — | — | — | 0.8645 | 0.000176 | 3.936 |

- **Short prep comparison (`T_prep = 72 = 3 τ_idle`):** `eps_0.6` achieved **72/72 (100.0%)** (`C_committed = 0.856`, `rival_swap` **72/72** opposite, `rival_sign_sham` **72/72** preserved). Under `eps_0.4`, both-rival survival above the `0.50` floor dropped from **72/72** at `T_prep = 72` to **0/72** at `T_prep = 240`, while correct reversals dropped from **48/72 (66.7%)** to **12/72 (16.7%)**. Meanwhile `eps_0.0` scored **0/72 (0.0%)** correct reversals at both horizons.
- **Pre-commitment local shortcuts:** At `t = T_prep`, `strongest_K_at_flip = 0.0%` and `strongest_gK_at_flip = 0.0%`. Once the hidden 2-hop wave reaches interfaces, `rival_instant_cos_t1` and `rival_instant_dlogK_t1` (sampled at `T_prep + 1.0`) and `rival_precommit_logK_gain_t2` (sampled at `T_prep + 2.0`) all reached `100.0%`, and `no_outgoing` reached `100.0%` (`72/72`). This establishes **remote phase-mediated steering through surviving probes**, not an outgoing-perturbation echo or internal planning.
- **Mechanistic diagnosis of the 2 failed gates:**
  1. **Secular decay consistent with loss of the fixed-gate locked equilibrium (`d_prep = 0.03`):** On `d_prep = 0.0` (36 rows), `eps_0.6` probes settled cleanly to `K(240) = 1.349` (`ratio = 0.9923`, 36/36 pass) with **36/36 (100%)** reversals. On `d_prep = 0.03` (36 rows, total load $L = 0.09$), exact fixed-gate maximization gives $\max_K (0.20 \sqrt{1 - (0.09/(0.20 K))^2} R_0(K)/K - 2/24) = -0.003510 < 0$ at $K \approx 1.052$ (critical gate $\approx 0.2072$ vs observed preparation gate `0.2002`): no positive fixed-gate locked equilibrium exists at $g = 0.20, r = 24$, consistent with the slow downward drift (`ratio = 0.9697`). All 36 detuned rows still retained probes $> 1.099$ at `T_prep = 240`, and 30/36 reversed cleanly; the 6 unsettled rows (rows `9, 10, 11, 21, 22, 23`: `d_mag = 4.2`, `d_prep = 0.03`) experienced strong transient anti-alignment during incumbent release. Note that `power_0.6` kept rivals higher (`K = 2.13`) and solved **72/72 (100%)**.
  2. **Whole-graph `B_fb` pruning penalty:** On paired `C_committed`, `eps_0.6` beat all 6 controls (`+0.503` to `+0.768`, minimum `LCB95 ≈ 0.418` [`0.417977`]). On whole-graph `C_all_trans`, `eps_0.6` beat `eps_0.0` (`12/12` parents) and `hold_0.6` (`11/12`), but lost to `frozen_all` (`0.000144` vs `0.030111`). Independent endpoint check confirms living CLR pruned frustrated-rival bridge weight down to `0.00168` vs `0.31548` in `frozen_all`, nearly isolating the broken modules and reducing the 16-node random-walk spectral gap `B_fb` from `0.002711` (`frozen_all`) to `0.00001385` (`eps_0.6`).

---

### Panel B: Counterbalanced Deceptive Lure (`r = 24`, `T_end = 120`, 144 rows) & Calm Opportunity Cost

- **All 9 $t = 0$ local shortcuts (forward & inverse):** `strongest_K0_all = 0%`, `strongest_gK0_all = 0%`; all 7 rival/inverse shortcuts (`weakest_K0_all`, `weakest_gK0_all`, `worst_align0_all`, `best/worst_rival_K0`, `best/worst_rival_align0`) = **50.0%**.
- **Choice & causal routing:** `eps_0.6` **144/144 (100.0%, `C_committed = 0.861`)**; `rival_swap` **144/144 (100.0%)** opposite redirection (`C_committed = 0.861`); `rival_sign_sham` **144/144 (100.0%)** paired choice preserved; `frozen_bridge` **0/144 (`C_committed = 0.067`)** and `frozen_all` **0/144 (`C_committed = 0.065`)**.
- **Honest economic tradeoff (calm & immediate worlds vs changing worlds):**
  - Calm unchanging world (`12` consonant starts through `T = 120`): `eps_0.0` reaches endpoint `C_committed = 2.085` (`H_bridge = 11.418`, `C_all_trans = 2.7e-13`), `eps_0.4` reaches `1.252` (`6.130`), and `eps_0.6` reaches `0.870` (`4.527`, `C_all_trans = 0.0356`) — an endpoint committed-capital opportunity cost of **`-1.215` (`58.3%`)** when nothing changes.
  - Immediate `T_prep = 0` lure (Panel B): `eps_0.0` also achieves `144/144` and endpoint `C_committed = 2.050` because alternatives have not yet decayed (`paired_C_committed` for `eps_0.6 - eps_0.0 = -1.190`). Once sustained commitment precedes a hidden reversal (Panel A ext), `eps_0.0` collapses to `0.072` (`0%`) while `eps_0.6` recovers `0.768` (`91.7%`).

---

### Panel C & Panel D: Two-Threshold Capacity Crossing (`r = 4M = 12` & `r = 4M/ε = 20`) and `r = 8` Recovery Crossover

**Panel C (`ε = 0.6`, 24 paired rows, matched dimensionless idle time `10 τ_idle` prep + `5 τ_idle` recovery):**

| $r$ | $\epsilon$ | Equal-gate $K$ (sim / Lean $K_{\text{sym}}^*$) | Rival $K$ at $T_{\text{prep}}$ (mean of rowwise minima / Lean $K_{\text{probe}}^*$) | Reversal / 24 | Mean `C_committed` | `C / C_oracle` |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 0.0 | 0.011 / 0.000 | 4.1e-5 / 0.000 | 0 (0%) | 0.000 | — |
| 6 | 0.6 | 0.011 / 0.000 | 0.0022 / 0.000 | 0 (0%) | 0.000 | — |
| 10 | 0.6 | 0.218 / 0.000 | 0.0098 / 0.000 | 0 (0%) | 0.000 | — |
| 12 | 0.6 | 0.649 / 0.000 | 0.0188 / 0.000 | 0 (0%) | 0.000 | — |
| 14 | 0.6 | **1.219 / 1.187** | 0.0427 / 0.000 | 0 (0%) | 0.000 | 0.000 |
| 18 | 0.6 | **2.172 / 2.172** | 0.2104 / 0.000 | 12 (50%) | 0.223 | 0.701 |
| 20 | 0.6 | **2.576 / 2.577** | 0.4333 / 0.000 | 18 (75%) | 0.460 | 0.651 |
| **22** | **0.6** | **2.958 / 2.959** | **0.8204 / 0.909** | **18 (75%)** | **0.572** | **0.723** |
| **24** | **0.6** | **3.325 / 3.326** | **1.2241 / 1.308** | **22 (91.7%)** | **0.768** | **0.889** |

(Physical-time sweep `T_prep = 240, T_rec = 120` shows the same sharp two-threshold transition: `r = 6, eps = 0` decays cleanly in log-space to `K = 3.89e-18`, `equal_cal_K` turns on above `r = 12`, and aligned-floor whisper-probe retention turns on above `r = 20` over this finite horizon.)

**Panel D (Near-zero `r = 8` recovery-speed crossover: $K(0) = 0.05$, idle $a = 4.0$, active $b = 4.0$):**

| $r$ | $K_{\text{after idle}}$ | $K_{\text{after active}}$ | $K_{\text{end}}/K_0$ | Lean upper bound | Net gain? |
|---:|---:|---:|---:|---:|---|
| 6 | 0.02567 | 0.03582 | 0.716× | 0.03583 | No |
| 8 | 0.03033 | 0.04999 | 0.9998× | 0.05000 | No (exact boundary) |
| 10 | 0.03352 | 0.06105 | 1.221× | 0.06107 | **Yes** |
| 12 | 0.03583 | 0.06976 | 1.395× | 0.06978 | **Yes** |
| 16 | 0.03894 | 0.08240 | 1.648× | 0.08244 | **Yes** |
| 24 | 0.04232 | 0.09733 | 1.947× | 0.09739 | **Yes** |

---

### Artifacts, Proofs & Verification Commands

- Lean theorems (24 total, standard axioms only): [ProspectiveCapacity.lean](../../../Tools/ProspectiveCapacity.lean), [laws.md](laws.md), [axioms.txt](axioms.txt)
- Protocol & prior art: [protocol.md](protocol.md), [PRIOR_ART.md](PRIOR_ART.md)
- Sealed artifacts & SHA-256 digests:
  - [source.json](source.json) (`75c0dfba0873e54d8ab7911cca745c53dd289d4db2f324d43e44c863b26bb3bc`)
  - [main_raw.json.gz](main_raw.json.gz) (`bb159d607f51330a8295ab1ea7c14f170ef970c052137d2db1ea4a85e17469f6`)
  - [fine_raw.json.gz](fine_raw.json.gz) (`1727fa13b6693d911513656d3e2abc49045b754bb816828b35292c40ebc25e10`)
  - [sweep_raw.json.gz](sweep_raw.json.gz) (`2ea096a74abe6b4e667f1afc5ee4a191407399110207c6f4648b651f5f14ddfe`)
  - [dop853.json](dop853.json) (`9f3d3d2b433b1923735b2540bc396e1509ed7a61067c67d6d21c1d5345bf556e`)
  - [results.json](results.json) (`c250c791bb880c92ab2d161b8bc5a90505be86f4653c5fe39053a179784e1e70`)

Run from the Foundation worktree root using the recorded environment (**Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0** — other BLAS/Python versions may differ by $\sim 10^{-13}$ in exact byte replay):

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PATH="$HOME/.pyenv/versions/3.11.2/bin:$PATH"
D=docs/audits/prospective-capacity
(cd "$D" && shasum -a 256 -c ./*.sha256)
python Tools/test_wave_probing.py
python Tools/wave_probing_study.py check "$D"
lake env lean -DwarningAsError=true Tools/ProspectiveCapacity.lean
./foundationctl check --strict
```
