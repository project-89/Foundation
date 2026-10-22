**Reviewer B report (Fable 5.1, run as a subagent with read-only access): false negatives in v0.15 (DESIGN.md sections 8-11)**

Frame. Everything from d230 to d255 (sections 11.4-11.38) was judged under the supervised protocol: the target code
on every trial, a supersede loop, 24 presentations per cue. The Gate (section 11.39, `gate_life.py`) is reward-only,
96 per cue, with no supersede. A failure depresses the register only if the register kept the presentation
(`gate_life.py:66-78`). A HELD failure sets `_accepted=False` (`physical_filing.py:939`), so `depress()` is skipped
(`:136-138`). Several "failures", and the one big "success", are specific to the protocol.

**Mechanisms judged failing, dropped or not claimed**

| Mechanism (section) | Why judged failing | False-negative risk |
|---|---|---|
| FEMS, no evidence gate (11.31 C2) | Retain 5/8 dev, 6/8 fresh. One B collision into a mature A register, then "the supersede loop (depress and rewrite) replaced A's answer in a single trial". | HIGH. The supersede loop is "absent under bandit" (11.39 ledger). FEMS was never run under the Gate. |
| Between-item clear, d253 (11.36) | K1-K5 fail; retention -2 | HIGH. It ran with the S-reset porting error (11.32) still in FEMSG. 11.36 itself names "the gate's speed… the porting error" as the next bottleneck. M1 held (the gate opens 7/8 and 8/8). |
| Small birth keys 0.03 (11.20) | Routing 0.32 at every lam: currents "lose to the L feedback and the noise" | HIGH. Encoding mode (enc_f 0 while routing, 11.28) removes exactly that feedback, and it arrived two experiments later. With CRM keys S = 0.83, the window is open (11.18). |
| Register-referenced nudge, d182b (8.9) | Capacity -0.014±0.020; the cost was traced to a phase conflict with the dense store's absolute patterns | HIGH for FEMSG, which has no store (triad off, 11.2). The register-level gain was real (shared 0.412 vs 0.271), and 42/125 FEMSG keys are co-tenant (11.37). |
| Triad organ (11.1-11.2) | Blamed for a "capacity limit". The cause was an UNMASKED write (`minimal_scaffold.py:223`). It was switched off by default, never fixed and never re-run. | MEDIUM-HIGH. G2 is 0/8, below chance (11.39). 9.5 also found a relative-phase triad channel at +0.052±0.004 on 32/32 worlds, never pursued. |
| Theta-cycled EP, d239 (11.21) | Chance-level learning | MEDIUM. A half-period of 200 steps against L's 680-step relaxation; "needs ≥2000". A parameter, not a principle. |
| Overtones d231/d234/d235/d236 (11.8-11.10, 11.13, 11.17) | 0/8 under the declared reading (≥ +0.10 over reset at ≥ 300 steps on ≥ 6/8, p_reset) | MEDIUM. Trained organisms show the sign on 8/8 (11.10). The k = 30 weak arm reaches ≥ +0.10 on 6/8, but 1/8 under the two-delay reading (11.13). Decided by threshold; and TraceInformation's 1/t ceiling binds only linear media. |
| Population merge d219-d229 (10.11-10.16) | Dropped: "no merge strategy can reliably distinguish…" | MEDIUM. Every variant ran with the decommit-without-absorb bug (10.11 "Fix required"; 10.12 "merge rule unchanged"), on 2 seeds, with per_cue toggling between 24 and 96 (the Gate uses 96). d249 rebuilt an absorbing merge by key law. The own-observation law, which sees the duplicates that keys miss (107: 0.697 vs 0.907, 10.9), was never retried without the bug. |
| Purity splits d217 (10.8-10.10) | 5/8; all 3 splits false | MEDIUM. "Split half: not yet tested fairly." The per-world budget keeps 87-90% power. Never re-run. |
| Graded vigilance d246 (11.27) | Every prediction fails | LOW-MEDIUM. Diagnosed as own-routing errors with recall feedback ON. GV and encoding mode were never combined. |
| Exhaustive search d245 (11.26) | X2/X3 fail | LOW. The -4 quench let rejected registers win again (8-11 distinct of 16). Superseded by d248's -10 branch quench. |
| d208/d211-d215 (9.19-9.26); d213 R4 0.689 vs d202 0.795 | R4/R5 trade-offs | LOW-MEDIUM. One realization each, with a per-world SD of ~0.10 (9.18, d179n). Several "losses" are within noise. |
| Key gates KG50/KGM (11.38) | Gain share -0.21 | LOW. The oracle gives A24 +0.15-0.19 consistently; pooling (tagging) was "not built". |
| d184 R5 seeds 102/106 (8.9) | Identity power within 10 episodes | A budget confound. "More revision episodes" was never run (11.34's "10, 20, 40 episodes" also not run). |
| NPD content tree (11.30) | Flat beats two-level on random cues | Not a false negative, but closed only for random cues. Factor worlds (G1/G2) untested. |
| Spare excitability, SU(2) gauge, Hebbian refit, d191, d201 | Derived, or specific to the store | Real negatives. |

**Top 5 re-tests on the unified organism (gate_life.py, reward-only)**

1. **FEMS under the Gate (gate off), paired with the canon gate (G2, open until success).**
   - The d256 counters show the gate firing ~250 times per bandit life (`bandit_life_189.json`: eg_held 121,
     eg_refiled 122, eg_opened 0), against 3-23 holds per supervised retain run (11.32). It is acting during ordinary
     reward learning, on registers that matured (n_acc 8) before reward found their action: the risk 11.39 stated.
   - Protocol: the same seeds 189-196, three arms (FEMS / FEMSG / FEMSG-G2), plus the 11.34 characterization (new-rule
     score after 10, 20 and 40 episodes).
   - A false negative is confirmed if FEMS or G2 gives R5 ≥ 4/8 while A after B stays ≥ 0.80 on all seeds (a
     collision then costs one depress, not a rewrite).
   - Also test whether R4's two B misses (192, 195) are frozen mature-wrong B registers.
2. **Clear (q = 4, 11.36) on top of (1).** The race derivation held (11.35 X1-X4), and the clear made the old home
   take its failures; only the bugged gate blocked rewrites. Run FEMSG-G2-W and FEMS-W under bandit. A false negative
   is confirmed if revision rises over the unclear twin on fresh seeds without the -2 retention loss. 11.36 attributed
   that loss to supervised collateral writes, which the bandit lacks.
3. **Birth keys 0.03 + CRM under encoding mode.** Re-run derive_filing_switch's routing table (11.20) with enc_f = 0
   at lam 4. Then run lv-resC-cal-L4-MV583-FEMSG with init_ph 0.03 on memorize, A12 and A24. A false negative is
   confirmed if routing reaches ≥ 0.90 (vs 0.32) and A24 rises ≥ 0.05 across seeds. This is also the way into
   selective latching (d234/d235: untrained registers are quiet only with small birth keys).
4. **Register-referenced nudge in FEMSG's `reward()`** (relnudge `langevin_regref` in `_contrast`). There is no store
   for it to conflict with. A false negative is confirmed if A12/A24 or B after B rise ≥ 0.05 with R2 unchanged,
   especially on seeds with many co-tenant keys (derive_keys.py census).
5. **Triad organ masked to the routed register, on G1/G2** (fix `_write` so dT is indexed like dC). A false negative
   is confirmed if G2 held-out moves from below chance (0.01-0.15) to ≥ chance on ≥ 6/8 seeds while G1 holds. Chance
   itself would already refute "the anti-generalization is structural".

Honourable mentions: theta-cycled EP with a half-period ≥ 2000 steps (11.21); the overtone reading re-scored by sign and
effect size with the latch-depth arm (11.13).

**Possible false positives**

- **d250 "retention solved" (32/32).** It protects against a failure mode that exists only under supervision (the
  single-trial supersede rewrite). Under the Gate it costs R5 (1/8) and plausibly B learning (R4 6/8).
- **Bandit R5 1/8 (seed 191).** The curve is 1,1,1,… from episode 1, the old rule reads 0.00 after restart, and A on
  that seed is 0.89. The revised cue was probably never learned under the old rule. Check per-cue A before revision;
  R5 may be 0/8.
- **Encoding mode in FEMSG (11.28-11.30).** E3a failed, FE's gain over E is "within a seed", and the own-routing gain
  "did not carry over". It was kept on thin evidence and never isolated under bandit.
- **R1 8/8 (decode 1.00).** The "state" decoded is the harness's routing choice, and the 0.30 margin was set in the
  audit. Near-tautological for a 16-register WTA after training.
- **d186/d187b capacity +0.06** is robust (replicated). But 9.12's d196 R5 8/8 and 11.37's oracle revision +3 were
  both later shown to be seed-specific (9.22, 11.38). That supports the all-seeds rule. It also shows that single-set
  verdicts in the opposite direction (the "fails" above) deserve the same suspicion.
