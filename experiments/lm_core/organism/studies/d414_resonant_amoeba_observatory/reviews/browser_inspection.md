# Real-Browser Visual & Interactive Inspection Report (`d414_resonant_amoeba_observatory`)

**Milestone:** Stage 2 (`d414_resonant_amoeba_observatory`) — Milestone M4 Phase 4 Run 2 Remediation  
**Reproducible Driver:** `reviews/run_browser_inspection.py` (`python3 reviews/run_browser_inspection.py --json-out reviews/browser_inspection_summary.json`)  
**Browser:** Headless Google Chrome 158 (`--headless=new --enable-webgl --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`) via Chrome DevTools Protocol (CDP)  
**WebGL2 Renderer String:** `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (LLVM 10.0.0) (0x0000C0DE)), SwiftShader driver)` (`isSoftwareGL = true`, `has_composer_bloom = false`)  
**Server:** `server.py` (`127.0.0.1` ephemeral localhost port, `seed=24101`, `fps=12.0`, single-thread BLAS/Numba pinned, clean `SIGTERM` teardown)  
**Viewports Inspected (`m9`):**
- Desktop: `1600x960` browser window (`1600x873` inner viewport, `1600x873` PNG captures; split-stage)
- Mobile: `480x320` requested window clamped by macOS Chrome `500px` minimum window width (`500x233` inner viewport, `500x1282` full-page PNG captures via `captureBeyondViewport=True`; stacked layout; filenames retain the `*_480x320.png` driver suffix)

---

## 1. Executive Summary, Paint Rates & Zero-Wall-Clock Gates

All 9 interactive and causal-falsifier scenarios passed real-browser visual, DOM/telemetry, layout, and physics-delta verification at both `1600x960` (`1600x873` inner) and `480x320` (`500x233` inner / `500x1282` full-page):

| Metric / Gate | `1600x960` Window (`1600x873` inner) | `480x320` Requested (`500px` macOS min width) | Verdict |
|---|---:|---:|---|
| Console errors / `pageerror` exceptions | `0 / 0` | `0 / 0` | PASS |
| HTTP `>= 400` / failed requests / external CDN requests | `0 / 0 / 0` (`22` local) | `0 / 0 / 0` (`22` local) | PASS |
| Active `<canvas>` elements | `2` (`#petri-canvas` `2d`, `#brain-stage` `webgl2`) | `2` (`#petri-canvas` `2d`, `#brain-stage` `webgl2`) | PASS |
| Real 2D canvas paint FPS (`petriView.paintCount`, `1.27s` window) | `9.48 Hz` | `11.85 Hz` | PASS |
| Real 3D WebGL2 canvas paint FPS (`brain3d.paintCount`, `1.27s` window) | `9.48 Hz` | `11.85 Hz` | PASS |
| `requestAnimationFrame` callback rate / WS snapshot Hz | `41.08 Hz` / `11.85 Hz` | `60.05 Hz` / `11.85 Hz` | PASS |
| **Paused Zero-Delta Gate (`0.6s` wall wait while paused)** `#petri-canvas` mean abs RGB diff | `0.0000` (`paint2d_delta = 0`) | `0.0000` (`paint2d_delta = 0`) | PASS |
| **Paused Zero-Delta Gate (`0.6s` wall wait while paused)** `#brain-stage` mean abs RGB diff | `0.0000` (`paint3d_delta = 0`) | `0.0000` (`paint3d_delta = 0`) | PASS |
| **Live Physics Delta Gate (`0.6s` wall wait after `Resume`)** `telemetry.t` delta *(dimensionless `t_sim`, `0.10`/tick; `m9`)* | `+1.50 t_sim` (`15` ticks) | `+1.30 t_sim` (`13` ticks) | PASS |
| **Live Physics Delta Gate (`0.6s` wall wait after `Resume`)** 2D / 3D mean abs RGB diff | `2.8692` / `11.3859` | `2.9133` / `9.0723` | PASS |
| Horizontal overflow (`scrollWidth <= innerWidth`) | `1600 <= 1600` (`scrollHeight=873`) | `500 <= 500` (`scrollHeight=1282`) | PASS |
| Panel overlaps / button overlaps / clipped controls | `0 / 0 / 0` (`15` visible controls) | `0 / 0 / 0` (`15` visible controls) | PASS |
| Panel header / sparkline card overflow (`scrollWidth > clientWidth`) | `0 / 0` | `0 / 0` | PASS |
| Clean `SIGTERM` server shutdown | Yes | Yes | PASS |

