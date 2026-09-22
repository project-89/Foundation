# B15 sole prospective source correction

Before any compilation or numerical fixture execution, independent source
review returned HOLD on four instrument defects. The author corrected them:

- Evaluator reconstructs the decoder from final f32 phase bits, checks the trace
  schedule and serialized state, and checks reported angles/scores/decisions.
  Cross-language tan agreement allows only two f64 ulps; the numerical error
  gate still uses the independently reconstructed score and unchanged 1/64.
- All 77 responses receive a saved audit row before aggregate failure. Received
  responses and successful verification are no longer conflated.
- Post-validation runtime failures retain partial phase bits, trace, completed
  solver calls, RNG costs, and typed execution-failure status.
- Logical scratch arrays, RNG/distribution sizes, trace bytes and transport
  bytes are explicit. Serialized state is not claimed to be resident memory;
  JSON/allocator overhead remains under measured cooperative RSS only.

Separately, offline source authentication now compares cached crate archives
against Cargo.lock SHA256 and all extracted regular files against those
archives. Cargo's source directories do not carry vendor checksum manifests.
Metadata-only `cargo tree --offline --locked --target aarch64-apple-darwin`
confirms 23 built dependencies. The two additional locked packages, wasi and
zerocopy-derive, are inactive for this target/features and absent locally;
their lock checksums are preserved, not represented as compiled/source-audited.
The target is explicit in the build command. No download or install occurred.

No mathematical mapping, engine module, numerical parameter, fixture count,
decision threshold, error bound, control, timeout or selection budget changed.
Original HOLD is preserved; one corrected source recheck remains. This is not
a result or permission to skip native post-execution Review and Decision.
