"""The seed in motion: three phase units with the cyclic rotated pull, simulated (pure mathematics; no organism).

Part J of the circulation number check. Its expectations (expectations.md, part J) were written before this script.
Lean (SpineCirculation) proves that the thermal density of the settling medium is at rest under the flow with a
rotated pull added. It does not prove that a medium started elsewhere falls to that density. This script tests that
by simulation, and reads the current the rotation drives.

  flow:    d phi = (d + c J d) dt + sqrt(2 T) dW,  d = -grad E,  J the cyclic table (Lean cyclicTable)
  energy:  E = -(k01 cos(phi0 - phi1) + k12 cos(phi1 - phi2) + k02 cos(phi0 - phi2))
  scheme:  stochastic Heun (predictor and corrector share one noise draw)
usage: python3 seed_sim.py"""
import numpy as np

K01, K12, K02 = 1.0, 1.3, 0.7
T = 0.5
STEP = 0.005
CHAINS = 4000
GROUPS = 20
BURN, READ = 30.0, 200.0
STRENGTHS = (0.0, 1.0, 3.0, -1.0)
START = (0.0, 2.5, -2.0)
SEED = 20261112
LAGS = (1, 2, 10, 40)
ENERGY_TIMES = (0.5, 1.0, 2.0, 4.0, 8.0, 16.0)
GRID = 720
PAIRS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
BOND = ("0-1", "1-2", "0-2")


def pulls(sx, sy, sz):
    """The pull d = -grad E on each unit, from the sines of the three phase differences."""
    return -(K01 * sx + K02 * sz), K01 * sx - K12 * sy, K12 * sy + K02 * sz


def gibbs():
    """Thermal averages by quadrature over the two phase differences x = phi0 - phi1, y = phi1 - phi2."""
    u = np.arange(GRID) * (2.0 * np.pi / GRID)
    x, y = np.meshgrid(u, u, indexing="ij")
    cs = np.stack([np.cos(x), np.cos(y), np.cos(x + y)])
    e = -(K01 * cs[0] + K12 * cs[1] + K02 * cs[2])
    w = np.exp(-(e - e.min()) / T)
    w /= w.sum()
    mean = (cs * w).sum(axis=(1, 2))
    cov = np.einsum("aij,bij,ij->ab", cs, cs, w) - np.outer(mean, mean)
    d0, d1, d2 = pulls(np.sin(x), np.sin(y), np.sin(x + y))
    return {
        "mean": mean, "cov": cov, "energy": float((e * w).sum()),
        "dsq": float(((d0 ** 2 + d1 ** 2 + d2 ** 2) * w).sum()),
        "dsq_parts": float(2.0 * T * (K01 * mean[0] + K12 * mean[1] + K02 * mean[2])),
        "slope": float(-6.0 * (np.sin(x) * cs[1] * d0 * w).sum()),
        "slope_closed": float(6.0 * T * (cs[0] * cs[1] * w).sum()),
    }


