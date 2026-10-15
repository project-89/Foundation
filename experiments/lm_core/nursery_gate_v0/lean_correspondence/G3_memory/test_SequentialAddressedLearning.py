#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/SequentialAddressedLearning.lean

Lean statements (state w, unit orthonormal cues, delta update w' = w + eta (y - <w,c>) c):
  addressedDeltaUpdate_commute_of_orthogonal : updates on ORTHOGONAL cues commute exactly (any gains/targets)
  addressedDeltaUpdate_nonorthogonal_not_commute : hostile control, same cue + different targets do not commute
  addressedDelta_two_phase_exact             : unit-step A then orthogonal B keeps A exactly and corrects B exactly
  applyAddressedCorrections_preserves_of_not_mem / _recovers_mem / _recovers_all : a finite unit-step schedule over an orthonormal family
                                               recovers every scheduled target; later writes never erase it; repeated names re-assert the same target
  protectedInnovationCorrection_{exact_newCue,two_phase,protectedCue_eq} : gain (target - <state,new>)/||innov||^2 along the protected innovation
                                               gives EXACT new-cue correction with every protected readout retained; zero innovation -> no-op

Organism code under test (CALLED):
  * the learner's real register write learners_2s.TwoSystemEP.write (EP contrast on the register's own bonds), crm_key, engage (gated engagement,
    learners_v011_dev.V011d / v012 gate_writes) from the candidate V013d, driven with the learner's own settles;
  * the real episode() loop for the "matched success writes nothing" gate (committed register);
  * the dense organ carrier (organism_w1.triple_moments / triad_drift / project_T) for the orthonormal-schedule and protected-correction statements.
Run:  python test_SequentialAddressedLearning.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, copy
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
sys.path[:0] = [SNAP + "/v09", SNAP + "/v08", SNAP + "/two_system", SNAP + "/w1", SNAP]
import numpy as np  # noqa: E402

CHECKS = []


