# Stage S17 (`d457_pure_physics_language3_v3`) — Uncherrypicked 4-Domain Speech Gallery (test_sealed)

Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Human Reference NLL**, `GGS = signed_ord_F1 * gram_fidelity`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.

## Seed `45711` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"The episode follows Peter,"`
- **Human Source (`ext_nll = 4.87`):** The episode follows Peter, Joe and Quagmire as they set out on a journey to find the ultimate source of all the world's dirty jokes.
- **`FactoredSpectral_C0`** (`ggs=0.648`, `signed_ord_F1=1.000`, `gram_fid=0.648`, `lemma_F1=1.000`, `ext_nll=6.33`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode follows Peter, Joe Quagmire and set out of his journey find a ultimate source world's dirty, and was at the jokes.
- **`Unordered_NoPhaseClock`** (`ggs=0.389`, `signed_ord_F1=0.689`, `gram_fid=0.565`, `lemma_F1=1.000`, `ext_nll=6.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode follows Peter, out of his world's Quagmire find Joe set source of a journey to her dirty, and was ultimate jokes.
- **`OD_SlotDump`** (`ggs=0.093`, `signed_ord_F1=1.000`, `gram_fid=0.093`, `lemma_F1=1.000`, `ext_nll=8.30`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode follows Peter, Joe Quagmire set out journey find ultimate source world's dirty jokes
- **`Hybrid_DisclosedMKN4`** (`ggs=0.300`, `signed_ord_F1=0.300`, `gram_fid=1.000`, `lemma_F1=0.625`, `ext_nll=4.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The episode follows Peter, and the first to be a Joe in Quagmire is set out with an unknown to find it in the journey.

### `[wt103_encyclopedia]` Prompt: `"Hurricane Dot of August"`
- **Human Source (`ext_nll = 5.28`):** Hurricane Dot of August 1959 was at its time the costliest tropical cyclone in Hawaiian history.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=5.28`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Hurricane Dot of August 1959 and time. The costliest tropical cyclone was a Hawaiian of history.
- **`Unordered_NoPhaseClock`** (`ggs=0.683`, `signed_ord_F1=0.762`, `gram_fid=0.896`, `lemma_F1=1.000`, `ext_nll=6.03`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Hurricane Dot of August 1959 and costliest time at the history of tropical Hawaiian was a cyclone.
- **`OD_SlotDump`** (`ggs=0.258`, `signed_ord_F1=1.000`, `gram_fid=0.258`, `lemma_F1=1.000`, `ext_nll=6.47`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Hurricane Dot of August 1959 time costliest tropical cyclone Hawaiian history
- **`Hybrid_DisclosedMKN4`** (`ggs=0.297`, `signed_ord_F1=0.645`, `gram_fid=0.461`, `lemma_F1=0.833`, `ext_nll=4.52`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Hurricane Dot of August 1959 and was a time of his costliest tropical cyclone by the two are also at this to be an or.

### `[ptb_wsj_news]` Prompt: `"The association attributed the"`
- **Human Source (`ext_nll = 7.55`):** The association attributed the drop to a trend among auto makers to move manufacturing operations overseas.
- **`FactoredSpectral_C0`** (`ggs=0.786`, `signed_ord_F1=1.000`, `gram_fid=0.786`, `lemma_F1=1.000`, `ext_nll=6.51`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The association attributed the drop of his trend and was among a auto of their makers move to his manufacturing operations on the first two or a overseas.
- **`Unordered_NoPhaseClock`** (`ggs=0.298`, `signed_ord_F1=0.406`, `gram_fid=0.734`, `lemma_F1=0.941`, `ext_nll=6.36`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The association attributed the operations of his drop among overseas move to his auto and was at the trend of a makers, and was also an overseas.
- **`OD_SlotDump`** (`ggs=0.190`, `signed_ord_F1=1.000`, `gram_fid=0.190`, `lemma_F1=1.000`, `ext_nll=9.41`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The association attributed the drop trend among auto makers move manufacturing operations overseas
- **`Hybrid_DisclosedMKN4`** (`ggs=0.139`, `signed_ord_F1=0.526`, `gram_fid=0.264`, `lemma_F1=0.750`, `ext_nll=5.54`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The association attributed the drop in their first two or to have a trend among his auto makers are also at the move by an unknown to.

### `[ptb_wsj_news]` Prompt: `"The irs said it"`
- **Human Source (`ext_nll = 7.77`):** The irs said it will waive certain tax penalties for earthquake victims unable to meet return deadlines or make payments because of the quake's devastation.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.177`, `lemma_F1=0.000`, `ext_nll=4.37`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The irs said it was a little of his career and the ship of an example, and there is a woman.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.177`, `lemma_F1=0.000`, `ext_nll=4.37`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The irs said it was a little of his career and the ship of an example, and there is a woman.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.096`, `lemma_F1=0.960`, `ext_nll=10.17`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The irs said its will waive certain tax penalties earthquake victims meet return deadlines make payments because quake's devastation
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.204`, `lemma_F1=0.000`, `ext_nll=4.69`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The irs said it was a good deal of the season to undergo repairs at Ch by his father and step up to the game was developed by Never.

### `[brown_learned_nonfiction]` Prompt: `"O'Donnell's essay, his thesis"`
- **Human Source (`ext_nll = 6.93`):** O'Donnell's essay, his thesis is so restricting as to deny Faulkner the stature which he obviously has.
- **`FactoredSpectral_C0`** (`ggs=0.991`, `signed_ord_F1=1.000`, `gram_fid=0.991`, `lemma_F1=1.000`, `ext_nll=7.45`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): O'Donnell's essay, his thesis so the restricting of deny and Faulkner was stature to obviously.
- **`Unordered_NoPhaseClock`** (`ggs=0.104`, `signed_ord_F1=0.300`, `gram_fid=0.346`, `lemma_F1=1.000`, `ext_nll=6.40`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): O'Donnell's essay, his thesis so obviously deny the Faulkner and her stature in the restricting.
- **`OD_SlotDump`** (`ggs=0.070`, `signed_ord_F1=1.000`, `gram_fid=0.070`, `lemma_F1=1.000`, `ext_nll=9.22`, `bpe=True`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): O'Donnell's essay, his thesisDonnell's so restricting deny Faulkner stature obviously
- **`Hybrid_DisclosedMKN4`** (`ggs=0.085`, `signed_ord_F1=0.154`, `gram_fid=0.550`, `lemma_F1=0.500`, `ext_nll=5.10`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): O'Donnell's essay, his thesis in the so that they were a two or by restricting the first and deny it to be a really at all.

### `[brown_learned_nonfiction]` Prompt: `"The set of all"`
- **Human Source (`ext_nll = 7.25`):** The set of all decisions is called the operating policy or, more simply, the policy.
- **`FactoredSpectral_C0`** (`ggs=0.350`, `signed_ord_F1=1.000`, `gram_fid=0.350`, `lemma_F1=1.000`, `ext_nll=7.16`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The set of all his decisions called operating policy more simply to be a policy.
- **`Unordered_NoPhaseClock`** (`ggs=0.238`, `signed_ord_F1=0.300`, `gram_fid=0.793`, `lemma_F1=1.000`, `ext_nll=6.23`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The set of all more simply called operating policy, and his first policy of the policy was a decisions of their first to be with his decisions.
- **`OD_SlotDump`** (`ggs=0.170`, `signed_ord_F1=1.000`, `gram_fid=0.170`, `lemma_F1=1.000`, `ext_nll=9.36`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The set of all decisions called operating policy more simply policy
- **`Hybrid_DisclosedMKN4`** (`ggs=0.631`, `signed_ord_F1=1.000`, `gram_fid=0.631`, `lemma_F1=1.000`, `ext_nll=5.72`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The set of all his decisions were called to a two or operating in the policy was more simply and her first two or by a policy.

### `[gutenberg_fiction]` Prompt: `"MY girls were nothing"`
- **Human Source (`ext_nll = 6.06`):** MY girls were nothing to her, and yet they used to be foolish enough; but as for Miss Marianne, she is quite an altered creature.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.933`, `lemma_F1=0.222`, `ext_nll=5.41`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): MY girls were nothing to the first yet used by a two or an all, and used by a no used in the first used by his.
- **`Unordered_NoPhaseClock`** (`ggs=0.241`, `signed_ord_F1=0.250`, `gram_fid=0.966`, `lemma_F1=1.000`, `ext_nll=6.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): MY girls were nothing to the creature of his altered enough yet quite in the Marianne Miss and foolish used by a two or an all.
- **`OD_SlotDump`** (`ggs=0.113`, `signed_ord_F1=1.000`, `gram_fid=0.113`, `lemma_F1=1.000`, `ext_nll=9.08`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): MY girls were nothing yet used foolish enough Miss Marianne quite altered creature
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.669`, `lemma_F1=0.222`, `ext_nll=4.67`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): MY girls were nothing to the first two or in which he was yet to be used by the I used a two or at his first.

### `[gutenberg_fiction]` Prompt: `"Of his sense and"`
- **Human Source (`ext_nll = 6.44`):** Of his sense and his goodness," continued Elinor, "no one can, I think, be in doubt, who has seen him often enough to engage him in unreserved conversation.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.490`, `lemma_F1=0.000`, `ext_nll=4.35`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Of his sense and the game was used for her.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.490`, `lemma_F1=0.000`, `ext_nll=4.35`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Of his sense and the game was used for her.
- **`OD_SlotDump`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.049`, `lemma_F1=0.917`, `ext_nll=8.59`, `bpe=True`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Of his sense and goodness continued Elinorno can think doubt seen him often enough engage him unreserved conversation
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.254`, `lemma_F1=0.000`, `ext_nll=5.23`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Of his sense and yet another landfall on the Y.

## Seed `45712` (`test_sealed`)

### `[wt103_encyclopedia]` Prompt: `"It was the sixth"`
- **Human Source (`ext_nll = 5.38`):** It was the sixth event produced under the No Way Out name and starred wrestlers from the SmackDown! brand.
- **`FactoredSpectral_C0`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.642`, `lemma_F1=0.000`, `ext_nll=3.90`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the sixth of his career and there is an example of their home.
- **`Unordered_NoPhaseClock`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.642`, `lemma_F1=0.000`, `ext_nll=3.90`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the sixth of his career and there is an example of their home.
- **`OD_SlotDump`** (`ggs=0.334`, `signed_ord_F1=1.000`, `gram_fid=0.334`, `lemma_F1=1.000`, `ext_nll=7.36`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): It was the sixth event produced under No Way Out name starred wrestlers SmackDown! brand
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.570`, `lemma_F1=0.000`, `ext_nll=3.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): It was the sixth to be written about his life in the United Kingdom and received a nomination at the end of it.

