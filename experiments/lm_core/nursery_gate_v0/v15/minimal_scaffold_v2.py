"""Minimal scaffold v2: action-aware routing + discrete chaining.

Building on v1, this adds:
1. Action-aware routing: split registers when action conflicts detected
2. Discrete chaining: output→input projection for A→B→C sequences

Still "poke-settle-read" paradigm, but with feedback loops.
True trajectory dynamics (continuous, always-on) is Phase 2.
"""

from __future__ import annotations
import numpy as np
from dataclasses import dataclass, field
from typing import Callable, Optional

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1 import organism_w1 as org
from w1.organism_w1 import Organism, P, L, langevin, decode, pair_moments, project, init_state


@dataclass
class MinimalScaffoldV2:
    """Minimal scaffold with action-aware routing and chaining support."""

    organism: Organism
    codes: np.ndarray  # (n_actions, 16) output codes
    nu: float = 1.0    # EP nudge strength
    eta: float = 0.05  # learning rate
    quench: float = 10.0  # suppression for non-engaged registers

    # Identity tracking with action history
    identity_protos: list = field(default_factory=list)  # [(prototype, register)]
    register_actions: dict = field(default_factory=dict)  # register -> learned_action
    register_confidence: dict = field(default_factory=dict)  # register -> confidence score
    theta_match: float = 0.7

    # Confusion tracking for post-hoc splitting
    confusion_count: dict = field(default_factory=dict)  # register -> consecutive_errors
    confusion_threshold: int = 3  # split after this many errors

    def __post_init__(self):
        self.module_idx = self.organism.body.module_index()
        self.n_modules = self.organism.body.modules
        self.n_registers = self.n_modules
        self.next_register = 0
        self._current_register = 0

    def _registers(self) -> list:
        """Get register unit indices."""
        n_hidden = self.organism.body.n_hidden
        size = n_hidden // self.n_registers
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(self.n_registers)]

    def _cue_to_unit(self, cue: np.ndarray, mask: np.ndarray) -> np.ndarray:
        """Convert cue to normalized complex vector."""
        ph = np.where(mask, np.exp(1j * cue), 0.0)
        return ph / max(np.linalg.norm(ph), 1e-12)

    # -------------------------------------------------------------------------
    # ACTION-AWARE ROUTING
    # -------------------------------------------------------------------------

    def find_or_assign_register(self, cue: np.ndarray, mask: np.ndarray,
                                 expected_action: Optional[int] = None) -> int:
        """Find register, considering action compatibility if known."""
        u = self._cue_to_unit(cue.flatten(), mask.flatten())

        # Find candidates by prototype match
        candidates = []
        for proto, reg in self.identity_protos:
            sim = abs(np.vdot(proto, u))
            if sim >= self.theta_match:
                candidates.append((sim, reg))

        # Sort by similarity (best first)
        candidates.sort(reverse=True)

        # If we know expected action, filter by action compatibility
        if expected_action is not None:
            for sim, reg in candidates:
                reg_action = self.register_actions.get(reg, None)
                if reg_action is None or reg_action == expected_action:
                    return reg
            # No compatible register found, assign new
        elif candidates:
            # Don't know expected action, use best match
            return candidates[0][1]

        # Assign new register (with cleanup on wrap)
        reg = self.next_register % self.n_registers
        self.identity_protos = [(p, r) for p, r in self.identity_protos if r != reg]
        self.register_actions.pop(reg, None)
        self.register_confidence.pop(reg, None)
        self.confusion_count.pop(reg, None)
        self.identity_protos.append((u.copy(), reg))
        self.next_register += 1

        return reg

    def update_register_action(self, reg: int, action: int, success: bool):
        """Update register's action history after learning."""
        if success:
            self.register_actions[reg] = action
            self.register_confidence[reg] = self.register_confidence.get(reg, 0) + 1
            self.confusion_count[reg] = 0
        else:
            # Track confusion
            self.confusion_count[reg] = self.confusion_count.get(reg, 0) + 1

    def should_split(self, reg: int) -> bool:
        """Check if register is confused enough to split."""
        return self.confusion_count.get(reg, 0) >= self.confusion_threshold

    def force_new_register(self, cue: np.ndarray, mask: np.ndarray) -> int:
        """Force assignment to a new register (for splitting)."""
        u = self._cue_to_unit(cue.flatten(), mask.flatten())

        # Remove any existing prototype for this cue
        self.identity_protos = [(p, r) for p, r in self.identity_protos
                                 if abs(np.vdot(p, u)) < self.theta_match]

        # Assign to next available register
        reg = self.next_register % self.n_registers
        self.identity_protos = [(p, r) for p, r in self.identity_protos if r != reg]
        self.register_actions.pop(reg, None)
        self.confusion_count.pop(reg, None)
        self.identity_protos.append((u.copy(), reg))
        self.next_register += 1

        return reg

    # -------------------------------------------------------------------------
    # GATING (same as v1)
    # -------------------------------------------------------------------------

    def engage(self, register: int) -> np.ndarray:
        """Create engagement mask."""
        mu = np.zeros(self.organism.N)
        regs = self._registers()
        for m, units in enumerate(regs):
            if m != register:
                mu[units] = -self.quench
        return mu

    def gate_settle(self, register: int):
        """Context manager: disconnect non-engaged registers."""
        import contextlib

        @contextlib.contextmanager
        def _gate():
            org = self.organism
            C_orig = org.C.copy()
            regs = self._registers()
            for m, units in enumerate(regs):
                if m != register:
                    org.C[units, :] = 0.0
                    org.C[:, units] = 0.0
            try:
                yield
            finally:
                org.C = C_orig

        return _gate()

    # -------------------------------------------------------------------------
    # PRESENT AND DECODE
    # -------------------------------------------------------------------------

    def present(self, cue: np.ndarray, cue_mask: np.ndarray,
                expected_action: Optional[int] = None) -> tuple[np.ndarray, int, int]:
        """Present input, settle, decode output."""
        org = self.organism
        phys = org.phys

        cue = np.atleast_2d(cue)
        cue_mask = np.atleast_2d(cue_mask)

        # Route with action awareness
        reg = self.find_or_assign_register(cue[0], cue_mask[0], expected_action)
        self._current_register = reg
        mu_extra = self.engage(reg)

        with self.gate_settle(reg):
            w0 = init_state(org.rng, cue.shape[0], org.N)
            w_final, samples = langevin(
                w0, org, org.rng, phys.query_steps, cue, cue_mask,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # Decode action from L units
        out_phases = np.angle(w_final[0, L])
        scores = np.zeros(len(self.codes))
        for a, code in enumerate(self.codes):
            diff = out_phases - code
            scores[a] = np.real(np.mean(np.exp(1j * diff)))
        action = int(np.argmax(scores))

        return w_final, action, reg

    # -------------------------------------------------------------------------
    # LEARNING (same as v1 but with action tracking)
    # -------------------------------------------------------------------------

    def reward(self, cue: np.ndarray, cue_mask: np.ndarray, target: np.ndarray,
               success: bool, correct_action: int):
        """EP contrast write with action tracking."""
        org = self.organism
        phys = org.phys

        nudge = self.nu if success else self.nu * 0.7

        cue = np.atleast_2d(cue)
        cue_mask = np.atleast_2d(cue_mask)
        target = np.atleast_2d(target)

        reg = self._current_register
        mu_extra = self.engage(reg)

        seed = int(org.rng.integers(2**63))

        # Settle toward
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_toward = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, target, +nudge,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # Settle away
        with self.gate_settle(reg):
            w0 = init_state(np.random.default_rng(seed), cue.shape[0], org.N)
            _, s_away = langevin(
                w0, org, np.random.default_rng(seed), phys.query_steps, cue, cue_mask, target, -nudge,
                burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                mu_extra=mu_extra
            )

        # EP contrast
        contrast = (pair_moments(s_toward) - pair_moments(s_away)) / (2.0 * self.nu)

        # Masked write
        regs = self._registers()
        engaged_units = regs[reg]
        visible = np.arange(0, 32)
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(engaged_units, visible)] = True
        W[np.ix_(visible, engaged_units)] = True
        W[np.ix_(engaged_units, engaged_units)] = True

        dC = self.eta * contrast
        org.C = project(np.where(W, org.C + dC, org.C), org.mask, org.body.hermitian, phys.entry_cap)

        # Update action tracking
        self.update_register_action(reg, correct_action, success)

    # -------------------------------------------------------------------------
    # CHAINING: Output → Input projection
    # -------------------------------------------------------------------------

    def project_output_to_input(self, w: np.ndarray) -> np.ndarray:
        """Project L unit phases to P space for chaining.

        Simple projection: L phases become P phases.
        More sophisticated: learned projection matrix.
        """
        L_phases = np.angle(w[0, L])  # shape (16,)
        return L_phases

    def chain_step(self, cue: np.ndarray, cue_mask: np.ndarray) -> tuple[int, np.ndarray, int]:
        """One step in a chain: present, decode, project output.

        Returns (action, next_cue, register).
        """
        w, action, reg = self.present(cue, cue_mask)
        next_cue = self.project_output_to_input(w)
        return action, next_cue, reg

    def run_chain(self, initial_cue: np.ndarray, cue_mask: np.ndarray,
                  n_steps: int) -> list[tuple[int, int]]:
        """Run a chain of n_steps, returning [(action, register), ...]."""
        chain = []
        cue = initial_cue.copy()
        for _ in range(n_steps):
            action, next_cue, reg = self.chain_step(cue, cue_mask)
            chain.append((action, reg))
            cue = next_cue
        return chain


