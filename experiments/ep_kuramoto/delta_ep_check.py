"""
DELTA-EP CHECK — does finiteTempEP train the phase-offset δ exactly as it trains the magnitude J?

Track D (the δ question). NEW owned file. Deterministic (numpy default_rng, NO raw hash()). Small
(<1s). NOT a verdict rig — an in-vitro of finiteTempEP (FiniteTempEP.lean:206) with the trained
parameter set to δ instead of J, verifying the covariance identity three ways and contrasting δ
(a Hermitian phase twist) against a genuinely directed real coupling (the cancellation sector).

Conventions mirror FiniteTempEP.lean EXACTLY:
  gibbsMeanOf β u A = (Σ_i A_i e^{β u_i}) / (Σ_i e^{β u_i})
  gibbsCov   β u A B = ⟨A B⟩ − ⟨A⟩⟨B⟩            (weights e^{β u})
  K-face   : ∂_K⟨L⟩_free = β·Cov_free(L, ∂_K u)               (gibbsLossGrad_hasDerivAt:150)
  λ-face   : ∂_λ|_0 gibbsMeanOf β (u−λL) A = −β·Cov_free(A,L)  (gibbsTilt_hasDerivAt:103)
  capstone : ∂_K⟨L⟩_free = −(∂_λ|_0 ⟨∂_K u⟩_{u−λL})           (finiteTempEP:206)
"""
import numpy as np

rng = np.random.default_rng(0)


def gibbs_mean(beta, u, A):
    w = np.exp(beta * (u - u.max()))          # shift for numerical stability (cancels in ratio)
    return (A * w).sum() / w.sum()


def gibbs_cov(beta, u, A, B):
    return gibbs_mean(beta, u, A * B) - gibbs_mean(beta, u, A) * gibbs_mean(beta, u, B)


# ---------------------------------------------------------------------------------------------
# The Mouth phase bond as a finiteTempEP instance.  ι = a finite set of joint microstates c.
# The (a,r) readout bond contributes to the per-state coherence u = −H/K_T:
#     u(δ)(c) = u0[c] + J[c]·cos( y[c] − δ ),      y[c] = ψ_a(c) − θ_r(c)     (state-dependent)
#     ∂_δ u   = J[c]·sin( y[c] − δ )                                         (the quadrature torque)
# This is the EXACT analog of mouth_bond_hasDerivAt (Mouth.lean:81), but δ enters through cos, so
# ∂_δ u is a sin (NOT the affine w of the magnitude bond).  finiteTempEP needs only differentiability.
# ---------------------------------------------------------------------------------------------
N = 40                                        # microstates
beta = 0.7
u0 = rng.normal(size=N)                        # background coherence (all other bonds)
J = 0.5 + rng.random(N)                        # bond magnitude per microstate (>0)
y = rng.uniform(-np.pi, np.pi, size=N)         # ψ_a − θ_r per microstate
L = rng.normal(size=N)                          # per-state task loss
d0 = 0.37                                       # the δ we linearize at


def u_of_delta(d):
    return u0 + J * np.cos(y - d)


def dudelta(d):
    return J * np.sin(y - d)                    # ∂_δ u


def mean_L(d):
    return gibbs_mean(beta, u_of_delta(d), L)


# LHS: ∂_δ ⟨L⟩_free  by central finite difference in δ
h = 1e-6
lhs = (mean_L(d0 + h) - mean_L(d0 - h)) / (2 * h)

# K-face: β·Cov_free(L, ∂_δ u)
u_at = u_of_delta(d0)
kface = beta * gibbs_cov(beta, u_at, L, dudelta(d0))

# λ-face / two-phase contrast: −∂_λ|_0 ⟨∂_δ u⟩_{u−λL}  by central FD in λ
A_obs = dudelta(d0)


def mean_dudelta_nudged(lam):
    return gibbs_mean(beta, u_at - lam * L, A_obs)


lam_face = -(mean_dudelta_nudged(h) - mean_dudelta_nudged(-h)) / (2 * h)

print("=== finiteTempEP with trained parameter = δ (the phase offset) ===")
print(f"  LHS   ∂_δ⟨L⟩ (finite-diff)      = {lhs:.12f}")
print(f"  K-face β·Cov(L, ∂_δ u)          = {kface:.12f}")
print(f"  λ-face −∂_λ|0 ⟨∂_δ u⟩_nudged    = {lam_face:.12f}")
r1 = abs(lhs - kface)
r2 = abs(lhs - lam_face)
print(f"  |LHS − K-face| = {r1:.3e}   |LHS − λ-face| = {r2:.3e}")
EP_TRAINS_DELTA = (r1 < 1e-6) and (r2 < 1e-6)
print(f"  -> finiteTempEP APPLIES TO δ (covariance identity holds 3 ways): {EP_TRAINS_DELTA}")

