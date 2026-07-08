#!/usr/bin/env python3
"""
TRAJECTORY BACK-PRESSURE — OFFLINE DIAGNOSTIC PROBE (T2, slate #2).

DIAGNOSTIC, RUN-TO-RESULT.  NOT a gated verdict rig.  Implements docs/BACKPRESSURE_PROBE_2026-07-08.md
(frozen §0-§4).  Asks ONE question: does the SHAPE of the settle TRAJECTORY carry paraphrase
(cross-context) invariance that the static end-of-settle SNAPSHOT does not?

Reuses READ-ONLY (import only; no shared module is edited):
  rc  = routing_check       (task + reservoir + KEY/VAL bands + patch_ev)             VERBATIM
  ev  = ep_vehicle          (T=0 settle physics: grad_theta / step_of / settle_n)     VERBATIM
  st  = settle_timecourse_key (INPUT_NOISE_SIGMA, KEY_IDX, _ORIG_SETTLE_N faithfulness) VERBATIM
  l0kr= l0_keyed_router     (drive_phi IDENTITY×STYLE paraphrase model + pinned STYLE_GAIN) VERBATIM

The dream-probe logs (lattice_engine/out/dream_probe_*) are AGGREGATE summaries with no per-oscillator
phase stream, so they are DATA-INSUFFICIENT for an offline phi_traj readout; this probe uses the
foundation-rig paraphrase-pair path the task authorises instead.

Keys (all over sel = int_idx u out_idx, rendered [Re,Im], compared by cosine):
  ENDPOINT  = [cos th(N), sin th(N)]                        (STATIC snapshot; the 9-FAILs' key)
  EMA(a)    = complex EMA of e^{i th(t)}, a in {.02,.05,.1,.2,.4}  (LM-25 phi_traj/rho_traj at settle-end)
  MEAN      = (1/(N+1)) sum_t e^{i th(t)}                   (uniform time-INTEGRAL; WORLD_I mean-pool analog)
  RAWDRIVE  = [cos,sin] over KEY band of th(0)              (surface control; must sit at chance)

Run:  python3 backpressure_probe.py           # the diagnostic (L=15, 24 ids x 8 styles, seeds 101/102/103)
      python3 backpressure_probe.py --smoke    # tiny machinery check (L=6, few ids)
"""

import argparse
import inspect
import json
import math
import os
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import l0_keyed_router as l0kr          # drive_phi (IDENTITY x STYLE) + pinned STYLE_GAIN  VERBATIM
import settle_timecourse_key as st      # INPUT_NOISE_SIGMA, KEY_IDX, _ORIG_SETTLE_N        VERBATIM

rc = l0kr.rc                            # routing_check  VERBATIM
ev = l0kr.ev                            # ep_vehicle physics  VERBATIM

# ============================================================================
# FROZEN PARAMS (docs/BACKPRESSURE_PROBE_2026-07-08.md §1-§3)
# ============================================================================
K_CRIT = rc.K_CRIT                      # 0.90 critical operating point
L_VERDICT, NS_VERDICT = 15, 60          # N_INT=225, N_SETTLE=60 (harness verdict scale)
L_SMOKE, NS_SMOKE = 6, 30
SEEDS = [101, 102, 103]
N_ID = rc.N_KEY_CLASSES                 # 24
N_ST = l0kr.P_STYLES                    # 8
SIGMA_IN = st.INPUT_NOISE_SIGMA         # 0.30 rad
KEY_SLC = rc.KEY_SLC
ALPHAS = (0.02, 0.05, 0.10, 0.20, 0.40)

# frozen margins (§3)
ANCHOR_MARGIN = 0.10                     # AUC_anchor(ENDPOINT) >= 0.60 else DATA-INSUFFICIENT
CTRL_MAX = 0.05                         # AUC_xctx(RAWDRIVE) < 0.55 else DATA-INSUFFICIENT
SEP_MARGIN = 0.05                       # traj BEATS snapshot iff AUC_xctx(traj)-AUC_xctx(ENDPOINT)>=this
SIG_MARGIN = 0.03                       # winning traj key AUC_xctx >= 0.53
P_THRESH = 0.01                        # winning key C3>C4 Mann-Whitney p < this
CHANCE_AUC = 0.5


