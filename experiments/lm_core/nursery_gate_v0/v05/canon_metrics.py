"""
Canon-correct metrics from LT-01 Coherence Capital Product Theorem.

All functions implement exact definitions from:
papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md

Reference definitions:
- Definition 1.1: Soft active count N_active
- Definition 1.3: Weighted mean coupling K_bar
- Definition 1.7: NPD via recursive coarse-graining
- Definition 1.9: Feedback bandwidth B_fb
- Definition 1.10: Composite coupling density rho
- Definition 2.1: Coherence capital C = I_phase * rho
"""

from __future__ import annotations

import numpy as np
from typing import Tuple, List, Dict, Optional
import dataclasses


# =============================================================================
# CANON DIALS — named, pinned, provenance-tagged (G3 punches, 2026-07-08)
# =============================================================================

# ─── G3 PUNCH 2: THE STALE τ ───
# tau_PLM (the PLM cosine cluster threshold in Def 1.7) DEFAULT.
#
#   *** DECALIBRATION (LT-03): the shipped default WAS 0.7 — a STALE literal. ***
#
# The canonical PLM lock threshold is R0(K_BKT) = I1/I0 at the BKT point =
# 0.30320246 (spectral.rs:38; engine commit 1b46c82b). The old 0.7 default
# corresponds to Δθ ≤ 45.6°; the correct 0.30320246 is Δθ ≤ 72.4° — the
# cluster structure (and therefore NPD, rho, and secondary capital) changes
# MATERIALLY with this threshold. This exact bug is the Z4 FREEZE-GATE CATCH:
# see foundation/docs/Z4_FREEZE_GATE_REVIEW_2026-07-05.md §REQUIRED-BEFORE-FREEZE #1
# ("The cert currently runs compute_NPD_canon at its stale numpy default τ = 0.7").
# All z4 cert call-sites now OVERRIDE with 0.30320246 explicitly and keep working;
# this default is corrected so NEW callers inherit canon, not the stale literal.
TAU_PLM_CANON = 0.30320246   # = R0(K_BKT) = I1/I0 (LT-03; spectral.rs:38). NOT 0.7 (stale), NOT 0.3.

# ─── G3 PUNCH 3: β_npd ───
# beta_npd in rho = N·K̄·B_fb·(1 + β_npd·NPD) (Def 1.10) DEFAULT.
#
#   *** NAMED FREE POSTULATE — NOT derived. ***
#
# β_npd = 0.1 is a POSTULATED weight on the NPD-depth multiplier. It is NOT
# pinned by any theorem in the LT-01 canon; it was frozen as a canon default
# and is carried here as an explicit, named free postulate (no silent knob).
# Frozen alongside tau_PAS=0.5 per Z4_FREEZE_GATE_REVIEW_2026-07-05.md §#1.
# Provenance / status: FREE (open — a candidate for future derivation).
BETA_NPD_POSTULATE = 0.1     # FREE POSTULATE (unpinned); frozen canon default.


# =============================================================================
# Definition 1.1: Soft Activation and Active Count
# =============================================================================

def soft_activation(a: np.ndarray, tau: float = 0.1) -> np.ndarray:
    """
    Soft activation function σ(a) = a² / (a² + τ²).

    Definition 1.1 from LT-01.

    Args:
        a: Amplitude array (any shape)
        tau: Threshold parameter (σ_τ in canon)

    Returns:
        σ(a) in [0, 1], same shape as a
    """
    a_sq = a * a
    return a_sq / (a_sq + tau * tau + 1e-12)


def compute_N_active(a: np.ndarray, active_mask: Optional[np.ndarray] = None,
                     tau: float = 0.1) -> float:
    """
    Soft active count: N_active = Σ σ(a_i).

    Definition 1.1 from LT-01.

    Args:
        a: Amplitude array, shape (B, N) or (N,)
        active_mask: Boolean mask for which nodes are structurally active
        tau: Soft activation threshold

    Returns:
        N_active (scalar)
    """
    sigma_a = soft_activation(a, tau)

    # Handle multi-band case: mean across bands first
    if sigma_a.ndim == 2:
        sigma_a = sigma_a.mean(axis=0)  # (N,)

    if active_mask is not None:
        sigma_a = sigma_a[active_mask]

    return float(np.sum(sigma_a))


