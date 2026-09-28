# Independent software/results review — NURSERY_THESIS_QC1_CAPITAL_REPLAY (lmw2-7429dc4bee7dd3ed4e0ea951bc81c4ef)

## Verdict: PASS

This is a correct execution of the registered command against the frozen pre-registration; the reported
token (`QC1_PARTIAL`) is arithmetically exact and the instrument is a faithful, disclosed port of the cited
canon objects. Claims as stated (rung 0, instrument-only, no capacity/causal/growth claim) are supported.
No narrowing is required beyond what PREREG.md already states.

## Custody / reproducibility (binding facts)

- Candidate `b9c5377c…` (commit `25b267fb`, tree `75436017…`) descends cleanly from settled registration
  `4321d8d3` (parent tree matches, `status_porcelain_bytes: 0`). Work-spec hash `d40abaae…` referenced by
  both candidate and receipt match the on-disk `work_spec` file.
- All 6 content-inventory entries in the candidate receipt (`analysis.json`, `replay_v03.json`,
  `replay_v03.log`, `replay_v05.json`, `replay_v05.log`, the operational receipt itself) hash-verified
  against the files actually in the worktree — every sha256 in the receipt matches `shasum -a 256` of the
  live file. No silent substitution.
- `git diff 7c6a3fd2..25b267fb` on the source files (`PREREG.md`, `quotient_capital.py`, `analyze.py`,
  `replay_v03.py`, `replay_v05.py`) is empty — only artifacts/receipt were added between freeze and
  candidate. No post-hoc tuning of the frozen instrument or criteria.
- Timing is consistent with a real run, not a fabricated result: registration settled 16:49:46 PDT;
  `replay_v03.log`/`replay_v05.log` report wall times 1034.0s + 2610.1s ≈ 60.7 min (sequential, per
  `run_all.py`); candidate committed 17:53:22, i.e. ≈63.6 min later — matches.
- Commit order for the freeze: `5d9ee625` (author, 16:41:10) → merge `7c6a3fd2` (16:47:40, dry-run
  disclosure) → `7f4f4d2b` register (16:49:06) → `4321d8d3` settle (16:49:46) → run → `25b267fb` candidate
  (17:53:22) → `0725e6d6` publish → `79974022` close. Criteria/token/prior were frozen before the run.
- Role separation (work_spec `required_separations`): author `codex-retention-sensitivity-v12-author`,
  producer `codex-retention-builder-v1-4`, this review is `software_reviewer` — distinct from both, as
  required.

## Attack-by-attack

**1. Custody/reproducibility — RESISTED.** All receipt hashes verified live (above).
`analyze.py --v03 replay_v03.json --v05 replay_v05.json` re-run in a scratch copy with the pinned
CPython 3.12.11 interpreter reproduces `analysis.json` **byte-for-byte** (sha256
`2c9d2246c60ea37c…` both sides). A bounded partial replay (`replay_v03.py --seeds 2 --bodies flat-herm
--roles frozen native --workers 2`) reproduced fidelity `true` and every substantive field
(rung accuracies, `final_checkpoint_sha256`, full QC-1 panel) identical to the official
`replay_v03.json` rows for those two jobs; only the non-deterministic `secs` timing field differed.

**2. Replay fidelity — RESISTED.** `fidelity_all: true` for both versions (90/90, 40/40 jobs) in the
official artifacts, reconfirmed in my own partial rerun. Read `replay_v03.py measure_qc1` and
`replay_v05.py train_hooked/measure`: both derive dedicated `np.random.default_rng([seed, tag, …])`
streams for measurement and pass `rng=` explicitly to `org.settle`/`org.rest`; `organism.py.settle/rest`
use `self.rng` **only when no rng is passed** (`rng = self.rng if rng is None else rng`), so measurement
never advances `org.rng`. Neither function reassigns `org.C`. `fidelity()` in the harness independently
recomputes `final_checkpoint_sha256` (covers RNG state), rung accuracies, and — for v0.3 — every
registered capital readout (`cap_ok` check against `reg["capital"]` with the `qc1` key stripped out, so
the comparison is against the pre-existing v0.3 registered numbers, not against itself).