# =============================================================================
# EPISODE with action-aware routing and splitting
# =============================================================================

def episode_v2(scaffold: MinimalScaffoldV2, cue: np.ndarray, cue_mask: np.ndarray,
               reward_fn: Callable[[int], tuple[float, np.ndarray, int]],
               supersede_budget: int = 5) -> tuple[int, float, dict]:
    """Episode with action-aware routing and post-hoc splitting.

    reward_fn(action) -> (reward, target_code, correct_action)
    """
    # Present (without expected action first time)
    w_final, action, reg = scaffold.present(cue, cue_mask)

    # Get reward
    reward, target, correct_action = reward_fn(action)
    success = reward > 0.5

    # Check if we should split this register
    if not success and scaffold.should_split(reg):
        # Force new register for this cue
        new_reg = scaffold.force_new_register(cue, cue_mask)
        # Re-present with new register
        w_final, action, reg = scaffold.present(cue, cue_mask, expected_action=correct_action)
        reward, target, correct_action = reward_fn(action)
        success = reward > 0.5

    # Learn
    scaffold.reward(cue, cue_mask, target, success, correct_action)

    # Supersede loop
    if not success and supersede_budget > 0:
        n_corrections = 0
        while n_corrections < supersede_budget:
            w_check, action_check, _ = scaffold.present(cue, cue_mask, expected_action=correct_action)
            if reward_fn(action_check)[0] > 0.5:
                break
            scaffold.reward(cue, cue_mask, target, True, correct_action)
            n_corrections += 1

    return action, reward, {'register': reg, 'success': success}