# =============================================================================
# Phase Coherence I_phase (PAS)
# =============================================================================

def compute_I_phase(theta: np.ndarray, a: np.ndarray,
                    active_mask: Optional[np.ndarray] = None,
                    tau: float = 0.1) -> float:
    """
    Amplitude-weighted Phase Alignment Score (PAS).

    I_phase = |Σ σ(a_i) e^{iφ_i}| / Σ σ(a_i)

    From pure math core, Definition of PAS.

    Args:
        theta: Phase array, shape (B, N) or (N,)
        a: Amplitude array, same shape as theta
        active_mask: Boolean mask for active nodes
        tau: Soft activation threshold

    Returns:
        I_phase in [0, 1]
    """
    sigma_a = soft_activation(a, tau)

    # Handle multi-band: average across bands
    if theta.ndim == 2:
        # Compute per-band PAS then average
        B, N = theta.shape
        phasor = np.exp(1j * theta)  # (B, N)
        weighted_phasor = sigma_a * phasor  # (B, N)

        if active_mask is not None:
            weighted_phasor = weighted_phasor[:, active_mask]
            sigma_a_active = sigma_a[:, active_mask]
        else:
            sigma_a_active = sigma_a

        # Per-band PAS
        sum_weighted = np.sum(weighted_phasor, axis=1)  # (B,)
        sum_sigma = np.sum(sigma_a_active, axis=1) + 1e-12  # (B,)
        pas_per_band = np.abs(sum_weighted) / sum_sigma  # (B,)

        return float(np.mean(pas_per_band))
    else:
        # Single band
        if active_mask is not None:
            theta = theta[active_mask]
            sigma_a = sigma_a[active_mask]

        phasor = np.exp(1j * theta)
        weighted_phasor = sigma_a * phasor

        sum_weighted = np.sum(weighted_phasor)
        sum_sigma = np.sum(sigma_a) + 1e-12

        return float(np.abs(sum_weighted) / sum_sigma)


# =============================================================================
# Definition 1.3: Weighted Mean Coupling
# =============================================================================

def compute_K_bar(K: np.ndarray, a: np.ndarray, adj: np.ndarray,
                  active_mask: Optional[np.ndarray] = None,
                  tau: float = 0.1, eps_reg: float = 1e-8) -> float:
    """
    Weighted mean coupling among active oscillators.

    K̄ = Σ_{(i,j)∈E} K_ij σ(a_i) σ(a_j) / (N_active² + ε)

    Definition 1.3 from LT-01.

    Args:
        K: Coupling matrix, shape (B, N, N) or (N, N)
        a: Amplitude array, shape (B, N) or (N,)
        adj: Adjacency matrix, shape (N, N), boolean
        active_mask: Boolean mask for active nodes
        tau: Soft activation threshold
        eps_reg: Regularizer to prevent division by zero

    Returns:
        K̄ (scalar)
    """
    sigma_a = soft_activation(a, tau)

    # Handle multi-band
    if K.ndim == 3:
        K_mean = K.mean(axis=0)  # (N, N)
    else:
        K_mean = K

    if sigma_a.ndim == 2:
        sigma_a = sigma_a.mean(axis=0)  # (N,)

    N = sigma_a.shape[0]

    if active_mask is not None:
        # Restrict to active subgraph
        active_idx = np.where(active_mask)[0]
        K_sub = K_mean[np.ix_(active_idx, active_idx)]
        adj_sub = adj[np.ix_(active_idx, active_idx)]
        sigma_sub = sigma_a[active_idx]
    else:
        K_sub = K_mean
        adj_sub = adj
        sigma_sub = sigma_a

    n = len(sigma_sub)
    if n == 0:
        return 0.0

    # Compute weighted sum over edges
    sigma_outer = np.outer(sigma_sub, sigma_sub)  # (n, n)

    # Only count upper triangle of edges (undirected)
    upper = np.triu(adj_sub, k=1)

    weighted_K = K_sub * sigma_outer * upper
    sum_weighted_K = np.sum(weighted_K)

    N_active = np.sum(sigma_sub)
    K_bar = sum_weighted_K / (N_active * N_active + eps_reg)

    return float(K_bar)


