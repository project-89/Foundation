# EP runtime bridge fresh referee V2 — 2026-07-11

**Scientific candidate:** `48f0fe1acffde5b2bf38f801f2f5c890bf49cd6b`

**Author handoff tip:** `23eebac288c0df5c676ae1283b1317078f9382ea`

**Receipt-repair base:** `548159afe02e2274a863d50644c4ddab0cfbe7f0`

**Verdict:** **PASS**, narrowly for the first conditional formal contract

**Review kind:** design

**Independence:** fresh-context same-model procedural separation; not independent
Rust translation validation, empirical replication, or a security audit.

## Why V2 exists: control-integrity failure and repair

The first scientific review was recorded in append-only event
`20260711T151310Z-FND-LEAN-MIND-BRIDGES-referee-180dd3ac6528`. At the instant the
event was created, its report bytes had SHA-256
`63943c0af293d656316424b6309519e12a754afcd0fe7e6fcd146c0a29d65479`.

I then violated the receipt discipline. `git diff --check` objected to four Markdown
hard-line-breaks implemented as trailing spaces. Instead of treating the report as
immutable after receipt creation, I reformatted those four lines before committing.
The committed file therefore had SHA-256
`9dbfa39e0780e071addf67276edea1de3b68b97932408f6d864d9fe644f001f1`, while the
append-only event still and correctly named `63943c0a...`. Both local and integration
strict checks rejected the mismatch.

No event has been edited, deleted, or renamed. The repair is append-only:

1. restore `docs/EP_RUNTIME_BRIDGE_REFEREE_2026-07-11.md` to the exact retained
   pre-event bytes and verify SHA-256 `63943c0a...`;
2. preserve the fuller authoritative review in this new V2 path;
3. commit both report files before creating a new referee session or receipt;
4. record a fresh review event against this already-immutable V2 file;
5. run `foundationctl check --strict`, then hand off and commit only the new events.

The procedural rule is now explicit: **finalize and commit a referee report before
`record-referee`; never edit a report after its receipt exists.** A formatting cleanup
is a byte mutation and therefore a scientific-record mutation, however harmless its
rendered appearance.

The receipt failure did not change the candidate, the mathematical analysis, or the
verdict. It did invalidate the first committed receipt/report pair until the exact
original bytes were restored. This V2 review is the latest applicable review and is
the authoritative account of both the science and the repair.

## Decision

The candidate is fit to integrate as a small conditional kernel contract. It does
not establish Rust conformance, finite-depth EP parity, certified settling, or a
working learning system. That negative scope is present in theorem comments,
`NodeMeta` titles, and the companion document, and it is load-bearing to this PASS.

The strongest object-identity trap is handled correctly. Foundation's existing
`kuramotoEnergy` double-sums ordered pairs without a factor of one half, while the
runtime probe uses one neighbor sum per site. The candidate defines a distinct
dynamics normalization `K_Lean = K_runtime / 2` and proves, under exact reciprocity,
that the dense real runtime neighbor sum equals the negative Foundation gradient
coordinate. It does not pass the value-preserving primitive coupling directly into
`kuramotoEnergy` and silently accept the factor-of-two error.

The finite-time EP result is also honestly narrow. It decomposes the observed
centered contrast into a nominated exact gradient, a finite-nudge error, and a
finite-settle error. Its only quantitative result is the elementary bound

```text
abs(settle error) <= (eps_minus + eps_plus) / (2 * nudge)
```

under explicit per-sign observable tolerances and `nudge > 0`. It does not identify
the nominated gradient with `finiteTempEP`, prove a zero-temperature envelope
theorem, bound the finite-nudge remainder, certify a basin, or prove that Rust
settled.

Finally, the scheduler declarations are correctly presented as a desired typed
specification. They construct measurement states with declared parameter blocks
frozen and directed/K-succ actuation off, followed by an update state in which only
`energyFast` is trainable. They are not represented as a trace simulation or a Rust
transition theorem.

## Adversarial checklist

