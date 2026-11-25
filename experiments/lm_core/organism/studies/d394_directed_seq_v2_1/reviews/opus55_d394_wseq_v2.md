# Opus 5.5 Independent Sign-Off Audit — `d394_directed_seq_v2_1` (`W_seq` v2.1)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$1.8902519999999998`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 130428, "cache_read_input_tokens": 0, "output_tokens": 42341, "output_tokens_details": {"thinking_tokens": 38373}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 130428, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 42341, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 130428, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 130428}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 42341, "cacheReadInputTokens": 0, "cacheCreationInputTokens": 130428, "webSearchRequests": 0, "costUSD": 1.8902519999999998, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 38373, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 130428, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Final sign-off: Track 1 `W_seq` v2.1 (`d394_directed_seq_v2_1`)

I ran nothing; this is a static check of the pasted packet. This session has no Write or ExitPlanMode tool, so I couldn't create a plan file. What I checked by hand:
- every row of the per-seed table (§4.5) against the summary means;
- the reconciler's arithmetic;
- every value the report cites from `aux_audit_checks.json`.

## Verdict: **PASS-WITH-REPAIRS — text changes only, no rerun, no further Opus round needed**

The results hold. Every round-1 must-fix is closed in substance, and every number I could check is correct. Five wording and scope repairs remain (R1–R5 at the end). Once they're applied and `generate_report.py` exits 0 again, promote to `d394_directed_seq_v2_1` without another audit.

## 1. Are the round-1 items closed?

| Item | Status | Note |
|---|---|---|
| **N1** | Closed | I recomputed the bands from the config: ln(8.25)/18.2 = 0.1159, ln(8.25)/3.1 = 0.6807, ln(19.8)/18.2 = 0.1640, margin 12.1%. The 0.0085 and 0.134 figures check out. |
| **N2** | Closed, one slip | The relabel appears everywhere, including the manifest. But the §4.2 Holm note still says "pre-specified horizon family" → **R2**. |
| **N3** | Closed, one overreach | Stated up front and all numbers match. "Destructive interference" and "never catches" are gone. §2 still says the 2×2 block is "specifically **required** for phase-aligned spoken mouth readout". The phase-preserving scalar (push along ŵ_j) hasn't been run, and my prediction is that it matches → **R3**. |
| **N4** | Closed | All four clock breaks are in the headline qualifications and in the N4 row. See §2 below. |
| **Numbers vs JSON** | Closed | The Test 4 `shuffled` peak is now 1.693 in both the table and the text. Table 4.1 is split into gated-eval and broken-eval rows with proper σ columns. |
| **S1** | Closed | The report cites mean 0.9979 / min 0.9956. The cosine I actually asked for is in the JSON but not the report: f̂_A at its tune end vs f̂_A at B's tune, mean 0.9992 / min 0.9985. It shows even less drift; add it. |
| **S3** | Closed | 1.45/0.45 = 3.2×, and the clip bounds are marked hand-set. One addition: `sym_both_edge` gives the same hub exit (96.3%, 190 exits) as the directed arm. Symmetrizing W_ctx doesn't remove the hub bias, because the backward context row is gated by a slow bell that isn't lit yet. So `sym_both` doesn't remove W_ctx's directional bias; say so in one sentence. |
| **S4** | **Partly closed** | The diagnosis is useful: it rules out my winner/carving-flip hypothesis and reproduces 0.073082 exactly. Problems: (a) "driven by fatigue charging plus `0.26` W_seq leakage" and "confirming" were never tested; (b) "0.26" and "ep 8" appear in no JSON; (c) "discrete jump" contradicts zero winner flips. The C difference peaked at 0.1875 mid-training and relaxed to 0.073, so this is a transient divergence. Seed 202 is a second outlier the report doesn't mention: 0.0124, 8× the median → **R4**. |
| **S5** | Closed (disclosed) | The per-hop maximum during `g_roll > 0` wasn't delivered. But the post-release maximum spans the gated steps, so 1.681 is still a valid bound for the directed arms. The metric does move when W_seq drives harder (`bidir` 2.126, T4 `sym_edge` 1.734). Nice-to-have only. |
| **S6** | Closed | Both band edges are labeled lower bounds, and the displayed passing sets are contiguous. Nit: "≥ 2.46×" is a double-rounding artifact; 54/22 = 2.4545, which rounds to 2.45. |
| **S7** | Closed, nits | Sign and Wilcoxon p-values appear everywhere, and the implementations are correct. The generator now raises an error instead of falling back to t = 1.96, and the stored CIs reconcile, so the old fallback never ran. Nits: (1) the S7 row says the CIs are paired with seed [min, med, max], but the tables don't show them (only §4.5 does, for the treatment arm). (2) The S7 row calls Test 4 a 4-test family; §4.4 correctly uses 5. (3) Under Holm at 7.5 tu, `scalar_real` also survives at step 7 (0.039 < 0.05), so the report undersells. |
| **S10** | Closed | 3 collisions in 30 draws vs an expected ≈ 3.2. Deferring the upstream fix to §5 is fine. |
| **S11** | Closed | 59/62 still lit and 3 went dark. The Kramers language is gone. |
| **S12** | Closed | 6/197, 5/185 and 32/34 by hop position. Nit: pooled, that's 43/416 = 10.3%, but the table says 10.1%. Say which one is a mean over seeds. |
| **Language** | Closed | "Limit cycle" and "homeostatic exhaustion" are gone. The frozen module's docstring still says "inhibitory-transmitter depression"; note that in one line in §6. |

