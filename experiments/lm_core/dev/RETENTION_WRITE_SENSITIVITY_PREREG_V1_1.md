# RETENTION WRITE SENSITIVITY — PREREGISTRATION v1.1 (2026-08-13)

Amends v1 (`ef61719`, record `LMEV-0069`) **by new commit**; v1 and its record are byte-unchanged.
Fresh review returned **FATAL** on three concrete defects. All three were re-verified at source
before this amendment; none is procedural. Author `claude-fable`, session
`20260813T065701Z-claude-fable-872de313`. **No credit; RETENTION cannot be promoted by this
experiment; `WRITE_SIGNAL_ABSENT` is not re-scored.**

## D1 — WRONG SEED (verified; it corrupted a measurement, not just a plan)

v1 named the run's seeds as `32452843 / 49979687 / 86028121`. The sealed replay receipts of
`RETENTION_WRITE_READ_LOCALIZE_1` name **`32452843 / 49979687 / 67867967`**. I pattern-matched a
prime sequence instead of reading the receipt — both candidates are primes from the same list, which
is precisely why the guess felt safe.

This contaminated the diagnostic in v1 §1, not only the D0 arm. Recomputed on the correct seed:

| seed | ‖ΔK‖_F | ‖K₀‖_F | ratio | max\|ΔK\| | binding cap |
|---|---|---|---|---|---|
| 32452843 | 0.3951 | 12.7228 | 0.0311 | 0.08428 | entry 0.10 |
| 49979687 | 0.4567 | 12.7835 | 0.0357 | 0.10000 | entry 0.10 |
| **67867967** | **0.4346** | **12.8154** | **0.0339** | **0.09380** | **entry 0.10** |

**Corrected conclusion: all three seeds of the actual run are bound by the per-entry cap.** v1's
claim that the non-negativity floor bound on one seed came *entirely from the seed that is not in the
run* and is withdrawn. The headline is unchanged and slightly cleaner: the realized write is
**3.1–3.6% of ‖K₀‖_F** against a 25% permitted budget, with `MAX_ENTRY_WRITE` binding throughout.

## D2 — THE POSITIVE CONTROL WAS UNREACHABLE BY THE MECHANISM I FROZE

`U` is unit-Frobenius-normalized, so `‖a·U‖_F = a`, and `a ≤ norm_cap = MAX_WRITE_FRACTION·‖K₀‖_F`.
Therefore **ratio ≤ 0.25 by construction.** v1 §3 froze *"only `MAX_ENTRY_WRITE` is relaxed"* while
its own table demanded a 0.50 control. That is a flat internal contradiction: the must-fire arm could
never fire, and had the experiment run, `INSTRUMENT_INSENSITIVE` would have been reachable for a
reason that has nothing to do with the instrument.

## D3 — THERE WAS NO DOSE OPERATOR

`a = min(norm_cap, entry_cap, nonneg_cap)`, nudged toward zero. Dose was never a settable quantity,
so v1's "target ratio" column was aspirational and **monotonicity in dose was undefined** — there was
no mechanism by which dose varied.

## §1 — THE FIX: dose becomes a controlled variable, caps become reporting guards

**Dose operator (frozen).** For a target ratio `ρ`, the write is exactly

```
a(ρ) = ρ · ‖K₀‖_F ,        ΔK = a(ρ) · U        (U unit-Frobenius, so ‖ΔK‖_F/‖K₀‖_F = ρ exactly)
```

`ρ` is the controlled variable; the realized ratio is asserted equal to `ρ` at run time.

**The three former caps are demoted from silent determinants to recorded guards.** At each `ρ` the
run records `max|ΔK|`, whether `K₀ + a·U` remains a valid coupling, and which guard — if any — would
have bound. **A guard that would bind does not clamp the dose; it marks that `ρ` UNREACHABLE on that
seed and the arm reports `DOSE_UNREACHABLE`.** Silent reduction is what produced the original
3%-vs-25% gap, and it is forbidden here.

**Ladder:** `ρ ∈ {0.03, 0.06, 0.12, 0.25}`, plus the constructed control below. `ρ = 0.03`
reproduces the original amplitude and must reproduce `WRITE_SIGNAL_ABSENT` as a regression check.

## §2 — THE CONSTRUCTED POSITIVE CONTROL (replaces "0.50 feels large")

`ρ_PC` is **computed offline, deterministically, before any scoring run**: the smallest `ρ` at which
the oracle energy of the correct pattern is below all five competitors **on the unseen sites, by a
margin `m ≥ 0.05` in normalized energy units, on every scoring seed.** This is a closed-form sweep
over the committed energy oracle with no substrate evolution — it costs seconds and is a property of
the constructed carrier, not of the detector.

The control is then: write at `ρ_PC` and require the detector to fire. **A detector that misses a
write whose correct answer is provably the energy minimum by a stated margin is broken, and that is
the only reading of a `PC` failure.**

**If no reachable `ρ` achieves margin `m` under the valid-coupling constraint, that is itself a
reportable outcome** — token `NO_CONSTRUCTIBLE_CONTROL` — and it means this write geometry cannot
produce a decidable signal at any admissible amplitude, which would be a finding about the *write*,
not the detector, and a stronger result than anything v1 could have produced.

## §3 — ORACLE-DECODER ARM (added; separates two failure modes)

The v1 sweep could not distinguish *"the write is too quiet"* from *"the decoder is too dull,"*
because every arm used the same decoder and bar. Added arm `OD`: at each `ρ`, score with a decoder
given the correct pattern index and required only to confirm the energy ordering. If `OD` succeeds
where the real decoders fail, the write carries recoverable information and the **decoder** is the
limiting element; if `OD` also fails, the **write** is.

## §4 — SEEDS, STATISTICS, TOKENS

**Seeds.** `D0` regression: `32452843 / 49979687 / 67867967` (the run's actual seeds). Ladder,
`PC`, `OD`, and no-write `NW`: fresh `15485863 / 32452867 / 49979693`.

**Statistics** inherit `RETENTION_WRITE_READ_LOCALIZE_1` unchanged — same bar, same test, same trial
count, same non-convergence handling. Monotonicity is now well-posed because `ρ` is controlled; it is
reported, and non-monotonicity is a finding rather than a defect.

**Tokens.** `SENSITIVITY_FLOOR_FOUND` (PC fires; smallest `ρ` clearing the bar is the floor — if
above 0.03 the original null sat below instrument resolution) · `ABSENT_AT_FULL_BUDGET` (PC fires, no
ladder arm clears through `ρ = 0.25`) · `INSTRUMENT_INSENSITIVE` (PC fails at a constructed,
provably-decidable dose) · `NO_CONSTRUCTIBLE_CONTROL` (§2) · `DOSE_UNREACHABLE` (guard would bind) ·
`NON_MONOTONE` · `INCONCLUSIVE` (D0 fails to reproduce, or `NW` clears chance).

**No tuning of `ρ`, `m`, seeds, bars or guards after this commit.**

## §5 — PROCESS NOTE

The v1 review exists only in conversation and is bound to no committed object. Its three findings are
correct and were verified independently here, but by the doorway's own precedence ladder an unrecorded
review is narrative, not evidence. **A review that gates a build should be a committed artifact.**

## §6 — REVIEW GATE

Fresh FATAL-capable review of this amendment before any build. Attack: whether `m ≥ 0.05` is a
defensible decidability margin; whether `ρ_PC` computed on the oracle can fail to be detectable for a
legitimate reason that does not mean "broken detector"; whether demoting the guards changes the write
direction rather than only its scale (it must not); and whether `OD` is a genuine discriminator or
merely an easier task.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
