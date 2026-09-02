# Phase49 V2 fixed-budget cylinder compatibility — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260902T201641Z-fresh-lm-core-software-referee-6262e2c3`

Method: fresh FATAL-capable static review in an isolated successor worktree rooted exactly at producer close `4226b9f325139f3c64fc355093bb6ce4515137ff` / tree `818085911423235550fdaadc1c1f7261892ea626`. I read the complete source and inspected the registered WorkSpec, Candidate, focused receipt, preserved operational receipt and streams, producer lineage, theorem premises, V1 scar boundary, and claim ceiling. I did not invoke Lean or Lake, rerun the command, edit the source or Candidate, publish a Decision, render generated views, or touch `main`.

## Target, independence, and custody

- Work: `lmw2-609c8bd5b3a43c02ddb77d80317550f8`, generation zero.
- WorkSpec: `e96652f9f88c6d8832d2cb14101d60b56975dd2d749726f48f4130f3e7b386ce`.
- Candidate: `9439253d57ebae8c66995ab85379b11f43ec1846b3718c586dc31450b0488672`.
- Producer: `codex-retention-builder-v1-4`, session `20260902T194309Z-codex-retention-builder-v1-4-d1980b87`.
- Reviewer actor and session are distinct from the author and producer. This session leases only this report, this Work's Review namespace, and `program/events`.

Before report creation, `lm-work-object-check` returned `PASS`, stage `candidate_submitted`, next role `software_reviewer`, sole blocker `missing_review:software`, Decision absent, merge state clean, and 22 affected objects. The software-review budget was allowed with zero used and two remaining.

The producer lineage is linear and sole-parent:

1. clean authority/main `78ab350af5e19547a2f0f5c6e90848ee5d9adc5d` / tree `aad9b36c8702b2bc888f1df9dc157a51469389ea`;
2. Candidate commit `5a9c409d97d37405daf73d435d3050d630f6bdcf`, adding only the focused receipt;
3. Candidate publication `db3e7fa02b4ccb1a177febe1983143e3f124b2ae`, adding only the canonical Candidate object; and
4. close `4226b9f325139f3c64fc355093bb6ce4515137ff`, adding only the producer handoff event.

Thus the V2 Candidate is receipt-only. The source already existed on main and remains mode `100644`, blob `4a25f8912463510f612e400141dfc0b0cb77dd7b`, SHA-256 `1f1f96e2680c94e79e708e6efd7d06e86976fc7af44ba4268a1d8a7e84364e42`, 61,845 bytes, and 1,326 newline-terminated lines. The manifest's required source write authorization was unused.

Exactly one run directory exists for this Work: `20260902T194206Z-317550f8-qualify-local-fixed-budg-a80130f5`. Its operational receipt has logical digest `59aa1c4d2e5b2f5aa56fd5c034454eda55ad07851db26b9061d22707022591a6`, raw SHA-256 `765c87314f4c560a755d262da20382bd43b81b6da614fc389e82ce54d403b01d`, outcome `passed`, exit zero, no signal or lifecycle error, untruncated streams, clean Git status, and successful handoff. Preserved stdout is 13,035 bytes at `5776770b55bb76d62be7510a40e3ea7ee9b92f63128aadea4e111bfa71a36bfe`; stderr is empty. The committed focused receipt is 77,318 bytes at `7d53dbabfe90344e2033ef9c2a41e398a934f069aa437d5c6f0d9c2924f5fe97` and agrees with the Candidate and operational receipt on command, authority, producer, environment, outcome, and streams.

The exact repaired probe has SHA-256 `c9fd79c4c2d2778b815bbb94dbabf6f877899ea163fe5e755d92abb0eb73cb7a`, 2,645 bytes, 2,629 Unicode characters, and 74 lines. Its first 2,582 bytes are exactly the failed V1 probe; its only addition is the 63-byte root `main` wrapper at SHA-256 `fd35e4207c85ff4ce875e539a02af5b903cfff4368f66d7315ee68052e4d136d`. The preserved exact sentinel is 114 bytes at `593f5ee1df9c327cb872561f332cd665bd22b23861c906a832313a5136027507`: 153 target-owned constants, 128 theorem constants, zero forbidden axioms, and axiom union exactly `Classical.choice`, `Quot.sound`, and `propext`. This Review authenticates that one frozen execution; it does not pretend to be a second execution.

