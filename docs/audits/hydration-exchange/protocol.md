---
doc_id: foundation-hydration-exchange-protocol-001
version: 1.0.1
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-peptide-water-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection, water]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# When does replacing a water partner cost nothing?

We will test whether a buried group can make up for the water it loses by
forming an internal bond. The earlier rule could still charge a group that
had replaced everything it lost. We will check that arithmetic separately
from the effects of side chains, movement and changing contact strengths.

The expected benefit is a better choice among existing shapes. The test
can fail even if the accounting is exact. A group might lose a partner
elsewhere, or a closer shape might still have too much crowding and strain.
We will check both explanations before drawing conclusions.

## Technical Details & Receipts

### Numerical amendment before any choices or grades

The first attempt at `2adbf0232` halted before producing a candidate file.
A nearly perfect directional gate rounded to 1.0000000000000002. The amended
exchange switches project only excursions up to 1e−12 into [0,1], setting
the slope to zero on the flat branch. Larger excursions still fail.
The original control code, endpoint domain check, experimental arms, budgets,
measurements and decisions are unchanged. The complete run starts again
from a clean commit. The first source manifest and failure record are retained.

### Data and sealing

This is a new prospective relaxation on the known [peptide-water](../peptide-water/README.md)
pools at `764148ed735c660c498e19a751c17386a43563a9`. No new training,
native-based potential, native selection, sequence alignments or parameter search.
The hypothesis comes from these same pools. No independent generalization claim.

The [driver](../../../Tools/exchange_study.py) starts from clean Git, records
a source and input manifest, and passes only the prior anonymous candidate
packet to a worker. It contains sequences, input torsions and common stiffnesses.
Each case is relaxed independently. The archived blind set is 24 each for
1VII, 1CRN and 1PGB (8 multi, 8 base, 8 frozen_hi). The reference-derived kink
panel is 36 each for 1LE1, 1L2Y, 1FSD and 1VII. Keep these separate.

Hash all 216 candidates' final coordinates, phases, scores, site rows and
energy traces. Then hash every start choice, target ordering and within-generator
selection, including the no-motion rescore of the prior endpoints. Only then
open the archive for six probe inputs, relax them in a separate process and
seal those structures and scores. Only after that access reference coordinates,
the old trajectories and outcomes. No probe can win a blind pool. Ties use first
start and first archive ID. A tied probe ranks after tied candidates.
Replay all artifacts and sidecars byte for byte. Recompute the grade from raw
rows, independently check fitted distances and pair agreement for the two inherited
readouts, and reconstruct B and I from each primary start-selected endpoint
using an [independent implementation](../../../Tools/check_exchange_sites.py)
to 1e−7. Confirm all 666 prior trials including probes against the archived
C1 living phases, backbone, torsions, bends, traces and scores (scores to 1e−7).

### Per-site law and scope

Use the same ideal lengths, flexible φ, ψ, ω, bends, rotating side states,
LP096-derived constants, signed chemistry, sterics, and existing saturating
water-release credit. The [previous motion and guards](../peptide-water/protocol.md)
stay fixed, including the trans spring, the 2 Å cumulative centered Cα RMS
bound, the 4 Å site bound and the prior separate density term. The additional
nonpolar equilibrium reward for site load x is still Hx/(H+x), H = 1.60 times
hydrophobicity. No new nonpolar reward.

* Sites are incoming backbone amide H except the first and proline, all
  backbone carbonyl O and, in the full version, one eligible side group
  per residue. Use the existing donor or acceptor flags on SC or distal W/Y
  TIP. Dual-role sites have one budget. The chemical role masks come from
  the prior coarse representation, without new protonation or atom types.
* B = s/(6+s) where s sums the prior smooth 5.5–10.5 Å shell to Cα positions
  at sequence separation ≥ 3. I = 1−∏(1−h) over compatible directional pairs
  at that separation, including backbone–side and side–side in the full rule.
  Count each pair once. Backbone h is the prior bare LP099 H-bond gate.
  The new mixed and side gates use the inherited side radial bell and cutoff
  at d₀ = rᵢ+rⱼ+0.45 Å. Use H and O radii 0.55 and 1.38 Å and original side
  radii. Outward cosine ramps are 0.15–0.50 at O, 0.35–0.80 elsewhere.
  H and side radii here define a coarse gate, without a fitted solvent model.
