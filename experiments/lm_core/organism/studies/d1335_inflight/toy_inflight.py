"""A numpy toy for the modelling step of TraceInFlight.lean (the step that is not in the Lean): one pulse per item,
written into every slot in proportion to its weight; the slot lit at item i gets W_i = sum_p q^(p+m-i) r_p over the
pulses p >= i-m that arrive after it is lit. Pulses independent, zero mean, unit variance. Compared: the squared
correlation of W_i with its own pulse r_i against gain(q^2, m) = q^(2m) (1 - q^2), and the q where it is largest
against sqrt(m/(m+1)). Seed fixed; nothing of the organism is run."""
import numpy as np
rng = np.random.default_rng(20261119)
N, J = 400000, 400
r = rng.standard_normal(N)
qs = np.round(np.arange(0.05, 1.0, 0.05), 2)
for m in (0, 1, 2, 3, 5):
    rows = []
    for q in qs:
        w = q ** np.arange(J)                       # weight of the pulse that arrives when the slot has age j
        # slot i receives pulse p = i - m + j with weight q^j, j = 0..J-1
        idx0 = np.arange(m, N - J)                  # slots with all their pulses inside the stream
        W = np.zeros(len(idx0))
        for j in range(J):
            if w[j] < 1e-12: break
            W += w[j] * r[idx0 - m + j]
        c = np.corrcoef(W, r[idx0])[0, 1] ** 2
        rows.append((q, c, q ** (2 * m) * (1 - q * q)))
    best = max(rows, key=lambda t: t[1])
    worst = max(abs(c - g) for _, c, g in rows)
    print(f"m {m}: largest measured share {best[1]:.4f} at q {best[0]:.2f}; law: q* {np.sqrt(m / (m + 1)):.3f}, best {m ** m / (m + 1) ** (m + 1):.4f}; "
          f"largest |measured - q^(2m)(1-q^2)| over the grid {worst:.4f}")
