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
