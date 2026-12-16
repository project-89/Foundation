---
doc_id: foundation-pocket-geometry-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-living-side-rotor-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# Which parts of the backbone guide a turning side chain?

We will test whether replacing the shape of a small fragment matters more
than moving that fragment with the rest of the chain. Then we will ask whether
distinguishing attractive from unfavorable contacts helps side chains find
their observed directions and helps identify the correct backbone.

## Technical Details & Receipts

### Scope and blinding

Use the [previous panel](../living-side-rotor/README.md) as a known cohort.
No new search, mutation, template, neural prediction or parameter fitting.
The original 216 LP100 endpoints are fixed. Preserve all 72 blind candidates
and 144 reference-started kink candidates, their order, generator and seed.
Never pool those two banks into a recognition statistic. The reference-started
cases cannot establish blind performance. The earlier results are known.
This comparison is blind to the side-chain answers during prediction.

For the six measured targets use the first model of chain A, sequence and only
N, Cα, C, O. No measured Cβ or other side-chain coordinate enters. Read each
endpoint's sequence and saved torsions in a separate prediction task. Keep
its quality labels, measured geometry and reference side chains out of that
task. Use the measured backbone for the direct angular test because it is the
observed input. For recognition use the original LP099 ideal construction for
both the additional torsion-derived reference probe and the candidates.
Exclude the probe from selection. No idealization can be chosen using the
answers. No target-specific deviations may be copied into a blind endpoint.

### Geometry decomposition

The [forward calculation](../../../Tools/pocket_backbone.py) preserves φ
and ψ. The [factorial design](../../../Tools/pocket_geometry.py) uses every
subset of the following switches applied to the same reference. `M` denotes
the measured input, with the previous LP099 virtual side-chain ray.

| Switch | Change |
| --- | --- |
| L | N–Cα, Cα–C and C–N lengths to 1.458, 1.525 and 1.329 Å |
| A | N–Cα–C, Cα–C–N and C–N–Cα angles to 111.2°, 116.2° and 121.7° |
| O | C–O to 1.231 Å, Cα–C–O to 120.8°, azimuth ψ+π |
| T | Set each defined ω to π, keeping φ and ψ |
| B | Use a chiral virtual Cβ ray making dot product −1/3 with both unit N−Cα and C−Cα directions |

If O is off, transport the measured C→O vector in the local backbone frame.
This frame has origin Cα, x along Cα→C, z along (Cα−N)×(C−Cα) and y=z×x.
Use zero for the undefined terminal ψ when extracting a measured reference,
and the saved terminal ψ for a candidate. B also moves unsplit side-chain
centers and their density support. It tests an alternate construction. It
cannot measure the error relative to a real Cβ.

The original reconstruction is **LAO**. It retained measured ω and used
the same Cβ rule at both ends. Require reconstructed coordinates to agree
with LP099 after proper Cα registration within 1e−8 Å per coordinate. Check
the saved controls' angles and costs against both earlier locked runs. T
and B are counterfactuals outside the original difference. For each ideal
endpoint verify reapplying LAO is an identity and separately change T and B.
The archive lacks pre-idealization lengths, angles and O offsets on decoys.
Inventing them using the measured structure would compromise recognition.

Run the old living and steric-only rules on every variant. Compare the grid
indices selected by lowest final energy per start against M. For the 50
previously changed sites (71 eligible total), count net changes relative to
M, allowing reversals on intermediate paths. Report exact Shapley contributions
of L, A and O to the pooled number of changed sites **and** the change in
pooled angular recovery. Average marginal changes over all six edit orders.
The contributions sum to the endpoint change. They are descriptive allocations
on these structures, not unique causes. Report every single intervention and
the complete factorial. Use the settled living results for the primary
geometry attribution. If any involved start remains unsettled, mark the
limiting allocation unresolved and retain the fixed-budget values.

Run two additional counterfactuals. For `local` place rebuilt residue fragments
in measured Cα positions and frames. For `pose` place measured fragments in
rebuilt Cα positions and frames. These hybrids may break inter-residue bonds.
Use them only for local contacts. The hypothesis that changing the pose
dominates requires more changes under `pose` than `local` under **both**
living and pure steric relaxation. Comparing the latter isolates overlap
avoidance. The splits depend on the specified frame.

Report Cα RMS displacement after proper global registration. Also compute
RMS displacement of neighboring O and virtual Cβ in each central residue's
own frame, retaining the original support within 6 Å of the original virtual
Cβ. Separate sequence gaps 1–3 and ≥4. Exclude glycine Cβ. A common rigid
motion cancels from these pocket measurements. See the
[lever-arm proof](../../../Tools/PocketLever.lean).

### Signed comparison

