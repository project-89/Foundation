# Module 15 v3: Round-3 Final Verification

**Verdict: UNCONDITIONAL PASS (0 P0, 0 P1).** P1-F is closed. N-2 to N-5 are closed. N-1, P2-6 and P2-9 are fixed in every place R2 named, but a wording residual of each remains elsewhere. I found three things worth a text edit (all P2) and one open P2 carried over from R2. None of them blocks the pass.

**What I worked from.** I used the pasted v3 source, the registry diff and your receipts. This session has no Lean toolchain, shell or file access. So I did not re-run `lake build` or `git diff`, and I did not check bit-for-bit that the proofs are unchanged; I took that from the receipts. Some partial checks are consistent with it:
- The theorem statements I re-read match my R2 notes on them.
- Every projection index in the witness still points at the right conjunct: `hproj.2⁷.1`, `he2.2⁷.1`, `he2.2⁸.1`, `hweld.2.2.1`, `hweld.2⁴.1`, `hfb.2⁶`, `hw.2⁸.1`, `hobs.2.2.1` and `hobs.2⁴.1`.

---

## 1. P1-F is CLOSED

- **HB (vii)** now contains only (a) and (b), and both are exactly the conclusions of `contractive_horizon_collapse_and_unit_sphere_no_go`. The "requires a subspace-split contraction" sentence is gone. Nothing under the "(proved in …)" label goes beyond the kernel.
- **The escape statement** moved to the new **HB (x)**. That item has no "(proved in …)" label, says "no necessity is claimed or proved", points to the witness, states the Q = 0 reduction, and admits that other mechanisms exist.
- **Wider search.** I searched the header, all docstrings and all 16 titles for "requires", "necessary", "must", "only way" and similar wording. Nothing about necessity remains. The one "ONLY" left is the spine-contact scope sentence, and the gate backs that.
- **1e title, docstring and header** now say "admits non-collapsing chains … (witnessed)". That is an existence claim, and the S² witness backs it.

## 2. N-1 to N-5, P2-6 and P2-9

| Item | What v3 changed | Status |
|---|---|---|
| **N-1** | The 1d title, HB (vii) and header 1d now all say "nonempty Rel, C" for (a) and "nonempty Rel, \|C\| ≥ 2" for (b). | **Closed where flagged.** One more occurrence remains → N-1′ (§3) |
| **N-2** | The 1e title, docstring and header now say "admits … when S ≠ 0 carries exact transport, witnessed; Q = 0 recovers 1c (inherits 1d)". I re-checked the reduction at Q = 0: `hS_lip` becomes 0 ≤ 0, `h1S` becomes 0 ≤ ε_S, `hN_lip` becomes `hLip` (since (1−0)·v = v), and `h1N` becomes `h1`. | **Closed** |
| **N-3** | "(instantiates all headline mechanisms)" is removed. The target is disclosed as `step_c := fun _ _ => 0` in the docstring and title. The target 0 follows by definition from that let-binding in the statement, so the remaining `--` comment "contraction to fixed concept 0" is accurate. | **Closed (by disclosure)** |
| **N-4** | "Unique within the ε/(1−κ)-ball" now appears in the header, the 1d docstring, the title and HB (vii). No "UNIQUE fixed concept" is left. | **Closed** |
| **N-5** | The docstring and header now say "internal separation δ = 6/5", and the title says "exported margin ≥ 28/65". | **Closed** |
| **P2-6** | The title, header and HB (ix) now say "sufficient band". The 2d docstring (ii) still says "positive-alignment debiasing band". | **Partly closed** → see §3 |
| **P2-9** | "E2" is gone from the witness title. Being `.rooted` on one conjunct is accepted by design. "E2 bias reversal" survives only in a `--` comment inside the statement, which is cosmetic and covered by HB (i). | **Closed** |

**On P2-6, a note in your favour.** By hand, ⟨z_deb, c₁⟩ > 0 holds exactly when γ < 61/85, and correct classification holds exactly when γ > 7/15. g_deb is never zero, because g₀ = 0 only at γ = 61/85 and g₁ = 0 only at γ = 3/5. So (7/15, 61/85) is *exactly* the set of γ where both conditions hold. Calling it "sufficient" undersells it, which is the safe direction: the converse is true but not exported.

## 3. Remaining findings (all P2, none blocking)

### N-1′: the 1c docstring still drops nonempty Rel

The structural caveat in the docstring of `contractive_multihop_uniform_horizon` says:

> "…and on unit-sphere embeddings with `|C| ≥ 2` they are inconsistent."

**Why it is false as written.** R2's counterexample still applies. Take Rel = ∅, z = ±e₁, κ = ε = 0 and δ = 2. Then `hLip` and `h1` hold vacuously, `hsep` and `hhor` hold, and the hypotheses are consistent.

This is the same severity as R2's N-1, and I missed this occurrence in R2.

**Fix:** "on unit-sphere embeddings with nonempty `Rel` and `|C| ≥ 2`".

### N-6: HB (x) can be read as "Q ≠ 0 suffices to escape"

The heading "Sufficiency only (not necessity)" together with "escaping … is *achieved* … by a subspace-split contraction (ε_S = 0, Q ≠ 0 …)" invites a universal reading: any split with ε_S = 0 and Q ≠ 0 escapes the collapse. No theorem says that, and it is false.

