"""Post-seal independent Euler and capital audit. No simulator imports."""
import numpy as np
from scipy.special import iv


def _integrate(worlds, ticks):
    # Hold first, release second. The intervention precedes the first ledger row.
    n = len(worlds)
    b, seed, p, v = np.tile(np.array([
        [w["b"], w["seed"], w.get("p", w.get("pin")), w.get("v", w.get("speed"))]
        for w in worlds], dtype=float).T, 2)
    x = np.repeat([0., 7*np.pi/12], n)
    y = np.zeros_like(x)
    z = np.zeros_like(x)
    k = np.stack([np.full_like(x,2.2), seed, seed, np.full_like(x,2.2)])
    weights = np.stack([np.ones_like(b), .75*b, .25*b, np.full_like(b,4.)])
    samples = np.empty((2*n,49,8))
    lowest = np.inf
    for j in range(48*ticks+1):
        cx, sx = np.cos(x), np.sin(x)
        plus, minus = np.maximum(cx,0.), np.minimum(cx,0.)
        sy, sz = np.sin(y), np.sin(z)
        c = np.stack([plus**2, minus**2*sy, minus**2*sz, np.cos(y-z)])
        i0 = iv(0,k)
        log_i0 = np.log(i0)
        capital = (weights*(c*log_i0-k**2/6)).sum(axis=0) - .65*sx**2 - p*(1-np.cos(z))
        if not np.isfinite(capital).all() or not (k>0).all():
            raise ValueError("invalid capital or coupling in replay")
        if j:
            lowest = min(lowest,float((capital-previous).min()))
        previous = capital
        if j%ticks == 0:
            samples[:,j//ticks] = np.column_stack((x,y,z,k.T,capital))
        if j == 48*ticks:
            break

        # Every derivative uses the same pre-step state, including the bond rates.
        a, right, left, link = weights*log_i0
        exchange = link*np.sin(y-z)
        dx = -2*sx*(plus*a + minus*(right*sy+left*sz) + .65*cx)
        dy = minus**2*right*np.cos(y) - exchange
        dz = v*(minus**2*left*np.cos(z) + exchange - p*sz)
        dk = .5*(c*iv(1,k)/i0-k/3)
        x, y, z, k = x+dx/ticks, y+dy/ticks, z+dz/ticks, k+dk/ticks
    if lowest < -1e-8:
        raise ValueError(f"post-action capital decrease {lowest} at dt={1/ticks}")
    return samples.reshape(2,n,49,8), lowest


def verify(worlds, paths):
    """Check full trajectories. Step halving diagnoses sensitivity without reranking."""
    raw = np.stack([paths["hold"], paths["release"]])
    if raw.shape != (2,len(worlds),49,8) or not np.isfinite(raw).all():
        raise ValueError("invalid hold/release records")
    replay, low = _integrate(worlds,40)
    error = np.max(np.abs(replay-raw), axis=(0,1,2))
    if error.max()>1e-8 or np.min(np.diff(raw[...,7],axis=2)) < -1e-8:
        raise ValueError(f"trajectory, capital or ascent mismatch {error}")
    fine, fine_low = _integrate(worlds,80)
    advantage = replay[1,:,:,7]-replay[0,:,:,7]
    refined = fine[1,:,:,7]-fine[0,:,:,7]
    convergence = {}
    for t in (24,48):
        a, b = advantage[:,t], refined[:,t]
        convergence[str(t)] = dict(max_abs=float(np.max(np.abs(a-b))),
                                   sign_changes=int(np.count_nonzero(np.sign(a)!=np.sign(b))))
    return dict(worlds=len(worlds), max_abs_coordinates=float(error[:3].max()),
                max_abs_bonds=float(error[3:7].max()), max_abs_capital=float(error[7]),
                min_post_jump_increment=low, min_half_step_increment=fine_low,
                step_halving_advantage=convergence)
