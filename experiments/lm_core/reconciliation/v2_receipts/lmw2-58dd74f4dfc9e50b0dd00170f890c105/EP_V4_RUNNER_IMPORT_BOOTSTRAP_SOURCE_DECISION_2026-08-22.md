# EP V4 runner import-bootstrap source Decision — 2026-08-22

## Verdict

**COMPLETE**, confined to runner-source custody for Work
`lmw2-58dd74f4dfc9e50b0dd00170f890c105` at WorkSpec
`7cb537fc8248d440d59a7ea559ba8983cab6fea6571c5dfe55a183bf294dbfa5`.

This Decision grants custody only for the reviewed source successor in
`experiments/lm_core/two_slot_delay_covariance_v4/runner.py` and its focused
receipt directory. It grants no execution authority and makes no scientific
claim.

## Sealed basis

- Candidate `50c90c831ed3f8af8d9472137a61a7a04342eb6d93c2535bf0efc7151fe82925`
  binds commit `c43f645775cd3497270d1b5248f46c2bb1cf06e0`, tree
  `c1d98e3bd1c0933ffbf3a33a57e02730477362bb`, and sole parent
  `f479fd5823a7b8736143d0eb794aa09240ab50bb`.
- The Candidate changes exactly two paths: the focused operational receipt and
  `runner.py`. The runner change is the reviewed seven-line local import
  bootstrap from donor commit `04d9a963e29ca499729d927377dba7a4557af39d`;
  the resulting runner SHA-256 is
  `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b`.
- Independent software Review
  `6946e93932b88d3993f7ad5dea8888388d4d10e879557c628990eefcac5fe522`
  is **PASS** with no punches. Its six attacks reject substitution, scope
  widening, scar erasure, custody substitution, execution-gate crossing, and
  engineering-to-science promotion.
- The sealed operational command passed its eighteen tests and then exercised
  the unchanged launcher only far enough to fail closed at the expected static
  envelope-binding drift. It created no lease or scientific output. The
  Decision maker did not rerun it.
- The sole dependency is complete at Decision
  `86dfe87de0907c605ab899b1c73fe6e3dd079de8edc986cdf972bc2a21858b8e`.
- WorkSpec, Candidate, and Review validate; the Work projection is clean,
  blocker-free, and `decision_pending`.

## Ruling and hard ceiling

The evidence is sufficient for the narrow source-custody correction. No P0
defect can fabricate, replace, lose, or self-authorize evidence within this
claim, and no claim-invalidating defect remains. P1/P2 possibilities are outside
this Decision under the declared stopping rule.

This Decision does **not** authorize an engineering-envelope successor,
integration authorization, a lease, output creation, RNG consumption, a
scientific Candidate, a scientific run, result interpretation, scientific
credit, or any claim about EP, physical errors, memory, NPD, the Physical
Nursery, or capability. Those gates remain sealed.

The reviewed Candidate commit is the integration commit. Settlement may advance
canonical `main` only by a guarded compare-and-swap from its exact reviewed
parent, after detaching the main worktree, and must reattach a clean canonical
worktree at the resulting tip. Work stops there, before any envelope successor.
