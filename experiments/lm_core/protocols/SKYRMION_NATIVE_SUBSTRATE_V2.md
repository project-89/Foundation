# Skyrmion native substrate v2

## Progressive build, experiment, and evidence specification

**Status:** registered engineering draft  
**Work:** `lmw2-761921bbeb211b25b795116fde1ca2d7`  
**WorkSpec:** `7adb46b12203b1b70c90c95e1b05d783948cfd38858cccd1469652bda36bff94`  
**Claim ceiling:** documentation and planning only; this document is not evidence that a device works  
**Target:** an honest path from simulation and visible magnetic-domain surrogates to a measured skyrmion reservoir and, only after that, experimentally programmable in-situ learning

## 1. Purpose and decision rule

This specification turns two early skyrmion roadmaps into a buildable research program. The old documents contained useful device ideas—DMI multilayers, spin-orbit-torque writes, microwave drive, Hall/TMR sensing, MOKE development taps, and a mixed-signal supervisor—but mixed those ideas with unearned assumptions about density, topology, coherence metrics, energy, learning, and equivalence to the Coherence Lattice. Version 2 keeps the machine and removes the crown.

The program asks five progressively harder questions:

1. Can our acquisition, phase extraction, controls, and receipts distinguish real driven magnetic dynamics from camera, electronics, and analysis artifacts?
2. Can a partner sample host a repeatably created and identified skyrmion-like texture with a measured internal or collective mode?
3. Can two or more measured degrees of freedom show interaction-dependent dynamics that survive uncoupled, shuffled, saturated, and non-topological controls?
4. Can a fixed physical reservoir improve a preregistered temporal task under leakage-safe evaluation and honest total-energy accounting?
5. Can a physical control parameter be updated from error, persist, selectively alter a target response, and preserve protected responses without merely retraining a digital readout?

Each tier has a stop rule. A failed tier does not become a poetic success. It becomes a receipt, a diagnosis, and either a bounded pivot or retirement of the claim.

## 2. Source custody and inherited corrections

The two parent roadmaps are:

- `papers/roadmap/skrmion_hardware.md`, SHA-256 `b2d6ea24250d6ed17e49b90087a4b611127db2f9757970cba7e83c70eaf7c5c7`;
- `papers/roadmap/skyrmion_overview.md`, SHA-256 `3b522ef6451f1d5377ffac2c8f517a1bb6dea0b2201ae10928ffca904513ff8e`.

They are historical design inputs, not current evidence. Numerical ranges copied from them—pitch, switching energy, read energy, GHz mode range, lock time, yield, density, and cost—must be treated as planning priors until bound to a named material stack, geometry, temperature, instrument bandwidth, and primary source or receipt.

Current internal formal anchors are also narrower than a hardware claim:

- `GeneralizedDirectedLoheField.lean` proves an algebraic, one-state correspondence for tangential transformer attention under an explicit Q/K/V/O map. It says nothing directly about magnetization.
- `NormalizedResidualRetraction.lean` identifies normalized residual addition with a sphere retraction-Euler step and proves finite-step sphere preservation and a geometric defect bound.
- `LoheContinuousDepthLimit.lean` proves conditional numerical-analysis results from supplied stability and local-defect premises. It does not construct a transformer or magnetic solution.
- `FoldCurrentIntegrity.lean` proves properties of a declared value-current proxy and grounded operator, while exposing the proxy-to-residual-power bridge as an obligation.
- `ProtectedInnovationUpdate.lean` and `SequentialAddressedLearning.lean` prove deterministic finite-dimensional update laws for supplied orthogonal cues, targets, schedules, and nonzero innovation. They do not prove cue discovery, physical plasticity, or continual learning in a device.

The old same-word trap remains active: static skyrmion topology is not the already-tested dynamic harmonic winding memory. `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md` and `HARMONIC_SECTOR_FRONTIER_2026-07-04.md` record that distinction. A measured skyrmion can be a useful nonlinear state without being the protected memory mechanism sought elsewhere in the Living Mind program.

## 3. Non-negotiable scientific boundaries

1. **LLG/Thiele bridge, not exact Lohe.** Magnetization dynamics are modeled first by driven stochastic Landau–Lifshitz–Gilbert dynamics. A Thiele equation is a reduced collective-coordinate approximation when a rigid or weakly deforming texture is justified. A phase-amplitude or directed Lohe-type network is a further identified reduction. It is not exact merely because sine couplings or phase locking appear.
2. **Topology is measured, not presumed.** A Hall anomaly, circular feature, or hysteresis loop does not alone establish integer skyrmion number. Identification needs a declared evidence ladder and competing magnetic-state controls.
3. **Topological charge is not a retention guarantee.** Edges, defects, thermal activation, current, field, and finite geometry allow annihilation or escape. Retention is an empirical survival distribution at specified conditions.
4. **A fixed reservoir is not in-situ learning.** Training a linear readout while leaving the magnetic substrate fixed demonstrates reservoir computation. It does not demonstrate physical learning, selective update, consolidation, or Nursery growth.
5. **A bubble surrogate is not a skyrmion device.** Magnetic bubbles may validate optics, tracking, controller timing, and analysis. They receive no skyrmion, DMI, nanoscale, density, or energy credit.
6. **PAS is an observable, not a universal capability score.** Phase alignment can summarize a chosen oscillatory mode. It does not by itself establish computation, topology, stability, causal coupling, or consciousness.
7. **Persistent homology is descriptive unless intervened on.** TSI-like summaries may be exploratory trajectory descriptors. They do not replace static topological-charge estimation or causal controls.
8. **No unmeasured energy claims.** Source settings are not device energy. Report calibrated voltage/current waveforms at the device reference plane, duty cycle, bias networks, RF losses, sensing, control, and reset.
9. **No density extrapolation without an addressable cell.** Geometric packing estimates omit read/write routing, shielding, thermal margins, redundancy, and yield. Report physical texture density separately from usable information density.
10. **No biology or mind claim.** This is a magnetic-computing program. Nursery relevance is conditional engineering traceability, not evidence of sentience or a biological mechanism.

