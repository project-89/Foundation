#!/usr/bin/env python3
"""ROLLING-EP INFORMATIVENESS DIAGNOSIS — the evidence behind the §A AMENDMENT
(docs/ROLLING_EP_PREREG_2026-07-08.md).  READ-ONLY on rolling_ep.py: it imports the frozen
rig and probes the exact-gradient (BPTT) ceiling; it does NOT touch the verdict path, the
frozen tokens, the margins, or the informativeness gate.

THE BLOCK (builder-disclosed, verified): on the toy vehicle the exact-gradient BPTT ceiling
caps ~0.5-0.7 under the EMERGENT readout and does NOT clear the informativeness gate
(A_bptt - chance >= 0.35, i.e. A_bptt >= 0.85 at A=2).  If even exact backprop-through-time
cannot clear the gate, Q1 (rolling-EP vs its ablations) compares NOISE -> UNRESOLVED.

WHAT THIS SCRIPT SHOWS (four separated hypotheses + the root cause):
  (a) readout decode : the emergent nearest-codeword decode is pinned ~chance-0.7 across ALL
                       substrate/optimization/geometry sweeps; a linear head reads 0.74-0.95
                       from the SAME settled states -> the readout, not the substrate, is the wall.
  (b) capacity       : bigger N_R/N_H lifts the head (to 0.95) but NOT the emergent decode.
  (c) optimization   : more epochs/lr/settle lifts the head toward the gate but NOT the emergent.
  (d) task difficulty: gap>1 collapses even the head toward chance -> working memory ~1 step.
  ROOT CAUSE         : an UNTRAINED substrate (K0) + carry + a fitted head already reads gap=1
                       ABOVE chance (~0.66) -> the planted dependency is solved by free PHYSICAL
                       state-carry with ZERO learning.  So any readout strong enough to clear the
                       gate reads passive carry, which the within/shuffled controls (which ablate
                       LEARNED credit, not free carry) cannot isolate -> a fixed head VOIDS
                       Q1-neutrality (shuffled rises), while the passive-carry-immune emergent
                       decode is too weak to clear the gate.  VEHICLE-INFEASIBLE-AT-TOY-SCALE.

Run:  python3 rolling_ep_diagnose.py            (all probes, ~a few min; numpy only)
      python3 rolling_ep_diagnose.py --quick     (gap=1 core probes only, faster)
"""
import argparse
import numpy as np

import rolling_ep as R


# ----------------------------------------------------------------------------
# shared: roll a stream, collect settled readout-site states at CUE positions
# ----------------------------------------------------------------------------
def _settle_stream(sub, enc, K, stream, cfg, carry=True, seed=999):
    n_iter = cfg["settle_iter"]
    init = R.wrap(np.random.default_rng(seed).uniform(-np.pi, np.pi, sub.N))
    theta_carry = init.copy()
    out = []
    for k in range(len(stream) - 1):
        clamp_S = enc.codeword(stream[k])[sub.S]
        start = init.copy() if not carry else theta_carry
        tf = sub.settle(K, start, clamp_S, 0.0, n_iter=n_iter)
        out.append((tf[sub.R].copy(), k))
        theta_carry = tf.copy()
    return out


def _cue_labels(gram, stream):
    d = {}
    for k in range(len(stream) - 1):
        if gram.is_cue(stream[k]):
            vf = gram.verb_feature(stream[k + 1])
            if vf is not None:
                d[k] = vf
    return d


def _fit_score_head(sub, enc, gram, K, fit_stream, fit_lab, ho_stream, ho_lab, cfg, carry=True):
    # NOTE: the [cos,sin] head is NOT gauge-invariant, and the free settle chooses a global
    # phase per roll -> fit and score MUST share the same init seed (gauge-consistency), matching
    # R.score_heldout's own seed+999 convention.  Different seeds collapse the head to chance.
    head = R.MLPHead(sub.N_R, gram.A)
    trS = _settle_stream(sub, enc, K, fit_stream, cfg, carry=carry, seed=999)
    feats = [(tr, fit_lab[k]) for tr, k in trS if k in fit_lab]
    if len(feats) < gram.A:
        return float("nan")
    head.fit(feats)
    hoS = _settle_stream(sub, enc, K, ho_stream, cfg, carry=carry, seed=999)
    preds = [int(head.predict(tr)) == ho_lab[k] for tr, k in hoS if k in ho_lab]
    return float(np.mean(preds)) if preds else float("nan")


def _bptt_ceiling(cfg, gap, seed):
    """A_bptt under BOTH readouts: emergent nearest-codeword and a fitted linear head."""
    gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
    sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=seed)
    R.attach_slices(gram, sub)
    enc = R.enc_of(gram, sub)
    tr, trp, trf = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    ho, hop, hof = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    K = R.train_bptt(sub, enc, gram, tr, cfg, seed)
    emg, _, _ = R.score_heldout(sub, enc, gram, K, ho, hop, hof, cfg, seed)
    mlp = _fit_score_head(sub, enc, gram, K, tr, trf, ho, hof, cfg, carry=True)
    return emg, mlp


