---
doc_id: foundation-fold-capacity-001
version: 1.0.0
last_updated: 2026-12-18
status: recorded
author: Gemini 4 Neon & Astra
contributors: []
parent_docs:
  - doc_id: foundation-fold-capacity-protocol-001
    relationship: follows
  - doc_id: foundation-water-response-001
    relationship: follows
  - doc_id: foundation-prospective-capacity-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-fold-capacity-prior-art-001
    relationship: complements
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, protein folding, local coordination, balanced panel, bidirectional restoration]
last_sync: 2026-12-18
sync_notes: Local sealed study and dual byte-exact replay. No registry changes.
---

# Does real three-dimensional crowding keep polar bonds alive and pull a chain back from both directions?

We tested whether letting each polar group feel its real three-dimensional
neighborhood would keep buried hydrogen-bond couplings alive during folding and
guide distorted proteins back toward their measured shapes from both sides—both
when a starting shape is squeezed too tight and when it is stretched too wide.

**The verdict is sharply split: physical activation passed completely, while
bidirectional shape recovery, wrong-way motion reduction, closer-shape
recognition, and living-adaptation advantage all failed.**

First, the good news. Under the old fixed six-neighbor rule, almost every polar
site in these proteins fell below its survival threshold and quietly faded away.
Replacing that fixed rule with each site's actual three-dimensional neighbor
count woke the living field up across every protein and starting geometry: buried
paired groups crossed their survival threshold, held strong persistent coupling
at the end of relaxation, and recruited initially subcritical groups across the
threshold as geometry and packing adjusted.

Second, why did waking up the living field still fail to restore stretched
chains or improve shape recognition? Two clean mechanical clues showed up
directly in the measurements:

- **Opening the chain still paid several times more than holding it together.**
  On this balanced panel—where compact and extended starts share realistic
  steric crowding—every single-bond search expanded the chain on average
  regardless of whether it began too tight or too spread out (individual paths
  still contracted occasionally). Even removing the polar water penalty or
  adding a matched blind-compaction pull failed to stop stretched chains from
  opening further on average. Across genuine radius-increasing steps, relieving
  atomic clashes and reducing buried-polar water penalties delivered roughly
  seven times more energy drop than hydrophobic burial and the new cooperative
  core reward opposed. Meanwhile, the solver keeps its coarse backbone
  hydrogen-bond offsets frozen during backbone moves while only heavy-atom
  polar exchange stays active.
- **High-crowding tail sites often favored more distorted shapes, especially on
  the hardest target.** Although paired shapes started closely matched in
  overall size, more distorted shapes frequently accumulated more ultra-crowded
  polar sites at relaxation endpoints. Those high-crowding tail sites accounted
  for roughly three quarters of the equilibrium cooperative bonus favoring
  farther shapes over nearer shapes. Importantly, most of the net drop in
  closer-shape recognition came from the largest target—which also failed the
  strict matching criteria and is therefore exploratory—while the two strictly
  matched targets dropped by only a single net pair.

Meanwhile, tracking individual hydrogen-bond partners showed that less than one
in twenty persistent core sites with identifiable partners at both endpoints
actually swapped primary partners during these short local moves. That weakens
partner-identity erasure as the immediate bottleneck here without ruling it out
for longer rearrangements.

**What this tells us to try next:** Test two targeted physical hypotheses before
adding per-partner bond memory. First, test responsive backbone hydrogen-bond
binding during backbone motion rather than holding the coarse backbone offsets
frozen. Second, bound or saturate local three-dimensional coordination at a
realistic close-packing ceiling so ultra-crowded tail sites cannot dominate
closer-shape scoring.

---

## Technical Details & Receipts

### 1. Verdict summary and locked provenance

Locked clean source commit: `cbc7313198d8d1532abcc3c3dc70b23637958a0a`
(branch `exp/rung31-multiscale-protein-folding`, pre-run bundle SHA-256
`ddc33f0445dc00add004d5a6803ae7ac64c19fd69dc1e32f9e0532bcc8f2e7b7`, 90 hashed
sources, frozen calibration coefficient `BLIND_ALPHA = 0.5439779091715874`
from 24 disjoint archived `water-response` geometries / 2,007 single-hinge
probes).

