# SU2ReadoutRank Legacy Verification — Software Review

Date: 2026-08-16  
Work: `lmw2-f4f0008bcaa5fe0f8f328e6cb0191509`  
Candidate: `1c48d7181bdf96c97847ba9cfece644f8bd293b849dcdd8ef1d7cfb3ae2c80d6`  
Verdict: **PASS**

## Bound claim

This review accepts only the registered legacy-verification claim: at authority
commit `904c2d9eb90b6107fedd577e8a6264d48af24c0f`, the already-existing
`Foundation.Rung0.no_single_secondOrder_reader_6_to_3` declaration was checked
by the exact registered Lean command under the pinned toolchain and verified
cache. The declaration is the six-dimensional-to-three-dimensional real-linear
non-injectivity surrogate.

It is not novelty evidence and makes no claim about an actual SU(2) encoder or
Lie algebra, nor about nonlinear, cue-conditioned, multi-observation,
multi-time, autoregressive, learned, or empirical readers.

## Evidence inspected

- WorkSpec `2c6ac17e8fe0ce9547372a432a1df47d84eaf32b28b97e41d7b7d682ea0ab20f`.
- Candidate commit `7f1bc6b2b169d35f36178703559c736c0559bb49`, tree
  `4e7c396c75ee214f1d5e4caa5cb1f70f8e68810d`.
- Exact operational receipt SHA-256
  `94941109a3edc65df9fb3d03121c27755329bab8ec8abeee3445d0efd38efde9`:
  `CHECK_SU2_READOUT_RANK_EXACT` passed with exit code 0 and empty stdout/stderr.
- Authority-bound source SHA-256
  `5547b0cd76fa37c760c800d3c07fdbe492c8ccd60d0756c2ae7a82fa7bad1c2c`.
- `lean-toolchain` SHA-256
  `33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8`
  and `lake-manifest.json` SHA-256
  `3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e`.
- `foundationctl lm-work-object-check` on the exact Candidate: PASS, with the
  sole remaining gate being the required software review.

The proof command was not rerun during review.

## Hostile checks

1. **Source-substitution attack — resisted.** The Candidate's clean-main seal
   binds its parent to the authority commit/tree, and its content inventory adds
   only the dedicated operational receipt. It does not alter the Lean source.
2. **Receipt/environment transplant — resisted.** The Candidate binds the exact
   command, registered environment digest, receipt bytes, source authority,
   toolchain, and manifest. The focused receipt is Git-visible at the Candidate
   commit.
3. **Claim inflation — resisted.** Neither the Candidate nor this review turns
   a dimension-surrogate theorem into an actual SU(2), nonlinear, conditioned,
   learned, temporal, or empirical readout result. No novelty is claimed.

## Residual boundary

The accepted object is provenance closure for an existing declaration. Its
mathematical force is exactly the real-linear dimension obstruction expressed
in the scoped source. Any stronger interpretation requires separate registered
work and evidence.

No open software punch remains within this narrow claim.
