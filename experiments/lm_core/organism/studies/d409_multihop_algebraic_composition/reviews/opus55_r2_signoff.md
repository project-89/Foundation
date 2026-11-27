# Round-2 sign-off: Wave 6 Track 6A (`d409_multihop_algebraic_composition`)

## Verdict: PASS-WITH-REPAIRS (text only; no Round 3 needed)

All four blocking repairs are in, and every number they quote matches the tables and `audit_extract.json`. No numeric table changed between R1 and R2. The diff only touches labels, prose, the §2 column order, the new §7B, and §10. I checked that all 7 rows of the reordered §2 columns moved correctly.

Three things still need fixing:
- **The M3 rationale is wrong.** One repair carries a factual error, and the error came from my own Round-1 report.
- **Two non-blocking items are unfinished and undisclosed:** N3 is only partly done, and N6 was not done.

All three fixes are a few sentences in `generate_report.py`, and none of them touches a locked artifact. Once they land and the diff checks out, this is a PASS.

## Blocking repairs

| | Status | Verification |
|---|---|---|
| **B1** | Done | M2 is named the only disordinal crossover. M1 and M4 are relabeled ordinal in the executive summary, §1 and §1B. The 2T simple effects −0.1107, −0.1030 and −0.3671 match §5 and §4. The sgc, z-partner and coset figures match, and the reversal is scoped to continuous chaining. `_require` enforces the sign pattern. |
| **B2** | Done, but the rationale is wrong | Present: one loop instance, generic random loop, 1-hop at chance, missing reverse-witness constraint, recast as a negative control. The "matrix multiplication is associative" reason is wrong (Finding 1). |
| **B3** | Done | `verify_provenance` counts planning runs, requires exactly 90, and requires `max_plan_res < eval_tol`. The extract gives 4.99997556e-07, the log shows `PLAN_EPISODES=90`, and the residuals of the untracked diagnostics are disclosed. |
| **B4** | Done | Qualification 2 covers exact linearity, the symbolically supplied e, and the protocol-inserted M(e)ᵀ. Qualification 4 covers harness-side argmin. I recomputed r(M1, M4) by hand from the §9 vectors and got 0.8144, matching. |

## Non-blocking repairs

| | Status | Notes |
|---|---|---|
| N1 | Done | New title, "Unseen", "rollout selection", quartic-well wording, and the complex-linearity note. THOUGHT-3 is gone from `generate_report.py`; it remains in the locked engine, which is acceptable. Leftovers: "ho =" in the M3 bullet, and review tags such as "(B3!)" and "(N2!)" in code comments. |
| N2 | Done for §3 | The §4 rollout scramble has the same by-construction floor and needs the same caveat. |
| N3 | **Partial** | See required repair 3. |
| N4 | Done | `--verify-determinism` is real, and the logged MATCH hash equals `REPORT_SHA256`. The init_N32 gap is noted. §10 lists `generate_report.py` alongside the locked artifacts; mark it as post-hoc and unlocked. |
| N5 | Done | §7B can now narrow the confound (Finding 3). |
| N6 | **Partial** | sgc now appears next to coset. The stratification by held-in vs held-out hops was not done and is not disclosed. |
| N7 | Done | Disclosed as unchecked; the single generator pair is disclosed. |
| N8 | Done | |
| N9 | Done | The `is_group_isotopic` item is in locked code, so there is nothing to change. The G_anti description is correct: because R is orthogonal, the plain average is the unconstrained least-squares solution. |

## New findings

**1. The M3 rationale is wrong. I introduced it in R1.**
- A left-associated chain composes right translations x ↦ x·g. If A(g)U(x) = U(x·g) held exactly for every hop, the chain would compute ((g₁g₂)g₃)… correctly for any loop. Associativity of matrix products never enters.
- The real obstruction is at 1 hop. Exact transport needs the loop's right-multiplication group to act orthogonally on the 24 encoded points.
- For a generic random loop that group is typically A₂₄ or S₂₄. I have not checked this for this instance; a permutation-group library can do it in one call. Neither group can act faithfully on 24 distinct points through 4-dimensional channels.
- Note that the Latin-constraint baseline in §6B reaches 0.339 on Q24, while the transport arms reach 0.042–0.053.

Suggested replacement:
> "The quasigroup side is pinned near chance at 1 hop because low-width orthogonal transport cannot realize a generic loop's right translations. Multi-hop failure is inherited from that, and associativity plays no role in a left-associated chain. M3's informative half is the group side (0.858 / 0.855)."

Reframe the future controls the same way: pick a non-group loop whose right-multiplication group *does* act at this width. My R1 Moufang suggestion only qualifies if it meets that test.

