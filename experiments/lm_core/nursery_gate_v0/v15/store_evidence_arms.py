"""d195: the slow store's ridge λ by EVIDENCE MAXIMIZATION instead of the hand-set LS_LAMBDA = 1 (knob audit S06).

The sleep refit (`_ls_T__V014t`) solves the triad store T = (Xᴴ X + λ I)⁻¹ Xᴴ Y over the archive's pair features
X (items × 120) and target codes Y (items × 16), then rescales T to max|T| = t_cap, so λ sets T's SHAPE (how much the
refit trusts each feature direction), not its scale. λ = 1 was chosen by hand (DESIGN 8.9 d183: at the live ~13
items per cue λ = 1 reads like the correlation rule).

Derivation (Bayesian linear regression; MacKay 1992): with a complex Gaussian prior T ~ CN(0, α⁻¹) per coefficient
and noise CN(0, β⁻¹) per observation, the evidence p(Y | X, α, β) is maximized at the fixed point of
    γ = Σ_k β s_k / (α + β s_k)            (s_k the eigenvalues of Xᴴ X: the well-determined directions)
    α = D γ / ‖T‖²,   β = (N D − D γ) / ‖Y − X T‖²     (D = 16 outputs share α and β; N items)
and the ridge is λ = α / β. Nothing is tuned: the archive decides how much shrinkage it supports. (research_night/frame
store toy: near-copy A 0.657 → 0.829 against λ = 1.)

Everything else is d187b's (the scaling, the row cap, the sleep acceptance test). `ls_lambdas` logs each refit's λ."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learner_v015 import IU, JU, project_T  # noqa: E402
from alloc_arms import TopUpWeakestRecycleU3  # noqa: E402


def evidence_ridge(X, Y, iters=100, tol=1e-6):
    """(T, λ, γ) at the evidence fixed point for Y ≈ X Tᵀ (complex), shared α, β over the outputs."""
    N, M = X.shape
    D = Y.shape[1]
    G = X.conj().T @ X
    s, V = np.linalg.eigh(G)
    s = np.clip(s.real, 0.0, None)
    B = V.conj().T @ (X.conj().T @ Y)                   # (M, D): the data in G's eigenbasis
    alpha, beta = 1.0, 1.0
    for _ in range(iters):
        Tk = (beta * B) / (alpha + beta * s)[:, None]    # posterior mean in the eigenbasis
        gamma = float(np.sum(beta * s / (alpha + beta * s)))
        Ew = float(np.sum(np.abs(Tk) ** 2))
        R = Y - X @ (V @ Tk)
        Ed = float(np.sum(np.abs(R) ** 2))
        a_new = D * gamma / max(Ew, 1e-300)
        b_new = max(N * D - D * gamma, 1e-12) / max(Ed, 1e-300)
        done = abs(np.log(a_new / alpha)) < tol and abs(np.log(b_new / beta)) < tol
        alpha, beta = a_new, b_new
        if done:
            break
    lam = alpha / beta
    T = np.linalg.solve(G + lam * np.eye(M), X.conj().T @ Y).T
    return T, lam, gamma


class EvidenceRidgeMixin:
    def _ls_T(self, org, items, codes):
        W = np.stack([np.where(m, np.exp(1j * c), 0.0) for c, m, _a in items])
        X = W[:, IU] * W[:, JU]
        Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
        T, lam, gamma = evidence_ridge(X, Y)
        self.ls_lambdas = getattr(self, 'ls_lambdas', []) + [(len(items), round(float(lam), 4), round(float(gamma), 2))]
        T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
        return self._cap_T_rows(project_T(T, org.t_cap, org.t_scope))


class EvidenceRidgeU3(EvidenceRidgeMixin, TopUpWeakestRecycleU3):
    """d195: d187b with the evidence-maximizing ridge in every sleep refit."""
