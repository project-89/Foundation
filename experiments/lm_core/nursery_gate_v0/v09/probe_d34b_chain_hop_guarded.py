#!/usr/bin/env python3
"""D34b = D34 with the hop admitted only when the cue itself is UNFAMILIAR (a known cue is answered directly). D34 (dev, next leg R6): CHAINING by OUTPUT-TO-CUE RE-ADDRESSING (canon: BoundedSuccessorActuation hop/safeHop with
margin admission). Read for any cue c: (1) settle on c with its best key-matching carved register engaged (organ off,
cue clamped) and take the output phases as a pattern p; (2) ADMIT the hop iff p, read as a full cue, is FAMILIAR
(best prototype match >= theta_fam, the archive-derived threshold); (3) if admitted, answer with the normal read of p as
the cue; otherwise the normal read of c. A' (observe x->o on the output) is held in registers; B' (o -> a) in the
memorizer/prototypes. Chain suite (CHAIN, A_ONLY, B_ONLY), v0.9.2 learner, dev seeds 101-104; hop and plain reads on
the same trained states."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v091 as L91  # noqa: E402
import learners_v092 as L2  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from organism_w1 import L, init_state, langevin  # noqa: E402
G = GR.G
_EVAL = G.evaluate
SIDE = []


class Hop(L2.TwoSystemV092):
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        if getattr(self, "read_mode", "plain") != "hop" or self.P_unit is None or self.committed is None:
            return L2.TwoSystemV092.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        rng = org.rng if rng is None else rng
        C, M = np.atleast_2d(cue), np.atleast_2d(mask)
        regs = self._regs(org); carved = np.flatnonzero(self.carved)
        out = []
        for i in range(C.shape[0]):
            c1, m1 = C[i:i + 1], M[i:i + 1]
            ans = None
            u0 = L91.unit_obs(c1[0], m1[0])
            cue_fam = float(np.abs(self.P_unit.conj() @ u0).max()) >= self.theta_fam      # the cue itself is known
            if carved.size and not cue_fam:
                km = np.array([self.key_match(org, c1, m1, regs[w]) for w in carved]); w = int(carved[int(km.argmax())])
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 4, org.N), org, rng, org.phys.query_steps, np.repeat(c1, 4, 0), np.repeat(m1, 4, 0), mu_extra=self.engage(org, regs, w))
                p = np.angle(np.exp(1j * np.angle(fin[:, L])).mean(0))
                fam = float(np.abs(self.P_unit.conj() @ L91.unit_obs(p, np.ones(16, bool))).max())
                self.hop_log = getattr(self, "hop_log", []) + [fam >= self.theta_fam]
                if fam >= self.theta_fam:
                    ans = int(L2.TwoSystemV092.respond(self, org, None, p[None], np.ones((1, 16), bool), world, reps=1, rng=rng)[0])
            if ans is None:
                ans = int(L2.TwoSystemV092.respond(self, org, cue_idx, c1, m1, world, reps=1, rng=rng)[0])
            out.append(ans)
        return np.array(out)


def evaluate(learner, org, world, which, key=0):
    st = org.rng.bit_generator.state
    base = _EVAL(learner, org, world, which, key)
    org.rng.bit_generator.state = st
    learner.read_mode, learner.hop_log = "hop", []
    hop = _EVAL(learner, org, world, which, key)
    admitted = float(np.mean(learner.hop_log)) if learner.hop_log else 0.0
    learner.read_mode = "plain"; org.rng.bit_generator.state = st
    SIDE.append({"which": which, "plain": base[0], "hop": hop[0], "admitted": admitted})
    return base


def job(args):
    suite, seed = args
    G.evaluate = evaluate
    def build(arm, role, s, tag):
        org, lr0 = GR.build(GR.CAND, role, s, tag)
        lr = Hop.__new__(Hop); lr.__dict__.update(lr0.__dict__); lr.read_mode = "plain"
        return org, lr
    G.build = build
    del SIDE[:]
    t0 = time.time()
    if suite == "chain":
        G.suite_chain(GR.CAND, "native", seed, G.CFG["per_cue"])
        names = [f"{v}_{w}" for v in ("CHAIN", "A_ONLY", "B_ONLY") for w in ("x", "o")]
    elif suite == "bandit":
        G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
        names = ["A_pre", "A", "B_pre", "B", "A_after_B", "rev_A", "rev_B", "rev_A_restored", "rev_A_old"]
    else:
        G.suite_factor(GR.CAND, "native", seed, G.CFG["per_cue"], suite)
        names = ["train_pre", "test_pre", "train", "test"]
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **{n: {k: round(e[k], 3) for k in ("plain", "hop", "admitted")} for n, e in zip(names, SIDE)}}


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, [(s_, sd) for s_ in ("chain", "G2", "bandit") for sd in (101, 102, 103, 104)]):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_d34b_chain_hop_guarded.json"), "w"), indent=1)