def simulate():
    """Run every strength at once. Returns per-chain sums over the reading window, and the early energies."""
    rng = np.random.default_rng(SEED)
    c = np.array(STRENGTHS)[:, None]
    phi = np.tile(np.array(START), (len(STRENGTHS), CHAINS, 1))
    n_burn, n_read = round(BURN / STEP), round(READ / STEP)
    amp = np.sqrt(2.0 * T * STEP)
    energy_at = {round(t / STEP): t for t in ENERGY_TIMES}
    shape = phi.shape[:2]
    s_cos, s_prod = np.zeros((3,) + shape), np.zeros((6,) + shape)
    s_dsq, s_lag = np.zeros(shape), np.zeros((len(LAGS),) + shape)
    ring = max(LAGS) + 1
    fb, gb = np.zeros((ring,) + shape), np.zeros((ring,) + shape)
    early = {}
    for n in range(n_burn + n_read):
        x = phi[..., 0] - phi[..., 1]
        y = phi[..., 1] - phi[..., 2]
        sx, sy, sz = np.sin(x), np.sin(y), np.sin(x + y)
        d0, d1, d2 = pulls(sx, sy, sz)
        if n in energy_at or n >= n_burn:
            cs = (np.cos(x), np.cos(y), np.cos(x + y))
        if n in energy_at:
            e = -(K01 * cs[0] + K12 * cs[1] + K02 * cs[2])
            early[energy_at[n]] = (e.mean(axis=1), e.std(axis=1, ddof=1) / np.sqrt(CHAINS))
        if n >= n_burn:
            r = n - n_burn
            for k in range(3):
                s_cos[k] += cs[k]
            for k, (a, b) in enumerate(PAIRS):
                s_prod[k] += cs[a] * cs[b]
            s_dsq += d0 * d0 + d1 * d1 + d2 * d2
            for k, lag in enumerate(LAGS):
                if r >= lag:
                    old = (r - lag) % ring
                    s_lag[k] += fb[old] * sy - gb[old] * sx
            fb[r % ring], gb[r % ring] = sx, sy
        a = np.stack([d0 + c * (d1 - d2), d1 + c * (d2 - d0), d2 + c * (d0 - d1)], axis=-1)
        noise = amp * rng.standard_normal(phi.shape)
        pred = phi + STEP * a + noise
        px = pred[..., 0] - pred[..., 1]
        py = pred[..., 1] - pred[..., 2]
        q0, q1, q2 = pulls(np.sin(px), np.sin(py), np.sin(px + py))
        b = np.stack([q0 + c * (q1 - q2), q1 + c * (q2 - q0), q2 + c * (q0 - q1)], axis=-1)
        phi = phi + 0.5 * STEP * (a + b) + noise
    return {"cos": s_cos, "prod": s_prod, "dsq": s_dsq, "lag": s_lag, "n_read": n_read, "early": early}


def groups(per):
    """Per-chain averages (last axis) to the average over all chains and the averages of the 20 groups."""
    return per.mean(axis=-1), per.reshape(per.shape[:-1] + (GROUPS, -1)).mean(axis=-1)


def err(by_group):
    """Standard error of a quantity from its values on the 20 groups of chains."""
    return by_group.std(axis=-1, ddof=1) / np.sqrt(GROUPS)


def verdict(ok):
    return "HOLDS" if ok else "MISSES"


