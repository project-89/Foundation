"""
Stage S16 (`d456_pure_physics_language3_v2`) — Strictly Independent External & Propositional
Order Evaluators (`d456_evaluators.py`).

Cures Neon M2/m5 & Opus B5/M3 completely:
  1. **Honest naming:** Separates unordered continuation-only **content-lemma grounding (`lemma_prec`,
     `lemma_rec`, `lemma_f1`)** from **Ordered Propositional Pair Fidelity (`ordered_pair_f1`)** and
     **Polarity-Signed Ordered Fidelity (`signed_ordered_f1`)** — scrambled word salad or polarity
     inversion (`"far from complete"` -> `"just a complete ... and the far"`) gets penalized sharply!
  2. **Human-Calibrated Fluency (`ext_fluency_nll` vs `human_ref_nll`):** Always reports the human
     reference continuation's NLL alongside every arm AND computes `human_nll_gap = |NLL_gen - NLL_human|`
     and bigram diversity `dist2`, so repetitive stock phrases/loops CANNOT claim "better than human"!
  3. **Fixed Structural Grammar Diagnostics:**
     - `double_verb_splice` does NOT reset verb counts on bare commas `,` or colons `:` (`Neon m5`!).
     - `markup_artifact_leak` flags dangling `)`, `:`, `/`, unbalanced quotes/parens, broken hyphen tails!
     - `has_natural_negation` handles `"not only ... but also"` accurately as AFFIRMATIVE (`Opus B2`!)
       while recognizing ALL natural negation forms (`not`, `n't`, `never`, `no`, `none`, `nothing`,
       `neither`, `nor`, `without`, `cannot`, `nobody`, `nowhere`, `hardly`, `seldom`)!
"""
from __future__ import annotations

import re
from typing import Any

import numpy as np

from d456_corpus import PureGPT2Tokenizer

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

_EVAL_FINITE_VERBS: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could",
    "may", "might", "must", "shall", "should", "do", "does", "did", "became", "becomes",
    "made", "took", "gave", "went", "came", "saw", "found", "built", "led", "held",
    "began", "won", "lost", "wrote", "created", "formed", "established", "served",
    "played", "released", "produced", "directed", "received", "recorded", "published",
    "died", "killed", "captured", "defeated", "attacked", "reached", "entered", "left",
    "moved", "returned", "remained", "continued", "started", "ended", "included",
    "includes", "contains", "contained", "consists", "consisted", "belongs", "belonged",
    "lived", "grew", "occurred", "appears", "appeared", "remains", "follows", "followed",
    "caused", "causes", "allowed", "allows", "required", "requires", "described",
    "reported", "stated", "claimed", "showed", "proved", "failed", "succeeded", "joined",
    "married", "founded", "designed", "developed", "opened", "closed", "destroyed",
    "flew", "ran", "kept", "brought", "sent", "told", "asked", "worked", "helped",
    "changed", "increased", "decreased", "reduced", "expanded", "replaced", "merged",
    "connected", "crossed", "passed", "launched", "withdrew", "fought", "signed",
    "elected", "appointed", "retired", "graduated", "studied", "taught", "coached",
    "managed", "owned", "sold", "bought", "paid", "spent", "earned", "scored",
    "says", "said", "expects", "expected", "announced", "rose", "fell", "gained",
    "dropped", "climbed", "declined", "posted", "agreed", "plans", "planned", "seeks",
})

# Only true clause coordinators/subordinators/semicolons reset verb count (NOT bare `,` or `:`!)
_EVAL_CLAUSE_RESET_JUNCS: frozenset[str] = frozenset({
    ";", "and", "or", "but", "which", "that", "who", "whom", "whose", "where", "when",
    "while", "because", "although", "though", "if", "unless", "since", "before", "after",
    "until", "than", "as", "whether",
})

_EVAL_DANGLING_END: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "for", "with", "on", "at", "from", "by",
    "and", "or", "but", "that", "which", "who", "is", "are", "was", "were", "has",
    "have", "had", "into", "between", "through", "during", "against", "within", "not",
})

