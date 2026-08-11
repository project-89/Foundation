# Grounded-symbol conditional contract fresh software review

Verdict: **PASS**

Work item: `LMFORMAL-0005`

Question key: `FORMAL:GROUNDED_SYMBOL:CONDITIONAL_CONSEQUENCES:V1`

Source commit: `495da6fefef8f0b5713c9a1b47bcef7d955c92b4`

Submission event: `20260811T232138Z-LM-CORE-RIG-decision-570e78a15ed0`

Reviewed author handoff head: `5824ff80e70126731e744b41e099ed6230368479`

Source SHA-256: `4260d36dd39b9c5a9c4af00700b050a2beb0e6654f9cb43e0276fe94002cbe4e`

Source size: 15,735 bytes, 333 lines

## Contract completion

The candidate adds exactly one Lean source file and registers exactly five
creditless Rung-0 `NodeMeta` candidates. The five headline theorems match the
five conditional consequence families frozen by `LMFORMAL-0005`:

1. `groundedSymbol_abstraction_descends` retains both abstraction and
   discrimination witnesses, factors exact physical fibers through the
   quotient, and proves uniqueness plus injectivity of the descended map.
2. `groundedSymbol_return_class_invariant` keeps the return map partial on its
   exact reachable domain and gives equivalent carriers one common nonempty
   plan whose execution has certified consequences for both carriers in every
   private world compatible with the same public history.
3. `groundedSymbol_ordered_composition_distinct` uses a common-world witness
   differing in world path, public sensor path, or private consequence. It
   proves the two ordered folds differ as composed symbols and physical carrier
   classes; action labels are not the discriminator.
4. `groundedSymbol_revision_preserves_protected` requires nonempty proper exact
   support, proves protected class and word behavior survives restart, and
   retains an effective inside-support behavior change.
5. `groundedSymbol_surface_replacement_transparent` keeps the learned physical
   core independent of surface index and surface form while two competent
   surfaces decode the same internal word to the same carrier, action, and
   world behavior.

The support structures do not smuggle any current-system realization into a
premise. In particular, the source proves no empirical grounding, semantics,
agency, learnability, computability, locality, efficiency, stochastic success,
cryptographic custody, or chronological separation claim.

## Independent Lean verification

The fresh review used Lean `v4.31.0-rc1` with the preserved warm dependency
closure. The exact source directly compiles with zero `sorry`, `admit`, unsafe
declaration, or unapproved axiom. Printed axioms for the five registered
headlines are:

- C1: `Quot.sound`;
- C2: `propext`;
- C3: `propext`;
- C4: `propext`, `Classical.choice`, and `Quot.sound`; and
- C5: none.

All are within the frozen blessed basis. Exactly five headline theorem
declarations and exactly five `NodeMeta` values occur in the file.

Twelve independently applied statement or implementation mutations all fail
at their intended load-bearing seam:

- remove either direction of the exact physical-fiber equivalence;
- remove the abstraction/discrimination nondegeneracy requirement;
- weaken the exact partial return domain;
- totalize `rho` with a default plan;
- remove the effect-level order witness;
- remove the prefix-fold equations;
- replace effect discrimination with an action-label distinction;
- permit empty revision support;
- permit universal revision support;
- replace the effective update with identity behavior;
- make the physical core depend on surface identity; and
- remove surface invariance.

## Custody and history

The source commit changes only
`Foundation/Rung0_Substrate/GroundedSymbolContract.lean`. The submission
transition changes only the work registry and its decision event, and the
author handoff adds only its handoff event. The reviewed head contains no
`Foundation.lean` import and no generated-registry entry.

The candidate source is byte-identical to the independently mutation-tested
scratch candidate. The review binds the exact committed submission and the
final clean author handoff descendant. No experiment runner, seed, pilot,
model, or scientific execution was introduced.

## Disposition and limits

The exact submitted candidate satisfies `LMFORMAL-0005`; a distinct trusted
adjudicator may mark the work complete. This PASS grants no claim, evidence,
adapter, integration, capability, packet, or Living Mind rung credit.
`Foundation.lean` and generated-registry integration remain a separate
convergence action after adjudication and are limited to these five nodes.
