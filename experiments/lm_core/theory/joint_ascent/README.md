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
