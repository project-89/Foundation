"""DESIGN 11.214's lines (as amended before any run), applied to the depth law's ladder (d1213/runs). Written before any
ladder result was read. Run files: L{D}_{seed}_t{tag}.json (history_world's JSON), .law.json (the checkpoints),
.trace.npz (run_probe.py's traces); CV_D16_P{48|96}_{seed}.json; C64d_{seed}_t{tag}.json and C64f_{seed}.json when
they exist.

VALIDITY at a checkpoint: slots in use <= 120 of 128, nulls (max of shuffled and frozen targets) <= 0.35, contexts and
fillers >= 0.95. Invalid checkpoints are reported and left out of every fit.
THE FIT (11.214): acc(D, P) = 1/4 + (A - 1/4) / (1 + 2^(-k (log2 P - c - beta log2(D/16)))), (A, k, c, beta) shared,
weighted least squares on cell means (weight = n / between-run variance, the variance floored at 0.03^2), on the
domain D in {16, 24, 32}; intervals from a paired bootstrap over (seed, tag) units (2,000 resamples).
P*(D; a) = 2^(c - (1/k) log2((A - a)/(a - 1/4))) (D/16)^beta.
H-STRUCT: chi^2/dof <= 2; with free per-depth shifts c_D the shifts rise with D and the per-doubling shifts 16->24 and
24->32 differ by <= 0.5; with free per-depth asymptotes |A_32 - A_16| <= 0.06.
H-EXP: the same fit on the rows' learned fraction u gives beta_rows; |beta_acc - beta_rows| <= 0.25.
H-LINK1: storage (the context home's band-4 or band-5 bell above the read floor at the evaluation's target onsets)
  >= 0.80 in every cell (last checkpoint). H-LINK2: x_read / (eta s^2 / 7) in [0.85, 1.10] in every cell.
H-LINK3: sigma_m <= sqrt(J_min / 3) + 0.05 at the last checkpoint. H-LINK4: at onsets with a plateau step >= 1/4
  (the best right-class home's gain above every wrong home's), the winner is a right-class home >= 0.98 of the time,
  and the share of onsets whose top gain is a right-class home predicts the right-class winner share within +-0.04.
H-LINK5: q (a right-class winner answers right) at matched bins of answer writes differs across depths by <= 0.06.
  Plus: accuracy regressed on u and log2 D has a depth coefficient within +-0.06 per doubling.
CV: mean over the 4 pairs of (separate run - the ladder's checkpoint at the same P, D16, tag 0) within +-0.07.
RETRODICTION: d1201's FCXP0K R128 D64 at 96 per combination (seeds 105-108; mean 0.563) inside the fit's 90%
  interval at (64, 96).
P_c = P*(64; 0.80) rounded up to a multiple of 8, with the 90% prediction interval for C64d's mean (bootstrap of the
  curve at (64, P_c) plus the between-run variance over 6 runs). Committed in DESIGN before C64d launches.
REPORTED (amended before any ladder result, after the Lean review of DepthLaw.lean): per depth, the readings' right-home
  asymptote a_R (the held-out LMS mean's own-class match at the largest k) and b_R (other classes), the organism's
  right- and wrong-home mean matches m_R and m_W, the wrong homes per target onset n_W, q, and DepthLaw.depth_law's
  accuracy bound at those measured constants against the measured accuracy.
--amend-1215 (DESIGN 11.215, amended under its own clause from 11.214's full judge, before any 11.215 ladder
  checkpoint was read; the lines as written are still printed, unchanged):
  THE DESIGNATED RIGHT HOME. Per (target, context), the right-class home with the highest mean match on the
  checkpoint's even evaluation rows; every statistic below is scored on the odd rows. m_R* = its mean match; m_W* =
  the mean of the wrong-class homes' own mean matches; u* = (m_R* - m_W*) / 2.
  H-EXP (amended): the same fit on u* gives beta_rows*; |beta_acc - beta_rows*| <= 0.25.
  H-STRUCT (amended): chi^2/dof <= 2; freeing the per-depth shifts c_D lowers the weighted chi^2 by at most 2.71
  (chi^2 with 1 dof at 90%); |A_32 - A_16| <= 0.06.
  REPORTED: per depth, m_R*, p_R* (its match below 3/10), p_W* (some wrong-class home above 3/20), the right-class
  winner share, q, DepthLaw.depth_law's bound at the designated home, and the composition q (1 - p_R* - p_W*).
usage: python3 judge_1214.py RUNS_DIR [--retro D1201_RUNS_DIR] [--amend-1215]"""
import glob
import json
import math
import os
import sys
from collections import Counter, defaultdict

