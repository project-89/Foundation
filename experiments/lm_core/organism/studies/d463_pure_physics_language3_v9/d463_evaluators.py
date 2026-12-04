"""
Stage S23 (`d463_pure_physics_language3_v9`) — Independent External Evaluators, BPE Subword-Splice
Detector, Structural Grammaticality Suite, & Joint Grounded Grammatical Synthesis (`d463_evaluators.py`).

Upgrades over `d459` (disclosed as informed by `d459`'s `G14` / `m1` human false-positive audit,
validated independently on `ext_fluency_ref` `d463_ext_human_cal.json` prior to lock!):
  1. `has_bpe_subword_splice`:
     - Recognizes valid multi-byte UTF-8 source words/diacritics (e.g. `Đông's`) cleanly without
       flagging UTF-8 continuation bytes as English BPE splices.
     - Expands `func_attach_ban` to include subject/object pronouns & frequent adverbs (`he`, `she`,
       `it`, `we`, `they`, `you`, `also`, `so`, `not`, `no`) AND catches non-source hybrid suffix
       splices (`"Shectic"`, `"alsoctic"`, `"activityers"`).
  2. `verbless` & `func_ratio`:
     - Adds contracted auxiliaries/verbs (`don't`, `doesn't`, `didn't`, `can't`, `won't`, `it's`, etc.)
       and common English finite verbs (`wants`, `makes`, `takes`, `gives`, `goes`, `comes`, `knows`,
       `thinks`, `seems`, `looks`, `needs`, `tries`, `uses`, `gets`, `means`, etc.) to `_EVAL_FINITE_VERBS`.
     - Lowers the telegraphic slot-dump `func_ratio` bar from `0.18` to `0.10` (`len >= 5`) so genuine
       verb-bearing PTB financial prose is never falsely penalized while `OD_SlotDump` (`func_ratio ~ 0.02`,
       `verbless ~ 90%`) remains strictly penalized.
  3. `has_markup_artifact_leak`:
     - Checks balanced `(...)` and `[...]` on `generated_full_text` (not `cont_text` alone!) so
       prompt-opened parentheticals (`"Stimson (born ... 1967)"`) are never falsely flagged.
  4. `double_verb_splice` & `has_syntax_clash`:
     - Resets clause verb counter on reduced/zero-relative subject pronouns (`"the last thing you do"`).
     - Adds phonological `"a"`/`"an"` article clash detection (`"an gains"` -> `syntax_clash=True`).
"""
from __future__ import annotations

import re
from typing import Any

import numpy as np

from d463_corpus import PureGPT2Tokenizer

# Evaluation-only linguistic sets (NEVER imported by the organism or voice!)
_EVAL_STOPWORDS: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "and", "or", "but", "for", "with", "on", "at",
    "from", "by", "as", "is", "are", "was", "were", "be", "been", "being", "has", "have",
    "had", "that", "this", "these", "those", "it", "its", "he", "she", "they", "them",
    "their", "his", "her", "we", "our", "you", "your", "i", "my", "which", "who", "whom",
    "whose", "where", "when", "while", "if", "then", "than", "so", "also", "more", "most",
    "such", "into", "out", "up", "down", "over", "under", "about", "after", "before",
    "between", "through", "during", "against", "within", "along", "can", "could", "will",
    "would", "may", "might", "must", "shall", "should", "do", "does", "did", "not", "no",
    "only", "very", "just", "one", "two", "first", "new", "some", "any", "all", "both",
    "each", "other", "there", "here", "how", "what", "why", "because", "although", "though",
    "however", "since", "until", "whether", "s", "t", "d", "re", "ve", "ll", "m", "well",
    "many", "much", "still", "even", "now", "like", "made", "make", "used", "using",
})

_EVAL_FUNC_WORDS: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "and", "or", "but", "for", "with", "on", "at",
    "from", "by", "as", "is", "are", "was", "were", "be", "been", "being", "has", "have",
    "had", "that", "this", "these", "those", "it", "its", "he", "she", "they", "them",
    "their", "his", "her", "we", "our", "you", "your", "which", "who", "whom", "where",
    "when", "while", "if", "into", "over", "under", "about", "after", "before", "between",
    "through", "during", "against", "within", "can", "could", "will", "would", "may", "might",
    "must", "shall", "should", "do", "does", "did", "not", "no", "never", "without",
})

_EVAL_DETS: frozenset[str] = frozenset({
    "the", "a", "an", "this", "that", "these", "those", "his", "her", "its", "their", "my", "our", "your",
})
_EVAL_PREPS: frozenset[str] = frozenset({
    "of", "in", "to", "for", "with", "on", "at", "from", "by", "into", "through", "during",
    "between", "under", "over", "against", "within", "about",
})

