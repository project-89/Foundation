"""11.218 THE SHAPE PROBE (DESIGN 11.218): where a trained organism's memories sit, and how many dimensions they use.
Development, no line. PASSIVE: no dynamics are run. It reads one saved physics-gate organism (d1215/runs_pg:
PG_K32_SEED.final.pkl), its evaluation trace (PG_K32_SEED.json.trace.npz) and its JSON, and writes OUT_JSON. It prints
no measured value (shape_report.py reads the JSON), so it can be exercised before the expectations are recorded.

The four spaces:
  S1 KEYS      body.C[hidden unit, sensory]: what a cue excites. Per home (register): alignment of its key with every
               cue code, the share of the key inside the span of the 34 cue codes, the key Gram's spectrum, and the
               class test (same-class against different-class context keys, with a label-permutation null).
  S2 ANSWERS   body.C[mouth, hidden unit]: what a lit home says. Alignment with the 4 action codes, the share inside
               their span, the Gram's spectrum.
  S3 ROWS      body.ctx_w[home, bell]: what a home listens for in the slow bank. Where the row's weight lives (band;
               whose bells), the stored (own, sibling, stranger) weights, the row Gram's spectrum.
  S4 MATCH     the trace's match vectors at the 1,536 evaluation target onsets (32 contexts x 2 targets x 24 repeats):
               per target, the context-mean match over the target's family. The (winner, sibling, stranger) triple,
               the class share eta^2 against the winners' lookup-table reference, the spectrum by split halves
               (dimension at a scale), distances between contexts, and the two targets' tilings compared.
  S5 GROWTH    the training trace: slots in use and the effective number of homes per cue, by window.
  Also: the keys of the same slots AT BIRTH (filing.birth_couplings: the couplings the body was made with), each
  home's ONE-BOND SHARE (the top singular direction's share of its key block and of its answer block: 1 when the
  home's 64 bonds to a layer act as one bond), the in-register bond, the class SIMPLEX in match space (split-half
  squared distances between the four class centroids, per home of the two classes), and whether the match depends
  on the coming target (split-half correlations between the 64 conditions' match vectors).

Definitions shared with the physics gate (studies/d1215_k32/race_k32.py, unchanged): a target's FAMILY is the slots
that won at least two of its training target presentations; a home's CLASS is the context class (context mod 4) it
most often answered right in training (second half first, else the whole). A (class, target) UNIT is the family's
homes of that class. The WINNER of a (context, target) is the home that won most of its 24 evaluation onsets.

usage: python3 shape_probe.py SNAPSHOT_STUDIES RUNS_DIR SEED OUT_JSON"""
import json
import math
import os
import pickle
import sys
from collections import Counter, defaultdict

import numpy as np

BAR = 0.15
SCALES = (0.1, 0.03, 0.01, 0.003)
PERMS = 10000


def gain_bar(m):
    lift = np.clip((m - 0.15) / 0.15, 0.0, 1.0)
    drop = np.clip((-m - 0.15) / 0.15, 0.0, 1.0)
    return 0.85 + 0.55 * lift - 0.25 * drop


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, set)):
        return [clean(v) for v in x]
    if isinstance(x, np.ndarray):
        return clean(x.tolist())
    if isinstance(x, (np.floating, float)):
        return None if not math.isfinite(float(x)) else float(x)
    if isinstance(x, (np.integer, np.bool_)):
        return int(x)
    return x


def spectrum(ev, top=40):
    """Summary of a nonnegative spectrum: participation ratio, counts for 90% and 99% of the trace, counts above
    relative scales, and the leading fractions."""
    ev = np.sort(np.clip(np.asarray(ev, float), 0.0, None))[::-1]
    tot = float(ev.sum())
    if tot <= 0.0:
        return {"trace": 0.0}
    frac = ev / tot
    cum = np.cumsum(frac)
    return {"trace": tot, "pr": float(tot * tot / np.sum(ev * ev)),
            "n90": int(np.searchsorted(cum, 0.90) + 1), "n99": int(np.searchsorted(cum, 0.99) + 1),
            "n_above": {str(s): int(np.sum(frac > s)) for s in SCALES}, "fractions": frac[:top]}


def cv_spectrum(A, B, top=40):
    """Split-half spectrum of a centred data matrix (rows = conditions): the eigenvalues of the symmetrised cross
    product A^T B. Repeat noise is independent between the halves, so it does not add to the eigenvalues; a direction
    carried by noise alone lands near zero, of either sign."""
    S = 0.5 * (A.T @ B + B.T @ A)
    ev = np.sort(np.linalg.eigvalsh(S))[::-1]
    pos = float(ev[ev > 0].sum())
    floor = float(-ev.min()) if ev.min() < 0 else 0.0
    out = {"positive_trace": pos, "most_negative": float(ev.min()), "n_above_noise": int(np.sum(ev > 1.5 * floor)),
           "fractions": (ev[:top] / pos) if pos > 0 else ev[:top]}
    if pos > 0:
        out["n_above"] = {str(s): int(np.sum(ev / pos > s)) for s in SCALES}
        p = np.clip(ev, 0.0, None)
        out["pr"] = float(p.sum() ** 2 / np.sum(p * p))
    return out