### Architectural & Rendering Disclosures
- **Software WebGL2 Path (`MAJ-6`):** Headless Chrome 158 uses ANGLE SwiftShader (`isSoftwareGL = true`), which renders at `0.3x` pixel ratio with a `50 ms` WebGL2 frame-pacing cap during live updates/drags and intentionally bypasses `EffectComposer` + `UnrealBloomPass` + `OutputPass`. Consequently, the hardware GPU `UnrealBloomPass` post-processing path (`0 ms` throttle) is verified by code inspection (`web/js/brain3d.js:229-235, 565-570`) rather than hardware-GPU pixel capture.
- **Physics-Driven State vs. `physTime`-Keyed Decorative Visual Indicators (`MAJ-5`, `m1`):** Static check (`grep -rnE "nowSec|performance\.now" web/js/petri_view.js web/js/brain3d.js`) confirms `0` hits (`Date.now` is used solely for the `50 ms` software-GL render throttle). Core organism and field visuals — amoeba `(x, y)` trajectory, wake trail, 48-point Fourier membrane contour, projective feelers, internal organelle dots, 3D node positions/phases/amplitudes/flashes, and `C4` filament widths/torques — are driven directly by oscillator and world state variables. Separately, a small set of **decorative visual indicators** are keyed to `physTime` (`telemetry.t` in dimensionless `t_sim` units) rather than oscillator variables: in `petri_view.js`, goal outer-arc rotation (`physTime * 0.9`) and aura pulse (`physTime * 3.4`), nutrient halo pulse (`physTime * 2.8`), toxin star rotation (`-physTime * 0.55`), distractor ripple phase (`physTime * 1.4`), traveling feeler phase bead (`physTime * 1.9`), and the `SO(4)` mismatch ring `lineDashOffset` (`-physTime * w * 0.04`); in `brain3d.js`, background starfield rotation (`physTime * 0.015`) and constellation ring scale/tilt (`sin(physTime * 4.5)`, `physTime * 0.7`, `sin(physTime * 0.5)`). All indicators advance strictly when physics `telemetry.t` advances and yield `0.0000` pixel diff and `0` redraws when paused.
- **Honest UI, `C4`, Grid, & Click-Hint Labels (`MAJ-7`, `m2`, `m4`, `m11`, `o9`):**
  - 3D panel header reads `3D Oscillator & C4 Affinity Filaments` with `Nodes (128 ODE + 16 Readout) 144` and `C4 Edges 240` (`~120`-tick static candidate topology); the 3D overlay label for nodes `64..79` renders `MANIFOLD READOUT (16)` (`m2`).
  - Petri-dish 4×4 Gray-code sector labels in `_ensureStaticBg` render `${GRAY_CODES[c]}:${GRAY_CODES[3 - r]}` (`gx:gy`, with `iy=3` `"10"` at top and `iy=0` `"00"` at bottom), matching `d414_world.py:pos_to_coset` (`c = gx * 4 + gy`) (`m11`).
  - Dish header hint reads `Click Dish: Move Goal (or Flip Entity within r<=0.082) · Shift+Click: Flip Entity` (`o9`), matching `petri_view.js:139`.
  - `Zero Elig & Credit (τ_e=0)` tooltip discloses both disabled pathways (`e_ctx`/`elig_ep`, EP gradients, `body_C`/`W_ctx` updates, flip consolidation) and preserved pathways (`revalue_on_polarity_flip` `w_r` updates, `M_sr`/`w_r` learning, `C2` `W_ctx·wc` gating, `1+0.65·wc` occlusion boost) (`m4`).

---

## 2. Aesthetics, Visual Design & Responsiveness