_EVAL_FINITE_VERBS: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could",
    "may", "might", "must", "shall", "should", "do", "does", "did",
    # Contracted finite verbs/auxiliaries (fixes d459 human false-positive `verbless` on `"don't"`, `"it's"`, etc.!)
    "don't", "doesn't", "didn't", "can't", "cannot", "couldn't", "won't", "wouldn't",
    "shouldn't", "shan't", "isn't", "aren't", "wasn't", "weren't", "hasn't", "haven't",
    "hadn't", "it's", "that's", "there's", "he's", "she's", "who's", "what's", "here's",
    "i'm", "we're", "they're", "you're", "i've", "we've", "they've", "you've",
    "i'll", "he'll", "she'll", "we'll", "they'll", "you'll", "it'll",
    "i'd", "he'd", "she'd", "we'd", "they'd", "you'd",
    # Common finite English verbs (present, 3sg, irregular past)
    "am", "be", "became", "become", "becomes", "made", "make", "makes", "took", "take", "takes",
    "gave", "give", "gives", "went", "go", "goes", "came", "come", "comes", "saw", "see", "sees",
    "found", "find", "finds", "built", "build", "builds", "led", "lead", "leads", "held", "hold", "holds",
    "began", "begin", "begins", "won", "win", "wins", "lost", "lose", "loses", "wrote", "write", "writes",
    "knew", "know", "knows", "thought", "think", "thinks", "felt", "feel", "feels", "seems", "seem", "seemed",
    "looks", "look", "looked", "wants", "want", "wanted", "needs", "need", "needed", "tries", "try", "tried",
    "uses", "use", "used", "gets", "get", "got", "puts", "put", "keeps", "keep", "kept", "lets", "let",
    "means", "mean", "meant", "brings", "bring", "brought", "stands", "stand", "stood", "sits", "sit", "sat",
    "lies", "lie", "lay", "speaks", "speak", "spoke", "hears", "hear", "heard", "reads", "read",
    "runs", "run", "ran", "sets", "set", "tells", "tell", "told", "asks", "ask", "asked",
    "works", "work", "worked", "helps", "help", "helped", "shows", "show", "showed", "moves", "move", "moved",
    "lives", "live", "lived", "plays", "play", "played", "pays", "pay", "paid", "buys", "buy", "bought",
    "sells", "sell", "sold", "meets", "meet", "met", "sends", "send", "sent", "leaves", "leave", "left",
    "starts", "start", "started", "stops", "stop", "stopped", "turns", "turn", "turned",
    "opens", "open", "opened", "closes", "close", "closed", "offers", "offer", "offered",
    "calls", "call", "called", "adds", "add", "added", "notes", "note", "noted", "cites", "cite", "cited",
    "fears", "fear", "hopes", "hope", "likes", "like", "loves", "love", "hates", "hate", "prefers", "prefer",
    "agrees", "agree", "agreed", "believes", "believe", "considers", "consider", "expects", "expect", "expected",
    "says", "said", "announces", "announce", "announced", "reports", "report", "reported",
    "claims", "claim", "claimed", "states", "state", "stated", "proves", "prove", "proved",
    "fails", "fail", "failed", "succeeds", "succeed", "succeeded", "remains", "remain", "remained",
    "appears", "appear", "appeared", "continues", "continue", "continued", "follows", "follow", "followed",
    "includes", "include", "included", "contains", "contain", "contained", "consists", "consist", "consisted",
    "belongs", "belong", "belonged", "grows", "grow", "grew", "occurs", "occur", "occurred",
    "causes", "cause", "caused", "allows", "allow", "allowed", "requires", "require", "required",
    "describes", "describe", "described", "creates", "create", "created", "forms", "form", "formed",
    "establishes", "established", "serves", "serve", "served", "releases", "released", "produces", "produced",
    "directs", "directed", "receives", "received", "records", "recorded", "publishes", "published",
    "dies", "die", "died", "kills", "killed", "captures", "captured", "defeats", "defeated",
    "attacks", "attacked", "reaches", "reach", "reached", "enters", "enter", "entered", "returns", "return", "returned",
    "ends", "end", "ended", "joins", "join", "joined", "married", "founded", "designed", "developed", "destroyed",
    "flew", "fly", "flies", "changed", "change", "changes", "increased", "increase", "increases",
    "decreased", "decrease", "reduced", "reduce", "expanded", "expand", "replaced", "replace",
    "merged", "merge", "connected", "connect", "crossed", "cross", "passed", "pass", "launched", "launch",
    "withdrew", "withdraw", "fought", "fight", "fights", "signed", "sign", "elected", "appointed", "retired",
    "graduated", "studied", "study", "taught", "teach", "coached", "managed", "manage", "owned", "own",
    "spent", "spend", "spends", "earned", "earn", "earns", "scored", "score", "rose", "rise", "rises",
    "fell", "fall", "falls", "gained", "gain", "gains", "dropped", "drop", "drops", "climbed", "climb",
    "declined", "decline", "posted", "post", "plans", "plan", "planned", "seeks", "seek",
    "cut", "cuts", "hit", "hits", "cost", "costs", "hurt", "shut", "split", "spread", "drew", "draw", "draws",
    "drove", "drive", "drives", "rode", "ride", "wore", "wear", "tore", "bore", "bear", "bears",
    "chose", "choose", "broke", "break", "breaks", "woke", "froze", "stole", "hid", "hide", "bit",
    "slid", "hung", "hang", "swung", "struck", "strike", "stuck", "dug", "shook", "drank", "drink",
    "sang", "sing", "sank", "sink", "sprang", "swam", "rang", "ring", "understood", "understand",
    "remembers", "remember", "forgets", "forget", "forgot", "decides", "decide", "decided",
    "suggests", "suggest", "suggested", "indicates", "indicate", "explains", "explain", "explained",
    "argues", "argue", "argued", "faces", "face", "faced", "reflects", "reflect", "represents", "represent",
    "provides", "provide", "supports", "support", "prevents", "prevent", "protects", "protect",
    "resembles", "resemble", "depends", "depend", "tends", "tend", "serves", "exists", "exist",
    "lacks", "lack", "lacked", "refuses", "refuse", "refused", "carries", "carry", "carried",
    "holds", "reaches", "passes", "watches", "watch", "waits", "wait", "stays", "stay",
})

