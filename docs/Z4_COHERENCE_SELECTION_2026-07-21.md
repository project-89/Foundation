# Conditional coordination four from homogeneous response premises

Date: 2026-07-21  
Lane: lightweight Lean theorem lane  
Branch: `lean/z4-coherence-selection-2026-07-21`  
Base: `a517e744aceb8638f2878a95467ef21702b988a7`

## 1. Verdict and exact boundary

This lane replaces **the independent literal choice `z = 4`** with a kernel theorem in one explicit
homogeneous three-dimensional model, conditional on the program's separately carried upper corridor
and structural response premises. It does not remove `z = 4` from the program from first principles,
and it does not prove that every coherent system in every resource regime has coordination four.

The kernel-certified chain is:

1. three-dimensional spanning gives `4 ≤ z` (`diamond_z_ge_four`, already in Foundation);
2. the local plane-wave Kuramoto current exposes the bond-star sum in its linear response;
3. the local plane-wave Kuramoto energy exposes the bond-frame quadratic form in its second response;
4. five equal-response unit bonds in `ℝ³` cannot be both balanced and isotropically stiff;
5. therefore, under the explicit ceiling `z < 6`, the only possible integer is `z = 4`;
6. at four bonds, the same balance and stiffness equations force every off-diagonal inner product
   to be `-1/3`, so the tetrahedral geometry is derived rather than assumed.

The exact selector is `coherent_spanning_corridor_forces_z4`. Its `z < 6` premise is visible in the
theorem statement and in the node title. The lane does **not** close that premise. Today it must be
discharged by separately reviewed corridor evidence; a future substrate-native maintenance,
locality, or resource theorem could replace that evidence.

For the alpha skeleton, this supplies a conditional theorem that can replace a bare `z = 4` literal
only when all of its model premises are discharged. It does **not** yet earn “only BKT remains.” The
current upper corridor uses the BKT/edge-law lane and measured `D*`; homogeneity, one unit shell,
equal response, balance, and isotropic tightness also remain premises rather than consequences of
phase locking. The result is therefore not a claim that the alpha inputs have all been derived from
bare Kuramoto dynamics.

## 2. Physical bridge: the actual Kuramoto operators

For unit bond directions `δᵢ ∈ ℝ³`, homogeneous coupling `K`, and a spatial phase twist `q`, define

```text
J(q) = K Σᵢ sin(q · δᵢ)
E(q) = -K Σᵢ cos(q · δᵢ).
```

Foundation proves the directional identities at zero twist:

```text
d/dt J(tq)|₀ = K q · Σᵢ δᵢ
d²/dt² E(tq)|₀ = K Σᵢ (q · δᵢ)².
```

The identities expose the bond sum and quadratic form. Foundation proves the one-way implications:
balance makes the current derivative zero in every direction, and the tight-frame equation

```text
Σᵢ (δᵢ · x) δᵢ = (z/3) x.
```

produces direction-independent quadratic response. The registered theorems do not prove either
converse. In particular, zero response implies nothing when `K = 0`, and recovering the full
tight-frame operator from quadratic measurements would require a polarization argument not
registered here. Phase locking or synchrony alone does not force balance or tightness: they are
explicit selector premises whose physical relevance comes from being the first two tensors exposed
by the actual sine current and cosine energy. The selector also assumes one unit shell and equal
response per bond. Section 7 shows why equal response is load-bearing.

Kernel declarations:

- `planeWaveCurrent_directional_hasDerivAt`
- `balanced_planeWaveCurrent_derivative_zero`
- `planeWaveEnergy_directional_hasDerivAt`
- `planeWaveEnergy_directional_second_hasDerivAt`
- `planeWaveEnergy_directional_second_response` (packages the two into one live dependency)
- `tight_stiffness_quadratic`

## 3. The five-arm parity obstruction

Assume five equal-response unit vectors are balanced and tight. Normalize their constant row and
three coordinate rows. Those four rows are orthonormal in `ℝ⁵`, so extend them to an orthonormal
basis. Unit norms force every coordinate of the fifth row to have squared magnitude `1/5`.
Orthogonality to the constant row forces their sum to zero. After multiplication by `√5`, this would
be a sum of five signs `±1` equal to zero—impossible because five is odd.

This is the load-bearing negative theorem:

```text
no_balanced_unit_tight_frame_fin5_dim3'
```

It imports neither `z = 4`, tetrahedral angles, BKT, crystallographic classification, nor an
empirical lattice catalogue.

## 4. Four arms become tetrahedral

