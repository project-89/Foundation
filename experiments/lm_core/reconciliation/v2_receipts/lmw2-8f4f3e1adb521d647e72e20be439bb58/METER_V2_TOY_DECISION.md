# METER_V2 toy Decision: LM_METER_V2_REPAIR_CERT_REPLAY (LMHYP-0031 instrument, max_rung 0)

Adjudicator: fresh-lm-core-evidence-adjudicator (distinct from builder codex-retention-builder-v1-4 and software referee).
Disposition: complete. Credit effect: grant, at ceiling meter-v2-instrument (max_rung 0) only, narrowed as below.

## Evidence checked (read-only, e27ac39f on claude/review-meterv2; checkout clean)
- Manifest claim statement and NOT-granted list read verbatim (quoted below). Token rule, criteria C1-C7, predictions, dev disclosures read in PREREG.md.
- certification.json: C1-C7 all pass, CERTIFIED true (nulls 0/20 both; kinematic 1/2/3 at 20/20; dynamical 1/2 at 20/20; invariance; core-plus-gas 20/20; B_fb_v2 identities K44 0.5/0, C8, P8 vs canon 0; canon defect reads 2 vs NPD_ms 1).
- analysis.json: fidelity_all true (130 jobs, incl. reproduced_qc1), sanity Q_C_canon reproduces QC-1 T1/T2 in both versions, token METER_V2_DOES_NOT_TRACK. Primary Q_C_v2: v0.3 T1 fails (units pass 2/6), T2 rho -0.0114 (fails); v0.5 T1 0/1, T2 rho 0.168, p 0.150 (fails). All four fail, so PREREG section 5 gives DOES_NOT_TRACK mechanically.
- Custody: code in meter_v2/ unchanged since PREREG commit 64c4a073 (only artifacts added, 7 files); candidate/receipt/PASS review chain at 47e48f2a..e27ac39f; I rechecked artifact hashes exist and diff-stat; I relied on the PASS review for byte-identical reruns of analysis and certification, two replay jobs, and independent T1/T2 arithmetic (I read its attack manifest and findings; I did not re-run the 97 s certification).
- Canon Def 1.9 (lines ~139-160): SLEM of P_active; Def 1.9 itself names the lazy walk (I+P)/2. So B_fb_v2 is the canon's own alternative, not a new definition. Canon remains unchanged.
- QC-1 Decision: QC1_PARTIAL (v0.3 Q_C T1 6/6, rho 0.70; v0.5 blind spot B_fb=0).

## (1) Does the evidence establish the registered claim as stated?
Yes, at instrument level and only as a statement about these two registered runs and this certification suite.
- Certification: CERTIFIED true on the registered seed block 20260929, pre-registered, disjoint from dev blocks.
- Fidelity: true for all 130 jobs including reproduction of QC-1's replayed Q_C.
- Token: METER_V2_DOES_NOT_TRACK is the mechanical, correct consequence of the frozen rule; it matches the pre-stated prediction (note the prediction was informed by dev smokes).
The claim is itself already small ("whether ... pass a pre-registered planted-structure certification, and whether the repaired quotient capital co-moves with learning in two registered toy runs"), so the grant is that narrow statement.