def class_share(Mc, classes):
    """eta^2 of class for centred context vectors Mc (rows = contexts): SS between classes / SS between contexts."""
    tot = float(np.sum(Mc * Mc))
    ss = 0.0
    for j in np.unique(classes):
        idx = classes == j
        mean = Mc[idx].mean(axis=0)
        ss += float(idx.sum() * np.sum(mean * mean))
    return ss / tot if tot > 0 else float("nan")


def class_share_cv(A, B, classes):
    tot = float(np.sum(A * B))
    ss = 0.0
    for j in np.unique(classes):
        idx = classes == j
        ss += float(idx.sum() * np.sum(A[idx].mean(axis=0) * B[idx].mean(axis=0)))
    return ss / tot if tot > 0 else float("nan")


def rand_index(a, b):
    """Adjusted Rand index of two partitions given as label arrays."""
    a, b = np.asarray(a), np.asarray(b)
    n = len(a)
    if n < 2:
        return float("nan")
    ua, ia = np.unique(a, return_inverse=True)
    ub, ib = np.unique(b, return_inverse=True)
    T = np.zeros((len(ua), len(ub)), int)
    np.add.at(T, (ia, ib), 1)
    comb = lambda x: x * (x - 1) / 2.0
    s = comb(T).sum()
    sa, sb = comb(T.sum(axis=1)).sum(), comb(T.sum(axis=0)).sum()
    exp = sa * sb / comb(n)
    den = 0.5 * (sa + sb) - exp
    return float((s - exp) / den) if den != 0 else float("nan")


