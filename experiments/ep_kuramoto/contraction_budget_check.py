#!/usr/bin/env python3
"""
CONTRACTION-BUDGET SANITY CHECK  (OWN NEW FILE; theory in-vitro, NOT a verdict rig)

Purpose: verify the four load-bearing linear-algebra claims of docs/CONTRACTION_BUDGET_2026-07-08.md,
in the exact convention of the settle's first-order (linear-remap) approximation the READOUT_DIAGNOSIS
already MEASURED ("a plain general linear remap", Delta_nl=0, READOUT_DIAGNOSIS_2026-07-08.md:5).  This is
NOT the engine and NOT a verdict; it is a deterministic in-vitro of the theorem's convention (same tier as
delta_ep_check.py).  numpy default_rng only; NO raw hash(); < 2 s.

Model.  Free-site Hessian H_FF = Q diag(lam) Q^T (SPD).   omega-channel drive => H_FS = I, so the settle
Jacobian is J = -(H_FF)^{-1} = -Q diag(1/lam) Q^T.  Drive:  d = mu_class + eps,  eps ~ N(0, sig^2 I).
Settle:  y = J d.  Thermal floor (equipartition <dy_k^2> = T/lam_k):  y_floor = y + n_th,
n_th ~ N(0, T (H_FF)^{-1}).  (H_FS=I is the CLEANEST case; a subset phase-clamp H_FS!=I only worsens the
alignment, so the omega case is the generous bound.)

Claims checked (each prints a labelled PASS/FAIL):
  A  MAHALANOBIS INVARIANCE   no floor (T=0): the optimal (whitened LDA) decode on the settled state y=Jd
     EQUALS the decode on the drive d, for ANY invertible J -- isotropic OR anisotropic.  => deterministic
     contraction, however anisotropic, is Fisher-SNR-NEUTRAL; the iso/aniso dichotomy is NOT the wall.
  B  THERMAL FLOOR IS THE WALL   with a floor: class on SOFT modes survives, class on STIFF modes is
     crushed, tracking the analytic per-mode Fisher  Delta_k^2/(sig^2 + T*lam_k).
  C  W2-STANDS SIGNATURE   floor + anisotropic J: a LEARNED (Fisher) linear decode stays ABOVE chance while
     the Euclidean-metric clusterability (per-coord z-scored, the rig's ruler) COLLAPSES to ~drive-free --
     info linearly present, unsupervised geometry destroyed (reproduces W2-STANDS: decode 0.575 vs
     recovery 0.053, out_w2_intervention.log).
  D  THE READABLE SUBSPACE IS THE SOFT MODES   a soft-mode projector reads the class ABOVE chance while a
     matched STIFF-mode projector is at chance -- the surviving info lives on the soft subspace, from the
     READOUT side (complements B).  The learned whitened LDA and the soft projector SHARE this subspace;
     their ordering is finite-sample/regime dependent (the learned map is the whitened discriminant, which
     is soft-SUBSPACE-supported but NOT literally the naive soft projector -- whitening is second-order).
"""

import numpy as np


def spd_hessian(D, kappa, rng):
    """H_FF = Q diag(lam) Q^T, eigenvalues log-spaced over condition number kappa (soft..stiff)."""
    lam = np.exp(np.linspace(np.log(1.0), np.log(kappa), D))     # lam[0]=softest, lam[-1]=stiffest
    A = rng.normal(size=(D, D))
    Q, _ = np.linalg.qr(A)                                        # random orthonormal eigenbasis
    H = (Q * lam) @ Q.T
    return 0.5 * (H + H.T), lam, Q


def make_classes(C, n, D, mu_dirs, amp, sig, rng):
    """C classes; class c mean = amp * mu_dirs[c] (mu_dirs given in the ambient basis)."""
    X, yb = [], []
    for c in range(C):
        Xc = amp * mu_dirs[c] + sig * rng.normal(size=(n, D))
        X.append(Xc); yb += [c] * n
    return np.vstack(X), np.array(yb)