**Counterexample.** I checked this by hand; it is not kernel-checked. It is your own Part 1(a) data with an inert signal axis added:
- **Data:** n = 2, Q = diag(1,0), P = diag(1, ¼), z 0 = (0,0), z 1 = (0,10), `step := fun _ _ => 0`, κ = ¼, ε_S = 0, ε_N = 5/2, δ = 10.
- **The projector:** Qᵀ = Q, Q² = Q, and PQ = QP.
- **Signal side:** ‖PQv‖ = ‖Qv‖, so P is an isometry on S. Q(Pz c − z 0) = 0, because every embedding has first coordinate 0.
- **Nuisance side:** ‖P(1−Q)v‖ = ¼‖(1−Q)v‖, and the nuisance error is ≤ 5/2.
- **Separation and horizon:** separation is 10 ≥ δ, and 10/3 < 5.
- **Result:** every chain of depth ≥ 1 collapses onto concept 0.

The phrase "carrying exact signal transport" has no formal meaning in the module. A reader cannot tell which extra condition would rule this case out.

**Why only P2.**
- The existential reading ("this mechanism achieves escape, as witnessed") is the natural one, and the kernel backs it.
- There is no "(proved in …)" label.
- It is the same kind of issue as R2's N-2, which was P2.
- The wording is close to the replacement I suggested in R2, so the flaw is partly mine.

**Suggested replacement:**

> **(x) Existence only (no necessity and no general sufficiency) for escaping the collapse:** `module15_nonvacuity_witness` exhibits one bounded, unit-sphere, non-collapsing (period-4) instance of `subspace_split_contractive_multihop_bound` with `ε_S = 0`, `Q ≠ 0`. The theorem itself proves uniform-depth retrieval, not non-collapse. At `Q = 0` it reduces to `contractive_multihop_uniform_horizon` and inherits the collapse in `contractive_horizon_collapse_and_unit_sphere_no_go`. `Q ≠ 0` alone does not prevent collapse, e.g. when every `Q *ᵥ z c = 0`. Other non-collapsing mechanisms exist outside this module's certificates, e.g. an exact isometry with periodic per-hop offsets.

### P2-6 residual and P2-8

- **P2-6 residual:** in the 2d docstring, change "positive-alignment debiasing band" to "sufficient band".
- **P2-8 (open, unchanged, and not in v3's scope):** #12 still exports two orientations that are equivalent under a sign flip. The off-diagonal-strict orientation follows in one line from the exported `hscore`.

### Cosmetic (not counted)

- `[Nonempty Rel]` in the header and HB (vii) uses instance-argument brackets, but the kernel takes explicit `Nonempty Rel →` premises.
- The labels "1c" and "Theorem 4b(a)" inside registry titles can't be resolved from the registry alone; using declaration names would fix that.
- One `--` comment in the witness statement still says "E2".

## 4. Registry parity

- **Node count.** There are 16 additions, and `node_count` goes from 2192 to 2208, matching `gen_views` (2208).
- **Titles.** I read all 16 registry titles against the in-file `NodeMeta` titles, character by character, and all 16 match. That includes the revised 1d, 1e, 2d and witness strings, which shows `gen_views` ran after the text edits. No title contains `"` or `\`.
- **Root flags.** The weld and the witness are `rooted`; the other 14 are `mathematics`. This matches the `NodeMeta` definitions.
- **Other fields.** Every node has `imports: []`, `kind: proven`, `sorry: false` and `[propext, Classical.choice, Quot.sound]`, which agrees with the 16 `#print axioms` receipts.
- **Sort order.** It is unchanged from R2 (same 16 declarations); for example 'F' < '_' in `nematicInsertField` vs `nematicInsert_…`, and `LivingMind…` < `LongContextRoute`.

Reading by eye cannot catch lookalike code points, such as U+2212 versus `-`. For a byte-level guarantee, run this from `foundation-lean-unified`:

```python
import re, pathlib
lean = pathlib.Path("Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean").read_text(encoding="utf-8")
reg  = pathlib.Path("generated/registry.yaml").read_text(encoding="utf-8")
ns = "Foundation.Rung0.LivingMindZMathBridge."
src = {d: (r, t) for d, r, t in re.findall(
    r'decl := ``(\w+),.*?root := \.(\w+),.*?title := "([^"]*)"', lean, re.S)}
yml = {}
for b in reg.split("\n  - decl: "):
    if b.startswith(ns):
        d = b.split("\n", 1)[0][len(ns):]
        yml[d] = (re.search(r'^    root: (\w+)$', b, re.M).group(1),
                  re.search(r'^    title: "(.*)"$', b, re.M).group(1))
print(len(src), len(yml), src.keys() == yml.keys())
print([d for d in src if src[d] != yml.get(d)] or "all 16 byte-identical")
```

## 5. Final verdict

**UNCONDITIONAL PASS (0 P0, 0 P1).**

I suggest three optional one-line text edits before you freeze it: N-1′, N-6 and the P2-6 docstring residual. They are comment-only, so a rebuild plus `gen_views` would not reopen the audit.

I couldn't save this report as `OPUS_REVIEW_MODULE15_R3_…md` because this session has no file tools.