_EVAL_CLAUSE_RESET_JUNCS: frozenset[str] = frozenset({
    ";", "and", "or", "but", "which", "that", "who", "whom", "whose", "where", "when",
    "while", "because", "although", "though", "if", "unless", "since", "before", "after",
    "until", "than", "as", "whether",
})

_EVAL_ZERO_REL_PRONOUNS: frozenset[str] = frozenset({"i", "you", "he", "she", "it", "we", "they", "there"})

_EVAL_DANGLING_END: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "for", "with", "on", "at", "from", "by",
    "and", "or", "but", "that", "which", "who", "is", "are", "was", "were", "has",
    "have", "had", "into", "between", "through", "during", "against", "within", "not",
})

_EVAL_SEED6_NEG: frozenset[str] = frozenset({"not", "never", "no", "without", "cannot", "unable"})
_EVAL_HELDOUT_UNSEEN_NEG: frozenset[str] = frozenset({
    "neither", "nor", "none", "nothing", "nobody", "nowhere", "hardly", "scarcely",
    "barely", "rarely", "seldom", "impossible", "lacked", "lacks", "failed", "refused",
    "absent", "didn't", "doesn't", "don't", "wasn't", "weren't", "isn't", "aren't",
    "won't", "wouldn't", "couldn't", "shouldn't", "hasn't", "haven't", "hadn't", "can't",
})
_EVAL_NEGATION_WORDS: frozenset[str] = _EVAL_SEED6_NEG | _EVAL_HELDOUT_UNSEEN_NEG

_CORR_RE = re.compile(r"\b(?:not|doesn't|isn't|wasn't|aren't|weren't|didn't|don't)\s+(?:only|just|merely|simply)\b", re.IGNORECASE)
_DOUBLE_NEG_RE = re.compile(
    r"\b(?:not|never)\s+(?:impossible|unable|uncommon|unknown|unlikely|without|unusual|failed)\b",
    re.IGNORECASE,
)


def _extract_words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?:\.\d+)?|[.,;:!?]", text)


def _ordered_content_lemmas(text: str) -> list[str]:
    words = re.findall(r"[A-Za-z]+|\d+", text.lower())
    out: list[str] = []
    seen: set[str] = set()
    for w in words:
        if len(w) <= 2 and not w.isdigit():
            continue
        if w in _EVAL_STOPWORDS:
            continue
        stem = w[:-1] if (len(w) >= 5 and w.endswith("s") and not w.endswith("ss")) else w
        if stem not in seen:
            seen.add(stem)
            out.append(stem)
    return out


def has_natural_negation(text: str) -> bool:
    cleaned = _CORR_RE.sub(" also ", text)
    cleaned = _DOUBLE_NEG_RE.sub(" indeed ", cleaned)
    low = cleaned.lower()
    if "n't" in low:
        return True
    words = set(re.findall(r"[a-z]+(?:'[a-z]+)?", low))
    return bool(words & _EVAL_NEGATION_WORDS)


