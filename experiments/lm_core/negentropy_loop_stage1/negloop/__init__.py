"""negloop: stage-1 prototype of the negentropy loop (oscillator body learning by a local rule).

Modules: api (Learner, ThermoLedger), body (Langevin phase body + ledger bookkeeping),
sampling (shared predict protocol), world (T1/T2/T3 tasks + exact Bayes), metrics,
learners (arms). See ../ARCHITECTURE.md.
"""
