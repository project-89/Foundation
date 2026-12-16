---
doc_id: foundation-exp-lp100-results
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-exp-lp100-preregistration
    relationship: reports
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [Module-100, EXP-LP-100, benchmark, multiscale]
last_sync: 2026-12-15
sync_notes: Local Rung 3.1 handoff for Foundation integration.
---

# Rung 3.1 · Can collective motion find a better fold?

## Story Emerging from the Data

Moving groups of residues changed which structures the search found. **The energy-selected
structure was farther from the experimental reference on all three long targets.** The
clearest example was 1VII. The multiscale run lowered the best common energy from −26.72
to −32.11 kcal/mol, beating both K=0 controls, while selected RMSD rose from 6.70 to 7.88 Å.
Even the closest multiscale candidate on 1VII was 7.56 Å away. Selection alone could not
recover the previous result from those eight outputs.

The only primary target with better selected RMSD than original Living was 1FSD
(9.18 to 7.12 Å). The closest multiscale output anywhere in the six-target panel was
3.87 Å on 1L2Y, where the energy-selected output was 4.64 Å. No blind multiscale trial reached
2 Å. The model still ranked each relaxed reference first in its particular 33-structure
panel. Recognition among those choices gives no guarantee that blind search will find
the reference or that it is the global energy minimum. Frozen-Hi also gave a more
negative decoy Z-score on four of six targets.

Only one of 48 multiscale kink trials improved on its starting structure by more than
0.5 Å. On 1LE1, multiscale beat the original sampler in 9/12 paired trials and beat
the matched Frozen-Hi control in 11/12. Yet its median error rose from a starting
2.68 Å to 3.65 Å. Beating a control can mean losing less of the starting structure.

**Two of seven decisions passed.** Both concern properties already seen in LP099.
Both versions of G08 failed on the same four conditions. The multiscale minimum common
energy lost to K=0 on 1CRN and 1PGB. On 1LE1 the best RMSD was 4.64 Å (required below
3.8) and best GDT was 0.375 (required above 0.50). The pooled annealed fraction exceeded
99.75% on each target. No engagement pool was empty. This pooled diagnostic cannot
establish the history of the selected trajectory.

The multiscale Living arm accepted 113,895 of 255,424 two-site proposals and 106,749
of 255,424 four-site proposals. The collective moves were active. This particular
schedule did not resolve either the longer-chain search problem or kink recovery.
The result leaves open how much error is due to the proposal distribution, the
energy model or their interaction.

## Locked decisions

- **Fail** — All prior G08 thresholds against original K=0
- **Fail** — All G08 thresholds against matched K=0
- **Fail** — Lower minimum common energy than original Living and matched K=0 on all three long targets
- **Fail** — Lower selected RMSD and higher selected GDT than original Living on all three long targets
- **Fail** — Paired wins and improvement from the initial kink on every target
- **Pass** — Reference recognition against the shared decoy panel
- **Pass** — No accepted polish energy violations

## Blind structure prediction

The same eight seeds were used for every arm within a target. Each arm selected its lowest
internal final energy. Values below use a single proper Kabsch alignment of Cα coordinates.
GDT is the LP099 fraction averaged at four cutoffs. The last column uses the reference to
choose the closest of eight multiscale runs after the search. That figure is an oracle bound.

| Reference | Selected RMSD, multiscale (Å) | Original (Å) | Single-site (Å) | Matched K=0 (Å) | GDT, multiscale / original | Oracle RMSD (Å) |
|---|---:|---:|---:|---:|---:|---:|
| 1LE1 | 5.86 | 4.78 | 5.89 | 4.08 | 0.250 / 0.375 | 4.64 |
| 1L2Y | 4.64 | 4.24 | 4.12 | 5.42 | 0.438 / 0.375 | 3.87 |
| 1FSD | 7.12 | 9.18 | 7.26 | 6.66 | 0.241 / 0.179 | 6.03 |
| 1VII | 7.88 | 6.70 | 8.02 | 9.58 | 0.188 / 0.257 | 7.56 |
| 1CRN | 10.70 | 10.59 | 8.79 | 11.03 | 0.109 / 0.179 | 9.40 |
| 1PGB | 13.23 | 12.52 | 12.10 | 12.60 | 0.040 / 0.049 | 10.21 |
| 2GB1 | 13.30 | 12.76 | 12.18 | 12.46 | 0.040 / 0.031 | 10.60 |

