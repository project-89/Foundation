"""Oscillator-family null arms on the architect's body (G, H, I). No new physics code.

Every arm here is a ContrastLearner subclass: the same PhaseBody (body.py), the same Sekimoto
midpoint heat and work booking, the same ThermoLedger, the same replica schedule as A1_replica
(inject x into R clamped replicas, n_burn + n_meas Langevin steps per sample, one parameter
update per sample), the same shared predict protocol (sampling.predict_oscillator) and the same
default hyperparameters. Only the parameter update (or the data fed to it) differs.

H_native_clr  the program's own CLR (Foundation CLR.lean `clrDrift eta r c K = eta (c R0(K) - 2K/r)`,
              with lam = 1/r), applied per sample to every bond of the body:
                  K_ij <- K_ij + eta [ R0(K_ij) <cos(phi_i - phi_j)>_clamped - 2 lam K_ij ]
              with R0 = I1/I0 (scipy i1e/i0e ratio, odd, |R0| < 1). The coherence is measured in the
              CLAMPED replicas (visible held at the data, hidden thermalising): there is no free
              phase and no subtraction. Every other bond of the body obeys the same scalar law on
              its own coherence, exactly as A1 applies its law to every bond (body.py: L is a bond
              through a quarter-period shifter, h the bonds to two reference oscillators at 0 and
              pi/2):  L_ij (i<j) with <sin(phi_i - phi_j)>_c;  Re h_i with <cos phi_i>_c;
              Im h_i with <sin phi_i>_c;  J_ij with <cos 2(phi_i - phi_j)>_c.
              The law is applied on the UPPER triangle (one scalar per bond) and then mirrored
              (K symmetric, L antisymmetric). This matters: the elementwise matrix formula is
              wrong for antisymmetric L because R0(L_ji) sin(phi_j - phi_i) = +R0(L_ij) sin(phi_i - phi_j).
              Properties of the law that the arm inherits (stated, not tuned away):
                * drift is 0 at K = 0 (R0(0) = 0): h starts at 0 as in A1 and therefore NEVER
                  moves; a bond can never change sign (its sign is fixed by the random init);
                * d|K|/dt has the sign of the coherence c, whatever the sign of K, so a negative
                  bond with positive data coherence grows MORE negative;
                * Foundation proves the bare drift is target-blind
                  (CLRCouplingFieldDynamics.lean: one_drift_forbids_two_distinct_targets).
              free_chains=False (default): only the R clamped replicas exist (the rule reads no
              free statistics, so a physical implementation would not run them); the ledger
              therefore covers R chains, A1_replica's covers 2R. free_chains=True reproduces
              A1's 2R-chain body exactly (the free chains then run but are never read).
              DECAY / RADIUS: lam = 1/r is the CLR's coupling cost and sets the fixed point
              R0(K*)/K* = 2 lam / c (growth from K ~ 0 only if c > 4 lam). Default lam = 1/6.92,
              the program's canonical r* = 6.92 (CLR.lean header: K* ~ 2.72 at c = 1). A1's
              lam = 1e-3 is NOT used: it puts K* ~ c/(2 lam) ~ 500, and the CLR runs to the clip
              (measured, T1 seed 0, 3000 samples, lam 1e-3: |K|_F 85.8, val -7.82 bits, Q_bath
              3.2e6, closure_rel 6.3e-3). hp_space: eta {0.005, 0.01, 0.02, 0.04} x
              r {4.6, 6.92, 13.84} x n_hid {6, 12, 24} x init_scale {0.1, 0.5} (72, as A1).

G_heat_matched  heat-matched random-update control. Same body, schedule, statistics as A1_replica;
              at each sample it computes the update the contrast rule WOULD make at G's own state,
                  dK = eta (C_c - C_f).real - eta lam K   (and dL, dh, dJ likewise),
              and applies instead a random step of the SAME Frobenius norm per block (K: random
              symmetric zero-diagonal; L: random antisymmetric; h: random complex; J: random
              symmetric), times norm_gain (default 1). keep_decay=True keeps the -eta lam theta term
              deterministic and randomises only the contrast part. Two modes:
                match='norm'  exactly that (the literal spec). MEASURED: it does NOT heat-match.
                              T1, A1 default cfg, learner seed 0, task seeds 0/1/2: Q_G / Q_A1 =
                              1.79 / 2.45 / 1.86 at 300 samples and 9.09 / 11.78 / 10.52 at 3000
                              (the random walk's norm keeps growing). Mechanism: the contrast
                              update extracts work from the body (at the window end W_param ~
                              -(R/eta) |dK|^2 < 0; seed 0, 300 samples: W_param = -4663 against
                              W_clamp = +7048) while a random update of equal norm does not
                              (W_param = -40), so equal update norms give unequal heat.
                match='heat'  (default) the same norm-matched random step, followed by ONE global
                              multiplicative rescale f of all parameters (K, L, h, J) chosen by a
                              feedback controller so that G's cumulative Q_bath tracks a reference
                              A1 heat trace: log f = heat_gain * clip((Q_ref - Q_G) / (|Q_ref| + Q0),
                              -1, 1) per sample, Q0 = n_chains. The step and the rescale are one
                              parameter quench at fixed phases, booked as W_param. The reference is
                              either heat_ref (array: cumulative A1 Q_bath after each sample, e.g.
                              from record_heat_trace) or, if heat_ref is None, an internal SHADOW
                              A1_replica with the same cfg and seed that observes the same samples
                              online (no future data; 2x compute). The shadow is instrumentation
                              only: its heat is not in G's ledger and its parameters are never used
                              for prediction. The rescale is the only channel from data to G's
                              parameters besides the step norms: one scalar per sample, driven by
                              heat, carrying (by construction) no pattern direction.
                              MEASURED (same runs, heat_gain 1.0, the default): Q_G / Q_A1 =
                              1.002 / 1.012 / 1.008 at 3000 samples, max |ratio - 1| after sample
                              100 = 0.042 / 0.043 / 0.045 (heat_gain 0.5: 0.053 / 0.064 / 0.073).
                              At heat match G's couplings are much weaker than A1's (seed 0, 3000
                              samples: |K|_F 1.18 vs 3.87) because random couplings dissipate more
                              heat per unit norm (results/osc_baselines/heat_g_modes_3000.txt).
              thermo() adds update-norm statistics, the reference heat and Q_G / Q_ref.

I_frozen      frozen random couplings: drawn like A1's init (iid N(0, s^2) off-diagonal K and L;
              with the same seed the draws are A1's init draws scaled by s / init_scale), with
              s = frozen_scale (default 0.29 = rms off-diagonal |K|, |L| of A1_replica after 3000 T1
              samples, measured over task seeds 0-2: 0.288, 0.305, 0.290); h random complex with
              rms |h| = frozen_h_scale (default 1.07; measured 1.18, 0.88, 1.16). observe() runs
              the A1_replica schedule (data injection, Langevin, both chain groups) and never
              changes a parameter (W_param = 0 exactly), so its ledger is the frozen-K heat
              baseline: the data-injection dissipation a body pays without learning.
              run_body=False skips the body entirely (thermo then reports an empty ledger).

I_shuffled    A1_replica trained on a stream whose coordinates are independently permuted across
              samples. Online, with no access to future data, this is done by a per-coordinate
              SHUFFLE BUFFER of S = shuffle_buffer slots: the first S samples only fill it (no
              learning); afterwards each observe() emits, for every coordinate independently, the
              value in a uniformly random slot and puts the new sample's value in its place, and
              A1_replica learns from the emitted vector. Every stream value is emitted exactly once
              (except the S still in the buffer at the end), so per-coordinate marginals are
              preserved; two coordinates of an emitted vector come from the same original sample
              with probability ~1/S, so the joint structure is destroyed. Each value is used once:
              this is a delay line, not a replay buffer. `shuffle_stream_columns` gives the
              literal offline version (independent permutation of each column) for runners that
              prefer to pre-shuffle and feed A1_replica directly.
"""