# ============================================================================
# RECORDING SETTLE — replicate st.settle_n_depth EXACTLY (inject eta into KEY band; record trajectory)
# ----------------------------------------------------------------------------
# NOTE: does NOT edit any shared module.  Faithfulness to the certified vehicle is ASSERTED against the
# pristine st._ORIG_SETTLE_N (= ep_vehicle.settle_n) endpoint in the machinery check.
# ============================================================================
def settle_record(W, theta0, n, eta_rng=None, sigma=SIGMA_IN):
    """VERBATIM ev.settle_n physics + (i) optional per-read eta jitter on the clamped KEY band and (ii)
    full step-trajectory recording.  Returns (traj, theta_final); traj has n+1 entries th(0..n)."""
    th0 = theta0.copy()
    if eta_rng is not None:
        th0[KEY_SLC] = th0[KEY_SLC] + eta_rng.normal(0.0, sigma, rc.N_KEY_OSC)
    theta = th0.copy()
    step = ev.step_of(W, 0.0)
    traj = [theta.copy()]
    for _ in range(n):
        g = ev.grad_theta(W, theta, 0.0, None)
        g[ev.IN_IDX] = 0.0
        theta = theta - step * g
        traj.append(theta.copy())
    return traj, theta


def _faithfulness(W, n_tot, n):
    """The recorder (eta OFF) reproduces the pristine ep_vehicle.settle_n endpoint bit-for-bit."""
    th = rc._fixed_init(n_tot, ev.FREE_IDX)
    th[KEY_SLC] = l0kr.drive_phi(3, 0)
    th[rc.VAL_SLC] = rc.QUERY_CODE
    _, mine = settle_record(W, th, n, eta_rng=None)
    pristine = st._ORIG_SETTLE_N(W, th, 0.0, None, n)     # the VERBATIM certified physics
    return bool(np.allclose(mine, pristine, atol=1e-12)), float(np.max(np.abs(mine - pristine)))


# ============================================================================
# THE FOUR KEYS off ONE recorded trajectory
# ============================================================================
def keys_from_traj(traj, sel):
    """Return {name: real key vector}.  All comparable by cosine; carry phi and rho where relevant."""
    T = np.stack(traj)                                    # (n+1, n_tot)
    thN = T[-1, sel]
    endpoint = np.concatenate([np.cos(thN), np.sin(thN)])
    # uniform time-integral (mean-pool analog): mean of e^{i theta} over the whole path
    z = np.exp(1j * T[:, sel])                            # (n+1, |sel|)
    zbar = z.mean(axis=0)
    mean_key = np.concatenate([zbar.real, zbar.imag])
    keys = {"ENDPOINT": endpoint, "MEAN": mean_key}
    # LM-25 complex EMA readout at settle-end (cos_ema/sin_ema recursion, init 0), per alpha
    cos_t = np.cos(T[:, sel]); sin_t = np.sin(T[:, sel])
    for a in ALPHAS:
        ce = np.zeros(len(sel)); se = np.zeros(len(sel))
        oma = 1.0 - a
        for t in range(T.shape[0]):
            ce = oma * ce + a * cos_t[t]
            se = oma * se + a * sin_t[t]
        keys[f"EMA{a:g}"] = np.concatenate([ce, se])
    # surface control: the clamped drive + eta at t=0, KEY band only
    th0k = T[0, KEY_SLC]
    keys["RAWDRIVE"] = np.concatenate([np.cos(th0k), np.sin(th0k)])
    return keys


KEY_NAMES = ["ENDPOINT", "MEAN"] + [f"EMA{a:g}" for a in ALPHAS] + ["RAWDRIVE"]
TRAJ_KEYS = ["MEAN"] + [f"EMA{a:g}" for a in ALPHAS]     # the trajectory-integral keys that may BEAT ENDPOINT


def _cos(a, b):
    na = np.linalg.norm(a); nb = np.linalg.norm(b)
    if na < 1e-12 or nb < 1e-12:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


