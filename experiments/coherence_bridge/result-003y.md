---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003y
version: 1.0.0
last_updated: 2026-12-17
status: complete
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003y
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [support substitution, zero external load, carryover handoff, gauge ordering, coasting]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Report CB-003Y full-sweep pass on half and zero external wall-support substitution, gauge transfer mechanism, and extended coasting.
---

# Steady interior pacing held both walls upright even with external wall support switched completely off

We tested whether gentle, sustained pacing deep inside the living lattice could
take over the job of holding both outer walls steady as their external wall
support was smoothly dialed down — first to half strength, and then all the
way down to zero. We pitted sustained pacing against the strongest possible
three-burst schedule under the exact same storage budget, a single kick, a
nominal-distance control, a lower-dose drive, untreated withdrawal, and a
full-support reference.

**Every single registered test and verdict passed cleanly.** With half the
outside wall support removed, sustained interior pacing kept both walls inside
tolerance on every fresh start and closely matched the wall error of the fully
supported slab. With outside wall support switched completely off, sustained
interior pacing still held almost every fresh start inside tolerance across the
entire unsupported window — while untreated withdrawal, a single kick, the
nominal-distance control, and even the strongest possible three-burst schedule
at the exact same storage budget all failed every single start.

Mechanically, the living gauge fabric did the heavy lifting directly. Gently
nudging only the slow interior partners lifted the interior couplings slightly
and increased local alignment inside the slab. Because the gauge links couple
layer to layer, that extra order propagated straight outward into the walls'
own horizontal loops, supplying most of the vanished external wall pull through
the lattice's own living field. At the same time, our controls kept the physics
completely honest: locking total actuator travel to match the sparse schedule
reversed the pacing advantage (confirming the gain comes from how much smooth
motion a quadratic storage budget buys as the fast interior spring relaxes),
and extending the zero-support run after interior writes stopped showed the
walls coasting briefly before steadily drifting downward. This establishes
**active, interior-powered support substitution**, not passive unpowered
autonomy.

With an active interior driver now proven capable of carrying the slab cleanly
even at zero external wall support — and with nonlinear saturation measured as
mild and smooth — we now have a genuine, zero-wall-load testbed ready for the
fundamental physics step ahead: either testing whether a steady trickle of
interior pacing can sustain zero-support holding indefinitely without drifting
under shocks, or stepping directly into the probe-and-clock universality test
to distinguish universal gravitational response from ordinary elastic strain.

## Technical Details & Receipts

### Registered verdicts (`all_passed = True`)

All nine integrity gates passed (`engine`, `response`, `settle`, `reference`,
`domain`, `living`, `reconstruction`, `work`, `zero_tail`; `0` detachments
across all 768 branches). All four confirmatory Holm tests cleared decisively
(`p_adj <= 1.54×10⁻⁸`), awarding all four independent verdicts:

* **`half_off_substitution_passed = True`**: `half_off_dense` achieved `32/32`
  intact, **`32/32` sustained both-wall stays** (`8/8` in every batch; `64/64`
  repeats), beating `half_off_sham` (`0/32`, `32–0`, Holm `p = 1.86×10⁻⁹`).
* **`half_off_pacing_passed = True`**: `half_off_dense` cut wall MSE by
  **−82.2%** vs strongest 3-write `half_off_sparse(0,1,3)` (`32.44` vs
  `182.13 × 10⁻⁶`, `31–1`, Holm `p = 1.54×10⁻⁸`).
* **`full_off_substitution_passed = True`**: with verified zero external wall
  support (`j(d) = 0`, zero motion transfer for `d >= 7`, zero switching work
  for `d >= 8`), `full_off_dense` achieved `32/32` intact, **`29/32` sustained
  both-wall stays** (`60/64` repeats; batch counts `7, 8, 7, 7 >= 4`), `31/32`
  center stays, and `0/64` crossings below `0.90`, beating `full_off_sham`
  (`0/32`, `64/64` below `0.90`; `29–0`, Holm `p = 7.45×10⁻⁹`).
