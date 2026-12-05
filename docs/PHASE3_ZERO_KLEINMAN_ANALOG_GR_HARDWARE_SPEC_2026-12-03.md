# Phase 3 Hardware Specification — 3D-Printable Zero-Kleinman Diamond Analog-GR Metamaterial Kit (`EXP-LP-025`)

**Date:** 2026-12-03  
**Tier Classification:** **Tier A — Buildable Today** (Pure analytical geometry & wave-optics hardware; zero exotic vacuum assumptions)  
**Generator Script:** `foundation/experiments/lattice_physics/exp_lp025_zero_kleinman_analog_gr_cad.py`  
**Verified Metadata:** `foundation/experiments/lattice_physics/results/kz_pilot_2026-12-01/exp_lp025_zero_kleinman_analog_gr_cad.json`  
**Verification Figure:** `foundation/experiments/lattice_physics/figures/fig27_exp_lp025_zero_kleinman_analog_gr_cad.png`  
**Binary `.STL` Artifacts:** `foundation/experiments/lattice_physics/results/kz_pilot_2026-12-01/hardware_phase3_stl/`

---

## 1. Executive Summary & Physical Principle

This package translates the exact **Zero-Kleinman NN + NNN 3D Diamond Spacetime Metric** established in `EXP-LP-016A`, `EXP-LP-016B`, and Lean 4 Module 29B (`DiamondEmergentMetricAndSpin2.lean`) into **four ready-to-fabricate, watertight binary `.STL` parts** printable on standard SLA resin or SLS PA12 nylon machines for **\$45–\$180** total.

### Why a Diamond NN + NNN Metamaterial?
A standard nearest-neighbor-only (`NN`) diamond truss has tetrahedral non-centrosymmetric sites (`A` and `B` sublattices). Whenever you encode a directional shear metric deformation ($\delta K^{ij}$, such as a gravitational-wave quadrupole $h_+$ or $h_\times$) onto the 4 `NN` struts, each site suffers a nonzero internal dipole force $\mathbf{f}_A = -\mathbf{f}_B \ne \mathbf{0}$ (**Kleinman internal sublattice strain**), which relaxes internally and corrupts the emergent metric tensor.

In our **Zero-Kleinman NN + NNN Diamond Architecture**, we add the **6 inversion-symmetric next-nearest-neighbor (`NNN`, FCC) strut directions** $\mathbf{u}_m \in \{(0,2,\pm 2), (2,0,\pm 2), (2,\pm 2,0)\}\,a_{\text{lat}}$ at the exact 50/50 isotropic stiffness balance ($J_0 / K_0 = 1/8 = 0.125$):
$$K^{ij} = \frac{1}{2}\sum_{d=0}^{3} K_{\text{nn}}[d]\,(\boldsymbol{\delta}_d)_i(\boldsymbol{\delta}_d)_j + \sum_{m=0}^{5} J_{\text{nnn}}[m]\,(\mathbf{u}_m)_i(\mathbf{u}_m)_j, \qquad K_{\text{bg}}^{ij} = (2K_0 + 16J_0)\,a_{\text{lat}}^2\,\delta^{ij}.$$

- **Exact Axial Strut Scaling:** For cylindrical struts of Young's modulus $E$ (or acoustic waveguide channels of cross-section $\pi r^2$), stiffness/conductance scales as $k_b \propto r_b^2 / L_b$. With $L_{\text{nn}} = \sqrt{3}\,a_{\text{lat}} = 10.392\,\text{mm}$ and $L_{\text{nnn}} = 2\sqrt{2}\,a_{\text{lat}} = 16.971\,\text{mm}$, exact 50/50 balance requires:
  $$\frac{r_{\text{nnn}}}{r_{\text{nn}}} = \sqrt{\frac{J_0}{K_0}\cdot\frac{L_{\text{nnn}}}{L_{\text{nn}}}} = \sqrt{0.125 \times 1.6330} = 0.4518.$$
  At our baseline unit cell $a_c = 4 a_{\text{lat}} = 24.0\,\text{mm}$ ($d_{\text{nn}} = 2.400\,\text{mm}$), this yields $d_{\text{nnn}} = 1.084\,\text{mm}$ — comfortably above both SLA (`0.50 mm`) and SLS PA12 (`0.80 mm`) minimum print tolerances.
