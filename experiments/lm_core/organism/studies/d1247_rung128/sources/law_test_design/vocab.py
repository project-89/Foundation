"""Replicates history_world_vocab.make_history_world_vocab's filler sequence (rng and draw order copied from
d388_vocab/history_world_vocab.py lines 33-41) without importing the organism. Distinct items in the first D-1 positions."""
import numpy as np
K, T, V, MAXP = 8, 2, 16, 255
def seq_for(seed):
    rng = np.random.default_rng([20261104, 388, seed, K, T, V])
    rng.uniform(-np.pi, np.pi, size=(V, 64))
    rng.permutation(np.arange(V) % 4)
    s = [int(rng.integers(V))]
    while len(s) < MAXP:
        n = int(rng.integers(V - 1)); s.append(n if n < s[-1] else n + 1)
    return s
Ds = (8, 16, 24, 32, 48, 64, 96, 128)
print("seed  " + " ".join(f"D{D:<4d}" for D in Ds) + "  first D where all 16 present")
for seed in [105, 106, 1301, 1302, 1303, 1304, 1305, 1306, 1307, 1308] + list(range(1501, 1513)):
    s = seq_for(seed)
    full = next((i + 2 for i in range(len(s)) if len(set(s[: i + 1])) == V), None)
    print(f"{seed:5d} " + " ".join(f"{len(set(s[:D-1])):5d}" for D in Ds) + f"  {full}")
