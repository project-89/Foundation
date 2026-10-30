# Scaling the organism's physics: the speed prototype (2026-10-29/30, night)

Michael asked: "see what we can do to speed up functioning. Ideally we would be able to scale this up to millions of
simulated oscillators running on normal hardware to start." This directory measures how far the organism's physics
scales on an Apple M1 Max (10 CPU cores, 32-core GPU, 64 GB), and leaves a working prototype.

**Headline (measured).**
- **Ten million oscillators, every one stepped, on the laptop GPU:** 5.1 ms per step with fused Metal kernels, about
  2 billion oscillator-updates per second (about 95x the numba CPU kernel). A whole evaluation presentation at
  10,000,128 oscillators took 16.4 s with everything simulated, and the right memory won with the right action.
- **One million oscillators:** 0.62 ms per step on the GPU (about 2 s per 3,300-step presentation, everything simulated);
  event-driven (only the active memories simulated, quiet bells advanced in closed form) 135 ms per evaluation
  presentation and 239 ms per learning presentation.
- **The same physics:** the torch kernel replays the organism's own numba step loop to 4e-15 over 10,400 continuous
  steps of a trained d369 organism (races, gaps, learning windows, Hebbian trace, held bank, evaluations).
- **The limit at scale is the physics as built, not compute:** two terms grow with the number of memories R (chance key
  matches above fixed floors; the quiet memories' summed push on the senses), and two dense structures (the coupling
  matrix C, the context rows ctx_w) cannot be stored at R = 125,000.

All of this is a prototype beside the organism: no organism file was changed. Rerun from `experiments/`:
`python3 -m lm_core.organism.scale.validate OUT.json`, `... .scale.bench OUT.jsonl`,
`... .scale.kernel_mps validate|bench`, `... .scale.event agree|time|physics|gpu OUT --R ...`
(Python with torch + MPS: /usr/local/bin/python3 on this machine).

## Files

- `kernel.py`: the dense step of `dynamics._steps` as a vectorized torch step (float64 on CPU for validation, float32
  on MPS for speed); context columns dense or sparse with a fixed fan-in; builders for large synthetic organisms.
- `validate.py`: wraps `dynamics.STEP_LOOPS["exact"]` in memory (no file change), records every real `_steps` call with
  its noise, and replays it through `kernel.py`.
- `kernel_mps.py`: the same step as 4 custom Metal kernels with the noise drawn inside them (the scalable layout only:
  no Hebbian trace, no mean field).
- `bench.py`: throughput by size and engine. `event.py`: the event-driven presentation, its agreement with dense runs,
  timing, and the physics-at-scale probes.
- `results/`: `validate.json`, `bench.jsonl`, `time_all.jsonl`, `agree.json`, `physics.jsonl`, `gpu_compare.jsonl`.

## Validation (measured)

- **Learning and evaluation presentations:** the d369 organism (R = 64, trained 48 pairs), 42 step-loop calls, 10,400
  continuous steps (gaps, races, tuning windows with the Hebbian trace, recalls, both learning windows with a frozen
  field, held bank and nudged mouth, 2 evaluations). Largest difference from numba: units 4.3e-15, bells 3.6e-15,
  recorded samples 4.3e-15, keys 1.5e-15. One trajectory, never re-synced.
- **Context columns in the step loop** (a drive-mode organism with 24 learned rows): 1.6e-14 over 5,200 steps.
- **Active-set path**, each call replayed from its own start: 1.9e-15 (subsets of 8-64 registers, the mean field E in 12
  calls).
- **float32 on MPS against float64:** units at most 6.8e-3 (just after tuning windows; usually 1e-6 to 1e-4); bells
  drift to 2.6e-3 over 10,400 steps (amplitudes up to about 9). Same lit register 12/12, same action 8/8.
- **Fused Metal kernels against eager float32** (same noise): 7e-7. The in-kernel normals: mean -0.001, variance 0.998,
  correct 3-sigma tail.
- The strike-depression term (added to dynamics.py at 23:18 that night) is in `kernel.py` but was not exercised (it is
  off in d369).

## Throughput with every register simulated (measured)

Milliseconds per step in the recall configuration (the most expensive phase), no context columns.

