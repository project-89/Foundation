# Software Review: Nursery stranded-four source qualification

Verdict: **PASS**

Target Candidate: `fdddea14933b162ecd06c63a51db1e24dcf0d3e939814b5ebfe00238f6af1990`

WorkSpec: `f07cfa53e99c4f1f0be8cb210559885a6a615643b375ac5a47cbc370f363573c`

Candidate commit/tree: `6c2fb0b119df50a30888d50a561646e243c97b2a` / `3c1c1658e9bdbc0f6fdc22253c3c154130a06e28`

Producer branch final tip/tree: `52690e56deb8b47bc1b811ded4005838d2afe371` / `63ab78df591a3c8f3a4564891552fd00f99c8663`

## Independent findings

The Candidate is the sole-parent child of authority commit `f69e48d46f832b2a3b05a3d1443abfeee1bd8771` (tree `894334b5a9dc919d38d46915422a341b3d0ba3c3`). Its delta contains exactly four added Lean sources and the focused operational receipt. Candidate publication adds only the content-addressed Candidate object; execution close adds only its handoff event.

Each source is byte-identical to its registered historical donor. All four donor commits have exact parent `6f5c52f284ef7c56c5dfceda285833ef589655e2` and each donor delta adds only the named source:

- `NestedAddressCount.lean`: donor `1dc0960de41decd3ab725fd8415f17c14d361420`, tree `6bf9de8f052dc893391da97d4c50132bb7e52100`, blob `54a7e311569124d34976f5f0bd1b45d59a5420d4`, 2,016 bytes, SHA-256 `0731d03a9d95a350e52c6673efb172417928bb55972cb84f5719d310a65bfaf8`.
- `BindingSettledState.lean`: donor `ac7654ae5484bd35f45560a9a10e975df27eeb2b`, tree `78b79a74e60684a33305ec3778904d1b3e8a05a2`, blob `3efcc557a6bba709774cf2e6516f015ee1426767`, 7,613 bytes, SHA-256 `4250a41d5c5e5581ea9ba91a0f1743ca261be0eaa6e84bfb6999103e5fe0c903`.
- `EndpointArrowBlind.lean`: donor `b3276fff19b714f615eeca308c8b2e4bcf2df919`, tree `48eda57aea82c12eeb863f8a087f78aa40aa2e7d`, blob `9b05a17317f0039fd60a19835704127a2b2fe39f`, 5,555 bytes, SHA-256 `89efad2c5da9c0ce00dcc099537e8ef3dad7145af62da9acc65ad6e1871e32d0`.
- `EPAlternation.lean`: donor `de2e1813736393c33875837bae3bd22c368e75a6`, tree `809482c1bcf34958475927256b3cb07425981305`, blob `e468c55ea84a54bc99d8c8faf3da5f6bbbba27cc`, 6,941 bytes, SHA-256 `702cfdaf2ad18a71aba25c7167ebdc8a1b966e8785729ef38004f36f786eae1f`.

An independent whole-word source scan found no `sorry`, `admit`, `axiom`, `unsafe`, or `opaque`. I did not rerun Lean. The retained 3,884-byte stdout (SHA-256 `38dba37ca099b4b9cff66ac9b7434162579daf62867d36b3ca200a34743ba361`) records a successful focused four-target build and exactly fifteen named `#print axioms` results. Every basis is a subset of `propext`, `Classical.choice`, and `Quot.sound`; `sorryAx` is absent. Stderr is empty (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). The focused receipt exactly binds the registered argv/environment, authority, WorkSpec, producer, exit 0, and those output seals.

Both external run receipts are regular read-only files and their embedded self-digests independently replay. The immutable first scar, run `20260826T052747Z-ab2d6511-qualify-stranded-four-mo-434c5b61`, remains a pre-command `launch_error`/`custody_error`: no session, no stdout/stderr, no Candidate, and unchanged source commit/tree. Its file SHA-256 is `5c69274a0735b3e149da864826719a7791794bbe3279ac00490225dccd7fcdcb`; self-digest `af9fbc9f59a944ddb60ad1673a9fce4167f5269ebaaec22cec4c6d1257949087`.

Between attempts, the separately reviewed and adjudicated packet-scope Work `lmw2-ab675493b40239c4b629141b4ae467c4` completed at main commit `f69e48d46f832b2a3b05a3d1443abfeee1bd8771`, appending only these four paths. Its Decision `ad16fb29470ea8560533aff64d4ba706ab503e1721297a54e89e9d15f44de0b7` grants only future packet path authority and explicitly does not retry or credit this Work. The successful second receipt could exist after a prior receipt only through the engineering-only explicit `--allow-new-attempt` gate, and binds the post-Decision authority commit. Its file SHA-256 is `4f2ae217d707d6ee909825782f6971e57214922a66c8076ad2f226b0b2ab585f`; self-digest `753c22df508d01dee6a8f9f01d05b83bc7644af3c492a69d6e9117c431331bed`.

Both attempts used `verified_copy_on_write` cache custody with `clone_method=clonefile`; source and isolated-worktree checks each bind cache key `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`, 8,492 up-to-date jobs, and 8,113 artifacts. The successful attempt finished in 178.236361 seconds under the 600-second outer ceiling, with no lifecycle or cleanup error.

## Adversarial boundary

PASS qualifies only the four exact Rung-0 source files, the focused four-target elaboration, forbidden-token result, and fifteen allowlisted-axiom results. It does not grant umbrella import, NodeMeta or registry discovery, full-project or CI qualification, dynamics, stability, reachability, storage capacity, basin entry, trajectory, runtime conformance, learning, performance, experiment-result, integration, Nursery-wide, Living Mind, safety, capability, or architecture-rung credit.

No punch remains within this narrow source-qualification ceiling.
