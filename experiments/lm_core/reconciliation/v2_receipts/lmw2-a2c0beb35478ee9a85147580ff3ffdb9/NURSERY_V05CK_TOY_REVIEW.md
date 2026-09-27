# Independent software review — NURSERY_ORGANISM_V05_CHECKPOINT (lmw2-a2c0beb35478ee9a85147580ff3ffdb9)

**Verdict: PASS**

The Candidate is a correct, reproducible run of the registered command. Custody binds exactly across
manifest/work_spec/candidate/receipt/worktree; a bounded partial rerun reproduced every row field
exactly; every R2/R3/R4 verdict cell was independently recomputed from the 70 raw rows against
`gate.py`'s own documented formulas with zero mismatches; the Wirtinger-gradient physics is exactly
what is documented (checked for the default, extra-inhibition, and Gaussian-twin body configurations);
the HOLD mechanism genuinely freezes committed registers; the comparison arms (Gate §5) are fair and
leakage-free, including a non-obvious point (KV's FIFO-over-noisy-observations is the *only* non-oracle-
compliant reading of "exact store at equal memory bytes," per §2b's ban on oracle addressing); dev-seed
hygiene holds (registered seeds 1–5 are untouched by any checked-in dev artifact); and the claim ceiling
(max_rung 0, "development evidence only... no capability, growth, substrate-advantage, retention-over-
time, or physical-law claim") is not exceeded anywhere in DESIGN_CHECKPOINT.md, the manifest, the
work_spec, or `gate.py`'s docstrings. Several minor documentation nits and interpretation risks are
recorded below (as P3 punches / observations); none require narrowing the claim as stated.

## Binding / custody facts

- `work_id` `lmw2-a2c0beb35478ee9a85147580ff3ffdb9`: manifest (`RUN_NURSERY_ORGANISM_V05_CHECKPOINT`) →
  work_spec `38ff5d69a5...` → candidate `7244008f7d...` → operational receipt all cross-reference the
  same `work_id`, identical `argv`, and identical `environment_sha256`
  (`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`).
- Receipt: `exit_code: 0`, `passed: true`, `command_outcome: "passed"`.
- `content_inventory`'s three blobs verified independently against the live worktree (sha256 and git
  blob both recomputed, both match):
  - `result.json`: sha256 `76557ee9...` ✓ (125,026 bytes), git blob `071421b2...` ✓
  - `timing.json`: sha256 `d0b1d3c7...` ✓ (2,376 bytes), git blob `cff9c0a4...` ✓
  - the receipt file itself: sha256 `6b9c1a12...` ✓ (1,856 bytes), git blob `9adf51b0...` ✓
- `clean_main_seal.is_clean: true`; `candidate_tree` (`0cb83643...`) matches `git rev-parse 79cc7ec7^{tree}`
  exactly. The publish commit `f27ceed7` and the close commit `40865ced` each add exactly one file
  (the candidate object, then the closing handoff record) — no other path is touched anywhere in the
  three-commit chain (`79cc7ec7` → `f27ceed7` → `40865ced`), so nothing was altered after the run.
- Claim-ceiling text (`claim_id: nursery-organism-v05-checkpoint`, `max_rung: 0`) is byte-identical,
  verbatim, across the research manifest, the work_spec's `claim_ceiling`, and the question text; the
  candidate object references `work_spec_sha256` matching the actual work_spec file's own
  `object_sha256`.
- `rows` in `result.json` contain exactly 70 entries = 14 (arm, role) combinations × 5 seeds, matching
  `ARMS`'s declared `roles` for each of the 6 arms — no missing or extra cells.

## Attack-by-attack

**1. Reproducibility / custody — resisted.** Copied `nursery_gate_v0/` to scratch and ran with the
pinned interpreter (`cpython-3.12.11 -I -B`). `smoke_physics.py` passed: drift is numerically the exact
Wirtinger gradient (`-2 dH/dconj(w)`, finite-difference-checked to `atol=1e-5`) and the noiseless flow is
energy-monotone, for all 4 body configurations it exercises (default; `g_h=1,s6_h=1,lam=0.3`;
`mu_h=0.5,lam=1.0`; `gaussian=True,lam=0.0`). `smoke_gate.py` passed: KV capacity/exact-recall assertion,
the HOLD-freeze assertion (3 committed registers bit-identical through 60 further episodes), and an
end-to-end tiny run of every arm/role including a real subprocess R3 restart. A partial gate rerun
(`--seeds 1 --arms kv-equal-bytes reservoir v05-shared-read --workers 4`, i.e. a different worker count
and a different arm subset than the registered `--workers 8`, all arms) reproduced **all 7 matching
rows' fields exactly** (every key, including `A_pre/A_after_A/B_after_B/A_after_B`, all `*_per_cue_*`
dicts, and for `v05-shared-read` the full R3 restart block — `A_after_delay`, `A_restart_inproc`,
`A_restart_process`, `restart_answers_exact`, `restart_semantic_ok`, `checkpoint_sha256`) — zero diffs,
confirmed by an independent field-by-field script comparison. This confirms rows are independent of
worker-pool scheduling and of which other arms are requested, as the manifest's row-independence
assumption requires.

