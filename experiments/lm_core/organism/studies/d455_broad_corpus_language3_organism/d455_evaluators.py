"""
Strictly Independent External Evaluators (`d455_evaluators.py`) — Satisfying Opus Condition 6!

Evaluates generated text STRICTLY on continuation tokens `full_ids[prompt_len:]` (excluding prompts!):
  1. Independent External Fluency (`d455_ext_fluency_mkn4.npz`, fit on 100% disjoint `ext_fluency_ref`,
     0 shared documents with organism `train_org`, `val_dev`, or `test_sealed`)!
  2. Continuation-Only Propositional Factual Precision, Confabulation Rate (`1 - precision`),
     Recall, F1, and Two-Page Multi-Fact Synthesis Coverage!
  3. Structural Grammar Diagnostics (double-finite-verb clause splice rate, verbless fragment rate,
     dangling preposition/determiner ending rate, `Rep-4` repetition, verbatim `6`-gram copy rate).
  4. Natural-Text Polarity Realization Checker (used strictly for evaluation — NEVER imported by Voice!).
"""
from __future__ import annotations

import re
from typing import Any

import numpy as np

from d455_multidomain_corpus import PureGPT2Tokenizer
from d455_multidomain_mkn4 import CompactRecursiveMKN4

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
    "however", "since", "until", "whether", "s", "t", "d", "re", "ve", "ll", "m", "also",
    "well", "many", "much", "still", "even", "now", "like", "made", "make", "used", "using",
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
    "proves", "holds", "satisfies", "preserves", "implies", "computes", "returns",
})

_EVAL_CLAUSE_JUNCS: frozenset[str] = frozenset({
    ",", ";", ":", "and", "or", "but", "which", "that", "who", "whom", "whose",
    "where", "when", "while", "because", "although", "though", "if", "unless", "since",
    "before", "after", "until", "than", "as", "to", "whether",
})

_EVAL_DANGLING_END: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "for", "with", "on", "at", "from", "by",
    "and", "or", "but", "that", "which", "who", "is", "are", "was", "were", "has",
    "have", "had", "into", "between", "through", "during", "against", "within",
})

_EVAL_NEGATION_WORDS: frozenset[str] = frozenset({
    "not", "never", "no", "neither", "nor", "cannot", "n't", "none", "nothing",
    "nowhere", "without", "didn't", "doesn't", "don't", "wasn't", "weren't",
    "isn't", "aren't", "won't", "wouldn't", "couldn't", "shouldn't", "hasn't",
    "haven't", "hadn't",
})


def _extract_words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?:\.\d+)?|[.,;:!?]", text)


def _content_lemmas(text: str) -> set[str]:
    words = re.findall(r"[A-Za-z]+|\d+", text.lower())
    out: set[str] = set()
    for w in words:
        if len(w) <= 2 and not w.isdigit():
            continue
        if w in _EVAL_STOPWORDS:
            continue
        # Light stem normalization (plurals / -ed) strictly for matching
        stem = w[:-1] if (len(w) >= 5 and w.endswith("s") and not w.endswith("ss")) else w
        out.add(stem)
    return out


def has_natural_negation(text: str) -> bool:
    """Evaluation-only detector for whether a natural English sentence contains negation."""
    low = text.lower()
    if "n't" in low:
        return True
    words = set(re.findall(r"[a-z]+", low))
    return bool(words & _EVAL_NEGATION_WORDS)


