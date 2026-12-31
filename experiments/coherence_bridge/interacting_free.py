"""CB-003C. Finite periodic Gaussian control for spatial SU(5) wall loops.

The time and three spatial coordinates obey (t + sum(b)) mod 2 = 0 on A.
Use both copies of each character on the full Fourier grid. This gives a
normalized inverse transform on the physical subgroup and zero outside it.
"""
import numpy as np


def _wall_curls(h, v, z):
    """One-color reduced curvature covariance at each momentum.

    Endpoints ordered [left, right], each with [H234, V2, V3, V4].
    Directions use the vertex phases z = (exp(iθ), exp(-iθ), exp(ik_a)).
    """
    n = len(h)
    D = -np.diff(np.eye(n), axis=0)
    lap = (D.T*v) @ D
    # Longitudinal space span{1, z}. Vertical curvature W = D U − VA + z VB
    # splits into D U_transverse and a free longitudinal part with variance 1/v.
    residual = z - z.mean(axis=1, keepdims=True)
    m = 5*np.sum(abs(residual)**2, axis=1)
    uniform = m < 1e-20  # two representatives of zero momentum
    m[uniform] = 1.  # placeholder before replacing this sector below
    r = residual[:, 2:]
    longitudinal = .2 + (5/m)[:, None, None]*r[:, :, None]*r[:, None, :].conj()
    transverse = np.eye(3) - longitudinal

    # Select the endpoint field and difference of adjacent fields at each end.
    probe = np.vstack((np.eye(n)[[0, -1]], D[[0, -1]]))
    M = np.linalg.solve(lap + m[:, None, None]*np.diag(h), probe.T[None, :, :])
    reduced = probe @ M

    # LP073b lines 801–806 start p=2,q=3,r=4 at the measured A vertex.
    # The shift by −δ_q is essential in a horizontal/vertical cross correlation.
    p, q, r = z[:, 2:].T
    curl = np.column_stack((q-r, r-p, p-q))*q.conj()[:, None]
    curl[uniform] = 0.
    Q = np.sum(abs(curl)**2, axis=1)
    G = np.empty((len(m), 2, 4, 2, 4), complex)
    G[:, :, 0, :, 0] = Q[:, None, None]*reduced[:, :2, :2]
    G[:, :, 0, :, 1:] = reduced[:, :2, 2:, None]*curl[:, None, None, :]
    G[:, :, 1:, :, 0] = G[:, :, 0, :, 1:].conj().transpose(0, 2, 3, 1)
    contact = (np.equal.outer([0, n-2], [0, n-2])/v[[0, -1]])
    mixed = (reduced[:, 2:, None, 2:, None]*transverse[:, None, :, None, :]
             + contact[None, :, None, :, None]*longitudinal[:, None, :, None, :])
    # At zero momentum all horizontal curls vanish. D is onto on an open
    # path, so every mixed curl is still free with the inverse vertical weight.
    mixed[uniform] = contact[:, None, :, None]*np.eye(3)[None, :, None, :]
    G[:, :, 1:, :, 1:] = mixed
    return G.reshape(len(m), 8, 8)


def free_planes(h, v, L, T):
    """Connected covariance E[X_i(t0+t) X_j(t0)]_c for the two plane momenta.

    Return [p, t, i, j] with p = 0 or (π,0,0), i,j = H_left, V_left,
    H_right, V_right. V is the mean of three spatial orientations. Inputs
    are positive Wilson coefficients with the vertical scale already applied.
    """
    h, v = np.asarray(h, float), np.asarray(v, float)
    if len(h) < 2 or v.shape != (len(h)-1,) or not (np.all(h > 0) and np.all(v > 0)):
        raise ValueError('Need a connected positive open slab')
    if L < 2 or T < 2 or L % 2 or T % 2:
        raise ValueError('Need even periods L and T')
    shape = (T, L, L, L)
    t, x, y, z = np.indices(shape).reshape(4, -1)
    roots = np.exp(2j*np.pi*np.arange(L)/L)
    phase = np.exp(2j*np.pi*t/T)
    momenta = np.column_stack((phase, phase.conj(), roots[x], roots[y], roots[z]))
    G = _wall_curls(h, v, momenta).reshape(shape + (8, 8))
    spatial = np.fft.ifftn(G, axes=(0, 1, 2, 3)).real
    # Tr(Ta Tb)=δab/2, Cov(Fa)=10 G, δP=−ΣFa²/20. Two connected
    # contractions times 24 colors give 12 G² before orientation averages.
    squared = spatial**2
    plane = np.stack((squared.sum(axis=(1, 2, 3)),
                      (squared[:, ::2]-squared[:, 1::2]).sum(axis=(1, 2, 3))))
    average = np.kron(np.eye(2), [[1., 0., 0., 0.], [0., 1/3, 1/3, 1/3]])
    return (12*2/L**3) * (average @ plane @ average.T)