def lda_decode_acc(X, y, C, rng, ridge=1e-3):
    """Whitened (Fisher/LDA) multiclass decode, train/test split -- the 'learned linear' ceiling."""
    n = len(X); idx = rng.permutation(n); tr, te = idx[: n // 2], idx[n // 2 :]
    mu = X[tr].mean(0); sd = X[tr].std(0) + 1e-9
    Xs = (X - mu) / sd
    # pooled within-class covariance (LDA whitening) on train
    Sw = np.zeros((X.shape[1], X.shape[1]))
    for c in range(C):
        m = (y[tr] == c)
        if m.sum() > 1:
            Z = Xs[tr][m] - Xs[tr][m].mean(0)
            Sw += Z.T @ Z
    Sw = Sw / max(len(tr), 1) + ridge * np.eye(X.shape[1])
    Wi = np.linalg.inv(Sw)
    cen = np.array([Xs[tr][y[tr] == c].mean(0) for c in range(C)])   # class centroids (whitening-space)
    # nearest-centroid in the Mahalanobis metric == LDA
    pred = []
    for x in Xs[te]:
        dist = np.array([(x - cen[c]) @ Wi @ (x - cen[c]) for c in range(C)])
        pred.append(int(dist.argmin()))
    return float(np.mean(np.array(pred) == y[te])), Wi, cen, (mu, sd)


def euclid_clusterability(X, y, C):
    """Ruler-faithful Euclidean separation: per-coord z-score, then mean between-centroid distance divided
    by mean within-class RMS radius.  ~1 == no cluster structure (what NJW spectral clustering keys on)."""
    Xs = (X - X.mean(0)) / (X.std(0) + 1e-9)
    cen = np.array([Xs[y == c].mean(0) for c in range(C)])
    within = np.mean([np.sqrt(((Xs[y == c] - cen[c]) ** 2).sum(1).mean()) for c in range(C)])
    bc = [np.linalg.norm(cen[a] - cen[b]) for a in range(C) for b in range(a + 1, C)]
    return float(np.mean(bc) / (within + 1e-9))


def main():
    rng = np.random.default_rng(0)
    D, C, n = 12, 8, 80
    sig, T, amp = 0.6, 0.5, 1.4
    chance = 1.0 / C
    H, lam, Q = spd_hessian(D, kappa=60.0, rng=rng)
    Jmat = -np.linalg.inv(H)                                      # omega-channel settle Jacobian
    soft = Q[:, :3]                                              # 3 softest eigvecs (small lam)
    stiff = Q[:, -3:]                                            # 3 stiffest eigvecs (large lam)

    def class_dirs(basis):
        M = np.zeros((C, D))
        for c in range(C):
            v = np.zeros(basis.shape[1]); v[c % basis.shape[1]] = 1.0
            if c >= basis.shape[1]:
                v[(c + 1) % basis.shape[1]] = 1.0                # give 8 classes distinct combos in the 3-dim subspace
            M[c] = basis @ v
        return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)

    def floor_noise(m):
        z = rng.normal(size=(m, D))
        return (Q * np.sqrt(T / lam)) @ z.T                     # N(0, T (H_FF)^{-1}); shape (D, m)

    print("=" * 88)
    print(f"CONTRACTION-BUDGET CHECK   D={D} C={C} n={n} sig={sig} T={T}  cond(H_FF)={lam[-1]/lam[0]:.1f}")
    print(f"  chance={chance:.3f}   J=-(H_FF)^-1  gain spread 1/lam in [{1/lam[-1]:.3f},{1/lam[0]:.3f}]")
    print("=" * 88)

    # ---- A: MAHALANOBIS INVARIANCE (no floor) -------------------------------------------------------
    md = class_dirs(soft)                                        # placement irrelevant for claim A
    Xd, y = make_classes(C, n, D, md, amp, sig, rng)
    acc_drive, *_ = lda_decode_acc(Xd, y, C, np.random.default_rng(1))
    Xy = (Jmat @ Xd.T).T                                        # settled, drive-noise CO-TRANSFORMED, no floor
    acc_settle_nofloor, *_ = lda_decode_acc(Xy, y, C, np.random.default_rng(1))
    okA = abs(acc_drive - acc_settle_nofloor) < 0.04
    print(f"\n[A] MAHALANOBIS INVARIANCE (T=0, anisotropic J):")
    print(f"    optimal decode  drive={acc_drive:.3f}   settled(Jd)={acc_settle_nofloor:.3f}   "
          f"|diff|={abs(acc_drive-acc_settle_nofloor):.3f}  -> {'PASS' if okA else 'FAIL'} "
          f"(anisotropic contraction is Fisher-SNR-neutral)")

    # ---- B: THERMAL FLOOR crushes STIFF-mode classes, spares SOFT-mode classes ----------------------
    print(f"\n[B] THERMAL FLOOR IS THE WALL  (settled + N(0,T (H_FF)^-1)):")
    res = {}
    for name, basis in [("soft", soft), ("stiff", stiff)]:
        Mb = class_dirs(basis)
        Xd_b, yb = make_classes(C, n, D, Mb, amp, sig, rng)
        Yb = (Jmat @ Xd_b.T + floor_noise(len(Xd_b))).T
        acc_b, *_ = lda_decode_acc(Yb, yb, C, np.random.default_rng(2))
        # analytic per-mode Fisher summed over the class subspace modes
        idxs = np.arange(D)[:3] if name == "soft" else np.arange(D)[-3:]
        lam_sub = lam[idxs]
        fisher = float(np.sum((amp ** 2) / (sig ** 2 + T * lam_sub)) / len(idxs))
        res[name] = (acc_b, fisher, lam_sub.mean())
        print(f"    class on {name:5s} modes  <lam>={lam_sub.mean():7.3f}   settled decode={acc_b:.3f}   "
              f"per-mode Fisher~{fisher:.2f}")
    okB = res["soft"][0] > res["stiff"][0] + 0.15 and res["soft"][0] > chance + 0.15
    print(f"    -> {'PASS' if okB else 'FAIL'}  (soft survives, stiff crushed; survival tracks 1/(sig^2+T*lam), "
          f"NOT lam_min)")

    # ---- C: W2-STANDS signature -- Fisher decode survives, Euclidean clusterability collapses ---------
    print(f"\n[C] W2-STANDS SIGNATURE  (floor + anisotropic J, class on a soft+stiff MIX):")
    mix = np.concatenate([soft, stiff], axis=1)
    Mm = class_dirs(mix)
    Xd_m, ym = make_classes(C, n, D, Mm, amp, sig, rng)
    Ym = (Jmat @ Xd_m.T + floor_noise(len(Xd_m))).T
    dec_drive = lda_decode_acc(Xd_m, ym, C, np.random.default_rng(3))[0]
    dec_settle = lda_decode_acc(Ym, ym, C, np.random.default_rng(3))[0]
    clu_drive = euclid_clusterability(Xd_m, ym, C)
    clu_settle = euclid_clusterability(Ym, ym, C)
    okC = (dec_settle > chance + 0.10) and (clu_settle < 0.30 * clu_drive + 1.0)
    print(f"    LEARNED (Fisher) decode :  drive={dec_drive:.3f}  settled={dec_settle:.3f}   (> chance {chance:.3f}? "
          f"{dec_settle > chance + 0.10})")
    print(f"    EUCLIDEAN clusterability:  drive={clu_drive:.3f}  settled={clu_settle:.3f}   (collapses toward 1.0)")
    print(f"    -> {'PASS' if okC else 'FAIL'}  (info LINEARLY present, unsupervised GEOMETRY destroyed = "
          f"W2-STANDS)")

    # ---- D: the READABLE SUBSPACE is the soft modes (soft-projector >> stiff-projector) ---------------
    print(f"\n[D] THE READABLE SUBSPACE IS THE SOFT MODES  (soft- vs stiff-mode projector on the SAME data):")
    Ms = class_dirs(soft)                                       # class written on soft modes
    Xd_s, ys = make_classes(C, n, D, Ms, amp, sig, rng)
    Ys = (Jmat @ Xd_s.T + floor_noise(len(Xd_s))).T
    dec_lda = lda_decode_acc(Ys, ys, C, np.random.default_rng(4))[0]     # learned whitened Fisher (full space)

    def proj_decode(X, y, C, cols, rngp):
        """Nearest-centroid decode in the k-dim eigen-subspace spanned by `cols` (unwhitened)."""
        Z = X @ cols
        n_ = len(Z); idx = rngp.permutation(n_); tr, te = idx[: n_ // 2], idx[n_ // 2 :]
        cen = np.array([Z[tr][y[tr] == c].mean(0) for c in range(C)])
        pred = [int(((Z[te][i] - cen) ** 2).sum(1).argmin()) for i in range(len(te))]
        return float(np.mean(np.array(pred) == y[te]))

    dec_soft = proj_decode(Ys, ys, C, Q[:, :3], np.random.default_rng(4))     # 3 softest
    dec_stiff = proj_decode(Ys, ys, C, Q[:, -3:], np.random.default_rng(4))   # 3 stiffest
    okD = dec_soft > chance + 0.10 and dec_soft > dec_stiff + 0.10
    print(f"    learned whitened LDA (full) = {dec_lda:.3f}   soft-proj = {dec_soft:.3f}   "
          f"stiff-proj = {dec_stiff:.3f}   chance = {chance:.3f}")
    print(f"    -> {'PASS' if okD else 'FAIL'}  (readable info on SOFT subspace; learned map shares that "
          f"subspace, whitening within it is 2nd-order)")

    print("\n" + "=" * 88)
    print(f"SUMMARY: A={'PASS' if okA else 'FAIL'}  B={'PASS' if okB else 'FAIL'}  "
          f"C={'PASS' if okC else 'FAIL'}  D={'PASS' if okD else 'FAIL'}")
    print("=" * 88)


if __name__ == "__main__":
    main()
