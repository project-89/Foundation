# Stage S16 (`d456_pure_physics_language3_v2`) — Uncherrypicked 4-Domain Speech Gallery

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`) verbatim from the first two confirmatory seeds (`rows[:2]`). Every example shows human reference NLL alongside generated NLL, unordered lemma F1, and **polarity-signed ordered propositional pair F1 (`signed_ord_f1`)**.

## Seed `45611` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"The Adams River is"`
- **Human Source (`ext_nll = 6.05`):** The Adams River is a tributary to the Thompson and Fraser Rivers in British Columbia, Canada.
- **`FactoredSpectral_C0`** (`ext_nll=6.97`, `lemma_prec=0.714`, `lemma_F1=0.769`, `ordered_F1=0.444`, `signed_ord_F1=0.444`, `dblV=False`, `leak=False`, `rep4=0.000`): The Adams River is aribut of his Thompson,ary and at the British Rivers and were Fraser to Canada for it, Columbia.
- **`Unordered_NoPhaseClock`** (`ext_nll=7.75`, `lemma_prec=0.714`, `lemma_F1=0.769`, `ordered_F1=0.222`, `signed_ord_F1=0.222`, `dblV=False`, `leak=False`, `rep4=0.000`): The Adams River is a British Canada and his Thompson,ribut the Columbia of Rivers was Fraser toary.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.74`, `lemma_prec=0.833`, `lemma_F1=0.833`, `ordered_F1=0.533`, `signed_ord_F1=0.533`, `dblV=False`, `leak=False`, `rep4=0.000`): The Adams River isributary and a Thompson from British Rivers in the Fraser Canada was Columbia.

### `[wt103_encyclopedia]` Prompt: `"It was designed as"`
- **Human Source (`ext_nll = 6.61`):** It was designed as a transitional aircraft to familiarize Tupolev and the VVS with the issues involved with jet-engined bombers.
- **`FactoredSpectral_C0`** (`ext_nll=4.42`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): It was designed as the last of his career and were not know that the song in a.
- **`Unordered_NoPhaseClock`** (`ext_nll=4.42`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): It was designed as the last of his career and were not know that the song in a.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=3.92`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): It was designed as a result of their own, she could not help thinking that the battle was among the first nonmetals.

### `[ptb_wsj_news]` Prompt: `"It says it may"`
- **Human Source (`ext_nll = 8.88`):** It says it may pull its clients ' ads from those magazines.
- **`FactoredSpectral_C0`** (`ext_nll=6.73`, `lemma_prec=0.364`, `lemma_F1=0.533`, `ordered_F1=0.197`, `signed_ord_F1=0.197`, `dblV=True`, `leak=False`, `rep4=0.000`): It says it may pull the its clients and were from a ads of those magazines That was a case of sing, doesn hisapore and at the appear to be about three million by a.
- **`Unordered_NoPhaseClock`** (`ext_nll=5.97`, `lemma_prec=0.167`, `lemma_F1=0.250`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=True`, `leak=False`, `rep4=0.000`): It says it may appear in the three people and his country, and at the case of a high million of its clients about it, those relatively by sing That was a soft of pull.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.24`, `lemma_prec=0.286`, `lemma_F1=0.444`, `ordered_F1=0.124`, `signed_ord_F1=0.000`, `dblV=True`, `leak=False`, `rep4=0.000`): It says it may pull the its clients of ads were those with a magazines doesn't he singapore case was appear to That about the three million people and relatively country for high.

