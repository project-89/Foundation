# RETENTION WRITE — INSTRUMENT SENSITIVITY QUALIFICATION, PREREGISTRATION v1 (2026-08-12)

**Packet** `LM-CORE-RIG` · **author** `claude-fable` (session `20260813T001522Z-claude-fable-0ede7894`)
· **base** `83606ae` · **build/run role is NOT the author's** — `builder` is
`codex-retention-builder-v1-4`.

**This commit contains exactly this file.** No runner, no adapter change, no result. Ancestry is the
proof that this preregistration precedes every number it governs.

**This is an instrument-qualification experiment, not a retention claim.** It asks whether the
`RETENTION_WRITE_READ_LOCALIZE_1` detector *could have seen* a signal — a question about our tool.
A pass grants no retention, memory, capability, claim or rung credit, and nothing here re-scores
`WRITE_SIGNAL_ABSENT`, which stands as an independently reviewed result at its stated scope:
*"the frozen bounded sparse Hebbian write failed the preregistered content-specific energy-signal
bar on every seed; this does not prove that all K writes or all memory geometries fail."*

## 1. Why this exists

A read-only diagnostic over the committed inputs module (deterministic regeneration from the
committed blob at the seeds named in the sealed replay receipts, **not** a reading of the sealed
matrices, which lived in a `/tmp` directory that no longer exists) measured the realized write:

| seed | ‖ΔK‖_F | ‖K₀‖_F | ratio | max\|ΔK\| | binding cap | ‖ΔK − ΔKᵀ‖_F |
|---|---|---|---|---|---|---|
| 32452843 | 0.3951 | 12.7228 | **0.0311** | 0.08428 | entry 0.10 | 0.00e+00 |
| 49979687 | 0.4567 | 12.7835 | **0.0357** | 0.10000 | entry 0.10 | 0.00e+00 |
| 86028121 | 0.3654 | 12.3802 | **0.0295** | 0.07870 | non-negativity | 0.00e+00 |

Two facts follow, and both are about the instrument rather than the substrate:

1. **The write reached ~3% of the background coupling norm while `MAX_WRITE_FRACTION` permitted
   25%.** The binding constraint was never the norm budget the design was reasoned against; it was
   `MAX_ENTRY_WRITE = 0.10` (saturated exactly on seed 49979687) and, on one seed, the
   non-negativity floor. Roughly **8× of the design's own budget went unused.**
2. **The write is exactly symmetric** (`raw[i,j] = raw[j,i]` in `normalized_hebbian`), so its
   antisymmetric part is identically zero. Correct-vs-wrong write separation is 4.3–4.8% of ‖K₀‖ —
   that is the entire discriminative signal the decoder had to resolve against a frustrated
   background.

**The general defect this exposes:** the review chain for that experiment was clean — sealed
manifest, instrument qualification, independent build review, independent result review, PASS with
zero punches — and every check verified that the experiment *ran as specified*. **None asked whether
the specification could detect the thing it was looking for.** A null is only informative if the
instrument could have produced a positive.

## 2. The narrow question

**At what write amplitude, if any, does this detector distinguish `K` from `K₀` and `K_w`?**
Equivalently: what is the instrument's sensitivity floor, and does the original 3% dose sit below it?

## 3. Design (frozen)

Everything except write amplitude is unchanged from `RETENTION_WRITE_READ_LOCALIZE_1`: same
`P = 6` patterns over `N = 24` sites, same 55-pair mask, same `CUE_SITES = 8` with scoring on unseen
sites, same decoders, same energy oracle, same terminal criterion.

**Only `MAX_ENTRY_WRITE` is relaxed**, so the norm budget becomes the binding constraint. Dose ladder,
expressed as realized ‖ΔK‖_F / ‖K₀‖_F, each dose recorded per run rather than assumed:

| arm | target ratio | purpose |
|---|---|---|
| `D0` | ~0.03 (original caps, original seeds) | **regression check** — must reproduce `WRITE_SIGNAL_ABSENT` |
| `D1` | 0.06 | ladder |
| `D2` | 0.12 | ladder |
| `D3` | 0.25 (the design's own norm budget) | ladder — full permitted dose |
| **`PC`** | 0.50 (deliberately over-budget) | **POSITIVE CONTROL — must fire** |

The `PC` arm is the point of the experiment. **If the detector cannot distinguish a write at twice
its own budget, the detector is insensitive and `WRITE_SIGNAL_ABSENT` carries no information about
the substrate at all.** A negative control (`NW`, no write) must remain at chance throughout.

**Seeds:** `D0` reuses `32452843 / 49979687 / 86028121` for the regression check only. `D1–D3`, `PC`
and `NW` use fresh seeds `15485863 / 32452867 / 49979693`, disjoint from every seed used in this line.

## 4. Acceptance and outcome tokens (precommitted)

- **`SENSITIVITY_FLOOR_FOUND`** — `PC` fires; detection is monotone non-decreasing in dose; the
  smallest dose clearing the original bar is reported as the instrument's floor. If that floor lies
  **above 0.03**, then the original null sat below the instrument's resolution and is an amplitude
  artifact, not evidence about K.
- **`ABSENT_AT_FULL_BUDGET`** — `PC` fires but no arm through `D3` clears the bar. Amplitude is not
  the explanation; the frustrated landscape or the write geometry is implicated, and the
  connection/antisymmetric write becomes the motivated next direction rather than a speculation.
- **`INSTRUMENT_INSENSITIVE`** — `PC` does **not** fire. The detector cannot see a signal it should
  see. `WRITE_SIGNAL_ABSENT` then says nothing about the substrate, and the *instrument* is the
  object requiring repair.
- **`NON_MONOTONE`** — detection is not monotone in dose; report as-is, do not tune.
- **`INCONCLUSIVE`** — `D0` fails to reproduce `WRITE_SIGNAL_ABSENT`, `NW` clears chance, or any
  budget/replay violation.

Statistics inherit `RETENTION_WRITE_READ_LOCALIZE_1` exactly — same bar, same test, same trial
count, same non-convergence handling. **No tuning of doses, seeds, bars or caps after this commit.**

## 5. Scope fence

No maintenance, no delay, no sequence, no SU(2), no connection or antisymmetric write, no organ
promotion. `RETENTION` stays at its current status regardless of outcome; this experiment cannot
raise it, because measuring a detector's resolution is not evidence that the substrate retains.

## 6. Review gate

One focused review before build. Attack lines invited: is `PC` at 0.5 genuinely large enough to be a
must-fire control on this landscape; does relaxing `MAX_ENTRY_WRITE` change anything other than
amplitude (it must not); is the monotonicity expectation defensible given the non-negativity floor
may bind at high dose on some seeds; and is `D0` a real regression check given it reuses burned
seeds for a purpose other than scoring the original claim.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