Reuse the [original cone, form factors, clash cost and update](../living-side-rotor/protocol.md).
All arms retain the quartic overlap penalty. It is a soft energetic core.
Only the original eligible hydrophobic groups turn, preserving the same
71-site support and the old controls. Other polar beads are stationary in
their backbone frames. Glycine has no bead. Their charge interactions can
change backbone scores without directly rotating a charged bead.

1. **Repulsion.** Turn by steric energy only. For backbone scores keep the
   entire shared LP099 background, including its original electrostatics,
   burial term and backbone hydrogen bonds.
2. **Living.** Same background and previous living attraction within the
   hydrophobic set. The previous model never attracted every residue pair.
3. **Signed.** Replace the variable hydrophobic contact block, old positive
   salt-bridge term in the contact list and old like-charge repulsion with
   the [signed channels](../../../Tools/pocket_contacts.py). Retain the
   same fixed burial, backbone H-bond and disulfide terms. Counting the old
   charge terms again is forbidden.

Use positive edge weights and alignment $c$ between zero and one. Each pair
has one role per site pair. Existing split-site weights multiply all scales.
The proximal sites and hydrophobic distal sites are nonpolar except W and Y
tips, which serve as coarse polar groups. Other unsplit beads are polar.
Use LP099 charges (D,E negative and K,R positive). Donor roles are H,K,N,Q,R,S,T,W,Y
and acceptor roles D,E,H,N,Q,S,T,Y on polar sites. These are coarse imposed
roles. No protonation fitting, measured orientation, explicit water or new
force-field calibration. Sequence separation is ≥4 apart from like charges
at ≥3. Apply roles in priority order.

- Like charges favor separation via the rising LP099 quintic from 4.2 to
  10 Å, weight 2.5. Opposite charges use the original screened LP099 salt
  alignment, weight 16. These take priority over hydrogen bonds.
- Polar versus nonpolar uses the rising quintic from the LP099 contact
  distance (sum of radii plus 0.45 Å) to that distance plus 4.2 Å, weight
  18 times the nonpolar residue hydrophobicity.
- Donor–acceptor pairs use the LP099 contact envelope multiplied by two
  facing factors, each a rising quintic on dot products 0.35 to 0.80,
  weight 22. Use the outward ray from Cα for a fixed center and from
  virtual Cβ for a distal tip. This is a directional proxy.
- Nonpolar pairs retain the old hydrophobic alignment, density dependence,
  aromatic boost and scale. This models a burial preference. Other pairs
  carry no additional attraction.

As before $V=K^2/6-c\log I_0(K)$ and $K'=K+cI_1(K)/I_0(K)-K/3$.
For repulsive channels $c=1-u$ where $u$ is proximity. Subtract the far
energy at the same stage in the signed arm. Thus distance-independent
offsets cannot reward deleting a far pair. Omit pairs identically at their
far values only when their variable clash terms are absent. The fixed-K
and minimized [sign argument](../../../Tools/PocketSign.lean) does not
compare independent transient histories.

### Decisions and replay

Each arm receives the same starts 60°, 180°, 300°, twelve-angle grid,
alternating visits, tolerance 1e−12, 32 sweeps and no tuning. Select lowest
clash plus interaction, then earliest start. These fixed-budget comparisons
are primary for chemistry. Also report all arms after the same
[stability check](../living-side-rotor/tail.md) up to 2,048 sweeps.
A motionless fixed-strength sweep is sufficient. Preserve all starts.
Withhold limiting decisions if a trial hits the cap without a bound.
Do not replace a primary decision with a later pass.

Use the prior local quadratic tensor recovery at 0.3 Å⁻¹, weighted by
target power. For B express the alternate direction in the ordinary LP099
frame of that input before comparison. A changed grid index need not mean
an incorrectly predicted experimental angle. Recognition is 1 plus the
number of candidate scores ≤ the reference score. Z uses reference minus
candidate mean divided by population standard deviation. Give tied scores
half credit in concordance and omit equal-RMSD pairs. Select the first
lowest-scoring endpoint in original order. Retain all eight decisions.

| Gate | Strict signed-arm requirement |
| --- | --- |
| Local | Beat steric, living, uniform-angle average and sphere on measured inputs |
| Reconstructed | Same on the six rebuilt inputs |
| Transfer | Same on both endpoint pools separately |
| Recognition | Rank 1 and lower Z than both physical controls on every blind panel |
| Kink recognition | Same on every reference-started panel |
| Ordering | Higher pair concordance than both controls on every blind panel |
| Crowding | No larger median full steric cost than either control on any blind panel |
| Selection | Lower selected RMSD than both controls on every blind panel without increased clash, strain or amide cost |

Use 1e−9 for cost nonincrease only. No pooled significance claims. Report
each comparison to the physical controls even when a stronger gate fails.
Hash inputs from a clean commit. Persist all trial results before opening
answer tensors. Recompute scores from those results, run an independent
arithmetic check and require byte-identical replay. Bound cold review to
one full review and one verification of necessary fixes. Preserve nulls.