### `[ptb_wsj_news]` Prompt: `"That doesn't appear to"`
- **Human Source (`ext_nll = 5.53`):** That doesn't appear to be the case in singapore a country of about three million people with a relatively high soft-drink consumption rate a key indicator of coke's success in a market.
- **`FactoredSpectral_C0`** (`ext_nll=6.69`, `lemma_prec=0.692`, `lemma_F1=0.600`, `ordered_F1=0.299`, `signed_ord_F1=0.299`, `dblV=False`, `leak=False`, `rep4=0.000`): That doesn't appear to be the case of his sing,apore three million by a country of about it, people, relatively the rate of his highink of soft wasdr to consumption.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.58`, `lemma_prec=0.833`, `lemma_F1=0.690`, `ordered_F1=0.267`, `signed_ord_F1=0.267`, `dblV=False`, `leak=False`, `rep4=0.000`): That doesn't appear to be the three million of about high, and co's no people key the country of success was a case of his sing, relatively byink to be soft.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.52`, `lemma_prec=0.933`, `lemma_F1=0.875`, `ordered_F1=0.705`, `signed_ord_F1=0.705`, `dblV=False`, `leak=False`, `rep4=0.000`): That doesn't appear to be the case with singapore and three million people about the country was relatively high for a soft rate of consumptioninkdr's, coke key success indicator.

### `[brown_science_learned]` Prompt: `"The soybean seed is"`
- **Human Source (`ext_nll = 5.27`):** The soybean seed is the most important leguminous food in the world.
- **`FactoredSpectral_C0`** (`ext_nll=6.72`, `lemma_prec=0.500`, `lemma_F1=0.600`, `ordered_F1=0.190`, `signed_ord_F1=0.190`, `dblV=False`, `leak=False`, `rep4=0.000`): The soybean seed is a most important for leg, and theumin ofous world, food.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.39`, `lemma_prec=0.400`, `lemma_F1=0.444`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): The soybean seed is a world of his most important to leg, foodous in theumin.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.87`, `lemma_prec=0.500`, `lemma_F1=0.600`, `ordered_F1=0.190`, `signed_ord_F1=0.190`, `dblV=False`, `leak=False`, `rep4=0.000`): The soybean seed is most important that leg ofous toumin world with a food.

