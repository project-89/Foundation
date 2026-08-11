# Direct nonreciprocal phase-flow obstruction — independent software review

Verdict: **PASS**

Work item: `LMFORMAL-0003`  
Candidate introduction commit: `f9321ec`  
Submission event: `20260811T195140Z-LM-CORE-RIG-decision-2bc7f585f876`  
Candidate path: `Foundation/Rung0_Substrate/NonreciprocalFlow.lean`  
Candidate SHA-256 / bytes: `2815bf298417d29a9a7b4f91b374658604bea2bab4c73ff8d5775c512020dcb6` / `7234`

The reviewer did not author the candidate and performed no scientific run or aggregate integration.

## Mathematical result

The file defines the finite direct field

`F_i(φ) = Σ_j K_ij sin(φ_j − φ_i)`

as a vector field in its own right.  It is not obtained by differentiating an energy and it is not
silently symmetrized.  Distinct indices `i ≠ j` and the directed-pair asymmetry
`K i j ≠ K j i` are visible premises of the headline theorem.

At the explicit all-zero phase, varying coordinate `j` gives derivative `K i j` in component `i`
because `cos 0 = 1`; reversing the roles gives `K j i`.  If a global C² scalar `Φ` generated the
negative field, the corresponding mixed derivatives of `Φ` would be `-K i j` and `-K j i`.
Mathlib's `second_derivative_symmetric` consumes the first- and second-derivative witnesses and
derives their equality, contradicting the asymmetric-pair premise.  The no-potential conclusion is
not present in a hypothesis.

The scope is narrow: the theorem excludes only a global C² scalar-gradient representation of this
exact direct field.  It makes no statement about every Lyapunov function, integrating factors,
restricted local potentials, gradient-plus-current decompositions, routing, work, stability,
convergence, learning, EP legality, bipartite necessity, Living Mind capability, or rung credit.

## Mechanical checks

- direct Lean elaboration passed against the pinned warm dependency cache;
- all three new theorem headlines use only `propext`, `Classical.choice`, and `Quot.sound`;
- no `sorry`, new axiom, or unsafe declaration is present;
- removing asymmetric-pair or distinct-index content blocks the intended contradiction or slice proof;
- removing either differentiability witness prevents the derivative/Clairaut step;
- swapping `K i j` with `K j i` breaks the oriented basis-line identity;
- reversing `sin(φ_j−φ_i)` breaks the sign identity;
- moving the witness phase to `π/2` makes the demanded nonzero slope unavailable.

The candidate is suitable for creditless completion and a later, distinct aggregate-import step.
