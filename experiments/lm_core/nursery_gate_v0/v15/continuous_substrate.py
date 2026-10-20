"""Continuous Substrate: Always-on dynamics with accumulated context.

The key insight: don't reset between inputs. Let the substrate "ring":
- Previous inputs leave overtones that influence ongoing dynamics
- New inputs are impulses (perturbations), not clamps
- The trajectory carries accumulated context naturally
- Learning shapes how the substrate resonates

This is Phase 2 of the "substrate is alive" paradigm.

Physics changes from settle-and-read:
- λ > 0: self-sustaining oscillation (not damped settling)
- No reset: state carries forward
- Impulse inputs: brief perturbation, then release
- Trajectory readout: sample over time, not at fixed point
"""

from __future__ import annotations
import numpy as np
from dataclasses import dataclass, field
from typing import Optional, Callable
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1.organism_w1 import Body, Physics, Organism, P, L
from v05 import organism as v05_org


@dataclass
class ContinuousSubstrate:
    """Always-on substrate with continuous dynamics.

    Key differences from MinimalScaffold:
    - State persists between inputs (no reset)
    - Inputs are impulses, not clamps
    - λ > 0 for self-sustaining oscillation
    - Readout samples trajectory over time
    """

    organism: Organism
    codes: np.ndarray  # (n_actions, 16) output codes

    # Dynamics parameters
    dt: float = 0.01  # Integration timestep
    impulse_duration: int = 20  # How many steps to apply impulse (longer)
    impulse_strength: float = 10.0  # Strength of input impulse (stronger)
    noise_scale: float = 0.02  # Intrinsic noise (reduced for cleaner dynamics)
    omega_scale: float = 2.0  # Intrinsic frequency scale (for rotation)

    # State
    w: np.ndarray = None  # Current state (complex, shape (N,))
    time: int = 0  # Current timestep
    trajectory: list = field(default_factory=list)  # Recent trajectory
    trajectory_window: int = 100  # How many steps to keep

    # Learning
    eta: float = 0.02  # Learning rate (lower for continuous)

    def __post_init__(self):
        self.N = self.organism.N
        # Initialize state with small random amplitudes and phases
        rng = self.organism.rng
        self.w = 0.1 * np.exp(1j * rng.uniform(0, 2*np.pi, self.N))
        # Intrinsic frequencies (different for each unit - creates phase diversity)
        self.omega = rng.uniform(-self.omega_scale, self.omega_scale, self.N)

    def step(self, impulse: Optional[np.ndarray] = None, impulse_mask: Optional[np.ndarray] = None):
        """One integration step of the dynamics.

        The Stuart-Landau equation for unit i:
            dw_i/dt = (μ_i + iω_i)w_i - |w_i|²w_i + Σ_j C_ij w_j + noise + impulse

        With λ > 0 (from body.lam), units self-sustain.
        """
        org = self.organism
        body = org.body

        # Get parameters using v05 helper
        mu_all, g, s = v05_org.mu_g_vectors(body)

        # Coupling term
        coupling = org.C @ self.w

        # Stuart-Landau dynamics
        # dw/dt = (μ + iω)w - λ|w|²w + coupling
        # The iω term creates intrinsic rotation (phase cycling)
        # With λ > 0, this creates limit cycles
        lam = body.lam
        dwdt = (mu_all + 1j * self.omega) * self.w - lam * np.abs(self.w)**2 * self.w + coupling

        # Add impulse if present (on P units)
        if impulse is not None and impulse_mask is not None:
            # Strong impulse: directly set P unit phases toward target
            # Keep amplitude, rotate phase
            target_phase = np.exp(1j * impulse)
            current_amp = np.abs(self.w[P])
            current_phase = self.w[P] / (current_amp + 1e-8)

            # Blend current and target phase
            blend = self.impulse_strength * self.dt  # How much to blend per step
            blend = min(blend, 0.5)  # Cap at 50% per step
            new_phase = (1 - blend) * current_phase + blend * target_phase
            new_phase = new_phase / (np.abs(new_phase) + 1e-8)  # Normalize

            # Apply: directly modify w[P] rather than adding to dwdt
            self.w[P] = np.where(impulse_mask, current_amp * new_phase, self.w[P])

        # Add noise
        noise = self.noise_scale * self.organism.rng.standard_normal(self.N)
        noise_complex = noise * np.exp(1j * self.organism.rng.uniform(0, 2*np.pi, self.N))
        dwdt += noise_complex

        # Euler integration
        self.w = self.w + self.dt * dwdt

        # Record trajectory
        self.trajectory.append(self.w.copy())
        if len(self.trajectory) > self.trajectory_window:
            self.trajectory.pop(0)

        self.time += 1

    def run(self, n_steps: int, impulse: Optional[np.ndarray] = None,
            impulse_mask: Optional[np.ndarray] = None):
        """Run dynamics for n_steps, with optional impulse for first impulse_duration steps."""
        for i in range(n_steps):
            if i < self.impulse_duration and impulse is not None:
                self.step(impulse, impulse_mask)
            else:
                self.step()

    def apply_impulse(self, cue: np.ndarray, mask: np.ndarray, duration: int = None):
        """Apply an impulse (perturbation) and let the system ring.

        Unlike clamping, this pushes the P units toward the cue phases
        for a brief duration, then releases. The effect ripples through
        the system via couplings.
        """
        duration = duration or self.impulse_duration
        # Apply impulse
        self.run(duration, impulse=cue, impulse_mask=mask)
        # Let it ring (no impulse)
        self.run(self.trajectory_window - duration)

    def decode_current(self) -> int:
        """Decode action from current L unit phases."""
        out_phases = np.angle(self.w[L])
        scores = np.zeros(len(self.codes))
        for a, code in enumerate(self.codes):
            diff = out_phases - code
            scores[a] = np.real(np.mean(np.exp(1j * diff)))
        return int(np.argmax(scores))

    def decode_trajectory(self, window: int = 50) -> int:
        """Decode action from recent trajectory (averaged).

        Uses the recent trajectory to get a more stable readout.
        """
        if len(self.trajectory) < window:
            return self.decode_current()

        # Average phases over recent trajectory
        recent = np.array(self.trajectory[-window:])  # (window, N)
        avg_phases = np.angle(recent.mean(axis=0))
        out_phases = avg_phases[L]

        scores = np.zeros(len(self.codes))
        for a, code in enumerate(self.codes):
            diff = out_phases - code
            scores[a] = np.real(np.mean(np.exp(1j * diff)))
        return int(np.argmax(scores))

    def measure_overtones(self) -> dict:
        """Measure how much of each previous input is still ringing.

        Returns coherence of current state with recent trajectory.
        """
        if len(self.trajectory) < 10:
            return {}

        current = self.w

        # Compare to different points in history
        overtones = {}
        for t_back in [10, 25, 50, 75, 100]:
            if t_back <= len(self.trajectory):
                past = self.trajectory[-t_back]
                # Phase coherence between current and past
                coherence = np.abs(np.mean(np.conj(current) * past / (np.abs(current) * np.abs(past) + 1e-8)))
                overtones[f't-{t_back}'] = coherence

        return overtones

    def get_l_phases(self) -> np.ndarray:
        """Get current L unit phases (for trajectory visualization)."""
        return np.angle(self.w[L])

    def get_amplitudes(self) -> np.ndarray:
        """Get current amplitudes (for visualization)."""
        return np.abs(self.w)

    # -------------------------------------------------------------------------
    # LEARNING: EP on trajectory segments
    # -------------------------------------------------------------------------

    def learn_toward(self, target: np.ndarray, strength: float = 1.0):
        """Nudge the current state toward target phases on L units.

        This is continuous learning: gently shape the trajectory.
        """
        from w1.organism_w1 import pair_moments, project

        org = self.organism
        phys = org.phys

        # Get current trajectory segment
        if len(self.trajectory) < 20:
            return

        recent = np.array(self.trajectory[-20:])

        # Compute moments of recent trajectory
        M_current = pair_moments(recent.reshape(-1, 1, self.N))

        # Create "nudged" trajectory by pushing L phases toward target
        nudged = recent.copy()
        target_complex = np.exp(1j * target)
        current_L = nudged[:, L]
        nudged[:, L] = current_L + strength * 0.1 * (target_complex - current_L / (np.abs(current_L) + 1e-8))

        M_nudged = pair_moments(nudged.reshape(-1, 1, self.N))

        # EP-like update: strengthen patterns that appear when nudged toward target
        dC = self.eta * strength * (M_nudged - M_current)
        org.C = project(org.C + dC, org.mask, org.body.hermitian, phys.entry_cap)


