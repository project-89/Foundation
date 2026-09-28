# NURSERY_THESIS_QC1_CAPITAL_REPLAY toy Decision — quotient capital Q_C co-moves with learning in the v0.3 replay (T1 6/6, T2 rho 0.70) while canonical full-graph C does not (T1 2/6, rho -0.05); v0.5 replay is an exact instrument blind spot (bipartite quotient forces B_fb=0), uninformative either way; instrument evidence accepted at claim ceiling, no rung, no LMHYP-0031 update

Accept as correct, reproducible instrument evidence — creditless beyond the frozen claim ceiling — the
registered run of Work `lmw2-7429dc4bee7dd3ed4e0ea951bc81c4ef` (display `NURSERY_THESIS_QC1_CAPITAL_REPLAY`),
binding WorkSpec `d40abaae0537562efd61b8cee52cb56b7cec8352d999989afe8169ce724ec452` (command
`RUN_NURSERY_THESIS_QC1_CAPITAL_REPLAY`, primary hypothesis LMHYP-0031, relation `instrument`; claim ceiling
`nursery-thesis-qc1-capital-replay` / max_rung 0: "Instrument evidence only: whether one declared capital
readout co-moves with learning in two registered toy runs; no causal, capability, growth, substrate, or
physical-law claim, and no test of LMHYP-0031's capacity statement"), Candidate
`b9c5377c8113724c643662de8f6b8d2a3ab964709e57da54df2283bc0ad0f93a` (`work_spec_sha256` matches the
WorkSpec's own `object_sha256`; `clean_main_seal.is_clean: true`; exactly six added files —
`analysis.json`, `replay_v03.json`/`.log`, `replay_v05.json`/`.log`, the operational receipt — independently
re-hashed against the live worktree and matching `content_inventory` exactly, byte counts included), and
PASS software Review `98ca1ad545c8f71318200775a57514460c7a53e9345f9a0f109b09929cbdcdae`
(`target_sha256` matches the Candidate's `object_sha256`, `work_spec_sha256` matches the WorkSpec's; 8/8
attacks resisted, two — `V05_QUOTIENT_TOPOLOGY_BLIND_SPOT`, `DRY_RUN_SELF_REPORT_UNVERIFIABLE` — yielding
**P3** punches only, no P1, no P2). Disposition: **complete**. This toy Decision changes no hypothesis
state and grants no rung, capability, growth, substrate, causal, or physical-law credit; it only accepts the
run as a valid, reproducible instrument-evidence record at the stated ceiling.

## Independently verified

I recomputed the facts below directly from the committed `analysis.json`, the vendored canon Lean files, and
the freeze/candidate commit chain, not from the Review's prose: custody binds end-to-end (work_spec ↔
candidate ↔ review digests all cross-match; all three JSON object files' declared `object_sha256` matches
their own filename, independently confirmed); every one of the six `content_inventory` entries' sha256 and
byte count matches `hashlib.sha256`/`os.path.getsize` on the live worktree file exactly; the freeze→candidate
commit chain (`5d9ee625` 16:41:10 → merge `7c6a3fd2` 16:47:40 → register `7f4f4d2b` 16:49:06 → settle
`4321d8d3` 16:49:46 → candidate `25b267fb` 17:53:22) is confirmed present in `git log` in exactly that order
and with exactly those timestamps; `25b267fb^` resolves to `4321d8d3`, matching the candidate's
`clean_main_seal.candidate_parent_commit`/`main_commit`; `git diff 7c6a3fd2..25b267fb` on the five source
files (`PREREG.md`, `quotient_capital.py`, `analyze.py`, `replay_v03.py`, `replay_v05.py`) is independently
confirmed empty (0 lines) — no post-hoc tuning between freeze and run; the operational receipt's
`authority_commit` (`4321d8d3`), `exit_code: 0`, `passed: true`, and `wall_seconds: 2610.1` (v0.5) /
`1034.0` (v0.3, summed from `replay_v03.log`) match the receipt and are consistent with the candidate commit
63.6 minutes after settle; role separation holds (author `codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, software reviewer `fresh-lm-core-software-referee`, this Decision's actor
`fresh-lm-core-evidence-adjudicator` as decision_maker — all four distinct, satisfying every
`required_separations` pair in the WorkSpec).

**Primary panel (`Q_C`), independently re-read from `analysis.json`, zero mismatches against the Review's
numbers:**

| version | T1 units passed | T1 pass | T2 n | T2 rho_s | T2 p (one-sided) | T2 pass | token contribution |
|---|---|---|---|---|---|---|---|
| v0.3 (6 bodies × 3 roles × 5 seeds = 90 jobs) | 6/6 (5/5 seeds each) | **true** | 90 | 0.7011 | 9.999e-05 | **true** | both pass |
| v0.5 checkpoint (v05-seg-crm + gaussian-twin × 3 roles + 2 native controls = 40 jobs) | 0/1 learning unit (`v05-seg-crm`, dC≡0 all 5 seeds; `gaussian-twin` correctly excluded, native mean dA=0.0042<0.10 threshold) | **false** | 40 | 0.0 | 1.0 | **false** | both fail |

`fidelity_all` is `true` for both versions (90/90, 40/40 jobs) in `analysis.json`, independently read.
Token = `QC1_PARTIAL`, the mechanical, non-discretionary consequence of `any(passes)=true` (v0.3) and
`all(passes)=false` (v0.5) under the frozen rule in `analyze.py`/`PREREG.md`.

**Canon-object fidelity, checked directly against the Lean sources in this worktree (not merely the
Review's prose):** `Foundation/Rung0_Substrate/WeightedDirectedQuotient.lean:89-92` defines
`clusterPhasor parentOf mass phase i = Σ_{a: parentOf a = i} mass_a · exp(i·phase_a)`, matching
`quotient_capital.py::quotient_state`'s `Z = Σ m[b]·exp(iθ[b])` exactly. `KuramotoTopologyTransport.lean:77-79`
defines `pushforwardCoupling parentOf childK i j = Σ_{a:parentOf a=i} Σ_{b:parentOf b=j} childK a b`, matching
`quotient_coupling`'s block-sum exactly. `OscillatoryCoherenceCapitalGrowth.lean:44-46` defines
`energyReserveAlignment ceiling K phase = ceiling − kuramotoEnergy K phase`; `quotient_capital.py`'s
`energy_alignment` (`I_E = −H/H_max`) is disclosed in its own docstring as a normalized composite, not a
literal instantiation of the abstract Lean `ceiling` term — correctly not overclaimed. `npd.rs` itself is not
vendored in this worktree (it lives in a separate `lattice_engine` repository outside this Foundation
checkout, so I could not re-read it line-for-line as the Review states it did); as an independent
corroboration from a different angle, `experiments/ep_kuramoto/deep_substrate.py` (pre-existing, unrelated
prior work in this same repo) independently cites and describes the identical rule at the identical location —
`"measure_npd_spec_v3 (npd.rs:221) uses an eigengap heuristic with an ABSOLUTE (min_factor*median) and
RELATIVE (top_frac*max) test"` and `"NPD_CLAMP = 5  # npd.rs:244 .min(5) clamp"` — which matches
`quotient_capital.py::laplacian_spectrum`'s dual-threshold gap rule (`min_factor=10.0`, `top_frac=0.3`) and
its disclosed use of the **uncapped** variant verbatim. This is consistent, cross-referenced attestation of
the cited object from independent, previously-committed code, not proof from the primary source file itself;
I flag this as a residual (mild) trust dependency on the Review's own direct read of `npd.rs`, not a finding
against it.

## What carries the v0.3 pass and what does not (secondary panel, independently re-read)

| quantity | T1 units passed | T2 rho_s | reads as |
|---|---|---|---|
| `Q_rho` | 6/6 | 0.8143 | passes, above Q_C's own 0.7011 |
| `Q_K_bar` | 6/6 | 0.4643 | passes |
| `Q_B_fb` | 4/6 | 0.4059 | passes |
| `Q_effective_rank` | 6/6 | 0.5993 | passes |
| `Q_NPD` | 0/6 | 0.0 (identically 0 everywhere) | fails, contributes nothing |
| `Q_I_phase` | 0/6 | −0.3722 (negative) | fails, moves the wrong way |
| `full_C` (canonical, full graph) | 2/6 | −0.0465 | fails; `modular-herm`/`modular-real` native_mean_dC is **negative** (−0.1104/−0.0863) while dA rises — capital falls as accuracy rises, confirming PREREG's own stated prior-run finding |

The `flat-herm`/`flat-real` `Q_C` native_mean_dC values (0.15144427, 0.10841212) are bit-identical to
`full_C`'s same values in `analysis.json` — independently confirmed — as required when the quotient
partition has no hidden blocks (flat bodies), which is the correct identity check that the primary result is
not a trivial artifact of the partition machinery. The extra passes in `Q_C` versus `full_C` (both flat
bodies plus both modular bodies) come from the modular/flat-vs-full contrast — i.e., from the quotient
coupling-structure factors (`Q_rho`, `Q_K_bar`, `Q_B_fb`, `Q_effective_rank`), not from NPD (identically
zero) or phase alignment (negative, working against the composite).

## The v0.5 blind spot (independently verified, not merely diagnosed)

`Q_B_fb` native_mean_dC is exactly `0.0` for both `v05-seg-crm` and `gaussian-twin` in `analysis.json`
(independently re-read), while `full_B_fb` on the same rows is tiny but nonzero (1.69e-6 to 6.03e-4). Since
`rho = N_active·K_bar·B_fb·(1+β·NPD)`, `B_fb≡0 ⟹ Q_rho≡0 ⟹ Q_C≡0` identically — exactly what T1 (0 vs 0, `>`
never true) and T2 (no variance to correlate, rho=0.0) show. Read against `v05/organism.py build_structure`
(as cited by the Review): the declared partition (P/L singletons, H as register blocks) makes the quotient
graph exactly bipartite given this body's P-H/H-L-only wiring, which forces the second-largest-magnitude
random-walk eigenvalue to exactly 1 and `B_fb` to exactly 0 — a structural property of the partition-on-this-
topology, not a bug, and not evidence against the thesis. v0.5's T1/T2 failure carries no information either
way, and no secondary quantity tracked learning there either (`Q_B_fb` is the only secondary channel with any
signal, and it is the one that is identically nulled).

## The two P3 punches — how each is handled

1. **`V05_QUOTIENT_TOPOLOGY_BLIND_SPOT`.** Independently confirmed above from the raw `analysis.json` rows
   and the structural argument. Non-blocking: it narrows nothing already stated (PREREG.md already frames
   v0.5 as description-only alongside the primary token), but it is recorded as a condition on any future use
   of this instrument: any body whose declared partition blocks fall entirely on one side of a graph
   bipartition will hit the same `B_fb≡0` blind spot, structurally independent of whether the thesis is true
   there. A different partition or a canon-level fix to `B_fb`'s bipartite degeneracy is needed before v0.5-
   shaped topologies can produce an informative QC-1 reading.
2. **`DRY_RUN_SELF_REPORT_UNVERIFIABLE`.** The claim that dry-run QC-1 values were inspected only for
   fidelity and then deleted before freezing is asserted in the `7c6a3fd2` merge commit message only; it is
   consistent with the confirmed commit timeline but is, by design (the values are gone), not independently
   verifiable from the repository. Handled as a disclosed residual trust dependency, not a finding of
   wrongdoing — the same category of caveat as this Decision's own `npd.rs` corroboration-not-direct-read
   above.

Neither punch, singly or jointly, blocks acceptance or narrows the claim ceiling.

## What this Decision establishes / does not

**Establishes:** the registered command ran exactly as specified under the pinned environment and produced
the committed artifacts reproducibly (custody chain, hashes, and commit ordering independently re-verified
end-to-end); replay fidelity holds for all 130 replayed jobs; the `QC1_PARTIAL` token is the arithmetically
correct, mechanical output of the frozen T1/T2/token rule given the replayed data (independently re-derived
from the raw `analysis.json` rows); in the v0.3 replay, the quotient capital `Q_C` co-moves with learning
(T1 6/6, T2 rho 0.7011) while the canonical full-graph capital does not (T1 2/6, T2 rho −0.0465, negative in
both modular bodies); this v0.3 pass is carried by coupling-structure secondary factors (`Q_rho`, `Q_K_bar`,
`Q_B_fb`, `Q_effective_rank`), not by NPD (identically zero throughout) or phase alignment (negative
correlation); the v0.5 checkpoint replay's null result is a verified, exact instrument blind spot
(bipartite quotient ⇒ `B_fb≡0` ⇒ `Q_C≡0`), not informative evidence against the thesis in either direction;
the builder's stated prior (PREREG.md: expected `Q_C` to fail T1 in modular bodies; expected `I_E`/`C_EQ` to
separate native from shuffled better than the raw composite) was wrong on both counts, and the document
records this without post-hoc revision (confirmed: zero-line diff between freeze and candidate on all five
source files); and the claim as stated (instrument evidence only, max_rung 0) is fully supported by, and not
exceeded anywhere in, the accompanying documentation.

