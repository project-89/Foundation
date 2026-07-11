# N2 Steering Prereg — Round 5 Vehicle Referee

**Reviewed object:** commit `6ddb7c3`, proposed §13 amendment plus exploratory
`n2_vehicle_scout.py` and `n2_vehicle_scout_results.json` from `5a8a975`.

**Verdict:** **FATAL FOR v3 FREEZE.** Commit `6ddb7c3` is acceptable only in its
explicit present status: **PROPOSED, NOT IN FORCE**. The cycle scout does not
certify genuine basins, and its physical justification transfers a discrete CSP
obstruction to a different continuous-energy object.

**Independence:** fresh-context, same-model procedural separation. This is not an
independent scientific replication.

## F1 — `B_certified` counts finite-depth decoder states, not certified basins

The scout takes 300 fixed gradient steps, decodes the endpoint, and retains the
first endpoint for each label (`n2_vehicle_scout.py:79-89`). Its stability test
means only that eight perturbed trajectories, each given another 300 steps, return
to the same coarse decoded label (`:91-110`). There is no gradient tolerance,
energy-convergence test, free-Hessian test, or continuous-state return test.

A read-only reproduction at the headline cell `(n_ring=5, w=2, K_int=0.3,
seed=930)` found all six stability-labelled representatives had
`||grad H_free||₂=0.29–0.55`; four of six had a negative free-Hessian eigenvalue;
four of six changed decoded label when relaxation was extended to depth 3000.
The persisted scout artifact promotes these candidates to `B=5`. They are not a
certified set of strict local minima.

This defect is outcome-changing: §1 uses `B>=4` to turn vehicle infeasibility into
feasibility. The v3 gate therefore cannot consume this count.

## F2 — one high straight chord cannot certify a barrier

The ridge test evaluates one wrapped linear chord between two representatives
(`n2_vehicle_scout.py:112-138`). A high maximum on that path is an upper bound on
the minimum-energy path barrier; a curved low-energy path may exist. The prereg
itself admits false separation (`N2_STEERING_PREREG_2026-07-10.md:66-69`). For a
gate that opens when B is large, false separation is the dangerous direction: it
inflates B.

The amendment's reported lower barrier margin is also incomplete. One positive
headline pair rises only about `0.4261` above its higher endpoint (still above
`epsilon=0.075`), not the stated approximately `1.9` lower bound. A chord that is
monotone likewise does not prove the states are flat-connected.

## F3 — discrete loop obstruction is not continuous defect localization

`gen_cycle` correctly makes the decoded modular equations inconsistent for
`w != 0`. The simulated object, however, is the continuous cosine energy

`H = -sum K cos(theta_i - theta_j - delta_ij)`.

That ring can share the residual twist continuously. For `delta=2*pi*w/5` and
`w=2`, a localized violated edge has excess cost
`1-cos(4*pi/5)=1.809`, while uniform sharing has lower cost:

- `0.764` for `n=4`;
- `0.618` for `n=5`;
- `0.519` for `n=6`.

Therefore the scout/§13 claims that every ground state must place a localized
violated edge and every placement is a distinct barrier-separated basin do not
follow. The scout itself returns `B=6` for a four-node ring and `B=7` for a
five-node ring, which also contradicts the asserted one-basin-per-placement
interpretation.

The hard E clamp does remove the old exact global U(1) gauge orbit. This is a
different failure: decoded tuples are being mistaken for distinct stationary
minima of the actual continuous system.

## F4 — exploratory artifacts are not deterministically reproducible

- Perturbation seeds use Python's salted `hash(label)`
  (`n2_vehicle_scout.py:100`), but `PYTHONHASHSEED` is neither pinned nor recorded.
  Marginal cells change B across hash seeds.
- Scout uses 41 ridge samples while the committed chain pilot records 21, so
  “procedure reproduced EXACTLY” is false.
- Scout labels include the constant clamped E coordinate whereas v2.4 defines
  labels over remaining free bands. This does not change B, but again is not exact.
- Commit `5a8a975` contains the pilot JSON and scout artifacts but not the
  `n2_steering.py` generator. The trigger artifact is not reproducible from its
  audited commit alone.

The selected headline cell happened to remain above B_MIN under several hash
seeds. That robustness does not repair F1–F3.

## F5 — §13 is not an operational “only §1 changes” amendment

§13 says all other seeds/tokens remain unchanged, then changes calibration seeds
and the infeasibility token. It pins `n_ring` only per verdict seed, not how the
calibration ring is drawn/reused across K cells. Commit `6ddb7c3` appends §13 but
does not integrate the vehicle into authoritative §1/§5/§8/§10 or executable
code. That is acceptable for a proposal, not a freeze.

The scout was a 24-cell development selection over three sizes, two windings and
four K values. Choosing `w=2`, the only winding that clears the preliminary bar,
is selection. It is arm-neutral, but the full development budget must be named.
Fresh seeds on the same deterministic family are holdout initializations, not
vehicle-family generalization.

## Other operational blockers

- The absolute g0 grid is not normalized by K, row sum, ring size or W norm; its
  effective coverage at weak K remains uncertified.
- G1a does not pin a train/held-out split for its logistic reference.
- G1c does not pin g0 aggregation/fallback semantics.
- T2 lacks complete negative/unresolved thresholds and aggregation.
- G4/T4 do not numerically define a window.
- G2's planted drive and G5's required branch inventory were not operationally pinned.

## Smallest compliant path

1. Formally fire and persist the unchanged v2.4 chain token first.
2. Keep §13 non-operative.
3. Replace label-at-fixed-depth counting with strict-minimum certification:
   deterministic RNG; explicit gradient and energy tolerances; positive free-Hessian
   floor; perturbations that reconverge to the same continuous minimum; explicit
   symmetry quotient.
4. Do not treat a single chord as a lower-barrier certificate. Either compute a
   defensible minimum-energy path bound or define a conservative empirical
   non-connectivity instrument whose error direction cannot inflate feasibility.
5. Correct the theory: discrete loop frustration motivates a scout; it does not
   prove localized continuous minima.
6. Commit the generator and environment metadata, disclose the full development
   selection budget, integrate all amended sections, and re-referee before freeze.

The apparatus said no before the campaign. That is the correct result of round 5.
