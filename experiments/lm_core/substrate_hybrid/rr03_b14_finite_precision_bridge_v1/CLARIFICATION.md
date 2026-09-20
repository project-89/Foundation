# B14 — prospective design clarification

Before implementation or execution, following the independent initial design
attack of contract commit `5239741f700dd0780665ca5ba4b65b635cf1e3d9`.
The contract remains immutable. This is its single permitted clarification.

1. The 100,000-operation meter counts each numerical algorithm add, subtract,
   multiply, integer divide, absolute value and comparison, including guards,
   dot products, rounding certificates and per-write error diagnostics. Width
   inspection and meter bookkeeping do not recursively meter themselves.
   Loop/index arithmetic, metadata validation/comparisons, clock/slot arithmetic,
   hashing and codec structure operations are outside this numerical count and
   reported separately as structural steps, hash input bytes/coordinates and
   serialized bytes. This is a numerical-primitive metric, not all Python work,
   CPU instructions or a wall-time theorem. A meter refuses before executing the
   primitive that would exceed its limit; the spent limit stays visible.
2. The `4*S` range guard applies to the starting residual and after EVERY
   completed vector subtraction in each single modified-Gram-Schmidt sweep,
   not just to the final residual. Every arithmetic intermediate still satisfies
   the signed128-bit guard. There is no additional positive-denominator floor:
   every nonzero basis norm remains eligible subject to the frozen width,
   operation, residual, innovation and final certificate guards.
3. A false rounding certificate, false update identity, or measured target or
   protected drift exceeding its analytically proved bound after the premises
   pass is a FATAL implementation error. It must escape the ordinary refusal
   handler and stop the run, preserving partial evidence. Numerical overflow,
   exhausted budget, low innovation, direction tolerance and declared state
   limits remain explicit learning refusals, never successful competence.

The finite error guarantee concerns an admitted acquisition/revision and its
subsequent protected writes within the 32-tick episode. It does not cover a
refused latest revision, expired history, indefinite episodes or any oscillator
reader. Approximate Gram-Schmidt is only a proposal: the actual original-cue
direction certificates are load-bearing.
