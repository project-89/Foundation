#!/usr/bin/env python3
"""d158 probe: read variants on the captured evaluation states of U3's bandit (R5 revision) and pressure suites
(capture_eval.py). d156 (paired read twin): the fully physical read (one free settle, organ 0.25 T + 2 T_rule, lam 3)
matches or beats U3's routed read on capacity, similar14, G1 and G2, but loses revision (R5 0/4 vs 3/4) and pressure
retention (maint 0.523 vs 0.694). Which part of the body carries the stale answer, and does muting the organs by
register activity (substrate_arms.gated_langevin) restore revision and retention?

Every read is scored as gate_w1.evaluate scores: the same presentation streams ([EVAL_SEED, key], EVAL_REPS per cue),
pooled over the keys the suite evaluated on that state; the free reads draw settle noise from [EVAL_SEED, 2, key], the
stream U3's read receives. Reads:
  routed              U3's own read (lr.respond); reproduces the suite (capture fidelity check)
  free_g{g}_r{r}      one free settle, organ g T + r T_rule, lam 3 (free_g0.25_r2 is d156's read)
  regsout_g{g}_r{r}   the same with every register disconnected (hidden rows and columns of C zeroed): the organs alone
  gate{a0}_g{g}_r{r}  the organ's drive scaled per replica by 1 / (1 + (A_max / a0)^2), A_max the strongest register's
                      power (an engaged register mutes the organs)
  gradgate{a0}_...    the exact-gradient form (gated_read.gated_langevin2): only the dense store is gated, the rule
                      organ stays on, and the winning register feels + (4 A gamma^2 / a0^2) E_T w_k
Metrics per read, recomputed with that read at every stage: bandit R5 / R5_SLEEP quantities (restored_new is not
recomputed: the delay-and-restore state equals the revision state up to the organism's own random stream); pressure
A kept (maint, nomaint) and B.
Output: v09/artifacts/dev/probe_d158_<suite>_<seed>.json
argv: CAPTURE_SUBDIR (e.g. bandit_101) [READ_SET: '' (default) | set2 | set3 | set4 | set5 | set6 | set7]   (run from v09 with PYTHONPATH=../v15);
the read set's name is added to the output name (probe_d158_set2_<capture>.json)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import run_v014_dev as R  # noqa: E402  (loads the harness chain, so pickled learners resolve)
import learner_v015 as LV  # noqa: E402
if os.environ.get("NURSERY_F_SITE"):                # reproduce a run under another L1-law f (e.g. "2/3" for runs before
    _a, _b = os.environ["NURSERY_F_SITE"].split("/")  # the Lean f): S_law / theta_join read LV.F_SITE when called
    LV.F_SITE = float(_a) / float(_b)
import organism_w1 as ow  # noqa: E402
import substrate_arms as SA  # noqa: E402
import gated_read as GR2  # noqa: E402
import capture_eval  # noqa: E402,F401
GW = R.G13.G11.G
CAP = os.path.join(V09, "artifacts", "v015_states", "eval_capture")

READS = ([("routed", None)]
         + [(f"free_g{g:g}_r{r:g}", dict(g=g, r=r)) for g, r in ((0.25, 2.0), (0.0, 0.0), (0.25, 0.0), (0.0, 2.0), (1.0, 2.0))]
         + [(f"regsout_g{g:g}_r{r:g}", dict(g=g, r=r, out=True)) for g, r in ((0.25, 2.0), (1.0, 2.0))]
         + [(f"gate{a0:g}_g{g:g}_r2", dict(g=g, r=2.0, a0=a0)) for a0, g in ((1.5, 0.25), (1.5, 1.0), (2.5, 0.25), (2.5, 0.5),
                                                                              (2.5, 1.0), (4.0, 0.25), (4.0, 1.0))]
         + [(f"gradgate{a0:g}_g{g:g}_r2", dict(g=g, r=2.0, a0=a0, grad=True)) for a0, g in ((2.5, 0.5), (2.5, 1.0))])
# set2 (d158b): toward U3's exclusive arbitration - its routed read switches the store fully off once a register is
# familiar (a step in register power at the novelty boundary, ~1.55), and reads unowned cues from the store at full
# gain. So: steeper gates (p 4, 8) at a0 ~ the novelty power, the store at gain 0.5-1 for unowned cues; plus the soft
# gate at low a0 and the exact-gradient form at the setting that restored revision on two seeds. Gated variants mute
# the store only (gated_langevin2); in lookup worlds the rule organ is empty, so this equals muting both.
READS2 = ([("routed", None)]
          + [(f"gateT{a0:g}{'p%g' % p if p != 2 else ''}_g{g:g}_r2", dict(g=g, r=2.0, a0=a0, split=True, p=p))
             for a0, p, g in ((0.75, 2.0, 1.0), (1.0, 2.0, 1.0), (1.5, 2.0, 0.5), (1.5, 4.0, 0.5), (1.5, 4.0, 1.0),
                              (2.0, 4.0, 1.0), (1.5, 8.0, 0.5), (1.5, 8.0, 1.0), (2.0, 8.0, 1.0), (1.0, 8.0, 1.0))]
          + [("gradgate1.5_g0.25_r2", dict(g=0.25, r=2.0, a0=1.5, grad=True))])
# set3 (d158c): exclusive arbitration by the body (gated_read.two_phase_read): settle with the store off; presentations
# whose pooled winning-register power stays below theta are answered by a second settle with the registers off and the
# store on (g T + 2 T_rule)
READS3 = ([("routed", None)]
          + [(f"twophase{th:g}_g{g:g}", dict(theta=th, g=g, two=True)) for th, g in ((1.55, 0.25), (1.55, 0.5), (1.55, 1.0),
                                                                                    (1.2, 0.25), (1.2, 1.0), (2.0, 0.25),
                                                                                    (2.0, 1.0))])
# set4 (d158d): exclusive arbitration with familiarity from the registers' input drive (gated_read.drive_gated_read)
READS4 = ([("routed", None)]
          + [(f"drive{th:g}_g{g:g}{'_com' if com else ''}", dict(theta=th, g=g, drive=True, com=com))
             for th, g, com in ((0.5, 0.25, False), (0.5, 0.5, False), (0.5, 1.0, False), (0.45, 0.25, False),
                                (0.55, 0.25, False), (0.55, 1.0, False), (0.5, 0.25, True))])
# set5 (d158e): the drive gate with the store at a small gain in the familiar branch (g_fam)
READS5 = ([("routed", None)]
          + [(f"drive{th:g}_f{gf:g}_g{g:g}", dict(theta=th, g=g, drive=True, gf=gf)) for th, gf, g in (
              (0.5, 0.05, 0.25), (0.5, 0.1, 0.25), (0.5, 0.15, 0.25), (0.5, 0.1, 1.0), (0.55, 0.1, 0.25), (0.55, 0.15, 0.25))])
# set6 (d158f): prediction-error-gated reconsolidation of the store. d158e: even a store gain of 0.05 in the familiar
# branch lets the stale store outvote a revised register (seed 101 new 0.35), while capacity and near-copies need
# ~0.15. So the store must not stay stale: at every successful revision episode (the revised cue answered with the new
# action after a prediction error), the store takes one local delta-rule step toward the new outcome,
# T += (kappa / 55) (y_new - T x) conj(x) (55 observed pairs), then the learner's own entry and row caps. Simulated on
# the captured revised states (bandit only) with as many steps as the run had revision successes, on fresh
# presentations of the revised cue; the post-sleep states get the same correction (as if the sleep's records kept it).
READS6 = ([("routed", None)]
          + [("recon1_free_g0.25", dict(g=0.25, r=2.0, recon=1.0))]
          + [(f"recon{k:g}_drive0.5_f{gf:g}_g0.25", dict(theta=0.5, g=0.25, drive=True, gf=gf, recon=k)) for k, gf in (
              (0.25, 0.15), (0.5, 0.15), (1.0, 0.15), (1.0, 0.1))])
# set7 (d158g): the drive read with the slow store's index and qualifying-only register competition
# (gated_read.drive_index_read), with and without register authority (d164/d167 end-state winners)
READS7 = ([("routed", None), ("drive0.55_g0.25", dict(theta=0.55, g=0.25, drive=True, com=False))]
          + [(name, dict(g=0.25, di=kw)) for name, kw in (
              ("idx", dict(index=True)),
              ("qual", dict(index=False, committed_only=True, disconnect=True)),
              ("idx_qual", dict(index=True, committed_only=True, disconnect=True)),
              ("idx_qual_m0.05", dict(index=True, committed_only=True, disconnect=True, margin=0.05)),
              ("idx_auth0.55_0.65", dict(index=True, authority=True, theta_auth=0.55, theta_other=0.65)),
              ("idx_auth0.5_0.65", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.65)),
              ("idx_qual_exc0.05", dict(index=True, committed_only=True, excess_wta=0.05)),
              ("idx_qual_exc0.05_t0.5", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5)),
              ("idx_qual_exc0_t0.5", dict(index=True, committed_only=True, excess_wta=0.0, theta=0.5)))])
# set8 (d158h): the biased-current winner-take-all variants of set7 alone (for captures probed before they were added)
READS8 = [(name, sp) for name, sp in READS7 if "exc" in name]
# set9 (d158i): tie-breaks for the index on a just-revised cue (d165: U3 keeps the superseded memory in its records,
# so the index claims the revised cue): authority registers veto the index; registers' bias from successes since
# the last rewrite; a larger margin
READS9 = [("routed", None)] + [(name, dict(g=0.25, di=kw)) for name, kw in (
    ("idx_qual_veto", dict(index=True, committed_only=True, disconnect=True, index_veto="auth")),
    ("idx_qual_own", dict(index=True, committed_only=True, disconnect=True, reg_count="own")),
    ("idx_qual_m0.08", dict(index=True, committed_only=True, disconnect=True, margin=0.08)),
    ("idx_qual_veto_own", dict(index=True, committed_only=True, disconnect=True, index_veto="auth", reg_count="own")),
    ("idx_auth0.5_0.65_veto", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.65, index_veto="auth")),
    ("idx_auth0.5_0.75_veto", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.75, index_veto="auth")),
    ("idx_qual_exc0.05_t0.5_veto", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, index_veto="auth")))]
# set10 (d158j): the biased-current WTA with each register's bias from its successes since the last rewrite (d165: after
# a CLS revision the new and the old register tie on drive and n_acc; by own count the new one leads by 0.2), theta 0.5
READS10 = [("routed", None)] + [(name, dict(g=0.25, di=kw)) for name, kw in (
    ("qual_exc0.05_t0.5_own", dict(index=False, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own")),
    ("idx_qual_exc0.05_t0.5_own", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own")),
    ("idx_qual_exc0.05_t0.5_own_veto", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own",
                                             index_veto="auth")),
    ("idx_qual_exc0.05_own_veto", dict(index=True, committed_only=True, excess_wta=0.05, reg_count="own", index_veto="auth")),
    ("idx_qual_exc0_t0.5_own_veto", dict(index=True, committed_only=True, excess_wta=0.0, theta=0.5, reg_count="own",
                                          index_veto="auth")))]
# set11 (d158k): the veto restricted to authority registers whose key overlaps the claiming index unit's key (the
# blanket veto cost pressure retention: 0.658 vs 0.694 on U3, 0.624 vs 0.652 on CLS)
READS11 = [("routed", None)] + [(f"idx_qual_exc0.05_t0.5_own_kveto{kap:g}", dict(g=0.25, di=dict(
    index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own", index_veto="auth_key", veto_kappa=kap)))
    for kap in (0.7, 0.75, 0.8)]
# set12 (d170): on U3's own training at the Lean f (d166 captures, lean_*): the index through PHYSICAL keys (the released
# register's coupling rows, recorded by CaptureU3L) against the centroid keys, with and without the key-matched veto
_OWN = dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own")
READS12 = [("routed", None), ("drive0.55_g0.25", dict(theta=0.55, g=0.25, drive=True, com=False))] + [
    (name, dict(g=0.25, di=kw)) for name, kw in (
        ("qual_exc0.05_t0.5_own", dict(_OWN, index=False)),
        ("idx_qual_exc0.05_t0.5_own", dict(_OWN)),
        ("idx_qual_exc0.05_t0.5_own_phys", dict(_OWN, index_keys="phys")),
        ("idx_qual_exc0.05_t0.5_own_kveto0.75", dict(_OWN, index_veto="auth_key", veto_kappa=0.75)),
        ("idx_qual_exc0.05_t0.5_own_phys_m0.05", dict(_OWN, index_keys="phys", margin=0.05)))]
# set13 (d172): DI_KW_V3 with the re-entrant beat (gated_read.reentrant_hop, the physical form of U3's chaining hop);
# the hop must leave these suites unchanged (it fires only where the first beat's output pattern drives a committed
# register to theta, which an action pattern does not)
_V3 = dict(_OWN, index_keys="phys", margin=0.05)
READS13 = [("routed", None)] + [(name, dict(g=0.25, di=kw)) for name, kw in (
    ("v3", dict(_V3)), ("v3_hop_best", dict(_V3, hop="best")), ("v3_hop_q", dict(_V3, hop="q")))]


def reconsolidate(org, lr, world, index, k, seed, kappa):
    """d158f: the store's prediction-error-gated reconsolidation on a captured revised state (see READS6)."""
    orig = index[0]["rule"]
    c_star = int(next(c for c in orig if index[k]["rule"][c] != orig[c]))
    new_a = int(index[k]["rule"][c_star])
    res = json.load(open(os.path.join(V09, "artifacts", "v014_dev", "d158_capture", f"CaptureU3_bandit_{seed}.json")))
    n_succ = int(sum(res["result"]["revision"]["train_success_curve"]))
    rng = np.random.default_rng([seed, 9158])
    y = np.exp(1j * world.action_codes[new_a])
    T = np.array(org.T, copy=True)
    for _ in range(n_succ):
        c, m = world.present(c_star, rng, 1)
        w = np.where(m[0], np.exp(1j * c[0]), 0.0)
        x = w[SA._IU] * w[SA._JU]
        T = T + (kappa / max(float(np.vdot(x, x).real), 1.0)) * np.outer(y - T @ x, x.conj())
    org.T = lr._cap_T_rows(ow.project_T(T, org.t_cap, org.t_scope))


