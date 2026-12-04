# Stage S19 (`d459_pure_physics_language3_v5`) — Uncherrypicked 4-Domain Speech Gallery (val_dev)

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `45901` (`val_dev`)

### `[wt103_encyclopedia]` Prompt: `"It was designed and"`
- **Human Source (`ext_nll = 6.29`):** It was designed and directed by Fumito Ueda, who wanted to create a minimalist game around a " boy meets girl " concept.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.872`, `lemma_F1=0.957`, `ext_nll=7.09`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was designed and no directed Ueda wanted create the minimalist of game with his first around boy, and meets the girl of a concept.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.811`, `lemma_F1=0.957`, `ext_nll=7.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was designed and Ueda not create around girl game meets the concept of his girl, and directed wanted a minimalist of an boy.
- **`OD_SlotDump`** (`ggs=0.090`, `signed_ord_F1=0.909`, `gram_fid=0.099`, `lemma_F1=0.957`, `ext_nll=9.27`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was designed and directed Ueda wanted create minimalist game around boy meets girl concept
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.632`, `lemma_F1=0.957`, `ext_nll=7.81`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was designed and not directed Ueda wanted the create minimalist game around boy meets girl, with a concept.

### `[wt103_encyclopedia]` Prompt: `"Following the discovery of"`
- **Human Source (`ext_nll = 5.85`):** Following the discovery of the planet Neptune in 1846, there was considerable speculation that another planet might exist beyond its orbit.
- **`FactoredSpectral_C0`** (`ggs=0.786`, `signed_ord_F1=0.875`, `gram_fid=0.898`, `lemma_F1=0.941`, `ext_nll=6.59`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Following the discovery of a planet and his Neptune there considerable speculation of another planet might exist beyond and were also in the orbit.
- **`Unordered_NoPhaseClock`** (`ggs=0.432`, `signed_ord_F1=0.491`, `gram_fid=0.880`, `lemma_F1=0.875`, `ext_nll=6.63`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Following the discovery of another planet there might exist beyond and was considerable to his planet in the speculation of a planet, and were also orbit.
- **`OD_SlotDump`** (`ggs=0.093`, `signed_ord_F1=0.875`, `gram_fid=0.107`, `lemma_F1=0.941`, `ext_nll=8.65`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Following the discovery of planet Neptune there considerable speculation another planet might exist beyond orbit
- **`Hybrid_DisclosedMKN4`** (`ggs=0.320`, `signed_ord_F1=0.875`, `gram_fid=0.366`, `lemma_F1=0.941`, `ext_nll=7.62`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Following the discovery of planet Neptune there were considerable speculation another planet might exist beyond his orbit.

### `[ptb_wsj_news]` Prompt: `"London share prices were"`
- **Human Source (`ext_nll = 7.52`):** London share prices were bolstered largely by continued gains on wall street and technical factors affecting demand for london's blue-chip stocks.
- **`FactoredSpectral_C0`** (`ggs=0.346`, `signed_ord_F1=0.596`, `gram_fid=0.580`, `lemma_F1=0.818`, `ext_nll=6.99`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): London share prices were largely to his first two or a bolstered of continued wall that the gains of an street, and technical factors were affecting.
- **`Unordered_NoPhaseClock`** (`ggs=0.360`, `signed_ord_F1=0.472`, `gram_fid=0.762`, `lemma_F1=0.870`, `ext_nll=6.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): London share prices were largely to his london's continued, and blue wall technical factors of the demand of a street, and bolstered by a chip of
- **`OD_SlotDump`** (`ggs=0.116`, `signed_ord_F1=1.000`, `gram_fid=0.116`, `lemma_F1=1.000`, `ext_nll=9.18`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): London share prices were bolstered largely continued gains wall street technical factors affecting demand london's blue chip stocks
- **`Hybrid_DisclosedMKN4`** (`ggs=0.578`, `signed_ord_F1=0.889`, `gram_fid=0.650`, `lemma_F1=0.960`, `ext_nll=6.78`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): London share prices were largely to the first two bolstered continued wall of a gains it was at street technical factors affecting the demand for london's blue chip

### `[ptb_wsj_news]` Prompt: `"Though brokerage officials defended"`
- **Human Source (`ext_nll = 6.28`):** Though brokerage officials defended their use of program trading one sign of what an issue it remains was that few executives would comment on the record.
- **`FactoredSpectral_C0`** (`ggs=0.516`, `signed_ord_F1=0.889`, `gram_fid=0.580`, `lemma_F1=0.947`, `ext_nll=5.91`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Though brokerage officials defended use of the program was to be a trading of his sign what he is to issue remains few executives and the comment.
- **`Unordered_NoPhaseClock`** (`ggs=0.467`, `signed_ord_F1=0.467`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.03`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Though brokerage officials defended what use of the few of his record was sign to comment remains program, and the issue of a executives were trading.
- **`OD_SlotDump`** (`ggs=0.092`, `signed_ord_F1=1.000`, `gram_fid=0.092`, `lemma_F1=1.000`, `ext_nll=9.40`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Though brokerage officials defended use program trading sign what issue remains few executives comment record
- **`Hybrid_DisclosedMKN4`** (`ggs=0.852`, `signed_ord_F1=1.000`, `gram_fid=0.852`, `lemma_F1=1.000`, `ext_nll=7.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Though brokerage officials defended use program trading sign what was to be the issue remains few executives and comment record.

### `[brown_learned_nonfiction]` Prompt: `"Preserving foods with ionizing"`
- **Human Source (`ext_nll = 7.35`):** Preserving foods with ionizing radiation leads to some undesirable side effects, particularly at the higher radiation dosages.
- **`FactoredSpectral_C0`** (`ggs=0.580`, `signed_ord_F1=1.000`, `gram_fid=0.580`, `lemma_F1=1.000`, `ext_nll=6.43`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Preserving foods with ionizing and radiation leads some of the first to be undesirable side, and effects particularly higher in the radiation of his dosages.
- **`Unordered_NoPhaseClock`** (`ggs=0.217`, `signed_ord_F1=0.375`, `gram_fid=0.580`, `lemma_F1=0.941`, `ext_nll=6.68`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Preserving foods with ionizing side of some of his higher effects leads to be particularly in the dosages, and radiation has a undesirable of an unsuccessful.
- **`OD_SlotDump`** (`ggs=0.106`, `signed_ord_F1=0.875`, `gram_fid=0.121`, `lemma_F1=0.941`, `ext_nll=9.87`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Preserving foods with ionizingervingizing radiation leads some undesirable side effects particularly higher radiation dosages
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.54`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Preserving foods with ionizing radiation leads some of his first two undesirable side effects particularly higher and the radiation is to have a dosages.

### `[brown_learned_nonfiction]` Prompt: `"From New Jersey, Morgan"`
- **Human Source (`ext_nll = 6.66`):** From New Jersey, Morgan hastened to the headquarters of Washington at Whitemarsh, Pennsylvania, arriving there on November 18th.
- **`FactoredSpectral_C0`** (`ggs=0.580`, `signed_ord_F1=1.000`, `gram_fid=0.580`, `lemma_F1=1.000`, `ext_nll=6.84`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From New Jersey, Morgan hastened to his headquarters of the Washington and Whitemarsh is a Pennsylvania of arriving there November 18th.
- **`Unordered_NoPhaseClock`** (`ggs=0.350`, `signed_ord_F1=0.393`, `gram_fid=0.892`, `lemma_F1=1.000`, `ext_nll=7.41`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From New Jersey, Morgan there Whitemarsh 18th headquarters of the November and Washington arriving at a hastened by her Pennsylvania.
- **`OD_SlotDump`** (`ggs=0.121`, `signed_ord_F1=1.000`, `gram_fid=0.121`, `lemma_F1=1.000`, `ext_nll=9.17`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From New Jersey, Morgan hastened headquarters Washington Whitemarsh Pennsylvania arriving there November 18th
- **`Hybrid_DisclosedMKN4`** (`ggs=0.524`, `signed_ord_F1=0.857`, `gram_fid=0.611`, `lemma_F1=0.933`, `ext_nll=7.29`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): From New Jersey, Morgan hastened to headquarters for the Washington Whitemarsh was a Pennsylvania arriving there at May 18th.

### `[gutenberg_fiction]` Prompt: `"That was to tease"`
- **Human Source (`ext_nll = 6.72`):** That was to tease Margery, because she always wanted to know the big words she heard.
- **`FactoredSpectral_C0`** (`ggs=0.178`, `signed_ord_F1=0.222`, `gram_fid=0.800`, `lemma_F1=0.545`, `ext_nll=5.93`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That was to tease, and the Margery because always wanted for a little of his first wanted, and were also wanted the two or a.
- **`Unordered_NoPhaseClock`** (`ggs=0.286`, `signed_ord_F1=0.286`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.10`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That was to tease because of the words of a big heard always, by his Margery are heard to know it was the first wanted.
- **`OD_SlotDump`** (`ggs=0.091`, `signed_ord_F1=1.000`, `gram_fid=0.091`, `lemma_F1=1.000`, `ext_nll=9.86`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That was to tease Margery because always wanted know big words heard
- **`Hybrid_DisclosedMKN4`** (`ggs=0.125`, `signed_ord_F1=0.222`, `gram_fid=0.561`, `lemma_F1=0.545`, `ext_nll=5.38`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That was to tease Margery because of his always wanted to be a little, or at the wanted it for their wanted by the I.

### `[gutenberg_fiction]` Prompt: `"In the air he"`
- **Human Source (`ext_nll = 5.68`):** In the air he was caught by a breeze and taken up higher than the trees.
- **`FactoredSpectral_C0`** (`ggs=0.174`, `signed_ord_F1=1.000`, `gram_fid=0.174`, `lemma_F1=1.000`, `ext_nll=5.65`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In the air he caught to be a breeze of his first taken up with higher than the trees.
- **`Unordered_NoPhaseClock`** (`ggs=0.180`, `signed_ord_F1=0.600`, `gram_fid=0.300`, `lemma_F1=1.000`, `ext_nll=6.17`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In the air he caught up to higher than the trees of his breeze, and taken.
- **`OD_SlotDump`** (`ggs=0.137`, `signed_ord_F1=1.000`, `gram_fid=0.137`, `lemma_F1=1.000`, `ext_nll=7.93`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In the air he caught breeze taken up higher than trees
- **`Hybrid_DisclosedMKN4`** (`ggs=0.190`, `signed_ord_F1=1.000`, `gram_fid=0.190`, `lemma_F1=1.000`, `ext_nll=7.19`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In the air he caught a breeze taken up higher than trees.

## Seed `45902` (`val_dev`)

### `[wt103_encyclopedia]` Prompt: `"The combination of regular"`
- **Human Source (`ext_nll = 7.03`):** The combination of regular warfare, disease, difficult forced labor and harsh measures of justice resulted in a high mortality rate among soldiers and civilians alike during her 33-year reign.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The combination of regular
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The combination of regular
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The combination of regular
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The combination of regular

### `[wt103_encyclopedia]` Prompt: `"The episode was written"`
- **Human Source (`ext_nll = 3.82`):** The episode was written by series creator Ronald D.
- **`FactoredSpectral_C0`** (`ggs=0.896`, `signed_ord_F1=1.000`, `gram_fid=0.896`, `lemma_F1=1.000`, `ext_nll=4.56`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode was written by a series of his creator and Ronald D.
- **`Unordered_NoPhaseClock`** (`ggs=0.233`, `signed_ord_F1=0.667`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=6.66`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode was written by D series of a Ronald of an creator.
- **`OD_SlotDump`** (`ggs=0.045`, `signed_ord_F1=1.000`, `gram_fid=0.045`, `lemma_F1=1.000`, `ext_nll=8.53`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode was written series creator Ronald D
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=3.82`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode was written by series creator Ronald D.

### `[ptb_wsj_news]` Prompt: `"Jeffrey peter joseph jr."`
- **Human Source (`ext_nll = 8.09`):** Jeffrey peter joseph jr. william and joseph sr. constitute the company's board.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=1.000`, `lemma_F1=0.889`, `ext_nll=7.09`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Jeffrey peter joseph jr. The william a little of his first joseph and was no or two, or the sr of constitute company's board.
- **`Unordered_NoPhaseClock`** (`ggs=0.136`, `signed_ord_F1=0.375`, `gram_fid=0.362`, `lemma_F1=0.889`, `ext_nll=6.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Jeffrey peter joseph jr. The company's william a board of his constitute and joseph, or were to be the first two or a little of
- **`OD_SlotDump`** (`ggs=0.029`, `signed_ord_F1=0.375`, `gram_fid=0.078`, `lemma_F1=0.667`, `ext_nll=9.79`, `bpe=True`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Jeffrey peter joseph jr.eterosephr williamoseph sr constitute company's board
- **`Hybrid_DisclosedMKN4`** (`ggs=0.300`, `signed_ord_F1=1.000`, `gram_fid=0.300`, `lemma_F1=1.000`, `ext_nll=7.72`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Jeffrey peter joseph jr. william and the first in a joseph sr constitute company's board.

### `[ptb_wsj_news]` Prompt: `"Instead valhi said they"`
- **Human Source (`ext_nll = 6.82`):** Instead valhi said they may increase decrease or retain their lockheed holdings depending on a number of conditions.
- **`FactoredSpectral_C0`** (`ggs=0.883`, `signed_ord_F1=1.000`, `gram_fid=0.883`, `lemma_F1=1.000`, `ext_nll=7.60`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Instead valhi said they were increase in the first decrease of a retain of lockheed holdings depending number conditions.
- **`Unordered_NoPhaseClock`** (`ggs=0.209`, `signed_ord_F1=0.321`, `gram_fid=0.650`, `lemma_F1=1.000`, `ext_nll=6.70`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Instead valhi said they were depending number lockheed increase conditions of the holdings of a retain, and his first decrease may be so may the two.
- **`OD_SlotDump`** (`ggs=0.093`, `signed_ord_F1=1.000`, `gram_fid=0.093`, `lemma_F1=1.000`, `ext_nll=9.94`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Instead valhi said theyhi may increase decrease retain lockheed holdings depending number conditions
- **`Hybrid_DisclosedMKN4`** (`ggs=0.851`, `signed_ord_F1=1.000`, `gram_fid=0.851`, `lemma_F1=1.000`, `ext_nll=7.68`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Instead valhi said they increase the decrease in a retain lockheed holdings depending on number conditions.

### `[brown_learned_nonfiction]` Prompt: `"The concept of apparent"`
- **Human Source (`ext_nll = 6.25`):** The concept of apparent black-body temperature is used to describe the radiation received from the moon and the planets.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.72`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The concept of apparent black body and his temperature used in the describe of radiation received a moon, and was planets.
- **`Unordered_NoPhaseClock`** (`ggs=0.786`, `signed_ord_F1=0.786`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The concept of apparent used by a black body and received an temperature of his moon, and describe the planets of a radiation.
- **`OD_SlotDump`** (`ggs=0.101`, `signed_ord_F1=1.000`, `gram_fid=0.101`, `lemma_F1=1.000`, `ext_nll=9.16`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The concept of apparent black body temperature used describe radiation received moon planets
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.48`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The concept of apparent black body temperature used by a describe it was in his first two radiation received moon planets.

### `[brown_learned_nonfiction]` Prompt: `"The historian can only"`
- **Human Source (`ext_nll = 7.16`):** The historian can only point out those lines which were major enough to find reflection in our limited evidence, and must hope that future excavations will enrich our understanding.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.324`, `lemma_F1=0.000`, `ext_nll=5.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.083`): The historian can only episode of the written and his first written in the two or a written, and was written to his first written in the.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.466`, `lemma_F1=0.000`, `ext_nll=5.28`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The historian can only episode of the D series of a creator of his Ronald, and written by a little to be written in the first.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.273`, `lemma_F1=0.000`, `ext_nll=7.87`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The historian can only episode written series creator Ronald D
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.207`, `lemma_F1=0.000`, `ext_nll=5.08`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.083`): The historian can only episode written by the I was written in a written or to have her first two of its written in a written or.

### `[gutenberg_fiction]` Prompt: `"Pretty soon the Whale"`
- **Human Source (`ext_nll = 6.37`):** Pretty soon the Whale found himself sliding toward the land.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.09`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Pretty soon the Whale of a found himself to his first two or a sliding of an toward land.
- **`Unordered_NoPhaseClock`** (`ggs=0.200`, `signed_ord_F1=0.200`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.32`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Pretty soon the Whale of land toward himself to his first found in the sliding.
- **`OD_SlotDump`** (`ggs=0.215`, `signed_ord_F1=1.000`, `gram_fid=0.215`, `lemma_F1=1.000`, `ext_nll=7.61`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Pretty soon the Whale found himself sliding toward land
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=5.73`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Pretty soon the Whale found himself in a sliding toward land.

### `[gutenberg_fiction]` Prompt: `"When they were all"`
- **Human Source (`ext_nll = 6.98`):** When they were all deep in slumber, the Dagda took his magic harp, and he and his golden-haired warriors stole softly away, and came in safety to their own homes again.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): When they were all
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): When they were all
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): When they were all
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): When they were all
