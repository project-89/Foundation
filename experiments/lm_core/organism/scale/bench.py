"""
THROUGHPUT OF THE ORGANISM'S STEP, BY SIZE
==========================================

Every register simulated, every step: how many oscillator updates per second each engine manages as the body grows,
in the scalable layout (kernel.py, THE SCALABLE STRUCTURE):

    R registers, 2 hidden units each, a dense key row of W = 64 complex couplings per hidden unit (hidden <- senses)
    and its Hermitian mirror (senses <- hidden), answers for the memory registers only (64 memories), 6 bells per
    register in the slots bank (lit-gated channels), lit-only lateral inhibition and feedforward inhibition (both
    broadcasts: O(R) sums), and optionally SPARSE context columns: every hidden unit hears a fixed fan-in of 64 bells of
    other slots (the organism's dense registers x bank columns are O(N^2) and cannot be built past a few thousand
    registers).
    Oscillators: N = 2 W + 2 R + 6 R = 128 + 8 R. R = 125,000 is N = 1,000,128; R = 1,250,000 is N = 10,000,128.

The step measured is the RECALL configuration (keys, feedback, answers, bank, feedforward all on, cue clamped): the most
expensive phase of a presentation (the gap has no keys, the race no feedback and no answers), so the
"ms per presentation" column (3,300 steps x the step's time: one learning presentation of the d369 organism is 3,300
steps) is an upper bound for a presentation with every register simulated.

Engines:
  numba    dynamics._steps itself (the organism's compiled loop, float64, one thread), called directly with the blocks
           built here (the organism's Body holds a dense n x n coupling matrix, impossible at these sizes), the noise
           drawn with numpy exactly as dynamics._draw_noise draws it (timed separately: noise and loop); the context
           columns only dense, at small R
  cpu64    kernel.py, torch on the CPU, float64 (one thread; Accelerate BLAS)
  cpu32    kernel.py, torch on the CPU, float32
  mps32    kernel.py, torch on the GPU (MPS), float32, noise drawn on the GPU
  (fused   kernel_mps.py, the same step as a handful of custom Metal kernels, if present)

usage: python3 -m lm_core.organism.scale.bench OUT.jsonl [--paths numba,cpu64,cpu32,mps32] [--R 64,512,...]
       [--ctx 0,64] [--budget SECONDS_PER_CONFIG]
Each result is appended to OUT.jsonl as one JSON line.
"""
from __future__ import annotations

import argparse
import inspect
import json
import math
import os
import resource
import sys
import time

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMBA_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if EXPERIMENTS not in sys.path:
    sys.path.insert(0, EXPERIMENTS)

from lm_core.organism.scale import kernel as K               # noqa: E402

torch.set_num_threads(1)

W, P, BELLS = 64, 2, 6
PRESENTATION_STEPS = 3300
DEFAULT_R = (64, 512, 4096, 16384, 65536, 125000, 250000, 625000, 1250000)


def n_osc(R):
    return 2 * W + P * R + BELLS * R


def rss_gb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9      # macOS: bytes