def plan(suite, index):
    """(k, set, keys) to score: bandit from the after-B state on; pressure A_pre, A_after_A and the two forks."""
    def keys(e, which):
        return sorted({k for w, k in e["evals"] if w == which})
    out = []
    if suite == "bandit":
        first = min(e["k"] for e in index if len(keys(e, "B")) >= 5)
        for e in index[first:]:
            out += [(e["k"], w, keys(e, w)) for w in ("A", "B") if len(keys(e, w)) >= 5]
    elif suite == "pressure":
        steps = [e["k"] for e in index if e["how"] == "step"]
        out += [(e["k"], "A", keys(e, "A")) for e in index if e["k"] < steps[0] and len(keys(e, "A")) >= 5]
        for k in steps:
            out += [(k, w, keys(index[k], w)) for w in ("A", "B") if len(keys(index[k], w)) >= 5]
    elif suite == "capacity":                       # A_pre (the first state) and A_after (the next one; the
        a = [e["k"] for e in index if len(keys(e, "A")) >= 5]     # ablation reads come after it)
        out += [(a[0], "A", keys(index[a[0]], "A")), (a[1], "A", keys(index[a[1]], "A"))]
    elif suite == "similar14":                      # A_pre, A_after_A, and the after-S state (A and S)
        a = [e["k"] for e in index if len(keys(e, "A")) >= 5]
        out += [(a[0], "A", keys(index[a[0]], "A")), (a[1], "A", keys(index[a[1]], "A")),
                (a[2], "A", keys(index[a[2]], "A")), (a[2], "S", keys(index[a[2]], "S"))]
    return out