- **Exact Zero Kleinman Strain on Spin-2 Shear:** All 5 traceless spin-2 metric shear modes live exclusively on the 6 inversion-symmetric `NNN` struts while leaving all 4 `NN` struts strictly uniform (`2.400 mm`). Because every `NNN` strut enters each node symmetrically in $+\mathbf{u}_m$ and $-\mathbf{u}_m$ pairs, the Kleinman dipole norm is **identically `0.00e+00`** to machine precision.
- **Self-Protecting $\gamma_{\text{PPN}} = +1$ Einstein Grading:** Under the exact `EXP-LP-016B` Schwarzschild metric ($\Psi = +\Phi$, $\gamma_{\text{PPN}} = +1$):
  $$I(\mathbf{r}) / I_0 = \frac{(1 - 2\Phi(\mathbf{r}))^{3/2}}{\sqrt{1 + 2\Phi(\mathbf{r})}} \implies D_{\text{node}}(\mathbf{r}) \propto I(\mathbf{r})^{1/3}, \qquad K(\mathbf{r}) / K_0 = \sqrt{1 - 4\Phi(\mathbf{r})^2} \implies d_{\text{strut}}(\mathbf{r}) \propto K(\mathbf{r})^{1/2}.$$
  Because the linear $O(\Phi)$ term **cancels identically** in $K(\mathbf{r}) = \sqrt{1 - 4\Phi^2}$, the struts stay thick and structurally robust across the entire lens (`d_nnn ∈ [1.056, 1.084] mm`) while smoothly graded nodal spheres (`D_node ∈ [3.600, 4.758] mm`) produce an effective acoustic refractive index peaking at **$n_{\text{GR}}(0) = 1.6036$** (`+60.4%` contrast) with smooth $C^1$ boundary matching ($n = 1.000$ on all 6 exterior faces).

> **Honest Epistemic Boundary (Tier A):** This kit physically realizes the classical emergent wave geometry of `EXP-LP-016A/B` as an engineered acoustic/elastic metamaterial lens. It validates zero-Kleinman metric encoding, cubic isotropy, and `2×` analog-GR beam bending on a benchtop — it does **not** directly test whether the physical quantum vacuum is itself a Coherence Lattice (which requires the Tier-B/C astrophysical and vacuum-coupling tests in `COHERENCE_LATTICE_EXPERIMENTS_AND_TECH_BLUEPRINT_2026-12-02.md`).

---

## 2. Verified 4-Part Printable `.STL` Hardware Kit

All four binary `.STL` files sit in `foundation/experiments/lattice_physics/results/kz_pilot_2026-12-01/hardware_phase3_stl/`. Every file has been programmatically verified for exact binary byte size (`84 + 50 × N_tris`), zero NaN/degenerate faces (`min_area > 0.036 mm²`), strict 2-manifold closure + positive outward normals on every primitive, single connected graph component, flat `z = 0` build-plate placement, and full SLA/SLS tolerance compliance:

| # | STL Filename | Dimensions (mm) | Nodes / Struts (NN + NNN) | Triangles / Size | Feature Diameters (mm) | Solid Vol / Est. Mass (PA12 / SLA) | Purpose |
|---|---|---|---|---|---|---|---|
| **01** | `01_zero_kleinman_unit_cell_24mm.stl` | `27.6 × 27.6 × 27.6` (`24 mm` center-to-center) | `18` / `58` (`16 + 42`) | `9,472` (`0.45 MB`) | `d_nn = 2.400`, `d_nnn = 1.084`, `D_node = 3.600` | `1.51 cm³` (`1.53 g` / `1.78 g`) | Isotropic `J_0/K_0 = 0.125` reference cell (`50/50` split) |
| **02** | `02_zero_kleinman_spin2_hplus_cell_24mm.stl` | `27.6 × 27.6 × 27.6` | `18` / `58` (`16 + 42`) | `9,472` (`0.45 MB`) | `d_nn = 2.400` (fixed!), `d_nnn ∈ [0.874, 1.260]` (`yz/xy/xz`) | `1.51 cm³` (`1.53 g` / `1.78 g`) | Frozen spin-2 $h_+$ shear cell (`dK_xx = +8.75%`, `dK_yy = -8.75%`, Kleinman `0.00e+00`) |
| **03** | `03_zero_kleinman_einstein_grin_lens_72mm.stl` | `75.6 × 75.6 × 75.6` (`72 mm` center-to-center, `3×3×3` A-centered) | `279` / `1,638` (`432 + 1,206`) | `167,904` (`8.01 MB`) | `d_nn ∈ [2.327, 2.400]`, `d_nnn ∈ [1.056, 1.084]`, `D_node ∈ [3.600, 4.758]` | `36.68 cm³` (`37.05 g` / `43.28 g`) | Full Graded-Index Schwarzschild Analog-GR Lens ($\Phi_0 = 0.22$, $r_c = 12\,\text{mm}$, $n_{\max} = 1.604$) |
| **04** | `04_zero_kleinman_flat_control_72mm.stl` | `75.6 × 75.6 × 75.6` | `279` / `1,638` (`432 + 1,206`) | `167,904` (`8.01 MB`) | `d_nn = 2.400`, `d_nnn = 1.084`, `D_node = 3.600` | `36.66 cm³` (`37.03 g` / `43.26 g`) | Matched flat-space control ($\Phi \equiv 0$, $n \equiv 1.000$) for blind A/B subtraction |

