"""Quick dev-101 prototype to test Mechanism 1 (Shared-Frame EP) & Mechanism 2 (Bidirectional Energy-Resonance Planner)."""
from __future__ import annotations
import os, sys, time
from pathlib import Path

OUT_ROOT = Path(__file__).resolve().parent
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

D409_ROOT = OUT_ROOT.parent / "d409_multihop_algebraic_composition"
sys.path.insert(0, str(D409_ROOT))

import numpy as np
from numba import njit
from d409_tasks import (
    make_2t_table, make_s4_table, make_e_minus_table, make_e_plus_table,
    make_quasigroup24_table, make_task_split, make_multihop_word_suite,
    eval_left_associated_words,
)
from d409_engine import (
    vec_normalize, random_haar_so, random_haar_sp2, polar_retract_so, polar_retract_sp2,
    c4_to_r8_mat, r8_grad_to_c4, project_quaternionic_c4, J4,
    TRANS_MU, TRANS_G, PROD_DT, PROD_MOM, PROD_TOL, IDEAL_DT, IDEAL_MOM, IDEAL_TOL,
)


@njit(cache=False)
def _nb_relax_boltz(
    a_init, b_init, ub, Mb, V_flat, y_idx,
    d_ch, has_nudge, beta, tau, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    B = a_init.shape[0]
    D = a_init.shape[1]
    N = V_flat.shape[0]
    n_ch = D // d_ch
    a = a_init.copy()
    b = b_init.copy()
    va = np.zeros((B, D), dtype=np.float64)
    vb = np.zeros((B, D), dtype=np.float64)
    fa = np.empty((B, D), dtype=np.float64)
    fb = np.empty((B, D), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9
    steps_used = max_steps
    n_done = 0
    scores = np.empty(N, dtype=np.float64)
    probs = np.empty(N, dtype=np.float64)
    nudge_b = np.empty(D, dtype=np.float64)

    for step in range(max_steps):
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            if has_nudge:
                max_sc = -1e300
                for k in range(N):
                    dot = 0.0
                    for i in range(D):
                        dot += b[s, i] * V_flat[k, i]
                    sc = tau * dot
                    scores[k] = sc
                    if sc > max_sc:
                        max_sc = sc
                sum_e = 0.0
                for k in range(N):
                    e = np.exp(scores[k] - max_sc)
                    probs[k] = e
                    sum_e += e
                inv_se = 1.0 / sum_e
                for k in range(N):
                    probs[k] *= inv_se
                ys = y_idx[s]
                for i in range(D):
                    acc_v = 0.0
                    for k in range(N):
                        acc_v += probs[k] * V_flat[k, i]
                    nudge_b[i] = beta * tau * (V_flat[ys, i] - acc_v)
            rs = 0.0
            for c in range(n_ch):
                cb = d_ch * c
                na2 = 0.0
                nb2 = 0.0
                for j in range(d_ch):
                    aj = a[s, cb + j]
                    bj = b[s, cb + j]
                    na2 += aj * aj
                    nb2 += bj * bj
                ga = mu_v + g_v * na2
                gb = mu_v + g_v * nb2
                for i in range(d_ch):
                    ci = cb + i
                    mtb = 0.0
                    ma = 0.0
                    for j in range(d_ch):
                        mtb += Mb[s, c, j, i] * b[s, cb + j]
                        ma += Mb[s, c, i, j] * a[s, cb + j]
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma
                    if has_nudge:
                        f_b += nudge_b[ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
                    af_a = abs(f_a)
                    af_b = abs(f_b)
                    if af_a > rs: rs = af_a
                    if af_b > rs: rs = af_b
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol:
                done[s] = 1
                n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]:
                continue
            dot_vf = 0.0
            for i in range(D):
                dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva
                vb[s, i] = nvb
                a[s, i] += nva
                b[s, i] += nvb
    return a, b, res, steps_used


class SharedFrameSystem:
    def __init__(self, arm: str, n_symbols: int, seed: int, tied: bool = True, tau: float = 3.0, beta: float = 0.004):
        self.arm = arm
        self.tied = tied
        self.tau = float(tau)
        self.beta = float(beta)
        self.n_symbols = int(n_symbols)
        self.K1 = 1.0
        self.K2 = 1.0
        if arm == "Sp2_ch2":
            self.transport = "Sp2"; self.n_ch = 2; self.d_ch = 8; self.gram_R = 2.0
        elif arm == "SO4_ch4":
            self.transport = "SO4"; self.n_ch = 4; self.d_ch = 4; self.gram_R = 1.0
        else:
            raise ValueError(arm)
        self.D = self.n_ch * self.d_ch
        rng = np.random.default_rng([20261127, 41201, n_symbols, seed, 1 if tied else 0])
        self.U = vec_normalize(rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if tied:
            self.V = None
        else:
            self.V = vec_normalize(rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.transport == "Sp2":
            self.R = random_haar_sp2(rng, (n_symbols, self.n_ch))
        else:
            self.R = random_haar_so(rng, (n_symbols, self.n_ch), 4)

    def V_frame(self):
        return self.U if self.tied else self.V

    def materialize_R(self, R_sub=None):
        arr = self.R if R_sub is None else R_sub
        return np.ascontiguousarray(c4_to_r8_mat(arr) if self.transport == "Sp2" else arr, dtype=np.float64)

    def pullback_R(self, gM):
        return r8_grad_to_c4(gM) if self.transport == "Sp2" else gM

    def proj_U(self, U, gU):
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def proj_R(self, R, gR):
        if self.transport == "SO4":
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        gQ = project_quaternionic_c4(gR)
        Rh_gQ = np.swapaxes(np.conj(R), -2, -1) @ gQ
        return R @ (0.5 * (Rh_gQ - np.swapaxes(np.conj(Rh_gQ), -2, -1)))

    def retract_R(self, R, step):
        Y = R - step
        return polar_retract_sp2(Y) if self.transport == "Sp2" else polar_retract_so(Y)

    def relax_from_state(self, ub, Mb, y_idx=None, beta=0.0, x_init=None, dt=PROD_DT, mom=PROD_MOM, max_steps=4000, tol=PROD_TOL):
        B = ub.shape[0]
        has_nudge = bool(beta != 0.0 and y_idx is not None)
        Vf = np.ascontiguousarray(self.V_frame().reshape(self.n_symbols, self.D), dtype=np.float64)
        a0, b0 = (np.zeros((B, self.D)), np.zeros((B, self.D))) if x_init is None else x_init
        yi = np.ascontiguousarray(y_idx, dtype=np.int64) if has_nudge else np.zeros(B, dtype=np.int64)
        return _nb_relax_boltz(
            a0, b0, np.ascontiguousarray(ub, dtype=np.float64), np.ascontiguousarray(Mb, dtype=np.float64),
            Vf, yi, self.d_ch, has_nudge, float(beta), self.tau, self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def loss_and_probs(self, b_flat, y_idx):
        Vf = self.V_frame().reshape(self.n_symbols, self.D)
        sc = self.tau * (b_flat @ Vf.T)
        sc_m = sc - np.max(sc, axis=-1, keepdims=True)
        ex = np.exp(sc_m)
        probs = ex / np.sum(ex, axis=-1, keepdims=True)
        loss = float(-np.mean(np.log(np.maximum(probs[np.arange(len(y_idx)), y_idx], 1e-300))))
        return loss, probs

    def compute_ep_grads(self, g1, g2, yt, beta=None, dt=PROD_DT, mom=PROD_MOM, max_steps=4000, tol=PROD_TOL):
        B = len(g1)
        bv = self.beta if beta is None else float(beta)
        ub = self.U[g1].reshape(B, self.D)
        Mb = self.materialize_R(self.R[g2])
        a0, b0, r0, s0 = self.relax_from_state(ub, Mb, beta=0.0, dt=dt, mom=mom, max_steps=max_steps, tol=tol)
        ap, bp, rp, sp = self.relax_from_state(ub, Mb, y_idx=yt, beta=+bv, x_init=(a0, b0), dt=dt, mom=mom, max_steps=max_steps, tol=tol)
        am, bm, rm, sm = self.relax_from_state(ub, Mb, y_idx=yt, beta=-bv, x_init=(a0, b0), dt=dt, mom=mom, max_steps=max_steps, tol=tol)

        ap_c = ap.reshape(B, self.n_ch, self.d_ch); am_c = am.reshape(B, self.n_ch, self.d_ch)
        bp_c = bp.reshape(B, self.n_ch, self.d_ch); bm_c = bm.reshape(B, self.n_ch, self.d_ch)

        gu_s = -self.K1 * (ap_c - am_c) / (2.0 * bv)
        gM_s = -self.K2 * (np.einsum("sci,scj->scij", bp_c, ap_c) - np.einsum("sci,scj->scij", bm_c, am_c)) / (2.0 * bv)

        gU_in = np.zeros_like(self.U)
        gM = np.zeros((self.n_symbols, self.n_ch, self.d_ch, self.d_ch), dtype=np.float64)
        for s in range(self.n_symbols):
            m1 = (g1 == s)
            if np.any(m1): gU_in[s] = np.sum(gu_s[m1], axis=0) / B
            m2 = (g2 == s)
            if np.any(m2): gM[s] = np.sum(gM_s[m2], axis=0) / B

        _, pp = self.loss_and_probs(bp, yt)
        _, pm = self.loss_and_probs(bm, yt)
        oh = np.zeros((B, self.n_symbols), dtype=np.float64)
        oh[np.arange(B), yt] = 1.0
        gV_flat = (self.tau / (2.0 * B)) * ((pp - oh).T @ bp + (pm - oh).T @ bm)
        gV = gV_flat.reshape(self.n_symbols, self.n_ch, self.d_ch)

        if self.tied:
            return {"gU": gU_in + gV, "gV": None, "gR": self.pullback_R(gM), "b0": b0, "res": max(r0, rp, rm)}
        return {"gU": gU_in, "gV": gV, "gR": self.pullback_R(gM), "b0": b0, "res": max(r0, rp, rm)}

    def adapt_step(self, g1, g2, yt, lr_u, lr_r):
        g = self.compute_ep_grads(g1, g2, yt)
        gU_t = self.proj_U(self.U, g["gU"])
        gR_t = self.proj_R(self.R, g["gR"] / self.gram_R)
        self.U = vec_normalize(self.U - lr_u * gU_t)
        if not self.tied:
            gV_t = self.proj_U(self.V, g["gV"])
            self.V = vec_normalize(self.V - lr_u * gV_t)
        self.R = self.retract_R(self.R, lr_r * gR_t)
        Vf = self.V_frame().reshape(self.n_symbols, self.D)
        preds = np.argmax(g["b0"] @ Vf.T, axis=-1)
        return float(np.mean(preds == yt)), g["res"]

    def predict_1hop(self, g1, g2):
        B = len(g1)
        _, b0, res, _ = self.relax_from_state(self.U[g1].reshape(B, self.D), self.materialize_R(self.R[g2]))
        Vf = self.V_frame().reshape(self.n_symbols, self.D)
        return np.argmax(b0 @ Vf.T, axis=-1), res

    def eval_raw_multihop(self, words, targets, normalize_between=False):
        B, L = words.shape
        R_all = self.materialize_R()
        u = self.U[words[:, 0]].reshape(B, self.D).copy()
        max_r = 0.0
        for k in range(1, L):
            _, b_eq, r, _ = self.relax_from_state(u, R_all[words[:, k]])
            if r > max_r: max_r = r
            if normalize_between and k < L - 1:
                u = vec_normalize(b_eq.reshape(B, self.n_ch, self.d_ch)).reshape(B, self.D)
            else:
                u = b_eq
        Vf = self.V_frame().reshape(self.n_symbols, self.D)
        preds = np.argmax(u @ Vf.T, axis=-1)
        return float(np.mean(preds == targets)), max_r, float(np.mean(np.linalg.norm(u.reshape(B, self.n_ch, self.d_ch), axis=-1)))


def check_grad(sys_obj, g1, g2, yt):
    rng = np.random.default_rng(42)
    grads = sys_obj.compute_ep_grads(g1, g2, yt, beta=1e-3, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=12000, tol=IDEAL_TOL)
    def eval_L():
        B = len(g1)
        _, b0, _, _ = sys_obj.relax_from_state(sys_obj.U[g1].reshape(B, sys_obj.D), sys_obj.materialize_R(sys_obj.R[g2]), dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=12000, tol=IDEAL_TOL)
        loss, _ = sys_obj.loss_and_probs(b0, yt)
        return loss
    eps = 1e-6
    for name, attr, g_amb, proj, retr in [
        ("U_tan", "U", grads["gU"], sys_obj.proj_U, lambda X, s: vec_normalize(X - s)),
        ("R_tan", "R", grads["gR"], sys_obj.proj_R, sys_obj.retract_R),
    ]:
        X0 = getattr(sys_obj, attr).copy()
        gt = proj(X0, g_amb)
        epv, fdv = [], []
        for _ in range(8):
            D = rng.standard_normal(X0.shape) + (1j * rng.standard_normal(X0.shape) if np.iscomplexobj(X0) else 0.0)
            D = proj(X0, D)
            nrm = np.sqrt(float(np.sum(np.real(np.conj(D) * D))))
            D = D / nrm
            setattr(sys_obj, attr, retr(X0, -eps * D)); lp = eval_L()
            setattr(sys_obj, attr, retr(X0, +eps * D)); lm = eval_L()
            setattr(sys_obj, attr, X0.copy())
            fdv.append((lp - lm) / (2 * eps))
            epv.append(float(np.sum(np.real(np.conj(gt) * D))))
        epv, fdv = np.array(epv), np.array(fdv)
        cos = float(np.dot(epv, fdv) / (np.linalg.norm(epv) * np.linalg.norm(fdv)))
        rel = float(np.linalg.norm(epv - fdv) / np.linalg.norm(fdv))
        print(f"  GRADCHECK {sys_obj.arm} tied={sys_obj.tied} {name}: cos={cos:.7f} rel={rel:.2e} ||ep||={np.linalg.norm(epv):.3e}")


if __name__ == "__main__":
    Tem, _ = make_e_minus_table()
    Tep, _ = make_e_plus_table()
    T2t, _ = make_2t_table()
    Ts4, _ = make_s4_table()

    # 1. Exact EP gradchecks on Shared-Frame (tied=True) and Untied (tied=False)
    print("=== 1. EP Gradchecks ===")
    for arm, N, tied in [("Sp2_ch2", 32, True), ("Sp2_ch2", 32, False), ("SO4_ch4", 24, True), ("SO4_ch4", 32, True)]:
        m = SharedFrameSystem(arm, N, seed=42, tied=tied, tau=3.0)
        g1 = np.arange(16, dtype=np.int64) % N
        g2 = (np.arange(16, dtype=np.int64) * 5 + 3) % N
        yt = (np.arange(16, dtype=np.int64) * 7 + 1) % N
        check_grad(m, g1, g2, yt)

    # 2. Quick 1-hop adaptation + RAW gauge-free multi-hop (NO M(e)^T, NO vec_normalize!)
    print("\n=== 2. Dev-101 Shared-Frame vs Untied Raw Gauge-Free Multi-Hop ===")
    for gname, tab, arm, tied, lr_u, lr_r, tau in [
        ("E_minus", Tem, "Sp2_ch2", True,  2.0, 4.0, 3.0),
        ("E_minus", Tem, "Sp2_ch2", False, 2.0, 4.0, 3.0),
        ("E_plus",  Tep, "Sp2_ch2", True,  2.0, 4.0, 3.0),
        ("E_plus",  Tep, "SO4_ch4", True,  2.0, 4.0, 3.0),
        ("E_minus", Tem, "SO4_ch4", True,  2.0, 4.0, 3.0),
        ("2T",      T2t, "SO4_ch4", True,  2.0, 4.0, 3.0),
        ("S_4",     Ts4, "SO4_ch4", True,  2.0, 4.0, 3.0),
    ]:
        t0 = time.time()
        sp = make_task_split(tab, gname, 101)
        ws = make_multihop_word_suite(tab, gname, 101)
        tr = sp["train_pairs"]; ho = sp["heldout_pairs"]
        y_tr = tab[tr[:, 0], tr[:, 1]]; y_ho = tab[ho[:, 0], ho[:, 1]]
        m = SharedFrameSystem(arm, tab.shape[0], seed=101, tied=tied, tau=tau)
        for sw in range(400):
            acc_tr, _ = m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
        p_ho, _ = m.predict_1hop(ho[:, 0], ho[:, 1])
        ho_acc = float(np.mean(p_ho == y_ho))
        # Check emergent ||M(e) - I||!
        R_all = m.materialize_R()
        id_err = float(np.mean(np.linalg.norm(R_all[0] - np.eye(m.d_ch), axis=(-2, -1)) / np.sqrt(m.d_ch)))
        raw_accs = []
        norm_accs = []
        for L in (3, 4, 6, 8):
            a_raw, _, nrm = m.eval_raw_multihop(ws[L]["words"], ws[L]["targets"], normalize_between=False)
            a_nrm, _, _ = m.eval_raw_multihop(ws[L]["words"], ws[L]["targets"], normalize_between=True)
            raw_accs.append(a_raw); norm_accs.append(a_nrm)
        print(
            f"{gname:8s} | {arm:8s} | tied={str(tied):5s} | 1hop tr={acc_tr:.3f} ho={ho_acc:.3f} | "
            f"||M(e)-I||={id_err:.3f} | RAW_UNNORM L3..8={[round(x,3) for x in raw_accs]} (mean={np.mean(raw_accs):.3f}) | "
            f"RAW_NORM mean={np.mean(norm_accs):.3f} | ({time.time()-t0:.1f}s)"
        )
