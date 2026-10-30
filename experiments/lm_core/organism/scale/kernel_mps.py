"""
THE STEP AS FOUR METAL KERNELS (MPS, float32): kernel.py's physics without the per-operation launch cost
======================================================================================================

kernel.py's eager step is ~150 small torch operations, each a GPU launch: below about 10^5 oscillators a step costs
~1.8 ms of launches whatever the size (bench.py). Here the same step (the scalable form: one key matrix, its mirror as
the feedback, the held input gain, answers for the answered units, 2 x 2 inner bonds, the tiled slots bank with lit-gated
channels, lit-only lateral and feedforward inhibition, sparse context columns, the frozen field, noise, the rail) is
four custom kernels (torch.mps.compile_shader), with the noise drawn INSIDE them (Philox-4x32-10 + Box-Muller, keyed by
(seed, step, unit), so no noise arrays exist):

  A  pass_hidden  one thread per hidden unit, ONE pass over its key row: the key current K s (times the gain) AND the
                  unit's share of the feedback conj(K)^T h (summed in the SIMD group and the threadgroup into one
                  partial per threadgroup); per register (the unit pair, exchanged by a SIMD shuffle): power, the bank
                  channel's gate and target, the lit power above threshold and the feedforward match above the floor,
                  summed into two global totals (one atomic add per threadgroup)
  B  reduce_fb    the feedback's partials summed (one threadgroup per output); zeroes the next step's totals
  C  bank         one thread per bell: z <- z + dt (g (target - z) - rate z) + sd noise
  D  units        one thread per unit: own drift + drive + couplings (feedback, answers, key current, the answers'
                  mirror, inner bonds, context columns on the NEW bells), inhibition from the totals, the step, noise,
                  the rail; written to the other state buffer (the step reads only the old state)
Not here: plasticity (the tuning window), the quiet registers' mean field E, the mouth's transient coupling (use
kernel.py for those runs). One copy (B = 1).

validate_fused() runs it with FED noise (the same standard normals given to kernel.py's float32 MPS step) and reports the
difference; bench() measures steps per second.
"""
from __future__ import annotations

import math

import numpy as np
import torch

from . import kernel as K

