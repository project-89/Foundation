"""CB-003B. SU(5) wall CliffordCLR tangent and causal plaquette response."""
import mpmath as mp
import numpy as np


def _response(K, digits):
    """Differentiate the LP073b SU(5) determinant sum twice in beta = 5 K."""
    with mp.workdps(digits):
        beta = 5 * mp.mpf(K)
        # M_ij = I_{i-j+q}(beta). The q and -q matrices are transposes.
        q_max = 34
        bessel = [mp.besseli(n, beta) for n in range(q_max + 4 + 2 + 1)]

        def matrix(q):
            return mp.matrix([[bessel[abs(i-j+q)] for j in range(5)] for i in range(5)])

        def trace(m):
            return mp.fsum(m[i, i] for i in range(5))

        Z = dZ = ddZ = mp.mpf(0)
        for q in range(q_max + 1):
            M = matrix(q)
            dM = (matrix(q-1) + matrix(q+1)) / 2
            ddM = (matrix(q-2) + 2*M + matrix(q+2)) / 4
            # Jacobi's formula for the first and second log derivatives.
            inv = M**-1
            A = inv * dM
            slope = trace(A)
            curvature = trace(inv * ddM - A * A)
            term = (1 if q == 0 else 2) * mp.det(M)
            Z += term
            dZ += term * slope
            ddZ += term * (curvature + slope**2)
            if q > 1 and abs(term) < mp.mpf(10)**(9-digits) * Z:
                break

        # R = (log Z)'/5. The factor 5 from d beta/dK cancels in dR/dK.
        return dZ/Z/5, ddZ/Z - (dZ/Z)**2


def wall_tangent(profile):
    """Use LP073b's mirror average to compare a living wall to its matched equilibrium."""
    def wall_mean(name):
        values = profile[name]
        return (float(values[0]) + float(values[-1])) / 2

    K = wall_mean("Kh_final_by_s")
    if K <= 0:
        raise ValueError("The positive wall tangent requires a surviving wall")
    P4 = max(0., wall_mean("P4D_by_s_final"))
    P5 = max(0., wall_mean("P5D_by_s_final"))
    coarse = _response(K, 35)
    with mp.workdps(55):
        R, dR = _response(K, 55)
        error = max(abs(R-coarse[0]), abs(dR-coarse[1]))
        # One live vertical neighbor gives r=6 and twelve horizontal staples
        # plus one vertical. Orientation 234 contributes 1/10 of the P4 mean.
        c_star = mp.mpf(K)/(3*R)
        g = mp.mpf(1)/3 - c_star*dR
        return dict(K=K, R=float(R), dR_dK=float(dR), c_star=float(c_star),
                    c_archive=(12*P4+P5)/13, g=float(g), w=12/(13*10),
                    precision_error=float(error))


def filter_gain(omega, t, eta, tangent):
    """Retarded delta K(t) from rest for each unit sin(omega*t) plaquette drive."""
    omega = np.asarray(omega, dtype=float)
    if t <= 0 or eta == 0:
        return np.zeros_like(omega)
    # Integrate exp[-eta*g*(t-u)] exp(i*omega*u) from u=0 to t.
    z = (eta*tangent["g"] + 1j*omega) * t
    # Keep the leading imaginary term -omega*t/2 even at very short times.
    small = np.abs(z) < 1e-4
    ratio = np.divide(-np.expm1(-z), z, out=np.empty_like(z), where=~small)
    u = z[small]
    ratio[small] = 1 - u/2 + u**2/6 - u**3/24 + u**4/120
    return eta*tangent["w"]*tangent["R"]*t * (np.exp(1j*omega*t)*ratio).imag
