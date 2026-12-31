"""Post-lock wall discriminant sensitivity. No change to the pilot verdict."""
from fractions import Fraction
import json
from pathlib import Path

import numpy as np

from interacting_clr import R
from interacting_stats import BOXES, N, RHO, REPLICAS, SAMPLES, tangent, PARITY
from interacting_study import background, encode, filename

HERE = Path(__file__).resolve().parent


def envelope(wall, k, cells):
    """Hold both diagonal variances, gains and drifts fixed. Vary only covariance."""
    p = float(12*R(k[0])/13)
    r = p/12
    q = float(R(k[N]))
    b, h = 10*cells, 5*RHO*cells
    matrix = np.asarray(wall['wall'])
    sigma = np.asarray(wall['wall_cov'])
    z, v = sigma[0, 1], sigma[1, 1]
    D = matrix[0, 0]-matrix[1, 1]-b*r*z
    A = (b*r)**2+4*b*h*p*q
    B = D*b*r+2*b*h*q*r*v
    value = D**2-B**2/A
    floor = -b*h*q*(r*v)**2/p
    assert abs((A*z*z+2*B*z+D**2)-wall['discriminant']) < 1e-11
    assert value >= floor-1e-12
    return dict(measured=wall['discriminant'], diagonal_mismatch=D, minimizing_z=-B/A,
                minimum=value, frequency_ceiling=np.sqrt(-floor)/2, z_over_v=z/v)


def equal_data():
    # At T=8, a line contributes (2x²-1, x, 1), x=cosh(2E), per unit midpoint weight.
    # At T=16, the even separations add degrees three and four in x.
    examples = []
    for T in (8, 16):
        degree = T//4
        nodes = [Fraction(21,20)] + [Fraction(i) for i in range(2, degree+3)]
        def powers(x):
            values = [1, x]
            for _ in range(2, degree+1):
                values.append(2*x*values[-1]-values[-2])
            return values[::-1]
        measures = [[], []]
        for x in nodes:
            weight = Fraction(1)
            for y in nodes:
                if y != x:
                    weight /= x-y
            measures[int(weight < 0)].append((x, abs(weight)))
        moments = [[sum(w*powers(x)[j] for x, w in measure)
                    for j in range(degree+1)] for measure in measures]
        assert moments[0] == moments[1]
        examples.append(dict(period=T, moments=[str(v) for v in moments[0]],
                             measures=[[[str(x), str(w)] for x, w in measure]
                                       for measure in measures]))
    return examples


def analyze(folder):
    k = background()
    output = []
    s = json.loads((folder/'summary.json').read_bytes())
    for box, (L, T) in zip(s['boxes'], BOXES, strict=True):
        assert (box['L'], box['T']) == (L, T)
        raw = []
        for r in range(REPLICAS):
            with np.load(folder/filename(L, T, False, r)) as row:
                raw.append(row['plaq'][-SAMPLES:])
        raw = np.stack(raw)
        ids = np.arange(REPLICAS)
        cells = T*L**3//2
        tests = [box['frozen']['response']] + [
            tangent(raw, np.delete(ids, r), k, cells) for r in ids]
        item = dict(L=L, T=T)
        for name in PARITY:
            item[name] = [envelope(t[name], k, cells) for t in tests]
        output.append(item)
    return dict(envelopes=output, identical_even_time_examples=equal_data())


if __name__ == '__main__':
    print(encode(analyze(HERE/'receipts/cb-003c')).decode(), end='')
