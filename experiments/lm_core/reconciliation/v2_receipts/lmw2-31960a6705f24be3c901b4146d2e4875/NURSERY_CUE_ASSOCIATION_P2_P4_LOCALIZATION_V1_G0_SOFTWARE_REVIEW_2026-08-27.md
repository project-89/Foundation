# Nursery cue-association P2/P4 localization v1 g0 — software review

Verdict: **PASS**

This is a fresh, independent, static software review of Candidate
`85df52f68e155e8aef71e94ab92124265a4eb56e0a52b765ba3325143711f3b2`
for Work `lmw2-31960a6705f24be3c901b4146d2e4875`, generation 0, under
WorkSpec `f3db8c3929870706979398f36151e0ed543580221361b101ff63126df20c68ae`.
The reviewer is `fresh-lm-core-software-referee`, session
`20260827T094212Z-fresh-lm-core-software-referee-5221d4e8`, in the packet-assigned
`built_rig_referee` role. The producer is
`codex-retention-builder-v1-4`, session
`20260827T093403Z-codex-retention-builder-v1-4-e1a96861`; actor, role, and
session are distinct.

## Exact target and transaction

The Candidate binds commit/tree
`7c42153ee43cec681f8c2aef8f679e968fd04e77` /
`2b82dd26c107d874d929fe62e6bf9b27f9a2cbb6`. Its sole parent is exact clean
canonical-main commit/tree
`8544c14b6b3256d131ec9c6ec362079c581d0cfe` /
`c08ece9bc401b917ada81f36e5454023347af9dd`. The Candidate object was published
at `e763c1dd061ecae1f05e64696412281189b8f90a`; the producer closed cleanly at
commit/tree `15e90daeda67a75e94aabdf3b5cd7472549f15a2` /
`9772019369a400753a3c644ba595839e0f3dc3c1`.

The exact Candidate diff is nine additions: eight donor postimages totaling
667,622 bytes and one 2,905-byte operational receipt. No pre-existing source,
test, packet, policy, registry, or generated-view byte is modified.

| Postimage | Bytes | SHA-256 |
|---|---:|---|
| `nursery_cue_association_p2_p4_localization_v1/README.md` | 1,924 | `faf9ed6931382194bb3cf68861e0bf50f01539bfcf3198d891adb90d95783918` |
| `nursery_cue_association_p2_p4_localization_v1/__init__.py` | 69 | `34bfd08f64f24401d6c907c09c9f7e6d3dfa386d04b76c32ad9ab19d30a2a1fc` |
| `nursery_cue_association_p2_p4_localization_v1/diagnostic_summary.json` | 595,994 | `83695d5190e0f4dc26cea7ea638dafb9f8ea6d604b79b2694e01abd981080c4a` |
| `nursery_cue_association_p2_p4_localization_v1/model.py` | 36,688 | `f56b2dc13d6af2739904572f803b05a9ab4cc1d33a48defdbc8034d486052aba` |
| `nursery_cue_association_p2_p4_localization_v1/runner.py` | 9,398 | `0e40e5ce1fa8a1f37a65960d23c086748aa83fc1954b2798cd93abf54a0e3929` |
| `nursery_cue_association_p2_p4_localization_v1/source_contract_check.py` | 9,799 | `722c12df6db2d84bba6efd8d96254fc2061b4a7fa0051ecb66242b7e2a7b3294` |
| `NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1_DESIGN_2026-08-27.md` | 5,999 | `5503d1e1fe9d115d65ecaafee30e621f99bf1f7c144d89285a45c17262c4281f` |
| `test_cue_association_p2_p4_localization.py` | 7,751 | `840d9621f1378f905e75dbad84e2b62911278fe4948708970a61548b83486e9c` |

The donor is commit `cac40eca46a6893e447d1d7e40a3800e757f6161`, with sole parent
`0ba939c3c5e64bbaf9d2c0e17abfa8f6b34aa89b` and tree
`e5a27114bbb275f7806e2455b83b58efd0b2672d`; it contains exactly those eight
additions. The common qualification transaction is itself content-bound at
SHA-256 `b49175503ddccc6fb471748b5899c7aeff3b22e95a5978aa3a6bb5882181dca2`.
Its exact-Python launcher is bound at
`1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`.
Static inspection confirms the transaction enforces the declared base and donor,
sorted unique paths, clean source and destination states, exact postimage
identities, a named focused command, cache-census preservation, and absence of
staged, unstaged, or untracked scope escape.