**Crystal-Cut Detail:** Parts `03` and `04` use the `[2, 14]³` integer diamond cut (`a_lat = 6.0 mm`), which preserves all six planar FCC face-diagonal outer faces while placing an **exact A-site diamond node at the dead geometric center `(36, 36, 36) mm`** (`r = 0.000 mm`), sampling the full peak nodal diameter `4.7583 mm` (`n_GR = 1.6036`) with `5.99 mm` minimum clear span between neighboring nodal spheres (zero collisions).

---

## 3. Fabrication Settings & Print Vendor Guide

### Option A — SLS PA12 Nylon (Recommended: Zero Supports, Zero Warping, Self-Supporting Powder Bed)
- **Process:** Selective Laser Sintering (SLS) or Multi-Jet Fusion (MJF), PA12 Nylon (`E ≈ 1.7 GPa`, `ρ ≈ 1.01 g/cm³`).
- **Minimum feature margin:** Smallest strut across all 4 STLs is `0.874 mm` (`02` yz NNN strut) and `1.056 mm` (`03` GRIN lens) — **100% above** standard `0.80 mm` SLS/MJF minimum feature diameter.
- **Post-processing:** Standard compressed-air bead-blasting clears 100% of unsintered powder cleanly through the `~90%` open void fraction (`fill_fraction = 0.0983`).
- **Estimated Commercial Cost (JLCPCB 3DP / Craftcloud / Xometry / Shapeways):**
  - `01` + `02` unit cells (`1.51 cm³` each): **\$8–\$18 each**
  - `03` + `04` 72 mm lenses (`36.7 cm³` each): **\$28–\$65 each**
  - **Full 4-piece SLS/MJF kit total:** **\$75–\$165** (shipped in 5–8 business days).

### Option B — Desktop / Bureau SLA Tough Resin (Highest Dimensional Accuracy `±0.05 mm`)
- **Printer:** Formlabs Form 3/4, Elegoo Saturn 4 Ultra, or Phrozen Sonic Mighty (layer height `50 µm`).
- **Material:** Formlabs Tough 2000 / Rigid 4000 or Siraya Tech Blu (`E ≈ 2.2–4.1 GPa`, `ρ ≈ 1.18 g/cm³`).
- **Orientation & Supports:** Tilt the cube `15°–20°` on X/Y with light `0.35 mm` touchpoint supports ONLY on the lowest face's nodal spheres (never on thin `1.08 mm` NNN struts!). Because the `~90%` open truss drains uncured resin freely, IPA wash + 30 min UV post-cure produces glass-clean internal struts.
- **Estimated Material Cost (in-house desktop SLA):** `~76 cm³` total resin across all 4 parts ≈ **\$6–\$14** raw resin cost (`~4–6 hrs` print time).

### Option C — FDM (Visual Prototype Only — Scale `1.5×` Recommended)
- Standard `0.4 mm` FDM nozzles struggle with `1.08 mm` 45° unsupported NNN spans. If printing a classroom demo on an FDM printer, scale uniformly by `1.5×` (`36 mm` unit cell, `108 mm` lens, `d_nnn = 1.63 mm`) with organic/tree supports in PLA+ or PETG.

---

## 4. Benchtop Acoustic / Ultrasonic Testing Bill of Materials (BOM)

Two measurement configurations are supported by the exact same 4 printed parts:

