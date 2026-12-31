"""Post-lock CB-003F diagnostic. Which variations have negative curvature?

Keep a fixed profile for every split. Wall coordinates mean the two outer
horizontal couplings. All other coordinates, including vertical edges,
are in the complementary block. No new gauge simulations or fitted K.
"""
import json
from pathlib import Path

import numpy as np

from interacting_clr import alignment
from thickness import covariance, mirror, weights

OUT = Path(__file__).resolve().parent/'receipts/cb-003f'


def investigate(row):
    n, l, t = (row[j] for j in ('N', 'L', 'T'))
    arm = row.get('arm', 'control')
    f = row['fixed']
    k, h = np.array(f['K']), np.array(f['H'])
    source = weights(n)[:, None]*alignment(k)[0]
    ids = np.arange(8)
    q = []
    for i in ids:
        with np.load(OUT/f'N{n}-L{l}-T{t}-{arm}-{i}.npz', allow_pickle=False) as a:
            np.testing.assert_array_equal(a['K'][0], k)
            q.append(a['plaq'][128:] @ source.T)
    q = np.stack(q)
    rev = mirror(n)
    wall = [0, n-1]
    other = np.delete(np.arange(2*n-1), wall)
    even, odd = np.array([[1, 1], [1, -1]])/np.sqrt(2)

    def curvature(group=ids, values=q, reflect=True):
        s = (l**3*t//2)*covariance(values, group)
        if reflect:
            s = (s+s[np.ix_(rev, rev)])/2
        return np.diag(h)-s

    def blocks(d):
        a = d[np.ix_(wall, wall)]
        c = d[np.ix_(wall, other)]
        g = d[np.ix_(other, other)]
        floor = np.linalg.eigvalsh(g)[0]
        if floor <= 0:
            raise ValueError('No unique minimum over the complementary block')
        response = -np.linalg.solve(g, c.T)
        e = a + c @ response
        # Verify the reduction by evaluating the full quadratic forms.
        lift = np.zeros((len(k), 2))
        lift[wall] = np.eye(2)
        lift[other] = response
        np.testing.assert_allclose(lift.T @ d @ lift, e, rtol=0, atol=1e-11)
        return dict(single_min=float(np.diag(a).min()),
                    pair_min=float(np.linalg.eigvalsh(a)[0]),
                    rest_min=float(floor), full_min=float(np.linalg.eigvalsh(d)[0]),
                    even_pair_curvature=float(even @ a @ even),
                    even_relaxed=float(even @ e @ even), odd_relaxed=float(odd @ e @ odd))

    d = curvature()
    np.testing.assert_allclose(d, np.diag(h)-f['S'], rtol=0, atol=1e-10)
    center = blocks(d)
    np.testing.assert_allclose(center['full_min'], f['stiffness_min'], rtol=0, atol=1e-10)
    splits = {'ordered': curvature(ids[::2]), 'disordered': curvature(ids[1::2]),
              'early': curvature(values=q[:, :128]), 'late': curvature(values=q[:, 128:]),
              'unreflected': curvature(reflect=False)}
    splits.update({f'omit_{i}': curvature(np.delete(ids, i)) for i in ids})
    held = []
    for g in (0, 1):
        train = ids%4//2 == g
        u = np.linalg.eigh(curvature(ids[train]))[1][:, 0]
        test = curvature(ids[~train])
        held.append(float(u @ test @ u))
    # At a symmetric profile the two walls have the same bare curvature.
    # Their averaged raw alignment is the score for a joint displacement
    # divided by 2*B_wall, before multiplication by the cell count.
    align = q[:, :, wall].mean(axis=(1, 2))/weights(n)[0]
    np.testing.assert_allclose(align.mean(), f['wall_alignment'], atol=1e-12, rtol=0)
    return dict(N=n, L=l, T=t, arm=arm, outer_K=float(k[0]), center=center,
                raw_wall_alignment_by_chain=align.tolist(),
                even_wall_ratio=float(1-center['even_pair_curvature']/h[0]) if h[0] > 0 else None,
                other_bare_min=float(h[other].min()),
                splits={label: blocks(x) for label, x in splits.items()},
                held_out_full=held)


if __name__ == '__main__':
    locked = json.loads((OUT/'summary.json').read_bytes())
    rows = [investigate(x) for x in locked['boxes']+locked['transient'] if 'fixed' in x]
    print(json.dumps(rows, sort_keys=True, indent=2, allow_nan=False))
