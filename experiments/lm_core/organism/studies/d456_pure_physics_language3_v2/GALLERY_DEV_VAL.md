# Stage S16 (`d456_pure_physics_language3_v2`) — Uncherrypicked 4-Domain Speech Gallery

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`) verbatim from the first two confirmatory seeds (`rows[:2]`). Every example shows human reference NLL alongside generated NLL, unordered lemma F1, and **polarity-signed ordered propositional pair F1 (`signed_ord_f1`)**.

## Seed `45601` (`val_dev`)

### `[wt103_encyclopedia]` Prompt: `"Tropical Storm Lester was"`
- **Human Source (`ext_nll = 4.84`):** Tropical Storm Lester was a weak tropical storm that paralleled the Mexican coastline in October 2004.
- **`FactoredSpectral_C0`** (`ext_nll=5.87`, `lemma_prec=1.000`, `lemma_F1=0.286`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Tropical Storm Lester was the storm of his weak, and at the storm of a he is an tropical to be for his tropical.
- **`Unordered_NoPhaseClock`** (`ext_nll=7.12`, `lemma_prec=0.571`, `lemma_F1=0.615`, `ordered_F1=0.278`, `signed_ord_F1=0.278`, `dblV=False`, `leak=False`, `rep4=0.000`): Tropical Storm Lester was the March of that weak, Mexican a tropicalled for 2004 and at the storm of coastline was paralle.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.09`, `lemma_prec=1.000`, `lemma_F1=0.286`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Tropical Storm Lester was the weak and the storm was at that storm in a by an tropical and his for The tropical at a.

### `[wt103_encyclopedia]` Prompt: `"Originally writing for movies"`
- **Human Source (`ext_nll = 5.67`):** Originally writing for movies and television, he later moved into composing for video games.
- **`FactoredSpectral_C0`** (`ext_nll=5.58`, `lemma_prec=1.000`, `lemma_F1=0.909`, `ordered_F1=0.640`, `signed_ord_F1=0.640`, `dblV=True`, `leak=False`, `rep4=0.000`): Originally writing for movies and the later on a television and at the composing of that moved to be an into games were a.
- **`Unordered_NoPhaseClock`** (`ext_nll=5.97`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.800`, `signed_ord_F1=0.800`, `dblV=False`, `leak=False`, `rep4=0.000`): Originally writing for movies and the later moved to his television and at the video of a composing, into games.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.34`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.867`, `signed_ord_F1=0.867`, `dblV=True`, `leak=False`, `rep4=0.000`): Originally writing for movies and the later that television into a moved composing games were to be an video.

### `[ptb_wsj_news]` Prompt: `"I will be the"`
- **Human Source (`ext_nll = 5.78`):** I will be the first to agree that there is much to be found wrong with modern movie making.
- **`FactoredSpectral_C0`** (`ext_nll=6.51`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.800`, `signed_ord_F1=0.800`, `dblV=True`, `leak=False`, `rep4=0.000`): I will be the first there were a much agree to modern found in his wrong, making movie.
- **`Unordered_NoPhaseClock`** (`ext_nll=5.42`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.400`, `signed_ord_F1=0.400`, `dblV=True`, `leak=False`, `rep4=0.000`): I will be the first found in a movie of making much of his wrong, and at the modern agree to be there, or.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.41`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.800`, `signed_ord_F1=0.800`, `dblV=True`, `leak=False`, `rep4=0.000`): I will be the first there much agree to modern found on wrong with making movie.

### `[ptb_wsj_news]` Prompt: `"The group also is"`
- **Human Source (`ext_nll = 7.21`):** The group also is engaged in talks with third parties regarding obtaining financing to buy more shares but no agreements have yet been reached the filing said.
- **`FactoredSpectral_C0`** (`ext_nll=4.55`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): The group also is a way of his career and at the United were not know that he was a.
- **`Unordered_NoPhaseClock`** (`ext_nll=4.55`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): The group also is a way of his career and at the United were not know that he was a.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=3.92`, `lemma_prec=0.000`, `lemma_F1=0.000`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): The group also is a very good and evil overlord of Northumbria was a member of the team until his death at age.