### `[wt103_encyclopedia]` Prompt: `"The site is known"`
- **Human Source (`ext_nll = 5.18`):** The site is known as the location where the first steel plow was invented by John Deere in 1837.
- **`FactoredSpectral_C0`** (`ggs=0.603`, `signed_ord_F1=0.833`, `gram_fid=0.724`, `lemma_F1=0.923`, `ext_nll=6.40`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The site is known for his location where the steel of a plow invented John Deere.
- **`Unordered_NoPhaseClock`** (`ggs=0.262`, `signed_ord_F1=0.389`, `gram_fid=0.675`, `lemma_F1=0.923`, `ext_nll=6.55`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The site is known for his steel plow Deere where John and invented in the location.
- **`OD_SlotDump`** (`ggs=0.084`, `signed_ord_F1=0.833`, `gram_fid=0.101`, `lemma_F1=0.923`, `ext_nll=8.44`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): The site is known location where steel plow invented John Deere
- **`Hybrid_DisclosedMKN4`** (`ggs=0.480`, `signed_ord_F1=0.833`, `gram_fid=0.576`, `lemma_F1=0.923`, `ext_nll=5.95`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): The site is known to have a two or location where the steel plow invented by John Deere.

### `[ptb_wsj_news]` Prompt: `"Sterling had completed a"`
- **Human Source (`ext_nll = 6.63`):** Sterling had completed a five-year contract for nasa but lost its bid for renewal.
- **`FactoredSpectral_C0`** (`ggs=0.238`, `signed_ord_F1=0.556`, `gram_fid=0.428`, `lemma_F1=0.769`, `ext_nll=8.06`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Sterling had completed a fiveyear of contract nasa lost his bid and the renewal.
- **`Unordered_NoPhaseClock`** (`ggs=0.143`, `signed_ord_F1=0.278`, `gram_fid=0.514`, `lemma_F1=0.769`, `ext_nll=7.65`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Sterling had completed a bid of fiveyear nasa lost the contract to his renewal.
- **`OD_SlotDump`** (`ggs=0.036`, `signed_ord_F1=0.556`, `gram_fid=0.064`, `lemma_F1=0.769`, `ext_nll=9.95`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Sterling had completed a fiveyear contract nasa lost bid renewal
- **`Hybrid_DisclosedMKN4`** (`ggs=0.484`, `signed_ord_F1=0.556`, `gram_fid=0.871`, `lemma_F1=0.769`, `ext_nll=5.82`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sterling had completed a fiveyear contract to be the nasa and lost his bid for the first two or by a renewal.

### `[ptb_wsj_news]` Prompt: `"Sci tv's six stations"`
- **Human Source (`ext_nll = 7.88`):** Sci tv's six stations once were part of storer communications.
- **`FactoredSpectral_C0`** (`ggs=0.564`, `signed_ord_F1=1.000`, `gram_fid=0.564`, `lemma_F1=1.000`, `ext_nll=6.11`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sci tv's six stations and once part of his storer or were in the communications.
- **`Unordered_NoPhaseClock`** (`ggs=0.477`, `signed_ord_F1=0.833`, `gram_fid=0.573`, `lemma_F1=1.000`, `ext_nll=6.14`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sci tv's six stations and once part of his communications, and was storer.
- **`OD_SlotDump`** (`ggs=0.211`, `signed_ord_F1=1.000`, `gram_fid=0.211`, `lemma_F1=1.000`, `ext_nll=9.50`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Sci tv's six stations's once part storer communications
- **`Hybrid_DisclosedMKN4`** (`ggs=0.314`, `signed_ord_F1=1.000`, `gram_fid=0.314`, `lemma_F1=1.000`, `ext_nll=5.76`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): Sci tv's six stations and the once part of a storer was to have an or by their communications.

### `[brown_learned_nonfiction]` Prompt: `"All of which brings"`
- **Human Source (`ext_nll = 5.11`):** All of which brings up another problem in the use of psychoanalytic insight in a literary work.
- **`FactoredSpectral_C0`** (`ggs=0.986`, `signed_ord_F1=1.000`, `gram_fid=0.986`, `lemma_F1=1.000`, `ext_nll=5.64`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): All of which brings up another problem of his use of its psychoanalytic was insight to literary work.
- **`Unordered_NoPhaseClock`** (`ggs=0.667`, `signed_ord_F1=0.667`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=4.74`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): All of which brings up another problem of his work on the use of literary insight, and was also a psychoanalytic.
- **`OD_SlotDump`** (`ggs=0.216`, `signed_ord_F1=1.000`, `gram_fid=0.216`, `lemma_F1=1.000`, `ext_nll=6.69`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): All of which brings up another problem use psychoanalytic insight literary work
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.520`, `lemma_F1=0.250`, `ext_nll=5.13`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): All of which brings up the first to be another, and she has a two or another of his The by another in an all but.

### `[brown_learned_nonfiction]` Prompt: `"Furthermore, it has made"`
- **Human Source (`ext_nll = 7.26`):** Furthermore, it has made an exact assessment of the removal mechanisms possible.
- **`FactoredSpectral_C0`** (`ggs=1.000`, `signed_ord_F1=1.000`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=7.57`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Furthermore, it has made the exact of assessment and her removal in mechanisms possible.
- **`Unordered_NoPhaseClock`** (`ggs=0.400`, `signed_ord_F1=0.400`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=6.77`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Furthermore, it has made the exact of possible mechanisms to his removal and assessment.
- **`OD_SlotDump`** (`ggs=0.074`, `signed_ord_F1=1.000`, `gram_fid=0.074`, `lemma_F1=1.000`, `ext_nll=11.22`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Furthermore, it has made exact assessment removal mechanisms possible
- **`Hybrid_DisclosedMKN4`** (`ggs=0.000`, `signed_ord_F1=0.000`, `gram_fid=0.239`, `lemma_F1=0.333`, `ext_nll=5.12`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.042`): Furthermore, it has made the first of his two or by a be exact in which he did on her first two or by a were in.

### `[gutenberg_fiction]` Prompt: `"Nothing could be more"`
- **Human Source (`ext_nll = 6.17`):** Nothing could be more expressive of attachment to them all, than Willoughby's behaviour.
- **`FactoredSpectral_C0`** (`ggs=0.999`, `signed_ord_F1=1.000`, `gram_fid=0.999`, `lemma_F1=1.000`, `ext_nll=6.68`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Nothing could be more expressive and the attachment them than a Willoughby's behaviour.
- **`Unordered_NoPhaseClock`** (`ggs=0.500`, `signed_ord_F1=0.500`, `gram_fid=1.000`, `lemma_F1=1.000`, `ext_nll=5.90`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Nothing could be more than the attachment of them, and Willoughby's behaviour, and expressive.
- **`OD_SlotDump`** (`ggs=0.245`, `signed_ord_F1=1.000`, `gram_fid=0.245`, `lemma_F1=1.000`, `ext_nll=7.47`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Nothing could be more expressive attachment them than Willoughby's behaviour
- **`Hybrid_DisclosedMKN4`** (`ggs=0.210`, `signed_ord_F1=0.286`, `gram_fid=0.736`, `lemma_F1=0.667`, `ext_nll=4.99`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): Nothing could be more expressive and the first two or in which he was a two or by the attachment to them as they are in their.

### `[gutenberg_fiction]` Prompt: `"I hope you will"`
- **Human Source (`ext_nll = 5.46`):** I hope you will be a great deal at Combe Magna.
- **`FactoredSpectral_C0`** (`ggs=0.074`, `signed_ord_F1=0.235`, `gram_fid=0.313`, `lemma_F1=0.571`, `ext_nll=6.13`, `bpe=False`, `dblV=True`, `clash=True`, `leak=False`, `rep4=0.000`): I hope you will be great deal of the Combe Magna believe it was a want of more schools where white and her Negro together can do the first two or a do, and was at the
- **`Unordered_NoPhaseClock`** (`ggs=0.073`, `signed_ord_F1=0.197`, `gram_fid=0.373`, `lemma_F1=0.533`, `ext_nll=6.70`, `bpe=False`, `dblV=True`, `clash=False`, `leak=False`, `rep4=0.000`): I hope you will attend more white and where the great deal of his schools can believe it was Combe together in the Magna want Negro, and do a first by an all had.
- **`OD_SlotDump`** (`ggs=0.127`, `signed_ord_F1=1.000`, `gram_fid=0.127`, `lemma_F1=1.000`, `ext_nll=8.21`, `bpe=False`, `dblV=False`, `clash=False`, `leak=False`, `rep4=0.000`): I hope you will great deal Combe Magna
- **`Hybrid_DisclosedMKN4`** (`ggs=0.184`, `signed_ord_F1=0.353`, `gram_fid=0.520`, `lemma_F1=0.667`, `ext_nll=5.61`, `bpe=False`, `dblV=False`, `clash=True`, `leak=False`, `rep4=0.000`): I hope you will be the great and that his first deal with Combe at the Magna is also believe that I want to more schools where the white, for his first two or.