Two independent clean runs under Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0,
Apple Clang 17, and single-thread BLAS matched **byte for byte** (`diff -qr`
exit 0). Independent SciPy energy verification (`capacity_grade.py`, max error
`1.42e-13`) and independent SVD + verdict verification (`check_capacity.py`,
max error `8.88e-16`) passed across all 144 cases × 14 arms × 3 starts = 6,048
trials (24,192 backbone opportunities).

| Suite | Primary arm | Gate A (Activation) | Gate B (Strict) | Gate B (Directional) | Gate C (Wrong-way) | Gate D (Recognition) | Gate E (Live Refine) | Gate E (Live Recog) | Gate E (Combined) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary (`single`, warm) | `single_reff_clr_live_warm` | **PASS (6/6)** | FAIL (0/6) | FAIL (2/6) | FAIL (0/6) | FAIL (0/6) | FAIL (0/6) | FAIL (1/6) | FAIL (0/6) |
| Sensitivity (`single`, high) | `single_reff_clr_live_high` | **PASS (6/6)** | FAIL (0/6) | FAIL (2/6) | FAIL (0/6) | FAIL (0/6) | FAIL (0/6) | FAIL (1/6) | FAIL (0/6) |
| Secondary (`block`, warm) | `block_reff_clr_live_warm` | **PASS (6/6)** | FAIL (0/6) | FAIL (2/6) | FAIL (2/6) | FAIL (1/6) | FAIL (0/6) | FAIL (0/6) | FAIL (0/6) |

Individual cell passes for `primary_single_warm`:
- **Gate A:** all 6/6 cells (`1VII`, `1CRN`, `1PGB` × `compact`, `extended`).
- **Gate B (directional only):** `1VII compact` and `1PGB compact` (2/6); 0/6 met the strict `mean ΔRMSD ≤ −0.10 Å` and `mean ΔD_s ≤ −0.03 Å` thresholds.
- **Gate C:** `vs r6` passed on `1VII compact`; `vs blind_comp` passed on `1CRN compact` and `1PGB extended`; 0/6 passed both simultaneously.
- **Gate D:** 0/6 (`block_reff_clr_live_warm` passed 1/6 on `1VII extended`).
- **Gate E:** `living_recognition` passed 1/6 on `1CRN compact` (`5/12` vs `4/12` for both `fixed_warm` and `eq`, still `< 50%`); `living_refinement` and `living_combined` passed 0/6.

### 2. Balanced panel provenance and matching eligibility

Per target: 24 matched pairs (12 `compact` with `R − R₀ ∈ [−0.50, −0.10] Å`,
12 `extended` with `R − R₀ ∈ [+0.10, +0.50] Å`, initial pairwise
`|R_near − R_far| ≤ 0.05 Å`). Initial steric clash was tightly matched between
bands (`near` mean `6.36`, median `5.58`; `far` mean `6.38`, median `5.57`),
substantially higher than the prior `water-response` panel (`near` mean `1.33`,
median `0.53`).

| Target | Compact pairs (`elig/att`, `clash≤18`) | Extended pairs (`elig/att`, `clash≤18`) | Compact gates | Extended gates | Pooled gates | Recognition eligible |
| --- | --- | --- | --- | --- | --- | --- |
| `1VII` | near `511/512 (459)`, far `1517/2048 (1217)` | near `511/512 (492)`, far `417/512 (366)` | ALL PASS | ALL PASS | ALL PASS | **Yes (both)** |
| `1CRN` | near `505/512 (415)`, far `1432/2048 (1170)` | near `511/512 (488)`, far `450/512 (415)` | ALL PASS | ALL PASS | ALL PASS | **Yes (both)** |
| `1PGB` | near `434/512 (228)`, far `302/2048 (131)` | near `510/512 (460)`, far `322/512 (205)` | ALL PASS | FAIL (`local` SMD `−0.1327`) | FAIL (`backbone` KS `5/24`) | **No (exploratory)** |

Because `1PGB` failed `extended` local-clash SMD (`−0.1327`, limit `0.10`) and
pooled `backbone`-clash KS (`5/24 = 0.2083`, limit `4/24`), both `1PGB` strata
were automatically classified exploratory for recognition gates (Gates D, E
recognition, and E combined) while retaining full balanced refinement
evaluation (Gates A, B, C, and E refinement) per protocol. Initial radius-only
recognition baselines sat near chance (`prefer_compact`: `0.500` compact,
`0.528` extended; `prefer_extended`: `0.500` compact, `0.472` extended).

