"""
THE ORGANISM'S EQUATION OF MOTION AS A VECTORIZED STEP (torch)
=============================================================

dynamics._steps (numba) advances the body one unit at a time, one step at a time. This file advances EVERY unit of
every copy by one step as a handful of tensor operations, so the same physics runs on Apple's GPU (MPS, float32) or on
the CPU (float64, to check it against _steps). It is only the physics: nothing here learns from reward, files or
decides. The switches are the ones dynamics._run hands the step loop; validate.py feeds this kernel exactly what
_steps receives and checks the two trajectories agree.

ONE STEP, in the order _steps takes it (dynamics.py's header explains every term):
  0. THE SLOTS BANK (lit-gated channels). Each slot m (register) has a gate g_m = channel x max(A_m - lit, 0) (A_m: its
     power, the lit test inhibition uses; times its resource x_m under strike depression, which then wears down) and
     a target, the slot's phase at the ceiling: bank_scale x (sum of its units) / |sum|. Every bell q of slot m:
         z_q <- z_q + dt (g_m (target_m - z_q) - rate_q z_q) + sd_q (noise),   sd_q^2 = bank_sd_q^2 + heat g_m
     (quiet slots: g = 0), then the optional amplitude cap. The bank does not move when held.
  1. Each unit's own drift (exc + cubic |w|^2 - quintic |w|^4) w, plus the drive from outside (the cue clamp on the
     senses, the learning nudge on the mouth).
  2. The couplings (complex, Hermitian in the body; here as blocks):
       senses  <- hidden units      the feedback F h   (F = C[senses, hidden]; with fb_mode "mirror", F = fb conj(K)^T)
       senses  <- senses            E s, the quiet registers' mean field (active-set runs only)
       mouth   <- answered units    the answers
       mouth   <- mouth             a transient coupling (mouth_avoid)
       hidden  <- senses            the keys: K s, times each unit's held input gain (context_mode "gain")
       answered units <- mouth      the answers' mirror
       within each register         the 2 x 2 inner bonds
       hidden  <- other slots' bells   the CONTEXT COLUMNS: sum over bells q of other slots of
                                    ctx[k, q] context_read[q] (z_q - bank_mean_q); dense (the organism's layout,
                                    registers x bank: O(N^2)) or SPARSE with a fixed fan-in (each unit hears F bells)
  3. Inhibition (hidden units): lit-only lateral, 2 LATERAL_STRENGTH x (the lit power of every OTHER register), or the
     frozen field of the learning rule's measurement windows; plus feedforward, gain x sum over registers of
     max(match_m - floor, 0), match_m the mean over m's units of |key current| / (|key row| |senses|).
  4. The step: senses and mouth w <- w + dt push; hidden w <- (w + dt push) exp(-dt inhibition).
  5. Thermal noise (sqrt(2 T dt) per part; the mouth's scaled by its heat), then the AMP_MAX rail.
  6. With plasticity > 0, the Hebbian trace: every unit of a lit register moves its key along w_k conj(senses), at the
     key length (dynamics.py, THE HEBBIAN TRACE). The context columns' own trace (context_plastic) is not implemented.

REPRESENTATION. Complex numbers are kept as pairs of real tensors (re, im): float64 on the CPU, float32 on MPS (MPS has
no float64). Every big coupling block is stored as ONE real matrix [Re | Im] (rows x 2 width), so that a complex
matrix-vector product is one real matrix multiply that reads the block once (the cost of a step at scale is reading
the keys: twice per step, once for the key current and once for the feedback). Long reductions (the feedback, summed
over every hidden unit) are cut into chunks on MPS, whose matrix multiply is slow when the output is tiny.

WHAT IS NOT BIT-IDENTICAL TO _steps. _steps adds every sum term by term in a fixed order; here the sums are matrix
multiplies (Accelerate's BLAS on the CPU) and torch reductions, and exp / hypot come from torch's vectorized math.
float64 results therefore agree with _steps to rounding (validate.py measures how close over thousands of steps), not
bit for bit.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import torch

from ..body import AMP_MAX, DT, EXCITABILITY_HIDDEN, EXCITABILITY_IO, INIT_PH, TEMP, CUBIC_HIDDEN, QUINTIC_HIDDEN

LATERAL_STRENGTH = 4.0            # substrate.LATERAL_STRENGTH (copied: importing substrate pulls in numba)
LIT_THRESHOLD = 2 * 0.526 ** 2    # substrate.LIT_THRESHOLD
REDUCE_CHUNKS = 250               # MPS: a long reduction (over all hidden units) is cut into this many pieces


def pick_device(name: str | None = None) -> torch.device:
    if name is None:
        name = "mps" if torch.backends.mps.is_available() else "cpu"
    return torch.device(name)


def default_dtype(device: torch.device) -> torch.dtype:
    return torch.float32 if device.type == "mps" else torch.float64


def _tensor(x, device, dtype):
    return torch.as_tensor(np.ascontiguousarray(x), dtype=dtype).to(device)


def _cat_block(block, device, dtype):
    """A complex (rows, cols) block as one real (rows, 2 cols) tensor [Re | Im]."""
    block = np.asarray(block)
    return _tensor(np.concatenate([block.real, block.imag], axis=1), device, dtype)


def _sync(device):
    if device.type == "mps":
        torch.mps.synchronize()


# =====================================================================================================================
# The structures: what a run holds fixed (Net, Bank, Context) and what moves (State)
# =====================================================================================================================
@dataclass
class Bank:
    """The slots bank's constants for one run. Bell q belongs to slot `slot[q]` (a position among the simulated
    registers; -1: a slot that is not simulated, seen as quiet). slot=None means the organism's tiled layout:
    bell q -> slot q mod R (organism._grow_bank: bank_slot = tile(arange(R), rates))."""
    rate: torch.Tensor            # (Q,) per time unit
    sd: torch.Tensor              # (Q,) the quiet noise size per step, sqrt(2 T rate dt)
    slot: torch.Tensor | None     # (Q,) long, or None (tiled)
    channel: float
    scale: float                  # the ceiling (the target's amplitude)
    heat: float                   # 2 T dt: the channel's extra noise variance per unit of g
    hold: bool = False
    cap: float = math.inf
    mean_r: torch.Tensor | None = None   # (Q,) bank_mean (the context columns read z - bank_mean)
    mean_i: torch.Tensor | None = None
    resource_use: float = 0.0     # strike depression (the resource itself is in State)


@dataclass
class Context:
    """The context columns (hidden <- other slots' bells), context_read folded into the weights. dense: (H, 2Q)
    [Re | Im] with every unit's own slot's bells zeroed. sparse: idx (H, F) bells, weights (H, F)."""
    dense_cat: torch.Tensor | None = None
    idx: torch.Tensor | None = None
    w_r: torch.Tensor | None = None
    w_i: torch.Tensor | None = None


@dataclass
class Net:
    """Everything one run holds fixed, on one device and dtype. Units are ordered [senses (W) | mouth (W) | hidden
    (R x P)], as in _steps (only the simulated registers)."""
    W: int
    R: int
    P: int
    B: int
    device: torch.device
    dtype: torch.dtype
    exc: torch.Tensor                    # (B, n): excitability, this run's offset included
    cubic: torch.Tensor                  # (n,)
    quintic: torch.Tensor                # (n,)
    drive_r: torch.Tensor | None         # (B, 2W): the cue clamp (senses) and the nudge (mouth); None: no drive
    drive_i: torch.Tensor | None
    key_cat: torch.Tensor | None         # (H, 2W) keys [Re K | Im K]; None: switched off and not read
    key_on: bool                         # do the keys push the hidden units (use_hidden_from_sensory)
    key_gain: torch.Tensor | None        # (H,) the held input gain on the key current (None: 1)
    key_norm: torch.Tensor | None        # (H,) |gained key row|, for the feedforward match
    fb_mode: str                         # "off", "explicit" (fb_cat = [Re F^T | Im F^T]) or "mirror" (F = fb conj K^T)
    fb_cat: torch.Tensor | None
    fb_scale: float
    ans_cols: torch.Tensor | None        # (A,) answered hidden units (mouth <- hidden)
    mh_cat: torch.Tensor | None          # (A, 2W) [Re MH^T | Im MH^T]
    ans_rows: torch.Tensor | None        # (A2,) hidden units that hear the mouth
    hm_cat: torch.Tensor | None          # (A2, 2W) [Re HM | Im HM]
    win_r: torch.Tensor | None           # (R, P, P) within-register bonds
    win_i: torch.Tensor | None
    E_cat: torch.Tensor | None           # (W, 2W) the quiet registers' mean field on the senses
    MM_cat: torch.Tensor | None          # (W, 2W) the mouth's transient coupling
    lateral_rate: float
    lit: float
    frozen: torch.Tensor | None          # (B, H) the frozen inhibition field, or None (live)
    ff_gain: float
    ff_floor: float
    noise_size: float
    mouth_noise_scale: float             # used only when the kernel draws its own noise
    amp_max: float
    dt: float
    bank: Bank | None
    ctx: Context | None
    plasticity: float = 0.0
    key_length: float = 0.0
    key_weight: torch.Tensor | None = None   # (H,)
    plastic_fb_scale: float = 0.0
    record_every: int = 0
    drift_rate: bool = False                 # THE RATE STEP (dynamics.py; DESIGN 11.145): hidden own drift as exp(dt x)

    @property
    def H(self):
        return self.R * self.P

    @property
    def n(self):
        return 2 * self.W + self.H


@dataclass
class State:
    """What moves: the units (B, n) and the bells (B, Q) as (re, im), and the slots' resources (strike depression)."""
    ur: torch.Tensor
    ui: torch.Tensor
    zr: torch.Tensor | None = None
    zi: torch.Tensor | None = None
    resource: torch.Tensor | None = None     # (R,)
    tuned: torch.Tensor | None = None        # (H,) bool: units whose key the trace moved

    def numpy(self):
        """(units (B, n) complex128, bells (B, Q) complex128 or None)."""
        u = self.ur.cpu().double().numpy() + 1j * self.ui.cpu().double().numpy()
        z = None if self.zr is None else self.zr.cpu().double().numpy() + 1j * self.zi.cpu().double().numpy()
        return u, z


# =====================================================================================================================
# Complex products on (re, im) pairs
# =====================================================================================================================
def _rows_times(x_r, x_i, block_cat):
    """(B, cols) complex x times every row of a block: out[b, k] = sum_j M[k, j] x[b, j], M = block_cat's complex
    rows. One real matrix multiply, reading the block once. Returns (re, im), each (B, rows)."""
    B = x_r.shape[0]
    X = torch.cat([torch.cat([x_r, -x_i], 1), torch.cat([x_i, x_r], 1)], 0)       # (2B, 2 cols)
    Y = X @ block_cat.T                                                            # (2B, rows)
    return Y[:B], Y[B:]


def _reduce_rows(h_r, h_i, block_cat, chunked):
    """Y = [h_r; h_i] @ block_cat, (2B, 2 cols): the four real products sum_k h[b, k] (Re or Im) block[k, :]. Long
    reductions over k are cut into chunks (bmm, then a sum) when `chunked`."""
    Hk = block_cat.shape[0]
    Hs = torch.cat([h_r, h_i], 0)                                                  # (2B, rows)
    if chunked and Hk >= 4 * REDUCE_CHUNKS * 64:
        C = REDUCE_CHUNKS
        size = -(-Hk // C)
        pad = size * C - Hk
        if pad:
            Hs = torch.nn.functional.pad(Hs, (0, pad))
            block_cat = torch.nn.functional.pad(block_cat, (0, 0, 0, pad))
        return torch.bmm(Hs.view(Hs.shape[0], C, size).transpose(0, 1), block_cat.view(C, size, -1)).sum(0)
    return Hs @ block_cat


def _columns_times(h_r, h_i, block_cat, chunked, mirror=False):
    """out = F h for F given by its transpose's rows: block_cat = [Re F^T | Im F^T] (rows = h's length). With mirror,
    block_cat holds K and F = conj(K)^T. Returns (re, im), each (B, cols)."""
    B = h_r.shape[0]
    W = block_cat.shape[1] // 2
    Y = _reduce_rows(h_r, h_i, block_cat, chunked)
    rr, ri, ir, ii = Y[:B, :W], Y[:B, W:], Y[B:, :W], Y[B:, W:]   # h_r Re, h_r Im, h_i Re, h_i Im
    if mirror:
        return rr + ii, ir - ri
    return rr - ii, ir + ri


# =====================================================================================================================
# The kernel
# =====================================================================================================================
class Kernel:
    """Advances a State under a Net. kernel.run(state, steps) or kernel.step(state, noise, bank_noise)."""

    def __init__(self, net: Net):
        self.net = net
        dev, dt_ = net.device, net.dtype
        self.tiny = 1e-300 if dt_ == torch.float64 else float(torch.finfo(dt_).tiny)
        self.rail_safe = (net.amp_max * (1.0 - 1e-9)) ** 2
        self.chunked = dev.type == "mps"
        self.check_rail = dev.type == "cpu"         # MPS: never sync to ask; always apply the (rarely active) rail
        b = net.bank
        if b is not None:
            self.bank_sd2 = b.sd * b.sd
            self.cap_safe = (b.cap * (1.0 - 1e-9)) ** 2 if math.isfinite(b.cap) else math.inf
            if b.slot is not None:
                slot = b.slot.clone()
                slot[slot < 0] = net.R                 # quiet slots read a padded zero gate and target
                self.bell_slot = slot
            else:
                self.bell_slot = None
                self.bells_per_slot = b.rate.shape[0] // max(net.R, 1)
        self.unit_shrink_ones = torch.ones(net.B, 2 * net.W, device=dev, dtype=dt_)

    # ---- the per-bell view of per-slot quantities -----------------------------------------------------------------
    def _per_bell(self, x):
        if self.bell_slot is None:
            return x.repeat(1, self.bells_per_slot)
        x = torch.nn.functional.pad(x, (0, 1))                                          # slot R: a quiet one
        return x[:, self.bell_slot]

    def step(self, st: State, nz_r, nz_i, bz_r=None, bz_i=None):
        """One step. nz_r, nz_i: (B, n) standard normals (the mouth's already scaled by its heat); bz_r, bz_i: (B, Q)."""
        net = self.net
        B, W, R, P = net.B, net.W, net.R, net.P
        W2 = 2 * W
        dt = net.dt
        ur, ui = st.ur, st.ui
        s_r, s_i = ur[:, :W], ui[:, :W]
        m_r, m_i = ur[:, W:W2], ui[:, W:W2]
        h_r, h_i = ur[:, W2:], ui[:, W2:]
        hv_r, hv_i = h_r.view(B, R, P), h_i.view(B, R, P)
        power = None

        # ---- 0. the slots bank -------------------------------------------------------------------------------------
        bank = net.bank
        if bank is not None and not bank.hold:
            power = (hv_r * hv_r + hv_i * hv_i).sum(-1)                                  # (B, R)
            above = power - net.lit
            lit = power > net.lit
            g = torch.where(lit, bank.channel * above, torch.zeros_like(above))
            if st.resource is not None:
                g = g * st.resource
                st.resource = torch.where(lit[0], st.resource * torch.exp((-dt * bank.resource_use) * above[0]),
                                          st.resource)
            t_r, t_i = hv_r.sum(-1), hv_i.sum(-1)
            den = torch.clamp_min(torch.hypot(t_r, t_i), self.tiny)
            tg_r = (bank.scale * t_r) / den
            tg_i = (bank.scale * t_i) / den
            gq, tq_r, tq_i = self._per_bell(g), self._per_bell(tg_r), self._per_bell(tg_i)
            sd = torch.sqrt(self.bank_sd2 + bank.heat * gq)
            zr, zi = st.zr, st.zi
            zr_n = (zr + dt * (gq * (tq_r - zr) - bank.rate * zr)) + sd * bz_r
            zi_n = (zi + dt * (gq * (tq_i - zi) - bank.rate * zi)) + sd * bz_i
            if math.isfinite(bank.cap):
                a2 = zr_n * zr_n + zi_n * zi_n
                a = torch.hypot(zr_n, zi_n)
                f = torch.where((a2 > self.cap_safe) & (a > bank.cap), bank.cap / torch.clamp_min(a, self.tiny),
                                torch.ones_like(a))
                zr_n, zi_n = zr_n * f, zi_n * f
            st.zr, st.zi = zr_n, zi_n

        # ---- 1. own drift plus the drive ---------------------------------------------------------------------------
        a2 = ur * ur + ui * ui
        x = (net.exc + net.cubic * a2) - (net.quintic * a2) * a2
        p_r, p_i = x * ur, x * ui
        if net.drive_r is not None:
            p_r[:, :W2] += net.drive_r
            p_i[:, :W2] += net.drive_i

        # ---- 2. the couplings ---------------------------------------------------------------------------------------
        if net.fb_mode == "explicit":
            f_r, f_i = _columns_times(h_r, h_i, net.fb_cat, self.chunked)
            p_r[:, :W] += f_r
            p_i[:, :W] += f_i
        elif net.fb_mode == "mirror":
            f_r, f_i = _columns_times(h_r, h_i, net.key_cat, self.chunked, mirror=True)
            p_r[:, :W] += net.fb_scale * f_r
            p_i[:, :W] += net.fb_scale * f_i
        if net.E_cat is not None:
            e_r, e_i = _rows_times(s_r, s_i, net.E_cat)
            p_r[:, :W] += e_r
            p_i[:, :W] += e_i
        if net.mh_cat is not None:
            a_r, a_i = _columns_times(h_r[:, net.ans_cols], h_i[:, net.ans_cols], net.mh_cat, self.chunked)
            p_r[:, W:W2] += a_r
            p_i[:, W:W2] += a_i
        if net.MM_cat is not None:
            q_r, q_i = _rows_times(m_r, m_i, net.MM_cat)
            p_r[:, W:W2] += q_r
            p_i[:, W:W2] += q_i
        cur_r = cur_i = None
        if net.key_cat is not None and net.key_on:
            cur_r, cur_i = _rows_times(s_r, s_i, net.key_cat)                           # (B, H)
            if net.key_gain is not None:
                cur_r, cur_i = cur_r * net.key_gain, cur_i * net.key_gain
        if net.key_on and cur_r is not None:
            acc_r, acc_i = cur_r.clone(), cur_i.clone()
        else:
            acc_r = torch.zeros_like(h_r)
            acc_i = torch.zeros_like(h_i)
        if net.hm_cat is not None:
            r_r, r_i = _rows_times(m_r, m_i, net.hm_cat)                                 # (B, A2)
            acc_r[:, net.ans_rows] += r_r
            acc_i[:, net.ans_rows] += r_i
        if net.win_r is not None:
            av_r, av_i = acc_r.view(B, R, P), acc_i.view(B, R, P)
            for q in range(P):
                wr, wi = net.win_r[None, :, :, q], net.win_i[None, :, :, q]              # (1, R, P): W[m, a, q]
                xr, xi = hv_r[:, :, q:q + 1], hv_i[:, :, q:q + 1]                       # (B, R, 1)
                av_r += wr * xr - wi * xi
                av_i += wr * xi + wi * xr
        if net.ctx is not None:
            d_r, d_i = st.zr, st.zi
            if bank.mean_r is not None:
                d_r, d_i = d_r - bank.mean_r, d_i - bank.mean_i
            if net.ctx.dense_cat is not None:
                c_r, c_i = _rows_times(d_r, d_i, net.ctx.dense_cat)
            else:
                g_r, g_i = d_r[:, net.ctx.idx], d_i[:, net.ctx.idx]                     # (B, H, F)
                c_r = (net.ctx.w_r * g_r - net.ctx.w_i * g_i).sum(-1)
                c_i = (net.ctx.w_r * g_i + net.ctx.w_i * g_r).sum(-1)
            acc_r += c_r
            acc_i += c_i
        p_r[:, W2:] += acc_r
        p_i[:, W2:] += acc_i

        # ---- 3. inhibition --------------------------------------------------------------------------------------------
        if net.frozen is not None:
            inh = net.frozen
        else:
            if power is None:
                power = (hv_r * hv_r + hv_i * hv_i).sum(-1)
            above = torch.clamp_min(power - net.lit, 0.0)                               # (B, R)
            total = above.sum(-1, keepdim=True)
            inh = (net.lateral_rate * (total - above)).repeat_interleave(P, dim=1)       # (B, H)
        if net.ff_gain > 0.0 and cur_r is not None:
            size = torch.sqrt((s_r * s_r + s_i * s_i).sum(-1, keepdim=True))           # (B, 1)
            ratio = torch.hypot(cur_r, cur_i) / (net.key_norm * size + 1e-12)
            match = ratio.view(B, R, P).sum(-1) / P - net.ff_floor
            total_match = torch.clamp_min(match, 0.0).sum(-1, keepdim=True)
            inh = inh + net.ff_gain * total_match

        # ---- 4. the step, 5. noise and the rail ------------------------------------------------------------------------
        shrink = torch.cat([self.unit_shrink_ones, torch.exp((-dt) * inh)], 1)          # 1 on senses and mouth
        if net.drift_rate:
            # THE RATE STEP (dynamics.py; DESIGN 11.145): the hidden units' own drift x w as a factor exp(dt x), the
            # rest of their push (couplings) added as before; the senses and the mouth step as before
            xh = x[:, W2:]
            eh = torch.exp(dt * xh)
            sr = torch.cat([ur[:, :W2] + dt * p_r[:, :W2], ur[:, W2:] * eh + dt * (p_r[:, W2:] - xh * ur[:, W2:])], 1)
            si = torch.cat([ui[:, :W2] + dt * p_i[:, :W2], ui[:, W2:] * eh + dt * (p_i[:, W2:] - xh * ui[:, W2:])], 1)
            nr = sr * shrink + net.noise_size * nz_r
            ni = si * shrink + net.noise_size * nz_i
        else:
            nr = (ur + dt * p_r) * shrink + net.noise_size * nz_r
            ni = (ui + dt * p_i) * shrink + net.noise_size * nz_i
        a2 = nr * nr + ni * ni
        over = ~(a2 <= self.rail_safe)
        if not self.check_rail or bool(over.any()):
            a = torch.hypot(nr, ni)
            clip = over & (a > net.amp_max)
            f = torch.where(clip, net.amp_max / torch.clamp_min(a, self.tiny), torch.ones_like(a))
            nr, ni = nr * f, ni * f
        st.ur, st.ui = nr, ni

        # ---- 6. the Hebbian trace -----------------------------------------------------------------------------------
        if net.plasticity > 0.0:
            self._plastic(st)

    def _plastic(self, st):
        net = self.net
        B, W, R, P = net.B, net.W, net.R, net.P
        assert B == 1, "plasticity changes the one body's keys: one copy"
        h_r, h_i = st.ur[0, 2 * W:], st.ui[0, 2 * W:]
        power = (h_r.view(R, P) ** 2 + h_i.view(R, P) ** 2).sum(-1)
        units = torch.nonzero((power > net.lit).repeat_interleave(P)).flatten()
        if units.numel() == 0:
            return
        K = net.key_cat[units]
        k_r, k_i = K[:, :W], K[:, W:]
        row = (k_r * k_r + k_i * k_i).sum(1)
        to_trace = net.key_weight[units] / torch.clamp_min(torch.sqrt(row), self.tiny)
        coef = net.dt * net.plasticity
        a_r, a_i = (coef * h_r[units])[:, None], (coef * h_i[units])[:, None]
        s_r, s_i = st.ur[0, :W][None, :], st.ui[0, :W][None, :]
        v_r = k_r * to_trace[:, None] + (a_r * s_r - a_i * (-s_i))
        v_i = k_i * to_trace[:, None] + (a_r * (-s_i) + a_i * s_r)
        size = torch.sqrt((v_r * v_r + v_i * v_i).sum(1))
        net.key_weight[units] = size
        to_key = (net.key_length / torch.clamp_min(size, self.tiny))[:, None]
        n_r, n_i = v_r * to_key, v_i * to_key
        net.key_cat[units] = torch.cat([n_r, n_i], 1)
        if net.fb_mode == "explicit":
            net.fb_cat[units] = torch.cat([n_r * net.plastic_fb_scale, -n_i * net.plastic_fb_scale], 1)
        if net.key_norm is not None:
            net.key_norm[units] = net.key_length
        if st.tuned is not None:
            st.tuned[units] = True

    # ---- many steps -----------------------------------------------------------------------------------------------
    def run(self, st: State, steps: int, noise=None, bank_noise=None, steps_before: int = 0, on_record=None,
            generator: torch.Generator | None = None, noise_chunk: int = 16):
        """Advance st by `steps` steps. noise: numpy or tensor (steps, 2, B, n) of standard normals, as _steps takes
        them (the mouth's columns already scaled), and bank_noise (steps, 2, B, Q); None: drawn here from `generator`,
        noise_chunk steps at a time. on_record(state, step_index) is called every net.record_every steps (counted from
        the run's start, steps_before steps ago), as _steps records."""
        net = self.net
        dev, dt_ = net.device, net.dtype
        n, B = net.n, net.B
        Q = 0 if st.zr is None else st.zr.shape[1]
        need_bank = net.bank is not None and not net.bank.hold
        with torch.inference_mode():
            t = 0
            while t < steps:
                c = min(noise_chunk if noise is None else 512, steps - t)
                if noise is None:
                    nz = torch.randn((c, 2, B, n), generator=generator, device=dev, dtype=dt_)
                    if net.mouth_noise_scale != 1.0:
                        nz[:, :, :, net.W:2 * net.W] *= net.mouth_noise_scale
                    bz = (torch.randn((c, 2, B, Q), generator=generator, device=dev, dtype=dt_)
                          if need_bank else None)
                else:
                    nz = _tensor(noise[t:t + c], dev, dt_) if isinstance(noise, np.ndarray) else noise[t:t + c]
                    bz = None
                    if need_bank:
                        bz = (_tensor(bank_noise[t:t + c], dev, dt_) if isinstance(bank_noise, np.ndarray)
                              else bank_noise[t:t + c])
                for k in range(c):
                    if bz is None:
                        self.step(st, nz[k, 0], nz[k, 1])
                    else:
                        self.step(st, nz[k, 0], nz[k, 1], bz[k, 0], bz[k, 1])
                    if net.record_every and on_record is not None and (steps_before + t + k + 1) % net.record_every == 0:
                        on_record(st, t + k)
                t += c
        return st


# =====================================================================================================================
# Building a Net from what _steps receives (validation)
# =====================================================================================================================
def net_from_steps_args(a: dict, device, dtype):
    """A Net and a State from a dict of _steps' arguments by name (copies taken before the call). The Net is the
    EXPLICIT form: every block exactly as _steps holds it (the gain already inside the keys, the feedback block as
    given). Returns (net, state)."""
    state = a["state"]
    B, n = state.shape
    W = a["sensory_from_hidden"].shape[0]
    within = a["within_register"]
    R = within.shape[0]
    P = within.shape[1] if R > 0 else 1
    H = n - 2 * W
    assert H == R * P, (H, R, P)
    T = lambda x: _tensor(x, device, dtype)
    drive = np.asarray(a["drive"])
    assert not np.any(drive[:, 2 * W:]), "the step loop's drive is on the senses and the mouth only"
    has_drive = bool(np.any(drive))
    ff = float(a["feedforward_gain"])
    use_hfs = bool(a["use_hidden_from_sensory"])
    # keys switched off (a decoupled gap): the block _steps sums is all zeros, so the key current and the feedforward
    # match are exactly 0 and the block is left out
    key_cat = _cat_block(a["hidden_from_sensory"], device, dtype) if use_hfs else None
    fb_mode, fb_cat = "off", None
    if bool(a["use_sensory_from_hidden"]):
        fb_mode, fb_cat = "explicit", _cat_block(np.asarray(a["sensory_from_hidden"]).T, device, dtype)
    ans_cols = mh_cat = ans_rows = hm_cat = None
    if bool(a["use_mouth_from_hidden"]) and len(a["answer_columns"]):
        cols = np.asarray(a["answer_columns"], dtype=np.int64)
        ans_cols = torch.as_tensor(cols, device=device)
        mh_cat = _cat_block(np.asarray(a["mouth_from_hidden"])[:, cols].T, device, dtype)
    if bool(a["use_hidden_from_mouth"]) and len(a["answer_rows"]):
        rows = np.asarray(a["answer_rows"], dtype=np.int64)
        ans_rows = torch.as_tensor(rows, device=device)
        hm_cat = _cat_block(np.asarray(a["hidden_from_mouth"])[rows], device, dtype)
    E_cat = None
    if bool(a["use_sensory_from_sensory"]):
        t = np.asarray(a["sensory_from_sensory_t"])
        E_cat = _cat_block(t[0].T + 1j * t[1].T, device, dtype)
    MM_cat = _cat_block(a["mouth_from_mouth"], device, dtype) if bool(a["use_mouth_from_mouth"]) else None
    bank = ctx = None
    z = None
    resource = None
    if bool(a["use_bank"]):
        if not float(a["bank_channel"]) > 0.0:
            raise NotImplementedError("only the slots bank (lit-gated channels) is implemented")
        bank_reg = np.asarray(a["bank_reg"], dtype=np.int64)
        bank = Bank(rate=T(a["bank_rate"]), sd=T(a["bank_sd"]), slot=torch.as_tensor(bank_reg, device=device),
                    channel=float(a["bank_channel"]), scale=float(a["bank_scale"]), heat=float(a["bank_heat"]),
                    hold=bool(a["bank_hold"]), cap=float(a["bank_cap"]))
        z = np.asarray(a["bank_state"])
        if bool(a.get("use_resource", False)):
            resource = T(a["bank_resource"])
            bank.resource_use = float(a["resource_use"])
        if bool(a["use_context"]):
            if bool(a["context_plastic"]) and float(a["plasticity"]) > 0.0:
                raise NotImplementedError("the context columns' own trace (context_plastic) is not implemented")
            mean = np.asarray(a["bank_mean"])
            bank.mean_r, bank.mean_i = T(mean.real), T(mean.imag)
            hfb = np.asarray(a["hidden_from_bank"]) * np.asarray(a["context_read"])[None, :]
            own = bank_reg[None, :] == (np.arange(H) // P)[:, None]
            ctx = Context(dense_cat=_cat_block(np.where(own, 0.0, hfb), device, dtype))
    excitability, cubic, quintic = (np.asarray(a[k]) for k in ("excitability", "cubic", "quintic"))
    frozen = T(a["frozen_field"]) if bool(a["field_is_frozen"]) else None
    plasticity = float(a["plasticity"])
    net = Net(W=W, R=R, P=P, B=B, device=device, dtype=dtype,
              exc=T(excitability), cubic=T(cubic), quintic=T(quintic),
              drive_r=T(drive.real[:, :2 * W]) if has_drive else None,
              drive_i=T(drive.imag[:, :2 * W]) if has_drive else None,
              key_cat=key_cat, key_on=use_hfs, key_gain=None,
              key_norm=T(a["key_row_norms"]) if ff > 0.0 else None,
              fb_mode=fb_mode, fb_cat=fb_cat, fb_scale=1.0,
              ans_cols=ans_cols, mh_cat=mh_cat, ans_rows=ans_rows, hm_cat=hm_cat,
              win_r=T(within.real) if R > 0 else None, win_i=T(within.imag) if R > 0 else None,
              E_cat=E_cat, MM_cat=MM_cat,
              lateral_rate=float(a["lateral_rate"]), lit=float(a["lit_threshold"]), frozen=frozen,
              ff_gain=ff, ff_floor=float(a["feedforward_floor"]),
              noise_size=float(a["noise_size"]), mouth_noise_scale=1.0, amp_max=float(a["amp_max"]), dt=float(a["dt"]),
              bank=bank, ctx=ctx, plasticity=plasticity, key_length=float(a["key_length"]),
              key_weight=T(a["key_weight"]) if plasticity > 0.0 else None,
              plastic_fb_scale=float(a["feedback_scale"]), record_every=int(a["record_every"]),
              drift_rate=bool(a.get("drift_rate", False)))
    st = State(ur=T(state.real), ui=T(state.imag),
               zr=T(z.real) if z is not None else None, zi=T(z.imag) if z is not None else None,
               resource=resource, tuned=torch.zeros(H, dtype=torch.bool, device=device))
    return net, st


# =====================================================================================================================
# The scalable structure (bench.py, event.py): a synthetic organism of R registers without the dense coupling matrix
# =====================================================================================================================
BANK_RATES = (1.0, 1 / 3, 1 / 9, 1 / 27, 1 / 81, 1 / 243)   # organism.BANK_RATES (per presentation)
PRESENTATION_TU = 33.0
BANK_CHANNEL = 0.0022
BANK_CEILING = 16.0
CONTEXT_SCALE = 2.0 / BANK_CEILING
FEEDFORWARD_GAIN, FEEDFORWARD_FLOOR = 0.6, 0.2


@dataclass
class Organ:
    """A synthetic organism in the scalable layout, held as numpy (complex128) on the host:
        keys (H, W)          every hidden unit's key row (hidden <- senses); the feedback is its mirror
        answers (W, A)       mouth <- answered unit, for ans_units (A,); hidden <- mouth is the mirror
        within (R, P, P)     inner bonds
        bells (Q,)           the bank, bell q = rate k x R + slot m (the organism's tiled layout)
        ctx_idx, ctx_w       sparse context columns: unit k hears bells ctx_idx[k, :] with weights ctx_w (complex)
        memories             registers given a learned key (cue pattern) and an answer; cues their cue phases"""
    W: int
    R: int
    P: int
    keys: np.ndarray
    ans_units: np.ndarray
    answers: np.ndarray
    within: np.ndarray
    bells: np.ndarray
    bank_rate: np.ndarray
    ctx_idx: np.ndarray | None
    ctx_w: np.ndarray | None
    memories: np.ndarray
    cues: np.ndarray
    actions: np.ndarray           # (M,) each memory's action (an index into codes)
    codes: np.ndarray             # (4, W) the world's action codes (worlds.py: Fourier codes on the mouth's quarters)

    @property
    def H(self):
        return self.R * self.P

    @property
    def Q(self):
        return self.bells.shape[0]

    @property
    def n_oscillators(self):
        return 2 * self.W + self.H + self.Q


def synthetic_organ(R, W=64, P=2, memories=64, answered="memories", ctx_fanin=0, seed=0, answer_size=0.08,
                    bells_per_slot=6):
    """Grow a synthetic organism of R registers in the scalable layout. Birth keys as body.Body.grow (complex normal,
    spread INIT_PH); `memories` registers get a learned key (the trace's direction for a random cue: key_length x
    conj(cue phasor) / sqrt(W), each unit at its own phase) and an answer spelling its action's code (memory i: action
    i mod 4) at `answer_size` per coupling (0.08: the trained d369 organism's answers measure 0.07 per coupling, a norm of
    about 0.7 per unit); every other register has no answer. Bells: phase-random states on memory slots (amplitude
    uniform in [0, ceiling]), thermal noise on the rest. ctx_fanin > 0: every hidden unit gets that many context columns
    on random bells of OTHER slots (weights of total length 5 x key length, context_read folded in). answered:
    "memories" (only memories answer) or a fraction of all registers."""
    rng = np.random.default_rng(seed)
    H = R * P
    keys = INIT_PH * (rng.standard_normal((H, W)) + 1j * rng.standard_normal((H, W))) / math.sqrt(2.0)
    key_length = math.sqrt(W) * INIT_PH
    M = min(int(memories), R)
    mem = np.sort(rng.choice(R, size=M, replace=False)) if M else np.zeros(0, dtype=np.int64)
    cues = rng.uniform(-np.pi, np.pi, size=(M, W))
    gamma = rng.uniform(-np.pi, np.pi, W)
    quarter = np.arange(W) // max(W // 4, 1)
    codes = np.array([gamma + a * quarter * np.pi / 2 for a in range(4)])
    actions = np.arange(M) % 4
    for i, m in enumerate(mem):
        for u in range(P):
            keys[m * P + u] = key_length * np.exp(-1j * cues[i]) * np.exp(1j * rng.uniform(-np.pi, np.pi)) / math.sqrt(W)
    if answered == "memories":
        ans_reg = mem
    else:
        extra = rng.choice(R, size=int(float(answered) * R), replace=False)
        ans_reg = np.unique(np.concatenate([mem, extra]))
    ans_units = (ans_reg[:, None] * P + np.arange(P)[None, :]).ravel()
    answers = np.zeros((W, ans_units.size), dtype=np.complex128)
    act_of = {int(m): codes[actions[i]] for i, m in enumerate(mem)}   # a learned answer spells its action's code
    for c, k in enumerate(ans_units):
        m = int(k) // P
        pattern = act_of.get(m)
        if pattern is None:
            pattern = rng.uniform(-np.pi, np.pi, size=W)
        answers[:, c] = answer_size * np.exp(1j * pattern) * np.exp(1j * rng.uniform(-np.pi, np.pi))
    within = np.zeros((R, P, P), dtype=np.complex128)
    Q = bells_per_slot * R
    rates = np.repeat(np.asarray(BANK_RATES[:bells_per_slot]), R) / PRESENTATION_TU
    bells = math.sqrt(TEMP / 2.0) * (rng.standard_normal(Q) + 1j * rng.standard_normal(Q))
    for k in range(bells_per_slot):
        bells[k * R + mem] = rng.uniform(0, BANK_CEILING, size=M) * np.exp(1j * rng.uniform(-np.pi, np.pi, size=M))
    ctx_idx = ctx_w = None
    if ctx_fanin > 0:
        F = int(ctx_fanin)
        slot_of_unit = np.arange(H) // P
        other = rng.integers(0, R - 1, size=(H, F))
        other = other + (other >= slot_of_unit[:, None])                    # never the unit's own slot
        rate_k = rng.integers(0, bells_per_slot, size=(H, F))
        ctx_idx = rate_k * R + other
        read = CONTEXT_SCALE * (1.0 - np.exp(-np.asarray(BANK_RATES[:bells_per_slot]))) / (1.0 - np.exp(-1.0))
        w = rng.standard_normal((H, F)) + 1j * rng.standard_normal((H, F))
        w *= 5.0 * key_length / np.linalg.norm(w, axis=1, keepdims=True)
        ctx_w = w * read[rate_k]
    return Organ(W=W, R=R, P=P, keys=keys, ans_units=ans_units, answers=answers, within=within, bells=bells,
                 bank_rate=rates, ctx_idx=ctx_idx, ctx_w=ctx_w, memories=mem, cues=cues, actions=actions,
                 codes=codes)


PHASES = {
    #          keys on, mouth on, feedback, cue, offset on senses+hidden (and mouth), frozen
    "gap":    dict(keys=False, mouth=True, feedback=0.0, cue=False, offset=-8.0),
    "race":   dict(keys=True, mouth=False, feedback=0.0, cue=True, offset=0.0),
    "recall": dict(keys=True, mouth=True, feedback=1.0, cue=True, offset=0.0),
}


def organ_net(org: Organ, phase="recall", device=None, dtype=None, B=1, cue=None, mask=None, key_gain=None,
              context=True, ff_gain=FEEDFORWARD_GAIN, ff_floor=FEEDFORWARD_FLOOR, offset=None, registers=None,
              mean_field=None):
    """A Net for one phase of a presentation on a synthetic organism, in the scalable form (keys stored once, the
    feedback their mirror, the gain a vector, sparse context columns, the tiled bank). registers: simulate only these
    (sorted register indices; their bells, keys, answers); mean_field: an optional (W, W) E for the senses.
    The phases follow organism.py: the gap decouples the keys and lowers every excitability by 8 (mouth_gap "gap"),
    the race disconnects the mouth and the feedback (encoding_feedback 0), the recall connects everything."""
    device = pick_device(None) if device is None else device
    dtype = default_dtype(device) if dtype is None else dtype
    ph = PHASES[phase]
    W, P = org.W, org.P
    regs = np.arange(org.R) if registers is None else np.asarray(registers, dtype=np.int64)
    R = len(regs)
    units = (regs[:, None] * P + np.arange(P)[None, :]).ravel()
    H = units.size
    n = 2 * W + H
    T = lambda x: _tensor(x, device, dtype)
    exc = np.full(n, EXCITABILITY_IO)
    exc[2 * W:] = EXCITABILITY_HIDDEN
    cubic = np.full(n, -1.0)
    cubic[2 * W:] = CUBIC_HIDDEN
    quintic = np.zeros(n)
    quintic[2 * W:] = QUINTIC_HIDDEN
    if ph["offset"]:
        exc[:W] += ph["offset"]
        exc[2 * W:] += ph["offset"]
        exc[W:2 * W] += ph["offset"]
    if offset is not None:
        exc = exc + offset
    drive = None
    if ph["cue"] and cue is not None:
        drive = np.zeros((B, 2 * W), dtype=np.complex128)
        drive[:, :W] = 6.0 * np.where(mask if mask is not None else True, np.exp(1j * cue), 0.0)
    keys = org.keys[units]
    key_cat = _cat_block(keys, device, dtype) if ph["keys"] else None      # the gap: keys off, no feedforward
    gain = None if key_gain is None else np.asarray(key_gain)[units]
    key_norm = np.linalg.norm(keys, axis=1) * (1.0 if gain is None else np.abs(gain))
    position = np.full(org.R, -1, dtype=np.int64)
    position[regs] = np.arange(R)
    ans_cols = mh_cat = ans_rows = hm_cat = None
    if ph["mouth"] and org.ans_units.size:
        keep = position[org.ans_units // P] >= 0
        if keep.any():
            local = position[org.ans_units[keep] // P] * P + org.ans_units[keep] % P
            ans_cols = ans_rows = torch.as_tensor(local, device=device)
            mh_cat = _cat_block(org.answers[:, keep].T, device, dtype)
            hm_cat = _cat_block(np.conj(org.answers[:, keep]).T, device, dtype)
    bpr = org.Q // org.R
    bell_ids = (np.arange(bpr)[:, None] * org.R + regs[None, :]).ravel()          # tiled among the simulated
    bank = Bank(rate=T(org.bank_rate[bell_ids]), sd=T(np.sqrt(2.0 * TEMP * org.bank_rate[bell_ids] * DT)), slot=None,
                channel=BANK_CHANNEL, scale=BANK_CEILING, heat=2.0 * TEMP * DT, hold=False, cap=math.inf,
                mean_r=None, mean_i=None)
    ctx = None
    if context and org.ctx_idx is not None and ph["keys"]:
        idx = org.ctx_idx[units]
        bell_pos = np.full(org.Q, -1, dtype=np.int64)
        bell_pos[bell_ids] = np.arange(bell_ids.size)
        local = bell_pos[idx]
        w = np.where(local >= 0, org.ctx_w[units], 0.0)                         # bells of quiet slots: not simulated
        ctx = Context(idx=torch.as_tensor(np.maximum(local, 0), device=device), w_r=T(w.real), w_i=T(w.imag))
    net = Net(W=W, R=R, P=P, B=B, device=device, dtype=dtype,
              exc=T(np.broadcast_to(exc, (B, n))), cubic=T(cubic), quintic=T(quintic),
              drive_r=T(drive.real) if drive is not None else None, drive_i=T(drive.imag) if drive is not None else None,
              key_cat=key_cat, key_on=ph["keys"], key_gain=T(gain) if gain is not None else None,
              key_norm=T(key_norm) if ff_gain > 0.0 else None,
              fb_mode="mirror" if (ph["feedback"] > 0.0 and ph["keys"]) else "off", fb_cat=None,
              fb_scale=ph["feedback"],
              ans_cols=ans_cols, mh_cat=mh_cat, ans_rows=ans_rows, hm_cat=hm_cat,
              win_r=T(org.within[regs].real), win_i=T(org.within[regs].imag),
              E_cat=None if mean_field is None else _cat_block(mean_field, device, dtype), MM_cat=None,
              lateral_rate=2.0 * LATERAL_STRENGTH, lit=LIT_THRESHOLD, frozen=None,
              ff_gain=ff_gain, ff_floor=ff_floor, noise_size=math.sqrt(2.0 * TEMP * DT), mouth_noise_scale=1.0,
              amp_max=AMP_MAX, dt=DT, bank=bank, ctx=ctx)
    return net, bell_ids


def organ_state(org: Organ, net: Net, bell_ids, rng=None, units_state=None):
    """A State for a Net built by organ_net: the units from units_state ((n,) complex) or a random birth state
    (body.random_start_state), the bells from the organism."""
    rng = np.random.default_rng(0) if rng is None else rng
    if units_state is None:
        units_state = 0.5 * (rng.standard_normal(net.n) + 1j * rng.standard_normal(net.n))
    u = np.broadcast_to(units_state, (net.B, net.n))
    z = np.broadcast_to(org.bells[bell_ids], (net.B, len(bell_ids)))
    T = lambda x: _tensor(x, net.device, net.dtype)
    return State(ur=T(u.real), ui=T(u.imag), zr=T(z.real), zi=T(z.imag))
