"""Reconstruct the angular signal by numerical integration of complex amplitudes."""
import json
from pathlib import Path
import sys

import numpy as np

from atomic_residue_transfer import load_factors, sites, PANEL
from centered_contact import ref


def verify(path):
    record = json.loads(Path(path).read_bytes())
    raw = {(r["pid"], r["site"]): r for r in record["rows"]}
    q, form = load_factors()
    z, w = np.polynomial.legendre.leggauss(24)
    phi = 2*np.pi*np.arange(48)/48
    r = np.sqrt(1-z*z)[:, None]
    n = np.stack([r*np.cos(phi), r*np.sin(phi), np.broadcast_to(z[:, None], (24, 48))],
                 axis=-1).reshape(-1, 3)
    w = np.repeat(w, len(phi))/96
    # Fit coefficients in a trace-free quadratic basis without Bessel expansions.
    x, y, z = n.T
    basis = np.column_stack([x*x-z*z, y*y-z*z, 2*x*y, 2*x*z, 2*y*z])
    max_error = 0.
    fixed = power = best = signed = arbitrary = 0.
    count = 0
    for pid in PANEL:
        for seq, aa, atoms, coordinates in sites(pid):
            if (pid, seq) not in raw:
                continue
            row = raw[pid, seq]
            assert row["aa"] == ref.AA3_TO_1[aa]
            weights = np.array([form[e][0, 0] for e in atoms])
            direct = abs(np.exp(1j*q[0]*(n @ coordinates.T)) @ weights)**2
            signal = direct/(direct @ w)-1
            a, b, c, d, e = np.linalg.lstsq(basis*np.sqrt(w[:, None]), signal*np.sqrt(w), rcond=None)[0]
            tensor = np.array([[a, c, d], [c, b, e], [d, e, -a-b]])
            max_error = max(max_error, float(np.max(abs(tensor-row["tensor"]))))
            fit = (n @ tensor*n).sum(axis=1)
            axis = (n @ row["axis"])**2-1/3
            gain = ((fit*axis) @ w) / (axis**2 @ w)
            power += (fit**2) @ w
            fixed += (fit-row["coefficient"]*axis)**2 @ w
            best += (fit-gain*axis)**2 @ w
            signed += (fit-min(gain, 0.)*axis)**2 @ w
            _, singular, _ = np.linalg.svd(tensor)
            arbitrary += singular[0]**2/5
            count += 1
    assert count == len(raw) == len(record["rows"]) and max_error < 1e-11
    output = record["summary"]["all_sites"]
    for field, gain in (("backbone_fixed", 1-fixed/power), ("backbone_oracle", 1-best/power),
                        ("backbone_nonpositive", 1-signed/power), ("free_axis_ceiling", arbitrary/power)):
        np.testing.assert_allclose(gain, output[field], rtol=0, atol=1e-11)
    print(f"Verified {count} tensors and pooled projections. Largest element error {max_error:.3e}.")


if __name__ == "__main__":
    verify(sys.argv[1])