* **`full_off_pacing_passed = True`**: `full_off_dense` cut wall MSE by
  **−89.7%** vs strongest 3-write `full_off_sparse(0,1,3)` (`66.49` vs
  `645.97 × 10⁻⁶`, **`32–0` shutout**, Holm `p = 1.86×10⁻⁹`), while holding
  `29/32` vs `0/32` both-wall stays (`29–0`, raw `p = 3.73×10⁻⁹`).
  [Compare trajectories and all twelve branches](handoff-003y.html).

### Primary results across all 12 branches (`n = 32` starts, updates `12..20`)

| Branch | Intact | Both walls | Center | Repeats held | Mean offset | End offset (`t=20`) | Wall MSE × 10⁶ | Gap MSE × 10⁶ | `< 0.90` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `full_support` (100% `j`) | 32/32 | **32/32** | **32/32** | 64/64 | `−0.00021` | `−0.00024` | 28.75 | 3.52 | 0/64 |
| `half_off_dense` (`B₅₀`) | 32/32 | **32/32** | **32/32** | **64/64** | `−0.00184` | `−0.00342` | **32.44** | 2.69 | 0/64 |
| `half_off_sparse` (`0,1,3`, `B₅₀`) | 32/32 | 11/32 | 15/32 | 37/64 | `−0.01159` | `−0.01735` | 182.13 | 4.41 | 0/64 |
| `half_off_dense_distance` | 32/32 | 5/32 | 9/32 | 29/64 | `−0.01452` | `−0.01896` | 241.86 | 2.52 | 0/64 |
| `half_off_single` (`B₅₀`) | 32/32 | 1/32 | 1/32 | 7/64 | `−0.01788` | `−0.02464` | 365.60 | 3.49 | 0/64 |
| `half_off_sham` (`0`) | 32/32 | 0/32 | 0/32 | 0/64 | `−0.03100` | `−0.03975` | 1028.62 | 3.25 | 1/64 |
| `full_off_dense` (`j=0`, `B₁₀₀`) | 32/32 | **29/32** | **31/32** | **60/64** | `−0.00600` | `−0.00975` | **66.49** | 2.67 | **0/64** |
| `full_off_sparse` (`0,1,3`, `B₁₀₀`) | 32/32 | 0/32 | 0/32 | 0/64 | `−0.02384` | `−0.03551` | 645.97 | 3.01 | 0/64 |
| `full_off_dense_distance` | 32/32 | 0/32 | 0/32 | 0/64 | `−0.03039` | `−0.03949` | 979.36 | 3.82 | 0/64 |
| `full_off_dense_half` (`¼B₁₀₀`) | 32/32 | 0/32 | 0/32 | 0/64 | `−0.03277` | `−0.04262` | 1136.27 | 3.71 | 0/64 |
| `full_off_single` (`B₁₀₀`) | 32/32 | 0/32 | 0/32 | 0/64 | `−0.03626` | `−0.05012` | 1416.50 | 3.15 | 5/64 |
| `full_off_sham` (`j=0`, `0`) | 32/32 | 0/32 | 0/32 | 0/64 | `−0.06098` | `−0.07818` | 3875.84 | 2.57 | 64/64 |

### Registered 4-test Holm family

| Confirmatory comparison | Metric | W / L / T | Raw `p` | Holm `p` | Mean change | Gain |
|---|---|---:|---:|---:|---:|---|
| `half_off_dense` vs `half_off_sham` | Both walls | 32 / 0 / 0 | `4.66×10⁻¹⁰` | **`1.86×10⁻⁹`** | `+1.000` | **Yes** |
| `full_off_dense` vs `full_off_sparse` | Survival-first MSE | 32 / 0 / 0 | `4.66×10⁻¹⁰` | **`1.86×10⁻⁹`** | `+579.49×10⁻⁶` | **Yes** |
| `full_off_dense` vs `full_off_sham` | Both walls | 29 / 0 / 3 | `3.73×10⁻⁹` | **`7.45×10⁻⁹`** | `+0.906` | **Yes** |
| `half_off_dense` vs `half_off_sparse` | Survival-first MSE | 31 / 1 / 0 | `1.54×10⁻⁸` | **`1.54×10⁻⁸`** | `+149.69×10⁻⁶` | **Yes** |

