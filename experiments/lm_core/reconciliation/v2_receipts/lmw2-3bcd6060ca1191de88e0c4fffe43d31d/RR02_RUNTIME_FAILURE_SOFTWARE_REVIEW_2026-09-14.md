# RR02 runtime failure — final SOFTWARE review

Verdict: FATAL. The sole actual scientific invocation failed before model load
because the frozen runner rejects the valid accepted inventory representation.
This is the second/final SOFTWARE slot, targeting the unchanged Candidate.
“A review that finds nothing is a FAILED review.” No defect was invented and
no source repair, test, tokenizer/model call, learner/tape replay or retry ran.

## Exact target and actual failed evidence

Work `lmw2-3bcd6060ca1191de88e0c4fffe43d31d`, generation 0.
Spec `92caf9ad802fb07eb005adcc415f1e37fc6ac44eb1870fc2d847845ccf5f77c5`.
Candidate `b1dc08876d89b81923faf3c0c4f349080e00eac591b94ec2b61a644985f95595`
at `3b17e3ed71d7464815d075caf549dc515bcd2b29`.
Actual run `20260914T182110Z-fe43d31d-run-rr02-qwen-hybrid-lea-973dd9c6`,
executor foundation-ci/session `20260914T182112Z-foundation-ci-7c4f4967`.
Closed source/evidence tip `a189a7169b13c27cd28abb892a73d31249707b53`,
tree `57b0107f4e908e4a396af944c5a923c76ba5d587`.

I authenticated the four committed files under this Work's
`failed-executions/<run>/` against the original Git-common
`foundation-coordination-v1/research-runtime-v1/runs/<Work>/<run>/` bytes:

- receipt.json: 4040 bytes, SHA256
  `32290444774c2b031a6470e97a75daa2dcd9090a4bf6779bfb91ccdd270570fb`;
  internal canonical receipt digest
  `cf35aa94c827df609ef1fc252b588899ebb7dd485ea8fd26d513d2f408f966c5`.
- stdout.txt: zero bytes.
- stderr.txt: 1330 bytes, SHA256
  `9f23f3b4371f6bd7ddd44e41cf9c71386abd8a6771bdc40a52b6883aeeeaf90e`.
- scientific-result-incident.json: 544 bytes, SHA256
  `5b4e14b7460b7cf7828acea61e6107ae9747c27558ed53c4b6ce784d743ac11d`;
  internal record digest
  `510ebee41c4658f80e382c35b4036a97fcfcdc2977bbdbd7a153e21a6d570564`.

Receipt reports scientific_execution, failed exit1,14.65232s with outer14400s,
no signal, truncation, lifecycle or native cleanup errors. Peak RSS619905024
bytes is the native receipt measure, not proof of complete process-tree bounds.
Traceback is runner.run51 -> locate33, ValueError qualified model inventory drift.
No fresh scientific Candidate was attempted; the reviewed readiness Candidate
remains the source target.

## Confirmed blocking defect and responsibility

In runner.locate line32, raw inventory is checked both against its accepted
byte/hash seal and against `wire.stable(provision["inventory"])`.
Accepted provision.write_new uses sorted indent-two JSON plus newline;
wire.stable uses sorted compact separators plus newline. These byte encodings
differ even for identical data.

Read-only local authentication confirms the actual inventory is exactly3462
bytes, SHA256
`636db2da97f88eaf8aaadab22a9a27ff02993fc13fcf9bc3822ade7bab3a669e`,
matching provision_result's accepted seal. Parsing yields exactly its inventory
object; reproducing the documented indented serialization matches raw bytes.
The compact serialization is3006 bytes, SHA256
`e3a299fe1b53c763dd7a3fb9655d9bae3e38375842b1c5efe26d4d92ba7381ba`.
Therefore the second comparison necessarily rejects this correct inventory.
This is a local glue/serialization defect, not demonstrated cache corruption,
Qwen incapacity, substrate-learning failure or failed scientific hypothesis.
No model payload reread/re-inference or runtime module execution was needed for
this diagnosis. All43 source seals remain unchanged.

This escaped the engineering fixtures and my previous engineering/source and
scientific launch SOFTWARE PASS. I had read locate but did not catch its
cross-format byte equality. The fixtures exercised binding/custody and fabricated
full-model rehearsal, not this actual accepted provisioning-to-locator seam.
The previous producer refusal terminated earlier at executor authorization, so
it could not validate locate. I accept that missed blocker explicitly; this
append-only FATAL records the new actual evidence without rewriting the PASS.

## Spent run and terminal boundary

The exclusive577-byte claim exists and matches this Work/Spec/Candidate/run;
SHA256 `d7ef5589e2e35b8a940f6a32b1cc670a6a0bcc9965ee783afcc23d4179e8bf02`.
The output Store directory is empty. Source call order aborts in locate before
Backend creation, model load,74 plants, scientific tape generation or lineages.
No completed result corpus, numerical learning result or actual frozen-after
digest exists. Successful native cleanup does not turn the invocation green.

Native publication correctly refused unsuccessful execution and preserved the
credit-false incident. No scientific RunReceipt or RESULT Review may be
manufactured from this operational failure. Prior CONTRACT/PREREG/SOFTWARE
objects and all earlier positive/negative history remain unchanged, with no
correction or supersession edges. This final review adds no source fix, claim
reset, cache reseal, publisher retry, further SOFTWARE slot or inference budget.

Recommend a distinct terminal BLOCKED/deny Decision for the current scientific
claim, preserving the four raw files, spent claim, empty Store, native fence,
failure ancestry and this FATAL. Any future repair/execution would require
separate explicit authority; it is not authorized here. Finite-census,
partial-information bypass, shared-replay, conditional-law and no-general/
infinite-learning limitations from the earlier reports remain.
