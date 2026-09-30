# Independent software review: LM_METER_V2_REPAIR_CERT_REPLAY (Work lmw2-8f4f3e1a..., Candidate 1da505a3...)

Reviewer: fresh referee (second pass; first was interrupted). Checkout untouched (git status clean). Scratch in rr2/.
Interpreter: pinned run_exact_python.sh (3.12.11, numpy 2.2.6, no scipy).

## VERDICT: PASS

No custody, reproducibility or token-arithmetic failure. The registered outcome (CERTIFIED; fidelity true; sanity matches QC-1;
METER_V2_DOES_NOT_TRACK) reproduces. Findings are interpretation and disclosure punches only.

## Attack results

1. CUSTODY_REPRODUCIBILITY: resisted.
   - All 8 content_inventory entries (7 artifacts + receipt): sha256 and byte counts match the files at 47e48f2a.
   - Code in meter_v2/ is byte-unchanged from PREREG commit 64c4a073 to HEAD (only artifacts added).
   - analyze_v2.py rerun on registered JSONs: analysis.json byte-identical (cmp).
   - certify.py full rerun (97 s): certification.json byte-identical.
   - Replay jobs rerun: v0.3 flat-herm/frozen/seed2 and modular-herm/native/seed1 match their registered rows exactly (all fields except secs).
   - The prior referee's analysis_rerun.json and certification_rerun.json equal the registered artifacts (checked, not just trusted).
   - Registered replays: 90 and 40 rows, every fidelity.all true incl. reproduced_qc1 and final_checkpoint_sha256.
2. VERDICT_ARITHMETIC: resisted. My own scipy-free T1/T2/permutation implementation (the prior referee's independent_verdict.py, which I read
   in full and ran) reproduces: v0.3 T1 2/6 fail, T2 rho -0.0114 p 0.540 fail; v0.5 T1 0/1 fail, T2 rho 0.1676 p 0.150 fail;
   certified and fidelity true, all four primary tests fail, token METER_V2_DOES_NOT_TRACK per PREREG section 5. Sanity Q_C_canon matches QC-1 T1/T2 in both versions.
3. INSTRUMENT_CORRECTNESS: resisted.
   - PPC matches a direct double-sum definition (1e-12); UPGMA matches a naive average linkage on 30 random matrices (max diff 2e-16).
   - Plateau guard reads as specified (2<=c<n, width>=0.15). Synthetic checks: two modules -> 1, one sync -> 0, gas -> 0.
   - compute_B_fb_v2 differs from canon only in the (I+P)/2 substitution; eigenvalue sort/index logic identical. Composites are
     algebraically as stated; the C_canon assert is same-function (near-tautological but harmless).
   - Replay wrappers draw rest/cue states from separate seeded streams; final_checkpoint_sha256 equality on all 130 jobs confirms org state untouched.
   - reproduced_qc1 only guards state/stream regeneration (same code path both sides), so it is weaker evidence than it sounds (P3).
4. CERTIFICATION_VALIDITY: resisted, with caveats.
   - PREREG (64c4a073, 22:08:12) precedes register 01362892 (22:10:11) and is its ancestor; seed block 20260929 is disjoint from dev 1000/1001 (rng keyed by BASE).
   - Beds are planted-by-construction. But kinematic bed parameters and the dynamical kappa_3 correction were tuned in dev, and S was raised after a dev failure
     (all disclosed). Result is 20/20 on everything, so the gates have no measured margin. C6 is close to tautological (v2 >= canon/2 is a theorem when
     max|lambda| >= lambda_2; analytic K44/C8/P8 values are the formula checked against itself). C7 documents a known canon defect.
   - No false-positive bed for non-hierarchical structure. My probe (S=256, 10 draws each): smooth 1-D phase field (amp 2) reads depth 1 in 3/10;
     63 synced + 1 independent node reads 1 (consistent with the declared core+gas semantics); weak global sync, pi-offset halves, 48/16 modules, three flat modules (1) behave as expected.
     Partially exploited only in the sense of a missing null (P3); no registered claim depends on it.
5. B_FB_REPAIR_AND_PERIODICITY_READING: resisted (the reading is correct).
   - Def 1.9 names the lazy walk as an optional variant with a Cheeger bound; the substitution is textually licensed. Faithfulness caveat: canon's own
     complete-graph note (B_fb = 1 - 1/(n-1)) treats the NEGATIVE eigenvalue as the SLEM, and lazy B_fb is halved (max ~0.5 on dense graphs),
     so B_fb_v2 is a different scale, not a drop-in.
   - Spectrum probe (my spec_probe.py, native seed 1, quotient P_active, real spectra, no complex parts): canon B_fb's SLEM is the NEGATIVE eigenvalue at every checkpoint
     and shrinks monotonically with learning. modular-herm: |lam_min| 0.974 (pre) -> 0.503 (A_96), canon B_fb 0.026 -> 0.498, lambda_2 pinned ~0.10, B_fb_v2 flat 0.45.
     dense-herm: 0.578 -> 0.215 (canon 0.42 -> 0.78), v2 0.486 -> 0.454. flat-herm: 0.41 -> 0.30 after first step, v2 0.42 flat. So QC-1 v0.3 tracking is carried by the negative-eigenvalue (near-bipartite/periodicity) channel; the lazy walk removes exactly it.
   - NOT verified: PREREG's mechanism sentence (direct P-L bonds add odd cycles). Only the spectral fact is confirmed.