### Registered diagnostics, nonlinear fidelity, and coasting

* **Nominal-distance reversal:** Locking actuator travel to `sparse(0,1,3)`'s
  nominal travel (`dense_distance`, ~28.9% realized storage) **reversed** the
  pacing advantage in both regimes: `dense_distance` lost to `sparse` `7/25`
  (`p = 0.0021`) at `half_off` and `0/32` (`p = 4.66×10⁻¹⁰`) at `full_off`,
  while `dense` beat `dense_distance` `31/1` (`half_off`) and `32/0` (`full_off`).
* **Functional restoration vs `full_support`:** `half_off_dense` (`32.44 × 10⁻⁶`,
  `32/32`) was statistically indistinguishable from `full_support` (`28.75 × 10⁻⁶`,
  `32/32`; `19/13`, raw `p = 0.377`), without claiming formal equivalence.
  `full_off_dense` (`66.49 × 10⁻⁶`, `29/32`) remained modestly above
  `full_support` (`7/25`, raw `p = 0.0021`), driven by mild nonlinear
  saturation and late coasting sag.
* **Executed-policy nonlinear fidelity & dose response ([followup-003y.json](receipts/followup-003y.json), `32/32` complete pairs, `0` missing):**
  * Withdrawal drop (`sham − full_support`): `102.5% ± 1.3%` of linear at
    `half_off` (`−0.03079` vs `−0.03003`) and `101.2% ± 0.5%` at `full_off`
    (`−0.06077` vs `−0.06006`).
  * Interior lift (`dense − sham`): **`97.3% ± 1.5%`** of executed linear lift
    at `half_off` (`+0.02917` vs `+0.02997`) and **`91.7% ± 0.8%`** at
    `full_off` (`+0.05498` vs `+0.05993`).
  * Dose response under identical `full_off` withdrawal (`full_off_dense` vs
    `full_off_dense_half` at `0.25 B₁₀₀`): lift ratio **`1.949 ± 0.019`** vs
    linear `2.000`, isolating mild `~2.6%` sublinear saturation.
* **Direct gauge-field substitution mechanism:** On `full_off_dense` (updates
  `12..20`), raising interior couplings by only `ΔK_I = +0.0975` (`R'` softened
  `−10.0%`) ordered interior horizontal plaquettes (`Δp_I = +0.01508`), which
  propagated across the vertical links to raise outer-wall horizontal plaquettes
  (`Δp_wall = +0.01337`) and intrinsic wall gauge alignment by **`Δc_wall = +0.01234`**
  — directly substituting **85.9%** of the removed external load `j_bar = 0.01436`
  (and `+0.00659` = **91.8%** of `0.5 j_bar` on `half_off_dense`).
* **No-write coasting (`t = 17..20` and extended `t = 17..32`):**
  All 4 missed repeats of `full_off_dense` (`60/64` held) occurred at updates
  `19` or `20` after writes ended at `d = 15` (`64/64` held through update 18;
  3 of 4 missed by `<= 0.00040`). Across the extended `j = 0` coast (`t = 17..32`),
  `full_off_dense` stayed `32/32` intact without detachment while drifting
  steadily downward (`e16 = −0.00515`, `e20 = −0.00975`, `e24 = −0.01762`,
  `e28 = −0.02752`, `e32 = −0.03878`, `0/32` stays through 32), compared with
  `full_off_sham` (`e20 = −0.07818`, `e32 = −0.12902`) and `full_support`
  (`31/32` stays through 32, `e32 = −0.00061`).

### Apples-to-apples 20-update thermodynamic & source ledger (mean per repeat)

