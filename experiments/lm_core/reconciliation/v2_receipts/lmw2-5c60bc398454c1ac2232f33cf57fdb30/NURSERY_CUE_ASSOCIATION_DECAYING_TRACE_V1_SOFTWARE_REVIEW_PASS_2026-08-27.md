# Nursery Cue Association Decaying Trace V1 — independent software Review

**Verdict:** `PASS`

**Mode:** static WorkSpec, dependency, Git-object, source, result, Candidate, and
committed-receipt audit only. I did not rerun the diagnostic or focused test,
invoke either source/result checker, instantiate RNG or scientific seeds, inspect
or recover preserved execution, or touch `main`.

## Authority, independence, and exact Candidate surface

- Work: `lmw2-5c60bc398454c1ac2232f33cf57fdb30`, generation `0`.
- WorkSpec:
  `201648f3d3f63fb8ff1155b8310e003f1e454ff8d4bb806756d129cead541c6f`.
  Its gate is engineering, its required Review set is exactly `software`, and
  its ceiling is credit-false Rung-0 deterministic P2/P4 localization plus
  protected source/design/test activation.
- Its sole declared dependency is the COMPLETE output-latch Decision
  `70d2045c8c71a8cce7ff50f83ec9a558dfc560a77bd5571606b8c75873b67c9b`
  for Work `lmw2-aa852af5a2d61f01c431b5c1001d3a4b` / WorkSpec
  `b54ba70b0253f542b0e27f34d58faf1e16090835ba1a5f78fb2bcedf9ade435a`.
  That Decision binds the activated output-latch result
  `48e237351c69d9f7f90ceae73169d2a9c0d36edf40a2cf17749735a2c6174f73`
  and grants no scientific or successor-experiment authority.
- Candidate:
  `83c991dd7f9d5ec2f238b4c6803346c00f3c38d18d3f02e9e1701eebe73c5ae7`.
- Candidate commit/tree:
  `95547322a4d99cc224c70ab1a17542dd468fed62` /
  `c728ace2402b58b0637bfff9dcae86eb7807bf25`.
- Its sole parent is the exact clean sealed authority commit/tree
  `932c1e1c281a12878185dab795e1f6d1e0edcfe2` /
  `6926bef1c8f513cf904cf76aa7ba1b18749a9626`.
- Valid Candidate publication commit/tree:
  `76be6d6e9d9907c57ca92ffddfe0295ce97c03b2` /
  `a8208416a83884f826d9dabe13f363686836dfb1`; it is the sole-parent child
  of the Candidate commit and adds only the named Candidate object.
- Producer custody closed cleanly at commit/tree
  `f6008a59ab51f15816be1e29428d6f8981f7fd5a` /
  `cf01f1cdda0d346a6a864ab3f6af2caae09e4750`, adding only its handoff
  event after the valid publication.
- Producer actor/session are `codex-retention-builder-v1-4` /
  `20260827T130435Z-codex-retention-builder-v1-4-7ee9985b`. This reviewer
  actor/session are `fresh-lm-core-software-referee` /
  `20260827T131036Z-fresh-lm-core-software-referee-50a04feb`, distinct in
  actor, session, and role.

The Candidate adds exactly the eight authorized postimages plus one generated
WorkSpec-bound operational receipt. All modes are regular `100644` files.

