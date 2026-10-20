"""Minimal scaffold: let the substrate be the intelligence.

The substrate (organism_w1.Organism) is a living resonant system that:
- Learns through EP contrast writes (CLR physics)
- Forms identity through coherence (coherent drives strengthen bonds)
- Routes through resonance (strongest response wins)

The scaffold's only job:
1. INTERFACE: present input, read output, signal reward
2. OBSERVE: measure what the physics has formed (don't decide, just read)
3. ROUTE: assign cues to registers, engage one at a time (minimal scaffolding)

The physics does the learning; we just help it separate different contexts.
"""

from __future__ import annotations
import numpy as np
from dataclasses import dataclass, field
from typing import Callable

# Import substrate
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1 import organism_w1 as org
from w1.organism_w1 import Organism, P, L, langevin, decode, pair_moments, triple_moments, project, project_T, init_state


# =============================================================================
# COHERENCE OBSERVATION (read what the physics has formed)
# =============================================================================

def measure_coherence(samples: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Measure coherence (mean resultant length) per module from settle samples.

    Returns (n_modules,) array of coherence values in [0, 1].
    High coherence = the module's oscillators are phase-locked (a coherent population).
    Low coherence = the module's oscillators are scattered (incoherent).
    """
    # Get hidden unit phases per module
    w = samples.reshape(-1, samples.shape[-1])
    phases = np.angle(w)
    coherence = np.zeros(n_modules)
    for m in range(n_modules):
        mask = module_idx == m
        if not mask.any():
            continue
        ph = phases[:, mask]  # (n_samples * batch, n_units_in_module)
        # Mean resultant length across time and units
        z = np.exp(1j * ph)
        coherence[m] = np.abs(z.mean())
    return coherence


def measure_bond_strength(C: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Measure total bond strength within each module (key coherence).

    Returns (n_modules,) array of bond strengths.
    Strong bonds = the module has learned associations.
    """
    strength = np.zeros(n_modules)
    H = slice(32, C.shape[0])  # hidden units
    for m in range(n_modules):
        mask = module_idx == m
        # Sum of |C_ij| for i,j in this module
        C_mod = C[np.ix_(np.where(mask)[0], np.where(mask)[0])]
        strength[m] = np.abs(C_mod).sum()
    return strength


def measure_response_strength(w: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Measure response amplitude per module.

    Returns (n_modules,) array of mean amplitudes.
    High amplitude = the module is resonating with the input.
    """
    amp = np.abs(w)
    strength = np.zeros(n_modules)
    for m in range(n_modules):
        mask = module_idx == m
        strength[m] = amp[:, mask].mean()
    return strength


# =============================================================================
# MINIMAL SCAFFOLD
# =============================================================================

@dataclass
class MinimalScaffold:
    """Minimal scaffold: interface + observe + route.

    The substrate is the intelligence. This scaffold:
    1. Presents input (clamp, with register engagement)
    2. Reads output (decode)
    3. Signals reward (EP write to engaged register)
    4. Observes coherence (reads what physics has formed)
    5. Routes cues to registers (minimal identity tracking)
    """

    organism: Organism
    codes: np.ndarray  # (n_actions, 16) output codes
    nu: float = 1.0    # EP nudge strength
    eta: float = 0.05  # learning rate
    quench: float = 10.0  # suppression strength for non-engaged registers (must be strong)

    # Observation state (what the physics tells us)
    last_coherence: np.ndarray = None
    last_response: np.ndarray = None
    last_bonds: np.ndarray = None

    # Identity tracking (minimal: just remember cue→register assignments)
    identity_protos: list = field(default_factory=list)  # [(prototype, register)]
    theta_match: float = 0.7  # match threshold

    def __post_init__(self):
        self.module_idx = self.organism.body.module_index()
        self.n_modules = self.organism.body.modules
        self.n_registers = self.n_modules  # one register per module
        self.next_register = 0  # next free register

    # -------------------------------------------------------------------------
    # ROUTING: assign cues to registers, engage selectively
    # -------------------------------------------------------------------------

    def _registers(self) -> list:
        """Get register unit indices (each register = one module of hidden units)."""
        n_hidden = self.organism.body.n_hidden
        size = n_hidden // self.n_registers
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(self.n_registers)]

    def _cue_to_unit(self, cue: np.ndarray, mask: np.ndarray) -> np.ndarray:
        """Convert cue to unit observation (normalized complex vector)."""
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        return ph / max(np.linalg.norm(ph), 1e-12)

    def find_or_assign_register(self, cue: np.ndarray, mask: np.ndarray) -> int:
        """Find matching register or assign a new one.

        This is the minimal identity routing: each distinct cue pattern
        gets its own register. The physics learns within registers.
        """
        u = self._cue_to_unit(cue.flatten(), mask.flatten())

        # Find best matching prototype
        best_sim, best_reg = -1.0, -1
        for proto, reg in self.identity_protos:
            sim = abs(np.vdot(proto, u))
            if sim > best_sim:
                best_sim, best_reg = sim, reg

        # If good match, use that register
        if best_sim >= self.theta_match:
            return best_reg

        # Assign new register (wrap around if full)
        reg = self.next_register % self.n_registers
        self.identity_protos.append((u.copy(), reg))
        self.next_register += 1

        return reg

    def engage(self, register: int) -> np.ndarray:
        """Create engagement mask: suppress other registers.

        Returns mu_extra array where non-engaged registers get negative mu
        (suppressing their amplitude), letting only engaged register respond.
        """
        mu = np.zeros(self.organism.N)
        regs = self._registers()
        for m, units in enumerate(regs):
            if m != register:
                mu[units] = -self.quench  # suppress non-engaged
        return mu

    def gate_settle(self, register: int):
        """Context manager: temporarily disconnect non-engaged registers for settling.

        This is STRONGER than engage(): it zeros the coupling rows/columns of
        non-engaged registers, so they truly take no part in the settle.
        """
        import contextlib

        @contextlib.contextmanager
        def _gate():
            org = self.organism
            C_orig = org.C.copy()
            regs = self._registers()

            # Zero out couplings TO and FROM non-engaged registers
            for m, units in enumerate(regs):
                if m != register:
                    org.C[units, :] = 0.0
                    org.C[:, units] = 0.0

            try:
                yield
            finally:
                org.C = C_orig

        return _gate()

    def isolate_write(self, register: int):
        """Context manager: temporarily disconnect non-engaged registers for writes.

        This ensures EP writes only affect:
        1. Couplings WITHIN the engaged register
        2. Couplings from INPUT units to engaged register
        3. Couplings from engaged register to OUTPUT units

        Cross-register couplings (engaged↔other_registers) are NOT updated.
        """
        import contextlib

        @contextlib.contextmanager
        def _isolate():
            org = self.organism
            C_orig = org.C.copy()
            regs = self._registers()
            engaged_units = regs[register]

            # Define input and output unit indices
            input_units = np.arange(16)  # P units (visible input)
            output_units = np.arange(16, 32)  # L units (visible output)
            io_units = np.concatenate([input_units, output_units])

            # Build mask of units we're allowed to update couplings for
            # Allowed: engaged_units, input_units, output_units
            allowed_units = np.concatenate([engaged_units, io_units])

            # Zero out couplings TO and FROM non-engaged HIDDEN registers
            for m, units in enumerate(regs):
                if m != register:
                    org.C[units, :] = 0.0
                    org.C[:, units] = 0.0

            try:
                yield
            finally:
                # Get the updates (delta)
                dC = org.C - C_orig  # Note: C_orig has zeros where we zeroed

                # Restore original
                org.C = C_orig

                # Apply updates to:
                # 1. WITHIN engaged register (internal pattern)
                org.C[np.ix_(engaged_units, engaged_units)] += dC[np.ix_(engaged_units, engaged_units)]
                # 2. Input → engaged (cue binding)
                org.C[np.ix_(input_units, engaged_units)] += dC[np.ix_(input_units, engaged_units)]
                org.C[np.ix_(engaged_units, input_units)] += dC[np.ix_(engaged_units, input_units)]
                # 3. Output ↔ engaged (action encoding - THE KEY PATHWAY)
                org.C[np.ix_(output_units, engaged_units)] += dC[np.ix_(output_units, engaged_units)]
                org.C[np.ix_(engaged_units, output_units)] += dC[np.ix_(engaged_units, output_units)]
                # NOTE: No input↔output update - that path is shared and causes interference

        return _isolate()

    # -------------------------------------------------------------------------
    # INTERFACE: present, read, reward
    # -------------------------------------------------------------------------

    def present(self, cue: np.ndarray, cue_mask: np.ndarray) -> tuple[np.ndarray, int, int]:
        """Present input, let the substrate settle, read output.

        Returns (final_state, action, register).
        Routes cue to a register, engages that register (with gating), reads output.
        """
        org = self.organism
        phys = org.phys

        cue = np.atleast_2d(cue)
        cue_mask = np.atleast_2d(cue_mask)

        # Route: find or assign register for this cue
        reg = self.find_or_assign_register(cue[0], cue_mask[0])
        self._current_register = reg

        # Engage: create mu_extra that suppresses other registers
        mu_extra = self.engage(reg)

        # GATED settle: disconnect non-engaged registers entirely
        with self.gate_settle(reg):
            # Settle with cue clamped and register engaged
            w0 = init_state(org.rng, cue.shape[0], org.N)
            w_final, samples = langevin(
                w0, org, org.rng, phys.query_steps, cue, cue_mask,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # Observe what the physics formed
        self._observe(w_final, samples)

        # L-BASED DECODE: read action from output units
        # Use real part to distinguish in-phase (0) from anti-phase (π)
        out_phases = np.angle(w_final[0, L])
        scores = np.zeros(len(self.codes))
        for a, code in enumerate(self.codes):
            diff = out_phases - code
            # Real part of mean: +1 for in-phase (action 0), -1 for anti-phase (action 1)
            scores[a] = np.real(np.mean(np.exp(1j * diff)))

        action = int(np.argmax(scores))

        return w_final, action, reg

    def reward(self, cue: np.ndarray, cue_mask: np.ndarray, target: np.ndarray, success: bool):
        """Signal reward: run EP contrast write.

        The physics learns from the prediction error.
        Success = positive nudge (strengthen what worked).
        Failure = ALSO positive nudge toward correct target (supervised correction).

        Note: We always nudge toward the correct target. The difference is strength:
        - Success: full strength (reinforce)
        - Failure: reduced strength (correct, but don't over-write existing)
        """
        org = self.organism
        phys = org.phys

        # Always nudge toward correct target, but stronger on success
        nudge = self.nu if success else self.nu * 0.7  # correction still positive

        cue = np.atleast_2d(cue)
        cue_mask = np.atleast_2d(cue_mask)
        target = np.atleast_2d(target)

        # Engage same register as during present
        reg = getattr(self, '_current_register', 0)
        mu_extra = self.engage(reg)

        # Proper EP contrast: settle toward target and settle away from target
        # Use same seed for reproducibility
        seed = int(org.rng.integers(2**63))

        # Settle TOWARD target (positive nudge)
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_toward = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, target, +self.nu,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # Settle AWAY from target (negative nudge)
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_away = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, target, -self.nu,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # EP contrast: difference between toward and away
        contrast = (pair_moments(s_toward) - pair_moments(s_away)) / (2.0 * self.nu)

        # Write mask: engaged register ↔ visible (input + output)
        regs = self._registers()
        engaged_units = regs[reg]
        visible = np.arange(0, 32)  # P (0-15) + L (16-31)

        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(engaged_units, visible)] = True
        W[np.ix_(visible, engaged_units)] = True
        W[np.ix_(engaged_units, engaged_units)] = True

        # Apply masked update
        dC = self.eta * contrast
        org.C = project(np.where(W, org.C + dC, org.C), org.mask, org.body.hermitian, phys.entry_cap)

        # Triadic updates: use toward samples
        if org.T is not None:
            X_toward = triple_moments(s_toward)
            X_away = triple_moments(s_away)
            T_contrast = (X_toward - X_away) / (2.0 * self.nu)
            dT = self.eta * T_contrast
            org.T = project_T(org.T + dT, org.t_cap, org.t_scope)

    def depress(self, cue: np.ndarray, cue_mask: np.ndarray, wrong_code: np.ndarray):
        """Depression: weaken the wrong action pattern.

        Nudge TOWARD the wrong code with NEGATIVE strength to weaken it.
        """
        org = self.organism
        phys = org.phys

        cue = np.atleast_2d(cue)
        cue_mask = np.atleast_2d(cue_mask)
        wrong_code = np.atleast_2d(wrong_code)

        # Engage same register
        reg = getattr(self, '_current_register', 0)
        mu_extra = self.engage(reg)

        # Depression: weaken the wrong_code pattern
        # Use negative of the reward update (same EP contrast, but subtract)
        seed = int(org.rng.integers(2**63))

        # Settle TOWARD wrong code
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_toward = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, wrong_code, +self.nu,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # Settle AWAY from wrong code
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_away = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, wrong_code, -self.nu,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # EP contrast
        contrast = (pair_moments(s_toward) - pair_moments(s_away)) / (2.0 * self.nu)

        # Write mask (same as reward)
        regs = self._registers()
        engaged_units = regs[reg]
        visible = np.arange(0, 32)

        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(engaged_units, visible)] = True
        W[np.ix_(visible, engaged_units)] = True
        W[np.ix_(engaged_units, engaged_units)] = True

        # SUBTRACT the contrast (depression = negative reinforcement)
        dC = self.eta * contrast
        org.C = project(np.where(W, org.C - dC, org.C), org.mask, org.body.hermitian, phys.entry_cap)

    # -------------------------------------------------------------------------
    # OBSERVE: read what the physics has formed (don't decide)
    # -------------------------------------------------------------------------

    def _observe(self, w_final: np.ndarray, samples: np.ndarray):
        """Observe what the physics has formed. No decisions, just measurements."""
        self.last_coherence = measure_coherence(samples, self.module_idx, self.n_modules)
        self.last_response = measure_response_strength(w_final, self.module_idx, self.n_modules)
        self.last_bonds = measure_bond_strength(self.organism.C, self.module_idx, self.n_modules)

    def strongest_module(self) -> int:
        """Which module is resonating most strongly? (The physics routes.)"""
        if self.last_response is None:
            return -1
        return int(np.argmax(self.last_response))

    def coherent_modules(self, threshold: float = 0.7) -> list[int]:
        """Which modules are coherent? (The physics decides identity.)"""
        if self.last_coherence is None:
            return []
        return [m for m in range(self.n_modules) if self.last_coherence[m] >= threshold]

    def report(self) -> dict:
        """Report what the physics tells us."""
        return {
            'coherence': self.last_coherence.tolist() if self.last_coherence is not None else None,
            'response': self.last_response.tolist() if self.last_response is not None else None,
            'bonds': self.last_bonds.tolist() if self.last_bonds is not None else None,
            'strongest': self.strongest_module(),
            'coherent': self.coherent_modules(),
        }


# =============================================================================
# EPISODE: one presentation with reward
# =============================================================================

def episode(scaffold: MinimalScaffold, cue: np.ndarray, cue_mask: np.ndarray,
            reward_fn: Callable[[int], tuple[float, np.ndarray]],
            supersede_budget: int = 5) -> tuple[int, float, dict]:
    """Run one episode: present cue, read action, get reward, learn.

    reward_fn(action) -> (reward, target_code)

    On failure, we iteratively correct (supersede loop) until the register
    gives the correct answer or budget is exhausted.

    Returns (action, reward, observation_report).
    """
    # Present and read (now includes register assignment)
    w_final, action, reg = scaffold.present(cue, cue_mask)

    # Get reward and target
    reward, target = reward_fn(action)

    # Learn from reward
    success = reward > 0.5
    scaffold.reward(cue, cue_mask, target, success)

    # Supersede loop: on failure, keep correcting until the register learns
    if not success and supersede_budget > 0:
        n_corrections = 0
        while n_corrections < supersede_budget:
            # Re-present and check if learned
            w_check, action_check, _ = scaffold.present(cue, cue_mask)
            if reward_fn(action_check)[0] > 0.5:  # Now correct
                break
            # Still wrong - depress wrong pattern AND strengthen correct
            wrong_code = scaffold.codes[action_check]
            scaffold.depress(cue, cue_mask, wrong_code)  # Weaken wrong
            scaffold.reward(cue, cue_mask, target, True)  # Strengthen correct
            n_corrections += 1

    # Report what we observed
    report = scaffold.report()
    report['register'] = reg
    return action, reward, report


# =============================================================================
# BUILD: create a minimal scaffold organism
# =============================================================================

def build(structure_seed: int, rng_seed: int, n_actions: int = 2,
          n_hidden: int = 32, modules: int = 16, triad: bool = True,
          **body_kwargs) -> MinimalScaffold:
    """Build a minimal scaffold organism.

    The organism is the substrate; this just wraps it with the interface.
    """
    from w1.organism_w1 import Body, Physics

    body = Body(n_hidden=n_hidden, modules=modules, lam=1.0, mu_h=-0.2, **body_kwargs)
    organism = Organism.grow(body, structure_seed, rng_seed, triad=triad)

    # Output codes for L units (16 elements) - orthogonal patterns
    # Use evenly spaced phases with action-specific offset
    codes = np.zeros((n_actions, 16))
    for a in range(n_actions):
        # Action a gets phases [a*π, a*π, ...] - maximally different
        codes[a] = np.full(16, a * np.pi)

    return MinimalScaffold(organism=organism, codes=codes)


# =============================================================================
# SMOKE TEST
# =============================================================================

if __name__ == "__main__":
    print("Building minimal scaffold organism...")
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Random cue
    rng = np.random.default_rng(1)
    cue = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    # Reward function: action 0 is correct
    def reward_fn(action):
        target = scaffold.codes[0]  # correct answer
        return (1.0 if action == 0 else 0.0, target)

    print("\nRunning 10 episodes...")
    for i in range(10):
        action, reward, report = episode(scaffold, cue, mask, reward_fn)
        print(f"  Episode {i+1}: action={action}, reward={reward:.1f}, "
              f"strongest_module={report['strongest']}, coherent={len(report['coherent'])}")

    print("\nFinal observation:")
    for k, v in scaffold.report().items():
        if isinstance(v, list) and len(v) > 4:
            print(f"  {k}: [{v[0]:.3f}, {v[1]:.3f}, ... {v[-1]:.3f}]")
        else:
            print(f"  {k}: {v}")

    print("\nMinimal scaffold smoke test complete.")