def main():
    g = gibbs()
    s = simulate()
    n = s["n_read"]
    names = [f"c = {c:+.0f}" for c in STRENGTHS]
    print("J. THE SEED IN MOTION: three units, the cyclic rotated pull, simulated")
    print(f"   bonds {K01}, {K12}, {K02}; T = {T}; step {STEP}; {CHAINS} chains from {START}; {BURN:.0f} time units"
          f" discarded, {READ:.0f} read; seed {SEED}")
    cos_all, cos_grp = groups(s["cos"] / n)
    print("J1. means of the bond cosines (simulated, standard error from 20 groups of chains, Gibbs, difference)")
    worst = 0.0
    for i, name in enumerate(names):
        for k in range(3):
            diff = cos_all[k, i] - g["mean"][k]
            worst = max(worst, abs(diff))
            print(f"      {name}  bond {BOND[k]}: {cos_all[k, i]:.5f} +- {err(cos_grp[k, i]):.5f}   Gibbs"
                  f" {g['mean'][k]:.5f}   difference {diff:+.5f}")
    print(f"    largest difference {worst:.5f} against 0.005: {verdict(worst <= 0.005)}")
    prod_all, prod_grp = groups(s["prod"] / n)
    print("J2. covariances of the bond cosines (simulated, standard error, Gibbs, difference)")
    worst = 0.0
    for i, name in enumerate(names):
        for k, (a, b) in enumerate(PAIRS):
            val = prod_all[k, i] - cos_all[a, i] * cos_all[b, i]
            by_group = prod_grp[k, i] - cos_grp[a, i] * cos_grp[b, i]
            diff = val - g["cov"][a, b]
            worst = max(worst, abs(diff))
            print(f"      {name}  bonds {BOND[a]}, {BOND[b]}: {val:.5f} +- {err(by_group):.5f}   Gibbs"
                  f" {g['cov'][a, b]:.5f}   difference {diff:+.5f}")
    print(f"    largest difference {worst:.5f} against 0.005: {verdict(worst <= 0.005)}")
    counts = np.array([n - lag for lag in LAGS], dtype=float)[:, None, None]
    lag_all, lag_grp = groups(s["lag"] / counts)
    print("J3. the order of two readings: D(lag) = <f(t) g(t + lag)> - <g(t) f(t + lag)>,"
          " f = sin(phi0 - phi1), g = sin(phi1 - phi2)")
    print(f"    slope at lag zero for c = 1, by quadrature: S = {g['slope']:.6f}"
          f"   (the same by parts, 6 T <cos cos>: {g['slope_closed']:.6f})")
    worst = 0.0
    for k, lag in enumerate(LAGS):
        worst = max(worst, abs(lag_all[k, 0]))
        print(f"      (a) control c = 0, lag {lag * STEP:.3f}: D = {lag_all[k, 0]:+.6f} +-"
              f" {err(lag_grp[k, 0]):.6f}")
    print(f"    (a) largest |D| in the control {worst:.6f} against 0.002: {verdict(worst <= 0.002)}")
    ok_b = True
    for i, c in enumerate(STRENGTHS):
        if c == 0.0:
            continue
        ratios = [lag_all[k, i] / (lag * STEP * c * g["slope"]) for k, lag in enumerate(LAGS)]
        ok_b = ok_b and abs(ratios[1] - 1.0) <= 0.10
        print(f"      (b) {names[i]}: D(0.01) = {lag_all[1, i]:+.6f} +- {err(lag_grp[1, i]):.6f}   0.01 S = "
              f"{0.01 * c * g['slope']:+.6f}   ratio {ratios[1]:.4f};  D / (lag S) at lags 0.005, 0.01, 0.05, 0.2: "
              + ", ".join(f"{r:.4f}" for r in ratios))
    print(f"    (b) D(0.01) within 10 percent of 0.01 S at c = 1, 3, -1: {verdict(ok_b)}")
    plus, minus = lag_all[1, STRENGTHS.index(1.0)], lag_all[1, STRENGTHS.index(-1.0)]
    gap = abs(plus + minus) / abs(plus)
    print(f"    (c) handedness: D(0.01) at c = +1 {plus:+.6f}, at c = -1 {minus:+.6f}; relative gap {gap:.4f} against"
          f" 0.05: {verdict(gap <= 0.05)}")
    rel = abs(g["dsq"] - g["dsq_parts"]) / g["dsq"]
    print("J4. the price")
    print(f"    <|d|^2> by quadrature {g['dsq']:.8f}; 2 T (sum of k <cos>) {g['dsq_parts']:.8f}; relative gap"
          f" {rel:.1e} against 1e-06: {verdict(rel <= 1e-6)}")
    dsq_all, dsq_grp = groups(s["dsq"] / n)
    worst = 0.0
    for i, name in enumerate(names):
        gap = dsq_all[i] / g["dsq"] - 1.0
        worst = max(worst, abs(gap))
        print(f"      {name}: simulated <|d|^2> = {dsq_all[i]:.5f} +- {err(dsq_grp[i]):.5f}   relative gap"
              f" {gap:+.5f}")
    print(f"    largest relative gap {worst:.5f} against 0.02: {verdict(worst <= 0.02)}")
    for c in (1.0, 3.0):
        print(f"      entropy produced by the rotation in a unit of time at the thermal density, c = {c:.0f}:"
              f" 3 c^2 <|d|^2> / T = {3.0 * c * c * g['dsq'] / T:.5f}")
    print(f"J5. descriptive, no line: mean energy from the far start (Gibbs mean energy {g['energy']:.5f})")
    late = []
    for t in ENERGY_TIMES:
        mean, se = s["early"][t]
        spread = mean.max() - mean.min()
        if t >= 8.0:
            late.append(spread)
        row = "  ".join(f"{names[i]} {mean[i]:+.4f} +- {se[i]:.4f}" for i in range(len(names)))
        print(f"      time {t:4.1f}: {row}   spread {spread:.4f}")
    print(f"    my guess (curves within 0.01 of each other from time 8 on): largest spread {max(late):.4f}:"
          f" {'as guessed' if max(late) <= 0.01 else 'NOT as guessed'}")


if __name__ == "__main__":
    main()
