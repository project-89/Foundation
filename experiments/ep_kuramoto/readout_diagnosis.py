#!/usr/bin/env python3
"""
READOUT-DIAGNOSIS — localize WHY the learned head (0.825) beats the emergent/physical
readout (0.70) on the rolling-EP settled state.  Instantiates the R6 probe battery
(docs/READOUT_INFOGEOMETRY_2026-07-08.md §3-4) as CHEAP two-sided-guarded probes.

OWN NEW FILE.  Imports experiments/ep_kuramoto/rolling_ep.py READ-ONLY (Grammar, Substrate,
Encoder, train_arm, score_heldout, decode_verb, MLPHead, wrap, attach_slices, enc_of) — no
edits to it or to docs/ROLLING_EP_PREREG_2026-07-08.md (live-agent collision).  No engine,
no lake, no git write.  Deterministic: numpy default_rng only, NO raw hash().

THE BATTERY (task R6 spec -> H-A..H-D + settle-timecourse):
  P1  LINEAR vs NONLINEAR-MLP probe on the settled state        (H-B; is the info nonlinear?)
  P2  ABSOLUTE vs GAUGE-FIXED vs RELATIVE phase decodability     (H-C; gauge/alignment)
  P3  PER-BAND / mean-field (order-param) vs per-site + PC-ablate (H-A; mean-field cancellation)
  P4  EFFECTIVE DIMENSION (acc-vs-width, participation ratio)    (H-D; distributed/high-dim)
  P5  SETTLE help-or-hurt: decodability pre-settle vs post-settle vs per-iter (reservoir washout)

METRIC PRE-CERT (hard-gated, BEFORE any real scoring): every probe's own metric must DETECT a
planted signal of its own type AND REJECT (score at chance) a planted null, at the probe's scale.
A probe whose metric fails its two-sided guard is disqualified (UNCERTIFIED), not scored.

Run:  python3 readout_diagnosis.py           (full battery, <2 min, writes results json)
      python3 readout_diagnosis.py --gap 3    (choose dependency gap; default 2)
"""

import argparse
import json
import os
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import rolling_ep as R  # noqa: E402  READ-ONLY reuse of the frozen rig


# ============================================================================
# probe primitives (deterministic numpy; standardized features)
# ============================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0)
        sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def fit_ridge(X, y, A, ridge=1e-2):
    """Ridge multinomial (learned LINEAR probe) — same family as rolling_ep.MLPHead."""
    Xb = np.hstack([X, np.ones((len(X), 1))])
    Y = np.eye(A)[y]
    G = Xb.T @ Xb + ridge * np.eye(Xb.shape[1])
    W = np.linalg.solve(G, Xb.T @ Y)
    return W


def pred_ridge(X, W):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    return np.argmax(Xb @ W, axis=1)


def linprobe_acc(Xtr, ytr, Xte, yte, A, ridge=1e-2):
    """Fit learned-linear on train features, score held-out.  Standardized."""
    Xs, mu, sd = _standardize(Xtr)
    W = fit_ridge(Xs, ytr, A, ridge)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    return float(np.mean(pred_ridge(Xte_s, W) == yte)), W, (mu, sd)


def fit_mlp(X, y, A, hidden=24, steps=600, lr=0.5, l2=1e-3, seed=0):
    """1-hidden-layer ReLU MLP, full-batch GD, softmax CE.  GENEROUS capacity (>= linear DOF):
    if this cannot beat the learned-linear probe, nonlinearity (H-B) is firmly rejected."""
    rng = np.random.default_rng(seed)
    n, d = X.shape
    W1 = rng.normal(0, np.sqrt(2.0 / d), (d, hidden)); b1 = np.zeros(hidden)
    W2 = rng.normal(0, np.sqrt(2.0 / hidden), (hidden, A)); b2 = np.zeros(A)
    Y = np.eye(A)[y]
    for _ in range(steps):
        H = X @ W1 + b1
        Hr = np.maximum(H, 0.0)
        logits = Hr @ W2 + b2
        Z = logits - logits.max(1, keepdims=True)
        P = np.exp(Z); P /= P.sum(1, keepdims=True)
        dlog = (P - Y) / n
        gW2 = Hr.T @ dlog + l2 * W2; gb2 = dlog.sum(0)
        dHr = dlog @ W2.T; dH = dHr * (H > 0)
        gW1 = X.T @ dH + l2 * W1; gb1 = dH.sum(0)
        W1 -= lr * gW1; b1 -= lr * gb1; W2 -= lr * gW2; b2 -= lr * gb2
    return (W1, b1, W2, b2)