## 4. Architecture and device stack

### 4.1 System layers

The v2 system is split into seven replaceable layers:

| Layer | Responsibility | First implementation | Upgrade path |
|---|---|---|---|
| Magnetic plant | Host textures and dynamics | simulated film or visible bubble surrogate | partner DMI multilayer / skyrmionic MTJ |
| Actuation | Apply field, current, strain, or voltage | calibrated low-frequency field coil | CPW RF, SOT line, VCMA or piezoelectric drive |
| State sensing | Observe static and dynamic response | camera/MOKE surrogate | polar MOKE, anomalous Hall, TMR, STXM/LTEM confirmation |
| Timing/reference | Establish phase and causal timing | shared clock and trigger | phase-coherent RF sources and calibrated reference plane |
| Mixed-signal front end | Bias, amplify, digitize, demodulate | bench instruments | lock-in/ADC/DAC/PLL board |
| Safety interlock | Enforce electrical, optical, RF, field, and thermal bounds | hard current/voltage/time limits | independent hardware watchdog and package telemetry |
| Research control plane | Schedule trials and seal receipts | Foundation/Hermes-agnostic command runner | distributed hardware executors with immutable artifact custody |

The layers must remain separable. An impressive classifier cannot conceal that the “reservoir” was mostly a digital filter. A beautiful MOKE movie cannot conceal an uncalibrated drive. A successful physical response cannot conceal train/test leakage.

### 4.2 Candidate physical stacks

No universal baseline stack is declared. The first partner survey should compare at least two routes:

- **DMI multilayer/Hall-bar route:** asymmetric heavy-metal/ferromagnet/oxide or heavy-metal/ferromagnet/heavy-metal stacks, patterned into a Hall bar with optional constrictions and CPW. This route supports transport readout and controlled SOT experiments.
- **Skyrmionic MTJ route:** a magnetic tunnel junction engineered for zero-field or low-field discrete skyrmion states. This route is attractive for large electrical read contrast and nonvolatile multistate tests, but may expose fewer spatial degrees of freedom.
- **Voltage/strain-controlled reservoir route:** magnetic multilayer on a piezoelectric substrate, with electric-field input and Hall output. This is a credible fixed-reservoir route but has slow mechanics and high external drive voltage in current demonstrations; neither fact may be hidden by quoting only intrinsic estimates.
- **Imaging-first confined-texture route:** micrometre-scale geometry with MOKE tracking. It is useful for causal motion and Brownian-reservoir experiments but is not yet a dense or fast product architecture.

The partner must provide or measure: full layer sequence and nominal thicknesses; deposition/anneal history; geometry; field/temperature operating window; magnetic loops; resistance; known phase diagram; write endurance if applicable; and allowable current, voltage, RF power, laser fluence, and temperature.

### 4.3 Unit-cell and regional addressing contract

The logical primitive is a **measured region**, not an assumed individually addressable skyrmion. A region has:

- a spatial mask or electrical node;
- a declared static-state observable;
- one or more identified dynamic modes;
- calibrated input channels;
- a time-aligned output channel;
- uncertainty and missingness flags;
- an exclusion status for damage, drift, saturation, or unresolved state.

Regions may contain one texture, several textures, or a collective domain. Per-skyrmion claims require imaging resolution and association evidence. Regional actuation is acceptable, but its spatial point-spread function and cross-talk matrix must be measured.

### 4.4 Drive network

Support four typed drive families:

- `FIELD_DC` / `FIELD_AC`: global or local magnetic bias and periodic drive;
- `CURRENT_SOT`: current pulses or waveforms through a spin-Hall underlayer;
- `RF_CPW`: phase-coherent microwave bursts at a calibrated device plane;
- `VOLTAGE_GATE`: VCMA or piezoelectric/strain actuation where supported.

Every drive record contains requested and measured waveforms. Frequency, phase, amplitude, rise/fall time, pulse width, repetition, DC offset, channel impedance, calibration date, and uncertainty are mandatory. A drive mask without a measured transfer function is not a physical input definition.

### 4.5 Sensing network

Use a two-tier sensing strategy:

- **State-confirming channel:** imaging or a validated electrical signature that identifies the candidate magnetic state.
- **Fast task channel:** Hall, TMR, photodiode, or other scalable electrical/optical signal used in dynamical experiments.

The fast channel must be cross-calibrated against the state-confirming channel on a preregistered subset. If the correlation drifts or becomes state-ambiguous, task runs stop. Hall response must be decomposed as far as practical into ordinary, anomalous, longitudinal-mixing, thermal, and candidate topological contributions; the label “topological Hall” is not assigned by subtraction convenience alone.

## 5. State mapping and honest mathematical bridge

### 5.1 Primary field state: LLG

The plant state is a magnetization field `m(r,t)` with approximately unit norm. The primary model is driven, damped, and—when thermal behavior matters—stochastic LLG:

`dm/dt = -γ m × H_eff + α m × dm/dt + τ_drive + τ_thermal`,

