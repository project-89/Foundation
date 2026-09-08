# Factual correction to the SH-01 / SH-02 isolation archive

The sealed [isolation review](../referee_transcripts/SUBSTRATE_HYBRID_SH01_SH02_ISOLATION_2026-09-08.md)
at commit `74f693d8abf388d0f2e2860f96f99bcf9b795725`, SHA256
`42a04b557048be5fe41ccb536bb630fe7bd2bf05d3eb9191bf769d237256a341`,
describes the optional MCP test as “not executed.” That wording is too strong.
The test recorded activity before being marked skipped; it did not complete
as a successful test and must not be counted as a pass.

The independently read v3 sealed `telemetry-vault/foundation-tests.json`
(SHA256 `09a03ba008c7ec949317f63c254eb0b04a8a3c8a9257df60675a88a2b5377dab`)
records the test
`test_foundationctl_integration.ControlPlaneIntegrationTests.test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update`
with status `skipped`, wall time `71.162897625` seconds, `2562` observed
subprocess spawns, and `4` observed `foundationctl` invocations.

The correct census remains **219 tests: 218 successes, one skip, zero failures
and zero errors**. This correction changes neither the v3 green attestation,
the scoped PASS-with-punches verdict, nor the actual guarded main cutover to
`caf65b788a48793d7f19ae49d6ceee2e712447e3`.

This is an owner-authored, post-cutover documentation correction. The sealed
referee report, its handoff, earlier failure history, source candidate and main
are preserved unchanged. No test, proof audit, gate, promotion or cutover was
repeated for this note.