def mlp_pred(X, params):
    W1, b1, W2, b2 = params
    Hr = np.maximum(X @ W1 + b1, 0.0)
    return np.argmax(Hr @ W2 + b2, axis=1)


def mlp_acc(Xtr, ytr, Xte, yte, A, hidden=24, seed=0):
    Xs, mu, sd = _standardize(Xtr)
    params = fit_mlp(Xs, ytr, A, hidden=hidden, seed=seed)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    return float(np.mean(mlp_pred(Xte_s, params) == yte)), params


# ---- feature maps on a settled readout state theta_R (N_R phases) ----
def feat_abs(TH):        # [cos, sin]  (absolute first harmonic)
    return np.hstack([np.cos(TH), np.sin(TH)])


def feat_gauge(TH):      # subtract per-example circular-mean phase psi (gauge-fix the U(1))
    psi = np.angle(np.exp(1j * TH).mean(1))[:, None]
    d = TH - psi
    return np.hstack([np.cos(d), np.sin(d)])


def feat_rel(TH):        # relative to a fixed anchor site r0 (gauge-invariant differences)
    d = TH - TH[:, [0]]
    return np.hstack([np.cos(d[:, 1:]), np.sin(d[:, 1:])])


def feat_orderparam(TH):  # (Re, Im) of the mean field only — the pure order-parameter readout
    z = np.exp(1j * TH).mean(1)
    return np.hstack([z.real[:, None], z.imag[:, None]])


# ============================================================================
# feature collection — mirror rolling_ep.score_heldout EXACTLY, capture pre/post/traj
# ============================================================================
def collect(sub, enc, gram, K, stream, cue_feat, cfg, seed):
    """Roll trained K over stream (teacher-forced), capture at each CUE step:
       theta_pre (carry, all N, pre-clamp), the full settle trajectory (all N per iter),
       theta_post (all N), label.  The step / seeds MATCH score_heldout so theta_post[R]
       is byte-identical to the deployed emergent feature (cross-checked in main)."""
    N = sub.N
    n_iter = cfg["settle_iter"]
    step = sub.step_size(K)  # score_heldout uses sub.settle(...,n_iter=n_iter): fixed n_iter, this step
    rng = np.random.default_rng(seed + 999)  # SAME seed offset as score_heldout
    theta_carry = R.wrap(rng.uniform(-np.pi, np.pi, size=N))
    pre, post, trajs, labs = [], [], [], []
    for k in range(len(stream) - 1):
        clamp_S = enc.codeword(stream[k])[sub.S]
        traj = R._settle_forward_traj(sub, K, theta_carry, clamp_S, step, n_iter)
        theta_free = traj[-1]
        if k in cue_feat:
            pre.append(theta_carry.copy())
            post.append(theta_free.copy())
            trajs.append(np.stack(traj))           # (n_iter+1, N)
            labs.append(cue_feat[k])
        theta_carry = theta_free.copy()
    return (np.stack(pre), np.stack(post), np.stack(trajs),
            np.array(labs, dtype=int))


# ============================================================================
# METRIC PRE-CERTS (two-sided; each returns pass/fail + the witness numbers)
# ============================================================================
def _synth_classifier_data(kind, seed, n=400, d=12, A=2):
    """kind: 'linear' (label along a linear direction), 'xor' (parity of 2 dims — NONLINEAR),
    'null' (label independent of X)."""
    rng = np.random.default_rng(seed)
    y = rng.integers(A, size=n)
    X = rng.normal(0, 1.0, (n, d))
    if kind == "linear":
        w = rng.normal(0, 1, d)
        X[:, 0] += 1.6 * (2 * (y == 1) - 1)   # class shift on one coord
        _ = w
    elif kind == "xor":
        s0 = 2 * rng.integers(2, size=n) - 1
        s1 = 2 * rng.integers(2, size=n) - 1
        y = ((s0 * s1) > 0).astype(int)        # XOR of two sign bits — no linear separator
        X[:, 0] += 1.3 * s0
        X[:, 1] += 1.3 * s1
    # 'null': leave X as pure noise, y random
    return X, y


