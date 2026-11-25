# Lean atlas of the Foundation library, read against the resonant organism

Date: 2026-11-07. Library: `/Users/parzival/workspace/foundation-organism`, directory `Foundation/` (369 files,
145,606 lines). Unless a path is given, a file named here is `Foundation/Rung0_Substrate/<name>.lean`.

**A file arrived during the survey.** The readers covered 368 files. At 00:39 on 2026-11-07 a 369th,
`ProtectedShare.lean` (DESIGN 11.202, 671 lines, 10 nodes), was added to the library and to `Foundation.lean`, and the
registry was regenerated. It bears directly on the readout gap, so it is included here from this atlas's own reading of
its header and declaration list (G2, (c), (d), (f)); the counts below include it.

**Sources.** One entry per file written by eight readers (headers, statement lists and docstrings; proofs not read), the
readers' cross-file notes, the three 2026-10-15 maps (`docs/LEAN_ORGANISM_CORRESPONDENCE_2026-10-15.md`,
`docs/LEAN_TO_ORGANISM_EDGES_2026-10-15.md`, `docs/LEAN_OUTSTANDING_2026-10-15.md`), `generated/registry.yaml`, and spot
checks made for this atlas. About 420 theorem names quoted below, including every name in sections (c) to (f), were
matched against their declarations by text search on 2026-11-07; the remaining names come from the readers' statement
lists. No build was run. "Proved" means "declared as a theorem in a library whose last kernel sweep (2026-10-15) found
no axioms beyond `propext`, `Classical.choice`, `Quot.sound`"; the readers' text search found no `sorry` or `axiom` in
any file.

---

## (a) Overview

### Size and status

| quantity | value |
|---|---|
| files (modules) | 369: `Meta`, `FrozenRootFlags`, 357 in `Rung0_Substrate`, 1 in `Rung1_EM_2D`, 7 in `Rung2_Matter_3D`, 2 in `Upstream` |
| lines | 145,606 |
| build closure | all 369: 340 imported by `Foundation.lean`, the other 29 reached through other modules |
| registry nodes | 1,276 (1,275 `proven`, 1 `assumed`: `K_BKT`); `frontier`, `numeric`, `empirical` kinds still unused |
| root flags | spine 142, rooted 185, controller 102, mathematics 611, scaffold 39, unrooted 197 |
| rungs | 0: 1,248; 1: 2; 2: 26 |
| nodes carrying `imports` flags | 302 |
| files declaring no node in-file | 75 in `Rung0_Substrate` (some, such as the SH files, are registered from `SubstrateHybridLearningRegistry`) |

### Counts by kind (readers' classification)

| kind | files | meaning |
|---|---:|---|
| organism-model | 95 | a mechanism of the organism (or of the v0.9 to v0.15 nursery learner) stated over its own representation (94 from the readers, plus `ProtectedShare`) |
| physics | 94 | oscillator, thermal or coupling physics, mostly the substrate and the spine |
| math | 89 | probability, special functions, combinatorics, infrastructure lemmas |
| idealized-model | 76 | toy learners, linear banks, CLR witnesses, receipts-based models |
| meta | 15 | registries, contracts, transaction machines, node metadata |

About 186 files name some organism link (all 95 organism-model files and about 90 others, many only through a toy
analogue); about 183 name none.

### Counts by mechanism group (each file is placed once, in its main group)

| group | files | of which organism-model | where |
|---|---:|---:|---|
| G1 bells, storage, memory | 32 | 13 | (b) G1 |
| G2 the reading (share, bands, pools, adaptation, protection) | 11 | 11 | (b) G2 |
| G3 phase | 12 | 5 | (b) G3 |
| G4 rows, learning, credit (14 organism laws + 16 SH toy learners) | 30 | 10 | (b) G4 |
| G5 marking, filing, race, homes, sibling search | 21 | 19 | (b) G5 |
| G6 gates, write gate | 13 | 12 | (b) G6 |
| G7 keys, selectivity, familiarity | 10 | 9 | (b) G7 |
| G8 EP, couplings, spine (EP 15, couplings 15, spine 9, capital 14, CLR witnesses 45, non-abelian 7) | 105 | 6 | (b) G8 |
| G9 identity, coherence meters | 12 | 4 | (b) G9 |
| G10 growth, capacity, recycling, transactions | 15 | 3 | (b) G10 |
| G11 noise, thermal, criticality | 19 | 1 | (b) G11 |
| G12 oscillators, limit cycles, clocks, continuous time (12 flows + 36 stochastic-clock files) | 48 | 2 | (b) G12 |
| G13 society, coupling of organisms | 2 | 0 | (b) G13 |
| G14 physics rungs | 8 | 0 | (b) G14 |
| G15 mathematics and infrastructure (2 infrastructure, 11 mathematics, 18 side programs) | 31 | 0 | (b) G15 |
| **total** | **369** | **95** | |

The current organism (bells, reading, rows, marks, homes, sibling search) is modelled almost entirely by 64 files last
modified between 2026-10-24 and 2026-11-07 (the worktree was created on 2026-10-23). They hold 296 registry nodes, all flagged `mathematics` (252) or `unrooted` (44); 58 of the 64
import only Mathlib and `Foundation.Meta`. The rest of the organism-model files describe the v0.9 to v0.15 nursery
learner (registers, keys, slow store, identity tests, evidence gate).

### How to use this atlas

1. Find the mechanism in (b). Each row gives the file, what it proves (exact theorem names, with the content in a few
   words), the organism link the file itself names (DESIGN section, dev run d-number, code symbol), and the scope.
2. "Own representation" means the file defines its own model (for example its own unit law) and does not import the
   spine's definitions: the link to the organism code is by comment, not by import.
3. For the open stage-2 problem go to (c); for experiments the Lean already predicts go to (d); for things to fix in
   the library go to (e); for Lean worth writing next go to (f).
4. Names that mean different things in different files: **share** (three definitions: `BankReadingHorizon`,
   `CenteredReading`, `BoundedPhaseBank`); **capital** (`Capital`: C = I_φ·ρ, retired as capital of record 2026-11-11; `JointCoherence*` and
   `AmplitudeJointCoherenceAscent`: free capital, a relaxation Lyapunov function; `ThermalJointCoherenceAscent`: thermal
   free capital; `CoherenceCapitalThermodynamics`: negentropy-calibrated capital); **Gate** (the Gate rungs R1 to R6;
   the evidence gate; the write gate of `GateEcho` and `GatedWriteReading`; the failure_home gate); **marked**
   (`BoundedDegreeLearningGadgetProcess`, `FiniteMarkedJumpCensor`: not the organism's marks); **band** (`BandEdge`:
   the legality band, not the bell rate bands); **R24, R34, R35** (compression-lab experiments, not Gate rungs);
   **Growth** (`Growth.lean` is lattice spawn and prune, not register growth); **CLR files** (the earlier
   coupling-learning line, not the rows).

---

## (b) Sections by mechanism group

### G1. Bells, storage and memory (32 files)