def check(name, ok, observed, predicted, tol, note="", soft=False):
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note, soft=soft))
    print(("PASS " if ok else ("WARN " if soft else "FAIL ")) + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    x = float(x)
    return float(np.round(x, nd)) if abs(x) > 1e-3 or x == 0 else float(f"{x:.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, project_T  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY, NPAIR = 64, 120


class Reg:
    """A fresh V013d organism + learner with helpers to carve/write/read registers using the learner's own methods."""

    def __init__(self, seed=101, gated=True):
        self.org, self.lr = G13.build(G13.CAND, "native", seed, 0)
        self.world = make_bandit_world(seed)
        self.codes = self.world.action_codes
        self.regs = self.lr._regs(self.org)
        self.lr.last_use = np.zeros(len(self.regs), int)
        self.B = self.lr.reps
        self.gated = gated
        self.full = np.ones((1, 16), bool)

    def mu(self, w):
        return self.lr.engage(self.org, self.regs, w) if self.gated else V.V010z4.engage(self.lr, self.org, self.regs, w)

    def cue(self, c):
        return np.repeat(self.world.cue_codes[c][None, :], self.B, 0), np.repeat(self.full, self.B, 0)

    def carve(self, w, c, seed):
        cb, mb = self.cue(c)
        r = np.random.default_rng(seed)
        with organ_off(self.org):
            free, _ = V.langevin(ow.init_state(r, self.B, self.org.N), self.org, r, V.STEPS, cb, mb, mu_extra=self.mu(w))
            self.lr.n_acc[w] = 0
            self.lr.crm_key(self.org, free, self.regs[w], w)
        self.lr.carved[w] = True

    def write(self, w, c, action, seed):
        """One real EP register write: a fresh settle from the CURRENT state, then learners_2s.TwoSystemEP.write toward codes[action]."""
        cb, mb = self.cue(c)
        r = np.random.default_rng(seed)
        mu = self.mu(w)
        with organ_off(self.org):
            free, _ = V.langevin(ow.init_state(r, self.B, self.org.N), self.org, r, V.STEPS, cb, mb, mu_extra=mu)
            self.org.rng = np.random.default_rng(seed + 7)
            self.lr.write(self.org, free, self.regs[w], cb, mb, self.codes[action], +1.0, mu)

    def read(self, w, c, seed, n=None):
        """The register's own engaged, organ-off read of its cue. Returns (final states, mean mouth scores)."""
        n = n or self.B
        cb, mb = np.repeat(self.world.cue_codes[c][None, :], n, 0), np.repeat(self.full, n, 0)
        r = np.random.default_rng(seed)
        with organ_off(self.org):
            fin, _ = V.langevin(ow.init_state(r, n, self.org.N), self.org, r, self.org.phys.query_steps, cb, mb, mu_extra=self.mu(w))
        return fin, LV._mouth_scores(fin, self.codes).mean(0)


def main():
    t0 = time.time()
    world = make_bandit_world(101)
    acts = [int(world.rule[c]) for c in range(8)]

    # ------------------------------------------------------------------ S1: writes into different registers commute (gated) -- and not (quench-only)
    def run_order(order, gated):
        rg = Reg(gated=gated)
        for step in order:
            rg.carve(step["w"], step["c"], 500 + step["w"])
        for k in range(3):
            for step in order:
                rg.write(step["w"], step["c"], step["a"], 1000 * step["w"] + k)
        return rg.org.C.copy()

    A = dict(w=0, c=0, a=acts[0]); Bs = dict(w=1, c=1, a=acts[1])
    C_AB, C_BA = run_order([A, Bs], True), run_order([Bs, A], True)
    # NOTE: carve order is also swapped; per-write RNG seeds depend only on (register, round), so any difference is due to ORDER of the writes themselves.
    d_commute = np.abs(C_AB - C_BA).max()
    check("S1a addressedDeltaUpdate_commute_of_orthogonal: real EP register writes into two different registers commute exactly (gated engagement)",
          d_commute == 0.0, fl(d_commute), 0.0, "bit-exact: disjoint support + gated settles + identical RNG stream per write")
    C_AB_q, C_BA_q = run_order([A, Bs], False), run_order([Bs, A], False)
    d_q = np.abs(C_AB_q - C_BA_q).max()
    check("S1b ... but NOT with quench-only engagement (pre-V011d): the same two writes no longer commute", d_q > 1e-6, fl(d_q), "> 0",
          "documents what gating buys; the quenched register still relays the other write", soft=True)

    # ------------------------------------------------------------------ S2: hostile control -- same register, different targets: order matters
    def run_same(order):
        rg = Reg()
        rg.carve(0, 0, 500)
        for k, a in enumerate(order):
            rg.write(0, 0, a, 2000 + k)
        return rg.org.C.copy()
    a1, a2 = acts[0], (acts[0] + 1) % 4
    d_nc = np.abs(run_same([a1, a2]) - run_same([a2, a1])).max()
    check("S2 addressedDeltaUpdate_nonorthogonal_not_commute: two writes to the SAME register with different targets do not commute", d_nc > 1e-3,
          fl(d_nc), "> 0", "order of writes changes the final coupling (Lean's hostile witness)")

    # ------------------------------------------------------------------ S3/S4: finite schedule over 6 registers: earlier targets recovered, never erased
    rg = Reg()
    sched = list(range(6))
    snap_state, own_score = {}, {}
    for w in sched:                                                     # schedule: carve+write each register in turn, 5 EP writes each
        rg.carve(w, w, 500 + w)
        for k in range(5):
            rg.write(w, w, acts[w], 3000 + 10 * w + k)
        snap_state[w] = rg.read(w, w, 99, n=16)[0]                      # its engaged read right after its own writes (fixed RNG)
        own_score[w] = float(rg.read(w, w, 98, n=32)[1][acts[w]])
    identical = {w: bool(np.array_equal(snap_state[w], rg.read(w, w, 99, n=16)[0])) for w in sched}
    check("S3 applyAddressedCorrections_preserves/recovers_mem: after ALL later writes, every earlier register's engaged read is bit-identical to right after its own writes",
          all(identical.values()), identical, {w: True for w in sched}, "exact (gated engagement, identical RNG)")
    final_acc = {w: float(np.mean(LV._mouth_scores(rg.read(w, w, 777 + w, n=32)[0], rg.codes).argmax(1) == acts[w])) for w in sched}
    print(f"INFO  per-register accuracy of its own scheduled target after the full schedule (32 settles): { {w: round(a, 2) for w, a in final_acc.items()} }; "
          f"mean target mouth score {np.mean(list(own_score.values())):.3f}")
    check("S4 applyAddressedCorrections_recovers_all (plasticity half): each scheduled register ends up decoding its own target on most settles (a unit step is exact in Lean; "
          "EP steps are gradual)", np.mean(list(final_acc.values())) >= 0.6 and min(final_acc.values()) >= 0.3,
          dict(mean_acc=fl(np.mean(list(final_acc.values()))), min_acc=fl(min(final_acc.values()))), dict(Lean=1.0, organism=">=0.6 mean"),
          "statistical: 6 registers x 32 settles; organism needs ~5 gradual writes where Lean needs one unit step", soft=True)

    # ------------------------------------------------------------------ S5: 'zero error -> zero write' realized by the success gate (committed register)
    rg = Reg()
    changes = []
    cue0 = world.cue_codes[0][None, :]
    for k in range(10):
        C_before = rg.org.C.copy()
        rg.lr.episode(rg.org, 0, cue0, rg.full, world, lambda a: True)
        changes.append(float(np.abs(rg.org.C - C_before).max()))
    committed_at = int(rg.lr.streak[0])
    first_quiet = next((i for i in range(len(changes)) if all(c == 0.0 for c in changes[i:])), None)
    check("S5 repeated names re-assert, they do not accumulate: once the register is committed, a rewarded success leaves the coupling BIT-IDENTICAL (matched_success_no_permission)",
          rg.lr.committed[0] and first_quiet is not None and first_quiet <= 6, dict(first_quiet_episode=first_quiet, streak=committed_at, per_episode_max_dC=[fl(c) for c in changes]),
          dict(quiet_from="commit_streak=6 or earlier"), "exact 0.0 from the commit episode onward")

    # ------------------------------------------------------------------ S7: composed sequence  A -> restart -> B -> restart -> retest A (the Lean two-phase statement through byte-exact checkpoints)
    rg = Reg()
    rg.carve(0, 0, 500)
    for k in range(5):
        rg.write(0, 0, acts[0], 3000 + k)
    readA_before = rg.read(0, 0, 99, n=16)[0]
    rg.org = ow.Organism.from_checkpoint(rg.org.checkpoint_bytes())              # restart 1: organism_w1.Organism checkpoint round trip (C, T, rng, body, physics)
    rg.carve(1, 1, 501)
    for k in range(5):
        rg.write(1, 1, acts[1], 3010 + k)
    rg.org = ow.Organism.from_checkpoint(rg.org.checkpoint_bytes())              # restart 2
    readA_after = rg.read(0, 0, 99, n=16)[0]
    accB = float(np.mean(LV._mouth_scores(rg.read(1, 1, 31, n=32)[0], rg.codes).argmax(1) == acts[1]))
    check("S7 composed sequence A -> restart -> B -> restart -> retest A: A's engaged read is bit-identical after B was learned across two byte-exact checkpoint restarts "
          "(addressedDelta_two_phase_exact, retention half), and B is learned", np.array_equal(readA_before, readA_after) and accB >= 0.6,
          dict(A_read_identical=bool(np.array_equal(readA_before, readA_after)), B_accuracy=fl(accB)), dict(A_read_identical=True, B_accuracy=">=0.6"),
          "exact for A (gated engagement; Organism.from_checkpoint restores C exactly); B statistical (32 settles)")

    # ------------------------------------------------------------------ S6: dense organ carrier: orthonormal schedule, repeated names, protected correction
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    phi8 = z8[:, IU] * z8[:, JU]
    rng = np.random.default_rng(20261022)
    y8 = rng.uniform(-1, 1, size=(8, 16))

    def st(zz, yy=None):
        w = np.zeros(zz.shape[:-1] + (N_BODY,), complex); w[..., P] = zz
        if yy is not None:
            w[..., L] = yy
        return w

    T = np.zeros((16, NPAIR), complex)
    sched8 = list(rng.permutation(8))
    ok_rec, hist = True, []
    for step, e in enumerate(sched8):                                   # unit-step schedule: one Hebbian write per cue, organism's own estimator
        T = T + triple_moments(st(z8[e][None], y8[e][None])[None]) / NPAIR
        R = triad_drift(st(z8[sched8[:step + 1]]), T)[0]
        ok_rec &= bool(np.abs(R.real - y8[sched8[:step + 1]]).max() < 1e-12)
    check("S6a unit-step schedule over 8 orthonormal pair-feature cues on the dense carrier: after every prefix all written targets read back exactly (recovers_all, no erasure)",
          ok_rec, ok_rec, True, "<1e-12 at every prefix", )
    T_rep = T + triple_moments(st(z8[sched8[0]][None], y8[sched8[0]][None])[None]) / NPAIR      # re-write an already-written name
    R_rep = triad_drift(st(z8[sched8[0]][None]), T_rep)[0][0].real
    print(f"INFO  repeated name on the carrier: readout {np.round(R_rep[:3], 3)} vs target {np.round(y8[sched8[0]][:3], 3)} -> ratio {np.mean(R_rep / y8[sched8[0]]):.3f} "
          f"(Lean's delta rule: 1.0; a raw Hebbian/EP write accumulates)")
    check("S6b raw carrier write is NOT idempotent (Lean's delta rule is): re-writing a name doubles its payload", abs(np.mean(R_rep / y8[sched8[0]]) - 2.0) < 1e-9,
          fl(np.mean(R_rep / y8[sched8[0]])), 2.0, "exact", soft=True)

    # protected correction realizability on the carrier (the Lean construction, evaluated through the organism's own readout path).
    # Readout functional of cue c on a T row t:  r(c) = sum_p t_p phi_c,p = sqrt(120) <g_c, t>,  g_c := conj(phi_c)/sqrt(120) (unit), <a,b> = sum conj(a) b.
    w101 = make_bandit_world(101)
    z = np.exp(1j * w101.cue_codes[:24])
    g = np.conj(z[:, IU] * z[:, JU]) / math.sqrt(NPAIR)
    Qm, _ = np.linalg.qr(g[:6].T)                                       # orthonormal basis (columns) of the 6 protected readout functionals
    e_k = Qm[:, :6].T
    innov = g[6] - (np.conj(e_k) @ g[6]) @ e_k                          # Lean protectedInnovation = newCue - sum_k <e_k,newCue> e_k
    e_norm2 = float(np.vdot(innov, innov).real)
    pay6 = np.exp(1j * w101.action_codes[[w101.rule[c] for c in range(6)]])
    T0 = triple_moments(st(z[:6], pay6)[None]) * (6.0 / NPAIR)          # protected memory of cues 0..5 (organism's own estimator)
    zt = z[6]
    target = np.exp(1j * w101.action_codes[w101.rule[6]])              # desired readout of the new cue on the 16 outputs
    r_new0 = triad_drift(st(zt[None]), T0)[0][0]
    r_dir = triad_drift(st(zt[None]), np.tile(innov[None, :], (16, 1)))[0][0]      # readout of the new cue per unit write along the innovation (organism readout)
    check("S6c0 protectedInnovation_newCue_readout_eq_norm_sq through triad_drift: unit write along the innovation reads sqrt(120)*||innov||^2 at the new cue",
          np.abs(r_dir - math.sqrt(NPAIR) * e_norm2).max() < 1e-12, fl(np.abs(r_dir - math.sqrt(NPAIR) * e_norm2).max()), 0.0, "<1e-12")
    gain = (target - r_new0) / r_dir                                    # exact-correction gain (target - readout)/||innov||^2 in the organism's readout units
    T2 = T0 + gain[:, None] * innov[None, :]
    R_prot0 = triad_drift(st(z[:6]), T0)[0]
    err_prot = np.abs(triad_drift(st(z[:6]), T2)[0] - R_prot0).max()
    err_new = np.abs(triad_drift(st(zt[None]), T2)[0][0] - target).max()
    check("S6c protectedInnovationCorrection_two_phase realized on the organism's carrier: gain along the protected innovation retains all 6 protected readouts and hits the new target exactly",
          err_prot < 1e-12 and err_new < 1e-12, dict(protected_change=fl(err_prot), new_cue_error=fl(err_new), innovation_energy=fl(e_norm2)),
          dict(protected_change=0.0, new_cue_error=0.0), "<1e-12 (the Lean construction evaluated through triad_drift; V013d itself never builds it)")
    # contrast: the organism's own unprojected Hebbian write of the same cue displaces the protected readouts
    T3 = T0 + triple_moments(st(zt[None], target[None])[None]) / NPAIR
    leak_unproj = np.abs(triad_drift(st(z[:6]), T3)[0] - R_prot0).max()
    print(f"INFO  innovation energy ||innov||^2 = {e_norm2:.3f} of a unit cue; unprojected Hebbian write of the same cue displaces protected readouts by up to {leak_unproj:.4f} (innovation write: {err_prot:.1e})")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"
    row = dict(
        lean_module="SequentialAddressedLearning",
        lean_decls=["addressedDeltaUpdate_commute_of_orthogonal", "addressedDeltaUpdate_nonorthogonal_not_commute", "addressedDelta_two_phase_exact",
                    "applyAddressedCorrections_preserves_of_not_mem", "applyAddressedCorrections_recovers_mem", "applyAddressedCorrections_recovers_all",
                    "protectedInnovationCorrection_exact_newCue", "protectedInnovationCorrection_two_phase", "protectedInnovationCorrection_protectedCue_eq"],
        organism_symbols=["learners_2s.TwoSystemEP.write / learners_w1.RewardSegEP.crm_key", "learners_v011_dev.V011d.engage + learners_v012_dev.V012a (gated writes)",
                          "learners_v013_dev.V013d.episode (success gate of a committed register)", "organism_w1.triple_moments / triad_drift / project_T"],
        check="Real EP register writes: different registers commute bit-exactly (gated), same-register/different-target writes do not; a 6-register schedule keeps every earlier "
              "register's engaged read bit-identical; the composed sequence A -> restart -> B -> restart -> retest A (byte-exact checkpoints) keeps A bit-identical; committed-register "
              "success writes nothing; dense-carrier orthonormal schedule recovers all targets; protected-innovation correction realized on the carrier",
        verdict=verdict,
        lean_prediction="orthogonal-cue updates commute exactly; A kept exactly after B; schedule recovers every target with no erasure; repeated names re-assert; protected correction "
                        "exact on the new cue and exact retention on the old",
        organism_output=f"S1a commute diff {fl(d_commute)} (quench-only {fl(d_q)}); S2 same-register order diff {fl(d_nc)}; S3 earlier reads identical {all(identical.values())}; "
                        f"S4 own-target accuracy mean {np.mean(list(final_acc.values())):.2f} (min {min(final_acc.values()):.2f}); S5 write-quiet from episode {first_quiet}; "
                        f"S7 A->restart->B->restart->retest A bit-identical {bool(np.array_equal(readA_before, readA_after))} (B accuracy {accB:.2f}); S6a carrier schedule exact {ok_rec}; raw carrier re-write ratio {np.mean(R_rep / y8[sched8[0]]):.2f} (not idempotent); S6c protected correction on carrier "
                        f"protected change {fl(err_prot)} / new error {fl(err_new)}; unprojected write leak {fl(leak_unproj)}",
        tolerance="bit-exact (0.0) for gated register identities (same RNG stream); 1e-12 for carrier algebra; accuracy >=0.6 mean (statistical, 6x32 settles)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="(1) Lean's update is a unit-step delta rule (exact one-step correction, idempotent re-assertion); the organism's register write is a gradual EP contrast "
                        "(about 5 writes to reach ~0.9 target score) and a raw carrier write accumulates. Idempotence/'no write at zero error' is supplied by the success GATE of a "
                        "committed register, not by an error term. (2) Orthogonal cues are realized by SEGREGATION (disjoint bonds + gated engagement), not by orthonormal sensory "
                        "codes; commutation/retention are exact only because gating removes other registers from the settle (quench-only fails S1b). (3) The learner never builds the "
                        "protected-innovation correction: S6c evaluates the Lean construction through the organism's own readout path to show the carrier can host it.",
        notes=f"Strong parts (exact): commutation, no-erasure and idempotence-by-gate. The unit-step exact correction and the protected-innovation gain are NOT what the organism runs. "
              f"{n_pass}/{len(CHECKS)} sub-checks pass (soft descriptive ones included); runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
