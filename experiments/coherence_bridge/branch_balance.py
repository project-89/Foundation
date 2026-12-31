"""CB-003H. Reweight matched fixed-K controls and solve the interior at each x."""
import numpy as np
from scipy.optimize import brentq

from interacting_clr import R, alignment
from thickness import active, weights, mirror
from wall_load import reduce_block, BOX, W, I, V

N = BOX[0]
B = weights(N)
REV = mirror(N)
A, DEG = alignment(np.ones(len(B)))
GRID = np.arange(8650, 9651, 25)/10000.
STEP = .0025
PUSH = .0125
REPS, BURN, KEEP = 16, 192, 1536


class BalanceError(Exception):
    """No usable branch on the declared domain."""


class Ensemble:
    def __init__(self, base, loops):
        self.base = base
        self.q = loops.reshape(-1, len(B)) @ (B[:, None]*A).T
        self.origin = self.q.mean(axis=0)
        self.centered = self.q - self.origin

    def evaluate(self, k):
        if not active(k):
            raise BalanceError('inactive profile')
        # Exact density ratio on the *fixed* graph, up to normalization.
        z = V*(self.centered @ (k-self.base))
        w = np.exp(z-z.max())
        if hasattr(self, 'prior'):
            w *= self.prior
        w /= w.sum()
        mean = w @ self.centered + self.origin
        f = (mean+mean[REV])/2
        # Reflect the ensemble including its second moments, without
        # treating the mirror image as an independent observation.
        center = self.q-f
        s = V*((center.T*w) @ center)
        s = (s+s[np.ix_(REV, REV)])/2
        h = 2*B*(R(k)-k*R(k, 1))/(DEG*R(k)**2)
        d = np.diag(h)-s
        res = f/B-2*k/(DEG*R(k))
        return res, d, h, s, float(1/(len(w)*(w @ w)))

    def solve(self, x, initial=None):
        k = (self.base if initial is None else initial).copy()
        k[W] = x
        for iteration in range(14):
            r, d, h, s, overlap = self.evaluate(k)
            g = d[np.ix_(I, I)]
            if np.linalg.eigvalsh(g)[0] <= 0:
                raise BalanceError('nonpositive interior')
            if abs(r[I]).max() < 1e-12:
                break
            k[I] += np.linalg.solve(g, (B*r)[I])
            k = (k+k[REV])/2
        else:
            raise BalanceError('interior did not converge')
        if h.min() <= 0 or overlap < .4:
            raise BalanceError('bare stiffness or overlap gate')
        part = reduce_block(d)
        tangent = np.ones(len(B))
        tangent[I] = -np.linalg.solve(g, d[np.ix_(I, W)].sum(axis=1))
        np.testing.assert_allclose((d @ tangent)[I], 0., atol=1e-9)
        np.testing.assert_allclose((d @ tangent)[W], part['even'], atol=1e-9)
        b = np.linalg.eigvalsh(s/np.sqrt(np.outer(h, h)))[-1]
        return dict(x=float(x), K=k.tolist(), j=-float(r[W].mean()), iterations=iteration,
                    tangent=tangent.tolist(), overlap=overlap, b=float(b), **part,
                    min_D=float(np.linalg.eigvalsh(d)[0]), max_interior=float(abs(r[I]).max()))

    def trace(self, grid):
        rows = []
        k = self.base.copy()
        for x in grid:
            if rows:
                last = rows[-1]
                k = np.array(last['K']) + (x-last['x'])*np.array(last['tangent'])
            rows.append(self.solve(x, k))
        return rows


def turn(curve, rows):
    # Select a simple ordered change of sign, with stable transverse directions.
    neg = [i for i, r in enumerate(rows) if r['even'] < 0]
    if not neg or len(neg) == len(rows) or neg != list(range(len(neg))):
        raise BalanceError('no unique grid turn')
    a, b = rows[len(neg)-1:len(neg)+1]
    root = brentq(lambda x: curve.solve(x)['even'], a['x'], b['x'], xtol=1e-10)
    return curve.solve(root)


def design(curve, minimum):
    """Use only the training ensemble. No release parameters use the check bank."""
    if not .875 < minimum['x'] < .94:
        raise BalanceError('turn outside design range')
    lo, hi = .8725, .955
    floor = minimum['j']
    ceiling = min(curve.solve(t)['j'] for t in (lo, hi))
    if not floor < ceiling:
        raise BalanceError('no overlapping source levels')
    j = floor+.75*(ceiling-floor)
    fn = lambda x: curve.solve(x)['j']-j
    centers = [brentq(fn, lo, minimum['x'], xtol=1e-10),
               brentq(fn, minimum['x'], hi, xtol=1e-10)]
    if min(abs(x-minimum['x']) for x in centers) <= PUSH:
        raise BalanceError('push would straddle turn')
    plan = []
    for side, c in zip(('left', 'right'), centers):
        for label, dx in zip(('minus','center','plus'), (-PUSH, 0., PUSH)):
            r = curve.solve(c+dx)
            plan.append(dict(arm=side+'_'+label, K=r['K'], x=r['x'], j=j,
                             required=r['j'], even=r['even'], odd=r['odd']))
    for index in (1,4):
        r = plan[index].copy()
        r.update(arm=r['arm'].replace('center', 'zero'), j=0.)
        plan.append(r)
    return plan