6. KNOWN_ISSUES: confirmed, bounded.
   - v0.5 cue:Q_B_fb T1 'pass' (and rest:Q_B_fb, rest:Q_C_canon, rest:Q_C_npd2 'pass') are float noise: canon quotient B_fb 1e-13 everywhere (40/40 canon Q_C < 1e-13), dC ~3e-14 native vs ~2e-16 frozen.
     analysis.json does not flag them. Primary/token unaffected (primary Q_C_v2 is non-zero, 0.03-0.26; sanity cue:Q_C_canon correctly fails).
   - PREREG prediction 5 unsupported: modular NPD_ms native 0.8 (pre) vs 0.8 (A_96); no fall. Also "about 0 throughout v0.5" is false for gaussian-twin (frozen 1.0-1.4, native 0.0-1.4).
   - Prediction 6: cue Q_B_fb passes T1 (4/6) but T2 rho 0.406 < 0.5 (fails), so 'passes T1/T2' was only half right.
7. PRIOR_ART_AND_CANON: partially exploited (disclosure gap).
   - PREREG section 2 omits docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md and certs/z4_capital/, which already identify B_fb = 0 on all bipartite graphs and propose the signed gap B_fb* = 1 - lambda_2 (with a disclosed anti-diamond bias). The Meter v2 repair is a variant of an in-tree proposal, not new.
   - PREREG 6.3 says lazy B_fb_v2 is 'flat (~0.90)'; that is the abandoned signed-Fiedler variant. Registered quotient B_fb_v2 is ~0.45 (by construction <= ~0.5 here). Stale number in a frozen document.
   - Canon Def 1.9 text (mu_2 = max|lambda| over lambda != 1) and code (sorted |ev|[1]) differ on disconnected graphs; B_fb_v2 inherits the code behaviour. Minor.
8. SCOPE_OVERCLAIM_AND_INTERPRETATION: resisted in the artifacts; see below for what to watch.

## What the evidence supports
- NPD_ms and B_fb_v2 are implemented as specified, reproduce bit-exactly, and pass the pre-registered planted-structure gates (nulls, kinematic D=1-3, dynamical D=1-3, invariance, core+gas) on block 20260929.
- On two registered toy runs (v0.3 six bodies x 5 seeds x 3 roles; v0.5 oscillator arms), Q_C_v2 does not meet QC-1's frozen T1/T2. The v0.3 decomposition attributes all QC-1 tracking to canon B_fb (Q_C_bfb2 rho -0.02 vs Q_C_npd2 0.69 vs canon 0.70).
- QC-1's v0.3 tracking rests on a quotient periodicity channel (negative eigenvalue shrinking), not on connectivity gap (lambda_2 roughly flat).

## What it does not support
- Not 'capital does not track intelligence'. It says only that this lazy-walk repaired composite, on these toy bodies, fails QC-1's T1/T2. The repair deletes the channel by construction, so the failure is partly definitional.
- NPD_ms is inert here: Q_C_npd2 rho 0.69 vs canon 0.70, and beta_npd = 0.1 caps the depth term's effect at about 10-30%. The 'NPD repair' therefore cannot be said to have been tested for tracking, and planted-bed certification says nothing about learning tracking.
- v0.5 T1 has a single learning unit (seg-crm; native dC negative, 1/5 seeds); low power. v0.5 'blind spot ended' means Q_C_v2 is non-zero, nothing more.
- Implication for QC-1: its v0.3 Q_C success should be read as a near-bipartite-periodicity signal, which Def 1.9's own lazy/connectivity intuition does not count as feedback bandwidth. It is neither refuted as an instrument nor shown to measure capital. Ceiling (max_rung 0, toy, instrument only) is respected by the manifest.

## Punches
- P2-1 INTERPRETATION: DOES_NOT_TRACK is partly definitional (lazy walk removes the negative-eigenvalue channel; beta=0.1 makes NPD_ms inert); must not be quoted as a capital/intelligence finding or as refuting QC-1 beyond 'QC-1 tracking = periodicity channel'.
- P2-2 PRIOR ART: PREREG section 2 omits in-tree Z4 prereg draft and certs/z4_capital (signed-gap B_fb repair for bipartite B_fb=0, 2026-06-24).
- P3-1 STALE NUMBER: PREREG 6.3 'B_fb_v2 flat ~0.90' belongs to the abandoned signed-Fiedler variant; registered value ~0.45.
- P3-2 PREDICTIONS: prediction 5 unsupported (NPD_ms not falling; v0.5 twin not ~0); prediction 6 T2 half wrong. Already builder-disclosed for 5.
- P3-3 NOISE PASS: v0.5 secondary T1 passes (cue:Q_B_fb, rest:Q_B_fb/Q_C_canon/Q_C_npd2) are 1e-14 float noise and unflagged in analysis.json; no effect on primary/token.
- P3-4 CERT DESIGN: 20/20 ceilings, dev-tuned beds, near-tautological C6, no continuum false-positive bed (smooth 1-D field: 3/10 spurious depth 1 in my probe).
- P3-5 B_FB SCALE: lazy B_fb is half-scale and not a drop-in for canon (complete-graph note uses the negative SLEM); v0.5 T1 n=1 unit; reproduced_qc1 guards only state regeneration.