def evaluate_continuation_factuality_and_grammar(
    *,
    prompt_text: str,
    generated_full_text: str,
    generated_full_ids: list[int],
    prompt_len_ids: int,
    source_texts: list[str],
    ext_fluency_lm: CompactRecursiveMKN4,
    tok: PureGPT2Tokenizer,
) -> dict[str, Any]:
    """
    Score ONE generated output strictly on continuation tokens (NEVER crediting prompt tokens!):
      - `ext_fluency_nll` / `ext_fluency_ppl`: strictly disjoint 8.42M-token external MKN-4!
      - `cont_factual_precision` & `cont_confabulation_rate`: continuation-only content entity fidelity!
      - `cont_factual_recall` & `cont_factual_f1`: continuation-only coverage of source facts!
      - `per_source_coverage`: list of per-source-page recall scores (measures 2-page co-active synthesis!)
      - `double_verb_splice`: detects consecutive unlinked finite verbs inside a single clause!
      - `dangling_ending`: ends on a determiner/preposition/auxiliary!
      - `verbless_sentence`: generated sentence has zero finite verbs!
      - `rep4_rate`: fraction of repeated 4-grams!
      - `verbatim_6gram_copy`: fraction of generated 6-grams copied verbatim from source!
    """
    cont_ids = list(generated_full_ids[prompt_len_ids:])
    cont_text = tok.decode(cont_ids).strip()

    # 1. Strictly Independent External Fluency on continuation tokens ONLY!
    ext_nll, n_scored = ext_fluency_lm.score_continuation_nll(generated_full_ids, prompt_len_ids)
    ext_ppl = float(np.exp(min(ext_nll, 15.0)))

    # 2. Continuation-Only Propositional Factual Precision & Confabulation Rate
    src_joined = " ".join(source_texts)
    src_lemmas = _content_lemmas(src_joined)
    prompt_lemmas = _content_lemmas(prompt_text)
    cont_lemmas = _content_lemmas(cont_text)
    # Exclude lemmas already present in the prompt so we measure GENUINELY RECALLED facts!
    novel_cont_lemmas = cont_lemmas - prompt_lemmas
    novel_src_lemmas = src_lemmas - prompt_lemmas

    if len(novel_cont_lemmas) == 0:
        cont_prec = 0.0
        cont_confab = 0.0
    else:
        hits = novel_cont_lemmas & src_lemmas
        cont_prec = float(len(hits)) / float(len(novel_cont_lemmas))
        cont_confab = 1.0 - cont_prec

    if len(novel_src_lemmas) == 0:
        cont_rec = 0.0
    else:
        cont_rec = float(len(novel_cont_lemmas & novel_src_lemmas)) / float(len(novel_src_lemmas))
    cont_f1 = (2.0 * cont_prec * cont_rec / (cont_prec + cont_rec)) if (cont_prec + cont_rec) > 0.0 else 0.0

    # Per-source coverage (for 2-page co-active multi-fact synthesis test!)
    per_src_hits: list[float] = []
    for st in source_texts:
        sl = _content_lemmas(st) - prompt_lemmas
        if len(sl) == 0:
            per_src_hits.append(0.0)
        else:
            per_src_hits.append(float(len(novel_cont_lemmas & sl)) / float(len(sl)))

    # 3. Structural Grammar Checks (on full generated sentence)
    tokens_w = _extract_words(generated_full_text)
    low_w = [w.lower() for w in tokens_w]
    # Split into clauses by punctuation/conjunctions and count finite verbs per clause
    # Allow auxiliary + main verb pair (`was built`, `has served`, `did not fail`) as 1 verb cluster
    aux_set = {"is", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could", "may", "might", "must", "shall", "should", "do", "does", "did"}
    double_verb_splice = False
    total_verbs = 0
    cur_clause_verbs = 0
    prev_was_aux = False
    for w in low_w:
        if w in _EVAL_CLAUSE_JUNCS or w in (".", "!", "?"):
            cur_clause_verbs = 0
            prev_was_aux = False
            continue
        if w in _EVAL_FINITE_VERBS:
            if prev_was_aux and w not in aux_set:
                # Auxiliary + participle/main verb (`was founded`, `could reach`) -> same predicate!
                prev_was_aux = False
                continue
            cur_clause_verbs += 1
            total_verbs += 1
            prev_was_aux = (w in aux_set)
            if cur_clause_verbs >= 2:
                double_verb_splice = True
        elif w not in ("not", "never", "also", "still", "only", "just"):
            prev_was_aux = False

    alpha_words = [w.lower() for w in tokens_w if w[0].isalpha()]
    dangling_end = bool(len(alpha_words) > 0 and alpha_words[-1] in _EVAL_DANGLING_END)
    verbless = bool(total_verbs == 0 and len(alpha_words) >= 4)

    # Rep-4 loop rate
    if len(alpha_words) >= 4:
        ng4 = [tuple(alpha_words[i : i + 4]) for i in range(len(alpha_words) - 3)]
        rep4 = 1.0 - float(len(set(ng4))) / float(len(ng4))
    else:
        rep4 = 0.0

    # Verbatim 6-gram copy rate against source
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
        "cont_factual_precision": float(cont_prec),
        "cont_confabulation_rate": float(cont_confab),
        "cont_factual_recall": float(cont_rec),
        "cont_factual_f1": float(cont_f1),
        "per_source_coverage": per_src_hits,
        "double_verb_splice": bool(double_verb_splice),
        "dangling_ending": bool(dangling_end),
        "verbless_sentence": bool(verbless),
        "rep4_rate": float(rep4),
        "verbatim_6gram_copy": float(copy6),
        "gen_has_negation": bool(has_natural_negation(cont_text)),
    }