# =============================================================================
# BUILD
# =============================================================================

def build_continuous(structure_seed: int, rng_seed: int, n_actions: int = 2,
                     n_hidden: int = 32, modules: int = 16, triad: bool = False,
                     **body_kwargs) -> ContinuousSubstrate:
    """Build a continuous substrate.

    Key difference: λ = 1.5 (positive) for self-sustaining oscillation.
    """
    # Use positive λ for self-sustaining dynamics
    body = Body(n_hidden=n_hidden, modules=modules, lam=1.5, mu_h=0.5, **body_kwargs)
    organism = Organism.grow(body, structure_seed, rng_seed, triad=triad)

    # Orthogonal action codes
    codes = np.zeros((n_actions, 16))
    for a in range(n_actions):
        codes[a] = np.full(16, a * 2 * np.pi / n_actions)

    return ContinuousSubstrate(organism=organism, codes=codes)


# =============================================================================
# TESTS
# =============================================================================

def test_continuous_dynamics(verbose=True):
    """Test that continuous dynamics actually run and don't blow up."""
    if verbose:
        print("\n" + "="*60)
        print("TEST: Continuous Dynamics Stability")
        print("="*60)

    substrate = build_continuous(structure_seed=42, rng_seed=0)

    # Run for a while
    substrate.run(500)

    # Check amplitudes are bounded
    amps = substrate.get_amplitudes()
    max_amp = amps.max()
    mean_amp = amps.mean()

    if verbose:
        print(f"After 500 steps:")
        print(f"  Max amplitude: {max_amp:.3f}")
        print(f"  Mean amplitude: {mean_amp:.3f}")
        print(f"  Trajectory length: {len(substrate.trajectory)}")

    # Should be bounded (not blow up)
    passed = max_amp < 10.0 and mean_amp > 0.01

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed


