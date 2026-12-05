#!/usr/bin/env python3
"""§8 k/M sweep (theory scratch 2026-09-29; creditless).
QUESTION (before running): how do expansion size M and sparsity k/M set separation and capacity? 16-item families.
PREDICTION: at fixed M, identity rises as k/M falls toward ~1/16-1/8 then falls for very small k (too few active units
to carry the pattern / noisy readout); at fixed k/M, larger M helps. The dense (k = M) column stays near direct64 on
the structured family at every M (sparsity, not units, per §7).
FALSIFIERS: dense columns improve with M as much as sparse ones (units, not sparsity); no interior optimum in k/M.
Rules: hebbcov (mean-subtracted Hebbian, the capacity reference) and seq (slow EP, sequential). Checkpoints after 8 and
16 items; identity/distinctive/completion as in §7; code overlap = mean pairwise |overlap| of the 16 clean codes."""
import json, os
from multiprocessing import Pool
import numpy as np
from sep_lib import N, Code, random_rows, family, evaluate, ep_episode, hebb, mean_overlap

NPAT = 16
MS = [int(x) for x in os.environ.get("MS", "128,256,512,1024").split(",")]
FRACS = [float(eval(x)) for x in os.environ.get("FRACS", "1/32,1/16,1/8,1/4,1").split(",")]
SEEDS = [int(s) for s in os.environ.get("SEEDS", "7171,7172,7173,7174").split(",")]


def make_code(M, frac, seed):
    if M == N and frac is None:
        return Code(None, N)
    return Code(random_rows(seed, M), max(2, int(round(M * frac))))


def job(spec):
    M, frac, rule, fam, seed = spec
    code = make_code(M, frac, seed)
    pats, dm = family(fam, seed, npat=NPAT)
    codes = [code.encode(p) for p in pats]
    C = np.zeros((code.M, code.M), complex); out = {"k": code.k, "overlap": round(mean_overlap(codes), 3), "ckpt": {}}
    eps = 0
    for n, phi in enumerate(pats):
        if rule == "hebbcov":
            C = hebb(codes[:n + 1], code.k, True)
        else:
            rng = np.random.default_rng([seed, 3, n]); streak, ep = 0, 0
            while ep < 400:
                C = ep_episode(C, phi, code, rng); ep += 1
                streak = streak + 1 if evaluate(C, code, n, pats, codes[:n + 1], None, rng, ncue=2)[0] >= 0.8 else 0
                if streak >= 3:
                    break
            eps += ep
        if n + 1 in (8, 16):
            ev = [evaluate(C, code, j, pats, codes[:n + 1], dm[j] if fam == "structured" else None,
                           np.random.default_rng([seed, 4, n, j])) for j in range(n + 1)]
            out["ckpt"][n + 1] = {"completion": float(np.mean([e[0] for e in ev])),
                                  "distinctive": float(np.mean([e[1] for e in ev])) if fam == "structured" else None,
                                  "identity": float(np.mean([e[2] for e in ev])), "identity_nn": float(np.mean([e[3] for e in ev])),
                                  "n_ident75": int(sum(e[2] >= 0.75 for e in ev)), "episodes": eps}
    return spec, out


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    specs = []
    for rule in os.environ.get("RULES", "hebbcov,seq").split(","):
        for fam in ["structured", "unrelated"]:
            for seed in SEEDS:
                specs.append((N, None, rule, fam, seed))
                specs += [(M, f, rule, fam, seed) for M in MS for f in FRACS]
    specs.sort(key=lambda s: -(s[0] ** 2) * (3 if s[2] == "seq" else 1))      # longest first
    print(f"{len(specs)} jobs; MS={MS} FRACS={FRACS} seeds={SEEDS}", flush=True)
    res = {}
    with Pool(int(os.environ.get("POOL", "5"))) as pool:
        for spec, out in pool.imap_unordered(job, specs):
            res[str(spec)] = out
            if len(res) % 20 == 0:
                print(f"{len(res)}/{len(specs)}", flush=True)
    json.dump(res, open(os.path.join(here, os.environ.get("OUT", "sep_sweep.json")), "w"), indent=1)
    for rule in os.environ.get("RULES", "hebbcov,seq").split(","):
        for fam in ["structured", "unrelated"]:
            for ck in (8, 16):
                print(f"\n{rule} / {fam} / after {ck} items: IDENTITY mean over seeds [overlap] (direct64 = "
                      f"{np.mean([res[str((N, None, rule, fam, s))]['ckpt'][ck]['identity'] for s in SEEDS]):.2f})")
                print("M\\k/M  " + "".join(f"{('1/' + str(round(1 / f))) if f < 1 else 'dense':>14s}" for f in FRACS))
                for M in MS:
                    row = []
                    for f in FRACS:
                        rs = [res[str((M, f, rule, fam, s))] for s in SEEDS]
                        row.append(f"{np.mean([r['ckpt'][ck]['identity'] for r in rs]):.2f} [{np.mean([r['overlap'] for r in rs]):.2f}]")
                    print(f"{M:<7d}" + "".join(f"{x:>14s}" for x in row), flush=True)
                if fam == "structured":
                    print("  distinctive:")
                    for M in MS:
                        print(f"  {M:<5d}" + "".join(f"{np.mean([res[str((M, f, rule, fam, s))]['ckpt'][ck]['distinctive'] for s in SEEDS]):14.2f}" for f in FRACS))
    print("DONE", flush=True)
