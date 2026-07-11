# N2 v2.4 Built-Rig Referee — 2026-07-11

**Reviewed commit:** `3fff0fa93b613b2cd2622fa6ff9bfd8ce85a5493`

**Reviewed rig SHA-256:**
`dfc8de9360dc891a0dd8a9ff0c82543ffe64f2f65e1acccd347f9d30850f4ab6`

**Verdict:** **PASS-WITH-PUNCHES for the v2.4 early census VOID only.** A
fresh, checkpoint-free run at the reviewed clean commit is cleared to land
exactly:

`VEHICLE-INFEASIBLE-MULTISTABILITY`

The feasible-vehicle arm/null campaign is **FATAL / NOT CLEARED**. This review
does not clear §13, v3, steering efficacy, a criticality window, or any learned
arm.

**Independence:** fresh-context same-model procedural separation. This is not an
independent scientific replication. The referee did not invoke
`--run --confirm-verdict` and modified no files.

## Why the narrow VOID is sound

- The frozen pilot selects `K_int=0.9`, records `feasible=false`, and has B
  vectors `[1,1,1]`, `[1,3,3]`, `[2,1,1]`, `[1,2,1]` over the four frozen K
  cells. Its SHA-256 is
  `b0eb7e723a48886d9403426cd413264d29260b3cae5115360da2b789b4b80187`.
- The referee recomputed all cells read-only and reproduced them exactly.
  Increasing the non-pinned chord resolution from 21 to 201 and 2001 points did
  not change any of the twelve B counts.
- The committed smoke reproduces the canonical pilot except for wall time and
  guards its byte identity before and after smoke.
- The formal execution path exits immediately after the infeasible census and
  before calibration, wire selection, arm training, nulls, or T1–T4
  adjudication (`n2_steering.py:2505-2523` at the reviewed commit).
- §13 is explicitly proposed/not in force and cannot alter or rescue the v2.4
  chain token.
- The tracked-rig launch gate at the reviewed commit reports the rig and prereg
  tracked and clean, the blob equal to disk, the frozen v2.4 commit an ancestor,
  the canonical pilot valid, and the pinned Python/NumPy runtime correct.
- Synthetic feasible-fixture coverage is explicitly labelled `NON-VERDICT` and
  “NEVER A VERDICT OR VEHICLE SELECTION.”

The committed smoke was produced before the rig commit, but the recorded rig
hash equals the committed blob. The referee's clean strict-provenance check at
`3fff0fa` closes that launch-receipt gap for the narrow fresh run.

## FATAL blockers for any feasible-vehicle campaign

### F1 — frozen effective sample size 48 becomes 96

The prereg fixes 48 sequences per fold and `q_pair = sd / sqrt(48)`. The rig
constructs a 96-sequence pool, retains 96-value contrasts, and passes the whole
vector to `paired_stats`, which divides by `sqrt(96)`. The smoke statement that
foldwise q values are averaged is not implemented. This would shrink the
uncertainty ruler by approximately `sqrt(2)`.

### F2 — T2 leaks the fold-0 selection

Fold-specific A1/A2 selections are computed, but N-mod/N-order/N-sym inherit
only the fold-0 selected cell and score it over all 96 sequences. Half of those
graded sequences participated in that cell's selection.

### F3 — N-order preserves the transitions it is meant to destroy

The frozen null shuffles the visit sequence before training. The implementation
jointly permutes `(stream_input, stream_target)` pairs, preserving each observed
transition. It is therefore a strawman order null.

### F4 — G4 measures a different body

One g0-independent marginality certificate is copied into every G4 row. Its
source is a separate finite-temperature lattice, not the clamped N1 scaffold
under the structured drive. It cannot certify the required
steering/chaos/criticality triple for each g0 on the tested object.

### F5 — G0 does not establish or apply stable sign

G0 uses one settle pair rather than independent probes. Negative calibration
signs are returned but not applied to training, and the later check covers only
the first eta-trained network.

### F6 — the frozen wire-offset sign is algebraically reversed

The prereg writes `phi_ij = Phi_i - Phi_j`; for its declared force convention,
the fixed-point sign is `Phi_j - Phi_i`, which is what the rig uses. The mutation
test shows the old sign produces force `0.7514` where the corrected target force
is zero. This is harmless before the chain VOID but requires a formal erratum
before any feasible freeze.

## Additional punches

- G5 does not exercise production adjudication end-to-end: its positive and
  negative T2 cases call an unused single-seed helper, and it never calls
  `adjudicate_campaign`.
- Checkpoint identity hashes code/config/runtime but not a payload schema or
  payload hash. An identity-matched malformed progress file can omit mandatory
  gates and still be trusted on resume. No checkpoint existed before the
  cleared fresh chain run, so this does not contaminate that early census.
- The static strongest-null inventory and matched 15-cell budgets are present,
  but no committed verdict artifact has run either null.
- The 21-point chord resolution is an unpinned builder choice. The referee's
  201/2001-point sensitivity check makes it non-outcome-changing for the chain
  census, but a future strict-minimum vehicle needs a defensible, frozen
  non-connectivity instrument.

## Authorized next action

Run the exact clean reviewed commit once with the pinned interpreter and
`--run --confirm-verdict`. If and only if the artifact independently adjudicates
as the named early VOID, commit the census/result/progress receipts and retire
v2.4. Do not execute downstream code on a different vehicle until F1–F6 and the
checkpoint/G5 punches are repaired, amended, and re-refereed.