# =====================================================================================================================
# torch: a Net built directly on the device (no host copy of the big blocks)
# =====================================================================================================================
def bench_net(R, device, dtype, ctx_fanin=0, memories=64, seed=0):
    """The recall configuration of a random R-register organism, as a kernel.Net, plus its State."""
    H, Q, n = R * P, BELLS * R, 2 * W + R * P
    gen = torch.Generator(device=device)
    gen.manual_seed(seed)
    rnd = lambda *shape: torch.randn(shape, generator=gen, device=device, dtype=dtype)
    key_cat = rnd(H, 2 * W) * (K.INIT_PH / math.sqrt(2.0))
    key_norm = torch.sqrt((key_cat * key_cat).sum(1))
    gain = torch.full((H,), 0.85, device=device, dtype=dtype)
    M = min(memories, R)
    mem_units = (torch.randperm(R, generator=torch.Generator().manual_seed(seed))[:M][:, None] * P
                 + torch.arange(P)[None, :]).flatten().to(device)
    A = mem_units.numel()
    gain[mem_units] = 1.4
    exc = torch.full((1, n), K.EXCITABILITY_IO, device=device, dtype=dtype)
    exc[:, 2 * W:] = K.EXCITABILITY_HIDDEN
    cubic = torch.full((n,), -1.0, device=device, dtype=dtype)
    cubic[2 * W:] = K.CUBIC_HIDDEN
    quintic = torch.zeros(n, device=device, dtype=dtype)
    quintic[2 * W:] = K.QUINTIC_HIDDEN
    phase = torch.rand(W, generator=gen, device=device, dtype=dtype) * (2 * math.pi)
    drive_r = torch.zeros(1, 2 * W, device=device, dtype=dtype)
    drive_i = torch.zeros(1, 2 * W, device=device, dtype=dtype)
    drive_r[0, :W], drive_i[0, :W] = 6.0 * torch.cos(phase), 6.0 * torch.sin(phase)
    rates = torch.tensor(K.BANK_RATES, device=device, dtype=dtype) / K.PRESENTATION_TU
    rate = rates.repeat_interleave(R)                                  # bell q = k R + m: rate k (tiled layout)
    bank = K.Bank(rate=rate, sd=torch.sqrt(2.0 * K.TEMP * rate * K.DT), slot=None, channel=K.BANK_CHANNEL,
                  scale=K.BANK_CEILING, heat=2.0 * K.TEMP * K.DT)
    ctx = None
    if ctx_fanin:
        idx = torch.randint(0, Q, (H, ctx_fanin), generator=gen, device=device)
        ctx = K.Context(idx=idx, w_r=rnd(H, ctx_fanin) * 0.02, w_i=rnd(H, ctx_fanin) * 0.02)
    net = K.Net(W=W, R=R, P=P, B=1, device=device, dtype=dtype, exc=exc, cubic=cubic, quintic=quintic,
                drive_r=drive_r, drive_i=drive_i, key_cat=key_cat, key_on=True, key_gain=gain, key_norm=key_norm * gain,
                fb_mode="mirror", fb_cat=None, fb_scale=1.0,
                ans_cols=mem_units, mh_cat=rnd(A, 2 * W) * 0.4, ans_rows=mem_units, hm_cat=rnd(A, 2 * W) * 0.4,
                win_r=torch.zeros(R, P, P, device=device, dtype=dtype),
                win_i=torch.zeros(R, P, P, device=device, dtype=dtype),
                E_cat=None, MM_cat=None, lateral_rate=2.0 * K.LATERAL_STRENGTH, lit=K.LIT_THRESHOLD, frozen=None,
                ff_gain=K.FEEDFORWARD_GAIN, ff_floor=K.FEEDFORWARD_FLOOR, noise_size=math.sqrt(2.0 * K.TEMP * K.DT),
                mouth_noise_scale=1.0, amp_max=K.AMP_MAX, dt=K.DT, bank=bank, ctx=ctx)
    st = K.State(ur=rnd(1, n) * 0.5, ui=rnd(1, n) * 0.5, zr=rnd(1, Q) * 0.2, zi=rnd(1, Q) * 0.2)
    return net, st, gen


def time_torch(R, device, dtype, ctx_fanin, budget):
    t0 = time.time()
    net, st, gen = bench_net(R, device, dtype, ctx_fanin)
    kern = K.Kernel(net)
    K._sync(device)
    build = time.time() - t0
    chunk = 4 if n_osc(R) > 3_000_000 else 16
    kern.run(st, 2, generator=gen, noise_chunk=chunk)                  # warm-up
    K._sync(device)
    t = time.perf_counter()
    kern.run(st, 2, generator=gen, noise_chunk=chunk)
    K._sync(device)
    per = (time.perf_counter() - t) / 2
    steps = int(min(max(budget / max(per, 1e-9), 4), 4000))
    t = time.perf_counter()
    kern.run(st, steps, generator=gen, noise_chunk=chunk)
    K._sync(device)
    seconds = time.perf_counter() - t
    finite = bool(torch.isfinite(st.ur).all())
    mem = torch.mps.driver_allocated_memory() / 1e9 if device.type == "mps" else None
    return {"steps": steps, "seconds": seconds, "build_s": build, "finite": finite, "device_gb": mem}