## (2) Punches that NARROW the grant
- P2-1 (token partly definitional): the lazy walk removes exactly the negative-eigenvalue channel QC-1's Q_C used, and beta 0.1 makes (1 + 0.1 NPD_ms) near-inert (factor 1.0-1.2). So DOES_NOT_TRACK is largely the arithmetic consequence of the two repairs, not an independent empirical discovery. It may be said: "Q_C_v2, with B_fb_v2 flat and NPD_ms weighted at the postulated beta 0.1, did not co-move with learning in these two runs, and QC-1's v0.3 tracking is consistent with (reviewer confirmed the negative-eigenvalue/SLEM mechanism; the odd-cycle P-L mechanism is unverified) riding the B_fb periodicity channel." It may NOT be said that NPD_ms was tested as a learning meter: NPD_ms has no standalone tracking test in the token (secondary, description only), and beta_npd is unchanged and untested.
- P3-4 (certification validity): beds were tuned in dev (20/20 ceilings), C6 is near-tautological, and there is no continuum/smooth-field false-positive bed; the referee probe found spurious depth 1 in 3/10 on a smooth 1-D phase field. So "CERTIFIED" means: passes this declared planted-structure suite (discrete kinematic and thermal hierarchical Kuramoto beds, gas/sync nulls, core-plus-gas semantics). It is NOT a certificate that NPD_ms reads 0 on structure-free continuous phase fields, nor a general validity or specificity certificate. NPD_ms is certified for detecting planted discrete nested modules at S=256 and W_MIN 0.15 only.
- P2-2 (prior art): PREREG section 2 missed docs/KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md and certs/z4_capital (earlier bipartite B_fb=0 diagnosis and signed-gap repair proposal). No novelty or first-diagnosis claim for the B_fb defect or repair is granted; the defect is pre-existing in-tree knowledge and the lazy repair is canon's own.
- P3-1: PREREG section 6.3 quotes ~0.90 from the abandoned signed variant; registered lazy value is ~0.45 (half scale). Prose number is not evidence.
- P3-2: predictions 5 (NPD_ms falls with learning; ~0 in v0.5 twin) and 6 (canon Q_B_fb T2 pass / v2 fail; rho 0.406 fails) are partly wrong or unsupported. The token prediction stands; the mechanistic predictions do not. No mechanism claim beyond the token.
- P3-3: v0.5 secondary T1 passes on 1e-14 float noise, unflagged. Secondary only; must not be cited as a pass.
- P3-5: lazy B_fb is half-scale (no scale-free comparison); v0.5 T1 rests on one learning unit (v05-seg-crm; twin not learning); reproduced_qc1 guards state regeneration only, not measure correctness. The v0.5 non-tracking is weak evidence (n=1 learning unit, rho 0.168 p 0.15).

## (3) Reading of QC-1's QC1_PARTIAL (recorded; QC-1 NOT overturned)
QC-1's Decision stands as correct, reproducible instrument evidence at its ceiling. This Work adds a reading of it: QC-1's v0.3 tracking (T1 6/6, rho 0.70) is consistent with being carried largely by the B_fb periodicity channel (a dominant negative SLEM eigenvalue that shrinks with learning: modular 0.974 to 0.503, dense 0.58 to 0.22, lambda_2 flat, per the reviewer), because replacing B_fb with its lazy version (and adding NPD_ms) removes the tracking. Therefore QC1_PARTIAL should be read as "Q_C co-moved with learning in v0.3 in a way attributable at least in part to a periodicity readout, and was blind in v0.5" and not as evidence that quotient capital measures connectivity-based integration. The v0.5 blind spot is not resolved by "capital now non-zero": Q_C_v2 is nonzero but does not track. Caveat: this reading is itself subject to P2-1 (partly definitional) and P3-5; the causal attribution was not isolated by a pre-registered test (decomposition is secondary). Neither Q_C nor Q_C_v2 is thereby validated or refuted as a capital meter.

## (4) Disposition: complete; grant at ceiling
Granted (at ceiling meter-v2-instrument, max_rung 0 only): (a) the two readouts passed the pre-registered planted-structure certification suite C1-C7 on seed block 20260929; (b) the registered replays of QC-1's v0.3 (90 jobs) and v0.5 (40 jobs) runs are fidelity-valid and reproduce QC-1's Q_C; (c) mechanical token METER_V2_DOES_NOT_TRACK for Q_C_v2 under frozen T1/T2 in those two runs; (d) the recorded reading of QC1_PARTIAL above, as a record, with its caveats.

NOT granted (manifest list verbatim): no claim that capital tracks or fails to track intelligence in general; no causal, capability, growth, substrate or physical-law claim; no test of LMHYP-0031's capacity statement; no change to beta_npd; no retirement of any canon definition. Additionally not granted: any rung; any hypothesis-state change; general or continuum-field validity of NPD_ms; novelty of the B_fb diagnosis/repair; that NPD_ms was tested as a learning meter; that the mechanism in prediction 3 (odd cycles) is established; any use of v0.5 secondary T1 passes.

## Follow-ups (not required for this grant)
1. Add a continuum/smooth-field null bed to certification (P3-4) before NPD_ms is used on any non-planted state; consider a false-positive rate gate.
2. Correct PREREG-adjacent prose (0.90 vs ~0.45; predictions 5/6) via erratum; cite Z4 prior art (P2-2).
3. Register a beta_npd-sensitivity and a B_fb scale-free variant (P2-1/P3-5) before using DOES_NOT_TRACK to reason about NPD.
4. Flag 1e-14 noise passes in analysis output; add more than one v0.5 learning unit.
5. Retirement or revision of Def 1.9 / Def 1.7 is Michael's decision; this record is input only.