import numpy as np
from scipy.optimize import least_squares

ETA = 0.5
K_CONTEXTS = 8
DOMAIN = (16, 24, 32)
KGRID = np.array([0, 4, 8, 16, 32, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2304, 3072, 4608, 6144, 12288,
                  24576, 49152], float)
GAIN = dict(theta=0.15, w=0.15, n=0.85, up=0.40, g=0.40)
NBOOT = 2000


def gain_bar(m):
    lift = np.clip((m - GAIN["theta"]) / GAIN["w"], 0.0, 1.0)
    drop = np.clip((-m - GAIN["theta"]) / GAIN["w"], 0.0, 1.0)
    return GAIN["n"] + (1 + GAIN["up"] - GAIN["n"]) * lift - (GAIN["n"] - (1 - GAIN["g"])) * drop


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    ok = (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
          and ck["eval"].get("filler", 1.0) >= 0.95)
    return ok, nl


def curve(params, D, P, floor=0.25):
    A, k, c, beta = params
    return floor + (A - floor) / (1.0 + 2.0 ** (-k * (np.log2(P) - c - beta * np.log2(D / 16.0))))


def pstar(params, D, a):
    A, k, c, beta = params
    if A <= a:
        return float("inf")
    return float(2.0 ** (c - (1.0 / k) * math.log2((A - a) / (a - 0.25))) * (D / 16.0) ** beta)


def fit_cells(cells, value="acc", free=None):
    floor = 0.25 if value == "acc" else 0.0
    """cells: {(D, P): [values over units]}. free None: shared (A, k, c, beta); "shift": per-depth c_D (no beta);
    "asym": per-depth A_D. Returns (params, chi2, dof)."""
    keys = sorted(k for k, v in cells.items() if k[0] in DOMAIN and len(v) >= 2)
    if len(keys) < 5:
        return None, float("nan"), 0
    y = np.array([np.mean(cells[k]) for k in keys])
    w = np.array([len(cells[k]) / max(np.var(cells[k], ddof=1), 0.03 ** 2) for k in keys])
    Ds = np.array([k[0] for k in keys], float)
    Ps = np.array([k[1] for k in keys], float)
    depths = sorted(set(int(d) for d in Ds))
    if free is None:
        x0, lo, hi = [0.9, 2.0, 6.5, 0.5], [floor + 0.05, 0.2, 2.0, -3.0], [1.0, 20.0, 12.0, 4.0]

        def model(p):
            return curve(p, Ds, Ps, floor)
    elif free == "shift":
        x0 = [0.9, 2.0] + [6.5] * len(depths)
        lo, hi = [0.3, 0.2] + [2.0] * len(depths), [1.0, 20.0] + [12.0] * len(depths)

        def model(p):
            cD = np.array([p[2 + depths.index(int(d))] for d in Ds])
            return floor + (p[0] - floor) / (1.0 + 2.0 ** (-p[1] * (np.log2(Ps) - cD)))
    else:
        x0 = [2.0, 6.5, 0.5] + [0.9] * len(depths)
        lo, hi = [0.2, 2.0, -3.0] + [0.3] * len(depths), [20.0, 12.0, 4.0] + [1.0] * len(depths)

        def model(p):
            AD = np.array([p[3 + depths.index(int(d))] for d in Ds])
            return floor + (AD - floor) / (1.0 + 2.0 ** (-p[0] * (np.log2(Ps) - p[1] - p[2] * np.log2(Ds / 16.0))))
    res = least_squares(lambda p: np.sqrt(w) * (model(p) - y), x0, bounds=(lo, hi))
    chi2 = float(np.sum(w * (model(res.x) - y) ** 2))
    dof = max(1, len(keys) - len(x0))
    return res.x, chi2, dof


def power_split(X, ctx):
    """The between-context power share of unit readings X (rows) labelled ctx: (between, total)."""
    mu = X.mean(axis=0)
    tot = float(np.mean(np.sum(X ** 2, axis=1)))
    between = 0.0
    for c in np.unique(ctx):
        between += np.mean(ctx == c) * float(np.sum((X[ctx == c].mean(axis=0) - mu) ** 2))
    return between / tot if tot > 0 else float("nan")


