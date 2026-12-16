---
doc_id: foundation-living-side-rotor-tail-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-living-side-rotor-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# Would the remaining motion change the answer?

Some contacts were still changing when we stopped the first test. We will
continue each run from the same start and ask when the remaining change in
attraction can no longer cause a turn. At that point we can evaluate the
limiting strengths instead of guessing how much longer to wait.

## Technical Details & Receipts

This is a post-primary sensitivity check motivated by the [saved numerical
results](scores.json). The [original protocol](protocol.md) and decisions
stand. Lock the continuation before evaluating it on the archive. Use identical
inputs and all starts, including each previously unselected start. No new
parameters, angular choices, score selection rules, geometry or gates are
introduced. Only the stopping rule changes. All arms have the same opportunity
to relax. A fully stationary fixed-strength sweep needs no further updates.

1. Rebuild each living history. Require exact agreement of the prefix through
   sweep 32 with the previous energies, angle choices at the cutoff and move
   counts. For permanent and repulsive controls verify zero moves in the final
   sweep. Since their strengths are constant, no later visit can move.
2. After the prefix, keep the same deterministic alternating update until
   the stopping condition below holds, up to 2,048 sweeps. Check at the first
   cutoff, after each subsequent motionless sweep and at the cap.
   When the geometry is fixed permanently in the straight arm, use the same
   scalar limit immediately after checking its prefix.
3. Save every finite history, settlement flag, final energy and orientation.
   Select the lowest limiting score among the same starts, then earliest
   listed start. For any trial hitting the cap without a bound, keep its
   finite result and mark the associated limit comparison unresolved.
   No trial may be dropped. Reuse the same downstream readout. Retain separate
   files and run twice at a clean source lock. Report the sensitivity of the
   original conclusions, without promoting any new pass.

### Stopping condition

At fixed angles the positive [scalar iteration](../../../Tools/RotorBondStep.lean)
approaches the branch $K_*$ monotonically. The [limit proof](../../../Tools/RotorLimit.lean)
brackets $\log I_0(K)$ by its current and limiting values. Set $K_*=0$
when $6c\le4$ and use 56 bisections of $[0,3]$ for the positive root
otherwise. Zero-weight slots stay at zero and have no influence.

For a proposed turn let $G$ be its steric energy change and $d_j$ its signed
alignment change times the existing weight of edge $j$. Write $a_j,b_j$
for the two bounding log values. The [interval inequality](../../../Tools/RotorMargin.lean)
gives a lower bound for the cost of any such turn while the angles stay fixed,

$$
\Delta E \ \ge\ G-\sum_j\max(d_j a_j,d_j b_j).
$$

Check every alternative at every movable site. If this bound holds above the
negative acceptance tolerance for every turn, no first future turn can occur.
The argument does not require all individual worst cases to occur at the same
instant. The code uses a minimum bound of −5e−13 against the primary move
threshold of −1e−12 and checks a further sweep at the numerical limit.
These are floating-point checks of a real-arithmetic statement. They do not
provide certified rounding intervals. A limiting zero is used for readout only,
never as the starting strength of a new positive branch.

This bounds stability under the given finite grid and one-at-a-time updates.
Collective rotations, continuous angles and global optimality remain outside
the guarantee.