* Exposure 1−B, useful internal replacement e = min(B,I) and unmet amount
  d = max(0,B−I) sum to one. The polar charge is 1.60 Σ d. At B=I=0.5,
  d=0 while B(1−I)=0.25. The previous product already vanished for I=1.
  An increase in burial cannot worsen the site if I covers the final B or
  grows at least as much as B. The corresponding sum needs unchanged or
  shrinking sites to incur no extra deficit. This [proof](../../../Tools/HydrationExchange.lean)
  concerns polar charge alone. It does not constrain other energies. A group
  may have several neighbors. This is a per-site conservation identity, with
  no exclusive atom-level bond matching or explicit solvent dynamics.

### Direct coupling and controls

Give each eligible polar group one additional positive strength K with its
aggregate replacement e as CliffordCLR alignment. Use the original potential
V(e,K) = K²/6 − e log I₀(K) and K′ = K + e I₁(K)/I₀(K) − K/3 at the current
geometry. Include 1.60 [V(e,K)−minₖ V(e,k)] in the moving energy to avoid
paying again for the same equilibrium credit. This transient cost is separate
from d and nonnegative. In the [kernel](../../../Tools/exchange_relax.cpp)
it enters both rotor and joint steps, including the gradient of the minimum.
At B=I take the covered branch. All steps use the actual recomputed energy
after projection. Both strength updates use the same accepted geometry.
Direct feedback is on a site's useful internal contacts as a whole. Individual
legacy contact updates still use their inherited alignments.

At e ≤ 2/3 the equilibrium channel strength is zero. Even above threshold a
high start can decay. Count actual rises and falls above 1e−10, energy drop
and displacement from the held control. An active channel need not produce
a selection advantage.

| Arm | Polar geometry and charge | Original strengths | Exchange strengths |
| --- | --- | --- | --- |
| prior (A) | Old backbone B(1−I) | Living | Absent |
| backbone | Backbone d | Living | Absent |
| product | Full B(1−I) | Living | Absent |
| exact | Full d | Living | Absent |
| held | Full d | Living | Fixed high |
| frozen (B) | Full d | Fixed high | Fixed high |
| local | Full d | Fixed initial optima | Fixed initial optima |
| living (C) | Full d | Living | Living |

Living and high arms share LP100 high start (optimum at 0.88). Local freezes
each strength at its own initial optimum, including zeros. All 8 arms use
3 starts, 12 side states, 32 sweeps, one guarded joint proposal per sweep
and up to 10 line-search evaluations. Equal attempted sweeps do not guarantee
equal runtime. All arms rerun from the common original inputs. The extra
shadow control scores every A endpoint under the full exact law, with
start reselection and no further movement.

### Decisions

Primary eq is equilibrium scoring under each named law with the old cosine
ω readout. The exchange lag vanishes at equilibrium. Secondary harmonic changes
ω scoring only. Matched is the inherited finite side-contact readout only.
Neither substitutes for eq. All energies are in model units. Report ranks
from 1, local candidate IDs from 0.

* C vs A must retain the closest available 1VII choice and improve each of
  1CRN and 1PGB in selected Cα RMSD, selected closeness rank, the new pick
  vs the old pick on C geometries, and within- and across-generator
  concordance. Skip distance ties and credit half on score ties. Report
  per-generator picks and the rank by energy of the true nearest. Pairs
  are dependent descriptions, with no significance test.
* Require rank 1 for each rebuilt probe among 25 including the blind pool.
  Report the four kink pools independently, including probe rank out of 37.
* Joint success also requires the previous shape margins on all 72 blind C endpoints
  after primary start selection (Cα error ≤ input +0.5 Å, distant O error ≤ input +1 Å) and at most
  30° peak trans deviation on the three prior strained IDs 19, 20, 20.
  Report ω, φψ and clash changes and any shifts in the closest identity.
* Claim living separation only for strict improvement on all five choice
  measures on all three targets vs both fully fixed arms and rank 1 recognition.
  The stricter choice test may hit a ceiling when a control already picks
  the closest. Compare C vs held on the same five measures for isolated
  exchange-strength benefit. Separately compare C vs exact for adding the
  entire channel, and exact vs product and backbone for representation effects.
  Report near ties and failures as observed. No retuning after the lock.