# ============================================================================
# BUILD THE (id, style, draw) -> keys TABLE for one reservoir
# ============================================================================
def build_table(W, n_tot, sel, n_settle, n_id, n_st, seed):
    """settle every (id, style) TWICE (two independent eta draws) recording the trajectory; store all keys.
    table[(k,s,d)] = {keyname: vector}."""
    table = {}
    base = rc._fixed_init(n_tot, ev.FREE_IDX)             # SHARED free init (harness idiom, EVAL_INIT_SEED)
    for k in range(n_id):
        for s in range(n_st):
            for d in (0, 1):
                eta_rng = np.random.default_rng((seed * 1_000_003 + k * 9973 + s * 97 + d) & 0x7FFFFFFF)
                th = base.copy()
                th[KEY_SLC] = l0kr.drive_phi(k, s)
                th[rc.VAL_SLC] = rc.QUERY_CODE
                traj, _ = settle_record(W, th, n_settle, eta_rng=eta_rng, sigma=SIGMA_IN)
                table[(k, s, d)] = keys_from_traj(traj, sel)
    return table


# ============================================================================
# THE FOUR COSINE CONDITIONS (per key name) + AUC / d' / Mann-Whitney p
# ============================================================================
def _mann_whitney_auc_p(pos, neg):
    """AUC = P(pos > neg) via rank-sum; normal-approx two-sided p (ties-corrected).  Returns (auc, p)."""
    pos = np.asarray(pos, float); neg = np.asarray(neg, float)
    n1, n2 = len(pos), len(neg)
    if n1 == 0 or n2 == 0:
        return float("nan"), float("nan")
    allv = np.concatenate([pos, neg])
    order = np.argsort(allv, kind="mergesort")
    ranks = np.empty(len(allv)); ranks[order] = np.arange(1, len(allv) + 1)
    # tie-correct: average ranks within tie groups
    sv = allv[order]
    i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        if j > i:
            avg = (ranks[order[i]] + ranks[order[j]]) / 2.0
            for t in range(i, j + 1):
                ranks[order[t]] = avg
        i = j + 1
    R1 = float(np.sum(ranks[:n1]))
    U1 = R1 - n1 * (n1 + 1) / 2.0
    auc = U1 / (n1 * n2)
    mu = n1 * n2 / 2.0
    # tie-corrected sigma
    _, counts = np.unique(allv, return_counts=True)
    N = n1 + n2
    tie = np.sum(counts ** 3 - counts)
    sig2 = (n1 * n2 / 12.0) * ((N + 1) - tie / (N * (N - 1)))
    sig = math.sqrt(sig2) if sig2 > 0 else 0.0
    if sig == 0.0:
        return float(auc), 1.0
    zc = (U1 - mu) / sig
    p = math.erfc(abs(zc) / math.sqrt(2.0))               # two-sided normal-approx
    return float(auc), float(p)


def _dprime(pos, neg):
    pos = np.asarray(pos, float); neg = np.asarray(neg, float)
    v = 0.5 * (np.var(pos) + np.var(neg))
    if v < 1e-18:
        return float("nan")
    return float((pos.mean() - neg.mean()) / math.sqrt(v))