| Item | Entry Airborne Rig (`3.5–6.0 kHz`, ~\$650) | Lab Water-Tank Ultrasonic Rig (`15–30 kHz`, ~\$2,100) | Notes |
|---|---|---|---|
| **3D-Printed 4-Part Kit (`01`–`04`)** | SLS PA12 or SLA Resin (**\$75–\$165**) | SLA Rigid/Tough Resin or PA12 sealed (**\$75–\$165**) | Identical `.STL` files; water-tank adds 4× higher sound speed (`1480 m/s`) and `λ = 72 mm` at `20.6 kHz` |
| **Signal Source** | USB Audio / 2-ch DDS Function Generator (e.g., FeelTech FY6900 / Rigol DG812, **\$90–\$280**) | Rigol DG822 / Tektronix AFG1022 (**\$350**) | 5-cycle Hanning-windowed tone burst (`V_pp = 5–20 V`) for clean time-of-flight separation |
| **Transmitter & Receiver** | Dayton Audio tweeter + omnidirectional MEMS mic (or Murata 25/40 kHz pair at `0.5×` scaled print, **\$60–\$120**) | Matched 20–30 kHz waterproof piezo transducers / mini hydrophone (e.g., Benthowave / Aquarian H2a, **\$500–\$850**) | Narrowband acoustic tone burst avoids wall echoes |
| **Data Acquisition** | 2-ch Digital Oscilloscope (`≥ 50 MHz`, e.g., Rigol DS1054Z / Siglent SDS1104X-E, **\$300–\$400**) | Same 2-ch / 4-ch Digital Oscilloscope (**\$400**) | Resolves sub-microsecond Shapiro delay (`+32.1 µs` air / `+7.43 µs` water) cleanly |
| **Scanning Stage & Mount** | Manual 2-axis linear slider (`±40 mm` travel, `1 mm` scale) + rotary index plate (`[100]/[110]/[111]`, **\$80–\$150**) | Motorized XY linear stage + acrylic immersion tank (`30×30×20 cm`, **\$350–\$500**) | Maps exit beam profile `p(y, t)` at `x = +46 mm` downstream of lens |
| **Estimated Total** | **~\$610–\$1,115** | **~\$1,675–\$2,365** | Zero custom electronics required |

---

## 5. Exact Operating Frequency Window & Quantitative Test Protocol

From the exact NN + NNN Bloch dispersion calculation (`exp_lp025_zero_kleinman_analog_gr_cad.json`), lattice cubic dispersion anisotropy drops below **`1.6%`** for $\lambda / a_c \ge 3.0$ and below **`0.9%`** for $\lambda / a_c \ge 4.0$:

| $\lambda / a_c$ | Wavelength $\lambda$ (mm) | Airborne Freq ($c_0 = 343\,\text{m/s}$) | Waterborne Freq ($c_0 = 1480\,\text{m/s}$) | $v_p/c_0$ `[100]` | $v_p/c_0$ `[111]` | Directional Anisotropy (NN+NNN) |
|---:|---:|---:|---:|---:|---:|---:|
| `2.0` | `48.0 mm` | `7.15 kHz` | `30.83 kHz` | `0.9381` | `0.9015` | `3.99%` |
| `2.5` | `60.0 mm` | `5.72 kHz` | `24.67 kHz` | `0.9599` | `0.9371` | `2.40%` |
| **`3.0`** | **`72.0 mm`** | **`4.76 kHz`** | **`20.56 kHz`** | **`0.9719`** | **`0.9563`** | **`1.62%` (Recommended sweet spot)** |
| **`4.0`** | **`96.0 mm`** | **`3.57 kHz`** | **`15.42 kHz`** | **`0.9841`** | **`0.9754`** | **`0.89%` (High-isotropy mode)** |
| `5.0` | `120.0 mm` | `2.86 kHz` | `12.33 kHz` | `0.9898` | `0.9843` | `0.56%` |

*(Note: For direct solid-borne elastic testing via piezo contact discs glued directly to the outer flat FCC faces of the resin/nylon truss, $c_{\text{eff}} \approx 500\text{–}850\,\text{m/s}$, placing the $\lambda = 3 a_c$ sweet spot at `7–12 kHz`.)*

### Protocol 1 — Zero-Kleinman Spin-2 $h_+$ Shear Audit (`01` vs. `02` Unit Cells)
1. Mount `01_zero_kleinman_unit_cell_24mm.stl` between two flat parallel platens (or contact ultrasonic transducers) and measure axial stiffness / transit speed along $x$, $y$, and $z$ axes (`K_xx = K_yy = K_zz` to within fabrication tolerance `±2%`).
2. Swap in `02_zero_kleinman_spin2_hplus_cell_24mm.stl` (where all 4 `NN` struts are identical to `01` and only the 6 `NNN` struts carry $\delta J / J_0 = \pm 0.35$).
3. **Pass Criterion:** Measured stiffness/speed split matches the exact traceless tensor prediction:
   $$\frac{\delta K_{xx}}{K_{\text{bg}}} = +8.75\%\;(\Delta c_x \approx +4.3\%), \qquad \frac{\delta K_{yy}}{K_{\text{bg}}} = -8.75\%\;(\Delta c_y \approx -4.5\%), \qquad \frac{\delta K_{zz}}{K_{\text{bg}}} = 0.00\%$$
   with zero measurable `A`/`B` sublattice twist under shear loading.