### `[brown_science_learned]` Prompt: `"I think that my"`
- **Human Source (`ext_nll = 5.95`):** I think that my grandmother was not an impassioned gardener: she was too indulgent a lover of dogs and grandchildren.
- **`FactoredSpectral_C0`** (`ext_nll=4.41`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): I think that mya and the first season of a.
- **`Unordered_NoPhaseClock`** (`ext_nll=4.41`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): I think that mya and the first season of a.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=5.14`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): I think that my son and the other members of its genus because they were more likely to encounter white people as the default race.

### `[gutenberg_fiction]` Prompt: `"By this time, the"`
- **Human Source (`ext_nll = 6.06`):** By this time, the walk in the rain had reached Mrs.
- **`FactoredSpectral_C0`** (`ext_nll=6.60`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=1.000`, `signed_ord_F1=1.000`, `dblV=True`, `leak=False`, `rep4=0.000`): By this time, the walk of rain was a reached for Mrs.
- **`Unordered_NoPhaseClock`** (`ext_nll=7.22`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.500`, `signed_ord_F1=0.500`, `dblV=False`, `leak=False`, `rep4=0.000`): By this time, the rain of Mrs. walk reached.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.57`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=1.000`, `signed_ord_F1=1.000`, `dblV=False`, `leak=False`, `rep4=0.000`): By this time, the walk to rain reached Mrs.

### `[gutenberg_fiction]` Prompt: `"For Lima has taken"`
- **Human Source (`ext_nll = 6.57`):** For Lima has taken the white veil; and there is a higher horror in this whiteness of her woe.
- **`FactoredSpectral_C0`** (`ext_nll=6.44`, `lemma_prec=0.667`, `lemma_F1=0.667`, `ordered_F1=0.400`, `signed_ord_F1=0.400`, `dblV=True`, `leak=False`, `rep4=0.000`): For Lima has taken to the white and were there, veil of the higher this is a horror of whit her tooe.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.34`, `lemma_prec=0.500`, `lemma_F1=0.500`, `ordered_F1=0.133`, `signed_ord_F1=0.133`, `dblV=True`, `leak=False`, `rep4=0.000`): For Lima has taken to the white and were there, her horror of the higher this is aeness ofoe to whit.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=8.44`, `lemma_prec=0.667`, `lemma_F1=0.667`, `ordered_F1=0.400`, `signed_ord_F1=0.400`, `dblV=False`, `leak=False`, `rep4=0.000`): For Lima has taken there white veil of a higher this whit horror heroeeness.

## Seed `45612` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"Cynfarwy was a Christian"`
- **Human Source (`ext_nll = 4.59`):** Cynfarwy was a Christian in the 7th century about whom little is known.
- **`FactoredSpectral_C0`** (`ext_nll=6.04`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=1.000`, `signed_ord_F1=1.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Cynfarwy was a Christian and the 7th in his about whom were century by little known.
- **`Unordered_NoPhaseClock`** (`ext_nll=5.90`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.500`, `signed_ord_F1=0.500`, `dblV=False`, `leak=False`, `rep4=0.000`): Cynfarwy was a Christian and the little about 7th in his known for whom were century.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.86`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=1.000`, `signed_ord_F1=1.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Cynfarwy was a Christian 7th and about whom century little to the known.

### `[wt103_encyclopedia]` Prompt: `"Roberts also claimed the"`
- **Human Source (`ext_nll = 6.97`):** Roberts also claimed the track had defined her musical style. " Yo-Yo " is a 1950s-themed electropop and synthpop song in which Roberts sings about an undecided lover.
- **`FactoredSpectral_C0`** (`ext_nll=4.18`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Roberts also claimed the area of a way to be an important.
- **`Unordered_NoPhaseClock`** (`ext_nll=4.18`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Roberts also claimed the area of a way to be an important.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=4.72`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=True`, `leak=False`, `rep4=0.000`): Roberts also claimed the throne and showed a renewed interest in London fashion designer Marcia Crossroads Demonstration of the game was a commercial success and

### `[ptb_wsj_news]` Prompt: `"Unlike options on individual"`
- **Human Source (`ext_nll = 7.62`):** Unlike options on individual issues index options are settled only in cash and no stock is ever tendered.
- **`FactoredSpectral_C0`** (`ext_nll=6.29`, `lemma_prec=1.000`, `lemma_F1=0.727`, `ordered_F1=0.444`, `signed_ord_F1=0.444`, `dblV=False`, `leak=False`, `rep4=0.000`): Unlike options on individual and the no issues of his index, are not be the options of a settled at an only cash and were from his
- **`Unordered_NoPhaseClock`** (`ext_nll=6.38`, `lemma_prec=0.714`, `lemma_F1=0.714`, `ordered_F1=0.048`, `signed_ord_F1=0.048`, `dblV=False`, `leak=False`, `rep4=0.000`): Unlike options on individual and the no ever, are to be a stock of his only settled inered issues tend to index.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=5.87`, `lemma_prec=0.833`, `lemma_F1=0.769`, `ordered_F1=0.500`, `signed_ord_F1=0.500`, `dblV=False`, `leak=False`, `rep4=0.000`): Unlike options on individual without the issues with his are not options and the index settled at a stock only had to be an cash.

### `[ptb_wsj_news]` Prompt: `"Turkey has been fighting"`
- **Human Source (`ext_nll = 6.00`):** Turkey has been fighting its past for years and thus far has been only partially successful.
- **`FactoredSpectral_C0`** (`ext_nll=5.14`, `lemma_prec=1.000`, `lemma_F1=0.909`, `ordered_F1=0.720`, `signed_ord_F1=0.720`, `dblV=False`, `leak=False`, `rep4=0.000`): Turkey has been fighting in the past, and at the years of a its far to be thus by an has to be successful.
- **`Unordered_NoPhaseClock`** (`ext_nll=5.42`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.667`, `signed_ord_F1=0.667`, `dblV=False`, `leak=False`, `rep4=0.000`): Turkey has been fighting in the only to its past, and were far from his years in a successful of partially that he was an thus.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.22`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.867`, `signed_ord_F1=0.867`, `dblV=True`, `leak=False`, `rep4=0.000`): Turkey has been fighting for the past its years of far has a thus, he was at his only by successful with partially.

### `[brown_science_learned]` Prompt: `"Some of the New"`
- **Human Source (`ext_nll = 6.62`):** Some of the New York Philharmonic musicians who live in the suburbs spent yesterday morning digging themselves free from snow.
- **`FactoredSpectral_C0`** (`ext_nll=6.78`, `lemma_prec=0.571`, `lemma_F1=0.421`, `ordered_F1=0.115`, `signed_ord_F1=0.115`, `dblV=False`, `leak=False`, `rep4=0.000`): Some of the New and were Phil to be aharm of his York and at live on the musicians who wereonic by yesterday.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.59`, `lemma_prec=0.875`, `lemma_F1=0.700`, `ordered_F1=0.298`, `signed_ord_F1=0.298`, `dblV=False`, `leak=False`, `rep4=0.000`): Some of the New who is free to his live and were spent by themselves, yesterday the morning of his Phil to be snow.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=5.98`, `lemma_prec=1.000`, `lemma_F1=0.957`, `ordered_F1=0.843`, `signed_ord_F1=0.843`, `dblV=True`, `leak=False`, `rep4=0.000`): Some of the New York Philharmonic who was live on the musicians spent yesterday, suburbs of morning free themselves from the snow.

