# Hostile Live-Probing Senior Referee Audit (`Neon xhigh`) — Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`)

- **VERDICT:** **`APPROVE_WITH_SCOPING`**
- **Counts:** **`0 Blockers / 2 Majors / 4 Minors`**
- **Audit Mode:** Strictly read-only (`git status -sb` verified spotless after all probes; zero files written or modified).

---

## Executive Summary
`d447` cleanly eliminates all prior `d445` Blockers (`B1–B3`) and Majors (`M1–M5`), passes custody/lock/parity/statistical verification bit-for-bit, maintains strict pure-physics code and branch purity, and produces genuine, falsifiable empirical separations across all four rungs (`FTH-1 .. FTH-4`). No blocker or validity-breaking cheat was found.

However, live counterfactual attacks uncovered **2 Majors** and **4 Minors** that require **explicit, binding scientific scoping** before sealing claims in ledger/canon:
1. **Major M1 (`FTH-3` Probe-to-Main Amplitude Rewind):** `FTH-3` resets oscillator amplitudes back to `batch["amps"]` after the probe window (carrying only `pr["theta"]`). Removing this non-physical amplitude rewind collapses the locked `C1` operating point `(T=0.0, h_bar=0.85)` from `1.0000` to **`0.0000`** on `Critical_SingleDisambig` (hysteretic upper-branch trapping of the rival). Crucially, a continuous-amplitude solution *does* exist on the 81-pt grid at `(T=0.0, h_bar=0.89)` (`1.0000` without rewind), and `FTH-4` already survives without rewind (`0.9500` vs `0.9597`), so the underlying `HOMEOSTAT` physics is real—but `FTH-3` as locked is strictly scoped to a **two-pass probe-then-reset-main protocol**.
2. **Major M2 (`FTH-2` Isochronous Period Assumption & Beat-Indexed Abelian/Linear Equivalence):** `FTH-2` hardcodes `omega_pm = 2*pi / t_c2` (`t_c2 = 7`); `±1`-tick cue jitter collapses `GatedWire_GatedCredit` to **`0.20–0.24`** (chance). Furthermore, because `step_pacemaker_two_beat` already exposes separate beat-1/beat-2 indicators `(w1_t, w2_t)` (used directly for credit gating), an **Abelian** torus wire (`SO(2)^24`, `||[Q_i, Q_j]|| = 0`) using `(w1_t, w2_t)` achieves **`0.8075 / 0.7387`** (with scalar weights `1, 2`) or **`0.9563 / 0.9625`** (with two commuting maps in the same torus), and a purely additive linear slot buffer `w1*x1 + w2*(Q_fix @ x2)` achieves **`0.9525 / 0.9912`**. Thus `FTH-2` strictly proves non-Abelian necessity **within stationary (beat-index-blind) gauge wires `z <- Q(g_wire * x) z` on fixed-period episodes**, not universal necessity given `(w1_t, w2_t)`.

---

## 1. Custody, Lock, Parity, Code Purity & Statistical Verification — **CLEAN**

- **Git Custody (`git log` / `git diff --name-status c0130523 HEAD`):**
  - Pre-fresh lock commit `c01305236f278bde3ea4a26535cc79d251d18971` -> sealed fresh commit `bac8d157bd680104e737df85ec6d5e5ef32e4a99`.
  - Exact files changed between lock and HEAD: ONLY the 4 fresh outputs added (`REPORT.md`, `results_d447.json`, `audit_extract.json`, `artifacts/py_pyo_parity.json`). Zero code or dev-artifact edits.
- **Cryptographic Lock (`run_d447.py --verify-lock`):**
  - `verified: true` (`11/11` locked files), `selection_sha256_verified: true` (`487222628872352c4e2443049a5e126cb094ceaea91937b2f1e4c81069394014`), `lock_sha256 = 0d4e6088c043ee1d65562561bf9da7e2e34ae4535e64976940277f6fab8bb914`.