SOURCE = r"""
#include <metal_stdlib>
using namespace metal;

// fp: 0 dt, 1 noise_size, 2 amp_max, 3 lit, 4 lateral_rate, 5 ff_gain, 6 ff_floor, 7 fb_scale, 8 bank_channel,
//     9 bank_scale, 10 bank_heat, 11 mouth_noise_scale, 12..17 bell rate per group, 18..23 bell sd^2 per group
// ip: 0 W, 1 R, 2 H, 3 n, 4 Q, 5 A, 6 F, 7 keys_on, 8 mouth_on, 9 bank_on (not held), 10 use_frozen, 11 use_ctx,
//     12 fed_noise, 13 groups (threadgroups of pass_hidden), 14 seed_lo, 15 seed_hi, 16 bells_per_slot, 17 key_gain,
//     18 drift_rate (THE RATE STEP, DESIGN 11.145: the hidden units' own drift as a factor exp(dt x))

inline uint4 philox10(uint4 c, uint2 k) {
    const uint M0 = 0xD2511F53u, M1 = 0xCD9E8D57u, W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; r++) {
        uint lo0 = M0 * c.x, hi0 = mulhi(M0, c.x);
        uint lo1 = M1 * c.z, hi1 = mulhi(M1, c.z);
        c = uint4(hi1 ^ c.y ^ k.x, lo1, hi0 ^ c.w ^ k.y, lo0);
        k += uint2(W0, W1);
    }
    return c;
}

inline float2 gauss2(uint4 r) {
    float u1 = (float(r.x) + 0.5f) * 2.3283064365386963e-10f;
    float u2 = (float(r.y) + 0.5f) * 2.3283064365386963e-10f;
    float rad = sqrt(-2.0f * log(u1));
    float c;
    float s = sincos(6.283185307179586f * u2, c);
    return float2(rad * c, rad * s);
}

inline float2 cmul(float2 a, float2 b) { return float2(a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x); }

kernel void pass_hidden(device const float2* U [[buffer(0)]], device const float* KT [[buffer(1)]],
                        device const float* gain [[buffer(2)]], device const float* knorm [[buffer(3)]],
                        device float2* cur [[buffer(4)]], device float* partials [[buffer(5)]],
                        device float* reg_above [[buffer(6)]], device float2* reg_target [[buffer(7)]],
                        device float* reg_gate [[buffer(8)]], device atomic_float* totals [[buffer(9)]],
                        device const float* fp [[buffer(10)]], device const int* ip [[buffer(11)]],
                        constant int& step [[buffer(12)]],
                        uint k [[thread_position_in_grid]], uint tid [[thread_position_in_threadgroup]],
                        uint tgsize [[threads_per_threadgroup]], uint gid [[threadgroup_position_in_grid]],
                        uint lane [[thread_index_in_simdgroup]], uint sg [[simdgroup_index_in_threadgroup]]) {
    threadgroup float2 S[64];
    threadgroup float2 part[8][64];
    threadgroup float tsum[2][8];
    const int W = ip[0], H = ip[2];
    for (uint j = tid; j < (uint)W; j += tgsize) S[j] = U[j];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    float ss = 0.0f;
    for (int j = 0; j < W; j++) ss += dot(S[j], S[j]);
    float size = sqrt(ss);
    bool valid = k < (uint)H;
    float2 h = valid ? U[2 * W + k] : float2(0.0f);
    float2 c = float2(0.0f);
    for (int j = 0; j < W; j++) {
        float kr = valid ? KT[j * H + k] : 0.0f;
        float ki = valid ? KT[(W + j) * H + k] : 0.0f;
        float2 s = S[j];
        c += float2(kr * s.x - ki * s.y, kr * s.y + ki * s.x);
        float2 v = float2(kr * h.x + ki * h.y, kr * h.y - ki * h.x);     // conj(K_kj) h_k
        v = simd_sum(v);
        if (lane == 0) part[sg][j] = v;
    }
    float g = (valid && ip[17]) ? gain[k] : 1.0f;
    float2 cg = c * g;
    if (valid) cur[k] = cg;
    float ratio = valid ? length(cg) / (knorm[k] * size + 1e-12f) : 0.0f;
    float2 hp = simd_shuffle_xor(h, 1);
    float rp = simd_shuffle_xor(ratio, 1);
    float above = 0.0f, excess = 0.0f;
    if (valid && (k & 1u) == 0u) {
        uint m = k >> 1;
        float power = dot(h, h) + dot(hp, hp);
        above = max(power - fp[3], 0.0f);
        reg_above[m] = above;
        reg_gate[m] = power > fp[3] ? fp[8] * (power - fp[3]) : 0.0f;
        float2 t = h + hp;
        reg_target[m] = fp[9] * t / max(length(t), 1e-30f);
        excess = max((ratio + rp) * 0.5f - fp[6], 0.0f);
    }
    float sa = simd_sum(above), se = simd_sum(excess);
    if (lane == 0) { tsum[0][sg] = sa; tsum[1][sg] = se; }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    uint nsg = (tgsize + 31) / 32;
    for (uint j = tid; j < (uint)W; j += tgsize) {
        float2 acc = float2(0.0f);
        for (uint q = 0; q < nsg; q++) acc += part[q][j];
        partials[gid * 2 * W + 2 * j] = acc.x;
        partials[gid * 2 * W + 2 * j + 1] = acc.y;
    }
    if (tid == 0) {
        float a = 0.0f, e = 0.0f;
        for (uint q = 0; q < nsg; q++) { a += tsum[0][q]; e += tsum[1][q]; }
        int b = int(step & 1);
        atomic_fetch_add_explicit(&totals[2 * b], a, memory_order_relaxed);
        atomic_fetch_add_explicit(&totals[2 * b + 1], e, memory_order_relaxed);
    }
}

kernel void reduce_fb(device const float* partials [[buffer(0)]], device float* fb [[buffer(1)]],
                      device atomic_float* totals [[buffer(2)]], device const int* ip [[buffer(3)]],
                      constant int& step [[buffer(4)]],
                      uint j [[threadgroup_position_in_grid]], uint tid [[thread_position_in_threadgroup]],
                      uint tgsize [[threads_per_threadgroup]], uint lane [[thread_index_in_simdgroup]],
                      uint sg [[simdgroup_index_in_threadgroup]]) {
    threadgroup float t[8];
    const int W = ip[0], G = ip[13];
    float acc = 0.0f;
    for (int g = tid; g < G; g += tgsize) acc += partials[g * 2 * W + j];
    acc = simd_sum(acc);
    if (lane == 0) t[sg] = acc;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if (tid == 0) {
        float s = 0.0f;
        for (uint q = 0; q < (tgsize + 31) / 32; q++) s += t[q];
        fb[j] = s;
        if (j == 0) {
            int nb = 1 - int(step & 1);                     // the next step's totals start at zero
            atomic_store_explicit(&totals[2 * nb], 0.0f, memory_order_relaxed);
            atomic_store_explicit(&totals[2 * nb + 1], 0.0f, memory_order_relaxed);
        }
    }
}

kernel void bank(device float2* Z [[buffer(0)]], device const float* reg_gate [[buffer(1)]],
                 device const float2* reg_target [[buffer(2)]], device const float* fp [[buffer(3)]],
                 device const int* ip [[buffer(4)]], device const float* fed [[buffer(5)]],
                 constant int& step [[buffer(6)]], uint q [[thread_position_in_grid]]) {
    const int Q = ip[4], R = ip[1];
    if (q >= (uint)Q || ip[9] == 0) return;
    int grp = int(q) / R, m = int(q) - grp * R;
    float gt = reg_gate[m];
    float2 t = reg_target[m], z = Z[q];
    float dt = fp[0], rate = fp[12 + grp];
    float sd = sqrt(fp[18 + grp] + fp[10] * gt);
    float2 nz;
    if (ip[12]) nz = float2(fed[q], fed[Q + q]);
    else nz = gauss2(philox10(uint4(q, uint(step), 1u, 0u), uint2(uint(ip[14]), uint(ip[15]))));
    z = (z + dt * (gt * (t - z) - rate * z)) + sd * nz;
    Z[q] = z;
}

kernel void units(device const float2* U [[buffer(0)]], device float2* Un [[buffer(1)]],
                  device const float2* cur [[buffer(2)]], device const float* fb [[buffer(3)]],
                  device const float* reg_above [[buffer(4)]], device const float* totals [[buffer(5)]],
                  device const float* exc [[buffer(6)]], device const float2* drive [[buffer(7)]],
                  device const float2* within [[buffer(8)]], device const int* ans_idx [[buffer(9)]],
                  device const float* MHT [[buffer(10)]], device const int* ans_unit [[buffer(11)]],
                  device const int* ctx_idx [[buffer(12)]], device const float2* ctx_w [[buffer(13)]],
                  device const float2* Z [[buffer(14)]], device const float* frozen [[buffer(15)]],
                  device const float* fp [[buffer(16)]], device const int* ip [[buffer(17)]],
                  device const float* fed [[buffer(18)]], constant int& step [[buffer(19)]],
                  uint i [[thread_position_in_grid]]) {
    const int W = ip[0], n = ip[3], A = ip[5], F = ip[6];
    if (i >= (uint)n) return;
    float dt = fp[0];
    float2 w = U[i];
    float a2 = dot(w, w);
    bool hidden = i >= (uint)(2 * W);
    float cub = hidden ? 1.0f : -1.0f, qui = hidden ? 1.0f : 0.0f;
    float x = (exc[i] + cub * a2) - (qui * a2) * a2;
    float2 p = x * w;
    float shrink = 1.0f;
    if (!hidden) p += drive[i];
    if (i < (uint)W) {
        p += fp[7] * float2(fb[2 * i], fb[2 * i + 1]);
    } else if (!hidden) {
        if (ip[8]) {                                         // the answers: mouth <- answered units
            int j = int(i) - W;
            float2 acc = float2(0.0f);
            for (int c = 0; c < A; c++) {
                float2 mh = float2(MHT[j * A + c], MHT[(W + j) * A + c]);
                acc += cmul(mh, U[2 * W + ans_unit[c]]);
            }
            p += acc;
        }
    } else {
        int k = int(i) - 2 * W, m = k >> 1, a = k & 1;
        float2 acc = ip[7] ? cur[k] : float2(0.0f);
        if (ip[8] && ans_idx[k] >= 0) {                      // the answers' mirror: answered unit <- mouth
            int c = ans_idx[k];
            float2 hm = float2(0.0f);
            for (int j = 0; j < W; j++) {
                float2 mh = float2(MHT[j * A + c], -MHT[(W + j) * A + c]);   // conj(MH[j, c])
                hm += cmul(mh, U[W + j]);
            }
            acc += hm;
        }
        acc += cmul(within[m * 4 + a * 2], U[2 * W + 2 * m]) + cmul(within[m * 4 + a * 2 + 1], U[2 * W + 2 * m + 1]);
        if (ip[11]) {                                        // context columns: other slots' bells (new state)
            float2 cx = float2(0.0f);
            for (int f = 0; f < F; f++) cx += cmul(ctx_w[k * F + f], Z[ctx_idx[k * F + f]]);
            acc += cx;
        }
        p += acc;
        int b = int(step & 1);
        float inh = ip[10] ? frozen[k] : fp[4] * (totals[2 * b] - reg_above[m]);
        inh += fp[5] * totals[2 * b + 1];
        shrink = exp(-dt * inh);
    }
    float2 wn = (hidden && ip[18]) ? (w * exp(dt * x) + dt * (p - x * w)) * shrink   // THE RATE STEP (11.145)
                                   : (w + dt * p) * shrink;
    float2 nz;
    if (ip[12]) nz = float2(fed[i], fed[n + i]);
    else nz = gauss2(philox10(uint4(i, uint(step), 0u, 0u), uint2(uint(ip[14]), uint(ip[15]))));
    if (i >= (uint)W && !hidden) nz *= fp[11];
    wn += fp[1] * nz;
    float l2 = dot(wn, wn);
    if (l2 > fp[2] * fp[2]) wn *= fp[2] / sqrt(l2);
    Un[i] = wn;
}
"""

