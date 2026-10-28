# d337: making the organism fast (2026-10-27 night)

Measurement scripts from the speed work, kept for provenance; they were run from a scratch directory and may need
their paths adjusted.

- **Bit-identical step loop** (dynamics.py, "HOW THE SUMS ARE ORGANIZED"): the coupling blocks are transposed and
  split into real and imaginary parts, with each sum still accumulated term by term in the same order. Answer
  columns that are exactly zero are skipped, and clip tests use a safe squared bound before the exact `abs`.
  - About 2.2x per training pair (K = 8 F2: 0.223 -> 0.100 s/pair; HX K = 2 seed 105: 162 s -> 63 s, identical to
    d331).
  - Checked by bitwise comparison of 147 captured and 827 synthetic kernel calls (ab_exact.py) and the twin suite
    (twin_exact.log: 15 passed).
- **KERNEL = "fast"** (opt-in, NOT bit-identical): fastmath build. Only 6-15% faster than exact; not used.
- **NOISE_THREAD** (opt-in, bit-identical): noise drawn on a helper thread; 3-5%.
- **Cost against size** (sweep.py), microseconds per step, exact loop + noise:
  - 64 registers / 384 bells: 9.6 + 6.8;
  - 128 / 768: 17.8 + 13.5;
  - 256 / 1536: 33.0 + 25.5.
  - Linear in registers; bank noise is about a third at scale.
- **When window outcomes are fixed** (window_timing.py, K = 8 F2, 2 seeds):
  - The race's eventual winner leads for good by step 10 (median; 90th percentile 14, max 60) of its window.
  - The recall's answer is fixed at a median of step 123 when decisive (margin >= 0.3), but flickers when not.
  - The EP windows settle at a median of about 440-495 steps.
  - Stopping each window once its outcome is fixed would save about 42% of training steps. That is a model change,
    not yet tested.
