# Calibrated device-learning bridge packet-scope Decision

Disposition: **COMPLETE**

This Decision grants exactly the scope-only precursor registered by WorkSpec
`85f8189a6c86d5a886cd76e28f23bb1db9d8386bca4fde231cc1938b707f9f66`. It binds Candidate
`cddc3434973e53ac3ed2d42b00bb5d1055280a3c378da4d570a92f7af243b863` and the sole applicable
PASS software Review `8d4369495fb11abd10f64e058944854a99438eccd7bbde9d123385363af7bac1`.
There are no punches, dependencies, competing Candidate heads, later Reviews, or prior Decisions
in this work namespace.

## Causal closure and independence

The Candidate content commit/tree are
`51e14f6ed23ce05eb49805c8f61327604db94aa3` /
`ac12faf426d622272656cb783dd3aa12bb069915`. That commit is the sole-parent child of clean authority
commit `39516dfb1d5d49a3aa07f0874e753c6e7b7544e9`, tree
`c3370b6a03d8f50f7ef870ce12a44ab53d13d067`, and changes exactly the packet plus its focused
operational receipt. The reviewed lineage closes at
`436f0e8a9b73f1027e6c4ebd6bf2453870370b1e`, tree
`8f2cd5be335808135615d900318dfafd3df0da7d`.

Decision custody is held by `fresh-lm-core-evidence-adjudicator` in fresh session
`20260820T193124Z-fresh-lm-core-evidence-adjudicator-ccc0a3a3`. This actor and session are distinct
from the author, producer, and software reviewer and use the permitted decision-maker role.

## Receipt evidence

The focused receipt is 3,039 bytes at SHA-256
`eee477dd41a08712fd77b29ccfc5fe2edb4123903ef03f36016d23642c83104b`. It binds the exact WorkSpec
command and environment, exit zero, complete 203-byte stdout at SHA-256
`f49e07a499bf5170c9aea189cd3d31b7dbe705d0701e20be95ab33f464f7f198`, and empty stderr at SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The external research-runtime receipt is 5,038 bytes. Its content-addressed self-digest, recomputed
over Foundation stable JSON with `receipt_sha256` omitted, is
`5e2fa099272916400cfa84c56e9a25d43b1d723c20479749fa4084ae0b67e105`; its full serialized-file
SHA-256 is `45598e8d6f7a84670e28b412f758afdff182eb6d71960c49c156af101c492fd5`.
It records 53.091141 seconds, exit zero, no signal, untruncated outputs, clean Git status, empty
lifecycle errors, stopped activity, committed handoff, and the exact Candidate publication. Lean
cache preparation is correctly `not_required`. The adjudicator did not run Lean, tests, CI, or any
source command.

## Exact packet amendment

The parent packet is stable sorted JSON, 8,137 bytes, SHA-256
`f5eaba64487d75d3aefb092eeb8ce45b99000645a6ad9c403ccaff1f37028652`. The Candidate packet is
stable sorted JSON, 8,207 bytes, SHA-256
`1395e077aa7a5b38390b4dcb5906283422a1a3f98e5794db05e371ee69cfd8b3`.

Semantic comparison establishes all of the following:

- every packet field other than `write_scope` is exactly equal;
- the existing 71 write-scope entries are preserved byte-for-byte and order-for-order;
- the Candidate contains 72 entries;
- the sole final append is
  `Foundation/Rung0_Substrate/CalibratedDeviceLearningBridge.lean`;
- that path was absent before and occurs exactly once afterward.

The textual Candidate delta contains only `program/packets/LM-CORE-RIG.json` and the focused
receipt. The authorized source path remains absent. There is no source, theorem, registry, import,
hypothesis, policy, architecture, or unrelated mutation.

## Claim ceiling

The granted claim is exactly
`calibrated-device-learning-bridge-source-path-scope-only`. It permits a future independently
governed writer to place the named source through the packet's front door. It creates no source and
qualifies no mathematics or matter.

This Decision grants no source custody, theorem, Lean parsing or elaboration, build, test, CI,
calibration validity, measurement truth, device or skyrmion conformance, physical coherence,
energy accounting, restoration, thermodynamic interpretation, empirical evidence, integration,
Living Mind or Nursery capability, safety certification, or architecture-rung credit.

Any future bridge source still requires its own exact byte seals, independent review, formal
qualification, integration, and experimental conformance gates. A door in the packet is not a
device, a theorem, or a claim that the world obeys the bridge.