# =============================================================================
# Definition 1.9: Feedback Bandwidth
# =============================================================================

def compute_B_fb(K: np.ndarray, adj: np.ndarray, a: np.ndarray,
                 active_mask: Optional[np.ndarray] = None,
                 tau: float = 0.1) -> float:
    """
    Feedback bandwidth from SLEM of active random walk.

    B_fb = 1 - μ₂(P_active)

    where P_active = D^{-1} K_active is the random walk matrix on the
    active subgraph, and μ₂ is the second largest eigenvalue magnitude.

    Definition 1.9 from LT-01.

    Args:
        K: Coupling matrix, shape (B, N, N) or (N, N)
        adj: Adjacency matrix, shape (N, N), boolean
        a: Amplitude array, shape (B, N) or (N,)
        active_mask: Boolean mask for active nodes
        tau: Soft activation threshold

    Returns:
        B_fb in [0, 1]
    """
    sigma_a = soft_activation(a, tau)

    # Handle multi-band
    if K.ndim == 3:
        K_mean = K.mean(axis=0)
    else:
        K_mean = K

    if sigma_a.ndim == 2:
        sigma_a = sigma_a.mean(axis=0)

    if active_mask is not None:
        active_idx = np.where(active_mask)[0]
    else:
        # Consider nodes with sigma > 0.01 as active
        active_idx = np.where(sigma_a > 0.01)[0]

    n = len(active_idx)
    if n < 2:
        return 0.0

    # Build weighted adjacency for active subgraph
    K_active = K_mean[np.ix_(active_idx, active_idx)]
    adj_active = adj[np.ix_(active_idx, active_idx)]

    # Zero out non-edges
    W = K_active * adj_active.astype(float)

    # Degree matrix
    D = np.diag(np.sum(W, axis=1) + 1e-12)
    D_inv = np.diag(1.0 / np.diag(D))

    # Random walk matrix
    P = D_inv @ W

    # Eigenvalues
    try:
        eigenvalues = np.linalg.eigvals(P)
        eigenvalues = np.abs(eigenvalues)
        eigenvalues = np.sort(eigenvalues)[::-1]

        if len(eigenvalues) >= 2:
            mu_2 = eigenvalues[1]  # Second largest
        else:
            mu_2 = 0.0

        B_fb = 1.0 - mu_2
    except np.linalg.LinAlgError:
        B_fb = 0.0

    return float(np.clip(B_fb, 0.0, 1.0))


# =============================================================================
# Definition 1.7: NPD via Recursive Coarse-Graining
# =============================================================================

@dataclasses.dataclass
class NPDLevel:
    """Info for one level of NPD hierarchy."""
    level: int
    n_clusters: int
    cluster_sizes: List[int]
    pas: float


