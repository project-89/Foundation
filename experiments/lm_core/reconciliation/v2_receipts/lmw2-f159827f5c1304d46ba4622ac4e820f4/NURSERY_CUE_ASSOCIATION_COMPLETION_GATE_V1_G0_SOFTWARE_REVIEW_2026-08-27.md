# Nursery cue-association completion gate v1 g0 — software review

Verdict: **PASS**

This is the sole fresh, independent, static SOFTWARE Review of Candidate
`f240d8f340cac6aae1396b5e1b011e5652572025ea9cc3d9221b1e76bf5d1b54`
for Work `lmw2-f159827f5c1304d46ba4622ac4e820f4`, generation 0, under
WorkSpec `f24002aec53533e31251fc3596d701c4f73e48e2f2e756e7f26bc88644c85190`.
The reviewer is `fresh-lm-core-software-referee`, session
`20260827T100605Z-fresh-lm-core-software-referee-2abac6e7`, in the packet-assigned
`built_rig_referee` role. The producer is `codex-retention-builder-v1-4`,
session `20260827T100140Z-codex-retention-builder-v1-4-fc0e564f`; actor, role,
and session are distinct.

## Exact target and transaction

The Candidate binds commit/tree
`ef94a04a7e3791c02470ec5d1be1cd111ba1dd71` /
`f81dd59199972e7d74ed9c80be5aa68c1c871842`. Its sole parent is exact clean
canonical-main commit/tree `91550137a3183458ed582f8d158a27ed6c541021` /
`87f3722ade6deec2dd63e51f4d06e4f65f3f0075`. The Candidate object was
published at `e72c0ab871983b27a341eb787ad7293c47b7c379`, tree
`fbbea40c1ad4cf20d2d9eb8cdf0c44bfd8aee20d`, and the producer closed cleanly
at commit/tree `750a70d14530039beaf976cfde5c54d4089ea5a3` /
`264cd78c94e0ccf0431d2bd4ca5695b8bf7e3202`.

The exact Candidate diff is nine additions: eight donor postimages totaling
220,825 bytes and one 2,872-byte operational receipt. No pre-existing source,
test, packet, policy, registry, or generated-view byte is modified.

| Postimage | Bytes | SHA-256 |
|---|---:|---|
| `nursery_cue_association_completion_gate_v1/README.md` | 1,891 | `c0c0073d032e9fdc442fc111d2eaf185d0f046a5bca50d688cf0b80fb3e8132e` |
| `nursery_cue_association_completion_gate_v1/__init__.py` | 51 | `3ebe76aee6b4d5e2d5a14b65b3c817274ab2e23c4fc37b50c4ceb9c517454a1c` |
| `nursery_cue_association_completion_gate_v1/diagnostic_summary.json` | 144,421 | `f45bf5e635af82e495575a3cc6392a6ee1a4fb02ab331781c2826c061fbb767c` |
| `nursery_cue_association_completion_gate_v1/model.py` | 40,703 | `2548d99fb06680a9cf70241c1aabbc63b8528b0eaa7839fc9944b86046c34be3` |
| `nursery_cue_association_completion_gate_v1/runner.py` | 6,635 | `ff99217e87f718c67b54dfd5c10e88dea851a8ba5b33e6bee2f18d40e26a7034` |
| `nursery_cue_association_completion_gate_v1/source_contract_check.py` | 12,400 | `9490317a8f67e7ae77c532273d15f5a4d1b814c4d649c856737602761906f822` |
| `NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1_DESIGN_2026-08-27.md` | 5,714 | `00df5efef89ddd958238b71b99af26f4f771139c0d0c5b90fd9d012ac366fe6e` |
| `test_cue_association_completion_gate.py` | 9,010 | `f3f277957cbf1bc81f767370627acced2595575baac6b44648df87cb021de0f6` |

The composed donor is commit `3b271027b2f246ad7c2dc56a065e4b470687ca3b`,
with sole parent `03073c4c6892cecb90ad721773b7d6b35c4db06d` and tree
`ae4c29a4926545a957875287c5de258b75dfe66a`; it contains exactly those eight
additions. The common qualification transaction is content-bound at SHA-256
`b49175503ddccc6fb471748b5899c7aeff3b22e95a5978aa3a6bb5882181dca2`.
Its exact-Python launcher is bound at
`1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`.
Static inspection confirms the transaction enforces declared base and donor,
sorted unique paths, clean source and destination states, exact postimages, the
one named focused command, cache-census preservation, and absence of staged,
unstaged, or untracked scope escape.

## Preserved operational receipt

The ninth addition is
`QUALIFY_ACTIVATE_CUE_ASSOCIATION_COMPLETION_GATE_V1.g0.f24002aec53533e31251fc3596d701c4f73e48e2f2e756e7f26bc88644c85190.operational.json`,
2,872 bytes, SHA-256
`1708b07357734b9edab83a3a218fb22dee5eb7f843c446aef64799453625bdd2`.
It binds the exact WorkSpec command (`argv` SHA-256
`2f22e0ba6bd5b5966ed7a6cd6b3b85e58b5a4e726230ab48a471708dc9b104d6`),
runtime environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exit code 0, and `passed: true`. Its immutable stdout is 1,042 bytes at
`154dcee8db84c3c8bf6df107f34936391b245e5273d596e38678c01fa3b678bc`;
stderr is 105 bytes at
`9a711de0c0ca34728856fcbf974e22f88f9e8d1cc32eef51dee1c66fab3c9d35`.
The receipt authority commit/tree equals the Candidate's clean-main parent.

