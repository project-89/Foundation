# Joint coherence ascent: numerical checks (theory scratch, 2026-09-28; creditless)

These scripts check `Foundation/Rung0_Substrate/JointCoherenceAscent.lean` numerically before and alongside the Lean
proof. They select nothing and carry no credit.

- **`check_identity_pointwise.py`** checks the joint dissipation identity at 200 random states: the exact
  directional derivative of G along the joint Kuramoto and bulk A_K vector field, by central differences with
  h = 1e-6, against `−‖∂H/∂φ‖² − η Σ R₀(k)(U′(k) − c)²`.
  - The states randomize graph size (3–8), r ∈ [2, 12], η ∈ [0.1, 2], and couplings in [1e-3, 4].
  - Result: maximum relative error 3.8e-10 (`identity_pointwise.log`).
- **`check_joint_lyapunov.py`** runs RK4 trajectories (dt 0.002, T 30, n = 8, random graphs, r = 6.92, η = 0.5,
  identical frequencies, no noise).
  - Result: G never increases between records on any of 6 seeds, and the couplings stay positive.
  - It also tracks the canon PAS composite `C = I_phi·rho` (vendored `canon_metrics.py`, sha ab6c26c1) along the
    same trajectories, for contrast (`joint_lyapunov_trajectories.log`).
  - In these noise-free, identical-frequency runs the canon composite happens to rise too. The Lean theorem makes no
    claim about it.
- **`check_thermal_joint.py`** is the companion to `ThermalJointCoherenceAscent.lean`: a noisy finite grid, the master
  equation at the current couplings, and A_K on ⟨c⟩.
  - Setup: 3 oscillators on a triangle, 6-point phase grid, full-support Boltzmann rates, RK4, 6 (T, η, r) settings.
  - Result: the thermal capital ⟨A⟩ + T·S − ΣU never decreases; the finite-difference rate matches T·σ + Σ ηR₀(U′ − ⟨c⟩)²
    to 3.2e-4 relative; the couplings stay positive; the Gibbs bound holds (`check_thermal_joint.log`).
- **`check_fiedler_channel.py`** compares the canon's mean-centred Fiedler channel with the matched form (ηR₀βS_e).
  - Result: the canon form lost positivity (K_min −0.099) and diverged on seed 1. The matched form keeps G − βλ₂
    monotone on all 4 seeds (`fiedler_channel.log`).
- **`check_npd_dynamics.py`** asks what sustains the canon's nested PLM depth (NPD, Def 1.7; vendored v05
  `compute_NPD_canon`, τ_PLM 0.303, τ_PAS 0.5) under the joint flow.
  - Setup: two 6-cliques joined by 2 bridges; 8 seeds each; `npd_dynamics.log`.
  - **Deterministic, identical ω (the theorem's regime):** 7/8 seeds synchronize and NPD → 0. On seed 1 the bulk A_K
    pruned both bridges to k ≈ 0.001, then froze the two synced modules at an 85° lag, and NPD = 2 stayed forever.
    - Why the bridges were pruned: at small k the drift is ≈ ηk(c/2 − 2/r), so any edge with cos Δφ < 4/r ≈ 0.58
      decays.
  - **Heterogeneous ω (±0.6 by module):** the bridges are pruned (mean k 0.005) and the modules drift. NPD ≥ 1 holds
    26.3% of the time, which matches the (120° − 72°)/180° = 26.7% window for uniform relative drift.
  - **Thermal noise (T = 0.6):** the bridges survive (mean k 1.75). NPD ≥ 1 appears only on noise excursions (7.5%).
  - **No "capital + β·NPD" ascent law.** In every regime NPD drops while the free capital rises over the same step:
    10, 80 and 43 events. NPD is integer-valued, so each such drop breaks monotonicity of 𝒞 + β·NPD for any β above
    that step's capital gain.
  - **Instrument defect.** NPD ≥ 1 needs a split at lags in (72°, 120°), and NPD = 2 needs no nesting.
    - Two synchronized modules at an 85° lag read NPD = 1 if each module is one node, but NPD = 2 if each module has
      ≥ 2 nodes.
    - The cause: when the level-1 super-nodes fail to merge, that non-progressing level is still counted as depth
      before the loop stops.
    - So canon NPD measures fragmentation within a lag window, not hierarchical nesting. It reads adjacency and
      phases only; coupling strengths never enter.
  - **Consequence for the capital program.** A depth term can enter a monotone law only as a smooth structural
    functional Λ(k), through the matched structural channel (`JointCoherenceAscentExtensions.lean`,
    `structural_coherence_ascent`). Canon NPD is not such a functional. A depth measure fit for that role would have
    to be defined anew (coupling-weighted, nesting-sensitive) and preregistered.
- **`check_amplitude_joint.py`** checks `AmplitudeJointCoherenceAscent.lean` (Stuart–Landau units, a Landau potential,
  and the amplitude-weighted CLR, with and without a rotating sensory drive).
  - Setup: two triangles joined by two bridges (6 units, 8 bonds).
  - Confined (s = 1): the rate matches D + P to 1e-8; the undriven capital never decreases; the integrated balance
    holds to at most 3e-4 relative.
  - Quartic-only (s = 0): Hebbian runaway. The capital still rises monotonically, but without bound.
  - Output: `check_amplitude_joint.log`.
