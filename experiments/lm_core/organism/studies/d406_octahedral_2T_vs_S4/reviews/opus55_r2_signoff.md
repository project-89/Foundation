# Round 2 sign-off: `d406_octahedral_2T_vs_S4`

I ran no code. I checked four things against my Round 1 audit: the Round 1 → Round 2 diff, the regenerated `REPORT.md`, `generate_report.py`, and `provenance_check.log`.

**Provenance.** The hash block in the diff confirms what you said. The digests for the 5 locked code/dev files, `PREREG_LOCK.json` and `results_oct24.json` are unchanged from Round 1. Only `audit_extract.json` and `generate_report.py` changed. One correction to your note: the log does not prove `results_oct24.json` is unchanged. The log covers three things:
- the full lock-dict match, including `locked_at_utc`;
- the hashes of the 5 locked files;
- `-O` determinism of the report generator.

That `results_oct24.json` is unchanged is shown only by its matching digest in the report (see F2).

## 1. Blocking repairs: all 7 closed

| # | Repair | Where | Status |
|---|---|---|---|
| 1 | Remove "ONLY by π₁" and "topological"; limit the capacity argument to the S₄ half | Executive paragraph, comparator scope, Q1, §1 header, OC1 label | **Closed.** "Universal-Cover" stays in the title, but that is accurate: SU(2) is the universal cover. It does not claim a mechanism. |
| 2 | Headline backed by the primaries; the 2T half as a secondary with BH q; the sign-only breakdown | Verdict, promotable OC1/OC2 bullets, executive paragraph; `is_full_crossover` now uses BH q | **Closed.** The identity checks out: −0.0077 + 0.1818 = +0.1741. |
| 3 | §6B SO3 mechanism | §6B bullet 1 | **Closed.** It now says R is free per symbol and that the product sign depends on both factors. It names seeds 383 and 391 (pulled from the data, not typed in) and explicitly declines to give a mechanism. |
| 4 | Structural zero; "exact" → "approximate" | Promotable claim, §4 dependence note, §6 intro and † marks | **Closed** |
| 5 | 1-orient SU2 vs SO4 note | §6B bullet 3 | **Closed.** All the numbers match my Round 1 recomputation: +0.0465 with signs 8/7/0 and p = 0.421; sgc signs 10/1/4 with p = 0.0068; z-partner rates 17.4% vs 17.9%; seed 386 at −4.7σ. |
| 6 | "Below Latin baseline" and "collapses completely" | §6B bullet 2, §1 | **Closed** |
| 7 | Hard-coded literals | All 13 literals listed in Round 1 are now computed | **Closed.** A small remainder is covered under F2 and F4. |

**No changes to the OC1–OC4 numbers.** The numeric columns of §3, §3B, §4, §5, §6 and §8 are unchanged. The only edits there are labels, added columns, and one clipped CI for SO4 on 2T.

The new qualifying-channel column also agrees with the existing data. SO3's best-channel `comm_norm` mean on 2T is 1.557. Assuming the three near-abelian seeds (386, 389, 391) are about 0.11 each and the other twelve are about 1.92, (12 × 1.92 + 3 × 0.11) / 15 ≈ 1.558, which matches.

## 2. Minor polishes: all closed

Each of these is now in the report:
- Bounded CIs, shown clipped and marked `*`.
- One labelled sgc estimator per sentence; the 0.988 vs 0.810 comparison is seed-mean on both sides.
- A method label on the Pratt column.
- `is_full_crossover` gated on BH q.
- An explanation that "0/300 unconverged" follows from zero cap hits.
- The U1 gradcheck reported as post hoc, with the mechanism marked as untested.
- A full lock-dict comparison.
- `_require` instead of bare asserts in the generator, with the locked modules' asserts disclosed.
- "(constr)" and "(thm)" labels on the embedding flags.
- Dependence and winner's-curse notes.
- The OC4 sanity-check framing and the `random_24` scope note.
- The terminology fixes.

## 3. New slips (wording and provenance only, no numbers)

- **F1. An unverifiable `-O` claim** (Q4 and §9). "The archived fresh run ran without `-O`" is not recorded anywhere in the artifacts. Replace it with: *"the fresh run's `sys.flags.optimize` was not recorded in `results_oct24.json` (operator-attested: run without `-O`)."*
- **F2. "Remain 100% bit-identical to Round 1"** (§9). This is true, but the generator asserts it without checking it. Either change the wording to "match the digests published in the Round-1 report", or pin the digests:
  ```python
  for fn, d in {"PREREG_LOCK.json": "0e6f2b435e7ef79a3e812d3531dc95db504e2af098d231fb02ff9952fb899211", "results_oct24.json": "4af62543d7fe72ec5a2e223060ebdcbb18c77dcfdd3387a7ab6fc6ee8060cd6c"}.items(): _require(hashes[fn] == d, f"{fn} changed since Round 1")
  ```
- **F3. "Matching `SO3_ch4`'s"** (§6B). Comparing 17.4% with 17.9% does not test whether the two rates are equal. Change it to "comparable to", and cite the `posthoc_1or_2T_SO4_vs_SO3_zpr` contrast. `extract_diagnostics` already computes it, but the report never prints it.
- **F4. Unguarded counts.** Q6 and §8 hard-code "One" and "single" for the gradcheck excursion, and §8B hard-codes "`0.000` per 100 sweeps". The §8B "follows by stopping-criterion construction" argument also depends on there being zero cap hits. Add guards so these fail loudly if the data change:
  - `_require(len(gc_fails) == 1 and gc_fails[0]["arm"] == "U1_ch8" and gc_fails[0]["regime"] == "finite_beta_prod", "...")`
  - `_require(tot_caps_all == 0, "...")`
- **F5.** In the §5 note, "despite no `z ↦ -1` representation" should be *"despite admitting no homomorphism with `z ↦ -1`"*. The per-symbol subtlety you fixed for SO3 in §6B applies to U1 too.
- **F6. The new LT definitions.**
  - LT-45 should read *"the double cover `SU(2) → SO(3)` (kernel `{±1}`, inducing `su(2) ≅ so(3)`)"*. As written, it calls a group map a Lie-algebra isomorphism.
  - For LT-116, "collapses 2T to 2T/Z" should read *"so every such homomorphism factors through `2T/Z ≅ A_4`"*. The image can be smaller than A₄.
  - **Check before promotion:** the report now defines what LT-45 and LT-116 say. I could not compare those definitions with the canonical lattice-theory registry, so grep it to confirm the IDs mean these things before the report goes out.

These are optional and need no new review:
- The title's "Double-Cover Universal-Cover" is redundant.
- The §4B row labels `UniversalCover_…` come from the generator rather than from locked keys, so they could be renamed.
- A one-line §2 note could record that the engine embeds quaternions as S·L(q)·S.

## 4. Verdict

**PASS-WITH-MINOR-POLISH.** No Round 3 is needed.

All 7 blocking repairs and all the requested minor polishes are cleanly closed, and OC1–OC4 are unchanged. F1–F6 are one- or two-line edits in `generate_report.py`, and none of them touches a statistic or the primary claim. After applying them:
1. Re-run `generate_report.py` so `provenance_check.log` and the digests for `REPORT.md` and `generate_report.py` refresh. The locked artifacts are not affected.
2. Do the LT-registry grep from F6.

With those two steps done, the report is cleared for promotion to `Foundation`.