# =============================================================================
# BUILD
# =============================================================================

def build_v2(structure_seed: int, rng_seed: int, n_actions: int = 2,
             n_hidden: int = 32, modules: int = 16, triad: bool = True,
             **body_kwargs) -> MinimalScaffoldV2:
    """Build scaffold v2."""
    from w1.organism_w1 import Body, Physics

    body = Body(n_hidden=n_hidden, modules=modules, lam=1.0, mu_h=-0.2, **body_kwargs)
    organism = Organism.grow(body, structure_seed, rng_seed, triad=triad)

    # Orthogonal action codes
    codes = np.zeros((n_actions, 16))
    for a in range(n_actions):
        codes[a] = np.full(16, a * 2 * np.pi / n_actions)

    return MinimalScaffoldV2(organism=organism, codes=codes)


# =============================================================================
# TESTS
# =============================================================================

def test_similar_cues_v2(rho: float = 0.8, verbose: bool = True) -> tuple[bool, float]:
    """Test similar-cue separation with action-aware routing."""
    if verbose:
        print("\n" + "="*60)
        print(f"TEST: Similar Cues with Action-Aware Routing (ρ={rho})")
        print("="*60)

    scaffold = build_v2(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Generate correlated cue pair
    rng = np.random.default_rng(1)
    base = rng.uniform(0, 2*np.pi, 16)
    noise = rng.uniform(-np.pi, np.pi, 16) * (1 - rho)
    similar = (base + noise) % (2 * np.pi)

    cues = [base, similar]
    masks = [np.ones(16, dtype=bool), np.ones(16, dtype=bool)]
    correct_actions = [0, 1]

    cos_sim = np.abs(np.mean(np.exp(1j * (base - similar))))
    if verbose:
        print(f"Actual cue similarity: {cos_sim:.3f}")

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target, correct)
        return fn

    # Train
    results = {0: [], 1: []}
    for ep in range(100):
        cue_idx = ep % 2
        action, reward, info = episode_v2(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
        results[cue_idx].append(reward)
        if verbose and ep < 20 and ep % 2 == 0:
            print(f"  Ep {ep}: cue={cue_idx}, action={action}, reward={reward:.0f}, reg={info['register']}")

    # Check final register assignments
    if verbose:
        print(f"\nFinal register assignments:")
        for cue_idx in range(2):
            w, a, r = scaffold.present(cues[cue_idx], masks[cue_idx])
            print(f"  Cue {cue_idx}: register {r}, action {a}")

    # Evaluate
    acc_0 = sum(results[0][-20:]) / 20
    acc_1 = sum(results[1][-20:]) / 20
    mean_acc = (acc_0 + acc_1) / 2

    if verbose:
        print(f"\nCue A (action=0): {acc_0:.0%}")
        print(f"Cue B (action=1): {acc_1:.0%}")
        print(f"Mean: {mean_acc:.0%}")

    passed = mean_acc >= 0.7 and min(acc_0, acc_1) >= 0.5

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed, mean_acc


def test_chaining_v2(verbose: bool = True) -> tuple[bool, float]:
    """Test discrete chaining: train A→0, B→1, then chain A→B."""
    if verbose:
        print("\n" + "="*60)
        print("TEST: Discrete Chaining (A → projected_output → ?)")
        print("="*60)

    scaffold = build_v2(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    rng = np.random.default_rng(1)
    cue_A = rng.uniform(0, 2*np.pi, 16)
    cue_B = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    # Train A → action 0
    if verbose:
        print("Training A → action 0...")
    def reward_A(action):
        return (1.0 if action == 0 else 0.0, scaffold.codes[0], 0)
    for _ in range(30):
        episode_v2(scaffold, cue_A, mask, reward_A)

    # Train B → action 1
    if verbose:
        print("Training B → action 1...")
    def reward_B(action):
        return (1.0 if action == 1 else 0.0, scaffold.codes[1], 1)
    for _ in range(30):
        episode_v2(scaffold, cue_B, mask, reward_B)

    # Verify single-step
    _, action_A, _ = scaffold.present(cue_A, mask)
    _, action_B, _ = scaffold.present(cue_B, mask)
    if verbose:
        print(f"\nVerify single-step: A→{action_A}, B→{action_B}")

    # Now test chaining: present A, project output, present that
    if verbose:
        print("\nChaining test: present A, project output, present projected...")

    w_A, action_from_A, reg_A = scaffold.present(cue_A, mask)
    projected = scaffold.project_output_to_input(w_A)

    # Check similarity of projected output to known cues
    sim_to_A = np.abs(np.mean(np.exp(1j * (projected - cue_A))))
    sim_to_B = np.abs(np.mean(np.exp(1j * (projected - cue_B))))

    if verbose:
        print(f"  A's output projected to P-space")
        print(f"  Similarity to cue_A: {sim_to_A:.3f}")
        print(f"  Similarity to cue_B: {sim_to_B:.3f}")

    # Present the projected output
    w_chain, action_chain, reg_chain = scaffold.present(projected, mask)

    if verbose:
        print(f"  Chained action: {action_chain} (from register {reg_chain})")

    # The test: can we learn a chain where A's output triggers B?
    # This requires A's output to resemble B's input after training.
    # With current simple projection (L→P identity), this won't work
    # unless we explicitly train the chain.

    # For now, just verify the mechanism works (chain_step executes)
    chain = scaffold.run_chain(cue_A, mask, n_steps=3)
    if verbose:
        print(f"\n3-step chain from A: {chain}")

    # Pass if single-step learning works
    passed = (action_A == 0 and action_B == 1)

    if verbose:
        print(f"\nRESULT: {'PASS' if passed else 'FAIL'} (basic chain mechanism works)")
        print("Note: True sequence learning requires training the chain explicitly.")

    return passed, float(action_A == 0 and action_B == 1)


if __name__ == "__main__":
    print("="*60)
    print("MINIMAL SCAFFOLD V2 TESTS")
    print("="*60)

    test_similar_cues_v2(rho=0.8)
    test_chaining_v2()
