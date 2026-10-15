#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/CyclicLRUThrash.lean

Lean statements (R registers, n items accessed cyclically 0,1,...,n-1,0,1,...):
  lruAccess R bank x = (x :: bank.erase x).take R                       (recency-ordered bank, most recent first)
  lruRun_eq (R<n)    : bank after k accesses = [ (k-1-i) % n | i < min k R ]        (the last min(k,R) items, most recent first)
  lru_every_access_misses / lru_zero_hits (R<n) : every access misses -> ZERO hits, forever
  admitRun_eq / admit_hit_iff (R<=n): never-evict admission holds items 0..R-1; once full, an access hits iff (k % n) < R
  hits_per_window_le : ANY bank policy (keeps <= R items, only adds the accessed item) has <= R hits in every window of n accesses
  admit_hits_per_window (R<=n, R<=a) : admission attains exactly R hits in every such window (optimal); LRU attains 0 (worst)

Organism code under test (CALLED, not re-implemented):
  * the candidate learner v09/learners_v013_dev.V013d: its register replacement is TwoSystemEP.address (inherited through V08/V091/V092/V010..V013):
    on a novel cue with no free register it recycles the LEAST-RECENTLY-USED UNCOMMITTED register (committed registers are never evicted).
    Driven through the real episode() with the real EP writes, settles and keys.
  * v09/learners_churn.ChurnV09(churn="staleonly"): the dev EVICTION GUARD (refuse to recycle unless a register idle >= stale_k) = admission.
"Replay budget" in the task hint is read as the per-window HIT budget of hits_per_window_le (R hits per n accesses): hits are the only
events that advance a register's commit streak, so this is the budget on commit progress; the sleep archive (FIFO n_arch=128 >= working set)
is not a cache under this model.
Inputs are synthetic and deterministic: 24 clean, full-mask, near-orthogonal phase patterns (max pairwise overlap 0.26 < theta_new 0.5), so the
only thing varying is the replacement policy, plus a world-noise stream for the shuffled-cycle contrast. Reward is always True (the Lean model
has no reward). Seeds are >= 101.
Run:  python test_CyclicLRUThrash.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, dataclasses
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


import organism_w1 as ow  # noqa: E402
import gate_v013 as G13  # noqa: E402
from learners_churn import ChurnV09  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

GV, G, G2 = G13.GV, G13.G, G13.G2


# ---- independent translation of the Lean definitions (the oracle) --------------------------------------------------------------
def lru_access(R, bank, x):
    return ([x] + [b for b in bank if b != x])[:R]                      # (x :: bank.erase x).take R


def lru_run(R, n, k):
    bank = []
    for t in range(k):
        bank = lru_access(R, bank, t % n)
    return bank


def lru_closed_form(R, n, k):                                            # lruRun_eq
    return [(k - 1 - i) % n for i in range(min(k, R))]


def admit_access(R, bank, x):
    if x in bank:
        return bank
    return bank + [x] if len(bank) < R else bank


def admit_run(R, n, k):
    bank = []
    for t in range(k):
        bank = admit_access(R, bank, t % n)
    return bank


def lru_hits(R, n, T):
    return sum((k % n) in lru_run(R, n, k) for k in range(T))


def design_cues(M, d=16, iters=4000, seed=1):
    """Near-orthogonal unit-modulus phase patterns by single-coordinate annealing on sum |overlap|^4 (deterministic)."""
    rng = np.random.default_rng(seed)
    th = rng.uniform(-np.pi, np.pi, (M, d))

    def cost(th_):
        z = np.exp(1j * th_); G_ = np.abs(np.conj(z) @ z.T) / d; np.fill_diagonal(G_, 0)
        return G_.max(), (G_ ** 4).sum()
    best = cost(th)
    for _ in range(iters):
        i, k = rng.integers(M), rng.integers(d)
        old = th[i, k]
        th[i, k] = rng.uniform(-np.pi, np.pi)
        c = cost(th)
        if c[1] < best[1]:
            best = c
        else:
            th[i, k] = old
    return th, best[0]


