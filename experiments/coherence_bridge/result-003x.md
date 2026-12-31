---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003x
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
  - doc_id: coherence-bridge-study-003x
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [sustained pacing, carryover storage bound, nominal distance, both-wall recovery]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Report CB-003X sustained actuation, nominal-distance control, half-budget comparison, and rollout steering.
---

# Gentle sustained pacing broke the both-wall barrier under the same storage budget

We asked whether spreading the generator's correction gently across every update
would hold both walls steady better than delivering the exact same storage
allowance in one to three widely spaced bursts. We also tested two tougher
questions: whether cutting the storage budget in half could still beat a full
single burst, and whether re-aiming live at every update added anything on top
of steady pacing.

**The headline pacing discovery passed decisively, while the broader composite
rule came back mixed.** Sustained gentle pacing shattered the both-wall
recovery ceiling for the first time in this program, kept the center inside
tolerance on every single fresh start, and beat every full-budget burst
schedule by a wide margin. The broader composite criteria still came back
mixed because the half-budget comparison narrowly missed statistical clearance
after multiple-testing adjustment, half-budget pacing tied our earlier best
three-burst schedule rather than beating it, and live re-aiming showed no
advantage over launch-planned steering.

Mechanically, the living interior behaves like a fast-draining elastic spring.
A single hard kick creates a violent surge that burns extra energy into fast
local motion and pushes the lattice away from its smooth linear response, then
leaves the interior silent between kicks. Gentle repeated nudges keep the
interior continuously engaged at much lower peak stress, shifting energy out of
violent local motion into sustained elastic exchange and letting the exact same
quadratic storage budget move the actuator substantially farther. When we
deliberately locked total actuator travel to the sparse schedule's nominal
distance, that wall-error advantage disappeared completely — confirming that
the gain comes from how much total motion a fixed storage budget can buy when
the spring is allowed to relax between gentle steps, not from any hidden free
lunch. Meanwhile, live re-aiming frequently tilted away from the main restoring
axis (and occasionally reversed sign on short-lived noise), trading away
primary restoring push without meaningfully reducing wall-to-wall spread.

Now that steady interior pacing reliably holds both walls under full external
support, the natural next step is to test how much of that external wall
support can be dialed back — moving closer to autonomous stability — or to
extend gentle pacing into the recovery window to close the few remaining
hairline wall escapes.

## Technical Details & Receipts

### Registered verdict

[CB-003X](cb-003x.md) returned a **mixed composite verdict** (`pacing_passed = False`,
`passed = False`), with **all four full-budget dense pacing comparisons
clearing Holm correction decisively** (`p_adj <= 0.00195`):

* `dense` reached **28/32 sustained both-wall stays** (`124/128` histories) and
  **32/32 sustained center stays** (`128/128` histories), clearing both the
  legacy midpoint engineering bar (`>= 24/32` plus all endpoint floors) and the
  `>= 24/32` sustained both-wall bar for the first time in CB-003.
* `dense` beat matched 3-write `sparse` on wall MSE (**−31.8%**, `29/3`,
  Holm `p = 1.53×10⁻⁵`), beat CB-003W's strongest schedule `w_f6` on wall MSE
  (**−30.8%**, `28/4`, Holm `p = 9.65×10⁻⁵`), beat the nominal-distance control
  `dense_distance` on wall MSE (**−31.7%**, `30/2`, Holm `p = 1.72×10⁻⁶`), and
  beat `sparse` **12–0** (`20` ties) on sustained both-wall stays
  (Holm `p = 0.00195`).
* `dense_half` (half storage `B/2 = 0.0004`) beat full-budget `single` on mean
  wall MSE (**−19.5%**, `23/9` wins, raw `p = 0.0201`), narrowly missing
  Holm clearance (`p_adj = 0.0602 > 0.05`), which alone prevented
  `pacing_passed`. Against full-budget `w_f6`, `dense_half` tied `16/16`
  (`p_adj = 1`) with lower observed mean MSE (`131.37` vs `137.17 × 10⁻⁶`) and
  matched histories held (`116/128` each).
* `dense_live` showed no advantage over `dense_plan` (`14/18`, `p_adj = 1`).
  Pure precommitted `dense` achieved the lowest wall MSE and highest both-wall
  and center stay counts of all nine arms. [Compare all nine arms](cadence-003x.html).

