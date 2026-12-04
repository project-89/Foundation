# d455 Dev Gallery V0 (Unedited `val_dev` Across All 5 Domains)

```json
{
  "PurePhysics_0NGram": {
    "ext_fluency_nll": 4.920686715377348,
    "ext_fluency_ppl": 137.09672729878662,
    "cont_factual_prec": 0.575,
    "cont_confab_rate": 0.425,
    "cont_factual_rec": 0.29357142857142854,
    "cont_factual_f1": 0.36103896103896105,
    "double_verb_rate": 0.0,
    "dangling_end_rate": 0.1,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.0
  },
  "Pure0NGram_ArgmaxSwap": {
    "ext_fluency_nll": 5.1563135915845395,
    "ext_fluency_ppl": 173.52359625070468,
    "cont_factual_prec": 0.6,
    "cont_confab_rate": 0.1,
    "cont_factual_rec": 0.11690476190476191,
    "cont_factual_f1": 0.17430875576036867,
    "double_verb_rate": 0.1,
    "dangling_end_rate": 0.4,
    "rep4_rate": 0.527927536231884,
    "verbatim_6gram_copy": 0.0
  },
  "Pure0NGram_BlurredCap": {
    "ext_fluency_nll": 3.8944770586798625,
    "ext_fluency_ppl": 49.130354351368766,
    "cont_factual_prec": 0.0,
    "cont_confab_rate": 1.0,
    "cont_factual_rec": 0.0,
    "cont_factual_f1": 0.0,
    "double_verb_rate": 0.0,
    "dangling_end_rate": 0.0,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.0
  },
  "Pure0NGram_Severed": {
    "ext_fluency_nll": 3.6830746039224316,
    "ext_fluency_ppl": 39.768478615932324,
    "cont_factual_prec": 0.0,
    "cont_confab_rate": 1.0,
    "cont_factual_rec": 0.0,
    "cont_factual_f1": 0.0,
    "double_verb_rate": 0.0,
    "dangling_end_rate": 0.0,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.0
  },
  "Hybrid_DisclosedMKN4": {
    "ext_fluency_nll": 4.997169587166414,
    "ext_fluency_ppl": 147.99368251837706,
    "cont_factual_prec": 0.4594444444444445,
    "cont_confab_rate": 0.5405555555555555,
    "cont_factual_rec": 0.2702380952380953,
    "cont_factual_f1": 0.29873015873015873,
    "double_verb_rate": 0.0,
    "dangling_end_rate": 0.0,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.025
  },
  "Hybrid_ArgmaxSwap": {
    "ext_fluency_nll": 5.184727811587608,
    "ext_fluency_ppl": 178.52485078037574,
    "cont_factual_prec": 0.6,
    "cont_confab_rate": 0.1,
    "cont_factual_rec": 0.23083333333333336,
    "cont_factual_f1": 0.30785989609519027,
    "double_verb_rate": 0.1,
    "dangling_end_rate": 0.3,
    "rep4_rate": 0.09976708074534162,
    "verbatim_6gram_copy": 0.12291666666666667
  },
  "Hybrid_BlurredCap": {
    "ext_fluency_nll": 5.593479663906251,
    "ext_fluency_ppl": 268.6688724472523,
    "cont_factual_prec": 0.01111111111111111,
    "cont_confab_rate": 0.9888888888888889,
    "cont_factual_rec": 0.005,
    "cont_factual_f1": 0.006896551724137933,
    "double_verb_rate": 0.2,
    "dangling_end_rate": 0.0,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.01
  },
  "Hybrid_Severed": {
    "ext_fluency_nll": 5.589764479410692,
    "ext_fluency_ppl": 267.6725698877711,
    "cont_factual_prec": 0.00909090909090909,
    "cont_confab_rate": 0.990909090909091,
    "cont_factual_rec": 0.005,
    "cont_factual_f1": 0.0064516129032258064,
    "double_verb_rate": 0.1,
    "dangling_end_rate": 0.0,
    "rep4_rate": 0.0,
    "verbatim_6gram_copy": 0.02
  }
}
```

## PurePhysics_0NGram

