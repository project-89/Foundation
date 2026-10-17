#!/usr/bin/env python3
"""d164: which layer of U3's routed read writes each presentation's final answer, and with what (a register, the store
alone, the two-system read's dense store or rule organ), on U3's end states; and drive-read variants that use U3's
register AUTHORITY (the identity controller's set of registers whose memories passed the identity decision).

d163: on near-copy states U3's gap over the drive read sits below its consolidated read (V010y). A near-copy cue
drives the copy's register (not in authority) as strongly as an own cue; U3 does not read from a non-authority
register unless the cue is prototype-familiar, and answers from the store or the rule organ instead. The drive read
lets every register above theta compete.

Instrumentation (this process only): learner_v015.settle_gated, the learner's _settle_store_only and
_gated_settle__TwoSystemV091 are wrapped to log (layer, presentation, kind, register); the chronologically last write
for a presentation is its final writer (outer layers loop after their inner call returns). No random stream changes.

Variants (familiar branch: registers compete, store off, rule organ 2; novel: registers disconnected, 0.25 T + 2 T_rule):
  drive          theta 0.55 over every register (d160)
  auth_a_n       familiar iff an authority register's drive >= a or a committed non-authority register's drive >= n;
                 registers that do not qualify are disconnected in the familiar settle
  auth_.._r0     the same with the rule organ off in the familiar branch (U3 reads registers with the organ off)
  auth_0.55_0.55 every committed register at 0.55 (authority ignored) but only qualifying registers connected
  +idx           the d163 index read on top: a familiar presentation goes to the store alone when the best
                 consolidated centroid's size-aware excess beats the winning qualifying register's (drive - S(n_acc))
Output: v09/artifacts/dev/probe_d164_<state>.json
argv: STATE_PKL [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import collections, json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import gated_read as GR2  # noqa: E402
from probe_d163_read_attribution import suite_sets, consolidated_rows  # noqa: E402

LOG = []


def _where():
    f, layer = sys._getframe(2), None
    while f is not None:
        name = f.f_code.co_name
        if name.startswith("respond__"):
            if layer is None:
                layer = name[9:]
            if "i" in f.f_locals:
                return layer, int(f.f_locals["i"]), f.f_locals
        f = f.f_back
    return layer, None, {}


def instrument(lr):
    orig_sg = LV.settle_gated

    def settle_gated(*a, mu_extra=None, **kw):
        layer, i, loc = _where()
        LOG.append((layer, i, "reg", int(loc.get("w", -1))))
        return orig_sg(*a, mu_extra=mu_extra, **kw)
    LV.settle_gated = settle_gated
    orig_so = lr._settle_store_only

    def store_only(*a, **kw):
        layer, i, _ = _where()
        LOG.append((layer, i, "store", -1))
        return orig_so(*a, **kw)
    lr._settle_store_only = store_only
    orig_gs = lr._gated_settle__TwoSystemV091

    def gated_settle(org, rng, w0, cue_r, mask_r):
        layer, i, loc = _where()
        f = sys._getframe(1)
        kind = "ts_T" if f.f_locals.get("T") is f.f_locals.get("T_dense") else "ts_rule"
        LOG.append((layer, i, kind, -1))
        return orig_gs(org, rng, w0, cue_r, mask_r)
    lr._gated_settle__TwoSystemV091 = gated_settle
    lr._gated_settle = gated_settle


def grouped_settle(org, rng, B, C, M, codes, rows, keep_regs, regs, T):
    """Familiar-branch settles with, per presentation, only its qualifying registers connected (grouped by set)."""
    ans = np.zeros(len(rows), dtype=int)
    groups = collections.defaultdict(list)
    for j, r in enumerate(rows):
        groups[tuple(keep_regs[r])].append(j)
    h_all = set(np.arange(org.N)[org.body.hidden].tolist())
    for keep, js in groups.items():
        keep_units = set(u for w in keep for u in np.atleast_1d(regs[w]).tolist())
        drop = np.array(sorted(h_all - keep_units), dtype=int)
        Cc = np.array(org.C, copy=True)
        if drop.size:
            Cc[drop, :] = 0.0
            Cc[:, drop] = 0.0
        o = replace(org, C=Cc, T=T, body=replace(org.body, lam=3.0))
        rr = rows[js]
        fin, _ = LV.settle_raw(LV.init_state(rng, len(rr) * B, org.N), o, rng, org.phys.query_steps, np.repeat(C[rr], B, 0),
                               np.repeat(M[rr], B, 0))
        ans[js] = LV.mouth_scores(fin, codes).reshape(len(rr), B, -1).mean(1).argmax(1)
    return ans


def novel_settle(org, rng, B, C, M, codes, rows, T):
    h = np.arange(org.N)[org.body.hidden]
    Cc = np.array(org.C, copy=True); Cc[h, :] = 0.0; Cc[:, h] = 0.0
    o = replace(org, C=Cc, T=T, body=replace(org.body, lam=3.0))
    fin, _ = LV.settle_raw(LV.init_state(rng, len(rows) * B, org.N), o, rng, org.phys.query_steps, np.repeat(C[rows], B, 0),
                           np.repeat(M[rows], B, 0))
    return LV.mouth_scores(fin, codes).reshape(len(rows), B, -1).mean(1).argmax(1)


def auth_read(org, lr, C, M, codes, seed, a, n_thr, idx=None, s_alone=None, r_fam=2.0):
    regs = lr._regs(org)
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    B = lr.reps
    drv = GR2.register_drive(org, lr, C, M)
    auth = np.zeros(len(regs), bool)
    auth[list(getattr(lr, "authority", set()) or [])] = True
    com = np.asarray(lr.committed, bool) & np.asarray(lr.carved, bool)
    q = (auth[None, :] & (drv >= a)) | (com[None, :] & ~auth[None, :] & (drv >= n_thr))
    known = q.any(1)
    keep = [np.flatnonzero(q[i]).tolist() for i in range(C.shape[0])]
    ans = np.zeros(C.shape[0], dtype=int)
    rng = np.random.default_rng([seed, 1641])
    rows = np.flatnonzero(known)
    if rows.size:
        ans[rows] = grouped_settle(org, rng, B, C, M, codes, rows, keep, regs, r_fam * Tr)
    nov = np.flatnonzero(~known)
    if nov.size:
        ans[nov] = novel_settle(org, rng, B, C, M, codes, nov, 0.25 * org.T + 2.0 * Tr)
    out = {"plain": ans}
    if idx is not None:
        n_acc = np.asarray(lr.n_acc, dtype=int)
        dq = np.where(q, drv, -1.0)
        wq = dq.argmax(1)
        exc = dq.max(1) - np.array([LV.S_law(max(int(n_acc[w]), 1)) for w in wq])
        e_c = np.nan_to_num(idx["e_c"], nan=-9.0)
        for mg in (0.0, 0.02, 0.05):
            t = known & (e_c > exc + mg)
            a2 = ans.copy()
            a2[t] = s_alone[t]
            out[f"idx{mg:g}"] = a2
    return out, known


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    world, sets = suite_sets(suite, seed)
    codes, B = world.action_codes, lr.reps
    instrument(lr)
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "authority": sorted(int(x) for x in (getattr(lr, "authority", set()) or [])),
           "summary": {}, "writers": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1520, len(name)])
        C, M, T = [], [], []
        for c in cues:
            x, m = world.present(c, rng, n_obs)
            C.append(x); M.append(m); T += [world.rule[c]] * n_obs
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        del LOG[:]
        aQ = np.asarray(lr.respond(org, None, C, M, world, rng=np.random.default_rng([seed, 1521])))
        last = {}
        for layer, i, kind, w in LOG:
            if i is not None:
                last[i] = (layer, kind, w)
        writer = [last.get(i, ("none", "none", -1)) for i in range(len(T))]
        ad, _, fam = GR2.drive_gated_read(org, lr, C, M, codes, np.random.default_rng([seed, 1522]), 0.55, 0.25)
        cr = consolidated_rows(lr, C, M)
        h = np.arange(org.N)[org.body.hidden]
        s_alone = np.zeros(len(T), dtype=int)
        fin, _ = lr.__class__._settle_store_only(lr, LV.init_state(np.random.default_rng([seed, 1631]), len(T) * B, org.N), org,
                                                 np.random.default_rng([seed, 1632]), org.phys.query_steps,
                                                 np.repeat(C, B, 0), np.repeat(M, B, 0))
        s_alone[:] = LV.mouth_scores(fin, codes).reshape(len(T), B, -1).mean(1).argmax(1)
        ok = lambda v: (np.asarray(v) == T)  # noqa: E731
        summ = {"n": int(len(T)), "routed": float(ok(aQ).mean()), "drive": float(ok(ad).mean())}
        tab = collections.Counter()
        for i, (layer, kind, w) in enumerate(writer):
            key = f"{layer}:{kind}" + (":auth" if kind == "reg" and w in out["authority"] else (":nonauth" if kind == "reg" else ""))
            tab[(key, "U3ok" if ok(aQ)[i] else "U3bad", "DRok" if ok(ad)[i] else "DRbad")] += 1
        summ["writers"] = {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in sorted(tab.items())}
        for a, n_thr, rf in ((0.5, 0.75, 2.0), (0.55, 0.75, 2.0), (0.5, 0.65, 2.0), (0.55, 0.65, 2.0), (0.5, 0.85, 2.0),
                             (0.5, 9.0, 2.0), (0.5, 0.75, 0.0), (0.55, 0.55, 0.0), (0.55, 0.55, 2.0)):
            res, known = auth_read(org, lr, C, M, codes, seed, a, n_thr, idx=cr, s_alone=s_alone, r_fam=rf)
            tag = f"auth_{a:g}_{n_thr:g}" + ("" if rf == 2.0 else f"_r{rf:g}")
            for k, v in res.items():
                summ[tag + ("" if k == "plain" else "+" + k)] = float(ok(v).mean())
            summ[tag + "_known"] = int(known.sum())
        out["summary"][name] = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in summ.items()}
        out["writers"][name] = [list(x) for x in writer]
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d164_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(dst + ".tmp", "w"))
    os.replace(dst + ".tmp", dst)
    print(json.dumps({"state": out["state"], "summary": out["summary"], "secs": out["secs"]}))


if __name__ == "__main__":
    main()