from __future__ import annotations

import numpy as np
from scipy.special import i0e, i1e

from ..api import ThermoLedger
from ..body import CoherenceAccumulator, PhaseBody, copy_params, wrap
from .contrast import BASE_DEFAULTS, ContrastLearner

# measured: A1_replica default cfg, 3000 T1 samples, task seeds 0, 1, 2, learner seed 0
# (scripts/osc_baselines/measure_a1_norms.py -> results/osc_baselines/a1_trained_norms.txt)
A1_TRAINED_KL_RMS = 0.29
A1_TRAINED_H_RMS = 1.07


def bessel_R0(x):
    """R0(x) = I1(x) / I0(x) (odd; exponentially scaled Bessel functions, no overflow)."""
    x = np.asarray(x, dtype=float)
    return i1e(x) / i0e(x)


def _rebuild_body(lrn: ContrastLearner, params: dict, n_clamped: int, n_free: int) -> None:
    """(Re)build lrn.body / lrn.ledger as ContrastLearner does in replica mode, with the given
    params and chain layout. Same body rng seed as ContrastLearner; a FRESH ledger."""
    R_c, R_f = int(n_clamped), int(n_free)
    B = R_c + R_f
    lrn.clamp_rows = np.arange(R_c)
    lrn.free_rows = np.arange(R_c, B)
    cm = np.zeros((B, lrn.N), dtype=bool)
    cm[:R_c, : lrn.n_vis] = True
    body_rng = np.random.default_rng(np.random.SeedSequence([lrn.seed, 7]))
    lrn.ledger = ThermoLedger(lrn.T, n_chains=B, dt=lrn.dt)
    lrn.body = PhaseBody(lrn.N, B, lrn.T, lrn.dt, params, body_rng, clamp_mask=cm,
                         ledger=lrn.ledger)
    lrn.params = lrn.body.params