| Path | SHA-256 | Bytes |
|---|---|---:|
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/README.md` | `ea81e8c78518c30110bbc7afb4dbfd93b1ac67b967cd9eb5d40d40802e9f075c` | 1,770 |
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/__init__.py` | `1d095fbee9105221053a34305b9a8e96cf41dc3a2239b6abca02abbd26007574` | 67 |
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/diagnostic_summary.json` | `7258a1b8acf91b2822bb659783064d2dc68d7329299fcf8b88367bf32fccca63` | 196,546 |
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/model.py` | `73dba20efd5c94d5093b36f35d03d4cd842bc81a03ce5e8576de8be3e97e3b0c` | 39,838 |
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/runner.py` | `c461ef8d77b957dac50da55424a98884cfbd4bba1693cf9189eb9ff136819b28` | 9,845 |
| `experiments/lm_core/nursery_cue_association_decaying_trace_v1/source_contract_check.py` | `5d83d4dce44a47f71c49b99423cbe892976003933f1e8692e2580e76156ff5ff` | 15,263 |
| `experiments/lm_core/protocols/NURSERY_CUE_ASSOCIATION_DECAYING_TRACE_V1_DESIGN_2026-08-27.md` | `3f3f60d4db38fe7d0b49cec80c585509bd71b66203c761fe3eab1c91ab28c996` | 5,557 |
| `experiments/lm_core/tests/test_cue_association_decaying_trace.py` | `047d0e1688c5479da3ed87ff1a09bbfa71ed969990c46c2514711b2d2f960422` | 10,765 |
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-5c60bc398454c1ac2232f33cf57fdb30/QUALIFY_ACTIVATE_CUE_ASSOCIATION_DECAYING_TRACE_V1.g0.201648f3d3f63fb8ff1155b8310e003f1e454ff8d4bb806756d129cead541c6f.operational.json` | `d4dc998d88e46bf509b02202d38a831e806b890981a92fc8fadffcf65b5310d8` | 2,861 |

Each of the eight non-receipt blobs is byte-identical in the corrected source
donor `d2a61f1d6924724673f76f1cbf2a9492b49589ec`, the WorkSpec-bound composed
donor `519559ab6bc9fc30bb0195df91ca2697949ab6a5`, and the Candidate commit.
There is no rename, deletion, mutation of predecessor packages, governance
source, publisher, scientific protocol, seed, result route, or other extra path.

## Corrected launcher and ancestral scar

The corrected donor has parent
`53b728bb7f888e5026c09b6475522d7f09a7476f`. Its only semantic correction is
the README test command: the unusable `run_exact_python.sh -m unittest ...`
form is replaced by the supported direct-file launcher
`run_exact_python.sh experiments/lm_core/tests/test_cue_association_decaying_trace.py`.
The diagnostic summary changes only its README source-manifest digest to bind
the corrected bytes. The result payload, mechanisms, metrics, terminal, and all
other source-manifest entries remain unchanged. The bad command therefore
survives as an ancestral audit scar but is absent from the Candidate.

## Exact trace mechanism

The candidate is one event-written vector of seven complex output-local states.
At each frozen teacher transient's falling edge it captures only
`exp(i*phi_teacher,j)`. The completion API receives a seven-cell source cue and
that seven-cell trace; it accepts neither target id nor target bank. The source
cue is held, association strength is exactly zero, and the trace drives only the
seven outputs.

The constants and integration agree exactly with the frozen design:

- completion and half-life: `20.0` seconds;
- `dt=0.005`;
- `tau=20/ln(2)=28.85390081777927` seconds;
- `rho=2^(-0.005/20)=0.9998267282181494`;
- analytic RK4 trace amplitudes per step: `e`, `sqrt(rho)e`, `sqrt(rho)e`,
  and `rho e`;
- audit amplitudes at `(0,5,10,20)` seconds:
  `(1, 0.8408964152537145, 0.7071067811865476, 0.5)`;
- integrated exposure: `10/ln(2)=14.426950408889635` seconds;
- maximum trace drive: `8`.

`trace_step` is literally multiplication by `TRACE_RHO`. It performs no modulus
normalization or phase recovery. All 24 presentation audits report monotone
amplitude, unchanged phase, exact checkpoints within `1e-12`, terminal amplitude
`0.5`, and bounded drive. The trace is discarded before the literal complex
CNLMS update
`A <- A + 7*outer(y-A*x/7,conj(x))/(x^H*x)` and is never stored in a recall cell.

## Replay controls, census, and trace-free recall

The exact predecessor teacher stream is replayed for P2 and P4. All 24 transient
digests, S20 source-held no-trace completion digests and associations, and L20
ideal-latch completion digests and associations match the activated predecessor.
Carrier-compatible full-`h_d` retention and both bounded least-squares ceilings
pass. BLS remains only a commanded-map/transport ceiling, never the candidate.

The frozen census is internally consistent:

- 24 teacher endpoints;
- 72 completion endpoint receipts across S20, E20, and L20;
- 80 dynamic cells across S20, E20, L20, and BLS;
- 160 pulse/release endpoint receipts;
- 256 compact endpoint receipts total;
- 14 ordered correct-cue P2/P4 pairs plus six deduplicated no-cue starts per
  field;