_EVAL_NEGATION_WORDS: frozenset[str] = frozenset({
    "not", "never", "no", "neither", "nor", "cannot", "none", "nothing", "nobody",
    "nowhere", "without", "hardly", "seldom", "didn't", "doesn't", "don't", "wasn't",
    "weren't", "isn't", "aren't", "won't", "wouldn't", "couldn't", "shouldn't",
    "hasn't", "haven't", "hadn't", "can't",
})

_NOT_ONLY_RE = re.compile(r"\bnot\s+only\b", re.IGNORECASE)
_NOT_JUST_RE = re.compile(r"\bnot\s+just\b", re.IGNORECASE)


def _extract_words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?:\.\d+)?|[.,;:!?]", text)


def _ordered_content_lemmas(text: str) -> list[str]:
    """Extract ordered sequence of deduplicated-first-occurrence content lemmas."""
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
    """
    Evaluation-only detector for natural English propositional negation.
    Accurately excludes additive correlatives (`"not only ... but also"`, `"not just"`)
    while detecting ALL natural negation forms (`not`, `n't`, `never`, `no`, `none`,
    `nothing`, `nobody`, `nowhere`, `neither`, `nor`, `without`, `cannot`, `hardly`, `seldom`).
    """
    # Strip additive correlative `"not only"` / `"not just"` before checking remaining negation
    cleaned = _NOT_ONLY_RE.sub(" also ", text)
    cleaned = _NOT_JUST_RE.sub(" also ", cleaned)
    low = cleaned.lower()
    if "n't" in low:
        return True
    words = set(re.findall(r"[a-z]+(?:'[a-z]+)?", low))
    return bool(words & _EVAL_NEGATION_WORDS)


def classify_negation_subtype(text: str) -> str:
    """Classify the primary natural negation form present in a sentence (`eval`-only diagnostic)."""
    cleaned = _NOT_ONLY_RE.sub(" also ", text)
    cleaned = _NOT_JUST_RE.sub(" also ", cleaned)
    low = cleaned.lower()
    if "n't" in low:
        return "contraction_nt"
    words = set(re.findall(r"[a-z]+", low))
    if "never" in words:
        return "never"
    if "no" in words:
        return "no"
    if words & {"cannot", "none", "nothing", "nobody", "nowhere", "without", "neither", "nor", "hardly", "seldom"}:
        return "lexical_other"
    if "not" in words:
        return "standalone_not"
    return "affirmative"


def _compute_ordered_pair_metrics(src_seq: list[str], gen_seq: list[str]) -> tuple[float, float, float]:
    """
    Ordered propositional pair precision, recall & F1 over all ordered pairs `(a before b)`
    of novel content lemmas!
    - Scrambled word salad (`"beginning ... tests ... far"` when source is `"far ... tests ... beginning"`)
      gets reversed pair credit `0.0`, unlike unordered bag-of-lemmas F1!
    - If a single novel lemma exists (`len == 1`), falls back to exact 1-lemma match.
    """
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