where `H_eff` is derived from the declared exchange, anisotropy, DMI, Zeeman, magnetostatic, and boundary terms. Each term included in fitting must correspond to a material or geometry parameter, a measured prior, or a sensitivity range. Simulation parameters are not measurements merely because they produce a familiar image.

Minimum LLG closure observables are magnetization or proxy trajectories under held-out drive sequences, mode spectra, phase lag, amplitude response, switching/escape events, and spatial response where available. Fit and validation cohorts must be separated.

### 5.2 Collective-coordinate state: Thiele and mode coordinates

When imaging supports a coherent texture, define a tracked center `R_i(t)`, radius or breathing coordinate `ρ_i(t)`, helicity/chirality proxy where identifiable, polarity, candidate charge, and confidence. A Thiele-type reduction may be fit:

`G_i × v_i + α D_i v_i + ∇U_i(R_i) + Σ_j F_ij + F_drive,i = residual_i`.

This reduction is accepted only if deformation residuals remain below a preregistered threshold and held-out interventions are predicted. Failure of rigid-texture closure is scientifically useful; it directs the program back to field or multi-mode models.

### 5.3 Phase-amplitude network

For an identified narrowband mode, extract analytic amplitude `A_i(t)` and phase `θ_i(t)` from a preregistered band and reference. A candidate reduced model is:

`dθ_i/dt = ω_i(t) + Σ_j K_ij(A,θ,t) sin(θ_j-θ_i-δ_ij) + u_i(t) + ε_i(t)`.

Directed or matrix-valued coupling is allowed. Reciprocity is tested, not assumed. The phase reduction must beat independent-oscillator, shared-drive-only, linear state-space, and generic nonlinear autoregressive baselines on held-out interventions.

### 5.4 LLG/Thiele ↔ Lohe-type bridge

The allowed claim is a conditional model-identification statement:

> If the measured or simulated LLG dynamics admit stable normalized mode coordinates, if a controlled collective-coordinate reduction closes, and if the tangent component of the identified interaction field is well described by directed matrix transport, then that reduced field may be represented and tested as a generalized Lohe-type network.

This is **LLG/Thiele bridge, not exact Lohe**. The Foundation Lohe theorems supply useful proof shapes—tangency, covariance under explicit intertwining, retraction-Euler identity, and conditional continuum convergence—but do not discharge any magnetic bridge premise. The continuum-limit result especially requires supplied uniform stability and local-defect constants; a finite fabricated array does not inherit them automatically.

### 5.5 Current and grounded stability observables

For an oriented measurement graph, define a registered current proxy only after choosing the physical amplitude:

`J_v = Σ_(i→j) sqrt(V_i V_j) sin(θ_j-θ_i)`.

Possible `V_i` include calibrated modal power, amplitude squared, or another nonnegative measured quantity. The choice must precede outcome inspection. `J_v` is not electrical current and is not automatically residual power. A bridge requires either direct power accounting or an identified inequality with uncertainty.

Grounded relaxation is estimated from perturb-and-release experiments: perturb selected regions, hold the decoder/reference region fixed or measured, identify the local linear response, and estimate the slowest grounded relaxation rate with confidence intervals. Do not substitute a full-graph Fiedler value when the experimental boundary is grounded.

### 5.6 Fixed reservoir versus in-situ learning

The v2 state machine has explicit capability labels:

- `FIXED_RESERVOIR`: physical dynamics are unchanged; only a digital readout is fit.
- `RECONFIGURED_RESERVOIR`: a physical bias/coupling configuration is selected between runs, but not updated from online error.
- `IN_SITU_ADAPTATION`: a physical parameter changes from an error- or outcome-dependent local rule and the change persists for a specified interval.
- `SELECTIVE_CONTINUAL_UPDATE`: a new target is learned while preregistered protected responses remain within tolerance, without restoring a previous physical or digital checkpoint.

Only T4 can earn either of the last two labels. Protected-innovation and sequential-addressed Lean results describe what a supplied orthogonal finite update would preserve. Hardware must separately establish the cue coordinates, approximate orthogonality or interference bounds, controllable update direction, nonzero innovation, gain limits, and retention.

## 6. Control plane and instruction surface

### 6.1 Commands

The executor exposes typed commands rather than arbitrary shell strings:

| Command | Meaning | Required safety preconditions |
|---|---|---|
| `CALIBRATE(channel, profile)` | measure transfer function/reference | calibration fixture and limits loaded |
| `BIAS(field, temperature)` | enter operating point | ramp-rate and thermal bounds |
| `WRITE(region, waveform)` | attempt state creation/change | write budget, cooldown, state-confirming read |
| `DRIVE(region_mask, waveform)` | apply experimental input | reference-plane calibration and interlock |
| `READ_STATIC(mask)` | acquire state evidence | sensor range and background acquisition |
| `READ_DYNAMIC(mask, window)` | acquire time series | shared clock and anti-alias configuration |
| `PERTURB(mask, profile)` | causal intervention | recovery budget and abort threshold |
| `UPDATE(control, rule)` | T4 physical adaptation | allowed only under T4 authorization |
| `RESET(profile)` | return to registered baseline | post-reset verification |
| `SAFE` | de-energize and preserve evidence | always available, hardware-priority path |

The controller may optimize settings only inside a sealed search space. It may not change labels, cohorts, gates, energy accounting, preprocessing, or safety limits.

### 6.2 State machine

`COLD → CALIBRATED → BASELINED → ARMED → DRIVEN → OBSERVED → RECOVERING → BASELINED`.