| Arm | Writes | Storage `B` | Both sustained | Center sustained | Histories held | Wall MSE × 10⁶ | Center MSE × 10⁶ | Gap MSE × 10⁶ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `dense` | `0..10` | `.000800` | **28/32** | **32/32** | **124/128** | **94.98** | **91.65** | 3.33 |
| `dense_plan` | `0..10` | `.000800` | 27/32 | 30/32 | 123/128 | 98.61 | 95.35 | 3.26 |
| `dense_live` | `0..10` | `.000800` | 26/32 | 30/32 | 122/128 | 100.71 | 97.43 | 3.28 |
| `dense_half` | `0..10` | `.000400` | 20/32 | 25/32 | 116/128 | 131.37 | 128.32 | **3.05** |
| `w_f6` | `0, 4, 6` | `.000800` | 21/32 | 25/32 | 116/128 | 137.17 | 133.64 | 3.53 |
| `sparse` | `0, 4, 6` | `.000800` | 16/32 | 26/32 | 111/128 | 139.22 | 135.24 | 3.98 |
| `dense_distance` | `0..10` | `.000302`* | 23/32 | 28/32 | 117/128 | 139.08 | 135.98 | 3.10 |
| `single` | `0` | `.000800` | 11/32 | 25/32 | 106/128 | 163.21 | 159.97 | 3.25 |
| `sham` | none | `.000000` | 3/32 | 15/32 | 86/128 | 219.38 | 216.10 | 3.28 |

*Mean realized storage across 128 histories (range `.000222–.000381`) with locked
actuator travel `.067737` on every history.

### Registered 7-test Holm family

One independent vote per preparation (`n = 32`, pooling 72 individual wall
checks over updates 12–20 across both repeats and both shock signs; strict open
tolerance `.02 − 10⁻¹²` around `.9575`). Two-sided exact paired sign tests,
ties dropped, single 7-test Holm family at `alpha = 0.05`.

| Registered comparison | Metric | W / L / T | Raw `p` | Holm `p` | Mean change | Gain |
|---|---|---:|---:|---:|---:|---|
| `dense` vs `dense_distance` | Wall MSE | 30 / 2 / 0 | `2.46×10⁻⁷` | **`1.72×10⁻⁶`** | `+44.10×10⁻⁶` | **Yes** |
| `dense` vs `sparse` | Wall MSE | 29 / 3 / 0 | `2.56×10⁻⁶` | **`1.53×10⁻⁵`** | `+44.24×10⁻⁶` | **Yes** |
| `dense` vs `w_f6` | Wall MSE | 28 / 4 / 0 | `1.93×10⁻⁵` | **`9.65×10⁻⁵`** | `+42.19×10⁻⁶` | **Yes** |
| `dense` vs `sparse` | Both walls | 12 / 0 / 20 | `4.88×10⁻⁴` | **`1.95×10⁻³`** | `+0.375` | **Yes** |
| `dense_half` vs `single` | Wall MSE | 23 / 9 / 0 | `2.01×10⁻²` | `6.02×10⁻²` | `+31.84×10⁻⁶` | No |
| `dense_half` vs `w_f6` | Wall MSE | 16 / 16 / 0 | `1` | `1` | `+5.80×10⁻⁶` | No |
| `dense_live` vs `dense_plan` | Wall MSE | 14 / 18 / 0 | `0.5966` | `1` | `−2.11×10⁻⁶` | No |

### Registered falsifiers and post-lock diagnostics

* **Nominal-distance reversal (`dense_distance` vs `sparse`):** Wall MSE tied
  (`139.08` vs `139.22 × 10⁻⁶`; `14/18` wins/losses, raw `p = 0.597`), consistent
  with the prediction that dense pacing's wall-error advantage requires the
  larger actuator travel purchased under the quadratic storage budget. In an
  exploratory check, `dense_distance` achieved `23/32` vs `16/32` both-wall
  stays (`10/3/19`, raw `p = 0.092`) with lower mean `gap_mse` (`3.10` vs
  `3.98 × 10⁻⁶`, `17/15`, raw `p = 0.860`), leaving any small asymmetry effect
  unresolved.
* **Linear carryover fidelity (`cadence_followup.py`):** Measured relative to
  `sham` across all 128 histories, observed directional midpoint shift tracked
  the frozen P-only `Q = I − HᵀH` carryover theory with remarkable accuracy,
  with fidelity increasing as peak lag stress decreased:
  * `dense`: predicted `+0.004320` at `t=12` → observed **`+0.004301` (99.6%)**;
    predicted `+0.005803` over `t=12..20` → observed **`+0.005650` (97.4%, 122/128 positive)**.
  * `sparse`: predicted `+0.002902` → observed `+0.002839` (97.9%) at `t=12`;
    window `+0.003385` vs `+0.003662` (92.4%).
  * `single`: predicted `+0.002130` → observed `+0.002129` (100.0%) at `t=12`;
    window `+0.002115` vs `+0.002449` (86.4%).
  * `dense_distance`: predicted `+0.003406` → observed `+0.003184` (93.5%),
    falling below `sparse` (`+0.003385`) as predicted by the distance bound.
* **Why rollout steering slightly trailed pure `dense`:** Across `1,280`
  post-launch steps (`128 × 10`), `dense_live` differed from `dense_plan` on
  `529` steps (`105/128` histories), including `2/5` steering-sensitive
  histories. Tilting away from opposing `HIGH` lowered mean alignment to
  `0.988` (`dense_plan`) and `0.977` (`dense_live`, with a minimum cosine of
  `−0.981` where a noise excursion triggered a sign reversal), trimming mean
  window shift from `+0.005650` (`dense`) to `+0.005387` (`dense_plan`) and
  `+0.005238` (`dense_live`) without improving `gap_mse`.