**2. Verdict arithmetic — resisted.** Independently reimplemented `verdicts()`'s formulas from `gate.py`
(gain = `A_after_A - A_pre`; R2 = `A_after_A>=0.70 and margin_A>=0.20`; R3 = `gain>0 and
(A_restart_process-A_pre)>=0.9*gain and restart_answers_exact and restart_semantic_ok`; R4 =
`B_after_B>=0.70 and margin_B>=0.20 and gain>0 and (A_after_B-A_pre)>=0.8*gain`) and recomputed every
per-seed and all-seeds cell from the 70 raw rows for all 6 arms. **Zero mismatches** against the stored
`verdicts` block. Only `v05-seg-crm` carries `"candidate": true`; every other arm is `false`, matching
`ARMS`'s declaration exactly.

**3. Physics/learning correctness — resisted.** The Stuart-Landau drift is verified (by the rerun above)
to be the exact Wirtinger gradient of the stated energy, including the inhibition term (`lam=0.3`/`1.0`
cases) and the Gaussian-twin case (`gaussian=True` reduces `mu=-kappa, g=s=0`, a linear field, verified
in the same sweep). The EP contrast (`pair_moments(s_to) - pair_moments(s_aw)`) has the identical
functional form as the v0.3 organism's already-derived-and-verified EP update for the same bilinear
coupling term `-1/2 Re Σ C_kj·conj(w_k)w_j` in the energy (only `w` is now amplitude-phase rather than
unit-phase); the derivation carries over algebraically unchanged since it never relied on `|w|=1`. The
HOLD mechanism was verified by direct assertion (not just code reading): a register's bonds are
literally unchanged (`np.array_equal`) through 60 further episodes once committed. Vigilance search, CRM
keys, and the mismatch gate were traced through `learners.py`'s `episode_vigilant`/`crm_key` and match
`DESIGN_CHECKPOINT.md`'s description exactly: an uncarved register accepts any cue; a carved register
only accepts if `key_match >= vigilance`, else it is quenched and search continues (bounded by
`max_resets`); a correct free-phase answer opens no write; a committed register that still matches but
answers wrong is logged as a noise error with no write (HOLD's protection); CRM updates a register's key
as a running mean over every accepted presentation, right or wrong.

**4. Comparison-arm fairness (Gate §5) — resisted, with one point worth surfacing explicitly.**
`organism_plastic_bytes()` counts exactly the upper-triangular, mask-true entries of `C` (the Hermitian
matrix's independent plastic degrees of freedom: P–H/H–L/intra-module bonds only; P–P, L–L and
cross-module H–H are excluded by `mask`, matching what the EP writes ever touch) × 16 bytes/complex128 =
20,480 bytes → 77 KV entries at `KV_ENTRY_BYTES=264` (16 complex128 cue sites + one 8-byte label). This
is a legitimate byte-for-byte accounting of the organism's plastic parameter footprint, not an
approximation. **On FIFO eviction and the 0.23 mean A-after-B:** GATE_SCOPED_v0.md §2b explicitly
forbids oracle addressing (keying memory by true cue identity) except as a non-counting diagnostic; the
world only ever exposes a *noisy, masked* observation of the cue, so a compliant KV store cannot
deduplicate by cue identity without becoming an oracle. Given that constraint, the checked-in
`KVStore.episode` — append the observed (noisy) vector and label, FIFO-evict when over capacity — is
essentially the only non-oracle-compliant implementation available, not an implementation weakness
stacking the deck against KV. With capacity 77 versus 576 A-presentations alone (96/cue × 6 cues), the
store necessarily contains almost entirely recent-B entries by the time A is retested, which mechanically
explains the observed A_after_B mean of 0.228 (rows: 0.201, 0.292, 0.174, 0.278, 0.194 across seeds 1–5).
**On the Gaussian twin:** `gaussian=True, lam=0.0` removes *two* things at once — the Landau bistability
(quartic/sextic terms) and the inter-register inhibition — so it isolates "the whole oscillator organism
vs. a generic quadratic (linear-Gaussian) energy field with the same learner," not bistability in
isolation from inhibition. That finer decomposition exists separately in the arm ladder:
`v05-shared-read` (bistable, `lam=0`, i.e. inhibition removed but bistability kept) vs. `v05-seg-crm`
(bistable + inhibition) vs. `gaussian-twin` (neither). This is disclosed in the arm docstrings and is
recorded here as a scientific clarification, not a fairness defect. **On the reservoir:**
`Reservoir.feats`/`.episode` only ever consume `observed(cue, mask)` — the same noisy, masked projection
the organism's EAR receives — and never `cue_idx`; same for `KVStore`. Neither baseline receives any
information the organism itself lacks.

**5. Leakage — resisted.** No arm's `episode()`/`respond()` reads `cue_idx` for anything except the
per-episode log entry in the SegregatedEP family (bookkeeping only, never fed back into the coupling
update or into `KVStore`/`Reservoir`, which both ignore the `cue_idx` parameter entirely). `build()` uses
`structure_seed=[seed, 101]` — identical across `native`/`shuffled`/`frozen` for a given (arm, seed) —
and only `rng_seed` differs by `ROLE_ID[role]`, so the three role-controls for every oscillator arm are
grown from the bit-identical initial coupling matrix `C` and only diverge in their own subsequent
training dynamics/noise, exactly as the fairness design requires (same pattern independently confirmed
in the prior v0.3 review).

**6. R3 genuineness — resisted; the P2 punch is already correctly disclosed, not re-discovered as new.**
The checkpoint (`checkpoint_bytes`) serializes body params, `C`, `mask`, and RNG state — the complete
physical memory of this substrate (phase state `w` is not part of it; every query redraws it from
`init_state` and discards it, so there is nothing else to persist). `evaluate()`'s response depends only
on `org.settle(...)` over the restored organism — never on `learner.state()` (`committed`/`carved`/
`streak`/`n_acc`) — so a fresh `SegregatedEP(**LEARNER)` created in the `--eval-checkpoint` subprocess is
correct for reproducing accuracy even though it does not restore those learner-internal arrays; the
learner state is captured in the row (`learner_state_after_A`) for audit, not because evaluation needs
it. The restart is a genuine separate OS process (`subprocess.run([sys.executable, "-I", "-B", ...])`
reading a temp file), and `restart_answers_exact` (vs. the in-process restore) plus
`restart_semantic_ok` (vs. the live pre-checkpoint organism) are two independent comparisons that a
serialization bug would be likely to break. `GATE_SCOPED_v0.md`, `DESIGN_CHECKPOINT.md`, and `gate.py`'s
docstring all already state "R3 tests restart fidelity only (Decision 5399aaf3, P2 punch)" — i.e., the
prior v0.3 review's `R3_DELAY_INERT_TO_SUBSTRATE` finding was already acted on by relabeling rather than
silently reused; no new mislabeling was found here.

**7. Dev-seed hygiene — resisted, with one documentation-accuracy nit.** Every checked-in dev-diagnostic
script (`v05_diag1.py` … `v05_diag15.py`, `v05_wta.py`) and `artifacts/dev_diagnostics/README.md` itself
use **only** seeds 101 and 102 (`for s in (101, 102)`, or `README.md`: "these diagnostics cover dev seeds
101–102 only"). No occurrence of seed 103, and no occurrence of any registered seed (1–5), appears
anywhere in `v05/artifacts/dev_diagnostics/`. **However**, `DESIGN_CHECKPOINT.md` ("chosen by dev
diagnostics on seeds 101–103"), `gate.py`'s module docstring ("fixed by dev diagnostics on seeds
101-103"), and the research manifest's `question` text (all three, "dev seeds 101-103") all assert a
third dev seed (103) that has no corresponding artifact anywhere in the tree. This does not weaken the
hygiene finding that matters (registered seeds 1–5 are untouched either way, confirmed by direct grep),
but the "101–103" claim is currently unverifiable/inaccurate and should be corrected to "101–102" or
the missing seed-103 evidence archived. Recorded as punch `DEV_SEED_103_UNVERIFIED` (P3).

**8. Scope/overclaim — resisted.** The claim ceiling ("Development evidence only... no capability,
growth, substrate-advantage, retention-over-time, or physical-law claim", `max_rung 0`) is identical
verbatim across the manifest, work_spec, and question text. `DESIGN_CHECKPOINT.md` explicitly lists the
deferred §5 arms (backprop-trained oscillator upper bound; heat accounting) under "Deferred §5 arms,
stated rather than dropped," and `gate.py`'s docstring repeats this — neither is silently omitted.
`GATE_SCOPED_v0.md`'s own §0 separation ("Can this organism grow?" vs. "is the oscillator substrate
better than alternatives?") is preserved: nowhere in the checked documents is a comparison-arm result
(e.g. reservoir/KV beating the candidate) reworded as a capability or substrate-disadvantage claim about
the candidate itself.

**9. Interpretation risks (recorded, not defects).**
- **NO-HOLD beats the candidate on raw A accuracy** (mean 0.855 vs. candidate's mean 0.668) while
  retaining *less* of its gain after learning B (mean `gain_kept` 0.333 vs. candidate's 0.462, and
  `v05-no-hold` is only ever run in the `native` role, so no R2/R4 margins exist for it to "pass"). This
  is exactly the intended trade the ablation exists to expose (HOLD sacrifices some peak accuracy for
  better, though still partial, retention) and should not be read as the candidate "losing" to its own
  control.
- **Gaussian-twin fails to learn at all** in the strong sense: `R2_all`/`R3_all`/`R4_all` are all false,
  and in 2 of 5 seeds (1, 4) `A_after_A < A_pre` (net negative gain) — a genuine collapse, not merely
  "weak learning," on a non-oscillator body with the same learning rule.
- **Reservoir beats the organism on raw learning** (`R2_all: true`, `A_after_A` 0.972–1.0 vs. candidate's
  0.590–0.743) but **still fails R4 on every seed**, via a different mechanism than the candidate:
  catastrophic interference in its shared linear softmax readout while learning B (e.g. seed 1:
  `B_after_B=0.993`, comfortably over 0.70, but `A_after_B-A_pre=0.382 < 0.8*gain=0.528`). "The reservoir
  beats the organism" is true for raw learning speed but not for the cumulative-retention criterion,
  where both arms fail (for unrelated reasons).
- **GATE_SCOPED_v0.md §3's stated chance floor of 0.25** assumes 4 equiprobable actions, but `world.py`'s
  `rule` gives set A a 2-2-1-1 label split (not uniform) — e.g. the frozen `reservoir` control (whose
  untrained all-zero readout always predicts action 0) scores exactly 0.333 on A, matching the true
  fraction of A-cues mapped to outcome 0, not 0.25. This does not affect any pass/fail computation
  (R2/R4 use paired margins against the *measured* frozen/shuffled baselines, never the nominal 0.25
  constant), so it is a labeling/exposition nicety only.

## What the evidence establishes / does not

**Establishes:** the registered command ran exactly as specified, custody binds end-to-end, every
reported R2/R3/R4 verdict is arithmetically correct and faithful to `gate.py`'s own formulas (independently
re-derived from raw rows, zero mismatches), the amplitude-phase Wirtinger-gradient physics is correct for
every body configuration exercised (including inhibition and the Gaussian-twin reduction), the HOLD
mechanism genuinely freezes committed registers, the Gate §5 comparison arms are honestly implemented at
equal information/memory footprint with no leakage, dev-seed hygiene holds for the seeds that matter
(1–5, untouched), and the claim as stated (development evidence only, max_rung 0) is fully supported and
not exceeded anywhere in the accompanying documentation.

**Does not establish:** anything about growth, capability, substrate advantage, retention-over-time, or
a physical-law result (the Candidate does not claim these). It also does not establish which specific
oscillator-physics ingredient (bistability vs. inhibition) drives the gap to the Gaussian twin in
isolation — that requires reading the `v05-shared-read` vs. `gaussian-twin` vs. `v05-seg-crm` rows
together, as the design intends, not the Gaussian-twin row alone. It does not establish that R3
demonstrates retention "through time" beyond checkpoint/process-restart fidelity (already disclosed).

## Recommendation

Accept as a correct run of the registered command; the claim as stated (max_rung 0, development evidence
only) is supported and does not need narrowing. Two low-severity documentation nits should be fixed
opportunistically, not as a condition of this Candidate's acceptance: (a) correct or substantiate the
"dev seeds 101–103" text in `DESIGN_CHECKPOINT.md`/`gate.py`/the manifest question, since only seeds
101–102 have any corresponding checked-in artifact; (b) either update `gate.py`'s one-line R3 summary to
mention the `gain>0` and `restart_semantic_ok` conditions it actually enforces, or leave as is since both
omissions only make R3 stricter, never looser.