2GB1 is a second reference for exactly the 1PGB predictions. It contributes no independent
trials or primary decisions. The original sampler already included adjacent two-site twists
on its 35% proposal branch. The single-site control removes the second twist. The noisy
update still evolves all degrees of freedom.

### Minimum common energy across eight outputs per arm

Every final geometry was rescored with the original sequence and equilibrium living
couplings. The minimum of this common score can come from a different seed than the
structure selected above. Values are model energies in kcal/mol.

| Target | Multiscale | Original | Single-site | Matched K=0 | Original K=0 | Frozen-Hi | Frozen-DM | Shuffled |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1LE1 | -26.16 | -22.41 | -25.00 | -12.89 | -12.38 | -13.56 | -25.36 | -23.48 |
| 1L2Y | -28.15 | -31.85 | -31.17 | -13.54 | -13.05 | -15.78 | -25.51 | -15.83 |
| 1FSD | -30.27 | -41.58 | -40.69 | -22.38 | -22.89 | 15.95 | -40.47 | -26.49 |
| 1VII | -32.11 | -26.72 | -24.16 | -30.07 | -30.61 | 69.49 | -21.35 | -1.57 |
| 1CRN | -20.89 | -16.33 | -29.28 | -27.08 | -33.14 | 159.45 | -13.79 | 28.78 |
| 1PGB | 2.42 | -5.83 | -2.76 | -15.19 | -16.86 | 82.76 | 20.13 | 5.32 |

## Reference-informed controls

Each kink panel starts from one fixed perturbation of the reference. Wins count paired
seeds with strictly lower final RMSD. Recovery counts improvements exceeding 0.5 Å from
the starting kink. The decision requires at least seven of twelve in each count on each
target. These starts cannot establish blind prediction.

| Target | Initial RMSD (Å) | Multiscale median (Å) | Original median (Å) | Wins vs original | Wins vs matched Frozen-Hi | Recovered |
|---|---:|---:|---:|---:|---:|---:|
| 1LE1 | 2.68 | 3.65 | 4.21 | 9/12 | 11/12 | 1/12 |
| 1L2Y | 4.62 | 4.75 | 4.85 | 6/12 | 3/12 | 0/12 |
| 1FSD | 6.03 | 7.74 | 6.47 | 4/12 | 4/12 | 0/12 |
| 1VII | 4.07 | 8.28 | 8.07 | 6/12 | 5/12 | 0/12 |

The shared equilibrium scorer evaluated one relaxed reference and 32 decoys per target.
The numbers are descriptive Z-scores using the population standard deviation of the
decoys. A more negative value places the reference further below the mean decoy energy.
Every Living search method uses this same scorer.

| Target | Living rank | Living | K=0 | Frozen-Hi | Frozen-DM | Mean of 8 shuffles |
|---|---:|---:|---:|---:|---:|---:|
| 1LE1 | 1/33 | -3.67 | -0.65 | -3.62 | -2.80 | -1.87 |
| 1L2Y | 1/33 | -5.74 | -0.86 | -7.41 | -4.94 | -0.82 |
| 1FSD | 1/33 | -4.43 | -2.51 | -7.73 | -5.94 | -2.96 |
| 1VII | 1/33 | -8.89 | -4.27 | -9.60 | -7.68 | -4.74 |
| 1CRN | 1/33 | -9.08 | -5.92 | -7.99 | -7.47 | -4.85 |
| 1PGB | 1/33 | -16.68 | -10.17 | -17.19 | -14.47 | -13.96 |

## What Lean establishes

