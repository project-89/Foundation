"""CB-003C measurements. Replica is the unit of replication, sweep is not time."""
import numpy as np
from scipy.linalg import eigvalsh
from interacting_clr import response, update, discriminant
from interacting_free import free_planes
from slab_spectrum import V_SCALE

BOXES = ((2, 8), (2, 16), (4, 8))
REPLICAS = 8
BURN, SETTLE, SAMPLES, BATCH = 64, 64, 128, 8
ETA = .5
N = 12
RHO = V_SCALE*10**2
WALL = [0, N, N-1, 2*N-2]
PARITY = {'mean': np.hstack((np.eye(2), np.eye(2)))/2,
          'difference': np.hstack((np.eye(2), -np.eye(2)))/2}
E_CUT, FRACTION = .25, .10


def case_seed(box, live, rep):
    return 89030000 + BOXES.index(box)*100 + int(live)*10 + rep


def centered(a, ids):
    """Unbiased across identically initialized independent runs at each sample index."""
    pieces = []
    for start in (0, 1):
        group = a[ids[ids % 2 == start]]
        m = len(group)
        # Averaging squared residuals with denominator n_all gives equal group weight.
        pieces.append((group-group.mean(axis=0))*np.sqrt(len(ids)/(2*(m-1))))
    return np.concatenate(pieces)


def cov(a, ids):
    residual = centered(a, ids).reshape(-1, a.shape[-1])
    return residual.T @ residual/len(residual)


def correlator(a, ids):
    """C[t,i,j]=<O_i(t0+t) O_j(t0)>_c, with periodic t, all origins."""
    residual = centered(a, ids)
    f = np.fft.fft(residual, axis=2)
    power = np.einsum('rstj,rstk->tjk', f, f.conj())/np.prod(f.shape[:-1])
    return np.fft.ifft(power, axis=0).real


def kernel(T, energy):
    return np.cosh((T/2-2)*energy)/np.cosh(T/2*energy)


def ratio(c):
    return float(eigvalsh((c[2]+c[2].T)/2, c[0])[-1])


def screen(c):
    r = ratio(c)
    cutoff = kernel(len(c), E_CUT)
    # Conditional plug-in diagnostic only. Do not truncate a negative estimate to zero.
    return dict(lag2=r, slow_ceiling=r/cutoff, horizontal=float(c[2, 0, 0]/c[0, 0, 0]),
                vertical=float(c[2, 1, 1]/c[0, 1, 1]))


def projected(c, name):
    p = PARITY[name]
    return p @ c @ p.T


def describe_planes(planes, ids, L):
    result = {}
    for i, key in enumerate(('all', 'zero', 'pi')):
        c = correlator(planes[:, :, i], ids)
        # Sources coupled to the sum of loops over all cells on each plane.
        factors = np.tile([10., 5.] if i == 0 else [1., 3.], 2)*L**3/2
        susceptibility = np.fft.fft(c, axis=0)*factors
        channel = dict(connected=c.tolist(), chi_beta_real=susceptibility.real.tolist(),
                       chi_beta_imag=susceptibility.imag.tolist())
        if i:
            channel.update({name:screen(projected(c, name)) for name in PARITY})
        result[key] = channel
    return result


def tangent(a, ids, k, cells):
    p = np.mean([a[ids[ids%2 == start]].mean(axis=(0, 1)) for start in (0, 1)], axis=0)
    return response(k, p, cov(a, ids), cells, RHO)


def subcheck(planes, means, ids, k, cells, live):
    c = correlator(planes[:, :, 1], ids)
    result = dict(odd=ratio(projected(c, 'difference')), even=ratio(projected(c, 'mean')))
    if not live:
        t = tangent(means, ids, k, cells)
        for name in PARITY:
            z = t[name]
            poles = np.array(z['poles'])
            result[name] = dict(disc=z['discriminant'], trace=z['trace'],
                                max_growth=float(poles[:, 0].max()),
                                max_frequency=float(abs(poles[:, 1]).max()),
                                z_over_v=z['z_over_v'])
    return result


def splits(means, ks):
    """Cold vs disordered, and early vs late half of each production stream."""
    checks = {}
    for key, data in [('loop', means), ('K', ks)]:
        a = data[:, :, WALL]
        m = a.shape[1]//2
        by_start = [a[j::2] for j in (0, 1)]
        gap = by_start[0].mean(axis=(0, 1))-by_start[1].mean(axis=(0, 1))
        drifts = [x[:, :m].mean(axis=(0, 1))-x[:, -m:].mean(axis=(0, 1)) for x in by_start]
        checks[key] = dict(start_gap=gap.tolist(), first_minus_last=np.array(drifts).tolist(),
                           max_abs=abs(np.vstack([gap, *drifts])).reshape(-1, 2).max(axis=0).tolist())
    checks['pass'] = bool(np.all(np.array(checks['loop']['max_abs']) < [.02, .001]) and
                          np.all(np.array(checks['K']['max_abs']) < [.05, .01]))
    return checks