def _clip_params(p: dict, clip) -> None:
    """Same safety cap as ContrastLearner._update (in place)."""
    if not clip:
        return
    for k in ("K", "L", "J"):
        if p.get(k) is not None:
            np.clip(p[k], -clip, clip, out=p[k])
    if p.get("h") is not None:
        mag = np.abs(p["h"])
        p["h"] = np.where(mag > clip, p["h"] * clip / np.maximum(mag, 1e-12), p["h"])


# ---------------------------------------------------------------------------
# H: the native CLR
# ---------------------------------------------------------------------------


def clr_bond_update(theta_mat: np.ndarray, coh: np.ndarray, eta: float, lam: float,
                    antisym: bool) -> np.ndarray:
    """New bond matrix after one CLR Euler step on each bond i<j, mirrored.

    theta_mat: current K (symmetric) or L (antisymmetric); coh: bond coherence matrix
    (coh[i, j] = <cos(phi_i - phi_j)> or <sin(phi_i - phi_j)>)."""
    n = theta_mat.shape[0]
    iu = np.triu_indices(n, 1)
    t = theta_mat[iu]
    t_new = t + eta * (bessel_R0(t) * coh[iu] - 2.0 * lam * t)
    out = np.zeros_like(theta_mat)
    out[iu] = t_new
    return out - out.T if antisym else out + out.T


CLR_R_STAR = 6.92          # Foundation CLR.lean canonical radius r*


