# Corpus energy and thermodynamics: "coupled oscillators use less energy together"

Worker report, 2026-11-11. Read only. No organism dynamics were run. Nothing under `foundation-runs/d1235` was opened.
No literature search: where a physics fact comes from my own memory and not from a file or a derivation here, it is
marked "(from memory; literature not searched)".

- Parent corpus: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` (below: `CL/`)
- Lean worktree: `/Users/parzival/workspace/foundation-lean-integrate2` at `08f40be69` (below: `F/`). I did not
  rebuild it. Every Lean file cited is imported by `F/Foundation.lean` and has an `.olean` in `.lake/build`.
- Closed-form checks: `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_energy_thermo/checks.py`,
  output in `.../corpus_energy_thermo/checks_output.txt`. The script runs quadratures and algebra only, in under 10 s.

Labels: PROVED (kernel-checked Lean, or a short exact derivation written out here), MEASURED (data present),
DERIVED (informal derivation), ASSERTED (stated with no derivation or data), WRONG, NOT FOUND.

---

## 0. Findings

1. **NOT FOUND: the literal claim.** No corpus file says that two coupled oscillators use less energy than they need
   apart. The closest statement is `CL/papers/opus_45/coherence_energy_matter.md:519`: "A system with $n$ independent
   modes at frequency $\omega$ has $E = n\hbar\omega$. A single PLM involving $n$ oscillators has $E = \hbar\omega$."
   It is a reading of an energy postulate. The same file flags the problem at line 480. The canon later replaced it
   (`.../canon/v4_2026-02-14/02_coherence_energy_matter_pure_math.md:625-635`, "Energy additivity is mode-level, not
   node-count-level"). As physics it is **WRONG**: energy counts quanta in each mode, and at equal quanta coupling
   only shifts the mode frequencies.
2. **Which quantity falls, in closed form (PROVED here, simple models).**
   - Binding: the energy and free energy of a coupled pair are lower than apart. Forming the bond releases heat once.
     Keeping a bound pair at equilibrium costs nothing. True even for zero-point energy (the London mechanism).
   - Running cost, overdamped rotors at fixed torques: locking cuts total dissipation by exactly γ(ω1−ω2)²/2 (N·Var ω
     for N units). The saving is zero for identical units. Dissipation never falls below the cost of the pair's
     common motion. The slower unit draws more power after locking than it did alone.
   - Local damping at fixed amplitude: in-phase locking changes nothing, and anti-phase locking costs more.
   - Shared loss channel: in-phase locking multiplies the loss N-fold (∝ N²R²), and anti-phase cancels it.
3. **PROVED in Lean: coupling lowers entropy, sends out heat, and costs no work at equilibrium. No Lean file says that
   locked oscillators run cheaper.** `FiniteNudge` (`entropy_scaling_nonpos`, `entropy_path_hasDerivAt`) and the
   header of `ThermalJointCoherenceAscent` ("relaxation Lyapunov function", "ASCENT IS NOT SURVIVAL") say this.
   `StationaryCirculation` proves that a held current costs entropy at a rate of at least J²/s.
   `SelfWritingRing` proves that the state with the most capital is the crystal, whose flow power is zero.
4. **The corpus contradicts itself.** One strand says coherence is "energetically efficient"
   (`CL/papers/the_loom_papers/BOOK_II_THE_SCIENCE/03_the_coherence_theorem.md:40`). Another says that "intelligence
   requires energy - it's literally fighting entropy" (`CL/papers/current/coherence_and_thermodynamic_laws.md:180`).
   Neither strand measures anything. Several thermodynamic statements in that second strand are **WRONG** (section 4).
5. **The "drive" documents** (section 5):
   - `DRIVE_SYSTEM.md` is an engineering derivation of the internal drive of the L1 lattice. Its theorems are marked
     "[NEW DERIVATION — to be reviewed]". Its main support is one A/B run per arm after a metric change.
   - The cosmic drive ("coherence ascent opposes entropy") is ASSERTED or circular wherever I found it (the canon's
     Theorem 7.1 assumes the ascent). Its quantity, composite C, was retired on 2026-11-11.
   - Lean proves the opposite of a passive counter-arrow: negentropy-type capital cannot rise without supplied work or
     information (given a calibration premise).

---

## 1. Where the claim comes from

### 1.1 Search

I ran grep over `CL/papers`, `CL/journal`, `CL/docs`, `CL/research`, `CL/bibliography.md`, `CL/full_manuscript.md`,
`CL/the_loom_papers_combined.md`, the chat logs in `CL/papers/chat_insights/` and (for the last pass) all `.md`,
`.tex` and `.txt` under `CL/`. Worktree and foundation copies were left out. Terms: "less energy", "lower energy",
"energy efficien", "more efficient", "need/require/use less", "than … separately/apart/alone/individually",
"least energy", "metabolic", "synchron* … energy/power/dissipation", "binding energy", "negentropy",
"against entropy", "counter-arrow", "organizing drive", "teleolog", "Huygens", "firefl", "collective mode",
"energy is shared".

**Result: NOT FOUND.** No file states the claim in the owner's form. The statements below are its nearest ancestors.
PDFs, the uploaded external "Syntonic" documents and chats outside the repository were not searched.

### 1.2 Lineage (first-commit dates from `git log --follow`; actual authoring may be earlier)

| First commit | Path:line | Exact words | Kind |
|---|---|---|---|
| 2025-10-31 to 11-12 (chat) | `CL/papers/chat_insights/original_lattice_chat.md:8439` | "(Syntonic networks emphasize time‑domain robustness and lower energy per unit coherence.)" | ASSERTED. Points to an uploaded external document. The only syntonic file in the corpus (`CL/experiments/notes/syntonic IP.md`) does not say this. |
| same chat | `.../original_lattice_chat.md:8901` | "Plateau-lock: PAS jumps to τ+ϵ and stays flat → highly energy-efficient coherence." | ASSERTED |
| same chat | `.../original_lattice_chat.md:27211` | "Energetic: A lawful system minimizes decoherence entropy per unit energy. It keeps coupling energy distributed so that oscillators remain phase-locked but flexible." | ASSERTED |
| 2025-10-28 | `CL/papers/core/coherence-lattice.md:120` | "**H5 (Energy Efficiency):** Oscillator/LSM substrates achieve **higher PAS‑per‑Watt** and faster recovery κ than transformers at similar utility. (Oscillator literature suggests time‑domain efficiency.)" | Hypothesis (hardware). No PAS-per-Watt data found anywhere in `CL/` (grep for "PAS-per-Watt", "per Joule", "CI/J" finds plans and roadmaps only). |
| 2025-10-28 | `CL/papers/core/coherence-lattice.md:250-257` (A7) | "Entropy tracks inefficiency—the portion of energy or computation that fails to enter lawful coherence … test the empirical prediction that, under legal operation, coherence ascent reduces inefficiency: corr_W(I(t), −Ṡ_sys(t)) > 0. We make no claim of a fixed functional relation between I and S." | Empirical prediction, honestly scoped. No measurement found. |
| 2025-11-09 | `CL/papers/the_loom_papers/BOOK_II_THE_SCIENCE/03_the_coherence_theorem.md:40` (also `CL/full_manuscript.md:703`) | "An incoherent system (low `PAS`) is information-rich but energetically inefficient; it dissipates energy chaotically. A highly coherent system (high `PAS`) is energetically efficient but can be information-poor if it is too rigid (low `ρ_coupling`)." | ASSERTED. **This is the closest general form of "coherent patterns are more energy efficient".** |
| 2025-11-09 | same file `:48` | "**In Physics:** It provides a directional arrow for the evolution of complex systems, complementing the non-directional laws of thermodynamics." | WRONG premise: the second law is directional. |
| 2025-12-03 | `CL/papers/opus_45/coherence_energy_matter.md:355-365` | Postulate E: "$E = \hbar\cdot\omega_{eff}$", ω_eff the amplitude-weighted mean phase rate. "It is not derived from the axioms—it is an additional postulate." | Postulate (honestly labelled) |
| 2025-12-03 | same file `:465-480` | Theorem 7.1 claims "$E_n = n\hbar\omega$ … matches the quantum harmonic oscillator spectrum", then "Wait—this gives $E=\hbar\omega$ regardless of $n$. That's not right for the harmonic oscillator." | Self-contradicting, flagged in the text |
| 2025-12-03 | same file `:507-521` | "For multiple phase-locked oscillators … Independent quanta (energy adds: $E=n\hbar\omega$) [or] One collective mode (energy is shared: $E=\hbar\omega$ regardless of $n$). The coherence framework suggests the second interpretation … A single PLM involving $n$ oscillators has $E = \hbar\omega$." | **Closest literal ancestor of the owner's claim.** A chosen interpretation, not a derivation. |
| 2025-12-03 | same file `:1167-1193` (Theorem 18.1, covalent bond) | "This is minimized when θ_A = θ_B (in-phase, bonding) or when θ_A = θ_B + π (anti-phase, antibonding). The in-phase configuration has lower energy … Coherence increases, energy decreases—bonding is favorable." | Binding energy. See verdict S2. |
| 2025-12-10 | `CL/papers/opus_45/thermodynamic_theory_of_mind.md:43-46` | "High coherence = low energy … Therefore: **ΔI_H ≥ 0 implies the system always moves toward lower energy states.**" | DERIVED only for a gradient flow (see S5) |
| 2025-12-10 | same file `:179`, `:182` | "Communicate through resonance (energy-efficient)"; "Every biological neural network is oscillatory because that's the physics that minimizes energy while maximizing information capacity." | ASSERTED |
| 2025-12-10 | same file `:267`, `:274` | "Grammatical sentences will require less metabolic energy than scrambled"; "Oscillator-based systems will be 100-1000x more energy efficient" | Predictions. Not measured (none found). |

### 1.3 Two strands that disagree

- **Coherence saves energy:** Loom Papers 03:40, `thermodynamic_theory_of_mind.md`, chat 8439/8901, H5.
- **Coherence costs energy:** `CL/papers/current/coherence_and_thermodynamic_laws.md:180` ("This is why intelligence
  requires energy - it's literally fighting entropy!"), `CL/papers/current/entropy_coherence_duality.md:141` ("This is
  why thinking heats your brain"), and `CL/papers/current/lattice_theory/entropy_coherence_rigorous.md:213-217`
  ("Power ≥ T·dS_E/dt … minimum metabolic requirement").

Both strands are dated December 2025 and neither cites the other. Section 2 shows that each is right for a different
quantity and wrong as a general statement.

### 1.4 Corrections the corpus already made

| Path:line | What it corrects |
|---|---|
| `CL/papers/current/lattice_theory/canon/v4_2026-02-14/02_coherence_energy_matter_pure_math.md:625-635` | Replaces Postulate E's node-count reading: "`E_phys = hbar sum_m n_m Omega_m`" … "Energy additivity is mode-level, not node-count-level by default. No theorem claims otherwise in this draft." This retires the "one PLM of n oscillators has E = ħω" line. |
| `CL/journal/theory/2026-02-12-cem-canon-audit.md:59` | Postulate E is "**POSTULATED** — external calibration constant". |
| `CL/papers/current/lattice_theory/geometry_selection_theorem.md:131-147` | "A natural first guess is that the lattice minimizes energy. This is **wrong**." Energy prefers the triangle lattice (z=6), not the selected honeycomb. |
| `.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:582-612` | Theorem 6.2: under pure gradient descent, trajectories go to full sync (I_phase=1, NPD=0) and leave the band. Corollary 6.3: a novelty drive is needed. So in the canon itself, the minimum-energy state is the dead, fully synchronized one. |
| `.../canon/v4_2026-02-14/18_entropy_bridge_theorem.md:648-664` | Replaces the Dec 2025 "duality" with a Gibbs identity, dS_G = −β\|E\| dC (equilibrium family). |

---

## 2. Physics in closed form: which quantity falls and which does not

Each model below is written out exactly. The numbers come from `checks.py` (friction γ = 1, k_B = 1).

### 2.1 Two overdamped rotors at fixed torques (the Kuramoto/Adler pair read mechanically)

**Model.** θ̇₁ = ω₁ + K sin(θ₂−θ₁), θ̇₂ = ω₂ + K sin(θ₁−θ₂). Each rotor feels a constant torque γω_i and friction
γθ̇_i, and the pair shares the potential U = −K cos(θ₁−θ₂). A current-biased RSJ Josephson junction is the textbook
instance of one such rotor (from memory; literature not searched).

**Exact identities (PROVED here).**
- The coupling forces are equal and opposite, so θ̇₁+θ̇₂ = ω₁+ω₂ =: S at every instant.
- With ψ = θ₁−θ₂: ψ̇ = Δω − 2K sin ψ.
- Dissipated power: P = γ(θ̇₁²+θ̇₂²) = γ(S² + ψ̇²)/2.
- Power drawn from the torques: γ(ω₁θ̇₁+ω₂θ̇₂) = γ(S² + Δω ψ̇)/2. Time-averaged, the two are equal, because
  ⟨ψ̇ sin ψ⟩ = ⟨d(−cos ψ)/dt⟩ = 0.

| Regime | Mean power | Saving relative to apart |
|---|---|---|
| Apart (K = 0) | γ(ω₁²+ω₂²) | 0 |
| Slipping, \|Δω\| > 2K | γ[S²/2 + Δω·Ω_b/2], with Ω_b = √(Δω²−4K²) the slip frequency | γΔω(Δω−Ω_b)/2 |
| Locked, \|Δω\| ≤ 2K | γS²/2 = γ(ω₁+ω₂)²/2 | **γ(ω₁−ω₂)²/2** |

More facts about the same pair:
- **Identical units (Δω = 0) save nothing:** P_lock = P_apart.
- **Per unit at lock** (common rate Ω = S/2): unit i draws γω_iΩ. The faster unit draws less than it did alone and the
  slower unit draws more. For ω = (1.2, 0.8): alone 1.44 and 0.64; locked 1.2 and 0.8 (total 2.08 → 2.00). The locked
  total, 2.00, is more than either unit draws alone.
- **N units, symmetric coupling:** Σθ̇_i = Σω_i is conserved, so P = Nω̄² + Σ(θ̇_i−ω̄)². Full lock removes the variance
  term: the saving is γN·Var(ω). Check: N = 4 gives 4.26 → 4.00. In general the saving is the convexity (Jensen) gap of
  a loss that is convex in frequency, taken over the spread of natural frequencies.
- **Binding energy:** at lock, U* = −√(K²−Δω²/4). While slipping its time average is **exactly zero**, because
  ∫cos ψ/ψ̇ dψ is a total derivative. Quadrature gives 0.000000.

| Case (`checks_output.txt`, section A) | Mode | P | P_apart | Common-mode floor | Saving |
|---|---|---|---|---|---|
| ω=(1,1), K=0.5 | locked | 2.000 | 2.000 | 2.000 | 0.000 |
| ω=(1.2,0.8), K=0.5 | locked | 2.000 | 2.080 | 2.000 | 0.080 |
| ω=(1.2,0.8), K=0.15 | slipping | 2.0529 (closed form 2.0529) | 2.080 | 2.000 | 0.0271 |
| ω=(2,0), K=0.9 | slipping | 2.8718 | 4.000 | 2.000 | 1.128 |

**With noise at temperature T** (each phase gets noise √(2T)). The mean of θ̇₁+θ̇₂ is still S. In the stationary state
all power drawn leaves as heat, so the entropy production rate is (S²/2 + Δω·v/2)/T, where v is the mean slip rate.
The part that coupling changes is **Δω·v/(2T)**. I computed v from the Stratonovich tilted-washboard formula by grid
quadrature. The grid error is about 0.4%: at K = 0 it gives v = 0.3983 against the exact 0.4.

| Δω, K, T | v | Excess entropy production Δω·v/(2T) |
|---|---|---|
| 0.4, 0, 0.1 | 0.398 (exact 0.4) | 0.797 |
| 0.4, 0.15, 0.1 | 0.311 | 0.623 |
| 0.4, 0.5, 0.1 | 0.009 | 0.018 |
| 0.4, 0.5, 0.5 | 0.264 | 0.105 |

**What this establishes.** In this model, coupling and locking lower the running cost by removing the cost of the
units' disagreement (their relative current). The common motion is still paid in full.

Two caveats:
- The phase-reduced Kuramoto model of a limit-cycle oscillator is not a mechanical rotor. Its real power budget sits
  in its amplitude dynamics. The Lean file `StuartLandauNoPotential.oneSiteRotation_no_scalarPotential` proves that
  rotation has no scalar potential, so there is no single "energy" a rotating unit minimizes.
- The torque/friction reading is one realization, not the general case.

### 2.2 Two linear oscillators, each with its own damping, coupled by a spring κ(x₁−x₂)²/2

Both are held at amplitude A, with m = ω₀ = A = 1, γ = 0.1, κ = 0.3 (`checks_output.txt` section B):

| State | Frequency | Stored energy | Dissipated power |
|---|---|---|---|
| Uncoupled | 1.000 | 1.000 | 0.100 |
| In-phase lock | 1.000 | 1.000 | 0.100 |
| Anti-phase lock | 1.265 | 1.600 | 0.160 |

Loss here depends only on each unit's own velocity. **In-phase locking saves nothing, and anti-phase locking costs
more.**

### 2.3 A shared loss channel (common load, or radiation into one mode)

Loss ∝ |Σ_j a e^{iθ_j}|² = N²R²a². Exact values:
- random phases: N on average (checked: 2.000 for N=2, 9.977 against 10 by sampling);
- in phase: N²;
- anti-phase or splay: 0.

**Here in-phase synchrony raises the loss N-fold over incoherent units.** This is superradiance, after Dicke (from
memory; literature not searched). The corpus's own founding image, Huygens' clocks "swinging in perfect anti-phase"
(`CL/papers/current/THE_LIVING_MIND_A_TREATISE_2026-07-07.md:16-20`), is the configuration that cancels the shared
channel. In-phase locking through the same beam would load it most. That anti-phase is selected *because* it minimizes
beam motion is my reading from memory; literature not searched.

### 2.4 Thermal pair at equilibrium, H = −K cos(θ₁−θ₂)

Z = (2π)² I₀(βK). Coupled minus uncoupled, exactly:
- ΔF/T = −ln I₀(βK) < 0;
- ⟨U⟩ = −K I₁/I₀ < 0;
- ΔS = ln I₀ − βK I₁/I₀ < 0.

Turning the bond on slowly at fixed T releases heat −TΔS to the bath and delivers work |ΔF| to whatever sets K.
**Keeping the bound pair costs zero power:** detailed balance, no current.

| βK | ΔF/T | ⟨U⟩/K | ΔS (nats) | Heat out / T |
|---|---|---|---|---|
| 0.5 | −0.0615 | −0.2425 | −0.0597 | 0.0597 |
| 1.0 | −0.2359 | −0.4464 | −0.2105 | 0.2105 |
| 3.0 | −1.5853 | −0.8100 | −0.8446 | 0.8446 |

This agrees with Lean `FiniteNudge.entropy_scaling_hasDerivAt` for one bond. I checked by hand that
dS/d(βK) = −βK·Var(cos) matches −cβ²Var(u) with u = K cos.

### 2.5 Quantum pair (bilinear coupling c·x₁x₂, the Drude/London model; ħ = m = ω₀ = 1)

Normal modes: ω± = √(1±c). The zero-point energy (ω₊+ω₋)/2 is **below** 1 for every c ≠ 0, because the square root is
concave: 0.998746 at c = 0.1 (−c²/8 = −0.00125), 0.966 at c = 0.5, 0.847 at c = 0.9. Two coupled ground-state
oscillators really do hold less energy than two apart. That is the London dispersion attraction (from memory;
literature not searched).

It is a static, one-time binding energy, not a running cost. At equal numbers of quanta, coupling changes the energy
only by the frequency shifts. With one quantum in each normal mode the total is ω₊+ω₋ = 1.93 at c = 0.5, against 2
apart. Postulate E's comparison of nħω with ħω compares n quanta with one quantum.

### 2.6 Scale check on "thinking heats your brain" (DERIVED; rough, my assumptions)

Ordering heat is about k_BT per degree of freedom ordered: 4.3×10⁻²¹ J at 310 K. Take ~8.6×10¹⁰ neurons (from memory)
each re-ordered once per 10 ms. That gives 3.7×10⁻⁸ W. Taking ~10¹⁴ synapses instead gives 4×10⁻⁵ W. The corpus's own
figure for the brain is 20 W (`CL/papers/opus_45/thermodynamic_theory_of_mind.md:24`,
`CL/papers/current/lattice_theory/learning_at_entropy_gradients.md:36`). The ordering heat is at least five orders of
magnitude too small to be what a brain spends. A brain's spending is upkeep of non-equilibrium currents, the
housekeeping part in `StationaryCirculation.entropyProduction_eq_excess_add_housekeeping`.

### 2.7 Summary: what falls on coupling or locking, and what does not

| Quantity | Falls? | Precise sense |
|---|---|---|
| Potential or binding energy (−K cos, bonding orbital, zero-point) | **Yes** | Once, on forming the bond; the difference leaves as heat or work |
| Free energy F at temperature T | **Yes** | −T ln I₀(βK) for the pair |
| Entropy of the pair | **Yes** | Ordering: heat goes out (this is the second law's own direction) |
| Upkeep power of a bound pair at equilibrium | Already zero | No current, detailed balance |
| Dissipation of overdamped rotors at fixed torques | **Yes, by the mismatch only** | γ(Δω)²/2 at lock (γN·Var ω for N units), γΔω(Δω−Ω_b)/2 while slipping; 0 for identical units; never below the common-mode cost |
| Each unit's own draw | **No** | The slower unit draws more after locking |
| Dissipation, local damping at fixed amplitude | **No** | Unchanged in phase, larger anti-phase |
| Loss through a shared channel | **Rises** in phase (×N), vanishes anti-phase | ∝ N²R² |
| Total time-averaged binding energy while slipping | **Zero** | Exactly |

---

## 3. What the Lean library proves (F/ at 08f40be69)

| File:theorem | What it proves | Bearing on the claim | Scope (from the file) |
|---|---|---|---|
| `FiniteNudge.lean:383` `Phi_eq_held_add_entropy` | Φ = ⟨u⟩ + S/β (free capital is what is held plus T times entropy) | The free-energy split used in 2.4 | Exact Gibbs averages, finite state set (`:49-57`) |
| `FiniteNudge.lean:332` `held_path_hasDerivAt`, `:360` `entropy_path_hasDerivAt` | Along a slow path, d⟨u⟩/dt = ⟨u'⟩ + heatOut and dS/dt = −β·heatOut, with heatOut = βCov(u,u') | Growing bonds at equilibrium sends out heat and does not draw power | "`heatOut` is a name … no bath is modelled" (`:52-53`) |
| `FiniteNudge.lean:395` `entropy_bonds_hasDerivAt` | dS/dt = −β²Σ_b K'_b Cov(u,a_b) under any write; "Its sign is not fixed by the write" | The sign of the entropy change along learning is open | same |
| `FiniteNudge.lean:428,444` `entropy_scaling_hasDerivAt`, `entropy_scaling_nonpos` | Growing every bond in proportion lowers entropy at −cβ²Var(u) ≤ 0 | **Coupling up = order up = heat out = relaxation** | quasi-static |
| `ThermalJointCoherenceAscent.lean:18-19` `phase_capital_velocity` | The free capital's rate is T·σ ≥ 0 (σ the entropy production) | The ascent of free capital *is* the second law seen from inside | Finite phase grid, detailed balance (`:48-50`) |
| `ThermalJointCoherenceAscent.lean:26-30` `thermalCapital_eq_equilibrium_sub_negentropy`, `thermalCapital_le_equilibrium` | 𝒞_T = T log Z − ΣU − T·D(q‖Gibbs) | Splits free capital from negentropy (distance from equilibrium) | same |
| Header `:44-47`, `:52-56` | "a relaxation Lyapunov function, not a claim that the system does work or grows without bound"; "ASCENT IS NOT SURVIVAL … the capital ascends toward extinction" (annealed single bond, r < 8.2023, a Python certificate) | Free-capital ascent is not life | — |
| `CoherenceCapitalThermodynamics.lean:101` `positiveCapitalChange_requires_positiveResource`, `:116` `noInput_capitalChange_nonpositive`, `:183` `capitalStorage_requires_freeEnergy` | A calibrated capital gain needs supplied work or information (βW + I ≥ scale·ΔC). With no input it cannot rise. Storage costs free energy. | The only Lean form of a counter-arrow, and it is a ledger, not a drive | "The calibration and reservoir ledger remain named premises" (`:24`) |
| `FiniteNoisyOscillatorThermodynamics.lean:211` `passive_noisyKuramoto_capitalRate_nonpositive` | Passive detailed-balance relaxation cannot make negentropy-calibrated capital rise | Same, for noisy Kuramoto | Calibration premise |
| `StationaryCirculation.lean` `pairEntropyProduction_eq_four_mul_circulation_mul_artanh`, `sq_probabilityCurrent_div_sharedActivity_le_pairEntropyProduction`, `entropyProduction_eq_excess_add_housekeeping`, `housekeepingRate_eq_zero_of_detailedBalance` | A bond carrying circulation A with shared traffic s produces entropy at 4A·artanh(A/s) ≥ J²/s. Entropy production = relaxation part + housekeeping (the cost of holding the current), and housekeeping is zero in detailed balance. | **Holding a flowing pattern has a positive minimum cost; a static bound state has none** | Finite Markov chains, strictly positive rates |
| `SelfWritingRing.lean` `capital_le_crystal`, `crystal`, `settled_trade`, `trade_antitone` (header `:1-50`) | C ≤ nr/2, reached by the lag-free state, whose power is zero. Across settled states, per bond p = 2c(r−2c): more stored order means less flow on the stable branch. | **Most order = no flow.** Coherence and "life-like" flow trade. | Toy, passive write, equal frequencies, no noise. "`power` is … a name for the flow's size, not a thermodynamic work rate" |
| `AmplitudeJointCoherenceAscent.lean:9-21` `sl_driven_dissipation`, `sl_driven_capital_balance` | d𝒞_u/dt = D + (drive power). "beyond relaxation the capital moves only by the power the drive delivers" | A power balance | "a power balance, not an efficiency bound" (`:43-44`) |
| `UniversalCoherenceProduction.lean:1-31`, `:215` `positive_capital_does_not_force_nonnegative_derivative` | Conditional production algebra for C = I·ρ; a counterexample to unconditional ascent | Explicitly does NOT prove "that local organization evades an energy/entropy accounting obligation" (`:16`) | — |
| `MemoryBudget.lean:1-30` `free_energy_eq_T_mul_kl`, `info_eq_free_energy` | "A NAT OF TRACE COSTS kT OF FREE ENERGY" | Stored information has a free-energy price | Passive linear Gaussian modes |
| `StuartLandauNoPotential.lean:115` `oneSiteRotation_no_scalarPotential` | Rotation has no scalar potential | "A rotating oscillator minimizes energy" has no meaning in general | Euclidean C² |
| `EnergyAccountedLearningStep.lean:1-6` | Ledger arithmetic on supplied entries | No identification with joules | — |

**NOT FOUND in Lean:**
- a statement that locked or coupled oscillators dissipate less, use less power or are more energy efficient;
- any dissipation identity for oscillators with different natural frequencies. `ThermalJointCoherenceAscent:48-50`
  excludes them. A grep of `AdlerRelaxation`, `FrequencyChannels`, `MouthCapture`, `PacemakerCycle` and `AnswerChain`
  for dissipation, heat or entropy finds none.

The 2.1 identity (saving = γN·Var ω) would be a short new Lean file. It does not exist now.

The atlas (`F/docs/LEAN_ATLAS_2026-11-07.md`) agrees with the table:
- `:396`, `ThermalJointCoherenceAscent`: "ascent is not survival";
- `:397`, `CoherenceCapitalThermodynamics`: "calibration premise";
- `:391`, `AmplitudeJointCoherenceAscent`;
- `:505`, `EnergyAccountedLearningStep`: "supplied entries";
- `:523`, `FiniteNonequilibriumFreeEnergy`: `thermodynamicNegentropy_nonnegative`;
- `:1173`, `StationaryCirculation`;
- `:1177`, `FiniteNudge`.

---

## 4. Verdict per statement

| # | Statement (path:line) | Status in file | Verdict |
|---|---|---|---|
| S1 | "A single PLM involving n oscillators has E = ħω" against nħω for independent ones (`opus_45/coherence_energy_matter.md:519`) | Interpretation of a postulate; self-flagged at `:480` | **WRONG** as physics: energy is Σ_m n_m ħΩ_m. The canon retracted it (`02_…pure_math.md:625-635`). |
| S2 | Covalent bond: "in-phase configuration has lower energy … Coherence increases, energy decreases" (`…:1182,1193`) | "Theorem"; the audit calls it DERIVED (`2026-02-12-cem-canon-audit.md:159`) | **RIGHT** as binding energy for V = −K cos. "minimized … or when θ_A = θ_B + π" (`:1180`) is **WRONG**: that is the maximum for K > 0. I_bond = I_A+I_B+2√(I_A I_B)cos (`:1188`) is an interference formula. The energy sign enters only by the definition V ∝ −I (`:1201`). It is not a derivation of chemistry. |
| S3 | "incoherent … energetically inefficient … highly coherent … energetically efficient" (Loom 03:40) | ASSERTED | **Right in one precise sense:** driven units of different frequency in friction, where locking removes slip dissipation (2.1). **Wrong** for local damping (2.2) and for in-phase shared loss (2.3). "Efficiency" is never defined. |
| S4 | "complementing the non-directional laws of thermodynamics" (Loom 03:48) | ASSERTED | **WRONG**: the second law is directional. |
| S5 | "ΔI_H ≥ 0 implies the system always moves toward lower energy states" (`thermodynamic_theory_of_mind.md:46`) | DERIVED for a gradient flow | **Right** for identical-frequency gradient dynamics (Lean `JointCoherenceAscent`), but then the ascent is relaxation. The canon's own Theorem 6.2 (`01_…:582`) and geometry §5 show that pure energy descent ends in the dead, fully synchronized state. |
| S6 | Oscillators are "energy-efficient"; brains oscillate because it "minimizes energy" (`…:179,182`) | ASSERTED | No derivation or data. Unsupported. |
| S7 | H5 PAS-per-Watt (`core/coherence-lattice.md:120`); "100-1000x" (`thermodynamic_theory_of_mind.md:274`) | Hypotheses | **NOT MEASURED**: no data found. These are hardware claims, a different kind of claim from life efficiency. |
| S8 | "Total coherence + entropy production = constant; ΔI_H + ΔS_system = 0" (`coherence_and_thermodynamic_laws.md:41-42`); "ΔS_lattice = −k_B Δ(I_H)" (`:89`) | ASSERTED | **WRONG**. Entropy production is not conserved. The canon's own Gibbs identity has coefficient −β\|E\| (`18_entropy_bridge_theorem.md:653`), not −1. |
| S9 | "E_total = … + ½Σ(dθ/dt)² + … = constant (in closed system)" (`…:53-55`) | ASSERTED | **WRONG** for the stated first-order dynamics: dH/dt = −Σ(∂H/∂θ)² ≤ 0 for a gradient flow, and a first-order model has no kinetic term. Conservation holds only for an undamped second-order model. |
| S10 | "ΔS_lattice < 0 … ΔS_environment > 0 … This is exactly how life works" (`…:76-85`) | ASSERTED | **Right as passive ordering** (2.4; Lean `entropy_scaling_nonpos`). Crystals do the same, so it does not single out life. |
| S11 | Coupling makes T_eff negative, "population inversion … why lasers work, and why our lattice learns" (`…:142-151`) | ASSERTED | **WRONG**: ordering by K > 0 at positive T is an ordinary positive-temperature Gibbs state. |
| S12 | Landauer: "E = k_B T ln(2) per bit" (`…:166`) | Standard | **RIGHT** (Lean `MemoryBudget`: a nat costs T) |
| S13 | Carnot bound with "T_hot = environment, T_cold = organized subsystem" (`…:243-248`) | ASSERTED | **WRONG/undefined**: no engine, no two baths, no temperature of an "organized subsystem". |
| S14 | "I_H_max ∝ log(N)/N", "T_optimal = √(K_mean·noise)" (`…:253,260`) | ASSERTED | Unsupported; no derivation given. |
| S15 | "S_phase = −k_B log I_H + const" (`entropy_coherence_duality.md:74`) | Step of a "rigorous proof" | **WRONG**: it diverges as I_H → 0 while phase entropy stays bounded. The boxed result (`:116`, `:130`) also needs −ħ dω_eff/dt ≥ 0, which is never shown. The "proof" uses Postulate E (`:44-45`) and assumes legality L3 (`:58`). |
| S16 | "thinking heats your brain" (`…:141`); "Power ≥ T·dS_E/dt … minimum metabolic requirement" (`entropy_coherence_rigorous.md:213-217`) | ASSERTED | **WRONG as stated**. Ordering into a Gibbs state *releases* heat and needs no power. A power floor applies only to raising negentropy relative to Gibbs (Lean `capitalStorage_requires_freeEnergy`, under a premise). Scale check 2.6: ordering heat is less than 10⁻⁵ of brain power. |
| S17 | Gibbs identity "S_G = f(C), f'(C) = −β\|E\|"; exported entropy "exactly β\|E\|" per unit coherence (`18_entropy_bridge_theorem.md:648-664`) | DERIVED (standard stat mech) | **RIGHT** along the equilibrium family (dS = β d⟨E⟩). The export reading holds only for quasi-static ordering, i.e. relaxation. (E1) is still assumed (`:713`). |
| S18 | "The noise `D` represents entropy export: the system maintains internal structure by dissipating phase fluctuations to the environment" (`01_coherence_capital_product_theorem.md:625`) | Interpretation attached to Prop 6.4 | The math (E[PAS] < 1 for D > 0) is right. The reading is **WRONG**: a Gibbs stationary state has zero net entropy production (Lean `housekeepingRate_eq_zero_of_detailedBalance`). Noise limits order; it does not maintain it. |
| S19 | "Coherence ascent is the arrow opposing entropy increase — Not fighting entropy — the other face of thermodynamics" (`papers/current/canon/skeleton.md:112-113`) | Content notes; Theorem 1.1 marked "CONJECTURE in full generality" (`:107`) | For free capital, **"the other face" is right and "opposing" is wrong**: it is the same arrow (Lean `phase_capital_velocity`). An opposing arrow exists only for negentropy capital, and only with supply. |
| S20 | Owner's paraphrase: "the energy two coupled oscillators use is less than each require separately" | Recollection | **Right** for binding or zero-point energy (static; paid out once). **Right** for the *total* running cost of *non-identical* driven units in friction, by exactly the mismatch γN·Var ω. **Wrong** for each unit separately (the slower unit pays more), for identical units, for local damping, and for in-phase shared loss. Nowhere proved in Lean. |

---

## 5. The "drive" documents and their evidence status

Two things go by the name "drive" in the corpus. The internal drive of a lattice is an engineered force. The cosmic
drive is coherence ascent read as a tendency of nature.

| Document | What it claims | Evidence status |
|---|---|---|
| `CL/papers/drive_system_derivation/DRIVE_SYSTEM.md` (draft-v1, 2026-04-26; `:1-78`) | Derives the L1 internal drive d = β sin(θ*−θ) three ways (von Mises prior, capital ascent, Lyapunov). Theorem L (legality bound on β, `:654-666`), Theorem C (additive composition, `:715-735`), four sub-drives, 12 hypotheses (`:1578-1810`). | DERIVED, informal. Theorem L is "rigorous up to the linearization in (3.13) and the BKT vortex-clearing rate from LT-220" (`:665-666`). Derivation (b), the bound and the wander drive are marked "[NEW DERIVATION — to be reviewed]" (`:488, :646, :842`). Derivation (b) leans on the composite C = I·ρ, which was **retired 2026-11-11** (DESIGN 11.242). Empirical support in the text: Python prototype "100% trajectory completion with 100% legality" (`:46-50`), β = 0.3 "empirically validated" (`:804`), Exp 80 power-law envelope (`:870`), "validated 5/5 + 6/6 gates over 33,595 runtime" (`:986`). I did not check any of these against data. H1-H12 are protocols; I found no record that they were run as a set. |
| `CL/lattice_engine/journal/2026-05-06-canonical-drive-revisit.md` (`:3-37, :76, :96`) | Canonical (Theorem-C) drive against legacy: NPD ema 4.97 vs 4.84; time above 4.88 80.3% vs 45.6%; "The 'canonical drive destabilizes saturated substrate' claim is retired." | MEASURED: **one run per arm**, one substrate checkpoint, run after the capital metric was changed following an earlier falsification (§5.10.7). Not preregistered as far as the file shows. This is the L1 lattice engine, not the nursery organism. Weak evidence. |
| `CL/lattice_engine/docs/canon/LM-13_drive_composition_theorem_c.md`, `LM-13b_…` | Composition theorem | Present; I did not read them in depth. |
| `CL/journal/theory/2026-02-19-accumulated-drive-pressure-theory-of-mind.md:1-25` | "The stream of thought … is what happens when accumulated drive pressures push the lattice through its own basin landscape" | Labelled "FOUNDATIONAL_INSIGHT". Cites Exps 51-125. I did not check them. Interpretive. |
| `CL/papers/opus_45/omega_gradient.md:95-108`, `CL/papers/opus_45/coherence_treatise.md:79` | "Life is exactly what you'd expect if the universe is climbing a coherence gradient"; "the _eros_ of reality … what the mathematics says happens, given the axioms" | ASSERTED (meditation). "Given the axioms" means given legality, which assumes dH/dt ≤ 0. |
| `.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:725-747` | Theorem 7.1, composite ascent with an intervention budget | Circular: "Item (1) is exactly assumption (A10.2)" (`:740`). Composite C has since been retired. |
| `CL/papers/current/canon/skeleton.md:92-116` | dC/dt ≥ 0; "arrow opposing entropy increase" | "CONJECTURE in full generality. VERIFIED experimentally for CLR dynamics (EXP-LT-169)" (`:107`). The physical reading is a content note. |
| `CL/papers/current/coherence_and_thermodynamic_laws.md`, `entropy_coherence_duality.md`, `lattice_theory/entropy_coherence_rigorous.md` | Life and intelligence = entropy export | Mixed: conditional second-law bookkeeping is right; several formulas are wrong (section 4, S8-S16). |
| `.../canon/v4_2026-02-14/18_entropy_bridge_theorem.md` | Gibbs entropy-coherence monotone, equilibrium and near-equilibrium | DERIVED; standard. (E1) assumed (`:713`). |
| `CL/papers/current/vacuum_entropy_sink.md:44` | Where the vacuum lattice exports entropy | "open research direction. No derivation exists yet." |
| `CL/papers/current/thermodynamic_learning_paper.md` (2025-12-12) | "learning occurs at entropy gradients, not entropy extrema" | Draft. Its experiments concern computational (Shannon) entropy on language tasks, not physical heat. I did not check them. |
| Lean, driven side: `AmplitudeJointCoherenceAscent.sl_driven_capital_balance`; `CoherenceCapitalThermodynamics.*`; `SelfWritingRing` | Capital moves beyond relaxation only by delivered drive power. Calibrated capital needs supply. A passive write does not close the "stored order raises captured work" loop. | PROVED within their scopes (section 3) |

**Evidence status of the owner's thesis** ("a drive runs through matter, life and mind against entropy"):

- **Matter.** Coupling builds matter by binding. That is right physics, and it runs *with* the arrow: heat goes out
  and free energy falls (2.4, 2.5; Lean `entropy_scaling_nonpos`).
- **Life.** Living systems hold currents and export entropy. Corpus statements of this are partly right and partly
  wrong (section 4). Nothing measured in the corpus shows a drive.
- **Mind.** The drive documents are engineering forces in a model, with thin evidence.
- **"Against entropy"** is proved nowhere. Lean proves the reverse for passive systems.

---

## 6. The strongest correct statement that could replace the old claim

> Coupling lowers the energy of a pair, not its running cost. Bound pairs sit lower in energy, free energy and
> entropy than separated ones; for quantum oscillators even the zero-point energy falls (the London mechanism). The
> difference is paid out once, as heat, when the bond forms, and a bound pair at equilibrium costs nothing to keep.
> That is how coupling builds matter, and it runs in the second law's own direction.
>
> When oscillators with different natural rates are driven against friction, locking removes exactly the cost of
> their disagreement. Total dissipation falls by γ·N·Var(ω), and by γΔω(Δω−Ω_beat)/2 while the units still slip. It
> never falls below the cost of their common motion. It falls by nothing for identical units. The slower unit pays
> more than before. Through a shared loss channel, in-phase locking multiplies the loss N-fold, and anti-phase locking
> cancels it.
>
> What life adds is held currents. Every held current costs entropy at a rate of at least J²/s (Lean,
> `StationaryCirculation`), and the most ordered state of a self-writing ring is the one with no flow (Lean,
> `SelfWritingRing`). So life is not the low-energy pattern. If there is a counter-arrow, it is a claim about how a
> driven open system books its supply: of the work and information supplied, βW + I = ΔN + Σ with waste Σ ≥ 0. The
> claim to test is that some systems whose bonds write themselves keep ΔN > 0 while driven, and capture a growing share
> of their supply as N grows.

The first two paragraphs are PROVED (section 2 and the Lean files cited). The last paragraph's ledger is a Lean
predicate with named premises. Its final sentence is a hypothesis.

---

## 7. What a counter-arrow law would need

A counter-arrow law **cannot be** either of these:
- "order rises without supply": the second law, and `noInput_capitalChange_nonpositive` under its premise;
- "free capital rises": that is passive relaxation (`phase_capital_velocity`), and crystals do it best
  (`capital_le_crystal`; canon Theorem 6.2).

It must concern a **negentropy-type stored order** N, such as T·D(q‖Gibbs of the current couplings) or mutual
information with the world, in a **driven open** system.

**To be proved:**
1. **Calibration.** scale·ΔC ≤ ΔN for whichever capital the program keeps. Today this is a named premise in
   `CoherenceCapitalThermodynamics` (`:24`). Without it no capital is tied to joules or nats.
2. **Capture.** For a stated model class with a write fed by the current (the lagged write named as next in DESIGN
   11.238-11.240), dN/dt > 0 on average while the drive is on, with Σ ≥ 0 booked. It must beat a matched control with
   frozen couplings at the same drive power.
3. **Loop closure ("stored order raises captured work").** The capture efficiency ε(N) = (dN/dt)/(βẆ + İ) increases
   with N over some regime. `SelfWritingRing` shows that a passive write fails this: within a winding order and flow
   rise together, and across settled states they trade.
4. **Cost floor.** A bound linking the held current to its housekeeping cost, which `StationaryCirculation` gives for
   finite Markov chains. This fixes how much of the supply can never become N, so the law states a feasible share.
5. **Persistence contrast.** After the drive is removed, N decays (relaxation). This separates the law from
   crystallization, where order persists for free.

**To be measured** (organism or a physical bench; preregistered; at least three noise paths per seed, matched
controls):
- the work in (drive power, e.g. Σ x·u̇ in `sl_driven_capital_balance`);
- the heat out or entropy production (path-probability estimate; the in-tree
  `SparseOscillatorFluctuationTheorem` gives an E[e^{−Σ}] = 1 self-test);
- N(t) as relative entropy to the Gibbs law of the current couplings.

The test: does N rise only with drive? Is the captured share larger, and does it grow with N, compared with
frozen-coupling, no-drive and shuffled-drive controls?

**Prior art (from memory; literature not searched):** Prigogine's dissipative structures (cited in the corpus at
`coherence_and_thermodynamic_laws.md:199`), England's dissipative adaptation, and maximum-entropy-production
proposals. None of these names except Prigogine appears in the corpus by grep.

---

## 8. Limits, misses and contradictions

- **Search coverage.** The literal claim may exist in material I did not search: PDFs, uploaded external documents
  (the "Syntonic" files are named in `CL/bibliography.md:213-217` but absent), and chats outside the repository. My
  searches were grep with the terms in 1.1. I did not read every corpus file.
- **Noise numbers.** The noise-case slip rates come from a grid quadrature with about 0.4% error. The deterministic
  results are exact and match quadrature to six digits.
- **Unchecked data.** I did not check the empirical claims in `DRIVE_SYSTEM.md` or the drive-pressure journal against
  data. I read the drive revisit journal's table only as written.
- **Physics from memory.** RSJ junctions, Dicke superradiance, London dispersion, the Huygens mechanism, neuron and
  synapse counts, and the prior-art names are from memory; literature not searched. The closed-form results in
  section 2 do not depend on them.
- **Contradiction kept in the corpus:** coherence = "energetically efficient" (Loom 03:40,
  `thermodynamic_theory_of_mind.md`) against coherence = energy cost ("fighting entropy",
  `coherence_and_thermodynamic_laws.md:180`; "Power ≥ T dS_E/dt", `entropy_coherence_rigorous.md:213-217`). Section 2
  shows that both overgeneralize.
- **Lead's note.** The lead's note says that the corpus "energy efficiency" is H5 PAS-per-Watt (hardware). That is one
  source. I add the Loom Papers line, the Postulate-E clarification and the opus_45 "high coherence = low energy" line
  as closer ancestors of the owner's wording.