def train(base, loops):
    curve = Ensemble(base, loops)
    rows, minimum = [], None
    try:
        rows = curve.trace(GRID)
        minimum = turn(curve, rows)
        plan = design(curve, minimum)
        return dict(grid=rows, minimum=minimum, plan=plan)
    except BalanceError as exc:
        return dict(grid=rows, minimum=minimum, plan=[], failure=str(exc))


def scale(values):
    """Balanced delete-one-chain spread, with two equal initialization strata."""
    x = np.asarray(values)
    part = [x[i::2] for i in (0,1)]
    return np.sqrt(sum((len(g)-1)/len(g)*np.sum((g-g.mean(axis=0))**2, axis=0) for g in part))


def variants(base, loops, grid):
    """Rebalance every split, including each deletion. Keep link starts equally weighted."""
    res = {}
    for i in range(2):
        res[f'start{i}'] = Ensemble(base, loops[i::2]).trace(grid)
        res[f'half{i}'] = Ensemble(base, np.split(loops, 2, axis=1)[i]).trace(grid)
    for i in range(REPS):
        rest = np.delete(loops, i, axis=0)
        # Restore equal weight to the two starts before tilting.
        ens = Ensemble(base, rest)
        ids = np.delete(np.arange(REPS), i)
        ens.prior = np.repeat(np.where(ids%2 == i%2, (REPS//2)/(REPS//2-1), 1.), KEEP)
        res[f'omit{i}'] = ens.trace(grid)
    return res


def limits(full, variants_, field):
    center = np.array([r[field] for r in full])
    vals = np.array([[r[field] for r in rows] for rows in variants_.values()])
    spread = scale(vals[-REPS:])
    return np.c_[np.minimum(center-2*spread, vals.min(axis=0)),
                 np.maximum(center+2*spread, vals.max(axis=0))]


def compare(base, loops, training):
    """Blind test of the training slopes with independently solved load changes."""
    bank = Ensemble(base, loops)
    result = {}
    try:
        rows = bank.trace(GRID)
        result['grid'] = rows
        result['minimum'] = turn(bank, rows)
        if not training['plan']:
            return dict(result, failure='no training pair')
        plan = training['plan'][:6]
        check = [bank.solve(p['x']) for p in plan]
        result['positions'] = check
        for c, p in zip(check, plan):
            # Check the *actual* K to be released as well as the independent fit.
            k = np.array(p['K'])
            r, d, h, _, fraction = bank.evaluate(k)
            r[W] += p['j']
            c.update(at_release=dict(wall_drive=float(r[W].mean()),
                     interior_residual=float(abs(r[I]).max()),
                     interior_distance=float(np.linalg.norm((np.array(c['K'])-k)[I])),
                     overlap=fraction, **reduce_block(d)))
        a = training['grid']
        pred = STEP*np.array([u['even']+v['even'] for u,v in zip(a,a[1:])])/20
        diff = np.diff([r['j'] for r in rows])
        change = np.diff(np.array([r['K'] for r in a])[:, I], axis=0)
        offset = (np.array([r['K'] for r in rows])-np.array([r['K'] for r in a]))[:, I]
        error = abs(diff-pred)
        ratio = np.linalg.norm(np.diff(offset,axis=0), axis=1)/np.linalg.norm(change,axis=1)
        result.update(predicted=pred.tolist(), measured=diff.tolist(), error=error.tolist(),
                      relative_step_error=ratio.tolist(),
                      interior_offset=np.linalg.norm(offset,axis=1).tolist(),
                      consistent=bool(error.max() < .00004 and ratio.max() < .30))
        # The release coordinates come exclusively from the training bank.
        # For the independent check resolve the interior at the same wall x.
        grid = np.r_[GRID, [p['x'] for p in plan]]
        trials = variants(base, loops, grid)
        for field in ('even','odd','b','j'):
            band = limits(rows+check, trials, field)
            for r, bounds in zip(rows+check, band):
                r[field+'_range'] = bounds.tolist()
        result['split_minima'] = {name:min(v[:len(GRID)],key=lambda z:z['j'])['x']
                                  for name, v in trials.items()}
        return result
    except BalanceError as exc:
        return dict(result, failure=str(exc))
