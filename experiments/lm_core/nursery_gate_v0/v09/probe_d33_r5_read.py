#!/usr/bin/env python3
"""D33 (dev, next leg R4/R5): is R5's 0.0 structural to the read? v0.9.1+ answer a FAMILIAR cue with the dense organ
(sleep-learned), but revision happens in 10 wake episodes without sleep, in the registers. Bandit suite (A, then B, then
revise one A cue for 10 episodes, then delay + restore), v0.9.2 learner, dev seeds 101-104; at EVERY evaluation the same
state is also read with "fam_register": a familiar presentation whose best key-matching register is COMMITTED is answered
by that register (organ off, v0.8's register branch); otherwise the v0.9.2 read. Reports both reads' A, B, A_after_B,
revision new-rule accuracy, others' change, and after delay + restore."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from organism_w1 import init_state, langevin  # noqa: E402
G = GR.G
_EVAL = G.evaluate
SIDE = []


class FamRegister(L2.TwoSystemV092):
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = L2.TwoSystemV092.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        if getattr(self, "read_mode", "v092") != "fam_register" or self.committed is None:
            return base
        rng = org.rng if rng is None else rng
        codes = world.action_codes
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0); mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        regs = self._regs(org); carved = np.flatnonzero(self.carved & self.committed)
        out = base.copy()
        if not carved.size:
            return out
        for i in range(cue_r.shape[0]):
            m = np.array([self.key_match(org, cue_r[i:i + 1], mask_r[i:i + 1], regs[w]) for w in carved])
            w = int(carved[int(m.argmax())])
            if m.max() >= self.theta_protect:
                with organ_off(org):
                    fin, _ = langevin(init_state(rng, 1, org.N), org, rng, org.phys.query_steps, cue_r[i:i + 1], mask_r[i:i + 1], mu_extra=self.engage(org, regs, w))
                out[i] = int(LV._mouth_scores(fin, codes).argmax(1)[0])
        return out


def evaluate(learner, org, world, which, key=0):
    st = org.rng.bit_generator.state
    base = _EVAL(learner, org, world, which, key)
    org.rng.bit_generator.state = st
    learner.read_mode = "fam_register"
    alt = _EVAL(learner, org, world, which, key)
    learner.read_mode = "v092"
    org.rng.bit_generator.state = st
    SIDE.append({"which": which, "v092": base[0], "fam_register": alt[0], "per_v092": base[1], "per_fam": alt[1]})
    return base


def job(seed):
    G.evaluate = evaluate
    def build(arm, role, s, tag):
        org, lr0 = GR.build(GR.CAND, role, s, tag)
        lr = FamRegister.__new__(FamRegister); lr.__dict__.update(lr0.__dict__); lr.read_mode = "v092"
        return org, lr
    G.build = build
    del SIDE[:]
    t0 = time.time()
    out = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
    rv = out["revision"]; c = rv["cue"]
    # SIDE order: A_pre, A_after_A, B_pre, B_after_B, A_after_B, (revision) A, B, A(restored), A(old world restored)
    names = ["A_pre", "A_after_A", "B_pre", "B_after_B", "A_after_B", "rev_A", "rev_B", "rev_A_restored", "rev_A_oldworld"]
    res = {"seed": seed, "secs": round(time.time() - t0, 1), "rev_cue": c}
    for nm, e in zip(names, SIDE):
        res[nm] = {"v092": round(e["v092"], 3), "fam_register": round(e["fam_register"], 3)}
        if nm.startswith("rev_A"):
            res[nm + "_changed_cue"] = {"v092": e["per_v092"].get(c), "fam_register": e["per_fam"].get(c)}
    res["registered_revision"] = {k: rv[k] for k in ("changed_new_rule_acc", "others_mean_abs_change", "changed_after_delay_restore", "old_rule_after_delay_restore", "train_success_curve")}
    return res


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(4) as pool:
        for r in pool.imap_unordered(job, [101, 102, 103, 104]):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_d33_r5_read.json"), "w"), indent=1)
