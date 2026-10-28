# d340: active-set simulation (opt-in, NOT bit-identical; 2026-10-28 night)

`substrate.sparse = True`, or `ORGANISM_SPARSE=1` (aligned noise) or `ORGANISM_SPARSE=reduced`; see dynamics.py,
"ACTIVE-SET RUNS". The default path is unchanged: bitwise kernel check, identity workload and twin suite (15 passed).

**How it works.**
- A competition is simulated in full until something lights. From then on only an active set is simulated:
  - every register above a quarter of the lit threshold;
  - the top 8 by power;
  - every unquenched register whose live key match is at least 0.18;
  - any registers the organism names.
- Recall, learning and tuning windows start with the winner lit, so they are active-set from their first step.
- Quiet registers do not light or push the mouth. Their push on the senses is kept as a mean field. Their bells have
  g = 0, which is exact for unlit slots.
- "reduced" also draws noise only for the simulated units, and advances the quiet bells in closed form.

**Measured (training, s/pair; exact / aligned / reduced).**

| configuration | exact | aligned | reduced |
|---|---|---|---|
| K = 8, 64 registers | 0.106 | 0.087 | 0.053 (2.0x) |
| K = 8, 128 registers | 0.201 | 0.148 | 0.064 (3.1x) |
| K = 8, 256 registers | 0.375 | 0.254 | 0.097 (3.9x) |
| K = 32, 128 registers | 0.180 | 0.143 | 0.063 (2.9x) |

- **Missed race winners:** 0 of more than 26,000 windows.
- **Agreement with exact:** trial outcomes agree with exact until a first difference, usually within tens of pairs.
  Over short runs, aligned and reduced sit inside exact's own spread between noise streams.

**Not shown:** statistical equivalence on runs long enough to learn. That is the validation owed before any use.
Scripts here; their result files stayed in a scratch directory.