## Preserved operational receipt

The ninth addition is
`QUALIFY_ACTIVATE_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1.g0.f3db8c3929870706979398f36151e0ed543580221361b101ff63126df20c68ae.operational.json`,
2,905 bytes, SHA-256
`f7b19f60646248d442cd24b0e0337ceaed5d55ded9f7baf5f9985ab6e762acf9`.
It binds the exact WorkSpec command (`argv` SHA-256
`36c8285bd9739f20d3709c47086c637b323e2dda48db7390ec438a4509e37aa6`),
runtime environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exit code 0, and `passed: true`. Its immutable stdout is 1,069 bytes at
`1918d3dacc035191e5aa3b4b8a1ae67193836b78da5a8194a2a623b4da0b2612`;
stderr is 105 bytes at
`0b18ef9edd873b7239e14f464a0d8e351398c5fdef9e298df264aaeb46c85b6f`.
The receipt authority commit/tree equals the Candidate's clean-main parent.
These persisted bytes, rather than an unsealed narrative runtime label, are the
review authority.

The complete dependency Decision
`1133fb928bda1a19d7c0e15c59a53376ad6f0fd83eccf2867391fc22cacc63d4`
is present and preserves its terminal negative-credit boundary. No missing or
incomplete dependency is smuggled into the transaction.

## Diagnostic contract and first-true result

The result is a deterministic, seedless census: prefixes P2 and P4; five fields
`A0`, `CRM`, `CRM_XP`, `CNLMS`, and `BLS`; three conditions `correct`,
`mismatched`, and `neutral`; fourteen starts per cell. This is exactly
5 × 3 × 14 = **210 cells**, with pulse and release endpoints for exactly
**420 endpoint receipts**. The result records zero RNG calls, no scientific-seed
instantiation, and zero perturbation.

The sealed summary reports `probe_valid: true` and terminal
`CARRIER_ONLY_BIAS_OR_TRANSPORT`. Its classification inputs are internally
consistent: cue geometry and the NLMS update checks pass, while
`carrier_control_pass`, `bls_control_pass`, and `completion_labels_pass` are
false. The classifier checks validity first and carrier control next. Therefore
token 2 is the first true terminal gate; later dilution, span, gain, or
positive-only mechanisms are not eligible to claim precedence.

The narrowed token-2 interpretation is warranted. P2 learned and bounded arms
pass, but at P4 the common-start A0 neutral control fails and the BLS neutral
control fails even though BLS correct and mismatched controls pass. Completion
labels also fail. Thus the result localizes the obstruction to carrier-only
bias or transport under this contract; it does not demonstrate that CRM
dilution, positive-only learning, carrier span, or gain repair is causal.

The earlier execution scar is contained. The corrected focused test now uses the
literal frozen normalized equation. The result source manifest binds the exact
model and design hashes above and the corrected test hash
`840d9621f1378f905e75dbad84e2b62911278fe4948708970a61548b83486e9c`.
No model, design, gate, result, or classification byte changed across the
test-only correction.

## Adversarial conclusions and credit ceiling

The following attacks are resisted by the sealed evidence: donor/Candidate
substitution; partial-postimage or scope escape; receipt, argv, environment, or
output substitution; cell/endpoint census drift; hidden RNG authority;
first-true terminal bypass; model/design rewrite disguised as scar repair;
evidence promoted into source authority; and a negative localization inflated
into a positive scientific claim.

PASS authorizes only the exact seven source/design/test postimages for later
explicit activation. `diagnostic_summary.json` and the operational receipt remain
evidence-only. This Review grants no learned-recall, generalization, capacity,
frontier, architecture, biological, Nursery, Living Mind, safety, capability,
integration, adjudication, recovery, or promotion credit. It does not convert
the terminal negative into a successful memory mechanism.

No diagnostic dynamics, test, checker, random process, or scientific command was
run for this Review. Canonical main was not written. The verdict comes from
static authentication of immutable commits, trees, objects, source, contract,
result, and receipt bytes.

**PASS.** The exact Candidate is coherent with its WorkSpec, its 210/420 seedless
contract, its first-true negative terminal, and its strict scope and credit
ceiling. No software-review blocker remains.
