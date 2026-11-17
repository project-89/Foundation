"""11.281: job lists for the fixed-lattice table. A fixed lattice run by this Euler scheme depends only on
beta = K/T and x = K*dt (rescale time by K), so the table is run at K = 1, T = 1/beta, dt = x.
Two lists (two processes). Also the control pair for that scaling claim (K = 2, T = 2/beta, dt = x/2, same seed)."""
BETAS = [0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8,
         2.0, 2.2, 2.5, 3.0, 3.5, 4.0, 5.0, 6.5, 8.0, 10.0]
CELLS = [(0.04, 1), (0.02, 1), (0.01, 1), (0.08, 1), (0.04, 2)]
L, STEPS = 24, 300000
jobs = []
for x, seed in CELLS:
    for b in BETAS:
        jobs.append(f"6 static ordered {L} {1.0 / b!r} 0 1.0 {x} {STEPS} {seed} S_b{b}_x{x}_s{seed}")
ctrl = [f"6 static ordered {L} {2.0 / b!r} 0 2.0 {x / 2} {STEPS} 1 C_b{b}_x{x}_s1" for b, x in ((1.1, 0.04), (2.0, 0.02))]
open("jobs_static_a.txt", "w").write("\n".join(ctrl + jobs[0::2]) + "\n")
open("jobs_static_b.txt", "w").write("\n".join(jobs[1::2]) + "\n")
print(len(jobs), "table runs,", len(ctrl), "control runs")
