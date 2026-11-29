# Round-2 sign-off: Module 20, `RingBufferRoPEKVShareLaws.lean` (v2)

**Verdict: UNCONDITIONAL PASS** for the v2 text supplied as SHA-256 `83a7c076fdda7dc43e2c340a4f8ff6e1c6274eb8497374f9f4b524061a0053be`. All 6 Round-1 P1 items and all 7 P2 groups are closed, and I found no new P0 or P1. Axiom basis per the transcript: 5/6 theorems on the triple `[propext, Classical.choice, Quot.sound]`, 1/6 (`sliding_window_eviction_vs_full_prefix_coverage`) on the strict subset `[propext, Quot.sound]`, 0 `sorryAx`.

**Basis.** This session has no shell or file access, so I did not recompute the hash, count the 721 lines, or rerun `lake env lean`. Those facts are yours and the transcript's; the verdict attaches to the pasted text. I also did not have the v1 source, so instead of a diff I re-audited v2 in full. The six transcript names match the v2 declarations, including the renamed Theorem 5a, so the transcript is of v2.

## 1. Round-1 P1 closure

| # | Round-1 item | v2 state | Closed |
|---|---|---|---|
| 1 | Title claimed "KV-sharing equivalence laws" | Retitled as slot-accounting laws; boundary (i) disclaims any cross-layer KV-sharing equivalence | Yes |
| 2 | "Incremental decode equivalence", "latest-write invariant" | Both phrases gone; Part 3 is a "single-readout identity"; boundary (i) lists no buffer state, no write step, no multi-step or multi-layer decode, same `k_raw`/`v_raw`, warm-up slots excluded by typing | Yes |
| 3 | Two moduli in Part 1 | Bridge conjunct (d) added in Lean and used in the proof of (e) | Yes |
| 4 | 5a claimed G2G coverage and an attention consequence | Renamed; prose is index-range only; boundary (iii) says Part 5 has no attention operator; a strict gap conjunct now carries "separation" | Yes |
| 5 | Theorem 6 had no non-identity permutation | Witness moved to `pos = 66`; `Equiv.swap 0 1` instance added; ring readout taken at the non-identity wrap | Yes |
| 6 | Part 4 hypothesis scoping | Header now says "blanket hypotheses", matching the four Lean hypotheses | Yes |

## 2. Round-1 P2 closure

| Group | v2 state |
|---|---|
| 1a | Both `j + W ≤ winPos` and `j + W ≤ pos` are exported; header uses `ringSlot hW pos`. |
| 3a | `scale` appears in header, docstring and node title. |
| 4a | "Convergence" is replaced by "ε-threshold approach from below"; `kvSlots ≤ denseSlots` and `1 ≤ ratio` are exported; `winLen_pred_eq_min` links `min T W` to `winLen`. |
| 5a | Conjunct 1 is listed; conjunct 3 is labelled a specialization of 2. |
| 6 | `denseSlots = 2048, 16384` are now conjuncts; the collision premises are exhibited; 1a(a), 1a(c), 2a(c), 4a(d) are instantiated; "L4" is gone. |
| Boundary (ii) | The positive byte-ratio claim, "T > 96" and "~5e-6" are gone; accuracy is out of scope "at any context length". |
| NodeMeta | `Meta.lean` defines `imports` as external results taken as hypotheses. None of the six theorems has one, so `imports := []` is correct for all six; Lean-internal dependencies do not belong in that field. |

## 3. Hand-check of new and strengthened conjuncts

| Conjunct | True | Non-vacuous | Prose = Lean | Check |
|---|---|---|---|---|
| 1a(d) bridge | Yes | Yes | Yes | In warm-up `winStart = 0` and `winPos = k < pos + 1 ≤ W`, so both mods are the identity. At full window `winLen = W`. |
| 1a(e) both bounds | Yes | Yes, `j = 3` | Yes | The bridge gives `j % W = winPos % W`; with `j < winPos` the gap is a positive multiple of `W`. Then `winPos ≤ pos`. |
| 4a(a) `kvSlots ≤ denseSlots` | Yes | Yes | Yes | `L_loc·W + G·T ≤ (L_loc + G)·T ≤ L·T`. `hsum` is now load-bearing. |
| 4a(b) `1 ≤ ratio` | Yes | Yes | Yes | Follows from (a) and `kvSlots > 0`. It is tight at `W = T`, `L = L_loc + G`, and the prose says `≤`. |
| `winLen_pred_eq_min` | Yes | Yes | Yes | `min (T − 1 + 1) W = min T W`. The hypothesis `1 ≤ T` is needed, since `T = 0` gives `min 1 W ≠ 0`. |
| 5a(a) `winLen < pos + 1` | Yes | Yes | Yes | `winLen = W ≤ pos`. |

It follows that no Lean statement is vacuous or false. `winLen_pred_eq_min` is a lemma, not a node; its axioms are covered transitively by Theorem 6's line.

**Theorem 6 at `W = 32, pos = 66`:**
- **Ring wrap:** `winLen = 32`, `winStart = 35`, window 35..66. Slot of `k = 0` is `35 % 32 = 3`; slot of `k = 29` is `64 % 32 = 0`. The map is a cyclic shift by 3, so it is not the identity.
- **Coverage and collision:** `j = 64` is covered uniquely by `k = 29`. For `j = 3`: `3 < 35`, `3 % 32 = 3`, `35 ≤ 35`, `35 ≤ 66`.
- **Permutation:** `Equiv.swap (0 : Fin 4) 1 0 = 1`, and the invariance holds for all `s, v`. This is a genuine instance of 3a(b).
- **Ring readout:** an exact specialization of 3a(c) at `P = D = 2`, `scale = 1/2`, on the same non-identity `ringSlot`.
- **Counts and ratios:** 640, 4224, 2048, 16384; `2048/640 = 16/5`; `16384/4224 = 128/33`; `387·33 = 12771 < 12800`; `128 < 132`; `528 < 640`.
- **`ε = 1/10`:** `39/10 < 8T/(128 + 2T)` holds exactly when `T > 2496`. The conjunct is true, and not trivially so, since it fails at `T = 2048`.
- **Coverage of conjuncts:** every conjunct of 1a–5a has an instance, and the conjunct order matches the proof term in all five blocks.

## 4. Non-blocking observations

None of these affects the verdict.

- The file name and namespace still contain `KVShare`. It is an identifier, and boundary (i) disclaims the content.
- 5a(d) is still true by the definition of `Fin`. The prose now describes it as exactly that.
- 5a(b) and 5a(c) share the `j = 0` witness in Theorem 6. The boundary case `j = 34` (lag exactly `W`) would be sharper.
- `T₀` in the `ε = 1/10` witness is existential. The smallest valid value is 2497.
- Theorem 6 exercises only the full-window branch. The warm-up branch of the bridge is proven but not instantiated, and the text does not claim it is.
- `Meta.lean` says `gen_views` scans for `NodeMeta` constants. I could not check that this module is imported by the root it scans, so "registered" rests on that.