* **Anatomy of the 4 remaining `dense` misses (`124/128` held):** Every single
  miss was a hairline wall-only excursion (`center` stayed inside `.02` on all
  `128/128` histories): `world-0-1_B_minus` (`t=12`, excess `0.00032`),
  `world-0-2_B_minus` (`t=20`, excess `0.00083`), `world-1-3_A_plus` (`t=13`,
  excess `0.00047`), and `world-2-7_A_minus` (`t=12`, excess `0.00046`).
  [Post-lock diagnostic receipt](receipts/followup-003x.json).

### Thermodynamic work, dissipation, and travel ledger

Mean per-history totals across all 128 histories (separate accounting
identities preserved without mixing; `peak_lag` is the maximum interior lag
norm across all Euler substeps and update boundaries):

| Arm | Write `B` | Travel `Σ‖ΔS‖` | Peak `‖L‖` | Rate work | Post `D_K` | Post `D_S` | Weighted work |
|---|---:|---:|---:|---:|---:|---:|---:|
| `sham` | `.000000` | `.00000` | `.00336` | `.000559` | `.000241` | `.000090` | `.009332` |
| `single` | `.000800` | `.04004` | `.04003` | `.000535` | `.000594` | `.000550` | `.009022` |
| `dense_distance` | `.000302` | `.06774` | `.01029` | `.000549` | `.000324` | `.000310` | `.009247` |
| `sparse` | `.000800` | `.06720` | `.02622` | `.000539` | `.000567` | `.000579` | `.009113` |
| `w_f6` | `.000800` | `.06637` | `.02750` | `.000549` | `.000576` | `.000580` | `.009258` |
| `dense_half` | `.000400` | `.08052` | `.01053` | `.000539` | `.000348` | `.000378` | `.009135` |
| `dense` | `.000800` | `.11392` | `.01474` | `.000536` | `.000489` | `.000650` | `.009115` |
| `dense_plan` | `.000800` | `.11419` | `.01474` | `.000533` | `.000486` | `.000650` | `.009068` |
| `dense_live` | `.000800` | `.11406` | `.01474` | `.000528` | `.000486` | `.000645` | `.008988` |

At identical storage budget `B = .000800` and matched ordinary drive / weighted
work, `dense` cut peak interior lag stress by **63%** vs `single` and **44%**
vs `sparse`, reduced fast post-shock live-coordinate dissipation `D_K` vs
`sparse` on `29/3` starts (`−13.8%`, `p = 2.56×10⁻⁶`), and shifted that energy
into sustained partner exchange `D_S` (`+12.3%`, keeping total post-shock
`D_K + D_S` essentially unchanged: `.001139` vs `.001146`, `p = 0.215`), while
purchasing `1.70×` more actuator travel than `sparse` (realized `sparse` travel
ranged `.0610–.0736`).

External wall support `j` remained active throughout. Signed source transfer
canceled by shock pairing. These results concern an externally supported finite
simulation and do not establish autonomous stability, continuous minimum-total-
dissipation transport, or gravitational coupling.

### Verification

* [Pre-run review](review-003x.md) (Astra R1: `0 P0 / 0 P1`) and
  [pre-run lock](receipts/cb-003x/lock.json) at
  `d61e5c7742b14c39f72e84ef7b64c8993ce70908` with Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `329fe62130736f8175c411de2357a0a99b7ea9088f4bcf22cd202dfbdc000cb6`.
* [Nine Lean exports](CadencePulse.lean) cover finite-schedule storage sums,
  displacement cross-terms and zero-storage movement, telescoped exchange work
  across resets, the actuator-distance impulse bound, the carryover-corrected
  quadratic storage bound and tightness, and first-step wall isolation. They
  compiled with warnings fatal and standard axioms only. [Log](receipts/lean-003x.log).
* All `24,064` live updates and `393,216` gauge sweeps across `1,152` post-shock
  trajectories completed with all six integrity gates passing. Maximum
  reconstruction errors were `3.89×10⁻¹⁶` (jumps/distance), `4.43×10⁻¹⁵`
  (work balance), `6.66×10⁻¹⁶` (state), and `3.41×10⁻¹³` (source).
  [Independent audit](cadence_audit.py) rebuilt all 1,152 paths, schedules,
  distance locks, and all 7 Holm tests.
* [Summary](receipts/cb-003x/summary.json) SHA-256
  `3c825ef6fbc9912deadf85d28c2d014c20ea1aafa9537f83f4bc6a30d6fd9565`.
  [Raw manifest](receipts/cb-003x/SHA256SUMS) SHA-256
  `3031602a67e73a1b23c7ad5e5f7961d0c01b565e172cdfed3b53337b8015c283`.
* [Clean replay](receipts/replay-003x.log) matched the [original run](receipts/run-003x.log)
  byte-for-byte across all 36 archive files. Local commit `42922e5d9` preserves
  all 32 original world archives; only the verified temporary replay copy and
  sparse checkout were removed. [Reproduction instructions](README.md#reproduce-cb-003x).
