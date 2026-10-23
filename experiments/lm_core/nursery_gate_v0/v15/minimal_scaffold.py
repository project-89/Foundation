"""Minimal scaffold: one register per cue identity; the physics settles and EP writes the engaged register.

Who decides what (DESIGN 11):
  physics   the Langevin settle under the cue clamp, and the EP contrast moments that drive every write
  scaffold  which register a presentation belongs to (a prototype table), which register is engaged (an excitability
            quench on the others, plus an optional hard coupling gate), which couplings a write may touch (engaged
            register <-> visible units), and the supersede loop (correct until right or out of budget)
Training is SUPERVISED: every write nudges toward the correct action's code. W1 is a bandit (4 actions, reward only),
so this is a mechanism test, not the W1 Gate. The body is the W1 body: bistable sextic hidden units and inhibition
between modules. Actions are read by MOUTH (global-phase invariant), so any global rotation of a code reads the same.
"""

from __future__ import annotations

import contextlib
import os
import sys
from dataclasses import dataclass, field
from typing import Callable

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1.organism_w1 import (N_L, N_P, Body, L, Organism, decode, init_state, langevin, pair_moments, project,  # noqa: E402
                            project_T, triple_moments)

W1_BODY = dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)  # = w1/gate_w1.py BODY
VIS = N_P + N_L                   # the visible units: sensory P then output L (32 in the W1 body)
VISIBLE = np.arange(VIS)


# =============================================================================
# OBSERVATION (read what the physics formed; no decisions)
# =============================================================================

