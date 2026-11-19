"""A wrapper that runs the Rust kernel (lattice_kernel.rs) with form_hebb2.py's command line and writes outputs of
the same shape, so that the judges and readers of 11.304 to 11.314 can read them. Qualification: DESIGN 11.319.
The kernel binary is looked for in FAST_KERNEL, else beside this file (build.sh).
usage: fast_hebb.py ARM START L T ETA KINIT DT STEPS SEED OUT.json
  ARM static | hebb | hebbfloor;  START ordered | random | file:PATH.npz;  KINIT a number
What is the same as form_hebb2.py: the rule, the update order, the arithmetic in double precision, the starting
phases of an ordered or random start for a given seed, the records' step numbers and the stored fields weak_frac,
neg_frac, K, K_min, K_max, cos, lam, budget_ratio, and the final state (th, Kx, Ky) in NAME.npz.
What differs: the noise (the kernel's own generator, seeded by SEED: xoshiro256++ and Box-Muller; a run is a
different stream of noise from the Python run of the same seed); sin, cos, log and sqrt come from Apple's vector
maths, so the last digit can differ; fields the kernel does not compute are absent (windings, dead bonds, the
half-run averages, the stiffness). last_quarter.weak_frac is the mean over the records of the last quarter."""
import json
import os
import subprocess
import sys
import tempfile
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KERNEL = os.environ.get("FAST_KERNEL", os.path.join(HERE, "lattice_kernel"))


def main():
    arm, start, L, T, eta = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    k0, dt, steps, seed, out = float(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
    assert arm in ("static", "hebb", "hebbfloor") and (start in ("random", "ordered") or start.startswith("file:"))
    rng = np.random.default_rng(seed)
    Kx, Ky = np.full((L, L), k0), np.full((L, L), k0)
    th = rng.uniform(0, 2 * np.pi, (L, L)) if start == "random" else 0.01 * rng.standard_normal((L, L))
    if start.startswith("file:"):
        z0 = np.load(start[5:])
        th, Kx, Ky = z0["th"].copy(), z0["Kx"].copy(), z0["Ky"].copy()
        assert th.shape == (L, L) and Kx.shape == (L, L) and Ky.shape == (L, L)
    budget = float((Kx * Kx).sum() + (Ky * Ky).sum())
    t0 = time.time()
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(out))) as tmp:
        fin, fout, frec = os.path.join(tmp, "in.bin"), os.path.join(tmp, "out.bin"), os.path.join(tmp, "rec.csv")
        np.concatenate([th.ravel(), Kx.ravel(), Ky.ravel()]).astype("<f8").tofile(fin)
        subprocess.run([KERNEL, arm, str(L), repr(T), repr(eta), repr(k0), repr(dt), str(steps), str(seed), fin, fout, frec], check=True)
        a = np.fromfile(fout, "<f8").reshape(3, L, L)
        rs = np.genfromtxt(frec, delimiter=",", names=True)
    rec = [dict(step=int(r["step"]), K=float(r["K_mean"]), cos=float(r["cos_mean"]), K_min=float(r["K_min"]), K_max=float(r["K_max"]),
                lam=None if np.isnan(r["lam"]) else float(r["lam"]), budget_ratio=float(r["budget_ratio"]),
                weak_frac=float(r["weak_frac"]), neg_frac=float(r["neg_frac"])) for r in rs]
    lastq = [r for r in rec if r["step"] >= (3 * steps) // 4]
    res = dict(arm=arm, start=start, L=L, T=T, eta=eta, kinit=k0, dt=dt, steps=steps, seed=seed, budget=budget,
               kernel="lattice_kernel.rs", final=rec[-1],
               last_quarter=dict(weak_frac=float(np.mean([r["weak_frac"] for r in lastq])), neg_frac=float(np.mean([r["neg_frac"] for r in lastq]))),
               K_min_seen=float(min(r["K_min"] for r in rec)), K_max_seen=float(max(r["K_max"] for r in rec)),
               wall_s=round(time.time() - t0, 1), records=rec)
    with open(out, "w") as fh:
        json.dump(res, fh)
    np.savez_compressed(out.replace(".json", ".npz"), th=a[0], Kx=a[1], Ky=a[2])
    print(f"{arm} {start[:40]} L {L} T {T} eta {eta} K0 {k0:g} seed {seed}: weak rows at the end {rec[-1]['weak_frac'] * 2 * L:.2f}, "
          f"lam {rec[-1]['lam']}, wall {res['wall_s']} s")


if __name__ == "__main__":
    main()