### 3. Gate A — Physical activation of the living CliffordCLR field

Comparison of `single_reff_clr_live_warm` against `single_r6_lag_live_high` on
all 12 near starts per cell (site observations at final opportunity slot 3 and
endpoint). `K_live` and `K_r6` are means over the exact same persistent
supercritical site indices (`c·r > 4` at both slot 0 and endpoint).

| Cell | `c·r > 4` at slot 3 (`reff` vs `r6`) | `c·r > 8` end | Discrete recovery end | Persistent sites | Mean `K` (`reff` vs `r6`) | Recruited sites (`mean K`) | `r < 4` / `r = 2` zero |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `1VII` compact | **22.3%** vs 0.09% | 13 | 3 | 213 | **1.550** vs 0.118 | 22 (0.432) | 14 / 0 |
| `1VII` extended | **17.8%** vs 0.00% | 1 | 0 | 168 | **1.407** vs 0.094 | 20 (0.165) | 6 / 0 |
| `1CRN` compact | **31.4%** vs 0.73% | 59 | 45 | 367 | **1.967** vs 0.168 | 21 (0.569) | 19 / 0 |
| `1CRN` extended | **27.0%** vs 0.08% | 57 | 32 | 319 | **1.997** vs 0.169 | 16 (0.494) | 33 / 1 |
| `1PGB` compact | **31.3%** vs 0.00% | 74 | 37 | 485 | **1.870** vs 0.155 | 66 (0.491) | 11 / 0 |
| `1PGB` extended | **24.0%** vs 0.06% | 45 | 23 | 395 | **1.607** vs 0.129 | 27 (0.364) | 13 / 2 |

All 1,947 persistent supercritical site observations had strictly positive
endpoint coupling (`10×–15×` higher than `r6_lag`; 33 of those 1,947 dipped
below `c·r = 4` at an intermediate recorded slot before returning above
threshold at the endpoint). Of the 172 sites recruited from `c·r ≤ 4` at slot 0
to `c·r > 4` at the endpoint, 81 already had an initial contact `> 0.05`,
reflecting threshold recruitment via combined geometry and packing adjustment
rather than exclusively brand-new contacts. Three terminal `r = 2` site
observations reached exact zero cleanly under literal coordination without error.

### 4. Pooled compact vs extended outcomes across all 14 arms

Descriptive pools across all three targets (`n = 36` near cases and `36` pairs
per stratum, including exploratory `1PGB`; `144` scheduled backbone move
opportunities per stratum). `ΔRMSD`, `ΔD_s`, and `ΔR_g` are means (Å, final
minus initial; negative `ΔRMSD`/`ΔD_s` is closer). Accepted `In / Out` counts
sum to `144 − rejected` (at most 3 rejected opportunities in any cell). `accDec`
is primary decomposed recognition accuracy (omitting frozen coarse `hb +
directional`); `accInh` is inherited-offset recognition; `xR6` and `xCLR` are
fixed-endpoint decomposed cross-scores without vs with `1.60 V_min(c, r)`.

**Over-compact starts (`R < R₀`, `n = 36`):**
Static `neutral` accuracy: `decomp = 0.500`, `clr_decomp = 0.472`, `blind_decomp = 0.444`, `inherited = 0.556`.