def precert_classifier(seed=0):
    """The classifier-accuracy metric must DETECT a planted linear signal and REJECT a null."""
    Xtr, ytr = _synth_classifier_data("linear", seed)
    Xte, yte = _synth_classifier_data("linear", seed + 1)
    acc_pos, _, _ = linprobe_acc(Xtr, ytr, Xte, yte, 2)
    Xn_tr, yn_tr = _synth_classifier_data("null", seed + 2)
    Xn_te, yn_te = _synth_classifier_data("null", seed + 3)
    acc_null, _, _ = linprobe_acc(Xn_tr, yn_tr, Xn_te, yn_te, 2)
    ok = (acc_pos >= 0.80) and (abs(acc_null - 0.5) < 0.10)
    return {"planted_linear_acc": acc_pos, "null_acc": acc_null,
            "detect_ok": bool(acc_pos >= 0.80), "null_ok": bool(abs(acc_null - 0.5) < 0.10),
            "pass": bool(ok)}


def precert_nonlinearity(seed=0):
    """The nonlinearity detector (delta_nl = MLP - linear) must FIRE on planted XOR and be
    ~0 on a planted linear signal (no spurious nonlinear 'detection')."""
    Xtr, ytr = _synth_classifier_data("xor", seed)
    Xte, yte = _synth_classifier_data("xor", seed + 1)
    lin_x, _, _ = linprobe_acc(Xtr, ytr, Xte, yte, 2)
    mlp_x, _ = mlp_acc(Xtr, ytr, Xte, yte, 2, hidden=24, seed=seed)
    delta_xor = mlp_x - lin_x
    Xl_tr, yl_tr = _synth_classifier_data("linear", seed + 4)
    Xl_te, yl_te = _synth_classifier_data("linear", seed + 5)
    lin_l, _, _ = linprobe_acc(Xl_tr, yl_tr, Xl_te, yl_te, 2)
    mlp_l, _ = mlp_acc(Xl_tr, yl_tr, Xl_te, yl_te, 2, hidden=24, seed=seed)
    delta_lin = mlp_l - lin_l
    ok = (delta_xor >= 0.15) and (abs(delta_lin) < 0.08)
    return {"xor_lin": lin_x, "xor_mlp": mlp_x, "delta_nl_on_XOR": delta_xor,
            "lin_lin": lin_l, "lin_mlp": mlp_l, "delta_nl_on_LINEAR": delta_lin,
            "detect_ok": bool(delta_xor >= 0.15), "null_ok": bool(abs(delta_lin) < 0.08),
            "pass": bool(ok)}


def decode_gauge_invariant(TH, codes):
    """Gauge-INVARIANT matched filter: argmax_v |sum_r exp(i(theta_r - c_{v,r}))| — allows a
    free global rotation per candidate (closed-form best-phase alignment)."""
    # TH (n, N_R); codes (A, N_R)
    Z = np.exp(1j * (TH[:, None, :] - codes[None, :, :]))   # (n, A, N_R)
    score = np.abs(Z.sum(2))                                 # (n, A)
    return np.argmax(score, axis=1)


def decode_absolute_template(TH, codes):
    """The deployed emergent decode: argmin_v sum_r (1-cos(theta_r - c_{v,r}))  (fixed abs template)."""
    cost = np.sum(1.0 - np.cos(TH[:, None, :] - codes[None, :, :]), axis=2)
    return np.argmin(cost, axis=1)