**3. Instrument correctness vs canon — RESISTED.** Checked against
`Foundation/Rung0_Substrate/{WeightedDirectedQuotient,KuramotoTopologyTransport,OscillatoryCoherenceCapitalGrowth}.lean`
and `lattice_engine/src/npd.rs`:
- `clusterPhasor` (`Z_I = Σ_{a∈I} mass_a·e^{iθ_a}`) ↔ `quotient_state`'s `Z = Σ m[b]·exp(iθ[b])` — exact.
- `pushforwardCoupling` (`K_IJ = Σ_{a∈I,b∈J} childK_ab`) ↔ `quotient_coupling`'s block sum — exact.
- `energyReserveAlignment = ceiling − kuramotoEnergy` (`kuramotoEnergy = −ΣK_ij cos(φ_i−φ_j)`, from
  `Kuramoto.lean`) ↔ `energy_alignment`'s `I_E = −H/H_max` with `H = −½Re(x†Cx)` — a disclosed, normalized,
  amplitude-weighted generalization (docstring explicitly: "Alignment is abstract in Lean's npdCapital, so
  C_E = I_E·rho is a canon composite," i.e. not claimed to be a literal instantiation). Gauge-awareness is
  smoke-tested and passes (`I_E=1` at a Hermitian coupling's preferred offsets, `I_E=−1` anti-aligned).
- `npd.rs::build_k_laplacian/spectral_entropy/effective_rank/measure_npd_spec_v3` ↔
  `laplacian_spectrum`: line-for-line match, including the exact `median·min_factor` / `max_gap·top_frac`
  dual-threshold gap rule, `min_factor=10.0`, `top_frac=0.3`, and explicitly the **uncapped** G3-PUNCH-1
  default (`measure_npd_spec_v3`, not the legacy `.min(5)` clamp) — correctly disclosed and correctly used.
- Singleton-partition identity: reran `smoke.py` in the scratch copy — passes, worst relative error
  2.66e-11 (matches PREREG's claimed 3e-11), plus all other smoke checks (I_E limits, two-clique NPD_spec,
  v0.3/v0.5 partition shapes).
- The **one** declared free construction is the partition (hidden module/register = block, P/L singletons,
  v0.3 dense body = 4 matched index groups). This is disclosed in both PREREG.md and the
  `quotient_capital.py` module docstring, not hidden, and is a deterministic function of organism
  structure (`partition()`), not tuned on data. No other new free parameter found.

**4. Pre-registration integrity — RESISTED, with one structural caveat.** Freeze commit order confirmed
above (5d9ee625 → 7c6a3fd2 → 7f4f4d2b → 4321d8d3, all before the ~61-minute run). The dry-run disclosure
("8 seed-1 jobs … fidelity only, values deleted") is stated in the `7c6a3fd2` merge commit message and is
consistent with the timeline, but — as with any "we didn't look and deleted it" claim — it is inherently
unfalsifiable from the repository alone; I flag this as a residual trust dependency, not a finding of
wrongdoing. The T1 "learning unit" filter (native mean dA ≥ 0.10) uses already-registered, previously
disclosed accuracies (v0.3 Decision 5399aaf3, v0.5 Decision dd641ef7) that predate QC-1 and are independent
of the capital readout being tested, so this is not circular. Registered native mean dA values
(0.41–0.62 for the six v0.3 bodies) match PREREG's stated range exactly.

**5. Verdict arithmetic — RESISTED.** Recomputed independently: `analyze.py` reran on the official replay
JSONs reproduces `analysis.json` exactly (attack 1). Independently cross-checked the tie-aware Spearman
routine against `scipy.stats.spearmanr` on the actual v0.3 Q_C/dA contrast vector (n=90): both give
ρ=0.7011120301678688 — exact match. v0.3: T1 passes 6/6 learning units (all with 5/5 seeds won, threshold
was ≥4/5), so 2/3 rule is satisfied with margin; T2 ρ_s=0.7011 ≥ 0.5, permutation p=9.999e-05 ≤ 0.01 → both
pass. v0.5: only `v05-seg-crm` is a learning unit (`gaussian-twin` dA≈0.004 < 0.10, correctly excluded);
`v05-seg-crm` T1 fails (0/5 seeds — dC is identically 0.0 for native/shuffled/frozen, so `>` is never true);
T2 ρ_s=0.0, p=1.0 → both fail. `token = QC1_PARTIAL` because `all(passes)` is False (v0.5 fails) and
`any(passes)` is True (v0.3 passes both) — this is exactly the token logic in `analyze.py::main` and it is
the mechanical, non-discretionary consequence of the frozen rule.

**6. The v0.5 degeneracy — RESISTED (verified, not merely diagnosed).** Read `v05/organism.py
build_structure`: `touch[H,:]=True; touch[:,H]=True`, then `scale[touch]=init_scale` (default 0.0) and
`scale[P,H]=scale[H,P]=init_ph`; `C = where(mask & touch, scale*U, 0)`. Consequently P–P and L–L entries
are never in `touch` and are exactly zero; P–L is masked off unless `body.direct_pl` (false for the
oscillator arms replayed); cross-module H–H is masked off, and same-module H–H bonds are absorbed inside
a single quotient block (never counted as inter-block coupling, since `quotient_coupling` only sums
`i != j` blocks). The **quotient** graph (P-singletons ∪ L-singletons on one side, H-register-blocks on the
other) is therefore **exactly bipartite** with no edges internal to either side. Standard spectral fact:
for a connected bipartite graph the random-walk matrix has eigenvalue −1 as well as the Perron eigenvalue
+1, so the second-largest-by-magnitude eigenvalue used by `compute_B_fb` is exactly 1, giving
`B_fb = 1 − 1 = 0` exactly — not an approximation. This is directly confirmed in the registered data:
`Q_B_fb` native/shuffled/frozen `mean_dC` are **all exactly 0.0** for both `v05-seg-crm` and
`gaussian-twin` (`analysis.json` secondary panel), and since `rho = N_active·K_bar·B_fb·(1+β·NPD)`,
`B_fb≡0 ⟹ Q_rho≡0 ⟹ Q_C≡0` identically, which is exactly what both T1 (0 vs 0, `>` never true) and T2
(ρ_s=0.0, no variance to correlate) show. The full-graph `full_B_fb` is not exactly zero (it is tiny:
1.7e-6 to 6.0e-4) because the *microscopic* graph is not exactly bipartite (positive but numerically
negligible residual mixing). This is a genuine instrument blind spot specific to this partition choice on
this topology, not a bug and not evidence against the thesis — v0.5's T1/T2 failure carries no information
either way. **"v0.3 pass, v0.5 instrument-blind" is the accurate characterization**, and the frozen claim
ceiling already limits the token to a bare instrument-co-movement statement, so `QC1_PARTIAL` does not
overclaim here.

**7. What carries the v0.3 pass — RESISTED (question answered, and it sharpens the result).** From
`analysis.json` v0.3 secondary panel: `Q_NPD` is identically 0.0 in every unit/role/checkpoint (0/6 T1,
ρ_s=0.0) — NPD contributes nothing, consistent with PREREG's own prior finding. `Q_I_phase` (alignment)
**fails** T1 (0/6) and has *negative* T2 correlation with dA (ρ_s=−0.3722) — alignment on the quotient
moves the wrong way as learning proceeds. What passes: `Q_rho` (6/6 T1, ρ_s=0.8143 — actually higher than
Q_C's own 0.7011), `Q_K_bar` (6/6 T1, ρ_s=0.4643), `Q_B_fb` (4/6, ρ_s=0.4059), `Q_effective_rank` (6/6,
ρ_s=0.5993). So the v0.3 pass is carried by inter-meta-oscillator coupling-structure factors (K_bar,
B_fb, effective rank feeding rho) and **not** by NPD (zero) or phase alignment (negative/failing) — the
composite Q_C's own pass is in fact *weaker* on T2 than its rho factor alone, because multiplying by the
adverse I_phase term drags it down. On the "exclude intra-module bonds" concern: comparing `full_C` (T1
0/6, native_mean_dC **negative** for modular-herm/-real: −0.110/−0.086, i.e. canonical capital falls with
learning exactly as PREREG's stated prior-run finding) against `Q_C` (T1 6/6, native_mean_dC positive for
the same units: +0.217/+0.208) shows the quotient does not merely pass everywhere trivially — it reverses
the sign of the effect specifically where the full graph fails, which is a real (if partition-dependent)
finding, not a free pass. The flat-body identity check holds exactly: `flat-herm`/`flat-real` `Q_C`
native_mean_dC (0.15144427 / 0.10841212) are bit-identical to `full_C`'s same values, confirming
`Q_C = full_C` there as required when the quotient has no hidden blocks. `full_C` T1 passes only 2/6 units
overall (dense-herm, dense-real, by elimination) while `Q_C` passes 6/6 including both flat bodies where
the two are identical — so the extra 4 passes (both flat bodies plus both modular bodies) come specifically
from the modular/flat-vs-full contrast, i.e. the partition, not from a trivial identity artifact.

**8. Scope/overclaim — RESISTED.** `PREREG.md`, `research_manifest_qc1.json`'s `claim`
(`max_rung: 0`, "Instrument evidence only… no causal, capability, growth, substrate, or physical-law
claim, and no test of LMHYP-0031's capacity statement") and the `work_spec.json`'s identical
`claim_ceiling` all agree verbatim; `hypothesis_links` correctly records `relation: "instrument"`,
`role: "primary"` against LMHYP-0031, not a capacity-test relation. The stated prior in PREREG
("I expect Q_C to fail T1 in at least the modular v0.3 bodies… I expect the energy alignment I_E… to
separate native from shuffled better") was wrong on both counts: Q_C passed T1 in modular-herm and
modular-real (5/5 seeds each), and `I_E` secondary failed T1 in all 6 v0.3 bodies (0/6) — the document
records this as a stated, falsifiable prior rather than hiding or revising it post hoc (confirmed: no
source-file diff between freeze and candidate).

## What the evidence establishes / does not establish

Establishes: the registered command ran as specified, under the pinned interpreter/environment, against
unmodified frozen source; replay fidelity holds for all 130 replayed jobs; the pre-registered analysis
reproduces exactly and independently; the reported `QC1_PARTIAL` token is the correct mechanical output of
the frozen T1/T2/token rule given the replayed data; the instrument's canon citations are faithful
(no undisclosed new free parameters beyond the declared partition); the v0.5 null result is explained by a
verified, exact topological degeneracy (bipartite quotient ⇒ B_fb≡0) rather than being informative evidence
against the thesis; and the v0.3 pass is real but is carried by coupling-structure factors, not by NPD or
phase alignment.

Does not establish (and does not claim to, per the frozen claim ceiling): anything about causation, about
LMHYP-0031's capacity statement, about non-toy/non-replayed settings, or about whether ascending Q_C would
produce learning. The "no post-hoc criteria tuning" and "dry run values not inspected" claims rest partly
on process trust (self-reported, structurally unfalsifiable from the repo alone) rather than something this
review can independently verify beyond consistency of commit timing and diffs.

## Recommendation

Accept as PASS. No rewording is needed beyond what PREREG.md/the manifest already state — the claim ceiling
already correctly restricts this to instrument-only, rung-0 evidence and does not assert anything the data
don't support. If the program later wants to test the thesis on v0.5-shaped topologies, the partition choice
(P/L singletons, H as blocks) should be flagged as topology-sensitive: for any body whose declared blocks
sit on one side of a graph bipartition, this instrument's B_fb (and hence Q_C) is structurally blind and a
different partition or a canon-level fix would be needed to get a real test out of v0.5.