| Arm | Mean ΔRMSD Å | Med ΔRMSD Å | Closer | Mean ΔD_s Å | Mean ΔR_g Å | In / Out (RMSD) | In / Out (D_s) | `accDec` | `accInh` | `xR6` | `xCLR` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `single_r6_lag_live_high` | −0.0507 | −0.0382 | 24/36 | −0.0570 | +0.0901 | 87 / 57 | 90 / 54 | 0.639 | 0.639 | 0.639 | 0.528 |
| `single_r6_omit_live_high` | −0.0752 | −0.0756 | 27/36 | −0.0788 | +0.0488 | 93 / 51 | 93 / 51 | 0.722 | 0.639 | 0.639 | 0.500 |
| `single_reff_lag_live_high` | −0.0529 | −0.0541 | 26/36 | −0.0575 | +0.0709 | 86 / 58 | 89 / 55 | 0.639 | 0.639 | 0.639 | 0.556 |
| `single_reff_clr_live_high` | −0.0440 | −0.0403 | 26/36 | −0.0474 | +0.0503 | 82 / 62 | 85 / 59 | 0.528 | 0.583 | 0.611 | 0.528 |
| `single_reff_clr_fixed_high` | −0.0476 | −0.0267 | 25/36 | −0.0497 | +0.0299 | 88 / 56 | 87 / 57 | 0.528 | 0.583 | 0.639 | 0.528 |
| **`single_reff_clr_live_warm`** | **−0.0457** | **−0.0359** | **25/36** | **−0.0503** | **+0.0681** | **85 / 58** | **87 / 56** | **0.556** | **0.611** | **0.667** | **0.556** |
| `single_reff_clr_fixed_warm` | −0.0559 | −0.0540 | 24/36 | −0.0615 | +0.0781 | 91 / 53 | 94 / 50 | 0.528 | 0.611 | 0.611 | 0.528 |
| `single_reff_clr_eq` | −0.0434 | −0.0357 | 26/36 | −0.0477 | +0.0548 | 83 / 61 | 86 / 58 | 0.556 | 0.611 | 0.611 | 0.556 |
| `single_blind_comp_live_warm` | −0.0465 | −0.0266 | 25/36 | −0.0503 | +0.0493 | 86 / 58 | 86 / 58 | 0.583 | 0.611 | 0.667 | 0.556 |
| `block_r6_lag_live_high` | −0.0139 | −0.0115 | 23/36 | −0.0151 | +0.0231 | 86 / 56 | 86 / 56 | 0.611 | 0.639 | 0.611 | 0.500 |
| `block_reff_clr_live_warm` | −0.0114 | −0.0115 | 24/36 | −0.0122 | +0.0149 | 87 / 54 | 85 / 56 | 0.472 | 0.583 | 0.583 | 0.472 |
| `block_reff_clr_fixed_warm` | −0.0177 | −0.0138 | 24/36 | −0.0189 | +0.0234 | 91 / 51 | 89 / 53 | 0.472 | 0.583 | 0.583 | 0.472 |
| `block_reff_clr_eq` | −0.0065 | −0.0127 | 23/36 | −0.0073 | +0.0132 | 84 / 59 | 84 / 59 | 0.500 | 0.583 | 0.583 | 0.500 |
| `block_blind_comp_live_warm` | −0.0125 | −0.0126 | 26/36 | −0.0132 | +0.0145 | 84 / 59 | 84 / 59 | 0.556 | 0.611 | 0.611 | 0.472 |

**Over-extended starts (`R > R₀`, `n = 36`):**
Static `neutral` accuracy: `decomp = 0.611`, `clr_decomp = 0.500`, `blind_decomp = 0.500`, `inherited = 0.528`.