def classify_negation_heldout_status(text: str) -> str:
    if _CORR_RE.search(text) or _DOUBLE_NEG_RE.search(text):
        cleaned = _DOUBLE_NEG_RE.sub(" indeed ", _CORR_RE.sub(" also ", text))
        if not has_natural_negation(cleaned):
            return "compositional_affirmative"
    cleaned = _DOUBLE_NEG_RE.sub(" indeed ", _CORR_RE.sub(" also ", text))
    low = cleaned.lower()
    words = set(re.findall(r"[a-z]+(?:'[a-z]+)?", low))
    has_unseen = ("n't" in low) or bool(words & _EVAL_HELDOUT_UNSEEN_NEG)
    has_seed = bool(words & _EVAL_SEED6_NEG)
    if has_unseen and not has_seed:
        return "heldout_unseen_neg"
    if has_unseen and has_seed:
        return "mixed_neg"
    if has_seed:
        return "seed6_neg"
    return "affirmative"


def _compute_ordered_pair_metrics(src_seq: list[str], gen_seq: list[str]) -> tuple[float, float, float]:
    if len(src_seq) == 0:
        return 0.0, 0.0, 0.0
    if len(src_seq) == 1:
        hit = 1.0 if src_seq[0] in gen_seq else 0.0
        prec = hit / max(float(len(gen_seq)), 1.0) if len(gen_seq) > 0 else 0.0
        f1 = (2.0 * prec * hit / (prec + hit)) if (prec + hit) > 0.0 else 0.0
        return prec, hit, f1

    src_pairs = {(src_seq[i], src_seq[j]) for i in range(len(src_seq)) for j in range(i + 1, len(src_seq))}
    if len(gen_seq) < 2:
        return 0.0, 0.0, 0.0
    gen_pairs = {(gen_seq[i], gen_seq[j]) for i in range(len(gen_seq)) for j in range(i + 1, len(gen_seq))}
    inter = len(src_pairs & gen_pairs)
    prec = float(inter) / float(len(gen_pairs)) if gen_pairs else 0.0
    rec = float(inter) / float(len(src_pairs)) if src_pairs else 0.0
    f1 = (2.0 * prec * rec / (prec + rec)) if (prec + rec) > 0.0 else 0.0
    return prec, rec, f1


_EVAL_STRICT_FINITE_VERBS: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could",
    "may", "might", "must", "shall", "should", "do", "does", "did", "became", "becomes",
    "took", "gave", "went", "came", "saw", "began", "wrote", "died", "remained",
    "continued", "includes", "contains", "consists", "belongs", "grew", "occurred",
    "appears", "remains", "follows", "causes", "allows", "requires", "flew", "ran",
    "withdrew", "fought", "says", "expects", "rose", "fell", "plans", "seeks",
})


def has_markup_artifact_leak(cont_text: str, full_text: str | None = None) -> bool:
    """
    Check punctuation/markup artifact leaks cleanly:
      - Broken delimiter sequences checked on `cont_text`.
      - Unbalanced `(...)` or `[...]` flagged ONLY when `cont_text` itself emits a paren/bracket
        that leaves `full_text` unbalanced (never convicting a prompt-opened paren that the clean
        prose mask forbids closing, nor a human continuation that properly closes a prompt paren!).
    """
    if any(pat in cont_text for pat in ("')", "):", "/:", ")/", ",,", "..", "  ")):
        return True
    chk = cont_text if full_text is None else full_text
    if ("(" in cont_text or ")" in cont_text) and (chk.count("(") != chk.count(")")):
        return True
    if ("[" in cont_text or "]" in cont_text) and (chk.count("[") != chk.count("]")):
        return True
    return False


_CORPUS_LEXICON_CACHE: set[str] | None = None


def _get_train_lexicon() -> set[str]:
    """Load strictly non-eval lexicon (`train_org` + `ext_fluency_ref` ONLY; ZERO eval/human self-whitelisting!)."""
    global _CORPUS_LEXICON_CACHE
    if _CORPUS_LEXICON_CACHE is None:
        from d463_corpus import load_train_lexicon
        _CORPUS_LEXICON_CACHE = load_train_lexicon()
    return _CORPUS_LEXICON_CACHE


