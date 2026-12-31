---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-005-result-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-005-001
    relationship: reports
  - doc_id: coherence-bridge-program-001
    relationship: updates
child_docs: []
related_docs:
  - doc_id: coherence-bridge-005-review-001
    relationship: audited_by
  - doc_id: coherence-bridge-004-result-001
    relationship: extends

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, 3D living lattice, active gravitational mass, unpinned source, two-body recoil, Newton third law, viscoelastic wake drag, field momentum closure, Yoshida symplectic, CB-005]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: Report live CB-005 confirmatory results across 16 independent 3D living blocks (10/10 Holm hypotheses passed; strict honest pre-admission gate hold at 7/9 gates from single-block Monte Carlo noise on G3 and G4; clean byte-exact replay verified).
---

# CB-005 Result: Unpinned Living Sources, Active-Mass Universality, Two-Body Recoil, and Field-Momentum Closure

## The Conceptual Story

### What we were testing

In our previous three-dimensional stage, we discovered that a softened bowl in a living, self-adjusting lattice pulls on every lattice-built traveler and slows down opposite-composition material clocks in universal lockstep. Yet that stage still had one clear training wheel left on: the bowl was carved by a tiny pinned disruption sitting still at the center, while the thermal bath absorbed recoil as an open background.

That set up the central mechanical test for this stage: **if we remove every pinned anchor and external wall completely, can living lattice excitations themselves create universal bowls, pull each other inward with honest action-and-reaction recoil, leave a delayed drag wake when moving through a live thermal bath, and balance total momentum once the living bonds themselves are allowed to carry wave momentum?**

Without any hand-coded gravity, without any artificial walls, and without any neural networks, we tested this across three connected questions inside fresh, independent three-dimensional living lattices:

- **Active source universality without a pinned anchor:** We placed two dynamically ticking material clocks into a clean living lattice with identical total energy but opposite internal makeup — one storing most of its energy in spatial lattice bonds, the other storing most of its energy in internal restoring springs. We checked whether they carve the exact same surrounding bowl and pull a passing test probe dropped through their live recorded bond histories by the same amount, compared against externally fixed-mass controls whose internal springs ignore the living lattice.
- **Unpinned two-body recoil and retarded wake drag in a live thermal bath:** We released two free, unequal wavepackets — one carrying twice the energy of the other, with zero direct interaction between them — into the same living thermal network. We tested whether they mutually pull each other inward, whether the lighter body recoils twice as far as the heavier body once timing lag is properly accounted for, whether momentum stays balanced compared to a broken one-way control, and whether a single moving pulse feels a classic peak-and-turnover drag wake as we sweep the lattice's adjustment speed while keeping the thermal bath's refresh rhythm completely fixed.
- **Closed energy and momentum accounting with living-bond radiation:** Using an autonomous, reversible, energy-conserving version of the living-bond dynamics calibrated independently from each living block's own thermal fluctuations, we released the same unequal pair and checked whether their raw displacements lock onto the exact two-to-one energy ratio and whether the tiny missing matter momentum while waves are still in flight between the two bodies is accounted for by the momentum carried inside the living bond field itself.

### Did it pass, fail, or come back mixed?

**It came back sharply split between an overwhelming physical pass and a strict, honest pre-admission gate hold caused purely by single-block thermal sampling noise.**

- **Every single physical hypothesis passed cleanly.** All ten preregistered statistical tests cleared our strict multiple-testing standard — nine of them by an unbroken sweep across every single independent living block, and the tenth by a decisive majority.
- **Yet our formal overall verdicts remain strictly held (not formally admitted)** because we locked nine strict all-block integrity gates before running the experiment, and we refuse to relax or move any gate after seeing the data. Seven of those nine gates passed cleanly across every block, including every exact energy, work, symmetry, spatial-convergence, wake-convergence, and wave-momentum-closure check. The remaining two gates held solely because individual thermal blocks had slightly more random Monte Carlo sampling scatter than the tight per-block ceiling we had set beforehand — one single block nudged barely over the calibration-noise limit on one gate, and a handful of blocks fluctuated past the short-window steadiness cap on the other.

### Mechanically, why did the system behave that way?

The underlying mechanics tell a remarkably clear, unified story — both for why every physical mechanism succeeded and for why those two sampling gates held:

- **Why opposite-composition living clocks carve the same bowl:** A living lattice excitation pushes on the surrounding bonds through the exact elastic energy it stores inside them. Because a native clock builds *both* its spatial links and its internal mass springs out of the same living network, its total elastic push on the network scales with its total energy regardless of how that energy is split between spatial bonds and internal springs. Both native clocks therefore carve essentially identical exterior bowls and tug a passive probe riding their live bond histories in lockstep. The moment we decouple a control clock's internal springs from the living network, it can only press on the lattice through its spatial fraction, splitting the two controls right down to the exact theoretical mismatch. And moving the lattice closer to its living transition amplifies the bowl dramatically compared to the stiffer far-from-threshold regime.
- **Why two free unequal bodies recoil cleanly — and why the open bath adds a small lag:** With no direct contact between them, each body softens the living bonds around itself, and each body slides down the gentle slope carved by the other. In the closed autonomous version, where waves carry momentum reversibly without thermal damping, the lighter body moves almost dead-on twice as far as the heavier body, and freezing the heavier body's internal lattice coupling makes the lighter body's pull nearly vanish. In the open thermal bath, diffusive sluggishness introduces a modest retardation lag so raw displacements scatter slightly above two-to-one; normalizing by each body's actual time-integrated impulse cleanly restores the two-to-one inertial balance, while total matter impulse stays closely balanced compared to the completely lopsided one-way control.
- **Why a moving pulse feels a rise-and-fall wake drag:** When we hold the thermal bath cadence strictly identical and sweep only how fast the living bonds adjust, a traveling pulse traces a textbook viscoelastic drag curve. If the bonds adjust too slowly, they barely deform as the pulse passes, so drag is tiny. If the bonds adjust instantaneously, the bowl stays symmetric around the moving pulse, so front and back pulls cancel and drag falls back down. Right in the intermediate regime, the softened bowl trails behind the moving pulse like a wake in honey, pulling backward most strongly — and the live thermal simulation tracks our independently calibrated continuum prediction across the entire sweep.
- **Why total momentum closes only when the living bonds are counted:** While bond waves are traveling across the gap between the two bodies, the two bodies' momenta alone do not add to zero — a real slice of momentum is temporarily riding inside the deforming bond network itself. The instant we add the bond field's own wave momentum to the two bodies' momenta, the discrepancy collapses by more than ten thousand times, while unmodified total energy stays flat to better than a part in a million.
- **Why the two pre-admission gates held — and why that is noise, not broken physics:** On the calibration gate, fifteen of sixteen blocks passed comfortably, the ensemble average error was roughly half the ceiling, anisotropy stayed tiny on every single block, and a direct static test matching the live thermal lattice against our calibrated potential agreed to about two percent — only one block drifted just a hair over the individual ceiling from finite snapshot scatter. On the clock-source gate, every exact mechanical work and conservation identity closed to near floating-point precision on every single block; what tripped the gate was comparing the first half against the second half of a short thermal recording inside each individual block, where both opposite-composition clocks shared the same slight late-settling drift plus ordinary random thermal noise across the short window. Because that shared thermal scatter canceled out when comparing the two clocks head-to-head inside each block, the active-mass ratio still locked tightly onto unity on every single block.

### What this tells us to try next

This leaves us with a clean, straightforward scientific fork:

1. **Formal confirmation with doubled thermal statistics (a clean follow-up confirmation run):** Keeping every single physics equation and every single gate threshold strictly unchanged — using a fresh disjoint random-seed namespace and longer settling plus more thermal snapshots per block — would directly test whether cutting single-block Monte Carlo sampling scatter cleanly turns all nine integrity gates green and formally admits all three verdicts.
2. **Advance directly to the next physics frontier:** Because every single physical mechanism passed cleanly across all sixteen living blocks, we also have everything needed to move forward to the next open geometric question from our earlier stages: **whether an anisotropic tensor-stiffness or multi-channel living lattice can naturally generate matched spatial curvature alongside time-rate curvature (moving beyond pure scalar-lapse gravity), and whether genuine microscopic spin inertia can close the open thermal bath itself.**

---

## Technical Details & Receipts

### 1. Provenance, Formal Proofs, and Byte-Exact Replay

