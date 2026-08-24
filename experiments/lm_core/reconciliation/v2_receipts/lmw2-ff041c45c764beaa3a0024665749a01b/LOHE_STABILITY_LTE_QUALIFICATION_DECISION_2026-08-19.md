# Lohe stability and local-error qualification — Decision

Disposition: **COMPLETE**, at Rung 0 and only within the registered conditional claim ceiling.

I independently adjudicated WorkSpec `8461aa7e8278daa0896e19d77429f83d3154092e31333eeeb5ad576b130a426f`, Candidate `6d3a0752fbd4a034d5ce6fe72a2cf397371f3b50d1a36b4aa0f3891702ca9801`, and software Review `239b3fb87a58066f24d82337633e2228ae03a9b95e00166f343027966fe0dd44`. Their exact bytes form one valid causal chain. Author, producer, reviewer, and decision maker custody satisfy the required separations. The Candidate lineage is integrated at commit `c6ee7eff454e14eff4ccf6c38e8e5314b44680c9`, tree `72d784d62892db426f9b9bf4f65bff4016c8d560`.

The source identity is `Foundation/Rung0_Substrate/LoheContinuousDepthLimit.lean`, SHA-256 `446fb493379f2a87f8b982aea48af4e17ba9089e200d9b7f3a0342168e975ca4`, 15,798 bytes. The focused receipt and separately stored runtime receipt agree on the exact registered argv/environment, clean authority, exit 0, empty stderr, and stdout SHA-256 `f697ac3250f4ec1f21fbacff1dba7213345a6b5b8e569c9e6f9b83aaeb47f4e8`, 31,104 bytes. I recomputed runtime receipt self-hash `3c6b3c49a5e79dd4631118082c160e05925429a6495264258ea77f3b3d27ba12` and the stored stdout/stderr hashes. I did not rerun Lean or CI.

Credit is granted only for the exact conditional Rung-0 surface: normalization stability away from the origin; the stated normalized residual-step stability; supplied-integral-trajectory ambient and normalized local-error bounds under their explicit premises; and the existing conditional inverse-depth/discrete-Grönwall chain.

No credit is granted for ODE solution existence, trained-transformer regularity or learned coefficient interpolation, exact finite-time flow identification, empirical approximation, architecture promotion, or capability. The theorem takes an exact trajectory and its integral identity as premises; it does not manufacture that trajectory.