## Source and semantic audit

The source contains 81 explicit public declarations: 2 `abbrev`, 19 ordinary `def`, 2 `noncomputable def`, and 58 `theorem`, with no private or local declarations. It has one import, no `NodeMeta`, no command or `set_option` directives, and no whole-word `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, or `native_decide`.

The proof spine is coherent and narrower than an infinite-volume construction:

- Old support-graph edges, scheduled fields, and `actualField` values are transported through the full one-site halo. Bonds from a strict-core site to every site beyond that halo are proved zero.
- The complete ordered incident-energy sum is split twice, its outer tails are explicitly killed, and its surviving halo coordinates are reindexed exactly. Raw thermal addressed rates therefore agree at embedded strict-core addresses.
- The raw phase generator is reindexed onto `Fin (2 * radius + 1) × Bool`; every halo or farther move vanishes because the cylinder observable is unchanged. No normalization, selector, admissibility guard, or joint-state pushforward enters this identity.
- The main theorem separately handles terminal and active states. Equal history counts synchronize the terminal gates. In the active branch it combines the exact generator reindexing, equal strict-core phases, and addressed-rate transport.

All seven load-bearing premises are present and used: `budget ≤ radius`; `radius < innerVolume`; `innerVolume ≤ outerVolume`; equal history counts; inner actual-field adaptedness; outer actual-field adaptedness; and equality of the full radius-halo phase restrictions. The observable carrier is strictly smaller than the halo. The source proves that the excluded halo endpoint changes ambient role, has a positive bond to the next task's fresh spoke, and that moving it changes the full-halo restriction; this is an honest obstruction to widening the cancellation argument, not a proved full-halo generator inequality.

Two boundary regressions are genuine. At budget zero the terminal gate stops the raw generator although policy still selects task zero. At budget one/radius one/volumes two and three, the named forward-atom generator evaluations are equal and the common inner evaluation is strictly positive.

## Hostile inflation fences

This PASS certifies only pairwise equality of the terminal-gated raw physical **phase** generator on strict-core cylinder observables, for one fixed raw-record budget, under the seven premises above. It does not certify selector or guard compatibility; normalized rows; PMF or transition-kernel compatibility; full-joint generator or restriction compatibility; cross-budget compatibility; a global restriction-compatible family; a projective process; Markov or strong-Markov behavior; a semigroup; cadlag paths; Feller regularity; tightness; nonexplosion or uniform nonexplosion; convergence; infinite-volume existence; thermodynamic or learning limits; Phase50 or Phase51 closure; `NodeMeta`, umbrella, or registry integration; empirical or runtime/device evidence; Living Mind capability or safety; integration; architecture-rung credit; or scientific credit.

The successful V2 execution does not qualify V1 retroactively. V1 remains the immutable blocked, no-credit scar: its old probe lacked root `main`, its software Review is `FATAL`, and its Decision is `blocked`. V2 depends directly only on the completed Phase48 Decision and completed Phase49 packet-scope Decision; the blocked V1 Decision is evidence, not a typed dependency.

The receipt also does not attest Python, Git, Lake, or Lean executable bytes, individual cached `.olean` bytes, arbitrary cache contents, or a hermetic fresh-source rebuild. Its positive evidence is conditional on the registered trusted runner/process and verified copy-on-write cache boundary.

## Punches and verdict

Punches: none.

`PASS` — the exact Candidate, frozen one-attempt evidence, source theorem surface, V1 scar exclusion, and creditless claim ceiling are coherent. A distinct `decision_maker` may adjudicate only Candidate `9439253d57ebae8c66995ab85379b11f43ec1846b3718c586dc31450b0488672` at this fenced finite-volume ceiling.
