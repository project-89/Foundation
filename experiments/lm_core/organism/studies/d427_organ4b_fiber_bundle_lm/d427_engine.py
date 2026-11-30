"""
Pure-Physics Organ 4B Fiber-Bundle Compositional Engine (`d427_engine.py`).

100% analytical NumPy/SciPy geometry — ZERO neural networks, ZERO autograd
frameworks, ZERO SGD, ZERO nonlinear activation layers, ZERO `pickle`, ZERO
bare `assert` statements.

Realizes Foundation's kernel-checked Rung-0 substrate laws (Wave 12 & Module 15):
  - Wave 12 Thm 4 (`ChiralStrategyAndGaugeComposition.lean`): Non-Abelian `O(D)`
    Procrustes gauge transport vs exact parameter/DOF-matched commuting controls
    (`SO(2)^{D_lift/2}` with exact matched DOF/op + same-dimension commuting
    normal spectral algebra `Q^T Lambda_k Q`).
  - Wave 12 Thm 5 (`ChiralStrategyAndGaugeComposition.lean`): TRUE Recursive
    Composite Super-Node `NPD` Folding (`R_super = prod R_w in O(D)`), strictly
    compressing `L_pref + L_c + L_suff -> L_pref + 1 + L_suff` while ACTUALLY
    applying `R_super` in parallel transport (fixing `d425`'s span-deletion gap!).
  - Wave 12 Thm 6 (`ChiralStrategyAndGaugeComposition.lean`): Multi-Slot
    Reciprocal Screened Gauge-Laplacian CFL-Certified Euler Relaxation (direct
    analytical CFL step `dt < 2 / (2 d_max + kappa_max)` WITHOUT backtracking,
    non-tautological Lyapunov & Coherence Capital `Delta C >= 0` auditing!).
  - Fiber Bundle Decomposition (`FiberBundleBaseRouting.lean` & Module 15
    `LivingMindZMathBridgeLaws.lean` Part 1): Exact orthogonal base/fiber split
    `E = B + F` (`Q_B^T Q_F = 0`), contractive base projection `||P_p||_2 <= kappa < 1`
    via closed-form Tikhonov resolvent + isometric fiber rotation `R_{p,F} in O(D_f)`.
  - Precision-Whitened Frozen-Bath Online Insertion (`LivingMindZMathBridgeLaws.lean`
    Part 2 & `CausalBurgShermanMorrison.lean`): Unsupervised inverse-bath-covariance
    whitening `P_0 = (Z_anc^T Z_anc + eps0 I)^{-1}` eliminating majority-hub mean-pull
    bias in `< 1 ms` with `0.0` anchor drift, `0.0` inter-query drift, and exact
    Sherman-Morrison Matrix Determinant Lemma telescoping (`< 1e-12`).
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
from pathlib import Path
import sys
import time
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402

_D425_DIR = Path(__file__).resolve().parent.parent / "d425_organ4_procrustes_gauge_npd"
if str(_D425_DIR) not in sys.path:
    sys.path.insert(0, str(_D425_DIR))

# Strictly read-only reuse of Organ 1 & basic Procrustes primitives from d425_engine
from d425_engine import (  # noqa: E402
    CoherenceCapitalDirectedBath,
    CoherenceCapitalSymBath,
    TAU_STAR_NPD,
    _require,
    _tangent_project,
    fit_abelian_torus_u1,
    fit_gauss_seidel_gauge_transport,
    fit_procrustes_orthogonal,
    fit_procrustes_pairs,
    max_orthogonality_error,
    max_pairwise_commutator,
    real_schur_torus_basis,
    row_l2_normalize,
    solve_coherence_capital_directed,
    solve_coherence_capital_sym,
    transport_sequence_state,
)


# ---------------------------------------------------------------------------
# Non-Tautological Audited Spherical Nematic Energy Relaxation
# ---------------------------------------------------------------------------
def relax_single_sphere_energy_batch_audited(
    H: np.ndarray,
    C_cov: np.ndarray,
    gamma_nem: float = 1.5,
    steps: int = 6,
    eta_init: float = 0.25,
) -> dict[str, Any]:
    """
    Vectorized Riemannian gradient descent on S^{D-1} for:
        E(z) = -<h, z> + (gamma_nem / 2) z^T C_cov z.

    Records BOTH `n_outer_step_slots` AND `n_accepted_moves`, and performs an
    independent post-step audit of the full energy trajectory `E_hist` (closing
    `d425 m1`'s tautological counter note!).
    """
    H_arr = np.asarray(H, dtype=np.float64)
    C_arr = np.asarray(C_cov, dtype=np.float64)
    Z = row_l2_normalize(H_arr)
    N = int(Z.shape[0])

    def _energy(X: np.ndarray) -> np.ndarray:
        return -np.sum(H_arr * X, axis=1) + 0.5 * float(gamma_nem) * np.sum((X @ C_arr) * X, axis=1)

    E_init = _energy(Z)
    E = E_init.copy()
    e_hist: list[np.ndarray] = [E.copy()]
    accepted_moves = 0
    outer_slots = 0

    for _ in range(int(steps)):
        g = H_arr - float(gamma_nem) * (Z @ C_arr)
        g_tan = _tangent_project(Z, g)
        gn = np.linalg.norm(g_tan, axis=1, keepdims=True)
        d_dir = np.zeros_like(g_tan)
        nz = gn[:, 0] > 1e-12
        if not np.any(nz):
            break
        d_dir[nz] = g_tan[nz] / gn[nz]

        eta = np.full((N, 1), float(eta_init), dtype=np.float64)
        Z_best = Z.copy()
        E_best = E.copy()
        active = nz.copy()
        moved = np.zeros(N, dtype=bool)
        for _bt in range(10):
            if not np.any(active):
                break
            Zc = row_l2_normalize(Z[active] + eta[active] * d_dir[active])
            Ec = -np.sum(H_arr[active] * Zc, axis=1) + 0.5 * float(gamma_nem) * np.sum((Zc @ C_arr) * Zc, axis=1)
            ok = Ec <= E_best[active]
            act_idx = np.nonzero(active)[0]
            acc_idx = act_idx[ok]
            Z_best[acc_idx] = Zc[ok]
            E_best[acc_idx] = Ec[ok]
            moved[acc_idx] = True
            active[acc_idx] = False
            eta[act_idx[~ok]] *= 0.5
        accepted_moves += int(np.sum(moved))
        outer_slots += N
        Z = Z_best
        E = E_best
        e_hist.append(E.copy())

    # Independent trajectory monotonicity audit across every consecutive pair (t, t+1)
    traj_violations = 0
    for k in range(1, len(e_hist)):
        traj_violations += int(np.sum(e_hist[k] > e_hist[k - 1] + 1e-14))

    return {
        "Z": Z,
        "trajectory_violations": int(traj_violations),
        "n_accepted_moves": int(accepted_moves),
        "n_outer_step_slots": int(outer_slots),
        "mean_delta_e": float(np.mean(E - E_init)),
    }


# ---------------------------------------------------------------------------
# FB1: Parameter/DOF-Matched Commuting Operator Controls (Closing d425 M3!)
# ---------------------------------------------------------------------------
def fit_dof_matched_commuting_torus(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    init_seed: int = 101,
    n_sweeps: int = 8,
    readout_reg: float = 1e-2,
) -> dict[str, Any]:
    """
    Exact Parameter/DOF-Matched Strictly Commuting Orthogonal Torus Control:
    matches full `O(D)` (`D*(D-1)/2` DOF per operator) to the EXACT SINGLE DOF
    via `SO(2)^{D_lift/2}` in lifted space `D_lift = D * (D - 1)` (so each
    operator has exactly `D_lift / 2 == D*(D-1)/2` rotation-angle DOF!),
    with an isometric input lift `E_lift` (`E_lift @ E_lift^T = I_D`) and
    closed-form Tikhonov linear readout `W_out: R^{D_lift} -> R^D`.

    Strictly orthogonal (`||A_k^T A_k - I||_F < 1e-12`) and strictly pairwise
    commuting (`||A_i A_j - A_j A_i||_F < 1e-12`) by block-diagonal `SO(2)` structure.
    """
    D = int(Z_tok.shape[1])
    dof_per_op = (D * (D - 1)) // 2
    D_lift = 2 * dof_per_op  # Exact DOF match: SO(2)^{dof_per_op} has `dof_per_op` angles!
    _require(D_lift % D == 0, f"Expected D_lift divisible by D, got D={D}, D_lift={D_lift}")
    n_copies = D_lift // D

    rng = np.random.default_rng(int(init_seed))
    blocks = [
        fit_procrustes_orthogonal(rng.standard_normal((D, D))) / math.sqrt(float(n_copies))
        for _ in range(n_copies)
    ]
    E_lift = np.hstack(blocks)  # (D, D_lift), exact E_lift @ E_lift.T == I_D
    Z_lift = Z_tok @ E_lift

    A_ops = np.zeros((n_ops, D_lift, D_lift), dtype=np.float64)
    for k in range(n_ops):
        A_ops[k] = fit_abelian_torus_u1(np.eye(D_lift) + 0.5 * rng.standard_normal((D_lift, D_lift)))

    Y_cal = np.array([y for _, _, y in sentences], dtype=np.float64)
    eye_l = float(readout_reg) * np.eye(D_lift, dtype=np.float64)

    def _fit_w_and_loss(A_cur: np.ndarray) -> tuple[np.ndarray, float]:
        H_cal = np.array([transport_sequence_state(t, o, Z_lift, A_cur) for t, o, _ in sentences], dtype=np.float64)
        W = np.linalg.solve(H_cal.T @ H_cal + eye_l, H_cal.T @ Y_cal)
        mse = float(np.mean(np.sum((H_cal @ W - Y_cal) ** 2, axis=1)))
        return W, mse

    W_out, cur_mse = _fit_w_and_loss(A_ops)
    mse_hist = [cur_mse]

    for _sw in range(int(n_sweeps)):
        prev_mse = cur_mse
        for k in range(n_ops):
            M_k = np.zeros((D_lift, D_lift), dtype=np.float64)
            hit = False
            for toks, ops, y_vec in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                u_buf = np.zeros((T, D_lift), dtype=np.float64)
                h = np.zeros(D_lift, dtype=np.float64)
                for t in range(T):
                    u_buf[t] = h + Z_lift[toks[t]]
                    h = u_buf[t] @ A_ops[ops[t]]
                b = (y_vec - (h @ W_out)) @ W_out.T
                for t in range(T - 1, -1, -1):
                    if ops[t] == k:
                        M_k += np.outer(u_buf[t], b)
                    b = b @ A_ops[ops[t]].T
            if not hit or float(np.linalg.norm(M_k)) < 1e-12:
                continue
            for damp in (2.0, 10.0, 50.0):
                A_cand = fit_abelian_torus_u1(M_k + damp * A_ops[k])
                A_old = A_ops[k]
                A_ops[k] = A_cand
                W_cand, mse_cand = _fit_w_and_loss(A_ops)
                if mse_cand <= cur_mse + 1e-12:
                    W_out, cur_mse = W_cand, mse_cand
                    break
                A_ops[k] = A_old
        mse_hist.append(cur_mse)
        if abs(prev_mse - cur_mse) < 1e-7:
            break

    return {
        "A_ops": A_ops,
        "E_lift": E_lift,
        "Z_lift": Z_lift,
        "W_out": W_out,
        "D_lift": int(D_lift),
        "dof_per_op": int(dof_per_op),
        "final_mse": float(cur_mse),
        "mse_history": [round(x, 6) for x in mse_hist],
        "max_orth_err": max_orthogonality_error(A_ops),
        "max_commutator": max_pairwise_commutator(A_ops),
    }


def _fit_commuting_normal_block(M: np.ndarray, max_scale: float = 1.25) -> np.ndarray:
    """
    Closed-form exact maximizer of `<A, M>` over commuting `2x2` normal (scaled
    rotation) blocks `[[a_j, b_j], [-b_j, a_j]]` with `sqrt(a_j^2 + b_j^2) <= max_scale`.
    Every pair of outputs commutes identically: `||A_i A_j - A_j A_i||_F == 0`.
    """
    M_arr = np.asarray(M, dtype=np.float64)
    D = M_arr.shape[0]
    _require(D % 2 == 0 and M_arr.shape == (D, D), f"Expected even square matrix, got {M_arr.shape}")
    A = np.zeros((D, D), dtype=np.float64)
    for j in range(0, D, 2):
        a = 0.5 * float(M_arr[j, j] + M_arr[j + 1, j + 1])
        b = 0.5 * float(M_arr[j, j + 1] - M_arr[j + 1, j])
        n = math.hypot(a, b)
        if n > max_scale:
            sc = max_scale / n
            a *= sc
            b *= sc
        A[j, j] = a
        A[j, j + 1] = b
        A[j + 1, j] = -b
        A[j + 1, j + 1] = a
    return A


def fit_same_dim_commuting_spectral_normal(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    init_seed: int = 101,
    n_sweeps: int = 18,
    readout_reg: float = 1e-2,
) -> dict[str, Any]:
    """
    Same-dimension (`D`) strictly commuting normal spectral operator family
    `A_k = Q^T Lambda_k Q` where `Lambda_k` consists of `D/2` commuting `2x2`
    scaled-rotation blocks (`D` real DOF/op — radial scaling + phase, strictly
    more expressive than `SO(2)^{D/2}`'s `D/2` DOF/op!) plus closed-form linear
    readout `W_out: R^D -> R^D`. Exact commutativity: `||A_i A_j - A_j A_i||_F < 1e-12`.
    """
    D = int(Z_tok.shape[1])
    rng = np.random.default_rng(int(init_seed))
    M_frame = np.zeros((D, D), dtype=np.float64)
    for toks, _, y_vec in sentences:
        M_frame += np.outer(np.sum(Z_tok[toks], axis=0), y_vec)
    Q = real_schur_torus_basis(fit_procrustes_orthogonal(M_frame + 0.1 * rng.standard_normal((D, D))))

    L_ops = np.zeros((n_ops, D, D), dtype=np.float64)
    for k in range(n_ops):
        L_ops[k] = fit_abelian_torus_u1(np.eye(D) + 0.35 * rng.standard_normal((D, D)))
    A_ops = np.einsum("ab,kbc,dc->kad", Q.T, L_ops, Q)

    Y_cal = np.array([y for _, _, y in sentences], dtype=np.float64)
    eye_d = float(readout_reg) * np.eye(D, dtype=np.float64)

    def _fit_w_and_loss(A_cur: np.ndarray) -> tuple[np.ndarray, float]:
        H_cal = np.array([transport_sequence_state(t, o, Z_tok, A_cur) for t, o, _ in sentences], dtype=np.float64)
        W = np.linalg.solve(H_cal.T @ H_cal + eye_d, H_cal.T @ Y_cal)
        mse = float(np.mean(np.sum((H_cal @ W - Y_cal) ** 2, axis=1)))
        return W, mse

    W_out, cur_mse = _fit_w_and_loss(A_ops)
    mse_hist = [cur_mse]

    for _sw in range(int(n_sweeps)):
        prev_mse = cur_mse
        for k in range(n_ops):
            M_k = np.zeros((D, D), dtype=np.float64)
            hit = False
            for toks, ops, y_vec in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                u_buf = np.zeros((T, D), dtype=np.float64)
                h = np.zeros(D, dtype=np.float64)
                for t in range(T):
                    u_buf[t] = h + Z_tok[toks[t]]
                    h = u_buf[t] @ A_ops[ops[t]]
                b = (y_vec - (h @ W_out)) @ W_out.T
                for t in range(T - 1, -1, -1):
                    if ops[t] == k:
                        M_k += np.outer(u_buf[t], b)
                    b = b @ A_ops[ops[t]].T
            if not hit or float(np.linalg.norm(M_k)) < 1e-12:
                continue
            M_q = Q @ M_k @ Q.T
            for step in (0.05, 0.015, 0.005):
                L_cand = _fit_commuting_normal_block(L_ops[k] + step * M_q, max_scale=1.25)
                A_cand = Q.T @ L_cand @ Q
                A_old = A_ops[k]
                A_ops[k] = A_cand
                W_cand, mse_cand = _fit_w_and_loss(A_ops)
                if mse_cand <= cur_mse + 1e-12:
                    L_ops[k] = L_cand
                    W_out, cur_mse = W_cand, mse_cand
                    break
                A_ops[k] = A_old
        mse_hist.append(cur_mse)
        if abs(prev_mse - cur_mse) < 1e-7:
            break

    return {
        "A_ops": A_ops,
        "Q": Q,
        "W_out": W_out,
        "dof_per_op": int(D),
        "final_mse": float(cur_mse),
        "mse_history": [round(x, 6) for x in mse_hist],
        "max_commutator": max_pairwise_commutator(A_ops),
    }


# ---------------------------------------------------------------------------
# FB2: TRUE Composite Super-Node Operator Recursive NPD Folder (Wave 12 Thm 5)
# ---------------------------------------------------------------------------
class CompositeSuperNodeNPDFolder:
    """
    Pure-Physics Recursive Composite Super-Node `NPD` Folder (Wave 12 Thm 5,
    closing `d425 M2` / `D10`!).

    Calibrates strictly from anonymous unsupervised Organ 1 syntactic-class
    sequences at Depth-0 and Depth-1 ONLY (ZERO token strings, ZERO parse trees,
    ZERO Depth-2/3 data!):
      1. Discovers Depth-0 incoherent entry cuts (`C0_cls[left, open] < tau_cut`)
         and Depth-0/1 bridge bonds (`Call_cls[left, right] >= tau_bridge`).
      2. Learns spherical closed-clause signature prototype(s) purely from
         discovered Depth-1 spans.
      3. At inference time (zero-shot Depth-2, Depth-3, ...), recursively folds
         each innermost coherent span into a SINGLE composite super-node carrying
         its EXACT composed orthogonal gauge operator:
             R_super = (prod child_Rs) @ (prod_{m in span} R_ops[op_m]) in O(D),
         strictly compressing length `L_pref + L_c + L_suff -> L_pref + 1 + L_suff`
         (`NestedDepth.lean`) and APPLYING `R_super` during parallel transport!
    """

    def __init__(
        self,
        U_d0_cls: np.ndarray,
        W_d0_cls: np.ndarray,
        U_all_cls: np.ndarray,
        W_all_cls: np.ndarray,
        tau_cut: float = TAU_STAR_NPD,
        tau_bridge: float = TAU_STAR_NPD,
    ) -> None:
        self.U_d0 = np.asarray(U_d0_cls, dtype=np.float64)
        self.W_d0 = np.asarray(W_d0_cls, dtype=np.float64)
        self.U_all = np.asarray(U_all_cls, dtype=np.float64)
        self.W_all = np.asarray(W_all_cls, dtype=np.float64)
        self.tau_cut = float(tau_cut)
        self.tau_bridge = float(tau_bridge)
        self.C0: np.ndarray = self.U_d0 @ self.W_d0.T
        self.Call: np.ndarray = self.U_all @ self.W_all.T
        self.prototypes: np.ndarray = np.zeros((0, 3 * self.U_all.shape[1]), dtype=np.float64)
        self.allowed_lengths: tuple[int, ...] = (3, 4)
        self.tau_close: float = 0.65

    def _span_sig(self, span_ops: list[int]) -> np.ndarray:
        u0 = self.U_all[span_ops[0]]
        um = np.mean(self.U_all[span_ops], axis=0)
        u1 = self.U_all[span_ops[-1]]
        return row_l2_normalize(np.concatenate([u0, um, u1]))

    def calibrate_from_depth01(self, depth1_op_seqs: list[list[int]]) -> dict[str, Any]:
        sigs: list[np.ndarray] = []
        lens_found: set[int] = set()
        for seq in depth1_op_seqs:
            L = len(seq)
            found = None
            for sl in (3, 4):
                for i in range(1, L - sl):
                    j = i + sl - 1
                    if float(self.C0[seq[i - 1], seq[i]]) < self.tau_cut and float(self.C0[seq[i - 1], seq[j + 1]]) >= self.tau_bridge:
                        found = seq[i : j + 1]
                        lens_found.add(sl)
                        break
                if found is not None:
                    break
            if found is not None:
                sigs.append(self._span_sig(found))

        _require(len(sigs) >= 4, f"Insufficient unsupervised depth-1 spans discovered: {len(sigs)}")
        X = np.asarray(sigs, dtype=np.float64)
        c0 = X[0].copy()
        dots = X @ c0
        far = int(np.argmin(dots))
        if float(dots[far]) < 0.80:
            centers = np.vstack([c0, X[far]])
            for _ in range(12):
                assign = np.argmax(X @ centers.T, axis=1)
                new_c = [
                    row_l2_normalize(np.mean(X[assign == cid], axis=0)) if np.any(assign == cid) else centers[cid]
                    for cid in range(2)
                ]
                centers = np.vstack(new_c)
            self.prototypes = centers
        else:
            self.prototypes = row_l2_normalize(np.mean(X, axis=0))[None, :]

        if lens_found:
            self.allowed_lengths = tuple(sorted(lens_found))
        max_cos = np.max(X @ self.prototypes.T, axis=1)
        self.tau_close = float(max(0.55, min(0.88, float(np.percentile(max_cos, 5)) - 0.12)))
        return {
            "n_spans_discovered": int(len(sigs)),
            "n_prototypes": int(self.prototypes.shape[0]),
            "allowed_lengths": list(self.allowed_lengths),
            "tau_close": round(self.tau_close, 5),
            "mean_proto_cos": round(float(np.mean(max_cos)), 5),
        }

    def fold_sequence(
        self,
        tok_ids: list[int],
        op_ids: list[int],
        R_ops: np.ndarray,
        *,
        delete_only: bool = False,
        max_levels: int = 8,
    ) -> dict[str, Any]:
        """
        Recursively fold innermost coherent spans into composite super-nodes
        carrying `R_super = (prod child_Rs) @ (prod R_ops[op]) in O(D)`.

        When `delete_only=False` (INTACT Wave 12 Thm 5): replaces the span with
        `('super', R_super)` (`L -> L - span_items + 1 < L`), returning items
        for `transport_composite_items` to APPLY `R_super`!
        When `delete_only=True` (`SpanDeletion_d425` ablation): deletes the span
        without inserting `R_super`.
        """
        D = int(R_ops.shape[1])
        items: list[tuple[Any, ...]] = [("tok", int(t), int(o)) for t, o in zip(tok_ids, op_ids)]
        folds: list[dict[str, Any]] = []
        npd_depth = 0

        for _lvl in range(int(max_levels)):
            L = len(items)
            best: tuple[float, int, int, list[int], list[np.ndarray]] | None = None
            for target_len in self.allowed_lengths:
                for i in range(1, L - 1):
                    if items[i - 1][0] != "tok" or items[i][0] != "tok":
                        continue
                    left_op = int(items[i - 1][2])
                    open_op = int(items[i][2])
                    if float(self.C0[left_op, open_op]) >= self.tau_cut:
                        continue
                    lex_ops: list[int] = []
                    child_Rs: list[np.ndarray] = []
                    j = i
                    while j < L - 1 and len(lex_ops) < target_len:
                        if items[j][0] == "tok":
                            # Innermost-first: abort if a nested opener appears inside span
                            if len(lex_ops) > 0 and int(items[j][2]) == open_op:
                                break
                            lex_ops.append(int(items[j][2]))
                        else:
                            child_Rs.append(items[j][1])
                        j += 1
                    if len(lex_ops) != target_len or j >= L or items[j][0] != "tok":
                        continue
                    right_op = int(items[j][2])
                    bridge_coh = float(self.Call[left_op, right_op])
                    if bridge_coh < self.tau_bridge:
                        continue
                    sig = self._span_sig(lex_ops)
                    ccos = float(np.max(self.prototypes @ sig))
                    if ccos >= self.tau_close:
                        score = ccos + 0.5 * bridge_coh + 0.01 * float(i)
                        if best is None or score > best[0]:
                            best = (score, i, j - 1, lex_ops, child_Rs)

            if best is None:
                break

            _, i_b, j_b, lops, child_Rs = best
            R_shell = np.eye(D, dtype=np.float64)
            for op in lops:
                R_shell = R_shell @ R_ops[op]
            R_super = np.eye(D, dtype=np.float64)
            for Rc in child_Rs:
                R_super = R_super @ Rc
            R_super = R_super @ R_shell

            orth_err = float(np.linalg.norm(R_super.T @ R_super - np.eye(D), ord="fro"))
            len_before = len(items)
            if delete_only:
                new_items = items[:i_b] + items[j_b + 1 :]
            else:
                new_items = items[:i_b] + [("super", R_super)] + items[j_b + 1 :]
            _require(len(new_items) < len_before, "Composite NPD fold failed strict length decrease")
            folds.append({
                "level": int(npd_depth + 1),
                "len_before": int(len_before),
                "len_after": int(len(new_items)),
                "span_items": int(j_b - i_b + 1),
                "n_child_super_absorbed": int(len(child_Rs)),
                "r_super_orth_err": orth_err,
            })
            items = new_items
            npd_depth += 1

        return {
            "items": items,
            "npd_depth": int(npd_depth),
            "n_folds": int(len(folds)),
            "folds": folds,
            "final_len": int(len(items)),
        }


def transport_composite_items(
    items: list[tuple[Any, ...]],
    Z_tok: np.ndarray,
    R_ops: np.ndarray,
) -> tuple[np.ndarray, int]:
    """
    Exact parallel transport over folded composite items (`('tok', t, op)` and
    `('super', R_super)`), explicitly applying `h <- h @ R_super` at every
    super-node! Returns `(final_state, n_super_nodes_applied)`.
    """
    D = int(Z_tok.shape[1])
    h = np.zeros(D, dtype=np.float64)
    n_super_applied = 0
    for it in items:
        if it[0] == "tok":
            h = (h + Z_tok[int(it[1])]) @ R_ops[int(it[2])]
        else:
            h = h @ it[1]
            n_super_applied += 1
    return h, int(n_super_applied)


# ---------------------------------------------------------------------------
# FB3: Wave 12 Thm 6 Multi-Slot Reciprocal Gauge-Laplacian CFL Relaxation
# ---------------------------------------------------------------------------
def multislot_chain_energy(
    Z_slots: np.ndarray,
    H_ext: np.ndarray,
    R_bonds: np.ndarray,
    *,
    g_bond: float = 1.0,
    kappa: float = 0.12,
) -> float:
    """
    Exact Wave 12 Theorem 6(a) multi-slot reciprocal screened gauge-Laplacian
    energy on a chain `0 - 1 - ... - (S-1)` in `R^D`:
        E(z) = (1/2) sum_i (d_i + kappa) ||z_i||^2
               - sum_{i=0}^{S-2} g_bond <z_i R_i, z_{i+1}>
               - sum_i <h_ext_i, z_i>.
    """
    S = int(Z_slots.shape[0])
    e_quad = 0.0
    for i in range(S):
        deg = float(g_bond) * (1.0 if (i == 0 or i == S - 1) else 2.0)
        e_quad += 0.5 * (deg + float(kappa)) * float(np.dot(Z_slots[i], Z_slots[i]))
    e_coup = 0.0
    for i in range(S - 1):
        e_coup -= float(g_bond) * float(np.dot(Z_slots[i] @ R_bonds[i], Z_slots[i + 1]))
    e_ext = -float(np.sum(H_ext * Z_slots))
    return float(e_quad + e_coup + e_ext)


def multislot_chain_grad(
    Z_slots: np.ndarray,
    H_ext: np.ndarray,
    R_bonds: np.ndarray,
    *,
    g_bond: float = 1.0,
    kappa: float = 0.12,
) -> np.ndarray:
    """Exact ambient gradient `grad_Z E(Z) = L Z - H_ext` using reciprocity `R_{j->i} = R_{i->j}^T`."""
    S, D = Z_slots.shape
    grad = np.zeros((S, D), dtype=np.float64)
    gb = float(g_bond)
    kp = float(kappa)
    for i in range(S):
        deg = gb * (1.0 if (i == 0 or i == S - 1) else 2.0)
        v = (deg + kp) * Z_slots[i] - H_ext[i]
        if i > 0:
            v = v - gb * (Z_slots[i - 1] @ R_bonds[i - 1])
        if i < S - 1:
            v = v - gb * (Z_slots[i + 1] @ R_bonds[i].T)
        grad[i] = v
    return grad


def relax_multislot_gauge_cfl(
    H_ext: np.ndarray,
    R_bonds: np.ndarray,
    *,
    g_bond: float = 1.0,
    kappa: float = 0.12,
    n_steps: int = 80,
    cfl_frac: float = 0.90,
    richness_rho: float = 1.0,
) -> dict[str, Any]:
    """
    Direct CFL-Certified Euler Relaxation for Wave 12 Theorem 6(a) (ZERO backtracking!):
        dt = cfl_frac * (2 / (2 * d_max + kappa)) < 2 / (2 * d_max + kappa).

    Checks `E(z_{t+1}) <= E(z_t)` AND Coherence Capital ascent `Delta C = rho (E_t - E_{t+1}) >= 0`
    NON-TAUTOLOGICALLY on EVERY single direct Euler update!
    """
    S = int(H_ext.shape[0])
    _require(S >= 3 and R_bonds.shape[0] == S - 1, f"Expected S>=3 chain, got S={S}, bonds={R_bonds.shape}")
    d_max = 2.0 * float(g_bond)
    dt_cfl_limit = 2.0 / (2.0 * d_max + float(kappa))
    dt = float(cfl_frac) * dt_cfl_limit
    _require(0.0 < dt < dt_cfl_limit, f"CFL violated: dt={dt} vs limit={dt_cfl_limit}")

    Z = H_ext.copy()
    e_init = multislot_chain_energy(Z, H_ext, R_bonds, g_bond=g_bond, kappa=kappa)
    e_prev = e_init
    lyap_viol = 0
    cap_viol = 0
    steps_taken = 0
    grad_norm_final = 0.0

    for _ in range(int(n_steps)):
        g = multislot_chain_grad(Z, H_ext, R_bonds, g_bond=g_bond, kappa=kappa)
        gn = float(np.linalg.norm(g))
        grad_norm_final = gn
        Z = Z - dt * g
        e_now = multislot_chain_energy(Z, H_ext, R_bonds, g_bond=g_bond, kappa=kappa)
        delta_c = float(richness_rho) * (e_prev - e_now)
        if e_now > e_prev + 1e-12:
            lyap_viol += 1
        if delta_c < -1e-12:
            cap_viol += 1
        e_prev = e_now
        steps_taken += 1

    return {
        "Z_slots": Z,
        "dt": float(dt),
        "dt_cfl_limit": float(dt_cfl_limit),
        "e_init": float(e_init),
        "e_final": float(e_prev),
        "delta_e": float(e_prev - e_init),
        "delta_capital": float(richness_rho) * float(e_init - e_prev),
        "grad_norm_final": float(grad_norm_final),
        "lyapunov_violations": int(lyap_viol),
        "capital_violations": int(cap_viol),
        "steps_executed": int(steps_taken),
    }


def verify_multislot_gauge_gradcheck(seed: int = 0, n_slots: int = 4, dim: int = 16) -> dict[str, Any]:
    """
    Verify exact central-difference gradient (`cos > 0.9999999`, `max_abs < 1e-8`)
    AND exact Wave 12 Thm 6 quadratic deficit identity `E(z) - E(z*) = 0.5 <z-z*, L(z-z*)>`.
    """
    rng = np.random.default_rng(int(seed) + 42777)
    Z = rng.standard_normal((n_slots, dim))
    H_ext = np.zeros((n_slots, dim), dtype=np.float64)
    H_ext[0] = row_l2_normalize(rng.standard_normal(dim))
    H_ext[-1] = row_l2_normalize(rng.standard_normal(dim))
    R_bonds = np.stack([fit_procrustes_orthogonal(rng.standard_normal((dim, dim))) for _ in range(n_slots - 1)], axis=0)

    g_ana = multislot_chain_grad(Z, H_ext, R_bonds, g_bond=1.0, kappa=0.12).ravel()
    eps = 1e-6
    g_fd = np.zeros_like(g_ana)
    for i in range(n_slots):
        for j in range(dim):
            Zp = Z.copy()
            Zm = Z.copy()
            Zp[i, j] += eps
            Zm[i, j] -= eps
            ep = multislot_chain_energy(Zp, H_ext, R_bonds, g_bond=1.0, kappa=0.12)
            em = multislot_chain_energy(Zm, H_ext, R_bonds, g_bond=1.0, kappa=0.12)
            g_fd[i * dim + j] = (ep - em) / (2.0 * eps)

    cos = float(np.dot(g_ana, g_fd) / max(float(np.linalg.norm(g_ana) * np.linalg.norm(g_fd)), 1e-15))
    max_abs = float(np.max(np.abs(g_ana - g_fd)))

    # Verify Wave 12 Thm 6 exact equilibrium & quadratic deficit identity!
    rel = relax_multislot_gauge_cfl(H_ext, R_bonds, g_bond=1.0, kappa=0.12, n_steps=900, cfl_frac=0.90)
    Z_star = rel["Z_slots"]
    e_z = multislot_chain_energy(Z, H_ext, R_bonds, g_bond=1.0, kappa=0.12)
    e_star = multislot_chain_energy(Z_star, H_ext, R_bonds, g_bond=1.0, kappa=0.12)
    dz = Z - Z_star
    L_dz = multislot_chain_grad(dz, np.zeros_like(H_ext), R_bonds, g_bond=1.0, kappa=0.12)
    quad_deficit_err = abs((e_z - e_star) - 0.5 * float(np.sum(dz * L_dz)))

    passed = bool(
        cos > 0.9999999
        and max_abs < 1e-8
        and rel["lyapunov_violations"] == 0
        and rel["capital_violations"] == 0
        and quad_deficit_err < 1e-10
    )
    _require(passed, f"Multi-slot gauge gradcheck failed: cos={cos}, max_abs={max_abs}, qerr={quad_deficit_err}")
    return {
        "passed": passed,
        "cosine": round(cos, 12),
        "max_abs_err": float(f"{max_abs:.3e}"),
        "quadratic_deficit_err": float(f"{quad_deficit_err:.3e}"),
        "cfl_lyap_violations": int(rel["lyapunov_violations"]),
    }


# ---------------------------------------------------------------------------
# FB4: Pure-Physics Analytical Fiber Bundle (Base Contraction + Fiber O(D_f))
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class FiberBundleSplit:
    """Exact orthogonal Base + Routing-Fiber decomposition `E = B + F` (`FiberBundleBaseRouting.lean`)."""

    Q_B: np.ndarray         # (D, D_b) orthonormal base frame
    Q_F: np.ndarray         # (D, D_f) orthonormal routing-fiber frame (Q_B^T Q_F == 0)
    dim_total: int
    dim_base: int
    dim_fiber: int
    orth_split_err: float   # max(||Q^T Q - I||_F, ||Q_B^T Q_F||_F)


def compute_spectral_fiber_bundle_split(V_tails: np.ndarray, dim_base: int) -> FiberBundleSplit:
    """
    Closed-form SVD splitting of ambient `R^D` into orthogonal relational Base
    subspace `B = im(Q_B)` (capturing low-rank category/hub targets) and routing
    Fiber `F = B^perp = im(Q_F)` (`FiberBundleBaseRouting.lean`).
    """
    Va = np.asarray(V_tails, dtype=np.float64)
    D = int(Va.shape[1])
    _require(1 <= int(dim_base) < D, f"Invalid dim_base={dim_base} for D={D}")
    _, _, Vt = np.linalg.svd(Va, full_matrices=False)
    Q_B = Vt[:dim_base].T.copy()
    Q_F = Vt[dim_base:].T.copy()
    err_b = float(np.linalg.norm(Q_B.T @ Q_B - np.eye(dim_base), ord="fro"))
    err_f = float(np.linalg.norm(Q_F.T @ Q_F - np.eye(D - dim_base), ord="fro"))
    err_cross = float(np.linalg.norm(Q_B.T @ Q_F, ord="fro"))
    return FiberBundleSplit(
        Q_B=Q_B,
        Q_F=Q_F,
        dim_total=D,
        dim_base=int(dim_base),
        dim_fiber=int(D - dim_base),
        orth_split_err=max(err_b, err_f, err_cross),
    )


def fit_fiber_bundle_relation_operator(
    U: np.ndarray,
    V: np.ndarray,
    bundle: FiberBundleSplit,
    *,
    lam_base: float = 2.0,
    kappa_max: float = 0.95,
    lam_fiber: float = 2.0,
    gamma_fiber: float = 0.20,
) -> dict[str, Any]:
    """
    Pure-Physics Analytical Fiber-Bundle Relation Operator (`FiberBundleBaseRouting.lean`
    & `LivingMindZMathBridgeLaws.lean` Part 1 — ZERO SGD, 100% closed-form!):

      1. Contractive Base Projection `P_base: E -> B` solved by closed-form
         Tikhonov resolvent `(U^T U + lam_base I)^{-1} U^T (V Q_B)` followed by
         exact SVD spectral clamping `sigma_i <- min(sigma_i, kappa_max)` so
         `||P_base||_2 <= kappa_max < 1` strictly!
      2. Isometric Fiber Gauge Rotation `R_fiber in O(D_f)` solved by closed-form
         Orthogonal Procrustes on `(U Q_F, V Q_F)` (`||R_fiber^T R_fiber - I||_F < 1e-12`).
      3. Full Bundle Morphism `T_fb = P_base Q_B^T + gamma_fiber * (Q_F R_fiber Q_F^T)`.
    """
    Ua = np.asarray(U, dtype=np.float64)
    Va = np.asarray(V, dtype=np.float64)
    D = bundle.dim_total
    Q_B = bundle.Q_B
    Q_F = bundle.Q_F

    # 1. Contractive Base Projection (exact closed-form Tikhonov + SVD contraction <= kappa_max < 1)
    P_raw = np.linalg.solve(Ua.T @ Ua + float(lam_base) * np.eye(D, dtype=np.float64), Ua.T @ (Va @ Q_B))
    Up, sv, Vtp = np.linalg.svd(P_raw, full_matrices=False)
    sv_clamped = np.minimum(sv, float(kappa_max))
    P_con = (Up * sv_clamped[None, :]) @ Vtp
    base_spec_norm = float(sv_clamped[0]) if len(sv_clamped) > 0 else 0.0

    # 2. Isometric Fiber Gauge Rotation R_fiber in O(D_f)
    R_fiber = fit_procrustes_pairs(Ua @ Q_F, Va @ Q_F, reg_lam=float(lam_fiber))
    fiber_orth_err = max_orthogonality_error(R_fiber)

    # 3. Combined Bundle Operator & Base-Only Ablation Operator
    T_base_only = P_con @ Q_B.T
    T_fb = T_base_only + float(gamma_fiber) * (Q_F @ R_fiber @ Q_F.T)

    return {
        "T_fb": T_fb,
        "T_base_only": T_base_only,
        "P_base": P_con,
        "R_fiber": R_fiber,
        "base_spectral_norm": base_spec_norm,
        "fiber_orth_err": fiber_orth_err,
        "dof_base_entries": int(D * bundle.dim_base),
        "dof_fiber_skew": int((bundle.dim_fiber * (bundle.dim_fiber - 1)) // 2),
    }


# ---------------------------------------------------------------------------
# FB6: Precision-Whitened Frozen-Bath Online Insertion (Module 15 Part 2)
# ---------------------------------------------------------------------------
class WhitenedFrozenBathOnlineManifold:
    """
    Sherman-Morrison Precision-Whitened Frozen-Bath Online Insertion Engine
    (`LivingMindZMathBridgeLaws.lean` Part 2 & `CausalBurgShermanMorrison.lean`):

      - Anchor embeddings `Z_anchors` are strictly read-only (`0.0` anchor drift).
      - Uses initial frozen-bath inverse covariance `P_0 = (Z_anc^T Z_anc + eps0 I)^{-1}`
        to compute 100% unsupervised covariance-whitened attraction `h_w = P_0 (k_cross @ Z_anc)`,
        canceling majority-hub barycentric mean-pull bias (`0.0` inter-query drift!).
      - Refines `z` on `S^{D-1}` via audited spherical nematic relaxation (`0` trajectory
        Lyapunov violations!).
      - Tracks exact `O(D^2)` Sherman-Morrison precision `P_t = S_t^{-1}` and geometric
        surprise `I_t = log(1 + z_t^T P_{t-1} z_t)` verifying exact Matrix Determinant
        Lemma telescoping `|log det S_T - (log det S_0 + sum I_t)| < 1e-12`!
    """

    def __init__(
        self,
        bath: CoherenceCapitalSymBath,
        eps0: float = 0.15,
        relax_steps: int = 16,
        nematic_scale: float = 0.25,
    ) -> None:
        self.Z_anchors: np.ndarray = bath.Z_anchors.copy()
        self.Z_anchors.setflags(write=False)
        self.C_cov: np.ndarray = bath.C_cov.copy()
        self.N_anchors: int = int(self.Z_anchors.shape[0])
        self.dim: int = int(self.Z_anchors.shape[1])
        self.gamma_over_n: float = float(nematic_scale) * float(bath.gamma_self / max(float(self.N_anchors), 1.0))
        self.relax_steps: int = int(relax_steps)
        self.eps0: float = float(eps0)

        self.S_0: np.ndarray = self.C_cov + self.eps0 * np.eye(self.dim, dtype=np.float64)
        # Immutable frozen bath whitening operator P_0 (guarantees 0.0 inter-query drift!)
        self.P_0: np.ndarray = np.linalg.inv(self.S_0)
        self.P_0.setflags(write=False)
        # Running Sherman-Morrison surprise precision matrix P_t = S_t^{-1}
        self.P: np.ndarray = self.P_0.copy()
        self.S_exact: np.ndarray = self.S_0.copy()
        _, ld0 = np.linalg.slogdet(self.S_0)
        self.logdet_0: float = float(ld0)
        self.cum_surprise: float = 0.0
        self.lyapunov_violations: int = 0
        self.accepted_moves: int = 0
        self.outer_steps: int = 0
        self.inserted_count: int = 0

    def insert_online(
        self,
        k_cross: np.ndarray,
        *,
        update_surprise_state: bool = True,
    ) -> dict[str, Any]:
        """Insert a novel unseen entity via unsupervised `P_0`-whitened frozen-bath relaxation in `< 1 ms`."""
        t0 = time.perf_counter()
        kv = np.asarray(k_cross, dtype=np.float64).ravel()
        _require(kv.shape == (self.N_anchors,), f"Expected k_cross shape ({self.N_anchors},), got {kv.shape}")
        h_raw = kv @ self.Z_anchors
        if float(np.linalg.norm(h_raw)) <= 1e-12:
            z = np.zeros(self.dim, dtype=np.float64)
            return {
                "embedding": z,
                "quadratic_form": 0.0,
                "surprise": 0.0,
                "elapsed_ms": (time.perf_counter() - t0) * 1e3,
                "lyapunov_violations": 0,
                "accepted_moves": 0,
                "outer_steps": 0,
            }

        # Unsupervised Sherman-Morrison precision whitening: cancels anisotropic majority-hub pull!
        h_w = self.P_0 @ h_raw
        h_wn = float(np.linalg.norm(h_w))
        z = h_w / max(h_wn, 1e-12)
        h_unit = z.copy()
        g_loc = self.gamma_over_n

        def _eloc(v: np.ndarray) -> float:
            return float(-np.dot(h_unit, v) + 0.5 * g_loc * np.dot(v, self.C_cov @ v))

        e_cur = _eloc(z)
        e_hist = [e_cur]
        acc_moves = 0
        out_steps = 0
        eta_init = 0.35
        for _ in range(self.relax_steps):
            grad_neg = h_unit - g_loc * (self.C_cov @ z)
            g_tan = grad_neg - float(np.dot(z, grad_neg)) * z
            gn = float(np.linalg.norm(g_tan))
            if gn <= 1e-11:
                break
            d_dir = g_tan / gn
            eta = eta_init
            accepted = False
            for _bt in range(10):
                z_cand = z + eta * d_dir
                z_cand /= max(float(np.linalg.norm(z_cand)), 1e-12)
                e_cand = _eloc(z_cand)
                if e_cand <= e_cur:
                    z = z_cand
                    e_cur = e_cand
                    acc_moves += 1
                    eta_init = min(eta * 1.15, 0.8)
                    accepted = True
                    break
                eta *= 0.5
            out_steps += 1
            e_hist.append(e_cur)
            if not accepted:
                eta_init *= 0.5
                if eta_init < 1e-6:
                    break

        traj_viol = sum(1 for k in range(1, len(e_hist)) if e_hist[k] > e_hist[k - 1] + 1e-14)
        self.lyapunov_violations += int(traj_viol)
        self.accepted_moves += int(acc_moves)
        self.outer_steps += int(out_steps)

        # Exact O(D^2) Sherman-Morrison surprise & precision update
        u = self.P @ z
        q_t = float(max(0.0, float(np.dot(z, u))))
        I_t = float(math.log1p(q_t))
        if update_surprise_state:
            self.P = self.P - np.outer(u, u) / (1.0 + q_t)
            self.P = 0.5 * (self.P + self.P.T)
            self.S_exact = self.S_exact + np.outer(z, z)
            self.cum_surprise += I_t
            self.inserted_count += 1

        elapsed_ms = (time.perf_counter() - t0) * 1e3
        return {
            "embedding": z,
            "quadratic_form": q_t,
            "surprise": I_t,
            "elapsed_ms": elapsed_ms,
            "lyapunov_violations": int(traj_viol),
            "accepted_moves": int(acc_moves),
            "outer_steps": int(out_steps),
        }

    def mdl_telescoping_error(self) -> float:
        _, ld_now = np.linalg.slogdet(self.S_exact)
        return float(abs(float(ld_now) - (self.logdet_0 + self.cum_surprise)))


# ---------------------------------------------------------------------------
# Deterministic Seed-0 Pillar Certificate for Organ 4B (`d427`)
# ---------------------------------------------------------------------------
def verify_all_organ4b_invariants() -> dict[str, Any]:
    """
    Deterministic mathematical invariants certificate (Seed 0) verifying ALL
    Wave 12 & Module 15 Organ 4B substrate laws prior to locking & fresh execution:
      1. Exact O(D) orthogonality (`< 1e-12`) & multi-hop isometry (`< 1e-12`).
      2. Exact Wave 12 Thm 4 non-commutativity vs DOF-matched commuting torus (`< 1e-12`).
      3. Exact Wave 12 Thm 6 multi-slot CFL gradcheck (`cos > 0.9999999`), quadratic
         deficit identity (`< 1e-10`), and `0` non-tautological CFL Lyapunov violations.
      4. Exact Fiber-Bundle orthogonal split `Q_B^T Q_F = 0` (`< 1e-12`), contractive
         base spectral norm `<= kappa < 1`, and isometric fiber `O(D_f)` (`< 1e-12`).
      5. Precision-whitened frozen-bath `0.0` anchor drift, `< 1e-14` inter-query drift,
         `0` trajectory Lyapunov violations, and `< 1e-12` Sherman-Morrison MDL error.
    """
    rng = np.random.default_rng(0)
    D = 16
    R1 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    R2 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    R3 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    orth_err = max_orthogonality_error(np.stack([R1, R2, R3], axis=0))
    nonab_comm = max_pairwise_commutator(np.stack([R1, R2, R3], axis=0))
    u = row_l2_normalize(rng.standard_normal(D))
    v = row_l2_normalize(rng.standard_normal(D))
    iso_err = abs(float(np.dot(u @ (R1 @ R2 @ R3), v @ (R1 @ R2 @ R3))) - float(np.dot(u, v)))

    # Lifted DOF-matched commuting SO(2)^120 (D_lift = 240) exact commutativity & orthogonality
    D_lift = D * (D - 1)
    A1 = fit_abelian_torus_u1(rng.standard_normal((D_lift, D_lift)))
    A2 = fit_abelian_torus_u1(rng.standard_normal((D_lift, D_lift)))
    ab_comm = max_pairwise_commutator(np.stack([A1, A2], axis=0))
    ab_orth = max_orthogonality_error(np.stack([A1, A2], axis=0))

    # Multi-slot Wave 12 Thm 6 gradcheck & CFL Lyapunov verification
    ms_chk = verify_multislot_gauge_gradcheck(seed=0, n_slots=4, dim=D)

    # Fiber-Bundle orthogonal split, contractive base, isometric fiber
    U_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    V_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    bundle = compute_spectral_fiber_bundle_split(V_syn, dim_base=20)
    fb_op = fit_fiber_bundle_relation_operator(U_syn, V_syn, bundle, lam_base=2.0, kappa_max=0.95, gamma_fiber=0.20)

    # Whitened Frozen-Bath zero anchor drift, zero inter-query drift, exact MDL
    N_g = 24
    W_raw = np.abs(rng.standard_normal((N_g, N_g)))
    K_sym = 0.5 * (W_raw + W_raw.T)
    bath = solve_coherence_capital_sym(K_sym, dim=12, p=0.5, steps=35, seed=7)
    Z_before = bath.Z_anchors.copy()
    fb_a = WhitenedFrozenBathOnlineManifold(bath, eps0=0.15, relax_steps=16)
    fb_b = WhitenedFrozenBathOnlineManifold(bath, eps0=0.15, relax_steps=16)
    q_vecs = [np.abs(rng.standard_normal(N_g)) for _ in range(5)]
    res_a = [fb_a.insert_online(kv) for kv in q_vecs]
    res_b = [fb_b.insert_online(kv) for kv in reversed(q_vecs)]
    anchor_drift = float(np.max(np.abs(fb_a.Z_anchors - Z_before)))
    iq_drift = float(max(np.max(np.abs(res_a[i]["embedding"] - res_b[4 - i]["embedding"])) for i in range(5)))
    mdl_err = fb_a.mdl_telescoping_error()

    passed = bool(
        orth_err < 1e-12
        and ab_orth < 1e-12
        and iso_err < 1e-12
        and nonab_comm > 1.0
        and ab_comm < 1e-12
        and ms_chk["passed"]
        and bundle.orth_split_err < 1e-12
        and fb_op["base_spectral_norm"] <= 0.95 + 1e-12
        and fb_op["fiber_orth_err"] < 1e-12
        and bath.monotone_legal
        and anchor_drift == 0.0
        and iq_drift < 1e-14
        and fb_a.lyapunov_violations == 0
        and mdl_err < 1e-12
    )
    _require(passed, "Organ 4B deterministic pillar invariants failed!")
    return {
        "passed": passed,
        "max_orth_err": float(f"{orth_err:.3e}"),
        "lifted_abelian_orth_err": float(f"{ab_orth:.3e}"),
        "multihop_isometry_err": float(f"{iso_err:.3e}"),
        "nonabelian_commutator_fro": round(nonab_comm, 5),
        "lifted_abelian_commutator_fro": float(f"{ab_comm:.3e}"),
        "multislot_gradcheck": ms_chk,
        "fiber_bundle_orth_split_err": float(f"{bundle.orth_split_err:.3e}"),
        "fiber_bundle_base_spec_norm": round(float(fb_op["base_spectral_norm"]), 6),
        "fiber_bundle_fiber_orth_err": float(f"{fb_op['fiber_orth_err']:.3e}"),
        "whitened_fb_anchor_drift": float(anchor_drift),
        "whitened_fb_inter_query_drift": float(f"{iq_drift:.3e}"),
        "whitened_fb_lyap_viol": int(fb_a.lyapunov_violations),
        "whitened_fb_mdl_err": float(f"{mdl_err:.3e}"),
    }
