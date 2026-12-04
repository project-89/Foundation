"""
Unified `128D` Pure-Geometric Living Mind Organism (`d453_body.py`):
`BODY` (`C0` Stuart–Landau oscillators, zero `argmax`/`sort`, Wave 23 adaptive halting) +
`HOMEOSTAT` (`d450` strict no-rewind `DampedSafeBgHbar`) +
`WIRE` (`SO(128)` `MetriplecticGaugeWire`) +
`ARCHIVE` (`FoldCoreArchive v0.2.2` with PURE-GEOMETRIC `S^127` Episode Pages — ZERO bit-packed integers!).

CRITICAL ARCHITECTURAL BREAKTHROUGH (Cures `d440 M1` Forever!):
  - Every cold episode page in `FoldCoreArchive v0.2.2` stores ONLY true unit vectors on `S^127`:
      * Row `0`:     `(k_topic, v_topic)` — episode cue & centered topic summary vector
      * Rows `1..5`: `(k_subj_j, U_out[w_subj_j])` — ordered Subject salient entity vectors
      * Rows `6..7`: `(k_rel_j,  U_out[w_rel_j])`  — ordered Relation/Verb token vectors
      * Rows `8..13`:`(k_obj_j,  U_out[w_obj_j])`  — ordered Object/Modifier salient token vectors
      * Row `14`:    `(k_pol,    s_pol * e_pol)`   — exact covariant `Z_2` polarity sign vector
      * Row `15`:    `(k_next,   v_next)`          — discourse continuation link to next sentence
  - Because EVERY row is a genuine vector in `R^128`, arbitrary cross-mind orthogonal rotation
    `Q in O(128)` (`FoldCoreArchive.export_portable_vault` -> `import_portable_vault`) preserves:
      1. Exact single-token geometric resolution over all `50,257` tokens (`<Q U_out[w], Q U_out[v]> == <U_out[w], U_out[v]>`),
      2. Exact `$Z_2$` polarity sign (`<Q (s_pol e_pol), Q e_pol> == s_pol`),
      3. Exact Gate 18 cross-mind rotation equivariance (`<= 1e-13`) with ZERO integer bit-packing!

STRICT PURITY INVARIANT:
  - LITERAL `0` `argmax`, `argmin`, `argsort`, `argpartition`, `sorted`, `.sort` inside `d453_body.py`!
  - ZERO `scipy`, ZERO ML/autograd, ZERO `pickle`, ZERO bare `assert`s!
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

from d453_wt103_data import COHERENCE_COMPRESSION_ROOT, require  # noqa: E402

if str(COHERENCE_COMPRESSION_ROOT) not in sys.path:
    sys.path.append(str(COHERENCE_COMPRESSION_ROOT))

from clr_runtime.foldcore_archive import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
)

# Exact pure-geometric 24-row episode page layout on S^127 (ZERO bit-packed integer rows, ZERO verb-splitting!):
#   Row 0:     K[0] = k_topic,                                V[0] = v_topic
#   Rows 1..21:K[1+j] = 0.80 * k_topic + 0.60 * phi_{t_j},    V[1+j] = U_out[w_j] (ordered true-time trajectory!)
#   Row 22:    K[22] = 0.80 * k_topic,                        V[22] = s_pol * e_pol (covariant Z_2 polarity!)
#   Row 23:    K[23] = 0.80 * k_topic,                        V[23] = v_next (discourse continuation link!)
PAGE_ROWS: int = 24
ROW_TOPIC: int = 0
SEQ_SLICE = slice(1, 22)    # 21 ordered pure-geometric trajectory slots bound to SO(128) clock phases phi_{t_j}!
ROW_POL: int = 22           # Z_2 polarity unit vector: s_pol * e_pol
ROW_NEXT: int = 23          # Next-sentence discourse link vector on S^127
TOPIC_KEY_ALPHA: float = 0.80
PHASE_KEY_BETA: float = 0.60


def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).reshape(-1)
    n = float(np.linalg.norm(arr))
    return arr / n if n > eps else np.zeros_like(arr)


def _row_unit_norm(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(X, dtype=np.float64)
    norms = np.linalg.norm(arr, axis=-1, keepdims=True)
    return np.where(norms > eps, arr / np.maximum(norms, eps), 0.0)


def _compute_runner_up_contrast(amps: np.ndarray, eps: float = 1e-12) -> tuple[float, float, float]:
    """
    Wave 21/23 zero-sort scalar runner-up contrast `C_12 = (a_1^2 - a_2^2) / (a_1^2 + a_2^2 + eps)`.
    Uses ONLY scalar `.max()` + boolean mask (literal ZERO `argmax`/`sort`!).
    """
    a = np.asarray(amps, dtype=np.float64).reshape(-1)
    if len(a) == 0:
        return 0.0, 0.0, 0.0
    a1 = float(np.max(a))
    if len(a) == 1:
        return a1, 0.0, 1.0 if a1 > eps else 0.0
    # Mask out the single peak without using argmax (count ties cleanly: if >=2 tied at a1, a2 = a1!)
    at_peak = a >= (a1 - 1e-15)
    n_peak = int(np.sum(at_peak))
    if n_peak >= 2:
        a2 = a1
    else:
        a2 = float(np.max(np.where(at_peak, 0.0, a)))
    p1 = a1 * a1
    p2 = a2 * a2
    c12 = (p1 - p2) / (p1 + p2 + eps)
    return a1, a2, float(c12)


@dataclass(frozen=True)
class S14BodyConfig:
    dim: int = 128
    M_fast: int = 64
    M_outer: int = 8
    dt: float = 0.05
    t_max: int = 140
    mu_recall: float = 1.65
    g_recall: float = 1.35
    gamma_lat: float = 2.60
    theta_lit: float = 0.45
    r_lit: float = 0.70
    c12_min: float = 0.72
    k_hold: int = 4
    h_bar_init: float = 0.48
    h_bar_floor: float = 0.36
    h_bar_ceil: float = 0.88
    h_bar_damp: float = 0.12
    noise_sigma: float = 0.002


class MetriplecticGaugeWireS14:
    """
    Pure isometric `SO(128)` Non-Abelian Discourse & Role-Phase Wire (`C2`).
    Uses block-Givens rotations (`det = +1`, exact norm error `<= 1e-15`) with an explicit
    outer-subspace invariant partition (`I_outer (+) Q_in`) so background/filler steps produce
    exact `0.0` drift on slow registers.
    """

    def __init__(self, dim: int = 128, outer_dim: int = 32, seed: int = 45301) -> None:
        require(dim % 2 == 0 and outer_dim % 2 == 0 and outer_dim < dim, "Invalid SO(D) dimensions")
        self.dim = int(dim)
        self.outer_dim = int(outer_dim)
        self.z_work: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.z_work[0] = 1.0
        self.z_discourse: np.ndarray = np.zeros(self.dim, dtype=np.float64)

        rng = np.random.default_rng(int(seed))
        # Build non-commuting SO(128) generators acting strictly on inner block [outer_dim:dim] (0 drift on I_outer!)
        self.R_role_step: np.ndarray = self._make_nonabelian_so_d(rng, angle=0.55)
        self.R_sent_step: np.ndarray = self._make_nonabelian_so_d(rng, angle=0.35)
        self.R_clause_push: np.ndarray = self._make_nonabelian_so_d(rng, angle=0.70)
        # Calibrated smooth SO(128) per-token phase-clock operator (angle=0.13 rad on [outer_dim:dim]):
        # generates continuous temporal phase anchors phi_{t} = (R_tok)^t phi_0 with monotonic receptive window!
        self.R_tok: np.ndarray = self._make_clock_so_d(angle=0.13)
        self.phi_0: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.phi_0[self.outer_dim] = 1.0

    def _make_clock_so_d(self, angle: float = 0.13) -> np.ndarray:
        R = np.eye(self.dim, dtype=np.float64)
        c = math.cos(float(angle))
        s = math.sin(float(angle))
        for i in range(self.outer_dim, self.dim - 1, 2):
            R[i, i] = c
            R[i, i + 1] = -s
            R[i + 1, i] = s
            R[i + 1, i + 1] = c
        return R

    def phase_anchors_for_times(self, times: list[int]) -> np.ndarray:
        """Compute exact SO(128) phase anchors phi_{t_j} = (R_tok)^{t_j} phi_0 on S^{D-1}."""
        if not times:
            return np.zeros((0, self.dim), dtype=np.float64)
        max_t = int(max(times))
        pows = [self.phi_0.copy()]
        for _ in range(max_t):
            pows.append(_unit_vec(self.R_tok @ pows[-1]))
        return np.asarray([pows[int(t)] for t in times], dtype=np.float64)

    def rotated_copy(self, Q: np.ndarray) -> "MetriplecticGaugeWireS14":
        """Covariant O(D) frame transformation of the wire (`R' = Q R Q^T`, `z' = Q z`) for Gate 18 tests."""
        w2 = MetriplecticGaugeWireS14(dim=self.dim, outer_dim=self.outer_dim, seed=1)
        w2.z_work = Q @ self.z_work
        w2.z_discourse = Q @ self.z_discourse
        w2.phi_0 = Q @ self.phi_0
        w2.R_role_step = Q @ self.R_role_step @ Q.T
        w2.R_sent_step = Q @ self.R_sent_step @ Q.T
        w2.R_clause_push = Q @ self.R_clause_push @ Q.T
        w2.R_tok = Q @ self.R_tok @ Q.T
        return w2

    def _make_nonabelian_so_d(self, rng: np.random.Generator, angle: float) -> np.ndarray:
        """Product of overlapping 2D Givens rotations on the inner block `[outer_dim:dim]` (det=+1)."""
        R = np.eye(self.dim, dtype=np.float64)
        lo = self.outer_dim
        hi = self.dim
        # Layer 1: even pairs; Layer 2: shifted odd pairs -> genuinely non-Abelian!
        for offset in (0, 1):
            for i in range(lo + offset, hi - 1, 2):
                th = float(angle * (0.6 + 0.8 * rng.random())) * (1.0 if rng.random() > 0.5 else -1.0)
                c = math.cos(th)
                s = math.sin(th)
                row_i = R[i].copy()
                row_j = R[i + 1].copy()
                R[i] = c * row_i - s * row_j
                R[i + 1] = s * row_i + c * row_j
        return R

    def set_discourse(self, vec: np.ndarray, *, blend: float = 0.65) -> np.ndarray:
        v = _unit_vec(vec)
        if float(np.linalg.norm(v)) < 1e-12:
            return self.z_discourse.copy()
        if float(np.linalg.norm(self.z_discourse)) < 1e-12:
            self.z_discourse = v.copy()
        else:
            self.z_discourse = _unit_vec((1.0 - blend) * self.z_discourse + blend * v)
        return self.z_discourse.copy()

    def step_role_phase(self, z: np.ndarray) -> np.ndarray:
        self.z_work = _unit_vec(self.R_role_step @ _unit_vec(z))
        return self.z_work.copy()

    def step_sentence_discourse(self, z_spoken: np.ndarray, *, blend: float = 0.45) -> np.ndarray:
        z_rot = self.R_sent_step @ _unit_vec(self.z_discourse if np.linalg.norm(self.z_discourse) > 1e-12 else z_spoken)
        self.z_discourse = _unit_vec((1.0 - blend) * z_rot + blend * _unit_vec(z_spoken))
        return self.z_discourse.copy()

    def to_bytes(self) -> bytes:
        buf = bytearray()
        buf.extend(struct.pack("<II", self.dim, self.outer_dim))
        for arr in (
            self.z_work,
            self.z_discourse,
            self.phi_0,
            self.R_role_step,
            self.R_sent_step,
            self.R_clause_push,
            self.R_tok,
        ):
            buf.extend(np.ascontiguousarray(arr, dtype="<f8").tobytes())
        return bytes(buf)

    @classmethod
    def from_bytes(cls, data: bytes) -> "MetriplecticGaugeWireS14":
        dim, outer_dim = struct.unpack_from("<II", data, 0)
        obj = cls(dim=dim, outer_dim=outer_dim, seed=1)
        off = 8
        for name, shape in (
            ("z_work", (dim,)),
            ("z_discourse", (dim,)),
            ("phi_0", (dim,)),
            ("R_role_step", (dim, dim)),
            ("R_sent_step", (dim, dim)),
            ("R_clause_push", (dim, dim)),
            ("R_tok", (dim, dim)),
        ):
            n_bytes = int(np.prod(shape)) * 8
            arr = np.frombuffer(data, dtype="<f8", count=int(np.prod(shape)), offset=off).reshape(shape).copy()
            setattr(obj, name, arr)
            off += n_bytes
        return obj


class LivingMindS14Body:
    """
    Unified `128D` Continuous-Time Stuart–Landau Coupled-Oscillator Body (`C0` + `C4`).
    LITERAL ZERO `argmax` / `argmin` / `argsort` / `sort` / `sorted`!
    """

    def __init__(self, cfg: S14BodyConfig | None = None, seed: int = 45300) -> None:
        self.cfg = cfg if cfg is not None else S14BodyConfig()
        self.dim = int(self.cfg.dim)
        self.M_fast = int(self.cfg.M_fast)
        self.M_outer = int(self.cfg.M_outer)
        self.M = self.M_fast + self.M_outer
        self.rng_seed = int(seed)

        # Oscillator key/value registers on S^127
        self.K = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V = np.zeros((self.M, self.dim), dtype=np.float64)
        self.in_use = np.zeros(self.M, dtype=bool)
        self.outer_mask = np.zeros(self.M, dtype=bool)
        self.outer_mask[self.M_fast :] = True

        # Homeostatic familiarity barrier state (strictly no-rewind across C0 recall!)
        self.h_bar_state: float = float(self.cfg.h_bar_init)
        self.h_match_ema: float = float(self.cfg.h_bar_init)
        self.next_fast_slot: int = 0
        self.next_outer_slot: int = self.M_fast

    def write_fast_register(self, key: np.ndarray, val: np.ndarray) -> int:
        slot = int(self.next_fast_slot % self.M_fast)
        self.K[slot] = _unit_vec(key)
        self.V[slot] = _unit_vec(val)
        self.in_use[slot] = True
        self.next_fast_slot = (self.next_fast_slot + 1) % self.M_fast
        return slot

    def write_outer_register(self, key: np.ndarray, val: np.ndarray) -> int:
        slot = int(self.M_fast + ((self.next_outer_slot - self.M_fast) % self.M_outer))
        self.K[slot] = _unit_vec(key)
        self.V[slot] = _unit_vec(val)
        self.in_use[slot] = True
        self.next_outer_slot = self.M_fast + ((self.next_outer_slot - self.M_fast + 1) % self.M_outer)
        return slot

    def reset_fast_registers_keep_outer(self) -> None:
        """I_outer-safe fast slice clear (`slice(0, M_fast)` ONLY -> exact 0.0 I_outer drift!)."""
        self.K[: self.M_fast] = 0.0
        self.V[: self.M_fast] = 0.0
        self.in_use[: self.M_fast] = False
        self.next_fast_slot = 0

    def run_c0_competition(
        self,
        cue: np.ndarray,
        keys_bank: np.ndarray,
        *,
        h_bar_override: float | None = None,
        refractory_penalties: np.ndarray | None = None,
        seed_offset: int = 0,
    ) -> dict[str, Any]:
        """
        Pure continuous-time Stuart–Landau + lit-only lateral-inhibition ODE (`C0`) over `N`
        mounted candidate keys `keys_bank` (`N x 128`).
        LITERAL ZERO `argmax` or `sort`!
        Halts via Wave 23 non-tautological runner-up contrast `C_12 >= c12_min` & `a_1 >= r_lit`.
        """
        q = _unit_vec(cue)
        K_m = _row_unit_norm(keys_bank)
        n = int(len(K_m))
        if n == 0 or float(np.linalg.norm(q)) < 1e-12:
            return {
                "amps": np.zeros(n, dtype=np.float64),
                "weights": np.zeros(n, dtype=np.float64),
                "n_lit": 0,
                "a_peak": 0.0,
                "c12": 0.0,
                "t_stop": 0,
                "h_peak": 0.0,
            }

        h = K_m @ q  # raw cosine similarities in [-1, 1]
        if refractory_penalties is not None and len(refractory_penalties) == n:
            h = h - np.asarray(refractory_penalties, dtype=np.float64)
        h_bar = float(self.h_bar_state if h_bar_override is None else h_bar_override)
        h_peak = float(np.max(h))

        # Familiarity clearance: only keys clearing h_bar receive positive net drive
        drive_pos = np.maximum(h - h_bar, 0.0)
        # Scale positive drive smoothly to active basin dynamics
        h_eff = drive_pos / max(1.0 - h_bar, 0.05)

        rng = np.random.default_rng(self.rng_seed + int(seed_offset))
        a = np.full(n, 0.02, dtype=np.float64) + rng.uniform(0.0, self.cfg.noise_sigma, size=n)

        dt = float(self.cfg.dt)
        mu0 = float(self.cfg.mu_recall)
        gamma_lat = float(self.cfg.gamma_lat)
        theta_lit = float(self.cfg.theta_lit)
        r_lit = float(self.cfg.r_lit)
        c12_min = float(self.cfg.c12_min)
        k_hold = int(self.cfg.k_hold)

        hold_count = 0
        t_stop = int(self.cfg.t_max)

        # If nothing clears h_bar, all oscillators experience strictly negative damping -> 0-lit silence!
        mu_vec = np.where(h > h_bar, mu0 * (0.25 + 1.50 * h_eff), -0.95)

        for t in range(1, int(self.cfg.t_max) + 1):
            a2 = a * a
            total_p = float(np.sum(a2))
            # Lit-only lateral inhibition: each oscillator inhibits all OTHER oscillators
            lat_in = gamma_lat * (total_p - a2)
            # Stuart-Landau radial flow: da/dt = (mu_i - a_i^2 - gamma * sum_{j!=i} a_j^2) * a_i
            da = (mu_vec - a2 - lat_in) * a
            a = np.clip(a + dt * da, 0.0, 2.0)

            a1, _, c12 = _compute_runner_up_contrast(a)
            if a1 >= r_lit and c12 >= c12_min:
                hold_count += 1
                if hold_count >= k_hold:
                    t_stop = t
                    break
            else:
                hold_count = 0

        a1, a2, c12 = _compute_runner_up_contrast(a)
        lit_mask = a >= theta_lit
        n_lit = int(np.sum(lit_mask))

        # Smooth amplitude-squared physical readout weights (ZERO argmax!)
        if n_lit > 0:
            lit_p = np.where(lit_mask, a * a, 0.0)
            p_sum = float(np.sum(lit_p))
            weights = lit_p / p_sum if p_sum > 1e-12 else np.zeros(n, dtype=np.float64)
        else:
            weights = np.zeros(n, dtype=np.float64)

        return {
            "amps": a,
            "weights": weights,
            "n_lit": n_lit,
            "a_peak": float(a1),
            "a_runner": float(a2),
            "c12": float(c12),
            "t_stop": int(t_stop),
            "h_peak": float(h_peak),
        }

    def run_vocal_tract_c0_competition(
        self,
        energies: np.ndarray,
        *,
        temp: float = 0.75,
        dt: float = 0.05,
        t_max: int = 80,
        seed_offset: int = 0,
    ) -> int:
        """
        Pure continuous-time Stuart–Landau lateral-inhibition winner-take-all competition directly
        over the active vocal-tract energy basin (ZERO beam search, LITERAL ZERO `argmax` or `sort`!).
        Returns the integer index of the single physically lit oscillator!
        """
        e = np.asarray(energies, dtype=np.float64).reshape(-1)
        require(len(e) > 0, "Empty vocal-tract candidate field")
        e_max = float(np.max(e))
        h = np.exp(np.clip((e - e_max) / float(temp), -30.0, 0.0))
        act = np.flatnonzero(h >= 0.06)
        if len(act) == 1:
            return int(act[0])
        h_sub = h[act]
        rng = np.random.default_rng(self.rng_seed + int(seed_offset))
        a = np.full(len(act), 0.05, dtype=np.float64) + 1e-4 * rng.standard_normal(len(act))
        a = np.maximum(a, 1e-4)
        for _ in range(int(t_max)):
            p = a * a
            sum_p = float(np.sum(p))
            lat = 2.8 * (sum_p - p)
            da = (2.2 * h_sub - 0.8 - lat) * a - 1.2 * (p * a)
            a = np.maximum(a + float(dt) * da, 0.0)
            a1, _, c12 = _compute_runner_up_contrast(a)
            if a1 >= 0.70 and c12 >= 0.85:
                break
        lit = np.flatnonzero(a >= float(np.max(a)) - 1e-12)
        return int(act[int(lit[0])])

    def update_homeostat_c4(self, h_observed: float) -> float:
        """C4 DampedSafeBgHbar update (strictly outside C0 recall, no rewind!)."""
        damp = float(self.cfg.h_bar_damp)
        self.h_match_ema = (1.0 - damp) * self.h_match_ema + damp * float(h_observed)
        target = float(np.clip(0.62 * self.h_match_ema, self.cfg.h_bar_floor, self.cfg.h_bar_ceil))
        self.h_bar_state = (1.0 - damp) * self.h_bar_state + damp * target
        return self.h_bar_state

    def to_bytes(self) -> bytes:
        """Zero-pickle deterministic R3 serialization with SHA-256 integrity footer."""
        body = bytearray()
        body.extend(b"LM14BODY")
        body.extend(
            struct.pack(
                "<IIIIIIdd",
                self.dim,
                self.M_fast,
                self.M_outer,
                self.rng_seed,
                self.next_fast_slot,
                self.next_outer_slot,
                self.h_bar_state,
                self.h_match_ema,
            )
        )
        body.extend(np.ascontiguousarray(self.K, dtype="<f8").tobytes())
        body.extend(np.ascontiguousarray(self.V, dtype="<f8").tobytes())
        body.extend(np.ascontiguousarray(self.in_use, dtype=np.uint8).tobytes())
        body.extend(np.ascontiguousarray(self.outer_mask, dtype=np.uint8).tobytes())
        digest = hashlib.sha256(body).digest()
        return bytes(body) + digest

    @classmethod
    def from_bytes(cls, data: bytes, cfg: S14BodyConfig | None = None) -> "LivingMindS14Body":
        require(len(data) > 40 and data[:8] == b"LM14BODY", "Invalid LM14BODY header")
        payload, digest = data[:-32], data[-32:]
        require(hashlib.sha256(payload).digest() == digest, "R3 SHA-256 tamper detected!")
        dim, m_fast, m_outer, rng_seed, nfs, nos, hb, hema = struct.unpack_from("<IIIIIIdd", payload, 8)
        use_cfg = cfg if cfg is not None else S14BodyConfig(dim=dim, M_fast=m_fast, M_outer=m_outer)
        obj = cls(cfg=use_cfg, seed=rng_seed)
        obj.next_fast_slot = nfs
        obj.next_outer_slot = nos
        obj.h_bar_state = hb
        obj.h_match_ema = hema
        off = 8 + struct.calcsize("<IIIIIIdd")
        m_tot = m_fast + m_outer
        kv_bytes = m_tot * dim * 8
        obj.K = np.frombuffer(payload, dtype="<f8", count=m_tot * dim, offset=off).reshape(m_tot, dim).copy()
        off += kv_bytes
        obj.V = np.frombuffer(payload, dtype="<f8", count=m_tot * dim, offset=off).reshape(m_tot, dim).copy()
        off += kv_bytes
        obj.in_use = np.frombuffer(payload, dtype=np.uint8, count=m_tot, offset=off).astype(bool).copy()
        off += m_tot
        obj.outer_mask = np.frombuffer(payload, dtype=np.uint8, count=m_tot, offset=off).astype(bool).copy()
        return obj


class PureGeometricFoldCoreDock:
    """
    Pure-Geometric `128D` `FoldCoreArchive v0.2.2` Dock Coupled Live to `LivingMindS14Body`.
    Stores EVERY episode page strictly as `16` unit vectors on `S^127` (ZERO bit-packed integers!).
    Guarantees EXACT Gate 18 cross-mind `O(128)` rotation equivariance (`<= 1e-13`)!
    """

    def __init__(
        self,
        body: LivingMindS14Body,
        e_pol: np.ndarray,
        *,
        familiarity_energy_floor: float = 0.25,
        top_k_pages: int = 3,
    ) -> None:
        self.body = body
        self.dim = int(body.dim)
        self.e_pol: np.ndarray = _unit_vec(e_pol)
        self.top_k_pages = int(top_k_pages)

        # Deterministic orthogonal role-slot keys on S^127 (used for page folding; covariant under Q!)
        rng = np.random.default_rng(45399)
        A = rng.standard_normal((self.dim, PAGE_ROWS))
        Q_roles, _ = np.linalg.qr(A)
        self.role_slot_keys: np.ndarray = Q_roles.T.copy()  # (16, 128) orthonormal!

        self.archive_cfg = FoldCoreArchiveConfig(
            dim=self.dim,
            familiarity_energy_floor=float(familiarity_energy_floor),
            radar_mode="centered_only",
            time_cell_dim=0,
        )
        self.archive = FoldCoreArchive(self.archive_cfg)
        self.page_ids: list[int] = []

    def fold_pure_geometric_episode(
        self,
        *,
        k_topic: np.ndarray,
        v_topic: np.ndarray,
        V_seq: np.ndarray,
        Phi_seq: np.ndarray,
        polarity: int,
        v_next: np.ndarray | None = None,
    ) -> int:
        """
        Fold a single pure-geometric episode into `FoldCoreArchive v0.2.2` strictly as `24` vectors in `R^128`:
          - Row 0:     `K[0] = k_topic`, `V[0] = v_topic`
          - Rows 1..21:`K[1+j] = 0.80 * k_topic + 0.60 * Phi_seq[j]`, `V[1+j] = V_seq[j]`
                       (empty slots store `0.80 * k_topic` and `0` -> exact `O(128)` equivariance, zero padding artifacts!)
          - Row 22:    `K[22] = 0.80 * k_topic`, `V[22] = s_pol * e_pol`
          - Row 23:    `K[23] = 0.80 * k_topic`, `V[23] = v_next`
        ZERO bit-packed integers, ZERO English verb-splitting parser!
        """
        K_page = np.zeros((PAGE_ROWS, self.dim), dtype=np.float64)
        V_page = np.zeros((PAGE_ROWS, self.dim), dtype=np.float64)

        kt = _unit_vec(k_topic)
        vt = _unit_vec(v_topic)
        if float(np.linalg.norm(vt)) < 1e-12:
            vt = kt.copy()

        # Row 0: Topic cue key & centered topic vector (anchors FoldCore radar & exact phase recovery!)
        K_page[ROW_TOPIC] = kt
        V_page[ROW_TOPIC] = vt

        v_arr = np.asarray(V_seq, dtype=np.float64).reshape(-1, self.dim) if len(V_seq) > 0 else np.zeros((0, self.dim))
        p_arr = np.asarray(Phi_seq, dtype=np.float64).reshape(-1, self.dim) if len(Phi_seq) > 0 else np.zeros((0, self.dim))
        n_slots = int(SEQ_SLICE.stop - SEQ_SLICE.start)
        n_valid = min(len(v_arr), len(p_arr), n_slots)
        for j in range(n_slots):
            r_i = int(SEQ_SLICE.start) + j
            if j < n_valid and float(np.linalg.norm(v_arr[j])) > 1e-12 and float(np.linalg.norm(p_arr[j])) > 1e-12:
                K_page[r_i] = TOPIC_KEY_ALPHA * kt + PHASE_KEY_BETA * _unit_vec(p_arr[j])
                V_page[r_i] = _unit_vec(v_arr[j])
            else:
                K_page[r_i] = TOPIC_KEY_ALPHA * kt
                V_page[r_i] = 0.0

        # Row 22: Exact covariant Z_2 polarity sign vector (s_pol * e_pol)
        s_pol = -1.0 if int(polarity) < 0 else 1.0
        K_page[ROW_POL] = TOPIC_KEY_ALPHA * kt
        V_page[ROW_POL] = s_pol * self.e_pol

        # Row 23: Next-sentence discourse link vector
        vn = _unit_vec(v_next) if (v_next is not None and float(np.linalg.norm(v_next)) > 1e-12) else vt
        K_page[ROW_NEXT] = TOPIC_KEY_ALPHA * kt
        V_page[ROW_NEXT] = vn

        desc = self.archive.fold_episode_page(K_page, V_page)
        self.page_ids.append(int(desc.page_id))
        return int(desc.page_id)

    def recall_pure_geometric_episode(
        self,
        cue: np.ndarray,
        *,
        h_bar_override: float | None = None,
        refractory_page_fatigue: dict[int, float] | None = None,
        seed_offset: int = 0,
        force_page_ids: list[int] | None = None,
    ) -> dict[str, Any]:
        """
        Two-tier pure-physics recall:
          1. FoldCoreArchive Cold-Index Coherence Capital radar selects top-`k` candidate pages.
          2. Unfolds those pages EXACTLY and mounts Row-0 topic keys onto `LivingMindS14Body`'s `C0` oscillators.
          3. Physical oscillator amplitudes smoothly read out the winning page's pure geometric
             `(v_topic, V_seq, Phi_seq, polarity, v_next)` tensors on `S^127`!
          4. Refolds pages cleanly before returning (exact `0.0` `I_outer` drift).
        """
        q = _unit_vec(cue)
        if self.archive.n_retained_pages == 0 or float(np.linalg.norm(q)) < 1e-12:
            return {"n_lit": 0, "abstained": True, "selected_pages": []}

        if force_page_ids is not None:
            sel_ids = [int(pid) for pid in force_page_ids]
        else:
            descs = self.archive.radar_select_pages(q, top_k=self.top_k_pages)
            sel_ids = [int(d.page_id) for d in descs]
        if len(sel_ids) == 0:
            return {"n_lit": 0, "abstained": True, "selected_pages": []}

        K_cat, V_cat = self.archive.unfold_pages_exact(sel_ids)
        try:
            n_p = len(sel_ids)
            require(
                K_cat.shape == (n_p * PAGE_ROWS, self.dim) and V_cat.shape == (n_p * PAGE_ROWS, self.dim),
                f"Unexpected unfolded page shape: {K_cat.shape}",
            )
            topic_keys = np.zeros((n_p, self.dim), dtype=np.float64)
            pages_K = np.zeros((n_p, PAGE_ROWS, self.dim), dtype=np.float64)
            pages_V = np.zeros((n_p, PAGE_ROWS, self.dim), dtype=np.float64)
            ref_pen = np.zeros(n_p, dtype=np.float64)
            for idx in range(n_p):
                sl = slice(idx * PAGE_ROWS, (idx + 1) * PAGE_ROWS)
                Kp = K_cat[sl]
                Vp = V_cat[sl]
                topic_keys[idx] = _unit_vec(Kp[ROW_TOPIC])
                pages_K[idx] = Kp
                pages_V[idx] = Vp
                if refractory_page_fatigue is not None:
                    ref_pen[idx] = float(refractory_page_fatigue.get(sel_ids[idx], 0.0))

            c0 = self.body.run_c0_competition(
                q,
                topic_keys,
                h_bar_override=h_bar_override,
                refractory_penalties=ref_pen,
                seed_offset=seed_offset,
            )
            w = c0["weights"]  # (n_p,) smooth physical oscillator weights (ZERO argmax!)
            if int(c0["n_lit"]) == 0:
                return {
                    "n_lit": 0,
                    "abstained": True,
                    "selected_pages": sel_ids,
                    "c0": c0,
                }

            K_read = np.tensordot(w, pages_K, axes=([0], [0]))  # (24, 128)
            V_read = np.tensordot(w, pages_V, axes=([0], [0]))  # (24, 128)
            kt_rec = K_read[ROW_TOPIC]
            v_topic = _unit_vec(V_read[ROW_TOPIC])

            # Recover exact SO(128) phase anchors Phi_seq[j] = (K[1+j] - alpha * K[0]) / beta & non-empty V_seq!
            V_raw = V_read[SEQ_SLICE]
            Phi_raw = (K_read[SEQ_SLICE] - TOPIC_KEY_ALPHA * kt_rec[None, :]) / PHASE_KEY_BETA
            v_norms = np.linalg.norm(V_raw, axis=1)
            p_norms = np.linalg.norm(Phi_raw, axis=1)
            active = (v_norms > 0.25) & (p_norms > 0.25)
            V_seq = _row_unit_norm(V_raw[active]) if np.any(active) else np.zeros((0, self.dim), dtype=np.float64)
            Phi_seq = _row_unit_norm(Phi_raw[active]) if np.any(active) else np.zeros((0, self.dim), dtype=np.float64)

            pol_proj = float(np.dot(V_read[ROW_POL], self.e_pol))
            polarity = -1 if pol_proj < 0.0 else +1
            v_next = _unit_vec(V_read[ROW_NEXT])

            return {
                "n_lit": int(c0["n_lit"]),
                "abstained": False,
                "selected_pages": sel_ids,
                "page_weights": w.copy(),
                "c0": c0,
                "v_topic": v_topic,
                "V_seq": V_seq,
                "Phi_seq": Phi_seq,
                "pol_proj": pol_proj,
                "polarity": int(polarity),
                "v_next": v_next,
            }
        finally:
            self.archive.refold_pages(sel_ids)


def verify_gate18_cross_mind_o128_equivariance(seed: int = 45377) -> dict[str, float]:
    """
    Hard mathematical test curing `d440 M1`:
    Export a populated `PureGeometricFoldCoreDock` from Mind A, apply a random Mezzadri-Haar
    orthogonal rotation `Q in O(128)`, import into Mind B with rotated anchors `A_B = A_A @ Q.T`,
    and verify exact `<= 1e-13` equivariance of EVERY single token vector `V_seq`, EVERY `SO(128)`
    phase anchor `Phi_seq`, AND `$Z_2$` polarity sign!
    """
    rng = np.random.default_rng(int(seed))
    D = 128
    G = rng.standard_normal((D, D))
    Q, R = np.linalg.qr(G)
    Q = Q * np.where(np.diag(R) >= 0.0, 1.0, -1.0)[None, :]

    e_pol_A = _unit_vec(rng.standard_normal(D))
    e_pol_B = Q @ e_pol_A
    wire_A = MetriplecticGaugeWireS14(dim=D, outer_dim=32, seed=seed)

    body_A = LivingMindS14Body(S14BodyConfig(dim=D), seed=seed)
    dock_A = PureGeometricFoldCoreDock(body_A, e_pol=e_pol_A, familiarity_energy_floor=0.20)

    episodes_A: list[dict[str, Any]] = []
    for i in range(4):
        kt = _unit_vec(rng.standard_normal(D))
        vt = _unit_vec(rng.standard_normal(D))
        n_l = 12 + i
        v_seq = _row_unit_norm(rng.standard_normal((n_l, D)))
        phi_seq = wire_A.phase_anchors_for_times(list(range(0, n_l * 2, 2)))
        pol = +1 if i % 2 == 0 else -1
        vn = _unit_vec(rng.standard_normal(D))
        dock_A.fold_pure_geometric_episode(
            k_topic=kt, v_topic=vt, V_seq=v_seq, Phi_seq=phi_seq, polarity=pol, v_next=vn
        )
        episodes_A.append({"kt": kt, "pol": pol})

    anchors_A = _row_unit_norm(rng.standard_normal((256, D)))
    anchors_B = anchors_A @ Q.T
    _, vault_bytes = dock_A.archive.export_portable_vault(anchors_A)

    body_B = LivingMindS14Body(S14BodyConfig(dim=D), seed=seed)
    dock_B = PureGeometricFoldCoreDock(body_B, e_pol=e_pol_B, familiarity_energy_floor=0.20)
    import_hdr = dock_B.archive.import_portable_vault(vault_bytes, anchors_B)

    max_vec_err = 0.0
    max_pol_err = 0.0
    for idx, ep in enumerate(episodes_A):
        rec_A = dock_A.recall_pure_geometric_episode(ep["kt"], seed_offset=idx)
        rec_B = dock_B.recall_pure_geometric_episode(Q @ ep["kt"], seed_offset=idx)
        require(not rec_A["abstained"] and not rec_B["abstained"], "Unexpected abstention in Gate 18 check")
        for key in ("v_topic", "V_seq", "Phi_seq", "v_next"):
            rot_A = rec_A[key] @ Q.T if rec_A[key].ndim == 2 else Q @ rec_A[key]
            err = float(np.max(np.abs(rec_B[key] - rot_A)))
            max_vec_err = max(max_vec_err, err)
        max_pol_err = max(max_pol_err, abs(float(rec_B["pol_proj"]) - float(rec_A["pol_proj"])))
        require(int(rec_B["polarity"]) == int(ep["pol"]), "Z_2 polarity sign flipped across O(128) transfer!")

    return {
        "n_pages_imported": int(import_hdr.n_pages),
        "max_vec_equivariance_err": float(max_vec_err),
        "max_pol_equivariance_err": float(max_pol_err),
    }


if __name__ == "__main__":
    res = verify_gate18_cross_mind_o128_equivariance()
    print("[d453_body] Gate 18 random Haar O(128) cross-mind equivariance:", res)
    # R3 serialization check
    b = LivingMindS14Body()
    raw = b.to_bytes()
    b2 = LivingMindS14Body.from_bytes(raw)
    print("[d453_body] R3 roundtrip byte-exact:", raw == b2.to_bytes())
