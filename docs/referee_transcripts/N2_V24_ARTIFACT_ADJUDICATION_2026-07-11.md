# N2 v2.4 Artifact Adjudication — 2026-07-11

**Verdict:** **PASS**, only for the frozen v2.4 chain vehicle's early census
token:

`VEHICLE-INFEASIBLE-MULTISTABILITY`

This does not clear calibration, steering, learned arms, nulls, T1–T4, §13, or
the feasible-vehicle campaign. Those remain FATAL/not cleared by the built-rig
review.

**Independence:** separate fresh-context artifact adjudicator after execution.
Same-model procedural separation is not independent scientific replication. The
adjudicator did not run the verdict again and modified no files.

## Artifact identity

**Executed/reviewed HEAD:**
`3fff0fa93b613b2cd2622fa6ff9bfd8ce85a5493`

| Artifact | SHA-256 |
|---|---|
| `n2_steering_results.json` | `8a6d82d8a7865c5b59c6c4b584bd8db852f26ad628fb433fb2d435d987626b4e` |
| `n2_steering_census_run.json` | `fb30e04aac97d514af3c1c9c8021047aeabc0d5e002a6f3d3e0cb3553eac5631` |
| `n2_steering_progress.json` | `c029beedfd2f42270fd16628f72ccea0e3f26cbc90f705b7f77b734f593744d0` |
| canonical pilot | `b0eb7e723a48886d9403426cd413264d29260b3cae5115360da2b789b4b80187` |
| reviewed rig | `dfc8de9360dc891a0dd8a9ff0c82543ffe64f2f65e1acccd347f9d30850f4ab6` |
| current prereg | `92e100005eae5d3304be352ee22d014cf00626f0116440e44900e94c3be9f999` |
| frozen-v2.4 prereg prefix | `560d18793e277fc943a1a75922c722783ab41eab3f705ee408c74ec2b6033a79` |
| verdict configuration | `aa80545855d42cf69a4ce52fcb612e6f6705ab6e157e03f7b6035f5464597326` |

Disk rig and prereg match their HEAD blobs. The v2.4 freeze is an ancestor. The
first 39,167 bytes of the current prereg are byte-identical to frozen v2.4; its
additional text is §13, explicitly proposed/not in force. Canonical pilot disk
bytes, committed blob, and pinned constant all match. The adjudicator
independently recomputed the verdict-config stable hash and obtained the recorded
value. Runtime is Python 3.11.7 and NumPy 2.3.4 under the pinned project
interpreter.

## Exact census result

| `K_int` | B at seeds 900/901/902 | median |
|---:|---:|---:|
| 0.3 | `[1,1,1]` | 1 |
| 0.9 | `[1,3,3]` | 3 |
| 1.5 | `[2,1,1]` | 1 |
| 3.0 | `[1,2,1]` | 1 |

`K_int=0.9` is the unique maximum-median selection. No cell reaches median
`B_MIN=4`; therefore `feasible=false` and the emitted token is exactly the
frozen one. Every table-row B equals its stored certified-label count. The
informational, non-pinned oversampling result is `[1,3,3]` at each of
`N_census=64,256,1024`.

The canonical pilot, fresh census artifact, and result-embedded census have the
same normalized scientific payload after removing wall time and the in-memory
`_written_to` annotation:

`829490d7b2b7bfb78e90aee435c840079526665d4c8b9b2b852e6eda4e0408eb`

## Early-exit contamination check

The result contains no `calibration`, `per_seed`, `adjudication`, or scientific
`tokens` payload. The progress receipt has exactly `identity` and
`census_pilot`.

The executed path was:

1. strict provenance gate;
2. synthetic G5 branch-reachability checks;
3. frozen census;
4. persist census and progress;
5. observe `feasible=false`;
6. persist the VOID result;
7. return before `calibration_battery`.

No actual calibration, wire selection, G0–G4 physics gate, training, null arm,
verdict seed, or T1–T4 code ran. G5 ran only on handcrafted synthetic arrays and
branch mutations; it performed no scientific training or vehicle evaluation.

The three verdict receipt files were born together. The canonical pilot and
tracked inputs were untouched. The progress receipt is legitimate for this run:
its identity equals the result identity, its census equals the result census,
and—after removing `_written_to`—it equals the census-run artifact. It contains
no later-stage payload, and the pre-fire referee established that no checkpoint
existed before this fresh run.

## Non-outcome-changing punches

- Checkpoints bind code/config/runtime but not payload schema or digest. Never
  resume this campaign; repair before a later campaign.
- `_written_to` embeds an absolute worktree path after the census artifact is
  written, making result/progress bytes path-dependent.
- The result omits argv, start/end timestamps, exit status, and hashes of the
  census/progress/log receipts. These should be mandatory in the next rig.
- The formal launch gate correctly recorded `unexpected_untracked=[]`; all
  receipt and review files were created after that check.

## Adjudicated disposition

Commit the three receipts with both review transcripts and retire v2.4 as VOID.
The chain vehicle cannot host the steering question. Do not let this PASS cross
the quarantine boundary into any downstream campaign or into §13.
