# EP V4 engineering-authority envelope successor Decision — 2026-08-22

## Verdict

**COMPLETE**, confined to envelope custody for Work
`lmw2-c941112bafbaf9be380c8a530c5292e3` at WorkSpec
`df93098ecae08d71b844ea3d52cf3c530a1516a6cc0efc3e448c0c34c2a42e86`.

This Decision grants custody only for the focused receipt root and
`experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`.
It grants no execution authority and makes no scientific claim.

## Sealed basis

- Candidate `bbbd3c3ffc8e4bebd1f52eb022b556485f09a61f76f8f689ba34abb5731781d0`
  binds commit `ba5ed879a2a3c98b36322f84b123fa1c9581f4ad`, tree
  `32e92bfc9e4ce65872dbf1f5c625ef9743647d9d`, and exact clean parent
  `8f05421d057324b995027610c2c1d78dfe544c5d`.
- The Candidate changes exactly two paths: one focused operational receipt and
  the engineering envelope. The successor envelope is 6,662 bytes at SHA-256
  `41c71eff19017f1d30320f024ae32689aba0ace385bbe73f0d8599727c47c221`,
  with embedded self-seal
  `94cc696c3cdaf964babe65d22a985d37583c999cd145ac2f9dedc99744645f78`.
- The envelope delta is confined to the runner binding, the unique reviewed
  source-custody successor tuple, and the derived self-seal. All claim, nonce,
  frozen-seed, launcher, preregistration, runtime, environment, launch-policy,
  failed-predecessor, formal-authority, base-authority, and non-runner binding
  fields remain frozen.
- The sealed producer receipt reports 36 hostile mutants and 18 runner tests as
  passing, with no nonce reveal, scientific seed instantiation, lease, output,
  result, or scientific Candidate. The Decision maker did not rerun it.
- Independent software Review
  `dc0adaaab31df6939db09ec2b87a31a792f42bb5de734f52ffa71d9c4710a84a`
  is **PASS** with no punches. Its seven attacks resist scope/lineage,
  file/self-seal, dependency, non-target drift, receipt/custody, no-science, and
  static-envelope-to-science substitutions.
- All three declared dependencies are complete and exact.
- WorkSpec, Candidate, and Review validate. The reviewed lineage is linear from
  current clean canonical `main`; the Work projection is clean, blocker-free,
  and `decision_pending`.

## Ruling and hard ceiling

The evidence is sufficient for the narrow engineering-envelope successor. No
P0 defect can fabricate, replace, lose, or self-authorize evidence within the
claim, and no claim-invalidating defect remains. P1/P2 possibilities are outside
this Decision under the declared stopping rule.

The custody grant is exactly the receipt root plus the single envelope source.
The envelope remains engineering-only: `execution_authorized=false`,
`scientific_seed_use_authorized=false`, and `credit=false` remain binding.

This Decision does **not** authorize a scientific Work, integration
authorization, nonce reveal, seed use, lease, output creation, RNG consumption,
scientific Candidate, scientific run, result interpretation, EP or physical
claim, Nursery or Living Mind claim, capability, safety, architecture credit,
or scientific credit.

The reviewed Candidate commit is the integration commit. Settlement may advance
canonical `main` only by a guarded compare-and-swap from its exact reviewed
parent, after detaching the main worktree, and must reattach a clean canonical
worktree at the resulting tip. Work stops there, before fresh scientific Work
`_002`.
