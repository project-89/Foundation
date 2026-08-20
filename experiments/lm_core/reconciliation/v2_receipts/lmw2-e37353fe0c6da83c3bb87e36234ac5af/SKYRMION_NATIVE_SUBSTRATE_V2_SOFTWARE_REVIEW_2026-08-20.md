# Skyrmion native substrate v2 — independent software review

Verdict: **PASS**

Target Candidate: `a27e7924433969cfe2dc97e71b043b9a21290e92ecf6a556c23559146a9ebc0d`

WorkSpec: `1f16fad7530260d4ec3f708977679b44f5f66f83a5eeada3253881c2f7eea8a9`

Operational execution receipt: `96bee60fc04a944fc8298d76040a64babd47e6044066ab803086a01ea96bf6eb`

## Authority and exact binding

- The generation-0 WorkSpec and Candidate content addresses recompute exactly. The Candidate binds producer `codex-retention-builder-v1-4`, distinct session `20260820T035540Z-codex-retention-builder-v1-4-97bd41ce`, clean authority commit/tree `ccfe0846a98f79b019955f1f015893a331eaced8` / `2a6e6b4c174c8c721bf3bc45d403581ed6c11990`, and Candidate commit/tree `dcb235f7f40340b41ff5ae04d8b6750a11da93dc` / `5aee2b7d00a5463845a700fd5633d471b5a76f7e`.
- The Candidate diff from authority adds exactly the focused receipt. The protocol blob is identical at authority, Candidate, and current main: 48,840 bytes, 656 lines, SHA-256 `2883b8a2eb131c82a47eb2aec27df64f1e4b28a098a82c9c340fc7dfecbb2fe1`, Git blob `4d6839c48a2e77033d36c11b331afeeb01d23822`.
- The final header binding was introduced at `d20477aa803dc0e35ba8e832592aee51b6846996`; it names this exact Work and WorkSpec. The substantive design entered at `176306f337ee08e5de885a35b50e26f9755a60d1`; the later change is confined to the Work/WorkSpec header binding.
- Candidate commit `dcb235f7f40340b41ff5ae04d8b6750a11da93dc` is an ancestor of current main through merge `32b8c74e83cc01b778682da04162252f46564244`.

## Exact command and receipt evidence

- Run `20260820T035520Z-234ac5af-check-skyrmion-native-su-69f210e3` completed `passed`, exit `0`, with no lifecycle or cleanup errors. Its receipt digest recomputes exactly to `96bee60fc04a944fc8298d76040a64babd47e6044066ab803086a01ea96bf6eb` after excluding the self-address field.
- Environment SHA-256 is the registered `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`. Stdout is 36 bytes at SHA-256 `c1f9d676a914e39504d618ab62831fd08f6f9a34ff5ab6e7b4eea8f921859520` and contains exactly `SKYRMION_NATIVE_SUBSTRATE_V2_DOC_OK`; stderr is empty at SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- The immutable focused receipt is 2,338 bytes at SHA-256 `3e86c9c75ad27a3a33c6ff485fe560ea1499ee83db4f2882132a313bcc328947`. Its argv, environment, authority, producer, exit, and captured stream digests agree with the operational receipt and Candidate inventory.

## Bounded content review and claim ceiling

- The document is a complete T0–T4 engineering plan: architecture, typed commands, staged gates, controls, calibration, evidence schema, safety boundaries, facility tiers, failure pivots, theorem traceability, and an executable queue are present. Its positive language is consistently conditional on future measurement, preregistration, held-out intervention, and independent review.
- The LLG/Thiele-to-Lohe relationship is explicitly a conditional reduction and **not exact Lohe**. No Foundation theorem is presented as discharging a magnetic bridge premise.
- A fixed physical reservoir is explicitly separated from in-situ learning and selective continual update. Hardware cue coordinates, interference bounds, physical update direction, innovation, gain, and retention remain named empirical obligations.
- Visible magnetic bubbles are explicitly `SURROGATE_ONLY` and earn no skyrmion, DMI, nanoscale, density, or energy credit.
- The document grants no fabricated-hardware result, empirical device result, performance, energy, density, retention, phase-locking, Nursery capability, biology/mind claim, or architecture-rung credit. External papers are used as planning anchors with non-transfer language, not as receipts for this program.

The exact focused `foundationctl lm-work-object-check` passed at Candidate stage with the sole prepublication blocker `missing_review:software`. No protocol edit, Lean build, broad CI, or scientific execution was performed during this review.