class HNativeCLR(ContrastLearner):
    name = "H_native_clr"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=32, free_chains=False, lam=1.0 / CLR_R_STAR)

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for eta in (0.005, 0.01, 0.02, 0.04):
            for r in (4.6, CLR_R_STAR, 2.0 * CLR_R_STAR):
                for n_hid in (6, 12, 24):
                    for init_scale in (0.1, 0.5):
                        out.append({"eta": eta, "lam": 1.0 / r, "n_hid": n_hid,
                                    "init_scale": init_scale})
        return out

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        if self.mode != "replica":
            raise ValueError("H_native_clr runs the replica schedule only")
        if self.cfg["update"] != "window":
            raise ValueError("H_native_clr: only update='window' is defined")
        self.free_chains = bool(self.cfg["free_chains"])
        if not self.free_chains:
            _rebuild_body(self, self.params, self.R, 0)

    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        c = self.cfg
        self.body.inject(self.clamp_rows, self.vis, np.broadcast_to(x, (self.R, self.n_vis)))
        acc_c = CoherenceAccumulator(self.clamp_rows, self.N, self.sh)
        tags = {"clamped": self.clamp_rows}
        if len(self.free_rows):
            tags["free"] = self.free_rows
        n_meas = int(c["n_meas"])
        self.body.run(int(c["n_burn"]) + n_meas, n_meas, acc_c, row_tags=tags)
        self._clr_update(acc_c.means())
        self.n_seen += 1

    def _clr_update(self, sc: dict) -> None:
        c = self.cfg
        eta, lam = float(c["eta"]), float(c["lam"])
        p = copy_params(self.body.params)
        C = sc["C"]
        self.last_grad = C
        p["K"] = clr_bond_update(p["K"], C.real, eta, lam, antisym=False)
        if p.get("L") is not None:
            p["L"] = clr_bond_update(p["L"], C.imag, eta, lam, antisym=True)
        if p.get("h") is not None:
            hc, hs, m = p["h"].real, p["h"].imag, sc["m"]
            hc = hc + eta * (bessel_R0(hc) * m.real - 2.0 * lam * hc)
            hs = hs + eta * (bessel_R0(hs) * m.imag - 2.0 * lam * hs)
            p["h"] = hc + 1j * hs
        if p.get("J") is not None:
            p["J"] = clr_bond_update(p["J"], sc["C2"].real, eta, lam, antisym=False)
        _clip_params(p, c["clip"])
        self.body.set_params(p)
        self.params = self.body.params

    def thermo(self) -> dict:
        d = super().thermo()
        d["free_chains"] = self.free_chains
        return d


# ---------------------------------------------------------------------------
# G: heat-matched random-update control
# ---------------------------------------------------------------------------


def _random_like(kind: str, shape, rng) -> np.ndarray:
    """Unit-Frobenius-norm random direction: 'sym' / 'asym' zero-diagonal matrix, 'cvec'."""
    if kind == "cvec":
        v = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
    else:
        A = np.triu(rng.standard_normal(shape), 1)
        v = A + A.T if kind == "sym" else A - A.T
    return v / np.linalg.norm(v)


