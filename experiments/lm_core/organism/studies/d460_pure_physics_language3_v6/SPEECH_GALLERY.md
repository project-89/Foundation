# Stage S20 (`d460_pure_physics_language3_v6`) — Uncherrypicked 4-Domain Speech Gallery (test_sealed)

Captures **`16` of `320`** stored-episode continuations (`2` deterministic first seeds × `8` prompts = `2` per domain across ALL 4 external public benchmark domains: `wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `46011` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"The Battle of Merville"`
- **Human Source (`ext_nll = 4.48`):** The Battle of Merville Gun Battery occurred on 6 June 1944, as part of Operation Tonga, part of the Normandy landings, during the Second World War.
- **`FactoredSpectral_C0`** (`ggs=0.088`, `signed_ord_F1=0.425`, `gram_fid=0.206`, `lemma_F1=0.696`, `ext_nll=6.06`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The Battle of Merville, and his first Gun of its occurred at a Battery 6 April 1944 and part of his Operation to be an Tonga and part
- **`Unordered_NoPhaseClock`** (`ggs=0.209`, `signed_ord_F1=0.544`, `gram_fid=0.383`, `lemma_F1=0.963`, `ext_nll=7.11`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Battle of Merville during June 6 and World 1944 part landings are Gun War Tonga and part of his Operation occurred at the Second Normandy.
- **`OD_SlotDump`** (`ggs=0.127`, `signed_ord_F1=0.929`, `gram_fid=0.136`, `lemma_F1=0.966`, `ext_nll=6.73`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Battle of Mervilleerville Gun Battery occurred 6 June 1944 part Operation Tonga part Normandy landings during Second World War
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.088`, `signed_ord_F1=0.425`, `gram_fid=0.206`, `lemma_F1=0.696`, `ext_nll=6.06`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The Battle of Merville, and his first Gun of its occurred at a Battery 6 April 1944 and part of his Operation to be an Tonga and part
- **`Hybrid_DisclosedMKN4`** (`ggs=0.233`, `signed_ord_F1=0.692`, `gram_fid=0.336`, `lemma_F1=0.857`, `ext_nll=7.40`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Battle of Merville Gun Battery occurred 9 April 1944 part Tonga and Operation part landings were also a Normandy during World Second War.

### `[wt103_encyclopedia]` Prompt: `"The British Aerospace Sea"`
- **Human Source (`ext_nll = 5.88`):** The British Aerospace Sea Harrier is a naval short take-off and vertical landing / vertical take-off and landing jet fighter, reconnaissance and attack aircraft; the second member of the Harrier Jump Jet family developed.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The British Aerospace Sea
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The British Aerospace Sea
- **`OD_SlotDump`** (`ggs=0.160`, `signed_ord_F1=0.802`, `gram_fid=0.200`, `lemma_F1=0.903`, `ext_nll=7.29`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The British Aerospace Sea Harrier naval short take off vertical landing vertical take off landing jet fighter reconnaissance attack aircraft second member Harrier
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.184`, `signed_ord_F1=0.317`, `gram_fid=0.580`, `lemma_F1=0.640`, `ext_nll=5.88`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The British Aerospace Sea Harrier and short naval off take a vertical of his landing, and has an vertical take off for a jet of landing.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The British Aerospace Sea

### `[ptb_wsj_news]` Prompt: `"As the campaign hits"`
- **Human Source (`ext_nll = 6.88`):** As the campaign hits the home stretch however voters still have very little idea what they can expect from him.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.32`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): As the campaign hits and home stretch of his voters however still very little idea of what can expect him.
- **`Unordered_NoPhaseClock`** (`ggs=0.193`, `signed_ord_F1=0.333`, `gram_fid=0.580`, `lemma_F1=1.000`, `ext_nll=6.51`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): As the campaign hits him what can still very little idea of his home and however expect the stretch of his voters.
- **`OD_SlotDump`** (`ggs=0.226`, `signed_ord_F1=1.000`, `gram_fid=0.226`, `lemma_F1=1.000`, `ext_nll=8.01`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): As the campaign hits home stretch however voters still very little idea what can expect him
- **`RecallOnly_ArgmaxKNN`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.32`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): As the campaign hits and home stretch of his voters however still very little idea of what can expect him.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.259`, `signed_ord_F1=1.000`, `gram_fid=0.259`, `lemma_F1=1.000`, `ext_nll=7.71`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): As the campaign hits home stretch however voters still very little idea what can expect him.

### `[ptb_wsj_news]` Prompt: `"Some researchers have charged"`
- **Human Source (`ext_nll = 7.83`):** Some researchers have charged that the administration is imposing new ideological tests for top scientific posts.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.27`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Some researchers have charged to the administration of his imposing new ideological and tests top scientific of the posts.
- **`Unordered_NoPhaseClock`** (`ggs=0.667`, `signed_ord_F1=0.667`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.95`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Some researchers have charged new administration of top scientific to the ideological of imposing tests are posts.
- **`OD_SlotDump`** (`ggs=0.112`, `signed_ord_F1=1.000`, `gram_fid=0.112`, `lemma_F1=1.000`, `ext_nll=10.52`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Some researchers have charged administration imposing new ideological tests top scientific posts
- **`RecallOnly_ArgmaxKNN`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.27`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Some researchers have charged to the administration of his imposing new ideological and tests top scientific of the posts.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.669`, `signed_ord_F1=1.000`, `gram_fid=0.669`, `lemma_F1=1.000`, `ext_nll=9.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Some researchers have charged administration and imposing new ideological tests top scientific posts.

### `[brown_learned_nonfiction]` Prompt: `"We are interested in"`
- **Human Source (`ext_nll = 6.41`):** We are interested in further diversification into other fields of capital goods, or components for industrial products, and have recently intensified our efforts in that direction.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.990`, `lemma_F1=0.000`, `ext_nll=6.93`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): We are interested in the no understand another too, and his delay.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.800`, `lemma_F1=0.000`, `ext_nll=6.02`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): We are interested in another too, and never understand the delay of his You are also a two or an unknown of You are a.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.214`, `lemma_F1=0.000`, `ext_nll=10.33`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): We are interested in You understand another too delay
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.990`, `lemma_F1=0.000`, `ext_nll=6.93`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): We are interested in the no understand another too, and his delay.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.390`, `lemma_F1=0.000`, `ext_nll=9.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): We are interested in no understand another too delay.

### `[brown_learned_nonfiction]` Prompt: `"But it would not"`
- **Human Source (`ext_nll = 6.57`):** But it would not be very satisfactory to leave our conclusions at the point just reached.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.650`, `lemma_F1=0.000`, `ext_nll=5.88`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not have a campaign of As hits home, and the stretch of his voters however, and has a two or an unknown.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.650`, `lemma_F1=0.000`, `ext_nll=6.36`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not expect him very little idea of what was home hits As of the campaign still a stretch of his voters however, and has an unknown
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.527`, `lemma_F1=0.000`, `ext_nll=8.49`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not As campaign hits home stretch however voters still very little idea what can expect him
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.650`, `lemma_F1=0.000`, `ext_nll=5.88`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not have a campaign of As hits home, and the stretch of his voters however, and has a two or an unknown.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.464`, `lemma_F1=0.000`, `ext_nll=6.90`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not campaign As hits home stretch of voters however was a two however in an all or nothing to be however the first and.

### `[gutenberg_fiction]` Prompt: `"Yet complete revenge he"`
- **Human Source (`ext_nll = 6.66`):** Yet complete revenge he had, and without being the avenger.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.580`, `lemma_F1=0.500`, `ext_nll=5.97`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Yet complete revenge he never being in the first to be a avenger.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.580`, `lemma_F1=0.500`, `ext_nll=5.97`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Yet complete revenge he never being in the first to be a avenger.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.054`, `lemma_F1=0.667`, `ext_nll=10.97`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yet complete revenge he being avenger
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.580`, `lemma_F1=0.500`, `ext_nll=5.97`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Yet complete revenge he never being in the first to be a avenger.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=1.000`, `lemma_F1=0.500`, `ext_nll=6.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Yet complete revenge he never being the first to be an avenger.

### `[gutenberg_fiction]` Prompt: `"Water was then lowered"`
- **Human Source (`ext_nll = 6.62`):** Water was then lowered down to them, and a couple of handfuls of biscuit were tossed after it; when again turning the key upon them and pocketing it, the Captain returned to the quarter-deck.
- **`FactoredSpectral_C0`** (`ggs=0.404`, `signed_ord_F1=0.404`, `gram_fid=1.000`, `lemma_F1=0.700`, `ext_nll=6.86`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Water was then lowered down the couple of them, and his handfuls biscuit tossed after a two when the turning of again key them.
- **`Unordered_NoPhaseClock`** (`ggs=0.276`, `signed_ord_F1=0.276`, `gram_fid=1.000`, `lemma_F1=0.870`, `ext_nll=6.53`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Water was then lowered them after the key of them, and upon deck when Captain quarter couple returned to the pocketing turning down by a handfuls.
- **`OD_SlotDump`** (`ggs=0.393`, `signed_ord_F1=1.000`, `gram_fid=0.393`, `lemma_F1=1.000`, `ext_nll=9.20`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Water was then lowered down them couple handfuls biscuit tossed after when again turning key upon them pocketing Captain returned quarter deck
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.404`, `signed_ord_F1=0.404`, `gram_fid=1.000`, `lemma_F1=0.700`, `ext_nll=6.86`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Water was then lowered down the couple of them, and his handfuls biscuit tossed after a two when the turning of again key them.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.665`, `signed_ord_F1=0.797`, `gram_fid=0.835`, `lemma_F1=0.917`, `ext_nll=7.52`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Water was then lowered down them couple of a handfuls biscuit and tossed after when turning again key upon them in Captain pocketing the quarter.

## Seed `46012` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"It was the first"`
- **Human Source (`ext_nll = 5.25`):** It was the first work in the Doctor Who universe to be written by future Doctor Who showrunner Chris Chibnall.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the first
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the first
- **`OD_SlotDump`** (`ggs=0.725`, `signed_ord_F1=1.000`, `gram_fid=0.725`, `lemma_F1=1.000`, `ext_nll=6.47`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the first work Doctor Who universe written future Doctor Who showrunner Chris Chibnall
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.803`, `signed_ord_F1=1.000`, `gram_fid=0.803`, `lemma_F1=1.000`, `ext_nll=6.24`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the first work of his Doctor and Who are a universe of written future Doctor, and the Who showrunner Chris Chibnall.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.000`, `lemma_F1=0.000`, `ext_nll=12.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the first

### `[wt103_encyclopedia]` Prompt: `"Wonderland is the second"`
- **Human Source (`ext_nll = 5.66`):** Wonderland is the second studio album by teenage mezzo-soprano Faryl Smith, released by Decca Records on 30 November 2009.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.329`, `lemma_F1=0.000`, `ext_nll=6.21`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Wonderland is the second games of other Gold and his Box series used in the game was pioneered by her, and I have a engine of Radiance.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.449`, `lemma_F1=0.000`, `ext_nll=6.98`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Wonderland is the second game of other D Box did such engine game later used for the D Gold Radiance and his game was pioneered by the game.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.060`, `lemma_F1=0.000`, `ext_nll=8.78`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Wonderland is the second other games Gold Box series used game engine pioneered Pool Radiance did later D D titles such Neverwinter Nights online game
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.329`, `lemma_F1=0.000`, `ext_nll=6.21`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): Wonderland is the second games of other Gold and his Box series used in the game was pioneered by her, and I have a engine of Radiance.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.229`, `lemma_F1=0.000`, `ext_nll=8.48`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Wonderland is the second other games Gold Box used series of his game engine pioneered Radiance Pool did later D titles in D such as Neverwinter online Nights

### `[ptb_wsj_news]` Prompt: `"Then they said by"`
- **Human Source (`ext_nll = 5.89`):** Then they said by the way two of the doors are locked.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.23`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Then they said by way of his doors and the locked.
- **`Unordered_NoPhaseClock`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.23`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Then they said by way of his doors and the locked.
- **`OD_SlotDump`** (`ggs=0.136`, `signed_ord_F1=1.000`, `gram_fid=0.136`, `lemma_F1=1.000`, `ext_nll=10.83`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Then they said by way doors locked
- **`RecallOnly_ArgmaxKNN`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.23`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Then they said by way of his doors and the locked.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.928`, `signed_ord_F1=1.000`, `gram_fid=0.928`, `lemma_F1=1.000`, `ext_nll=6.56`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Then they said by way of a doors locked.

### `[ptb_wsj_news]` Prompt: `"He urged them to"`
- **Human Source (`ext_nll = 6.89`):** He urged them to refer their friends who also lost money.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He urged them to refer the friends of his lost and money.
- **`Unordered_NoPhaseClock`** (`ggs=0.368`, `signed_ord_F1=0.500`, `gram_fid=0.736`, `lemma_F1=1.000`, `ext_nll=8.07`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He urged them to refer money lost the friends.
- **`OD_SlotDump`** (`ggs=0.400`, `signed_ord_F1=1.000`, `gram_fid=0.400`, `lemma_F1=1.000`, `ext_nll=9.43`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He urged them to refer friends lost money
- **`RecallOnly_ArgmaxKNN`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.13`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He urged them to refer the friends of his lost and money.
- **`Hybrid_DisclosedMKN4`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.10`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): He urged them to refer to the friends lost money.

### `[brown_learned_nonfiction]` Prompt: `"But it would not"`
- **Human Source (`ext_nll = 6.57`):** But it would not be very satisfactory to leave our conclusions at the point just reached.
- **`FactoredSpectral_C0`** (`ggs=0.178`, `signed_ord_F1=0.308`, `gram_fid=0.580`, `lemma_F1=0.625`, `ext_nll=7.02`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): But it would not very satisfactory and leave our conclusions of the point of his just and reached To hear, or a advertisers of tell magazine was just kept up to the times.
- **`Unordered_NoPhaseClock`** (`ggs=0.050`, `signed_ord_F1=0.185`, `gram_fid=0.269`, `lemma_F1=0.625`, `ext_nll=6.58`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): But it would not leave up the point of his very satisfactory times magazine To tell our reached just as the conclusions of his advertisers and kept tell it, and just to hear the first in a.
- **`OD_SlotDump`** (`ggs=0.384`, `signed_ord_F1=1.000`, `gram_fid=0.384`, `lemma_F1=1.000`, `ext_nll=9.19`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not very satisfactory leave our conclusions point just reached
- **`RecallOnly_ArgmaxKNN`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.90`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): But it would not very satisfactory and leave our conclusions of the point of his just and reached.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.110`, `signed_ord_F1=0.308`, `gram_fid=0.357`, `lemma_F1=0.625`, `ext_nll=8.15`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): But it would not very satisfactory leave our conclusions point just reached the To hear advertisers and tell magazine just kept up a times.

### `[brown_learned_nonfiction]` Prompt: `"The Bishop of Gloucester"`
- **Human Source (`ext_nll = 5.99`):** The Bishop of Gloucester described the elder Thomas in 1577 as the richest recusant in his diocese, worth five hundred pounds a year in lands and goods.
- **`FactoredSpectral_C0`** (`ggs=0.474`, `signed_ord_F1=0.828`, `gram_fid=0.572`, `lemma_F1=0.923`, `ext_nll=6.52`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The Bishop of Gloucester described by a elder of Thomas recusant in the richest diocese worth five hundred and his first pounds of year for a lands
- **`Unordered_NoPhaseClock`** (`ggs=0.291`, `signed_ord_F1=0.548`, `gram_fid=0.531`, `lemma_F1=0.923`, `ext_nll=6.69`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Bishop of Gloucester described five hundred and Thomas diocese worth year lands in the elder of goods, and his recusant is a pounds.
- **`OD_SlotDump`** (`ggs=0.089`, `signed_ord_F1=0.857`, `gram_fid=0.104`, `lemma_F1=0.929`, `ext_nll=8.84`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The Bishop of Gloucestercester described elder Thomas richest recusant diocese worth five hundred pounds year lands goods
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.474`, `signed_ord_F1=0.828`, `gram_fid=0.572`, `lemma_F1=0.923`, `ext_nll=6.52`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The Bishop of Gloucester described by a elder of Thomas recusant in the richest diocese worth five hundred and his first pounds of year for a lands
- **`Hybrid_DisclosedMKN4`** (`ggs=0.404`, `signed_ord_F1=0.726`, `gram_fid=0.557`, `lemma_F1=0.880`, `ext_nll=6.58`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): The Bishop of Gloucester described as a elder Thomas recusant richest diocese worth five pounds and was the first to have her hundred year.

### `[gutenberg_fiction]` Prompt: `"I admired their easy"`
- **Human Source (`ext_nll = 6.46`):** I admired their easy way of doing things but I couldn't escape an uneasiness at their way of always doing the right things.
- **`FactoredSpectral_C0`** (`ggs=0.558`, `signed_ord_F1=0.698`, `gram_fid=0.800`, `lemma_F1=0.857`, `ext_nll=5.98`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I admired their easy and no way of the doing was to have a two things, and escape from his uneasiness way always a.
- **`Unordered_NoPhaseClock`** (`ggs=0.125`, `signed_ord_F1=0.372`, `gram_fid=0.336`, `lemma_F1=0.857`, `ext_nll=5.79`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): I admired their easy and no way of the right of his escape, always doing a way of its uneasiness and are doing to be an doing
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.153`, `lemma_F1=0.933`, `ext_nll=8.45`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I admired their easy way doing things escape uneasiness way always doing right things
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.558`, `signed_ord_F1=0.698`, `gram_fid=0.800`, `lemma_F1=0.857`, `ext_nll=5.98`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I admired their easy and no way of the doing was to have a two things, and escape from his uneasiness way always a.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.750`, `signed_ord_F1=0.750`, `gram_fid=1.000`, `lemma_F1=0.875`, `ext_nll=6.36`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I admired their easy way without doing things that escape uneasiness in the way that always had a two and doing right or things.

### `[gutenberg_fiction]` Prompt: `"Abominable are the tumblers"`
- **Human Source (`ext_nll = 6.49`):** Abominable are the tumblers into which he pours his poison.
- **`FactoredSpectral_C0`** (`ggs=0.991`, `signed_ord_F1=1.000`, `gram_fid=0.991`, `lemma_F1=1.000`, `ext_nll=7.01`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Abominable are the tumblers into pours and his poison.
- **`Unordered_NoPhaseClock`** (`ggs=0.991`, `signed_ord_F1=1.000`, `gram_fid=0.991`, `lemma_F1=1.000`, `ext_nll=7.01`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Abominable are the tumblers into pours and his poison.
- **`OD_SlotDump`** (`ggs=0.288`, `signed_ord_F1=0.500`, `gram_fid=0.575`, `lemma_F1=0.800`, `ext_nll=8.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Abominable are the tumblersominableumblers into pours poison
- **`RecallOnly_ArgmaxKNN`** (`ggs=0.991`, `signed_ord_F1=1.000`, `gram_fid=0.991`, `lemma_F1=1.000`, `ext_nll=7.01`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Abominable are the tumblers into pours and his poison.
- **`Hybrid_DisclosedMKN4`** (`ggs=0.637`, `signed_ord_F1=1.000`, `gram_fid=0.637`, `lemma_F1=1.000`, `ext_nll=8.00`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Abominable are the tumblers into pours her poison.
