# Nursery v0.15: the flattened candidate (dev record, 2026-10-15)

**Goal (Michael, 2026-10-15):** "make sure we have all the mechanisms understood". Then the next integration step: one
flat, readable learner instead of the 56-class wrapper chain of V014q3k, with the verified bugs fixed.

## 1. Flattening, provably equivalent

| step | file | how | check |
|---|---|---|---|
| generate | `learner_flat.py` | `flatten.py` (see below) | exact replay |
| rename | `learner_v015_exact.py` | `make_readable.py`: each module-qualified chain resolves to ONE canonical name (stops on a clash) | exact replay |
| fix | `learner_v015.py` | `make_v015.py`: five fixes as class flags | `NurseryV015Legacy` (all flags off) replays exactly |

**How `flatten.py` generates the flat class.**
- Every reachable legacy method version becomes one method `<name>__<Layer>` of a single class.
- `super()` calls and direct ancestor calls such as `L2.TwoSystemV092.address(self, ...)` are resolved to the exact
  version they reach today.
- Module-level names are qualified by their source module, so the monkey-patched settle wrappers resolve as before.

**Equivalence test (`equivalence/`).**
- `record_legacy.py` runs the real dev suites on the legacy learner at reduced size. It snapshots every top-level
  episode, every sleep and every 25th respond, before and after: learner state, organism (C, T, RNG) and return value.
- `replay_flat.py` loads each pre-state into the flat class, runs the same call and requires an EXACT match on the
  return value, the organism and every learner field.

| recording | steps | paths exercised | `learner_flat` | `learner_v015_exact` | `NurseryV015Legacy` |
|---|---|---|---|---|---|
| smoke (bandit, per_cue 2) | 49 | 4 sleeps | 49/49 exact | 49/49 exact | 49/49 exact |
| similar14 seed 104, per_cue 16 | 195 | supersede, CUSUM reopens, identity deferrals | 195/195 exact | 195/195 exact | (running) |
| bandit seed 101, per_cue 16 | 209 | R5 revision, supersede | — | 209/209 exact | — |
| capacity seed 101, per_cue 48 | 1156 | release, refusal, slow-store answers, recycling | — | 1156/1156 exact | — |

A larger similar14 recording (seed 102, per_cue 48) is being made to cover splits. No recording yet covers revocation
of a consolidated memory.

**Settle functions, made explicit.** The legacy chain used three settle wrappers, and which one ran depended on the
module a method came from.
- `settle_raw` is `organism_w1.langevin`.
- `settle_gated` stands for the v0.11 gated-engagement wrapper and the v0.12 gated-writes wrapper.
  - Both disconnect `mu_extra.gate_units` for the settle.
  - They act identically here, because every GatedMu this learner builds has `gate_writes` set.

## 2. The fixes (class flags of `NurseryV015`; derivations in the module docstring)

| flag | fixes | source |
|---|---|---|
| `FIX_RECURRENCE` | Recurrence logged once per episode, at the true interval. The gate ran about 12× per episode and logged repeats and zeros, so the stale threshold came out at about 10 instead of about 24. | v14 DESIGN "verified bugs" BUG 1 |
| `FIX_CONSOL_KEYS` | Consolidated memories keyed by a running counter. `len(consol)` collided with a live key after a revocation. | BUG 2 |
| `FIX_ALPHA_LOOKS` | No identity look before failure 3. An evidence run spends exactly 3 × 0.002 + 0.044 = 0.05 (`PermutationTest.organism_split_schedule_le`). | BUG 3 |
| `T_ROW_CAP = 1.10` | Every write to T (sleep EP replay, least-squares refit, T_rule) caps each output row sum. Derived from keeping \|w_L\| ≤ amp_max / 2 against the clamp-driven \|w_P\| = 4.68. | legality L4 (seed 104 clip) |
| `FIX_DISCONNECT` | Slow-store-only settles (T path, release test, sleep acceptance, nearest-memory read, EP replay into T) disconnect the hidden units, as reads always did. The encoding-key settle is gated. | inventory finding 8; D59d |

**Correction to v14.** The repeated gate did NOT inflate the `refused_evict` and `consol_hits` counters: refusals and
slow-store answers divert the episode at the first gate call.

## 3. Dev results

d115: `NurseryV015` on similar14 + capacity + bandit, dev seeds 101–104, running.
