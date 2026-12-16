---
doc_id: foundation-collective-return-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-proton-funnel-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Can a comfortable chain recognize its shape and move back?

The previous score often preferred the less distorted shape. Starting strain
could already give away much of that answer. We will pair shapes of similar
initial strain and crowding before testing recognition. Separately, we will
test whether moving a longer piece of the chain can improve its shape. We
will keep unsuccessful matches and unfavorable motions in the record.

## Technical Details & Receipts

### Isolate reference access

- Parent `70ebe2d5d`. Lock a clean source commit, source hashes and pinned
  sequence/spring packet before the first panel. Same three targets 1VII,
  1CRN, 1PGB. No sequence design, neural models, native contacts, measured side
  chains, disulfide maps or evolutionary data. This is a reference-derived
  perturbation study on existing examples. It cannot establish blind folding.
- In a separate process, read only the measured model 1 chain A N, CA, C, O
  backbone and generate 8,192 independent draws per target from PCG64 seed
  89199000 + chain length. Rotate distal peptide groups in reverse kinematic
  order. Preserve lengths, openings and ω. Add uniform ±2° noise to all
  defined φ,ψ except Pro φ. Cycle through 2, 4, 6, 8 distinct eligible
  hinges outside the terminal two residues per side. Add independent signs
  times one uniform amplitude in [25°,100°] multiplied by √(2 / hinge count).
  These hypothetical distortions do not sample a thermal population.
- Keep the first 1,024 cases per band if available. Use 1.5–3.5 and 4.5–8.0 Å
  inclusive after proper CA alignment. Save the full draw distance log, retained
  coordinates and matching records. No native coordinates, RMSD, path, band,
  contact maps or precomputed score enter the prediction worker. Only shuffled
  displaced inputs, sequence, common springs and anonymous pair indices enter.
  Fixture order and orientation are randomized with PCG64 seed 89199999.
  Each worker receives its own scratch directory. Save all endpoints and
  intermediate backbones and hash choices referencing all four trajectory
  shards before assigning outcomes. Score minima choose starts and within-pair
  winners. Exact ties keep the first row for export and count half when ranked.

### Matching before scoring

1. Use a common steric-only side packing instrument. Start at heavy state
   zero with zero credit, four alternating sweeps on a fixed candidate backbone.
   Store the resulting states. No contact reward, native geometry or evolving
   field participates in this measurement. Do not use energy outcomes for
   matching. The recognition model must reproduce the matched state exactly.
2. Match separately within target on total internal cost (Ramachandran,
   elastic bends, peptide), total heavy clash, heavy clash for residue
   separations ≤4, and backbone-only clash over all separations. Use the same
   exclusions and costs as the earlier model. Match aggregates. Neither
   per-residue strain patterns nor residual exposure are forced to coincide.
3. Keep total clash ≤ min(18, pooled median). Target 24 disjoint pairs.
   Require each absolute within-pair gap ≤ half the corresponding eligible
   pooled sample SD and ≤ (1, 0.5, 0.5, 0.5) score units respectively.
   Minimize sum of squared differences normalized by pooled variances by
   fixed-cardinality assignment. Require |standardized mean difference| ≤0.10
   using the root mean of the matched band sample variances, and empirical
   CDF gap ≤4/24 for every field. The locked matcher permits up to eight
   signed balance corrections on the same edges. Retain its first passing
   assignment. If unsuccessful retain the initial optimum. If calipers prevent
   assignment, report the low-clash optimum without calipers. Any missed
   gate or shortfall in sample count makes that target exploratory. Never
   redraw for balance. Zero available pairs means no estimate.
4. The primary **recognition** readout uses the smooth flexible equilibrium
   score at the exact matched prepack, before any motion. This common static
   readout removes differences in subsequent trajectories. The complete
   score is internal + heavy clash + fixed input environment + final polar
   deficit. The environment contains the parent's phase-averaged solvent,
   electrostatic and contact terms. Score the local sum (internal + clash),
   the remaining sum, inherited background, polar alone, and fixed endpoint
   omissions separately. Require full paired accuracy >0.5 and greater than
   local accuracy, plus remaining-sum accuracy >0.5 per target. A positive
   result can reflect global packing or exposure. It cannot prove specific
   hydrogen-bond network recognition. Report each relaxed arm's ordering too.