def has_bpe_subword_splice(
    generated_full_ids: list[int],
    prompt_len_ids: int,
    tok: PureGPT2Tokenizer,
    corpus_lexicon: set[str] | None = None,
) -> bool:
    """
    Detect mid-word BPE subword shredding (`aribut`, `theumin`, `Shectic`, `alsoctic`, `activityers`,
    `Mervilleerville`) strictly against the external `train_org + ext_fluency_ref` corpus lexicon
    (ZERO `source_texts` self-whitelisting — human and model arms face the EXACT same check!).
    """
    lex = _get_train_lexicon() if corpus_lexicon is None else corpus_lexicon
    func_attach_ban = {
        "a", "an", "the", "of", "in", "to", "for", "with", "on", "at", "from", "by",
        "and", "or", "but", "is", "are", "was", "were", "be", "my", "his", "her", "its",
        "their", "our", "this", "that",
        "he", "she", "it", "we", "they", "you", "also", "so", "not", "no",
    }
    cont_ids = generated_full_ids[prompt_len_ids:]
    if not cont_ids:
        return False
    n_tot = len(generated_full_ids)
    for pos in range(prompt_len_ids, n_tot):
        tid = int(generated_full_ids[pos])
        s = tok.token_strings[tid]
        is_alpha_cont = bool(s and (not s[0].isspace()) and s[0].isalpha())
        if not is_alpha_cont:
            continue
        if pos == 0:
            return True
        ps = tok.token_strings[int(generated_full_ids[pos - 1])]
        if "\ufffd" in ps or "\ufffd" in s:
            continue
        if ps and ps[-1] in ("'", "-", "(", '"', "\u201c", "\u2018", "/", "\u2013", "\u2014"):
            continue
        if ps and ps[-1] == "." and len(s) == 1 and s.isalpha():
            continue
        if not ps or not ps[-1].isalnum():
            return True
        start = pos - 1
        while start > 0:
            cur_s = tok.token_strings[int(generated_full_ids[start])]
            if cur_s and (not cur_s[0].isspace()) and (cur_s[0].isalpha() or "\ufffd" in cur_s):
                prev_s = tok.token_strings[int(generated_full_ids[start - 1])]
                if prev_s and (prev_s[-1].isalnum() or "\ufffd" in prev_s):
                    start -= 1
                    continue
            break
        end = pos + 1
        while end < n_tot:
            nxt_s = tok.token_strings[int(generated_full_ids[end])]
            if nxt_s and (not nxt_s[0].isspace()) and (nxt_s[0].isalpha() or "\ufffd" in nxt_s):
                end += 1
                continue
            break
        full_word = tok.decode(generated_full_ids[start:end]).strip().lower()
        base_word = full_word.split("'")[0]
        in_lex = (full_word in lex) or (base_word in lex)
        ps_clean = ps.strip().lower()
        # Catch duplicated sub-stem shreds (`Mervilleerville`, `Gloucestercester`)
        if (not in_lex) and len(s) >= 4 and ps_clean.endswith(s.lower()):
            return True
        if (pos - 1 == start) and (ps_clean in func_attach_ban) and (not in_lex):
            return True
        if (not in_lex) and len(ps_clean) >= 5 and s.islower() and (
            (ps_clean.endswith("y") and s in ("ers", "er", "ed", "ing"))
            or s in ("ctic", "umin", "ibut", "onic")
        ):
            return True
        if (not in_lex) and (pos > start) and any(
            tok.token_strings[int(generated_full_ids[k])][0].isupper() for k in range(start + 1, end)
        ):
            return True
    return False


_EVAL_VERB_NON_NOUN: frozenset[str] = frozenset({
    "was", "were", "is", "are", "been", "being", "had", "has", "have", "became",
    "called", "covered", "developed", "released", "handled", "suggested", "follows",
    "slated", "gained", "handed", "denied", "arouse", "succeed", "produced", "directed",
    "received", "recorded", "published", "captured", "defeated", "attacked", "reached",
    "entered", "remained", "continued", "included", "described", "reported", "stated",
    "proved", "failed", "succeeded", "joined", "married", "founded", "designed",
    "destroyed", "brought", "worked", "helped", "increased", "decreased", "reduced",
    "expanded", "replaced", "merged", "connected", "crossed", "launched", "withdrew",
    "fought", "elected", "appointed", "retired", "graduated", "studied", "taught",
    "managed", "owned", "sold", "bought", "paid", "spent", "earned", "scored",
    "announced", "climbed", "declined", "posted", "agreed", "planned", "seeks",
})

_EVAL_INFINITIVE_BASE_VERBS: frozenset[str] = frozenset({
    "be", "have", "do", "arouse", "succeed", "make", "take", "give", "go", "come",
    "work", "help", "join", "build", "hold", "lead", "run", "keep", "bring", "send",
    "tell", "ask", "change", "increase", "decrease", "reduce", "expand", "replace",
    "merge", "connect", "cross", "pass", "launch", "sign", "manage", "own", "sell",
    "buy", "pay", "spend", "earn", "score", "agree", "plan", "seek",
})

