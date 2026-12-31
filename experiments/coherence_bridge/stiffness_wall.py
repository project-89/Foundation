"""CB-003E descriptive follow-up. Resolve H-normalized wall curvature by parity."""
import json
from pathlib import Path

import numpy as np
from interacting_clr import projector

HERE = Path(__file__).resolve().parent


def analyze(box):
    fixed = box['fixed']
    h = np.array(fixed['H_diagonal'])
    feedback = np.array(fixed['S'])/np.sqrt(np.outer(h, h))
    u = np.array(fixed['principal_whitened'])
    positions = [0, 11, 12, 22]
    channels = {}
    for label, parity in (('even', 1), ('odd', -1)):
        p = projector(12, parity)
        # Both parity bases start with six horizontal pairs, then vertical.
        m = p.T @ feedback @ p
        vals, vec = np.linalg.eigh(m)
        np.testing.assert_allclose(vals, fixed['parities'][label], rtol=0, atol=1e-10)
        a = np.eye(len(m))[:, [0, 6]]
        b = np.delete(np.eye(len(m)), [0, 6], axis=1)
        wall = a.T @ m @ a
        cross = a.T @ m @ b
        bulk = b.T @ m @ b
        row = dict(full=float(vals[-1]), wall_only=float(np.linalg.eigvalsh(wall)[-1]),
                   wall_share=float(np.linalg.norm(a.T @ vec[:, -1])**2),
                   bulk_only=float(np.linalg.eigvalsh(bulk)[-1]))
        if vals[-1] < 1:
            eff = wall + cross @ np.linalg.solve(np.eye(len(bulk))-bulk, cross.T)
            gain = a.T @ np.linalg.solve(np.eye(len(m))-m, a)
            np.testing.assert_allclose(np.linalg.inv(gain), np.eye(2)-eff, rtol=0, atol=1e-10)
            # A unit wall vector plus its minimizing interior has norm ≥ 1.
            # Hence the relaxed wall cancellation is bounded by the full maximum.
            relaxed = float(np.linalg.eigvalsh(eff)[-1])
            assert row['wall_only']-1e-10 <= relaxed <= row['full']+1e-10
            row.update(relaxed_wall=relaxed, gain=float(np.linalg.eigvalsh(gain)[-1]))
        channels[label] = row
    return dict(L=box['L'], T=box['T'], stationarity_status=box['status'],
                at_living_candidate=box['living']['candidate'],
                principal_wall_share=float(u[positions] @ u[positions]),
                principal_horizontal_share=float(u[:12] @ u[:12]), channels=channels)


if __name__ == '__main__':
    locked = json.loads((HERE/'receipts/cb-003e/summary.json').read_bytes())
    print(json.dumps([analyze(b) for b in locked['boxes']], sort_keys=True,
                     indent=2, allow_nan=False))
