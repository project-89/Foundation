"""The probe changes nothing: one short life (bandit training, evaluation, a rest, a kill-and-restart, evaluation) run
unprobed, probed, and probed in paced pieces must end in the same couplings, state and records, bit for bit. Run on the
plain living substrate (FEMSG) and on the self-moving one (adaptation on, the re-entrant beat on, so FatigueSubstrate's
chunks and the relay are exercised).
usage: python -m engine.selftest   (from lab/)
"""

from __future__ import annotations

import numpy as np

from . import NG  # noqa: F401
from . import probe as PR

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402

CASES = {
    "FEMSG (living substrate)": ("lv-resC-cal-L4-MV583-FEMSG", None),
    "FEMSGH (adaptation 0.65, beat kept g6, cancelled)": ("lv-resC-cal-L4-MV583-FEMSGH",
                                                          dict(relay_gain=6.0, relay_steps=400, relay_clamp=True,
                                                               relay_cancel=True, kappa=0.65)),
}


class _Pieces:
    piece = 20

    def tick(self, n, track):
        pass


def life(variant, mech):
    world = T.make_bandit_world(201)
    sc = T.make(201, variant, world)
    if mech:
        sc.relay_gain, sc.relay_steps = mech["relay_gain"], mech["relay_steps"]
        sc.relay_clamp, sc.relay_cancel = mech["relay_clamp"], mech["relay_cancel"]
        sc.sub.kappa, sc.sub.mode, sc.sub.tau_a, sc.sub.a = mech["kappa"], "mu", 10.0, None
    rng = np.random.default_rng([201, 7])
    GL.train(sc, world, world.cues("A")[:3], 3, rng, "bandit")
    T.CFG["eval_reps"] = 2
    acc, per = T.evaluate(sc, world, "A", 0)
    GL.delay(sc)
    sc = GL.restart(sc, [201, 303, 1])
    acc2, per2 = T.evaluate(sc, world, "A", 0)
    return sc, (acc, per, acc2, per2)


def same(a, b):
    sa, ra = a
    sb, rb = b
    checks = {"C": np.array_equal(sa.organism.C, sb.organism.C), "w": np.array_equal(sa.sub.w, sb.sub.w),
              "n_acc": np.array_equal(sa.n_acc, sb.n_acc), "carved": np.array_equal(sa.carved, sb.carved),
              "results": ra == rb}
    if hasattr(sa.sub, "a") and sa.sub.a is not None:
        checks["fatigue"] = np.array_equal(sa.sub.a, sb.sub.a)
    return checks


def main():
    ok_all = True
    for name, (variant, mech) in CASES.items():
        PR.install(None)
        base = life(variant, mech)
        probe = PR.Probe(stride=10)
        PR.install(probe)
        probed = life(variant, mech)
        n_frames = sum(1 for _ in [0])
        tr = probe.tracks[-1]
        paced = PR.Probe(stride=5, pacer=_Pieces())
        PR.install(paced)
        pieces = life(variant, mech)
        c1, c2 = same(base, probed), same(base, pieces)
        ok = all(c1.values()) and all(c2.values())
        ok_all &= ok
        print(f"{name}: probed {c1}; paced in pieces {c2}; track clock {tr.t} steps, {tr.n_episodes} episodes, "
              f"{tr.n_segments} segments -> {'IDENTICAL' if ok else 'DIFFERENT'}")
        del n_frames
    PR.install(None)
    print("SELFTEST", "PASSED" if ok_all else "FAILED")
    return ok_all


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