class GHeatMatched(ContrastLearner):
    name = "G_heat_matched"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=32, match="heat", heat_ref=None,
                    heat_gain=1.0, norm_gain=1.0, keep_decay=False)
    _G_KEYS = ("match", "heat_ref", "heat_gain", "norm_gain", "keep_decay")

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        if self.mode != "replica":
            raise ValueError("G_heat_matched runs the replica schedule only")
        self.match = self.cfg["match"]
        if self.match not in ("heat", "norm"):
            raise ValueError(f"unknown match mode {self.match}")
        self.g_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 11]))
        self.update_norm_sum = 0.0
        self.update_norm_sq = 0.0
        self.n_updates = 0
        self.log_scale = 0.0
        self.log_scale_min = 0.0
        self.log_scale_max = 0.0
        self.shadow = None
        self.heat_trace = None
        self._Q_ref_now = None
        if self.match == "heat":
            if self.cfg["heat_ref"] is None:
                from .contrast import A1Replica
                shadow_cfg = {k: v for k, v in self.cfg.items() if k not in self._G_KEYS}
                shadow_cfg["mode"] = "replica"
                self.shadow = A1Replica(n_vis, shadow_cfg, seed)
            else:
                self.heat_trace = np.asarray(self.cfg["heat_ref"], dtype=float).ravel()

    def observe(self, x: np.ndarray) -> None:
        if self.match == "heat":
            if self.shadow is not None:
                self.shadow.observe(x)
                self._Q_ref_now = self.shadow.ledger.Q_bath
            else:
                if self.n_seen >= len(self.heat_trace):
                    raise ValueError("heat_ref trace is shorter than the stream")
                self._Q_ref_now = float(self.heat_trace[self.n_seen])
        super().observe(x)

    def _update(self, sc: dict, sf: dict) -> None:
        c = self.cfg
        if c["update"] == "ema":
            a = float(c["ema_alpha"])
            if self._ema_c is None:
                self._ema_c = {k: v.copy() for k, v in sc.items()}
                self._ema_f = {k: v.copy() for k, v in sf.items()}
            else:
                for k in sc:
                    self._ema_c[k] = (1 - a) * self._ema_c[k] + a * sc[k]
                    self._ema_f[k] = (1 - a) * self._ema_f[k] + a * sf[k]
            sc, sf = self._ema_c, self._ema_f
        eta, lam = float(c["eta"]), float(c["lam"])
        gain = float(c["norm_gain"])
        keep_decay = bool(c["keep_decay"])
        p = copy_params(self.body.params)
        dC = sc["C"] - sf["C"]
        self.last_grad = dC
        # (contrast part, decay part, direction kind) per block: what A1's _update would add
        blocks = {}
        g = 0.5 * (dC.real + dC.real.T)
        np.fill_diagonal(g, 0.0)
        blocks["K"] = (eta * g, -eta * lam * p["K"], "sym")
        if p.get("L") is not None:
            g = 0.5 * (dC.imag - dC.imag.T)
            np.fill_diagonal(g, 0.0)
            blocks["L"] = (eta * g, -eta * lam * p["L"], "asym")
        if p.get("h") is not None:
            blocks["h"] = (eta * (sc["m"] - sf["m"]), -eta * lam * p["h"], "cvec")
        if p.get("J") is not None:
            g = (sc["C2"] - sf["C2"]).real
            g = 0.5 * (g + g.T)
            np.fill_diagonal(g, 0.0)
            blocks["J"] = (eta * g, -eta * lam * p["J"], "sym")
        tot_sq = 0.0
        for k, (contrast, decay, kind) in blocks.items():
            if keep_decay:
                nrm = float(np.linalg.norm(contrast))
                step = gain * nrm * _random_like(kind, contrast.shape, self.g_rng) + decay
            else:
                nrm = float(np.linalg.norm(contrast + decay))
                step = gain * nrm * _random_like(kind, contrast.shape, self.g_rng)
            tot_sq += nrm ** 2
            p[k] = p[k] + step
        if self.match == "heat":
            Q_ref = float(self._Q_ref_now)
            Q_G = self.ledger.Q_bath
            q0 = float(self.ledger.n_chains)
            err = np.clip((Q_ref - Q_G) / (abs(Q_ref) + q0), -1.0, 1.0)
            dls = float(c["heat_gain"]) * float(err)
            f = float(np.exp(dls))
            for k in ("K", "L", "h", "J"):
                if p.get(k) is not None:
                    p[k] = f * p[k]
            self.log_scale += dls
            self.log_scale_min = min(self.log_scale_min, self.log_scale)
            self.log_scale_max = max(self.log_scale_max, self.log_scale)
        _clip_params(p, c["clip"])
        self.body.set_params(p)
        self.params = self.body.params
        un = float(np.sqrt(tot_sq))
        self.update_norm_sum += un
        self.update_norm_sq += un * un
        self.n_updates += 1

    def thermo(self) -> dict:
        d = super().thermo()
        n = max(self.n_updates, 1)
        d["match"] = self.match
        d["update_norm_mean"] = self.update_norm_sum / n
        d["update_norm_rms"] = float(np.sqrt(self.update_norm_sq / n))
        d["norm_gain"] = float(self.cfg["norm_gain"])
        if self.match == "heat":
            d["Q_ref"] = None if self._Q_ref_now is None else float(self._Q_ref_now)
            d["Q_ratio_to_ref"] = (d["Q_bath"] / self._Q_ref_now
                                   if self._Q_ref_now not in (None, 0.0) else None)
            d["log_scale_total"] = self.log_scale
            d["log_scale_range"] = [self.log_scale_min, self.log_scale_max]
        return d

    def memory_bytes(self) -> int:
        return 8 * self.n_params()           # the shadow is instrumentation, not the arm


def record_heat_trace(learner, stream) -> np.ndarray:
    """Feed `stream` to `learner` (e.g. an A1Replica) and return its cumulative Q_bath after
    each sample: the heat_ref trace for GHeatMatched(match='heat')."""
    out = np.empty(len(stream))
    for i, x in enumerate(stream):
        learner.observe(np.asarray(x, dtype=float))
        out[i] = learner.ledger.Q_bath
    return out