- **[wt103]** `extPPL=26.2`, `prec=0.0`, `dblV=False`
  - **SRC:** Senjō no Valkyria 3: Unrecorded Chronicles (Japanese: 戦場のヴァルキュリア3, lit.
  - **GEN:** Senjō no Valkyria 3: the city's death, the National Association of a few years.

- **[wt103]** `extPPL=80.7`, `prec=1.0`, `dblV=False`
  - **SRC:** The Arihant class (Sanskrit, for Killer of Enemies) is a class of nuclear-powered ballistic missile submarines being built for the Indian Navy.
  - **GEN:** The Arihant class (Sanskrit, and the Navy's being built in the Indian, and nuclear.

- **[ptb]** `extPPL=297.8`, `prec=1.0`, `dblV=False`
  - **SRC:** How such remarks translate into policy won't become clear for months.
  - **GEN:** How such remarks translate the policy of a clear that become months.

- **[ptb]** `extPPL=295.6`, `prec=0.75`, `dblV=False`
  - **SRC:** The company was officially merged with bristol-myers co. earlier this month.
  - **GEN:** The company was officially the earlier, with a month of this co-my's merged with the brist.

- **[science]** `extPPL=30.5`, `prec=0.0`, `dblV=False`
  - **SRC:** Slate #3 of the ROUTING IDEATION SWARM (docs/ROUTINGIDEATIONSWARM2026-07-08.md).
  - **GEN:** Slate #3 of the city's death, he is the most important to be the time, he worked on the city.

## Pure0NGram_ArgmaxSwap

- **[wt103]** `extPPL=237.8`, `prec=0.0`, `dblV=False`
  - **SRC:** Senjō no Valkyria 3: Unrecorded Chronicles (Japanese: 戦場のヴァルキュリア3, lit.
  - **GEN:** Senjō no Valkyria 3: the V at the V at the V at the V at the V at the V at the V at the V at

- **[wt103]** `extPPL=88.9`, `prec=1.0`, `dblV=False`
  - **SRC:** The Arihant class (Sanskrit, for Killer of Enemies) is a class of nuclear-powered ballistic missile submarines being built for the Indian Navy.
  - **GEN:** The Arihant class (Sanskrit, and the Indian, the Navy's class of the Indian, the Navy's class of the Indian, the Navy

- **[ptb]** `extPPL=245.9`, `prec=1.0`, `dblV=False`
  - **SRC:** How such remarks translate into policy won't become clear for months.
  - **GEN:** How such remarks translate the How to become a clear that the months, the months, the months, the months, the months, the months

- **[ptb]** `extPPL=1163.5`, `prec=0.0`, `dblV=False`
  - **SRC:** The company was officially merged with bristol-myers co. earlier this month.
  - **GEN:** The company was officially the company officially the company officially the company officially the company officially the company officially the company officially the company officially the company officially

- **[science]** `extPPL=316.6`, `prec=0.0`, `dblV=False`
  - **SRC:** Slate #3 of the ROUTING IDEATION SWARM (docs/ROUTINGIDEATIONSWARM2026-07-08.md).
  - **GEN:** Slate #3 of the R & R & R & R & R & R & R & R & R & R & R & R &

## Hybrid_DisclosedMKN4

- **[wt103]** `extPPL=61.3`, `prec=0.0`, `dblV=False`
  - **SRC:** Senjō no Valkyria 3: Unrecorded Chronicles (Japanese: 戦場のヴァルキュリア3, lit.
  - **GEN:** Senjō no Valkyria 3: the actual CSA C22, and was the first time in his career.

- **[wt103]** `extPPL=118.9`, `prec=0.75`, `dblV=False`
  - **SRC:** The Arihant class (Sanskrit, for Killer of Enemies) is a class of nuclear-powered ballistic missile submarines being built for the Indian Navy.
  - **GEN:** The Arihant class (Sanskrit, and the Indian Navy, being the built environment.

- **[ptb]** `extPPL=127.9`, `prec=0.444`, `dblV=False`
  - **SRC:** How such remarks translate into policy won't become clear for months.
  - **GEN:** How such remarks translate to the policy of the months that won a clear into becoming such that the conclusion of his review, he became the head

- **[ptb]** `extPPL=133.2`, `prec=0.4`, `dblV=False`
  - **SRC:** The company was officially merged with bristol-myers co. earlier this month.
  - **GEN:** The company was officiallyol, the co earlier in the month of thisers, and the company's coxed by the earlier code

- **[science]** `extPPL=517.1`, `prec=0.0`, `dblV=False`
  - **SRC:** Slate #3 of the ROUTING IDEATION SWARM (docs/ROUTINGIDEATIONSWARM2026-07-08.md).
  - **GEN:** Slate #3 of the prerogative orders and declarations in the two-phase contrast of local thermal averages of w — no new theorem, no

## Hybrid_ArgmaxSwap

- **[wt103]** `extPPL=5480.0`, `prec=0.0`, `dblV=False`
  - **SRC:** Senjō no Valkyria 3: Unrecorded Chronicles (Japanese: 戦場のヴァルキュリア3, lit.
  - **GEN:** Senjō no Valkyria 3: the 3dfx Valkyria, and the 3dfx.

- **[wt103]** `extPPL=88.3`, `prec=1.0`, `dblV=False`
  - **SRC:** The Arihant class (Sanskrit, for Killer of Enemies) is a class of nuclear-powered ballistic missile submarines being built for the Indian Navy.
  - **GEN:** The Arihant class (Sanskrit, and the Indian Navy, and the Indian Navy, and the Indian Navy, and the Indian Navy, and the Indian Navy

- **[ptb]** `extPPL=174.6`, `prec=1.0`, `dblV=False`
  - **SRC:** How such remarks translate into policy won't become clear for months.
  - **GEN:** How such remarks translate to the clear policy, and the How How to become a clear and won the such as the clear policy, and the

- **[ptb]** `extPPL=34.4`, `prec=1.0`, `dblV=True`
  - **SRC:** The company was officially merged with bristol-myers co. earlier this month.
  - **GEN:** The company was officially merged with the company merged with this, and the company's company, and the company's company, and the

- **[science]** `extPPL=264.8`, `prec=1.0`, `dblV=False`
  - **SRC:** Slate #3 of the ROUTING IDEATION SWARM (docs/ROUTINGIDEATIONSWARM2026-07-08.md).
  - **GEN:** Slate #3 of the ROUTING-ROUTINGIDEATIONSWARM2026-07-08.