def precert_gauge(seed=0):
    """The gauge discriminator must: on states with a KNOWN injected per-example global rotation,
    show ABS drops while GAUGE/REL stay invariant AND the gauge-invariant template recovers; and on
    genuinely absolute info (no injected rotation) gauge-fixing must NOT spuriously change decodability."""
    rng = np.random.default_rng(seed)
    n, NR, A = 400, 6, 2
    y = rng.integers(A, size=n)
    base = rng.normal(0, 0.3, (n, NR))
    codes = rng.uniform(-np.pi, np.pi, (A, NR))
    TH0 = R.wrap(codes[y] + base)                       # absolute info: state near its class codeword
    # POSITIVE: inject a large random per-example global rotation (a pure gauge nuisance)
    rot = rng.uniform(-np.pi, np.pi, n)[:, None]
    THr = R.wrap(TH0 + rot)
    ntr = n // 2
    def split_acc(feat_fn, TH):
        F = feat_fn(TH)
        return linprobe_acc(F[:ntr], y[:ntr], F[ntr:], y[ntr:], A)[0]
    abs_rot = split_acc(feat_abs, THr); gau_rot = split_acc(feat_gauge, THr)
    tmpl_abs_rot = float(np.mean(decode_absolute_template(THr, codes) == y))
    tmpl_gau_rot = float(np.mean(decode_gauge_invariant(THr, codes) == y))
    # NEGATIVE: no rotation — gauge-fixing must not *change* an already-absolute decodability much
    abs_no = split_acc(feat_abs, TH0); gau_no = split_acc(feat_gauge, TH0)
    pos_ok = (gau_rot - abs_rot >= 0.20) and (tmpl_gau_rot - tmpl_abs_rot >= 0.20)
    neg_ok = abs(gau_no - abs_no) < 0.15
    return {"rot_abs": abs_rot, "rot_gauge": gau_rot,
            "rot_tmpl_abs": tmpl_abs_rot, "rot_tmpl_gaugeinv": tmpl_gau_rot,
            "norot_abs": abs_no, "norot_gauge": gau_no,
            "detect_ok": bool(pos_ok), "null_ok": bool(neg_ok), "pass": bool(pos_ok and neg_ok)}


def dprime_best1d(X, y):
    """d' on the best single class-mean-difference direction (A=2), whitened by pooled within-class std."""
    m0 = X[y == 0].mean(0); m1 = X[y == 1].mean(0)
    u = m1 - m0
    nu = np.linalg.norm(u)
    if nu < 1e-12:
        return 0.0
    u = u / nu
    p0 = X[y == 0] @ u; p1 = X[y == 1] @ u
    s = np.sqrt(0.5 * (p0.var() + p1.var())) + 1e-9
    return float(abs(p1.mean() - p0.mean()) / s)


def precert_dprime(seed=0):
    """d' metric must be large on a planted 1D separation and ~0 on a null."""
    rng = np.random.default_rng(seed)
    n, d = 400, 12
    y = rng.integers(2, size=n)
    Xpos = rng.normal(0, 1, (n, d)); Xpos[:, 0] += 2.0 * (2 * y - 1)
    Xnull = rng.normal(0, 1, (n, d))
    dp_pos = dprime_best1d(Xpos, y); dp_null = dprime_best1d(Xnull, y)
    ok = (dp_pos >= 1.5) and (dp_null < 0.5)
    return {"planted_dprime": dp_pos, "null_dprime": dp_null,
            "detect_ok": bool(dp_pos >= 1.5), "null_ok": bool(dp_null < 0.5), "pass": bool(ok)}


