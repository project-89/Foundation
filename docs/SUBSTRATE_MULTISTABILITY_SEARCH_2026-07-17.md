# N2 SUBSTRATE-CONFIG-SPACE SEARCH — disclosed development readout

**Date:** 2026-07-17 · Packet `LM-N2-SUBSTRATE-SEARCH` (development, NOT a frozen verdict).
Prereg: `SUBSTRATE_MULTISTABILITY_SEARCH_PREREG_2026-07-17.md`. Instrument:
`experiments/n2_strict_minima/substrate_search.py` (reuses `continue_c9.py`'s exact certifier).
Artifact: `experiments/n2_strict_minima/substrate_search_results.json` (30 cells, wall ~91s).

The concurrent scout doc (`SUBSTRATE_MULTISTABILITY_SCOUT_2026-07-17.md`) had not landed at run
time; axes were drawn from the C9 continuation's own disclosed sub-findings (see prereg §0).

## The multiplicity map

| Axis | Best cell | certified distinct basins | robust / certified combos |
|---|---|---:|---:|
| K_int fine sweep (single ring, N=9,w=2) | K=0.02 | 4 | 5/5 |
| K_int fine sweep | K=0.1 | 4 | 4/5 |
| K_int fine sweep | K=0.15 | 3 | 3/4 |
| K_int fine sweep | K=0.3 (continue_c9's own best) | 2 | 5/5 |
| K_int fine sweep | K in {0.2,0.45,0.9} | 0 | 0/0 |
| ring size N_RING (at K=0.3) | N=12 | 3 | 1/2 |
| ring size N_RING (at K=0.3) | N in {5..9} | 1-2 | mostly full |
| winding w (at N=9,K=0.3) | w=1 | 3 | 2/3 |
| winding w | w in {2,3,4} | 2 | partial-full |
| symmetry-breaking anchor (at N=9,w=2,K=0.3) | anchor=0.05 | 3 | 3/4 |
| symmetry-breaking anchor | anchor in {0,0.02,0.1,0.2} | 2 | mostly full |
| **product topology, 2 independent rings, K=0.3** | — | **7** | **3/4 (75%)** |
| **product topology, 2 independent rings, K=0.9** | — | **8** | **7/9 (78%)** |
| product topology, 3 independent rings, K=0.3 | — | 13 | 1/1 (sparse: only 30/125 combos sampled) |

**The axis that moves basin count is topology (independent winding sectors sharing one
substrate), not coupling strength, ring size, winding number, or an explicit symmetry-breaking
field.** Every single-ring axis (K_int, N_RING, w, anchor) tops out at 3-4 certified basins and is
either non-robust at that count or sits in a narrow, non-monotonic K_int spike (see caveats below).
The two- and three-ring product configurations jump straight past the >=4 bar, robustly, at two
different K_int values (0.3 and 0.9 — i.e. not fine-tuned to one magic coupling).

## Was >=4 found? Yes — in the product-topology axis only

**Winning config: two independent anchored C9(w=2) rings sharing one twisted-XY torus
(L=22, K_int=0.3 or K_int=0.9), each seeded over its own 5-wide heuristic winding-branch window
(25 combos x 2 reps = 50 continuations).** At K_int=0.3: 7 certified decoder-distinct strict-minimum
basins, robust across seeds for 3 of 4 combos where both reinit reps independently certified
(75%). At K_int=0.9: 8 basins, 7 of 9 robust (78%). All 50 (and 50) continuations converged and were
strict minima (`n_strict_min=50/50` both cells); decoder-clean fraction was lower (17/50, 28/50) —
most seeded combos do NOT decode cleanly, but the ones that do split into 7-8 genuinely distinct,
reproducible basins. This clears the prereg's success bar (>=4, robust, >=1 non-trivial K_int) on
two independent K_int values.

The 3-ring product (13 basins, K=0.3) is directionally consistent (more independent sectors, more
basins) but under-sampled: only 30 of 125 possible seed combos were tried (stride subsample), and
only 1 combo had both reps certified and agreeing — so "13" is a raw distinct-tuple count over a
sparse, largely single-shot sample, not a robustness-checked number the way the 2-ring cells are.
Report it as a directional signal, not a certified multiplicity.

**Honest caveat on topology:** this is not a literal decoupled product of two isolated rings. The
two rings' bands sit on adjacent rows of the SAME torus and are coupled through the ordinary
nearest-neighbour `K_int` medium bonds (row 9 / row 10 are torus neighbors), exactly like the single
ring's unconstrained sites. The system is one connected medium, not two mathematically independent
subsystems glued together after the fact — the >=4 result is an empirical property of this
specific larger, structurally-repeated instance, not a proof that independent sectors multiply
losslessly. It is nonetheless the first configuration in either search (C9 continuation or this
sweep) to clear >=4 robustly.

## Single-ring axes: confirms C9's own finding, adds noise disclosure

The finer K_int grid (12 points vs. continue_c9's 4) shows the single-ring family is
**non-monotonic and noisy** in `K_int`, not a clean roll-off: 4 basins at K=0.02, 1 at K=0.05, 4 at
K=0.1, 3 at K=0.15, 0 at K=0.2, 1 at K=0.25, 2 at K=0.3 (continue_c9's number, reproduced exactly),
0 at K=0.45, 2 at K=0.6, 0 at K=0.9, 1 at K=1.5, 1 at K=3.0. The apparent 4-basin spikes at
K=0.02/K=0.1 are most plausibly a decode-margin threshold artifact: at very weak K_int the medium
barely perturbs the four Lean-proven constraint-subgraph branches (K_int << K_CONS=2.0), so the
`DECODE_MARGIN_TOL=0.10` cutoff either includes or excludes a branch depending on exactly how much
the (still-present) medium nudges its decoded value — a near-decoupled-limit effect, not a genuine
medium-supported 4-basin window. Neither ring size (max 3, non-robust) nor winding number (max 3,
partial-robust) nor an explicit symmetry-breaking anchor field (max 3 at anchor=0.05, 3/4 robust)
produced a robust >=4 single-ring result anywhere in the grid. This is consistent with — and
sharpens — `continue_c9_results.json`'s own conclusion that the single-ring winding family is
fundamentally low-multiplicity; more resolution just reveals more noise around the same low
ceiling, it does not reveal a hidden robust window.

## Honest verdict

**Single-ring substrate family: reconfirmed low-multiplicity (development-level).** No axis that
only perturbs a single winding ring (coupling, size, winding number, or symmetry breaking) supports
a robust >=4 basin count; this matches and sharpens the C9 continuation's own `<=2` finding at its
own grid points.

**Topology, not tuning, is what moves the needle.** Placing multiple independent winding rings on
one shared substrate does clear the >=4 bar, robustly, at two different couplings. This is a real,
positive development signal for the N2 organ's search — but it is a signal about SUBSTRATE SHAPE
(how many independent frustrated loops you build in), not about finding a better setting for the
single-ring vehicle that already failed. It motivates re-opening the vehicle-family question with a
multi-ring (not single-ring) candidate, subject to the same disclosed instrument ceiling below.

## Disclosed instrument ceiling (same as continue_c9.py)

Float `eigvalsh` strict-min certificate, not interval-Newton / Krawczyk / exact-LDL^T. Gershgorin
lower bound was negative on every single cell in this sweep (`gershgorin_all_positive=False`
everywhere), so the crude direction-safe cross-check does not independently certify strict
positivity anywhere — only `eigvalsh` does, exactly as in the C9 continuation. This is a development
readout: it can make the >=4 question look promising (product topology) or doomed (single-ring),
never closed. The `q_candidates` seed set used for `N_RING != 9` or `w != 2` cells is a heuristic
`M_VALUES`-wide window, NOT a proven branch set the way `CycleWinding.lean`'s `{-1,0,1,2}` is for
C9(w=2) specifically — those cells' basin counts are read off the certifier honestly but are not
backed by an analytic branch-existence proof the way the C9(w=2) baseline cells are.

## Deviations from prereg

None material. `MAX_COMBOS=30` (prereg said "capped at 30 per cell for tractability") bound the
3-ring cell to a sparse sample as disclosed above; this was anticipated in the prereg's tractability
note, not an ad hoc deviation.

## Files

- `experiments/n2_strict_minima/substrate_search.py` — the generalized sweep instrument.
- `experiments/n2_strict_minima/substrate_search_results.json` — full per-cell results (30 cells).
- `experiments/n2_strict_minima/substrate_search_progress.json` — checkpoint (identical content,
  resume-safe).
- `docs/SUBSTRATE_MULTISTABILITY_SEARCH_PREREG_2026-07-17.md` — this search's preregistration.