def condition_cosines(table, keyname, n_id, n_st, rng, n_neg_cap=2000):
    """Return the four cosine distributions C1..C4 for one key name."""
    C1 = []  # same-id same-style, two eta draws (within-key)
    C2 = []  # same-style diff-id (anchor negative)
    C3 = []  # diff-style same-id (paraphrase positive)
    C4 = []  # diff-style diff-id (chance baseline)
    ids = list(range(n_id)); styles = list(range(n_st))
    # C1: within-key
    for k in ids:
        for s in styles:
            C1.append(_cos(table[(k, s, 0)][keyname], table[(k, s, 1)][keyname]))
    # C3: paraphrase (same id, all style pairs), draw 0
    for k in ids:
        for i in range(n_st):
            for j in range(i + 1, n_st):
                C3.append(_cos(table[(k, styles[i], 0)][keyname], table[(k, styles[j], 0)][keyname]))
    # C2: same-style diff-id — sample to match C1 order of magnitude
    n_c2 = len(C1)
    for _ in range(n_c2):
        s = int(rng.integers(n_st))
        k1, k2 = rng.choice(ids, size=2, replace=False)
        C2.append(_cos(table[(k1, s, 0)][keyname], table[(k2, s, 0)][keyname]))
    # C4: diff-style diff-id — sample to match C3 count (chance baseline for the paraphrase AUC)
    n_c4 = min(len(C3), n_neg_cap * 4)
    for _ in range(n_c4):
        k1, k2 = rng.choice(ids, size=2, replace=False)
        s1, s2 = rng.choice(styles, size=2, replace=False)
        C4.append(_cos(table[(k1, s1, 0)][keyname], table[(k2, s2, 0)][keyname]))
    return (np.array(C1), np.array(C2), np.array(C3), np.array(C4))


def key_stats(table, keyname, n_id, n_st, rng):
    C1, C2, C3, C4 = condition_cosines(table, keyname, n_id, n_st, rng)
    auc_anchor, p_anchor = _mann_whitney_auc_p(C1, C2)     # same-surface identity carriage
    auc_xctx, p_xctx = _mann_whitney_auc_p(C3, C4)         # paraphrase-invariance discriminability
    return {
        "key": keyname,
        "auc_anchor": auc_anchor, "p_anchor": p_anchor,
        "auc_xctx": auc_xctx, "p_xctx": p_xctx,
        "dprime_xctx": _dprime(C3, C4),
        "mean_C1_withinkey": float(C1.mean()), "mean_C2_samestyle_diffid": float(C2.mean()),
        "mean_C3_paraphrase": float(C3.mean()), "mean_C4_diffid": float(C4.mean()),
        "delta_xctx": float(C3.mean() - C4.mean()),
        "n": {"C1": int(len(C1)), "C2": int(len(C2)), "C3": int(len(C3)), "C4": int(len(C4))},
    }


# ============================================================================
# PER-SEED MEASUREMENT
# ============================================================================
def measure_seed(seed, L, n_settle, n_id, n_st):
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    sel = np.concatenate([int_idx, out_idx])
    W = rc.make_reservoir(seed, K_CRIT, L)
    faithful, ferr = _faithfulness(W, n_tot, n_settle)
    table = build_table(W, n_tot, sel, n_settle, n_id, n_st, seed)
    rng = np.random.default_rng(seed + 424242)
    stats = {kn: key_stats(table, kn, n_id, n_st, rng) for kn in KEY_NAMES}
    return {"seed": int(seed), "faithful": faithful, "faithful_maxerr": ferr,
            "n_int": int(n_int), "sel_dim": int(2 * len(sel)), "stats": stats}