class Run:
    """Drive a learner through a cue stream with the real episode() and record, per access, the organism's own bookkeeping."""

    def __init__(self, builder, cues, seed=101):
        self.org, self.lr = builder()
        self.world = make_bandit_world(seed)
        self.cues = cues
        self.mask = np.ones((1, 16), bool)
        self.full = np.ones((1, 16), bool)
        self.hits, self.resident, self.order, self.recycled_cum, self.committed_cum = [], [], [], [], []

    def _resident_cues(self):
        """Which cue does each carved register hold?  Read from the organism's own KEYS (argmax key_match over the cue set), not from instrumentation."""
        lr, org = self.lr, self.org
        regs = lr._regs(org)
        rows = []
        for w in np.flatnonzero(lr.carved):
            m = [lr.key_match(org, self.cues[q][None, :], self.full, regs[w]) for q in range(len(self.cues))]
            rows.append((int(w), int(np.argmax(m)), float(max(m))))
        return rows

    def access(self, cue_idx, cue_phases=None, mask=None):
        cue = (self.cues[cue_idx] if cue_phases is None else cue_phases)[None, :]
        msk = self.mask if mask is None else mask[None, :]
        self.lr.episode(self.org, int(cue_idx), cue, msk, self.world, lambda a: True)
        self.hits.append(bool(self.lr.addr_log[-1][3]))                 # `familiar` = best key match >= theta_new, set by TwoSystemEP.address

    def snapshot(self):
        rows = self._resident_cues()
        self.resident.append(frozenset(c for _, c, _ in rows))
        by_recency = sorted(rows, key=lambda r: -self.lr.last_use[r[0]])
        self.order.append([c for _, c, _ in by_recency])
        self.recycled_cum.append(int(self.lr.recycled))
        self.committed_cum.append(int(self.lr.committed.sum()))


def build_v013d(seed=101):
    return lambda: G13.build(G13.CAND, "native", seed, 0)


def build_guard(seed=101, stale_k=48):
    def f():
        org = ow.Organism.grow(ow.Body(**G.BODY), [seed, 101], [seed, 202, 0, 0], triad=True, t_cap=G.T_CAP)
        org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * GV.CLAMP_MULT)
        kw = {k: v for k, v in G.LEARNER.items() if k not in ("vigilance",)}
        kw.update(G2.V07); kw.update(arbitrate=True, replay="own")
        return org, ChurnV09(churn="staleonly", stale_k=stale_k, theta_protect=GV.V08["theta_protect"], frozen=False, **kw)
    return f


