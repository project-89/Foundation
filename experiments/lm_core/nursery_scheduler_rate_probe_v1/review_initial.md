# Independent software review — initial FATAL

Reviewer: `nursery_scheduler_review`, separate agent context from the author.
Source commit: `9e626e5c3c8367df7160b222e00c2c5e6c3bc876`.
Source tree: `c975558464effcc7136d0871a00ebbb9cc2563dc`.
This report transcribes the independent review returned to the builder; it is
not a canonical Foundation Review, integration approval, or scientific credit.

## Blocking finding

Accepted rational tapes can produce checkpoints that cannot cross the fresh-
interpreter boundary. `canonical` and the CLI use Python's default decimal-
integer JSON conversion; input bounds do not bound accumulated elapsed
integers below its digit limit.

Deterministic reproducer: first 32 primes (2 through 131); for each prime p,
take its largest power d[p] with bit length <=64. Supply 16 rows j=0..15.
Channel 0 has rate (j+1)/d[2]; remaining channels have rate 1/d[p]. Each row's
mark is zero and hazard is one. In-memory replay yields 16 events, with final
elapsed numerator/denominator of 30,647/30,588 bits. Serialization raises
`ValueError: Exceeds the limit (4300 digits) for integer string conversion`.
Fresh Python 3.14.0 execution exits 1 with empty stdout. Both serialization
and parsing must survive the correction.

## Other attacks and limits

The reviewer independently checked rational boundary selection (1/3,2/7),
yielding delay 105/143, absorption restart, and rejection of unreduced or
negative-denominator elapsed values, float offsets, extra fields, and offsets
crossing absorption. The protocol remains unchanged from `5839ca61`; claim
ceilings remain narrow. No author-suite repeat, edits, scientific seeds, Lean,
full CI, or scientific validation occurred. This FATAL remains preserved even
if a corrected descendant subsequently passes.