def present(world, which, key):
    rng = np.random.default_rng([GW.EVAL_SEED, key])
    C, M, truth, ids = [], [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, GW.EVAL_REPS)
        C.append(n); M.append(m); truth += [world.rule[c]] * GW.EVAL_REPS; ids.append(c)
    return np.concatenate(C), np.concatenate(M), np.array(truth), ids


def free_answers(org, lr, C, M, codes, dyn, g, r=2.0, a0=None, out=False, grad=False, split=False, p=2.0, theta=None,
                 two=False, drive=False, com=False, gf=0.0, recon=None, di=None):
    if di is not None:
        return GR2.drive_index_read(org, lr, C, M, codes, dyn, g=g, r=r, **di)[0]
    if drive:
        return GR2.drive_gated_read(org, lr, C, M, codes, dyn, theta, g, r=r, committed_only=com, g_fam=gf)[0]
    if two:
        return GR2.two_phase_read(org, lr, C, M, codes, dyn, theta, g, r=r)[0]
    Tr = getattr(lr, "T_rule", None)
    Te = g * org.T + (0.0 if Tr is None else r * Tr)
    o = replace(org, body=replace(org.body, lam=3.0))
    if out:
        h = np.arange(org.N)[org.body.hidden]
        Cc = np.array(org.C, copy=True); Cc[h, :] = 0.0; Cc[:, h] = 0.0
        o = replace(o, C=Cc)
    B, N, n = lr.reps, org.N, C.shape[0]
    w0 = LV.init_state(dyn, n * B, N)
    Cr, Mr = np.repeat(C, B, 0), np.repeat(M, B, 0)
    if grad or split:
        fin = GR2.gated_langevin2(w0, o, dyn, org.phys.query_steps, Cr, Mr, g * org.T, None if Tr is None else r * Tr,
                                  a0, lr._regs(org), grad=grad, p=p)
    elif a0 is None:
        fin, _ = LV.settle_raw(w0, replace(o, T=Te), dyn, org.phys.query_steps, Cr, Mr)
    else:
        fin = SA.gated_langevin(w0, o, dyn, org.phys.query_steps, Cr, Mr, Te, a0, lr._regs(org))
    return LV.mouth_scores(fin, codes).reshape(n, B, -1).mean(1).argmax(1)