**Does not establish:** any causal, capability, growth, substrate, or physical-law claim; any test of, or
update to, LMHYP-0031's own capacity statement or `state` field (which remains `open`, unchanged by this
Decision); that capital ascending would produce learning; anything about non-toy or non-replayed settings;
that the reservoir/full-graph comparison generalizes beyond these two registered bodies; or that the v0.5
result says anything at all about the thesis (it is a null instrument, not a null finding).

## Permitted next / not permitted

**Permitted:** citing this Decision as the accepted instrument-evidence record for QC-1 at claim ceiling
`nursery-thesis-qc1-capital-replay` (the v0.3 co-movement finding, the coupling-structure-not-NPD/alignment
attribution, and the v0.5 bipartite blind-spot finding, exactly as bounded here) in future scoping of
LMHYP-0031 or of a successor capital instrument; addressing the `B_fb` bipartite blindness (a different
partition, or a canon-level fix) as a prerequisite before running QC-1-shaped instrumentation against
v0.5-or-later topologies for an informative reading; running a successor instrument or a new registered body
against this same thesis question as its own Candidate with its own software review and, if credit is
sought, its own Decision.

**Not permitted:** no rung is closed or granted for the v0.3 T1/T2 pass or for any secondary quantity's pass;
no capability, growth, substrate, causal, or physical-law claim beyond the ceiling statement; no change to
LMHYP-0031's hypothesis state, claim ceiling, or any scientific/registry credit toward its capacity statement;
the v0.3 pass is not to be cited, on its own, as evidence that capital causes or predicts learning outside
these two replayed toy bodies; the v0.5 null result is not to be cited as evidence against the thesis (it is
an instrument blind spot, already disclosed); "canonical full-graph capital fails while quotient capital
passes" is not to be cited as a substrate or scope-generalizable finding beyond the two replayed bodies; no
rerun, correction, or retry of this Candidate is authorized under this Decision — any successor requires its
own registration and lawful review lineage.