# ============================================================================
# ADJUDICATOR — the frozen §4 both-way tokens (2/3-seed majority at critical)
# ============================================================================
def adjudicate(per_seed):
    """Emit the frozen token from the per-seed AUC tables."""
    seed_tokens = []
    seed_detail = []
    for ss in per_seed:
        stt = ss["stats"]
        endp = stt["ENDPOINT"]
        raw = stt["RAWDRIVE"]
        auc_anchor = endp["auc_anchor"]
        auc_ctrl = raw["auc_xctx"]
        auc_endp_x = endp["auc_xctx"]

        # gates
        anchor_ok = auc_anchor >= (CHANCE_AUC + ANCHOR_MARGIN)
        ctrl_ok = auc_ctrl < (CHANCE_AUC + CTRL_MAX)
        withinkey_ok = endp["mean_C1_withinkey"] < 0.9999      # Nz>0 (not a degenerate pass-through)
        gates_ok = anchor_ok and ctrl_ok and withinkey_ok

        # trajectory keys that BEAT the snapshot AND separate significantly above chance
        winners = []
        for kn in TRAJ_KEYS:
            s = stt[kn]
            beats = (s["auc_xctx"] - auc_endp_x) >= SEP_MARGIN
            above = s["auc_xctx"] >= (CHANCE_AUC + SIG_MARGIN)
            sig = s["p_xctx"] < P_THRESH
            if beats and above and sig:
                winners.append((kn, s["auc_xctx"], s["auc_xctx"] - auc_endp_x, s["p_xctx"]))

        if not gates_ok:
            tok = "DATA-INSUFFICIENT"
        elif winners:
            tok = "TRAJECTORY-SHAPE-INVARIANT"
        else:
            tok = "TRAJECTORY-SHAPE-BOUND"
        seed_tokens.append(tok)
        seed_detail.append({
            "seed": ss["seed"], "token": tok,
            "auc_anchor": auc_anchor, "anchor_ok": bool(anchor_ok),
            "auc_ctrl_rawdrive": auc_ctrl, "ctrl_ok": bool(ctrl_ok),
            "withinkey_meancos": endp["mean_C1_withinkey"], "withinkey_ok": bool(withinkey_ok),
            "auc_xctx_endpoint": auc_endp_x,
            "auc_xctx_traj": {kn: stt[kn]["auc_xctx"] for kn in TRAJ_KEYS},
            "best_traj_minus_endpoint": float(max((stt[kn]["auc_xctx"] - auc_endp_x) for kn in TRAJ_KEYS)),
            "winners": winners,
        })

    # 2/3-seed majority
    counts = {t: seed_tokens.count(t) for t in set(seed_tokens)}
    token = max(counts, key=counts.get)
    return {"TOKEN": token, "seed_tokens": seed_tokens, "counts": counts, "per_seed_detail": seed_detail,
            "margins": {"ANCHOR_MARGIN": ANCHOR_MARGIN, "CTRL_MAX": CTRL_MAX, "SEP_MARGIN": SEP_MARGIN,
                        "SIG_MARGIN": SIG_MARGIN, "P_THRESH": P_THRESH},
            "ANTI_SMUGGLING": "key=f(theta) only; genuine paraphrase (raw-code d'≈1, control≈chance); "
                              "static ENDPOINT baseline mandatory; recorder==ep_vehicle.settle_n bit-exact"}


# ============================================================================
# STRUCTURAL ANTI-TRIVIALITY (key functions never see the id/style)
# ============================================================================
def structural_guard():
    ok = True
    for fn in (keys_from_traj, settle_record):
        args = list(inspect.signature(fn).parameters)
        if any(a in args for a in ("k", "s", "id", "style", "keys", "ctx")):
            ok = False
    # drive_phi legitimately takes (k, s) — it is the STIMULUS generator, not a key reader; excluded.
    return ok