**New problem.** Qualification 3 says "There is no Lean proof beyond the ε = 0 code-path invariant." That implies a Lean proof of the ε = 0 invariant exists. None does → **R1**.

## 2. The 667 assertions and the N4 interval test

**The count of 667 is real.**
- 9 global checks: 2 code hashes against `results.json`, 4 config values, 3 bands.
- 329 checks per suite, run on both the dev and fresh suites:

| Test | Checks per suite |
|---|---:|
| T1 | 8 |
| T2 | 162 (8 arms × 5 metrics × 3, plus 14 paired tests × 3) |
| T3 | 96 (9 × 4 × 2, plus 8 × 3) |
| T4 | 63 (6 × 4 × 2, plus 5 × 3) |

- 9 + 2 × 329 = 667. The sign test, the exact Wilcoxon (average ranks for ties, full enumeration), ddof = 1 and the t critical values are all correct.

**What the 667 covers is narrower than the footer suggests.**
- They check summary values against per-seed values inside `results.json`. The per-seed values themselves are inputs and are never checked.
- They don't touch:
  - the headline and qualification numbers;
  - the exec-summary p-values;
  - 96.3 / 10.5 and 1.681;
  - the claims taken from the aux checks;
  - the sweeps and ablations;
  - Step A and Step B.
- The docstring says "zero hardcoded numbers". That's false: those figures are literals in the f-string.
- I checked every one of those literals against the generated tables and per-seed rows, and **all are correct**. So this overstates what was verified rather than reporting a wrong number → **R5**.

**Stronger evidence than the 667.** The aux script retrained from scratch and reproduced `results.json` exactly twice:
- S11's 92 four-step prefixes and 62 no-transition rollouts match `reg_prefix4` 92% and `D_held` 67%.
- S4's 0.073082 matches the per-seed 0.0731.

That's a genuine partial determinism check; cite it.

**Two unreconciled figures.** One sentence each would settle them:
- **Step B vs the frozen dev run.** Step B's `gf0.13_gs0.075_iti55` row gives 68% for T2 joint at 12 tu. The frozen dev verification gives 74% for the same configuration and seeds; T3 and T4 match. Probably a code change after Step B (`dev_diag_t2_hold.py`?).
- **Mouth-gain sweep.** At the treatment gain 2.4 it gives 86% / 74% vs the headline 80% / 62%. It appears to use a separate rollout sample; say so.

**The N4 interval result is accurately disclosed.** The headline says "suppressed", and qualification 2(i) says the interval is not unforced waiting.
- **The trace match is real.** The residuals (2.35e-6 fast, 2.34e-5 slow) equal the gap between step-by-step and exact decay to two significant figures: 5500·(γ·dt)²/2 = 0.46% and 0.15%, times the decayed traces. So the suppressed run adds no measurable trace recharge.

Three things to tighten (none changes a result):
- **"Spontaneously ignite."** Registers were lit in 526–541 of 550 samples, after only a 0.8-tu gap. That is a register re-igniting or persisting, not ignition from a quiet state. The register's identity and the onset time weren't logged.
- **The real finding is stronger than the report says.** At zero offset this substrate doesn't stay quiet for 55 tu. Quiet exists only under the external −8 suppression of sensory and hidden units, so **episode boundaries are an input from the protocol**. Under unforced waiting the traces recharge to 0.57–0.76 (fast) and 0.70–0.93 (slow), so a cross-episode D→A edge is predicted. That prediction hasn't been measured. The same goes for "≳ 12 tu" and "0.054 > 0.05": those were my analytic estimates, so label them "analytic".
- **"Verified equivalent" is narrower than it sounds.** It covers only the fast and slow traces, not fatigue, body state or the pacemaker. It was one interval, after 4 training episodes, on 5 dev seeds.

## Repairs before promotion (text and generator only)

- **R1:** In Qualification 3, write "No Lean statement exists; only the ε = 0 invariant is formalizable."
- **R2:** In §4.2, change "pre-specified" to "post hoc".
- **R3:** In §2, replace "required" with "injection along ŵ_j produces the mouth advantage; whether a phase-preserving scalar suffices is untested (§5.3)".
- **R4:** In the S4 row, §4.1 and the exec summary:
  - drop "driven by", "confirming" and "discrete jump";
  - list the fatigue-charging switch and the ε·seq_scale = 0.26 leak as untested candidate mechanisms;
  - source "ep 8" or drop it;
  - mention seed 202.
- **R5:** Say what the 667 assertions cover. Either generate the headline numbers from the JSON or assert them, and fix the docstring.

The nits above are optional.

**Recommended before seeds 301+:** commit `REPORT.md` and `AUDIT_MANIFEST.json` so they carry a date. That turns the §5 endpoint declaration into a real preregistration. In `PREREG_LOCK.json`, name each test family's members and which test is primary (sign or Wilcoxon).

**How to file it:** empirical, protocol-scaffolded, n = 10, held-out seeds with self-attested frozen code. The scaffold includes externally imposed episode suppression. If this track has a `LIVING_MIND_THREAD.md` row, record this verdict there; I can't edit it from here.