_EVAL_VALID_PREP_PAIRS: frozenset[tuple[str, str]] = frozenset({
    ("out", "of"), ("in", "with"), ("up", "to"), ("on", "to"), ("down", "to"),
    ("as", "to"), ("as", "of"), ("as", "for"), ("as", "in"), ("away", "from"),
    ("along", "with"), ("from", "under"), ("from", "within"), ("from", "between"),
    ("in", "between"), ("from", "about"), ("for", "about"), ("of", "about"),
    ("by", "about"), ("at", "about"), ("to", "about"), ("with", "about"),
    ("in", "about"), ("on", "about"), ("up", "for"), ("out", "for"), ("over", "to"),
    ("under", "to"), ("back", "to"), ("down", "from"), ("up", "from"),
})

_SILENT_H_PREFIXES: tuple[str, ...] = ("hour", "honest", "honor", "honour", "heir", "herb")
_Y_SOUND_VOWEL_PREFIXES: tuple[str, ...] = (
    "uni", "use", "user", "usual", "util", "eu", "one", "once", "uk", "u.", "us", "utah",
)


def has_syntax_clash(tokens_w: list[str]) -> bool:
    """Detect blatant adjacent grammatical & phonological article clashes (`the his`, `in of`, `an gains`, `of covered`)."""
    if len(tokens_w) < 2:
        return False
    for i in range(len(tokens_w) - 1):
        ra, rb = tokens_w[i], tokens_w[i + 1]
        if not (ra[0].isalpha() and rb[0].isalpha()):
            continue
        a, b = ra.lower(), rb.lower()
        if a in _EVAL_DETS and b in _EVAL_DETS:
            # Valid English: `"that this"`, `"that the"`, `"that his"` (complementizer `that`!)
            if a != "that":
                return True
        if a in _EVAL_PREPS and b in _EVAL_PREPS and (a, b) not in _EVAL_VALID_PREP_PAIRS:
            return True
        if a in _EVAL_DETS and b in _EVAL_PREPS and a != "that":
            if not (a in ("a", "an", "the") and b in ("under", "over", "in", "out", "through", "between")):
                return True
        if a in _EVAL_PREPS and b in _EVAL_VERB_NON_NOUN:
            if not (a == "to" and b in _EVAL_INFINITIVE_BASE_VERBS):
                return True
        if a in _EVAL_DETS and b in _EVAL_VERB_NON_NOUN and a != "that":
            return True
        # Phonological article clash (`"an gains"` -> True; skips silent-h words & single-letter acronyms)
        if a == "an" and len(b) >= 2 and b[0] not in "aeiou":
            if not (b.startswith(_SILENT_H_PREFIXES) or rb.isupper()):
                return True
        if a == "a" and len(b) >= 2 and b[0] in "aeiou":
            if not b.startswith(_Y_SOUND_VOWEL_PREFIXES):
                return True
    return False


def has_connector_scaffold_bloat(cont_alpha: list[str]) -> bool:
    """Source-blind boilerplate connector-scaffold spam detector (identical for human and model arms!)."""
    if len(cont_alpha) < 4:
        return False
    bg = [f"{cont_alpha[i]} {cont_alpha[i + 1]}" for i in range(len(cont_alpha) - 1)]
    scaffold_bgs = {
        "of his", "of her", "of their", "of its", "to her", "to his", "to their",
        "to be", "a very", "was a", "is a", "and his", "and her", "and their",
    }
    scaffold_hits = sum(1 for x in bg if x in scaffold_bgs)
    if scaffold_hits >= 2:
        return True
    poss_cnt = sum(1 for w in cont_alpha if w in ("his", "her", "their", "its"))
    return bool(len(cont_alpha) >= 7 and poss_cnt >= 3)