[Module 100](../../Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean)
proves rigid chord geometry, equality of acceptance-weighted forward and reverse swap
fluxes, and a conditional dissipation identity for coupled living CliffordCLR. Strictly
greater dissipation needs positive mobility and positive weight on a nonzero projected
component. The probability ratios assume the motif hit model. The exponential comparison
assumes linear mode decay. Neither gives a general folding time. The blind search uses
torsion pivots, which can displace downstream sites. The kink intervention uses the
projectors in a clipped noisy optimizer. The complete discrete optimizer has no claim of
exact detailed balance or of a kernel-verified convergence rate.

The first review found one overstatement of the bridge and two inaccurate descriptions
of the swap and dissipation laws. Commit `ed72c5063` revised comments and four generated
registry entries. The second review closed all three findings. The 12 public theorem
statements and proofs were unchanged. All 12 passed the axiom allowlist. The formal
build passed with warnings treated as errors for this module. The generated registry
contains 3,351 nodes. Part 4 has [24/24 rooted conjuncts](../../generated/BRIDGE_AUDIT.md).
This measures coverage of the conclusions exported by that theorem. Parts 1–3 are
classified as mathematics. The separate experiment review found no blocking issue.

## Reproduction and custody

Use the [frozen specification](exp-lp100-preregistration.md) and the
[driver](exp_lp100_multiscale_living_protein_folding.py). The
[C diff](exp_lp100_multiscale.patch) applies in a temporary directory. The original
LP099 source, reference data and [R2 receipt](results/exp_lp099_results.json) are unchanged.
Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0, the system patch utility and Apple Clang 17
were used locally. The JSON contains the full input manifest and compiler flags.

From a clean checkout of the pre-run commit, these commands produce two separate receipts.
Run them from the repository root, with a fresh external output directory for each run.

```sh
lp=experiments/lattice_physics
driver="$lp/exp_lp100_multiscale_living_protein_folding.py"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 "$lp/test_exp_lp100.py"
first=$(mktemp -d)
second=$(mktemp -d)
python3 "$driver" --workers 4 --output-dir "$first"
python3 "$driver" --workers 4 --output-dir "$second"
cmp "$first/exp_lp100_results.json" "$second/exp_lp100_results.json"
```

On the results commit, `python3 experiments/lattice_physics/exp_lp100_multiscale_living_protein_folding.py --verify`
checks the sidecar, input hashes, [summaries](exp_lp100_summary.py) and historical
control parity without running trajectories. The [standalone comparison](results/exp_lp100_comparison.html)
is generated from the [raw receipt](results/exp_lp100_results.json) with
[render_lp100.py](render_lp100.py).

### Local verification

Two independent four-worker processes compiled the C source separately at clean commit
`4a6eed2b967ecfe6b66bcc230d58bc9a99d04bbd`. Their JSON files, SHA-256 sidecars and rendered
HTML matched byte for byte. The run comprised 384 blind trajectories, 336 kink trials
and six decoy banks. All 504,000 final polish iterations completed with zero accepted
energy violations and zero exhausted line searches. This check applies to the polish
stage only. The stochastic trajectories use seeded random draws.

On the unchanged controls, 96 blind and 96 kink rows matched the recorded LP099 fields
exactly. All 792 unshuffled panel energies matched. A separate calculation from the raw
rows recovered all seven decisions. The original LP099 verdict remains 11/12.

| Item | SHA-256 |
|---|---|
| Module 100 | `774dcb42f540519464362e0c14361559828c636a9e3e384568f9626d81bb25b3` |
| Pre-run input manifest | `71258b1716b09a9b6b4db22b91c89f621d229dbb1d51509545f6b21d246c9475` |
| Compiled kernel source | `c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb` |
| Results JSON | `6ad35ff461c9ec13b7b55a0521302a189f9895d192ac799c863de45fc8e46237` |
| Standalone comparison | `21068e28536faf0098a2b572372bb903e6d8048df9941685e35def59ca54b54f` |