What the bank can hold and for how long. A bank's reach is at most linear in its oscillators (`OscillatorReach`), the
information any normal linear medium keeps about a cue falls as 1/t whatever its spectrum (`TraceInformation`), and
depth is bought with copies, cooling, longer writes, additive read-in or a hierarchy (`ChunkReach`). At 64 back none of
this binds (an ideal reader decodes the context at 0.91-0.98 from the organism's own reading); it bounds 128 back and
beyond.

**G1a. Bell bank, traces and memory horizons (20)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `BellTransport` | `trace_age_scale`, `logspaced_shift` (aging by ρ equals reading one band slower); `timecell_peak_logspaced` (slow minus fast band peaks at τ* = log ρ/((ρ−1) r_s)); `readable_iff`, `horizon_logspaced` (readable iff τ ≤ log(A/θ)/r); `excess_free_decay`; `floor_iff_nats` | bell bank, log-spaced bands, lit-gated strikes (DESIGN 11.76-11.96, 11.161) | one strike, mean amplitude; no repeated strikes, phase or reading nonlinearity |
| `SoftCeilingBank` | `orbit_norm_le` (a bell inside radius B stays inside for any gate and phase if h·g ≥ 0, h·λ ≥ 0, h(g+λ) ≤ 1); `strike_fixed_iff` (never pins); `strikes_from_rest_norm` (n strikes leave (1−(1−hg)^n)‖v‖); `quiet_slot_only_decays`; `whisper_fill_tendsto` (an ungated whisper fills a bell to ε·τ); `channel_variance_excess_le` | slots bank soft-ceiling strike (DESIGN 11.94-11.96; d315, d317) | one bell, Euler steps; nodes unrooted |
| `StrikeDepression` | `cycle_fixedPt`, `fixedPt_unique`, `iterate_tendsto_fixedPt` (slot resource settles to x* = (1−E)/(1−(1−U)E), E = e^(−P/τ)); `fixedPt_bounds`; `restingResource_strictMono`, `strike_louder_of_rarer`; `depression_ratio` | strike depression: rare context louder than recurring fillers (DESIGN 11.140-11.141; d369-d373) | one slot, regular gaps; effect on reading share and rows not modelled |
| `QuietBellClosedForm` | `walk_eq`, `walk_hasLaw_closedForm` (n quiet steps equal one Gaussian draw N(a^n z0, s² V_n)); `lazy_update_exact_closedForm`, `lazy_compose_hasLaw` | lazy advance of quiet bells (speed path) | linear Gaussian recursion while quiet; the quietness test is not modelled |
| `HeavyReadIn` | `heavyInfo_le_inv_sq` (information about an input read t later ≤ d²τ²e^(−2)/(T t²)); `heavy_horizon` (usable lag ∝ T^(−1/2)); `heavy_rate_optimal` | heavy log-spaced bank (DESIGN 11.80; d301d) | heavyInfo is defined as the ceiling, so "optimal" is an identity; OU/Fisher model a receipt |
| `ReadInNoise` | `normInfo_le_inv_cube` (relax-to-drive unit ≤ 27F²τ²e^(−3)/(8T t³)); `normalized_horizon` (lag ∝ T^(−1/3)); `additive_horizon` (additive read-in: lag ∝ 1/T) | slow-bank read-in (DESIGN 11.78, 11.80; d301-d301c) | one linear mode, thermal noise only |
| `RetrievedContext` | `snr_clean`, `snr_noisy_le_clean`, `recognized_beats_senses`; `snr_slow_unit`, `snr_slow_unit_strictAnti` (a = 1: SNR = D/(T + jσ²), falling with every filler); `snr_forgetting_ge` | bank driven by the recognized item (DESIGN 11.85; d307) | one linear unit; how much noise hidden units strip is an experiment |
| `TraceInformation` | `traceInfo_le_inv_delay` (one mode carries ≤ c²τ²/(2eTt)); `modes_traceInfo_le` (no normal linear medium beats 1/t); `traceInfo_tendsto_zero_gap`, `traceInfo_tendsto_zero_fast`; `hopf_mean_activity` (Hopf-point floor 2√(T/(πg))) | bells as relaxation modes; near-criticality (DESIGN 11.17; d236) | the organism's mode decomposition is not proved |
| `MemoryKernel` | `modeKernel_horizon_le_gap` (horizon ≤ Σc/(1−e^(−γ dt))); `gapped_cannot_dominate_powerLaw`; `horizon_diverges_as_gap_closes`; `gaussian_phase_coherence`, `phaseMemory_horizon_le` (neutral phase, D = T/a²) | power-law memory goal; sensory phase memory (d231) | Hessian weights and D = T/a² are receipts |
| `MemoryBudget` | `budget_ge` (trials ≥ 2eTDP/(Sτ²)); `heat_depth_trade`, `budget_double_depth`, `budget_half_heat`, `budget_power`; `budget_tight` (within 9/4); `info_eq_free_energy`; `latch_vs_trace`; `as_built_prediction` | depth versus trials, heat, power and oscillators (DESIGN 11.190) | passive linear Gaussian modes; the node's own imports say the as-built correspondence is not met |
| `OscillatorReach` | `reach_le_power`, `reach_le_count` (readable delay ≤ N c0² τ²/(2eTI)); `traceInfo_ge_resonant`; `bank_reads_of_le`, `bank_reach_le` (copies of a log-spaced bank: reach linear in N, distinct rates logarithmic) | bells per slot as copies of a bank (DESIGN 11.146) | ideal Fisher reader, independent modes, no crowding; restates `TraceInformation` lemmas |
| `PowerLawTraceBank` | `sep_le_inv_succ` (one trace separates lag j by ≤ 1/(j+1)); `sep_succ`; `logspaced_bank_sep_ge` (log-spaced bank: ≥ e^(−1)/(b(j+1)) with 1 + log_b(depth) units) | slow bank (RESONANT_ORGANISM; DESIGN 11.54 §5b) | linear leaky read-in, no noise |
| `PowerLawMemoryHorizon` | `powerLaw_memoryHorizon_tendsto_atTop` (A/(k+1)^α diverges for α ≤ 1); `powerLaw_memoryHorizon_lower`; `geometric_memoryHorizon_le` | none (persistence) | persistence, not task memory |
| `ChunkReach` | `hierarchy_reach` (levels 0..L with chunk factor c reach (R+1)c^L); `levels_needed_iff`, `cost_log`; `flat_cost_exponential`; `clocked_reach_iff` (no reach gap iff c ≤ R+2); `as_built_reach` (R = 32, c = 8, 3 levels: 16,384 back) | chunk hierarchy for far context (DESIGN 11.180-11.186) | counts events; chunk detection assumed; ignores the slow-average wall at onset 179; "as built" describes a proposal |
| `LongContextRoute` | `long_context_route` (one conjunction of `reach_le_count`, `as_built_horizon`, `as_built_slowest_band`, `reward_label_exact`, `as_built_protects`, `as_built_reach`, `as_built_flat`) | stage-2 route (DESIGN 11.180-11.186) | no new mathematics; hard-coded constants; scope calls per-band averages unbuilt (stale) |
| `FrequencyChannels` | `detuned_drive_bounded` (push of a drive detuned by D ≤ 2‖K‖/abs(D)); `resonant_drive`; `forced_response_le` (the F/D law); `harmonic_bank_recurs`, `joint_recurrence_rational`, `irrational_never_recurs` | frequency bands and log-spaced clock (DESIGN 11.76; d299) | linear drives; no mode locking |
| `SpatialTemporalMemoryBridge` | `joint_scaling_yields_unbounded_connectedTaskSignalHorizon` (from three supplied receipts); `temporal_exponent_le_one`; `forgetConnectedTaskSignal_not_injective` (carrier statistics do not determine the task signal) | power-law memory versus readout | every substantive premise is a structure field |
| `LatchWindow` | `landauGain_factor`, `barrier_scale`; `coexist_iff`; `erased_iff`; `switch_forced`; `arrhenius_hold_iff` (holding H needs k ≥ (T/ΔV) log(H/τ0)); `window_iff`, `window_needs_selectivity` | hidden Stuart-Landau latch units (DESIGN 11.13; derive_latch_depth.py) | Arrhenius law a receipt; W1 numbers (57.9, empty window) from Python |
| `CueWithdrawalRecall` | `cueWithdrawal_dist_to_plm_le_exp`, `cueWithdrawal_tendsto_plm`, `cueWithdrawal_readout_dist_le_exp`; `cueWithdrawal_readout_closer_than_wrong` (needs decoder margin > 2 × error) | none (recall after a cue pulse) | basin entry is a supplied receipt; no node |
| `StrongPLMBasin` | `StrongPLMBasin.sqNorm_sub_center_le_exp`, `StrongPLMBasin.dist_to_center_le_exp`, `StrongPLMBasin.tendsto_center`, `StrongPLMBasin.omegaLimit_eq_singleton`; `restrictedKuramotoStrongPLMBasin_of` | K-field attractor recall | uniform modulus and invariance supplied; never instantiated; no node |

**G1b. Addressed banks and stationarity: linear storage idealizations (10)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `AddressedBank` | `cue_conditioned_linear_addressing`; `orthonormal_address_capacity_le_finrank` | rows and K field as a linear readout (scaffold) | orthonormal exact cues |
| `AddressedBankInterference` | `addressedBank_readout_eq_payload_add_crosstalk`; `addressedBank_update_readout_delta` (a write moves query q by Δ·⟨c_t, c_q⟩); `abs_addressedBankCrosstalk_le` (≤ number of others × A × μ); `identical_unit_cues_full_collision`, `orthonormal_cues_zero_crosstalk` | key selectivity; shared-register interference | worst-case sums; no capacity theorem |
| `AddressedBankRobustness` | `addressedBank_query_error_le` (≤ ‖bank‖·‖cue error‖); `addressedBank_query_error_zero` | noisy or partial cue | Lipschitz bound only |
| `AddressedTransitionBank` | `cue_conditioned_successor_readout` | successor/hop table (scaffold) | supplied map |
| `SelectiveMemoryUpdate` | `addressedBank_update_readout_target`, `addressedBank_update_readout_other` | home independence over orthogonal readings | orthonormal cues |
| `RetentionPlasticity` | `writeDisplacement_eq`; `retention_forces_zero_plasticity`, `retention_plasticity_incompatible`; `segregated_escape`; `retention_forces_zero_plasticity_kuramoto` | segregated homes versus one shared K field (edge E17, verified 2026-10-15) | rank-one linear write along the new cue |
| `MultiwellPhaseMemory` | `multiwellPhasePotential_line_hasDerivAt_zero`; `multiwellPhasePotential_insert_preserves_prior_stationarity`; `multiwellStoredCurvatureWeight_insert` | none (E28: never built in the organism) | stationarity, not basins; no node |
| `MultiwellPhaseMemoryCurvature` | `multiwellPhasePotential_line_secondDeriv`; `multiwellStoredCurvatureWeight_pos`; `multiwellPhasePotential_line_secondDeriv_pos_of_discrimination` | none | pointwise Hessian; no node |
| `SupportedKuramotoStationarity` | `exists_supportedKuramotoCorrection_iff_neg_mem_range`; `exists_minimumNorm_supportedKuramotoCorrection`; `no_bounded_supportedKuramotoCorrection_of_radius_lt_minimum` | nursery stationarity oracle: floor on a K-field write budget | no basin or recall |
| `SupportedStationarityGeometry` | `exists_stationarityCorrection_iff_neg_mem_range`; `exists_minimumNorm_stationarityCorrection`; `no_bounded_stationarityCorrection_of_radius_lt_minimum` | generic form of the above | no module header |

**G1c. Slow store of the v0.15 learner (2)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `SlowStoreRefit` | `ridge_inverse_tendsto_one`; `ridge_scaled_tendsto` (the strong-ridge refit tends to the Hebbian rule X^H Y) | slow store sleep refit (DESIGN 8.9; d183) | algebra; which rule reads better is a receipt |
| `EvidenceRidge` | `postMean_energy`; `logEvidence_hasDerivAt`; `logEvidence_stationary_iff` (α‖m‖² = γ: the MacKay update) | store evidence ridge (d195, d196) | one output; the β condition is asserted, not proved |

### G2. The reading: share, bands, pools, adaptation, protection (11 files)

How the onset reading is formed and what fraction of its power a context gets. Four separate depth-loss channels are
proved: normalization drowns old items as D^(−2a) (`BankReadingHorizon`), the shared slow average walls off strikes
older than about log(A/θ)/α (`AdaptationHorizon`), noise floors cap the depth after centering (`CenteredReading`,
`ThermalReading`), and crowding by predictable items (`GatedWriteReading`). No file composes them. `ReadingBudget`
turns the share into the number of row writes, and `ProtectedShare` (new on 2026-11-07) shows that, as built, the
context share can grow only by spending the overlap that protects sure answers, and proposes a bias line that carries
the protection instead.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `BankReadingHorizon` | `share_powerKernel_le` (kernel t^(−a): the oldest of D items keeps ≤ D^(−2a) of the normalized reading); `share_powerKernel_ge`; `share_critical_ge`, `share_critical_le` (a = 1/2: between 1/(D(1+log D)) and 1/(D log(D+1))); `proactive_sum_tendsto_atTop` (a ≤ 1/2: older same-kind items crowd without bound); `loss_channel_vs_critical`; `horizon_le_inv` (no non-increasing kernel reads past D ≤ 1/B); `bank_share_le` (log-spaced bank: constant about 400 at a = 1, so ≤ 0.10 at 64 back, ≤ 0.024 at 128) | read_pool and read exponent (DESIGN 11.140-11.141; d369-d372) | no noise; one strike per slot; share, not recall; restates `PowerLawTraceBank` lemmas |
| `CenteredReading` | `centered_share_eq` (removing a shared part of share σ multiplies the deciding item's share by 1/(1−σ)); `centered_context_share_ge` (a > 1/2: ≥ (2a−1)/(2a) at every depth); `loss_channel_centered_share_ge`; `noisy_horizon_le` (noise floor ν: D ≤ (Bν)^(−1/(2a))); `loss_channel_noise_horizon`; `uncentered_share_le` | row_center (DESIGN 11.139-11.143; d371) | the shared part removed exactly; one noise number |
| `AdaptationHorizon` | `deviation_le`, `tight_when_permanent`; `readable_horizon_le` (n ≤ log(A/θ)/α); `as_built_horizon` (α = 1/100, strikes ≤ 6 floors: nothing readable at onset ≥ 179); `per_band_reach`, `as_built_slowest_band` (per-band α = r/c: the slowest band reads to onset 303) | adapt_clock (DESIGN 11.157, 11.180-11.185) | one strike; no noise, pooling or normalization |
| `HabitClock` | `slowAvg_hasDerivAt`, `dev_eq`; `dev_crossing` (the deviation crosses zero at t* = log(α/r)/(α−r)); `crossing_per_band` (α = κr gives t*·r = log κ/(κ−1)); `crossing_shared_le` (one shared clock: only logarithmic extra span) | per-band slow averages (DESIGN 11.152, 11.157) | no noise; continuous time; one strike |
| `DepressedReading` | `shareD_antitoneOn`, `shareD_tendsto_one`, `two_level_share_eq_shareD`; `readable_of_le_horizon`, `le_horizon_of_readable`, `not_readable_of_gt`; `depressed_horizon` (contrast d multiplies the readable depth by order d^(−1/a)); `loss_channel_depressed`, `S75_depressed` | strike depression in the reading (DESIGN 11.142; d373) | one uniform contrast; no noise or learning |
| `PooledReading` | `pooled_norm_le_one`; `pooled_power_le_card` (B pooled bands carry ≤ B); `pooled_share_ge`; `pooled_share_ge_alone` (a lone bell above the floor keeps about 1/B) | read_pool (DESIGN 11.152) | lone deciding bell; not the many-filler echo case |
| `ThermalReading` | `share_le_of`, `share_bound_tendsto_zero`; `floor_quiet_silent`, `floor_share_one`; `false_pass_le`, `universal_floor`, `false_pass_le_delta` (floor θ = σ√(2 ln(N/δ))); `strike_read_le`, `strike_share_le` (struck share ≤ kA²/(e²D²P0)) | read_floor and thermal scaling (DESIGN 11.149-11.152) | Gaussian-type tails assumed; header examples wrong (see (e)) |
| `ReadingBudget` | `writesNeeded_iff`, `writesNeeded_bounds` (L(1−x)/x ≤ writes ≤ L/x with x = η s²); `writesNeeded_mul` (a c-fold share needs ≤ 1/c of the writes); `depth_cost`, `depth_double`, `kernel_depth_cost` (each depth doubling costs ≥ max(2, 4^a) times the writes); `share_two_mono`, `bandShare_reweight_ge`, `restored_share_iff`, `prior_lever`, `priorPower_zero_half`; `as_built_cost` (64 back needs ≥ 3 × the 32-back writes) | read_pool_prior and the delta-rule row (DESIGN 11.188, 11.191) | LMS mean recursion assumed; shares are measurements; the readings' shared mean part is not modelled |
| `TiedReadout` | `tied_transport`; `tied_of_invariant`; `transport_invariant_iff_tied` (a readout hears a memory the same at every age iff neighbouring bands have equal weights) | per-band row weights (DESIGN 11.171) | bare trace; the pooled reading divides out per-band charge |
| `GatedWriteReading` | `snr_antitone`; `snr_closed_gate` (closed gate: w²/σ² at any depth); `crowding_free_depth` (reach ∝ 1/ε²); `snr_ge_of_count`, `snr_tendsto_closed` | write gate on predictable items (DESIGN 11.146) | orthogonal power contributions; gate given, not learned; needs the echo open (`GateEcho`) |
| `ProtectedShare` (added 2026-11-07) | Part A: `centered_pair_sum`, `centered_pair_mean`, `mean_reading_overlap` (mean overlap of different contexts = Γ − B/(n−1)); Part B: `protects_of_overlap`, `as_built_star` (protection threshold (M−θ)/(η(1+θ)) = 12/23), `protected_share_iff`, `protected_share_bound` (protection holds iff B ≤ (n−1)/n·(1 − ρ − Ω)), `share_headroom` (the share grows only by spending overlap), `as_built_bound` (8 contexts, within share ≥ 3/25: B ≤ 721/2300 ≈ 0.31); Part C: `overlap_bandShare` (band reweighting moves share and overlap along the same mediant), `twoMix_mono`, `kappaStar_spec`, `protected_two_iff`, `protected_two_share`, `protected_two_max` (no slow-band gain that keeps protection beats the gain κ*); Part D: `biasOverlap_eq`, `cStar_mem`, `bias_protects_iff`, `bias_attains` (a constant bias line of power c* reaches the share bound), `bias_share_eq`, `bias_gain` (share × (1−c)/(1−Γ), a gain iff c < Γ), `bias_dominates`, `bias_separates` (marks judged on the context part stay local while the full match still protects) | the shared echo, marks and protection (DESIGN 11.200-11.202) | expected overlaps of noiseless parts; shares are hypotheses; one failure write; the bias line is a design, not built |

### G3. Phase (12 files)

Phase bells and what phases can and cannot compute. Additive phase strikes pile up while relaxing ones stay bounded
(`BoundedPhaseBank`); with the as-built clock the slowest bands read the previous trial almost in phase; a quarter turn
per trial hides it (`PhaseRead`); phase sums generalize but products are impossible on an abelian substrate
(`PhaseBinding`, `CharacterLattice`, `RotationALU`); a phase clock's horizon is logarithmic in strike energy over
temperature (`PhaseClock`).

| file | what it proves | organism link | scope |
|---|---|---|---|
| `BoundedPhaseBank` | `addRun_ge_count` (additive phase bell grows linearly in aligned strikes: the pile-up); `relaxRun_norm_le`, `relaxRun_eq_sum` (relaxing bell ≤ B(1−∏(1−fs)) for any gate and clock); `relax_eq_add_of_once`; `design_interference_64` (as built the 162 and 486 e-fold bands turn 36° and 12° per 65-presentation trial, so a tuned row reads the previous trial at cos ≥ 0.80 and 0.97); `ladder_clock_rule` (band ratio ≤ 3: some band has the previous trial out of phase) | phase bells, soft-ceiling strike, phase_tick (DESIGN 11.193-11.198; PBB1) | discrete presentations; no noise; tuned linear read |
| `PhaseBellSeparation` | `evolve_eq`, `stamp_later`, `phasor_phaseRow` (the stored phase advances by exactly nθ); `separation`, `separation_gain` (the turn removes cp·p1·(1−cos ψ) ≤ 2cp·p1); `two_rows_half`, `phase_row_power`; `slow_bounds`, `ladder_wraps`, `more_separation_128` (bands 4-5 separate better at 128 than at 64 back) | phase_bells, _read_two_rows (DESIGN 11.198, 11.198(b)) | cos factors only, no accuracy; the recurring-filler echo is not bounded |
| `PhaseRead` | `impulse_clean`; `relax_offset`, `relax_duration`; `age_resolution`, `age_resolution_design`; `quadrature_previous`, `previous_invisible` (ωP = π/2: the previous trial gets weight exactly 0 in a tuned row); `complex_rule_realizes`, `complex_lms` | phase organ (DESIGN 11.162, 11.193) | one linear bell, no noise; bell_omega off as built |
| `PhaseClock` | `relative_phase_law` (two bells: the strike phase cancels, leaving (ω0−ω1)τ); `quadrature`, `quadrature_quarter_turn`; `phase_variance_integral`; `phase_variance_le_iff` (horizon ≤ log(1+2rA²v/T)/(2r)) | bell_omega and gate_phase (DESIGN 11.162) | diffusion rate T/A² assumed from `MemoryKernel` |
| `RecurrenceSilence` | `common_rest_iff`, `steady_no_turn`, `ceiling_held`, `turn_unsilences`; `decay_spread`, `decay_audible`; `deviation_held`, `crowding_ratio`, `kept_128` (α = 1/1458 keeps > 91% of the context's deviation at 128 back but > 95% of the previous trial's); `raw_share_le`, `vocab_context_share` (< 0.004 of a raw read among 16 loud fillers) | phase organ repair; per-band slow averages (DESIGN 11.187-11.188, 11.197) | one bell per item; the context shares are measurements |
| `PhaseBinding` | `unbind_exact`, `bind_isometry`, `unbind_superposition`; `fourier_pairs_exact`, `clean_capacity`, `radix_card` (keys × words ≤ N); `ringing_binds_age`, `ringing_unbind`, `ringing_capacity` (T·V ≤ N); `bound_read_sum_only`, `sum_rule_generalizes`, `no_bound_product`, `no_phase_product` | shared bank as a general store (DESIGN 11.192); not as built | noiseless phasors; needs a phase detector |
| `PhasorSuperposition` | `read_decompose`, `crosstalk_le`, `fourier_exact_recall`, `perslot_exact_recall`; `welch_max`; `random_overlap_mean`, `random_crosstalk_mean`, `random_read_mean`; `band_depth_iff`, `band_tuned` (ρ² = D/(D+1): reach linear in N); `powerLaw_meanCrosstalk` (bounded mean crosstalk iff a > 1/2) | one shared bank versus per-slot rows (DESIGN 11.192) | mean, not tail; linear strikes |
| `RotationCounterMachine` | `step_law`, `runs_law`, `halting_law`, `one_radian_simulates`; `enc_injective`, `rotation_not_root`; `zero_test_confuses`, `noisy_test_errs`, `precision_limit`, `distinguishable_card_le` | Turing completeness of rotations (DESIGN 11.192) | Minsky cited, not proved; exact zero test an idealization |
| `RotationALU` | `flat_adds`, `flat_no_product`, `scale_welldefined_iff`; `curvature_multiplies`, `flat_commutator`; `control_simulates`, `runs_law`; `precision_finite`, `rotation_alu` | phase organ's open end (DESIGN 11.193) | restates `RotationCounterMachine` in its own namespace |
| `CharacterLattice` | `no_variable_angle_product`; `angle_sum_welldefined` | limit of a phase substrate | negative result only |
| `PlaquetteCurvature` | `bracket_smul_smul`; `plaquette_so3`; `flatHolonomy_append` | none (non-abelian products) | leading Lie-bracket order |
| `SU2ReadoutRank` | `no_single_secondOrder_reader_6_to_3` | none | one linear 6→3 surrogate |

### G4. Rows, learning and credit (30 files)

How rows learn and what credit reaches them. Proved: the delta rule's one-step algebra and its collateral on
overlapping readings (`OnlineAddressedLearning`, `NonorthogonalAddressedLearning`; the same identity is
`MarkingSpread.deltaStep_inner` in G5), the fixed step's noise ceiling (`RowAveraging`), the write cost
(`ReadingBudget`, G2), and the optimality of family credit (`FamilyCredit`). The SH-01 to SH-06 toy learners (G4b) are a
separate lineage with margins of 1/2048 per step; they model no bells, rows or homes.

**G4a. Organism laws (14)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `OnlineAddressedLearning` | `addressedTargetError_after_delta` (the addressed error is multiplied by 1 − η⟨c,c⟩); `addressedDelta_unit_exact_correction`; `addressedDelta_unit_nonexpansive`, `addressedDelta_unit_strictly_contracts`, `addressedDelta_unit_expands_of_two_lt`; `addressedDelta_collateral_displacement` (any other readout moves by η·err·⟨c,d⟩); `addressedDelta_preserves_orthogonal_readout` | row delta rule, row_rate 1/2 (flagged scaffold) | one deterministic step |
| `NonorthogonalAddressedLearning` | `addressedTargetError_after_other_delta`; `addressedDeltaUpdate_order_defect` (the commutator of two writes is proportional to their overlap), `addressedDeltaUpdate_order_defect_eq_zero_of_orthogonal`; `addressedTargetError_after_other_delta_of_first_error_zero` | row writes on overlapping readings (supports E17) | identities; no bridge lemma to `MarkingSpread.deltaStep` |
| `SequentialAddressedLearning` | `addressedDeltaUpdate_commute_of_orthogonal`, `addressedDeltaUpdate_nonorthogonal_not_commute`; `addressedDelta_two_phase_exact`; `applyAddressedCorrections_recovers_all`; `protectedInnovationCorrection_two_phase` | distinct homes do not erase each other | orthonormal cues; header says scratch |
| `RowAveraging` | `varStep_fixed`, `varStep_iterate_tendsto` (a fixed-step row's noise rests at ησ²/(2−η)); `avg_var_eq`; `snr_fixed` (resting SNR s²(2−η)/(ησ²), that is 3s²/σ² at η = 1/2, whatever the training); `snr_avg`, `snr_avg_unbounded`; `reach_fixed_iff`, `reach_avg_iff` (an averaging row's reach grows as a power of its experience); `avgAfter_closer_old_iff`, `fixedAfter_half_closer_new` (the price: slow to follow a changed target) | row rule (DESIGN 11.145-11.146) | variance recursion with independent noise; share taken as an equality |
| `SharedContextSpan` | `deltaRun_mem_span` (a delta row lies in the span of its readings); `no_transfer_orthogonal`, `match_only_shared_part`; `chord_share_transfer` (held-out match = trained match × the shared part's share); `overlap_bound` | transfer test (DESIGN 11.120; d348) | from a zero row; race and noise not modelled |
| `FamilyCredit` | `label_exact`, `reward_label_exact`, `reward_labels_family`; `failure_label_undetermined` (≥ 3 actions), `failure_determines_of_card_two`; `exact_rule_le_family` (family credit writes the most never-wrong labels any one-trial rule can); `family_count_eq`, `family_ge_card_mul`, `as_built_family`; `reach_mul_le` (conditional) | family_credit "answer" (DESIGN 11.180-11.182) | deterministic world, sure homes; row learning not modelled |
| `ProtectedInnovationUpdate` | `protectedInnovation_orthogonal`; `protectedInnovationUpdate_preserves_readout`; `protectedInnovation_newCue_readout_eq_norm_sq`; `protectedInnovation_protectedCue_eq_zero`, `protectedInnovation_ne_zero_of_not_mem_span` | none built (orthogonalized keys tested NEGATIVE, edge E13) | supplied orthonormal protected family |
| `RegularizedProtectedInnovation` | `regularizedProtectedInnovationUpdate_preserves_readout`; `abs_regularizedProtectedInnovationGain_le` (gain ≤ error/λ); `addressedTargetError_after_regularizedProtectedInnovation` (error × λ/(‖innovation‖²+λ)); `regularizedProtectedInnovation_strictly_contracts` | ridge-protected row write (candidate; cited for V013a, E12) | header says scratch; supplied family |
| `ApproximateProtectedRetention` | `approximateProtectedRetention` (forgetting ≤ ε‖cue‖); `physicalTargetError_le_regularizedFactor_add`; `observedProtectedForgetting_le` | physical protected write | ε supplied (relabelled PARTIAL on 2026-10-15) |
| `AnswerBalance` | `iterate_le_max` (failure cuts keeping q < 1 trap an answer under q·D/(1−q)); `protected_grows`; `ceiling_antitone`; `dirCut_spares_orthogonal` | failure write versus protection (DESIGN 11.74, 11.77; d296, d298) | deterministic cycle; success-rate feedback not modelled |
| `ReafferentCut` | `reaf_eq_dir`, `reaf_smul`, `reaf_phase_free` (replaying the action measures the directional cut); `cut_removes`, `cut_full_removes`; `cut_orthogonal`; `measured_cut_removes` | reafferent failure write (DESIGN 11.86) | exact noiseless replay |
| `ModeDamping` | `damp_form`, `damp_orthogonal`, `damp_mode`, `damp_drop_le`; `damp_selfAdjoint` (EP-legal); `expected_without_repetition` ((m+1)/2 tries); `systematic_beats_random`, `miss_prob_pos` | avoid the failed action after the gate opens (DESIGN 11.83; d304) | instantaneous exact trace |
| `GradedRate` | `conf_after_rewards`; `graded_first_write`, `graded_first_write_value` (19/5); `graded_total_extra_le`, `graded_budget_value` (extra learning ≤ 28/3 base writes, against the counter's 12); `graded_settles`, `graded_antitone` | confidence-graded rate (DESIGN 11.84, 11.88; d310) | consecutive rewards only |
| `CueTimeWindow` | `trace_recent_iff`; `recent_stretch` (recency is time-scale free); `est_const_tendsto`; `window_own_presentations`; `fixed_window_presentations_strictAnti`; `break_stale` | recency_period; Gate R5 break detection (DESIGN 11.144-11.146; d374-d376) | one slot; a break that shows as one long gap is outside the hypothesis |

**G4b. SH-01 to SH-06 toy learners (16)**: two-cell or four-task toys of EP writes, hops and reward credit, with
per-step margins of 1/2048 (1/8192 for reward). They supply null-control templates, not organism laws.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `BoundedLocalAssociationLearning` (SH-01) | `sh01_learning_probability` (≥ 31/32, risk gain 1/2048); `goodTraining_estimator_error`; `reversed_write_worsens`, `wrong_teacher_worsens_on_good_event`, `shuffled_teacher_zero_mean_write`, `excessive_step_positive_mass_failure` | toy finite-temperature EP write; matched nulls | two cells; unreviewed candidate |
| `NoisyOscillatorCueReadout` (SH05 port) | `cue_overlap`, `selection_margin`, `sense_cue`, `read_refines`, `noisy_risk_exact`, `noisy_protected_exact` | toy sensory port | fixed threshold sensor; no node |
| `ObservedSuccessorAssociationLearning` (SH-02) | `sh02_observed_successor_probability` (≥ 15/16); `held_out_polarity_improves`; `unseen_edge_no_acquisition`; `shuffled_transition_zero_mean_write` | toy successor learning | awaits review; no node |
| `BoundedSuccessorActuation` (SH-03) | `actuation_reaches_prediction`, `noisy_readout_reaches_prediction`; `physical_hop_prediction`, `physical_hop_protected`; `learned_physical_error_improves`; `settle_commits_derived`, `failed_unrestored_quarantined` | toy hop, cited for the R6 hop (E29: pedigree nominal) | controlled discrete phase |
| `FiniteSuccessorTrajectories` (SH-04a) | `safe_run_equals_physical`; `finite_noise_shadow`; `learned_survival_bound` ((1025/2048)^n); `untrained_path_probability` ((1/2)^n) | toy hop chain | per-hop floor 0.5005, indistinguishable from chance |
| `SuccessorTrajectoryPushforward` (SH-04a) | `whole_physical_trace_law`; `learned_raw_physical_path_bound`; `untrained_raw_physical_path`; `physical_survival_law` | toy | survival bound 0.39% at length 8 |
| `DelayedSuccessorEligibility` (SH-04b) | `delayed_refines_same_episode`, `expired_no_write`; `matched_consumed_once`; `delayed_improvement_probability`, `delayed_beats_one_step`; `antisymmetric_scalar_debt` | eligibility tag (conceptual; DESIGN 11.100) | no node |
| `RewardGatedSuccessorCredit` (SH-04b) | `rewarded_refinement`, `credit_live`; `failure_no_write`; `return_consumed_once`; `no_live_slot_no_credit`, `first_expires_at_nine` | delayed reward credit; the one 2026-10-15 MISMATCH (the organism writes on failure) | no failure branch |
| `RewardCreditAlignment` (SH-04b) | `forward_reward_score`, `ideal_bptt_diagnostic`; `useful_forward_alignment`; `actual_rewarded_bank_improves`, `actual_bond_delta_symmetric`; `null_broadcast_preserved` | reward-only credit into reciprocal couplings | conditional on CommonGood |
| `RewardCreditControls` (SH-04b) | `reward_improves_each_task` (risk ≤ 1/2 − 1/8192), `common_good_probability` (≥ 7/8); `wrong_event_chance`, `shuffled_consequence_chance`, `passive_fresh_risk`; `treatment_beats_strongest_null`; `direct_supervision_beats_reward` | null-control template for reward-only claims | four tasks |
| `ContinualAssociationLineage` (SH05) | `good_run_probability`, `acquisition_probability`; `B_retains_A`; `eight_revision_readable`; `every_revision_prefix_retains_B`, `restart_then_B` | toy acquire, retain, revise, restart | one-line header |
| `ContinualAssociationControls` (SH05) | `sh05_same_learner_finite_contract` (≥ 87/256); `mismatch_opens`, `matched_success_no_permission`; `lookup_strictly_beats_final_sampled`; `no_write_chance`, `full_shuffle_chance`, `collision_cannot_both_learn` | toy Gate rungs; the canon one-mismatch gate (superseded by E01) | 1/2048 margins |
| `RepeatedAssociationAdmission` (SH05) | `initial_all_paths`, `physical_all_paths`; `accepted_good_improves`; `saturation_requires_high_alignment`; `stored_capacity`, `unpack_pack` | toy guarded write | header "unreviewed" although its nodes are registered proven |
| `ExecutableAssociationKernel` (SH01, SH05) | `polynomial_refines`, `step_refines`, `train_refines`, `guarded_refines`, `run_refines`; `decode_encode` | executable integer kernel | no node |
| `ExecutableAssociationController` (SH05, SH06) | `sense_refines`, `tick_refines`, `series_protected`; `query_observe_grant`; `wire_round_trip`, `restart_exact` | executable port and checkpoint | logical wire; no node |
| `SubstrateHybridLearningRegistry` | 23 node records over 12 modules (SH-01 to SH-05) | registry only | header says thirteen owners |

### G5. Marking, filing, race, homes and sibling search (21 files)

Where a reading becomes an answer. The group explains why families grow (`MarkingSpread`), why the distance home stops
discriminating at 32 contexts (`HomeDilution`), the ideal bounds the organism misses (`SiblingSearch`: at most 4 homes per
target), and how near siblings sit to co-lighting (`SiblingFold`). The race itself is proved nowhere: every file treats
it as an argmax (`CompetitiveLatch` scope).

| file | what it proves | organism link | scope |
|---|---|---|---|
| `MarkingSpread` | `deltaStep_inner` (one write on a moves the match on b by η(y−⟨W,a⟩)⟨a,b⟩); `spread_from_zero`; `marks_iff` (from an empty row one failure marks b iff θ ≤ η⟨a,b⟩); `shared_overlap` (the overlap of two readings is the shared part's power s²); `centered_inner_ne`, `centered_reading_inner`, `centered_spread_pos` (centered, a failure raises the other contexts by η/(n−1)); `organism_marks` (η = 1/2, θ = 3/20: overlap ≥ 3/10 marks); `counted_failure_lowers`; `as_built_protects` (overlap ≥ 53/100 protects a sure answer; exact line 12/23); `centered_failure_raises` (centered, no protection) | marks, sibling search, row_center (DESIGN 11.143, 11.180-11.181) | one write from an empty row; one shared part plus orthonormal private parts |
| `HomeDilution` | `row_length_sq_le`; `foreign_home_ge`, `wide_row_calls_home`; `organism_dilution` (d0 = 2/5: a row spread over ≥ 7 contexts calls every foreign failure home); `home_antitone`, `home_eq_one` | failure_home gate at 32 contexts (DESIGN 11.117; d345c) | one row; orthogonal contexts; shares given |
| `HomeGatedFailure` | `foreign_keeps`, `home_is_ungated`, `gate_between`; `gated_never_falls`; `two_foreign_cross`, `organism_two_cross`; `organism_specialist_crosses` | failure_home gate (DESIGN 11.114; d335, d336) | assumes h = 0 on foreign failures, false for wide rows (`HomeDilution`) |
| `SiblingSearch` | `visit_nodup`, `visits_nodup`; `fold_bound` (at most one memory per answer); `search_cost` (≤ answers − 1 wrong tries per context); `organism_bounds` (4 answers: ≤ 4 memories per target, ≤ 3K failures per cue) | sibling search (DESIGN 11.118; d346) | ideal: marks never stale, sure memories; measured families hold 6-14 homes |
| `SharedSearchCost` | `markCount_visit`, `marks_subset`; `search_total_le`; `shared_cost`; `organism_shared_cost` (≤ 12 wrong tries per cue with class-shared marks), `organism_unshared_cost` (≤ 96 at K = 32) | class-level marks (DESIGN 11.122; d350) | perfect shared chord assumed; arithmetic over supplied bounds |
| `SiblingFold` | `sibling_lights_iff` (a same-key sibling lights iff its gain exceeds bar/D); `organism_ceiling`, `organism_fold` (bar/D in (1.01, 1.02)); `fold_owner`, `folded_bank_lights_one` (groups need (2m−1)μ < 1); `distance_penalizes_fold` | same-key siblings and folding (DESIGN 11.116-11.117; d345) | the lit-iff-drive bridge is a hypothesis never instantiated |
| `ContextCapacity` | `mismatch_separates`, `bar_exact` (a bar between μ+ε and 1−ε fires exactly on foreign contexts; ≤ K−1 splits); `welch`, `welch_max`; `group_separates`; `contrastive_shorter` | context rows, split on mismatch (DESIGN 11.106, 11.110-11.112) | real vectors; race not modelled |
| `ContextGain` | `quiet_retreats`, `veto`; `threshold_anti`, `lit_mono`; `floor_two_sided`, `organism_two_sided` (owners 0.65, spares 0.25: F1 and F2 safe); `organism_quiet_safe` | context applied as an input gain (DESIGN 11.106, 11.109-11.111) | the headline is about excitability; only `floor_two_sided` and `organism_two_sided` describe the input gain the organism uses |
| `CompetitiveLatch` | `load_is_parameter_shift`; `quiet_persists_under_more_load`; `coexistence_room` (δ/k < disc/(4s) = 0.05 for the W1 unit); `excitation_widens_room` | winner-take-all among latched registers (DESIGN 11.13, 11.18) | the race is not proved; its linear-J reading is corrected by `CooperativeExcitation` |
| `CooperativeExcitation` | `linear_pair_energy`, `linear_quiet_rate`; `cooperative_pair_energy`, `cooperative_quiet_rate`; `cooperative_widens_room`; `excitation_decoupling` | proposed cooperative term, absent from the organism (DESIGN 11.20) | in-phase escape path assumed |
| `DrivenLighting` | `phi_strictMono`; `lit_iff_drive`, `lit_iff_drive_quenched` (a unit is lit iff its drive h > r_th(I+q), r_th = 0.5257); `relight_of_strong_drive`; `held_out_below` | hidden-unit lighting and the reset quench (DESIGN 11.26, 11.35; d280) | steady states of one unit |
| `RaceCrossing` | `reaches_within`; `drift_ge_below`; `lights_within` (a unit lights by θ/(h−(1/5+I)θ): under 3 steps at h ≈ 22) | race timing (DESIGN 11.63; d284) | constant drive; no rivals or noise |
| `RaceFamiliarity` | `winner_passes_of_some_passes_equal`; `disagree_needs_lower_bar` | familiarity = "race" (DESIGN 11.64; bars 0.401 and 0.583) | race as argmax |
| `FeedforwardScreen` | `card_admitted_mul_lt_one`, `card_admitted_le` (fewer than 1/γ admitted at any size); `admitted_smul`; `admitted_eq_empty_of_crowd`; `rect_admitted_eq_singleton_iff_window` | screen_k (DESIGN 11.51-11.52) | static drives |
| `GapClearance` | `gap_energy_decays`; `decoupled_gap_decays`; `spectral_depth_decays`; `fixed_gap_grows_of_size` (a fixed depth 8 fails past about 638 hidden units) | gap between items (DESIGN 11.35-11.36; d280) | linearization; no inner bonds |
| `GapBonds` | `decoupled_bonds_clear`, `decoupled_bonds_grow`; `lit_branch_iff` (fold at μ = −1/4); `latch_survives_gap_iff` (a lit register survives iff its inner loop gain λ ≥ D − e_h − 1/4: 7.95 at depth 8, 9.95 under quench 10) | B8 lock-in (DESIGN 11.155(d)) | uniform-amplitude learned bonds assumed |
| `TopOneMarginStability` | `topOne_stable_of_winnerMargin` (a winner gap above 2δ keeps the winner under any δ score error); `topOneSelector_invariant`; `marginAuthorizedTopOne_select_iff`, `marginAuthorizedTopOne_abstains` | race winner under score error | δ supplied, not measured |
| `MarginStablePhysicalSelection` | `physicalSelector_eq_ideal_of_stateError`, `physicalSelector_eq_ideal_of_scoreError`; `physicalCandidatePair_eq_ideal_of_scoreError`; `physicalResidualSign_preserved` | physical selection (d282) | margins supplied |
| `Mouth` | `mouthCouplingEP`, `mouthCouplingEP_affine`; `wta_clean_winner_iff` (clean winner iff h1·h2 < g(h1−h2)); `wta_energy_gap`; `wta_nowinner_det` | the mouth: an EP-trainable winner-take-all readout | static; entry into the winner basin open |
| `StoreIndexRead` | `indexClaim_iff_excessRead`; `indexClaim_stable`, `excessDiff_err_le`; `indexRead_eq_reference`; `biasedCurrent_younger_wins`; `reentrantRead_eq_indexRead_of_noHop`, `reentrantRead_eq_reference` | v0.15 store index read and re-entrant beat (DESIGN 7.20, 8.6; d163-d172) | top-one on scores within an error |
| `SpineInhibition` | `modPower_line`; `inhEnergy_hasDerivAt_line`; `inhEnergy_grad_eq_organism` (the inhibition drift is minus the gradient of A_inh); `inhEnergy_nonneg` | between-register inhibition (A_inh admitted 2026-10-19) | directional derivatives; no dynamics |

### G6. Gates and the write gate (13 files)

When a memory may be rewritten: the evidence gate (digital CUSUM, leaky and physical forms), split crossings, the write
gate on predictable items, commit, and the sleep consistency gate. The digital half carries the only edges verified on
2026-10-15 that came from Lean derivations about gates (E01, with E02 and E03 supported).

| file | what it proves | organism link | scope |
|---|---|---|---|
| `ConfidenceGate` | `proven_opens_after_two`; `one_failure_never_opens`; `unproven_never_opens` (crude bound c0 < 0.24); `failure_keeps_fraction`; `opening_needs_run` | physical evidence gate (DESIGN 11.70-11.74) | one register; the exact line is 0.708 (`ConfidenceSurpriseGate`) |
| `ConfidenceSurpriseGate` | `surpriseRun_closed`; `org_never_opens_tight`, `org_opens_at_four`, `F_organism_le` (exact line c0 < 0.708); `split_no_refractory`; `depression_widens_gap` | crossing law and sibling split (DESIGN 11.98-11.100; d319-d320) | trial-indexed; outcomes given |
| `ConfidenceSurpriseUnits` | `fail_window`; `confFail_unique`, `surpFail_unique`; `organism_law` (failure: c' = 0.7c, s' = 0.8s + c); `beta_pos`; `reward_discharge` | evidence variables as units (DESIGN 11.103) | the channel is a switch; unit noise not modelled |
| `CrossingScaling` | `conf_window_le`; `organism_needs_three` (reaching 0.708 within six outcomes needs ≥ 3 rewards); header-only 20/K³ | split at a confidence crossing (DESIGN 11.98-11.106) | the 20/K³ consequence is not a theorem |
| `EvidenceGatedRevision` | `stat_eq_inc_mul_run`, `opens_iff_run`, `liveness`; `window_all_fail`, `gate_window_le_alpha`, `one_mismatch_window`; `example_latency` (k = 2); `barrier_gate_correspondence`, `unanimous_pass`, `unreliable_pass_le` | reset-CUSUM gate of v0.10 (E01 verified, E02 supported) | known ε; per window; the barrier law a receipt |
| `EvidenceGatedScaling` | `population_threshold`, `population_gate_le_alpha` (k ≥ log(NT/α)/log(1/ε)); `example_trillion_memories` (k = 10); `overlap_tail`, `capacity_dimension` (d ≥ 2 log(P/α)/t²); `leaky_run`, `leaky_opens_implies_plain`, `leaky_never_opens`, `leaky_eventually_opens` | gate and key scaling (E03 supported) | independence; real part of the overlap only |
| `LeakySurpriseGate` | `leakyStat_eq`; `leaky_open_imp_cusum_open`; `leaky_liveness`; `leaky_never_opens` | per-register surprise variable (DESIGN 11.54 §2c) | trial-indexed |
| `OrganismEvidenceGate` | `vstat_le_run`, `vopens_needs_run`; `veventually_opens`, `tau_design_rule` (needs the maximum interval); `safety_under_overestimate`, `floor_forces_kmin`; `other_reward_implies_fail`, `stable_no_other_reward` | learners v0.11-v0.13 gate | the Laplace ε̂ is not shown to overestimate; τ is set from the mean interval |
| `GateEcho` | `count_le_of_no_two_adjacent`; `gated_echo_count` (echo gated: n/2 of n suppressed); `open_echo_count` (echo open: n−1 of n); `delta_single_row`, `delta_single_other` | write gate's expectation held in fast bells (DESIGN 11.146, 11.155) | combinatorial; successor learning not shown |
| `PhysicalCommit` | `physCommitted_smul_iff`, `depress_uncommits`, `failure_uncommits`; `failure_survives_iff` (P ≥ 2Psat); `misaligned_not_physCommitted`; `supersede_stop_le`, `supersede_band_straddles`; `RegState.run_inv`, `RegState.commit_below_breaks`, `committed_failed_gap` | v0.15 physical commit bit (d175-d178) | Psat measured, not an EP fixed point |
| `CoherenceGatedPlasticity` | `drift_pos_iff`; `locked_projection`; `projection_le_resultant`; `noisy_unanimous_resultant_ge` | v0.9.1-v0.9.2 consistency organ (E07 no measured effect; E08 negative) | averaged dynamics; noisy votes give only a lower bound |
| `ConsistencyThreshold` | `dissent_bound_lt_full`; `midpoint_separates`; `z4_resultant_le`; `count_bound` | ρ*(N_eff) rule (E06 supported) | exact Z4 votes |
| `SpineCoherenceGate` | `locked_cos_sum`; `clr_locked_sum`; `clr_locked_pos_iff` (the replay threshold is the CLR fixed-point relation 2λK/R0(K)) | sleep-replay rule organ (D18-D19) | cycle-averaged, K fixed per cycle |

### G7. Keys, selectivity and familiarity (10 files)

Keys, matches and familiarity, mostly from the v0.10-v0.15 learner (registers with keys). Proved: the match law S(n)
(`L1Law`, `PrototypeCentroidLaw`), key maturity and drift (`HebbianTrace`, `TraceMaturity`), familiarity as one current
threshold or as the depth of a binding well (`FamiliarityGate`, `SpineFamiliarity`, `SpineRead`). Keys still exist in the
current organism (keys.py), so `HebbianTrace` and `TraceMaturity` apply directly.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `HebbianTrace` | `cos_nondecreasing`; `trace_step_is_running_mean`; `direction_shift_le` (a foreign hearing turns a key with n hearings by ≤ 2/n) | keys.py Hebbian trace (DESIGN 11.37) | one key row |
| `TraceMaturity` | `trace_size_le`; `trace_size_ge`; `count_between` (the trace's size pins its number of hearings) | MATURE_AFTER = 8 (DESIGN 11.38, 11.64; d283) | phase-locked hearings assumed |
| `FamiliarityGate` | `keyMatch_nonneg`, `keyMatch_le_one`; `rawCurrent_threshold_iff`, `registerCurrent_threshold_iff` (familiarity is one fixed current threshold νμθ); `familiarDecision_eq_of_margin`; `exclusiveRead_eq_routed`, `exclusiveRead_eq_routed_of_exact` | familiar/novel decision (d158, d132) | top-one selector; row and cue norms are code facts |
| `SpineFamiliarity` | `registerEnergy_ge`, `registerEnergy_locked`; `familiarity_is_min_energy` (the match is minus the ground-state energy); `star_energy_eq_register`; `localSpawnEnergy_eq_star` | familiarity statistic on the spine | the organism computes it digitally |
| `SpineRead` | `bindingEnergy_eq_spine`, `binding_depth`, `keyMatch_eq_spine`; `failure_depression_uncommits`, `organism_failure_uncommits` (needs ρ > 1 − 1/√2); `protected_nearCopies_resolved`, `tolerance_bound_tight`, `nearCopy_excluded_iff`; `organism_tolerance` (0.05 against the bound 0.0513), `organism_familiarity` (0.5 against 0.5127); `noisy_band_empty`; `mixedKey_favours_majority` | v15 gated_read tolerances, near copies, un-commit | R² ≥ 0.7456 is a receipt; expected values |
| `L1Law` | `sLaw_eq_moment_ratio`, `sLaw_one`, `sLaw_le_sqrt`, `sLaw_strictMono`; `rawRead_prefers_larger`; `organism_raw_read_gap`; `excessRead_unbiased`, `excessRead_nearCopy` | v0.15 nearest-memory read (READ_EXCESS) | expected matches; uses f = 2/3 where `MaskOverlap` proves 11/16 |
| `MaskOverlap` | `w1_overlap_fraction` (f = 11/16); `sum_card_inter_powersetCard` | L1 law's f for the W1 world | overlap fraction only |
| `PrototypeCentroidLaw` | `S_law_eq`, `fresh_match_sq`; `member_match_sq`, `in_sample_bias_pos`; `S_law_mono`; `S_law_lt_sqrt_c` | running-centroid prototypes (v0.12-v0.13; E05) | equicorrelated overlaps only (E10 negative beyond them) |
| `DuplicateHygiene` | `keyOverlap_eq_moment_ratio`; `copyOverlap_eq`; `mergeBoundary_separates` | d202 duplicate hygiene (DESIGN 9.15) | expected overlaps; sampling spread not modelled |
| `FrameGaugeNegative` | `lift_preserves_overlap`, `lift_preserves_gram`; `crosstalk_gain_complex`, `mixture_fixed_point`; `complexTwist_singlePattern`, `singlePattern_holonomy_zero`; `vmLogLik_eq_key`, `vmLogLik_sub` | frame-sector negative (v15 DESIGN 9.5) | the header names two theorems that do not exist (see (e)); SU(2) gain 3/4 supplied |

### G8. EP, couplings and the spine (105 files)

The physics that learning rests on: equilibrium propagation (the finite-temperature identity, nudge bias and noise, the
finite-time write), what couplings can store (reciprocal energy only; direction lives in twists, typed ports or
currents), the spine's definitions and rooting lemmas, the coherence-capital and ascent laws, a non-abelian sector, and
a large CLR coupling-learning side line (45 files) that does not touch bells or rows.

**G8a. EP, settling and the write (15)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `FiniteTempEP` | `gibbsTilt_hasDerivAt` (nudge response = −β·Cov); `gibbsLossGrad_hasDerivAt`; `finiteTempEP` (loss gradient = minus the nudge response); `gibbsCov_symm` | EP two-phase contrast (E25: no measured effect) | finite ensemble; Gibbs state assumed settled |
| `GibbsEntropy` | `gibbsMean_hasDerivAt` (d⟨u⟩/dβ = Var); `gibbsVar_nonneg`, `gibbsMean_monotone`; `gibbsEntropy_hasDerivAt`; `gibbsEntropy_antitoneOn` | upstream of the EP files | finite ensemble |
| `HellmannFeynman` | `gibbsFree_hasDerivAt` (dF/dK = −⟨∂_K u⟩); `gibbsFree_linear_hasDerivAt` | K learning as free-energy descent | β ≠ 0 |
| `GroundedLaplacian` | `grounded_quadform_posDef`; `kuramotoLine_secondDeriv`; `kuramoto_clamped_hessian_posdef`; `kuramoto_coherent_critical_strict` | EP precondition: a nondegenerate free minimum | quadratic forms only; reaching the point is open |
| `GduPrecondition` | `transitionForm_symm_of_energy`, `transitionForm_symm_of_kuramotoEnergy`; `kuramotoEnergy_contDiff`; `transitionMatrix_isSymm` | GDU clause 1: symmetric settle Jacobian | symmetry only, not the GDU theorem |
| `BindingRelaxation` | `restrictedEnergy_hasGradientAt`; `binding_omegaLimit_subset_critical`; `binding_unique_critical_of_strictMonoGrad`; `kuramoto_binding_omegaLimit_subset_critical` | cue clamp then settle | needs a Flow; convex branch for uniqueness |
| `BindingContraction` | `binding_omegaLimit_indep_of_init`; `fixedpoints_ne_of_nondegen`; `restrictedGrad_sub_offset`; `clamps_separate_of_nondegen` | the settled state is a function of the drive | monotone-gradient branch assumed |
| `BindingSettledState` | `binding_omegaLimit_eq_singleton`; `binding_settledState_indep_of_init`; `restrictedKuramoto_settledState_indep_of_init` | settled state | nonemptiness and containment explicit; no node |
| `CenteredEPRefinesTwoSlotProtectedUpdate` | `protectedTwoSlot_finiteTempEP`; `centeredEP_physicalUpdate_sub_regularizedProtectedUpdate` (eight named debts); `norm_centeredEP_physicalUpdate_sub_regularizedProtectedUpdate_le`; `protectedReadoutPath_preserves` | EP write versus ridge-protected write | conditional decomposition |
| `EngineRuntimeBridge` (frozen) | `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` (K_Lean = K_runtime/2); `centeredFiniteEP_decomposition`; `centeredSettleError_abs_le` (settle error amplified by 1/nudge); `epMeasurementState_safe`, `epUpdateState_trainable_iff` | Rust engine EP scheduler (E26: no nursery change) | a contract, not conformance |
| `EPAlternation` | `inert_gain_flow_eq_symmetric`; `ep_premises_of_inert`; `alternation_no_leak` (EP measured only in gain-off slots sees the never-actuated reciprocal field) | EP beside a directed drive; continuous operation | field equalities only; no node |
| `EPWriteGrowth` | `relax_le_drift`, `relax_le_eq`; `firstWrite_le_drift`, `firstWrite_lt_equilibrium`, `firstWrite_equilibrium_ratio` (the first write is 0.31 of equilibrium at T = 0.05); `twoCue_le_coherent`, `extraWrite_lowers_iff`, `newcomer_lowers_owner`; `regref_increment`, `crm_keeps_proportional` | organism EP write on output bonds (DESIGN 8.9; d175-d182b) | linear small-pull regime |
| `NudgeNoise` | `estSym_eq`, `estSym_bias_le` (±β write: bias ≤ Mβ²); `estOne_bias_ge`; `symNoise_eq`, `symVar_double` (noise ∝ 1/β); `optimal_nudge_strict`, `small_nudge_costs`, `exists_optimal_nudge` (β*⁶ = v/(2M²)) | ±β EP write (DESIGN 11.83; nudge 4) | scalar estimator; M and σ² unmeasured |
| `EstimatorDescentMargin` | `estimator_inner_pos_of_error_lt_norm`; `loss_strictly_decreases_of_upperModel_alignment`; `loss_strictly_decreases_of_estimator_error` | EP gradient estimates | no header; no node |
| `LangevinEstimatorRefinement` | `StagedEstimatorReceipt.observed_error_le_total` (six-term budget); `checkEstimatorTolerance_accepts_of_within`; `finiteGibbsEstimator_refines_finiteTempEP`; `quadraticBarrier_conditionally_bounds_escape` | EP estimator budgets | bookkeeping; its receipt types were never constructed (2026-10-15 audit) |

**G8b. Couplings: energy, symmetry, direction, gauge, the CLR law (15)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Cancellation` | `antisym_dsum_symm_zero`; `kuramotoEnergy_antisym_eq_zero`, `kuramotoGrad_antisym_eq_zero`; `kuramotoEnergy_eq_symPart`, `kuramotoGrad_eq_symPart` | directed association cannot live in the energy; Hermitian bonds (E22 verified) | symmetric-energy dynamics |
| `BondTwistAlgebra` | `twistedTwist_active`; `twistedWeight_inert`; `twistedBondEnergy_channel_split`; `twistedBondEnergy_summand_symm` | direction stored as a bond twist | n = 2 witness |
| `BondQuadrature` | `twist_eq_neg_force`; `quadrature_channels`; `quadrature_amplitude_asymmetry`; `kuramotoEnergy_eq_bondH_sum` | correlation versus current channels | leading harmonic, per bond |
| `EndpointArrowBlind` | `endpoint_write_symm_of_involution`, `endpoint_sin_write_symm_of_involution`; `path_write_asym_witness` | endpoint EP writes cannot learn order | no node |
| `CurrentMemorySeparation` | `reciprocalMemoryMatrix_symmetric`, `directedCurrentMatrix_antisymmetric`; `phaseOnlyCurrentField_phaseVelocity_memory_independent`; `overlappingRankOneMemoryWrite_changes_readout`; `not_every_nonzero_encoding_displaces_prior` | K-field memory versus directed current | supplied-coordinate control |
| `ReciprocalTwoSlotSuccessorRepresentation` | `reciprocalTwoSlotSuccessorRepresentation`; `oneSidedSwap_obstruction_and_simultaneous_recovery`; `noninjectiveSuccessor_has_reverseAmbiguity`; `reciprocalTwoSlot_finiteTempEP`; `antisymmetricSuccessorWeight_inert_in_KuramotoEnergy` | direction through typed ports | supplied maps, exact codes |
| `ReciprocalBackAction` | `torque_reciprocal`; `stationary_sin_le`, `pair_fidelity_of_clamp`; `deltaStar_stationary`, `deltaStar_tendsto`; `certifiedSignal_le`, `certifiedSignal_opt` | ×16 cue clamp (E20 supported; the quantitative rules, E21, negative) | single-site stationary balance |
| `Zeeman` | `zeemanEnergy_bddBelow`, `drivenEnergy_bddBelow`; `zeeman_hasGradientAt`; `zeemanEarMagEP`, `zeemanEarPhaseEP` | phase-clamp input (E19: legality, no measured gain) | diagonal field |
| `NullBroadcast` | `symUpdate_broadcast_null`, `symUpdate_globalScalar_null`; `eligibility_antisym`, `xyDrive_antisym`; `symUpdate_differenced_active`; `broadcast_kuramotoGrad_null` | a scalar reward cannot write symmetric K (E24: complied with by design) | linear algebra |
| `CLR` | `clrDrift_eq_neg_grad_vonMisesPotential` | CLR coupling law A_K | bulk channel; 2/π imported |
| `CLRCouplingFieldDynamics` | `selectedReciprocalCLREuler_symmetric`; `couplingVec_setReciprocalBond_eq_addressedDeltaUpdate`; `one_drift_forbids_two_distinct_targets`; `frozen_couplingVec_forbids_nontrivial_addressedUpdate` | bare CLR is target-blind | operator split |
| `Fiedler` | `fiedler_sum_zero` | none (the structural channel is budget-neutral) | one identity |
| `FiedlerEdgeIntegrity` | `edgeLaplacian_pairing_self`; `simpleFiedlerEdgeEigenbranch_derivative`; `finiteStep_positiveIntegrity`; `equalWeightK3_repeatedFiedler_edgeGap_not_unique` | none | eigenbranch hypotheses (Mathlib lacks Weyl) |
| `GaugeRooting` | `bondH_twist_periodic`; `no_substrate_bond_phasor_product`; `twistedBondEnergy_exactTwist_eq_shifted_kuramoto`; `matrixBond_scalar_eq_cos` | motivation of the triadic organ (E23 supported) | abelian sector |
| `GaugeCycleExactness` | `finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles`; `rootedTwistPotential_coboundary`; `exactRealTwist_closedWalk_sum_zero`; `triangleCurvatureWitness_not_exact` | none | complete graphs; no module docstring |

**G8c. Spine definitions and rooting lemmas (9)**: see also `SpineInhibition` (G5), `SpineCoherenceGate` (G6),
`SpineFamiliarity` and `SpineRead` (G7), `SpineNoise` (G11), `SpineStuartLandau` (G12), `SpineSU2` (G8f).

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Primitives` | definitions `Oscillator`, `Coupling` (no theorems) | spine carriers | `Coupling` is non-negative: no signed couplings |
| `Spine` | `energy_unit_eq_kuramoto`, `phaseDrift_unit_eq_neg_kuramotoGrad`; `clr_eq_clrDrift`, `clr_is_gradient`; `canonPhaseFlow_unit_eq_direct`, `canonPhaseFlow_symm_eq_half_phaseDrift`; `original_A_a_collapses`; `ampDrift_fixed_point` | spine laws A_H, A_φ, A_K, A_a, A_bound | definitions; unit amplitude |
| `SpineGauge` | `organism_energy_eq_twistedEnergy`; `organism_drift_eq_neg_gradient` (Hermitian C); `organism_angular_drive`; `gauge_invariance`, `twistedPhaseDrift_is_neg_gradient`; `removable_iff_flat` | the organism's complex coupling term | coupling term only |
| `SpineEP` | `energy_smul`; `gridUtility_eq_neg_energy`; `ep_on_spine_grid` | EP on the spine | one scalar strength; finite grid |
| `SpineDrive` | `energy_clamp_eq_driven`; `zeemanGrad_apply`; `phaseDrift_clamp_free` | sensory phase clamps | references held by the controller |
| `SpineClampBackAction` | `clamp_stationary_balance`; `clamp_stationary_sin_le`; `clamp_pair_fidelity` | cue clamp fidelity | torque bound B supplied |
| `SpineCoercivity` | `site_lower`, `pair_lower`, `triad_lower`, `drive_lower`; `slBody_bounded_below`; `body_bounded_below` (body energy ≥ −Σ siteM for every coupling C and triad T) | body legality (TG4; 2026-10-15 item 1) | a lower bound only; the docstring's integrability of e^(−H/T) is not proved |
| `SpineCoherenceAscent` | `energy_unit_eq_bondEnergy`; `freeCapital_eq_spine`; `phaseDrift_unit_eq_neg_phaseGrad`; `coherence_ascent_on_spine` | joint ascent law on spine objects | unit amplitude; deterministic |
| `SpineTriad` | `triTerm_line`; `triEnergy_hasDerivAt_line`; `triEnergy_grad_eq_force` | triad organ term (A_T admitted 2026-10-19) | directional derivative only |

**G8d. Coherence capital and ascent laws (14)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Capital` | `capital_eq_zero_iff`; `capital_deriv` (product rule); `capital_le_of_le` | C = I_φ·ρ | a definition; retired as capital of record 2026-11-11 (DESIGN 11.242) |
| `Ascent` | `gradientFlow_hasDerivAt`; `gradientFlow_descent` | generic Lyapunov descent | header calls PLM convergence unconditional (see (e)) |
| `UniversalCoherenceProduction` | `capital_deriv_eq_production`; `capital_deriv_nonneg_of_legal`, `capital_deriv_nonneg_of_structural_compensation`; `positive_capital_does_not_force_nonnegative_derivative`; `pasCapital_monotone_of_kuramotoFlow`, `clrPotential_along_drift_hasDerivAt`, `fiedler_structural_production_nonneg` | capital canon | conditional; refutes the canon's inference from positive capital |
| `AmplitudeJointCoherenceAscent` | `driven_joint_balance`; `sl_driven_dissipation`; `sl_joint_coherence_ascent`; `sl_driven_capital_balance` | Stuart-Landau units with drive | amplitude-weighted CLR is a proposed law, not the organism's EP |
| `JointCoherenceAscent` | `joint_dissipation`, `joint_descent`; `clrDrift_eq_mobility_form`; `joint_coherence_ascent` (free capital Σk cos − ΣU never decreases) | spine ascent law | phase-only; free capital, not C = I_φ·ρ |
| `JointCoherenceAscentExtensions` | `clr_coupling_pos`; `joint_coherence_ascent_on_interval`; `structural_coherence_ascent`; `fiedler_partial_eq_gap`, `fiedler_coherence_ascent` | spine ascent | Fiedler eigenbranch premises |
| `JointCoherenceConvergence` | `freeCapital_le`; `joint_capital_tendsto`; `joint_dissipation_integral_le`; `barbalat`; `joint_coherence_convergence` | spine ascent | equilibrium set only |
| `JointCoherenceConvergenceUC` | `coupling_le_of_initial`; `tendsto_ratio_zero`; `dissipation_uniformContinuousOn`; `joint_dissipation_tendsto_zero_unconditional` | spine ascent | global existence assumed |
| `ThermalJointCoherenceAscent` | `phase_capital_velocity`; `thermal_joint_dissipation`, `thermal_joint_coherence_ascent`; `thermalCapital_le_equilibrium`; `thermal_joint_ascent_hebbian` | monitor for thermal coupling learning | ascent is not survival (extinction below r = 8.2023 is a Python certificate) |
| `CoherenceCapitalThermodynamics` | `generalizedCapitalEntropyProduction_nonnegative`; `noInput_capitalChange_nonpositive`; `certifiedNoInputStep_has_zeroProduction`; `capitalStorage_requires_freeEnergy` | resource accounting for growth | calibration premise |
| `OscillatoryCoherenceCapitalGrowth` | `oscillatorCapital_gradientFlow_hasDerivAt`; `oscillatorCapital_gainControlled_hasDerivAt`, `directedCapitalRate_nonneg_iff`; `oscillatorCapital_gainControlled_deriv_neg_of_excessPower`; `acceptedProductiveStep_and_exactRollback` | none (the power budget of a directed rhythm) | richness fixed per epoch |
| `OscillatoryStructuralCapitalGrowth` | `npdBoundary_capitalNondecreasing`; `npdBoundary_capitalStrict_of_energyDecrease`; `depthIncrease_alone_does_not_force_capitalGrowth` | none | receipts |
| `PersistenceQualifiedRichness` | `scalarRichness_mono`; `protectedRank_extended_eq_succ`; `capital_mono_of_compensation`; `CompensatedRichnessReceipt.capital_nondec` | none | bookkeeping |
| `ProjectedAscent` | `saturated_ascent_tendsto_wall`; `scha_fixed_point_exists`; `scha_fixed_point_existsUnique` (carries hsharp, which `BesselTuran.scha_sharp` discharges); `reduced_l2_converges_and_pinned` | none | one-dimensional reductions |

**G8e. CLR coupling-learning witnesses: OSCILLATORY_SYSTEM_REALIZATION phases 38-51 (45)**. A side line: explicit
oscillator systems whose CLR coupling writes equal addressed delta updates, with selectors, ablations, process laws and
completion clocks. None models bells, rows or homes; nearly all nodes are unrooted. Read `TargetCausalTwoStepCLRWitness`
for the link to the rows' delta rule and `SizeParametricStarChainJointAdaptiveProcessLocal` for the one general lesson
(a local write gate suffices).

| file | what it proves | organism link | scope |
|---|---|---|---|
| `ExplicitOscillatorLearningWitness` | `explicitWitnessGuarantees`; `source_capital_strict`; `bidirectional_selection_incompatible_with_strict_energy_orientation`; ablations | none | existence witness |
| `ExplicitCLRCouplingLearningWitness` | `derivedCLRCouplingStepGuarantees`; `addressed_error_strictly_contracts`; `coherence_feedback_is_loadBearing`; `bareCLR_cannot_serve_two_targets_at_one_gain` | none | one operator-split step |
| `EightSiteThreeStarCLRWitness` | `first_step_loss_strictly_descends` (and second, third); `middle_write_strictly_activates_last_task`; `private_edge_deletion_kills_middle_retention`; `eightSiteThreeStarGuarantees` | none (multi-hop routing over shared bonds) | n = 8 only |
| `DegreeThreeStarChain` | `supportGraph_isTree`; `starCue_gram`; `n100_support_tree` | none | geometry; no node |
| `ThreeBondStarCLRCouplingFieldDynamics` | `selectedThreeBondStarCLREuler_symmetric` | none | definition plus symmetry |
| `MaskedCLRCouplingFieldDynamics` | `selectedAdjacentPairCLREuler_symmetric` | none | one theorem; no node |
| `NonorthogonalCLRCouplingLearningWitness` | `nonorthogonalTwoStepGuarantees`; `selector_switches_right`; `normMatchedOrthogonalControl_selector_stays_left`; `forced_reverse_CLR_order_commutes` | none | four sites |
| `NonorthogonalCLRCouplingLearningPhysics` | `nonorthogonalTwoStagePhysicalGuarantees`; `firstCLRWrite_strictly_changes_secondEdgeRate`; `second_withoutNudge_energy_increases` | none | staged rates |
| `TargetCausalTwoStepCLRWitness` | `targetCausalTwoStepGuarantees`; `first_representation_eq_addressedUpdate`; `oneAlignment_cannot_realize_both_targets` | substrate form of the rows' NLMS write | four sites |
| `TargetCausalTwoStepCLRPhysics` | `stageOne_nudgedEnergy_strictly_descends`; `targetNudgedRates_detailedBalance`; `second_withoutNudge_energy_increases` | none | staged rates |
| `TargetCausalTwoStepCLRJointProcess` | `targetCausalTwoStepCLRJointProcessGuarantees`; `desiredTwoStepPathPMF_exact`; `selected_reverse_not_admissible` | none | four sites |
| `TargetCausalFiniteRecordBudgetCLRProcess` | `controlledRow_conjugacy`; `trajectoryMeasure_desiredTwoStepCylinder_exact` | none | budget two |
| `TwoActualJumpAdaptiveProcess` | `controlledRow_normalized`; `advance_of_actual`; `finiteExitSumClock_frequency_positive` | none | two records |
| `FiniteRecordBudgetAdaptiveProcess` | `controlledRow_normalized`; `adaptiveFinitePathPMF_positive_terminal_tail`; `trajectoryMeasure_map_finiteSkeletonPrefix` | K-field writes as records (earlier line) | fixed capacity |
| `FiniteBlockAbsorption` | `survival_le_pow_div`; `expectedClockTail_le`; `completionClock_lintegral_le_of_certificate` | none | uniform minorization needed |
| `FiniteRankedProgressAbsorption` | `state_block_drift`; `expectedClockTail_le`; `completionClock_lintegral_le_of_ranked_certificate` | none | homogeneous row |
| `BoundedDegreeLearningGadgets` | `maskCue_gram_of_chainGeometry`; `maskCLREuler_selected_displacement`; `quarterTriangle_not_zeroAligned` | none (phase 50) | structural |
| `BoundedDegreeLearningGadgetCascade` | `cascadeField_eq_scheduledField`; `cascade_terminal_retention` | none | path-shaped masks |
| `BoundedDegreeLearningGadgetProcess` | `gadgetLaw_sharpGood_supported_closed`; `gadgetLaw_acceptedWrite_marked` ("marked" is not the organism's marks) | none | supported transitions |
| `TwoSquareLocalLearning` | `twoSquare_phase50_capstone`; `twoSquare_sharedRung_ablation_halts` | none | six sites |
| `SquareChainLocalLearning` | `finiteSquare_prefix_geometry`; `binary_hot_iff_ready`; `localUpdate_finiteLaw_equiv`; `ambient_locality_controls` | none (phase 51) | partial by its own header |
| `SquareChainInfiniteVolume` | `squareChain_phase51_capstone`; `finiteStoppedLaw_cylinder_convergence`; `no_uniform_total_noise_clock` (the total move rate grows with size: no global clock is size independent) | none | one-front initial domain |
| `SquareChainLearningLiveness` | `forcing_events_recur_ae`; `every_finite_prefix_reached_ae` | none | almost-sure reach only |
| `SizeParametricStarChainCLRWitness` | `actualField_eq_scheduledField`; `every_actual_task_strictly_retained`; `aggregateActualSquaredError_total_drop` ((20m+40)d²) | none | co-calibrated targets |
| `SizeParametricStarChainJointAdaptiveProcess` | `sizeParametric_joint_process_capstone` | none | fixed m |
| `...JointAdaptiveProcessAbsorption` | `sizeParametricStarChain_absorption_capstone` | none | sampled clock |
| `...JointAdaptiveProcessAsymptotics` | `linearCompletionBlockLength_eq` (5m+4); `linearCompletionClock_expectation_exp_quadratic_le` | none | non-sharp |
| `...JointAdaptiveProcessContinuousTime` | `directJumpGenerator_eq_phaseGenerator`; `directJumpRow_no_self` | none | generator identity |
| `...JointAdaptiveProcessContinuousTimeCompletion` | `sizeParametricStarChain_continuousTimeCompletion_capstone`; `directPhysicalCompletionTime_expectation_exp_quadratic_le` | none | exp((m+1)²) envelope |
| `...JointAdaptiveProcessDirectJumpAbsorption` | `directCompletionClock_expectation_exp_quadratic_le` | none | genuine jumps |
| `...JointAdaptiveProcessLocal` | `localWriteAdmissible_strictly_weaker` (a gate reading three local cosines admits more than the global table yet keeps replay); `localActualFieldAdapted_terminal_recovery` | none (lesson: write gates can be local statistics) | adapted histories |
| `...JointAdaptiveProcessLocalDirectJump` | `supportGraph_degree_le_three`; `localDirectExitIntensity_lower`, `localDirectExitIntensity_upper` | none | fixed budget |
| `...JointAdaptiveProcessLocalDirectJumpAbsorption` | `localDirectCompletionClock_expectation_polynomial_fifth_le` | none | O((m+1)^5) jumps |
| `...JointAdaptiveProcessLocalContinuousTimeCompletion` | `sizeParametricStarChain_localPolynomialCompletion_capstone`; `localDirectPhysicalCompletionTime_expectation_polynomial_fourth_le` | none | O((m+1)^4) physical time; no separation from the global gate proved |
| `...JointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility` | `localVolumeCoreAddressedUpdate_countCore_compatible` | none | one step |
| `...JointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility` | `localVolumeCountCoreRawGenerator_compatible` | none | raw generator |
| `...JointAdaptiveProcessLocalFixedBudgetCylinderCompatibility` | `localVolumeStoppedRawPhaseGenerator_coreCylinder_compatible` | none | raw generator |
| `...JointAdaptiveProcessLocalFixedBudgetSharpGood` | `localVolumeSharpGood_addressedPath` | none | deterministic paths |
| `...JointAdaptiveProcessLocalSelectedStarTrace` | `localSharpGood_acceptedWrite_selectedStar`; `localActualFieldAdapted_allows_outsideStar_write` | none | global selector |
| `...JointAdaptiveProcessLocalSelectedStarTraceContinuousTime` | `localSelectedStar_rawClock_quadratic_lower`; `localSelectedStar_physical_linear_lower` | none | lower bounds |
| `...JointAdaptiveProcessLocalVolumeRateStabilization` | `localVolumeAddressedRawRate_eq`; `canonicalInitial_directPhaseMarginal_succ_not_projective` | none | diagonal family |
| `OscillatorLearningRealizationBridge` | `OscillatorLearningRealization.guarantees`; `OscillatorLearningRealization.addressedError_strictly_contracts`; `OscillatorLearningRealization.reverse_not_learningEvent_of_strict_energyDecrease`; `OscillatorLearningRealization.learningTrace_capitalMonotone` | none (learning on a thermal substrate needs an orientation gate) | learning predicate supplied |
| `OscillatorProcessLearningBinding` | `skeletonMeasure_firstTransitionCylinder`; `sourceClockedLearningCylinder_probability_positive`; `processLearningGuarantees` | none | positivity only |
| `OscillatorySystemRealization` | `OscillatorySystemRealization.validate_iff`; `CLRFiniteTempTaskRealization.expectedTaskLoss_alongCLRLine_hasDerivAt`; `OscillatorySubstrateRealization.total_flow_decomposition` | none | conditional interface |
| `OscillatoryPrimitiveGeneration` | `PrimitiveGenerationSpecification.generatedReceipt_sound`; `binaryCLRTask_generates_exactTaskDescent`; hostile controls | none | OSR-C2 stated, not proved |

(`...` abbreviates `SizeParametricStarChain`.)

**G8f. Non-abelian sector: SU(2), Lohe flow (7)**: the organism's body is U(1); only the embedded abelian sector meets it.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `MotherPrimitive` | `motherEnergy_u1_eq_kuramoto`; `motherEnergy_bond_symm`; `bondReTr_hasFDerivAt`; `tangentProj_tangent`, `tangentProj_idem` | one-primitive substrate vision | bridges deferred |
| `MatrixBond` | `matrixBond_reciprocal` | none | energy symmetry only |
| `NetworkComposition` | `hasGradientAt_quatEnergy_update`; `network_composition`, `network_composition_descent`; `su2_membership_tangent_certified` | none | quaternion coordinates only |
| `BridgeRiesz` | `bondReLin_eq_frobReInner`; `bondReTr_hasGradientAt` | none | flat ambient matrix space |
| `BridgeSU2` | `tangentProj_linearIsometryEquiv`; `toMatrixℂ_tangentProj`; `frobReInner_toMatrixℂ` | none | via R⁴ |
| `BridgeLohe` | `loheRHS_eq_neg_tangentProj` (the non-circular content); `lohe_rhs_eq_induced_metric_gradient`; `induced_metric_lohe_flow_eq` (rescoped as circular) | none | no flow existence |
| `SpineSU2` | `su2Energy_embedState`, `su2Flow_embedState`; `su2Flow_eq_neg_constrainedGradient`; `su2Flow_retractionStep_mem_SU2` | none (organism is U(1)) | velocity fields at one state |

### G9. Identity and coherence meters (12 files)

Identity tests (near copy versus revision), their statistics, and the coherence meters (PAS, NPD, mode fingerprints).
The identity statistics belong to the v0.12-v0.15 learner; the meters belong to the program's coherence instruments.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `IdentityInformationLimit` | `decision_gap_le_tv` (Le Cam two-point bound); `identity_tradeoff`; `splitBudget_exact`; `allPass_ge` | near-copy split (R4) versus revision (R5) (DESIGN 9.5, 9.10; d211) | any rule; no statistic shown to attain it |
| `IdentitySpending` | `runWeight_hasSum`, `runBudget_hasSum` (Basel weights 6/(π²r²)); `runBudget_le`; `familywise_le` | identity family-wise budget (DESIGN 9.14; d200) | conditional on each run's level |
| `PermutationTest` | `perm_pvalue_valid`, `perm_pvalue_le_alpha`; `alpha_spending_le`, `organism_split_schedule_le`; `perm_look_dead`, `organism_early_looks_dead` (with 199 relabelings the 0.002 looks never fire); `organism_schedule_attainable_1999`; `consolidated_first_look_dead` | v0.14 split test (edge E30) | validity, not power |
| `OrganismStatisticalTests` | `identity_test_alpha`; `chance_pair_coheres_le`, `example_w1_chance_pair` (< 0.14 at d = 16); `degrading_sleep_accept_le`, `example_acceptance` | V012e identity test, V013 coherence filter and sleep acceptance (the 2026-10-15 MISMATCH, relabelled PARTIAL) | independence; known μ and σ |
| `ModeMap` | `plmFingerprint_lipschitz`; `plmFingerprint_phase_shift`, `plmFingerprint_perm` | none (LT-15 mode extraction) | not split-invariant |
| `MassWeightedModeMap` | `massWeightedFingerprint_conservative_refinement` (invariant under conservative split and merge); `massWeightedFingerprint_phase_shift`, `massWeightedFingerprint_perm` | an identity that survives growth by splitting | algebra; no node |
| `PhaseAlignmentInstantiation` | `deployedPasSingleBand_sq_eq_neg_kuramotoEnergy`; `pasPerBand_mean_sq_eq_mean_normalizedEnergy`; `pasMultiBand_sq_le_mean_normalizedEnergy`; `deployedPasTwoBand_globalDenominator_collapse_counterexample` | PAS meter | real algebra of one pinned source |
| `NestedDepth` | `not_splits_of_coherent`; `splits_mono`; `npd_le`; `npd_eq_zero_iff` | NPD meter (τ* = R0(2/π)) | structural depth only |
| `NestedDepthProgress` | `npd_eq_npdProgress_add_shatterEnd`; `npd_eq_one_of_shatter`, `npdProgress_eq_zero_of_shatter`; `npd_twoCliques` against `npdProgress_twoCliques` | Meter v2 NPD repair | combinatorial layer only |
| `NestedAddressCount` | `addrCount_succ`, `addrCount_uniform` (M^d); `addrDepth_le_nodes` | NPD address ceiling (E27: no effect) | counts only; no node |
| `NestedFoldComplexity` | `balanced_depth_log_sandwich`; `contraction_depth_le_log`; `topOne_stable_of_pairwise_error`; `topOne_stable_of_foldErrorEnvelope` | NPD-Fold hierarchy | combinatorial |
| `NPDGeometricCoarsening` | `npdFold_locked_directed_aggregation`; `npdFold_locked_autonomous_of_lumpable`; `npdFold_approx_directed_aggregation` | NPD-Fold snapshots | bridge-bound |

### G10. Growth, capacity, recycling and transactions (15 files)

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Growth` | `localSpawnEnergy_polar`, `localSpawnEnergy_ge` (a spawn at the consensus phase is the energy minimum); `kuramoto_prune_energy`, `kuramoto_prune_free`; `differentiation_separates`, `differentiation_energy` | lattice-engine spawn, prune, differentiate; recruiting a spare home | two-site differentiation only |
| `KuramotoTopologyTransport` | `kuramotoEnergy_conservative_transport`; `kuramotoGrad_restrict_prolong_pushforward`; `parent_critical_of_child_critical` | splitting a site at growth (DESIGN 11.51-11.58) | static identities |
| `CyclicLRUThrash` | `lru_every_access_misses`, `lru_zero_hits`; `admit_hit_iff`; `hits_per_window_le` (any policy ≤ R hits per n-window); `admit_hits_per_window` | eviction guard (E15 no effect; adopted as V014u, E31) | strictly cyclic stream |
| `RegisterRecycling` | `lru_cyclic_always_misses`; `lruRun_eq_window`; `not_mem_window` | address() LRU recycling (d185) | a strict subset of `CyclicLRUThrash` |
| `ProtectedSubspaceGrowth` | `extendedProtectedSpan_finrank_eq_succ`; `extendedProtectedCue_card_le_finrank`; `protectedRankCapital_extended_eq_add`; `physicalCapital_mono_of_rankBridge` | none | rank-to-richness bridge assumed |
| `NurseryGrowthCertificate` | `idealGrowthCertificate`; `exactIdealGrowth_of_innovationMargin`; `robustMeasuredCapital_nondec`, `coherenceIntervalCertificate_certifiedStep` | Growth Gate certificates | finite data |
| `CertifiedCoherenceGrowth` | `legalityGate_capitalLegal`; `TwoSectorFlowLaw.capitalDerivativeNonnegative`; `regularizedProtectedInnovation_taskFit_and_protection`; `regularizedProtectedInnovation_physicalCapitalLegal_of_bridge` | Growth Gate transactions | bookkeeping; the task-to-capital seam is missing |
| `CalibratedDeviceLearningBridge` | `CalibrationHeader.accepts_eq_true_iff`; `settleAbortWithCalibration_invalid_kind`; `capitalLegal_of_calibratedIntervalMargin`; `calibratedDeviceBridge_closesCanonicalLeaves` | hardware track (parked) | supplied bounds |
| `PhysicalNurseryGrowthRefinement` | `physicalNurseryCertificateGate`; `heterogeneousSingleStep`; `physicalNursery_finiteTrace_core`; `exactFiniteSuppliedNovelPrefixStream` | none | conditional on receipts |
| `BoundedPhysicalUpdateRefinement` | `idealPhysicalUpdate_errorPropagation`; `finiteTrace_shadowing_le`; `physicalCapitalLegal_of_idealGain_margin` | a physical write shadowing the ideal one | data-only interface |
| `EnergyAccountedLearningStep` | `LearningEnergyLedger.total_nonnegative`; `energyChange_eq_sum_increments`; `energyChange_le_accumulatedLedger`; `accumulatedPhysicalWork_le_ideal_add_bridge` | energy ledger of a learning step | supplied entries |
| `TransactionalGrowthSemantics` | `abortFromFree_eq_base`; `settleAbort_logicalState_eq_base`, `settleAbort_certifiedRollback`; `settleAbort_exact_kind`, `settleAbort_unavailable_kind` | growth transaction: rollback or quarantine | header says scratch |
| `ThermalEpochCapitalLegality` | `CompensatedTwoSectorFlowLaw.capitalMonotone`; `ColdReconsolidationReceipt.capitalLegal`; `certifiedCredit_of_accepted`; `richness_increase_cannot_authorize_capital_drop` | sleep-acceptance pattern (E14: no effect) | certificates only |
| `NurseryTransactionInvariants` | `NurseryCheckpoint.restart_identity`, `NurseryCheckpoint.restart_learnedState`; `NurseryCheckpoint.learnFromAnswer_identity`; `NurseryCheckpoint.beginConsequence_owner_unique` | checkpoint seam for kill-and-restart (R1-R3) | pure reference model |
| `NurseryTransactionLifecycle` | `begin_abort_roundtrip`; `tryCommit_stale`, `tryCommit_wrongOwner`; `tryCommit_valid` | checkpoint seam | pure machine |

### G11. Noise, thermal and criticality (19 files)

The thermal law of the settle (`SpineNoise`: phys.T is the spine's T; zero Cartesian current for the organism's
Euler-Maruyama noise with real symmetric C), finite-state thermodynamics with fluctuation theorems (usable as
simulator self-tests), exploration heat, and the BKT/XY statics behind the 2/π constant. See also `ThermalReading` (G2)
for the reading's floor and `TraceInformation` (G1) for the Hopf floor.

**G11a. Thermodynamics and noise (11)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `FiniteMarkovThermodynamics` | `StrictProbabilityDistribution.relativeEntropy_nonnegative`; `StrictFiniteMarkovRates.entropyProduction_nonnegative`, `StrictFiniteMarkovRates.entropyProduction_eq_zero_iff_edgeBalance`; `StrictFiniteMarkovRates.relativeEntropyVelocity_eq_neg_entropyProduction` | none | full support |
| `FiniteNonequilibriumFreeEnergy` | `freeEnergy_sub_equilibrium_eq_relativeEntropy`; `thermodynamicNegentropy_nonnegative`; `equilibriumFreeEnergy_le` | none | finite isothermal |
| `FiniteNoisyOscillatorThermodynamics` | `SymmetricAttemptRates.log_boltzmannRates_ratio`; `finiteNoisyKuramoto_gibbsDetailedBalance`; `finiteNoisyKuramoto_relativeEntropyVelocity`; `passive_noisyKuramoto_capitalRate_nonpositive` | passive-run control | finite phase alphabet; calibration premise |
| `FiniteOscillatorFluctuationTheorem` | `Uniformization.Clock.preserves_detailedBalance`; `integral_fluctuation_theorem`; `finiteNoisyKuramoto_mediumEntropy`; `finiteNoisyKuramoto_integralFluctuationTheorem` | none | finite jump model |
| `SparseNoisyOscillatorThermodynamics` | `ReversibleSparseMarkovRates.entropyProduction_nonnegative`; `sparseNoisyKuramoto_localDetailedBalance`, `sparseNoisyKuramoto_gibbsStationary`; `passive_sparseNoisyKuramoto_capitalRate_nonpositive` | noise law of the thermal settle | finite states |
| `SparseOscillatorFluctuationTheorem` | `pathProbability_total`; `pathProbability_zero_iff_reverse`; `crooks_path_ratio_of_supported`; `sparseNoisyKuramoto_integralFluctuationTheorem` | simulator self-test: E[e^(−Σ)] = 1 | finite paths |
| `SparseKuramotoGibbsLimitBinding` | `pushedFiniteKuramotoGibbsLaw_eq_productGridKuramotoGibbsLaw`; `sparseKuramotoRates_nominate_finiteKuramotoGibbsEquilibrium`; `dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw` | none | weak limit of equilibrium laws |
| `ContinuumThermodynamicLimitTransfer` | `ThermodynamicScalarLimits.continuumLaw`; `dyadicSparseKuramoto_continuumLaw`; `finitePathFluctuationMoments_limit_eq_one` | none | convergence receipts |
| `TorusHaarGibbsLimit` | `gridLaw_integral_error`; `dyadicProductGridGibbsLaw_tendsto_torusHaarGibbsLaw`; `gridLaw_mutuallySingular_haar` | none | weak convergence, not KL |
| `SpineNoise` | `eq_jumpRate_of_detailedBalance`, `gibbsLaw_stationary`; `noise_hTheorem`, `noise_fluctuation_law`; `thermal_coherence_ascent_on_spine`; `organism_zeroCurrent`, `organism_clamped_zeroCurrent`; `epEnsemble_eq_gibbsLaw_mean` | the organism's Langevin settle noise | real symmetric C ≥ 0; no amplitude noise |
| `ExplorationHeat` | `fixed_window_iff`; `graded_meets_both`; `heat_needed` (h ≥ κ(T0)/ε); `confidenceHeat_one`, `confidenceHeat_zero`, `confidenceHeat_antitone` | explore_heat and confidence heat (DESIGN 11.79; d300-d304) | per-unit phase law |

**G11b. Criticality and the BKT statics (8)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `BandEdge` | `band_edge_is_KBKT`; `band_edge_D_high`; `tau_star_coherent_pos` | none (the legality band, not the bell bands) | 2/π imported |
| `EntropySpectrum` | `massGap_eq_neg_log_R0`, `R0_eq_exp_neg_massGap`; `susceptibility_eq`; `zpe_hasDerivAt`, `zpe_eq_integral` | none (LT-57) | Bessel core |
| `McBryanSpencer` | `mcbryan_spencer_shift_re`; `mcbryan_spencer_pointwise`; `mcbryan_spencer_two_point_bound` | none | contour shift `hshift` assumed |
| `NelsonKosterlitz` | `nk_jump_value`; `nelson_kosterlitz_jump`; `nk_squeeze` | none | conditional; 2/π imported |
| `VortexMarginality` | `vortex_marginality`; `edge_law_pinned`; `two_over_pi_balance`; `vortex_energy_minimizing` | none | 2/π imported |
| `GreenLog` | `latticeSymbol_le_normSq`, `latticeSymbol_ge`; `greenDiff_ge_continuum`, `greenDiff_le_continuum` | none | lattice-to-continuum pinch |
| `FiniteTorusPowerEnvelope` | `normalizedGreenDiff_ge_continuum`, `normalizedGreenDiff_le_continuum`; `greenKernel_power_sandwich`; `spatialCorrelation_le_power` | none | log-band receipt |
| `WeylDenominator` | `gS1_strictAnti` (R0(K)/K strictly decreasing) | none | abelian half only |

### G12. Oscillators, limit cycles, clocks and continuous time (48 files)

What exists for continuous operation. Reciprocal frozen-amplitude phase flows (free or clamped) have only equilibria in
their ω-limit sets, so they cannot carry a limit cycle (`KuramotoFlowGlobal`, `RestrictedKuramotoFlow`). Directed
couplings and Stuart-Landau rotation have no scalar potential and split exactly into gradient plus current
(`NonreciprocalFlow`, `StuartLandauReciprocalCLR`, `StuartLandauNoPotential`), with exact energy-rate accounting
(`StuartLandauEnergyRate`) and a gain threshold for sustained ascent. The only non-settling orbit is a neutral
rotation (`BoundedNonsettling`). No file proves a limit cycle, its stability, a phase response, or entrainment. The
36-file G12b chain is the stochastic clock of the thermal jump process, not a pacemaker.

**G12a. Oscillator flows and units (12)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Kuramoto` | `kuramoto_continuous`, `kuramoto_bddBelow`; `kuramoto_hasGradientAt`; `kuramoto_gradientFlow_descent`; `kuramoto_lasalle` | spine A_φ | header frontier list stale |
| `KuramotoFlow` | `kuramotoGrad_lipschitz`, `kuramoto_field_lipschitz`; `kuramoto_integralCurve_unique` | spine A_φ | header frontier list stale |
| `KuramotoFlowGlobal` | `kuramoto_exists_global_hasDerivAt`, `joint_cont`; `kuramotoFlow`, `kuramotoFlow_velocity`; `kuramoto_converges_to_PLMs` (every ω-limit point is critical) | spine A_φ: the reciprocal phase flow has no limit cycle | ω-limit inclusion, vacuous if empty; "UNCONDITIONAL" wording overclaims |
| `RestrictedKuramotoFlow` | `FiniteBoundedAutonomousField.flow`; `restrictedKuramotoFlow_velocity`; `restrictedKuramoto_omegaLimit_subset_critical`; `restrictedKuramoto_omegaLimit_indep_of_init` | clamped settle (EP) | no module header |
| `NonreciprocalFlow` | `directNonreciprocalFlow_no_scalarPotential`; `directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym` (gradient plus current); `kuramotoEnergy_directNonreciprocalFlow_hasDerivAt`; `directNonreciprocalFlow_strict_ascent`; `gainControlledNonreciprocalFlow_nonpositive_iff`; `nonreciprocalPowerWitness_gainControlled_rate` (rate −3 + 4·gain) | directed couplings; the self-loop (E22) | no stability, no limit cycle |
| `StuartLandauReciprocalCLR` | `slPotential_hasGradientAt`; `slFlow_eq_neg_grad_add_residuals` (gradient + rotation + directed residuals); `slFlow_eq_neg_grad_of_symmetric`; `fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad` | Stuart-Landau site | no invariant manifold |
| `StuartLandauEnergyRate` | `slPotentialGrad_inner_slFlow`; `slPotential_slFlow_hasDerivAt`; `abs_slResidualPower_le`; `slFlow_rate_nonpositive_of_residualPower_le` | energy accounting of a rhythm | instantaneous only |
| `StuartLandauNoPotential` | `slDirectedDiffusive_no_scalarPotential`; `oneSiteRotation_no_scalarPotential` | rotation and nonreciprocity have no potential | Euclidean C² only |
| `SpineStuartLandau` | `slLaw_is_gradient`, `slLaw_descent`; `slLaw_polar` (φ' = A_φ/a² and the radial law); `slRadial_eq_ampDrift`; `organism_hidden_unit_fisher`; `organism_drift_eq_slLaw`; `amplitude_coherence_ascent_on_spine` | the organism's unit amplitude law | real symmetric C; no existence or stability |
| `BoundedNonsettling` | `rotationOrbit_hasDerivAt`; `rotationDrive_rotationOrbit_ne_zero`; `protectedOrbit_memory`; `memoryConditionedDrive_orbit_ne_zero_iff` | positive control for continuous operation | a neutral center, not an attracting limit cycle |
| `AdlerRelaxation` | `adler_solution`; `adler_settled_iff` (within ε iff t ≥ (1/g) log(abs(u0)/tan(ε/2))); `sin_two_arctan` | recall window (DESIGN 11.63) | one phase, constant drive |
| `EulerTrap` | `euler_grows_iff`; `escape_sq`, `escape_numbers` (explicit Euler escapes at r ≈ 3.83 for dt = 1/100); `rail_holds`; `rate_step_pos`, `rate_step_shrinks` | drift step of dynamics.py (DESIGN 11.145, 11.155(e)) | one unit, deterministic |

**G12b. Stochastic clock, jump process and continuum limit (36)**: the Poisson-clocked thermal chain of the dyadic
Kuramoto substrate, carried to exact finite-horizon laws, Dynkin identities and generator convergence. It stops before
tightness, martingale-problem identification and path-law convergence. No organism link.

| file | what it proves | scope |
|---|---|---|
| `ActualTimedOscillatorBinding` | `actualTimedMeasure_map_forgetTimes`; `actualTimedMeasure_map_count` (Poisson count); `actualTimed_phasorSquaredJumpVariation_transport_and_bound` | finite horizon |
| `ActualTimedOscillatorRestriction` | `actualTimed_restrictHorizon_restrictHorizon`; `actualTimed_stateAt_restrictHorizon` | pathwise |
| `ClockedFiniteWordLaw` | `clockedFiniteWordPMF_toMeasure_map_count`; `expectedSquaredJumpVariation_le` | no event times |
| `ClockedOscillatorIncrementBound` | `expectedSquaredJumpVariation_le_steps_mul`; `poissonClockedExpectedSquaredJumpVariation_le` | not tightness |
| `CountableMarkedLocalClocks` | `markedClock_independentIncrements`; `markedClock_noTies`, `markedClock_localFinite`; `finiteClock_thinningLaw` | local Poisson clocks |
| `DyadicClockedOscillatorBinding` | `dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le` | jump estimate |
| `DyadicKuramotoGeneratorDynkinBinding` | `cyclicSparseRateGenerator_eq_multivariateThermalGridGenerator`; `dyadicPeriodicGrid_prefixDynkin` | generator identity |
| `DyadicKuramotoLocalCharacteristics` | `cyclicGridSparseKuramotoRate_le_rateScale_div_mesh_sq`; `canonicalDyadicKuramotoClock_frequency_mul_mesh_sq`; `exists_uniform_dyadicPhasorRateDrift_bound` | statewise |
| `FiniteFourierGeneratorAlgebra` | `finiteFourierTotalizedOperator_stable`; `actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage` | algebraic |
| `FiniteFourierTaylorEnvelope` | `finiteFourierUniformTaylorEnvelope`; `finiteFourierGenerator_dyadic_eventually_uniform` | trigonometric polynomials |
| `FiniteGridDynkinMartingale` | `dynkinIncrement_conditionalMean_zero`; `dyadicSparseKuramoto_Dynkin_expectation_zero` | finite chain |
| `FiniteMarkedJumpCensor` | `skeletonMeasure_rawMarked_exact`; `firstStoppedIndex_lintegral_eq_expectedActiveOccupation` | no censored kernel despite the name |
| `FinitePeriodicGeneratorConvergence` | `finiteThermalGridGenerator_dyadic_tendsto`; `eventually_all_coordinateGenerator_errors_lt` | pointwise |
| `FinitePhaseGridGeneratorConsistency` | `localJumpGenerator_eq_centralDecomposition`; `finiteGridGenerator_error_bound`; `cyclicGridSparseKuramoto_gibbsDetailedBalance` | remainders are hypotheses |
| `FinitePushedRateJumpProcess` | `jumpGenerator_eq_rateGenerator`; `exitHolding_isProbabilityMeasure` | finite stopped |
| `FinitePushedRateJumpProcessClock` | `skeleton_seeds_independent`; `seededJump_nonexplosive_ae` | no cadlag |
| `FiniteRangeLineGraphicalProcess` | `barriers_unbounded_ae`; `graphicalProcess_measurable_cadlag`; `graphicalProcess_local_unique` | radius-one rules on N |
| `InfiniteClockedFiniteShadow` | `waitSequenceMeasure_map_elapsedCount` (Poisson); `actualInfiniteClockedMeasure_map_finiteWordShadow` | untimed shadow |
| `InfiniteClockedMarkovProcess` | `skeleton_prefix_next_factorization`; `waitCoordinates_iIndep`; `infiniteClockedMeasure_nonexplosive` | scope fence stale |
| `OrderedArrivalFiniteShadow` | `ordered_and_sorted_map_forgetTimes_eq`; `conditionalOrderStatisticsIdentity_zero` | scope fence stale |
| `OrderedArrivalOrderStatistics` | `conditionalOrderStatisticsIdentity_one`; `conditionalOrderStatisticsIdentity_of_higherOrderRenewal` | scope fence stale |
| `OrderedArrivalOrderStatisticsTwo` | `conditionalOrderStatisticsIdentity_two`; `prod_pairDiagonal_null` | scope fence stale |
| `OrderedArrivalOrderStatisticsAll` | `conditionalOrderStatisticsIdentity_all`; `map_sortedTimes_pi_eq_factorial_restrict_monotone`; `higherOrderSortedUniformRenewalEquationFromTwo` | clock only |
| `OrderedArrivalFiniteShadowEquality` | `orderedArrivalShadowMeasure_eq_sortedTimedFiniteWordMeasure`; `actualOrderedArrivalShadowMeasure_eq_actualSortedTimedFiniteWordMeasure` | fixed horizon |
| `OscillatorContinuumRestingPoint` | `restingPointBundle`; `exists_restingPointBundle`; `Parameters.pushedEquilibriumLaw_tendsto_torusHaarGibbs` | marginals, not path laws |
| `OscillatorPathTightness` | `TightIdentifiedUniqueCertificate.tendsto`; `polygonalInterpolation_lipschitz` | tightness of the chain not proved |
| `OscillatorProcessLimit` | `WeakProcessLimitCertificate.tendsto`; `WeakProcessLimitCertificate.continuous_observation_tendsto` | abstract seam |
| `PeriodicPhaseGridRemainder` | `fourErrorTotal_dyadic_tendsto_zero`; `periodic_forward_seam_value` | generator consistency |
| `PhysicalTimeDynkinLaw` | `integral_bernsteinBasis`; `physicalOccupation_expectation_eq_prefixIntegral`; `actualPhysicalRateCompensated_expectation_zero_nonnegative` | expectation identity |
| `PoissonClockedDynkinLaw` | `clockedRateCompensated_expectation_zero`; `timedRateCompensated_expectation_zero` | skeleton only |
| `TimedFiniteWordLaw` | `timedFiniteWordMeasure_map_forgetTimes`; `timedFiniteWordMeasure_map_count` | finite horizon |
| `TimedFiniteWordRestriction` | `restrictHorizon_restrictHorizon`; `naive_first_elapsed_label_need_not_survive` | pathwise |
| `TimedFiniteWordLawProjectivity` | `fixedStepPathPMF_map_prefix`; `fixedCountTimeLaw_survivorEvent`; `poisson_binomial_atom_factorization` | ingredients |
| `TimedFiniteWordLawFullProjectivity` | `attachTimesKernel_map_restrictHorizon_eq_labelSum`; `poisson_horizon_thinning_tsum`; `fixedCountTimedWordMeasure_map_restrictHorizon` | fixed count |
| `TimedFiniteWordLawFinalProjectivity` | `timedFiniteWordMeasure_map_restrictHorizon` (an exact projective family on 0 < S < T); `timedFiniteWordMeasure_eq_poisson_fixedCount_sum` | interior horizons |
| `UniformTorusGeneratorConsistency` | `multivariateThermalGridGenerator_error_le_uniformMajorant`; `dyadic_physical_rates_positive_and_uniform_error` | needs a Taylor envelope |

### G13. Society: coupling of organisms (2 files)

Nothing in the library is about organisms coupled by content or by a shared phase field. The two closest files coarse-
grain a phase-locked cluster into one oscillator, which is what an organism would be inside a society.

| file | what it proves | organism link | scope |
|---|---|---|---|
| `WeightedDirectedQuotient` | `massWeightedAggregateComponent_locked`, `locked_directed_block_flux`; `directPhaseComponent_locked_of_lumpable` (children follow the parent only if rows are lumpable); `extensiveDirectedCoupling_comp`, `normalizedDirectedCoupling_comp_of_positive`; `norm_clusterPhasor_locked_of_positive`, `massWeightedPhasor_cluster_merge` | none named | perfectly locked slice |
| `ApproximateLockedQuotient` | `massWeightedAggregateComponent_approx_locked`; `sin_phaseDifference_error_le`; `foldError_le_envelope`, `foldError_le_additive` | none (NPD-Fold coarsening) | locking radii are inputs |

### G14. Physics rungs (8 files)

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Rung1_EM_2D/Critical` | `K_BKT` := 2/π; `pi_mul_K_BKT`; node `node_K_BKT_imported` (the registry's one `assumed` node) | none | imported value; header overstates CLR repulsion |
| `Rung2_Matter_3D/BravaisBound` | `bravais_rank_bound` (d+1 ≤ z); `diamond_z_ge_four`; `bravais_bound_tight`; `diamond_tetrahedron_spans` | none | floor only |
| `Rung2_Matter_3D/CodimTwo` | `codim_two_kernel`; `codim_two_dirac_points`, `codim_two_nodal_line`, `codim_two_nodal_surface` | none | linear dimension count |
| `Rung2_Matter_3D/CoherenceSelection` | `no_balanced_unit_tight_frame_fin5_dim3`; `balanced_unit_tight_four_equiangular`; `coherent_corridor_forces_z4`, `coherent_spanning_corridor_forces_z4`; `planeWaveEnergy_zero_prefers_more_bonds`, `weightedFiveStar_counterexample` | none | corridor z < 6 is a premise |
| `Rung2_Matter_3D/Diamond` | `diamond_dot_offdiag`; `diamond_normSq`; `diamond_sum_zero` | none | integer vectors; dated status line |
| `Rung2_Matter_3D/Dirac` | `chiral_anticomm`; `pauli_anticomm_xy`, `pauli_sq_x` | none | algebra only |
| `Rung2_Matter_3D/DiracVelocity` | `peierls_exclusion`; `vD_sq_ge_third`; `contraction_nonpos`, `contraction_zero_iff_uniform` | none | algebra cores |
| `Rung2_Matter_3D/Simplex` | `equiangular_zero_sum_inner`; `equiangular_card_le_dim`; `equiangular_le_four_dim3`, `diamond_equiangular` | none | common cosine |

### G15. Mathematics and infrastructure (31 files)

**G15a. Infrastructure (2)**

| file | what it holds | organism link | scope |
|---|---|---|---|
| `Meta` | definitions `NodeKind`, `Root`, `NodeMeta` | node metadata | header still says "unverified-pending-build" |
| `FrozenRootFlags` | table `frozenRootFlags` (23 entries for the frozen `EngineRuntimeBridge`, `CycleWinding`, `CycleBarrier`, `FluidPacket`) | rooting bookkeeping | no theorems; frozen nodes cannot carry `imports` |

**G15b. Mathematics (11)**

| file | what it proves | organism link | scope |
|---|---|---|---|
| `Bessel` | `hasDerivAt_I0`; `hasDerivAt_log_I0` (d/dK log I0 = R0); `I0_pos` | the CLR law's R0 | integral definitions |
| `BesselDeriv` | `hasDerivAt_I1`; `hasDerivAt_R0` (R0' = 1 − R0² − R0/K) | none | K ≠ 0 |
| `BesselFamily` | `In_recurrence`; `spectralRatio_recurrence`; `In_zero`, `In_one` | none | Bessel form |
| `BesselTuran` | `turan`; `scha_sharp`; `scha_fixed_point_existsUnique_uncond`; `collective_saturated_ascent_tendsto_wall` | none | collective drive assumed |
| `ChannelCapacity` | `channelCapacity_hasDerivAt` (refutes LT-78 Cor 9.2); `channelCapacity_eq_entropy_deficit`; `clrPotential_eq_capacity_sub`; `renyi2_eq_capacity_add` | none | closed Bessel form |
| `R0Interval` | `R0_two_div_pi_bound` (0.3031 < R0(2/π) < 0.3033); `inv_R0_pow4_skeleton`; `I0_taylor_le`, `I1_taylor_le` | none | a 1e-4 enclosure; the header aims at 1e-9 |
| `R0Monotone` | `R0_deriv_pos`; `R0_strictMonoOn` | none | special function |
| `KKT` | `kkt_stationarity_1d`; `gibbs_kkt_stationarity` | legality multiplier | one variable, one constraint; upstreamable |
| `LaSalle` | `lasalle_const_on_omegaLimit`; `lasalle_gradientFlow_omegaLimit_subset_critical`; `lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`; `flow_gradientVelocity` | none | ω-limit inclusion; upstreamable |
| `Upstream/QuaternionSU2` | `toMatrixℂ_mem_specialUnitaryGroup`; `unitaryToSpecialUnitaryGroup_injective`, `unitaryToSpecialUnitaryGroup_surjective`; `unitaryMulEquivSpecialUnitaryGroup` | none | header advertises an S³ statement that is absent |
| `Upstream/SphereGradient` | `projTangent_eq_starProjection`; `isConstrainedGradient_projTangent`, `IsConstrainedGradient.unique`; `HasGradientAt.isConstrainedGradient_sphere` | none | Mathlib-ready |

**G15c. Side programs (18)**: transformer-as-Lohe-flow (5), the compression lab's Fold and R-series experiments (9), and
four others. None bears on the organism.

| file | what it proves | program | scope |
|---|---|---|---|
| `AttentionResidualJacobianBridge` | `attentionResidualJacobianWrite_eq_directedMatrixCoupling`; `tangentialAttentionResidualJacobianWrite_eq_generalizedDirectedLoheField` | transformer (R28 receipt) | structural identity |
| `GeneralizedDirectedLoheField` | `generalizedDirectedLoheField_tangent`; `transformerAttentionWrite_eq_directedMatrixCoupling`; `tangentialAttention_eq_generalizedDirectedLoheField` | transformer | one discrete state |
| `LoheContinuousDepthLimit` | `normalizedResidualUpdate_geometricDefect_le`; `endpointError_le_inv_depth`; `residualDepth_terminalError_tendsto_zero` | transformer (LMHYP-0024) | stability premises |
| `NormalizedResidualRetraction` | `normalizedResidualUpdate_eq_retractionEuler`; `normalizedResidualUpdate_euler_defect_le` | transformer (LMHYP-0023) | discrete identity |
| `NormalizationFlowObstruction` | `flowTime_injective`; `noninjectiveBlock_ne_flowTime`; `normalizationFactoredBlock_ne_flowTime` | transformer | narrow negative |
| `FlatFoldRuntime` | `merge_assoc_conservativeView`; `frontierInsertion_carryCount_le_log`; `unfold_refold_verifiedView`; `validReceipt_archive_exact` | compression lab | interface; no node |
| `FoldRuntimeNPDComposition` | `selectedPath_twoStageRecovery_exact`; `physicalWinner_preserved_by_bound_hierarchy`; `activeWork_le_window_add_branching_mul_log`; `archiveStorage_and_liveWork_separated` | compression lab | conditional witness |
| `FoldCurrentIntegrity` | `groundedWorkForm_coercive_sharp`; `foldValueCurrent_rotate`; `currentIntegrity_residualPower_of_bounds` | R24 | bridge predicates assumed |
| `FrozenPhysicalCandidateLaw` | `physicalActionScore_positive_affine`; `rank25Threshold_deterministic`; `selection_and_authorization_stable` | R34, R35 | sealed law; no node |
| `CoherenceShannonRepair` | `deterministicShannonRepair_conclusions`; `aggregateDamageRecoveryFraction_quarter`; `deployedContrast_eq_active_sum` | R35 | no node |
| `SelectionFlowCommutation` | `residualSign_preserved_of_error_lt_abs`; `pairedTopOneSelector_invariant`; `selectionFlow_commutes_of_winnerMargins` | R28 | margins premised |
| `CandidateIndependentBypassObstruction` | `candidateIndependentBypass_strictTopOne_iff`; `candidateIndependentBypass_selector_obstruction` (a common positive factor cannot change an argmax) | R27, R28 | narrow |
| `TransitiveTriadResidualAlgebra` | `transitiveTriadResidualPower_closedForm`; `transitiveTriad_armDifference_decomposition` | R28 | algebra |
| `ValueCurrentResidualPowerBridge` | `currentIntegrityDominates_residualPower_groundedRelaxation` | R24 | bridges not proved |
| `GroundedSymbolContract` | `groundedSymbol_abstraction_descends`; `groundedSymbol_return_class_invariant`; `groundedSymbol_revision_preserves_protected`; `groundedSymbol_surface_replacement_transparent` | grounded symbols | conditional |
| `FluidPacket` (frozen) | `fluidWeightedGradientDecomposition`; `fluidWeightedDirectionTerm_le_gradient` | fluid algebra | finite algebra |
| `CycleBarrier` (frozen) | `continuousPath_crosses_sphere`; `lowerEscapeBarrier_of_boundary_and_path`; `positiveLowerEscapeBarrier_of_ballQuadraticLower` | quarantined C9 scout | conditional |
| `CycleWinding` (frozen) | `windingResidual_closure`; `c9ConstraintBranchHessian_posDef`; `c9StrictIndex_iff`, `c9StrictBranches_card` | quarantined C9 scout | constraint subsystem only |

---

## (c) Laws that bear on the readout gap

**The gap.** At 64 presentations back an ideal reader decodes the context from the organism's own onset reading at
0.91-0.98 while the organism answers 0.61-0.85; at 128 back 0.84-0.94 against 0.37-0.59. The context holds 5-8% of the
reading's power and the recurring fillers' shared echo 66-80%. The information is in the reading; the loss lies on the
path from reading to answer: row, marks, homes, gate, race. The laws below follow that path. Numbers marked
"arithmetic" are computed here from the theorems with the measured shares; they are not themselves in Lean.

**c1. The bank and the share are not what binds at 64 back.**
`BankReadingHorizon.bank_share_le` bounds the context's share, in the file's history-world model of a log-spaced bank,
by about 400/D² at read exponent a = 1 (≤ 0.10 at 64 back, ≤ 0.024 at 128); the measured 5-8% sits under it, and if the
reading behaves like the a = 1 kernel the share 128 back is at most about 2.4%.
`OscillatorReach.reach_le_count`, `MemoryBudget.budget_ge` and `TraceInformation.modes_traceInfo_le` bound what any
reader can extract; the ideal reader's 0.91-0.98 shows they are slack at 64 back.
`SpatialTemporalMemoryBridge.forgetConnectedTaskSignal_not_injective` says carrier statistics (shares, horizons,
exponents) do not determine the task signal, so the gap has to be measured as a readout gain (organism accuracy over
ideal-reader accuracy), not inferred from the bank. Implication: until 128 back, work on the path from reading to answer.

**c2. The share sets how many consistent writes a row needs.**
`ReadingBudget.writesNeeded_iff` and `writesNeeded_bounds`: a delta row reaches mean match θ after
log(t/(t−θ))/(−log(1−η s²)) consistent writes, between L(1−x)/x and L/x with x = η s². Arithmetic: at η = 1/2 and
s² = 0.05-0.08, a mean match of 0.5 needs about 27 to 17 consistent writes in the row's own context (at the 0.010-0.026
share that DESIGN 11.188 measured for an earlier reading, 138 to 53). `writesNeeded_mul`: a c-fold share needs at most
1/c of the writes. `as_built_cost`: 64 back needs at least three times the 32-back writes; `kernel_depth_cost`: every
depth doubling costs at least max(2, 4^a) times the writes. Implication: a home with fewer than about 17-27 consistent
writes in its own context has not learned that context, whatever the reading holds.

**c3. A fixed-step row has a noise ceiling; an averaging reader does not.**
`RowAveraging.snr_fixed`: a row written with a fixed step η rests at SNR s²(2−η)/(ησ²), that is 3s²/σ² at the
organism's η = 1/2, however long it trains; `snr_avg`: a 1/n step reaches n·s²/σ², without bound; `reach_fixed_iff`
against `reach_avg_iff`. Arithmetic: if every non-context part of the reading fluctuates from trial to trial
(σ² = 1 − s²) the ceiling is 0.16-0.26; if only the residue outside echo and context fluctuates (σ² = 0.12-0.29) it is
0.5-2.0. An ideal reader fitted over many trials averages this noise away. The price of averaging is
`avgAfter_closer_old_iff` (it follows a changed target only after more new writes than old) and
`fixedAfter_half_closer_new`; DESIGN 11.146 records pure averaging rows failing at DEPTH 8 because the sibling search
kept re-recruiting slots whose rows no longer moved. Implication: the gap is consistent with misadjustment at η = 1/2;
the decisive test is (d) item 1.

**c4. The shared echo enters every row as a common part and spreads every write to every context.**
`MarkingSpread.shared_overlap`: two readings with a shared part of power s² overlap by exactly s², so with a 66-80%
echo the contexts overlap at 0.66-0.80 in this idealization (0.53 was measured at 32 back).
`MarkingSpread.deltaStep_inner`, `OnlineAddressedLearning.addressedDelta_collateral_displacement` and
`NonorthogonalAddressedLearning.addressedTargetError_after_other_delta` (three copies of one identity; `ProtectedShare`
restates it a fourth time): every write moves every other context's match by η·error·overlap. `marks_iff` and `organism_marks`: from an empty row one failure marks
every context whose overlap is at least θ/η = 0.3, so the next sibling search finds every sibling marked and recruits a
spare; families reach 6-14 homes per target where `SiblingSearch.fold_bound` and `organism_bounds` allow 4 (and at most
3K failures per cue). `SharedContextSpan.chord_share_transfer`: a row's match on another context is its trained match
times the shared part's share, so with a 66-80% echo a home trained in one context already matches every other context
at 0.66-0.80 of its trained level; only 20-34% of its match discriminates. `ReadingBudget`'s scope adds that the
readings' mean part is learned by every row and makes it match every context (not modelled).
`NonorthogonalAddressedLearning.addressedDeltaUpdate_order_defect`: on overlapping readings the order of rewards and
failures changes the result in proportion to the overlap. Implication: the echo costs twice. It fragments families
(each home gets fewer of the writes c2 asks for) and it leaves most of each row's match non-discriminative.

**c5. The same spread protects sure answers; centering removes both.**
`MarkingSpread.counted_failure_lowers` with `as_built_protects`: a sure answer whose match elsewhere is at most 9/20 is
protected after one counted failure iff the overlap exceeds 12/23 ≈ 0.52 (the file states the sufficient 53/100). This
is why the as-built answers settle although routing is poor. `centered_spread_pos`: on centered readings a failure
raises the other contexts' matches, so marks stay local; `centered_failure_raises`: misrouted failures then keep
counting and the gate opens. `CenteredReading.centered_share_eq`: removing a shared part of share σ multiplies the
context's share by 1/(1−σ); arithmetic: 5-8% becomes 15-40% at σ = 0.66-0.80, if the shared part is removed exactly
(estimation error adds to the varying part). Arithmetic: with η = 1/2, θ = 3/20 and sure matches at 9/20 the two
windows are disjoint (local marks need overlap < 0.3, protection needs > 0.52); keeping both at overlap 0.3 would need
sure answers to match other contexts at no more than about 0.32. Implication: centering cannot be adopted alone;
protection has to move to another channel.

`ProtectedShare` (added 2026-11-07, DESIGN 11.202) makes this exact. `mean_reading_overlap`: with shared share Γ, context
share B and within share Ω (summing to 1) among n contexts, different contexts overlap on average by Γ − B/(n−1) (its
header reports DESIGN 11.202's screen matching this to three decimals on all ten runs at 8 contexts).
`protected_share_iff`, `protected_share_bound` and `share_headroom`: the mean overlap stays at or above the protection
threshold ρ iff B ≤ (n−1)/n·(1 − ρ − Ω), and the share can grow only by spending overlap; `as_built_bound`: at 8 contexts with ρ = 12/23 and Ω ≥ 3/25 the context share cannot
exceed about 0.31. Arithmetic from `protected_share_bound` with the measured shares (Ω = 1 − Γ − B = 0.12-0.29): the
share could rise from 5-8% to at most about 0.16-0.31 by removing part of the echo while sure answers stay protected,
but the overlap would stay above 0.52, so marks would still spread. Part D proposes the way out: a constant bias line of
power c carries the overlap. `bias_separates`: marks judged on the context part stay local while the full match still
protects (for c above `cStar`); `bias_attains`: at c = c* the share reaches the bound for its within share;
`bias_gain`: the share is multiplied by (1−c)/(1−Γ). Arithmetic from `cStar` and `bias_gain`: c* ≈ 0.53-0.55 and a
share gain of about 1.4-2.3 (5-8% to about 7-18%), with local marks. The bias line is a design, not built, and the file
covers one failure write on expected overlaps.

**c6. At 32 contexts the home signal stops attributing failures.**
`HomeDilution.organism_dilution`: with dead zone d0 = 2/5, a row spread over seven or more contexts calls every foreign
failure home; readers' arithmetic from `foreign_home_ge`: foreign home ≥ 0.49 at K = 8, ≥ 0.83 at K = 16, = 1 at
K = 32. `HomeGatedFailure.organism_specialist_crosses` (crossing at the second foreign failure, independent of the
number of contexts) assumes home 0 on foreign failures; at home 1 the law is the ungated one (`home_is_ungated`).
Implication: the wide rows that c4 produces also misattribute failures, which feeds both the gate and the marks.

**c7. Splits and folds need low overlap.**
`ContextCapacity.mismatch_separates` and `bar_exact`: a mismatch bar separates contexts iff μ + 2ε < 1, with μ the
contexts' overlap and ε a row's distance from its context; arithmetic: at μ = 0.66-0.80 a row may be off by only
ε < 0.10-0.17. `ContextCapacity.group_separates` and `SiblingFold.folded_bank_lights_one`: folding m contexts into one
memory needs (2m−1)μ < 1 (groups of 8 need μ < 1/15). `welch_max`: beyond the dimension, overlaps cannot all vanish.

**c8. The race decides by thin margins, and no theorem covers it.**
`SiblingFold.organism_ceiling` and `organism_fold`: same-key siblings are told apart only by their gains, and bar/D lies
in (1.01, 1.02): a sibling at gain 1 sits within 1.1% of lighting, so small gain drift co-lights siblings, more often as
contexts per key grow. `ContextGain.floor_two_sided` and `organism_two_sided`: context gains must stay inside [lo, hi]
with hi/lo below the owner/spare match ratio (0.65/0.25 = 2.6). `TopOneMarginStability.topOne_stable_of_winnerMargin`
and `MarginStablePhysicalSelection.physicalSelector_eq_ideal_of_stateError`: an answer is stable only when winner minus
runner-up exceeds twice the score error. `DrivenLighting.lit_iff_drive` and `RaceCrossing.lights_within` give the
lighting threshold and time of one unit. No file proves the race itself (the `CompetitiveLatch` scope says so); every
file treats it as an argmax.

**c9. Credit is not the bottleneck.**
`FamilyCredit.exact_rule_le_family`: with three or more actions, family credit already writes the largest set of
never-wrong labels any one-trial rule can; `failure_label_undetermined`: a failure cannot tell the other homes anything.
More label throughput needs new information (for example which context failed), not a better one-trial rule.
`reach_mul_le` (the reach gain from family labels) is conditional on same-direction readings.

**c10. What the reading side can still add, and its limits.**
- `GatedWriteReading.crowding_free_depth`: SINR = w²/(ε²(D−1)+σ²), reach ∝ 1/ε². Readers' arithmetic: with context at
  5-8% against an echo of 66-80% the SINR is about 0.06-0.12; SINR 1 needs 8-16 times less shared strike power.
  `GateEcho.gated_echo_count`: a gate that also silences its own echo suppresses only half of a predictable chain
  (`open_echo_count`: n−1 of n with the echo open).
- `StrikeDepression.strike_louder_of_rarer` and `DepressedReading.depressed_horizon`: depth grows as d^(−1/a); the
  measured contrast d = 0.59 gives about 1.7-2.0 times the depth; readers' arithmetic from `le_horizon_of_readable`:
  64 back at readability 1/25 needs d ≲ 0.22 (a = 3/4) or ≲ 0.08 (a = 1). Depression alone does not close 64 back.
- `ThermalReading.floor_share_one` and `universal_floor`: a floor silences thermal quiet bells, not struck fillers; it
  cannot remove the echo. `PooledReading.pooled_share_ge_alone`: a lone deciding bell keeps about 1/B of the reading,
  but not among many above-floor fillers.
- The previous trial's context is the next competitor. `BoundedPhaseBank.design_interference_64`: the slowest bands
  read it at cos ≥ 0.80 and 0.97; `RecurrenceSilence.crowding_ratio` and `kept_128`: a slow average keeping > 91% of the
  current context keeps > 95% of the previous one (readers derive that no slow-average rate separates consecutive
  contexts); `PhaseRead.quadrature_previous` and `PhaseBellSeparation.more_separation_128`: a phase turn can.
- `BankReadingHorizon.horizon_le_inv`: no kernel shape reads past D ≤ 1/B; more depth requires changing what the
  reading contains (centering, gating, chunking), not the kernel.

**c11. Synthesis.** Three loss points survive every law above: (A) row noise at η = 1/2 together with too few
consistent writes per home (c2, c3); (B) the echo's common part, which spreads marks, fragments families, widens rows
and blunts their discrimination (c4-c7); (C) thin race margins (c8). (A) and (B) multiply, since fragmentation divides
the writes each home needs. The ideal reader is free of all three: one decoder per cue, fitted over many trials, no
marks, no race. Item 1 of (d) apportions the gap among them. For (B) the library now holds a candidate remedy with its
limits stated (`ProtectedShare` Part D, the bias line); for (A) the candidate is an averaging row with a reset
(`RowAveraging`); for (C) nothing beyond margin bookkeeping exists.

## (d) Untested predictions and design levers, ranked by expected payoff

Each item: the lever or prediction, the Lean it rests on, and the measurement that would test it.

1. **Apportion the 64-back gap (A, B, C).** Lean: `RowAveraging.snr_fixed`, `snr_avg`; `ReadingBudget.writesNeeded_iff`;
   `MarkingSpread.marks_iff`; `SiblingSearch.fold_bound`; `TopOneMarginStability.topOne_stable_of_winnerMargin`.
   Measurement, offline on logged onset readings and outcomes at 64 and 128 back: (i) the batch ideal reader
   (baseline 0.91-0.98); (ii) the same linear reader trained online by the delta rule at η = 1/2, one row per
   (cue, answer); (iii) as (ii) with step 1/n; (iv) a batch reader per home, restricted to the organism's own filing;
   (v) the organism's rows with a noiseless argmax race. Prediction: if (ii) falls to the organism's 0.61-0.85, the row
   rule is the gap; if (iv) does, filing is; if (v) beats the organism clearly, the race is. Highest payoff: it decides
   which mechanism to change, and it needs only the logged readings that the ideal-reader numbers already used.
2. **Split the echo into mean and fluctuation.** Lean: `RowAveraging.snr_fixed` (σ² counts only the fluctuating power);
   `CenteredReading.centered_share_eq` (centering removes only the stable part). Measurement: over trials of one context,
   decompose the target-onset reading per band into context, echo mean, echo fluctuation and the rest. Prediction: the
   fixed-step SNR ceiling 3s²/σ² lies between 0.16 (all non-context power fluctuates) and about 2 (only the residue does);
   this decides whether centering can rescue the rows.
3. **Spend the spare overlap, or move protection to a bias line.** Lean: `ProtectedShare.protected_share_bound`,
   `share_headroom` (as built, the share may rise to about 0.16-0.31 before protection fails), `bias_separates`,
   `bias_attains`, `bias_gain` (a bias line of power c* ≈ 0.53-0.55 keeps protection with local marks and multiplies the
   share by about 1.4-2.3); `CenteredReading.centered_share_eq`; `MarkingSpread.centered_spread_pos`,
   `centered_failure_raises`. Measurement: three arms at 64 and 128 back: (a) partial centering down to mean overlap
   12/23; (b) full centering plus a constant bias input of power c*, marks judged on the context part, failures counted
   on the full match; (c) as built. Record context share, homes per target (prediction: (b) toward 4, (a) unchanged),
   gate openings per stable cue, sure-answer retention and accuracy.
4. **Average the rows, reset on a gate opening.** Lean: `RowAveraging.reach_avg_iff`, `avgAfter_closer_old_iff`;
   the gate's crossing law (`ConfidenceSurpriseGate.surpriseRun_closed`, `org_opens_at_four`) as the reset trigger. Measurement:
   64/128-back accuracy against trials, and R5 revise@k. Prediction: accuracy rises with experience while revision stays
   fast only if the step resets when the gate opens.
5. **Families track the overlap.** Lean: `MarkingSpread.marks_iff` (θ/η = 0.3), `SiblingSearch.organism_bounds` (4).
   Measurement: from existing logs, mean onset-reading cosine between contexts against homes per target, by depth.
   Prediction: near 4 homes per target below overlap 0.3, rising above it; 6-14 at 0.53-0.80.
6. **Count consistent writes per home.** Lean: `ReadingBudget.writesNeeded_bounds`, `writesNeeded_mul`. Measurement: for
   each home, consistent writes in its own context against its accuracy there. Prediction: homes below about 17
   consistent writes answer near chance; their fraction predicts 64-back accuracy.
7. **Reweight bands by measured per-band shares and overlaps.** Lean: `ReadingBudget.restored_share_iff`, `prior_lever`,
   `bandShare_reweight_ge`, `share_two_mono`; `ProtectedShare.overlap_bandShare`, `kappaStar_spec`, `protected_two_iff`,
   `protected_two_max`; `BoundedPhaseBank.design_interference_64`. Measurement: per-band shares of the current context
   (β_b), of the previous trial's context, and per-band overlaps between contexts at 64 and 128 back. Prediction: the
   share rises iff weight moves toward bands whose β_b exceeds the current share; any such move also moves the overlap,
   and a slow-band gain above κ* loses the protection; louder slow bands also raise the previous trial's share.
8. **A quarter or half turn per trial in the slow bands.** Lean: `PhaseRead.quadrature_previous` (ωP = π/2 gives the
   previous trial weight 0); `PhaseBellSeparation.separation_gain` (up to 2cp·p1 against 0.19cp·p1 now in band 5 at 64
   back), `more_separation_128`; `BoundedPhaseBank.ladder_clock_rule`; cost: `RecurrenceSilence.turn_unsilences`.
   Measurement: phase-row accuracy at 64/128 back with the ladder retuned so Tθ_b is near π/2 or π in bands 4-5, and the
   turned fillers' audibility. Prediction: the phase row's advantage is larger at 128 than at 64 back.
9. **A per-context home signal at 32 contexts.** Lean: `HomeDilution.organism_dilution`,
   `HomeGatedFailure.organism_specialist_crosses`. Measurement: home value on foreign failures against row spread.
   Prediction: home → 1 for rows spread over seven or more contexts; a per-context signal restores the second-failure
   crossing at confidence 2/3.
10. **Race margins and co-lighting.** Lean: `TopOneMarginStability.topOne_stable_of_winnerMargin`,
    `SiblingFold.organism_ceiling`. Measurement: re-read logged races with fresh noise; flip rate against winner margin;
    co-lit siblings against contexts per key. Prediction: flips concentrate below twice the score error; co-lighting
    grows with contexts per key.
11. **Split tolerance.** Lean: `ContextCapacity.mismatch_separates`. Measurement: overlap μ and row error ε at split
    times against false splits. Prediction: false splits rise once ε exceeds (1−μ)/2 ≈ 0.10-0.17.
12. **Write gate with its echo open.** Lean: `GateEcho.open_echo_count`, `gated_echo_count`;
    `GatedWriteReading.crowding_free_depth`. Measurement: fraction of predictable items that still strike, and the
    context's SINR. Prediction: half the predictable middle strikes when the echo is gated, all but the head are
    suppressed when it is open; SINR grows as 1/ε².
13. **The ceiling of strike depression.** Lean: `DepressedReading.depressed_horizon`, `le_horizon_of_readable`;
    `StrikeDepression.depression_ratio`. Measurement: resting resources (filler 0.26 against context 0.44 measured) and
    readable depth with and without depression. Prediction: at most about twice the depth.
14. **Floor rule at scale.** Lean: `ThermalReading.universal_floor`, `share_bound_tendsto_zero`. Measurement: false passes
    against bell count when registers grow from 128 to 256. Prediction: the floor needs only √(ln N) growth.
15. **Gain threshold for a self-sustained rhythm.** Lean: `NonreciprocalFlow.directNonreciprocalFlow_strict_ascent`,
    `gainControlledNonreciprocalFlow_nonpositive_iff` (witness rate −3 + 4·gain);
    `OscillatoryCoherenceCapitalGrowth.directedCapitalRate_nonneg_iff`;
    `StuartLandauEnergyRate.slFlow_rate_nonpositive_of_residualPower_le`; `EPAlternation.alternation_no_leak`.
    Measurement: in a pacemaker prototype, residual power against ‖∇H‖²/2 along the run, with EP writes only in gain-off
    slots. Prediction: circulation is sustained iff gain × residual power exceeds ‖∇H‖²/2; EP contrasts are unbiased only
    in gain-off slots.
16. **Rate step instead of explicit Euler.** Lean: `EulerTrap.rate_step_shrinks`, `escape_numbers`, `rail_holds`.
    Measurement: units pinned at AMP_MAX and repeat race winners under each step. Prediction: none pinned with the rate
    step.
17. **Gap depth at large R.** Lean: `GapClearance.fixed_gap_grows_of_size`, `spectral_depth_decays`;
    `GapBonds.latch_survives_gap_iff`. Measurement: registers still lit after the gap at R = 256-448, and their inner
    loop gains. Prediction: depth 8 fails past about 638 hidden units; survivors have λ ≥ 7.95.
18. **Inhibition at scale.** Lean: `SpineInhibition.inhEnergy_grad_eq_organism` (force ∝ total power of the other
    modules); `FeedforwardScreen.admitted_eq_empty_of_crowd`, `rect_admitted_eq_singleton_iff_window`. Measurement: race
    admission against R with total-drive and with floor-driven inhibition. Prediction: total-drive inhibition shuts the
    race at large R; floor-driven inhibition admits a lone match at any R.
19. **Heat against depth.** Lean: `MemoryBudget.heat_depth_trade`, `as_built_prediction`. Measurement: 64 back at
    T = 1/40 against 32 back as built, same training budget. Prediction: equal (a passive-model bound; the node says the
    as-built correspondence is not met, so confidence is low).
20. **Statistics fixes for the v0.1x learner (cheap, only if those tests are reused).** Lean:
    `PermutationTest.organism_early_looks_dead` (use ≥ 1999 relabelings), `OrganismEvidenceGate.tau_design_rule` (τ from
    the maximum interval), `safety_under_overestimate` (an upper-confidence ε̂),
    `OrganismStatisticalTests.identity_test_alpha` (√(2 ln 100) = 3.035 against z = 2.326). Measurement: false-block and
    false-open rates.

## (e) Stale or contradicting statements

**e1. Statements contradicted or overtaken by other files**

| statement | where | what holds instead |
|---|---|---|
| "Ascent law UNCONDITIONAL"; "converges to PLMs" | `KuramotoFlowGlobal` header and node title (lines 19, 334, 356); `Capital` header (line 23); `Ascent` header (line 22) | `kuramoto_converges_to_PLMs` proves only that ω-limit points are critical: vacuous if the ω-limit set is empty, no point convergence (2026-10-15 item 4, still open) |
| frontier lists (gradient, Flow, global existence, capital bridge) | `Kuramoto`, `KuramotoFlow`, `Ascent`, `Capital` headers | proved in the same files and in `KuramotoFlowGlobal`; ascent is proved for free capital (`JointCoherenceAscent`, `ThermalJointCoherenceAscent`), never for C = I_φ·ρ (`UniversalCoherenceProduction.positive_capital_does_not_force_nonnegative_derivative`) |
| order statistics and finite-horizon projection "open" | scope fences of `InfiniteClockedMarkovProcess`, `OrderedArrivalFiniteShadow`, `OrderedArrivalOrderStatistics`, `OrderedArrivalOrderStatisticsTwo` | closed by `OrderedArrivalOrderStatisticsAll.conditionalOrderStatisticsIdentity_all` and `OrderedArrivalFiniteShadowEquality.orderedArrivalShadowMeasure_eq_sortedTimedFiniteWordMeasure` |
| hsharp "carried", uniqueness "frontier" | `ProjectedAscent` header and nodes | discharged by `BesselTuran.scha_sharp` and `scha_fixed_point_existsUnique_uncond` |
| never-open line c0 < 0.24 | `ConfidenceGate.unproven_never_opens` | the exact line is c0 < 0.708 (`ConfidenceSurpriseGate.org_never_opens_tight`) |
| linear intra-register excitation widens the room | the physical reading of `CompetitiveLatch.excitation_widens_room` | `CooperativeExcitation.excitation_decoupling`: linear J also moves the quiet side toward Hopf; only the cooperative term spares it |
| crossing "however many contexts" | `HomeGatedFailure.organism_specialist_crosses` | assumes home 0 on foreign failures; `HomeDilution.organism_dilution` gives home 1 at 32 contexts |
| "a decoupled gap clears any body" | `GapClearance` headline | `GapBonds.latch_survives_gap_iff`: with inner bonds a lit register survives at λ ≥ 7.95 although the linear clear test passes up to λ < 8.2 |
| reach ∝ 1/ε² | `GatedWriteReading.crowding_free_depth` | assumes every predictable item is gated; `GateEcho.gated_echo_count`: with the echo gated only half are suppressed |
| ρ = 0.497 from f = 2/3 | `L1Law.organism_raw_read_gap` | `MaskOverlap.w1_overlap_fraction` proves f = 11/16 for W1 (S(n) then underestimates the fresh match by 0.02-0.03, 2026-10-15 addendum) |
| at most 4 homes per target | `SiblingSearch.organism_bounds` (ideal search) | measured families 6-14 (6-9.5 at 32 back per the `MarkingSpread` header); `MarkingSpread.marks_iff` explains the main deviation |
| averaging rows reach further | `RowAveraging.reach_avg_iff` | the file's own note: averaging rows failed at DEPTH 8 (DESIGN 11.146); `avgAfter_closer_old_iff` is the price |
| CLR "provably repels" from 2/π | `Rung1_EM_2D/Critical` header | `CLR.lean` scope: a numeric certificate on the c = 1 slice, not a kernel theorem (2026-10-15 item 7) |
| a 16,384-back hierarchy "as built" | `ChunkReach.as_built_reach` | a proposal; it ignores `AdaptationHorizon.as_built_horizon` (with one shared slow average nothing is readable past onset 179) |
| per-band averages "unbuilt" | `LongContextRoute` scope | adapt_clock is built (DESIGN 11.197(c)) |
| tensions, not contradictions | `RetentionPlasticity.retention_forces_zero_plasticity` against `ProtectedInnovationUpdate`; `SpineStuartLandau` ("organisms learn by EP") against `SpineCoherenceGate` (the sleep rule is averaged CLR) | different write directions; different organs |

**e2. Headers that claim more, or less, than the file proves**

| header claim | where | what the file proves |
|---|---|---|
| "unverified-pending-build" | `Meta.lean` line 13; `Foundation.lean` line 3 | stale since the first build (2026-10-15 item 24, still open) |
| e^(−H/T) is integrable | `SpineCoercivity`, docstring of `body_bounded_below` (line 315) | only H ≥ −Σ siteM; integrability needs growth at infinity |
| `lift_preserves_overlap_left`, `crosstalk_gain_quaternion` | `FrameGaugeNegative` header (lines 11, 14) | neither is declared anywhere in Foundation; the SU(2) gain 3/4 is supplied to `mixture_fixed_point` |
| `Quaternion.unitSphereMulEquivSU2` and an S³ identification through `linearIsometryEquivTuple` | `Upstream/QuaternionSU2` header | only `unitaryMulEquivSpecialUnitaryGroup` is stated |
| floor 4.3σ for 384 bells at δ = 0.1, 5.8σ for 10⁶ bells at δ = 0.01 | `ThermalReading` header (lines 21-22) | the file's own formula σ√(2 ln(N/δ)) gives 4.06σ and 6.07σ (2.9σ for 64 bells at δ = 1 is right) |
| a 1e-9 goal for R0(2/π) | `R0Interval` header | `R0_two_div_pi_bound` is a 1e-4 enclosure |
| "attains the bound" | `HeavyReadIn.heavy_rate_optimal` | heavyInfo is defined as the ceiling; the OU/Fisher model is a receipt |
| "bridge (3) closed" | `BridgeLohe` header | the first three nodes are rescoped as circular for Lohe; the non-circular content is `loheRHS_eq_neg_tangentProj` |
| context as excitability | `ContextGain` headline | the organism applies context as an input gain; only `floor_two_sided` and `organism_two_sided` describe that |
| a certified hop | `FiniteSuccessorTrajectories.learned_survival_bound` | (1025/2048)^n is indistinguishable from the untrained (1/2)^n (0.00394 against 0.00391 at n = 8); no theorem covers the organism's hop (E29) |
| "censor" | `FiniteMarkedJumpCensor` | no censored kernel is built |
| barrier existence and the all-time construction left as "separate obligations" | `FiniteRangeLineGraphicalProcess` header | both are proved: `barriers_unbounded_ae`, `graphicalProcess_measurable_cadlag`, `graphicalProcess_local_unique` |
| "separates the previous context" | `PhaseBellSeparation` title | an identity on cos factors; no accuracy |
| derived tolerances 0.0513 and 0.5127 | `SpineRead.organism_tolerance`, `organism_familiarity` | arithmetic on the receipt R² ≥ 0.7456 with f = 11/16 |
| an as-built prediction | `MemoryBudget.as_built_prediction` | the node's own imports say the passive-linear correspondence is not met |
| readable reach | `RowAveraging.reach_fixed_iff`, `reach_avg_iff` | take the share D^(−2a) as an equality; `BankReadingHorizon` gives only ≤, so both are ceilings |
| the 20/K³ crossing rate | `CrossingScaling` header | stated, not proved |
| "thirteen proof owners" | `SubstrateHybridLearningRegistry` header | its 23 nodes point into 12 modules |
| "scratch" | `TransactionalGrowthSemantics` header (also `SequentialAddressedLearning`, `RegularizedProtectedInnovation`) | `TransactionalGrowthSemantics` is imported by registered modules (`ThermalEpochCapitalLegality`, `BoundedSuccessorActuation`) |
| "unreviewed author candidate" | `RepeatedAssociationAdmission` header | the registry lists its nodes as proven (root scaffold) |
| status line of 2026-05-30 | `Rung2_Matter_3D/Diamond` | dated |
| no module docstring | `EstimatorDescentMargin` (also no node), `RestrictedKuramotoFlow`, `SupportedStationarityGeometry`, `GaugeCycleExactness` | scope only in node metadata, or nowhere |

**e3. Duplicates, name collisions and constants that will go stale**

- **One law, several copies, no bridge lemma.** The delta-rule collateral identity appears as
  `MarkingSpread.deltaStep_inner`, `OnlineAddressedLearning.addressedDelta_collateral_displacement`,
  `NonorthogonalAddressedLearning.addressedTargetError_after_other_delta` and (restated, with `counted_failure_lowers`)
  `ProtectedShare.deltaStep_inner`, over two different definitions of the write; `bandShare` is defined in both
  `ReadingBudget` and `ProtectedShare`. "Share" has three definitions (`BankReadingHorizon`, `CenteredReading`,
  `BoundedPhaseBank`). The leaky confidence update
  c ↦ (1−ρ)c + ρ is defined twice (`GradedRate.confStep`, `HomeGatedFailure.rewardConf`). There is no shared
  organism-reading module: eighteen reading and phase files are leaves imported only by `Foundation.lean`.
- **Restatements.** `RegisterRecycling` is a strict subset of `CyclicLRUThrash`; `RotationALU` restates
  `RotationCounterMachine`; `OscillatorReach` restates `TraceInformation`'s traceInfo lemmas; `BankReadingHorizon` restates
  `PowerLawTraceBank` lemmas; `PhaseRead` restates `ReadingBudget`'s matchStep; `PhaseBinding` and `PhasorSuperposition`
  both define IsCode and ov; `SiblingFold` restates `ContextCapacity`'s overlap and group row; the Arrhenius hold law is in
  `LatchWindow` and `MemoryBudget`; the four diamond bond vectors are in `Diamond`, `Simplex` and `BravaisBound`; the n = 8
  mask geometry is in `EightSiteThreeStarCLRWitness` and `DegreeThreeStarChain`; the factor-2 convention is restated in
  `Spine`, `SpineGauge`, `SpineNoise` and `SpineSU2`; the organism coupling drift as a minus gradient is rooted four ways
  (`SpineGauge`, `SpineNoise`, `SpineStuartLandau`, `SpineSU2`); Ionescu-Tulcea prefix boilerplate is re-proved in four
  probability files.
- **Collisions.** See (a) "How to use": share, capital, Gate, marked, band, R24/R34/R35, Growth, CLR. Also `Cell` differs
  between `BoundedLocalAssociationLearning` and `CountableMarkedLocalClocks`.
- **Hard-coded organism constants** that go stale on retuning: `GapBonds` (numbers_gap, numbers_quench: depth 8,
  e_h = −0.2, quench 10); `GradedRate.graded_first_write_value` (B = 5, ρ = 3/10); `HomeGatedFailure.organism_two_cross`
  (λ = 4/5, θ = 6/5); `HomeDilution.organism_dilution` (d0 = 2/5); `AdaptationHorizon.as_built_horizon` (α = 1/100, 6
  floors); `LongContextRoute` (179, 303, 1/486, 8/32/3 levels, 16,384); `MarkingSpread.organism_marks` and
  `as_built_protects` (η = 1/2, θ = 3/20, 9/20). Earlier-era constants: 16 registers (`EvidenceGatedScaling`,
  `CyclicLRUThrash`), the W1 5-of-16 mask (`FamiliarityGate`), width 64.
- **Rooting gap.** The stage-2 mechanism files declare their own unit laws (DrivenLighting's φ, EulerTrap's g,
  RaceCrossing's drift) instead of importing `SpineStuartLandau`; agreement is by comment. The 296 nodes of the 64
  newest modules are all `mathematics` or `unrooted`.
- **Missing records.** 75 `Rung0_Substrate` files declare no node in-file; among the organism-facing ones:
  `StrongPLMBasin`, `CueWithdrawalRecall`, `BindingSettledState`, `EPAlternation`, `EndpointArrowBlind`,
  `EstimatorDescentMargin`, `MassWeightedModeMap`, `MultiwellPhaseMemory` (and its Curvature file),
  `NestedAddressCount`, `SupportedKuramotoStationarity`.

## (f) New territory: where new Lean would lead rather than record

Ranked by payoff for the organism. Each item: the question, the law to prove, the payoff, and where to start.

1. **A readout law for delta rows under a shared echo.** Question: given readings a_c = s·u + t·e_c + ξ (a shared unit
   part u, private parts e_c, trial noise ξ), what accuracy does a family of delta rows with step η and a top-one race
   reach after n trials, and how do centering, averaging and family size move it? Law: (i) the weight along u converges
   to the mean target and fluctuates with variance of order η·s²·Var(target); (ii) each private direction contracts at
   rate η·t² per write in its own context; (iii) the resting score gap between the right home and a sibling has mean
   proportional to the context share and variance from (i), (ii) and ξ; (iv) hence P(correct) ≥ 1 − exp(−gap²/(2·var))
   under sub-Gaussian noise. Payoff: a computable 64- and 128-back accuracy from measured shares and η, which chooses
   η, centering and averaging before any run. Start: `MarkingSpread.deltaStep_inner`, `RowAveraging.snr_fixed`,
   `ReadingBudget.writesNeeded_iff`, `SharedContextSpan.chord_share_transfer`,
   `TopOneMarginStability.topOne_stable_of_winnerMargin`.
2. **Local marks that still protect, over a whole run.** `ProtectedShare` Part D (2026-11-07) proves the one-write
   version: with a bias line of power above c*, marks judged on the context part stay local and the full match still
   protects (`bias_separates`), on expected overlaps. Question: does the design keep families at the sibling-search
   bound over many trials? Law: under repeated delta writes on bias readings with per-trial noise, (a) the weight on the
   bias line converges to the mean target, (b) marks on the context part stay local at every write, (c) families stay
   within `SiblingSearch.fold_bound`, (d) protection holds with probability ≥ 1 − δ once c exceeds c* by a concentration
   margin for the per-trial scatter of overlaps. Payoff: certifies the stage-2 design before it is built; families
   shrink from 6-14 toward 4 without losing settled answers (c5). Start: `ProtectedShare.bias_separates`,
   `bias_attains`, `MarkingSpread.deltaStep_inner`, `SiblingSearch.fold_bound`, the Hoeffding machinery of
   `OrganismStatisticalTests`.
3. **A family-size law.** Question: how many homes per target does the sibling search create as a function of overlap,
   θ/η, stale marks and unsure revisions? Law: an expected family size under the ideal search plus a mark-spread
   probability p(overlap); it reduces to `fold_bound` at p = 0. Payoff: converts a measured overlap into a predicted
   family size and explains 6-14. Start: `SiblingSearch`, `SharedSearchCost`, `MarkingSpread.marks_iff`.
4. **One composed depth law.** Question: which channel binds at 64, 128, 256 back? Law: readable-and-learnable depth is
   the minimum of the slow-average wall (`AdaptationHorizon.readable_horizon_le`), normalization
   (`BankReadingHorizon.share_powerKernel_le`), the noise floor (`CenteredReading.noisy_horizon_le`,
   `ThermalReading.universal_floor`), crowding (`GatedWriteReading.crowding_free_depth`, `RecurrenceSilence.crowding_ratio`)
   and row learning (`RowAveraging.reach_fixed_iff`, `ReadingBudget.writesNeeded_iff`), with measured constants. Payoff:
   tells which lever to pull at each depth and stops work on channels that do not bind.
5. **The race as a theorem.** Question: does the inhibition-coupled lighting race pick the largest drive, and how often
   does noise flip it? Law: for Stuart-Landau units with mutual inhibition (`SpineInhibition`) and drives h_i, the unit
   with the largest drive lights first (`RaceCrossing.lights_within`) and holds rivals below threshold
   (`DrivenLighting.held_out_below`) once h1 − h2 exceeds an explicit margin; with thermal noise the flip probability is
   bounded by a Kramers or Adler term. Payoff: replaces the argmax used by about ten files and quantifies co-lighting at
   bar/D ≈ 1.01-1.02 (`SiblingFold`).
6. **Phase-row accuracy with the filler echo.** Law: bound the turned-filler echo in the two-row reading (the lemma
   `PhaseBellSeparation` lacks) and turn the cos factors into a margin; prove which turn per trial (quadrature or half
   turn) maximizes rejection of the previous trial subject to `RecurrenceSilence.turn_unsilences`. Payoff: sets the phase
   ladder for 64 and 128 back without a sweep.
7. **A limit cycle for the self-loop and the pacemaker.** Question: what makes the rhythm stable, and how strong must it
   be? Law: (a) a Stuart-Landau unit with μ > 0 and rotation ω has an attracting cycle of radius √μ, orbitally stable at
   rate 2μ (start from `SpineStuartLandau.slLaw_polar`); (b) a directed ring of phase units with gain above
   `NonreciprocalFlow`'s threshold has a stable traveling-wave orbit; (c) the orbit persists under reciprocal coupling to
   the bell bank below an explicit bound. Payoff: continuous operation starts from a proved rhythm instead of
   `BoundedNonsettling`'s neutral orbit, with a minimum gain for a self-sustained loop.
8. **Entrainment and a pacemaker clock.** Law: Adler locking under periodic forcing (extend `AdlerRelaxation`: locking
   iff detuning ≤ coupling), a phase-response bound for bells driven by the pacemaker, and `CueTimeWindow`'s time-scale-free
   recency restated in pacemaker cycles. Payoff: the episode clock can be replaced by a pacemaker without retuning every
   window.
9. **EP while the rhythm runs.** Law: generalize `EPAlternation.alternation_no_leak` to a small nonzero directed gain:
   EP contrast bias ≤ C·gain·residual power (from the `NonreciprocalFlow` split). Payoff: learning during continuous
   operation without scheduled gain-off slots.
10. **Two organisms in one phase field.** Law: with `WeightedDirectedQuotient` (a locked cluster is one oscillator of
    mass equal to its size) and `ApproximateLockedQuotient` (its error), prove the locking condition for two organisms
    coupled through a shared phase field, and bound content crosstalk between their rows with
    `AddressedBankInterference.abs_addressedBankCrosstalk_le`. Payoff: the first society-level law; how strong the shared
    field must be relative to each organism's internal coupling.
11. **Link the stage-2 laws to the code.** Python checks of `MarkingSpread.marks_iff`, `ReadingBudget.writesNeeded_iff`,
    `RowAveraging.snr_fixed`, `ThermalReading.universal_floor` and `CenteredReading.centered_share_eq` on logged
    readings, added to the correspondence suite, which covers none of the 64 newest modules. Payoff: catches drift between
    laws and code; makes the stage-2 laws citable evidence.
12. **Root the stage-2 layer.** Express DrivenLighting's φ, EulerTrap's g and RaceCrossing's drift through
    `SpineStuartLandau`'s radial law, and the bells as linear damped modes of the spine. Payoff: honesty and reuse; turns
    some of the 296 `mathematics`/`unrooted` nodes into rooted ones.
13. **Body normalizability and a basin lemma** (2026-10-15 items 1 and 13, still open). Coercive growth so that e^(−H/T)
    is integrable (`SpineCoercivity`), and C² energy + positive-definite Hessian ⇒ an instance of `StrongPLMBasin`
    (`GroundedLaplacian` → `StrongPLMBasin`). Payoff: EP legality and settle-time predictions; little direct stage-2
    payoff.

## (g) What changed since the 2026-10-15 maps

**Baseline.** The three 2026-10-15 maps audited snapshot 6c59770d: 273 modules and 637 registry nodes; a correspondence
suite of 51 tests over 180 statements (97 MATCH, 46 PARTIAL, 24 NOT_IMPLEMENTED, 12 NOT_TESTABLE, 1 MISMATCH after
relabels); 31 audited Lean-to-organism edges, four of them verified (E01 evidence gate, E17 segregated registers, E22
Hermitian bonds, E29 guarded hop); 26 outstanding items. `ROOTING_STATUS_2026-10-15.md` records 803 nodes by the end of
that day (four spine extensions, `PermutationTest`, `L1Law`).

| quantity | 2026-10-15 snapshot | 2026-11-07 |
|---|---|---|
| modules | 273 | 369 (+96) |
| registry nodes | 637 | 1,276 |
| spine / rooted / controller | 16 / 96 / 62 | 142 / 185 / 102 |
| mathematics / scaffold / unrooted | 207 / 39 / 217 | 611 / 39 / 197 |
| nodes with `imports` flags | 45 | 302 |
| kinds | 636 proven, 1 assumed | 1,275 proven, 1 assumed (frontier, numeric, empirical still unused) |
| rungs 0 / 1 / 2 | 609 / 2 / 26 | 1,248 / 2 / 26 |

**What was added.**
1. *Spine.* After the four extensions of 10-15 (`SpineNoise`, `SpineStuartLandau`, `SpineSU2`, `SpineGauge`), A_inh and A_T
   were admitted as spine laws on 2026-10-19 (`SpineInhibition`, `SpineTriad`), and `SpineCoercivity`, `SpineRead`,
   `SpineCoherenceGate` and `SpineClampBackAction` arrived. Spine-flagged nodes went from 16 to 142.
2. *v0.14-v0.15 learner and latch physics* (files not named in any 10-14/10-15 map, present by the 2026-10-23 worktree):
   `EPWriteGrowth`, `PhysicalCommit`, `StoreIndexRead`, `FamiliarityGate`, `MaskOverlap`, `DuplicateHygiene`,
   `EvidenceRidge`, `SlowStoreRefit`, `IdentityInformationLimit`, `IdentitySpending`, `FrameGaugeNegative`, `LatchWindow`,
   `MemoryKernel`, `TraceInformation`, `CompetitiveLatch`, `CooperativeExcitation`, `FeedforwardScreen`,
   `RegisterRecycling`.
3. *The bells-and-rows organism* (64 files last modified 2026-10-24 to 2026-11-07, 296 nodes, 252 `mathematics` and 44
   `unrooted`; the last, `ProtectedShare`, arrived during this survey): the reading (G2), bells (`BellTransport`,
   `SoftCeilingBank`, `StrikeDepression`, `QuietBellClosedForm`, `HeavyReadIn`, `ReadInNoise`, `RetrievedContext`,
   `MemoryBudget`, `OscillatorReach`, `ChunkReach`, `LongContextRoute`, `FrequencyChannels`), phase (`BoundedPhaseBank`, `PhaseBellSeparation`, `PhaseRead`, `PhaseClock`, `RecurrenceSilence`,
   `PhaseBinding`, `PhasorSuperposition`, `RotationCounterMachine`, `RotationALU`), rows and credit (`RowAveraging`,
   `FamilyCredit`, `SharedContextSpan`, `AnswerBalance`, `ReafferentCut`, `ModeDamping`, `GradedRate`, `CueTimeWindow`,
   `NudgeNoise`, `ExplorationHeat`), marks, homes and race (`MarkingSpread`, `HomeDilution`, `HomeGatedFailure`,
   `SiblingSearch`, `SiblingFold`, `SharedSearchCost`, `ContextCapacity`, `ContextGain`, `DrivenLighting`, `RaceCrossing`,
   `RaceFamiliarity`, `GapClearance`, `GapBonds`, `EulerTrap`, `AdlerRelaxation`), gates (`ConfidenceGate`,
   `ConfidenceSurpriseGate`, `ConfidenceSurpriseUnits`, `CrossingScaling`, `GateEcho`) and keys (`HebbianTrace`,
   `TraceMaturity`). The library's center of gravity moved from the nursery learner's statistics to the stage-2 reading.

**Outstanding items from 2026-10-15, rechecked.**
- *Moved.* Item 1 (organism dynamics outside rooted theorems): partly, through A_inh, A_T, `SpineCoercivity`'s lower
  bound, `SpineRead` and `SpineStuartLandau`; normalizability (e^(−H/T) integrable), Langevin EP for the Stuart-Landau
  sector and a basin lemma are still owed. Item 5 (imports flags): 45 → 302 flagged nodes. Item 9 (EP budgets): partly,
  through `NudgeNoise.estSym_bias_le` (symmetric nudge bias O(β²)) and `symNoise_eq` (noise ∝ 1/β), and
  `EPWriteGrowth.firstWrite_equilibrium_ratio` (finite-time write); settle, sampling, discretization and burn-in budgets
  remain receipts. Item 12 (hand-maintained lists): all 369 modules sit in the build closure (340 direct imports plus 29
  transitive), but the list is still kept by hand.
- *Not moved (checked on 2026-11-07).* Item 4: "UNCONDITIONAL" and "converges" still in `KuramotoFlowGlobal`, `Ascent`,
  `Capital`. Item 13: `StrongPLMBasin` is still uninstantiated and without a node; no lemma links `GroundedLaplacian` to
  it. Item 14: kinds other than proven and assumed are still unused. Item 15: rungs unchanged (2 and 26; the BKT family
  still at rung 0). Item 21: `Tools/GenViews.lean` still calls `line.trim`. Item 24: `Meta.lean` and `Foundation.lean`
  still say "unverified-pending-build". Item 2 (code linkage): the correspondence suite covers none of the 64 newest
  modules. Items 3, 6, 7, 10, 11 and 22-26 were not re-audited here.
- *New since the maps.* The stage-2 laws are each stated over their own representation (no shared reading module, three
  definitions of share, four copies of the delta-rule collateral identity), all `mathematics` or `unrooted`; the race is
  unproven; there is no Lean on limit cycles, pacemakers, entrainment or coupled organisms; and the identity work recorded
  in project notes for 2026-10-19 (`CLRBondCollapse`, `CoherencePartition`: union_deficit, cotenant, Basel budget) is not
  in this library (no file or declaration by those names).
- *Edges.* All four verified edges of 10-15 (and E30, E31) concern the v0.1x nursery learner. The stage-2 files were
  written alongside DESIGN decisions (read_floor with `ThermalReading`, the d345 fold failure with `HomeDilution`, the
  phase bells with `PhaseBellSeparation`, the bias line with `ProtectedShare`), but no edge audit like the 10-15 one,
  separating Lean-first from post-hoc and verified from untested, has been run for them.

## (h) Added on 2026-11-07, after this survey

Twenty-eight files. The first five and DepthLaw were each written by an agent from a spec, then reviewed and compiled
again independently; StreamAddress, ChiralRing and ClockInvariance were written directly, and so were the six of
2026-11-08 (AnswerChain, SnapshotEvaluation, RaceOrderCertificate, MouthCapture, AnswerHomeostasis,
SoftAnswerBound), FillerLoop, CoLitCopies, FamilyLottery and CopiesSplit (2026-11-09), and GibbsMetric,
TriangleSeed, ShapeSignature, StationaryCirculation, SpineCirculation and KeyWear (2026-11-10), and
SelfWritingRing and FiniteNudge (2026-11-11). OneCapitalTrade (2026-11-12) was written and compiled by a worker
from the ring's review and integrated by the lead. WinnerPower and BandHandoff (2026-11-14) were written directly by the lead. RaceLowKey, WearHorizon, MaskedWrite and BandWindow (2026-11-15) were written by two workers and recompiled by the lead; DressedDrag (2026-11-15) by the lead. All use
standard axioms only (DESIGN 11.204-11.206, 11.205 (b), 11.211, 11.214-11.217, 11.219-11.221, 11.234, 11.240,
11.241, 11.246, 11.265, 11.266, 11.272).

| file | answers | main statements |
|---|---|---|
| `PacemakerCycle` (591924752) | (f) items 7 and 8 | `cycle_orbit` (a limit cycle of the spine's flow); `quintic_hysteresis`, `quintic_fold`; `adler_locks_iff`, `adler_beat`; `turn_per_onset` (the phase bells' tick as each bell's detuning times the period) |
| `FamilySpread` (ee4023c78) | (f) item 3; (c) c4 | `confined_answers` and `confined_fold` (marks confined to the answer class give SiblingSearch's ideal); `full_spread_count` (one home per answer switch); `bounded_iff_confined` (THE DICHOTOMY); `extra_le_harmful` (every extra home is paid for by a harmful mark); `line_marks_iff`, `organism_line_threshold` (with the bias line a first failure spreads only to centered overlaps of at least 3/4; 3/10 on raw overlaps without it); `organism_lifted_threshold` (15/29 from a row lifted to 9/20); `line_bounded_iff` |
| `RaceLead` (ee4023c78) | (c) c8; (f) item 5 | `lead_of_common`, `largest_leads_all` (from a fair start the largest drive leads at every instant); `lead_robust`, `half_margin_sharp` (bounded noise below half the margin cannot flip the race, and above half it can); `race_diff_factor`; `race_diff_unlit`, `race_diff_lit`, `unlit_tie_window` (under lit-only inhibition an unlit lead feeds itself only through the unit's own law, between 0.276 and 0.724); `incumbent_holds`, `challenger_overtakes` |
| `EPRhythmLeak` (ee4023c78) | (f) item 9 | `settle_shift`; `ep_bias_le` (a directed field ε G during the EP windows biases the contrast by at most L abs(ε) g/(m β)); `ep_bias_sharp`; `ep_alternation_exact` (zero in a measurement slot); `leak_rms_le`, `optimal_nudge_grows` (the leak acts as extra window noise, and the best nudge rises); `gain_budget`; `rotation_keeps_coercive`, `rotation_shift`, `linear_contrast_bias_le` (a rotation's bias is abs(ε) a abs(t)/m², whatever β) |
| `RaceNoise` (9af44c4a6) | (c) c8; (f) item 5 (thermal) | `raceWalk_hasLaw`, `flip_prob_eq_Phi`, `flip_prob_tendsto_Phi` (the weaker racer wins with probability Phi(-(d0 + δ/μ)√(2μ)/σ)); `ratio_anti_rate` (a faster race is a noisier one); `temperature_lever`; `organism_flip_odds` (proven brackets: 40.7-41.1% at a 1% drive gap, 9.6-15.4% at 5%, under 1.2% at 10%) |
| `StreamAddress` (bfbf88f3d) | 11.205 step 5 (new territory: continuous operation's credit) | `elig_ge_iff` (the horizon τ log(1/θ)); `exact_iff` (a pulse d after its item's onset addresses that item's slot and no earlier one iff d ≤ H < d + T); `exists_exact_iff` (THE JITTER LAW: a threshold exact for every delay in [d₀, d₁] exists iff d₁ − d₀ < T); `share_eq`, `misattributed_le` (a graded address gives the item at least 1 − e^(−T/τ) of the credit); `organism_exact`, `organism_graded` (at T = 35 TU: τ = 20, θ = e^(−3/2) is exact for delays in [0, 30]; τ = 10 graded misatt
| `ChiralRing` (dd8645380) | (f) item 7(b); 11.205 (b) (not the pacemaker: at TEMP 0.05 the neighbours' lag is too loose to time windows) | `directed_twist`, `directed_wave_still_frame` (THE CIRCULATION: a ring driven by predecessors carries its winding round at g sin(2πq/n), with no unit frequency); `reciprocal_twist` (the reciprocal ring holds it still); `directed_lyapunov`, `stationary_iff_rigid` (W = −Σ cos u falls at (g/2) Σ (sin u_i − sin u_{i−1})² until the ring rotates rigidly); `linear_contracts_iff` (stable iff g cos ψ ≥ 0); `circulation_stability_circle` (circulation² + stability² = g²); `five_units_circulate` |ributes under 1/30) |
| `ClockInvariance` (ba1195593) | 11.211 (why the clock arm equals FCX); 11.205 step 2 (which clocks matter) | `two_first_sure_rewards`, `one_reward_sure_iff` (first_sure's rate in [0.3, 0.4]: one reward is sure iff the trace is empty, two always are); `recent_robust`, `stale_robust` (a window in the slot's own gap sees only the ratio M/m of an uneven stretch); `organism_closed`, `closed_line_exact` (leaks of at most 5/24 between a slot's outcomes keep the surprise below 6/5 at any confidences; the line is exact); `leak_of_interval`, `depth32_closed` (THE GATE IS CLOSED AT 32 BACK: a cue's return, at least 627 TU, is beyond 2τ = 528 TU); `organism_two_failures_leak` (the trial-indexed crossing needs a leak of at least 1/4) |
| `DepthLaw` (cf2eae184) | 11.213-11.214 (stage 2's closure: the depth law and its certificate) | `twoMode_mean`, `twoMode_gram` (THE TWO-MODE LAW: a delta row's LMS mean learns the labels' mean at η(Γ + s₀/K) and the contrast at η s₀/K, exactly); `lift_writes`, `own_tendsto_one_of` (the gain floor delays, it does not cap); `betweenShare_eq` (x = η s²/(K − 1)); `nlms_energy`, `nlms_steady` (the delta rule's resting excess error is RowAveraging's ηJ/(2 − η)); `barGain_plateaus`, `drive_gap_of_plateaus`; `bands_for_depth`, `bands_raised_floor` (one band per factor 3: 304/912/2734 at six floors, 219/657/1969 at five halves); `budget_scaling`, `rate_power_law` (β = 2(a + a_ε)); `acc_ge`, `depth_law`, `depth_certificate`, `depth_certificate_asymptote` (accuracy ≥ A* at every depth given the measured links); `as_built_certificate` (0.77 under the 64-register receipts). At the designated right home (DESIGN 11.215 amended), `depth_law` at the measured constants gives 0.62-0.67 at P256 against 0.82-0.85 measured; H3's sub-Gaussian tail is lighter than measured on 32 of 54 lift-regime checkpoints |
| `AnswerChain` (8b92a28e4) | 11.214 (the ladder's late loss); DepthLaw's H4 (q) and G7 | `chain_const_closed` (THE RELAXATION LAW: an owner's own-class right share moves to q* = (1 − w)/(1 − w + e) at ratio w − e per answer, exactly); `chain_mem`, `chain_const_tendsto`, `chain_const_antitone` (a peak relaxes monotonically); `qStar_sub_slip`, `qStar_sub_persist`, `slip_dominates` (the slip moves q* (1 − w)/e times as much as the persistence); `chain_ge_const`, `chain_eventually_ge` (THE TRACKING BOUND under bounded time-varying rates); `certificate_of_share` (DepthLaw's certificate with a per-depth q(D) ≥ q̄); `late_rates_qStar` (59/74 at the ladder's worst late window, against the 0.9 the as-built certificate assumed) |
| `SnapshotEvaluation` (e06e34063) | 11.214 (the frozen evaluation: whole-unit noise) | `evalAcc_mean`, `evalAcc_mean_ge` (the evaluation's expectation is the units' mean expected share: AnswerChain's share at the snapshot, in expectation); `unit_variance_le` (a share in [0, 1]: variance ≤ m(1 − m)); `evalAcc_variance_le`, `evalAcc_variance_le_quarter` (THE SNAPSHOT NOISE: independent units give variance ≤ (1/N²) Σ m_u(1 − m_u) ≤ 1/(4N)); `organism_sd_bound` (8 units at m = 0.8: standard deviation 0.14) |
| `RaceOrderCertificate` (0ea0d779d) | 11.214 (the certificate on the best right-class home's gain lead; its "neutral right home" reading came from averaging every right-class home, and the designated right home is lifted, DESIGN 11.215 amended 2026-11-09) | `gainAB_drop` (on the drop ramp g = 11/10 + (5/3) m); `floor_lead`; `drive_lead_of_gain_lead` (a gain lead γ is a drive lead D₀(k_lo γ − (k_hi − k_lo) 7/5)); `order_certificate`, `order_certificate_chain` (THE ORDER CERTIFICATE: accuracy ≥ q (P(lead ≥ γ) − n_W Φ(−ρ)); within 0.01-0.03 of measured on 4 of 6 tag-0 runs); `order_race_as_built` (lead 3/20: Φ(−ρ) ≤ 1/2500 per wrong home); `measured_L16_106_P160` (0.929 vs 0.945) |
| `MouthCapture` (32c2942da) | 11.214 (the late erosion: over-trained filler slots take the recall through the mouth; C1's answer cap removes it) | `mouthDrive_norm_le`, `mouthDrive_norm_le_column` (through Hermitian answer couplings the mouth drives a slot by at most its answer norm times the mouth's); `capped_slot_held_out`, `column_capped_held_out`, `capped_slot_held_out_by_winner` (THE READ CERTIFICATE: Hk + κM ≤ r_th 8 (P − LIT) holds a capped slot out, at any training length); `held_out_response` (below r_th the response is at most linear, r I ≤ h), `slotPush_norm_le`; `mouthDrive_rank_one`, `slot_lights_of_drive`, `rank_one_lights` (THE CAPTURE: drive a‖u_k‖ω, unbounded in a); `organism_capture` (as built: column 8, overlap 7 lights against any winner up to power 10); `organism_held_out` (under C1's cap: a column of norm ≤ 2 is held out at winner power ≥ 7.35, mouth norm ≤ 12, key ≤ 4); `half_lt_rt`, `rt_gt`, `rt_lt` (r_th in (0.525, 0.53)) |
| `AnswerHomeostasis` (0f329b0bb) | 11.215 (the closure arm: each hidden unit holds its coupling to the mouth under one bound, organism.py `answer_bound`) | `bound_col_le`, `bound_eq_of_le`, `boundFactor_pos`, `boundFactor_le_one` (after the bound every answer column is within κ; a column within it is untouched; the bound only shrinks, by a positive factor, so the stored action is kept); `cut_colSq` (exact: on a unit code the directional cut takes t (2 − t) |c^H a|² from a column's squared norm), `cut_col_le`, `shrink_col_le` (for 0 ≤ t ≤ 2 neither failure cut raises a column); `KeepsBound`, `keeps_bound_write`, `keeps_bound_cut`, `keeps_bound_shrink`, `keeps_bound_id`, `bounded_forever`, `bounded_any_schedule` (along any sequence of such steps, whichever steps write, every column stays within κ: the training length and the writes per trial, a filler's (D − 1)/16, never enter); `held_out_every_step`, `organism_held_out_every_step` (THE READ CERTIFICATE AT EVERY TRAINING LENGTH, with MouthCapture; at κ = 2 and the organism's measured inputs); `frobSq_le_of_cols` (n units within κ: squared block norm at most n κ²) |
| `SoftAnswerBound` (3100f8a60) | 11.215 (the physics question: the hard rule classed, the reserve form proven) | `bound_scale`, `bound_not_injective`, `boundStep_not_injective`, `bound_ne_flowTime`, `boundStep_ne_flowTime` (THE HARD RULE IS A PROJECTION: columns above κ scaled up by any s ≥ 1 bound to the same block, so the bound, and any write followed by it, merge states and are no time slice of any two-sided flow, with NormalizationFlowObstruction); `softGain`, `softGain_eq`, `softGain_eq_zero` (the bells' rule on the answers: write gain max(0, 1 − (‖a‖/κ)^p), exactly 1 − (‖a‖/κ)^p below the bound, 0 at it); `fence_of_flat_outside`, `soft_flow_keeps_bound` (THE SOFT FLOW KEEPS THE BOUND FOR ANY WRITE: da/dt = g_p(a) v(t) stays within κ whatever v); `soft_core`, `soft_step_le`, `one_sub_pow_ge`, `soft_step_sharp` (one discrete write of at most κ/p per column keeps the bound, by Bernoulli, and κ/p is sharp); `col`, `norm_col`, `softWrite`, `col_softWrite`, `keeps_bound_soft`, `soft_bounded_any_schedule`, `organism_soft_held_out_every_step` (on the answer couplings as a KeepsBound step; κ = 2, p = 2, writes at most 1: the read certificate at every training length) |
| `FillerLoop` (14b239d32) | 11.215 (H-READ's population: the loop below the lit threshold, on which the per-unit certificate is silent) | `phi_eq_linear_add`, `response_le` (φ_I(r) = r (I − 1/20) + r (r² − 1/2)²: in every steady state, lit or not, r (I − 1/20) ≤ the drive); `loop_closure` (THE LOOP'S CLOSURE: units that respond to the mouth and push it back multiply its outside overlap with an action by at most 1/(1 − g), g = γ Σ β_k² / J < 1); `loop_unbounded` (at unit gain no bound holds: sharp); `gain_le_count`, `gain_lt_of_count`, `count_line` (under the answer bound 2 against a winner of power P the gain is below 1 with fewer than 2 (P − LIT) − 1/80 units on the action); `population_held_out` (THE POPULATION CERTIFICATE: below unit gain, with every unit's budget holding at the closed-loop overlap, the whole population is held out in every steady state, none assumed held out); `organism_loop_gain` (smoke 3 of FCXP0KS: summed squared overlaps at most 24 per action, winner power at least 6.44, mouth response at most 1 assumed: gain below 0.52, factor 2.1). MEASURED (DESIGN 11.215, 2026-11-09 07:36): the loop's population is every hidden unit outside the winner (Σβ² 47-56 on the soft organisms, not read_cert's fillers' 8-32); γ median 0.76-0.77, at most 1 in 95% of recalls, up to 1.63 under a weak winner push; the loop's gain median 0.26-0.31 (max 0.74); ρ ≤ Σβ²/J in 603 of 604 lit recalls; γ Σβ²/J < 1 in 382 of 384 soft recalls against 35 of 176 (P160) and 0 of 44 (P208) lit recalls as built, where the gain nears 1 as the lit winner disappears |
| `CoLitCopies` (bec3c19e7) | 11.215 (why H-READ's coverage falls at 24 back: copies of one answer lit together) | `drive_bound` (r I ≤ h + 1/20 in every steady state); `colit_share_le` (THE SHARED DRIVE: n copies lit together, each under the others' lit-only inhibition, have total lit power T with 8 (n − 1) r T ≤ n (h + 1/20)); `one_copy_inhibition`; `colit_total_lt` (THE CAP, every n ≥ 2: τ ≥ 6 LIT, ρ² ≤ LIT/2 and h + 1/20 < 8 τ ρ give T < τ, from (LIT n + τ)(n − 1)² − LIT n³ = (τ − 6 LIT)(n − 1)² + LIT (n − 2)(4n − 3)); `rt_lt_526`; `organism_colit_cut` (as built, at drive up to 27.5, T < 6.6 for every n ≥ 2, against at least 7.44 for one copy of power 8 or more, `organism_one_copy`); `organism_colit_budget` (the certificate's budget at the whole lit-only inhibition below 27.78, under the 27.87 measured at 105's co-lit recalls). MEASURED (DESIGN 11.215, 2026-11-09 09:57): recalls with copies lit together 0 at 16 back, 8 of 185 and 18 of 177 at 24 back, none certified, all right; their total lit power 4.3-5.1 against 6.7-7.8 with one copy; the symmetric law underestimates 106's by 10-35% |
| `FamilyLottery` (92d63efdc) | 11.216 (how families grow: where the 6-, 7- and 8-home units come from) | `family_eq` (homes = classes served + strays, exact); `strays_eq_zero_iff`, `fold_of_fresh` (THE FOLD AS THE LOTTERY'S LIMIT: no strays iff every newborn settles on a class not yet served, then one home per class); `geometric_mean`, `geometric_strays`, `shadow_copies` (a class's attempts: 1/q on average; strays onto class j: r/q); `births_solves`, `births_unique`, `births_nonneg` (the first-step equation's one solution); `land_eq_mul` (WALD, CLASS BY CLASS: a class's expected homes = π_j × the family's expected births); `wait_for_class` (THE FAMILY WAITS FOR ITS RAREST CLASS: at least 1/π_j), `popular_copies` (π_i/π_j); `uniform_births` (n H_m, the coupon collector); `wait_for_class_sup`, `copies_ge_sup`, `popular_copies_sup` (the same bounds with chances that move as classes are served); `organism_uniform` (4 classes, a fair lottery: 25/3 homes, 25/12 per class). MEASURED (DESIGN 11.216, 2026-11-09; birth traces of L24_105_t1 and L16_106_t0 to P84, identical): of 74 births, 64% while the birth class's right homes were all marked there, 30% with no right home; 31% of newborns never settle; 33% settle in their birth class (0.14-0.69 by family); 69% of settled homes are strays (24 born for another class, 11 born at home while its homes were marked); the fair lottery's tail of units of 6 or more homes (13% of families) matches the ladder's 14%, its family size (8.33) does not (11.55) |
| `CopiesSplit` (df17753d1) | 11.217 (when copies lit together stay together: the family size behind co-lighting) | `split_is_race` (two of n equal lit copies race by RaceLead's `race_diff_lit`, the other n − 2 as the rest R = (n − 2)(x² − θ²)); `splitRate_eq` (μ_n = −1/5 + 3x² − 5x⁴ + κ((3 − n)x² + (n − 1)θ²)); `splitRate_antitone` (EVERY COPY ADDED SLOWS THE SPLIT, by κ(x² − θ²)); `split_at_steady`, `hold_iff_drive` (THE LINE: at the copies' steady state x μ_n = 34x³ − 4x⁵ − h, so they hold together iff h > 34x³ − 4x⁵); `few_copies_split`, `few_split_at_drive` (TWO OR THREE ALWAYS SPLIT, at any drive up to 27.5); `four_copies`, `four_at_drive` (four split at drives up to 20 and hold at 22 or more); `many_copies_hold`, `many_hold_at_drive` (FIVE OR MORE CAN HOLD, at every drive of 14.5 or more); `rth_sq_bounds`. MEASURED (DESIGN 11.215-11.217, 2026-11-09; per-recall certificates of ten ladder runs): every co-lit recall (66) lights the homes of a unit with 5-8 homes, and each of the seven such units has some; in the 73 units with 4 homes or fewer copies lit together once, beside another unit's 8 homes; the copies stayed lit to the window's end in four runs (50 recalls) and lit only at its start, then split, in two (16; seed 105 at 32 back); a 6-home unit ended alone in 9 recalls and all-lit in 4 (for 5 or more copies the single-winner state is stable too, `held_out_below`) |
| `GibbsMetric` (4d62777a8) | 11.219, 11.220 (the couplings as a manifold: the metric of a thermal state, and the seed at any size) | `gibbsMetric_form_eq`, `gibbsMetric_form_nonneg` (the table of the bonds' covariances is a metric: its form on a direction is a variance); `gibbsResponse_hasDerivAt`, `gibbsMetric_response` (an entry is a response: a mean moves at β times the metric); `gibbsCov_prod_cross`, `gibbsCov_prod_fst`, `gibbsCov_prod_snd`, `tree_metric_offdiag`, `tree_metric_diag` (pieces that share nothing do not see each other: A TREE IS FLAT, at any temperature); `gibbsCov_unit_out` (ONE UNIT IN THE FIELD OF THE REST: the metric is the unit's own covariance averaged over the rest, plus the covariance of the unit's means over the rest with the unit summed out, whose energy is `unitFree`; the law of total covariance); `gibbsCov_unit_out_ge` (summing a unit out can only lose metric); `gibbsCov_unit_out_fst`. CHECKED BY NUMBER, not proven (studies/d1220_signature, parts B, F, G): the cold form of the step, stiffness ½ (d log κ)² plus share κ dwᵀ L′⁺ dw plus the reduced graph, exact on eight graphs in any order of taking the units out |
| `TriangleSeed` (4d62777a8) | 11.219, 11.220 (the three-unit seed, cold) | `tri_split`, `tri_split_path` (SCALE TIMES SHAPE: the metric is ¼ (d log τ)² + (dx² + dy²)/y²); `triMetric_eq_neg_half_hess` (minus half the second derivative of log τ); `shape_onto`, `shape_determines`, `shape_centre` (the shapes fill the ideal triangle); `tri_tree_face`, `shape_on_side`, `tri_cross` (a side is a tree, the inside is the cycle); `tau_eq_mul_aEff`, `tri_chain_split` (the triangle is a chain of two bonds plus one share direction of weight κ/a_eff); `tri_fold_pure`, `tri_fold_pure_le`, `fold_weight_le` (A CORNER IS THE QUOTIENT: moving strength t between a unit's two bonds, with the bond that is left kept as it was, costs t²/τ); `flux_fold`, `flux_open`, `flux_closed` (the flux gate); `fold_many`, `fold_many_le`, `fold_many_aligned` (any number of bonds to clamped phases act as one bond); `series_along_line`, `series_bend`. NOT A THEOREM: that this form is the cold limit of GibbsMetric's metric (checked by number only) |
| `ShapeSignature` (4d62777a8) | 11.218-11.220 (lookup, composition or quotient: the shape of four classes) | `contrast_dist`, `contrast_dist_budget` (the three contrasts come from the six distances; their shares are a point of a triangle); `additive_minor`, `additive_of_minors` (COMPOSITION = closed minors, tables of any size); `equal_contrasts_iff`, `orthogonal_contrast`, `lookup_overlap`, `equal_contrasts_lookup` (THE CENTRE IS A LOOKUP: equal contrasts iff opposite edges are perpendicular); `perpendicular_contrasts_iff`; `binding_corner` (a corner is a quotient); `contrast_inner`, `contrast_diff` (the parallelogram test); `shapes_fill`. MEASURED post hoc on 11.218's recorded distances (8 cases): contrast shares within 0.007 of ⅓, as the family rule gives; the six overlaps between class centres run from −0.541 to +0.074 (not a regular tetrahedron; their mean −0.300 to −0.332 is forced by centring); the contrasts' tilt is not set by the home counts (13 of 24, asked 20) |
| `StationaryCirculation` (b77a7240c) | 11.221 (the movement half: a state at rest with a current through it, on any finite set of states; general mathematics) | `stationary_iff_circulation_rowSum_zero`, `detailedBalance_iff_circulation_zero`, `reversiblePart_detailedBalance` (the traffic on a bond splits into the half the two directions share, s, and the half they differ by, the circulation A; rest is every row of A summing to zero, detailed balance is A = 0, and the shared half alone is a reversible medium with the same resting state); `withCirculation_stationary_iff` (A CIRCULATION KEEPS THE STATE: a sign-changing table below the shared traffic, laid on it, keeps the state exactly when its rows sum to zero); `pairEntropyProduction_eq_four_mul_circulation_mul_artanh`, `two_mul_sum_sq_circulation_div_shared_le_entropyProduction`, `entropyProduction_eq_zero_iff_circulation_zero` (THE PRICE: one bond pays exactly 4 A artanh(A/s); the whole pays at least twice the sum of A²/s over ordered pairs; free only with no circulation); `relativeEntropyVelocity_eq_neg_sum_logGap`, `relativeEntropyVelocity_nonpositive_of_stationary`, `relativeEntropyVelocity_eq_zero_iff_of_stationary`, `relativeEntropyAlong_deriv_nonpositive_of_stationary` (the relative entropy to a state at rest never grows and stands still only there; detailed balance is not asked); `squaredDistanceAlong_hasDerivAt_of_stationary` (the squared distance to rest falls at a rate set by the shared traffic alone); `entropyProduction_eq_excess_add_housekeeping`, `entropyProduction_ge_parts_of_stationary`, `housekeepingRate_self`, `housekeepingRate_eq_zero_of_detailedBalance` (the production is the fall to a reference plus the cost of holding the current); `lagRate_sub_lagRate_swap`, `lagRate_add_lagRate_swap_of_stationary`, `lagRate_symm_iff_detailedBalance`, `lagRate_eq_reversiblePart_add_circulation`, `withCirculation_lagRate` (TWO READINGS IN AN ORDER: f then g minus g then f is the current paired with f and g, in any state; every pair reads the same in both orders exactly in detailed balance); `withCirculation_entropyProduction_ge`, `withCirculation_entropyProduction_eq_zero_iff`; `detailedBalance_of_stationary_fin_two`, `threeLoopRates_stationary`, `threeLoopRates_entropyProduction`, `threeLoopRates_not_detailedBalance`, `eq_half_sum_triLoop`, `circulation_eq_half_sum_triLoop` (THE SEED: two states cannot carry a current at rest, three can, at the price log 2; every circulation is a sum of triangle loops through a chosen root). CHECKED BY NUMBER, not proven (studies/d1221_circulation, parts E, F): the count (n − 1)(n − 2)/2 of independent loops; a laid loop never slowed the slowest decay (0 of 1,080 draws). Standard mathematics (Schnakenberg; Hatano and Sasa; Esposito and Van den Broeck) |
| `SpineCirculation` (b77a7240c) | 11.221 (the same on the spine: which drives keep the thermal shape, and a rotation applied to the pull) | `phaseDrift_sum_eq_zero`, `gibbsDensity_commonShift` (the pulls sum to zero; the thermal density does not see a common shift); `extraDrift_gibbs_divergence`, `extraDrift_gibbs_divergence_eq_zero_iff` (THE BRACKET: an extra drift keeps the thermal density exactly where its divergence plus its power against the pull, over T, is zero); `drivenCurrent_gibbs`, `drivenCurrent_gibbs_divergence`, `drivenCurrent_gibbs_divergence_eq_zero_iff`, `power_sub_common`, `twoUnit_power` (unequal frequencies bend the shape by the power of the pulls along them); `commonTurn_gibbs_stationary`, `commonTurn_current_ne_zero` (one frequency for every unit keeps it with a current: rest, not balance, and trivial); `canonPhaseFlow_symm_eq`, `canonCurrent_gibbs_divergence`, `canon_commonTurn_stationary`, `canon_commonTurn_current` (the canon's own phase flow with a symmetric coupling: its thermal density is that of half the coupling energy, kept when frequency plus drive is the same on every unit); `pullSlope_symm`, `rotatedPull_power`, `rotated_fall`, `rotated_rest_iff`, `rotatedPull_divergence`, `rotatedPull_gibbs_stationary` (THE ROTATED PULL: a constant sign-changing table applied to the pull does no work and has no divergence, so the thermal density is kept at any strength, and the flow rests exactly where the plain flow rests); `rotatedCurrent_gibbs`, `rotatedCurrent_gibbs_stationary`, `rotatedCurrent_gibbs_rest`, `rotatedCurrent_along_contours` (its current runs along the contours of the density and is zero at rest); `skew_add_eq_zero_iff` (any pulls, so a nudged or clamped energy too: g + J g = 0 exactly when g = 0; general mathematics); `twoUnit_rotatedPull`, `cyclic_rotatedPull_sum`, `cyclic_rotatedPull_sub`, `cyclic_rotatedPull_sq`, `cyclic_commonTurn_iff_rest` (THREE UNITS, THE SEED: with two units the rotation is a common turn; with three and the cyclic table it has no common-turn part, and all units move alike only at rest); `jumpRates_circulation_eq_zero`, `jumpRates_lagRate_symm`, `jumpRates_housekeepingRate_eq_zero` (the grid jump medium has no circulation of its own); `drivenJumpRates_stationary_iff`, `drivenJumpRates_relativeEntropyVelocity_nonpositive`, `drivenJumpRates_lagRate`, `drivenJumpRates_lagRate_sub_swap`, `drivenJumpRates_entropyProduction_ge`, `drivenJumpRates_entropyProduction_eq_zero_iff` (a table laid on the grid medium: kept state, fall, readings and price). Beside `EPRhythmLeak` Part C: a rotation of the STATE shifts the settled state (`rotation_shift`); a rotation of the PULL does not. NOT THEOREMS: the fall to the thermal density in the continuum (simulated for the seed, part J: every toleranced line holds); the thermal statement for a general nudged energy; which table a given drive lays on the grid. NUMBERS ONLY (part H5): an antisymmetric part of the COUPLINGS bends the thermal shape from three units on. Not a pairwise coupling, not a clock, not in the organism |
| `KeyWear` (c5ee86fa6) | 11.234 (why a key worsens with use, and what a write that leaves the key rows alone does, in a model of second moments) | `wearPower_closed` (THE WEAR LAW'S FORM: a key that is the running mean of its hearings, stepped before every hearing by a zero-mean step of power d2, has off-cue power (a + d2/6)/N + (d2/3) N − d2/2 after N hearings); `wearPower_no_write`, `wearPower_no_write_antitone` (with no step it is a/N and never rises); `wearPower_ge_line` (with a step it grows without bound); `wear_floor`, `wearPower_ge_floor`, `wear_best_age` (it is never below 2 √(A ρ) − d2/2, with A = a + d2/6 and ρ = d2/3; A/x + ρ x meets 2 √(A ρ) where ρ x² = A); `best_age_as_measured` (with the fitted A = 1.01 and ρ = 2.572e-5 that age lies between 198 and 199 hearings; receipt 11.225); `settle_iterate` (for contrast: a step that takes in a fresh hearing at a fixed weight e settles at e a/(2 + e)). Beside `HebbianTrace`, whose `trace_step_is_running_mean` is the cleaning half. NOT THEOREMS: the recursion itself (assumed; measured in 11.225 and 11.230), the independence of the steps, the bend above about 14,000 hearings, why the write's key step is mostly noise, and anything about the race or learning (11.233's lines) |
| `SelfWritingRing` (ce6d4af61) | 11.238-11.240 (a toy model, not the organism: a driven one-way ring whose bonds write themselves; do stored order and flow rise together?) | `capital_ascent` (dC/dt is a sum of squares along any trajectory); `flowing_state`, `flowing_solution` (lag psi, bonds r cos psi, rate omega + (r/2) sin 2 psi); `settled_capital`, `settled_power`, `settled_power_capital`; `settled_trade` (THE TRADE: per bond p = 2c(r - 2c)), `stable_iff_capital_above_quarter`, `trade_antitone` (on the stable branch flow falls as stored order rises); `bondForm_neg_iff`, `self_written_stable_of_small_winding` (8 abs(q) < n), `unstable_witness`; `second_capital_ascent`; `corise` (within one lag both rise while the bonds grow); `nine_units_flow`, `eight_units_edge`, `five_units_shed`, `five_units_half_step`. The passive write does not close the loop |
| `FiniteNudge` (b87cb5696) | 11.241 (mathematics only, exact Gibbs averages of a finite state set: how the founding law I = dC/dt >= 0 sits in the learning write, and its entropy ledger) | `nudgeCapital_path_hasDerivAt`, `finite_nudge_ascent` (at any nudge n the centred write is the exact slope of [Phi(K,+n) - Phi(K,-n)]/(2n) - cost, so that capital rises at eta times the sum of squared writes); `bracket_eq_average_reward` (the bracket is the expected reward averaged over every pull from -n to n); `write_tendsto`, `nudgeCapital_tendsto` (the limits as n -> 0: the covariance rule and expected reward less cost); `oneCapital_path_hasDerivAt`, `one_ascent` (with the Hebbian term added, one write climbs one capital C = Phi(K,0) + mu [Phi(K,+n) - Phi(K,-n)]/(2n) - cost); `Phi_eq_held_add_entropy`, `held_path_hasDerivAt`, `entropy_path_hasDerivAt`, `entropy_scaling_nonpos` (the ledger: free capital is what is held plus entropy over beta; what is held rises by free capital gained plus heat out; entropy falls by beta times that heat; with the world silent, growing every bond in proportion never raises entropy). Not the organism; not the canon product; the literature was not searched |
| `OneCapitalTrade` (a15fa3c53) | 11.246 (mathematics only: one bond whose write and pull are two slopes of one capital b(u, K); the general form of the ring's trade) | `envelope`, `settled_pull_power` (power per bond = c'(psi)^2); `trade_slope` (dp/dc = 2c''); `form_neg_iff_curvature` (the bond's form is negative iff c'' < 0); `trade`, `trade_iff`, `no_corise` (on a connected stretch with c'' < 0 and c' never zero, more stored capital means less power); `power_stationary_at_edge`; `hebb_power` (gives back p = 2c(r - 2c)); the limits as counterexamples `one_sign_needed`, `stretch_needed`. No dynamics, no ring-level stability theorem, uniform settled states and separable bonds only; the consequence for the life law is a reading; the literature was not searched |
| `WinnerPower` (b7c1df00f) | 11.265 (the read certificate's supply side: the winner's power derived from its drive, and the certificate's share tied to the depth law's lift tail) | `phi_lit_strictMono` (the lit branch, r^2 >= 3/5, rises with the drive at every extra decay I >= 0); `winner_power_ge`, `winner_power_le` (two units driven at least, or at most, phi_I(rho) hold power at least, or at most, 2 rho^2); `amplitude_of_cut_drive_linear`, `amplitude_of_cut_drive` (a drive cut lowers the power by at most its square at every inhibition, and by at most its 2/5 power where rho^2 >= 2 (1/5 + I)); `drive_at_lift`; `read_certified_of_drive` (MouthCapture's certificate with the winner's power derived, not measured); `not_certified_of_weak_drive`; `read_certificate_depth` (the certified share is at least 1 - eps_R - eps_M at every depth whose budget meets the depth law's writes); `read_certified_as_built`. Steady states of single units only; the steady law has not been measured per recall; the winner's inhibition and key currents are parameters; the probabilities are given reals |
| `BandHandoff` (35d09d319) | 11.266 (where the cost of depth comes from in the reading: the context is handed from band to band, and the share falls only as bands run out) | `exists_rung_in_window`, `window_sum_ge` (bands whose rates step by 3 always have one band inside a window of ratio 3, so the weights sum to at least the window's floor); `window_sum_eq_zero` (a fixed bank has a slow edge); `schedule_sum_ge` (at DepthLaw's schedule the bound holds at every depth); `budget_of_rate` (the least budget between L (1 - x_hi)/(8 x_hi) and L/(8 x_lo) + 1); `band_budget`, `band_budget_ge` (the budget grows as the number of bands, in both directions); `log_law` (at most L (2 + log_3((D - 1)/(5/4)))/(eps_0 eta w_min) + 1); `as_built_window`, `six_band_edge`. The window function, its floor, the equal band powers and the efficiency bounds are hypotheses; the window's form is not derived; no organism with more than six bands has been run |
| `BandWindow` (a1e371ed4) | 11.272 (BandHandoff's window function, derived for the bank as built) | `dev_closed` (the strike's deviation in closed form); `crowd_mean`, `crowd_variance`, `crowd_moments` (earlier trials' strikes, on Mathlib's probability); `between_share_block` ((1 - 1/K) G/(Gamma + G + V + F)); `slow_edge`, `asBuiltWindow_eq_zero` (lag at least 67: weight zero for z above 11/10), `six_band_slow_edge` (zero from 536 back); `window_floor`, `asBuiltWindow_ge`, `six_band_window_sum_ge` (deviation at least 3/8 on z up to 5/8; the weights sum to at least (3/8)^2/((3/8)^2 + Q) from 16 to 304 back). The bound Q on crowding and fillers is a hypothesis and the derived floor is loose (about 0.08 against the measured 0.21 to 0.30); the budget theorems are not re-instantiated |
| `WearHorizon` (a1e371ed4) | 11.272, 11.268 (the as-built law's domain in depth, and its removal by the lever) | `wear_at_budget`, `depth_cap`, `depthCap_strictAnti` (as built the wear at the budget passes any level beyond an explicit depth, lower for a larger budget); `lever_no_cap`, `lever_changes_domain` (with the lever the wear is a/N and has no cap). The wear constants and the hearing count are measured; the budget term is not modelled |
| `MaskedWrite` (a1e371ed4) | 11.272, 11.268 (the contrast write on a fixed class of couplings) | `inner_mask`, `restricted_partial`, `masked_ascent`; `masked_nudge_ascent`, `masked_one_ascent`, `masked_reward_ascent`, `masked_write_tendsto` (FiniteNudge's ascent laws with sums over the class); `masked_rate_le_full`, `masked_rate_eq_zero_iff`; `masked_scaling_raises_entropy` (FiniteNudge's entropy scaling law does NOT carry over: a two-state case where the entropy rate is positive) |
| `RaceLowKey` (a1e371ed4) | 11.272, 11.269 (rivals with a low key and full gain; the certificate with slots left out) | `drive_lead_of_low_key`, `low_key_cap_iff` (the largest cap (5/7) k_lo (g_lo - gamma): 0.355 at neutral gain), `low_key_as_built` (flip at most 1/2500, by the canon's bound), `order_certificate_excluded` (accuracy at least q (P(lead) - n_W phi - u)), `order_certificate_mixed`. The right home's gain and the keys are measurements |
| `DressedDrag` (a1e371ed4) | 11.272, 11.271 (a model of a defect on a lattice whose couplings learn) | `steady_speed` (speed F/(gamma_0 + kappa/eta)), `lag_closed`, `drag_rescales_time`, `lifetime_two_term` (tau_0 + c/eta), `ratio_geometry_free`, `size_ratio`, `pair_closes`. Not derived from the coupling rule; the steady form is used without an error bound |
| `BudgetRule` (6822cc716 to part M, 2026-11-18) | 11.295 to 11.313 (the price of coupling as a state: a held total in place of the chosen price r) | A `sqPrice`, `sqDrift`, `sq_budget_conserved`, `sq_budget_ascent` (the price that holds Σ K² is forced; the rule climbs the gain's potential on the sphere); B `cost_budget_joint_descent`; C `write_then_rescale_sq`, `write_then_rescale_hasDerivAt` (write-then-rescale IS the square budget to first order); D `thermal_cost_budget_ascent`, `thermal_hebbian_sq_budget_ascent` (ensemble forms); E `patternRate_neg_iff`; F `hebb_budget_pattern_rate`, `hebb_pattern_neg_iff` (a pattern shrinks iff k·χ/ū < 1), `hebbian_budget_no_scale` (the budget is not a parameter); G `two_phase_ge_uniform` (the common-tangent step); H `eigen_abs_le_rowSum`, `hebb_every_pattern_shrinks`; I `dangling_bond_shrinks`, `dangling_bond_shrinks_beside_body` (a bond to a site with no other bond shrinks at any size while the price is at least 1/(4T); beside a uniform body with kb/T ≤ 2ū; one bond, one direction; first named `sea_absorbing`, a reading the runs of 11.306 refuted); J `gathered_coupling`, `body_fraction`, `gathering_cools`, `weak_share_of_fractions` (algebra of a held total: a share w at zero puts the body at √(1 − w) times the lattice's fraction of its edge; a body at b in a lattice at f holds 1 − (b/f)² at zero); K `yield_hasDerivAt`, `yield_deriv_pos_iff`, `price_hasDerivAt`, `band_pays_iff` (calculus behind 11.308's two conditions: T log Z per unit of budget turns where x·u = 2A, the price u/x turns where x·u′ = u; a band in a box of side L pays when L > c/δ); L `helped_bond_shrinks_iff`, `body_price_gt_iff`, `body_point_lt`, `price_strictAntiOn`, `narrowing_raises_price`, `stop_share_unique` (a weak bond that answers with c·k/(2T) shrinks exactly when the price is above c/(4T); under a held total a narrower band has a warmer body, and where u/x falls its price is higher, so at most one share meets a threshold; the linear answer and c are the model). M `row_falls_above`, `row_held_below`, `strong_rest_exists`, `share_price_strictAntiOn`, `strictAnti_lt_iff`, `strictAnti_le_iff`, `threshold_shares_lt`, `between_thresholds_iff`, `above_threshold_iff`, `below_threshold_iff`, `threshold_shares_eq_iff` (one coordinate with drift u(k) − 2λk has no rest but zero above its largest alignment per unit coupling and a strong rest below it; where the price falls with the weak share, two price levels give a window of shares, and one share exactly when the levels are one; that a row moves as one coordinate and that a band widens above one level and narrows below another are hypotheses, not derived; 11.313 and its addendum support the upper level only). Ginibre's inequality is a hypothesis; first-order statements about a uniform lattice at exact equilibrium phases; of the gathered state only J's algebra, nothing about where its body stands or about its interface |
| `AnswerStiffness` (86355cb82) | 11.305 addendum (what a fixed length does to an old answer; written before the test's runs) | `lengthStep_ratio`, `lengthStep_ratio_ge` (one contrary write raises a fixed-length column's ratio by at least s/κ at every age), `length_forgets` (overlap ≤ κ/√(1 + (n s/κ)²): horizon κ/s writes), `trace_ratio` (the keys' trace: exactly n/N, horizon = age), `softGain_le_mul` (the soft cap freezes at the cap), `soft_looser_iff` (exponent 2: soft-capped is the looser one iff r/κ < (√5 − 1)/2). One column, writes along one direction; nothing about the cut, the gate or the race |
| `DropletThreshold` (2026-11-18) | 11.306 addendum (an explanation of the fall of the onset with the side that the runs did not exclude) | `no_droplet`, `droplet_pays` (cost √λ + Δ(1 − λ)² of a droplet holding the share λ of a conserved excess: below Δ·(4/3)√(2/3) = 1 the spread-out state is cheapest, above it a droplet with two thirds of the excess is cheaper), `uniform_cheapest`, `droplet_cheaper` (in a box of side L: threshold 8κ²d⁶L² = 27τ²), `threshold_scaling` (threshold excess per site falls as L^(−2/3)), `resting_droplet_needs`, `cheaper_in_larger_box` (a droplet can rest only from Δ ≥ 0.65; where it can, a box more than √2 times larger has it as the cheaper state). Published (Biskup, Chayes, Kotecký 2002); algebra only; not shown that the learning lattice is such a system (needs a climbed function, an isotropic boundary cost, τ and κ) |
| `ConservingLearning` (2026-11-19) | 11.315 to 11.320 (a learning law that conserves, one dimension; written before the runs) | `first_integral_hasDerivAt`; `inertia_sub_energy`, `inertia_ge_energy`, `inertia_gt_energy` (with bare inertia a medium whose couplings dip where it is bent carries a kink whose inertia exceeds its rest energy: finite sums, the identification with a kink is the continuum statement of 11.315); `speed_const_iff_borrowed` (one wave speed exactly when inertia is the coupling over c²); `bond_dual_le`, `bond_dual_eq`; `cov_first_integral`, `cov_first_integral_le`, `cov_dip_invariant`, `cov_kink_at_every_speed` (a bond that learns from alignment in space plus agitation in time: a known covariant field theory read as a learning rule); `space_first_integral`, `space_first_integral_le`, `space_no_kink_above` (couplings resting on the alignment in space alone: no smooth kink above the speed √(1 − √(12h)); in the runs the kink stops gaining speed there, it does not tear). Algebra and one-variable calculus; nothing about a lattice, noise, two dimensions or matter. |
| `RateLaw` (2026-11-19) | 11.318 (three statements under the five rate laws; first written by an Opus worker, statements read and recompiled by the lead) | A dissipation, for positive mobilities (the metric 1/m diverges as a mobility goes to zero; a dead bond's term is zero in Lean's division, so the sums are a drag only over bonds of positive mobility, 11.332): `dissipation_ge_distSq`, `dissipation_ge_length`, `dissipation_eq_of_const`, `translated_dress_power` (drag κ/η), `drag_rate_eq_sum`, `added_inertia_eq_sum` (one sum, two laws: the first-order rule's drag times its rate and the second-order rule's added inertia per unit of coupling inertia are both Σ g² of the dress at rest; 11.316 measured them within 2%), `lifetime_ge_two_term`, `coast_tendsto` (stopping distance M η v₀/κ). B fluctuation: `lyap_iterate`, `noise_through_gain`, `lag_times_spread_bounds`, `relax_times_spread_bounds`, `rate_free_products`. C the tracking floor: `track_floor`, `wearPower_ge_pstar`, `constGainVar_ge_pstar`, `constGainVar_eq_pstar_at_opt`, `info_adds`, `every_schedule_ge_mean`, `floors_as_measured`. D any nonnegative averager: `spread_lag_bound`. Finite sums and second-moment recursions under stated independence; no probability space; no lattice or organism is derived; no single inequality covers the five laws. |
| `SlavedTimes` (2026-11-20) | 11.327 item 5, 11.332 (why a law "time = constant/η" cannot tell one mechanism from another where the slaving holds) | `rescaled_solution` (if `x` solves `x' = f x`, then `s ↦ x (η s)` solves `y' = η • f y`), `first_arrival_scales` (a first-arrival time at rate η > 0 is the rate-one time over η), `arrival_times_rate`, `third_rate_forced` (if a time is `τ₀ + c/η` at every rate, two rates fix it and a third is forced). One-variable calculus. The slaving is an assumption of every statement, and in the hole test of 11.276 it holds only at the slow end of the rates; the bare time and the additive form are `DressedDrag`'s model, not this file's. |
| `TraceInFlight` (2026-11-20) | 11.333 step 3, 11.335 (continuous operation: a reward that arrives after further items have been lit; extends `StreamAddress`) | `younger_addressed` (a threshold cannot skip the newer slots); `targetShare_le` (a graded share at most 1/(m + 1)); `gain_le_best`, `gain_best`, `gain_lt_best` (x^m (1 − x) ≤ m^m/(m + 1)^(m + 1), equality only at x = m/(m + 1)); `power_hasSum`, `powerShare_eq` (the item's share of the summed squared weights is that gain at x = q²); `best_ratio_iff`, `best_lifetime_bounds` (the best lifetime 2T/log((m + 1)/m), between 2m and 2(m + 1) cycles); `best_bounds`, `best_one` (1/4), `best_two` (4/27). The step from the share of squared weights to learning speed (independent pulses of equal variance) is modelling and is not in the file. A toy (`studies/d1335_inflight`) checks the variance bookkeeping under that step; it has no learner, so the step to learning speed is unchecked (11.341). Proven for a trace that decays exponentially, read by a threshold or in proportion. Textbook credit assignment in this stream's units; nothing of the organism is run. |
| `MotherSpine` (2026-11-24) | 11.360 (unifying `MotherPrimitive` with twisted `U(1)`/`SpineGauge`, curved `SU(2)`/`SpineSU2`/`NetworkComposition`, and the complex Hermitian Landau + inhibition organism body; reviewed by Opus 5.5) | `motherEnergy_u1_eq_twistedEnergy`, `motherEnergy_u1_zero_eq_spine`, `motherEnergy_u1_eq_cartesianEnergy` (for every complex `C`, `−½ Re(w†Cw)` IS `d = 1` `motherEnergy` with `K = |C|/2`, `R = e^{i arg C}`); `u1Connection_complexTwist_reciprocal`; `motherEnergy_su2_eq_su2TwistedEnergy`, `su2TwistedEnergy_one_eq_su2Energy`, `su2TwistedEnergy_embed` (`2 · twistedEnergy`, twisted `U(1) ↪ SU(2)`), `su2TwistedEnergy_ofQuat_eq_twice_quatEnergy` (energy identity only; `a ≡ 1` slice matches `NetworkComposition` domain); `complexSLBodyEnergy_eq_mother`, `complexSLBody_hasDerivAt_line` (Cartesian directional gradient for complex Hermitian `C`, real Landau gain, and arbitrary finite module family `mods` under `inhEnergy`). Does not cover lit-only inhibition `max(A − θ, 0)`, intrinsic frequencies/shear, noise, clamp, or ODE convergence. |
| `SpineOrganismBridge` (2026-11-24) | 11.360 (spine bridge edges for `DrivenLighting`, `SoftCeilingBank`, `SettledLattice`, and the DESIGN 11.358/11.359 mute-home monopole-blindness law via `cartesianEnergy`; reviewed by Opus 5.5) | `drivenLighting_phi_eq_neg_landauGain` (radial `g = s = 1, μ = −1/5 − I` slice), `softCeiling_step_eq_linear_sl` (degenerate linear Landau gain, `g_ch + lam > 0`), `settledLattice_clr_eq_spine`, `spine_clr_death_line`, `spine_clr_resting_existsUnique_iff`; `modPower_pair`, `cartesianEnergy_pairBond` (`−Re(conj w₀ · (u w₁))`), `monopole_normSq_eq_spine` (`‖w₀ + w₁‖² = registerPower − 2 · cartesianEnergy (pairBond 1)`), `mute_home_iff_bond_max` (`w₀ + w₁ = 0 ↔ cartesianEnergy (pairBond 1) = registerPower / 2`), `mute_home_above_threshold`, `monopole_ratio_of_state_alignment` (`1 + α_state` at equal amplitudes), `phase_aligned_sum_recovers_power`, `exists_phase_aligned_unit`. State alignment only (key-to-state link not proved); `exists_phase_aligned_unit` does not claim a local physical rule learns `u`. |
| `MotherSpineSU2SL` (2026-11-25) | 11.362 (SU(2)/quaternion MotherPrimitive coupling equivalence, extended learning-path body energy, exact quaternion EP envelope/contrast, centered `±β` outer-product limit, and direct drift-zero EP theorems; 90 public theorems, 13 nodes: 11 `.rooted` + 2 `.mathematics`; reviewed by Opus 5.5 PASS) | `motherEnergy_su2_eq_twice_quatCartesianEnergy` (trace normalization `tr I₂ = 2`), `quatConn_reciprocal`, `su2MatrixConn_reciprocal`, `quatCartesianEnergy_param_hasDerivAt_line` (`−½ q_i q̄_j` untied; `−q_i q̄_j` Hermitian-tied via `quatCartesianEnergy_quatHermBond` / `_quatHermBlockBond`), `quatSLBody_hasDerivAt_line`, `quatSLBodyEnergy_embed_eq_complex`; extended body energy `quatExtendedTotalEnergy` (linear clamp drive, frozen-inhibition shift `landau_shift_eq_add_frozenInh`, binary-reward mouth nudges `L_+` and `L_-`, exact fixed-point iff `quatExtended_{pos,neg}_stationary_iff_drift_zero`); Schwarz EP contrast (`quatEP_contrast_exact`, `_hermBond`, `_hermBlockBond`), centered `±β` outer-product limit (`quatEP_centered_contrast_tendsto`, `_hermBond_tendsto`, `_hermBlockBond_tendsto`), and direct drift-zero EP theorems (`quatEP_{contrast,centered}_{pos,neg}_of_drift_zero`). Body learning path only; assumes a C² stationary branch `q*(θ, β)` (IFT existence not constructed in Lean); does not cover competition controller, finite-`β`/finite-step residuals, bell mask, fixed sampled code `c`, `ENTRY_CAP`, `write_keys` partial gradient, or transport learning paths. |

**Corrections to this atlas.**
- (c) c8 "No file proves the race itself": `RaceLead` proves it for units with one shared law and a common inhibition
  signal. That covers global, lit-only and feedforward inhibition. It assumes deterministic or bounded noise.
  - Thermal noise: `RaceNoise` gives the flip probability in closed form (a probit, not a Kramers rate).
  - RaceLead's scope gives this arithmetic: the thermal kick per step, √(2 TEMP DT) ≈ 0.032, is 7-14 times the per-step
    advantage of a 1-2% drive gap. Near-tied sibling races are therefore likely decided by noise.
  - This is not yet measured in the organism.
- (f) item 9 asked for "EP contrast bias ≤ C·gain·residual power". That is the wrong quantity. At the gated-off settled
  state the residual power is 0, but the bias is not. The bias is set by the directed residual's size, abs(ε) ‖G‖/m.
  Gain times power bounds only the squared shift, measured at the running state (`shift_sq_le_gain_mul_power`,
  `kuramoto_shift_sq_le`).
- (f) item 3's "explains 6-14": `FamilySpread` gives the exact laws in the worst-case race with permanent marks. Its
  dichotomy has no middle ground, so the organism's finite families (8.5-13.5) are set by mark fading and race order,
  which are outside the model.

- G7 "`HebbianTrace` and `TraceMaturity` apply directly": true of the tuning window alone. In the organism as built
  the learning write also steps a home's key rows (DESIGN 11.230), so a key's match with its cue is not nondecreasing
  over a life: by the fitted law it is best near 200 hearings and falls after (11.225). `KeyWear` is the law for the
  two together, as an assumed recursion.

**Not covered yet.** These are the next items in (f):
- a running pacemaker as a periodic drive, which has no fixed point;
- the finite-time EP write;
- the race under thermal noise (a Kramers-type flip rate);
- families with fading marks;
- item 1 (the readout law), item 4 (one composed depth law), item 10 (two organisms).