**2. `acc = coset × sgc` does not hold in the cell means.**
- Examples: 0.4176 × 0.9756 = 0.407 against an accuracy of 0.413 (SU2/2T), and 0.0937 against 0.1045 (Sp2/E₊).
- The product identity holds within each seed × length word set, not "per word" as the note says.
- The linear identity coset = acc + zpr does hold exactly in all 7 rows (for example 0.5235 + 0.4053 = 0.9288). The §2 note should say this.

**3. §7B mostly removes the selection confound.**
- Choosing configs by the embeddable group alone gives the same picks:
  - SU2 on 2T: cfg 4 (0.725).
  - SO3pad1 on S₄: cfg 1 (0.926).
  - Sp2 on E₋: cfg 2, tied with cfg 3 and cfg 4 at 1.000.
- Only es32 SO4 would change, to cfg 2 (0.849 vs 0.836 on E₊).
- So the confound cannot explain the 2T reversal. Replace "may tilt…" with this.

**4. Remaining overclaims (wording only):**
- **Header, "data-conditional and explicitly guarded":** only the sign pattern is guarded. Most figures in the executive summary, the §1B Interaction Type column, and Qualifications 1 and 5 are hard-coded literals. I checked every one, and all match. The variable `edge_arms` is computed but never used.
- **"verified to < 5e-16":** no artifact logs this. In R1 I read the self-test threshold as 1e-5. Both may be true, because from a zero start the o ≡ 0 dynamics stay in span{u} and span{Mu}. Cite the threshold or log the achieved value.
- **"zero drift … on 14/15 seeds":** this collides with §2's state-drift column, which reads 0.099 for that cell. Say "no accuracy loss from 1 to 8 hops".
- **"universal embedding arm":** SO(4) does not contain E₋, as Qualification 1 itself states.
- **"SO3pad1 at least as accurate on both groups":** true only on point estimates. Under the preregistered test, the 2T simple effects are not significant (p = 0.062 and 0.095). A defensible version: "excludes an SU2 advantage on 2T above about +0.05" (t95 upper bounds are −0.012 and +0.048).
- **"forcing central-sign blindness":** this holds for homomorphic channels. The observed SO3pad1 sgc is 0.565, not 0.5.
- **"only under continuous chaining":** this rests on the discrete re-encode diagnostic, whose residuals are untracked. The 1-hop and discrete comparisons are cell means with no seed-level test. Tag them as descriptive.

## What I recomputed
- **Cell means:** M1–M4 reproduce from them, and so does the fixed-depth interaction (+0.269).
- **Sp2/E₋ 14/15 perfect seeds:** a single seed carries both deficits (1-hop 0.9896, multi-hop 0.6715). Their difference, 0.3181, equals 15 × the drift secondary.
- **Dev grid:** the argmax over the dev grid matches the selected config for all 5 arms, and the fresh pair means in §7 match.
- **Counts and corrections:** Holm, the m = 39 row count, and the 38 gradchecks all check out.
- **Executive-summary literals:** every one matches its source table.

## Required before sign-off
1. Replace the M3 sentence and the future-control parenthetical (Finding 1).
2. **N6:** state that the stratification was not done. Optionally add a bound:
   - About 62.5% of pairs are held-in, assuming the 360- and 640-pair gradcheck batches are the full held-in sets.
   - So all L−1 hops are held-in for roughly 0.625^(L−1) of words: 0.39 at L = 3 and 0.04 at L = 8.
   - Most accuracy at L = 8 therefore comes from words with at least one unseen hop.
3. **N3:**
   - State that the depth-agnostic M4 endpoint and the predicted signs were fixed while the dev diagnostics were visible. The fixed-depth interaction is +0.269 (q_BY = 0.016), less than half of +0.625.
   - Reword the attestation as the authors' statement that no other fresh run of seeds 501–515 was executed, whether complete, partial or aborted.
   - Record the commit hash at promotion. The git snapshot from the start of this session still shows the directory as untracked.

## Optional polish
- Add the scramble caveat to §4.
- In §10, mark `generate_report.py` as post-hoc. Restore the orthogonality and determinant error figures and the clause "Holm is valid under arbitrary dependence"; R2 dropped both.
- Print the residuals as 4.999997e-07 so the "< 5e-7" claim reads correctly, and say that the maximum sits at tol because of the stopping rule.
- Add the prereg label to the M3 row.
- "4.85% ≈ 1/24" is loose, since 1/24 = 4.17%.
- Sp2 on E₊ dropped from 0.779 on dev to 0.578 fresh, which is worth one sentence.

**Not checked (no tools):**
- the SHA-256 values themselves;
- whether `max_plan_res` covers the fixed-depth and scramble rollouts (the engine was not re-pasted);
- loop seed 20261127;
- the bootstrap CIs;
- the per-seed secondaries.