def compute_NPD_canon(theta: np.ndarray, a: np.ndarray, adj: np.ndarray,
                      active_mask: Optional[np.ndarray] = None,
                      tau_PLM: float = TAU_PLM_CANON, tau_PAS: float = 0.5,
                      tau: float = 0.1) -> Tuple[int, List[NPDLevel]]:
    # G3 PUNCH 2 (2026-07-08): default was the STALE 0.7 — now TAU_PLM_CANON =
    # R0(K_BKT) = 0.30320246 (LT-03 decalibration; Z4 freeze-gate catch). See
    # the CANON DIALS block at top of file.
    """
    Nested PLM Depth via recursive coarse-graining on INSTANTANEOUS state.

    Definition 1.7 from LT-01.

    Level 0: Find connected components where cos(φ_i - φ_j) ≥ τ_PLM
             for adjacent active oscillators.
    Level k+1: Coarsen clusters into super-nodes, recompute coherence.

    NPD = max{k : M_k ≥ 2 AND PAS^(k) ≥ τ_PAS}

    Args:
        theta: Phase array, shape (B, N) or (N,)
        a: Amplitude array, same shape as theta
        adj: Adjacency matrix, shape (N, N), boolean
        active_mask: Boolean mask for active nodes
        tau_PLM: Cosine threshold for PLM clustering
        tau_PAS: PAS threshold for level acceptance
        tau: Soft activation threshold

    Returns:
        (npd: int, hierarchy: list of NPDLevel)
    """
    sigma_a = soft_activation(a, tau)

    # Handle multi-band: use mean phase and mean sigma
    if theta.ndim == 2:
        # Use circular mean for phases
        phasor = np.exp(1j * theta)
        mean_phasor = phasor.mean(axis=0)
        theta_mean = np.angle(mean_phasor)
        sigma_mean = sigma_a.mean(axis=0)
    else:
        theta_mean = theta
        sigma_mean = sigma_a

    N = len(theta_mean)

    if active_mask is None:
        active_mask = sigma_mean > 0.01

    active_idx = np.where(active_mask)[0]
    n_active = len(active_idx)

    if n_active < 2:
        return 0, []

    # Map to active subgraph
    theta_active = theta_mean[active_idx]
    sigma_active = sigma_mean[active_idx]
    adj_active = adj[np.ix_(active_idx, active_idx)]

    # Build PLM adjacency at level 0
    # B^(0)_ij = 1 if edge exists AND both active AND cos(Δθ) ≥ τ_PLM
    phase_diff = theta_active[:, None] - theta_active[None, :]
    cos_diff = np.cos(phase_diff)

    # PLM adjacency: edge AND phase-coherent
    plm_adj = adj_active & (cos_diff >= tau_PLM)

    # Find connected components via BFS
    def find_components(adj_matrix, n):
        visited = np.zeros(n, dtype=bool)
        components = []

        for start in range(n):
            if visited[start]:
                continue

            component = []
            stack = [start]
            while stack:
                node = stack.pop()
                if visited[node]:
                    continue
                visited[node] = True
                component.append(node)

                neighbors = np.where(adj_matrix[node])[0]
                for nb in neighbors:
                    if not visited[nb]:
                        stack.append(nb)

            if component:
                components.append(component)

        return components

    # Recursive coarse-graining
    hierarchy = []
    current_theta = theta_active.copy()
    current_sigma = sigma_active.copy()
    current_adj = adj_active.copy()
    current_n = n_active
    npd = 0

    for level in range(n_active):
        # Find PLM clusters at this level
        phase_diff = current_theta[:, None] - current_theta[None, :]
        cos_diff = np.cos(phase_diff)
        plm_adj = current_adj & (cos_diff >= tau_PLM)

        clusters = find_components(plm_adj, current_n)
        n_clusters = len(clusters)

        if n_clusters < 2:
            break

        # Compute PAS at this level
        phasor = current_sigma * np.exp(1j * current_theta)
        pas = np.abs(np.sum(phasor)) / (np.sum(current_sigma) + 1e-12)

        level_info = NPDLevel(
            level=level,
            n_clusters=n_clusters,
            cluster_sizes=[len(c) for c in clusters],
            pas=pas
        )
        hierarchy.append(level_info)

        # Check if this level qualifies
        if n_clusters >= 2 and pas >= tau_PAS:
            npd = level + 1

        # Coarse-grain to next level
        # Each cluster becomes a super-node
        new_theta = np.zeros(n_clusters)
        new_sigma = np.zeros(n_clusters)

        for ci, cluster in enumerate(clusters):
            # Amplitude-weighted mean phase
            cluster_phasor = current_sigma[cluster] * np.exp(1j * current_theta[cluster])
            sum_phasor = np.sum(cluster_phasor)
            new_theta[ci] = np.angle(sum_phasor)
            new_sigma[ci] = np.sum(current_sigma[cluster])

        # Build coarsened adjacency: clusters connected if any inter-edge exists
        new_adj = np.zeros((n_clusters, n_clusters), dtype=bool)
        for ci, c1 in enumerate(clusters):
            for cj, c2 in enumerate(clusters):
                if ci >= cj:
                    continue
                # Check if any edge between c1 and c2
                for i in c1:
                    for j in c2:
                        if current_adj[i, j]:
                            new_adj[ci, cj] = True
                            new_adj[cj, ci] = True
                            break
                    if new_adj[ci, cj]:
                        break

        # Update for next level
        if n_clusters == current_n:
            # No reduction, stop
            break

        current_theta = new_theta
        current_sigma = new_sigma
        current_adj = new_adj
        current_n = n_clusters

    return npd, hierarchy


