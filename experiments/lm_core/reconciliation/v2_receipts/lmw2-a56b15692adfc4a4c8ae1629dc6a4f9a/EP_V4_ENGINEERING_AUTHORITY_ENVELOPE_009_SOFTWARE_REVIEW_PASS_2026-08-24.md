# EP V4 engineering-authority envelope 009: independent software Review

Verdict: **PASS**

Review kind: `software`

Target: Candidate `e2649c8f40f53299dff741c0ef57c3ab5c777e23535c28f02ada8f235642609c` for Work `lmw2-a56b15692adfc4a4c8ae1629dc6a4f9a`, WorkSpec `b21fe82e6f18d0802d9ff04120416898e95300c916e14d288c2f6a1f89b89928`, generation 0.

This is a hard-redacted, static authority review. The only task evidence opened was the redacted review bundle with SHA-256 `8429bf7f1b37ae5ee96c7356ce55f280b666b32f10b00df942428a5f44efe27e`, plus safe authority schemas/templates and digest/boolean predicates. I did not open or print the WorkSpec scope, read paths, write paths, nonce-derived basenames, command arguments, environment, receipt bytes, stdout bytes, stderr bytes, or manifest command. I did not access a nonce reveal. I ran no test, runner, validator, strict check, render, plan, readiness command, publisher-result command, or scientific execution.

## Sealed lineage

- Closed producer tip/tree: `3063439ee3b8e79179f641895e432a2dad22eb55` / `9f943dd681d38b0054ea762780972997784d4ec7`.
- Bundle authority commit/tree: `b0f7abf2487733724fb7bccb0efd50e03ec6b938` / `e409b5b7de69c4e21216d640f2bfea9f60afc34b`.
- Candidate commit/tree encoded by the Candidate: `089dea9363d713f35e0f0788a6ff25e554eb4355` / `884afac7ce4a3a877324ba88376087fb591584de`.
- Manifest SHA-256: `a56b15692adfc4a4c8ae1629dc6a4f9a5da9b02ab1ab56de745145e62831a4b0`.
- Candidate WorkSpec binding is exact; the changed-path count and focused-receipt count predicates are both true.

## Static findings

- Candidate is green: receipt exit-zero, pass, and empty-stderr predicates are all true. Receipt SHA-256 is `8910dfc16a205fb1be649634247d06a601d04294306b15e79adf5739bc75322f`; stdout and stderr are represented only by digests in the redacted bundle.
- Engineering envelope file SHA-256 is `08180185b18e176e0762069dc960f85ab91b3411b257d87efa88d5ac9e3d6681`; canonical self SHA-256 is `4d229bdfbaa50f772b53dce7807d244a38383eea71b77d80596d0ee4fb4b9131`.
- The envelope non-identity fields are exactly equal to envelope 008. The exact-three-source-authority predicate is true. The fresh commitment is represented only by digests; no reveal was accessed.
- Scientific008 blocked-closure scar SHA-256 is `75c2ac25d2bc4b1ac4d1bc69e7a4ac15ccc01fb203a3e5d04714e2116c296581`. Its blocked-closure binding and prior-scar preservation predicates are true. Its credential-value-preserved predicate is false and retry-authority predicate is false.
- Every redaction-contract predicate is true. No evidence in this review grants execution, science, seed, nonce, lease, output, result, retry, or credit authority.

## Adversarial checks

1. **Candidate substitution:** resisted by exact Work/WorkSpec/Candidate identifiers, exact producer tip/tree, exact authority commit/tree, and exact cardinality predicates.
2. **Envelope identity drift:** resisted by the envelope file/self digests and true non-identity-equality predicate against envelope 008.
3. **Source-authority drift:** resisted by the true exact-three-source-authority predicate under the unchanged non-identity envelope fields.
4. **Fresh-commitment reveal or transplant:** resisted because only the redacted digest representation was available; no reveal or nonce-derived basename was accessed.
5. **Scientific008 retry laundering:** resisted by the exact scar digest, true blocked-closure/prior-scar predicates, false credential preservation, and false retry authority.
6. **Receipt or output laundering:** resisted by the true green/empty predicates and digest-only receipt representation; raw receipt and stream bytes remained unopened.
7. **Authority widening:** resisted by the explicit zero-retry, zero-credit, zero-execution, and zero-science ceiling.

## P0 disposition

No P0 defect or scientific-invalidity condition is present in the redacted evidence. The Candidate is suitable for a PASS software Review. This Review is terminal but non-integrating and creditless; a distinct Decision is still required.