# Both-way guard A: NULL — constant loss ⇒ EP gradient must be ZERO (no phantom gradient).
L_const = np.full(N, 2.3)
kface_null = beta * gibbs_cov(beta, u_at, L_const, dudelta(d0))
print(f"\n  NULL guard: constant loss ⇒ EP ∂_δ⟨L⟩ = {kface_null:.3e}  (must be ~0)")
NULL_OK = abs(kface_null) < 1e-12

# Both-way guard B: compare the SAME machinery on the MAGNITUDE J (the granted-trainable case).
#   u(J)(c) = u0[c] + J·cos(y[c]−δ0);  ∂_J u = cos(y−δ0).  Must ALSO pass — δ is not special.
wJ = np.cos(y - d0)
def mean_L_J(Jscal):
    return gibbs_mean(beta, u0 + Jscal * np.cos(y - d0), L)
lhs_J = (mean_L_J(1.0 + h) - mean_L_J(1.0 - h)) / (2 * h)
kface_J = beta * gibbs_cov(beta, u0 + 1.0 * np.cos(y - d0), L, wJ)
print(f"  MAGNITUDE control: ∂_J⟨L⟩ FD={lhs_J:.9f}  K-face={kface_J:.9f}  |Δ|={abs(lhs_J-kface_J):.2e}")
MAG_OK = abs(lhs_J - kface_J) < 1e-6

# ---------------------------------------------------------------------------------------------
# THE CONTRAST: δ (Hermitian phase twist) is ENERGY-VISIBLE; a directed REAL coupling is NOT.
# Kuramoto energy over a small phase config, joint node set of size n.  Two perturbations:
#   (b1) directed REAL coupling  P^-  (antisymmetric weight on plain cos)  -> cancellation lemma: 0
#   (b2) Hermitian phase twist   Q^-  (J symm, δ antisym inside cos)       -> survives (sin channel)
# ---------------------------------------------------------------------------------------------
n = 6
phi = rng.uniform(-np.pi, np.pi, size=n)

def energy_plain(K):                            # H = −Σ_ij K_ij cos(φ_i−φ_j)
    C = np.cos(phi[:, None] - phi[None, :])
    return -(K * C).sum()

# (b1) purely antisymmetric REAL coupling
M = rng.normal(size=(n, n))
P_minus = (M - M.T) / 2                          # antisymmetric
E_directed = energy_plain(P_minus)

# (b2) Hermitian phase-twisted bond: H = −Σ_ij J_ij cos(φ_i−φ_j−δ_ij), J symm >0, δ antisym
Jm = np.abs(M) + np.abs(M.T)                     # symmetric magnitude
D = rng.normal(size=(n, n)); delta = (D - D.T) / 2   # antisymmetric phase (Hermitian bond)
E_twist = -(Jm * np.cos(phi[:, None] - phi[None, :] - delta)).sum()
# its symmetric-part (δ=0) baseline, i.e. what the cancellation "only symmetric part" would keep:
E_twist_deltazero = -(Jm * np.cos(phi[:, None] - phi[None, :])).sum()

print("\n=== CONTRAST: cancellation kills a DIRECTED real coupling, NOT the phase twist δ ===")
print(f"  (b1) directed real coupling P^- energy   = {E_directed:.2e}   (cancellation ⇒ ~0)")
print(f"  (b2) Hermitian twist: E(δ) − E(δ=0)      = {E_twist - E_twist_deltazero:.6f}   (δ MOVES the energy)")
DIRECTED_CANCELS = abs(E_directed) < 1e-10
TWIST_SURVIVES = abs(E_twist - E_twist_deltazero) > 1e-3

print("\n=== VERDICT ===")
print(f"  EP_TRAINS_DELTA (3-way identity)     : {EP_TRAINS_DELTA}")
print(f"  NULL guard (const loss ⇒ 0)          : {NULL_OK}")
print(f"  MAGNITUDE control passes same test   : {MAG_OK}")
print(f"  directed real coupling CANCELS       : {DIRECTED_CANCELS}")
print(f"  Hermitian δ SURVIVES in the energy   : {TWIST_SURVIVES}")
ALL = EP_TRAINS_DELTA and NULL_OK and MAG_OK and DIRECTED_CANCELS and TWIST_SURVIVES
print(f"  ALL -> δ is EP-trainable AND distinct from the cancellation sector: {ALL}")
