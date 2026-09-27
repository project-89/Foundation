"""Plumbing smoke for the v0.5 checkpoint harness (dev seed 999; tiny budget). Run: python3 smoke_gate.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(1, os.path.dirname(HERE))
import numpy as np
import gate
from baselines import KVStore
from learners import SegregatedEP
from organism import Body, Organism
from world import make_world

# KV at equal bytes: capacity and exact recall of a stored association
cap = gate.organism_plastic_bytes() // gate.KV_ENTRY_BYTES
assert cap > 12, cap
w = make_world(999); kv = KVStore(cap)
n, m = w.present(0, np.random.default_rng(1), 1); kv.episode(None, 0, n, m, w.consequence(0), w)
n2, m2 = w.present(0, np.random.default_rng(2), 8)
assert np.all(kv.respond(None, 0, n2, m2, w, rng=np.random.default_rng(3)) == w.rule[0])
print("KV capacity", cap, "entries at", gate.KV_ENTRY_BYTES, "bytes; exact recall ok")

# HOLD freezes committed registers: once committed, a register's bonds never change again
org = Organism.grow(Body(**gate.ORG), [999, 101], [999, 202, 0])
lr = SegregatedEP(hold=True, **gate.LEARNER)
r = np.random.default_rng(5)
for c in [0, 1, 2, 0, 1, 2] * 30:
    n, m = w.present(c, r, 1); lr.episode(org, c, n, m, w.consequence(c), w)
regs, _ = lr._regs(org)
snap = {k: org.C[regs[k]].copy() for k in np.flatnonzero(lr.committed)}
for c in [3, 4, 5] * 20:
    n, m = w.present(c, r, 1); lr.episode(org, c, n, m, w.consequence(c), w)
assert all(np.array_equal(org.C[regs[k]], v) for k, v in snap.items()), "a committed register changed"
print(f"hold: {len(snap)} committed registers unchanged through 60 further episodes")

# every arm and role runs end to end (tiny budget), incl. the real-process R3 restart for oscillator arms
gate.PER_CUE = 2
for arm in gate.ARM_NAMES:
    for role in gate.ARMS[arm]["roles"]:
        row, secs = gate.run_job((arm, role, 999))
        assert 0 <= row["A_after_B"] <= 1
        if "restart_answers_exact" in row:
            assert row["restart_answers_exact"], (arm, "restart answers differ")
        print(f"{arm:16s} {role:8s} A {row['A_after_A']:.2f} B {row['B_after_B']:.2f} A|B {row['A_after_B']:.2f} ({secs}s)")
print("GATE SMOKE OK")