Any interlock, missing calibration, state ambiguity, drift threshold, timestamp fault, thermal violation, or unexpected topology change forces `SAFE` or `QUARANTINED`. A quarantined run is retained but cannot receive evidence credit until dispositioned.

### 6.3 Autonomous operation boundary

Autonomy may schedule repetitions, randomized order, bounded parameter sweeps, calibration checks, and stop rules. It may not autonomously energize unapproved high-voltage, high-current, RF-amplifier, laser, magnet-motion, thermal, vacuum, gas, deposition, or nanofabrication equipment. Those transitions require a named human/lab operator and local facility procedures.

## 7. Progressive build program: T0–T4

### T0 — digital twin, acquisition twin, and visible-domain surrogate

**Purpose:** make the data and control spine bite before expensive material work.

T0A uses micromagnetic or reduced simulations with frozen parameter sets plus deliberately wrong models. T0B uses recorded or live visible magnetic bubbles/domains when safely available. Bubble work validates optics, tracking, phase extraction, perturbation logic, and receipts only.

Required controls:

- synthetic ground-truth trajectories with known phase/coupling;
- camera-only and electronics-only recordings;
- stationary feature, moving nonmagnetic feature, and randomized timestamp controls;
- shared-drive uncoupled oscillators versus coupled oscillators;
- analysis with hidden labels and preregistered bands;
- negative LLG/Thiele and phase-model cases.

Gate T0-G: the pipeline recovers synthetic parameters within tolerance, rejects null controls, reproduces exact dataset hashes, and produces bit-stable derived metrics under the frozen environment. Bubble results are labeled `SURROGATE_ONLY`.

### T1 — partner single-texture identity and mode closure

**Purpose:** establish a real material state and one reproducible dynamic degree of freedom.

Acquire a partner sample with a documented stack and safe operating envelope. Map field, temperature, current/voltage, and frequency without selecting only attractive states. Build an evidence ladder:

1. magnetic contrast or transport feature above instrument null;
2. repeatable field/current/voltage dependence;
3. agreement between fast readout and an independent state-confirming modality;
4. micromagnetic or established-state consistency;
5. direct or strongly constrained topological identification where the modality permits.

Map at least one resonance or relaxation mode and compare on-resonance, equally powered off-resonance, no-drive, saturated-state, and non-topological-domain controls. Resonant energy benefit is not a mandatory universal threshold; report the full curve and uncertainty.

Gate T1-G: state identity reaches the preregistered evidence tier; creation/read/erase or perturb/recovery succeeds at the declared yield; held-out drive response beats the null model; and no damage/drift exclusion is triggered. If texture identity remains ambiguous, continue as a generic magnetic nonlinear-device lane, not a skyrmion lane.

### T2 — causal coupling and reduced-network closure

**Purpose:** distinguish interaction from common forcing.

Use a pair, chain, or regional array. Estimate phases/amplitudes with uncertainty. Intervene by changing separation, a coupling gate, a waveguide, one region's bias, drive phase, or selectively damping/removing one mode. Randomize intervention order and include sham changes.

Primary endpoints:

- held-out prediction gain over independent plus shared-drive baselines;
- intervention-dependent phase-lag or transfer change;
- locking probability and dwell as functions of detuning and amplitude;
- directed influence with time-reversal and channel-swap controls;
- recovery and grounded relaxation after localized perturbation;
- closure residual for LLG/Thiele-derived, phase-network, and generic alternatives.

PAS may be reported, but a high PAS under one global drive is not causal coupling. Arnold-tongue-like geometry is supportive only if it changes with a coupling intervention and survives multiple-comparison control.

Gate T2-G: at least one coupling intervention changes a preregistered dynamical endpoint in the predicted direction; the registered reduced model predicts held-out interventions; and coupling credit survives shared-drive, analysis, and saturated/non-topological controls.

### T3 — fixed-reservoir computation and memory

**Purpose:** test whether the physical dynamics add useful, repeatable computation.

Choose one small temporal benchmark before data collection: waveform classification, delayed parity/XOR, NARMA-like regression, or a sensor stream with immutable train/validation/test episodes. Input encoding is frozen. The physical reservoir is fixed during the main evaluation. Train only a declared linear or ridge readout on training episodes.

Required baselines:

- linear readout on raw input and lagged raw input;
- matched digital linear state-space model;
- shuffled-time reservoir outputs;
- saturated/non-skyrmion operating state;
- no-drive and repeated-trial noise ceiling;
- parameter-matched software reservoir where feasible.

Report task performance, trial-to-trial reliability, memory capacity or delay curve, calibration drift, latency, throughput, and total wall-plug energy. Separate intrinsic device energy, drive-chain loss, sensing, digitization, control, and offline training.

Gate T3-G: the sealed test cohort beats the strongest preregistered cheap baseline by the declared margin with uncertainty; the advantage vanishes or degrades under a causal reservoir ablation; and energy claims are scoped to measured system boundaries. Success earns `FIXED_RESERVOIR`, not learning.

### T4 — physical adaptation and selective continual update

**Purpose:** determine whether the substrate can change its own useful map rather than merely feed a retrained digital head.

Candidate physical knobs include nonvolatile VCMA state, exchange-bias setting, controlled pinning occupancy, programmable current/field bias, ferroelectric strain state, or a persistent coupling element. The rule must map a local error or confirmation signal to a bounded physical update.

The minimum A→B protocol is:

1. establish A behavior and restart the controller process;
2. freeze readout parameters unless the preregistered design explicitly tests a joint update;
3. apply B episodes and physical update pulses;
4. test B on held-out examples;
5. retest protected A and unrelated controls without restoring a checkpoint;
6. measure physical-state persistence, energy, interference, and spontaneous recovery;
7. compare against readout-only retraining, full reprogramming, random updates, zero-update, and same-cue hostile controls.

Gate T4-G: a persistent measured physical parameter changes from the registered rule; B improves on held-out data; protected A remains within its equivalence margin; the effect survives a process restart; and controls exclude mere readout fitting, transient heating, drift, and outcome leakage. Near-zero innovation and gain blow-up are explicit abort regions, not numerical inconveniences.

## 8. Experimental protocols

### 8.1 Protocol common core

Every experiment freezes:

- question, target claim, strongest falsifier, and retirement condition;
- sample/device IDs and immutable provenance;
- calibration IDs and validity intervals;
- input episodes, labels, split seed, and exclusion rules;
- drive search space and trial budget;
- raw channels, sample rate, trigger, filters, and phase reference;
- preprocessing code hash and metric definitions;
- primary, secondary, and diagnostic endpoints;
- baselines, controls, multiplicity policy, and equivalence margins;
- safety envelope and automatic aborts;
- exact command/environment and receipt destinations.

Exploration may precede preregistration but cannot silently become confirmation. Exploratory runs are tagged and cannot populate confirmatory cohorts.

### 8.2 Resonance and mode protocol

1. Acquire no-drive background and instrument transfer function.
2. Sweep low-to-high and high-to-low in randomized blocks.
3. Repeat at multiple safe amplitudes and operating points.
4. Fit candidate resonances on training sweeps.
5. Predict held-out frequency/amplitude/phase responses.
6. Apply a phase-reset or two-pulse intervention when supported.
7. Reacquire background and state identity after the sweep.

Acceptance requires a reproducible peak or dynamical response beyond the full-chain null, with held-out phase/amplitude prediction and no post-run state-damage flag.

### 8.3 Locking and directed-coupling protocol

1. Characterize each region alone or under a decoupled configuration.
2. Estimate intrinsic frequencies and noise.
3. Apply shared drive with coupling low/off.
4. Repeat with coupling changed while holding delivered drive equal.
5. Sweep detuning and amplitude in randomized order.
6. Perform targeted perturbation of each region in turn.
7. Test channel swap, time reversal, phase randomization, and sham intervention.

Primary analysis is intervention prediction, not a post hoc pretty Arnold tongue. Report uncertainty in phase when amplitude is low; never unwrap noise into a mode.

### 8.4 Retention and endurance protocol

Retention is a survival problem. At each registered operating condition, create the state, verify it, remove or reduce drive as specified, and observe at logarithmically spaced times. Include temperature and read-disturbance arms. Report survival curves, censoring, failure mode, and confidence intervals. Do not convert hours of observation into ten-year retention without a separately justified acceleration model.

Endurance cycles must include periodic independent state confirmation and resistance/thermal diagnostics. A texture that remains visible while its readout or write threshold drifts is not a stable logical cell.

### 8.5 Computation protocol

Use nested separation:

- device and preprocessing development cohort;
- readout-training cohort;
- hyperparameter validation cohort;
- sealed test cohort collected or unlocked only after freezing;
- optional out-of-distribution cohort.

Repeated temporal windows from the same physical episode may not cross splits. All normalization parameters are fit on training data. Report per-device and cross-device results; pooling cannot hide one good specimen.

## 9. Instrumentation and calibration

### 9.1 T0 instruments

- simulation host with pinned solver/version and parameter files;
- camera or USB microscope for surrogate work;
- low-voltage coil driver with measured series resistance and current;
- photodiode where useful;
- shared trigger/DAQ;
- calibrated temperature probe;
- physical beam block and low-power visible source if optical contrast is used.

T0 optics must not be sold as nanoscale MOKE. If magnetic contrast is not independently established, label the data `DOMAIN_CANDIDATE`.

### 9.2 T1–T2 partner instruments

Depending on the sample: polar MOKE microscope, vector magnet or calibrated electromagnet, low-noise current source, nanovoltmeter/lock-in, RF generator, amplifier, bias tee, oscilloscope, VNA or power meter, thermal stage, probe station, and independent imaging such as MFM, STXM, LTEM, or partner-validated equivalent.

Calibrate the RF reference plane with cables, probes, bias tees, and sample fixture included. Measure reflections or bound delivered power. Record magnetic field at the sample, not only supply current. Electrical pulse energy uses measured device voltage and current, including waveform overlap and uncertainty.

### 9.3 Synchronization and phase

All phase-bearing instruments share a reference clock or record enough reference channels to estimate timing drift. Required checks include trigger latency, channel skew, ADC clock stability, filter group delay, camera exposure timing, dropped frames, and phase estimator bias under signal-to-noise sweeps.

### 9.4 Calibration validity

A calibration has an ID, device/fixture applicability, method, coefficients, uncertainty, operator, timestamp, expiry condition, and raw artifact. Temperature excursion, cable change, probe move, amplifier change, sample remount, software filter change, or reference-clock change invalidates relevant calibrations.

## 10. Acceptance and falsification gates