def train_labels(pres, R, n_cues):
    pres = pres.astype(int)
    n_trials = int(pres[:, 0].max()) + 1
    p0, p1 = pres[pres[:, 1] == 0], pres[pres[:, 1] == 1]
    ctx = np.full(n_trials, -1)
    ctx[p0[:, 0]] = p0[:, 2]
    targets = sorted(int(t) for t in np.unique(p1[:, 2]))
    fam = {t: sorted(int(h) for h, n in Counter(p1[p1[:, 2] == t, 3].tolist()).items() if n >= 2 and h >= 0)
           for t in targets}
    cls = {}
    for part in (p1[:, 0] >= n_trials // 2, np.ones(len(p1), bool)):
        ans = defaultdict(Counter)
        for x in p1[part]:
            if x[4] and x[3] >= 0:
                ans[(int(x[2]), int(x[3]))][int(ctx[x[0]]) % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    ok = pres[:, 3] >= 0
    wins = np.zeros((R, n_cues), int)
    np.add.at(wins, (pres[ok, 3], pres[ok, 2]), 1)
    late = ok & (pres[:, 0] >= n_trials // 2)
    wins_late = np.zeros((R, n_cues), int)
    np.add.at(wins_late, (pres[late, 3], pres[late, 2]), 1)
    return n_trials, ctx, targets, fam, cls, wins, wins_late


def keys_space(body, world, in_use, label, contexts, targets, main_home, fam, rng, birth_C=None):
    first, R, W = body.first_hidden, body.registers, body.width
    per = (body.n_units - first) // R
    K = body.C[first:, :W].reshape(R, per, W)                       # [register, unit, sensory]
    X = np.exp(1j * np.asarray(world.cue_codes, float))             # (cues, W)
    n_cues = X.shape[0]
    nrm = np.linalg.norm(K, axis=2)
    safe = np.where(nrm > 0, nrm, 1.0)
    align = (np.abs(np.einsum("rus,qs->ruq", K, X)) / (safe[..., None] * math.sqrt(W))).mean(axis=1)   # (R, cues)
    basis = np.linalg.svd(X.conj(), full_matrices=False)[2]         # orthonormal rows spanning the matched keys
    inside = (np.abs(np.einsum("rus,qs->ruq", K, basis.conj())) ** 2).sum(axis=2) / (safe ** 2)
    inside = inside.mean(axis=1)
    homes = np.flatnonzero(in_use)
    own, other, top_is_label = [], [], []
    for s in homes:
        q = label[s]
        if q < 0:
            continue
        own.append(align[s, q])
        other.append(np.delete(align[s], q).mean())
        top_is_label.append(int(np.argmax(align[s]) == q))
    U = K[homes].reshape(len(homes) * per, W)
    U = U / np.maximum(np.linalg.norm(U, axis=1, keepdims=True), 1e-12)
    gram = np.linalg.eigvalsh(U @ U.conj().T)

    def home_overlap(a, b):
        ka, kb = K[a] / safe[a][:, None], K[b] / safe[b][:, None]
        return float(np.abs(ka @ kb.conj().T).mean())

    # the class test over the 32 contexts' main homes
    C = len(contexts)
    ov = np.zeros((C, C))
    code_ov = np.abs(X[:C] @ X[:C].conj().T) / W
    for i in range(C):
        for j in range(C):
            if i != j and main_home[i] >= 0 and main_home[j] >= 0:
                ov[i, j] = home_overlap(main_home[i], main_home[j])
    classes = np.arange(C) % 4
    valid = np.array([h >= 0 for h in main_home])
    off = ~np.eye(C, dtype=bool) & valid[:, None] & valid[None, :] & (np.asarray(main_home)[:, None] != np.asarray(main_home)[None, :])

    def gap(cl, mat):
        same = (cl[:, None] == cl[None, :]) & off
        diff = (cl[:, None] != cl[None, :]) & off
        return float(mat[same].mean() - mat[diff].mean()), float(mat[same].mean()), float(mat[diff].mean())

    g, same_m, diff_m = gap(classes, ov)
    null = np.array([gap(rng.permutation(classes), ov)[0] for _ in range(PERMS)])
    gc, same_c, diff_c = gap(classes, code_ov)
    iu = np.triu(off, 1)
    fam_ov = {}
    for t in targets:
        f = fam[t]
        vals = [home_overlap(a, b) for i, a in enumerate(f) for b in f[i + 1:]]
        fam_ov[t] = {"n": len(f), "mean": float(np.mean(vals)) if vals else None,
                     "min": float(np.min(vals)) if vals else None}
    cross = [home_overlap(a, b) for a in fam[targets[0]] for b in fam[targets[1]] if a != b] if len(targets) > 1 else []
    sv = np.linalg.svd(K[homes], compute_uv=False) ** 2             # each home's key block (units x sensory)
    one = sv[:, 0] / np.maximum(sv.sum(axis=1), 1e-30)
    birth = None
    if birth_C is not None:
        K0 = np.asarray(birth_C)[first:, :W].reshape(R, per, W)
        n0 = np.linalg.norm(K0, axis=2)
        s0 = np.where(n0 > 0, n0, 1.0)
        al0 = (np.abs(np.einsum("rus,qs->ruq", K0, X)) / (s0[..., None] * math.sqrt(W))).mean(axis=1)
        U0 = K0[homes].reshape(len(homes) * per, W)
        U0 = U0 / np.maximum(np.linalg.norm(U0, axis=1, keepdims=True), 1e-12)
        sv0 = np.linalg.svd(K0[homes], compute_uv=False) ** 2
        moved = np.abs(np.einsum("rus,rus->ru", K[homes] / safe[homes][..., None], (K0[homes] / s0[homes][..., None]).conj()))
        birth = {"own_cue_alignment_mean": float(np.mean([al0[s, label[s]] for s in homes if label[s] >= 0])),
                 "gram": spectrum(np.linalg.eigvalsh(U0 @ U0.conj().T)),
                 "one_bond_share_mean": float((sv0[:, 0] / np.maximum(sv0.sum(axis=1), 1e-30)).mean()),
                 "overlap_of_trained_key_with_birth_key_mean": float(moved.mean()),
                 "unchanged_since_birth_not_in_use_share": (float(np.mean(np.all(np.isclose(K[~in_use], K0[~in_use]), axis=(1, 2))))
                                                            if (~in_use).any() else None)}
    return {"per_unit": per, "in_use": int(len(homes)), "labelled": int(len(own)),
            "one_bond_share": {"mean": float(one.mean()), "min": float(one.min())}, "at_birth": birth,
            "own_cue_alignment": {"mean": float(np.mean(own)), "min": float(np.min(own)),
                                  "quartiles": np.percentile(own, [25, 50, 75])},
            "other_cue_alignment_mean": float(np.mean(other)), "random_level": math.sqrt(math.pi) / 2 / math.sqrt(W),
            "top_cue_is_label_share": float(np.mean(top_is_label)),
            "share_inside_cue_span": {"mean": float(inside[homes].mean()), "min": float(inside[homes].min()),
                                      "random_level": n_cues / W},
            "key_norm_in_use": {"mean": float(nrm[homes].mean()), "min": float(nrm[homes].min()),
                                "max": float(nrm[homes].max())},
            "key_norm_not_in_use_mean": float(nrm[~in_use].mean()) if (~in_use).any() else None,
            "gram": spectrum(gram), "cues_with_a_home": int(len({int(label[s]) for s in homes if label[s] >= 0})),
            "class_test": {"same_minus_different": g, "same": same_m, "different": diff_m,
                           "null_sd": float(null.std()), "p_two_sided": float(np.mean(np.abs(null) >= abs(g))),
                           "codes_same": same_c, "codes_different": diff_c,
                           "corr_key_overlap_with_code_overlap": float(np.corrcoef(ov[iu], code_ov[iu])[0, 1])},
            "family_key_overlap": fam_ov, "cross_family_key_overlap_mean": float(np.mean(cross)) if cross else None}


def answers_space(body, org, world, in_use, label, cls, contexts, targets):
    first, R, W = body.first_hidden, body.registers, body.width
    per = (body.n_units - first) // R
    mouth = np.asarray(org._mouth_units)
    A = body.C[mouth, first:].reshape(len(mouth), R, per)           # [mouth, register, unit]
    codes = np.exp(1j * np.asarray(org.action_codes, float)) / math.sqrt(W)
    col = np.linalg.norm(A, axis=0)                                 # (R, per)
    safe = np.where(col > 0, col, 1.0)
    proj = np.einsum("am,mru->aru", codes.conj(), A) / safe         # (actions, R, per), complex
    al = np.abs(proj)
    basis = np.linalg.svd(codes, full_matrices=False)[2]
    inside = (np.abs(np.einsum("am,mru->aru", basis.conj(), A)) ** 2).sum(axis=0) / (safe ** 2)
    homes = np.flatnonzero(in_use)
    strong = [s for s in homes if col[s].max() > 0.1 * col[homes].max()]
    best, second, second_signed, agrees, ins = [], [], [], [], []
    for s in strong:
        a = al[:, s, :].mean(axis=1)
        order = np.argsort(a)[::-1]
        best.append(a[order[0]])
        second.append(a[order[1]])
        ref = proj[order[0], s, :]                                   # the best action's component fixes the phase
        other = proj[order[1], s, :]
        second_signed.append(float(np.mean(np.real(other * np.conj(ref)) / np.maximum(np.abs(ref), 1e-12))))
        ins.append(inside[s].mean())
        q = label[s]
        want = None
        if 0 <= q < len(contexts):
            want = int(world.rule[q])
        elif q in targets and (q, int(s)) in cls:
            c0 = next(c for c in contexts if c % 4 == cls[(q, int(s))])
            want = int(world.context_rule[(c0, q)])
        if want is not None:
            agrees.append(int(order[0] == want))
    U = A[:, strong, :].reshape(W, len(strong) * per).T
    U = U / np.maximum(np.linalg.norm(U, axis=1, keepdims=True), 1e-12)
    gram = np.linalg.eigvalsh(U @ U.conj().T)
    sp = spectrum(gram)
    sp["top4_share"] = float(np.sum(sp["fractions"][:4]))
    sv = np.linalg.svd(np.transpose(A[:, strong, :], (1, 2, 0)), compute_uv=False) ** 2      # (home, units x mouth)
    one = sv[:, 0] / np.maximum(sv.sum(axis=1), 1e-30)
    H = body.C[first:, first:]
    inreg = np.array([np.abs(H[r * per:(r + 1) * per, r * per:(r + 1) * per][~np.eye(per, dtype=bool)]).mean()
                      for r in range(R)]) if per > 1 else np.zeros(R)
    act = np.array([int(np.argmax(al[:, s, :].mean(axis=1))) for s in strong])
    return {"homes_with_an_answer": int(len(strong)), "of_in_use": int(len(homes)),
            "one_bond_share": {"mean": float(one.mean()), "min": float(one.min())},
            "in_register_bond": {"in_use_mean": float(inreg[homes].mean()), "in_use_max": float(inreg[homes].max()),
                                 "not_in_use_max": float(inreg[~in_use].max()) if (~in_use).any() else None},
            "homes_per_best_action": [int(np.sum(act == a)) for a in range(codes.shape[0])],
            "column_norm": {"max": float(col[homes].max()), "median_of_answering": float(np.median(col[strong].max(axis=1)))},
            "best_action_alignment": {"mean": float(np.mean(best)), "min": float(np.min(best))},
            "second_action_alignment_mean": float(np.mean(second)),
            "second_action_signed_mean": float(np.mean(second_signed)),
            "second_action_negative_share": float(np.mean(np.array(second_signed) < 0)),
            "random_level": math.sqrt(math.pi) / 2 / math.sqrt(W),
            "share_inside_action_span": {"mean": float(np.mean(ins)), "min": float(np.min(ins)), "random_level": 4 / W},
            "best_action_is_the_rule_share": float(np.mean(agrees)) if agrees else None, "gram": sp}


def eval_tables(rows, M, targets, contexts, fam, cls):
    """Per target: family, context-mean match (whole and split halves), winners, win shares."""
    rows = rows.astype(int)
    out = {}
    for t in targets:
        f = [h for h in fam[t] if (t, h) in cls]
        idx = {c: np.flatnonzero((rows[:, 0] == c) & (rows[:, 1] == t)) for c in contexts}
        Mt = np.array([M[idx[c]][:, f].mean(axis=0) for c in contexts])
        MA = np.array([M[idx[c][0::2]][:, f].mean(axis=0) for c in contexts])
        MB = np.array([M[idx[c][1::2]][:, f].mean(axis=0) for c in contexts])
        sd = np.array([M[idx[c]][:, f].std(axis=0, ddof=1) for c in contexts])
        win, share = [], []
        for c in contexts:
            cnt = Counter(rows[idx[c], 3].tolist())
            w, n = cnt.most_common(1)[0]
            win.append(int(w))
            share.append(n / len(idx[c]))
        out[t] = {"family": f, "M": Mt, "MA": MA, "MB": MB, "sd": sd, "winner": np.array(win),
                  "win_share": np.array(share), "idx": idx}
    return out


def match_space(rows, M, tables, targets, contexts, cls, in_use, rng):
    classes = np.array([c % 4 for c in contexts])
    res = {}
    for t in targets:
        tb = tables[t]
        f, Mt, MA, MB, win = tb["family"], tb["M"], tb["MA"], tb["MB"], tb["winner"]
        col = {h: i for i, h in enumerate(f)}
        hcls = np.array([cls[(t, h)] for h in f])
        trip = defaultdict(list)                                   # by unit-size bin
        pair_sib, pair_oth = [], []
        gains = defaultdict(list)
        for ci, c in enumerate(contexts):
            w = int(win[ci])
            unit = [h for h in f if cls[(t, h)] == c % 4]
            sib = [h for h in unit if h != w]
            oth = [h for h in f if cls[(t, h)] != c % 4]
            size = len(unit)
            b = "1" if size <= 1 else "2-3" if size <= 3 else "4" if size == 4 else "5+"
            rec = {"win": Mt[ci, col[w]] if w in col else float("nan"),
                   "sib_mean": float(np.mean([Mt[ci, col[h]] for h in sib])) if sib else float("nan"),
                   "sib_max": float(np.max([Mt[ci, col[h]] for h in sib])) if sib else float("nan"),
                   "oth_mean": float(np.mean([Mt[ci, col[h]] for h in oth])) if oth else float("nan"),
                   "oth_max": float(np.max([Mt[ci, col[h]] for h in oth])) if oth else float("nan"),
                   "winner_in_family": int(w in col), "winner_right_class": int(w in col and cls[(t, w)] == c % 4)}
            for k, v in rec.items():
                trip[b].append((k, v))
                trip["all"].append((k, v))
            pair_sib += [Mt[ci, col[h]] for h in sib]
            pair_oth += [Mt[ci, col[h]] for h in oth]
            on = tb["idx"][c]
            G = gain_bar(M[on][:, f])
            gw = G[:, col[w]] if w in col else np.full(len(on), np.nan)
            gs = G[:, [col[h] for h in sib]].max(axis=1) if sib else np.full(len(on), np.nan)
            go = G[:, [col[h] for h in oth]].max(axis=1) if oth else np.full(len(on), np.nan)
            for k, v in (("win", gw), ("sib_best", gs), ("oth_best", go)):
                gains[b].append((k, float(np.nanmean(v)) if np.isfinite(v).any() else float("nan")))
                gains["all"].append((k, float(np.nanmean(v)) if np.isfinite(v).any() else float("nan")))

        def fold(lst):
            d = defaultdict(list)
            for k, v in lst:
                d[k].append(v)
            o = {k: float(np.nanmean(v)) if np.isfinite(v).any() else None for k, v in d.items()}
            o["n_contexts"] = len(next(iter(d.values()))) if d else 0
            return o

        triple = {b: fold(v) for b, v in trip.items()}
        for b, o in triple.items():
            if o.get("win") and o.get("sib_mean") is not None:
                o["sibling_lift"] = o["sib_mean"] / o["win"]
            if o.get("win") and o.get("oth_mean") is not None:
                o["stranger_drop"] = o["oth_mean"] / o["win"]
        ps, po = np.array(pair_sib), np.array(pair_oth)
        shares = {"sibling_pairs": int(len(ps)), "stranger_pairs": int(len(po)),
                  "sibling_at_least_0.15": float(np.mean(ps >= 0.15)) if len(ps) else None,
                  "sibling_at_least_0.30": float(np.mean(ps >= 0.30)) if len(ps) else None,
                  "sibling_at_most_-0.15": float(np.mean(ps <= -0.15)) if len(ps) else None,
                  "stranger_at_most_-0.15": float(np.mean(po <= -0.15)) if len(po) else None,
                  "stranger_at_most_-0.30": float(np.mean(po <= -0.30)) if len(po) else None,
                  "stranger_neutral": float(np.mean(np.abs(po) < 0.15)) if len(po) else None,
                  "stranger_at_least_0.15": float(np.mean(po >= 0.15)) if len(po) else None}
        # the shape: class share, spectrum, distances
        ctr = lambda X: X - X.mean(axis=0, keepdims=True)
        Mc, Ac, Bc = ctr(Mt), ctr(MA), ctr(MB)
        I = np.zeros_like(Mt)
        for ci, w in enumerate(win):
            if int(w) in col:
                I[ci, col[int(w)]] = 1.0
        Ic = ctr(I)
        serving = sorted({int(w) for w in win})
        sizes = sorted(Counter(win.tolist()).values(), reverse=True)
        D2 = np.zeros((len(contexts), len(contexts)))
        for i in range(len(contexts)):
            dA, dB = MA[i] - MA, MB[i] - MB
            D2[i] = np.sum(dA * dB, axis=1)
        same_home = win[:, None] == win[None, :]
        same_class = classes[:, None] == classes[None, :]
        off = ~np.eye(len(contexts), dtype=bool)
        d_same_home = D2[same_home & off]
        d_sib = D2[same_class & ~same_home]
        d_diff = D2[~same_class]
        # the family's class structure in match space through the columns: mean match of each home on its own
        # class's contexts against other classes' contexts
        own_cls = np.array([Mt[classes == hcls[i], i].mean() for i in range(len(f))])
        oth_cls = np.array([Mt[classes != hcls[i], i].mean() for i in range(len(f))])
        cA = np.array([MA[classes == j].mean(axis=0) for j in range(4)])
        cB = np.array([MB[classes == j].mean(axis=0) for j in range(4)])
        n_unit = np.array([int(np.sum(hcls == j)) for j in range(4)])
        s_unit = np.array([len({int(w) for w in win[classes == j]}) for j in range(4)])
        d2c, npair, spair = [], [], []
        for i in range(4):
            for j in range(i + 1, 4):
                d2c.append(float(np.sum((cA[i] - cA[j]) * (cB[i] - cB[j]))))
                npair.append(int(n_unit[i] + n_unit[j]))
                spair.append(int(s_unit[i] + s_unit[j]))
        per_home = np.array(d2c) / np.maximum(np.array(npair), 1)
        simplex = {"unit_sizes": n_unit, "serving_homes_by_class": s_unit, "centroid_d2": d2c, "n_i_plus_n_j": npair,
                   "d2_per_home": per_home, "d2_per_home_mean": float(per_home.mean()),
                   "d2_per_home_cv": float(per_home.std() / per_home.mean()) if per_home.mean() != 0 else None,
                   "within_class_d2_mean": float(D2[same_class & off].mean())}
        res[t] = {"family_size": len(f), "serving_homes": len(serving), "contexts_per_serving_home": sizes,
                  "simplex": simplex,
                  "win_share_mean": float(tb["win_share"].mean()), "win_share_min": float(tb["win_share"].min()),
                  "repeat_sd_mean": float(tb["sd"].mean()), "triple": triple, "gains": {b: fold(v) for b, v in gains.items()},
                  "shares": shares,
                  "class_share": {"measured": class_share(Mc, classes), "split_half": class_share_cv(Ac, Bc, classes),
                                  "winners_reference": class_share(Ic, classes), "home_per_context": 3 / 31, "home_per_class": 1.0},
                  "spectrum": spectrum(np.linalg.svd(Mc, compute_uv=False) ** 2),
                  "spectrum_split_half": cv_spectrum(Ac, Bc),
                  "spectrum_winners_reference": spectrum(np.linalg.svd(Ic, compute_uv=False) ** 2),
                  "distance": {"same_home": float(d_same_home.mean()) if len(d_same_home) else None,
                               "same_class_other_home": float(d_sib.mean()) if len(d_sib) else None,
                               "different_class": float(d_diff.mean()),
                               "pairs": [int(len(d_same_home)), int(len(d_sib)), int(len(d_diff))]},
                  "home_mean_match_on_own_class": float(own_cls.mean()),
                  "home_mean_match_on_other_classes": float(oth_cls.mean())}
    # the two targets' tilings of the contexts, within class
    if len(targets) == 2:
        w0, w1 = tables[targets[0]]["winner"], tables[targets[1]]["winner"]
        ari = [rand_index(w0[classes == j], w1[classes == j]) for j in range(4)]
        null = []
        for _ in range(2000):
            a = []
            for j in range(4):
                idx = np.flatnonzero(classes == j)
                a.append(rand_index(w0[idx], w1[rng.permutation(idx)]))
            null.append(np.nanmean(a))
        null = np.array(null)
        res["tilings"] = {"rand_index_within_class": ari, "mean": float(np.nanmean(ari)),
                          "null_mean": float(np.nanmean(null)), "null_sd": float(np.nanstd(null)),
                          "p_at_least": float(np.mean(null >= np.nanmean(ari)))}
    # the whole match space: 64 (context, target) conditions over every slot in use
    homes = np.flatnonzero(in_use)
    rows_i = rows.astype(int)
    cond = [(c, t) for t in targets for c in contexts]
    XA, XB, Xall = [], [], []
    for c, t in cond:
        on = np.flatnonzero((rows_i[:, 0] == c) & (rows_i[:, 1] == t))
        Xall.append(M[on][:, homes].mean(axis=0))
        XA.append(M[on[0::2]][:, homes].mean(axis=0))
        XB.append(M[on[1::2]][:, homes].mean(axis=0))
    Xall, XA, XB = np.array(Xall), np.array(XA), np.array(XB)
    ctr = lambda X: X - X.mean(axis=0, keepdims=True)
    A0, B0 = ctr(XA), ctr(XB)
    A0 = A0 / np.maximum(np.linalg.norm(A0, axis=1, keepdims=True), 1e-12)
    B0 = B0 / np.maximum(np.linalg.norm(B0, axis=1, keepdims=True), 1e-12)
    Cm = 0.5 * (A0 @ B0.T + B0 @ A0.T)                              # split-half correlation between conditions
    ci = np.array([c for c, _ in cond])
    ti = np.array([t for _, t in cond])
    eye = np.eye(len(cond), dtype=bool)
    same_c, same_t = ci[:, None] == ci[None, :], ti[:, None] == ti[None, :]
    same_k = (ci[:, None] % 4) == (ci[None, :] % 4)
    res["condition_correlation"] = {"same_condition": float(Cm[eye].mean()),
                                    "same_context_other_target": float(Cm[same_c & ~same_t].mean()),
                                    "same_class_other_context_same_target": float(Cm[same_k & ~same_c & same_t].mean()),
                                    "same_class_other_context_other_target": float(Cm[same_k & ~same_c & ~same_t].mean()),
                                    "different_class": float(Cm[~same_k].mean())}
    res["whole"] = {"conditions": len(cond), "coordinates": int(len(homes)),
                    "spectrum": spectrum(np.linalg.svd(ctr(Xall), compute_uv=False) ** 2),
                    "spectrum_split_half": cv_spectrum(ctr(XA), ctr(XB))}
    return res


def rows_space(body, sub, tables, targets, contexts, fam, cls, label, in_use, main_home):
    R = body.registers
    Wc = np.asarray(body.ctx_w, float)                              # (R, bells)
    slot = np.asarray(sub.bank_slot, int)
    rate = np.asarray(sub.bank_rate, float)
    bands = sorted(np.unique(rate).tolist(), reverse=True)          # fast first
    band_of = np.array([bands.index(r) for r in rate])
    own_zero = float(max((np.abs(Wc[m, slot == m]).max() for m in range(R) if (slot == m).any()), default=0.0))
    norm = np.linalg.norm(Wc, axis=1)
    kinds = {"context": [s for s in np.flatnonzero(in_use) if 0 <= label[s] < len(contexts)],
             "target": [s for s in np.flatnonzero(in_use) if label[s] in targets],
             "idle": [s for s in np.flatnonzero(in_use) if label[s] < 0], "not_in_use": list(np.flatnonzero(~in_use))}
    out = {"bands": bands, "own_bells_largest_weight": own_zero,
           "row_norm_by_kind": {k: (float(np.mean(norm[v])) if len(v) else None) for k, v in kinds.items()},
           "count_by_kind": {k: len(v) for k, v in kinds.items()}}
    main = np.array(main_home)
    classes = np.array([c % 4 for c in contexts])
    serving_rows, serving_meta = [], []
    per_target = {}
    for t in targets:
        tb = tables[t]
        win = tb["winner"]
        f = tb["family"]
        other_t = [u for u in targets if u != t]
        acc = defaultdict(list)
        band_energy = np.zeros(len(bands))
        src = defaultdict(float)
        for m in f:
            j = cls[(t, m)]
            served = [c for ci, c in enumerate(contexts) if int(win[ci]) == m]
            w = Wc[m]
            e = w * w
            tot = float(e.sum())
            if tot <= 0:
                continue
            for b in range(len(bands)):
                band_energy[b] += float(e[band_of == b].sum()) / tot
            # whose bells: by the source slot's label
            lab = label[slot]
            is_main = np.isin(slot, main[main >= 0])
            ctx_of_slot = {int(main[ci]): c for ci, c in enumerate(contexts) if main[ci] >= 0}
            rel = np.full(len(slot), "other", dtype=object)
            for i in range(len(slot)):
                s = int(slot[i])
                if not in_use[s]:
                    rel[i] = "not_in_use"
                elif s in ctx_of_slot:
                    c = ctx_of_slot[s]
                    rel[i] = "own" if c in served else ("sibling" if c % 4 == j else "stranger")
                elif 0 <= lab[i] < len(contexts):
                    rel[i] = "context_copy"
                elif lab[i] == t:
                    rel[i] = "same_target_family"
                elif lab[i] in other_t:
                    rel[i] = "other_target_family"
                else:
                    rel[i] = "idle"
            for k in np.unique(rel):
                src[k] += float(e[rel == k].sum()) / tot
            # the stored triple: summed weight over bands on each context's main-home bells
            prof = np.array([w[slot == main[ci]].sum() if main[ci] >= 0 else np.nan for ci in range(len(contexts))])
            prof_b = np.array([[w[(slot == main[ci]) & (band_of == b)].sum() if main[ci] >= 0 else np.nan
                                for ci in range(len(contexts))] for b in range(len(bands))])
            sv = np.array([c in served for c in contexts])
            sb = (classes == j) & ~sv
            st = classes != j
            key = "serving" if served else "not_serving"
            acc[key + "_own"].append(np.nanmean(prof[sv]) if sv.any() else np.nan)
            acc[key + "_sibling"].append(np.nanmean(prof[sb]) if sb.any() else np.nan)
            acc[key + "_stranger"].append(np.nanmean(prof[st]) if st.any() else np.nan)
            if served:
                acc["own_by_band"].append([np.nanmean(prof_b[b][sv]) for b in range(len(bands))])
                acc["stranger_by_band"].append([np.nanmean(prof_b[b][st]) for b in range(len(bands))])
                serving_rows.append(w / math.sqrt(tot))
                serving_meta.append((t, j, m, len(served)))
        n = max(1, sum(1 for m in f if float((Wc[m] ** 2).sum()) > 0))
        per_target[t] = {"family_rows": n, "energy_share_by_band": (band_energy / n),
                         "energy_share_by_source": {k: v / n for k, v in src.items()},
                         "stored_weight": {k: (float(np.nanmean(v)) if np.isfinite(np.array(v, float)).any() else None)
                                           for k, v in acc.items() if not k.endswith("by_band")},
                         "own_by_band": np.nanmean(np.array(acc["own_by_band"], float), axis=0) if acc["own_by_band"] else None,
                         "stranger_by_band": np.nanmean(np.array(acc["stranger_by_band"], float), axis=0) if acc["stranger_by_band"] else None}
    out["per_target"] = per_target
    if serving_rows:
        S = np.array(serving_rows)
        G = S @ S.T
        rel = defaultdict(list)
        for a in range(len(S)):
            for b in range(a + 1, len(S)):
                ta, ja = serving_meta[a][:2]
                tb_, jb = serving_meta[b][:2]
                k = ("same_unit" if (ta == tb_ and ja == jb) else "same_target_other_class" if ta == tb_
                     else "other_target_same_class" if ja == jb else "other_target_other_class")
                rel[k].append(G[a, b])
        out["serving_rows"] = {"n": len(S), "gram": spectrum(np.linalg.eigvalsh(G)),
                               "cosine_by_relation": {k: {"mean": float(np.mean(v)), "n": len(v)} for k, v in rel.items()}}
        for t in targets:
            sel = [i for i, mta in enumerate(serving_meta) if mta[0] == t]
            if len(sel) > 1:
                out["serving_rows"]["gram_target_" + str(t)] = spectrum(np.linalg.eigvalsh(G[np.ix_(sel, sel)]))
    return out


def growth(pres, targets, contexts, windows=16):
    pres = pres.astype(int)
    n_trials = int(pres[:, 0].max()) + 1
    edges = np.linspace(0, n_trials, windows + 1).astype(int)
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        p = pres[(pres[:, 0] >= a) & (pres[:, 0] < b)]
        rec = {"trials": [int(a), int(b)], "in_use_end": int(p[-1, 5]),
               "target_reward": float(p[p[:, 1] == 1, 4].mean()), "context_reward": float(p[p[:, 1] == 0, 4].mean())}
        for name, cues in (("target", targets), ("context", contexts)):
            neff, distinct = [], []
            for q in cues:
                w = p[(p[:, 2] == q) & (p[:, 3] >= 0), 3]
                if len(w) == 0:
                    continue
                cnt = np.array(list(Counter(w.tolist()).values()), float)
                pr = cnt / cnt.sum()
                neff.append(float(np.exp(-(pr * np.log(pr)).sum())))
                distinct.append(len(cnt))
            rec[name + "_effective_homes"] = float(np.mean(neff))
            rec[name + "_distinct_winners"] = float(np.mean(distinct))
        out.append(rec)
    return out


def main(argv):
    studies, runs, seed, out_path = argv[0], argv[1], int(argv[2]), argv[3]
    sys.path[:0] = [os.path.abspath(os.path.join(studies, "..", "..", "..")), os.path.join(studies, "d326_context_scale")]
    from lm_core.organism import gate  # noqa: F401  (the snapshot's modules, for the pickle)
    from lm_core.organism.worlds import make_context_world_k
    base = os.path.join(runs, f"PG_K32_{seed}")
    org = pickle.load(open(base + ".final.pkl", "rb"))
    js = json.load(open(base + ".json"))
    tr = np.load(base + ".json.trace.npz")
    pres, rows, M = tr["pres"], tr["rows"], tr["match"].astype(float)
    K, T = int(js["K"]), int(js["T"])
    world = make_context_world_k(seed, K, T, width=64)
    body, sub = org.body, org.substrate
    R = body.registers
    in_use = np.asarray(org.filing.in_use, bool)
    contexts, n_cues = list(range(K)), K + T
    rng = np.random.default_rng([20261110, 1218, seed])
    n_trials, ctx, targets, fam, cls, wins, wins_late = train_labels(pres, R, n_cues)
    label = np.where(wins.sum(axis=1) > 0, wins.argmax(axis=1), -1)             # the cue each slot mostly won on
    purity = np.where(wins.sum(axis=1) > 0, wins.max(axis=1) / np.maximum(wins.sum(axis=1), 1), np.nan)
    main_home = [int(wins_late[:, c].argmax()) if wins_late[:, c].sum() > 0 else -1 for c in contexts]
    eval_homes = {int(k): v for k, v in js["registers"].items()}
    tables = eval_tables(rows, M, targets, contexts, fam, cls)
    out = {"seed": seed, "K": K, "T": T, "registers": R, "in_use": int(in_use.sum()), "in_use_json": int(js["in_use"]),
           "memories_per_target_json": js["memories_per_target"], "trials": n_trials,
           "eval_onsets": int(len(rows)), "targets": targets,
           "labels": {"context_slots": int(np.sum(in_use & (label >= 0) & (label < K))),
                      "target_slots": int(np.sum(in_use & (label >= K))), "idle_slots": int(np.sum(in_use & (label < 0))),
                      "purity_mean_in_use": float(np.nanmean(purity[in_use])),
                      "purity_min_in_use": float(np.nanmin(purity[in_use])),
                      "main_home_is_an_eval_home_share": float(np.mean([main_home[c] in eval_homes.get(c, []) for c in contexts])),
                      "distinct_main_homes": int(len(set(main_home))),
                      "family_sizes": {t: len(fam[t]) for t in targets},
                      "family_with_class": {t: len(tables[t]["family"]) for t in targets},
                      "labelled_slots_not_in_use": int(np.sum(~in_use & (label >= 0)))},
           "keys": keys_space(body, world, in_use, label, contexts, targets, main_home, fam, rng,
                              birth_C=getattr(org.filing, "birth_couplings", None)),
           "answers": answers_space(body, org, world, in_use, label, cls, contexts, targets),
           "rows": rows_space(body, sub, tables, targets, contexts, fam, cls, label, in_use, main_home),
           "match": match_space(rows, M, tables, targets, contexts, cls, in_use, rng),
           "growth": growth(pres, targets, contexts)}
    with open(out_path, "w") as fh:
        json.dump(clean(out), fh, indent=1)
    print(f"shape_probe: seed {seed} written to {out_path} ({len(out)} sections; no value printed)")


if __name__ == "__main__":
    main(sys.argv[1:])