- **Independent Fresh Parity (`seed = 44730`, single-threaded BLAS, `PYTHONDONTWRITEBYTECODE=1`):**
  - `python3` sha256: `648c23805e1355bc99a780ed3f7d205358a5c1e103ea9a98d3551320fae5a23d`
  - `python3 -O` sha256: `648c23805e1355bc99a780ed3f7d205358a5c1e103ea9a98d3551320fae5a23d`
  - `results_d447.json` stored `seed=44730` sha256: `648c23805e1355bc99a780ed3f7d205358a5c1e103ea9a98d3551320fae5a23d`
  - Result: **`py == py-O == stored: True` (bit-exact)**.
- **Independent Exact `2^20` DP Wilcoxon + Holm + BH-FDR + 95% t-CI (`results_d447.json`):**
  - All 4 Primary contrasts match bit-for-bit (`FTH-1=+0.365972`, `FTH-2=+0.282812`, `FTH-3=+0.396458`, `FTH-4=+0.248611`, all `W=20/20`, `p=1.91e-06`, Holm `p_adj=7.63e-06`).
  - All 4 Secondary contrasts match bit-for-bit (`S1=+0.537083`, `S2=+0.486563`, `S3=+0.822500`, `S4=+0.479167`, all `W=20/20`, raw `p=1.91e-06`, BH `q=1.91e-06`, `0` reversals, max primary-secondary `|r| = 0.6181`).
- **Code Purity (`d447_body.py`) & Gate Hygiene (`run_d447.py`):**
  - Zero executable hits for `argmax`, `argmin`, `argsort`, `sort`, `sorted`, `linalg`, `svd`, `eigh`, `eig`, `qr`, `cholesky`, `pinv`, `lstsq`, `solve`, `det`, `scipy`, `torch`, `jax`, `sklearn`, `pickle` in `d447_body.py`; `0` `If`/`IfExp`/`np.where` in `_run_fth4_arm`.

---

## 2. Detailed Findings & Live Counterfactual Probe Receipts

### Major Findings (`2`)
- **M1 (`FTH-3` Probe-to-Main Amplitude-Only Rewind, `d447_probes.py:1072-1082, 1843-1846`):** Without amp reset, `(T=0.0, h_bar=0.85)` collapses to `Critical=0.0000` (while `(T=0.0, h_bar=0.89)` achieves `1.0000` continuously, and `FTH-4` survives without rewind at `0.9500` vs `0.9597`).
- **M2 (`FTH-2` Hardcoded Isochronous Period `omega_pm = 2*pi/t_c2` & Beat-Indexed Abelian Equivalence, `d447_probes.py:576, 640, 671, 721`; `d447_body.py:562-586`):** `±1`-tick jitter collapses `GatedWire_GatedCredit` to `0.20–0.24`; a beat-indexed commuting torus using `(w1_t, w2_t)` achieves `0.9563 / 0.9625` and linear slot buffer `w1*x1 + w2*(Q_fix @ x2)` achieves `0.9525 / 0.9912`.

### Minor Findings (`4`)
- **m1 (`FTH-1`):** Content-independent onset impulse (`gate_0 = 0.998938`, `gate_{t>=1} <= 1.21e-8`); drops to `0.3100` if `t_cue = 2` is preceded by equal-norm distractors.
- **m2 (`FTH-3`):** Stimulus noise scales differ (`0.05/0.03/0.04`) and stateless `max_m(x · k_m)` is disjoint (`0.710/0.932/0.999`), though equalized `0.04` noise yields identical `Endo_joint = 0.9775` vs `Static = 0.5792`.
- **m3 (`FTH-4`):** `AlwaysHot` Day-1 erosion is 100% physical Langevin nucleation + immature duplicate-clone interference (`no_mature_plasticity` identical `0.4944`; `no_immature_plasticity` `D1=0.9833`); adding `T=0.05` breaks Abelian's tie (`joint=0.7847`, still `-0.1750` below Endogenous).
- **m4 (`FTH-2`):** `EMAWM_GatedCredit` receives ungated `xt`, though even gated EMA caps at `All4=0.5500, AB/BA=0.4537`.