def score(org, lr, world, which, keys, spec):
    accs, per = [], {}
    for key in keys:
        if spec is None:
            a, p = GW.evaluate(lr, org, world, which, key)
        else:
            C, M, truth, ids = present(world, which, key)
            ok = free_answers(org, lr, C, M, world.action_codes, np.random.default_rng([GW.EVAL_SEED, 2, key]), **spec) == truth
            a = float(ok.mean())
            p = {int(c): float(ok[i * GW.EVAL_REPS:(i + 1) * GW.EVAL_REPS].mean()) for i, c in enumerate(ids)}
        accs.append(a)
        for c, v in p.items():
            per.setdefault(int(c), []).append(v)
    return float(np.mean(accs)), {c: float(np.mean(v)) for c, v in per.items()}


def metrics(suite, index, res):
    if suite == "bandit":
        orig = index[0]["rule"]
        ks = sorted({int(s[1:].split("_")[0]) for s in res})
        rev_ks = [k for k in ks if index[k]["rule"] != orig]
        rev, post = min(rev_ks), max(rev_ks)
        before = max(k for k in ks if k < rev and f"s{k}_B" in res)
        olds = [k for k in ks if k > rev and index[k]["rule"] == orig]
        c_star = int(next(c for c in orig if index[rev]["rule"][c] != orig[c]))
        bp = {**res[f"s{before}_A"]["per"], **res[f"s{before}_B"]["per"]}
        ap = {**res[f"s{rev}_A"]["per"], **res[f"s{rev}_B"]["per"]}
        others = [c for c in bp if c != c_star]
        out = {"c_star": c_star, "A_after_B": res[f"s{before}_A"]["acc"], "B_after_B": res[f"s{before}_B"]["acc"],
               "new": ap[c_star], "others_mean_abs_change": float(np.mean([abs(ap[c] - bp[c]) for c in others])),
               "worst_drop": float(max(bp[c] - ap[c] for c in others))}
        out["R5"] = bool(out["new"] >= 0.70 and out["others_mean_abs_change"] < 0.10 and out["worst_drop"] < 0.25)
        if post != rev and f"s{post}_B" in res and olds:
            sp = {**res[f"s{post}_A"]["per"], **res[f"s{post}_B"]["per"]}
            out.update(sleep_new=sp[c_star], sleep_old=res[f"s{max(olds)}_A"]["per"][c_star],
                       sleep_worst_drop=float(max(bp[c] - sp[c] for c in others)))
            out["R5_SLEEP"] = bool(out["sleep_new"] >= 0.70 and out["sleep_old"] <= 0.30 and out["sleep_worst_drop"] < 0.25)
        return out
    if suite in ("capacity", "similar14"):
        ks = sorted({int(x[1:].split("_")[0]) for x in res})
        if suite == "capacity":
            return {"A_pre": res[f"s{ks[0]}_A"]["acc"], "A_after": res[f"s{ks[1]}_A"]["acc"]}
        a_pre, a_aa, a_as = (res[f"s{k}_A"]["acc"] for k in ks[:3])
        pa, pb = res[f"s{ks[1]}_A"]["per"], res[f"s{ks[2]}_A"]["per"]
        return {"A_pre": a_pre, "A_after_A": a_aa, "A_after_S": a_as, "S_after_S": res[f"s{ks[2]}_S"]["acc"],
                "A_kept": (a_as - a_pre) / (a_aa - a_pre) if a_aa > a_pre else None,
                "A_cue_worst_drop": float(max(pa[c] - pb[c] for c in pa))}
    steps = [e["k"] for e in index if e["how"] == "step"]
    a_pre, a_aa = res["s0_A"]["acc"], res["s1_A"]["acc"]
    gain = a_aa - a_pre
    out = {"A_pre": a_pre, "A_after_A": a_aa}
    for arm, k in zip(("maint", "nomaint"), steps):
        out[f"{arm}_A"], out[f"{arm}_B"] = res[f"s{k}_A"]["acc"], res[f"s{k}_B"]["acc"]
        out[f"{arm}_A_kept"] = (out[f"{arm}_A"] - a_pre) / gain if gain > 0 else None
    return out