| Arm | Mean ΔRMSD Å | Med ΔRMSD Å | Closer | Mean ΔD_s Å | Mean ΔR_g Å | In / Out (RMSD) | In / Out (D_s) | `accDec` | `accInh` | `xR6` | `xCLR` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `single_r6_lag_live_high` | +0.0403 | +0.0352 | 13/36 | +0.0181 | +0.0876 | 59 / 85 | 66 / 78 | 0.583 | 0.556 | 0.583 | 0.472 |
| `single_r6_omit_live_high` | +0.0104 | +0.0142 | 16/36 | −0.0012 | +0.0468 | 69 / 75 | 70 / 74 | 0.528 | 0.639 | 0.583 | 0.444 |
| `single_reff_lag_live_high` | +0.0477 | +0.0425 | 9/36 | +0.0262 | +0.0849 | 49 / 95 | 56 / 88 | 0.556 | 0.556 | 0.556 | 0.444 |
| `single_reff_clr_live_high` | +0.0433 | +0.0324 | 11/36 | +0.0265 | +0.0665 | 55 / 89 | 62 / 82 | 0.444 | 0.556 | 0.611 | 0.444 |
| `single_reff_clr_fixed_high` | +0.0210 | +0.0259 | 13/36 | +0.0140 | +0.0263 | 69 / 75 | 73 / 71 | 0.528 | 0.556 | 0.556 | 0.528 |
| **`single_reff_clr_live_warm`** | **+0.0411** | **+0.0366** | **11/36** | **+0.0232** | **+0.0711** | **53 / 91** | **58 / 86** | **0.472** | **0.556** | **0.556** | **0.472** |
| `single_reff_clr_fixed_warm` | +0.0376 | +0.0352 | 10/36 | +0.0156 | +0.0876 | 57 / 87 | 63 / 81 | 0.472 | 0.556 | 0.556 | 0.472 |
| `single_reff_clr_eq` | +0.0403 | +0.0373 | 12/36 | +0.0237 | +0.0644 | 59 / 85 | 61 / 83 | 0.500 | 0.611 | 0.639 | 0.500 |
| `single_blind_comp_live_warm` | +0.0430 | +0.0363 | 8/36 | +0.0262 | +0.0657 | 54 / 90 | 58 / 86 | 0.500 | 0.556 | 0.611 | 0.500 |
| `block_r6_lag_live_high` | −0.0040 | −0.0056 | 23/36 | −0.0101 | +0.0260 | 67 / 77 | 79 / 65 | 0.583 | 0.556 | 0.583 | 0.417 |
| `block_reff_clr_live_warm` | −0.0052 | −0.0027 | 23/36 | −0.0104 | +0.0225 | 70 / 73 | 79 / 64 | 0.500 | 0.500 | 0.611 | 0.500 |
| `block_reff_clr_fixed_warm` | −0.0052 | −0.0053 | 25/36 | −0.0109 | +0.0247 | 69 / 75 | 82 / 62 | 0.472 | 0.472 | 0.611 | 0.472 |
| `block_reff_clr_eq` | −0.0020 | −0.0004 | 21/36 | −0.0059 | +0.0162 | 71 / 72 | 83 / 60 | 0.444 | 0.528 | 0.556 | 0.444 |
| `block_blind_comp_live_warm` | −0.0038 | −0.0039 | 22/36 | −0.0081 | +0.0186 | 69 / 74 | 83 / 60 | 0.444 | 0.556 | 0.611 | 0.417 |

### 5. Mechanistic diagnostics

**A. Energy budgets on RMSD-worsening and radius-expanding moves (pooled `n = 36` near cases):**
Negative terms favor the step; positive terms oppose it. The table below sums
RMSD-worsening (outward) moves on extended starts (`74` of the primary arm's
`91` such moves also increased radius):

| Arm | RMSD-outward steps | Clash | Internal | Polar deficit | `V_eq` | Lag | Hydrophobic burial | Shielding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `single_r6_lag_live_high` | 85 | −81.62 | −0.00 | −38.04 | 0.00 | +1.90 | +8.35 | +1.66 |
| `single_r6_omit_live_high` | 75 | −83.58 | −0.17 | 0.00 | 0.00 | +2.25 | +4.18 | −0.29 |
| `single_reff_clr_live_warm` | 91 | −65.50 | −0.01 | −43.30 | +6.49 | −2.47 | +6.23 | +1.04 |
| `single_reff_clr_eq` | 85 | −65.84 | −0.03 | −41.21 | +1.52 | 0.00 | +5.15 | +0.43 |
| `single_blind_comp_live_warm` | 90 | −72.40 | +0.10 | −40.12 | +14.81 | −1.81 | +5.11 | +0.51 |

Summing strictly over genuine **radius-increasing** moves (`ΔR_g > 0`) confirms
the same force-balance ratio directly: in `single_reff_clr_live_warm`, the
`115` compact and `110` extended expanding moves produced clash + polar relief
of `−136.53 − 69.22 = −205.75` and `−91.20 − 59.45 = −150.65`, versus opposing
`V_eq` + hydrophobic burial of `+19.87 + 8.13 = +28.00` and `+12.09 + 10.04 =
+22.13` (a factor of **`7.35×`** and **`6.81×`**, respectively). In
`single_r6_omit_live_high`, the `95` extended expanding moves yielded `−108.91`
clash relief versus `+8.81` burial opposition. While higher initial clash in this
panel (`6.36` vs `1.33` in `water-response`) supports this explanation, the two
studies use different panels, so panel differences cannot be isolated
exclusively to initial clash. Coarse `hb` and `directional` background offsets
stay frozen during moves while heavy-atom polar exchange remains active; whether
unfreezing responsive backbone binding restores bidirectional balance remains to
be tested. Across `single_reff_clr_live_warm` near endpoints, mean `V_eq` came
predominantly from backbone polar groups (`1VII`: `−1.81 / −1.11`, `1CRN`:
`−6.12 / −5.24`, `1PGB`: `−7.98 / −4.42` for compact / extended) relative to
neutral and charged side chains.