| Gate | Minimum positive evidence | Strongest falsifier | Honest pivot |
|---|---|---|---|
| T0 pipeline | synthetic recovery, null rejection, replay-stable metrics | null data generates claimed modes/coupling | fix acquisition/analysis before materials |
| T1 identity | independent state-confirming evidence plus repeatable fast readout | signature explained by ordinary domain, mixing, drift, or artifact | generic magnetic nonlinear-device lane |
| T1 dynamics | held-out mode response above matched controls | no reproducible mode or damage dominates | relaxation/nonresonant device study |
| T2 coupling | intervention changes predicted cross-region response | shared drive explains all apparent synchrony | independent regional reservoir |
| T2 reduction | registered model predicts held-out interventions | generic baseline wins or residual is structured | retain LLG/field model; reject Lohe reduction |
| T3 compute | sealed test gain and causal ablation | raw/lagged input or leakage matches result | memory/sensor role only |
| T3 energy | calibrated total and subsystem energy | claimed advantage disappears at fair boundary | optimize or retire efficiency claim |
| T4 adaptation | persistent physical change drives held-out B gain | only digital head, heat, drift, or transient state changes | `FIXED_RESERVOIR` only |
| T4 retention | protected A within equivalence bound after B and restart | B gain requires A loss or checkpoint restore | interference mapping; no continual-learning claim |

Thresholds are device- and task-specific and must be registered before confirmatory runs. Legacy values such as PAS `≥0.7`, `30%` resonant write reduction, `2×` energy advantage, or `70%` yield are not universal gates. They may be adopted only with a reasoned power/utility analysis.

## 11. Data and receipt schema

### 11.1 Run bundle

Each run directory is immutable after sealing and contains:

```text
run.json
sample.json
calibrations.json
command.json
raw/
derived/
figures/
stdout.txt
stderr.txt
environment.json
manifest.sha256
```

Minimum `run.json` fields:

```json
{
  "schema_version": 2,
  "run_id": "SKY-T2-...",
  "work_id": "lmw2-...",
  "tier": "T2",
  "claim_mode": "confirmatory",
  "sample_id": "...",
  "device_region_ids": ["r0", "r1"],
  "state_label": "candidate_skyrmion",
  "state_evidence_tier": 3,
  "calibration_ids": ["..."],
  "input_episode_ids": ["..."],
  "randomization_seed": "...",
  "requested_drive_sha256": "...",
  "measured_drive_sha256": "...",
  "raw_artifact_sha256s": ["..."],
  "analysis_commit": "...",
  "environment_sha256": "...",
  "safety_envelope_id": "...",
  "abort_reason": null,
  "started_at_utc": "...",
  "ended_at_utc": "..."
}
```

### 11.2 Derived observation record

Every derived scalar or curve binds:

- raw artifact hash and channel names;
- calibration IDs;
- preprocessing function and parameters;
- time/frequency/spatial window;
- estimator version;
- estimate, units, uncertainty, and quality flags;
- whether it was primary, secondary, diagnostic, or exploratory;
- cohort and split membership;
- missing/excluded reason if absent.

Phase-derived records additionally bind reference channel, band, unwrap method, amplitude floor, and circular uncertainty. Candidate topological-charge records bind spatial calibration, boundary handling, discretization, background subtraction, and an image-quality mask.

### 11.3 Candidate and Decision receipts

A credited result requires:

1. exact WorkSpec and preregistration;
2. immutable run receipts with captured stdout/stderr and exit status;
3. content inventory of code, configuration, raw data, and report;
4. clean candidate parent and changed-path census;
5. independent software/data review;
6. result review for scientific claims;
7. a bounded Decision whose statement cannot exceed the WorkSpec ceiling.

Failed runs remain visible with `credit=false`. A later corrected run may bind already-created artifacts but may not launder evidence from a failed command.

## 12. Safety and failure containment

### 12.1 Home/desktop

- Use only enclosed, low-power visible optics; never improvise with an unclassified or high-power laser.
- Provide a beam block, eye-level avoidance, appropriate eyewear where required, and no reflective jewelry/tools in the beam path.
- Current-limit coil drivers and prevent hot coils from contacting samples or combustible surfaces.
- Keep strong magnets away from medical implants, magnetic media, tools, and pinch hazards; use mechanical restraints.
- Do not improvise microwave power amplification, open RF radiators, high voltage, vacuum, toxic precursors, sputtering, etching, or nanofabrication at home.
- Add a physical emergency-off path independent of software.

### 12.2 Partner facility

Facility procedures govern lasers, RF, cryogens, vacuum, high voltage, strong fields, chemicals, cleanroom tools, compressed gases, and magnetic materials. The research controller cannot override local interlocks. Sample-specific current density, pulse, temperature, and field limits are loaded as immutable safety envelopes.

### 12.3 Device protection

Automatic aborts include over-current, over-voltage, excess reflected RF power, temperature/rate limit, resistance discontinuity, loss of state-confirming signal, amplifier compression, prolonged write failure, excessive drift, or unexpected annihilation rate. After abort, record the last complete pre-fault window and enter `SAFE`; do not auto-retry until the failure class permits it.

### 12.4 Data security

Nonvolatile devices may retain encoded inputs or trained configurations. Define erase verification, sample custody, export restrictions where applicable, and whether raw sensor data contain personal information. T3 gesture or biosignal tasks should use public/synthetic data first.

## 13. Failure modes and pivots