def _cfg(**kw):
    c = R.make_config("verdict"); c["seeds"] = [0]; c.update(kw); return c


# ----------------------------------------------------------------------------
# (a) readout is the bottleneck: emergent vs head across sweeps
# ----------------------------------------------------------------------------
def probe_readout(seeds=(0, 1, 2)):
    print("\n(a) READOUT DECODE — emergent nearest-codeword vs fitted linear head, BPTT ceiling")
    rows = [("baseline", {}),
            ("bptt_epochs=120", dict(bptt_epochs=120)),
            ("bptt_lr=0.1", dict(bptt_lr=0.1)),
            ("settle_iter=50", dict(settle_iter=50)),
            ("lr.1+settle50+ep150", dict(bptt_lr=0.1, settle_iter=50, bptt_epochs=150))]
    for label, kw in rows:
        es, ms = [], []
        for sd in seeds:
            e, m = _bptt_ceiling(_cfg(**kw), 1, sd); es.append(e); ms.append(m)
        print(f"    {label:22s} emergent={np.mean(es):.3f} (seeds {np.round(es,2)})  "
              f"head={np.mean(ms):.3f}   gate>=0.85")


# ----------------------------------------------------------------------------
# (b)+(c) capacity/optimization lift the head, not the emergent decode
# ----------------------------------------------------------------------------
def probe_capacity(seeds=(0, 1)):
    print("\n(b) CAPACITY — N_R/N_H lift the HEAD (to 0.95), not the emergent decode")
    for label, kw in [("N_R=6", {}), ("N_R=12", dict(N_R=12)), ("N_R=24", dict(N_R=24)),
                      ("N_H=32", dict(N_H=32)), ("N_H=64", dict(N_H=64))]:
        es, ms = [], []
        for sd in seeds:
            e, m = _bptt_ceiling(_cfg(**kw), 1, sd); es.append(e); ms.append(m)
        print(f"    {label:10s} emergent={np.mean(es):.3f}  head={np.mean(ms):.3f}")


# ----------------------------------------------------------------------------
# (d) task difficulty: working memory ~1 step
# ----------------------------------------------------------------------------
def probe_task(seeds=(0, 1)):
    print("\n(d) TASK DIFFICULTY — gap sweep: even the head collapses toward chance for gap>1")
    for gap in (1, 2, 4):
        es, ms = [], []
        for sd in seeds:
            e, m = _bptt_ceiling(_cfg(), gap, sd); es.append(e); ms.append(m)
        print(f"    gap={gap} (Delta={gap+1}): emergent={np.mean(es):.3f}  head={np.mean(ms):.3f}")


# ----------------------------------------------------------------------------
# ROOT CAUSE: passive carry solves gap=1 with ZERO learning
# ----------------------------------------------------------------------------
def probe_passive_carry(seeds=(0, 1, 2)):
    print("\nROOT CAUSE — UNTRAINED substrate (K0) + carry + fitted head: physics alone solves it")
    for gap in (1, 2, 3, 4, 6):
        cs, ns = [], []
        for sd in seeds:
            cfg = _cfg()
            gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
            sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=sd)
            R.attach_slices(gram, sub)
            enc = R.enc_of(gram, sub)
            tr, _, trf = gram.make_stream(cfg["train_blocks"], seed=1000 + sd)
            ho, _, hof = gram.make_stream(cfg["ho_blocks"], seed=5000 + sd)
            K0 = sub.K0.copy()
            cs.append(_fit_score_head(sub, enc, gram, K0, tr, trf, ho, hof, cfg, carry=True))
            ns.append(_fit_score_head(sub, enc, gram, K0, tr, trf, ho, hof, cfg, carry=False))
        print(f"    gap={gap} (Delta={gap+1}): untrained+CARRY={np.nanmean(cs):.3f}  "
              f"untrained+NOCARRY={np.nanmean(ns):.3f}  (chance=0.500)")