**B. High-crowding tail contribution to recognition (`xR6` vs `xCLR`):**
In the descriptive all-target pools (`n = 72`), fixed-endpoint cross-scoring
favored `xR6` over `xCLR` across every arm; for `single_reff_clr_live_warm`,
`xR6 = 44/72` vs `xCLR = 37/72`. Splitting by recognition eligibility shows that
**six of the seven net lost recognitions came from exploratory `1PGB`**:
- **Eligible pairs (`1VII + 1CRN`, `n = 48`):** `xR6 = 28/48` vs `xCLR = 27/48`.
- **Exploratory `1PGB` (`n = 24`):** `xR6 = 16/24` vs `xCLR = 10/24`.

| Cell | Eligibility | Mean `V_far − V_near` (favors near) | Mean `sup_near − sup_far` | Mean `q95(r)` near / far | Mean `max(r)` near / far | Mean `c·r > 8` sites near / far | `xR6 → xCLR` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `1VII` compact | Eligible | −0.909 (3/12) | +0.6 | 12.42 / 13.16 | 13.85 / 14.75 | 1.1 / 1.8 | 8/12 → 8/12 |
| `1VII` extended | Eligible | −1.051 (4/12) | −1.0 | 11.71 / 12.05 | 13.28 / 13.46 | 0.1 / 1.1 | 8/12 → 8/12 |
| `1CRN` compact | Eligible | −0.682 (5/12) | +0.6 | 14.21 / 14.14 | 16.24 / 15.94 | 4.9 / 6.7 | 6/12 → 5/12 |
| `1CRN` extended | Eligible | −1.300 (4/12) | −1.4 | 13.63 / 14.02 | 15.32 / 15.86 | 4.8 / 5.4 | 6/12 → 6/12 |
| `1PGB` compact | Exploratory | −2.323 (6/12) | +4.8 | 14.26 / 14.82 | 16.75 / 17.55 | 6.2 / 8.8 | 10/12 → 7/12 |
| `1PGB` extended | Exploratory | −4.278 (5/12) | −4.6 | 12.93 / 13.91 | 15.40 / 15.97 | 3.8 / 7.2 | 6/12 → 3/12 |

Radius matching (`|R_near − R_far| ≤ 0.05 Å`) held at input; after relaxation,
`34/72` primary endpoint pairs remained within `0.05 Å`. Across all 72 primary
pairs, `far` endpoints had more `c·r > 8` sites in `42/72` pairs and higher
means in all six cells (though mean `q95(r)` and `max(r)` were slightly lower
for `far` on `1CRN compact`). Across all 72 pairs, the mean `V_far − V_near`
was `−1.7572`, of which sites with `c·r > 8` contributed `−1.3168` (`~75%`);
among the 11 correct-to-incorrect ranking reversals from `xR6` to `xCLR`, 10
had more `far` tail sites and tail contributions alone reproduced 9 reversals.
At fixed `c`, the equilibrium bonus is bounded by `−V_min(c, r) ≤ c²r/4` and
monotone in both `c` and `r` (`Tools/FoldCapacity.lean`); when `B(S)` and
`r(S)` rise together at crowded sites, high-crowding tail sites carry
disproportionate weight in `V_eq`. These measurements quantify the crowding-tail
mechanism without establishing topological knotting.

**C. Paired living contrasts and partner turnover (next-rung diagnostic):**
- Paired `single_reff_clr_live_warm` minus comparator (pooled `n = 72` near):
  - vs `fixed_warm`: selected `ΔRMSD = +0.0068 Å` (16/72 closer), `ΔD_s = +0.0094 Å` (16/72); 3-restart avg `ΔRMSD = +0.0054 Å`, `ΔD_s = +0.0074 Å`.
  - vs `eq`: selected `ΔRMSD = −0.0007 Å` (22/72 closer), `ΔD_s = −0.0015 Å` (23/72); 3-restart avg `ΔRMSD = −0.0041 Å`, `ΔD_s = −0.0053 Å` (selected comparisons and restart-average RMSD lacked a majority; restart-average `D_s` reached `37/72`, and Gate E failed 0/6).