def describe_arm(files, k, L, T, live):
    ids = np.arange(REPLICAS)
    loops, walls, histories, replay = [], [], [], []
    for rep, path in enumerate(files):
        with np.load(path, allow_pickle=False) as row:
            p, ks, obs, key = (row[x] for x in ('plaq', 'couplings', 'planes', 'case'))
        assert key.tolist() == [L, T, int(live), rep, case_seed((L, T), live, rep)]
        assert p.shape == (BURN+SETTLE+SAMPLES, 2*N-1)
        assert ks.shape == ((SETTLE+SAMPLES)//BATCH+1, 2*N-1)
        assert obs.shape == (SAMPLES, 3, T, 2*N-1)
        assert all(np.isfinite(a).all() for a in (p, ks, obs))
        assert np.array_equal(ks[0], k)
        assert np.allclose(obs[:, 0].mean(axis=1), p[-SAMPLES:], rtol=0., atol=1e-14)
        state = k
        for i, block in enumerate(p[BURN:].reshape(-1, BATCH, len(k))):
            if live:
                state = update(state, block.mean(axis=0), ETA)
            replay.append(float(abs(state-ks[i+1]).max()))
        histories.append(ks)
        loops.append(p[-SAMPLES:])
        walls.append(obs[:, :, :, WALL])
    means = np.array(loops)
    khist = np.array(histories)
    planes = np.array(walls)
    cells = T*L**3//2
    spectra = describe_planes(planes, ids, L)
    diagnostics = splits(means, khist[:, SETTLE//BATCH:-1])
    checks = [subcheck(planes, means, np.delete(ids, j), k, cells, live) for j in ids]
    for start in (0, 1):
        # Use replica labels from the same initialization as a separate stress test.
        sub = planes[start::2, :, 1]
        r = sub-sub.mean(axis=0)
        c = np.stack([np.einsum('rsti,rstj->ij', np.roll(r, -dt, axis=2), r)
                      for dt in range(T)]) / ((len(sub)-1)*SAMPLES*T)
        diagnostics[['cold', 'disordered'][start]+'_odd'] = ratio(projected(c, 'difference'))
    values = [spectra['zero']['difference']['lag2'], *(s['odd'] for s in checks),
              diagnostics['cold_odd'], diagnostics['disordered_odd']]
    edge = FRACTION*kernel(T, E_CUT)
    flag = 'below' if max(values) < edge else 'above' if min(values) > edge else 'mixed'
    delta = abs(np.diff(khist, axis=1))
    arm = dict(live=live, diagnostics=diagnostics, planes=spectra, leave_one_out=checks,
               min_k=float(khist.min()), replay_error=max(replay),
               max_step=[float(delta[:, :, :N].max()), float(delta[:, :, N:].max())],
               final_wall_K=khist[:, -1, WALL].tolist(), screen_range=[min(values), max(values)],
               screen=flag, threshold=edge)
    if not live:
        t = tangent(means, ids, k, cells)
        # Independent check of static normalization, summing over time before vs after projection.
        direct = cov(means, ids)[np.ix_(WALL, WALL)]*np.array([10, 5, 10, 5])*cells
        matrix = np.array(spectra['all']['chi_beta_real'])[0]
        arm['static_error'] = float(abs(direct-matrix).max())
        arm['response'] = t
    return arm


def controls():
    witness = np.array([[289/288, -1/24], [-1/24, 1.]])
    m = np.array([[1., 1/12], [0., 1.]]) @ witness - 2*np.eye(2)
    cases = []
    for T in (8, 16):
        for f in (0., .2):
            def line(e):
                return np.cosh((T/2-np.arange(T))*e)/np.cosh(T/2*e)
            c = line(3.)[:, None, None]*np.eye(2)
            c[:, 1, 1] += f*(line(.2)-line(3.))
            cases.append(dict(T=T, fraction=f, lag2=ratio(c),
                              recovered=bool(ratio(c) >= FRACTION*kernel(T, E_CUT))))
    return dict(witness=discriminant(m), unmixed=discriminant(witness-2*np.eye(2)), cases=cases)


def summarize_box(files, k, L, T):
    frozen = describe_arm(files[0], k, L, T, False)
    live = describe_arm(files[1], k, L, T, True)
    gaussian = free_planes(k[:N], RHO*k[N:], L, T)
    free = {p:{name:screen(projected(c, name)) for name in PARITY}
            for p, c in zip(('zero', 'pi'), gaussian)}
    return dict(L=L, T=T, frozen=frozen, living=live, free=free,
                free_planes=gaussian.tolist())
