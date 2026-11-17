"""11.281 addendum: more seeds for the fixed-lattice table in the critical band (S-C3 failed at beta 1.0).
beta 0.7 .. 1.4 at x = 0.02 (seeds 2-6), 0.04 (seeds 3-6), 0.08 (seeds 2-4). Same runs otherwise."""
BETAS = [0.7, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4]
SEEDS = {0.02: [2, 3, 4, 5, 6], 0.04: [3, 4, 5, 6], 0.08: [2, 3, 4]}
jobs = [f"6 static ordered 24 {1.0 / b!r} 0 1.0 {x} 300000 {s} S_b{b}_x{x}_s{s}" for x in SEEDS for s in SEEDS[x] for b in BETAS]
open("jobs_static2_a.txt", "w").write("\n".join(jobs[0::2]) + "\n")
open("jobs_static2_b.txt", "w").write("\n".join(jobs[1::2]) + "\n")
print(len(jobs), "more table runs")