- zero perturbation, zero RNG calls, and no scientific-seed instantiation.

Every dynamic initial state is a complete stored `h_d`. Every compact recall
cell records `teacher_active: false` and `trace_active: false`. Pulse contains
only the ordinary source cue and selected association field; release is the
inherited carrier alone. No teacher or eligibility trace leaks into recall.

## Same-branch passage, map, and transport

The support chain never borrows a passage result from L20 or a map/transport
result from BLS. For P4, `candidate_passage` is formed only from E20 source
control, E20 output-latch passage, and the E20-over-S20 effect. `candidate_map`
then requires that passage plus E20 geometry, E20 final CNLMS fit, and the E20
static map at both P2 and P4. `candidate_transport` finally requires that map
plus E20 dynamic passage at both prefixes. `candidate_full_repair_pass` is
identically that E20 transport value.

The immutable result records:

- P4 E20 fidelity lift over S20 `1.0` and paired error advantage
  `0.9999999999999911`;
- E20 completion source fidelity, output fidelity, and final-fit fidelity `1.0`
  at both P2 and P4;
- rank `2`/`4`, near-zero coherence, command-map gain `1.0`, bounded norm, and
  passing static-neutral leakage at both prefixes;
- E20 pulse and release fidelity `1.0`, release drop `0.0`, paired no-cue
  advantage approximately `1.0`, and false-target fidelity `0.0` at P2 and P4;
- complete P2 nonregression. P2's separate causal-effect gate is false only
  because S20 already has full fidelity there; the frozen P2 requirement is
  nonregression, while the discriminating effect requirement belongs to P4.

Thus passage, command map, and dynamic transport all pass on the same E20
association branch. The result does not infer realizability from the L20 or BLS
ceilings.

## Terminal and claim ceiling

All fifteen classification inputs are true. The classifier checks probe
validity, exact predecessor replays, carrier/BLS controls, trace write/decay,
CNLMS interpolation, P2 nonregression, P4 source control, and then the ordered
E20 passage-to-map-to-transport chain before returning the first-true support
token `DECAYING_OUTPUT_ELIGIBILITY_TRACE_REPAIR_SUPPORTED`. The terminal therefore
recomputes from the stored inputs and is not a free label.

The immutable 196,546-byte stable-JSON result hashes to
`7258a1b8acf91b2822bb659783064d2dc68d7329299fcf8b88367bf32fccca63`,
binds the seven source/design/test postimages, reports
`status: diagnostic_complete`, and keeps `scientific_credit: false`.

This PASS recognizes only finite, seedless, zero-perturbation P2/P4 mechanism
localization and exact-byte engineering qualification. It nominates the one
specified seven-state decaying output trace for later source integration and a
separately preregistered fresh disjoint scientific cohort. It grants no
scientific result or execution, learned-recall or generalized-learning credit,
P3/P5 or frontier claim, RNG/seed authority, capacity, growth, Nursery, Living
Mind, architecture, safety, capability, biology, biological memory or
plausibility, preregistration, rerun, retry, recovery, result publication,
lease, preserved-run/corpus access, or successor-experiment authority.

## Committed operational receipt

The sole receipt binds this exact Work and generation-0 WorkSpec, authority
commit/tree, producer actor/session, command ID, WorkSpec base, composed donor,
the exact eight paths, two cache roots, and expected/actual environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
It records stdout at 1,033 bytes / SHA-256
`87c6fb71c7c414ba548ef37544b7d5985e3f860da556a80f06a9b989b434db3c`,
stderr at 105 bytes / SHA-256
`e31f3e41311d72413b992a5800b780157f60b95540dcb55efa41c0f24fd2c625`,
`command_outcome: passed`, `passed: true`, and exit code `0`. This Review
authenticates that immutable receipt without rerunning its command.

## Verdict

Every attacked invariant resists. The Candidate is the exact corrected donor
surface plus its sole receipt; the trace law is bounded and unrenormalized;
teacher and trace are absent at recall; controls are not promoted into the
candidate; the terminal follows the candidate's own passage-to-map-to-transport
chain; and the result remains credit-false. `PASS` supports only the WorkSpec's
bounded engineering activation, contingent on an independent COMPLETE Decision.