- **Desktop (`1600x960` window / `1600x873` inner viewport):** Top bar, split 2D Petri Dish (`360x360`) + 3D Brain Field (`891x621`), bottom 6-button causal falsifier deck, 5 sparklines (`Coherence`, `Energy (non-Lyapunov)`, `FHN Flux`, `Viability`, `Plan Alignment`), and 8-cell telemetry strip fit cleanly within `1600x873` with zero scrolling and zero text clipping.
- **Mobile (`480x320` requested / `500px` macOS min width, `500x1282` full-page PNGs):** Reflows cleanly via `@media (max-width: 960px)` into a single-column vertical stack (`scrollWidth = 500 <= 500`) with `340x340` `#petri-canvas`, `460x230` `#brain-stage`, wrapped 2-line 3D panel metadata (`headerOverflows = 0`), 2-row falsifier buttons, 2-column sparkline grid, and 2-column telemetry table with zero overlaps or overflows.

---

## 3. Per-Scenario Visual & Physics Verification

All 18 fresh PNGs were captured under `reviews/screenshots/` and directly inspected with `read_file`. *(Note: during live streaming scenarios `01`–`08`, `Page.captureScreenshot` PNG encoding overlaps `1`–`4` live `12 Hz` simulation ticks; both the rendered frame visible in the PNG and the immediate post-capture `latestFrame` snapshot are consistent across all checks.)*

### Scenario 1: `01_baseline_thinking_feelers`
- **Screenshots:** `reviews/screenshots/01_baseline_thinking_feelers_1600x960.png` (`1600x873`), `reviews/screenshots/01_baseline_thinking_feelers_480x320.png` (`500x1282`)
- **Observed:** Centered amoeba in `THINK / FEELERS` mode (`n_feelers=4`), glowing cyan projective feelers toward the golden goal at `(-0.3086, 0.5292)`, `Sp(2) MATCHED`, `Nodes (128 ODE + 16 Readout) 144`, `MANIFOLD READOUT (16)` 3D label, `C4 Edges 240` (`c4_mean_weight=0.20231` desktop / `0.20161` mobile), `PROJECTIVE_ROLLOUT (1.00)` constellation (`coherence=0.97727` desktop / `0.99157` mobile, `ep_invariant_ok=true`), and corrected `gx:gy` Gray-code sector labels (`01:11`, `11:11`, `10:11` in upper-mid cells, `01:00`, `11:00`, `10:00` in bottom cells).

### Scenario 2: `02_pseudopod_locomotion`
- **Screenshots:** `reviews/screenshots/02_pseudopod_locomotion_1600x960.png` (`1600x873`), `reviews/screenshots/02_pseudopod_locomotion_480x320.png` (`500x1282`)
- **Observed:** Plan latches into `mode="act"` (`ACT / PSEUDOPOD`), amoeba advances (`step=15`, `t=1.5 t_sim`, `viability=0.9245`) with visible directional wake trail and pseudopod contour extension.

### Scenario 3: `03_move_goal`
- **Screenshots:** `reviews/screenshots/03_move_goal_1600x960.png` (`1600x873`), `reviews/screenshots/03_move_goal_480x320.png` (`500x1282`)
- **Observed:** Interactive click on `#petri-canvas` relocates the goal beacon to `(-0.5649, 0.5245)` (desktop) and `(-0.5647, 0.5258)` (mobile); projective feelers and trajectory redirect toward the new upper-left target.

### Scenario 4: `04_flip_nutrient_toxin`
- **Screenshots:** `reviews/screenshots/04_flip_nutrient_toxin_1600x960.png` (`1600x873`), `reviews/screenshots/04_flip_nutrient_toxin_480x320.png` (`500x1282`)
- **Observed:** Clicking `Flip Nutrient↔Toxin` flips entity counts from `4 nutrients / 3 toxins` to `3 nutrients / 4 toxins` in both viewports, displaying the newly inverted crimson toxin star in the upper quadrant.

### Scenario 5: `05_drop_distractor`
- **Screenshots:** `reviews/screenshots/05_drop_distractor_1600x960.png` (`1600x873`), `reviews/screenshots/05_drop_distractor_480x320.png` (`500x1282`)
- **Observed & Accurate Scope (`MAJ-6(c)`):** Clicking `Drop Distractor` relocates the violet distractor decoy from `(0.1753, -0.4401)` to `(-0.25, 0.32)` and injects a non-spatial `_distractor_pulse` into sensory channels `12..15` (driving sensory onset and working-context modulation). As established in `d414_amoeba_engine.py`, `_decode_feelers` does not take entity coordinates as inputs and does not perform spatial obstacle-avoidance routing around distractors or toxins.

