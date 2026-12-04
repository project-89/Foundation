# Stage S21 (`d461_pure_physics_language3_v7`) — Uncherrypicked 4-Domain Speech Gallery (test_sealed)

Captures **`16` of `320`** stored-episode continuations (`2` deterministic first seeds × `8` prompts = `2` per domain across ALL 4 external public benchmark domains: `wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Source-Blind OOS Human & Shuffled-Human `gram_fidelity`**, `GGS = signed_ord_F1 * gram_fidelity`, `syn_pmi`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `46111` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"Hervey's behaviour towards the"`
- **Human Source (`ext_nll = 5.21`, `oos_gram_fid = 0.974`, `shuffled_gram_fid = 0.059`):** Hervey's behaviour towards the Welsh seems to have contributed to his expulsion from his see.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.289`, `syn_pmi=+0.15`, `lemma_F1=0.889`, `ext_nll=6.42`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Hervey's behaviour towards the Welsh of not contributed to a expulsion of the see.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.421`, `syn_pmi=-0.03`, `lemma_F1=0.889`, `ext_nll=6.96`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Hervey's behaviour towards the Welsh of not see it is a contributed of expulsion.
- **`OD_SlotDump`** (`ggs=0.015`, `signed_ord_F1=0.600`, `gram_fid=0.026`, `syn_pmi=-0.66`, `lemma_F1=0.800`, `ext_nll=10.89`, `bpe=True`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Hervey's behaviour towards thevey's Welsh contributed expulsion see
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.289`, `syn_pmi=+0.15`, `lemma_F1=0.889`, `ext_nll=6.42`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Hervey's behaviour towards the Welsh of not contributed to a expulsion of the see.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.404`, `syn_pmi=+0.61`, `lemma_F1=0.800`, `ext_nll=7.34`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Hervey's behaviour towards the Welsh without contributed to a expulsion see.

### `[wt103_encyclopedia]` Prompt: `"The song is built"`
- **Human Source (`ext_nll = 6.46`, `oos_gram_fid = 0.986`, `shuffled_gram_fid = 0.705`):** The song is built around prominent acoustic and electric guitar riffs with accompanying up-tempo drumming.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The song is built
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The song is built
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The song is built
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The song is built
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The song is built

### `[ptb_wsj_news]` Prompt: `"The net interest margin"`
- **Human Source (`ext_nll = 6.55`, `oos_gram_fid = 0.823`, `shuffled_gram_fid = 0.074`):** The net interest margin the difference between the bank's cost of funds and what it receives as interest payments improved in the quarter as did certain areas of wholesale banking.
- **`FactoredSpectral_C0`** (`ggs=0.251`, `signed_ord_F1=0.370`, `gram_fid=0.677`, `syn_pmi=+0.56`, `lemma_F1=0.667`, `ext_nll=6.11`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The net interest margin of the difference between her bank's cost, and a funds of what was to be receives by two or a payments.
- **`Unordered_NoPhaseClock`** (`ggs=0.119`, `signed_ord_F1=0.314`, `gram_fid=0.379`, `syn_pmi=+0.34`, `lemma_F1=0.857`, `ext_nll=6.87`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The net interest margin between what is improved did bank's areas, and certain difference of funds were receives by quarter of the cost of his interest.
- **`OD_SlotDump`** (`ggs=0.470`, `signed_ord_F1=1.000`, `gram_fid=0.470`, `syn_pmi=+0.08`, `lemma_F1=1.000`, `ext_nll=9.68`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The net interest margin difference between bank's cost funds what receives payments improved quarter did certain areas wholesale banking
- **`ValTuned_ArgmaxKNN`** (`ggs=0.251`, `signed_ord_F1=0.370`, `gram_fid=0.677`, `syn_pmi=+0.56`, `lemma_F1=0.667`, `ext_nll=6.11`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The net interest margin of the difference between her bank's cost, and a funds of what was to be receives by two or a payments.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.257`, `signed_ord_F1=0.596`, `gram_fid=0.431`, `syn_pmi=+0.74`, `lemma_F1=0.800`, `ext_nll=6.36`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The net interest margin of the difference between a bank's cost and was an funds what receives a interest payments to improved by the quarter did.

### `[ptb_wsj_news]` Prompt: `"I just stopped by"`
- **Human Source (`ext_nll = 5.95`, `oos_gram_fid = 0.345`, `shuffled_gram_fid = 0.425`):** I just stopped by to see how much i would have lost.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.638`, `syn_pmi=+0.46`, `lemma_F1=1.000`, `ext_nll=6.10`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I just stopped by no see how the much of his lost.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.342`, `syn_pmi=+0.35`, `lemma_F1=1.000`, `ext_nll=5.78`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I just stopped by no see how the lost to be much just a two or his first of the just that he was just to be.
- **`OD_SlotDump`** (`ggs=0.887`, `signed_ord_F1=1.000`, `gram_fid=0.887`, `syn_pmi=+1.29`, `lemma_F1=1.000`, `ext_nll=7.19`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I just stopped by see how much lost
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.638`, `syn_pmi=+0.46`, `lemma_F1=1.000`, `ext_nll=6.10`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I just stopped by no see how the much of his lost.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.842`, `syn_pmi=+1.08`, `lemma_F1=1.000`, `ext_nll=5.61`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I just stopped by no see how much of the lost.

### `[brown_learned_nonfiction]` Prompt: `"One of these is"`
- **Human Source (`ext_nll = 7.34`, `oos_gram_fid = 0.171`, `shuffled_gram_fid = 0.048`):** One of these is the solidarity and the confidential relationship of marriage.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): One of these is
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): One of these is
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): One of these is
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): One of these is
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): One of these is

### `[brown_learned_nonfiction]` Prompt: `"There were fences in"`
- **Human Source (`ext_nll = 5.89`, `oos_gram_fid = 0.810`, `shuffled_gram_fid = 0.096`):** There were fences in the old days when we were children.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.503`, `syn_pmi=+0.16`, `lemma_F1=1.000`, `ext_nll=6.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There were fences in the old days when not a children.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.388`, `syn_pmi=-0.10`, `lemma_F1=1.000`, `ext_nll=5.92`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There were fences in the old when not a children of the days.
- **`OD_SlotDump`** (`ggs=0.479`, `signed_ord_F1=1.000`, `gram_fid=0.479`, `syn_pmi=+0.10`, `lemma_F1=1.000`, `ext_nll=7.98`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There were fences in old days when children
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.503`, `syn_pmi=+0.16`, `lemma_F1=1.000`, `ext_nll=6.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There were fences in the old days when not a children.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.375`, `syn_pmi=-0.13`, `lemma_F1=1.000`, `ext_nll=7.47`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There were fences in old days when not children.

### `[gutenberg_fiction]` Prompt: `"That's well done, Wheeler;"`
- **Human Source (`ext_nll = 7.52`, `oos_gram_fid = 0.204`, `shuffled_gram_fid = 0.133`):** That's well done, Wheeler; fight the by-battle there with Bursal.
- **`FactoredSpectral_C0`** (`ggs=0.554`, `signed_ord_F1=1.000`, `gram_fid=0.554`, `syn_pmi=+0.27`, `lemma_F1=1.000`, `ext_nll=6.43`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That's well done, Wheeler; the fight of battle there is a Bursal.
- **`Unordered_NoPhaseClock`** (`ggs=0.135`, `signed_ord_F1=0.333`, `gram_fid=0.404`, `syn_pmi=+1.21`, `lemma_F1=1.000`, `ext_nll=4.86`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That's well done, Wheeler; there is a battle of Bursal and the battle of his fight for a fight, and by the fight was to have an
- **`OD_SlotDump`** (`ggs=0.068`, `signed_ord_F1=1.000`, `gram_fid=0.068`, `syn_pmi=-0.54`, `lemma_F1=1.000`, `ext_nll=9.09`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That's well done, Wheeler;'s fight battle there Bursal
- **`ValTuned_ArgmaxKNN`** (`ggs=0.554`, `signed_ord_F1=1.000`, `gram_fid=0.554`, `syn_pmi=+0.27`, `lemma_F1=1.000`, `ext_nll=6.43`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That's well done, Wheeler; the fight of battle there is a Bursal.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.439`, `signed_ord_F1=1.000`, `gram_fid=0.439`, `syn_pmi=+0.01`, `lemma_F1=1.000`, `ext_nll=7.11`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): That's well done, Wheeler; and fight the battle there Bursal.

### `[gutenberg_fiction]` Prompt: `"The boy ran with"`
- **Human Source (`ext_nll = 6.12`, `oos_gram_fid = 0.738`, `shuffled_gram_fid = 0.049`):** The boy ran with the letter to the post-office.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The boy ran with
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The boy ran with
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The boy ran with
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The boy ran with
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The boy ran with

## Seed `46112` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"The polar angle θ"`
- **Human Source (`ext_nll = 5.70`, `oos_gram_fid = 0.973`, `shuffled_gram_fid = 0.295`):** The polar angle θ is ambiguous since any integer multiple of 2π could be added to θ without changing the location of the point.
- **`FactoredSpectral_C0`** (`ggs=0.093`, `signed_ord_F1=0.261`, `gram_fid=0.357`, `syn_pmi=+0.26`, `lemma_F1=0.571`, `ext_nll=6.46`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The polar angle θ not from the ambiguous of his since any integer and multiple 2 could, with the first two could have a really could.
- **`Unordered_NoPhaseClock`** (`ggs=0.177`, `signed_ord_F1=0.375`, `gram_fid=0.472`, `syn_pmi=+0.97`, `lemma_F1=0.941`, `ext_nll=5.94`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The polar angle θ 2 could not any point of the multiple since changing and added a point of his ambiguous and integer location at the location of his first
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.684`, `syn_pmi=+0.58`, `lemma_F1=0.941`, `ext_nll=9.04`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The polar angle θ ambiguous since any integer multiple 2π could added changing location point
- **`ValTuned_ArgmaxKNN`** (`ggs=0.093`, `signed_ord_F1=0.261`, `gram_fid=0.357`, `syn_pmi=+0.26`, `lemma_F1=0.571`, `ext_nll=6.46`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The polar angle θ not from the ambiguous of his since any integer and multiple 2 could, with the first two could have a really could.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.273`, `syn_pmi=+0.96`, `lemma_F1=0.364`, `ext_nll=5.27`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The polar angle θ without a ambiguous since any of his or her any and was the first to any who are at any of its two.

### `[wt103_encyclopedia]` Prompt: `"At the time, NY"`
- **Human Source (`ext_nll = 5.48`, `oos_gram_fid = 0.558`, `shuffled_gram_fid = 0.203`):** At the time, NY 17 was routed along an at-grade highway that paralleled the future routing of the Southern Tier Expressway to the north and west.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): At the time, NY
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): At the time, NY
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): At the time, NY
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): At the time, NY
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): At the time, NY

### `[ptb_wsj_news]` Prompt: `"The numbers suggest that"`
- **Human Source (`ext_nll = 6.35`, `oos_gram_fid = 0.865`, `shuffled_gram_fid = 0.101`):** The numbers suggest that the housing industry is still suffering the effects of the federal reserve's battle against inflation.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The numbers suggest that
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The numbers suggest that
- **`OD_SlotDump`** (`ggs=0.564`, `signed_ord_F1=1.000`, `gram_fid=0.564`, `syn_pmi=+0.29`, `lemma_F1=1.000`, `ext_nll=9.20`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The numbers suggest that housing industry still suffering effects federal reserve's battle against inflation
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The numbers suggest that
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The numbers suggest that

### `[ptb_wsj_news]` Prompt: `"Although mr. hastings had"`
- **Human Source (`ext_nll = 6.47`, `oos_gram_fid = 0.611`, `shuffled_gram_fid = 0.154`):** Although mr. hastings had been acquitted by a jury lawmakers handling the prosecution in congress had argued that the purpose of impeachment isn't to punish an individual.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Although mr. hastings had
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Although mr. hastings had
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Although mr. hastings had
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Although mr. hastings had
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Although mr. hastings had

### `[brown_learned_nonfiction]` Prompt: `"Text reading is terminated"`
- **Human Source (`ext_nll = 6.30`, `oos_gram_fid = 0.835`, `shuffled_gram_fid = 0.082`):** Text reading is terminated when a pre-determined number of forms have been stored in the text-form list.
- **`FactoredSpectral_C0`** (`ggs=0.353`, `signed_ord_F1=1.000`, `gram_fid=0.353`, `syn_pmi=+0.39`, `lemma_F1=1.000`, `ext_nll=6.30`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Text reading is terminated when the pre determined number forms of his stored and text is a form of the list.
- **`Unordered_NoPhaseClock`** (`ggs=0.582`, `signed_ord_F1=0.733`, `gram_fid=0.794`, `syn_pmi=+0.90`, `lemma_F1=1.000`, `ext_nll=5.74`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Text reading is terminated when the number of pre forms determined by a list of his text and stored at the form.
- **`OD_SlotDump`** (`ggs=0.140`, `signed_ord_F1=1.000`, `gram_fid=0.140`, `syn_pmi=-0.86`, `lemma_F1=1.000`, `ext_nll=10.02`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Text reading is terminated when pre determined number forms stored text form list
- **`ValTuned_ArgmaxKNN`** (`ggs=0.353`, `signed_ord_F1=1.000`, `gram_fid=0.353`, `syn_pmi=+0.39`, `lemma_F1=1.000`, `ext_nll=6.30`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Text reading is terminated when the pre determined number forms of his stored and text is a form of the list.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.207`, `signed_ord_F1=1.000`, `gram_fid=0.207`, `syn_pmi=-0.60`, `lemma_F1=1.000`, `ext_nll=8.24`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Text reading is terminated when pre determined number forms of the stored text was form list.

### `[brown_learned_nonfiction]` Prompt: `"Suddenly, however, their posture"`
- **Human Source (`ext_nll = 6.08`, `oos_gram_fid = 0.540`, `shuffled_gram_fid = 0.155`):** Suddenly, however, their posture changed and the game ended.
- **`FactoredSpectral_C0`** (`ggs=0.337`, `signed_ord_F1=1.000`, `gram_fid=0.337`, `syn_pmi=-0.23`, `lemma_F1=1.000`, `ext_nll=6.54`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Suddenly, however, their posture of the changed game ended.
- **`Unordered_NoPhaseClock`** (`ggs=0.471`, `signed_ord_F1=0.667`, `gram_fid=0.706`, `syn_pmi=+0.64`, `lemma_F1=1.000`, `ext_nll=5.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Suddenly, however, their posture of the game was changed to a two or two ended.
- **`OD_SlotDump`** (`ggs=0.779`, `signed_ord_F1=1.000`, `gram_fid=0.779`, `syn_pmi=+0.85`, `lemma_F1=1.000`, `ext_nll=7.72`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Suddenly, however, their posture changed game ended
- **`ValTuned_ArgmaxKNN`** (`ggs=0.337`, `signed_ord_F1=1.000`, `gram_fid=0.337`, `syn_pmi=-0.23`, `lemma_F1=1.000`, `ext_nll=6.54`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Suddenly, however, their posture of the changed game ended.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.466`, `signed_ord_F1=1.000`, `gram_fid=0.466`, `syn_pmi=+0.33`, `lemma_F1=1.000`, `ext_nll=7.20`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Suddenly, however, their posture changed game ended. The?

### `[gutenberg_fiction]` Prompt: `"He thought the morning"`
- **Human Source (`ext_nll = 6.18`, `oos_gram_fid = 0.898`, `shuffled_gram_fid = 0.245`):** He thought the morning would never come; but when it was day, when he heard the birds sing, and saw everything look cheerful as usual, he felt still more miserable.
- **`FactoredSpectral_C0`** (`ggs=0.491`, `signed_ord_F1=0.596`, `gram_fid=0.824`, `syn_pmi=+1.01`, `lemma_F1=0.818`, `ext_nll=5.46`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He thought the morning of not come when a day and when the birds of his heard, and sing everything is also saw a look of the usual.
- **`Unordered_NoPhaseClock`** (`ggs=0.234`, `signed_ord_F1=0.303`, `gram_fid=0.773`, `syn_pmi=+0.83`, `lemma_F1=0.700`, `ext_nll=5.48`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He thought the morning of more still when not come to a day and felt when the birds of his usual, and saw a look of the usual.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.462`, `syn_pmi=+0.07`, `lemma_F1=0.960`, `ext_nll=9.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He thought the morning come when day when heard birds sing saw everything look cheerful usual felt still more miserable
- **`ValTuned_ArgmaxKNN`** (`ggs=0.491`, `signed_ord_F1=0.596`, `gram_fid=0.824`, `syn_pmi=+1.01`, `lemma_F1=0.818`, `ext_nll=5.46`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He thought the morning of not come when a day and when the birds of his heard, and sing everything is also saw a look of the usual.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.143`, `signed_ord_F1=0.662`, `gram_fid=0.216`, `syn_pmi=+0.31`, `lemma_F1=0.833`, `ext_nll=6.96`, `bpe=False`, `dblV=True`, `clash=True`, `leak=False`, `rep4=0.000`): He thought the morning without come when a day when birds and heard the sing saw everything is an at his look cheerful and has a usual.

### `[gutenberg_fiction]` Prompt: `"Maurice had put his"`
- **Human Source (`ext_nll = 5.04`, `oos_gram_fid = 0.954`, `shuffled_gram_fid = 0.203`):** Maurice had put his tulip, which was beginning to blow, in a flower-pot, on the top of the wall, in hopes that his friend Arthur would see it from day to day.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Maurice had put his
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Maurice had put his
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Maurice had put his
- **`ValTuned_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Maurice had put his
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `syn_pmi=-3.00`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Maurice had put his
