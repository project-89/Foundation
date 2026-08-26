# Registration packet preflight exact-seven activation Decision

## Disposition

**COMPLETE**, bounded to claim
`registration-packet-preflight-exact-source-activation-only-v1` at Rung 0.

The sealed Candidate and independent PASS software Review support canonical activation of
exactly seven previously qualified donor postimages from commit
`6bc25604b0c4ac16494f489306b43a088c6dcb17`, tree
`b751fddeb6238991bfc973763341c3adcebf0079`, onto their exact parent preimages from
`29f5995d4d3df44180ec8d7df71efa72aa4e8abc`, tree
`85bc276f645543fdf72e318e07dadc819c168652`:

- `experiments/lm_core/RESEARCH_RUNTIME.md`
- `experiments/lm_core/command_center/hermes_adapter.py`
- `experiments/lm_core/command_center/research_runtime.py`
- `experiments/lm_core/tests/test_research_runtime.py`
- `experiments/lm_core/tests/test_work_objects.py`
- `foundationctl`
- `tests/test_foundationctl.py`

Their compact preimage/postimage inventory SHA-256 is
`8066b2938b0a5b1556c9f7f68c3df3310f4e832cc68b8f1efd6663cb9b5be7ee`.
This Decision activates those exact reviewed bytes and nothing broader.

## Evidence closure

- WorkSpec `054b55e1dcda6cc93c3a5a90354bed8352aeae189eaf2c8262ea3ce7cff0004c`,
  Candidate `6eedeedd52f8e0e7add142a6603c53ff75d706c0a9e0c76d39456c5cf3e51ba3`,
  and sole PASS software Review
  `2558041bbb65f961f002257f885242114ac555396f482337a5fbde58865f4074`
  form the exact causal closure for Work
  `lmw2-483d94dab98983b7421679365bb54302`.
- The sole dependency is COMPLETE source-qualification Decision
  `a101f7b31ff4a25f4ea3906e1008fb0c39d83bc049e3ff39e88977cb42a98f60`
  for Work `lmw2-339594872725deb8fe1cc416ee8b471e` / WorkSpec
  `317a171276b912cee8da9b3f96195cd2fe4cb12689c51a467c5f47e4ad0da859`.
- The Candidate binds clean-main parent
  `72b663e901b37d424cd84522149e0b6dbd489198`, tree
  `795a51ea948daeef3eb75d4b0282bbffb06eaffa`, and content commit
  `2ff990321e76d86ebec0dac96899de43f0258988`, tree
  `e3bf7912e8d1f54757a0041d67f25fabd47f910f`.
- Its complete diff is exactly the seven modified reviewed paths plus one added immutable
  focused receipt. The seven postimage hashes, byte counts, Git blobs, modes, donor
  ancestry, and canonical preimages were independently reconstructed by the Review.
- Receipt `ACTIVATE_REGISTRATION_PACKET_PREFLIGHT_EXACT_SEVEN_V1.operational.json` is
  8,722 bytes with SHA-256
  `669dba7b66e74afb6085e2f4a8488b449bc1eef198c19e5611432845a1a9656e`.
  It records exit zero, empty stderr, and untruncated stdout SHA-256
  `e13b2565da58e8f2e41739c89595506c6f0cd9fda499b45c134c654de864bedc`.
- The bound output reports exact source activation and PASS in 8.677938 seconds for
  62 invocations / 61 unique tests: six focused admission/runtime tests, 29 work-object
  tests, 15 Hermes-adapter tests, and 12 research-executor tests. Total producer custody
  was 78.065933 seconds inside the registered 360-second operator wall.
- Review custody closed at commit
  `d5f655cfdc8c68dffaca28de7198d5f0b2d60ff7`, tree
  `2ff90ae1f63eba987c01cb24b5937bb054141763`, and fast-forwarded cleanly to canonical
  main from the exact Candidate-parent authority line.

No test, broad validator, object check, source rewrite, experiment, scientific seed, or
Lean build was run in this Decision lane. Adjudication consumes the sealed evidence.

## Preserved scars

The research-runtime module remains a recorded 29/31 non-pass with two pre-existing
duplicate-WorkSpec errors for Work `lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b`, digests
`7c1bf5ba818fa82e5744080ba148c6bc5f7c3d5a8976f385ac9ec2d0e808d217` and
`ac3ae6d835363e323a3b9603a255b7e187d533616420722f9b2419fcd0de3d96`.
The broad `tests/test_foundationctl.py` audit remains a 600-second timeout, exit 124,
without a terminal summary. Neither surface was rerun or converted into green evidence.

The Review's sole official Candidate object-check attempt was stopped at 15 seconds with
no output and was not retried. Its independent bounded verifier passed after an initial
compact-JSON self-hash mismatch was corrected to Foundation stable pretty JSON; a separate
one-line timeout wrapper syntax error occurred before it invoked the official checker.
These events made no authority or product-byte mutation and remain explicit scars, not
positive evidence.

## Carried limitation and mandatory follow-up

Publication-time leaseability still checks the WorkSpec's ordinary launch role. The
optional scientific `--readiness-candidate` route instead selects builder custody and a
derived Candidate namespace. A future packet with exact role-local scopes can therefore
pass ordinary scientific registration while correctly failing closed at readiness launch.
Current `LM-CORE-RIG` has no role-local scope, and this Candidate explicitly does not add
that parity.

Before scientific-readiness publication is treated as generally registration-safe, a
separate bounded Work must exercise the combined readiness publication path under exact
per-role scopes and decide whether registration must prove both executor and builder-derived
routes leaseable. That follow-up is not a blocker to this exact ordinary-path activation.

## Hard ceiling

This grants no packet or policy-authority change, scientific retry, seed access, result,
theorem, formal claim, empirical claim, safety claim, Nursery or Living Mind capability,
architecture-rung credit, or broad runtime correctness. It does not erase either test scar
or qualify the excluded readiness-role parity seam.

## Independence

Decision maker `fresh-lm-core-evidence-adjudicator`, session
`20260826T074639Z-fresh-lm-core-evidence-adjudicator-b51be1a0`, is distinct from this
Work's author, Candidate producer, and software reviewer actors and sessions. No correction
or supersession edge is introduced.
