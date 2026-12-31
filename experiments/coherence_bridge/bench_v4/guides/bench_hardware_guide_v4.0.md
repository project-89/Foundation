---
doc_id: coherence-lattice-bench-hardware-guide-v4.0
version: 4.0.3
last_updated: 2026-12-23
status: ngspice-and-openscad-verified-starter
author: Antigravity
contributors: [gpt-6.3-astra, parzival]
supersedes: bench_hardware_guide_v3.3.md
---

# Coherence Lattice Oscillator Bench — Master Build, PCB, Physics Instantiation & Test Guide (v4.0)

> **Core Philosophy:** *No AI, No Neural Networks — All Physics, Mathematics, and Geometry.*
> **Living-Lattice Discipline:** Every configuration runs on a genuinely **living, self-adjusting coupled-oscillator lattice (`dK/dt ≠ 0`)** paired via a dedicated **hardware & firmware `FREEZE_K` switch (`dK/dt = 0`)** against an identical open-loop frozen-bond control.
> **Co-Engineered & Cross-Verified:** Antigravity + `codex / gpt-6.3-astra [xhigh]` ([co-design thread](t3-thread://v2/ca1e0d6c-caa5-40a8-bc9c-c907a214af4f/thread:delegated-task:command%3Amcp%3A3c4179b8-651d-41eb-af2a-9acbf9bc0168%3Adelegate-task%3Abench-v4-astra-codesign-r1-codex)). Historical `v3.0`–`v3.3` guides remain archived untouched.
> **Companion Supplement:** [analog_fast_settling_and_applications_v4.0.md](./analog_fast_settling_and_applications_v4.0.md) (Track 2 pure-analog fast-settling PCB, real CPU/GPU speed benchmarks, and full applications catalog).

---

## Plain-English Overview: What You Are Building & Why

This guide gives you everything needed to build, fabricate, assemble, calibrate, and test a real physical **Coherence Lattice Oscillator Bench** — starting on a basement workbench and scaling cleanly to full laboratory metrology.

### Two Complementary Tracks (Build One or Both)
1. **Track 1 — The RF Diamond-Lattice Bench (`v4.0` Primary Hardware):** A three-dimensional diamond-shaped lattice of phase-locked radio oscillators (`916.25 MHz` for development, `923.97 MHz` for license-exempt coupling runs) connected by real through-space radio waves between miniature circuit-board loop antennas. Fast microcontrollers measure the exact phase angle between every pair of neighboring oscillators using a clever frequency-offset trick, update the living bond strengths and 3D frame orientations in real time, and steer the array's phases with razor-sharp precision.
2. **Track 2 — The Pure-Analog Fast-Settling Living Bond (Companion Supplement):** A smaller, purely analog 2-node reciprocal circuit board (`analog_clr_bond_v4`) with zero computers in the fast loop — passive coil-and-capacitor oscillators linked by real continuous-time analog feedback circuits so you can watch phase locking, bond death, parametric amplification, and dynamic roll-off happen directly in microseconds on an oscilloscope before scaling to larger analog arrays.

### What This Bench Can Prove — Honestly Separated
- **Guaranteed real physics right on your workbench (no speculative assumptions):** Living self-adjusting bond dynamics, spontaneous bond death and revival past the critical mismatch angle, sharp collective collapse and vortex proliferation under calibrated phase noise, coherent phased-array wave focusing, dynamic slow-vs-fast living response roll-off, living self-detuning and tracking recovery, and real topological whirlpool memory.
- **Real-world falsification test of our speculative gravity-coupling hypothesis:** By placing the array beside an independently isolated, shielded optical torsion pendulum and switching blindly between **coherent phase-matched states** and **power-matched scrambled states** (identical electricity, identical heat), the bench tests whether coherent living order produces any anomalous force beyond standard general relativity. Under our own energy-closed calculations, standard physics and our energy-closed vacuum-lattice branch both predict zero detectable force on a tabletop pendulum, whereas older unclosed convention chains predicted micro-Newton signals — so a clean null result permanently falsifies the unclosed chain and sets a genuine empirical upper limit, while any surviving force that clears all seven shielding controls would be a genuine discovery.

### Basement-First Phased Roadmap
| Phase | Hardware Scope | Typical Cost | Build Time | What It Proves |
|---|---|---:|---|---|
| **Phase 0** | 2 RF nodes + 1 Pico 2 + `AD7924` + mixer shoot-out + NanoVNA | ~$210–250 | 1 weekend | Clean RF lock, signed beat phase from both ends, single living bond convergence/death/revival |
| **Phase 1** | 5-node tetrahedral star + 1st custom `rf_node_v4` & `motherboard_v4` PCBs | ~$350–450 | 1 week | Simultaneous 4-neighbor comb separation (`<-20 dB` crosstalk), zero-collision 8-color comb |
| **Phase 2 (Basement Sweet Spot)** | **16-node `L = 2` diamond cube** (`23 cm` span, `20` physical open-boundary NN bonds / `32` periodic) + 2 motherboards + Track 2 analog bond board | ~$750–1,100 | 2–3 weeks | Full `SU(2)/SO(3)` + `CliffordCLR` + `FREEZE_K` paired experiments, `CB-016` dynamic/pulsed/tracking suite, topological winding memory (`X4a`) |
| **Phase 3 (Lab Criticality & Metrology Dry Run)** | 128-node `L = 4` diamond (`46 cm`, `208` open-boundary / `256` periodic bonds) + mesh Faraday cage + optical torsion pendulum | ~$3,800–4,800 | 4–6 weeks | Joint collapse & vortex coincidence gate (`σ²_c = 4.7e-3`), full 7-arm systematics budget |
| **Phase 4 (Full Scale)** | 1024-node `L = 8` diamond (`92 cm`, `1,856` open-boundary / `2,048` periodic bonds) + blinded Tier-3 search | ~$13,000–15,000 | 2–3 months | Full-scale convention-falsification & blinded empirical upper bound (`10⁻¹⁰–10⁻⁹ N` class) |

---

## 1. Engineering Change Log (`v3.3 → v4.0`)

Every upgrade below is numerically verified in [verify_bench_v4_electronics.py](../hardware/v4_0/verify_bench_v4_electronics.py) ([electronics_verification_v4.json](../hardware/v4_0/receipts/electronics_verification_v4.json)) and structurally verified in [generate_kicad_v4.py](../hardware/v4_0/generate_kicad_v4.py) ([kicad_erc_drc_check_v4.json](../hardware/v4_0/receipts/kicad_erc_drc_check_v4.json)):

| # | Upgrade / Bug Fix | Engineering Basis |
|---|---|---|
| **40** | **CRITICAL PINOUT BUG FIXED (`v3.3 §3.2`):** Moved `SPI0 SCK/TX` from `GP0/1` to **`GP2/3`**, `UART0` to `GP0/1`, `LE0–3` to `GP4–7`, `4×` individual LED PIOs to `GP14–17`, `4×` independent `MUXOUT_LD` to `GP18–21`, physical `FREEZE_K` to `GP22`, and synchronous `SU(2)` bus to `GP26–28` | On RP2040/RP2350 hardware, `GP0/1` are `SPI0 RX/CSn`, NOT `SCK/MOSI`; individual LED pins also close `v3.3`'s missing node-to-node LED return wire |
| **41** | **MCU upgraded to Raspberry Pi Pico 2 (`RP2350`, `150 MHz` dual Cortex-M33 + hardware FPU)** & **ADC upgraded to `AD7924BRUZ`** (`4-ch, 1 MSPS, 3.3 V-native SPI` + `REF3025` `2.500 V` reference) | Eliminates `MCP3204` 3.3 V throughput ceiling (`50–60 ksps`), enables exact **524-sample / 262-stride (exact 50% overlap)** at `79,995.115 Hz/ch` (`60.6 dB` SNR vs `55.0 dB`), and gives `10×` FPU headroom for full `SU(2)/SO(3)` + `CliffordCLR` at `1 kHz` |
| **42** | **Verified ADF4351 3rd-order passive loop filter + mandatory register/hardware fixes:** `C1 = 680 pF`, `R1 = 2.00 kΩ`, `C2 = 13 nF` (`10 nF \|\| 3.0 nF` C0G), `R2 = 1.80 kΩ`, `C3 = 180 pF`, `RSET = 5.10 kΩ`; pins 16 & 17 both tied to `+3V3` `VVCO` + `100 nF` `C_TMP` on pin 19 (`TEMP`); open-collector RF pull-up chokes (`47 nH`) + `100 pF` DC blocks; double-buffered **`R1 → R0`** writes; relative **`PHASE ADJUST = 1`** incremental accumulator | Local **128-corner extreme dev-carrier receipt** (`K_vco ∈ [30, 55] MHz/V`, ±5% C, ±1% R, ±5% `I_cp`) proves **`PM ≥ 56.00°`** (`59.32°` nom at `20.75 kHz`) & **`1% settling ≤ 88.2 µs`** (`79.5 µs` nom); Astra's co-design **6,528-corner sampled-model sweep** confirms **`PM ≥ 55.93°` / `≤ 88.4 µs`** |
| **43** | **Real KiCad 8 4-layer prototype starter PCB projects (`JLC04161H-7628`) + MPN-verified BOM/CPL:** `rf_node_v4` (`35 × 35 mm`, `56` parts, `0.310/0.200 mm` 50 Ω CPWG + `F.Cu` GND pour, closed-loop `0 Ω` TX/RX return jumpers, `4.0p/10nH/7.2p/10nH/4.0p` `2f` LPF giving `0.537 dB` IL @ `924 MHz` & `31.91 dB` rej @ `1848 MHz`, exact 5-pin `MiniCircuits_AT1521` `TC1-1T-152X-1+`/`BAT15-04W` mixer, 2-stage `MCP6002` IF, 4L loop keepouts, THT `M50-3500642` `J1`), `motherboard_v4` (`120 × 80 mm`, `50` parts, `B5819W` Pico Schottky OR-ing, exact `AD7924`/`NB3N551` pinouts, `SN74LVC1G04` `GP9` buffer, open-drain `FREEZE_K`, THT `M50-3500642` `J_N0..7`), `analog_clr_bond_v4` (`100 × 80 mm`, `81` parts, `±5 V` 4L stackup, 2-node reciprocal living bond + `Q = 15` varactor coupon, `1N4148WS` `SOD-323` clamps, `R_ECLR = 110 kΩ`, `R_DIV2 = 6.49 kΩ`) | Audit-hardened KiCad 8 prototype starters: **3/3 boards pass built-in geometric copper-clearance DRC (`≥ 0.127 mm` seg-pad/seg-via/seg-seg), A2 schematic zero-overflow, SMD paste aperture, keepout, courtyard, and BOM/CPL parity checks (`0` errors)**; finish low-speed ratsnest routing & native KiCad 8/10 ERC/DRC before fab |
| **44** | **Analytical 8-color zero-collision diamond comb (`L = 2, 4, 8`):** `color = ((c1^c3)&1) + 2*((c2^c3)&1) + 7*b` ∈ `{0,1,2,3,7,8,9,10}` | Proven mathematically: all 1st-neighbor beats occupy bins `4..10` (`2.44–6.11 kHz`), all 2nd-neighbor beats stay strictly in bins `1..3` (`0.61–1.83 kHz`) — ZERO collisions across `L = 2, 4, 8` |
| **45** | **Full Living Physics Instantiation (`Mode 0` + `Mode 1`) + Hardware `FREEZE_K` Switch:** Reconciles `S1`/`S1B` gates (`η_θ = 0.005` fixed from `0.01` typo, T0.5 revival `≤ 578` cyc, S1d `13 ms` estimate-age watchdog, S1b net-zero hexagon generator & `σ²_c = 4.7e-3` collapse coincidence replacing unsupported `16/π²`) and adds full **`SU(2)/SO(3)` + `CliffordCLR` + Coherence Capital `C = I_φ·ρ` + `CB-016` dynamic/tracking/pulsed protocols** | Brings physical bench to full parity with certified `CB-011`–`CB-016` living-lattice physics while preserving bit-exact Mode 0 conformance against `gv1/gv2/gv3` |
| **46** | **Reconciled Optical Torsion Pendulum & Epistemic Framing (`CB-015`/`CB-016`/`SIM-12`/`Paper 07F`):** `25 µm × 500 mm` tungsten fiber (`κ = 1.1965e-8 N·m/rad`, `T_0 = 413.8 s`), `Hamamatsu S5980` QPD at `10 mHz`, sealed acrylic commissioning dome → rated vacuum chamber with implosion shield, reconciled `η_{c,floor}` table, two-sided sign policy, and explicit retirement of `Portal 5`, `Calc TL` net free work, and `334 fm` rigid crystal | Eliminates every retired claim from hardware rationale and bounds every mundane force channel quantitatively before Tier-3 runs |

---

## 2. Deliverable Files & Fabrication Package (`hardware/v4_0/`)

All hardware design files, verification scripts, CAD, and BOM/CPL exports live cleanly under `papers/publication/coherence_lattice_bench/hardware/v4_0/`:

| Deliverable | File Path | Key Specs / Verification |
|---|---|---|
| **Electronics & Physics Verifier** | [verify_bench_v4_electronics.py](../hardware/v4_0/verify_bench_v4_electronics.py) → [electronics_verification_v4.json](../hardware/v4_0/receipts/electronics_verification_v4.json) | 128-corner PLL loop filter, 32-corner `2f` LPF, 8-color comb, 524-sample Goertzel, Track 2 analog-CLR ODEs, torsion pendulum budget |
| **KiCad 8 & BOM/CPL Generator + Geometric Copper-DRC Auditor** | [generate_kicad_v4.py](../hardware/v4_0/generate_kicad_v4.py) → [kicad_erc_drc_check_v4.json](../hardware/v4_0/receipts/kicad_erc_drc_check_v4.json) | Deterministic KiCad 8 S-expression generator + `0.127 mm` geometric copper-DRC + exact `0.00 mm` schematic pin-wire coincidence verifier (`0` overlaps, `0` OOB, `0` shorts `< 0.127 mm`, `0` keepout hits, `100%` SMD paste & BOM/CPL parity) |
| **Board 1: RF Node Rev 4.0.3** (`35 × 35 mm`, 4L starter) | [rf_node_v4.kicad_pro](../hardware/v4_0/rf_node_v4/rf_node_v4.kicad_pro) · [rf_node_v4.kicad_sch](../hardware/v4_0/rf_node_v4/rf_node_v4.kicad_sch) · [rf_node_v4.kicad_pcb](../hardware/v4_0/rf_node_v4/rf_node_v4.kicad_pcb) · [BOM](../hardware/v4_0/rf_node_v4/rf_node_v4_bom_jlcpcb.csv) · [CPL](../hardware/v4_0/rf_node_v4/rf_node_v4_cpl_jlcpcb.csv) | 56 components, complete end-to-end 50 Ω RF/LPF/balun/mixer/loop paths, `4.83 mm` `AT1521` footprint, `0.22 mm` LFCSP escape taper, `F.Cu` pour loop exclusions, true THT `M50-3500642` `J1` (`0.65 mm` Harwin drill / `1.00 mm` pad) |
| **Board 2: Motherboard Rev 4.0.3** (`120 × 80 mm`, 4L starter) | [motherboard_v4.kicad_pro](../hardware/v4_0/motherboard_v4/motherboard_v4.kicad_pro) · [motherboard_v4.kicad_sch](../hardware/v4_0/motherboard_v4/motherboard_v4.kicad_sch) · [motherboard_v4.kicad_pcb](../hardware/v4_0/motherboard_v4/motherboard_v4.kicad_pcb) · [BOM](../hardware/v4_0/motherboard_v4/motherboard_v4_bom_jlcpcb.csv) · [CPL](../hardware/v4_0/motherboard_v4/motherboard_v4_cpl_jlcpcb.csv) | 50 components, `2× RP2350` Pico 2 (`B5819W` `SOD-123` `C8598` pin-1 cathode OR-ing), `2× AD7924BRUZ`, `REF3025`, `2× NB3N551` + `SN74LVC1G04` `GP9`, `2× MAX3485`, `2× 74AHCT125`, `AP63203` buck, open-drain `FREEZE_K`, THT `M50-3500642` `J_N0..7` (`0.65 mm` drill / `1.00 mm` pad) |
| **Board 3: Track 2 Analog CLR Bond Rev 4.0.3** (`100 × 80 mm`, 4L starter) | [analog_clr_bond_v4.kicad_pro](../hardware/v4_0/analog_clr_bond_v4/analog_clr_bond_v4.kicad_pro) · [analog_clr_bond_v4.kicad_sch](../hardware/v4_0/analog_clr_bond_v4/analog_clr_bond_v4.kicad_sch) · [analog_clr_bond_v4.kicad_pcb](../hardware/v4_0/analog_clr_bond_v4/analog_clr_bond_v4.kicad_pcb) · [BOM](../hardware/v4_0/analog_clr_bond_v4/analog_clr_bond_v4_bom_jlcpcb.csv) · [CPL](../hardware/v4_0/analog_clr_bond_v4/analog_clr_bond_v4_cpl_jlcpcb.csv) | 81 components, split-plane `±5 V` 4L stackup (`2.4 mm` copper-free V-score), `1N4148WS` `SOD-323` clamps, `R_ECLR = 110 kΩ`, `R_DIV2 = 6.49 kΩ`, **verified in mixed discrete-semiconductor + behavioral-IC `ngspice-47`** ([verify_spice_analog_bond.py](../hardware/v4_0/verify_spice_analog_bond.py) → [ngspice_analog_bond_v4.json](../hardware/v4_0/receipts/ngspice_analog_bond_v4.json)): `99.5 kHz`, `0.498%` `BAV99` THD, `0.468°` lock, settled `30 ms` `V_K* = 1.0570 V` (`K* = 2.1139`, `0.45%` err), `60 ms` unseeded spontaneous self-start to `1.0569 V`, `5.335 ms` death, `23.38 ms` revival, SPICE-switched `FREEZE_K` `3.79× → 1.09×` roll-off |
| **Parametric 3D Diamond Frame (OpenSCAD + Verified STLs)** | [diamond_frame_v4.scad](../hardware/v4_0/cad/diamond_frame_v4.scad) · [stl/](../hardware/v4_0/cad/stl) | **Compiled & exported in native `OpenSCAD 2026.12.22`** (`0` warnings): `phase0_bond` (`1,384` tris), `phase1_star` (`2,448` tris), `phase2_L2` (`8,880` tris), `phase2_rod` (`8,100` tris); `h = 50.00 mm`, XY-plane orientation (`q ⊥ loop axes`), outer-corner struts (`4.0 mm` dia, exact `2.03 mm` corner clearance), plus dedicated `9.4 × 3.8 mm` floor cutout clearing THT `J1` pins |

> **Pre-Fabrication Sign-Off Status (`v4.0.3`):** `analog_clr_bond_v4` is **verified in mixed discrete-semiconductor + behavioral-IC `ngspice-47`** (explicitly excluding `OPA4197` quiescent current and vendor transistor-level op-amp internals), `diamond_frame_v4.scad` is **compiled and exported to binary STLs in native `OpenSCAD 2026.12.22`**, and all 3 boards pass our `0.127 mm` geometric copper-clearance & `0.00 mm` schematic pin-wire checks. Remaining pre-fab steps before ordering from JLCPCB/PCBWay: (1) open each `.kicad_pro` in **KiCad 8/10** (finish `brew install --cask kicad` locally if needed), run `Update PCB from Schematic`, and route the remaining low-speed SPI/ADC/power/LED/analog ratsnest wires (keeping `In1.Cu` solid GND unbroken under RF and clock lines; note `analog_clr_bond_v4` currently routes only `PAR_TANK` / `PUMP_2W` so full analog signal routing remains), (2) refill zones (`B`) and run KiCad's native **ERC** and **DRC** to `0` errors, and (3) confirm every `MATCH_BY_MPN` line and diode/IC orientation (`B5819W` `SOD-123` `C8598`, `1N4148WS` `SOD-323`, `M50-3500642` THT `2×6`, `AT1521` `4.83 mm` span, `AD7924BRUZ`).

---

## 3. RF Node Board Rev 4.0 (`rf_node_v4`, `35 × 35 mm`, 4-Layer)

### 3.1 Four-Layer Stackup & 50 Ω RF Geometry (`JLCPCB JLC04161H-7628`, `1.6 mm`, ENIG)
- **Layer stack:** `L1 (F.Cu, 35 µm / 1 oz)` RF + components → `Prepreg 7628 (0.2104 mm, ε_r = 4.6)` → `L2 (In1.Cu, 15.2 µm)` continuous solid RF GND → `Core (1.065 mm)` → `L3 (In2.Cu, 15.2 µm)` `+3V3` / power → `Prepreg (0.2104 mm)` → `L4 (B.Cu, 35 µm)` low-speed digital/returns.
- **2D electrostatic field-solved 50 Ω transmission lines:**
  - **Grounded CPWG (`RF_50OHM_CPWG`, recommended):** **`0.310 mm` trace width, `0.200 mm` ground gap** (`0.322 mm` if fab quotes `ε_r = 4.4`), flanked by **`0.45 mm` pad / `0.20 mm` drill** GND stitching vias at `≤ 1.5 mm` pitch.
  - **Unshielded microstrip:** `0.359 mm` (`ε_r = 4.6`) / `0.372 mm` (`ε_r = 4.4`).
- **RF Loop Keepouts:** `TX` loop (`18 × 18 mm`, `1.0 mm` copper) and `RX` loop (`6 × 18 mm`, `1.0 mm` copper) sit on `F.Cu` with **strict copper/via/pad keepouts across `In1.Cu`, `In2.Cu`, and `B.Cu`** directly beneath both loops. Each loop includes `0402` series + shunt pads (`CM_TX1/2`, `CM_RX1/2`) for empirical **NanoVNA** matching to `|S11| < -6 dB`.

### 3.2 ADF4351 PLL Configuration & Verified 3rd-Order Loop Filter
- **Hardware pull-ups & decoupling (mandatory, ADI ADF4351 Rev B pp. 7–8):** Both identical open-collector RF outputs pull up to `+3.3 V` via `47 nH` RF chokes (`L_PUA`, `L_PUB`) followed by `100 pF` C0G DC-blocking capacitors (`C_BCA`, `C_BCB`), assigned for zero-crossing planar 50 Ω CPWG routing (**`RFOUTB+` pin 14 → TX `2f` LPF**, **`RFOUTA+` pin 12 → LO balun**; enable both `R4[DB5]` and `R4[DB8]` with `R4[DB9] = 0`). Unused complementary pins `RFOUTA-` (`13`) and `RFOUTB-` (`15`) terminate to `+3.3 V` via `49.9 Ω`. **BOTH pins 16 & 17 (`VVCO`) connect to `+3.3 V`**, **`TEMP` (pin 19)**, `VCOM` (`23`), and `VREF` (`24`) each get `100 nF` to GND (`C_TMP`, `C_VCOM`, `C_VREF`), `REFIN` (`29`) is AC-coupled (`100 nF`), `MUXOUT` (`30`) drives `MUXOUT_LD` through `33 Ω` (`R4`), and exposed pad (`33`) stitches to `In1.Cu` via a `3 × 3` grid of `0.20 mm` vias.
- **3rd-order passive loop filter (`PFD = 2.5 MHz`, `I_cp = 2.5 mA` with `RSET = 5.10 kΩ`, `DIVIDED` `/4` feedback):**
  - `C1 = 680 pF` (C0G, `CP_OUT → GND`), `R1 = 2.00 kΩ` (`1%`, `CP_OUT → LF_MID`), `C2 = 13.0 nF` (`10 nF \|\| 3.0 nF` C0G, `LF_MID → GND`), `R2 = 1.80 kΩ` (`1%`, `CP_OUT → VTUNE`), `C3 = 180 pF` (C0G, `VTUNE → GND`).
  - **Verified performance (`K_vco ∈ [30, 55] MHz/V`):** `fc = 16.09 / 20.75 / 27.50 kHz`, **`PM = 58.07° / 59.32° / 58.77°`**, `1% settling = 82.9 / 79.5 / 76.1 µs`. Local **128-corner extreme dev-carrier sweep** (`±5% C, ±1% R, ±5% I_cp`, archived in `electronics_verification_v4.json`): **`min PM = 56.00°`, `max 1% settling = 88.2 µs`**; Astra's co-design **6,528-corner sampled-model sweep**: **`min PM = 55.93°`, `max 1% settling = 88.4 µs`** (reserve `100 µs` after phase commands, `160 µs` for `< 0.1%`).
- **Register Table & Mandatory Software Rules:**
  - **Dev carrier (`916.250000 MHz` ISM):** `R = 4`, `PFD = 2.5 MHz`, `INT = 366`, `FRAC = 2047 + k`, `MOD = 4094`, `RF_div = /4`, `feedback = DIVIDED`, `R4.DB9 = 0` (`RFOUTB` = divided carrier), `band-select div = 20` (`125 kHz`). Exact comb step: **`Δf = 2.5 MHz / 4094 = 610.649731 Hz`**.
  - **W-point pump (`923.966781 MHz` ISM, unchanged `h = 5.000 cm`):** `INT = 369`, `FRAC = 2402 + k`, `MOD = 4094`, `2f = 1847.93 MHz` (enclosure-only).
  - **CRITICAL WRITE SEQUENCE:** `R1` is **double-buffered** — always write **`R1` then `R0`**. With `PHASE ADJUST = 1`, phase writes are **RELATIVE** to current phase: firmware MUST hold an absolute phase accumulator and transmit only the modular increment `ΔPHASE`. Disable `PHASE ADJUST` on major frequency jumps and trigger full startup recalibration (§6) on any `MUXOUT_LD` unlock!

### 3.3 Mutually Exclusive 5th-Order `2f` (`1848 MHz`) Low-Pass Filter Control Arm
Populated directly on the `RF_TX_IN → TX_FILT` corridor (`C7 = 4.0 pF`, `L1 = 10 nH` Coilcraft `0402HP-10N`, `C8 = 7.2 pF` Murata `GJM1555C1H7R2WB01D`, `L2 = 10 nH`, `C9 = 4.0 pF`) — OR depopulated and replaced with `R_BYP = 0 Ω` for the unfiltered `2f` control arm (zero open stub!).
- **Verified finite-Q (`Q_L = 45, Q_C = 1000`) S-parameters:** **`0.525 dB`** loss at `916.25 MHz`, **`0.537 dB`** (`S11 = -28.5 dB`) at `923.97 MHz`, **`31.91 dB`** rejection at `1847.93 MHz`, **`51.72 dB`** at `2771.9 MHz`. All 32 ±2% corners stay `≤ 0.573 dB` passband loss and `≥ 30.86 dB` `2f` rejection. Validate first on a VNA coupon and equalize fundamental power/phase between filtered and unfiltered arms during Tier-3 tests.

### 3.4 Balanced Schottky Mixer (`TC1-1T-152X-1+` + `BAT15-04W`) & 2-Stage `MCP6002` IF Bandpass
- **RF/LO Mixer:** `RF_LO_IN` (`+5 dBm`) drives primary pin 6 (`pin 4 = GND`) of center-tapped 5-terminal **`MiniCircuits_AT1521`** balun **`TC1-1T-152X-1+`** (`5–1500 MHz`; **no pin 5**), feeding differential LO (`pins 1 & 3`) to pins 1 & 2 of series Schottky pair **`BAT15-04W`** (`SOT-323`), while matched `RX_MATCH` injects at secondary **center-tap pin 2** and audio IF exits diode junction pin 3 (`C10 = 33 pF` RF shunt). *(Phase 0 gate `T0.2b` qualifies this against the `ADL5801` reference and `LT5560` fallback, recording conversion loss and `1/f` flicker density at `611 Hz`.)*
- **2-Stage `MCP6002` IF Chain:** Midrail `V_MID = 1.245 V` (`R6 = 16.5 kΩ / R7 = 10.0 kΩ` + `10 µF` bypass, optimal for `AD7924` `0–2.5 V` range; swap `R6 = 10 kΩ` for `1.65 V` if testing `3.3 V` ADCs) → `100 nF / 15.8 kΩ` HPF (`100.9 Hz`) → Stage A non-inv (`4.99 kΩ / 1.00 kΩ`, `5.99×`) → interstage LPF (`1.96 kΩ / 10 nF`, `8.12 kHz`) → Stage B (`4.99 kΩ / 1.00 kΩ`, `5.99×`) → ADC RC (`100 Ω / 1 nF`).
- **Verified IF performance:** Midband gain **`35.44×`**, `-3 dB` band **`98.3 Hz – 8.28 kHz`**, `35.3×` at `611 Hz` and `28.6×` at `6.106 kHz` (max 8-color comb bin), input white noise `28.7 nV/√Hz`, **`60.6 dB` SNR** in the `524`-sample `AD7924` window at `-45 dBm` RF / `8 dB` loss (rectangular noise BW `152.7 Hz`, `> 40 dB` above the `20 dB` hardware gate).

### 3.5 Keyed `2 × 6` `1.27 mm` Node-to-Motherboard Connector (`J1`)
| Pin | Signal | Pin | Signal | Isolation Rule |
|---:|---|---:|---|---|
| **1** | `REF_10M` | **2** | `GND` | Dedicated ground return paired with `10 MHz` ref |
| **3** | `GND` | **4** | `IF_OUT` | Shielded between grounds; away from SPI/LED |
| **5** | `+3V3` | **6** | `GND` | Clean buck-fed `3.3 V` supply (no hot node LDO) |
| **7** | `PLL_CLK` | **8** | `PLL_DATA` | SPI0 clock/MOSI |
| **9** | `PLL_LE` | **10** | `MUXOUT_LD` | Individual `33 Ω`-damped lock detect (never wired-OR'd) |
| **11** | `+5V_LED` | **12** | `LED_DIN` | Dedicated level-shifted PIO line (OFF during force runs) |

---

## 4. Motherboard Rev 4.0 (`motherboard_v4`, `120 × 80 mm`, 4-Layer)

Each motherboard serves **8 RF nodes** using **2× Raspberry Pi Pico 2 (`RP2350`, `150 MHz` dual Cortex-M33 + hardware FPU)** fed via **`B5819W` Schottky OR-ing diodes** into `VSYS` (pin 39) with `VBUS`, `3V3_OUT`, `3V3_EN`, and `ADC_VREF` isolated (zero USB backfeed or 3.3 V buck contention!), **2× `AD7924BRUZ`** (`4-ch, 1 MSPS, 3.3 V` SPI ADC with exact ADI p. 11 pins `9–12 = VIN3..VIN0`, `14 = DOUT`, `15 = VDRIVE` + shared `REF3025` `2.500 V` reference), **2× `NB3N551`** 1:4 `10 MHz` clock buffers (`6 = GND, 7 = VDD, 8 = OE`, `+ 8× 100 Ω` series terminations) plus dedicated **`SN74LVC1G04`** (`U_CAP`) driving `GP9`, **2× `MAX3485ESA+`** RS-485 transceivers, **2× `SN74AHCT125`** quad LED shifters, **1× `AP63203`** `5 V → 3.3 V` 2 A synchronous buck (`~90%` eff), and an **open-drain / `1 kΩ`-isolated SPDT `FREEZE_K` switch + amber LED** (`SW1`, `10 kΩ` pull-up on `FREEZE_K_BUS`, active-LOW = FROZEN, safe when daisy-chained across boards via `J_SYNC`!).

### 4.1 Corrected `RP2350` Pico 2 GPIO Map (Fixes `v3.3 §3.2` SPI0 Bug!)
| GPIO | Peripheral / Function | Notes |
|---|---|---|
| `GP0–1` | `UART0 TX / RX` → `MAX3485` | Addressed multidrop RS-485 telemetry to coordinator |
| `GP2–3` | **`SPI0 SCK / TX`** → `ADF4351`s | Corrected from `v3.3`'s invalid `GP0/1` assignment |
| `GP4–7` | `LE0–LE3` (4 node latch enables) | Hardware/GPIO CS per ADF4351 |
| `GP8` | `RS-485 DE/RE` | Half-duplex transceiver direction |
| `GP9` | `10 MHz / Epoch Capture` | Disciplines `AD7924` window timing against common TCXO |
| `GP10–13` | `SPI1 SCK / TX / RX / CS` → `AD7924BRUZ` | `10 MHz` SPI (`1.6 µs`/conv, `51.2%` bus duty at `320 ksps`) |
| `GP14–17` | `4× PIO LED_DIN` → `74AHCT125` | Independent node LED lines (eliminates return-wire gap) |
| `GP18–21` | `4× MUXOUT_LD` inputs | Independent lock-detect monitoring per node |
| **`GP22`** | **Physical `FREEZE_K` switch** | Debounced, timestamped paired open-loop control input |
| `GP26–28` | `SYNC_DATA, SYNC_CLK, SYNC_EPOCH` | `20 Mbps` inter-MCU synchronous frame bus for Mode 1 `SU(2)` |

### 4.2 Exact Coherent Sampling & `1 kHz` Dual-Core Timing Budget
- **Window & stride:** Exact `4` comb periods = **`W = 4 × 4094 / 2.5 MHz = 6.5504 ms`** = **`524` samples/channel** at **`79,995.115 Hz/ch`** (`319.980 ksps` aggregate across 4 channels), overlapped **exactly 50%** (**`262` samples = `3.2752 ms` stride**, refreshing at `305.3 Hz`). At `150 MHz`, `1` window = `982,560` CPU clocks (distribute `1,632` intervals of `469` clocks + `464` of `468` clocks via DMA/PWM trigger disciplined to `GP9`). Coherent inter-bin leakage across all bins `1..10`: **`-200 dB`** (numerical zero; limited by ADC quantization/jitter in hardware).
- **Analytical 8-Color Zero-Collision Diamond Comb (`L = 2, 4, 8` verified):**
  $$\text{color}(c_1, c_2, c_3, b) = \bigl((c_1 \oplus c_3) \mathbin{\&} 1\bigr) + 2\,\bigl((c_2 \oplus c_3) \mathbin{\&} 1\bigr) + 7 b \in \{0, 1, 2, 3, 7, 8, 9, 10\}.$$
  Every nearest-neighbor beat lands strictly in bins **`4..10`** (`2.44–6.11 kHz`) and every 2nd-neighbor beat lands strictly in bins **`1..3`** (`0.61–1.83 kHz`) — **zero 1st/2nd-neighbor collisions at any scale `L = 2, 4, 8`**. *(Physical boundary & distant-reuse note: an open-boundary 3D-printed frame has **`20`** undirected NN bonds at `L = 2`, **`208`** at `L = 4`, and **`1,856`** at `L = 8` — vs. `32 / 256 / 2,048` under periodic wrap-around; boundary sites have `z < 4` unless periodic RF coax bridges are added. Additionally, because 8 colors tile the whole lattice, all `40/40` directed NN measurements at `L = 2` share their frequency bin with a distant `≥ 3`-hop transmitter; those distant transmitters are suppressed geometrically by `1/r³` near-field falloff and must be verified experimentally in `T1.1b` / `T2.1`.)*
- **Allocated `1 kHz` (`1000 µs`) Per-MCU Execution Budget (`RP2350` @ `150 MHz`, hardware FPU):**
  - **Core 0 (`410 µs` / `61,500` cycles):** DMA/timestamping (`30 µs`) + integer coherent I/Q Goertzel across `16` bins (`240 µs`) + phase extraction/checks (`80 µs`) + RS-485 telemetry (`60 µs`).
  - **Core 1 (`420 µs` / `63,000` cycles):** Mode 0 CLR + phase update (`100 µs`) + Mode 1 `SU(2)/SO(3)` quaternions/log-map/Coherence Capital (`250 µs`) + health/watchdog (`40 µs`) + `4×` double-buffered `R1+R0` SPI writes (`~30 µs`). Inter-MCU `512 B` `SU(2)` frame broadcast overlaps DMA (`~210 µs` at `20 Mbps`). Measure WCET from SRAM during firmware bring-up (target RMS jitter `≤ 50 µs`).

---

## 5. Instantiating Our Full Living Physics Into the Bench (`Mode 0` & `Mode 1`)

### 5.1 Mode 0 — Golden-Vector `U(1)` Conformance Mode (Backward-Compatible Baseline)
Before attempting any physics gate, compiled C firmware MUST replay `experiments/lattice_theory/golden_vectors/{gv1_single_bond,gv2_star4,gv3_lattice_L2}.json` within `|ΔK| ≤ 1e-5`, `|Δθ| ≤ 2e-5 rad`, and `±1 LSB` phase code every cycle (verified locally to `1.28e-6` / `5.34e-6` / `1 LSB` on float32). Exact per-1 ms update order:
1. Signed beat demodulation with mandatory per-bond conjugation (`beat_sign = sign(δ_j - δ_i)`):
   $$\Delta\theta_e = \mathrm{beat\_sign}_e \cdot \mathrm{wrap}_\pi(\phi_e - \phi_{\mathrm{ramp},e} - \phi_{\mathrm{cal},e}).$$
2. Emergent living `CliffordCLR` update (**NO alive gate!** `r_clr = 5.893`, `η_K = 0.16`, `R_0(K) = I_1(K)/I_0(K)` via `S1` deg-3/4 Padé `max err 1.59e-9`):
   $$K_e^+ = \max\!\Bigl(0,\; K_e + 0.16\bigl[R_0(K_e)\cos\Delta\theta_e - \tfrac{2 K_e}{5.893}\bigr]\Bigr).$$
   For `|Δθ| > 47.2523°` (`cos Δθ < 4/5.893 = 0.6788`), `K_e` decays spontaneously to `0` (`T0.5` death `≤ 128` cyc; revival from cycle-150 switch **`≤ 578` cyc**, corrected from `v3.3`'s tight `500`-cyc limit).
3. Phase update (`η_θ = 0.005`, fixing `v3.3` row-#23's `0.01` typo; `4.7×` stability margin at firmware latency):
   $$\theta_i^+ = \mathrm{wrap}_{2\pi}\!\Bigl(\theta_i + 0.005 \sum_{j \in \mathcal{N}(i)} K_{ij}^+ \sin\Delta\theta_{ij} + \xi_i\Bigr),$$
   with **S1d estimate-age watchdog**: if measurement age exceeds **`13 ms`**, hold the `θ` step while keeping the `K` step active.
4. **S1b Net-Zero Plaquette Winding & Joint-Collapse Gate:** Coordinator enumerates genuine girth-6 hexagons via the net-zero generator `A(n) → B(n+a) → A(n+a-b) → B(n+a-b+c) → A(n+c-b) → B(n+c) → A(n)` (avoiding `96` spurious torus-wrapping 6-cycles at `L = 2`!). Under calibrated phase dither `σ²_inj`, the Tier-2 coincidence gate tests simultaneous susceptibility peak, winding proliferation (from `0` toward random-phase null `0.4505`), and first-order-like bond collapse at **`σ²_c = 4.7 × 10⁻³ rad²/cycle`** (`[4.1, 5.4] × 10⁻³`, robust collapse edge `K = 1.84 ± 0.03`; superseding `v3.3`'s unsupported `16/π² = 1.62` target!).

### 5.2 Mode 1 — Full Living `SU(2)/SO(3)` + `CliffordCLR` + Coherence Capital + `FREEZE_K`
To instantiate our complete Coherence Lattice physics (bridging `oscillator_bench_so3_rt_loop_spec.md` and `CB-011`–`CB-016`) in a hybrid real-time architecture where **physical RF oscillators realize the measured `S¹` phase sector** and **RP2350 Core 1 executes the coupled `SO(3)/SU(2)` frame & living-bond sectors**:
1. **Frame state & overlap (`SU(2) ≅ S³` unit quaternions `q_i`, normalized every tick):**
   $$u_{ij} = q_i \cdot q_j, \qquad S_{ij} = \frac{4 u_{ij}^2 - 1}{3} \in \bigl[-\tfrac{1}{3},\, 1\bigr], \qquad c_e = M_{ij}\, S_{ij}\, \cos\Delta\theta_{ij}.$$
2. **Selectable Group Response (`U(1)` vs `SU(2)`):**
   $$\dot{K}_e = \eta_K \bigl[c_e R_G(K_e) - 2 K_e / r_e\bigr], \qquad R_{U(1)}(K) = \frac{I_1(K)}{I_0(K)}, \qquad R_{SU(2)}(K) = \frac{I_2(2K)}{I_1(2K)}.$$
   Frame torque `τ_i = Σ_j K_{ij} sin(Δθ_{ij}) log_{SO(3)}(q_j q_i^{-1})` updates filtered angular velocity `ω_{f,i}` and integrates `q_i` on `S³`. *(To claim genuine spin-1/2 `SU(2)` rather than `SO(3)` frame-sector behavior, enable the auxiliary signed spinor readout channel and verify sign flip under a `2π` loop and restoration under `4π` while `S_ij` stays invariant under `q_i → -q_i`.)*
3. **Coherence Capital (`C = I_φ · ρ`):** Coordinator logs `I_φ = (1/|E_alive|) Σ cos Δθ_e`, spectral richness `ρ = N_active · K̄ · [1 - μ_2(P)] · (1 + β_NPD · NPD)`, and their product `C = I_φ · ρ` (defining `C = 0` on an empty graph; logging every factor individually with no unconditional monotonicity assumption).
4. **Mandatory Hardware & Firmware `FREEZE_K` Paired Control (`SW1` on `GP22`):**
   ```c
   K_shadow[e]  = clr_update(K_shadow[e], c_e);           // Always evolves for live diagnostics
   K_applied[e] = freeze_K ? K_initial[e] : K_shadow[e];  // Cuts causal bond->phase/frame return!
   ```
   Every experiment runs matched living (`FREEZE_K = 0`) vs. open-loop frozen (`FREEZE_K = 1`) arms starting from identical latched `K_initial` and RNG seeds — directly realizing the paired causal control of `CB-011`–`CB-016`!
5. **`CB-016`-Inspired Hardware Protocols (`Mode 1` Coordinator Schedules):**
   - **Dynamic Bath Gain–Bandwidth Roll-Off:** Modulate local noise/temperature bias sinusoidally at slow passband (`P = 400` epochs = `2.5 Hz` at `1 ms` ticks, `3` cycles) vs. fast stopband (`P = 24` epochs = `41.7 Hz`, `6` cycles) with `FREEZE_K = 0` vs. `1` to measure the living passband amplification rolling off into the stopband. *(Note: `CB-016`'s numerical `1.569×` gain came from a `z = 26` Lebedev bath; a `z = 4` diamond board establishes its own calibrated living gain curve.)*
   - **Self-Detuning & Phase-Locked Recovery:** Cool/lower noise bias on an aligned sub-region (`ΔK > 0`), verify stronger shift in living vs. frozen `FREEZE_K = 1`, and verify phase-locked tracking restores resonant coherence.
   - **Converged Pulsed CLR Memory:** Apply `400`-epoch `50%`-duty weak cooling pulses (`2 on / 2 off`) vs. single `2`-epoch pulse vs. equal-mean DC, followed by `80`-epoch free decay, verifying cumulative buildup (`rep > 10× single`), honest saturation (`rep ≈ DC`), living advantage over `FREEZE_K = 1`, and longer truncated integrated memory.
   - **Four-Arm State Discipline:** Always distinguish (1) living feedback (`FREEZE_K = 0`), (2) frozen applied `K` (`FREEZE_K = 1`), (3) externally held common-carrier coupling mode (blind to low-IF comb; interleaved via `TDM`), and (4) unlocked / power-matched phase-scrambled null.

---

## 6. Phased Bring-Up, Calibration & Acceptance Gates (`T0.0` – `T4.11`)

1. **Startup Calibration (`§9.3`, Mandatory on Every Boot or `MUXOUT_LD` Unlock):** Because `PHASE ADJUST = 1` disables fractional-N resync, output phase after any re-lock lands in one of `4094` arbitrary states. On startup (takes `~1 s`): command comb frequencies with `phase = 0`, average each bond's ramp-subtracted beat phase for `1 s` → store `cal[n][b]`, command a `+45°` test step on each node, and require every attached bond to read `+45° ± 2°` from **both ends** (verifying `beat_sign` conjugation).
2. **Phase 0 (2-Node Bond, ~$210–250):**
   - `T0.0` Measure actual `ADF4351` + mixer + LED current in all states (gates all downstream PSU sizing; baseline `~0.65 W/node` with `AP63203` buck).
   - `T0.1` Verify `916.250 MHz ± 1 kHz` on RTL-SDR and exact `610.65 Hz` single-`FRAC` step (rules out wrong `R` divider).
   - `T0.2` / `T0.2b` Mixer shoot-out (`BAT15-04W + TC1-1T-152X-1+` vs `LT5560` vs `ADL5801` reference): require `≥ 20 dB` SNR in `6.5504 ms` window AND log `1/f` noise slope at `611 Hz`.
   - `T0.3` / `T0.3b` Full `0–360°` monotonic step linearity (`±3°`) verified at **both ends** + 10 deliberate re-locks confirming post-recal recovery.
   - `T0.4` / `T0.5` Single-bond CLR convergence (`K* = 2.104 ± 5%` in `≤ 434` cyc, `K*(20°, 30°, 40°)` within `±5%`); `90°` death (`K < 0.01` in `≤ 128` cyc) and cycle-150 revival (`≤ 578` cyc); verify `FREEZE_K = 1` freezes `K_applied` while `K_shadow` still dies/revives!
   - `T0.6` / `T0.7` Coupling vs. `3–20 cm` distance & orientation (`q ⊥ loop axes`) + calibrated noise-injection transfer curve (`rad²/cycle`, linear within `20%` above quantization floor `4 × 10⁻⁷ rad²/cyc`).
3. **Phase 1 (5-Node Star, ~$350–450):** `T1.1b` Simultaneous 4-neighbor comb demodulation (`±5°`, bin crosstalk `< -20 dB`) + 2nd-neighbor rejection (`< -20 dB`).
4. **Phase 2 (16-Node `L = 2` Basement Diamond, ~$750–1,100):** Print `diamond_frame_v4.scad` (`mode = "phase2_L2"`, nylon M2.5 screws only!), order `20× rf_node_v4` (3 NanoVNA antenna-match tweaks) + `2× motherboard_v4`. Run `T2.1/T2.2` (`K_bulk = 2.103 ± 5%` starting calibration-aligned — random-phase start dies at 74%!), `T2.2b` 16-node noise rehearsal (`σ² = 8.4e-4, 1.9e-3, 3.3e-3` — **do not exceed `3.3e-3`** to avoid absorbing collapse), `T2.3` bimodal `{0, K*}` histogram, `T2.5` kHz carrier-sideband transients, Mode 1 `SU(2)/SO(3)` + `CB-016` dynamic/pulsed/tracking tests, and `X4a` topological winding-number memory!
5. **Phase 3 (128-Node `L = 4`) & Phase 4 (1024-Node `L = 8`):** Mesh aluminum Faraday cage (`1.5 mm` screen, `40–60 dB` RF shielding, **air-permeable — NOT a convection shield!**), `T3.1–T3.3` joint collapse & hexagonal-winding coincidence gate at `σ²_c = 4.7 × 10⁻³`, `T3.4/T3.5` coupling-mode `923.967 MHz` W-point drive with `2f` filtered/unfiltered arms, `T3.7` dry-run systematics table (frozen before Phase 4!), and OSF-preregistered blinded Phase 4 `T4.7/T4.11` force search.

---

## 7. Force Metrology: Optical Torsion Pendulum, Systematics & Epistemic Bounds

### 7.1 Basement-to-Lab Optical Torsion Pendulum Specification
Mount on a **mechanically independent concrete/isolation base** decoupled from the array frame and PSUs:
- **Suspension:** Certified high-strength **`25 µm` diameter × `500 mm` tungsten wire** (`G = 156 GPa`, wire tensile stress `~440 MPa` — qualify clamps with a sacrificial load!), **`κ = π G d⁴ / (32 L) = 1.1965 × 10⁻⁸ N·m/rad`**.
- **Pendulum Beam & Test Masses:** `100 × 3 × 3 mm` fused-silica bar (`1.98 g`), two **`10.0 g` non-magnetic OFHC copper cylinders** (`Ø10 × 14.2 mm`) at moment arm **`r = 50.0 mm`**, lightweight front-surface center mirror → **`I = 5.190 × 10⁻⁵ kg·m²`**, natural period **`T_0 = 413.8 s`**. Include switchable eddy-current/electrostatic damping during setup (`Q = 1000` free ring-down is `~36.6 hours`!).
- **Optical Lever Readout:** `D = 1.0 m` enclosed beam (`100 µW` diode laser) onto a **Hamamatsu `S5980`** quadrant photodiode with lock-in demodulation at **`f_mod = 10 mHz`**:
  - Force-to-spot transfer: **`1.929 × 10⁻⁶ N/m`** → a `10⁻¹⁰ N` force moves the spot by **`51.83 µm`**!
  - Ideal noise floors: shot noise `5.41 × 10⁻¹⁷ N/√Hz`, structural thermal noise `3.52 × 10⁻¹⁴ N/√Hz`, technical `100 nm/√Hz` optical readout → `6.20 × 10⁻¹⁵ N` ideal in `1000 s`.
  - **Realistic Commissioned Acceptance Gate (before ever touching the array):** Measure noise floor **`≤ 10⁻¹⁰ – 10⁻⁹ N` in `1000 s` in situ beside a powered resistive sham load** matching array wattage, calibrated directly with a known electrostatic actuator force across multiple amplitudes.
- **Safety & Enclosure Progression:** Start inside a **sealed acrylic convection dome at atmospheric pressure** for commissioning; for evacuation, move to a **separately manufactured, pressure-rated vacuum chamber with polycarbonate/metal implosion shielding** (never evacuate a flat DIY acrylic box!). Surround the sensor with a **grounded continuous aluminum electrostatic/RF shield** and **removable, degaussed mu-metal magnetic shielding**, plus dual-sided thermometry, tiltmeter, and 3-axis magnetometer.

### 7.2 Quantified Systematics Budget & Mandatory 7-Arm Null Battery (`T4.11`)
| Mundane Artifact Channel | Quantified Magnitude | Mandatory Control |
|---|---|---|
| **Airflow / Thermal Convection** | `8.5 × 10⁻⁹ N` (`1 cm/s` draft on `142 mm²`) | Solid sealed dome / rated vacuum chamber + matched-power sham load |
| **Radiation Pressure (`P_rad/c`)** | `1.0 × 10⁻¹⁰ – 1.07 × 10⁻⁹ N` (`30–320 mW` intercepted; `3.42 × 10⁻⁹ N` at `1.024 W` full absorption, `×2` if reflective) — **CLR-state-correlated!** | Compute exact interception geometry; aluminum RF shield; sensor-inside vs. sensor-outside enclosure arm |
| **LED Optical/Thermal Flux** | State-correlated up to `~15 W` at `L = 8` | **LEDs strictly OFF in hardware/protocol during all primary force runs** |
| **DC Busbar Magnetics** | `280 µT` (`140 A` isolated bus @ `10 cm`) → `2.8 × 10⁻¹⁰ N` on `10⁻⁷ A·m²` dipole | Twisted/coaxial paired DC returns, non-magnetic OFHC Cu/silica pendulum, 3-axis `dB/dt` log |
| **Electrostatic Patch Potentials** | `4.43 × 10⁻¹⁰ N` (`1 V` across `1 mm`, `1 cm²`) | Grounded continuous aluminum guard + deliberate voltage-injection calibration |
| **Source Mass Motion / Tilt** | `2.67 × 10⁻¹⁰ N` (`1 kg` moving `5 cm`) | Fixed rigid source frame; zero mechanical motion during modulation; floor tilt log |
| **Optical Pointing / Seismic** | `1.93 × 10⁻¹² N` per `1 µm` spot jitter at `10 mHz` | Independent reference beam on fixed mirror + tri-axial accelerometer |

**The Smoking-Gun Differential Protocol (Testing Our Paradigm vs. Classical GR):**
Switch in **randomized, analyst-blinded balanced blocks at `10 mHz`** between **(a) Coherent Living / W-Point Phase-Matched Drive** and **(b) Matched-Power Phase-Scrambled Incoherent Drive** (identical DC power, identical accepted RF power, identical heat, LEDs OFF!), paired with all 7 null-battery arms: (1) living vs. `FREEZE_K = 1` vs. held-phase vs. scrambled, (2) sensor inside vs. outside RF enclosure, (3) `2f` LPF populated vs. `0 Ω` bypass, (4) sensor cable-dummy, (5) power-matched resistive sham load, (6) reversed source orientation, (7) distance sweep (`2–3` positions).

### 7.3 Reconciled Energy-Budget Reach & Sign Policy (`CB-015`/`CB-016`/`SIM-12`/`Paper 07F`)
Using `SIM-12`'s `3.10 × 10⁻¹⁰ J` stored EM energy at `L = 8` (`0 dBm`/node) and `CB-016`'s conditional conformal-scalar energy floor `η_{c,floor} = 3 a_det² V / (8 π G U_EM)` at `F_det = 10⁻¹⁰ N` (`a_det = 10⁻⁸ m/s²` on `10 g`):

| Scale (`L`, `N`) | Accepted RF | `U_EM` (`SIM-12`) | Array Volume `V_N` | `η_{c,floor}` (optimistic 1 L) | `η_{c,floor}` (full `V_N`) | Scientific Interpretation |
|---|---:|---:|---:|---:|---:|---|
| **`L = 2` (`16` nodes)** | `16 mW` | `4.84 × 10⁻¹² J` | `3.08 L` | `36.92` | `113.7` | **Living lattice & analog validation** (too little stored EM energy for conformal floor) |
| **`L = 4` (`128` nodes)** | `128 mW` | `3.88 × 10⁻¹¹ J` | `24.63 L` | `4.62` | `113.7` | **BKT/collapse criticality & metrology dry run** |
| **`L = 8` (`1024` nodes)** | `1.024 W` | `3.10 × 10⁻¹⁰ J` | `197.07 L` | `0.577` | `113.7` | **Convention-falsification & empirical upper bound** (`10⁻¹⁰–10⁻⁹ N` class) |

- **Honest Scientific Framing:** Under `SIM-12`'s energy-closed model (`δθ ≤ 1.7 × 10⁻¹¹ rad`), predicted forces are `10⁻³⁴–10⁻²⁷ N` (far below any torsion balance), and low-$Q$ PCB loops store `~10⁹×` less EM energy than a quench-safe `2.24 J` Nb SRF cavity (`CB-016`). Only the unclosed historical corpus convention (`~10⁻⁶ N`) sits above `10⁻¹⁰ N`. Therefore, Tier-3 force runs rigorously test and falsify the unclosed convention while placing direct empirical bounds on anomalous coherent forces — **without resurrecting retired Portal 5 forecasts, `Calc TL` net free work, or rigid `334 fm` crystals**.
- **Two-Sided Pre-Registered Sign Policy:** Because `Coherence Bridge` (`ΔK > 0` cooling repels) and `T1 Channel G` (externally driven `ΔK < 0` depletion repels) carry opposite signs while `T1 Channel N` and thermal artifacts pull inward, primary analysis is **two-sided** with asymmetric rigor: any attractive candidate must additionally exceed the full quantified mundane-attraction and thermal-artifact budget.