| Question | Adjudication |
|---|---|
| Exact source identity | **PASS for disclosure only.** The document names modifying commit `902f837`, committed `parallel.rs` blob `ac62d4f3`, committed `fields.rs` blob `514a5eed`, and distinct dirty working blobs as non-evidence. An executable source import/adapter is still absent. |
| Primitive object identity | **PASS.** Phase, unit amplitude, raw non-negative coupling, reciprocity, and half-scaled dynamics coupling are distinct objects with explicit premises. |
| Rust correspondence | **OPEN, not smuggled.** Sparse CSR assembly, reverse-edge totality, active ranges, double-buffer choice, `f32`, accumulation order, and timestep execution are adapter obligations. |
| Theorem strength | **PASS.** The new nodes do not upgrade a finite Gibbs derivative into deterministic finite-depth engine EP. |
| Settle exits | **PASS for honesty.** Tolerance, 200-step plateau, and maximum iteration are named; no node treats the latter two as equilibrium receipts. |
| Grounded curvature / `N*` | **PASS for refusal.** The full-Fiedler-versus-grounded-Hessian mismatch is exposed with a valid three-node counterexample; no false `N*` theorem is added. |
| Scheduler | **PASS as specification only.** No claim of actual ordering, isolation, or write-set conformance is made. |
| NodeMeta | **PASS.** Runtime-sounding titles carry `CONDITIONAL`, `CONTRACT`, or explicit open-conformance language. |
| Kernel elaboration | **PASS.** `lake env lean Foundation/Rung0_Substrate/EngineRuntimeBridge.lean` exited zero on the reviewed source. |

## Concrete open findings

These findings are not misrepresented by the candidate and therefore do not overturn
the narrow PASS. They are hard boundaries for every downstream claim.

1. **The scheduler theorem is definitional, not temporal.**
   `epMeasurementState_safe` proves fields of a canonical value returned by
   `epMeasurementState`. It proves no transition invariant, ordering relation, or
   trace simulation. A concrete adapter must represent free, plus, minus, gate, and
   update transitions and prove writer exclusion across them.

2. **Frozen is not inactive.** `naturalFrequency` is declared frozen, but the
   scheduler has no activity propositions for omega, noise, gauge, `alpha_inter`,
   replay, listen, or question drive. A frozen nonzero field is not the same as a
   field absent from probe drift. The current node cannot be cited as proving these
   runtime channels are off.

3. **Positive nudge is not part of the contrast type.** The decomposition accepts
   any real nudge. At zero, Lean's total division leaves a true tautological identity
   but not a centered estimator. The quantitative bound correctly assumes positivity;
   the eventual measurement receipt must make finite positive beta a well-formedness
   condition.

4. **The runtime update is projected and guarded.** `apply_dk_fast` clamps each
   half-edge and silently skips nonfinite deltas. The fused subsequent writer schedule
   is not represented. This is not an unconstrained real gradient step, and no new
   theorem says it is.

5. **Release reciprocity remains open.** The field-reciprocity check is a
   `debug_assert`, while missing reverse edges are skipped. Exact reciprocal total
   matrices in Lean do not prove reverse-edge existence or equality in release Rust.

6. **The source receipt remains prose.** Exact commit/blob disclosure is appropriate
   for this first contract but is not a content-addressed Foundation source snapshot,
   executable decoder, or simulation proof.

7. **Generated registry integration is pending.** The author did not refresh
   `generated/registry.yaml`; the strict program check still sees the pre-integration
   173-node registry. The integrator must regenerate it and run full
   `bash ci/check.sh`. This report does not treat deterministic generation as Rust
   conformance evidence.

## FATAL boundary for reuse

This PASS does not license any statement that:

- committed or dirty Rust refines `EngineEnergySnapshot` or `EPSchedulerState`;
- `finiteTempEP` is the exact finite-depth deterministic engine update;
- plateau or maximum-iteration exit certifies equilibrium;
- the current full-graph Fiedler value equals the grounded free-Hessian minimum
  eigenvalue;
- current `N*` is a certified or enforced settle depth;
- field reciprocity, reverse-edge pairing, finite positive configuration, or
  projected-update semantics hold in release Rust; or
- these nodes establish learning efficacy, temporal credit, language, or continual
  intelligence.

Any such promotion requires a fresh immutable candidate, a machine-bound source
receipt, and a new referee.

## Validation and final scope

The scientific source remained unchanged from candidate `48f0fe1` through author
handoff `23eebac` and the first referee commit. The following checks support the
narrow verdict:

- `git diff --check 411f45e..48f0fe1` — PASS.
- `lake env lean Foundation/Rung0_Substrate/EngineRuntimeBridge.lean` — PASS.
- `./foundationctl check --strict` on the pre-repair tree correctly failed on the
  report receipt mismatch, demonstrating that the control plane detected this
  referee's procedural error.
- The restored V1 file has been independently hashed to the exact event-bound
  SHA-256 `63943c0a...` before this V2 receipt is created.

The candidate may integrate only as the conditional contract described above.
Registry refresh and full CI are integration gates. Concrete Rust translation
validation, finite-depth EP certification, and scheduler refinement remain separate
open work.