# =====================================================================================================================
# numba: dynamics._steps itself, with the blocks it reads, built directly
# =====================================================================================================================
def numba_args(R, ctx_dense=False, memories=64, seed=0, bank_target="monopole"):
    from lm_core.organism import dynamics
    bt_code = dynamics.resolve_bank_target(bank_target)
    if bt_code != dynamics.BANK_TARGET_MONOPOLE:
        raise ValueError(f"scale/bench.py supports only bank_target='monopole', got {bank_target!r}")
    rng = np.random.default_rng(seed)
    H, Q, n = R * P, BELLS * R, 2 * W + R * P
    f64 = np.float64
    keys_t = np.empty((2, W, H))                                         # hidden_from_sensory_t
    keys_t[0] = rng.standard_normal((W, H)) * (K.INIT_PH / math.sqrt(2.0))
    keys_t[1] = rng.standard_normal((W, H)) * (K.INIT_PH / math.sqrt(2.0))
    gain = np.full(H, 0.85)
    M = min(memories, R)
    mem_units = (np.sort(rng.choice(R, M, replace=False))[:, None] * P + np.arange(P)[None, :]).ravel()
    gain[mem_units] = 1.4
    keys_t *= gain[None, None, :]                                      # the gain is inside the keys (_run)
    fb_t = np.empty((2, H, W))                                         # sensory_from_hidden_t: the raw mirror
    fb_t[0] = (keys_t[0] / gain[None, :]).T
    fb_t[1] = -(keys_t[1] / gain[None, :]).T
    key_row_norms = np.sqrt((keys_t ** 2).sum(axis=(0, 1)))
    A = mem_units.size
    mh_t = rng.standard_normal((2, A, W)) * 0.4
    hm_t = rng.standard_normal((2, W, A)) * 0.4
    exc = np.full((1, n), K.EXCITABILITY_IO)
    exc[:, 2 * W:] = K.EXCITABILITY_HIDDEN
    cubic = np.full(n, -1.0)
    cubic[2 * W:] = K.CUBIC_HIDDEN
    quintic = np.zeros(n)
    quintic[2 * W:] = K.QUINTIC_HIDDEN
    drive = np.zeros((1, n), dtype=np.complex128)
    drive[0, :W] = 6.0 * np.exp(1j * rng.uniform(-np.pi, np.pi, W))
    rate = np.repeat(np.asarray(K.BANK_RATES) / K.PRESENTATION_TU, R)
    state = 0.5 * (rng.standard_normal((1, n)) + 1j * rng.standard_normal((1, n)))
    bank_state = 0.2 * (rng.standard_normal((1, Q)) + 1j * rng.standard_normal((1, Q)))
    dummy_wh = np.zeros((W, 1), dtype=np.complex128)
    a = dict(state=state, sensory_from_hidden=dummy_wh, mouth_from_hidden=dummy_wh.copy(),
             hidden_from_sensory=np.zeros((1, W), dtype=np.complex128),
             hidden_from_mouth=np.zeros((1, W), dtype=np.complex128),
             within_register=np.zeros((R, P, P), dtype=np.complex128),
             excitability=exc, cubic=cubic, quintic=quintic, drive=drive,
             lateral_rate=2.0 * K.LATERAL_STRENGTH, lit_threshold=K.LIT_THRESHOLD, frozen_field=np.zeros((1, 1)),
             field_is_frozen=False, dt=K.DT, noise=None, noise_size=math.sqrt(2.0 * K.TEMP * K.DT), amp_max=K.AMP_MAX,
             steps_before=0, record_every=0, records=np.zeros((1, 1, n), dtype=np.complex128), n_recorded=0,
             feedforward_gain=K.FEEDFORWARD_GAIN, feedforward_floor=K.FEEDFORWARD_FLOOR, key_row_norms=key_row_norms,
             plasticity=0.0, key_length=math.sqrt(W) * K.INIT_PH, key_weight=np.ones(1), feedback_scale=1.0,
             tuned=np.zeros(H, dtype=np.bool_),
             use_sensory_from_hidden=True, use_mouth_from_hidden=True, use_hidden_from_sensory=True,
             use_hidden_from_mouth=True, mouth_from_mouth=np.zeros((1, 1), dtype=np.complex128),
             use_mouth_from_mouth=False,
             bank_state=bank_state, bank_in=np.zeros((1, 1), dtype=np.complex128), bank_rate=rate,
             bank_sd=np.sqrt(2.0 * K.TEMP * rate * K.DT), bank_cap=math.inf, bank_noise=None, use_bank=True,
             bank_reads_hidden=True, bank_channel=K.BANK_CHANNEL,
             bank_reg=np.tile(np.arange(R), BELLS).astype(np.int64), bank_scale=K.BANK_CEILING,
             bank_heat=2.0 * K.TEMP * K.DT, bank_hold=False,
             use_context=False, hidden_from_bank=np.zeros((1, 1), dtype=np.complex128), context_read=np.zeros(1),
             context_trace=np.zeros(1), context_length=0.0, context_plastic=False, bank_mean=np.zeros(Q, np.complex128),
             sensory_from_hidden_t=fb_t, mouth_from_hidden_t=mh_t, hidden_from_sensory_t=keys_t,
             hidden_from_mouth_t=hm_t, mouth_from_mouth_t=np.zeros((2, 1, 1)),
             answer_columns=mem_units.astype(np.int64), answer_rows=mem_units.astype(np.int64),
             sensory_from_sensory_t=np.zeros((2, 1, 1)), use_sensory_from_sensory=False,
             bank_target=bt_code)
    if ctx_dense:
        hfb = 0.02 * (rng.standard_normal((H, Q)) + 1j * rng.standard_normal((H, Q)))
        a.update(use_context=True, hidden_from_bank=hfb, context_read=np.full(Q, 0.1),
                 context_trace=np.ones(H), context_length=1.0)
    params = inspect.signature(dynamics._steps.py_func).parameters
    missing = [p for p, v in params.items() if p not in a and v.default is inspect.Parameter.empty]
    assert not missing, f"dynamics._steps has new required arguments: {missing}"
    return {k: v for k, v in a.items() if k in params}, dynamics