| oscillators | numba | torch CPU f64 | torch CPU f32 | MPS eager | MPS fused |
|---:|---:|---:|---:|---:|---:|
| 640 | **0.025** | 0.35 | 0.31 | 1.75 | 0.10 |
| 32,896 | 1.21 | 3.1 | 2.8 | 1.73 | **0.10** |
| 131,200 | 4.9 | 12.4 | 8.1 | 2.04 | **0.14** |
| 1,000,128 | 39.1 | 96 | 69 | 2.70 | **0.62** |
| 10,000,128 | 486 | 829 | 520 | 21.1 | **5.10** |

- numba is compute-bound at a flat ~2.5e7 updates/s at every size (drawing the noise outside the loop is 30% of its
  time). It is still the fastest engine at today's organism size.
- torch on the CPU is overhead-bound: not worth pursuing.
- MPS eager is bound by about 150 kernel launches per step (~1.8 ms) up to about 1e5 oscillators.
- MPS fused is memory-bandwidth-bound: about 290 GB/s (it reads the key matrix once per step for the key current and
  the feedback): 1.6e9 updates/s at 1M, 2.0e9 at 10M. The fused benchmark used about 2 s of CPU in all.
- Per 3,300-step presentation (derived: 3,300 x the measured step): 1M oscillators, numba 129 s, fused 2.0 s; 10M,
  numba 27 min, fused 17 s.
- Sparse context columns (fan-in 64) make the fused kernel 2-30x slower (random gathers).

## The event-driven presentation (measured)

Only an active set is simulated (with `dynamics._steps` itself). The race's candidates come from one key-match pass of
the cue over all registers; quiet bells are lazy, advanced in closed form (exact in distribution:
Foundation/Rung0_Substrate/QuietBellClosedForm.lean); the quiet registers' push on the senses (E) comes from a
maintained Gram matrix (O(active x W^2), not O(R x W^2)); the context rows are sparse.

Agreement with dense runs, 120 presentations per mode (against two dense runs with different noise):

| organism | same winner, event vs dense (dense vs dense) | same action (dense vs dense) | bell KS per bell (dense vs dense) |
|---|---|---|---|
| d369, R = 64, trained | 0.90 (0.875) | 0.77 (0.78) | 0.110 (0.111) |
| synthetic R = 256 | 1.00 (1.00) | 0.93 (0.97) | 0.107 (0.109) |
| synthetic R = 1,024 | 1.00 (1.00) | 0.85 (0.85) | 0.108 (0.108) |

A per-cue chi-squared test of the action distributions finds no difference (p = 0.84 at R = 64). Against full GPU-dense
runs at 1M and 10M oscillators (4 runs), the winner, the action and the senses' amplitude agree.

Milliseconds per presentation (evaluation 1,700 steps, learning 3,500). "Scaled" floors keep about 4 chance
candidates; "no-mf" drops the quiet registers' push on the senses.

| oscillators | floors | event eval, CPU / MPS | event learn, CPU / MPS | dense eval |
|---:|---|---:|---:|---:|
| 640 | organism's | 14 / 18 | 25 / 37 | 35 (CPU) |
| 32,896 | organism's | 137 / 144 | 241 / 255 | 1,878 (CPU) |
| 32,896 | scaled | 19 / 20 | 34 / 48 | 1,878 (CPU) |
| 131,200 | scaled | 33 / 35 | 64 / 63 | ~7,700 (CPU) |
| 1,000,128 | scaled, no-mf | 181 / **135** | 314 / **239** | 1,650-2,580 (GPU) |
| 10,000,128 | scaled, no-mf | 1,637 / **1,205** | 2,892 / **1,935** | 16,400 (GPU) |

- The stepping itself no longer grows with R: 45-75 ms even at 10M oscillators.
- The rest is O(R) bookkeeping (key passes, the onset reading over all bells, setting quiet units), not yet on the GPU.
- With the organism's own 0.18 match floor about 12% of all registers become candidates, so the cost grows with R
  (1,817 candidates at R = 16k).

Largest run: 10,000,128 oscillators, every one stepped: a whole evaluation presentation in 16.4 s on the GPU, the
memory won with the right action, peak memory 6.2 GB; the fused benchmark ran 293 steps there at 5.1 ms per step.