# ----------------------------------------------------------------------------
# ROUTE B check: a fixed head reads passive carry -> shuffled does NOT collapse
# ----------------------------------------------------------------------------
def probe_routeB_shuffled(seeds=(0, 1, 2)):
    print("\nROUTE B (fixed head) Q1-NEUTRALITY CHECK — does the SHUFFLED-TIME control collapse?")
    print("    naive fixed head (fit on correct data, applied to all arms, carry on):")
    for seed_set_label, kw in [("base", {}), ("NR12", dict(N_R=12, settle_iter=25))]:
        accs = {a: [] for a in ("full", "within", "shuffled", "bptt")}
        for sd in seeds:
            cfg = _cfg(**kw)
            gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=1)
            sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=sd)
            R.attach_slices(gram, sub)
            enc = R.enc_of(gram, sub)
            tr, _, trf = gram.make_stream(cfg["train_blocks"], seed=1000 + sd)
            ho, _, hof = gram.make_stream(cfg["ho_blocks"], seed=5000 + sd)
            perm = np.random.default_rng(9000 + sd).permutation(len(tr))
            sh = tr[perm]
            for a, strm in (("full", tr), ("within", tr), ("shuffled", sh), ("bptt", tr)):
                K = R.train_arm(sub, enc, gram, strm, trf, a, cfg, sd)
                # naive fixed readout: head always fit on the CORRECT train stream, carry on
                accs[a].append(_fit_score_head(sub, enc, gram, K, tr, trf, ho, hof, cfg, carry=True))
        m = {a: np.mean(v) for a, v in accs.items()}
        flag = "SHUFFLED RISES -> VOIDS Q1-neutrality" if m["shuffled"] > 0.55 else "ok"
        print(f"      {seed_set_label:5s}: full={m['full']:.3f} within={m['within']:.3f} "
              f"shuf={m['shuffled']:.3f} bptt={m['bptt']:.3f}  [{flag}]")


def probe_routeB_honest(seeds=(0, 1, 2)):
    """The STEELMAN of Route B: a per-arm head that HONORS each arm's ablation semantics —
    within RESETS carry at scoring (true floor), shuffled's head is fit on the shuffled stream's
    OWN scrambled supervision (noise).  Even this fails: shuffled only partially collapses and the
    bptt arm clears the gate only unstably, while full ~ carry (the win is passive STATE-PERSISTENCE,
    not the K-flow)."""
    print("\nROUTE B (honest per-arm head) — the steelman.  THE GATE AND NEUTRALITY ARE"
          " ANTI-CORRELATED:")
    print("    weak readout -> shuffled COLLAPSES (neutral) but bptt MISSES the gate;")
    print("    strong readout -> bptt CLEARS the gate but shuffled RISES (voids neutrality).")
    print("    No config clears the gate AND keeps shuffled at baseline -> VEHICLE-INFEASIBLE.")
    for label, kw in [("weak (settle=12)", {}),
                      ("strong (settle=50,lr.1,ep150)",
                       dict(settle_iter=50, lr=0.08, epochs=60, bptt_lr=0.1, bptt_epochs=150))]:
        acc = {a: [] for a in ("full", "within", "shuffled", "carry", "bptt")}
        for sd in seeds:
            cfg = _cfg(**kw)
            gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=1)
            sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=sd)
            R.attach_slices(gram, sub)
            enc = R.enc_of(gram, sub)
            tr, _, trf = gram.make_stream(cfg["train_blocks"], seed=1000 + sd)
            ho, _, hof = gram.make_stream(cfg["ho_blocks"], seed=5000 + sd)
            perm = np.random.default_rng(9000 + sd).permutation(len(tr))
            sh = tr[perm]
            sh_lab = _cue_labels(gram, sh)
            for a, strm in (("full", tr), ("within", tr), ("shuffled", sh),
                            ("carry", tr), ("bptt", tr)):
                K = R.train_arm(sub, enc, gram, strm, trf, a, cfg, sd)
                if a == "within":
                    v = _fit_score_head(sub, enc, gram, K, tr, trf, ho, hof, cfg, carry=False)
                elif a == "shuffled":
                    v = _fit_score_head(sub, enc, gram, K, sh, sh_lab, ho, hof, cfg, carry=True)
                else:
                    v = _fit_score_head(sub, enc, gram, K, tr, trf, ho, hof, cfg, carry=True)
                acc[a].append(v)
        m = {a: np.nanmean(v) for a, v in acc.items()}
        print(f"      {label:5s}: full={m['full']:.3f} within={m['within']:.3f} "
              f"shuf={m['shuffled']:.3f} carry={m['carry']:.3f} bptt={m['bptt']:.3f}  "
              f"[within floor; shuf {'partial-collapse' if m['shuffled']>0.55 else 'collapses'}; "
              f"bptt {'clears' if m['bptt']>=0.85 else 'misses'} gate]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    print("=" * 92)
    print("ROLLING-EP INFORMATIVENESS DIAGNOSIS (read-only; evidence for the §A AMENDMENT)")
    print("=" * 92)
    probe_readout()
    probe_passive_carry()
    probe_routeB_shuffled()
    probe_routeB_honest()
    if not args.quick:
        probe_capacity()
        probe_task()
    print("\n" + "=" * 92)
    print("CONCLUSION: emergent decode never clears 0.85 (immune to passive carry but too weak);")
    print("any head that clears it reads passive carry -> shuffled does not collapse.")
    print("=> VEHICLE-INFEASIBLE-AT-TOY-SCALE (see §A AMENDMENT).")
    print("=" * 92)


if __name__ == "__main__":
    main()