def lms_model(X, ctx, tgt, rng, splits=10):
    """C_model(k) (held-out contrast of the LMS mean of one class row, eta = 1/2) and J_min (held-out ridge MSE)."""
    Cs, Js, owns, oths = [], [], [], []
    for t in np.unique(tgt):
        Xt, ct = X[tgt == t], ctx[tgt == t]
        if len(ct) < 8:
            continue
        for _ in range(splits):
            perm = rng.permutation(len(ct))
            a, b = perm[: len(ct) // 2], perm[len(ct) // 2:]
            U, S, Vt = np.linalg.svd(Xt[a], full_matrices=False)
            lam = S ** 2 / len(a)
            keep = lam > 1e-12
            lam, Vt = lam[keep], Vt[keep]
            Pb = Xt[b] @ Vt.T
            for k in range(4):
                ytr = np.where(ct[a] % 4 == k, 1.0, -1.0)
                own = ct[b] % 4 == k
                if own.all() or not own.any():
                    continue
                pp = (Vt @ (Xt[a].T @ ytr)) / len(a)
                row = []
                for kk in KGRID:
                    g = (1.0 - (1.0 - ETA * lam) ** kk) / lam
                    m = Pb @ (g * pp)
                    row.append(float(m[own].mean() - m[~own].mean()))
                Cs.append(row)
                g = (1.0 - (1.0 - ETA * lam) ** KGRID[-1]) / lam
                mk = Pb @ (g * pp)
                owns.append(float(mk[own].mean()))
                oths.append(float(mk[~own].mean()))
                m = Pb @ (pp / (lam + 1e-3 * lam.mean()))
                Js.append(float(np.mean((np.where(own, 1.0, -1.0) - m) ** 2)))
    return np.mean(np.array(Cs), axis=0), float(np.mean(Js)), float(np.mean(owns)), float(np.mean(oths))


def k_half(Cm):
    target = Cm[-1] / 2.0
    for i in range(1, len(KGRID)):
        if Cm[i] >= target:
            x0, x1 = math.log(max(KGRID[i - 1], 1.0)), math.log(KGRID[i])
            f = (target - Cm[i - 1]) / (Cm[i] - Cm[i - 1]) if Cm[i] > Cm[i - 1] else 1.0
            return float(math.exp(x0 + f * (x1 - x0)))
    return float("inf")


def designated(M, ctx, tgt, win, okv, fam, cls):
    """--amend-1215's designated right home at one checkpoint (see the docstring): split half, even rows designate,
    odd rows score. Returns u_star and the REPORTED inputs (nan when nothing is designated)."""
    nan = float("nan")
    des_s = defaultdict(lambda: defaultdict(list))
    for i in range(0, len(ctx), 2):
        t, c = int(tgt[i]), int(ctx[i])
        for h in fam.get(t, ()):
            if (t, h) in cls and cls[(t, h)] == c % 4:
                des_s[(t, c)][h].append(M[i, h])
    des = {k: max(v, key=lambda h: np.mean(v[h])) for k, v in des_s.items() if v}
    dm, below, anyw, rcw, qv, res = [], [], [], [], [], defaultdict(list)
    for i in range(1, len(ctx), 2):
        t, c = int(tgt[i]), int(ctx[i])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        if not homes or (t, c) not in des:
            continue
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        h0 = des[(t, c)]
        dm.append(M[i, h0])
        below.append(M[i, h0] < 0.3)
        anyw.append(any(M[i, h] > 0.15 for h in wrong))
        for h in homes:
            res[(t, h, cls[(t, h)] == c % 4)].append(M[i, h])
        w_right = int(win[i]) in right
        rcw.append(w_right)
        if w_right:
            qv.append(int(okv[i]))
    wmeans = {(t, h): float(np.mean(v)) for (t, h, isr), v in res.items() if not isr and len(v) >= 3}
    if not dm or not wmeans:
        return dict(u_star=nan, m_R_star=nan, m_W_star=nan, p_R_star=nan, p_W_star=nan, rc_win_star=nan,
                    q_star=nan, bound_star=nan, comp_star=nan)
    resid = [x - np.mean(v) for v in res.values() if len(v) >= 3 for x in v]
    sg = float(np.std(resid)) if resid else nan
    mR, mW = float(np.mean(dm)), float(np.mean(list(wmeans.values())))
    q = float(np.mean(qv)) if qv else nan
    pR, pW = float(np.mean(below)), float(np.mean(anyw))
    bound = 0.0
    if math.isfinite(sg) and sg > 0 and mR >= 0.3 and math.isfinite(q):
        uw = []
        for i in range(1, len(ctx), 2):
            t, c = int(tgt[i]), int(ctx[i])
            homes = [h for h in fam.get(t, ()) if (t, h) in cls]
            if not homes or (t, c) not in des:
                continue
            uw.append(sum(math.exp(-(0.15 - wmeans[(t, h)]) ** 2 / (2 * sg * sg)) if wmeans.get((t, h), 1.0) <= 0.15
                          else 1.0 for h in homes if cls[(t, h)] != c % 4))
        bound = max(0.0, q * (1 - math.exp(-(mR - 0.3) ** 2 / (2 * sg * sg)) - float(np.mean(uw)) - 1e-3))
    return dict(u_star=(mR - mW) / 2.0, m_R_star=mR, m_W_star=mW, p_R_star=pR, p_W_star=pW,
                rc_win_star=float(np.mean(rcw)), q_star=q, bound_star=bound,
                comp_star=q * (1 - pR - pW) if math.isfinite(q) else nan)


def links(run, rng):
    """Per checkpoint of one run: u, x_read ratio, s2, J_min, sigma_m, storage, plateau race, q by answer writes."""
    js, law = json.load(open(run)), json.load(open(run + ".law.json"))
    d = np.load(run + ".trace.npz")
    depth, P_max = int(law["depth"]), int(law["per_combo"])
    R = int(js["extra"].get("registers", 128))
    pres = d["pres"]                                   # (trial, pos, cue, winner, 1)
    tg = pres[pres[:, 1] == depth]                     # every training target: (trial, depth, cue, winner, 1)
    curve_ok = np.asarray(js["train_curve"], int)      # every training target's outcome
    ctx_of = pres[pres[:, 1] == 0]                     # every training context presentation
    ctx_cue = dict(zip(ctx_of[:, 0].tolist(), ctx_of[:, 2].tolist()))
    out = []
    for ck in law["checkpoints"]:
        P = int(ck["P"])
        if f"ck{P}_rows" not in d.files:
            continue
        n = 16 * P                                       # training trials up to this checkpoint
        sel = tg[:, 0] < n
        t_tr, h_tr = tg[sel, 2], tg[sel, 3]
        ok_tr = curve_ok[tg[sel, 0]]
        c_tr = np.array([ctx_cue[int(x)] for x in tg[sel, 0]])
        fam = {int(t): {int(h) for h, cnt in Counter(h_tr[t_tr == t].tolist()).items() if cnt >= 2}
               for t in np.unique(t_tr)}
        cls = {}
        for part in (tg[sel, 0] >= n // 2, np.ones(sel.sum(), bool)):
            ans = defaultdict(Counter)
            for t, h, c, okk in zip(t_tr[part], h_tr[part], c_tr[part], ok_tr[part]):
                if okk:
                    ans[(int(t), int(h))][int(c) % 4] += 1
            for key, v in ans.items():
                cls.setdefault(key, v.most_common(1)[0][0])
        n_ans = Counter((int(t), int(h)) for t, h, okk in zip(t_tr, h_tr, ok_tr) if okk)
        rows = d[f"ck{P}_rows"].astype(int)              # (context, target, context home, winner, action, ok)
        M = d[f"ck{P}_match"].astype(float)
        X = d[f"ck{P}_reading"].astype(float)
        ctx, tgt, chome, win, okv = rows[:, 0], rows[:, 1], rows[:, 2], rows[:, 3], rows[:, 5]
        own_v, oth_v, res = [], [], defaultdict(list)
        step_hits, step_n, top_right, win_right = 0, 0, 0, 0
        q_bins = defaultdict(list)
        nW, q_all = [], []
        for i in range(len(rows)):
            t, c = int(tgt[i]), int(ctx[i])
            homes = [h for h in fam.get(t, ()) if (t, h) in cls]
            if not homes:
                continue
            right = [h for h in homes if cls[(t, h)] == c % 4]
            wrong = [h for h in homes if cls[(t, h)] != c % 4]
            nW.append(len(wrong))
            for h in homes:
                (own_v if cls[(t, h)] == c % 4 else oth_v).append(M[i, h])
                res[(t, h, cls[(t, h)] == c % 4)].append(M[i, h])
            g = gain_bar(M[i])
            if right:
                top = max(homes, key=lambda h: g[h])
                top_right += int(top in right)
                w_right = int(win[i]) in right
                win_right += int(w_right)
                if wrong and max(g[h] for h in right) - max(g[h] for h in wrong) >= 0.25 - 1e-9:
                    step_n += 1
                    step_hits += int(w_right)
                if w_right:
                    q_bins[int(n_ans.get((t, int(win[i])), 0))].append(int(okv[i]))
                    q_all.append(int(okv[i]))
        C_org = float(np.mean(own_v) - np.mean(oth_v)) if own_v and oth_v else float("nan")
        resid = [x - np.mean(v) for v in res.values() if len(v) >= 3 for x in v]
        sigma_m = float(np.std(resid)) if resid else float("nan")
        Cm, J, a_R, b_R = lms_model(X, ctx, tgt, rng)
        s2 = power_split(X, ctx)
        kh = k_half(Cm)
        x_read = math.log(2.0) / kh if kh > 0 and math.isfinite(kh) else float("nan")
        ratio = x_read / (ETA * s2 / (K_CONTEXTS - 1)) if s2 > 0 else float("nan")
        # storage: the context home's band-4 or band-5 bell above the read floor (nonzero in the reading)
        stor = []
        for i in range(len(rows)):
            hcx = int(chome[i])
            if X.shape[1] >= 6 * R and 0 <= hcx < R:
                stor.append(int(X[i, 4 * R + hcx] != 0.0 or X[i, 5 * R + hcx] != 0.0))
        nrows = max(1, sum(1 for i in range(len(rows)) if fam.get(int(tgt[i]))))
        dz = designated(M, ctx, tgt, win, okv, fam, cls)
        out.append(dict(P=P, u=C_org / Cm[-1] if Cm[-1] > 0 else float("nan"), C_org=C_org, C_inf=float(Cm[-1]), **dz,
                        x_read=x_read, ratio=ratio, s2=s2, J_min=J, sigma_m=sigma_m,
                        sigma_pred=math.sqrt(J / 3.0), storage=float(np.mean(stor)) if stor else float("nan"),
                        step_n=step_n, step_win=step_hits / step_n if step_n else float("nan"),
                        top_right=top_right / nrows, win_right=win_right / nrows,
                        q_bins={k: (float(np.mean(v)), len(v)) for k, v in q_bins.items()},
                        a_R=a_R, b_R=b_R, m_R=float(np.mean(own_v)) if own_v else float("nan"),
                        m_W=float(np.mean(oth_v)) if oth_v else float("nan"),
                        n_W=float(np.mean(nW)) if nW else float("nan"),
                        q=float(np.mean(q_all)) if q_all else float("nan")))
    return out


def unit_of(name):
    parts = os.path.basename(name).replace(".json", "").split("_")      # L{D}_{seed}_t{tag}
    return int(parts[0][1:]), int(parts[1]), int(parts[2][1:])


def main(argv):
    runs_dir = argv[0]
    retro_dir = argv[argv.index("--retro") + 1] if "--retro" in argv else None
    amend = "--amend-1215" in argv
    files = sorted(f for f in glob.glob(os.path.join(runs_dir, "L*_*_t*.json")) if not f.endswith(".law.json"))
    cells, ucells, units_by = defaultdict(list), defaultdict(list), defaultdict(dict)
    out = ["11.214: the depth law's ladder"]
    rng = np.random.default_rng(1214)
    link_rows = []
    for f in files:
        if not os.path.exists(f + ".law.json"):
            continue
        D, s, t = unit_of(f)
        law = json.load(open(f + ".law.json"))
        lk = {r["P"]: r for r in links(f, rng)} if os.path.exists(f + ".trace.npz") else {}
        line = []
        for ck in law["checkpoints"]:
            P = int(ck["P"])
            ok, nl = valid(ck)
            a = ck["eval"]["target"]
            line.append(f"P{P} {a:.3f}{'' if ok else ' INVALID(slots %d, nulls %.2f)' % (ck['in_use'], nl)}")
            if ok:
                cells[(D, P)].append(a)
                units_by[(s, t)][(D, P)] = a
                if P in lk and math.isfinite(lk[P]["u"]):
                    ucells[(D, P)].append(lk[P]["u"])
                    link_rows.append(dict(D=D, s=s, t=t, P=P, acc=a, **{k: v for k, v in lk[P].items() if k != "P"}))
        out.append(f"L{D} seed {s} tag {t}: " + ", ".join(line))
    out.append("cells (D, P): mean accuracy over runs (n): " + "; ".join(
        f"({D},{P}) {np.mean(v):.3f} ({len(v)})" for (D, P), v in sorted(cells.items())))
    params, chi2, dof = fit_cells(cells)
    if params is None:
        out.append("THE FIT: not yet (fewer than 5 domain cells with 2 or more runs)")
        print("\n".join(out))
        return
    out.append(f"THE FIT: A {params[0]:.3f}, k {params[1]:.2f}, c {params[2]:.2f}, beta {params[3]:.3f}; "
               f"chi2/dof {chi2 / dof:.2f} ({dof} dof)")
    # bootstrap over (seed, tag) units
    units = sorted(units_by)
    boots = []
    brng = np.random.default_rng(12140)
    for _ in range(NBOOT):
        pick = [units[i] for i in brng.integers(len(units), size=len(units))]
        bc = defaultdict(list)
        for u in pick:
            for key, a in units_by[u].items():
                bc[key].append(a)
        p, _, _ = fit_cells(bc)
        if p is not None:
            boots.append(p)
    boots = np.array(boots)
    lo, hi = np.percentile(boots[:, 3], [5, 95]) if len(boots) else (float("nan"), float("nan"))
    out.append(f"  beta 90% interval [{lo:.3f}, {hi:.3f}] ({len(boots)} resamples)")
    for D in (16, 24, 32, 64, 128):
        ps = [pstar(p, D, 0.80) for p in boots]
        out.append(f"  P*({D}; 0.80) = {pstar(params, D, 0.80):.0f} [{np.percentile(ps, 5):.0f}, "
                   f"{np.percentile(ps, 95):.0f}]")
    # H-STRUCT
    ps_, chs, ds = fit_cells(cells, free="shift")
    pa_, cha, da = fit_cells(cells, free="asym")
    s16, s24, s32 = ps_[2], ps_[3], ps_[4]
    per1, per2 = (s24 - s16) / math.log2(24 / 16), (s32 - s24) / math.log2(32 / 24)
    mono = s16 <= s24 <= s32
    aa = abs(pa_[3 + 2] - pa_[3 + 0])
    hs = chi2 / dof <= 2.0 and mono and abs(per1 - per2) <= 0.5 and aa <= 0.06
    out.append(f"H-STRUCT: chi2/dof {chi2 / dof:.2f}; shifts c16 {s16:.2f} c24 {s24:.2f} c32 {s32:.2f} "
               f"(monotone {mono}; per doubling {per1:.2f} and {per2:.2f}); |A32 - A16| {aa:.3f}: "
               f"{'HOLDS' if hs else 'FAILS'}")
    # H-EXP
    pu, chu, du = fit_cells(ucells, value="u")
    if pu is not None:
        out.append(f"H-EXP: beta_acc {params[3]:.3f}, beta_rows {pu[3]:.3f}: "
                   f"{'HOLDS' if abs(params[3] - pu[3]) <= 0.25 else 'FAILS'}")
    if amend:
        dchi = chi2 - chs
        hs2 = chi2 / dof <= 2.0 and dchi <= 2.71 and aa <= 0.06
        out.append(f"H-STRUCT (11.215 amended): chi2/dof {chi2 / dof:.2f}; freeing the shifts lowers chi2 by "
                   f"{dchi:.2f} (line 2.71); |A32 - A16| {aa:.3f}: {'HOLDS' if hs2 else 'FAILS'}")
        uc2 = defaultdict(list)
        for r in link_rows:
            if math.isfinite(r.get("u_star", float("nan"))):
                uc2[(r["D"], r["P"])].append(r["u_star"])
        pu2, chu2, du2 = fit_cells(uc2, value="u")
        if pu2 is not None:
            out.append(f"H-EXP (11.215 amended, the designated right home): beta_acc {params[3]:.3f}, beta_rows* "
                       f"{pu2[3]:.3f} (u* fit: A {pu2[0]:.3f}, chi2/dof {chu2 / du2:.2f}): "
                       f"{'HOLDS' if abs(params[3] - pu2[3]) <= 0.25 else 'FAILS'}")
        else:
            out.append("H-EXP (11.215 amended): not yet (too few u* cells)")
    # links, at each run's last valid checkpoint and over all checkpoints
    if link_rows:
        last = {}
        for r in link_rows:
            key = (r["D"], r["s"], r["t"])
            if key not in last or r["P"] > last[key]["P"]:
                last[key] = r
        byD = defaultdict(list)
        for r in last.values():
            byD[r["D"]].append(r)
        l1 = all(np.mean([r["storage"] for r in v]) >= 0.80 for v in byD.values())
        l2 = all(0.85 <= np.mean([r["ratio"] for r in v]) <= 1.10 for v in byD.values())
        l3 = all(np.mean([r["sigma_m"] for r in v]) <= np.mean([r["sigma_pred"] for r in v]) + 0.05 for v in byD.values())
        sw = [r for r in link_rows if r["step_n"] > 0]
        stepw = (sum(r["step_win"] * r["step_n"] for r in sw) / sum(r["step_n"] for r in sw)) if sw else float("nan")
        gap = float(np.mean([abs(r["top_right"] - r["win_right"]) for r in link_rows]))
        l4 = stepw >= 0.98 and gap <= 0.04
        qd = defaultdict(lambda: defaultdict(list))
        for r in link_rows:
            for nb, (qv, cnt) in r["q_bins"].items():
                b = int(min(6, math.floor(math.log2(max(1, int(nb)))))) if int(nb) > 0 else 0
                qd[b][r["D"]].extend([qv] * cnt)
        qspread = [max(np.mean(v) for v in dd.values()) - min(np.mean(v) for v in dd.values())
                   for dd in qd.values() if len(dd) >= 2 and all(len(v) >= 20 for v in dd.values())]
        l5 = (max(qspread) <= 0.06) if qspread else False
        A = np.array([[1.0, r["u"], math.log2(r["D"])] for r in link_rows])
        coef = np.linalg.lstsq(A, np.array([r["acc"] for r in link_rows]), rcond=None)[0]
        out.append("links by depth (last valid checkpoint, mean over runs): " + "; ".join(
            f"D{D}: storage {np.mean([r['storage'] for r in v]):.2f}, x_read ratio {np.mean([r['ratio'] for r in v]):.2f}, "
            f"s2 {np.mean([r['s2'] for r in v]):.3f}, sigma_m {np.mean([r['sigma_m'] for r in v]):.2f} vs "
            f"{np.mean([r['sigma_pred'] for r in v]):.2f}, u {np.mean([r['u'] for r in v]):.2f}"
            for D, v in sorted(byD.items())))
        def lean_bound(r):
            # DepthLaw.depth_law at the measured constants: q (1 - exp(-(m_R - 3/10)^2/(2 s^2))
            #   - n_W exp(-(3/20 - m_W)^2/(2 s^2)) - n_W Phi(-fairRatio)), the race term < 1e-3 as built;
            # in its regime (m_R >= 3/10, m_W <= 3/20), else no bound (0)
            sg, mR, mW, nw, q = r["sigma_m"], r["m_R"], r["m_W"], r["n_W"], r["q"]
            if not all(math.isfinite(v) for v in (sg, mR, mW, nw, q)) or sg <= 0 or mR < 0.3 or mW > 0.15:
                return 0.0
            return max(0.0, q * (1 - math.exp(-(mR - 0.3) ** 2 / (2 * sg ** 2))
                                 - nw * math.exp(-(0.15 - mW) ** 2 / (2 * sg ** 2)) - 1e-3))
        out.append("certificate inputs by depth (last valid checkpoint, mean over runs; REPORTED, 11.214's amendment "
                   "after the Lean review): " + "; ".join(
            f"D{D}: a_R {np.mean([r['a_R'] for r in v]):+.2f} (b_R {np.mean([r['b_R'] for r in v]):+.2f}), "
            f"m_R {np.mean([r['m_R'] for r in v]):+.2f}, m_W {np.mean([r['m_W'] for r in v]):+.2f}, "
            f"n_W {np.mean([r['n_W'] for r in v]):.1f}, q {np.mean([r['q'] for r in v]):.2f}, "
            f"Lean bound {np.mean([lean_bound(r) for r in v]):.3f} vs measured {np.mean([r['acc'] for r in v]):.3f}"
            for D, v in sorted(byD.items())))
        out.append(f"H-LINK1 {'HOLDS' if l1 else 'FAILS'}; H-LINK2 {'HOLDS' if l2 else 'FAILS'}; H-LINK3 "
                   f"{'HOLDS' if l3 else 'FAILS'}; H-LINK4 (step win {stepw:.3f}, |top - winner| {gap:.3f}) "
                   f"{'HOLDS' if l4 else 'FAILS'}; H-LINK5 (q spread {max(qspread) if qspread else float('nan'):.3f}) "
                   f"{'HOLDS' if l5 else 'FAILS'}; acc on u: {coef[0]:+.3f} {coef[1]:+.3f} u {coef[2]:+.3f} log2 D "
                   f"({'within' if abs(coef[2]) <= 0.06 else 'OUTSIDE'} +-0.06)")
        if amend:
            def mn(v, k):
                x = [r[k] for r in v if math.isfinite(r.get(k, float("nan")))]
                return float(np.mean(x)) if x else float("nan")
            out.append("REPORTED (11.215 amended), the designated right home by depth (last valid checkpoint, mean over "
                       "runs): " + "; ".join(
                           f"D{D}: m_R* {mn(v, 'm_R_star'):+.2f}, m_W* {mn(v, 'm_W_star'):+.2f}, p_R* "
                           f"{mn(v, 'p_R_star'):.3f}, p_W* {mn(v, 'p_W_star'):.3f}, right-class winners "
                           f"{mn(v, 'rc_win_star'):.3f}, q {mn(v, 'q_star'):.3f}, Lean bound {mn(v, 'bound_star'):.3f}, "
                           f"composition {mn(v, 'comp_star'):.3f} vs measured {mn(v, 'acc'):.3f}"
                           for D, v in sorted(byD.items())))
    # CV
    diffs = []
    for s in (105, 106):
        for P in (48, 96):
            f = os.path.join(runs_dir, f"CV_D16_P{P}_{s}.json")
            g = os.path.join(runs_dir, f"L16_{s}_t0.json.law.json")
            if os.path.exists(f) and os.path.exists(g):
                sep = json.load(open(f))["eval"]["target"]
                ckp = [c for c in json.load(open(g))["checkpoints"] if int(c["P"]) == P]
                if ckp:
                    diffs.append(sep - ckp[0]["eval"]["target"])
    if diffs:
        out.append(f"CV: {len(diffs)} pairs, differences {', '.join(f'{x:+.3f}' for x in diffs)}, mean "
                   f"{np.mean(diffs):+.3f}: {'HOLDS' if len(diffs) == 4 and abs(np.mean(diffs)) <= 0.07 else 'not complete' if len(diffs) < 4 else 'FAILS'}")
    # retrodiction and P_c
    if retro_dir:
        rv = [json.load(open(os.path.join(retro_dir, f"FCXP0K_R128_D64_{s}.json")))["eval"]["target"]
              for s in (105, 106, 107, 108) if os.path.exists(os.path.join(retro_dir, f"FCXP0K_R128_D64_{s}.json"))]
        cv_ = [curve(p, 64.0, 96.0) for p in boots]
        lo_, hi_ = np.percentile(cv_, [5, 95])
        sd_run = float(np.sqrt(np.mean([np.var(v, ddof=1) for v in cells.values() if len(v) >= 2])))
        half = 1.645 * math.sqrt(((hi_ - lo_) / 3.29) ** 2 + sd_run ** 2 / max(1, len(rv)))
        mid = curve(params, 64.0, 96.0)
        out.append(f"RETRODICTION (64, 96): observed mean {np.mean(rv):.3f} over {len(rv)}; predicted {mid:.3f} "
                   f"[{mid - half:.3f}, {mid + half:.3f}]: {'HOLDS' if abs(np.mean(rv) - mid) <= half else 'FAILS'}")
    pc = pstar(params, 64.0, 0.80)
    if math.isfinite(pc):
        pcr = int(8 * math.ceil(pc / 8.0))
        cv_ = [curve(p, 64.0, float(pcr)) for p in boots]
        lo_, hi_ = np.percentile(cv_, [5, 95])
        sd_run = float(np.sqrt(np.mean([np.var(v, ddof=1) for v in cells.values() if len(v) >= 2])))
        mid = curve(params, 64.0, float(pcr))
        half = 1.645 * math.sqrt(((hi_ - lo_) / 3.29) ** 2 + sd_run ** 2 / 6.0)
        out.append(f"P_c = {pcr} per combination (P*(64; 0.80) {pc:.1f}); C64d's mean predicted {mid:.3f}, 90% "
                   f"prediction interval [{mid - half:.3f}, {mid + half:.3f}] (run sd {sd_run:.3f})")
    else:
        out.append("P_c: the fitted asymptote does not reach 0.80 (no finite P*)")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