# ============================================================================
# per-seed diagnosis
# ============================================================================
def diagnose_seed(cfg, gap, seed):
    gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
    sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=seed)
    R.attach_slices(gram, sub)
    enc = R.enc_of(gram, sub)
    # streams: K trained on tr (1000+); probes FIT on a dedicated fit stream (3000+, disjoint from
    # K-training -> fair H-B test with ample data); everything SCORED on the ho stream (5000+).
    tr_tok, tr_cpos, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    fit_tok, fit_cpos, fit_cfeat = gram.make_stream(cfg["probe_fit_blocks"], seed=3000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    K = R.train_arm(sub, enc, gram, tr_tok, tr_cfeat, "full", cfg, seed)

    # deployed emergent acc via the frozen scorer (anchor + faithfulness cross-check)
    emg_acc, _, emg_feats = R.score_heldout(sub, enc, gram, K, ho_tok, ho_cpos, ho_cfeat,
                                            cfg, seed, readout="emergent")
    # deployed learned-linear (MLPHead) acc, fit on tr features (matches rolling_ep Q3)
    _, _, tr_feats = R.score_heldout(sub, enc, gram, K, tr_tok, tr_cpos, tr_cfeat, cfg, seed)
    head = R.MLPHead(sub.N_R, gram.A)
    head.fit(tr_feats)
    mlphead_acc, _, _ = R.score_heldout(sub, enc, gram, K, ho_tok, ho_cpos, ho_cfeat,
                                        cfg, seed, readout="mlp", head=head)

    # capture pre/post/traj features: FIT on the dedicated fit stream, TEST on ho stream
    pre_tr, post_tr, traj_tr, y_tr = collect(sub, enc, gram, K, fit_tok, fit_cfeat, cfg, seed)
    pre_te, post_te, traj_te, y_te = collect(sub, enc, gram, K, ho_tok, ho_cfeat, cfg, seed)
    Rsl = sub.R
    THtr = post_tr[:, Rsl]; THte = post_te[:, Rsl]     # settled READOUT-site phases
    A = gram.A

    # faithfulness: my post_te[R] emergent decode must equal score_heldout's emergent acc
    codes = enc.phi[[gram.verb(a) for a in range(A)]][:, gram.A_R_slice]  # (A, N_R)
    my_emg = float(np.mean(decode_absolute_template(THte, codes) == y_te))

    out = {"gap": gap, "seed": seed, "chance": 1.0 / A,
           "n_fit": len(y_tr), "n_test": len(y_te),
           "deployed_emergent": emg_acc, "deployed_mlphead_linear": mlphead_acc,
           "my_emergent_reproduce": my_emg}

    # ---------- P1  linear vs nonlinear-MLP (H-B) ----------
    Xtr_abs = feat_abs(THtr); Xte_abs = feat_abs(THte)
    lin_acc, W_lin, _ = linprobe_acc(Xtr_abs, y_tr, Xte_abs, y_te, A)
    nl_acc, _ = mlp_acc(Xtr_abs, y_tr, Xte_abs, y_te, A, hidden=cfg["mlp_hidden"], seed=seed)
    lin_dof = (2 * sub.N_R + 1) * A
    mlp_dof = (2 * sub.N_R) * cfg["mlp_hidden"] + cfg["mlp_hidden"] + cfg["mlp_hidden"] * A + A
    out["P1_linear_vs_mlp"] = {"emergent_fixed": emg_acc, "learned_linear": lin_acc,
                               "nonlinear_mlp": nl_acc, "delta_nl": nl_acc - lin_acc,
                               "lin_dof": lin_dof, "mlp_dof": mlp_dof}

    # ---------- P2  absolute vs gauge vs relative (H-C) ----------
    abs_a, _, _ = linprobe_acc(feat_abs(THtr), y_tr, feat_abs(THte), y_te, A)
    gau_a, _, _ = linprobe_acc(feat_gauge(THtr), y_tr, feat_gauge(THte), y_te, A)
    rel_a, _, _ = linprobe_acc(feat_rel(THtr), y_tr, feat_rel(THte), y_te, A)
    tmpl_abs = float(np.mean(decode_absolute_template(THte, codes) == y_te))
    tmpl_gaugeinv = float(np.mean(decode_gauge_invariant(THte, codes) == y_te))
    # spread of the per-example global phase psi, and whether psi alone predicts the label (nuisance test)
    psi_te = np.angle(np.exp(1j * THte).mean(1))
    psi_circvar = float(1.0 - np.abs(np.exp(1j * psi_te).mean()))
    psi_feat_tr = np.hstack([np.cos(np.angle(np.exp(1j * THtr).mean(1)))[:, None],
                             np.sin(np.angle(np.exp(1j * THtr).mean(1)))[:, None]])
    psi_feat_te = np.hstack([np.cos(psi_te)[:, None], np.sin(psi_te)[:, None]])
    psi_pred_acc, _, _ = linprobe_acc(psi_feat_tr, y_tr, psi_feat_te, y_te, A)
    out["P2_gauge"] = {"abs_learned": abs_a, "gauge_learned": gau_a, "rel_learned": rel_a,
                       "template_absolute": tmpl_abs, "template_gauge_invariant": tmpl_gaugeinv,
                       "psi_circular_variance": psi_circvar, "psi_alone_predicts_label": psi_pred_acc,
                       "gauge_lift_template": tmpl_gaugeinv - tmpl_abs,
                       "gauge_lift_learned": gau_a - abs_a}

    # ---------- P3  mean-field (order-param) vs per-site + top-PC ablation (H-A) ----------
    op_a, _, _ = linprobe_acc(feat_orderparam(THtr), y_tr, feat_orderparam(THte), y_te, A)
    # top-PC ablation on the abs feature: project OUT top-k variance PCs, re-probe
    Xs_tr, mu, sd = _standardize(Xtr_abs)
    Xs_te, _, _ = _standardize(Xte_abs, mu, sd)
    U, S, Vt = np.linalg.svd(Xs_tr - Xs_tr.mean(0), full_matrices=False)
    abl = []
    for kk in [0, 1, 2, 3, 5]:
        if kk == 0:
            Ztr, Zte = Xs_tr, Xs_te
        else:
            P = Vt[:kk]                       # top-kk PCs
            Ztr = Xs_tr - (Xs_tr @ P.T) @ P
            Zte = Xs_te - (Xs_te @ P.T) @ P
        W = fit_ridge(Ztr, y_tr, A)
        abl.append((kk, float(np.mean(pred_ridge(Zte, W) == y_te))))
    # where does u (class-mean diff) sit in the PCA variance spectrum? energy in bottom-half PCs
    u = (Xs_tr[y_tr == 1].mean(0) - Xs_tr[y_tr == 0].mean(0))
    coeff = Vt @ u                            # projection of u onto each PC
    e = coeff ** 2; e = e / (e.sum() + 1e-12)
    half = len(e) // 2
    rho_lowvar = float(e[half:].sum())        # fraction of u-energy in bottom-half-variance PCs
    out["P3_meanfield"] = {"order_param_2feat": op_a, "per_site_linear": abs_a,
                           "topPC_ablation": {str(k): v for k, v in abl},
                           "u_energy_in_lowvar_half": rho_lowvar}

    # ---------- P4  effective dimension (H-D) ----------
    # accuracy vs number of readout SITES used (physical width), + participation ratio of u
    acc_vs_m = []
    for m in range(1, sub.N_R + 1):
        Xm_tr = feat_abs(THtr[:, :m]); Xm_te = feat_abs(THte[:, :m])
        acc_vs_m.append((m, linprobe_acc(Xm_tr, y_tr, Xm_te, y_te, A)[0]))
    # participation ratio of the learned linear discriminant direction (A=2: w1 - w0)
    wdir = W_lin[:-1, 1] - W_lin[:-1, 0]
    pr = float((np.sum(wdir ** 2) ** 2) / (np.sum(wdir ** 4) + 1e-12))
    out["P4_effdim"] = {"acc_vs_nsites": {str(m): a for m, a in acc_vs_m},
                        "participation_ratio": pr, "feat_dim": int(2 * sub.N_R)}

    # ---------- P5  settle help-or-hurt (reservoir washout) ----------
    pre_R_tr = pre_tr[:, Rsl]; pre_R_te = pre_te[:, Rsl]
    pre_acc, _, _ = linprobe_acc(feat_abs(pre_R_tr), y_tr, feat_abs(pre_R_te), y_te, A)
    post_acc = abs_a
    dp_pre = dprime_best1d(feat_abs(pre_R_te), y_te)
    dp_post = dprime_best1d(feat_abs(THte), y_te)
    # decodability along the settle TRAJECTORY (iter 0..n_iter) at R sites (fit per iter, eval held-out)
    n_it = traj_tr.shape[1]
    traj_acc = []
    for it in range(n_it):
        Xt = feat_abs(traj_tr[:, it, :][:, Rsl]); Xe = feat_abs(traj_te[:, it, :][:, Rsl])
        traj_acc.append((it, linprobe_acc(Xt, y_tr, Xe, y_te, A)[0]))
    # also decode from the FULL state (all N incl hidden H) pre vs post — is the info in H, washed at R?
    full_pre, _, _ = linprobe_acc(feat_abs(pre_tr), y_tr, feat_abs(pre_te), y_te, A)
    full_post, _, _ = linprobe_acc(feat_abs(post_tr), y_tr, feat_abs(post_te), y_te, A)
    out["P5_settle"] = {"pre_settle_R_learned": pre_acc, "post_settle_R_learned": post_acc,
                        "dprime_pre_R": dp_pre, "dprime_post_R": dp_post,
                        "traj_acc_per_iter": {str(i): a for i, a in traj_acc},
                        "full_state_pre_learned": full_pre, "full_state_post_learned": full_post}
    return out


def mean_over_seeds(rows, path):
    """Average a scalar leaf across seeds; returns nested dict of means."""
    def get(d, ks):
        for k in ks:
            d = d[k]
        return d
    return float(np.mean([get(r, path) for r in rows]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gap", type=int, default=2)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    args = ap.parse_args()
    t0 = time.time()

    cfg = {"A": 2, "D": 3, "N_S": 6, "N_R": 6, "N_H": 16,
           "gap": args.gap, "beta": 0.1, "settle_iter": 12, "lr": 0.05, "epochs": 25,
           "bptt_lr": 0.03, "bptt_epochs": 40, "train_blocks": 60, "probe_fit_blocks": 250,
           "ho_blocks": 250, "roll_len": 100, "seeds": args.seeds, "mlp_hidden": 24}

    print("=" * 92)
    print(f"READOUT-DIAGNOSIS — R6 battery on rolling-EP settled state (gap={args.gap}, "
          f"seeds={args.seeds})")
    print("=" * 92)

    # ---- METRIC PRE-CERT (hard gate, FIRST) ----
    print("\n[PRE-CERT] two-sided metric guards (planted DETECTED + null REJECTED):")
    pc = {"classifier": precert_classifier(), "nonlinearity": precert_nonlinearity(),
          "gauge": precert_gauge(), "dprime": precert_dprime()}
    for name, r in pc.items():
        print(f"  {name:13s} pass={r['pass']}  detect={r['detect_ok']} null={r['null_ok']}  {r}")
    all_pass = all(r["pass"] for r in pc.values())
    print(f"  => ALL PRE-CERTS PASS = {all_pass}")
    if not all_pass:
        print("ABORT: a probe metric failed its two-sided guard; results would be UNCERTIFIED.")
        json.dump({"precert": pc, "aborted": True}, open(os.path.join(_HERE,
                  "readout_diagnosis_results.json"), "w"), indent=2, default=float)
        sys.exit("PRE-CERT FAIL")

    # ---- per-seed diagnosis ----
    rows = []
    for sd in args.seeds:
        print(f"\n[seed {sd}] training full-arm K + collecting settled features ...")
        rows.append(diagnose_seed(cfg, args.gap, sd))
        r = rows[-1]
        print(f"  deployed: emergent={r['deployed_emergent']:.3f} "
              f"learned-linear(MLPHead)={r['deployed_mlphead_linear']:.3f} "
              f"chance={r['chance']:.3f}  (my_emergent_reproduce={r['my_emergent_reproduce']:.3f})")
        p1 = r["P1_linear_vs_mlp"]
        print(f"  P1  emergent-fixed={p1['emergent_fixed']:.3f} learned-linear={p1['learned_linear']:.3f} "
              f"nonlinear-MLP={p1['nonlinear_mlp']:.3f}  delta_nl={p1['delta_nl']:+.3f} "
              f"(dof lin={p1['lin_dof']} mlp={p1['mlp_dof']})")
        p2 = r["P2_gauge"]
        print(f"  P2  abs={p2['abs_learned']:.3f} gauge={p2['gauge_learned']:.3f} rel={p2['rel_learned']:.3f} "
              f"| tmpl_abs={p2['template_absolute']:.3f} tmpl_gaugeINV={p2['template_gauge_invariant']:.3f} "
              f"(lift={p2['gauge_lift_template']:+.3f}) psi_predicts_y={p2['psi_alone_predicts_label']:.3f}")
        p3 = r["P3_meanfield"]
        print(f"  P3  order-param(2f)={p3['order_param_2feat']:.3f} per-site={p3['per_site_linear']:.3f} "
              f"| ablate topPC {p3['topPC_ablation']}  u_lowvar_energy={p3['u_energy_in_lowvar_half']:.3f}")
        p4 = r["P4_effdim"]
        print(f"  P4  acc-vs-nsites {p4['acc_vs_nsites']}  PR(discriminant)={p4['participation_ratio']:.2f}"
              f"/{p4['feat_dim']}")
        p5 = r["P5_settle"]
        print(f"  P5  pre-settle-R={p5['pre_settle_R_learned']:.3f} post-settle-R={p5['post_settle_R_learned']:.3f} "
              f"| d'_pre={p5['dprime_pre_R']:.2f} d'_post={p5['dprime_post_R']:.2f} "
              f"| full-state pre={p5['full_state_pre_learned']:.3f} post={p5['full_state_post_learned']:.3f}")

    # ---- seed means for the verdict ----
    means = {
        "deployed_emergent": float(np.mean([r["deployed_emergent"] for r in rows])),
        "deployed_mlphead_linear": float(np.mean([r["deployed_mlphead_linear"] for r in rows])),
        "P1_emergent_fixed": mean_over_seeds(rows, ["P1_linear_vs_mlp", "emergent_fixed"]),
        "P1_learned_linear": mean_over_seeds(rows, ["P1_linear_vs_mlp", "learned_linear"]),
        "P1_nonlinear_mlp": mean_over_seeds(rows, ["P1_linear_vs_mlp", "nonlinear_mlp"]),
        "P1_delta_nl": mean_over_seeds(rows, ["P1_linear_vs_mlp", "delta_nl"]),
        "P2_abs": mean_over_seeds(rows, ["P2_gauge", "abs_learned"]),
        "P2_gauge": mean_over_seeds(rows, ["P2_gauge", "gauge_learned"]),
        "P2_rel": mean_over_seeds(rows, ["P2_gauge", "rel_learned"]),
        "P2_template_absolute": mean_over_seeds(rows, ["P2_gauge", "template_absolute"]),
        "P2_template_gauge_invariant": mean_over_seeds(rows, ["P2_gauge", "template_gauge_invariant"]),
        "P2_gauge_lift_template": mean_over_seeds(rows, ["P2_gauge", "gauge_lift_template"]),
        "P2_psi_predicts_label": mean_over_seeds(rows, ["P2_gauge", "psi_alone_predicts_label"]),
        "P3_order_param": mean_over_seeds(rows, ["P3_meanfield", "order_param_2feat"]),
        "P3_per_site": mean_over_seeds(rows, ["P3_meanfield", "per_site_linear"]),
        "P3_u_lowvar_energy": mean_over_seeds(rows, ["P3_meanfield", "u_energy_in_lowvar_half"]),
        "P4_PR": mean_over_seeds(rows, ["P4_effdim", "participation_ratio"]),
        "P5_pre_R": mean_over_seeds(rows, ["P5_settle", "pre_settle_R_learned"]),
        "P5_post_R": mean_over_seeds(rows, ["P5_settle", "post_settle_R_learned"]),
        "P5_full_pre": mean_over_seeds(rows, ["P5_settle", "full_state_pre_learned"]),
        "P5_full_post": mean_over_seeds(rows, ["P5_settle", "full_state_post_learned"]),
        "chance": rows[0]["chance"],
    }
    print("\n" + "=" * 92)
    print("SEED-MEAN VERDICT SURFACE")
    print("=" * 92)
    for k, v in means.items():
        print(f"  {k:32s} = {v:.4f}")

    out = {"config": cfg, "precert": pc, "seeds": rows, "means": means,
           "runtime_seconds": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(_HERE, "readout_diagnosis_results.json"), "w"),
              indent=2, default=float)
    print(f"\n({round(time.time() - t0, 1)}s)  wrote readout_diagnosis_results.json")


if __name__ == "__main__":
    main()
