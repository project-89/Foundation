# Finite Complete-Directed Real-Lift Gauge Cycle Exactness — Fresh Formal Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0015` at source commit
`f3c1b2edd2aa2439dc0ee7164ecb2618b17bfae4`, submitted by event
`20260813T090742Z-LM-CORE-RIG-decision-688cc828070d` and handed off at exact candidate tip
`c2e3d645f5a7f0866ce30813aeeb5ab2196ae48b`.

The accepted result is only a theorem family about **real-valued lifts on a complete directed site
set**: exactness is equivalent to antisymmetry plus vanishing sums on every pairwise-distinct
oriented triangle; the exact potential can be chosen as `χᵣ(i)=Δ(i,r)`; exact twists telescope on
finite closed vertex sequences; and one explicit antisymmetric three-site twist is non-exact.

This PASS grants no sparse-graph, modulo-`2π`, U(1)-quotient, topology, non-abelian, dynamics,
settling, routing, memory, experimental, integration, capability, promotion, or rung credit.

## Independence, custody, and duplicate status

- Author/integrator: `codex-sol`. Fresh referee: `fresh-lm-core-software-referee`, the
  packet-assigned `built_rig_referee`; this referee is neither author nor adjudicator.
- Review began read-only from clean submitted tip `c2e3d64`. Source `f3c1b2e` is an ancestor of
  that tip and adds only `Foundation/Rung0_Substrate/GaugeCycleExactness.lean`.
- The submission seal matches Git exactly: blob `6aa2bc151a99ad8f2b772954e80524f70a599626`,
  6,121 bytes, SHA-256
  `76e5725b8b7dfddc219cda0adfe8198750ca58b886890433e51a2f312d04c737`.
- The submission event declares all eleven theorem outputs in the file. All-ref introduction
  search found their sole introduction at `f3c1b2e`; current-tree searches for the exact predicates,
  rooted construction, and curvature witness found no competing theorem. `GaugeRooting.lean`
  supplies the downstream exact-twist energy identity, not this cycle criterion.
- `git diff --check f3c1b2e^ f3c1b2e` passes. No `sorry`, `admit`, custom axiom, or unsafe
  declaration occurs in the candidate.

## Load-bearing proof audit

### Exactness and the distinct-triangle criterion

`IsExactRealTwist Δ` means exactly `Δ i j = χ i - χ j` for every ordered pair. The forward
direction expands that equation to obtain antisymmetry and a telescoping three-edge sum. No graph,
adjacency relation, phase quotient, or modulo equality is hidden in the definitions.

For the reverse direction, `rootedTwistPotential_coboundary` first derives every diagonal
`Δ x x = 0` from antisymmetry. It then covers the repeated-vertex cases explicitly:

- `i = r` uses antisymmetry to reverse the root edge;
- `j = r` uses the zero diagonal;
- `i = j` uses the zero diagonal;
- only when `i`, `j`, and `r` are pairwise distinct does it invoke the triangle hypothesis on
  `i → j → r → i`, then use antisymmetry on the closing edge `r → i`.

Thus the pairwise-distinct hypotheses are neither decorative nor an illicit assumption that the
type has at least three elements. They deliberately leave one- and two-site cases to
antisymmetry. A compiled `Fin 1` counterexample with `Δ ≡ 1` satisfies every distinct-triangle
condition vacuously but is non-exact because its diagonal is nonzero; this independently proves
that antisymmetry is load-bearing.

The constructed sign is exact: `χᵣ(i)=Δ(i,r)`, giving
`Δ(i,j)=Δ(i,r)-Δ(j,r)`. Reversing it to `Δ(r,i)` does not typecheck against the proved
coboundary identity.

`exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles` needs only `[Nonempty ι]` to choose
a root. The registered `finite_...` capstone adds `[Fintype ι]` but states openly that the proof
itself is stronger. It does not infer any sparse-graph cycle-basis theorem.

### Finite-path telescope and witness

`finitePathTwistSum` sums precisely the `n` ordered edges `v k → v (k+1)`. Substitution of
`Δ(i,j)=χ(i)-χ(j)` produces `χ(v 0)-χ(v n)` by `Finset.sum_range_sub'`; imposing
`v n = v 0` then gives zero. This is a finite algebraic telescope over an arbitrary vertex
sequence, not a statement about a runtime trajectory, continuous flow, topology, or graph
realization.

`not_exactRealTwist_of_triangle_sum_ne_zero` is the converse obstruction only for the exhibited
three-edge sum. The concrete `Fin 3` witness has value `1` on `0→1`, `-1` on `1→0`, and zero
elsewhere. Exhaustive finite cases establish antisymmetry, while its `0→1→2→0` sum is `1`, so
non-exactness is genuine.

## Independent formal checks

- Fresh `lake env lean Foundation/Rung0_Substrate/GaugeCycleExactness.lean`: **PASS**.
- Fresh `lake build Foundation.Rung0_Substrate.GaugeCycleExactness`: **PASS**, 8,494/8,494 jobs.
- Independent `#print axioms` over all eleven declared theorem outputs: each depends on exactly
  `propext`, `Classical.choice`, and `Quot.sound`.
- Exact seal, ancestry, sole-introduction, source-diff, and declaration-list checks: **PASS**.

## Hostile checks

Six independent hostile checks were compiled against the sealed module:

1. **Missing antisymmetry:** the `Fin 1`, `Δ ≡ 1` counterexample compiled, witnessing vacuous
   distinct-triangle sums but failure of exactness.
2. **Wrong closing-edge sign:** replacing `+Δ(k,i)` by `-Δ(k,i)` failed with residual
   `2χ(i)-2χ(k)`.
3. **Wrong closing-edge orientation:** replacing `Δ(k,i)` by `Δ(i,k)` failed with the same
   nonzero residual.
4. **Omitted closing edge:** the two-edge sum failed with residual `χ(i)-χ(k)`.
5. **Wrong root sign/orientation:** using `Δ(r,i)` instead of `Δ(i,r)` failed by an explicit
   type mismatch between the reversed and certified coboundaries.
6. **Erased witness:** replacing the concrete witness by zero made the non-exactness proof fail on
   the goal `False`.

These checks establish that antisymmetry, all three triangle edges, the closing-edge orientation,
the rooted-potential sign, and the nonzero witness are load-bearing at the exact seams claimed.

## Disposition

The eleven declarations are kernel-clean, non-duplicate, correctly oriented, and scoped to the
complete-directed real-lift theorem they actually prove. A distinct trusted adjudicator may
adjudicate `LMFORMAL-0015`. No broader scientific or Living Mind conclusion is authorized by this
PASS.