- Contact multiplicity `M` (`h > 0.05`) and partner turnover (`single_reff_clr_live_warm`,
  pooled 72 near starts, pre-packing `init_hits` vs endpoint `hits`):
  - `M = 0: 4,554`, `M = 1: 2,651`, `M = 2: 802`, `M = 3: 79`, `M = 4: 2`.
  - Sites paired at both initial and endpoint: `2,650`; primary partner switched: **`150 (5.7%)`**.
  - Persistent supercritical sites (`Gate A` mask): `1,947`; primary partner switched: **`82/1,947 (4.2%)`**, or **`82/1,688 (4.86%)`** restricted to persistent sites with identifiable partners at both endpoints. Low observed turnover weakens partner erasure as the immediate bottleneck in 4-step local moves without ruling it out for longer rearrangements.

### 6. Formal proof & sealed receipts

- Standalone Lean proof [FoldCapacity.lean](../../../Tools/FoldCapacity.lean):
  20 named results with printed axiom receipts (22 theorem declarations
  including two helper lemmas) compiled cleanly with
  `lake env lean -DwarningAsError=true`; every declaration in
  [axioms.txt](axioms.txt) depends solely on `[propext, Classical.choice, Quot.sound]`.
- Pre-run and post-run reviews: Astra Design Critique, Astra Round 1
  (`0 P0, 2 P1, 6 P2`, all fixed), Astra Round 2 (`APPROVE TO LOCK`, `0 P0, 0 P1`),
  and Astra Post-Run Audit (integrity & all numerical tables PASS; all wording
  and scope qualifications above applied).

| Receipt | SHA-256 |
| --- | --- |
| [source.json](source.json) (file / pre-run bundle) | `71af5661e683f6a0ddf58381639597b49af5eb695612ebae38344bc54dae145d` / `ddc33f0445dc00add004d5a6803ae7ac64c19fd69dc1e32f9e0532bcc8f2e7b7` |
| [inputs.json.gz](inputs.json.gz) | `d2608dfe35e4cee9f65f22c65643b8d3a95d27685c2d7ca28c850540545259e4` |
| [labels.json.gz](labels.json.gz) | `3f234ece951375f58cb18fff1e8e51cb5680988b8e40a92e708dfb6c7ceaef40` |
| [choices.json.gz](choices.json.gz) | `7678a4dc7a36bcebb9265d1a2684c4e02472157ba7f0480b3a18358bb8faa66e` |
| [graded.json.gz](graded.json.gz) | `b7c99cac68dbfac26e9004c8d197ecd60828f5258012876cb919a9f7ed72c236` |
| [results.json](results.json) | `40cb4ecfc8263bc52c3e877fe242841ee2d8ac2d918536b3075f58cfecf8e6ad` |
| [verification.json](verification.json) | `164c44a2136be661fb8d2b85a7b7252c6770b4621c8811b5a43064e003872f95` |
| [axioms.txt](axioms.txt) | `871b8982de2706cf28b6805fd2e5981ac749ab375510eba24acf4a56aa9f5aac` |

All four trajectory shards (`trajectories-0..3.json.gz`), target pool archives
(`1vii.json.gz`, `1crn.json.gz`, `1pgb.json.gz`), and `.sha256` sidecars sit
alongside these files.

### 7. Local reproduction

Run at clean locked source commit `cbc731319` under the recorded environment
(Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0, Apple Clang 17):

```sh
export PATH="$HOME/.pyenv/versions/3.11.2/bin:$PATH"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
lake env lean -DwarningAsError=true Tools/FoldCapacity.lean
python3 Tools/capacity_match.py
python3 Tools/test_capacity_model.py
python3 Tools/capacity_study.py run .lake/verification/fold-capacity/run1
python3 Tools/capacity_study.py run .lake/verification/fold-capacity/run2
diff -qr .lake/verification/fold-capacity/run1 .lake/verification/fold-capacity/run2
python3 Tools/capacity_study.py check .lake/verification/fold-capacity/run1
./foundationctl check --strict

# At the results commit, verify the published receipt directory directly:
python3 Tools/capacity_study.py check docs/audits/fold-capacity
```