### Motion and controls

The parent joint search already changes multiple angles at once. Keep this
strong baseline distinct from a genuine single-coordinate move. Each item
gets 3 deterministic rotamer restarts shared across arms, 32 alternating packing
sweeps and 4 backbone opportunities after packing at zero-based sweeps
3, 11, 19, 27 with at most 10 backtracking slots each. All arms rebuild
heavy side geometry and retain the parent caps (0.4 Å per move, 1° bend,
3° twist, 2° peptide change and inherited absolute bounds). Same smooth
flexible H-bond score and per-site exchange as before. Select the minimum
equilibrium score over starts with lag omitted. Also compare identical starts.
The 0.4 Å guard applies to raw N, CA, C, O displacement. Joint and single
recenter CA coordinates. Cranks hold their anchors stationary. These bounds
do not ensure equal attainable fitted displacement.

- Joint uses the unmodified earlier proposal. Single changes one open-chain
  φ or ψ, so distal atoms can still move together. Short rotates around
  two CA anchors separated by 2 residues, enclosing one interior CA. Block
  uses separations 4, 8 and 12, with 3, 7 and 11 interior CAs. These are
  contiguous segments without measured secondary-structure annotations.
  Both anchored modes close at the endpoints exactly. Interior geometry is
  rigid and only the two endpoint openings and associated twists can change.
  Anchor sites exclude termini and Pro. Every proposal must pass the exact
  descent and geometric acceptance tests.
- Single, short and block use the same number of directional probes per
  slot, the smallest available window count. Stratify the ordered lists
  using within-stratum fractions 1/8, 3/8, 5/8, 7/8 over the four slots.
  Use one shared Cartesian gradient per opportunity and central tangent
  differences at ±1e−5 radians. Choose the largest predicted gain subject
  to linearized step caps and ≤0.25 radians. Start at 98% of that amplitude,
  halve on rejection, require cost drop >1e−10. Match budgets by steps and
  maximum search allowances. Computation time and actual retries may differ.
- Pair each with a living CliffordCLR field and a frozen-high control with
  identical initialization and no updates. Living site credit min(B,I)
  multiplies the Bessel response and the update subtracts K/3. Frozen and
  living share their pre-update trace. The active cost during a backbone
  step is heavy clash + 1.6 Σ max(B−I,0) + internal change + field lag.
  B and the inherited environment, including hydrophobic reward, are held
  fixed within an item. Those terms can affect recognition but the fixed
  additive environment has zero change across a step.
- On near starts, Δ = final minus input proper-fit CA RMSD. Report mean,
  median, count improved below −1e−8 Å, ties within ±1e−8 Å, and actual
  start-to-end displacement. Call a directional advantage only if mean
  and median are negative and a strict majority improves. Apply the same
  rule to paired differences. **Macroscopic return** is an operational
  threshold here. Require living block mean Δ ≤−0.10 Å, directional return
  and a directional advantage against each living control. Require better
  paired endpoints and higher recognition accuracy than frozen block for
  a living edge. Require all targets to pass balance and the respective
  test for each shared claim. Report raw differences even if tiny.
- Separate pre/post backbone steps from field updates. At the selected
  start, count uphill-in-RMSD yet downhill-in-cost steps. Attribute a term
  as arithmetically necessary if omitting its change loses strict descent.
  Report simultaneous contributors. This does not simulate reoptimization
  or establish a remote energy minimum. Results are descriptive. Neither
  starts, pairs nor steps provide independent biological replications.

### Checks

Compile the standalone Lean result with warnings as errors and allowed
axioms only. It concerns a stiffness model and instantaneous translations
under an external gradient. It supplies no guarantee of success for the
tested rotations. Reconstruct matched costs, geometry and endpoints to
1e−6, verify motion limits, trace accounting, shared initialization, choice
replay, complete source lock and byte-identical replay. Run the strict
Foundation check locally. No registry change or remote publication.