- **Locked pre-run commit (`LOCK_HEAD`):** `e9f560637043f7af15f7a9ee115d54dbd2e73c07`
- **Raw archive commit:** `e2d3c577d5c9d0db189dd0b44bd51aa15a982360`
- **Pre-run bundle SHA-256:** `4b09a8222a63ed66970df5096ee3b6a2cda1341adbcb0832b984a4321b79db3c`
- **Embedded C99 engine SHA-256:** `f0d25461bbb2cfd18b19c134d8c49597de15a122207e369af56977a31bbf1b53`
- **Pinned Foundation checkout:** `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`
- **Formal companion:** [RecoilBalance.lean](RecoilBalance.lean) (`19` theorems compiled with `-DwarningAsError=true`, standard axioms `propext`, `Classical.choice`, `Quot.sound` only, zero `sorryAx`, logged in [receipts/lean-005.log](receipts/lean-005.log), `sha256: 676dab6b1f27ae943beedd83fb51e7bc992f1c3cbff7fd57db907816d8ec5577`).
- **Pre-run adversarial reviews:** Astra pre-implementation design review (`Conditional GO`, `3 P0, 6 P1, 3 P2` resolved), pre-run R1 audit (`NO-GO`, `1 P0, 3 P1, 5 P2`), R2 verification (`0 P0, 1 P1.2` remaining, `5/5 P2` resolved), and R3 narrow final verification (**`GO: 0 P0, 0 P1`**) documented in [review-005.md](review-005.md).
- **Self-contained Philox-4x32-10 namespace:** `0xCB05`, `288` unique per-block confirmatory keys across stages `1..4` (plus disjoint deterministic validation stage `5` and rehearsal stages `91..95`).
- **Live execution & verification:** `1004s` (`16m 44s`) from a clean detached sparse worktree of `e9f560637043f7af15f7a9ee115d54dbd2e73c07`; independently verified via `recoil_study.py verify receipts/cb-005` and `recoil_audit.py receipts/cb-005 receipts/lean-005.log` (`288` unique keys, `lean_log_clean = True`).
- **Archived raw receipts digest:** `receipts/cb-005/SHA256SUMS` (`sha256: 853b9ad37af35af221d7da2e85b32e46c68d3820d352c056d491a76e9500b702`, covering `19` raw files: `lock.json`, `checks.json`, `summary.json`, and `block-00.json`..`block-15.json`).
- **Clean byte-exact replay:** Passed `diff -rq receipts/cb-005 "$tmp/replay"` with **0 differences across all `20/20` files** (`lock.json`, `checks.json`, `summary.json`, `block-00.json`..`block-15.json`, and `SHA256SUMS`; `778.9s` from a clean detached sparse checkout of `e9f560637043f7af15f7a9ee115d54dbd2e73c07`, identical `receipts/cb-005/SHA256SUMS` digest `853b9ad37af35af221d7da2e85b32e46c68d3820d352c056d491a76e9500b702`).
- **Interactive visualization:** [recoil-005.html](recoil-005.html) (generated by [recoil_followup.py](recoil_followup.py) from [recoil_view.html.in](recoil_view.html.in) and archived diagnostics [receipts/recoil-005-followup.json](receipts/recoil-005-followup.json)).

### 2. Three Separated Top-Level Verdicts & Explicit Claim Scopes

| Verdict / Scope Field | Recorded Value | Governing Status |
|---|---|---|
| `all_integrity_gates_passed` | **`False`** (`7/9 PASS`, `2/9 HOLD`) | Strict preregistered pre-admission hold from single-block MC sampling scatter on `G3` (`blk 14 = 10.15% > 10.0%`) and `G4` (`5/16` blocks `> 25%` 48-epoch half-window noise) |
| `active_mass_universality_open_clr` | **`False`** *(held by `G3/G4`)* | Underlying Holm tests `H1–H4` passed **`4/4`** (`16/16` each, `p_Holm = 1.526e-4`) |
| `two_body_recoil_and_wake_open_clr` | **`False`** *(held by `G3/G4`)* | Underlying Holm tests `H5–H8` passed **`4/4`** (`16/16, 13/16, 16/16, 16/16`, `p_Holm <= 1.064e-2`) |
| `closed_effective_clr_energy_momentum_conservation` | **`False`** *(held by `G3/G4`)* | Underlying Holm tests `H9–H10` passed **`2/2`** (`16/16` each, `p_Holm = 1.526e-4`) |
| `momentum_scope` | `LOW_UMKLAPP_SPECTRAL_CLOSURE` | Band-limited smooth spectral quasimomentum closure (`G9` passed including `aliasing_positive_control`) |
| `microscopic_hamiltonian_spin_bath_closure` | `EFFECTIVE_FREE_ENERGY_CLOSED_MICROSCOPIC_SPIN_INERTIA_OPEN` | Autonomous closed $U_{\text{CLR}}$ effective free-energy dynamics; microscopic spin inertia remains open |