def time_numba(R, ctx_dense, budget):
    t0 = time.time()
    a, dynamics = numba_args(R, ctx_dense)
    build = time.time() - t0
    rng, bank_rng = np.random.default_rng(1), np.random.default_rng(2)
    n, Q = a["state"].shape[1], a["bank_state"].shape[1]

    def call(steps):
        t = time.perf_counter()
        noise = rng.standard_normal((steps, 2, 1, n))                   # as dynamics._draw_noise
        bank_noise = bank_rng.standard_normal((steps, 2, 1, Q))
        t_noise = time.perf_counter() - t
        a["noise"], a["bank_noise"] = noise, bank_noise
        t = time.perf_counter()
        dynamics._steps(**a)
        return t_noise, time.perf_counter() - t

    call(1)                                                             # compile (or load from the cache)
    tn, tk = call(2)
    per = (tn + tk) / 2
    steps = int(min(max(budget / max(per, 1e-9), 2), 20000))
    chunk = max(1, min(steps, 512, int(2e8 // (16 * (n + Q)))))         # bound the noise arrays' memory (~200 MB)
    done, t_noise, t_loop = 0, 0.0, 0.0
    while done < steps:
        c = min(chunk, steps - done)
        tn, tk = call(c)
        t_noise += tn
        t_loop += tk
        done += c
    finite = bool(np.isfinite(a["state"]).all())
    return {"steps": steps, "seconds": t_noise + t_loop, "noise_s": t_noise, "loop_s": t_loop, "build_s": build,
            "finite": finite}


def record(out, row):
    N = row["oscillators"]
    s = row["seconds"] / row["steps"]
    row.update({"ms_per_step": 1e3 * s, "steps_per_s": 1.0 / s, "osc_updates_per_s": N / s,
                "ms_per_presentation": 1e3 * s * PRESENTATION_STEPS, "rss_gb": rss_gb()})
    print(json.dumps({k: (round(v, 6) if isinstance(v, float) else v) for k, v in row.items()}), flush=True)
    with open(out, "a") as f:
        f.write(json.dumps(row) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--paths", default="numba,cpu64,cpu32,mps32")
    ap.add_argument("--R", default=",".join(str(r) for r in DEFAULT_R))
    ap.add_argument("--ctx", default="0,64")
    ap.add_argument("--budget", type=float, default=1.5)
    ap.add_argument("--max-osc", type=float, default=11e6)
    args = ap.parse_args()
    sizes = [int(r) for r in args.R.split(",")]
    ctxs = [int(c) for c in args.ctx.split(",")]
    for path in args.paths.split(","):
        for R in sizes:
            N = n_osc(R)
            if N > args.max_osc:
                continue
            for ctx in ctxs:
                base = {"path": path, "R": R, "oscillators": N, "ctx_fanin": ctx}
                try:
                    if path == "numba":
                        if ctx and R > 512:
                            continue                       # dense context columns: O(N^2) memory
                        res = time_numba(R, bool(ctx), args.budget)
                        base["ctx_fanin"] = "dense" if ctx else 0
                    elif path in ("cpu64", "cpu32"):
                        dtype = torch.float64 if path == "cpu64" else torch.float32
                        if path == "cpu64" and N > 2.1e6 and ctx:
                            continue
                        res = time_torch(R, torch.device("cpu"), dtype, ctx, args.budget)
                    elif path == "mps32":
                        res = time_torch(R, torch.device("mps"), torch.float32, ctx, args.budget)
                        torch.mps.empty_cache()
                    else:
                        raise ValueError(path)
                except (RuntimeError, MemoryError) as e:
                    print(json.dumps(dict(base, error=repr(e)[:300])), flush=True)
                    continue
                record(args.out, dict(base, **res))


if __name__ == "__main__":
    main()