### `[brown_science_learned]` Prompt: `"The authority for the"`
- **Human Source (`ext_nll = 6.57`):** The authority for the program was renewed several times until the vocational rehabilitation program was made permanent as Title 5, of the Social Security Act in 1935.
- **`FactoredSpectral_C0`** (`ext_nll=6.43`, `lemma_prec=1.000`, `lemma_F1=0.632`, `ordered_F1=0.237`, `signed_ord_F1=0.237`, `dblV=False`, `leak=False`, `rep4=0.000`): The authority for the times of his program, and were several renewed until the program of a vocational of that he was an rehabilitation.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.22`, `lemma_prec=1.000`, `lemma_F1=0.700`, `ordered_F1=0.202`, `signed_ord_F1=0.202`, `dblV=False`, `leak=False`, `rep4=0.000`): The authority for the 5 times, and were from his program until the several made of Security and were renewed by a permanent of that.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.33`, `lemma_prec=1.000`, `lemma_F1=0.870`, `ordered_F1=0.650`, `signed_ord_F1=0.650`, `dblV=False`, `leak=False`, `rep4=0.000`): The authority for the program was several times that renewed his until the program and rehabilitation of the vocational made 5 permanent Title 1935 to.

### `[brown_science_learned]` Prompt: `"Another identity crisis confronting"`
- **Human Source (`ext_nll = 8.42`):** Another identity crisis confronting the adolescent involves anticipation of achievement vs. work-paralysis.
- **`FactoredSpectral_C0`** (`ext_nll=6.88`, `lemma_prec=1.000`, `lemma_F1=0.909`, `ordered_F1=0.720`, `signed_ord_F1=0.720`, `dblV=False`, `leak=False`, `rep4=0.000`): Another identity crisis confronting the adolescent of a involves, vs to be achievement in anticipation of work.
- **`Unordered_NoPhaseClock`** (`ext_nll=7.20`, `lemma_prec=0.714`, `lemma_F1=0.769`, `ordered_F1=0.056`, `signed_ord_F1=0.056`, `dblV=False`, `leak=False`, `rep4=0.000`): Another identity crisis confronting the work of his achievement, vs to be involves in anticipation ofpar adolescent Owner.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=8.66`, `lemma_prec=0.800`, `lemma_F1=0.727`, `ordered_F1=0.480`, `signed_ord_F1=0.480`, `dblV=False`, `leak=False`, `rep4=0.000`): Another identity crisis confronting the adolescent involves vs anticipation and was a achievement in workparagine.

### `[gutenberg_fiction]` Prompt: `"Some lavender drops, however,"`
- **Human Source (`ext_nll = 5.94`):** Some lavender drops, however, which she was at length persuaded to take, were of use; and from that time till Mrs.
- **`FactoredSpectral_C0`** (`ext_nll=5.32`, `lemma_prec=1.000`, `lemma_F1=0.923`, `ordered_F1=0.722`, `signed_ord_F1=0.722`, `dblV=False`, `leak=False`, `rep4=0.000`): Some lavender drops, however, as the she which was persuaded by a length of use for take time to Mrs.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.13`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.429`, `signed_ord_F1=0.429`, `dblV=False`, `leak=False`, `rep4=0.000`): Some lavender drops, however, as the time of his use of a she persuaded to be till in an take which, Mrs length.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=7.17`, `lemma_prec=1.000`, `lemma_F1=1.000`, `ordered_F1=0.762`, `signed_ord_F1=0.762`, `dblV=False`, `leak=False`, `rep4=0.000`): Some lavender drops, however, the which were to be a she take use length persuaded time in Mrs till.

### `[gutenberg_fiction]` Prompt: `"Brannon timed it so"`
- **Human Source (`ext_nll = 4.76`):** Brannon timed it so that they rode in an hour after nightfall.
- **`FactoredSpectral_C0`** (`ext_nll=6.53`, `lemma_prec=0.500`, `lemma_F1=0.571`, `ordered_F1=0.222`, `signed_ord_F1=0.222`, `dblV=False`, `leak=False`, `rep4=0.000`): Brannon timed it so they rode the hour of after night, and werefall.
- **`Unordered_NoPhaseClock`** (`ext_nll=6.10`, `lemma_prec=0.400`, `lemma_F1=0.500`, `ordered_F1=0.154`, `signed_ord_F1=0.154`, `dblV=False`, `leak=False`, `rep4=0.000`): Brannon timed it so they rode the night of hisfall and were from a hour of that after an important.
- **`Hybrid_DisclosedMKN4`** (`ext_nll=6.38`, `lemma_prec=0.500`, `lemma_F1=0.571`, `ordered_F1=0.000`, `signed_ord_F1=0.000`, `dblV=False`, `leak=False`, `rep4=0.000`): Brannon timed it so they after the hour of rode to befall night.

## Seed `45602` (`val_dev`)