def measure_coherence(samples: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Per module: instantaneous phase synchrony |mean_k exp(i theta_k)|, averaged over samples."""
    z = np.exp(1j * np.angle(samples.reshape(-1, samples.shape[-1])))
    out = np.zeros(n_modules)
    for m in range(n_modules):
        sel = module_idx == m
        if sel.any():
            out[m] = np.abs(z[:, sel].mean(axis=1)).mean()
    return out


def measure_bond_strength(C: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Per module: total |C_ij| over pairs inside the module."""
    out = np.zeros(n_modules)
    for m in range(n_modules):
        idx = np.where(module_idx == m)[0]
        out[m] = np.abs(C[np.ix_(idx, idx)]).sum()
    return out


def measure_response_strength(w: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Per module: mean amplitude."""
    amp = np.abs(w)
    return np.array([amp[:, module_idx == m].mean() for m in range(n_modules)])


# =============================================================================
# ROUTING TABLE (scaffold)
# =============================================================================

@dataclass
class Prototype:
    register: int
    S: np.ndarray  # (16,) complex: sum of exp(i x_j) over the presentations that showed site j

    def match(self, cue: np.ndarray, mask: np.ndarray) -> float:
        """Phase agreement on the sites both carry, global-phase invariant: ~A(kappa) for the same cue, ~1/sqrt(n) else."""
        both = mask & (np.abs(self.S) > 0)
        if not both.any():
            return 0.0
        ref = self.S[both] / np.abs(self.S[both])
        return float(np.abs(np.mean(np.exp(1j * cue[both]) * np.conj(ref))))

    def absorb(self, cue: np.ndarray, mask: np.ndarray):
        self.S = self.S + np.where(mask, np.exp(1j * cue), 0.0)


# =============================================================================
# MINIMAL SCAFFOLD
# =============================================================================

@dataclass
class MinimalScaffold:
    organism: Organism
    codes: np.ndarray            # (n_actions, 16) action codes on L
    nu: float = 1.0              # EP nudge strength (the estimator is normalized by it)
    eta: float = 0.05            # learning rate
    fail_scale: float = 0.7      # learning-rate factor for the write after a failed trial
    rho: float = 0.5             # output-bond depression on a failed read (W1 LEARNER rho)
    quench: float = 10.0         # excitability removed from non-engaged registers
    hard_gate: bool = True       # also cut non-engaged registers' couplings during settles (no physical analogue)
    theta_match: float = 0.55    # prototype match needed to join a register (DESIGN 11.3 calibration)
    protos: list = field(default_factory=list)
    last_coherence: np.ndarray = None
    last_response: np.ndarray = None
    last_bonds: np.ndarray = None

    def __post_init__(self):
        self.module_idx = self.organism.body.module_index()
        self.n_modules = self.organism.body.modules
        self.n_registers = self.n_modules
        self.next_register = 0
        self.recycled = 0
        self.C0 = self.organism.C.copy()
        self._current_register = 0
        self._absorbed = None
        self._evaluating = False
        self.leak_sums = {"eval": [0.0, 0.0, 0], "train": [0.0, 0.0, 0]}

    # ---- routing (scaffold) --------------------------------------------------------------------------------------
    def _registers(self) -> list:
        size = self.organism.body.n_hidden // self.n_registers
        return [np.arange(VIS + m * size, VIS + (m + 1) * size) for m in range(self.n_registers)]

    def find_or_assign_register(self, cue: np.ndarray, mask: np.ndarray, learn: bool = True, rng=None) -> int:
        """The best-matching prototype's register. Learning: a match >= theta_match absorbs the presentation, otherwise
        a fresh register is allocated (the oldest is recycled when all are taken). Frozen: nearest prototype, no change.
        rng is unused here (the table needs no noise); physical routers use it."""
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        self._absorbed = None
        best, p_best = -1.0, None
        for p in self.protos:
            s = p.match(cue, mask)
            if s > best:
                best, p_best = s, p
        if not learn:
            return p_best.register if p_best is not None else 0
        if p_best is not None and best >= self.theta_match:
            p_best.absorb(cue, mask)
            self._absorbed = (p_best, cue, mask)
            return p_best.register
        return self._allocate(cue, mask)

    def _allocate(self, cue: np.ndarray, mask: np.ndarray) -> int:
        reg = self.next_register % self.n_registers
        if self.next_register >= self.n_registers:
            self._recycle(reg)
        self.next_register += 1
        self.protos.append(Prototype(reg, np.where(mask, np.exp(1j * cue), 0.0)))
        return reg

    def _recycle(self, reg: int):
        """A recycled register starts as at birth: its prototypes go and its couplings return to the grown values."""
        self.recycled += 1
        self.protos = [p for p in self.protos if p.register != reg]
        u = self._registers()[reg]
        self.organism.C[u, :] = self.C0[u, :]
        self.organism.C[:, u] = self.C0[:, u]

    def after_trial(self, reg: int, cue: np.ndarray, mask: np.ndarray, success: bool) -> int:
        """The register that receives this trial's correction (V1: the trial's own)."""
        return reg

    # ---- engagement (scaffold) -----------------------------------------------------------------------------------
    def engage(self, register: int) -> np.ndarray:
        mu = np.zeros(self.organism.N)
        for m, units in enumerate(self._registers()):
            if m != register:
                mu[units] = -self.quench
        return mu

    @contextlib.contextmanager
    def gate_settle(self, register: int):
        """With hard_gate: zero the non-engaged registers' coupling rows and columns for the duration of a settle."""
        if not self.hard_gate:
            yield
            return
        org = self.organism
        C_orig = org.C
        C_gated = C_orig.copy()          # gate a copy: zeroing org.C in place would corrupt any held reference to it
        for m, units in enumerate(self._registers()):
            if m != register:
                C_gated[units, :] = 0.0
                C_gated[:, units] = 0.0
        org.C = C_gated
        try:
            yield
        finally:
            org.C = C_orig

    def _settle(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        org, phys = self.organism, self.organism.phys
        rng = org.rng if rng is None else rng
        with self.gate_settle(reg):
            return langevin(init_state(rng, cue.shape[0], org.N), org, rng, phys.query_steps, cue, mask, target, nudge,
                            burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
                            mu_extra=self.engage(reg))

    # ---- interface -----------------------------------------------------------------------------------------------
    def present(self, cue, cue_mask, register: int | None = None, learn: bool = True, rng=None):
        """Route (or use `register`), settle with that register engaged, read the action. Returns (w, action, register)."""
        cue, cue_mask = np.atleast_2d(cue), np.atleast_2d(cue_mask)
        self._evaluating = not learn
        reg = self.find_or_assign_register(cue[0], cue_mask[0], learn, rng) if register is None else register
        self._current_register = reg
        w_final, samples = self._settle(reg, cue, cue_mask, rng=rng)
        self._observe(w_final, samples)
        return w_final, int(decode(w_final[:, L], self.codes)[0]), reg

    def _contrast(self, cue, mask, target, reg):
        """Centered EP estimate from antithetic +nu / -nu settles (same initial state and noise)."""
        seed = int(self.organism.rng.integers(2**63))
        _, s_to = self._settle(reg, cue, mask, target, +self.nu, np.random.default_rng(seed))
        _, s_aw = self._settle(reg, cue, mask, target, -self.nu, np.random.default_rng(seed))
        dM = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        dX = None
        if self.organism.T is not None:
            dX = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
        return dM, dX

    def _write(self, reg, dC, dT=None):
        org = self.organism
        u = self._registers()[reg]
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(u, VISIBLE)] = True
        W[np.ix_(VISIBLE, u)] = True
        W[np.ix_(u, u)] = True
        org.C = project(np.where(W, org.C + dC, org.C), org.mask, org.body.hermitian, org.phys.entry_cap)
        if dT is not None:  # the triad maps P pairs to L with no register index: every write lands in one shared channel
            org.T = project_T(org.T + dT, org.t_cap, org.t_scope)

    def reward(self, cue, cue_mask, target, success: bool):
        """EP write toward `target` on the current register; after a failed trial at fail_scale of the rate."""
        cue, cue_mask, target = np.atleast_2d(cue), np.atleast_2d(cue_mask), np.atleast_2d(target)
        dM, dX = self._contrast(cue, cue_mask, target, self._current_register)
        rate = self.eta * (1.0 if success else self.fail_scale)
        self._write(self._current_register, rate * dM, None if dX is None else rate * dX)

    def depress(self):
        """The W1 failure rule (learners_w1.RewardSegEP.depress): shrink the current register's output bonds by rho.
        Not an 'away' contrast: MOUTH is global-phase invariant, and a sign-flipped contrast pushes L toward code + pi,
        the same code rotated, which reinforced the failed action in the W1 dev pilot."""
        org, u, Lu = self.organism, self._registers()[self._current_register], np.arange(N_P, VIS)
        C = org.C.copy()
        C[np.ix_(u, Lu)] *= (1.0 - self.rho)
        C[np.ix_(Lu, u)] *= (1.0 - self.rho)
        org.C = C

    # ---- observation ---------------------------------------------------------------------------------------------
    def _observe(self, w_final, samples):
        self.last_coherence = measure_coherence(samples, self.module_idx, self.n_modules)
        self.last_response = measure_response_strength(w_final, self.module_idx, self.n_modules)
        self.last_bonds = measure_bond_strength(self.organism.C, self.module_idx, self.n_modules)
        self._measure_leak(samples)

    def _measure_leak(self, samples):
        """LEAK (DESIGN 11.19; a measurement, no decision): the output drive on L from the routed register,
        |C[L, reg] w_reg|, and from every other register together, |sum_{r != reg} C[L, r] w_r|, time-averaged over the
        read's recorded samples and summed over reads (eval and train apart); leak = other / own as a ratio of sums."""
        C, N = self.organism.C, self.organism.N
        s = samples.reshape(-1, N)
        Lu, hid = np.arange(N_P, VIS), np.arange(VIS, N)
        u = self._registers()[self._current_register]
        own = s[:, u] @ C[np.ix_(Lu, u)].T
        rest = s[:, hid] @ C[np.ix_(Lu, hid)].T - own
        acc = self.leak_sums["eval" if self._evaluating else "train"]
        acc[0] += float(np.linalg.norm(own, axis=1).mean())
        acc[1] += float(np.linalg.norm(rest, axis=1).mean())
        acc[2] += 1

    def leak_summary(self) -> dict:
        out = {}
        for k, (o, r, n) in self.leak_sums.items():
            out[k] = {"own_mean": o / max(n, 1), "other_mean": r / max(n, 1), "leak": (r / o) if o > 1e-12 else None,
                      "reads": n}
        return out

    def strongest_module(self) -> int:
        return -1 if self.last_response is None else int(np.argmax(self.last_response))

    def coherent_modules(self, threshold: float = 0.7) -> list[int]:
        if self.last_coherence is None:
            return []
        return [m for m in range(self.n_modules) if self.last_coherence[m] >= threshold]

    def report(self) -> dict:
        return {
            'coherence': None if self.last_coherence is None else self.last_coherence.tolist(),
            'response': None if self.last_response is None else self.last_response.tolist(),
            'bonds': None if self.last_bonds is None else self.last_bonds.tolist(),
            'strongest': self.strongest_module(),
            'coherent': self.coherent_modules(),
        }


# =============================================================================
# EPISODE
# =============================================================================

def episode(scaffold: MinimalScaffold, cue, cue_mask, reward_fn: Callable[[int], tuple[float, np.ndarray]],
            supersede_budget: int = 5) -> tuple[int, float, dict]:
    """One routed trial, then supervised correction on the register after_trial names (re-presenting on that register,
    not re-routing). reward_fn(action) -> (reward, target_code). Returns the TRIAL's (action, reward, report)."""
    _, action, reg = scaffold.present(cue, cue_mask)
    reward, target = reward_fn(action)
    success = reward > 0.5
    scaffold._trial_target = target     # the rewarded code, for rules that compare it with a register's stored answer
    reg = scaffold.after_trial(reg, cue, cue_mask, success)
    scaffold._current_register = reg
    scaffold.reward(cue, cue_mask, target, success)
    if not success:
        for _ in range(supersede_budget):
            _, again, _ = scaffold.present(cue, cue_mask, register=reg)
            if reward_fn(again)[0] > 0.5:
                break
            scaffold.depress()
            scaffold.reward(cue, cue_mask, target, True)
    report = scaffold.report()
    report['register'] = reg
    return action, reward, report


# =============================================================================
# BUILD
# =============================================================================

def build(structure_seed, rng_seed, n_actions: int = 4, codes=None, triad: bool = False, **body_kwargs) -> MinimalScaffold:
    """The W1 body (keywords override) grown from structure_seed. codes: the world's action codes; by default the first
    n_actions W1 Fourier codes drawn from structure_seed."""
    organism = Organism.grow(Body(**{**W1_BODY, **body_kwargs}), structure_seed, rng_seed, triad=triad)
    if codes is None:
        from world1 import QUARTER, fourier_codes
        base = np.random.default_rng([np.atleast_1d(structure_seed)[0], 31]).uniform(-np.pi, np.pi, N_P)
        codes = fourier_codes(base, QUARTER)[:n_actions]
    return MinimalScaffold(organism=organism, codes=np.asarray(codes))


if __name__ == "__main__":
    sc = build(structure_seed=101, rng_seed=101)
    cue = np.random.default_rng(1).uniform(-np.pi, np.pi, N_P)
    mask = np.ones(N_P, dtype=bool)
    for i in range(10):
        a, r, rep = episode(sc, cue, mask, lambda act: (float(act == 0), sc.codes[0]))
        print(f"episode {i + 1}: action={a} reward={r:.0f} register={rep['register']}")
