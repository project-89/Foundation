# PLM Contrast Convergence V1 Generation-1 Software Review — PASS

Verdict: `PASS`  
Review kind: `software`  
Work: `lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b`  
WorkSpec: `ac3ae6d835363e323a3b9603a255b7e187d533616420722f9b2419fcd0de3d96` (generation 1)  
Candidate: `95e2e44e20a98f52dd892d31de1f87ae15539771dd5d79d46f75762f0660038a`  
Reviewer: `fresh-plm-contrast-g1-software-referee`  
Session: `20260826T020313Z-fresh-plm-contrast-g1-software-referee-95e2e44e`

## Boundary

This was a fresh, static, FATAL-capable review from clean canonical main commit
`17bf6f62de9379d171f6720036e60fa16b16481c`, tree
`1db9604e57d1c3f97bea66da26a2086282c1e47b`. I did not execute the registered
command, `run.py`, either real diagnostic seed, real diagnostic dynamics, a
result-generation path, full CI, or a global validator. I did not regenerate or
rewrite the sealed result. I inspected the already-produced focused and wrapper
receipts, Git objects, source transition, and sealed result bytes. The later
object check is limited to this Review object.

## Exact custody

- The WorkSpec canonical digest recomputes exactly. Its unique introduction is
  `45787be5fc93b55b2a63e5fe53636a38d2412500`, a direct child of bound
  prepublication commit `6eaa39a3ac8ee1bd8905a3c773e3d7ab08dcd616` / tree
  `82edb5cd3611e9f0bd1c1f2e18d3591606d8b456`. It names generation 0 WorkSpec
  `7c1bf5ba818fa82e5744080ba148c6bc5f7c3d5a8976f385ac9ec2d0e808d217`
  as predecessor and corrected Decision
  `624a0e63e22ec746971ff8bdca1379f1a54f2f4a907559e909e4a79bca20a85b`
  as its authorizer. That Decision canonical digest recomputes, binds the sole
  generation-0 FATAL Review `65cc7a53ea643ab779f19e8ba11fdf97a87fa46d901e52327cff42cacd4a04ae`,
  and authorizes only successor generation 1.
- The Candidate canonical digest recomputes exactly. Its unique introduction is
  `8baf1a9b649de473945f76f6c9a6171d93866e93`, a direct child of Candidate /
  prepublication commit `21698bff0a4c605b1cd8a0ea5074e75a0fa3b72f` / tree
  `d29ece4302b7c240a6e9e99f31c3e584521ce259`. The clean authority parent is
  `f9df96aefe2b4a2354c65f51019aa4d4a8d992f1` / tree
  `f372a472435bd9a712053dceb16ed3520b3dea98`; its only Candidate change is the
  one tracked focused-receipt file. Git mode, blob, bytes, SHA-256, changed path,
  producer, generation, and WorkSpec binding all agree with the Candidate.
- The tracked receipt is exactly 3,225 bytes at SHA-256
  `9e80a6aa2e2868e0760067172591f3f74870ba49ff168a285872279d290919b8`.
  Its exact argv, command, environment, authority, producer, exit 0, stdout
  (`711433b9...`, 149 bytes), and stderr (`74c76037...`, 116 bytes) match the
  Candidate and WorkSpec.
- The separate research wrapper receipt is 5,786 bytes at raw SHA-256
  `b3105e40b2f8e73568d0e3a7581f0ef0f3ef10c1ab4eec73ec3682ab0ca609c8`;
  its canonical self-digest recomputes as
  `3d4217077866b363170a90c4edb58206302c1255b978e77352f10b19d15cfbdb`.
  It independently binds the same argv, environment, authority commit/tree,
  actor/session, stdout/stderr, exit 0, 65.642-second duration, Candidate commit,
  tree, object digest, and publication commit. The wrapper identity is not
  confused with the tracked focused-receipt file identity.

## Source, result, and no-rerun semantics

- Historical generation-0 Candidate
  `134b6a8647a3480a1ee4884eafb5e3a462e9705e7c6fe98f63cb1a528f28ff99`
  is stable JSON at raw SHA-256 `b035f649...`; its canonical object digest
  recomputes. Each of its seven source-inventory rows independently matches the
  mode, byte count, Git blob, and SHA-256 at Candidate commit `888f83d3...`, and
  those seven hashes exactly equal the sealed result's source-custody map.
- From that historical Candidate through the generation-1 authority, the only
  changed package sources are `source_contract_check.py` at SHA-256
  `94790dca...` and `tests/test_contrast_convergence.py` at SHA-256
  `a87ca26d...`. The other five source files remain byte-identical. The repair
  binds the exact historical Candidate path and identity, binds the canonical
  result path and digest, permits exactly that one result in the package census,
  and rejects any source transition other than those two repaired files.
- `diagnostic_summary.json` is stable finite JSON, 183,070 bytes, SHA-256
  `21f5419ef6d1baf261a4e2b180bb234fb9680a4c83d571f0b998a3a9d422b611`,
  Git blob `d4f5bc5b08f1cac1a15175d55539524429b08cbc`. The identical blob is present at
  the generation-0 Candidate, generation-1 authority, Candidate, publication,
  and reviewed main commits. It remains credit-false with terminal token
  `MULTIROLE_SAMPLING_VARIANCE`; no forbidden bulk payload is present.
- The exact command never calls `run.py`'s guarded `main()` or `run_diagnostic()`.
  The result checker parses and recomputes invariants from the existing result.
  The focused test file contains 17 tests and only synthetic seed `990002`; the
  real diagnostic seeds `2026082523` and `2026082524` are absent from that test
  file. Its miniature dynamics exercise is synthetic coverage, not a real-seed
  rerun. The preserved stdout/stderr prove the 17 tests and existing-result
  validation passed without producing a new result.

## Attacks

| Attack | Outcome |
|---|---|
| WorkSpec/Candidate digest, target, generation, or introduction substitution | resisted |
| Tracked focused receipt and external wrapper receipt conflation | resisted |
| Historical Candidate inventory or Git-blob drift | resisted |
| Sealed result replacement, rewrite, or mutable/bulk payload | resisted |
| `run.py`, real-seed RNG, diagnostic rerun, or result-generation smuggling | resisted |
| Claim expansion beyond credit-false mechanism localization | resisted |

## Verdict

`PASS`, with no punches. This qualifies only the generation-1 validation-only
software mechanism for a distinct Decision. It grants no scientific execution,
new result, scientific credit, storage-capacity claim, NPD claim,
topology-invariance claim, growth claim, Nursery or Living Mind promotion,
biological-memory claim, architectural claim, safety claim, or capability claim.