| Branch | Write `B` | Travel `Σ‖ΔS‖` | Peak `‖L‖` | `W_switch` | Motion `T` | Post `D_K` | Post `D_S` | Rate work |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `full_support` | `.00000` | `.0000` | `.0034` | `.00000` | `−.00004` | `.00024` | `.00008` | `+.00032` |
| `half_off_sham` | `.00000` | `.0000` | `.0035` | `.13696` | `−.00623` | `.00036` | `.00020` | `+.00056` |
| `half_off_sparse` | `.02076` | `.3395` | `.1215` | `.13751` | `−.00246` | `.00957` | `.01220` | `+.00007` |
| `half_off_dense` | `.02076` | `.6335` | `.0730` | `.13740` | `−.00057` | `.00714` | `.01399` | `−.00048` |
| `half_off_dense_distance` | `.00598` | `.3401` | `.0398` | `.13720` | `−.00300` | `.00226` | `.00413` | `+.00016` |
| `full_off_sham` | `.00000` | `.0000` | `.0038` | `.27285` | `−.00214` | `.00070` | `.00053` | `+.00124` |
| `full_off_sparse` | `.08304` | `.6789` | `.2429` | `.27504` | `+.00005` | `.03721` | `.04879` | `−.00083` |
| `full_off_dense` | `.08304` | `1.2618` | `.1460` | `.27458` | `−.00041` | `.02755` | `.05613` | `−.00268` |
| `full_off_dense_distance` | `.02402` | `.6801` | `.0784` | `.27374` | `−.00125` | `.00823` | `.01648` | `−.00026` |
| `full_off_dense_half` | `.02076` | `.6305` | `.0730` | `.27370` | `−.00129` | `.00722` | `.01431` | `−.00006` |

At identical storage `B₁₀₀ = .08304`, `full_off_dense` cut fast live dissipation
`D_K` by **26.0%** vs `full_off_sparse` (`.02755` vs `.03721`) and **31.2%** vs
`full_off_single` (`.04007`) and cut peak lag stress by **40%** vs `sparse` and
**64%** vs `single`, while shifting loss into sustained partner exchange `D_S`
and purchasing `1.86×` more actuator travel. Ratios between switching work and
interior storage belong to distinct weighted ledgers and are not thermodynamic
efficiencies.

### Verification

* [Pre-run review](review-003y.md) (Astra R1: `0 P0 / 0 P1`, 99 detachment
  stress cases) and [pre-run lock](receipts/cb-003y/lock.json) at
  `412abc625590b1b0a539dabfa3999fe48c55dc90` with Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `a3ae8a9da5a69824b4a4be6b9619a8c11a971c444bf7c9cbb074a9713c45d262`.
* [Eight Lean exports](SupportHandoff.lean) compiled with warnings fatal and
  standard axioms only. [Log](receipts/lean-003y.log).
* All `18,688` live updates and `307,200` gauge sweeps across `768` branches
  completed with `0` detachments and all nine gates passing. Maximum
  discrepancies: `5.55×10⁻¹⁶` (jumps/distance), `4.63×10⁻¹⁵` (work/source
  balance), `6.66×10⁻¹⁶` (state), `3.41×10⁻¹³` (source).
  [Independent audit](handoff_audit.py) rebuilt all 768 branches, schedules,
  zero-support tail, and 4 Holm tests.
* [Summary](receipts/cb-003y/summary.json) SHA-256
  `7e42fbba259ccde8c2742ae26dd0b9bab5c4c5493d53291437360bf60e201efb`.
  [Raw manifest](receipts/cb-003y/SHA256SUMS) SHA-256
  `7680c5e434cb48ff8771ddbccb51e1eb3e5be44a3dab547e0bab5baeb2a2c4d9`.
* [Clean replay](receipts/replay-003y.log) matched the [original run](receipts/run-003y.log)
  byte-for-byte across all 36 archive files. Local commit `6b2870184` preserves
  all 32 original world archives; only temporary replay duplicates were removed.
  [Reproduction instructions](README.md#reproduce-cb-003y).