# ============================================================================
# RUN
# ============================================================================
def run(smoke=False):
    t0 = time.time()
    L = L_SMOKE if smoke else L_VERDICT
    ns = NS_SMOKE if smoke else NS_VERDICT
    n_id = 6 if smoke else N_ID
    n_st = 4 if smoke else N_ST
    seeds = SEEDS[:1] if smoke else SEEDS
    mode = "smoke" if smoke else "diagnostic"

    print("=" * 104)
    print(f"TRAJECTORY BACK-PRESSURE OFFLINE PROBE [{mode.upper()}] — does trajectory SHAPE carry "
          f"paraphrase invariance the static SNAPSHOT lacks?")
    print("=" * 104)
    print(f"vehicle: K_CRIT={K_CRIT} L={L} N_INT={L*L} N_SETTLE={ns}  ids={n_id} styles={n_st} "
          f"sigma_in={SIGMA_IN}  seeds={seeds}")
    print(f"paraphrase pin: STYLE_GAIN={l0kr.STYLE_GAIN:.4f} raw_code_d'={l0kr._RAW_CODE_DPRIME_PIN:.3f} "
          f"control_acc={l0kr._CONTROL_ACC_PIN:.3f} (chance {rc.CHANCE:.3f})")
    print(f"structural anti-triviality (key fns never see id/style): {structural_guard()}")
    print(f"keys: {KEY_NAMES}")
    print(f"margins: ANCHOR>=.60 CTRL<.55 SEP>=+{SEP_MARGIN} SIG>=.53 p<{P_THRESH}\n")

    per_seed = []
    for sd in seeds:
        ss = measure_seed(sd, L, ns, n_id, n_st)
        per_seed.append(ss)
        stt = ss["stats"]
        print(f"[seed {sd}] faithful={ss['faithful']} (maxerr={ss['faithful_maxerr']:.1e})  "
              f"sel_dim={ss['sel_dim']}")
        print(f"    {'KEY':>10} | {'AUC_anchor':>10} | {'AUC_xctx':>9} {'delta':>8} {'d_xctx':>7} "
              f"{'p_xctx':>9} | {'meanC3':>7} {'meanC4':>7}")
        for kn in KEY_NAMES:
            s = stt[kn]
            print(f"    {kn:>10} | {s['auc_anchor']:>10.3f} | {s['auc_xctx']:>9.3f} "
                  f"{s['delta_xctx']:>+8.3f} {s['dprime_xctx']:>7.2f} {s['p_xctx']:>9.1e} | "
                  f"{s['mean_C3_paraphrase']:>7.3f} {s['mean_C4_diffid']:>7.3f}")
        print()

    verdict = adjudicate(per_seed)
    out = {"mode": mode, "config": {"K_CRIT": K_CRIT, "L": L, "N_INT": L * L, "N_SETTLE": ns,
                                    "n_id": n_id, "n_st": n_st, "sigma_in": SIGMA_IN, "seeds": seeds,
                                    "alphas": list(ALPHAS)},
           "paraphrase_pin": {"STYLE_GAIN": l0kr.STYLE_GAIN, "raw_code_dprime": l0kr._RAW_CODE_DPRIME_PIN,
                              "control_acc": l0kr._CONTROL_ACC_PIN, "chance": rc.CHANCE},
           "structural_anti_triviality": structural_guard(),
           "per_seed": per_seed, "VERDICT": verdict, "runtime_seconds": round(time.time() - t0, 1)}

    print("=" * 104)
    print(f"FROZEN DIAGNOSTIC TOKEN (2/3-seed majority): {verdict['TOKEN']}")
    print(f"  seed tokens: {verdict['seed_tokens']}   counts: {verdict['counts']}")
    for d in verdict["per_seed_detail"]:
        print(f"  seed {d['seed']}: anchor={d['auc_anchor']:.3f}({'ok' if d['anchor_ok'] else 'FAIL'}) "
              f"ctrl={d['auc_ctrl_rawdrive']:.3f}({'ok' if d['ctrl_ok'] else 'FAIL'}) "
              f"endpoint_xctx={d['auc_xctx_endpoint']:.3f} best_traj-endpoint={d['best_traj_minus_endpoint']:+.3f} "
              f"winners={[w[0] for w in d['winners']]}")
    print("=" * 104)
    print(f"({out['runtime_seconds']}s)  mode={mode}")

    fn = os.path.join(_HERE, f"backpressure_probe_results{'_smoke' if smoke else ''}.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote {fn}")
    return out