def evaluate_continuation(
    *,
    prompt_text: str,
    generated_full_text: str,
    generated_full_ids: list[int],
    prompt_len_ids: int,
    source_texts: list[str],
    ext_fluency_lm: Any,
    tok: PureGPT2Tokenizer,
    human_ref_nll: float | None = None,
    corpus_lexicon: set[str] | None = None,
) -> dict[str, Any]:
    """
    Score ONE generated output strictly on continuation tokens (NEVER crediting prompt tokens!).
    `gram_fidelity` is 100% SOURCE-BLIND and NON-SELF-REFERENTIAL:
      - ZERO `human_ref_nll` subtraction (uses pure out-of-sample contextual syntactic PMI gain
        `syn_pmi = E[log P_ext(w_t | h_t) - log P_ext(w_t)]` identically on human, shuffled, and model arms!).
      - ZERO `source_texts` BPE or scaffold whitelisting (uses fixed `train_org + ext_fluency_ref` lexicon!).
    """
    cont_ids = list(generated_full_ids[prompt_len_ids:])
    cont_text = tok.decode(cont_ids).strip()

    ext_nll, syn_pmi, n_scored = ext_fluency_lm.score_continuation_nll_and_syn_pmi(
        generated_full_ids, prompt_len_ids
    )
    ext_ppl = float(np.exp(min(ext_nll, 15.0)))
    human_gap = abs(float(ext_nll) - float(human_ref_nll)) if human_ref_nll is not None else 0.0

    src_joined = " ".join(source_texts)
    prompt_seq = _ordered_content_lemmas(prompt_text)
    prompt_set = set(prompt_seq)
    src_seq = [w for w in _ordered_content_lemmas(src_joined) if w not in prompt_set]
    cont_seq = [w for w in _ordered_content_lemmas(cont_text) if w not in prompt_set]
    src_set = set(src_seq) | set(_ordered_content_lemmas(src_joined))
    cont_set = set(cont_seq)

    if len(cont_set) == 0:
        lemma_prec = 0.0
        lemma_confab = 0.0
    else:
        lemma_prec = float(len(cont_set & src_set)) / float(len(cont_set))
        lemma_confab = 1.0 - lemma_prec
    novel_src_set = set(src_seq)
    lemma_rec = (
        float(len(cont_set & novel_src_set)) / float(len(novel_src_set))
        if len(novel_src_set) > 0
        else 0.0
    )
    lemma_f1 = (
        2.0 * lemma_prec * lemma_rec / (lemma_prec + lemma_rec)
        if (lemma_prec + lemma_rec) > 0.0
        else 0.0
    )

    ord_prec, ord_rec, ord_f1 = _compute_ordered_pair_metrics(src_seq, cont_seq)
    src_neg = has_natural_negation(src_joined)
    gen_neg = has_natural_negation(generated_full_text)
    pol_consistent = bool(src_neg == gen_neg)
    signed_ord_f1 = ord_f1 if pol_consistent else 0.0

    per_src_cov: list[float] = []
    for st in source_texts:
        sl = set(_ordered_content_lemmas(st)) - prompt_set
        if len(sl) == 0:
            per_src_cov.append(0.0)
        else:
            per_src_cov.append(float(len(cont_set & sl)) / float(len(sl)))

    tokens_w = _extract_words(generated_full_text)
    low_w = [w.lower() for w in tokens_w]
    aux_set = {
        "is", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could",
        "may", "might", "must", "shall", "should", "do", "does", "did",
    }
    double_verb_splice = False
    total_verbs = 0
    cur_clause_verbs = 0
    prev_was_aux = False
    prev_w = ""
    _nonverb_ed = {
        "hundred", "united", "speed", "seed", "need", "feed", "weed", "breed", "creed",
        "greed", "steed", "tweed", "indeed", "sacred", "wicked", "naked",
    }
    _nonverb_ing = {
        "thing", "nothing", "something", "everything", "anything", "morning", "evening",
        "building", "string", "spring", "during", "ceiling", "meaning", "wedding", "feeling",
        "meeting", "setting", "painting", "writing", "reading", "housing", "funding", "trading",
        "banking", "ranking", "rating", "warning", "hearing", "opening", "closing", "ending", "beginning",
    }
    for w in low_w:
        if w in _EVAL_CLAUSE_RESET_JUNCS or w in (",", ":", ".", "!", "?", "to"):
            cur_clause_verbs = 0
            prev_was_aux = False
            prev_w = w
            continue
        # Zero-relative clause subject pronoun after a content word (`"the last thing you do"`)
        if w in _EVAL_ZERO_REL_PRONOUNS and cur_clause_verbs >= 1 and prev_w and prev_w not in aux_set and prev_w not in _EVAL_DETS:
            cur_clause_verbs = 0
            prev_was_aux = False
        if (
            w in _EVAL_FINITE_VERBS
            or (len(w) >= 5 and w.endswith("ed") and w not in _nonverb_ed)
            or (len(w) >= 6 and w.endswith("ing") and w not in _nonverb_ing)
        ):
            total_verbs += 1
        if w in _EVAL_STRICT_FINITE_VERBS:
            if prev_was_aux and w not in aux_set:
                prev_was_aux = False
                prev_w = w
                continue
            cur_clause_verbs += 1
            prev_was_aux = w in aux_set
            if cur_clause_verbs >= 2:
                double_verb_splice = True
        elif w not in ("not", "never", "also", "still", "only", "just", "been", "being", "be"):
            prev_was_aux = False
        prev_w = w

    alpha_words = [w.lower() for w in tokens_w if w[0].isalpha()]
    alnum_words = [w.lower() for w in tokens_w if w[0].isalnum()]
    cont_alpha = [w.lower() for w in _extract_words(cont_text) if w[0].isalpha()]
    func_ratio = (
        float(sum(1 for w in cont_alpha if w in _EVAL_FUNC_WORDS)) / float(len(cont_alpha))
        if cont_alpha
        else 0.0
    )
    dangling_end = bool(len(alnum_words) > 0 and alnum_words[-1] in _EVAL_DANGLING_END)
    verbless = bool(total_verbs == 0 and len(alpha_words) >= 4)
    markup_leak = has_markup_artifact_leak(cont_text, full_text=generated_full_text)
    bpe_splice = has_bpe_subword_splice(generated_full_ids, prompt_len_ids, tok, corpus_lexicon=corpus_lexicon)
    syntax_clash = has_syntax_clash(tokens_w)
    scaffold_bloat = has_connector_scaffold_bloat(cont_alpha)

    if len(alpha_words) >= 4:
        ng4 = [tuple(alpha_words[i : i + 4]) for i in range(len(alpha_words) - 3)]
        rep4 = 1.0 - float(len(set(ng4))) / float(len(ng4))
    else:
        rep4 = 0.0

    if len(alpha_words) >= 2:
        bg2 = [tuple(alpha_words[i : i + 2]) for i in range(len(alpha_words) - 1)]
        dist2 = float(len(set(bg2))) / float(len(bg2))
    else:
        dist2 = 0.0

    src_alpha = [w.lower() for w in _extract_words(src_joined) if w[0].isalpha()]
    src_ng6 = {tuple(src_alpha[i : i + 6]) for i in range(max(0, len(src_alpha) - 5))}
    if len(alpha_words) >= 6 and src_ng6:
        gen_ng6 = [tuple(alpha_words[i : i + 6]) for i in range(len(alpha_words) - 5)]
        copy6 = float(sum(1 for g in gen_ng6 if g in src_ng6)) / float(len(gen_ng6))
    else:
        copy6 = 0.0

    if len(cont_ids) == 0:
        gram_fidelity = 0.0
    else:
        gram_mult = 1.0
        if bpe_splice:
            gram_mult *= 0.45
        if double_verb_splice:
            gram_mult *= 0.65
        if syntax_clash:
            gram_mult *= 0.58
        if scaffold_bloat:
            gram_mult *= 0.58
        if dangling_end:
            gram_mult *= 0.80
        if markup_leak:
            gram_mult *= 0.50
        if verbless or (len(cont_alpha) >= 5 and func_ratio < 0.10):
            gram_mult *= 0.30
        gram_mult *= max(0.0, 1.0 - rep4)
        # Strictly non-self-referential out-of-sample contextual syntactic PMI gain centered at exact zero-MI:
        # `syn_pmi = E[log P_ext(w_t | h_t) - log P_ext(w_t)]` (ZERO human_ref_nll subtraction, ZERO magic offset!).
        fluency_cal = float(1.0 / (1.0 + np.exp(-np.clip(1.8 * float(syn_pmi), -30.0, 30.0))))
        gram_fidelity = float(gram_mult * fluency_cal)
    ggs_score = float(signed_ord_f1 * gram_fidelity)

    return {
        "n_cont_tokens": int(n_scored),
        "cont_text": cont_text,
        "ext_fluency_nll": float(ext_nll),
        "ext_fluency_syn_pmi": float(syn_pmi),
        "ext_fluency_ppl": float(ext_ppl),
        "human_nll_gap": float(human_gap),
        "lemma_prec": float(lemma_prec),
        "lemma_confab": float(lemma_confab),
        "lemma_rec": float(lemma_rec),
        "lemma_f1": float(lemma_f1),
        "ordered_pair_prec": float(ord_prec),
        "ordered_pair_rec": float(ord_rec),
        "ordered_pair_f1": float(ord_f1),
        "polarity_consistent": pol_consistent,
        "signed_ordered_f1": float(signed_ord_f1),
        "gram_fidelity": gram_fidelity,
        "ggs_score": ggs_score,
        "func_word_ratio": float(func_ratio),
        "per_src_cov": per_src_cov,
        "min_src_cov": float(min(per_src_cov)) if per_src_cov else 0.0,
        "double_verb_splice": double_verb_splice,
        "syntax_clash": syntax_clash,
        "scaffold_bloat": scaffold_bloat,
        "bpe_splice": bpe_splice,
        "dangling_ending": dangling_end,
        "verbless": verbless,
        "markup_leak": markup_leak,
        "rep4": float(rep4),
        "dist2": float(dist2),
        "copy6": float(copy6),
    }