_LIB = None


def library():
    global _LIB
    if _LIB is None:
        _LIB = torch.mps.compile_shader(SOURCE)
    return _LIB


class Fused:
    """kernel.py's Net (scalable form: fb_mode "mirror", the tiled bank, B = 1, no plasticity, no E, no mouth coupling)
    stepped by the four kernels. State: two unit buffers (float2) and the bells (float2)."""
    GROUP = 256

    def __init__(self, net: K.Net, st: K.State, seed=0, fed_noise=False):
        assert net.device.type == "mps" and net.dtype == torch.float32 and net.B == 1
        assert net.fb_mode in ("mirror", "off") and net.E_cat is None and net.MM_cat is None
        assert net.plasticity == 0.0 and net.bank is not None and net.bank.slot is None
        self.lib = library()
        dev = net.device
        f32 = dict(device=dev, dtype=torch.float32)
        i32 = dict(device=dev, dtype=torch.int32)
        W, R, H, n = net.W, net.R, net.H, net.n
        Q = st.zr.shape[1]
        A = 0 if net.ans_cols is None else int(net.ans_cols.numel())
        F = 0 if net.ctx is None else int(net.ctx.idx.shape[1])
        self.W, self.R, self.H, self.n, self.Q, self.A, self.F = W, R, H, n, Q, A, F
        self.groups = -(-H // self.GROUP)
        self.U = [torch.stack([st.ur[0], st.ui[0]], -1).contiguous(), torch.empty(n, 2, **f32)]
        self.Z = torch.stack([st.zr[0], st.zi[0]], -1).contiguous()
        self.KT = (net.key_cat.T.contiguous() if net.key_cat is not None else torch.zeros(2 * W, max(H, 1), **f32))
        self.gain = net.key_gain.contiguous() if net.key_gain is not None else torch.ones(H, **f32)
        self.knorm = (net.key_norm.contiguous() if net.key_norm is not None
                      else torch.sqrt((self.KT.T * self.KT.T).sum(1)).contiguous())
        self.cur = torch.zeros(H, 2, **f32)
        self.partials = torch.zeros(self.groups, 2 * W, **f32)
        self.reg_above = torch.zeros(R, **f32)
        self.reg_target = torch.zeros(R, 2, **f32)
        self.reg_gate = torch.zeros(R, **f32)
        self.totals = torch.zeros(4, **f32)
        self.fb = torch.zeros(2 * W, **f32)
        self.exc = net.exc[0].contiguous()
        drive = torch.zeros(2 * W, 2, **f32)
        if net.drive_r is not None:
            drive[:, 0], drive[:, 1] = net.drive_r[0], net.drive_i[0]
        self.drive = drive
        self.within = (torch.stack([net.win_r, net.win_i], -1).reshape(R, 4, 2).contiguous()
                       if net.win_r is not None else torch.zeros(R, 4, 2, **f32))
        ans_idx = torch.full((H,), -1, **i32)
        if A:
            ans_idx[net.ans_cols.long()] = torch.arange(A, **i32)
            self.MHT = net.mh_cat.T.contiguous()
            self.ans_unit = net.ans_cols.to(torch.int32).contiguous()
            # the answers' mirror must be the Hermitian conjugate (the organism's C is Hermitian)
            mirror = torch.cat([net.mh_cat[:, :W], -net.mh_cat[:, W:]], 1)
            assert net.hm_cat is None or torch.allclose(net.hm_cat, mirror), "hm must be conj(mh)^T"
        else:
            self.MHT = torch.zeros(1, **f32)
            self.ans_unit = torch.zeros(1, **i32)
        self.ans_idx = ans_idx
        if F:
            self.ctx_idx = net.ctx.idx.to(torch.int32).contiguous()
            self.ctx_w = torch.stack([net.ctx.w_r, net.ctx.w_i], -1).contiguous()
        else:
            self.ctx_idx, self.ctx_w = torch.zeros(1, **i32), torch.zeros(1, 2, **f32)
        self.frozen = net.frozen[0].contiguous() if net.frozen is not None else torch.zeros(1, **f32)
        b = net.bank
        bpr = Q // R
        rates = b.rate.reshape(bpr, R)[:, 0]
        sd2 = (b.sd.reshape(bpr, R)[:, 0]) ** 2
        fp = torch.zeros(24, dtype=torch.float32)
        fp[:12] = torch.tensor([net.dt, net.noise_size, net.amp_max, net.lit, net.lateral_rate, net.ff_gain,
                                net.ff_floor, net.fb_scale if net.fb_mode == "mirror" else 0.0, b.channel, b.scale,
                                b.heat, net.mouth_noise_scale])
        fp[12:12 + bpr] = rates.cpu()
        fp[18:18 + bpr] = sd2.cpu()
        self.fp = fp.to(dev)
        ip = torch.tensor([W, R, H, n, Q, A, F, int(net.key_on and net.key_cat is not None), int(A > 0),
                           int(not b.hold), int(net.frozen is not None), int(F > 0), int(fed_noise), self.groups,
                           seed & 0xFFFFFFFF, (seed >> 32) & 0x7FFFFFFF, bpr, int(net.key_gain is not None),
                           int(getattr(net, "drift_rate", False))],
                          dtype=torch.int32)
        self.ip = ip.to(dev)
        self.fed = torch.zeros(1, **f32)
        self.fed_bank = torch.zeros(1, **f32)
        self.t = 0
        self.cur_buf = 0

    def step(self, nz=None, bz=None):
        """One step. With fed noise: nz (2, n), bz (2, Q) float32 MPS tensors of standard normals."""
        L, G = self.lib, self.GROUP
        U0, U1 = self.U[self.cur_buf], self.U[1 - self.cur_buf]
        t = self.t
        fed = nz.contiguous() if nz is not None else self.fed
        fed_b = bz.contiguous() if bz is not None else self.fed_bank
        L.pass_hidden(U0, self.KT, self.gain, self.knorm, self.cur, self.partials, self.reg_above, self.reg_target,
                      self.reg_gate, self.totals, self.fp, self.ip, t, threads=self.groups * G, group_size=G)
        L.reduce_fb(self.partials, self.fb, self.totals, self.ip, t, threads=2 * self.W * G, group_size=G)
        L.bank(self.Z, self.reg_gate, self.reg_target, self.fp, self.ip, fed_b, t, threads=self.Q)
        L.units(U0, U1, self.cur, self.fb, self.reg_above, self.totals, self.exc, self.drive, self.within,
                self.ans_idx, self.MHT, self.ans_unit, self.ctx_idx, self.ctx_w, self.Z, self.frozen, self.fp,
                self.ip, fed, t, threads=self.n)
        self.cur_buf = 1 - self.cur_buf
        self.t += 1

    def run(self, steps):
        for _ in range(steps):
            self.step()

    def state(self):
        u = self.U[self.cur_buf].cpu().double().numpy()
        z = self.Z.cpu().double().numpy()
        return u[:, 0] + 1j * u[:, 1], z[:, 0] + 1j * z[:, 1]


def validate_fused(R=512, steps=300, ctx_fanin=16, seed=0):
    """The fused kernels against kernel.py's eager float32 MPS step on the same Net, fed the same noise, from the same
    state: the max difference of units and bells along the way, and the drift of the lit register."""
    from .bench import bench_net
    dev = torch.device("mps")
    net, st, gen = bench_net(R, dev, torch.float32, ctx_fanin, seed=seed)
    W = net.W
    net.hm_cat = torch.cat([net.mh_cat[:, :W], -net.mh_cat[:, W:]], 1)      # the Hermitian mirror of the answers
    fused = Fused(net, K.State(ur=st.ur.clone(), ui=st.ui.clone(), zr=st.zr.clone(), zi=st.zi.clone()),
                  fed_noise=True)
    eager = K.Kernel(net)
    Q = st.zr.shape[1]
    rows = []
    with torch.inference_mode():
        for t in range(steps):
            nz = torch.randn(2, 1, net.n, generator=gen, device=dev)
            bz = torch.randn(2, 1, Q, generator=gen, device=dev)
            eager.step(st, nz[0], nz[1], bz[0], bz[1])
            fused.step(nz[:, 0, :], bz[:, 0, :])
            if (t + 1) % 50 == 0:
                u, z = fused.state()
                ue = st.ur[0].cpu().double().numpy() + 1j * st.ui[0].cpu().double().numpy()
                ze = st.zr[0].cpu().double().numpy() + 1j * st.zi[0].cpu().double().numpy()
                h, he = u[2 * W:], ue[2 * W:]
                pw = (np.abs(h) ** 2).reshape(-1, 2).sum(1)
                pwe = (np.abs(he) ** 2).reshape(-1, 2).sum(1)
                rows.append({"step": t + 1, "units": float(np.max(np.abs(u - ue))), "bells": float(np.max(np.abs(z - ze))),
                             "units_scale": float(np.max(np.abs(ue))), "lit_fused": int(np.argmax(pw)),
                             "lit_eager": int(np.argmax(pwe)), "max_power": float(pwe.max())})
    return rows


def noise_check(n=1 << 20, seed=1):
    """The in-kernel normals: mean, variance, and the tail, from one bank step of a large bank with g = 0, rate 0, z 0."""
    dev = torch.device("mps")
    lib = library()
    Q = n
    Z = torch.zeros(Q, 2, device=dev)
    fp = torch.zeros(24, device=dev)
    fp[0] = 1.0
    fp[18:24] = 1.0                                          # sd^2 = 1 for every group: z = the normals
    ip = torch.tensor([64, Q, 2 * Q, 2 * Q, Q, 0, 0, 0, 0, 1, 0, 0, 0, 1, seed, 0, 1, 0, 0], dtype=torch.int32,
                      device=dev)
    lib.bank(Z, torch.zeros(Q, device=dev), torch.zeros(Q, 2, device=dev), fp, ip, torch.zeros(1, device=dev), 3,
             threads=Q)
    z = Z.cpu().double().numpy().ravel()
    return {"mean": float(z.mean()), "var": float(z.var()), "frac_above_3": float(np.mean(np.abs(z) > 3.0)),
            "expected_frac_above_3": 0.0026998}


def bench(R_list=(64, 512, 4096, 16384, 65536, 125000, 250000, 625000, 1250000), ctx_list=(0, 64), budget=1.5,
          out=None):
    import json
    import time
    from .bench import bench_net, n_osc, PRESENTATION_STEPS, rss_gb
    dev = torch.device("mps")
    for R in R_list:
        for ctx in ctx_list:
            net, st, gen = bench_net(R, dev, torch.float32, ctx)
            net.hm_cat = torch.cat([net.mh_cat[:, :net.W], -net.mh_cat[:, net.W:]], 1)
            f = Fused(net, st, seed=R)
            del net, st
            f.run(5)
            torch.mps.synchronize()
            t0 = time.perf_counter()
            f.run(20)
            torch.mps.synchronize()
            per = (time.perf_counter() - t0) / 20
            steps = int(min(max(budget / per, 20), 20000))
            t0 = time.perf_counter()
            f.run(steps)
            torch.mps.synchronize()
            s = (time.perf_counter() - t0) / steps
            u, _ = f.state()
            N = n_osc(R)
            row = {"path": "fused", "R": R, "oscillators": N, "ctx_fanin": ctx, "steps": steps, "seconds": s * steps,
                   "ms_per_step": 1e3 * s, "steps_per_s": 1.0 / s, "osc_updates_per_s": N / s,
                   "ms_per_presentation": 1e3 * s * PRESENTATION_STEPS, "finite": bool(np.isfinite(u).all()),
                   "device_gb": torch.mps.driver_allocated_memory() / 1e9, "rss_gb": rss_gb()}
            print(json.dumps(row), flush=True)
            if out:
                with open(out, "a") as fh:
                    fh.write(json.dumps(row) + "\n")
            del f
            torch.mps.empty_cache()


if __name__ == "__main__":
    import sys
    torch.set_num_threads(1)
    what = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if what == "validate":
        print(noise_check())
        for r in validate_fused():
            print(r)
    else:
        bench(out=sys.argv[2] if len(sys.argv) > 2 else None)