The coordination runtime receipt independently corroborates run
`20260827T100137Z-c4e820f4-qualify-activate-cue-ass-1a76298b`, outcome passed,
exit 0, clean closure, and the same Candidate seal. Its file SHA-256 is
`df55d5327c620d11547e3ca07d90d7d35008120a12bb94ecf6530c852031159c`
and its internal receipt digest is
`e669399214c166cfd9b907423eb04a77fd2034ffdc612c73d9e1c3d3f8011aac`.
The committed operational receipt, not the mutable coordination location, is
the durable Review authority.

The direct dependency Decision
`9ab6986aa404524d21d775ae34272b9026a5352cbb7ce68b4ee969c1ba572dd4`
is COMPLETE for predecessor Work
`lmw2-31960a6705f24be3c901b4146d2e4875` and preserves the predecessor's
credit-false negative-localization boundary.

## Completion-gate contract and exact census

The teacher stream replays only P2 and P4, zero perturbation, target order
`1..P`, and clamp schedule `(8,4,2,1)`. Each of the exact 24 teacher endpoints
branches once into autonomous and source-cue-held completion, giving 48
completion receipts. Only the baseline autonomous CRM updates the later teacher
stream. The autonomous transient, completion, CRM, and CNLMS digests match the
frozen predecessor fixtures.

Every dynamic cell starts at the complete carrier-compatible state `h_d`.
There are fourteen ordered target/distractor pairs times four fields (`A0`,
`BLS`, `ACNLMS`, `HCNLMS`) for 56 correct-cue cells, plus six unique
prefix/distractor starts times four fields for 24 deduplicated no-cue cells:
exactly **80 cells**. Pulse and release yield 160 dynamic receipts, so the
compact total is exactly **208 endpoint receipts**. The all-ones `s0` is used
only for static field leakage and has zero dynamic cells. The result records
zero RNG calls, no scientific-seed instantiation, and zero perturbation.

The equations match the frozen design. Autonomous completion is carrier-only.
Source-held completion uses the same product carrier and exact `dt=0.005`, an
all-seven source mask with target cue strength 8, zero association gain, zero
output-teacher gain, and no output clamp. Both gates feed literal source-local
CNLMS: `q=A x/7`, then `A <- A + (y-q)x^H`; each current-sample interpolation
residual is at most `1e-12`. BLS is the bounded commanded-harmonic map
`sum_t u_t s_t^H`, with exact `BLS s_t/7=u_t`, static `s0` response zero to
tolerance, Frobenius norm `7 sqrt(P)`, and successful P2/P4 dynamics.

## First-true causal terminal

The sealed summary reports `probe_valid: true`, scientific credit false, and
terminal `SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED`. The classifier's earlier
gates all pass: exact teacher replay, exact autonomous completion replay,
carrier-compatible `h_d` retention, bounded BLS address transport, and held
source control.

The terminal is causally warranted within the frozen assay. P4 source-held
source fidelity is 1.0 with median error `0.012072465057996893`; its source
representatives have rank 4 and maximum off-diagonal coherence
`0.012800600587944399`. Yet P4 source-held output fidelity is 0.0 with median
error `1.5822741016715947`. Held-versus-autonomous P4 output advantage is
`-0.004394079811876339`, and the output-fidelity lift is 0.0. P2 held output
fidelity remains 1.0. Thus the source intervention controls the requested
address but does not latch a P4 output label. The failed coordinate is not a
spliced null state, carrier retention, source control, or field feasibility.
Later CNLMS map or transport gates cannot claim first-true precedence.

The pre-governance ULP scar is also contained. The preserved pre-correction
summary has SHA-256
`147b5a21300cb8d493c4190d345c740263e625d1e96d367cccc03dfc1af90703`;
the sealed summary is `f45bf5...`. Removing only `source_manifest` makes the two
canonical summaries identical (SHA-256
`ca0d30def622c867ec171503af0aed8c95f2170554793a3a1d22eddda27e258d`).
Model and design stayed `2548d9...` and `00df5e...`; only the focused-test
manifest changed from `a96e5b...` to `f3f277...`. The corrected assertion now
mirrors literal `7/||x||^2` operation order instead of algebraically cancelling
it; the two expressions differ only by
`1.5700924586837752e-16`. No model, design, result metric, gate, or terminal
semantic changed.

## Adversarial conclusions and credit ceiling

The sealed evidence resists Candidate/postimage substitution; common
transaction, receipt, argv, environment, output, or runtime substitution;
fixture or census drift; carrier-incompatible start or dynamic-`s0` leakage;
autonomous/source-held equation relabeling; first-true terminal bypass; the
test-only ULP scar rewritten into a model change; hidden RNG authority; and a
negative localization inflated into positive learning credit.

PASS authorizes only exact-byte qualification and later explicit protected
activation of the seven source/design/test postimages. The diagnostic summary
and operational receipt remain evidence-only. This Review grants no scientific
execution or result credit, learned recall, generalized learning, P3/P5 or
frontier authority, capacity, growth, biological memory, Nursery, Living Mind,
architecture, safety, recovery, promotion, capability, preregistration, rerun,
retry, seed access, result or RunReceipt publication, lease, journal, incident,
publication-fence mutation, preserved-corpus access, reinterpretation, or
successor-experiment authority.

No diagnostic dynamics, test, checker, random process, scientific command, or
recovery was run for this Review. Canonical main was not written. The verdict is
from static authentication of immutable commits, trees, objects, source,
contract, result, operational receipt, and the one read-only runtime receipt.

**PASS.** The exact Candidate coheres with its WorkSpec, its 80/208 seedless
contract, its first-true output-latch terminal, and its strict scope and credit
ceiling. No software-review blocker remains.