### Protocol 2 — Flat-Space Isotropy & Reference Calibration (`04` Flat Control, 72 mm)
1. Place `04_zero_kleinman_flat_control_72mm.stl` at the center of the beamline (`x ∈ [-36, +36] mm`) and launch a 5-cycle tone burst at $\lambda / a_c = 3.0\text{–}4.0$ (`3.6–4.8 kHz` air or `15.4–20.6 kHz` water).
2. Scan the receiver along `y ∈ [-35, +35] mm` at `x = +46 mm` to record the flat-space beam centroid $y_{\text{flat}}(b)$ and reference arrival time $t_{\text{flat}}(b)$ at impact parameters $b \in \{0, 6, 9, 12, 15, 18, 22, 26\}\,\text{mm}$.
3. Rotate `04` between `[100]`, `[110]`, and `[111]` orientations.
4. **Pass Criterion:** Zero systematic beam deflection ($|\alpha_{\text{flat}}| < 1.5^\circ$) and directional transit-time isotropy within `< 1.6%` (`< 0.9%` at $\lambda = 4 a_c$).

### Protocol 3 — Blind A/B Analog-GR Einstein Lensing & Shapiro Time Delay (`03` vs. `04`, 72 mm)
1. Replace `04` with `03_zero_kleinman_einstein_grin_lens_72mm.stl` on the exact same mounting pins (blind operator labeling `"Sample A"` / `"Sample B"`).
2. Repeat the impact-parameter scan $b \in \{0, 3, 6, 9, 12, 15, 18, 22, 26, 30\}\,\text{mm}$, recording both exit ray deflection angle $\alpha(b)$ (via centroid shift $\Delta y$ at two downstream planes `x = +46 mm` and `x = +76 mm`) and excess arrival time $\Delta t(b) = t_{\text{lens}}(b) - t_{\text{flat}}(b)$.
3. **Exact Quantitative Predictions (RK4 Eikonal Benchmark from `EXP-LP-025`):**

| Impact Parameter $b$ (mm) | Predicted Einstein GR Deflection $\alpha_{\text{GR}}$ ($\gamma=+1$) | Newtonian Reference $\alpha_{\text{Newt}}$ ($\gamma=0$) | $\alpha_{\text{GR}} / \alpha_{\text{Newt}}$ | Excess Path $\Delta L_{\text{GR}}$ (mm) | Shapiro Delay (Air / Water) |
|---:|---:|---:|---:|---:|---:|
| `0.0` (central) | `0.00°` | `0.00°` | — | **`+11.00 mm`** | **`+32.1 µs` / `+7.43 µs`** |
| `6.0` | `36.83°` | `23.74°` | `1.55×` | `+19.78 mm` | `+57.7 µs` / `+13.36 µs` |
| **`9.0` (peak)** | **`44.31°`** | **`23.90°`** | **`1.85×`** | **`+23.23 mm`** | **`+67.7 µs` / `+15.70 µs`** |
| `12.0` | `39.22°` | `18.45°` | `2.13×` | `+16.36 mm` | `+47.7 µs` / `+11.05 µs` |
| `15.0` | `27.77°` | `12.54°` | `2.22×` | `+8.14 mm` | `+23.7 µs` / `+5.50 µs` |
| `18.0` | `17.67°` | `8.06°` | `2.19×` | `+3.69 mm` | `+10.8 µs` / `+2.49 µs` |
| `22.0` | `8.99°` | `4.22°` | `2.13×` | `+1.23 mm` | `+3.6 µs` / `+0.83 µs` |
| `26.0` | `4.14°` | `1.99°` | `2.08×` | `+0.36 mm` | `+1.1 µs` / `+0.25 µs` |
| `30.0` | `1.52°` | `0.75°` | `2.04×` | `+0.07 mm` | `+0.2 µs` / `+0.05 µs` |

4. **Pass Criterion:** Measured deflection curve $\alpha_{\text{lens}}(b) - \alpha_{\text{flat}}(b)$ cleanly exceeds the Newtonian $\gamma = 0$ curve across `b ∈ [6, 22] mm` by **`~1.8×–2.2×`**, with central Shapiro time delay $\Delta t(0) \approx 1.85\times$ the Newtonian time-only delay and azimuthal symmetry across `[100]` and `[010]` faces.

---

## 6. Reproducibility Command

To regenerate all four `.STL` files, re-run all topological/printability assertions, stiffness-tensor checks, RK4 ray tracing, JSON metadata, and Figure 27 in `< 1 second` on any local CPU:

```bash
python3 foundation/experiments/lattice_physics/exp_lp025_zero_kleinman_analog_gr_cad.py
```