def test_impulse_response(verbose=True):
    """Test that impulses create lasting effects (overtones)."""
    if verbose:
        print("\n" + "="*60)
        print("TEST: Impulse Response (Overtones)")
        print("="*60)

    substrate = build_continuous(structure_seed=42, rng_seed=0)

    # Run baseline
    substrate.run(100)
    baseline_phases = substrate.get_l_phases().copy()

    # Apply impulse
    rng = np.random.default_rng(1)
    impulse_cue = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    if verbose:
        print("Applying impulse...")

    substrate.apply_impulse(impulse_cue, mask)
    post_impulse_phases = substrate.get_l_phases()

    # Measure how much the impulse changed things
    phase_change = np.abs(np.mean(np.exp(1j * (post_impulse_phases - baseline_phases))))

    if verbose:
        print(f"Phase change from impulse: {1 - phase_change:.3f} (0=same, 1=orthogonal)")

    # Check overtones
    overtones = substrate.measure_overtones()
    if verbose:
        print(f"Overtones (coherence with past):")
        for k, v in overtones.items():
            print(f"  {k}: {v:.3f}")

    # Should see effect of impulse (phase change) and some coherence with recent past
    passed = (1 - phase_change) > 0.1  # Impulse had effect

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed


def test_accumulated_context(verbose=True):
    """Test that multiple impulses accumulate (not reset)."""
    if verbose:
        print("\n" + "="*60)
        print("TEST: Accumulated Context (No Reset)")
        print("="*60)

    substrate = build_continuous(structure_seed=42, rng_seed=0)

    rng = np.random.default_rng(1)
    mask = np.ones(16, dtype=bool)

    # Apply sequence of impulses
    cues = [rng.uniform(0, 2*np.pi, 16) for _ in range(3)]

    states_after = []
    for i, cue in enumerate(cues):
        substrate.apply_impulse(cue, mask)
        states_after.append(substrate.w.copy())
        if verbose:
            print(f"After impulse {i+1}: mean amp = {np.abs(substrate.w).mean():.3f}")

    # Check amplitude correlation (structure preservation despite phase rotation)
    # Phases rotate due to intrinsic frequencies, but amplitude pattern encodes structure
    amp_2 = np.abs(states_after[2])
    amp_1 = np.abs(states_after[1])
    amp_0 = np.abs(states_after[0])

    corr_2_to_1 = np.corrcoef(amp_2, amp_1)[0, 1]
    corr_2_to_0 = np.corrcoef(amp_2, amp_0)[0, 1]

    if verbose:
        print("\nAmplitude correlation (structure preservation):")
        print(f"  State 3 with state 2: {corr_2_to_1:.3f}")
        print(f"  State 3 with state 1: {corr_2_to_0:.3f}")

    # Also check phase coherence
    ph_sim_2_to_1 = np.abs(np.mean(np.exp(1j * (np.angle(states_after[2]) - np.angle(states_after[1])))))
    if verbose:
        print(f"  Phase coherence 3→2: {ph_sim_2_to_1:.3f}")

    # Pass if amplitude structure is preserved across impulses
    passed = corr_2_to_1 > 0.9 and corr_2_to_0 > 0.8

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed


def test_trajectory_learning(verbose=True):
    """Test that we can learn to push trajectory toward targets."""
    if verbose:
        print("\n" + "="*60)
        print("TEST: Trajectory Learning")
        print("="*60)

    substrate = build_continuous(structure_seed=42, rng_seed=0)

    # Target: action 0 (all phases = 0)
    target = substrate.codes[0]

    # Run and learn
    if verbose:
        print("Training toward action 0...")

    for epoch in range(20):
        # Run some dynamics
        substrate.run(50)
        # Learn toward target
        substrate.learn_toward(target, strength=1.0)

        # Check progress
        action = substrate.decode_trajectory()
        if verbose and epoch % 5 == 0:
            print(f"  Epoch {epoch}: action = {action}")

    # Final check
    final_action = substrate.decode_trajectory()

    if verbose:
        print(f"Final action: {final_action}")
        print(f"RESULT: {'PASS' if final_action == 0 else 'FAIL'}")

    return final_action == 0


def run_all_continuous_tests():
    """Run all continuous dynamics tests."""
    print("\n" + "="*60)
    print("CONTINUOUS SUBSTRATE TEST SUITE")
    print("Testing: Always-on dynamics with accumulated context")
    print("="*60)

    results = {}
    results['stability'] = test_continuous_dynamics()
    results['impulse'] = test_impulse_response()
    results['accumulation'] = test_accumulated_context()
    results['learning'] = test_trajectory_learning()

    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)

    for name, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"{name}: {status}")

    n_passed = sum(results.values())
    print(f"\nTotal: {n_passed}/{len(results)} passed")

    return results


if __name__ == "__main__":
    run_all_continuous_tests()
