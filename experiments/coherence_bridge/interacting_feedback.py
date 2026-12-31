"""Post-lock diagnostic of interior feedback in the conditional adiabatic model."""
from pathlib import Path
import json
import numpy as np
from interacting_clr import alignment, projector, R
from interacting_stats import BOXES, N, RHO, REPLICAS, SAMPLES, tangent, PARITY
from interacting_study import background, encode, filename

HERE = Path(__file__).resolve().parent


def transfer(k, t, parity):
    """j has K units and enters the gauge law through beta=B(K+j)."""
    assert t['min_alignment'] > 0 and np.min(k) > .08
    chi = np.array(t['chi_K'])
    gain = R(k)[:, None]*alignment(k)[0]
    J = np.array(t['tangent'])
    full = np.eye(len(k))
    basis = projector(N, parity)
    wall = basis[:, [0, (N+(parity == 1))//2]]
    M = basis.T @ J @ basis
    source = basis.T @ gain @ chi @ wall
    probe = wall.T @ basis
    # Exact static solution of the parity block. Verify against all 23 variables.
    dK = np.linalg.solve(-M, source)
    X_K = probe @ dK
    X_P = wall.T @ chi @ (wall+basis @ dK)
    direct = np.linalg.solve(-J, gain @ chi @ wall)
    direct_err = float(np.max(abs(basis @ dK-direct)))
    P_check = np.linalg.solve(full-chi @ np.diag(1./np.diag(gain @ chi-J)) @ gain, chi @ wall)
    direct_err = max(direct_err, float(np.max(abs(wall.T @ P_check-X_P))))
    # Track complex pairs and wall-to-wall matrix residues in the drift time unit.
    poles, vec = np.linalg.eig(M)
    left = np.linalg.solve(vec, source)
    res = np.einsum('ij,jk->jik', probe @ vec, left)
    test = .15+.2j
    rebuilt = (res/(test-poles)[:, None, None]).sum(axis=0)
    exact = probe @ np.linalg.solve(test*np.eye(len(M))-M, source)
    assert np.max(abs(rebuilt-exact)) < 1e-9 and direct_err < 1e-9
    complex_rows = [dict(real=float(z.real), imag=float(z.imag), residue=float(np.linalg.norm(a)),
                         cycles_per_efold=float(z.imag/(-2*np.pi*z.real)) if z.real < 0 else None)
                    for z, a in zip(poles, res) if z.imag > 1e-10]
    return dict(K_response=X_K.tolist(), P_response=X_P.tolist(),
                bare_P=(wall.T @ chi @ wall).tolist(), complex_pairs=complex_rows,
                max_real=float(poles.real.max()), eigenvector_condition=float(np.linalg.cond(vec)),
                direct_error=direct_err, resolvent_error=float(np.max(abs(rebuilt-exact))))


def reweight_check(observed, box, cells):
    """Check static source counts by reweighting the same data at opposite sources."""
    walls = observed[:, :, [0, N, N-1, 2*N-2]]
    counts = cells*np.array([10, 5, 10, 5])
    def shifted(i, amplitude):
        values = []
        for start in (0, 1):
            group = walls[start::2]
            centered = group-group.mean(axis=0)
            weights = np.exp(amplitude*counts[i]*centered[:, :, i])
            means = (centered*weights[:, :, None]).sum(axis=0)/weights.sum(axis=0)[:, None]
            values.append(means*len(group)/(len(group)-1))
        return np.mean(values, axis=(0, 1))
    eps = .0001
    direct = np.column_stack([(shifted(i, eps)-shifted(i, -eps))/(2*eps) for i in range(4)])
    measured = np.array(box['frozen']['planes']['all']['chi_beta_real'])[0]
    return float(abs(direct-measured).max())


def analyze(folder):
    k = background()
    summary = json.loads((folder/'summary.json').read_bytes())
    results = []
    for box, (L, T) in zip(summary['boxes'], BOXES, strict=True):
        observed = []
        for r in range(REPLICAS):
            with np.load(folder/filename(L, T, False, r)) as row:
                observed.append(row['plaq'][-SAMPLES:])
        observed = np.stack(observed)
        ids = np.arange(REPLICAS)
        samples = [box['frozen']['response']] + [
            tangent(observed, np.delete(ids, j), k, T*L**3//2) for j in ids]
        results.append(dict(L=L, T=T, reweight_error=reweight_check(observed, box, T*L**3//2),
                            channels={label:[transfer(k, a, sign) for a in samples]
                                      for label, sign in zip(PARITY, (1,-1))}))
    return results


if __name__ == '__main__':
    print(encode(analyze(HERE/'receipts/cb-003c')).decode(), end='')