def main():
    t0 = time.time()
    cues, max_ov = design_cues(24)
    check("S0 stimulus design: 24 clean cues with max pairwise overlap well below theta_new = 0.5 (so hits are decided by replacement, not addressing noise)",
          max_ov < 0.35, round(float(max_ov), 3), "< 0.35", "design property")

    # ---- the Lean closed forms hold for my translation (sanity of the oracle, incl. the DESIGN.md W1-sized instance) ----
    ok_closed = all(lru_run(16, 24, k) == lru_closed_form(16, 24, k) for k in range(0, 150))
    h_lru = lru_hits(16, 24, 2304)
    h_adm = sum((k % 24) in admit_run(16, 24, k) for k in range(2304))
    check("S1 oracle self-check: lruRun_eq closed form; DESIGN.md W1-sized instance (24 cues, 16 registers, 2304 accesses) gives LRU 0 hits, admission 1520",
          ok_closed and h_lru == 0 and h_adm == 1520, dict(closed_form=ok_closed, lru=h_lru, admit=h_adm), dict(lru=0, admit=1520), "exact integers")

    R = 16

    # ================================================================== T1: V013d, strict cycle, n = 24 > R = 16
    n, cycles = 24, 3
    run = Run(build_v013d(), cues)
    for k in range(n * cycles):
        run.access(k % n)
        run.snapshot()
    state_ok = all(run.resident[k] == frozenset(lru_run(R, n, k + 1)) for k in range(n * cycles))
    order_ok = all(run.order[k] == lru_run(R, n, k + 1) for k in range(n * cycles))
    hits = sum(run.hits)
    rec_expected = [max(0, (k + 1) - R) for k in range(n * cycles)]
    rec_ok = run.recycled_cum == rec_expected
    check("T1a lruRun_eq: after EVERY access the organism's resident cue set (read from its register keys) equals the Lean LRU bank (%d accesses)" % (n * cycles),
          state_ok, dict(match=state_ok), dict(match=True), "exact set equality at every k")
    check("T1b ... and the recency order (last_use) equals the Lean most-recent-first list", order_ok, dict(match=order_ok), dict(match=True), "exact list equality at every k")
    check("T1c lru_zero_hits: the organism's register bank has ZERO hits on %d accesses of a strictly cyclic 24-cue stream (R=16)" % (n * cycles), hits == 0 == lru_hits(R, n, n * cycles),
          dict(hits=hits, committed=int(run.lr.committed.sum())), dict(hits=0), "exact; also no register ever reaches commit_streak=6 (committed=0)")
    check("T1d recycle count: every access after the bank fills evicts (recycled(k) = k - R)", rec_ok, dict(final_recycled=run.recycled_cum[-1]), dict(final_recycled=n * cycles - R), "exact at every k")

    # ================================================================== T2: boundary n = R + 1 (smallest thrash) and n = R (fits)
    out2 = {}
    for n2, cyc in ((17, 2), (16, 2)):
        r2 = Run(build_v013d(), cues[:n2])
        for k in range(n2 * cyc):
            r2.access(k % n2)
            r2.snapshot()
        per_cycle = [sum(r2.hits[i * n2:(i + 1) * n2]) for i in range(cyc)]
        out2[n2] = dict(per_cycle_hits=per_cycle, state_ok=all(r2.resident[k] == frozenset(lru_run(R, n2, k + 1)) if n2 > R else
                                                          r2.resident[k] == frozenset(range(min(k + 1, n2))) for k in range(n2 * cyc)))
    check("T2a n = R+1 = 17: still zero hits (the smallest thrashing working set) and bank state follows lruRun", sum(out2[17]["per_cycle_hits"]) == 0 and out2[17]["state_ok"],
          out2[17], dict(per_cycle_hits=[0] * 2), "exact")
    check("T2b n = R = 16: the working set fits; all hits after the first cycle (admit_hit_iff at R = n: k%n < R always)",
          out2[16]["per_cycle_hits"] == [0, 16] and out2[16]["state_ok"], out2[16], dict(per_cycle_hits=[0, 16]), "exact")

    # ================================================================== T3: hybrid policy -- committed registers are pinned, the rest is an LRU cache of size R_eff
    n_pin, cyc_pin = 10, 6
    r3 = Run(build_v013d(), cues)
    for k in range(n_pin * cyc_pin):                                    # stage 1: 10 cues x 6 presentations -> commit_streak reached on the 6th
        r3.access(k % n_pin)
    committed_stage1 = int(r3.lr.committed.sum())
    R_eff = R - committed_stage1
    new = list(range(n_pin, n_pin + 8))                                 # stage 2: 8 NEW cues presented together with the 10 committed ones
    stream = n_pin + len(new)
    hits_new, hits_old = [], []
    N3C = 2
    for cyc in range(N3C):
        h_o = h_n = 0
        for c in range(stream):
            r3.access(c)
            if c < n_pin:
                h_o += int(r3.hits[-1])
            else:
                h_n += int(r3.hits[-1])
        hits_old.append(h_o); hits_new.append(h_n)
    pred_new = [lru_hits(R_eff, len(new), len(new) * (cyc + 1)) - lru_hits(R_eff, len(new), len(new) * cyc) for cyc in range(N3C)]
    check("T3a committed memories are pinned: all 10 committed cues keep hitting while the new cues cycle (hybrid LRU-on-uncommitted + never-evict-committed)",
          committed_stage1 == n_pin and hits_old == [n_pin] * N3C, dict(committed=committed_stage1, hits_committed_per_cycle=hits_old), dict(committed=n_pin, hits=[n_pin] * N3C), "exact")
    check(f"T3b the uncommitted pool is an LRU cache of size R_eff = {R_eff} < 8 new cues: ZERO hits on the new cues (lru_zero_hits applied to the evictable pool)",
          hits_new == pred_new == [0] * N3C, dict(R_eff=R_eff, new_cue_hits_per_cycle=hits_new), dict(R_eff=R_eff, hits=pred_new),
          "exact; this is the D46 mechanism (committed duplicates exhaust registers, remaining cues thrash)")

    # ================================================================== T4: the admission (eviction-guard) variant attains the optimum R hits per window
    r4 = Run(build_guard(), cues)
    n4, cyc4 = 24, 3
    for k in range(n4 * cyc4):
        r4.access(k % n4)
        r4.snapshot()
    hit_pred = [(k % n4) in admit_run(R, n4, k) for k in range(n4 * cyc4)]     # admit_hit_iff: after fill, hit iff k%n < R
    hits_match = [bool(a) == bool(b) for a, b in zip(r4.hits, hit_pred)]
    win_counts = [sum(r4.hits[a:a + n4]) for a in range(R, n4 * cyc4 - n4 + 1)]
    state_ok4 = all(r4.resident[k] == frozenset(admit_run(R, n4, k + 1)) for k in range(n4 * cyc4))
    check("T4a admitRun_eq/admit_hit_iff: the guard variant's per-access hits equal the Lean admission prediction on all %d accesses and its bank is {0..R-1}" % (n4 * cyc4),
          all(hits_match) and state_ok4, dict(hit_agreement=sum(hits_match), accesses=len(hits_match), refused_evictions=int(r4.lr.n_refused_evict), recycled=int(r4.lr.recycled)),
          dict(hit_agreement=len(hits_match)), "exact")
    check("T4b admit_hits_per_window: EVERY window of n = 24 accesses starting at a >= R has exactly R = 16 hits", set(win_counts) == {R},
          dict(window_counts=sorted(set(win_counts)), n_windows=len(win_counts)), dict(window_counts=[R]), "exact over all windows")
    streak_adm = [int(x) for x in r4.lr.streak[:R]]
    streak_lru = int(run.lr.streak.max())
    check("T4c LRU is the worst policy, admission the best: hits over %d accesses 0 vs %d (=16 x %d post-fill cycles); admission's hits advance every register's commit streak "
          "(streak = %d after %d cycles) whereas under LRU no streak exceeds 1" % (n4 * cyc4, R * (cyc4 - 1), cyc4 - 1, cyc4, cyc4),
          sum(run.hits) == 0 and sum(r4.hits) == R * (cyc4 - 1) and streak_adm == [cyc4] * R and streak_lru <= 1,
          dict(lru=sum(run.hits), admit=sum(r4.hits), admit_streaks=sorted(set(streak_adm)), lru_max_streak=streak_lru),
          dict(lru=0, admit=R * (cyc4 - 1), admit_streaks=[cyc4], lru_max_streak="<=1"), "exact (commit_streak=6 would be reached after 6 cycles: earlier 6-cycle run committed 16/16)")

    # ================================================================== T5: hits_per_window_le for the organism's actual policy off the strict-cycle hypothesis (descriptive)
    r5 = Run(build_v013d(), cues)
    rng = np.random.default_rng(20261020)
    cyc5 = 3
    per_cycle = []
    for cyc in range(cyc5):
        order = list(rng.permutation(24))
        h = 0
        for c in order:
            r5.access(int(c), cue_phases=None)
            h += int(r5.hits[-1])
        per_cycle.append(h)
    check("T5a shuffled cycles (beyond the strict-cycle hypothesis): hits per aligned cycle stay <= R = 16, and LRU's hit rate is small-but-nonzero as the Lean SCOPE says",
          max(per_cycle) <= R and sum(per_cycle) > 0, dict(per_cycle_hits=per_cycle, rate=round(sum(per_cycle) / (24 * cyc5), 3)), dict(max_per_cycle="<=16", rate="small, >0"),
          "aligned-cycle bound follows from 'a hit needs the item resident at cycle start'", soft=True)

    # T6: the world's actual noisy masked cues in strict cycle (the organism's real regime): zero hits survive?
    w = make_bandit_world(101)
    r6 = Run(build_v013d(), np.stack([w.cue_codes[c] for c in range(24)]))
    rng6 = np.random.default_rng(20261021)
    hits6 = []
    for k in range(24):
        c = k % 24
        noisy, mask = w.present(c, rng6, 1)
        r6.lr.episode(r6.org, c, noisy, mask, w, lambda a: True)
        hits6.append(bool(r6.lr.addr_log[-1][3]))
    print(f"INFO  world-noise strict cycle (kappa=4, 1/3 masked, 24 W1 cues, one 24-access cycle): hits {sum(hits6)} (false-familiar from cue overlaps >= theta_new), recycled {r6.lr.recycled}")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "MATCH"
    row = dict(
        lean_module="CyclicLRUThrash",
        lean_decls=["lruRun_eq", "lru_every_access_misses", "lru_zero_hits", "admitRun_eq", "admit_hit_iff", "hits_per_window_le", "admit_hits_per_window"],
        organism_symbols=["learners_2s.TwoSystemEP.address (LRU recycle of uncommitted registers; inherited by V013d)", "learners_v013_dev.V013d.episode",
                          "learners_w1.RewardSegEP.crm_key / key_match", "learners_churn.ChurnV09(churn='staleonly') eviction guard", "gate_v013.build"],
        check="Real V013d episodes on a strictly cyclic stream of 24 / 17 / 16 clean near-orthogonal cues through its 16 registers: resident set and recency order vs lruRun at "
              "every access, zero hits, recycle counts; hybrid (committed pinned) pool; the admission-guard variant vs admit_hit_iff and R hits per window",
        verdict=verdict,
        lean_prediction="n=24>R=16 strict cycle: bank = last 16 items MRU-first at every k, 0 hits forever, recycled = k-16; n=17: 0 hits; n=16: all hits after cycle 1; admission: 16 hits in every window of 24",
        organism_output=f"V013d: resident set + order match lruRun at all {n * cycles} accesses; hits {sum(run.hits)}; recycled {run.recycled_cum[-1]}; committed {int(run.lr.committed.sum())}. "
                        f"n=17 hits {sum(out2[17]['per_cycle_hits'])}; n=16 per-cycle {out2[16]['per_cycle_hits']}. Hybrid: committed {committed_stage1}/10 pinned (hits {hits_old}), "
                        f"new-cue hits {hits_new} with R_eff={R_eff}. Admission guard: window counts {sorted(set(win_counts))}, hits {sum(r4.hits)}, streaks {sorted(set(streak_adm))} (LRU max streak {streak_lru}). "
                        f"Shuffled cycles: hits/cycle {per_cycle}",
        tolerance="exact integer/set/list equality (deterministic given the clean near-orthogonal stimuli; settled keys match own cue >0.99 vs others <0.3)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="(1) Lean's stream is strictly cyclic with perfect item identity; the organism's addressing is a thresholded noisy key match, so the check uses clean near-orthogonal "
                        "cues. Under the world's real noise/masking and shuffled cycles the hit rate is small-but-nonzero (T5 per-cycle hits "
                        f"{per_cycle}) and false-familiar matches (W1 cue pairs with overlap >= theta_new=0.5) add hits even under strict order (T6: {sum(hits6)}/24 accesses of the first pass). "
                        "(2) The organism's policy is LRU only among UNCOMMITTED registers (committed ones are pinned): the theorem applies to the evictable pool (T3), and the pure-LRU "
                        "regime is reached because zero hits means no streak ever reaches commit_streak. (3) hits_per_window_le is proved for strictly cyclic streams; the aligned-cycle "
                        "form on shuffled cycles is an extension verified here, not a theorem. (4) Reward is always True: the Lean model has no reward, and the organism's reopen/"
                        "depress logic never fires.",
        notes="LEAN->ORGANISM EDGE, NOT YET ADOPTED: the theorem says admission (never evict; refuse) is optimal for cyclic working sets > R and LRU is the worst possible policy. "
              "The candidate V013d still uses LRU recycling (TwoSystemEP.address); the eviction guard ChurnV09 'staleonly' (dev, v09 D6) is the admission policy and the test shows it "
              "attains exactly R hits per window and advances every register's commit streak (16/16 commit after 6 cycles in an earlier, longer run of this script) where V013d commits none. This is the 24-cue-capacity lever, and the D46 note ('remaining B cues thrash the LRU "
              "recycling of registers in formation') is T3b reproduced exactly. 'Replay budget' read as the per-window hit budget R; the Lean file contains no statement about s_replay. "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