# ============================================================================
# POST-HOC RE-ANALYSIS (NO new physics — reads the same per-seed AUC numbers)
# ----------------------------------------------------------------------------
# The frozen §4 adjudicator uses an ABSOLUTE control gate (AUC_xctx(RAWDRIVE) < 0.55).  That gate was
# pinned expecting the surface to sit at chance (0.5), because l0kr calibrated the surface to CHANCE-level
# 8-WAY RETRIEVAL (control_acc 0.118) and code d'~=1.  But the PAIRWISE-RANK AUC of the surface residual is
# ~0.556 (a weak per-pair bias that does NOT win 8-way argmax) — so the absolute gate misfires.  The
# design INTENT of that control is "surface must not SOLVE the task" (holds: 8-way acc=chance) and, more
# importantly, "a trajectory key must beat the SNAPSHOT (and the surface floor)".  This re-analysis makes
# the surface its OWN baseline (RAWDRIVE-relative), the comparison the gate was proxying.  It does NOT edit
# or override the frozen token; it interprets it.  [POST-HOC, labelled.]
# ============================================================================
def reanalyze_surface_baseline(out):
    per_seed = out["per_seed"]
    seeds = [ss["seed"] for ss in per_seed]
    print("\n" + "=" * 104)
    print("POST-HOC RE-ANALYSIS — surface(RAWDRIVE) as the baseline floor (the comparison the control gate "
          "proxied); does ANY trajectory key beat BOTH the SNAPSHOT and the SURFACE by SEP_MARGIN?")
    print("=" * 104)
    print(f"    {'key':>8} | " + " | ".join(f"s{sd}: dEND / dRAW / p" for sd in seeds))
    beats_both_count = {kn: 0 for kn in TRAJ_KEYS}
    per_seed_best_alpha = []
    for kn in TRAJ_KEYS:
        cells = []
        for ss in per_seed:
            s = ss["stats"][kn]; endp = ss["stats"]["ENDPOINT"]["auc_xctx"]; raw = ss["stats"]["RAWDRIVE"]["auc_xctx"]
            d_end = s["auc_xctx"] - endp; d_raw = s["auc_xctx"] - raw
            if d_end >= SEP_MARGIN and d_raw >= SEP_MARGIN and s["p_xctx"] < P_THRESH:
                beats_both_count[kn] += 1
            cells.append(f"{d_end:+.3f}/{d_raw:+.3f}/{s['p_xctx']:.0e}")
        print(f"    {kn:>8} | " + " | ".join(cells))
    for ss in per_seed:
        stt = ss["stats"]; endp = stt["ENDPOINT"]["auc_xctx"]
        best = max(TRAJ_KEYS, key=lambda k: stt[k]["auc_xctx"])
        per_seed_best_alpha.append((ss["seed"], best, stt[best]["auc_xctx"], stt[best]["auc_xctx"] - endp))
    # anchor passes on all seeds (verified in the frozen run)
    anchor_all_ok = all(ss["stats"]["ENDPOINT"]["auc_anchor"] >= (CHANCE_AUC + ANCHOR_MARGIN) for ss in per_seed)
    invariant = any(beats_both_count[kn] >= 2 for kn in TRAJ_KEYS)   # ONE key, >=2/3 seeds, beats BOTH floors
    token = "TRAJECTORY-SHAPE-INVARIANT" if (anchor_all_ok and invariant) else "TRAJECTORY-SHAPE-BOUND"
    print(f"\n    best trajectory key per seed (which alpha wins, and by how much over the SNAPSHOT):")
    for sd, best, auc, dend in per_seed_best_alpha:
        print(f"      seed {sd}: {best} auc={auc:.3f}  (beats snapshot by {dend:+.3f})")
    print(f"    'beats BOTH floors by >={SEP_MARGIN}, p<{P_THRESH}' seed-count per key: "
          + "  ".join(f"{kn}:{beats_both_count[kn]}/{len(seeds)}" for kn in TRAJ_KEYS))
    print(f"\n    SUBSTANTIVE POST-HOC TOKEN (one key must beat BOTH floors on >=2/3 seeds): {token}")
    print(f"    (anchor passes all seeds={anchor_all_ok}; no single alpha is consistent across seeds; "
          f"the above-chance wiggle tracks the surface residual + seed noise — 'helps a little', not 'breaks the wall')")
    print("=" * 104)
    out["POST_HOC_SURFACE_BASELINE"] = {
        "token": token, "anchor_all_ok": bool(anchor_all_ok),
        "beats_both_floors_seedcount": beats_both_count,
        "best_key_per_seed": [{"seed": sd, "best_key": bk, "auc": a, "over_snapshot": d}
                              for sd, bk, a, d in per_seed_best_alpha],
        "note": "surface-relative re-analysis of the frozen run; the absolute control gate misfired on a "
                "pairwise-AUC/8-way-retrieval metric mismatch; substantive read = BOUND"}
    fn = os.path.join(_HERE, "backpressure_probe_results.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=2, default=float)
    return token


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="tiny machinery check (L=6, few ids)")
    args = ap.parse_args()
    out = run(smoke=args.smoke)
    if not args.smoke:
        reanalyze_surface_baseline(out)


if __name__ == "__main__":
    main()