| Failure | Diagnostic split | Pivot |
|---|---|---|
| no stable skyrmion at target condition | material phase versus geometry versus readout | change operating point/stack; keep generic-domain lane separate |
| state only under large bias field | retention versus compute utility | field-biased demonstrator; no nonvolatile claim |
| resonance exists but destroys state | amplitude, duty, thermal, mode identity | low-amplitude sensing or nonresonant operation |
| apparent phase lock under global drive | remove/change coupling; shared-drive model | common-forcing sensor array, no coupling claim |
| strong device variability | per-device calibration versus ensemble pooling | defect-aware reservoir or partner process iteration |
| Hall signal ambiguous | multimodal imaging and mixing controls | TMR/imaging readout; no topological Hall claim |
| MOKE too slow | distinguish plant timescale from camera timescale | electrical fast readout cross-calibrated to MOKE |
| task gain vanishes with lagged-input baseline | memory leakage or easy task | harder preregistered benchmark or memory-only null |
| energy advantage vanishes at system boundary | drive/read/controller decomposition | optimize dominant subsystem; report intrinsic separately |
| physical update improves B but erases A | interference matrix, cue overlap, gain sweep | bounded reconfiguration; no continual-learning claim |
| update is transient heating | cooldown, temperature-matched sham, restart | reject adaptation; redesign nonvolatile knob |
| Lohe-type reduction fails | LLG/Thiele versus generic state-space residuals | retain field/reduced mechanics; no Lohe language |

## 14. BOM and facility tiers

Costs below are planning bands, not quotes. Procurement requires current vendor or partner estimates.

### Tier H0 — analysis-only home lab

**Purpose:** T0A, control-plane and receipt development.  
**Indicative incremental budget:** under roughly USD 2k if a capable workstation exists.

- storage and backup for immutable datasets;
- DAQ/clock emulator or modest USB DAQ;
- temperature/current/voltage calibration references;
- open-source simulation and analysis environment;
- no claim that consumer compute reproduces a specific material without validated parameters.

### Tier H1 — visible-domain surrogate bench

**Purpose:** T0B optics, tracking, drive timing, and safety rehearsal.  
**Indicative budget:** roughly USD 2k–15k depending on existing optics and whether a suitable film is obtainable.

- enclosed low-power optical path, polarizers/analyzer, camera/photodiode;
- translation/focus stage and beam block;
- current-limited coil, amplifier, calibrated shunt, field probe if available;
- mechanical magnet fixture and temperature sensing;
- optional lock-in or software-defined demodulation.

The hardest BOM item may be a trustworthy visible bubble-domain sample. Procurement failure is not evidence about skyrmions.

### Tier P1 — shared university/partner characterization

**Purpose:** T1 single-texture state and dynamics.  
**Indicative project budget:** roughly USD 25k–150k in access, sample fabrication, staff time, fixtures, and iteration; highly partner-dependent.

- documented sample fabrication or commercial/research device;
- MOKE or equivalent state confirmation;
- low-noise transport and calibrated field/temperature;
- RF source, cabling, probes, bias tee, power/reflection metrology;
- partner operator and facility safety.

### Tier P2 — custom pair/array test chip

**Purpose:** T2 causal coupling and T3 reservoir task.  
**Indicative budget:** roughly USD 150k–750k for several fabrication/measurement iterations, excluding major capital equipment.

- lithographic device series with coupling and geometry controls;
- matched saturated/non-topological structures;
- Hall/TMR or other scalable readout;
- RF and pulse electronics, probe fixtures, thermal/field control;
- synchronized multichannel acquisition and device-level energy instrumentation.

### Tier F — dedicated fabrication/productization

**Purpose:** T4 programmable physical knobs and later integration.  
**Budget:** partner/foundry program, commonly beyond USD 1M and not suitable for a home-lab commitment.

- PVD/MBE deposition, lithography, etch, metrology, packaging, yield learning;
- process control for sub-nanometre magnetic interfaces;
- CMOS/mixed-signal integration and RF packaging;
- endurance, retention, reliability, and compliance campaigns.

Do not buy deposition, high-power RF, high-voltage strain-control, or advanced magnetic imaging equipment merely to “own the stack” before T0 data and a partner design review. Access beats altar-building.

## 15. Partner versus home-lab boundary

| Activity | Home/desktop allowed | Partner/facility required |
|---|---:|---:|
| protocol, simulation, analysis, receipts | yes | optional review |
| low-power visible surrogate optics | yes, with enclosure and safety | useful for calibration |
| low-voltage coil drive and camera tracking | yes, bounded | optional |
| claim of nanoscale skyrmion identity | no | yes, multimodal evidence |
| ultrathin-film deposition/anneal | no | yes |
| lithography, IBE/RIE, cleanroom chemistry | no | yes |
| open high-power RF or microwave amplifier work | no | yes |
| high-voltage piezoelectric drive | no | yes |
| strong vector fields, cryogenic or vacuum operation | no | yes |
| STXM, LTEM, high-resolution MFM/NV confirmation | no | yes |
| custom Hall/TMR/CPW device fabrication | no | yes |
| product density, endurance, or yield claim | no | yes, statistically powered lots |

The home lab builds the nervous system: commands, timing, calibration discipline, analysis, controls, and receipts. The partner lab supplies the organs that require hazardous tools and specialist state identification.

## 16. Theorem-to-measurement traceability