### Scenario 6: `06_wc_zero` (`Zero WC (wc=0)`)
- **Screenshots:** `reviews/screenshots/06_wc_zero_1600x960.png` (`1600x873`), `reviews/screenshots/06_wc_zero_480x320.png` (`500x1282`)
- **Observed:** `Zero WC (wc=0)` activates (`aria-pressed="true"`, crimson highlight), `telemetry.interventions.wc_zero = true`, and `WC Norm` clamps immediately to `0.000` (`wc_norm = 0.0` at both viewports).

### Scenario 7: `07_wrong_manifold_swap` (`Swap Manifold (Sp2↔SO4)`)
- **Screenshots:** `reviews/screenshots/07_wrong_manifold_swap_1600x960.png` (`1600x873`), `reviews/screenshots/07_wrong_manifold_swap_480x320.png` (`500x1282`)
- **Observed & Accurate Scope (`MAJ-4`):** Toggling `Swap Manifold (Sp2↔SO4)` (with `wc_zero` restored) switches the header pill to crimson `SO(4) MISMATCH (ORG)` and sets `telemetry.interventions.manifold_mode = "wrong"`. The Petri dish world geometry remains fixed at `dish.manifold_mode = "matched"` (cyan grid and perimeter rim, zero scripted world deflection), while the amoeba itself renders an **internal dashed crimson `SO(4)` mismatch ring** around its membrane and `Holonomy` displays the Fisher-Rao Lie transport discrepancy (`0.73834 rad` desktop / `0.70555 rad` mobile).

### Scenario 8: `08_elig_zero` (`Zero Elig & Credit (τ_e=0)`)
- **Screenshots:** `reviews/screenshots/08_elig_zero_1600x960.png` (`1600x873`), `reviews/screenshots/08_elig_zero_480x320.png` (`500x1282`)
- **Observed:** Toggling `Zero Elig & Credit (τ_e=0)` (with manifold restored to `Sp(2) MATCHED`) sets `telemetry.interventions.elig_zero = true` and clamps `Elig Norm` to `0.000` (`elig_norm = 0.0` at both viewports), while `C1 EP` remains `OK`.

### Scenario 9: `09_jsonl_replay_scrubber` (`.jsonl` Upload & Mid-Run Scrubber)
- **Screenshots:** `reviews/screenshots/09_jsonl_replay_scrubber_1600x960.png` (`1600x873`), `reviews/screenshots/09_jsonl_replay_scrubber_480x320.png` (`500x1282`)
- **Observed:** Uploaded a 41-frame `.jsonl` trajectory (`build_sample_trajectory(seed=24101, steps=40)`) via CDP `DOM.setFileInputFiles`, paused playback, and scrubbed to `index = 22` (`23/41`). Both viewports show `PAUSED`, violet `REPLAY · d414_resonant_amoeba`, `Step 22`, `Time t 2.20`, `THINK / FEELERS`, and relocated goal `(-0.62, 0.54)`. Clicking `Exit Log` returned cleanly to `LIVE`.

---

## 4. Canvas Pixel Statistics Across All 18 Captures

- `#petri-canvas` (`2d`): `360x360` desktop (`mean_rgb` `23.727`–`24.248`, `std_rgb` `31.191`–`32.735`, `non_bg_frac` `0.7446`–`0.7921`); `340x340` mobile (`mean_rgb` `24.014`–`24.378`, `std_rgb` `31.754`–`33.324`, `non_bg_frac` `0.7455`–`0.7535`).
- `#brain-stage` (`webgl2`): `891x621` desktop (`mean_rgb` `16.367`–`21.324`, `std_rgb` `31.453`–`42.825`, `non_bg_frac` `0.1701`–`0.1912`); `460x230` mobile (`mean_rgb` `19.821`–`21.865`, `std_rgb` `35.954`–`40.744`, `non_bg_frac` `0.2040`–`0.2998`).
- `ep_invariant_ok` remained `true` in all 18 captures.