def main():
    sub = sys.argv[1]
    rset = sys.argv[2] if len(sys.argv) > 2 else ""
    while os.environ.get("D158_WAIT_FOR") and not os.path.exists(os.environ["D158_WAIT_FOR"]):
        time.sleep(30)                               # the capture job's completion marker
    reads = {"": READS, "set2": READS2, "set3": READS3, "set4": READS4, "set5": READS5, "set6": READS6, "set7": READS7, "set8": READS8, "set9": READS9, "set10": READS10, "set11": READS11, "set12": READS12, "set13": READS13}[rset]
    d = os.path.join(CAP, sub)
    index = json.load(open(os.path.join(d, "index.json")))
    for e in index:
        e["rule"] = {int(c): a for c, a in e["rule"].items()}
    suite, seed = sub.rsplit("_", 1)
    suite = suite.split("_")[-1]                     # capture prefixes (cls_, lean_) name the arm, not the suite
    todo = plan(suite, index)
    out = {"capture": sub, "suite": suite, "seed": int(seed), "plan": todo, "reads": {}, "metrics": {}, "secs": {}}
    cache = {}
    for name, spec in reads:
        t0 = time.time()
        res = {}
        for k, which, keys in todo:
            if k not in cache:
                cache.clear()
                blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
                cache[k] = (ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"]))
                if spec and spec.get("recon") and suite == "bandit" and index[k]["rule"] != index[0]["rule"]:
                    reconsolidate(*cache[k], index, k, int(seed), spec["recon"])
            org, lr, world = cache[k]
            acc, per = score(org, lr, world, which, keys, spec)
            res[f"s{k}_{which}"] = {"acc": round(acc, 4), "per": {c: round(v, 4) for c, v in per.items()}}
        out["reads"][name] = res
        out["metrics"][name] = metrics(suite, index, res)
        out["secs"][name] = round(time.time() - t0, 1)
        print(json.dumps({"read": name, "secs": out["secs"][name], **out["metrics"][name]}, default=float), flush=True)
        tmp = os.path.join(V09, "artifacts", "dev", f"probe_d158{'_' + rset if rset else ''}_{sub}.json.tmp")
        json.dump(out, open(tmp, "w"), indent=1, default=float)
        os.replace(tmp, tmp[:-4])


if __name__ == "__main__":
    main()