For four balanced unit vectors, fix a column of the Gram matrix. Its three off-diagonal entries sum
to `-1`. Tightness makes their squares sum to `1/3`. The sum of squared deviations from `-1/3` is
therefore zero, so each entry equals `-1/3`.

Kernel declaration:

```text
balanced_unit_tight_four_equiangular
```

The regular tetrahedral Gram matrix is an output. No angle or crystallographic orbit is inserted as
a premise.

## 5. Conditional selector

The kernel theorem

```text
coherent_spanning_corridor_forces_z4
```

takes:

- a homogeneous unit-shell balanced tight star in `ℝ³`;
- a nonempty bond family whose affine differences span `ℝ³`;
- the explicit sustainability premise `z < 6`.

Spanning supplies `4 ≤ z`. The corridor leaves only `z = 4` or `z = 5`; the parity theorem excludes
five. The conclusion is exactly `z = 4`.

The theorem is conditional but non-vacuous: explicit tetrahedral stars satisfy its geometric
conditions, and the existing `BravaisBound` lane kernel-proves the spanning floor.

## 6. Why synchronized energy alone cannot supply the ceiling

At synchrony,

```text
E(0) = -K z.
```

Foundation proves two no-go facts:

- with fixed positive coupling **per bond**, lower energy strictly favors larger coordination;
- with a fixed total coupling budget spread uniformly over the bonds, `E(0) = -B` for every nonzero
  coordination, so the energy is coordination-degenerate.

Kernel declarations:

- `planeWaveEnergy_zero`
- `planeWaveEnergy_zero_prefers_more_bonds`
- `planeWaveEnergy_zero_fixed_total`

Therefore the missing `z < 6` wall cannot honestly be attributed to unpenalized synchronized
Kuramoto energy `E(0)`. These facts do not exclude selection by nonzero-twist energy or a
thermodynamic free energy. A complete derivation needs an independently derived resource, locality,
thermodynamic, or viability cost. The exact octahedral six-star is also balanced, unit, and tight, so
no theorem using only those three properties can exclude `z = 6`.

## 7. Equal response is load-bearing

Foundation constructs an explicit triangular-bipyramid five-star. Give its three equatorial bonds
weight four and its two polar bonds weight three. All five vectors are unit, all weights are positive,
the weighted vector sum vanishes, and the weighted second moment is exactly `6 I`.

Kernel declaration:

```text
weightedFiveStar_counterexample
```

So graded couplings evade the parity obstruction. The z=4 result applies to the homogeneous
single-response sector; it must not be silently generalized to arbitrary adaptive or heterogeneous
bond weights.

## 8. Evidence ledger

| Statement | Class | Status |
|---|---|---|
| Plane-wave current derivative reads bond balance | Lean theorem | proven |
| Plane-wave energy second response reads stiffness | Lean theorem | proven |
| Equal-response balanced unit tight z=5 star in `ℝ³` | Lean impossibility theorem | proven impossible |
| Balanced unit tight z=4 star is tetrahedral | Lean theorem | proven |
| Spanning + homogeneous response premises + `z<6` forces z=4 | Lean conditional theorem | proven under premises |
| Raw synchronized energy selects z=4 | Lean no-go + prior experiment | rejected |
| Unequal positive weights preserve the z=5 obstruction | Lean counterexample | rejected |
| Bare substrate derives `z<6` | open theorem | not proved |
| Synchrony alone forces balance or isotropic tightness | open/false without added hypotheses | not claimed |
| Every coherent or living system has z=4 | out-of-scope universal claim | not claimed |
| BKT value is internally derived | open frontier | not claimed |

No architecture rung, empirical capability, or living-mind claim is promoted by this theorem lane.
The result is a new formal wall inside the substrate argument: five is forbidden in the homogeneous
balanced-isotropic sector, while six and heterogeneous five remain explicit falsifiers of stronger
stories.

## 9. Referee attacks

A fresh referee should try to break the lane at these points:

1. verify the plane-wave derivatives are of the actual sine/cosine definitions, not a relabelled
   quadratic surrogate;
2. verify the five-arm contradiction uses unit norms, balance, and the complete tight-frame equation;
3. confirm no tetrahedral or `z=4` fact enters the parity proof;
4. confirm the selector's upper ceiling remains a visible premise;
5. verify the weighted five-star satisfies positivity, unit shell, weighted balance, and weighted
   isotropy, establishing that equal response is essential;
6. verify the raw-energy theorems really obstruct an unpenalized ceiling;
7. inspect `#print axioms` for every registered declaration and reject any `sorryAx`;
8. reject any narrative upgrade from a conditional homogeneous selector to universal emergence.
