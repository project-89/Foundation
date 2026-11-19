"""Check the Rust kernel against form_hebb2.py (unchanged) step for step: the same start, the same noise.
usage: check_kernel.py L STEPS WORKDIR     (toy sizes; writes its files into WORKDIR; kernel from FAST_KERNEL)
Prints the largest differences; exits 1 if the final phases or couplings differ by more than 1e-9."""
import json, os, subprocess, sys
import numpy as np
L, STEPS, SEED = int(sys.argv[1]), int(sys.argv[2]), 7
WORK = sys.argv[3]
os.makedirs(WORK, exist_ok=True)
T, ETA, K0, DT = 1.3702, 0.01, 1.5, 0.02
HERE = WORK
FORM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "studies", "d1304_hebb_sizes", "form_hebb2.py")
KERNEL = os.environ.get("FAST_KERNEL", os.path.join(os.path.dirname(os.path.abspath(__file__)), "lattice_kernel"))
PY = sys.executable
r0 = np.random.default_rng(99)
th = 0.3 * r0.standard_normal((L, L)); Kx = K0 * (1 + 0.05 * r0.standard_normal((L, L))); Ky = K0 * (1 + 0.05 * r0.standard_normal((L, L)))
Kx[0:2, :] = 0.0; Ky[0:2, :] = 0.0                      # a small band, so the floor and the weak count are exercised
np.savez(os.path.join(HERE, "chk_start.npz"), th=th, Kx=Kx, Ky=Ky)
np.concatenate([th.ravel(), Kx.ravel(), Ky.ravel()]).astype("<f8").tofile(os.path.join(HERE, "chk_start.bin"))
rng = np.random.default_rng(SEED)
rng.standard_normal((L, L))                              # form_hebb2 draws one block before it reads the file
rng.standard_normal((STEPS + 1, L, L)).astype("<f8").tofile(os.path.join(HERE, "chk_noise.bin"))
subprocess.run([PY, "-B", FORM, "hebbfloor", "file:" + os.path.join(HERE, "chk_start.npz"), str(L), str(T), str(ETA), str(K0), str(DT), str(STEPS), str(SEED),
                os.path.join(HERE, "chk_py.json")], check=True, stdout=subprocess.DEVNULL)
subprocess.run([KERNEL, "hebbfloor", str(L), str(T), str(ETA), str(K0), str(DT), str(STEPS), str(SEED),
                os.path.join(HERE, "chk_start.bin"), os.path.join(HERE, "chk_rs.bin"), os.path.join(HERE, "chk_rs.csv"), os.path.join(HERE, "chk_noise.bin")], check=True)
z = np.load(os.path.join(HERE, "chk_py.npz"))
a = np.fromfile(os.path.join(HERE, "chk_rs.bin"), "<f8").reshape(3, L, L)
print(f"L {L}, {STEPS} steps: largest difference in the final phases {np.abs(a[0] - z['th']).max():.2e}, couplings {max(np.abs(a[1] - z['Kx']).max(), np.abs(a[2] - z['Ky']).max()):.2e}")
rec = json.load(open(os.path.join(HERE, "chk_py.json")))["records"]
rs = np.genfromtxt(os.path.join(HERE, "chk_rs.csv"), delimiter=",", names=True)
d = lambda key, col: max(abs((r[key] if r[key] is not None else float("nan")) - v) for r, v in zip(rec[1:], rs[col][1:]))
print(f"records {len(rec)} and {len(rs)}: largest difference in lam {d('lam', 'lam'):.2e}, weak_frac {d('weak_frac', 'weak_frac'):.2e}, K_min {d('K_min', 'K_min'):.2e}, cos {d('cos', 'cos_mean'):.2e}, budget_ratio {d('budget_ratio', 'budget_ratio'):.2e}")
dth, dk = float(np.abs(a[0] - z["th"]).max()), float(max(np.abs(a[1] - z["Kx"]).max(), np.abs(a[2] - z["Ky"]).max()))
sys.exit(0 if dth < 1e-9 and dk < 1e-9 else 1)
