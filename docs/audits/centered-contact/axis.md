---
doc_id: foundation-centered-contact-axis-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-centered-contact-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, contact-geometry, form-factors, LP100, rank-agreement]
last_sync: 2026-12-16
sync_notes: Standalone local diagnostic. No changes to the registry or prior experiments.
---

# What can an axis fixed to the backbone represent?

Even a perfect backbone might give us a poor picture of a side chain.
We will compare the direction used by the proposed split with the observed
direction of the first side-chain bond. We will then ask how much of the
full side chain's directional signal could be captured along either line.

## Technical Details & Receipts

This supplementary diagnostic was designed during the candidate replay.
It uses archived reference geometry only. No output, reference coordinate or
optimized coefficient enters [candidate scoring](protocol.md). Lock this
source separately before measuring angular losses. No arm has a fitting or
selection budget. The per-residue oracles below are bounds by construction.

Take the first chain A model for the six primary LP100 targets. Include all
residues with a hydrophobic contact type and at least two side-chain heavy
atoms. Verify the supplied element counts against the archive. Use the
earlier [angular projection](../atomic-residue-transfer/README.md) at just
$q=0.3$ Å⁻¹, the same momentum used to set the split weights.

For the observed heavy atoms with WK95 form factors compute the degree-two
tensor $T$ of normalized angular intensity. This comparison is restricted to
that component. Its squared angular norm is $P(T)=2\|T\|_F^2/15$. Report
$1-\sum P(T-\widehat T)/\sum P(T)$, summed over sites. A spherical site
has zero gain. Negative gain means that prediction is worse than spherical.
Also record the fraction of full intensity variation in this component.

Use the LP099 N–Cα–C local frame on each observed backbone, applying its
fixed angles in that frame, including the special initial site. This gives
the proposed unit axis $u$. Separately give the model the true Cα–Cβ axis
as a reference control. Record the median angle between these directions.

For either axis let $D=uu^\top-I/3$. The proposed pair separated by $s$,
with weights $p,1-p$, predicts $\widehat T=aD$ with

$$
a=\frac{-15p(1-p)j_2(qs)}
{p^2+(1-p)^2+2p(1-p)j_0(qs)} .
$$

Compare the fixed prediction with the best scalar on that axis. Since
$\|D\|_F^2=2/3$, the [projection identity](../../../Tools/ContactAxis.lean)
gives $a_*=(3/2)\langle T,D\rangle_F$. Also report the best nonpositive
coefficient $\min(0,a_*)$. The latter reflects the sign of the actual
two-site coefficient at this scale. Both fits use the answer separately
for every site and are intentionally generous bounds.

If both axis and coefficient may depend on the entire side chain, then
$\langle T,D\rangle_F=u^\top Tu$ because the tensor is traceless.
Its greatest absolute value is the largest absolute eigenvalue. The
corresponding removable power is one fifth of that eigenvalue squared.
This is an upper bound within the specified quadratic, single-axis family.
It confers no information about equilibrium energies or binding.

Report every target and the pooled result, with no decision threshold.
Check the projection identity per site and replay the JSON and digest
from the same clean source commit. The original LP100 and contact ranking
decisions remain unchanged.
