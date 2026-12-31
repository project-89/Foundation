"""CB-003D. Spatial Wilson sources on the fixed Gaussian control.
Infinite plane time, finite even transverse period, total momentum zero.
The real-time realization is conditional on the two-plane log generator
and symmetric one-plane source. No matching to the CLR clock is assumed.
"""
import numpy as np
from scipy.linalg import eigvalsh
from slab_spectrum import modes
from interacting_free import _wall_curls

AVG = np.array([[1., 0., 0., 0.], [0., 1/3, 1/3, 1/3]])
THETA = 2*np.pi*(np.arange(2048)+.5)/2048
LAGS = np.arange(3)


def _branches(z, lam, u, par):
    """One-wall curvature residues. First index is (layer mode, temporal sign)."""
    p, q, r = z
    f = z.sum()
    curl = np.array([q-r, r-p, p-q])*q.conjugate()
    # The constant layer mode has exactly zero mixed difference.
    # Its horizontal curl vanishes too when all spatial characters coincide.
    j = np.repeat(np.arange(int(p == q == r), len(lam)), 2)
    sign = np.tile([1, -1], len(j)//2)
    rad = np.sqrt(25+lam[j]-f.imag**2)
    e = np.arccosh((rad-sign*f.real)/2)
    w = z - (sign*rad+1j*f.imag)[:, None]/5
    h = u[0, j]
    d = np.where(j == 0, 0., h-u[1, j])
    Z = np.zeros((len(j), 4, 4), complex)
    Z[:, 0, 0] = h**2*np.vdot(curl, curl)
    Z[:, 0, 1:] = (h*d)[:, None]*curl
    Z[:, 1:, 0] = Z[:, 0, 1:].conj()
    mixed = np.eye(3)-.2 + (5/np.where(j == 0, 1., lam[j]))[:, None, None]*(
        w[:, :, None]*w[:, None, :].conj())
    Z[:, 1:, 1:] = d[:, None, None]**2*mixed
    return e, sign, par[j], Z/(4*rad*np.sinh(e))[:, None, None]


def _dense(h, v, z, e, sign, parity, Z):
    """Independent contact-inclusive inversion and frequency quadrature."""
    a = np.exp(1j*np.r_[0., .731, np.pi, THETA])
    phase = np.column_stack((a, a.conj(), np.broadcast_to(z, (len(a), 3))))
    g = _wall_curls(h, v, phase)
    # Reflection reverses the oriented vertical difference at the far wall.
    right = parity[:, None]*[1, -1, -1, -1]
    factors = np.column_stack((np.ones_like(right), right))
    both = np.tile(Z, (1, 2, 2))*factors[:, :, None]*factors[:, None, :]
    r = sign*np.exp(-e)
    kernel = (1-r**2)/(1-2*a[:3, None].real*r+r**2)
    check = np.einsum('ti,ijk->tjk', kernel, both)
    err = np.max(abs(check-g[:3]))/np.max(abs(g[:3]))
    gt = np.einsum('lt,tij->lij', np.cos(np.outer(LAGS, THETA)), g[3:])/len(THETA)
    # Wick before orientation averaging. DC uses Parseval over the whole line.
    squares = np.concatenate((abs(gt)**2, (abs(g[3:])**2).mean(axis=0, keepdims=True)))
    projection = np.kron(np.array([[1, 1], [1, -1]])/np.sqrt(2), AVG)
    return float(err), projection @ squares @ projection.T


def measure(h, v, L):
    h, v = np.asarray(h), np.asarray(v)
    if L not in (2, 4) or np.min(h) <= 0 or np.min(v) <= 0:
        raise ValueError('Expected positive even-volume control')
    np.testing.assert_allclose(h, h[::-1], atol=1e-13, rtol=0)
    np.testing.assert_allclose(v, v[::-1], atol=1e-13, rtol=0)
    grad = np.diff(np.eye(len(h)), axis=0)
    lam, u, par = modes(h, (grad.T*v) @ grad)
    assert abs(lam[0]) < 1e-9 and lam[1] > 0
    lam[0] = 0.
    dense = np.zeros((len(LAGS)+1, 4, 4))
    roots = np.exp(2j*np.pi*np.arange(L)/L)
    rows, errors = {}, []
    for idx in np.ndindex(L, L, L):
        z = roots[list(idx)]
        e, sign, parity, Z = _branches(z, lam, u, par)
        err, ref = _dense(h, v, z, e, sign, parity, Z)
        errors.append(err)
        dense += (12/L**3)*ref
        # Ordered pairs, including opposite temporal signs. The second
        # momentum is -k. Factor 2 from normalized same-parity wall sums.
        weights = (24/L**3)*(AVG @ (Z[:, None]*Z[None].conj()).real @ AVG.T)
        key = np.stack((np.multiply.outer(parity, parity), np.multiply.outer(sign, sign),
                        np.round(np.add.outer(e, e), 12)), axis=-1).reshape(-1, 3)
        for k, w in zip(key, weights.reshape(-1, 2, 2)):
            rows.setdefault(tuple(k), np.zeros((2, 2)))[:] += w
    pairs = [dict(parity=int(p), sign=int(s), omega=float(o), weight=w.tolist())
             for (p, s, o), w in sorted(rows.items()) if np.trace(w) > 0]
    return dict(L=L, dense=dense.tolist(), curl_errors=errors, pairs=pairs)


def _source_check(r, omega):
    """Finite-difference a vacuum/excited 2x2 log generator, O = sigma_x."""
    def element(t):
        a, b = np.cosh(t/2), np.sinh(t/2)
        U = np.array([[a, b], [b, a]])
        T = U @ np.array([[1., 0.], [0., r]]) @ U
        # Diagonalize before squaring, retaining the sign in the insertion.
        d, Q = np.linalg.eigh(T)
        return float(((Q*np.log(abs(d))) @ Q.T)[0, 1])
    delta = 1e-5
    num = (element(delta)-element(-delta))/(2*delta)
    return abs(num/(.5*omega*(1+r)/(1-r))-1)


def _channel(pairs, dense):
    om = np.array([x['omega'] for x in pairs])
    r = np.array([x['sign'] for x in pairs])*np.exp(-om)
    w = np.array([x['weight'] for x in pairs])
    f = (1+r)/(1-r)
    contracted = lambda x: np.einsum('i,ijk->jk', x, w)
    dc, moment = contracted(f), contracted(f/om**2)
    kinetic = np.linalg.inv(dc) @ moment @ np.linalg.inv(dc)
    tau = np.sqrt(eigvalsh(moment, dc))
    recon = np.stack([contracted(r**t) for t in LAGS]+[dc])
    scale = np.sqrt(np.outer(dc.diagonal(), dc.diagonal()))
    # PSD per grouped line, including nearly rank-one residues.
    psd = np.linalg.eigvalsh(w/scale)
    bare = contracted(2/om)
    negative = contracted(f*(r < 0))
    gap = float(om.min())
    return dict(lines=len(om), gap=gap, dc=dc.tolist(), bare_dc=bare.tolist(),
                negative_dc_fraction=(negative.diagonal()/dc.diagonal()).tolist(),
                moment=moment.tolist(), inverse_response_s2=kinetic.tolist(),
                time_scales=tau.tolist(), min_weight_scaled=float(psd.min()),
                min_dc_scaled=float(eigvalsh(dc/scale)[0]),
                min_kinetic=float(eigvalsh(kinetic)[0]),
                error_scaled=float(np.max(abs(recon-dense)/scale)),
                log_error=float(max(_source_check(a, b) for a, b in zip(r, om))),
                gap_times_slowest=float(gap*tau[-1]))


def summarize(raw):
    ref = np.array(raw['dense'])
    channels = {}
    for p, label, sl in ((1, 'mean', slice(0, 2)), (-1, 'difference', slice(2, 4))):
        pairs = [x for x in raw['pairs'] if x['parity'] == p]
        channels[label] = _channel(pairs, ref[:, sl, sl])
    curl = max(raw['curl_errors'])
    checks = dict(curl=curl < 1e-9,
                  dense=all(x['error_scaled'] < 1e-9 for x in channels.values()),
                  source=all(x['log_error'] < 1e-8 for x in channels.values()),
                  positive=all(x['min_weight_scaled'] > -1e-12 and
                               min(x['min_dc_scaled'], x['min_kinetic']) > 0
                               for x in channels.values()),
                  bound=all(x['gap_times_slowest'] <= 1+1e-10 for x in channels.values()))
    return dict(checks=checks, curl_error=curl, channels=channels)