# =============================================================================
# Definition 1.10: Composite Coupling Density
# =============================================================================

def compute_rho(N_active: float, K_bar: float, B_fb: float,
                NPD: int, beta_npd: float = BETA_NPD_POSTULATE) -> float:
    """
    Composite coupling density.

    ρ = N_active · K̄ · B_fb · (1 + β_npd · NPD)

    Definition 1.10 from LT-01.

    Args:
        N_active: Soft active count
        K_bar: Weighted mean coupling
        B_fb: Feedback bandwidth
        NPD: Nested PLM depth
        beta_npd: NPD scaling parameter. **G3 PUNCH 3 — NAMED FREE POSTULATE**:
            default BETA_NPD_POSTULATE = 0.1 is UNPINNED (not derived by any
            LT-01 theorem); a frozen canon default carried as an explicit named
            postulate (no silent knob). See CANON DIALS block at top of file.

    Returns:
        ρ (scalar)
    """
    return N_active * K_bar * B_fb * (1.0 + beta_npd * NPD)


# =============================================================================
# Definition 2.1: Coherence Capital
# =============================================================================

def compute_coherence_capital(I_phase: float, rho: float) -> float:
    """
    Coherence capital C = I_phase · ρ.

    Definition 2.1 from LT-01.

    Args:
        I_phase: Phase alignment score
        rho: Composite coupling density

    Returns:
        C (scalar)
    """
    return I_phase * rho


# =============================================================================
# Convenience: All Metrics at Once
# =============================================================================

@dataclasses.dataclass
class CanonMetrics:
    """Container for all canon metrics."""
    # Primary
    C: float           # Coherence capital
    I_phase: float     # Phase alignment
    rho: float         # Coupling density

    # Components of rho
    N_active: float    # Soft active count
    K_bar: float       # Weighted mean coupling
    B_fb: float        # Feedback bandwidth
    NPD: int           # Nested PLM depth

    # Optional hierarchy info
    npd_hierarchy: Optional[List[NPDLevel]] = None

    def to_dict(self) -> Dict[str, float]:
        return {
            "C": self.C,
            "I_phase": self.I_phase,
            "rho": self.rho,
            "N_active": self.N_active,
            "K_bar": self.K_bar,
            "B_fb": self.B_fb,
            "NPD": float(self.NPD),
        }