### `[brown_science_learned]` Prompt: `"Here a variety of"`
- **Human Source (`ext_nll = 8.16`):** Here a variety of meanings and emotions are concentrated, or reduced, in their communicative expression, to some comparatively simple-seeming verbal or nonverbal statement.
- **`FactoredSpectral_C0`** (`ext_nll=4.70`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Here a variety of the last season was an old man, and at the United were not make a.
- **`Unordered_NoPhaseClock`** (`ext_nll=4.70`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Here a variety of the last season was an old man, and at the United were not make a.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=4.05`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Here a variety of reasons that are not included in the final days leading up to it.

### `[gutenberg_fiction]` Prompt: `"The worst of it"`
- **Human Source (`ext_nll = 5.70`):** The worst of it was there wasn't another tree near enough for him to jump to.
- **`FactoredSpectral_C0`** (`ext_nll=5.70`, `lemma_prec=1.000`, `lemma_F1=0.727`, `ordered_F1=0.370`, `signed_ord_F1=0.370`, `dblV=False`, `leak=False`, `rep4=0.000`): The worst of it, and at the no wasn to be a there were an tree of his another, and at the near.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.03`, `lemma_prec=1.000`, `lemma_F1=0.923`, `ordered_F1=0.556`, `signed_ord_F1=0.556`, `dblV=False`, `leak=False`, `rep4=0.000`): The worst of it, and at the no wasn to be a tree of his jump, another with an enough in the near.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=5.38`, `lemma_prec=0.875`, `lemma_F1=0.933`, `ordered_F1=0.776`, `signed_ord_F1=0.776`, `dblV=False`, `leak=False`, `rep4=0.000`): The worst of it without a there wasn't tree and another in the near enough to be a jump that he was an him.

### `[gutenberg_fiction]` Prompt: `"Clayton swung into the"`
- **Human Source (`ext_nll = 7.21`):** Clayton swung into the saddle and whacked the stallion's rump.
- **`FactoredSpectral_C0`** (`ext_nll=6.86`, `lemma_prec=0.200`, `lemma_F1=0.222`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Clayton swung into the wh of his saddle, stall to beacked by aion of's, and at theump.
- **`Unordered_NoPhaseClock`** (`ext_nll=7.70`, `lemma_prec=0.200`, `lemma_F1=0.222`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Clayton swung into the wh of's, and were stall toump a saddle ofacked byion.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=8.33`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Clayton swung into the wh saddleion and stallacked by a's,ump.
