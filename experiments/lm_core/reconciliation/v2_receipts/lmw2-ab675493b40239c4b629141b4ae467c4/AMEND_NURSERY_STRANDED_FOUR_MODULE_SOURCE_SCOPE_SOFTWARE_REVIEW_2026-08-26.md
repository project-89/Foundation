# Software Review: Nursery stranded-four packet scope

Verdict: **PASS**

Target Candidate: `c8dbec6fbece9bf6743e9b0cb65356d706a973633f2d864c6c031736bd606916`

WorkSpec: `014050c98778f3c266233a0f31732f9333e7e95945616d5af7b406a2b2d5dac4`

Candidate commit/tree: `2e02e391dc72b60192b36ab3f59a2f08f04bdb77` / `ace9c5ecee2075dfafa5b6412a64565cfc4146e9`

Producer branch final tip/tree: `7e446bc7241921d0400baa71998f6ec1368de6db` / `cd46a906619ff811e884460e9e6fabfe34b29d7b`

## Independent findings

The Candidate is the sole-parent child of authority commit `f63809f293d780bdfab2b00b461d621d7cc6e05c` (tree `669afb2e4a66023ba744ea145b10d3cbcc26fa22`). Its candidate delta contains exactly two paths: the focused operational receipt and `program/packets/LM-CORE-RIG.json`. Candidate publication adds only the content-addressed Candidate object; execution close adds only its handoff event.

The packet preimage is exactly 9,046 bytes, SHA-256 `1d2e32593511228fb5de61086a94cf00c6a1a07f2a9947a4f4ebbdc55687a7e7`, Git blob `c0075a249f67bad392a363d1dd78117b1c5a4670`. The postimage is exactly 9,274 bytes, SHA-256 `f91deb89a1845a55564a4b0ddfe4126d333c697d162707c7087264c985ad9230`, Git blob `5c3974a6f1adb18f13566c3bf2e1cb7e3fc0e558`.

An independent parsed-object comparison found `write_scope` to be the sole changed top-level field. Its original 84 unique entries are preserved as an exact prefix. The postimage has 88 unique entries, with exactly these four new tail entries, once each and in the registered order:

1. `Foundation/Rung0_Substrate/NestedAddressCount.lean`
2. `Foundation/Rung0_Substrate/BindingSettledState.lean`
3. `Foundation/Rung0_Substrate/EndpointArrowBlind.lean`
4. `Foundation/Rung0_Substrate/EPAlternation.lean`

`role_write_scope` is absent from both preimage and postimage. No role-specific authority was introduced or changed.

The focused receipt is 3,565 bytes with SHA-256 `69a7e37947b9cd1ce1e2cc0064432a487b1402dc48c29f91df4d77542e8b89c6`. It binds the registered argv and environment, authority commit/tree, WorkSpec, producer identity, exit code 0, empty stderr, and stdout SHA-256 `d320afa0c75ab62855bf29744c8d4cb7da407aac087fefa8584c3c94c8df5050`. The external execution receipt identifies run `20260826T054748Z-4ae467c4-amend-nursery-stranded-f-bf5abf3e`, the same authority/command/environment/producer/output seals, the published Candidate, and final source tip/tree above. The retained stdout is the exact 209-byte success line naming the postimage SHA-256; retained stderr is empty.

## Adversarial boundary

The amendment earns only packet path authority for a later source-qualification attempt. It does not import or qualify any Lean module, run Lean, retry or adjudicate the failed predecessor, establish any theorem, or grant formal, scientific, empirical, capability, safety, capacity, basin, runtime, learning, integration, Nursery-wide, Living Mind, or architecture-rung credit. No broad build, CI, generated-view refresh, or Lean command was run for this review.

No punch remains within this narrow claim ceiling.