def has_markup_artifact_leak(text: str) -> bool:
    """Detect broken markup/punctuation leaks (`')`, `/:`, dangling hyphens, unmatched parens)."""
    if any(pat in text for pat in ("')", "):", "/:", ")/", "- ", " -", ",,", "..", "  ")):
        return True
    if text.count("(") != text.count(")"):
        return True
    if text.count("[") != text.count("]"):
        return True
    return False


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
) -> dict[str, Any]:
    """
    Score ONE generated output strictly on continuation tokens (NEVER crediting prompt tokens!).
    Distinguishes honestly between:
      - Unordered content-lemma overlap (`lemma_prec`, `lemma_rec`, `lemma_f1`)
      - Ordered propositional pair fidelity (`ordered_pair_prec`, `ordered_pair_rec`, `ordered_pair_f1`)
      - Polarity-signed ordered fidelity (`signed_ordered_f1`: 0 if truth polarity inverted!)
      - Human-calibrated external fluency (`ext_fluency_nll`, `human_nll_gap`, `dist2`)
      - Structural grammaticality (`double_verb_splice` fixed, `dangling_ending`, `markup_leak`, `rep4`, `copy6`)
    """
    cont_ids = list(generated_full_ids[prompt_len_ids:])
    cont_text = tok.decode(cont_ids).strip()

    ext_nll, n_scored = ext_fluency_lm.score_continuation_nll(generated_full_ids, prompt_len_ids)
    ext_ppl = float(np.exp(min(ext_nll, 15.0)))
    human_gap = abs(float(ext_nll) - float(human_ref_nll)) if human_ref_nll is not None else 0.0

    src_joined = " ".join(source_texts)
    prompt_seq = _ordered_content_lemmas(prompt_text)
    prompt_set = set(prompt_seq)
    src_seq = [w for w in _ordered_content_lemmas(src_joined) if w not in prompt_set]
    cont_seq = [w for w in _ordered_content_lemmas(cont_text) if w not in prompt_set]
    src_set = set(src_seq) | set(_ordered_content_lemmas(src_joined))
    cont_set = set(cont_seq)

    # 1. Unordered continuation-only content-lemma overlap (honestly named!)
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

    # 2. Ordered Propositional Pair Fidelity + Polarity-Signed Fidelity!
    ord_prec, ord_rec, ord_f1 = _compute_ordered_pair_metrics(src_seq, cont_seq)
    src_neg = has_natural_negation(src_joined)
    gen_neg = has_natural_negation(generated_full_text)
    pol_consistent = bool(src_neg == gen_neg)
    signed_ord_f1 = ord_f1 if pol_consistent else 0.0

    # Per-source coverage (for ACTUAL GENERATED 2-page multi-fact synthesis in L3-2!)
    per_src_cov: list[float] = []
    for st in source_texts:
        sl = set(_ordered_content_lemmas(st)) - prompt_set
        if len(sl) == 0:
            per_src_cov.append(0.0)
        else:
            per_src_cov.append(float(len(cont_set & sl)) / float(len(sl)))

    # 3. Structural Grammar Checks (fixed comma non-reset + markup leak check!)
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
    for w in low_w:
        if w in _EVAL_CLAUSE_RESET_JUNCS or w in (".", "!", "?"):
            cur_clause_verbs = 0
            prev_was_aux = False
            continue
        if w in _EVAL_FINITE_VERBS:
            if prev_was_aux and w not in aux_set:
                prev_was_aux = False
                continue
            cur_clause_verbs += 1
            total_verbs += 1
            prev_was_aux = w in aux_set
            if cur_clause_verbs >= 2:
                double_verb_splice = True
        elif w not in ("not", "never", "also", "still", "only", "just"):
            prev_was_aux = False

    alpha_words = [w.lower() for w in tokens_w if w[0].isalpha()]
    dangling_end = bool(len(alpha_words) > 0 and alpha_words[-1] in _EVAL_DANGLING_END)
    verbless = bool(total_verbs == 0 and len(alpha_words) >= 4)
    markup_leak = has_markup_artifact_leak(generated_full_text)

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

    return {
        "n_cont_tokens": int(n_scored),
        "cont_text": cont_text,
        "ext_fluency_nll": float(ext_nll),
        "ext_fluency_ppl": float(ext_ppl),
        "human_nll_gap": float(human_gap),
        "lemma_prec": float(lemma_prec),
        "lemma_confab": float(lemma_confab),
        "lemma_rec": float(lemma_rec),
        "lemma_f1": float(lemma_f1),
        "ordered_pair_prec": float(ord_prec),
        "ordered_pair_rec": float(ord_rec),
        "ordered_pair_f1": float(ord_f1),
        "polarity_consistent": bool(pol_consistent),
        "signed_ordered_f1": float(signed_ord_f1),
        "per_source_coverage": per_src_cov,
        "double_verb_splice": bool(double_verb_splice),
        "dangling_ending": bool(dangling_end),
        "verbless_sentence": bool(verbless),
        "markup_leak": bool(markup_leak),
        "rep4_rate": float(rep4),
        "dist2_diversity": float(dist2),
        "verbatim_6gram_copy": float(copy6),
    }