def compute_all_canon_metrics(
    theta: np.ndarray,
    a: np.ndarray,
    K: np.ndarray,
    adj: np.ndarray,
    active_mask: Optional[np.ndarray] = None,
    tau: float = 0.1,
    tau_PLM: float = TAU_PLM_CANON,   # G3 PUNCH 2: was stale 0.7 → R0(K_BKT)=0.30320246 (LT-03)
    tau_PAS: float = 0.5,
    beta_npd: float = BETA_NPD_POSTULATE,   # G3 PUNCH 3: named free postulate (0.1, unpinned)
) -> CanonMetrics:
    """
    Compute all canon metrics in one call.

    Args:
        theta: Phase array, shape (B, N) or (N,)
        a: Amplitude array, same shape as theta
        K: Coupling matrix, shape (B, N, N) or (N, N)
        adj: Adjacency matrix, shape (N, N), boolean
        active_mask: Boolean mask for active nodes
        tau: Soft activation threshold (σ_τ)
        tau_PLM: Cosine threshold for PLM clustering
        tau_PAS: PAS threshold for NPD levels
        beta_npd: NPD scaling in rho

    Returns:
        CanonMetrics dataclass with all values
    """
    N_active = compute_N_active(a, active_mask, tau)
    I_phase = compute_I_phase(theta, a, active_mask, tau)
    K_bar = compute_K_bar(K, a, adj, active_mask, tau)
    B_fb = compute_B_fb(K, adj, a, active_mask, tau)
    NPD, hierarchy = compute_NPD_canon(theta, a, adj, active_mask, tau_PLM, tau_PAS, tau)

    rho = compute_rho(N_active, K_bar, B_fb, NPD, beta_npd)
    C = compute_coherence_capital(I_phase, rho)

    return CanonMetrics(
        C=C,
        I_phase=I_phase,
        rho=rho,
        N_active=N_active,
        K_bar=K_bar,
        B_fb=B_fb,
        NPD=NPD,
        npd_hierarchy=hierarchy,
    )


# =============================================================================
# I_H compatibility (maps to I_phase)
# =============================================================================

def compute_I_H_compat(theta: np.ndarray, a: np.ndarray, K: np.ndarray,
                       adj: np.ndarray, active_mask: Optional[np.ndarray] = None,
                       tau: float = 0.1) -> float:
    """
    I_H as normalized coupling energy, for compatibility with existing code.

    I_H = (-H) / (H_max + ε)

    where H = -Σ K_ij σ(a_i) σ(a_j) cos(θ_i - θ_j)
    and H_max = Σ |K_ij| σ(a_i) σ(a_j)

    Note: This is slightly different from I_phase (PAS). I_phase is the
    amplitude-weighted phasor magnitude; I_H is the normalized Hamiltonian.
    They are equivalent in the equal-amplitude case.
    """
    sigma_a = soft_activation(a, tau)

    if K.ndim == 3:
        K_mean = K.mean(axis=0)
    else:
        K_mean = K

    if sigma_a.ndim == 2:
        sigma_mean = sigma_a.mean(axis=0)
    else:
        sigma_mean = sigma_a

    if theta.ndim == 2:
        theta_mean = np.angle(np.mean(np.exp(1j * theta), axis=0))
    else:
        theta_mean = theta

    if active_mask is not None:
        active_idx = np.where(active_mask)[0]
    else:
        active_idx = np.where(sigma_mean > 0.01)[0]

    n = len(active_idx)
    if n < 2:
        return 0.0

    K_sub = K_mean[np.ix_(active_idx, active_idx)]
    adj_sub = adj[np.ix_(active_idx, active_idx)]
    sigma_sub = sigma_mean[active_idx]
    theta_sub = theta_mean[active_idx]

    # Compute H and H_max over upper triangle
    H = 0.0
    H_max = 0.0

    for i in range(n):
        for j in range(i + 1, n):
            if adj_sub[i, j]:
                weight = K_sub[i, j] * sigma_sub[i] * sigma_sub[j]
                cos_diff = np.cos(theta_sub[i] - theta_sub[j])
                H -= weight * cos_diff
                H_max += np.abs(weight)

    if H_max < 1e-12:
        return 0.0

    I_H = -H / H_max
    return float(np.clip(I_H, 0.0, 1.0))