## What limits scale: the physics as built (measured on synthetic organisms with 64 memories)

1. **Chance matches above the fixed floors grow with R.** About 2.3% of random registers sit above the 0.2 feedforward
   floor; the feedforward inhibition's total goes from 0.47 per time unit at R = 64 to 33 at R = 125,000.
2. **The quiet registers' summed feedback onto the senses grows with R.** E is 0.08 at R = 64, 5.2 at 4,096, 191 at
   125k. In recall the senses rise from amplitude 1.9 to 2.9, then 4.9, then sit on the AMP_MAX rail (6.0) from
   R ~ 65k (confirmed by the dense GPU runs). The memory still won and answered correctly in every run, but the body is
   far from the operating point it was tuned at. Without this term the senses stay near 1.9 at every R.
3. **Two dense structures cannot be built at scale:** the coupling matrix `body.C` (about 1 TB at R = 125k) and
   `ctx_w` (about 0.75 TB).

(The trained organism's answers measure about 0.07 per coupling; the first synthetic answers were 8x stronger, which
made memories light through the mouth; at the trained strength that effect is negligible.)

4. **The onset reading's noise floor grows with the bank** (added by the orchestrator; measured on d371's traces,
   projected beyond). The context reading is normalized over every bell, so the thermal noise of quiet bells enters its
   length. In the trained R = 64 organisms of d371, the bells of the 36-45 slots that served nothing at evaluation hold
   6-10% of the reading's power (31% on one trace); their read noise is 0.018 per fast bell, 0.008 per 1/3 bell. That
   power grows with the number of quiet slots: about 60% of the reading at R ~ 1,000 and nearly all of it at
   R = 125,000, where the deciding memory's bells would be a vanishing share. The synthetic organisms above had no
   learned context rows, so they could not show it. A million-oscillator organism needs a sparse reading: a bell is
   read only when its deviation is well above its own noise (a rectifying threshold, like the lit threshold), so quiet
   bells contribute exactly zero. Projected; not built.

## Measured, derived, synthetic, projected

- Measured: everything in the tables. The CPU was shared with 6-7 experiment workers throughout (load 10-18 for the
  final runs); the GPU was idle for the final GPU runs (earlier runs, made while another job's render held the GPU at
  98%, were discarded and redone). Expect +-20% run to run.
- Derived: the per-presentation figures in the throughput section (3,300 x the measured step).
- Synthetic: every organism except the R = 64 one.
- Not checked: learning (writes, filing) at scale; event-driven learning presentations against dense beyond R = 64
  (they ran with correct winners, without statistics).
- Projected: the integration path below and its effort.

## Integration path (projected effort)

1. Scale-aware floors and a bounded or lit-gated quiet feedback: 2-4 days with studies. A physics decision (Michael).
2. Block storage instead of the dense C (keys H x W, sparse answers, 2 x 2 inner bonds, sparse context rows with a fixed
   fan-in), with a bit-identity harness at R = 64: 3-5 days. Which bells a context row keeps is a modelling decision.
3. The candidate race, lazy bells and the Gram-matrix mean field into `_run_sparse`: 1-2 days.
4. The O(R) passes onto the GPU: 2-3 days; projected 0.1-0.3 s per presentation at 10M oscillators.
5. A long-run float32 check of the bells: half a day.
6. Noise drawn inside the numba loop: half a day (results then match v15 only statistically).
7. Batching evaluation copies, and one Metal threadgroup per small organism, to run hundreds of organisms in parallel:
   2-3 days.
8. The whole presentation as one GPU program: about a week, worth it only after 1-3.

**Top three next steps for the organism:** (1) fix the three terms that grow with R, then show the Gate is unchanged at
R = 64 and equivalent at R = 4,096 (`event.py physics` measures it in minutes); (2) move the body off the dense n x n
matrix to the block layout, with a bit-identity check at R = 64; (3) make the event-driven presentation the production
path, with the fused GPU kernels as the dense reference: about 135-240 ms per presentation at 1e6 oscillators today, and
a full dense audit of the same body costs about 2 s at 1e6 and 16 s at 1e7.