| Formal result | What is exact in Foundation | Hardware observable | Unproved bridge obligation | Earliest tier |
|---|---|---|---|---|
| `generalizedDirectedLoheField_tangent` | declared directed matrix coupling projects tangent at unit state | norm-preserving reduced mode coordinate | identify coordinate, field, and transport from LLG/device data | T2 |
| `tangentialAttention_eq_generalizedDirectedLoheField` | transformer attention algebra at one state | none directly | no transfer from Q/K/V/O attention to magnetic operators without a new mapping | never automatic |
| `normalizedResidualUpdate_eq_retractionEuler` | normalized residual algorithm identity | discrete normalized state update in controller/model | show the device/controller implements that update rather than generic relaxation | T2/T4 |
| `norm_normalizedResidualUpdate_of_tangent` | sphere preservation from supplied tangency | stable normalized mode amplitude/coordinate | define normalization and bound measurement/model error | T2 |
| `normalizedResidualUpdate_ode_localError_le` | local error from supplied exact trajectory and variation bound | step-versus-flow closure residual | establish exact-solution surrogate, integrability, regularity, and constants | T2 simulation first |
| `residualDepth_terminalError_tendsto_zero` | conditional inverse-depth convergence | family of discretized controller/simulation trajectories | uniform stability/local-defect constants; not a fabricated-device fact | T0/T2 model study |
| `foldValueCurrent_rotate` | gauge invariance of declared current proxy | current proxy invariant to reference-phase shift | choose measured nonnegative amplitude and validate phase extraction | T2 |
| `currentIntegrity_residualPower_of_bounds` | conditional transfer under explicit bridge bounds | disruptive power and grounded relaxation | calibrate proxy-to-power inequality; identify grounded response | T2/T3 |
| `protectedInnovationUpdate_preserves_readout` | finite Hilbert update preserves supplied orthogonal readouts | A response unchanged after physical B update | identify physical cue/readout vectors, orthogonality error, persistent update direction | T4 |
| `protectedInnovation_ne_zero_of_not_mem_span` | outside supplied protected span implies nonzero innovation | measurable new control direction | estimate span and innovation without outcome leakage; converse is not granted | T4 |
| `addressedDeltaUpdate_commute_of_orthogonal` | exact commutation for orthogonal supplied cues | order-insensitive physical updates | physical update linearity, cue orthogonality, and readout stability | T4 |
| `applyAddressedCorrections_recovers_mem` | finite scheduled target recovery under supplied table/cues | multiple addressed target responses | establish target/cue addressing and bounded physical realization | T4+ |

Traceability runs in one direction only: a theorem tells us what follows if its premises are instantiated. A visually similar device does not retroactively prove the premises.

## 17. External evidence anchors

Use primary papers as method anchors, not authority shortcuts:

- Experimental strain-mediated skyrmion-enhanced physical reservoir with electrical input and Hall output: [Nature Communications 14, 3575 (2023)](https://www.nature.com/articles/s41467-023-39207-9). Its demonstrated seconds-scale apparatus and fixed-reservoir training boundary are more relevant to planning than an isolated intrinsic-energy estimate.
- Brownian confined-skyrmion reservoir with MOKE trajectory readout and time multiplexing: [Nature Communications 15, 8103 (2024)](https://www.nature.com/articles/s41467-024-52345-y). It motivates T3 controls and the distinction between proof-of-concept optical readout and a future MTJ readout.
- Wafer-scale all-electrical skyrmionic MTJ with multiple nonvolatile electrical states: [Nature 627, 522–527 (2024)](https://www.nature.com/articles/s41586-024-07131-7). It motivates the MTJ route; its specific stack and switching result do not transfer to another device.
- Experimentally identified single-skyrmion resonance signature in an MTJ: [Physical Review Letters 122, 257201 (2019)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.122.257201).
- LLG study of collective skyrmion-crystal modes and strong-drive melting: [Physical Review Letters 108, 017601 (2012)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.108.017601). This is also a warning that resonance can destroy the state.
- Numerical single-skyrmion breathing-mode study and collapse boundary: [Physical Review B 101, 014418 (2020)](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.101.014418).

Before procurement or preregistration, update the literature table with the exact chosen material system and measurement route. Reviews may orient the search, but quantitative design claims should bind primary experimental or methods papers.

## 18. First executable queue

1. **SKY-T0-ACQ-001:** synthetic acquisition and phase-estimator falsification pack.
2. **SKY-T0-LLG-001:** frozen-parameter LLG/micromagnetic mode and wrong-model comparison.
3. **SKY-T0-SUR-001:** optional visible-domain surrogate, explicitly `SURROGATE_ONLY`.
4. **SKY-PARTNER-RFI-001:** sample and facility request specifying evidence ladder, stack disclosure, safe envelope, and data rights.
5. **SKY-T1-ID-001:** single-device state-identity and fast-readout cross-calibration.
6. **SKY-T1-MODE-001:** randomized resonance/relaxation mapping with matched-power controls.
7. **SKY-T2-COUPLING-001:** coupling intervention versus shared-drive null.
8. **SKY-T2-CLOSURE-001:** held-out LLG/Thiele/phase/generic model comparison.
9. **SKY-T3-RESERVOIR-001:** one sealed fixed-reservoir temporal benchmark.
10. **SKY-T4-UPDATE-DESIGN-001:** paper design only after T3, selecting a persistent physical knob and hostile controls.

T0 may proceed in parallel with partner discovery. T1 identity precedes T1 resonance credit. T2 precedes any Lohe-type device language. T3 precedes T4. No schedule pressure reverses those logical dependencies.

## 19. Exit conditions

The program advances when a tier's confirmatory gate passes with complete receipts. It pauses when calibration, state identity, safety, or custody is incomplete. It pivots when the device remains useful under a narrower label. It retires a claim when the strongest falsifier is met on a sufficiently powered, technically valid campaign.

The desired end state is not “a skyrmion proves our theory.” It is a small, well-instrumented magnetic machine whose state, dynamics, computation, adaptation, energy, and failure are separable—and whose every bridge from theorem to matter has a name, a measurement, and a place to break.
