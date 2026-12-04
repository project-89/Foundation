# Stage S18 (`d458_pure_physics_language3_v4`) — Uncherrypicked 4-Domain Speech Gallery (val_dev)

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `45801` (`val_dev`)

### `[wt103_encyclopedia]` Prompt: `"The Royal Gold Cup"`
- **Human Source (`ext_nll = 6.51`):** The Royal Gold Cup or Saint Agnes Cup is a solid gold covered cup lavishly decorated with enamel and pearls.
- **`FactoredSpectral_C0`** (`ggs=0.418`, `signed_ord_F1=0.526`, `gram_fid=0.794`, `lemma_F1=0.769`, `ext_nll=5.50`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Royal Gold Cup and Saint Agnes Cup was a solid of covered by her to be a gold, and their first cup of an lavishly.
- **`Unordered_NoPhaseClock`** (`ggs=0.100`, `signed_ord_F1=0.286`, `gram_fid=0.350`, `lemma_F1=0.750`, `ext_nll=6.47`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Royal Gold Cup and covered by a solid of Saint enamel Cup Agnes decorated to be a gold, and their first pear of lav.
- **`OD_SlotDump`** (`ggs=0.282`, `signed_ord_F1=1.000`, `gram_fid=0.282`, `lemma_F1=1.000`, `ext_nll=7.49`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Royal Gold Cup Saint Agnes solid gold covered cup lavishly decorated enamel pearls
- **`Hybrid_DisclosedMKN4`** (`ggs=0.014`, `signed_ord_F1=0.065`, `gram_fid=0.224`, `lemma_F1=0.364`, `ext_nll=5.02`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Royal Gold Cup and a two or Saint Agnes in the first ever to be an all but one of her by its very.

### `[wt103_encyclopedia]` Prompt: `"Sängerfest, also Sängerbund-Fest, Sängerfeste,"`
- **Human Source (`ext_nll = 7.69`):** Sängerfest, also Sängerbund-Fest, Sängerfeste, or Saengerfest, meaning singer festival, is a competition of Sängerbunds, or singer groups, with prizes for the best group or groups.
- **`FactoredSpectral_C0`** (`ggs=0.493`, `signed_ord_F1=0.526`, `gram_fid=0.936`, `lemma_F1=0.769`, `ext_nll=8.34`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sängerfest, also Sängerbund-Fest, Sängerfeste, and the Fest of Saengerfest was meaning to singer festival competition.
- **`Unordered_NoPhaseClock`** (`ggs=0.193`, `signed_ord_F1=0.211`, `gram_fid=0.919`, `lemma_F1=0.769`, `ext_nll=8.38`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sängerfest, also Sängerbund-Fest, Sängerfeste, and competition meaning of the singer was Saengerfest Fest festival.
- **`OD_SlotDump`** (`ggs=0.048`, `signed_ord_F1=0.526`, `gram_fid=0.092`, `lemma_F1=0.769`, `ext_nll=9.40`, `bpe=True`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sängerfest, also Sängerbund-Fest, Sängerfeste,ängerfestängerbund Festängerfeste Saengerfest meaning singer festival competition
- **`Hybrid_DisclosedMKN4`** (`ggs=0.096`, `signed_ord_F1=0.176`, `gram_fid=0.545`, `lemma_F1=0.500`, `ext_nll=6.34`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sängerfest, also Sängerbund-Fest, Sängerfeste, the two of his first ever to be a very Fest in Saengerfest and meaning to an all singer who is.

### `[ptb_wsj_news]` Prompt: `"The case for owning"`
- **Human Source (`ext_nll = 6.39`):** The case for owning stocks over the long-term is compelling.
- **`FactoredSpectral_C0`** (`ggs=0.350`, `signed_ord_F1=1.000`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=6.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The case for owning and his first stocks over long term of a compelling.
- **`Unordered_NoPhaseClock`** (`ggs=0.175`, `signed_ord_F1=0.500`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=6.62`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The case for owning over long term of his compelling and stocks.
- **`OD_SlotDump`** (`ggs=0.188`, `signed_ord_F1=1.000`, `gram_fid=0.188`, `lemma_F1=1.000`, `ext_nll=8.27`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The case for owning stocks over long term compelling
- **`Hybrid_DisclosedMKN4`** (`ggs=0.904`, `signed_ord_F1=1.000`, `gram_fid=0.904`, `lemma_F1=1.000`, `ext_nll=5.67`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The case for owning a very, very first in the stocks have over long term as his two to be compelling.

### `[ptb_wsj_news]` Prompt: `"From a financial standpoint"`
- **Human Source (`ext_nll = 6.38`):** From a financial standpoint the boom couldn't come at a better time.
- **`FactoredSpectral_C0`** (`ggs=0.253`, `signed_ord_F1=0.750`, `gram_fid=0.337`, `lemma_F1=0.889`, `ext_nll=6.97`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From a financial standpoint of not be boom in the come better time.
- **`Unordered_NoPhaseClock`** (`ggs=0.038`, `signed_ord_F1=0.125`, `gram_fid=0.302`, `lemma_F1=0.889`, `ext_nll=7.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From a financial standpoint of time, not come better boom.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.081`, `lemma_F1=0.889`, `ext_nll=10.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From a financial standpoint boom come better time
- **`Hybrid_DisclosedMKN4`** (`ggs=0.149`, `signed_ord_F1=0.182`, `gram_fid=0.819`, `lemma_F1=0.571`, `ext_nll=5.44`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): From a financial standpoint not for the first two or by his un is also in the I and his two or at a boom in which come.

### `[brown_learned_nonfiction]` Prompt: `"In instances where both"`
- **Human Source (`ext_nll = 6.67`):** In instances where both of these are persons or firms with integrity, the situation is ideal.
- **`FactoredSpectral_C0`** (`ggs=0.624`, `signed_ord_F1=1.000`, `gram_fid=0.624`, `lemma_F1=1.000`, `ext_nll=6.08`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): In instances where both these are the persons of his firms and integrity, and was a situation of their ideal.
- **`Unordered_NoPhaseClock`** (`ggs=0.105`, `signed_ord_F1=0.300`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=6.65`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In instances where both these firms and ideal situation of the integrity of his persons.
- **`OD_SlotDump`** (`ggs=0.099`, `signed_ord_F1=1.000`, `gram_fid=0.099`, `lemma_F1=1.000`, `ext_nll=9.97`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In instances where both these persons firms integrity situation ideal
- **`Hybrid_DisclosedMKN4`** (`ggs=0.129`, `signed_ord_F1=0.182`, `gram_fid=0.709`, `lemma_F1=0.571`, `ext_nll=5.41`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In instances where both the first and was a very these persons from her, or by the firms have also been a very to I.

### `[brown_learned_nonfiction]` Prompt: `"No page seems to"`
- **Human Source (`ext_nll = 5.82`):** No page seems to be complete without the statement of at least one unproved generalization.
- **`FactoredSpectral_C0`** (`ggs=0.480`, `signed_ord_F1=0.480`, `gram_fid=1.000`, `lemma_F1=0.727`, `ext_nll=5.75`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): No page seems to avoid the complete and his statement is least in the generalization.
- **`Unordered_NoPhaseClock`** (`ggs=0.048`, `signed_ord_F1=0.160`, `gram_fid=0.300`, `lemma_F1=0.727`, `ext_nll=6.66`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): No page seems to avoid the statement of generalization and least complete.
- **`OD_SlotDump`** (`ggs=0.061`, `signed_ord_F1=0.571`, `gram_fid=0.106`, `lemma_F1=0.800`, `ext_nll=8.97`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): No page seems to complete statement least generalization
- **`Hybrid_DisclosedMKN4`** (`ggs=0.374`, `signed_ord_F1=0.480`, `gram_fid=0.779`, `lemma_F1=0.727`, `ext_nll=4.76`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): No page seems to avoid the complete with a statement that he was in his first two or by the least, which I was very generalization.

### `[gutenberg_fiction]` Prompt: `"But, alas! there were"`
- **Human Source (`ext_nll = 6.43`):** But, alas! there were very different thoughts to succeed.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.54`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But, alas! there were not different in the thoughts of his first succeed.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.912`, `lemma_F1=1.000`, `ext_nll=7.14`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But, alas! there were not succeed different thoughts.
- **`OD_SlotDump`** (`ggs=0.269`, `signed_ord_F1=1.000`, `gram_fid=0.269`, `lemma_F1=1.000`, `ext_nll=9.85`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But, alas! there were different thoughts succeed
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.492`, `lemma_F1=1.000`, `ext_nll=4.36`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But, alas! there were no different from the one who has a very thoughts of his or her to succeed.

### `[gutenberg_fiction]` Prompt: `"Among us, we three"`
- **Human Source (`ext_nll = 7.72`):** Among us, we three handled quite a few small commissions, from spot drawings for advertising agencies uptown to magazine work and quick lettering jobs.
- **`FactoredSpectral_C0`** (`ggs=0.254`, `signed_ord_F1=0.725`, `gram_fid=0.350`, `lemma_F1=0.889`, `ext_nll=7.29`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Among us, we three, and the handled of few quite small spot of his commissions to be a advertising of drawings and agencies magazine uptown work.
- **`Unordered_NoPhaseClock`** (`ggs=0.483`, `signed_ord_F1=0.514`, `gram_fid=0.940`, `lemma_F1=0.929`, `ext_nll=7.08`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Among us, we three small work of the lettering and quite quick spot handled few advertising of his drawings and uptown magazine was the jobs.
- **`OD_SlotDump`** (`ggs=0.197`, `signed_ord_F1=1.000`, `gram_fid=0.197`, `lemma_F1=1.000`, `ext_nll=9.49`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Among us, we three handled quite few small commissions spot drawings advertising agencies uptown magazine work quick lettering jobs
- **`Hybrid_DisclosedMKN4`** (`ggs=0.111`, `signed_ord_F1=0.302`, `gram_fid=0.368`, `lemma_F1=0.636`, `ext_nll=4.99`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Among us, we three of his first and was handled by a few of which are quite small spot on his first commissions to be an advertising.

## Seed `45802` (`val_dev`)

### `[wt103_encyclopedia]` Prompt: `"Disasterpieces is the second"`
- **Human Source (`ext_nll = 4.55`):** Disasterpieces is the second video album by American metal band Slipknot.
- **`FactoredSpectral_C0`** (`ggs=0.760`, `signed_ord_F1=1.000`, `gram_fid=0.760`, `lemma_F1=1.000`, `ext_nll=5.66`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Disasterpieces is the second video of his album to American metal and their band was a very Slipknot.
- **`Unordered_NoPhaseClock`** (`ggs=0.312`, `signed_ord_F1=0.600`, `gram_fid=0.520`, `lemma_F1=1.000`, `ext_nll=4.97`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Disasterpieces is the second album and American band of his metal, and the band was one of their Slipknot video has a video of his album to
- **`OD_SlotDump`** (`ggs=0.163`, `signed_ord_F1=0.833`, `gram_fid=0.196`, `lemma_F1=0.923`, `ext_nll=6.34`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Disasterpieces is the secondpieces video album American metal band Slipknot
- **`Hybrid_DisclosedMKN4`** (`ggs=0.667`, `signed_ord_F1=0.667`, `gram_fid=1.000`, `lemma_F1=0.833`, `ext_nll=4.99`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Disasterpieces is the second video album and his American metal band in the two or to have been a very, very by their first ever to be.

### `[wt103_encyclopedia]` Prompt: `"And Yet It Moves"`
- **Human Source (`ext_nll = 6.01`):** And Yet It Moves is a platform video game developed by independent developer Broken Rules.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.03`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): And Yet It Moves platform video for the game was developed in the independent of his developer and Broken Rules.
- **`Unordered_NoPhaseClock`** (`ggs=0.418`, `signed_ord_F1=0.643`, `gram_fid=0.650`, `lemma_F1=1.000`, `ext_nll=6.25`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): And Yet It Moves game developed in the game was independent to her as a platform of its developer and Rules Broken video was the video of his.
- **`OD_SlotDump`** (`ggs=0.153`, `signed_ord_F1=1.000`, `gram_fid=0.153`, `lemma_F1=1.000`, `ext_nll=8.34`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): And Yet It Moves platform video game developed independent developer Broken Rules
- **`Hybrid_DisclosedMKN4`** (`ggs=0.601`, `signed_ord_F1=0.698`, `gram_fid=0.861`, `lemma_F1=0.857`, `ext_nll=5.17`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): And Yet It Moves in the first two or platform video game developed and the independent developer at his first two or to have a very.

### `[ptb_wsj_news]` Prompt: `"Yields on most fixed-income"`
- **Human Source (`ext_nll = 6.08`):** Yields on most fixed-income securities are lower than several months ago.
- **`FactoredSpectral_C0`** (`ggs=0.350`, `signed_ord_F1=1.000`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=5.77`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yields on most fixed-income income of the securities and lower than several months of his first ago.
- **`Unordered_NoPhaseClock`** (`ggs=0.500`, `signed_ord_F1=0.500`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.19`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yields on most fixed-income than several months of the lower income of his securities and was a ago.
- **`OD_SlotDump`** (`ggs=0.174`, `signed_ord_F1=0.800`, `gram_fid=0.217`, `lemma_F1=0.909`, `ext_nll=7.65`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yields on most fixed-incomeields income securities lower than several months ago
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.687`, `lemma_F1=0.333`, `ext_nll=4.75`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yields on most fixed-income of a very, which had been the first to be an income of her as a two or by its securities.

### `[ptb_wsj_news]` Prompt: `"But with some clients"`
- **Human Source (`ext_nll = 6.82`):** But with some clients the talk can heat up a bit.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.77`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But with some clients of talk can heat up a bit.
- **`Unordered_NoPhaseClock`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.75`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But with some clients can talk up heat of a bit.
- **`OD_SlotDump`** (`ggs=0.411`, `signed_ord_F1=1.000`, `gram_fid=0.411`, `lemma_F1=1.000`, `ext_nll=9.30`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But with some clients talk can heat up bit
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.339`, `lemma_F1=0.500`, `ext_nll=4.87`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But with some clients who was the first to talk, can be a very from his two or can also be an all of its first.

### `[brown_learned_nonfiction]` Prompt: `"In analyzing this regulation,"`
- **Human Source (`ext_nll = 6.12`):** In analyzing this regulation, let us take the last sentence first.
- **`FactoredSpectral_C0`** (`ggs=0.242`, `signed_ord_F1=1.000`, `gram_fid=0.242`, `lemma_F1=1.000`, `ext_nll=4.80`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In analyzing this regulation, let us take the last of his sentence.
- **`Unordered_NoPhaseClock`** (`ggs=0.242`, `signed_ord_F1=1.000`, `gram_fid=0.242`, `lemma_F1=1.000`, `ext_nll=4.80`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In analyzing this regulation, let us take the last of his sentence.
- **`OD_SlotDump`** (`ggs=0.329`, `signed_ord_F1=1.000`, `gram_fid=0.329`, `lemma_F1=1.000`, `ext_nll=6.75`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In analyzing this regulation, let us take last sentence
- **`Hybrid_DisclosedMKN4`** (`ggs=0.283`, `signed_ord_F1=0.667`, `gram_fid=0.424`, `lemma_F1=0.857`, `ext_nll=4.67`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): In analyzing this regulation, let us be the first to take on a two or by which he is in the last two were in a very.

### `[brown_learned_nonfiction]` Prompt: `"In general, religious interest"`
- **Human Source (`ext_nll = 5.43`):** In general, religious interest seems to exist in all parts of the metropolis;; congregational membership, however, is another thing.
- **`FactoredSpectral_C0`** (`ggs=0.712`, `signed_ord_F1=0.857`, `gram_fid=0.831`, `lemma_F1=0.933`, `ext_nll=6.34`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In general, religious interest of the seems to exist parts metropolis and his first congregational membership however another by the two or another, and was another.
- **`Unordered_NoPhaseClock`** (`ggs=0.094`, `signed_ord_F1=0.286`, `gram_fid=0.329`, `lemma_F1=1.000`, `ext_nll=6.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In general, religious interest of another thing to be metropolis however parts of the membership of his seems, and exist a congregational.
- **`OD_SlotDump`** (`ggs=0.092`, `signed_ord_F1=1.000`, `gram_fid=0.092`, `lemma_F1=1.000`, `ext_nll=8.89`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In general, religious interest seems exist parts metropolis congregational membership however another thing
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.504`, `lemma_F1=0.200`, `ext_nll=4.36`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): In general, religious interest to the first two of which were at a very seems to have an immediate and his first two or by the I.

### `[gutenberg_fiction]` Prompt: `"She longed to see"`
- **Human Source (`ext_nll = 5.97`):** She longed to see the Crofts; but when the meeting took place, it was evident that no rumour of the news had yet reached them.
- **`FactoredSpectral_C0`** (`ggs=0.614`, `signed_ord_F1=0.972`, `gram_fid=0.631`, `lemma_F1=1.000`, `ext_nll=6.53`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): She longed to see no Crofts when the meeting of his first took evident in the place of a rumour news yet reached them.
- **`Unordered_NoPhaseClock`** (`ggs=0.538`, `signed_ord_F1=0.583`, `gram_fid=0.923`, `lemma_F1=1.000`, `ext_nll=6.65`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): She longed to see them when no place of the news of his meeting took yet evident Crofts and reached for a rumour.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.075`, `lemma_F1=1.000`, `ext_nll=8.93`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): She longed to seeed Crofts when meeting took place evident rumour news yet reached them
- **`Hybrid_DisclosedMKN4`** (`ggs=0.135`, `signed_ord_F1=0.435`, `gram_fid=0.311`, `lemma_F1=0.714`, `ext_nll=5.29`, `bpe=False`, `dblV=True`, `clash=True`, `leak=False`, `rep4=0.000`): She longed to see no one of his first two Crofts when it was in the meeting took place at a very evident that are not.

### `[gutenberg_fiction]` Prompt: `"There was always such"`
- **Human Source (`ext_nll = 6.40`):** There was always such a great connexion between the Dalrymples and ourselves.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.438`, `lemma_F1=0.000`, `ext_nll=4.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There was always such a year and the city of his career to be an example of a little about her.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.438`, `lemma_F1=0.000`, `ext_nll=4.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There was always such a year and the city of his career to be an example of a little about her.
- **`OD_SlotDump`** (`ggs=0.613`, `signed_ord_F1=1.000`, `gram_fid=0.613`, `lemma_F1=1.000`, `ext_nll=7.99`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There was always such great connexion between Dalrymples ourselves
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.515`, `lemma_F1=0.000`, `ext_nll=4.43`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): There was always such as the American Civil War and later to the west bank of the Dan Len Waters Meet M.