# ---------------------------------------------------------------------------
# I_frozen and I_shuffled
# ---------------------------------------------------------------------------


class IFrozen(ContrastLearner):
    name = "I_frozen"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=32, frozen_scale=A1_TRAINED_KL_RMS,
                    frozen_h_scale=A1_TRAINED_H_RMS, run_body=True)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        merged = dict(self.defaults)
        merged.update(cfg or {})
        merged["init_scale"] = float(merged["frozen_scale"])     # K, L ~ N(0, frozen_scale^2)
        super().__init__(n_vis, merged, seed)
        if self.mode != "replica":
            raise ValueError("I_frozen runs the replica schedule only")
        p = copy_params(self.params)
        if p.get("h") is not None:
            hs = float(self.cfg["frozen_h_scale"])
            p["h"] = hs * (self.rng.standard_normal(self.N)
                           + 1j * self.rng.standard_normal(self.N)) / np.sqrt(2.0)
        _rebuild_body(self, p, self.R, self.R)
        self.params0 = copy_params(self.body.params)

    def observe(self, x: np.ndarray) -> None:
        if bool(self.cfg["run_body"]):
            super().observe(x)          # injection + Langevin; _update below changes nothing
        else:
            self.n_seen += 1

    def _update(self, sc: dict, sf: dict) -> None:
        self.last_grad = sc["C"] - sf["C"]      # recorded for diagnostics; NO parameter change

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for mult in (0.25, 0.5, 1.0, 2.0):
            for hmult in (0.0, 1.0):
                for n_hid in (6, 12, 24):
                    out.append({"frozen_scale": mult * A1_TRAINED_KL_RMS,
                                "frozen_h_scale": hmult * A1_TRAINED_H_RMS, "n_hid": n_hid})
        return out


class ShuffleBuffer:
    """Per-coordinate streaming shuffle (see module doc). push(x) -> emitted vector or None."""

    def __init__(self, size: int, n_vis: int, rng):
        if size < 2:
            raise ValueError("shuffle_buffer must be >= 2")
        self.S = int(size)
        self.n_vis = int(n_vis)
        self.rng = rng
        self.buf = np.zeros((self.S, self.n_vis))
        self.fill = 0
        self.cols = np.arange(self.n_vis)

    def push(self, x: np.ndarray):
        x = np.array(x, dtype=float, copy=True).reshape(self.n_vis)
        if self.fill < self.S:
            self.buf[self.fill] = x
            self.fill += 1
            return None
        slots = self.rng.integers(0, self.S, size=self.n_vis)   # independent slot per coord
        y = self.buf[slots, self.cols].copy()
        self.buf[slots, self.cols] = x
        return y


def shuffle_stream_columns(stream: np.ndarray, rng) -> np.ndarray:
    """Offline literal version: independently permute each coordinate column of the stream."""
    s = np.array(stream, dtype=float, copy=True)
    for i in range(s.shape[1]):
        s[:, i] = s[rng.permutation(s.shape[0]), i]
    return s


class IShuffled(ContrastLearner):
    name = "I_shuffled"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=32, shuffle_buffer=64)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        self.shuffler = ShuffleBuffer(int(self.cfg["shuffle_buffer"]), self.n_vis,
                                      np.random.default_rng(np.random.SeedSequence([self.seed, 13])))
        self.n_pushed = 0
        self.n_learned = 0

    def observe(self, x: np.ndarray) -> None:
        self.n_pushed += 1
        y = self.shuffler.push(x)
        if y is None:
            return
        super().observe(y)
        self.n_learned += 1

    def thermo(self) -> dict:
        d = super().thermo()
        d["n_samples_pushed"] = self.n_pushed
        d["n_samples_learned"] = self.n_learned
        return d

    def state_bytes(self) -> int:
        return super().state_bytes() + self.shuffler.buf.nbytes


__all__ = ["HNativeCLR", "GHeatMatched", "record_heat_trace", "IFrozen", "IShuffled", "ShuffleBuffer",
           "shuffle_stream_columns", "bessel_R0", "clr_bond_update"]
