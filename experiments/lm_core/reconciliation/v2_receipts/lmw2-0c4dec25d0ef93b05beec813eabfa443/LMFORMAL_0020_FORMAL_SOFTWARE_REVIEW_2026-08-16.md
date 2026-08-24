# LMFORMAL-0020 formal Candidate software review

Verdict: **PASS**

Review kind: `software`  
Work: `lmw2-0c4dec25d0ef93b05beec813eabfa443`  
WorkSpec: `b615b1a6fd8b28a6593c91e0cbc8676cbfccbd90a1b862e2541c4b5cd5883a0f`  
Candidate: `7b2c318558893ae76347682c64672c560b7248a91d604f74779273c442cbc394`  
Candidate commit/tree: `715194edff5a50b887f49b03e3863b503d893c10` / `87bf0a3d039cc37d506485990a5076aedfdd86e1`  
Candidate publication: `0beb6bf9fa2ba6902e83816501442193b42946c8`  
Execution terminal commit/tree: `cdc044e1e64ab401ae6a87d3a6ec9d7af61df83e` / `dc4b7735e2fa0c3e96d928c83b1f139fe1890987`  
Operational receipt: `1f267161ce4d4f807ceb88d67d370c12affd40d67ede3eeca3700cb38e91cb3f`

## Bound evidence

The Candidate is the clean child of canonical registration authority
`01e9264b19a3b0a65d74584c47b4b2bee3684b37` / `78bec6595255e819cd683d2f363c220d4947655d`.
Its only content path is the focused operational receipt, SHA-256
`23e29692e6ac5758e39542d6b85075ee42ee1ab64e1e048c6cfb6bda1338cf70`.
The authority-bound Lean source is unchanged at 26,928 bytes and SHA-256
`0e8e0f9d49bd37698fe5e41b057f9651b5a5b62a06352d2e18f1c7d93521a9b7`.
The preregistration is SHA-256
`3bbe700f1f7ad73e2120da3d2983db60d16fa124f0f1e8327bc7116e49aeada7`.

The exact command `lake env lean Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean`
exited zero in 120.744164 seconds with empty stderr. Its stdout is the complete 3,843-byte
warning stream, SHA-256 `c8a85c8a2f396215971628ed65da8a859e929f6a535bee0e65f6ca87e4860ce6`;
all messages are linter/tactic suggestions, not errors. Expected and actual environment digests are
both `b363bf7b1918d330aa0440211a618d3e570ada118566b6523b0514f968b1ed6f`.
The receipt records a verified copy-on-write Lean cache: 8,113 Mathlib artifacts and 8,492
up-to-date jobs under cache identity
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.

## Load-bearing audit

1. `slJ` is exactly `(-y,x)`. `slFlow` uses `K i j` in the frozen `j -> i` orientation and the
   directed residual uses `antisymPart K i j * (z j - z i)` with the same sign.
2. The ordered coupling potential carries exactly `1/4`. The proved ordered-pair dual identity
   supplies the incoming transpose contribution and yields one `symPart K` coupling gradient, not
   two. The full-field theorem then uses the exact split `K = K+ + K-`.
3. Reciprocal `K` and `omega=c=0` are explicit premises of the zero-residual corollary. Separate
   finite two-site, intrinsic-rotation, and nonisochrony witnesses prevent vacuity.
4. Normalized alignment divides by both norms only where nonzero or positive-amplitude premises are
   explicit. Unit carriers reduce to `cos(phi-psi)`; amplitude-weighted coherence remains a separate
   observable with an off-unit witness.
5. Fixed-radius projection requires `r>0` (or `r != 0` at the component lemma). It is stated as an
   algebraic projection, not slice invariance. The imported direct-flow convention and ordered
   Kuramoto energy give exactly `(-1/2) • kuramotoGrad K phi`, including both minus sign and factor.
6. Static inspection of the exact source finds no `sorry`, `admit`, new `axiom`, `unsafe`, runtime
   escape, or elaborator machinery. The file introduces only definitions and kernel-checked theorem
   proofs over already authorized imports.

## Theorem boundary

PASS is limited to the WorkSpec's rung-0 claim: the finite Cartesian reciprocal
Stuart-Landau radial/symmetric-coupling gradient, exact rotation and antisymmetric residual split,
finite residual witnesses, normalized CLR unit-slice identities, and fixed-radius projected
Kuramoto identity under their written premises.

It grants no invariant manifold, convergence, stability, boundedness, empirical reproduction,
learning or capability result, universal Stuart-Landau/CLR equivalence, amplitude-aware CLR law,
joint state/parameter potential, directed spectral claim, or successor Lane B/C result.

The preregistration's broader section-8 integration controls remain separate: this Candidate records
direct file elaboration, not a Foundation umbrella import, generated declaration-map integration,
separately receipted module-build run, separately receipted axiom report, or separately receipted
hostile-mutation cohort. This PASS does not manufacture credit for those absent artifacts. It accepts
the exact Candidate question because the authority-bound file elaborated successfully and the fresh
source audit directly verifies the frozen axiom, sign, factor, premise, and scope constraints.

No Lean, CI, cache, or experiment command was rerun, and no revision loop occurred.