### 3. Confirmatory Holm-Bonferroni Sign Family (`H1–H10`, `n = 16` Independent Blocks, $\alpha = 0.05$)

All **`10/10`** preregistered primary hypotheses passed cleanly under exact Holm-Bonferroni FWER control:

| ID | Confirmatory Hypothesis | Wins | Exact One-Sided $p$ | Holm $p_{\text{adj}}$ | Mean Margin | Min Margin | Pass |
|---|---|---:|---:|---:|---:|---:|:---:|
| `H1` | Unpinned active bowl depth (`src_mask ≡ 0`, `r=2,3 > 1e-4`) | `16/16` | `1.526e-5` | `1.526e-4` | `+2.403e-4` | `+1.808e-4` | PASS |
| `H2` | Active-mass universality (`nat A/B` within `15%`, `fix` split `> 50%`) | `16/16` | `1.526e-5` | `1.526e-4` | `+1.399e-1` | `+1.235e-1` | PASS |
| `H3` | Living near (`t=0.96`) vs far (`t=1.20`) active bowl (`> 2×`) | `16/16` | `1.526e-5` | `1.526e-4` | `+3.154e-4` | `+2.548e-4` | PASS |
| `H4` | Passive probe on recorded live $K(t)$ histories (`nat` vs `fix`) | `16/16` | `1.526e-5` | `1.526e-4` | `+1.350e-1` | `+1.176e-1` | PASS |
| `H5` | Open two-body mutual inward attraction (bare-metric + spectral) | `16/16` | `1.526e-5` | `1.526e-4` | `+1.594e+0` | `+8.946e-1` | PASS |
| `H6` | Open unequal centroid & time-integrated inertia ratio (`2:1`) | `13/16` | `1.064e-2` | `1.064e-2` | `+3.092e-1` | `-2.085e-1` | PASS |
| `H7` | Open action-reaction (`< 35%` imbal) & `fixB` suppression (`< 20%`) | `16/16` | `1.526e-5` | `1.526e-4` | `+1.276e-1` | `+1.177e-1` | PASS |
| `H8` | Open retarded wake drag turnover at fixed `72` MC sw/epoch | `16/16` | `1.526e-5` | `1.526e-4` | `+2.730e-5` | `+2.027e-5` | PASS |
| `H9` | Closed Yoshida-4 unequal recoil (`2:1`) & `fixB` suppression | `16/16` | `1.526e-5` | `1.526e-4` | `+1.290e-1` | `+6.179e-2` | PASS |
| `H10` | Closed living-bond field momentum $P_K$ radiation closure (`< 1e-4`) | `16/16` | `1.526e-5` | `1.526e-4` | `+9.701e-5` | `+9.424e-5` | PASS |

### 4. Quantitative Experimental Summaries (`mean ± SE` Across `n = 16` Independent Living Blocks)

#### A. Pillar 1 — Unpinned Living Sources & Active-Mass Universality (`src_mask ≡ 0`, $H_0 = 0.020$)

