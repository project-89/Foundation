# Errata for W1 (append-only; PREREG_W1.md, the manifest and the registered harness stay as registered)

1. **Dev seeds (P3 PREREG_SEED103_UNEVIDENCED, Review a9a1f194).**
   - `PREREG_W1.md` and the manifest say design choices were fixed on "dev seeds 101-103". Every design choice in
     `artifacts/dev_w1/` was made on seeds **101 and 102**.
   - Seed 103 was used once, for a harness crash smoke (all arms and suites at 2 episodes per cue). That smoke
     selected nothing, and its log was not archived.
   - The same slip was made earlier for v0.5 (see `../v05/ERRATA.md`).
2. **Equal-bytes budget (P2 ARM_FAIRNESS_BYTE_OVERCOUNT).**
   - The registered `plastic_bytes()` counted every structural bond. That includes the 240 P-P and L-L pairs,
     which the learner never writes and which stay zero.
   - The registered budget was 35,600 bytes (134 KV entries); the strict budget is 31,760 bytes (120 entries).
   - The generous budget favoured the KV arm. The organ's capacity and revision losses against KV are, if anything,
     slightly overstated.
   - `gate_w1.py` now also defines `plastic_bytes_strict()`, and future W1 runs use it for the KV budget. The
     registered result is unchanged.
3. **G2 wording (P2 GEN_G2_BEATS_DIGITAL_OVERREAD_RISK).**
   - GEN_G2_BEATS_DIGITAL passed on 4 of 5 seeds only because the KV and reservoir arms score *below* chance
     (0.008 and 0.033). The anti-generalization mechanism is in `artifacts/dev_w1/README.md` §4.
   - The organ's own held-out G2 accuracy is at chance (mean 0.27), and GEN_G2 fails on 0 of 5 seeds.
   - Cite it only as: "the pruned organ escapes the lookup arms' systematic below-chance anti-generalization; it
     does not generalize G2 under reward."
