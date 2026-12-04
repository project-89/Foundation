# Stage S19 (`d459_pure_physics_language3_v5`) — Uncherrypicked 4-Domain Speech Gallery (test_sealed)

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `45911` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"The term " Hebrew"`
- **Human Source (`ext_nll = 6.16`):** The term " Hebrew " was not used for the language in the Bible, which referred to Canaanite or Judahite, but the name was used in Greek and Mishnaic Hebrew texts.
- **`FactoredSpectral_C0`** (`ggs=0.588`, `signed_ord_F1=0.588`, `gram_fid=1.000`, `lemma_F1=0.800`, `ext_nll=6.21`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The term " Hebrew not used in the language of a Bible, and were also an Canaanite at the Judahite name used by a Greek.
- **`Unordered_NoPhaseClock`** (`ggs=0.067`, `signed_ord_F1=0.386`, `gram_fid=0.174`, `lemma_F1=0.875`, `ext_nll=6.21`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The term " Hebrew not used in the name of his Bible and used to be a Greek language Judahite texts and their first Canaanite.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.092`, `lemma_F1=0.941`, `ext_nll=9.28`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The term " Hebrew used language Bible Canaanite Judahite name used Greek Mishnaic texts
- **`Hybrid_DisclosedMKN4`** (`ggs=0.532`, `signed_ord_F1=0.778`, `gram_fid=0.684`, `lemma_F1=0.889`, `ext_nll=7.51`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The term " Hebrew used without a language of Bible Canaanite Judahite name used by the Greek Mishnaic Hebrew has a texts.

### `[wt103_encyclopedia]` Prompt: `"The main link in"`
- **Human Source (`ext_nll = 6.71`):** The main link in the coup was Đông's commanding officer Thi, whom he persuaded to join the plot.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.80`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The main link in the coup of a commanding officer Thi and whom persuaded to join plot.
- **`Unordered_NoPhaseClock`** (`ggs=0.607`, `signed_ord_F1=0.619`, `gram_fid=0.980`, `lemma_F1=1.000`, `ext_nll=7.25`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The main link in whom Thi and his commanding officer persuaded to join plot coup.
- **`OD_SlotDump`** (`ggs=0.119`, `signed_ord_F1=1.000`, `gram_fid=0.119`, `lemma_F1=1.000`, `ext_nll=9.27`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The main link in coup commanding officer Thi whom persuaded join plot
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.16`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The main link in the coup was commanding officer Thi whom persuaded to join plot.

### `[ptb_wsj_news]` Prompt: `"The treasury was locked"`
- **Human Source (`ext_nll = 5.51`):** The treasury was locked in a battle over international economic policy although at that time it was with west german officials rather than the federal reserve.
- **`FactoredSpectral_C0`** (`ggs=0.399`, `signed_ord_F1=0.688`, `gram_fid=0.580`, `lemma_F1=0.846`, `ext_nll=6.01`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The treasury was locked in the battle over a little of his international economic and policy although time at the west of a german officials than rather federal reserve said it was the Dealers and his morning.
- **`Unordered_NoPhaseClock`** (`ggs=0.248`, `signed_ord_F1=0.309`, `gram_fid=0.804`, `lemma_F1=0.815`, `ext_nll=6.49`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The treasury was locked over time and although rather than the battle of his german said reserve west and economic activity of federal morning, and international policy of the officials were Dealers and Shectic.
- **`OD_SlotDump`** (`ggs=0.161`, `signed_ord_F1=1.000`, `gram_fid=0.161`, `lemma_F1=1.000`, `ext_nll=7.38`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The treasury was locked battle over international economic policy although time west german officials rather than federal reserve
- **`Hybrid_DisclosedMKN4`** (`ggs=0.252`, `signed_ord_F1=0.617`, `gram_fid=0.408`, `lemma_F1=0.815`, `ext_nll=8.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The treasury was locked battle over economic international policy although time west german officials than rather a federal reserve said the Dealers activity and morning Shectic.

### `[ptb_wsj_news]` Prompt: `"Dealers said morning activity"`
- **Human Source (`ext_nll = 6.22`):** Dealers said morning activity was hectic as prices dropped in response to gains in the stock market and losses in treasury securities but trading slowed to moderate levels in the afternoon.
- **`FactoredSpectral_C0`** (`ggs=0.222`, `signed_ord_F1=0.222`, `gram_fid=1.000`, `lemma_F1=0.545`, `ext_nll=6.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Dealers said morning activity in the Shectic dropped to his prices for a response of an gains were also, and the stock of a losses.
- **`Unordered_NoPhaseClock`** (`ggs=0.226`, `signed_ord_F1=0.226`, `gram_fid=1.000`, `lemma_F1=0.609`, `ext_nll=5.78`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Dealers said morning activity in the response of a market was dropped to his levels and slowed by a market for an afternoon of the losses were alsoctic.
- **`OD_SlotDump`** (`ggs=0.090`, `signed_ord_F1=0.933`, `gram_fid=0.097`, `lemma_F1=0.968`, `ext_nll=9.24`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Dealers said morning activityers hectic prices dropped response gains stock market losses treasury securities trading slowed moderate levels afternoon
- **`Hybrid_DisclosedMKN4`** (`ggs=0.107`, `signed_ord_F1=0.133`, `gram_fid=0.800`, `lemma_F1=0.476`, `ext_nll=6.15`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Dealers said morning activity Shectic dropped the prices of response to a stock or stock was one of her two gains in that they are a.

### `[brown_learned_nonfiction]` Prompt: `"Local industry's investment in"`
- **Human Source (`ext_nll = 6.86`):** Local industry's investment in Rhode Island was the big story in 1960's industrial development effort.
- **`FactoredSpectral_C0`** (`ggs=0.508`, `signed_ord_F1=0.875`, `gram_fid=0.580`, `lemma_F1=0.941`, `ext_nll=6.33`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Local industry's investment in the Rhode of a little to his Island and big story was 1960's industrial, and the development of his effort.
- **`Unordered_NoPhaseClock`** (`ggs=0.118`, `signed_ord_F1=0.393`, `gram_fid=0.300`, `lemma_F1=1.000`, `ext_nll=6.32`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Local industry's investment in the story of his effort, and 1960's big Island industrial development of the Rhode.
- **`OD_SlotDump`** (`ggs=0.140`, `signed_ord_F1=1.000`, `gram_fid=0.140`, `lemma_F1=1.000`, `ext_nll=9.06`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Local industry's investment in's Rhode Island big story 1960's industrial development effort
- **`Hybrid_DisclosedMKN4`** (`ggs=0.300`, `signed_ord_F1=1.000`, `gram_fid=0.300`, `lemma_F1=1.000`, `ext_nll=7.28`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Local industry's investment in Rhode Island and the big story 1960's industrial development effort.

### `[brown_learned_nonfiction]` Prompt: `"The meaning of this"`
- **Human Source (`ext_nll = 5.74`):** The meaning of this variation in distribution of the bronchial artery as found in the horse is not clear.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.580`, `lemma_F1=0.706`, `ext_nll=6.24`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this But, making a yourself of clear last thing to be with his first you do, and the variation of an distribution bronchial was also a artery of their found.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.650`, `lemma_F1=0.824`, `ext_nll=5.83`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this thing you do, and making a horse of clear last distribution found in the bronchial and do it was clear by a variation of But he is to his artery.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.324`, `lemma_F1=0.167`, `ext_nll=8.75`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this But making yourself clear last thing you do
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.408`, `lemma_F1=0.778`, `ext_nll=8.24`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this But making yourself and clear last thing you do variation distribution bronchial artery found horse clear.

### `[gutenberg_fiction]` Prompt: `"Breakfast here next Sunday.""`
- **Human Source (`ext_nll = 6.90`):** Breakfast here next Sunday." But the late loud scenes had whipped up the almost naked nerves of the Secretary.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.81`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Breakfast here next Sunday." But it was the late of a loud scenes with his whipped up almost naked of nerves Secretary.
- **`Unordered_NoPhaseClock`** (`ggs=0.286`, `signed_ord_F1=0.286`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.06`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Breakfast here next Sunday." But Secretary up to his nerves of almost loud scenes are late in the naked of a whipped.
- **`OD_SlotDump`** (`ggs=0.175`, `signed_ord_F1=1.000`, `gram_fid=0.175`, `lemma_F1=1.000`, `ext_nll=8.59`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Breakfast here next Sunday." But late loud scenes whipped up almost naked nerves Secretary
- **`Hybrid_DisclosedMKN4`** (`ggs=0.966`, `signed_ord_F1=1.000`, `gram_fid=0.966`, `lemma_F1=1.000`, `ext_nll=7.48`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Breakfast here next Sunday." But late loud scenes of the two whipped up almost naked and nerves Secretary.

### `[gutenberg_fiction]` Prompt: `"But if there is"`
- **Human Source (`ext_nll = 5.60`):** But if there is any doubt about my position, I have a card" and he began to pull a blue card from his pocket.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.580`, `lemma_F1=0.000`, `ext_nll=5.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But if there is the making of his yourself, and clear last thing to be a little of his first you do.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.377`, `lemma_F1=0.000`, `ext_nll=5.82`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But if there is the last thing of making you do, and clear to his first two or a do you have an yourself of its first thing.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.230`, `lemma_F1=0.000`, `ext_nll=8.40`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But if there is making yourself clear last thing you do
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.680`, `lemma_F1=0.000`, `ext_nll=6.95`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But if there is a making yourself and clear last thing you do.

## Seed `45912` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"It is native to"`
- **Human Source (`ext_nll = 7.09`):** It is native to southern Europe east to the Caucasus and Israel.
- **`FactoredSpectral_C0`** (`ggs=0.300`, `signed_ord_F1=0.300`, `gram_fid=1.000`, `lemma_F1=0.600`, `ext_nll=6.04`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It is native to his northern Europe of a north of the Caucasus and was also an Israel.
- **`Unordered_NoPhaseClock`** (`ggs=0.300`, `signed_ord_F1=0.300`, `gram_fid=1.000`, `lemma_F1=0.600`, `ext_nll=6.04`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It is native to his northern Europe of a north of the Caucasus and was also an Israel.
- **`OD_SlotDump`** (`ggs=0.098`, `signed_ord_F1=1.000`, `gram_fid=0.098`, `lemma_F1=1.000`, `ext_nll=10.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It is native to southern Europe east Caucasus Israel
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.264`, `lemma_F1=0.833`, `ext_nll=5.14`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): It is native to southern Europe and the east of this was a little or nothing to her by the Caucasus Israel.

### `[wt103_encyclopedia]` Prompt: `"Little Sammy Sneeze was"`
- **Human Source (`ext_nll = 5.10`):** Little Sammy Sneeze was a comic strip by American cartoonist Winsor McCay.
- **`FactoredSpectral_C0`** (`ggs=0.789`, `signed_ord_F1=1.000`, `gram_fid=0.789`, `lemma_F1=1.000`, `ext_nll=6.12`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Little Sammy Sneeze was comic to strip American cartoonist who is the Winsor McCay.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.813`, `lemma_F1=1.000`, `ext_nll=6.06`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Little Sammy Sneeze was McCay, and American comic of the strip of a cartoonist who is not by her Winsor.
- **`OD_SlotDump`** (`ggs=0.059`, `signed_ord_F1=0.833`, `gram_fid=0.070`, `lemma_F1=0.923`, `ext_nll=7.04`, `bpe=True`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Little Sammy Sneeze wasneeze comic strip American cartoonist Winsor McCay
- **`Hybrid_DisclosedMKN4`** (`ggs=0.761`, `signed_ord_F1=0.833`, `gram_fid=0.913`, `lemma_F1=0.923`, `ext_nll=5.80`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Little Sammy Sneeze was comic strip American cartoonist who is the supreme Winsor McCay.

### `[ptb_wsj_news]` Prompt: `"While program trades swiftly"`
- **Human Source (`ext_nll = 7.79`):** While program trades swiftly kicked in a circuit breaker that halted trading in stock futures in chicago made some program trading impossible.
- **`FactoredSpectral_C0`** (`ggs=0.433`, `signed_ord_F1=0.438`, `gram_fid=0.989`, `lemma_F1=0.706`, `ext_nll=6.50`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): While program trades swiftly not be kicked in the circuit of a little to his breaker and halted stock has an unknown of the stock, by a trading.
- **`Unordered_NoPhaseClock`** (`ggs=0.343`, `signed_ord_F1=0.392`, `gram_fid=0.875`, `lemma_F1=0.800`, `ext_nll=6.15`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): While program trades swiftly not made some of the chicago program kicked a circuit of halted by her stock, and were not be a program of the futures
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.199`, `lemma_F1=0.941`, `ext_nll=9.20`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): While program trades swiftly kicked circuit breaker halted trading stock futures chicago made some trading
- **`Hybrid_DisclosedMKN4`** (`ggs=0.353`, `signed_ord_F1=0.510`, `gram_fid=0.692`, `lemma_F1=0.800`, `ext_nll=6.12`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): While program trades swiftly not circuit kicked a breaker halted stock of the stock is not so that he had a trading for their first two or.

### `[ptb_wsj_news]` Prompt: `"But he said turner"`
- **Human Source (`ext_nll = 5.37`):** But he said turner broadcasting already has found some ideas that might work well as films for theatrical release in the u.s.
- **`FactoredSpectral_C0`** (`ggs=0.559`, `signed_ord_F1=0.712`, `gram_fid=0.784`, `lemma_F1=0.889`, `ext_nll=6.41`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But he said turner and the broadcasting of a found already some ideas might work on the well, and his films are two or a release of the theatrical u s Gogol gone.
- **`Unordered_NoPhaseClock`** (`ggs=0.103`, `signed_ord_F1=0.208`, `gram_fid=0.494`, `lemma_F1=0.762`, `ext_nll=6.48`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But he said turner found some of the release of a well where Gogol might s work was gone to u ideas knows theatrical God is already in the broadcasting of a little to his films.
- **`OD_SlotDump`** (`ggs=0.108`, `signed_ord_F1=1.000`, `gram_fid=0.108`, `lemma_F1=1.000`, `ext_nll=8.15`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But he said turnerer broadcasting already found some ideas might work well films theatrical release u s
- **`Hybrid_DisclosedMKN4`** (`ggs=0.250`, `signed_ord_F1=0.553`, `gram_fid=0.453`, `lemma_F1=0.800`, `ext_nll=7.63`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But he said turner broadcasting found already some ideas for the work might well films and release a theatrical u s Gogol gone God knows where.

### `[brown_learned_nonfiction]` Prompt: `"Two hundred and nineteen"`
- **Human Source (`ext_nll = 6.07`):** Two hundred and nineteen were received from 35 of our 50 United States and 11 came from foreign countries.
- **`FactoredSpectral_C0`** (`ggs=0.580`, `signed_ord_F1=1.000`, `gram_fid=0.580`, `lemma_F1=1.000`, `ext_nll=6.45`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Two hundred and nineteen received a 35 of the first our 50 United were an at which his States, and 11 came on to foreign countries.
- **`Unordered_NoPhaseClock`** (`ggs=0.344`, `signed_ord_F1=0.344`, `gram_fid=1.000`, `lemma_F1=0.941`, `ext_nll=5.99`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Two hundred and nineteen States came in our foreign countries received a 50 of the 11 and his 50 States, and was also a 35 of the first.
- **`OD_SlotDump`** (`ggs=0.141`, `signed_ord_F1=1.000`, `gram_fid=0.141`, `lemma_F1=1.000`, `ext_nll=8.25`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Two hundred and nineteen received 35 our 50 United States 11 came foreign countries
- **`Hybrid_DisclosedMKN4`** (`ggs=0.908`, `signed_ord_F1=1.000`, `gram_fid=0.908`, `lemma_F1=1.000`, `ext_nll=6.79`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Two hundred and nineteen received a 35 our first 50 United States 11 came to foreign countries.

### `[brown_learned_nonfiction]` Prompt: `"The meaning of this"`
- **Human Source (`ext_nll = 5.74`):** The meaning of this variation in distribution of the bronchial artery as found in the horse is not clear.
- **`FactoredSpectral_C0`** (`ggs=0.580`, `signed_ord_F1=1.000`, `gram_fid=0.580`, `lemma_F1=1.000`, `ext_nll=6.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this not to be a variation of his distribution and bronchial was the first artery found horse clear.
- **`Unordered_NoPhaseClock`** (`ggs=0.238`, `signed_ord_F1=0.238`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=5.89`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this horse not clear and found a distribution of his bronchial and were not be at the variation of an artery.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.093`, `lemma_F1=1.000`, `ext_nll=8.84`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this variation distribution bronchial artery found horse clear
- **`Hybrid_DisclosedMKN4`** (`ggs=0.405`, `signed_ord_F1=0.857`, `gram_fid=0.473`, `lemma_F1=0.933`, `ext_nll=7.91`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The meaning of this variation without distribution and bronchial artery found horse clear.

### `[gutenberg_fiction]` Prompt: `"Alice crouched down among"`
- **Human Source (`ext_nll = 5.75`):** Alice crouched down among the trees as well as she could, for her neck kept getting entangled among the branches, and every now and then she had to stop and untwist it.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.536`, `lemma_F1=0.800`, `ext_nll=6.43`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Alice crouched down among no trees of the well could be a neck of an kept in this getting among her to be a entangled of branches.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.760`, `lemma_F1=0.800`, `ext_nll=6.86`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Alice crouched down among every well could then no neck among the trees of a getting now, and his entangled in the getting of an branches.
- **`OD_SlotDump`** (`ggs=0.047`, `signed_ord_F1=0.778`, `gram_fid=0.061`, `lemma_F1=0.889`, `ext_nll=9.80`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Alice crouched down amongched trees well could neck kept getting entangled branches every now then untwist
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.827`, `lemma_F1=0.875`, `ext_nll=6.68`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Alice crouched down among no trees well could be the neck and kept getting among the first to be an entangled branches now every two or every.

### `[gutenberg_fiction]` Prompt: `"In good time I"`
- **Human Source (`ext_nll = 6.45`):** In good time I shall get to the distressing actuality, to Red McIver and Handley Walker, to murder and sudden death.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.20`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In good time I get a distressing actuality of Red McIver Handley was a Walker of murder and sudden death.
- **`Unordered_NoPhaseClock`** (`ggs=0.578`, `signed_ord_F1=0.578`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.26`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In good time I get a sudden of Red Handley was McIver death and distressing actuality of a murder of his Walker.
- **`OD_SlotDump`** (`ggs=0.207`, `signed_ord_F1=1.000`, `gram_fid=0.207`, `lemma_F1=1.000`, `ext_nll=7.78`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In good time I shall get distressing actuality Red McIver Handley Walker murder sudden death
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.67`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): In good time I get a distressing to actuality Red McIver Handley Walker murder and sudden death.