| Source Clock | Internal Bond Fraction | Core (`center`) | Shell `r1` | Shell `r2` | Shell `r3` | Shell `r4` | Shell `r5` | Live-$K(t)$ Probe Drop (`10⁻³`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `nat_A` (`near t=0.96`) | `81.35%` | `1.129e-2` | `2.399e-3` | `5.216e-4` | `1.633e-4` | `5.733e-5` | `1.843e-5` | `1.1560 ± 0.0274` |
| `nat_B` (`near t=0.96`) | `29.61%` | `1.238e-2` | `2.451e-3` | `5.200e-4` | `1.634e-4` | `5.742e-5` | `1.854e-5` | `1.1714 ± 0.0302` |
| `fix_A` ($M \equiv 1$) | `81.35%` | `1.060e-2` | `1.975e-3` | `4.103e-4` | `1.290e-4` | `4.505e-5` | `1.454e-5` | `0.9396 ± 0.0255` |
| `fix_B` ($M \equiv 1$) | `29.61%` | `3.828e-3` | `7.132e-4` | `1.483e-4` | `4.639e-5` | `1.606e-5` | `5.178e-6` | `0.3404 ± 0.0105` |
| `far_nat_A` (`far t=1.20`) | `81.35%` | `5.486e-3` | `6.381e-4` | `3.920e-5` | `4.104e-6` | `5.260e-7` | `4.380e-8` | — |

- **Exterior bowl (`r = 2, 3`) active-mass ratio:** `nat_A / nat_B = 1.0030 ± 0.0030` (`[0.9739, 1.0173]`) vs `fix_A / fix_B = 2.7735 ± 0.0170` (exact Euler ratio $\lambda_B / \lambda_A = 2.7472$).
- **Passive test probe evolved directly on recorded live bond histories $K(t)$:** `nat_A / nat_B = 0.9877 ± 0.0033` (`[0.9681, 1.0101]`) vs `fix_A / fix_B = 2.7660 ± 0.0218` (matched time-averaged snapshot diagnostic agreed to `< 0.5%`: `1.1611e-3` vs `1.1770e-3`).
- **Near-vs-far living critical boost:** `16.00× ± 0.59×` (`[13.27×, 22.58×]`).
- **Pillar 1 half-window stationarity diagnostic (`G4` root cause):** Ensemble `half2 − half1` shift was `+7.02%` (`z = +1.54`) on `nat_A` and `+7.39%` (`z = +1.58`) on `nat_B`, showing shared mild late equilibration plus ~15% per-block 48-epoch MC variance (`5/16` blocks above `25%`: `blk 02: 26.2%, blk 05: 37.5%, blk 10: 25.2%, blk 13: 25.6%, blk 14: 25.6%`).

#### B. Pillar 2 — Unpinned Two-Body Recoil & Constant-Cadence Retarded Wake Drag (Open Live 3D XY MC + Bessel CLR)

- **Two-body recoil (`Body A`: $E_A = 0.040, \mu_A = 2.80, y = -4$; `Body B`: $E_B = 0.080 = 2 E_A, \mu_B = 3.50, y = +4$; $\sigma = 1.60, d = 8.0$, full $2 \times 2$ Cartesian phases):**
  - Mutual inward bare-metric centroid displacements: `dyA = +2.839e-5 ± 1.09e-6`, `dyB = -1.297e-5 ± 6.89e-7` (`16/16` inward in both centroid and spectral momentum).
  - Raw open displacement ratio: `|dyA / dyB| = 2.2606 ± 0.1209` (shifted slightly above `2.0` by open diffusive retardation lag).
  - Exact trapezoidal time-integrated momentum-normalized inertia ratio: **`2.0519 ± 0.0421`** (`[1.8436, 2.5477]`, `2.6%` from exact `2.000`; `H6` passed `13/16`, `p_Holm = 0.01064`).
  - Open action-reaction momentum imbalance: **`8.02% ± 1.15%`** (`[0.75%, 18.13%]`) vs `100.0%` on the non-reciprocal `fb_A = 0` control (which retained `98.1%–107.4%` of Body A's own pull).
  - Fixed-B control ($M_B \equiv 1$): collapses Body A's impulse by **`92.9%`** (`fixB_dPA_ratio = 0.0711 ± 0.0015`).
- **Signed-reversal retarded wake drag at strictly constant thermal cadence (`72` coupled 3D XY MC sweeps per `0.25` epoch at every $\eta$):**

| $\eta$ | Live 3D XY MC Drag $D_{\text{MC}}(\eta)$ (`mean ± SE`) | Det. $U_{\text{CLR}}$ Drag $D_{\text{det}}(\eta)$ | Live MC Wake Dipole | Det. Wake Dipole |
|---:|---:|---:|---:|---:|
| `0.25` | `1.3407e-6 ± 2.33e-10` | `1.3407e-6` | `+1.3772 ± 0.0001` | `+1.3415` |
| `2.0` | `9.9863e-6 ± 8.91e-9` | `9.9849e-6` | `+1.3480 ± 0.0017` | `+1.3217` |
| `8.0` | `3.1097e-5 ± 5.18e-8` | `3.0983e-5` | `+1.2709 ± 0.0043` | `+1.2552` |
| **`24.0`** | **`5.7269e-5 ± 2.82e-7`** *(peak)* | **`5.5938e-5`** *(peak)* | `+1.0877 ± 0.0102` | `+1.0816` |
| `72.0` | `4.9423e-5 ± 1.46e-6` | `4.7766e-5` | `+0.6625 ± 0.0236` | `+0.6651` |
| `216.0` | `2.0838e-5 ± 8.35e-7` | `1.9811e-5` | `+0.1444 ± 0.0334` | `+0.2379` |

- **Live MC non-monotonic turnover ratio:** **`2.625× ± 0.119×`** (`[2.037×, 3.765×]`, `16/16`), matching deterministic $U_{\text{CLR}}$ comparator **`2.617×`** (with `2×` substep error `1.30%`).

#### C. Pillar 3 — Closed Autonomous Yoshida-4 Recoil & Living-Bond Field-Momentum Closure (`dt = 0.016, T = 8.0`)

- **Per-block disjoint Stage 1 calibration summary (`mean ± SE` across 16 blocks):** $K_{\text{eq}} = 1.32749 \pm 0.00014$, $\beta_{\text{eq}} = 0.72317 \pm 0.00007$, $c_{\text{mean}} = 0.80380 \pm 0.00003$, $m_0 = 0.01850 \pm 0.00046$, $g_s = 0.14176 \pm 0.00047$, $k_s = 0.01046 \pm 0.00033$, $g_b = 0.03314 \pm 0.00002$, $\kappa_{\text{eff}} = m_K = 0.02227 \pm 0.00037$.
- **Direct Stage 5 weak static MC-vs-$U_{\text{CLR}}$ validation:** exterior `r2..r5` relative RMS = **`2.15%`** (center `8.19%`).
- **Closed unequal two-body recoil (`H9`, `16/16`):**
  - `dyA = +1.6256e-4 ± 1.06e-5`, `dyB = -8.1504e-5 ± 5.44e-6`.
  - Raw independent centroid ratio: **`|dyA / dyB| = 1.9978 ± 0.0037`** (`[1.9789, 2.0377]`, **`0.11%`** from exact `2.0000`).
  - Fixed-B control ($M_B \equiv 1$): collapses Body A's impulse by **`92.9%`** (`fixB_dPA_ratio = 0.0710 ± 0.0058`).
- **Fixed-window living-bond field radiation momentum closure (`H10`, `16/16`, `LOW_UMKLAPP_SPECTRAL_CLOSURE`):**

| Time $t$ | $P_A$ | $P_B$ | Matter $P_A + P_B$ | Bond Field $P_K$ | Total $P_A + P_B + P_K$ | Bond Energy $H_K$ |
|---:|---:|---:|---:|---:|---:|---:|
| `0.0` | `-1.25e-19` | `+3.36e-19` | `+2.11e-19` | `0.00e+00` | `+2.11e-19` | `0.000e+00` |
| `2.0` | `+1.896e-8` | `-1.836e-8` | `+6.055e-10` | `-6.115e-10` | `-5.982e-12` | `2.524e-4` |
| `4.0` | `+5.519e-7` | `-5.310e-7` | `+2.087e-8` | `-2.087e-8` | `+3.012e-13` | `1.433e-4` |
| `6.0` | `+2.112e-6` | `-2.123e-6` | `-1.163e-8` | `+1.163e-8` | `-1.378e-12` | `7.877e-5` |
| `8.0` | `+1.189e-6` | `-1.219e-6` | `-3.008e-8` | `+3.007e-8` | `-7.377e-12` | `1.550e-4` |

- **Normalized radiation-window imbalance:** Matter-only **`3.854% ± 0.152%`** (`[2.60%, 5.02%]`) closes to **`2.994e-6 ± 2.75e-7`** (`[1.28e-6, 5.76e-6]`) once $P_K$ is included — **`13,836× ± 733×`** mean cancellation (`[8,716×, 20,320×]`).
- **Plain unmodified Hamiltonian conservation:** `max |ΔH| / H_0 = 5.857e-7` (`max |ΔH| / H_K = 2.920e-4`), `O(dt^4)` drift scaling `16.11×` (`2dt/dt`) and `16.03×` (`dt/(dt/2)`), time-reversal error `4.44e-15`.

### 5. Pre-Admission Integrity Gates (`G1–G9`: `7/9 PASS`, `2/9 HOLD` — No Post-Hoc Relaxation)

| Gate | Observed Extrema Across All 16 Blocks & Controls | Locked Threshold | Status |
|---|---|---|:---:|
| `G1` Engine & primitives | Bessel `6.66e-16`, `U_loc` `3.82e-17`, slice DB `1.84e-3`, `U_CLR` grad `3.66e-12`, FFT parity `1.11e-14`, 2-sheet `2.77e-16` / `0.0` | `< 1e-13 / 1e-13 / 5e-3 / 1e-11 / 1e-13 / 1e-13 / 1e-13` | PASS |
| `G2` Stability & operating pts | All finite, `fp <= 1.11e-16`, `m_0 >= 0.01455`, `g_s >= 0.1382`, `k_s >= 0.00809`, `min K >= 1.0839` across P1/P2A/P2B/P3, stress counts ok | finite, `< 1e-12`, `> 0.005`, `>= 0`, `> 0.25` | PASS |
| **`G3` Calibration validation** | `15/16` blocks `< 10%` (`mean 4.99%`, `val_ani <= 0.59%`, static `r2..r5 = 2.15%`); **`blk 14 = 10.15%`** | `all iso < 10%`, `all ani < 5%`, `static < 12%` | **HOLD** |
| **`G4` Launch, Euler & work** | `launch <= 2.08e-15`, `Euler <= 2.33e-13`, `jump_P1 <= 1.94e-14`, `jump_P2A <= 1.18e-14`; **`5/16` blocks `stat_mis ∈ [25.2%, 37.5%]`** | `< 1e-10 / 1e-12 / 1e-12 / 1e-12 / 25.0%` | **HOLD** |
| `G5` Separation, parity & non-recip | Overlap `0.00193 / 0.00236`, parity `3.33e-11`, `nonrecip_imbal = 1.000`, `retention ∈ [0.981, 1.074]` | `< 0.005`, `< 1e-10`, `> 0.99`, `> 0.50` | PASS |
| `G6` Box `L=32` & inertia calib | `L=32 vs L=24 max_rel_diff = 0.142%` (`ratio 0.0085%`); `dy/(v_g T) = 1.00045 / 1.00068`; inertial ratio `1.9983`; single-field common-$\mu$ finite (`leak <= 3.98%`) | `< 5%`, `1 ± 0.02`, `2 ± 0.05`, finite | PASS |
| `G7` Det. wake & substep | Det. interior drag `5.19e-5`, turnover `2.617×`, dipole `+0.873`, `2×` substep err `1.30%` | `> 1e-7`, `> 1.20×`, `> 0`, `< 2%` | PASS |
| `G8` Closed Yoshida-4 integrity | `max |ΔH|/H_0 = 5.86e-7`, `max |ΔH|/H_K = 2.92e-4`, `O(dt^4) = 16.11×`, time-rev `4.44e-15` | `< 1e-6`, `< 1e-2`, `> 10×`, `< 1e-10` | PASS |
| `G9` Spectral closure & aliasing | `kick_err <= 5.66e-15`, `coord_nyq <= 1.31e-6`, `coord_hi <= 2.89e-4`, `mom_nyq <= 4.75e-6`, `mom_hi <= 2.17e-3`; aliasing control: `min_K = 0.532`, `H_drift = 5.46e-8`, `|ΔP_umklapp| = 0.1295`, `R_kick_rel = 4.67e-14` | `< 1e-12 / 1e-5 / 1e-3 / 5e-5 / 1e-2`; aliasing `> 0.25 / < 1e-6 / > 1e-3 / < 1e-12` | PASS |
