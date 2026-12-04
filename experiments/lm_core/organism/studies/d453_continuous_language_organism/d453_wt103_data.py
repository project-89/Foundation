"""
Pure-Stdlib + NumPy `50,257`-Token GPT-2 BPE Tokenizer & Sealed-Test WikiText-103 Loader (`d453_wt103_data.py`).

100% Pure Physics / Math / Geometry hygiene:
  - ZERO `torch`, ZERO `transformers`, ZERO `tokenizers`, ZERO `scipy`, ZERO `pickle`, ZERO bare `assert`s.
  - Reads the cached `119,085,169`-token WikiText-103 `train` split and `249,750`-token `val` split
    directly from the ZIP container (`data/0`, `data/1`) via `zipfile` + `np.frombuffer(..., dtype='<i4')`.
  - STRICTLY SEALS `data/2` (`test`, `286,178` tokens): never read unless `allow_test=True` is
    explicitly passed during a cryptographically locked confirmatory run.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any
import zipfile

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

STUDY_DIR = Path(__file__).resolve().parent
CACHE_DIR = STUDY_DIR / "cache"

GPT2_TOKENIZER_JSON = Path(
    "/Users/parzival/.cache/huggingface/hub/models--gpt2/snapshots/"
    "607a30d783dfa663caf39e06633721c8d4cfcd7e/tokenizer.json"
)
WT103_TOKENS_ZIP = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/"
    "coherence-lattice-compression/results/gate20a_v2_dryrun_svd/wikitext103_gpt2_tokens.pt"
)
CC_ATLAS_NPZ = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/"
    "experiments/zero_nn_e7_frontier/cache/cc_dirjw_p05_80st_s911.npz"
)
WT103_TRIGRAM_UW_NPZ = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/"
    "experiments/zero_nn_e7_frontier/cache/wt103_trigram_stats_k2000_uw.npz"
)
WT103_TOK_COUNTS_NPY = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/"
    "experiments/zero_nn_e7_frontier/cache/wt103_pool49m_tok_counts.npy"
)
COHERENCE_COMPRESSION_ROOT = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression"
)

EOS_ID: int = 50256
VOCAB_SIZE: int = 50257

# Closed-class lexical sets (explicitly disclosed; used for polarity detection & clause boundaries)
NEGATION_WORDS: frozenset[str] = frozenset({
    "not", "no", "never", "neither", "nor", "without", "none", "nobody",
    "nothing", "nowhere", "hardly", "scarcely", "barely", "n't", "cannot",
    "can't", "won't", "don't", "doesn't", "didn't", "isn't", "aren't",
    "wasn't", "weren't", "hasn't", "haven't", "hadn't", "wouldn't",
    "couldn't", "shouldn't",
})

STOPWORDS: frozenset[str] = frozenset({
    "the", "a", "an", "of", "in", "to", "and", "or", "but", "for", "with",
    "on", "at", "from", "by", "as", "is", "are", "was", "were", "be", "been",
    "being", "has", "have", "had", "that", "this", "these", "those", "it",
    "its", "he", "she", "they", "them", "their", "his", "her", "we", "our",
    "you", "your", "i", "my", "which", "who", "whom", "whose", "where",
    "when", "while", "if", "then", "than", "so", "also", "more", "most",
    "such", "into", "out", "up", "down", "over", "under", "about", "after",
    "before", "between", "through", "during", "against", "within", "along",
    "can", "could", "will", "would", "may", "might", "must", "shall", "should",
    "do", "does", "did", "not", "no", "only", "very", "just", "one", "two",
    "first", "new", "some", "any", "all", "both", "each", "other", "there",
    "here", "how", "what", "why", "because", "although", "though", "however",
    "since", "until", "whether", "s", "t", "d", "re", "ve", "ll", "m",
})

FINITE_VERB_AUX: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can",
    "could", "may", "might", "must", "shall", "should", "do", "does", "did",
    "became", "become", "becomes", "made", "make", "makes", "took", "take",
    "takes", "gave", "give", "gives", "went", "goes", "came", "come", "comes",
    "saw", "seen", "found", "find", "finds", "used", "use", "uses", "built",
    "build", "builds", "led", "lead", "leads", "held", "hold", "holds",
    "began", "begin", "begins", "won", "win", "wins", "lost", "lose", "loses",
    "wrote", "write", "writes", "created", "formed", "established", "served",
    "played", "released", "produced", "directed", "received", "recorded",
    "published", "named", "known", "called", "located", "born", "died",
    "killed", "captured", "defeated", "attacked", "reached", "entered",
    "left", "moved", "returned", "remained", "continued", "started", "ended",
    "included", "includes", "contains", "contained", "consists", "consisted",
    "belongs", "belonged", "lives", "lived", "grows", "grew", "feeds", "fed",
    "occurs", "occurred", "appears", "appeared", "remains", "follows",
    "followed", "caused", "causes", "allowed", "allows", "required", "requires",
    "described", "describes", "reported", "reports", "stated", "states",
    "claimed", "claims", "showed", "shows", "proved", "proves", "failed",
    "fails", "succeeded", "joined", "married", "founded", "designed",
    "developed", "opened", "closed", "destroyed", "damaged", "sank", "flew",
    "ran", "run", "runs", "set", "sets", "put", "puts", "kept", "keeps",
    "brought", "brings", "sent", "sends", "told", "tells", "asked", "asks",
    "worked", "works", "helped", "helps", "tried", "tries", "changed",
    "changes", "increased", "decreased", "reduced", "expanded", "replaced",
    "merged", "split", "divided", "connected", "linked", "crossed", "passed",
    "entered", "exited", "landed", "launched", "deployed", "withdrew",
    "retreated", "advanced", "fought", "signed", "passed", "elected",
    "appointed", "promoted", "dismissed", "resigned", "retired", "graduated",
    "studied", "taught", "trained", "coached", "managed", "owned", "sold",
    "bought", "paid", "cost", "spent", "earned", "scored", "pitched",
    "threw", "caught", "hit", "struck", "kicked", "shot", "drove", "rode",
})


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _bytes_to_unicode() -> dict[int, str]:
    bs = (
        list(range(ord("!"), ord("~") + 1))
        + list(range(ord("¡"), ord("¬") + 1))
        + list(range(ord("®"), ord("ÿ") + 1))
    )
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return dict(zip(bs, [chr(c) for c in cs]))


# Standard GPT-2 pre-tokenization regex (ASCII-safe pure-stdlib equivalent covering WT-103)
_GPT2_PAT = re.compile(
    r"""'s|'t|'re|'ve|'m|'ll|'d| ?[A-Za-z]+| ?[0-9]+| ?[^\sA-Za-z0-9]+|\s+(?!\S)|\s+"""
)


class PureGPT2Tokenizer:
    """100% pure-stdlib GPT-2 50,257-token BPE encoder/decoder loaded from `tokenizer.json`."""

    def __init__(self, tokenizer_json: Path = GPT2_TOKENIZER_JSON) -> None:
        require(tokenizer_json.exists(), f"Missing GPT-2 tokenizer.json: {tokenizer_json}")
        data = json.loads(tokenizer_json.read_text(encoding="utf-8"))
        self.vocab: dict[str, int] = dict(data["model"]["vocab"])
        self.vocab_size: int = len(self.vocab)
        require(self.vocab_size == VOCAB_SIZE, f"Expected {VOCAB_SIZE} tokens, got {self.vocab_size}")
        self.id2tok: list[str] = [""] * self.vocab_size
        for tok, idx in self.vocab.items():
            self.id2tok[int(idx)] = tok
        merges_raw = data["model"]["merges"]
        self.bpe_ranks: dict[tuple[str, str], int] = {}
        for rank, m in enumerate(merges_raw):
            if isinstance(m, str):
                a, b = m.split(" ")
            else:
                a, b = m[0], m[1]
            self.bpe_ranks[(a, b)] = rank
        self.byte_encoder: dict[int, str] = _bytes_to_unicode()
        self.byte_decoder: dict[str, int] = {v: k for k, v in self.byte_encoder.items()}
        self._bpe_cache: dict[str, tuple[str, ...]] = {}

        # Precompute clean decoded UTF-8 string & structural flags for all 50,257 tokens
        self.id2str: list[str] = [""] * self.vocab_size
        self.id2lower_strip: list[str] = [""] * self.vocab_size
        self.starts_with_space: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_newline_tok: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_punct_tok: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_alpha_word_start: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_alpha_subword: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_number_tok: np.ndarray = np.zeros(self.vocab_size, dtype=bool)
        self.is_valid_prose_tok: np.ndarray = np.ones(self.vocab_size, dtype=bool)

        for tid in range(self.vocab_size):
            if tid == EOS_ID:
                self.id2str[tid] = "<|endoftext|>"
                self.is_valid_prose_tok[tid] = False
                continue
            raw_bytes = bytes(self.byte_decoder[ch] for ch in self.id2tok[tid])
            s = raw_bytes.decode("utf-8", errors="replace")
            self.id2str[tid] = s
            ls = s.strip().lower()
            self.id2lower_strip[tid] = ls
            if "\n" in s or "\r" in s or "\t" in s:
                self.is_newline_tok[tid] = True
                self.is_valid_prose_tok[tid] = False
            if "\ufffd" in s or any(ord(c) < 32 for c in s):
                self.is_valid_prose_tok[tid] = False
            if s.startswith(" "):
                self.starts_with_space[tid] = True
            if ls and all(not c.isalnum() for c in ls):
                self.is_punct_tok[tid] = True
            if ls and ls.isalpha():
                if s.startswith(" "):
                    self.is_alpha_word_start[tid] = True
                else:
                    self.is_alpha_subword[tid] = True
            if ls and any(c.isdigit() for c in ls) and all(c.isdigit() or c in ".,-–" for c in ls):
                self.is_number_tok[tid] = True

        # Exact commonly needed token IDs
        self.period_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" .", ".")
        )
        self.question_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" ?", "?")
        )
        self.comma_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" ,", ",")
        )
        self.space_period_id: int = self.vocab.get("Ġ.", self.vocab["."])
        self.bare_period_id: int = self.vocab["."]
        self.space_comma_id: int = self.vocab.get("Ġ,", self.vocab[","])
        self.space_question_id: int = self.vocab.get("Ġ?", self.vocab["?"])

    def _bpe(self, token: str) -> tuple[str, ...]:
        cached = self._bpe_cache.get(token)
        if cached is not None:
            return cached
        word = tuple(token)
        if len(word) <= 1:
            self._bpe_cache[token] = word
            return word
        while True:
            best_pair: tuple[str, str] | None = None
            best_rank = 10**9
            for i in range(len(word) - 1):
                pair = (word[i], word[i + 1])
                r = self.bpe_ranks.get(pair)
                if r is not None and r < best_rank:
                    best_rank = r
                    best_pair = pair
            if best_pair is None:
                break
            first, second = best_pair
            new_word: list[str] = []
            i = 0
            while i < len(word):
                if i < len(word) - 1 and word[i] == first and word[i + 1] == second:
                    new_word.append(first + second)
                    i += 2
                else:
                    new_word.append(word[i])
                    i += 1
            word = tuple(new_word)
            if len(word) == 1:
                break
        self._bpe_cache[token] = word
        return word

    def encode(self, text: str) -> list[int]:
        ids: list[int] = []
        for piece in _GPT2_PAT.findall(text):
            encoded = "".join(self.byte_encoder[b] for b in piece.encode("utf-8"))
            for bpe_tok in self._bpe(encoded):
                tid = self.vocab.get(bpe_tok)
                if tid is not None:
                    ids.append(tid)
        return ids

    def decode(self, ids: list[int] | np.ndarray) -> str:
        bs = bytearray()
        for raw_i in ids:
            tid = int(raw_i)
            if tid == EOS_ID:
                bs.extend(b"\n")
                continue
            for ch in self.id2tok[tid]:
                bs.append(self.byte_decoder[ch])
        return bs.decode("utf-8", errors="replace")

    def clean_prose_text(self, ids: list[int] | np.ndarray) -> str:
        """Decode GPT-2 BPE IDs and normalize WikiText-103 spaced punctuation for human reading."""
        txt = self.decode(ids).strip()
        txt = re.sub(r"\s+([.,;:!?])", r"\1", txt)
        txt = re.sub(r"\s+'s\b", "'s", txt)
        txt = re.sub(r"\s+n't\b", "n't", txt)
        txt = re.sub(r"\s+@-@\s+", "-", txt)
        txt = re.sub(r"\s+@,@\s+", ",", txt)
        txt = re.sub(r"\s+@\.@\s+", ".", txt)
        txt = re.sub(r"\(\s+", "(", txt)
        txt = re.sub(r"\s+\)", ")", txt)
        txt = re.sub(r"\s{2,}", " ", txt)
        return txt.strip()


def load_wt103_split(split: str, *, allow_test: bool = False) -> np.ndarray:
    """Load WikiText-103 GPT-2 token IDs directly from ZIP via pure stdlib+NumPy."""
    require(WT103_TOKENS_ZIP.exists(), f"Missing WT-103 token archive: {WT103_TOKENS_ZIP}")
    member_map = {
        "train": "wikitext103_gpt2_tokens/data/0",
        "val": "wikitext103_gpt2_tokens/data/1",
        "test": "wikitext103_gpt2_tokens/data/2",
    }
    require(split in member_map, f"Unknown split {split!r}; expected train/val/test")
    if split == "test" and not allow_test:
        raise PermissionError(
            "WikiText-103 test split is STRICTLY SEALED during development! "
            "Pass allow_test=True ONLY in a cryptographically locked confirmatory run."
        )
    with zipfile.ZipFile(WT103_TOKENS_ZIP) as zf:
        raw = zf.read(member_map[split])
    return np.frombuffer(raw, dtype="<i4").copy()


def extract_wt103_articles(
    tokens: np.ndarray,
    tok: PureGPT2Tokenizer,
    *,
    min_prose_sents: int = 4,
) -> list[dict[str, Any]]:
    """
    Parse a WikiText-103 token stream (`val` during dev) into clean individual articles
    with their title, raw paragraphs, clean sentences, and heuristic `(S, pol, R, O)` clauses.
    """
    # Split stream on EOS_ID (each line/paragraph ends with EOS_ID in this WT-103 packing)
    eos_pos = np.flatnonzero(tokens == EOS_ID)
    lines: list[tuple[str, np.ndarray]] = []
    start = 0
    for ep in eos_pos:
        seg = tokens[start : int(ep)]
        start = int(ep) + 1
        if len(seg) == 0:
            continue
        text = tok.decode(seg).strip()
        if text:
            lines.append((text, seg))
    if start < len(tokens):
        seg = tokens[start:]
        text = tok.decode(seg).strip()
        if text:
            lines.append((text, seg))

    articles: list[dict[str, Any]] = []
    cur_title: str | None = None
    cur_paras: list[str] = []
    cur_tok_segs: list[np.ndarray] = []

    def _flush() -> None:
        nonlocal cur_title, cur_paras, cur_tok_segs
        if cur_title is None:
            return
        sents: list[dict[str, Any]] = []
        for para_text, para_ids in zip(cur_paras, cur_tok_segs):
            # Split into sentences cleanly on " . " / "."
            raw_sents = re.split(r"(?<=\s\.)\s+|(?<=[a-z0-9]\.)\s+", para_text)
            for rs in raw_sents:
                rs = rs.strip()
                if len(rs) < 25 or rs.startswith("="):
                    continue
                if not rs.endswith("."):
                    rs = rs + " ."
                s_ids = tok.encode(" " + rs)
                if 8 <= len(s_ids) <= 65:
                    s_clean = tok.clean_prose_text(s_ids)
                    clauses = extract_sro_polarity(rs, tok)
                    sents.append({
                        "raw_wt": rs,
                        "clean": s_clean,
                        "ids": np.asarray(s_ids, dtype=np.int32),
                        "sro": clauses,
                    })
        if len(sents) >= min_prose_sents:
            articles.append({
                "article_idx": len(articles),
                "title": cur_title,
                "sentences": sents,
                "n_sentences": len(sents),
            })
        cur_title = None
        cur_paras = []
        cur_tok_segs = []

    top_heading_re = re.compile(r"^=\s+([^=]+?)\s+=$")
    sub_heading_re = re.compile(r"^={2,}\s+.*?\s+={2,}$")

    for text, seg in lines:
        m = top_heading_re.match(text)
        if m:
            _flush()
            cur_title = m.group(1).strip()
            continue
        if sub_heading_re.match(text):
            continue
        if cur_title is not None:
            cur_paras.append(text)
            cur_tok_segs.append(seg)
    _flush()
    return articles


def extract_sro_polarity(sentence_wt: str, tok: PureGPT2Tokenizer) -> dict[str, Any]:
    """
    Lightweight, strictly rule-free/POS-tagger-free structural split of a sentence into:
      - `subject_ids`: salient pre-verb tokens (excluding stopwords/punct)
      - `relation_ids`: finite verb/auxiliary anchor token(s)
      - `object_ids`: salient post-verb tokens
      - `polarity`: +1 (affirmative) or -1 (negated via NEGATION_WORDS)
      - `content_ids`: all salient content tokens in exact order
    Used purely as an analytical EAR front-end for geometric role-phase binding.
    """
    ids = tok.encode(" " + sentence_wt.strip())
    words_low = [tok.id2lower_strip[i] for i in ids]

    # Detect explicit negation polarity
    polarity = -1 if any(w in NEGATION_WORDS for w in words_low) else +1

    # Find first finite verb / auxiliary after position 1 (skipping opening parentheticals)
    verb_pos = -1
    paren_depth = 0
    for idx, (tid, w) in enumerate(zip(ids, words_low)):
        if w == "(":
            paren_depth += 1
            continue
        if w == ")":
            paren_depth = max(0, paren_depth - 1)
            continue
        if paren_depth > 0:
            continue
        if idx >= 1 and w in FINITE_VERB_AUX:
            verb_pos = idx
            break
    if verb_pos < 0:
        verb_pos = max(1, len(ids) // 3)

    # Extend relation span across immediately adjacent auxiliary/negation/participle verb tokens
    rel_end = min(len(ids), verb_pos + 1)
    while rel_end < len(ids) and (
        words_low[rel_end] in FINITE_VERB_AUX
        or words_low[rel_end] in NEGATION_WORDS
        or words_low[rel_end] in ("be", "been", "being")
    ):
        rel_end += 1

    def _salient(span_ids: list[int]) -> list[int]:
        out: list[int] = []
        seen: set[int] = set()
        n_sp = len(span_ids)
        for k, tid in enumerate(span_ids):
            if not tok.is_valid_prose_tok[tid]:
                continue
            w = tok.id2lower_strip[tid]
            if not w or tok.is_punct_tok[tid]:
                continue
            # Keep 1-letter BPE heads intact when immediately followed by a non-space BPE continuation
            # (e.g. ' R'+'AAF', ' B'+'elly', ' H'+'om', ' M'+'-82' — cures 'ForceAAF' / 'Leadelly'!)
            has_bpe_tail = (
                k + 1 < n_sp
                and tok.is_valid_prose_tok[span_ids[k + 1]]
                and not tok.starts_with_space[span_ids[k + 1]]
                and not tok.is_punct_tok[span_ids[k + 1]]
            )
            if not has_bpe_tail:
                if w in STOPWORDS:
                    continue
                if len(w) <= 1 and not w.isdigit():
                    continue
            if tid not in seen:
                seen.add(tid)
                out.append(int(tid))
        return out

    subj_span = ids[:verb_pos]
    rel_span = ids[verb_pos:rel_end]
    obj_span = ids[rel_end:]

    subj_ids = _salient(subj_span)
    rel_ids = [int(i) for i in rel_span if tok.is_valid_prose_tok[i] and not tok.is_punct_tok[i]]
    obj_ids = _salient(obj_span)
    content_ids = _salient(ids)

    return {
        "subject_ids": subj_ids,
        "relation_ids": rel_ids,
        "object_ids": obj_ids,
        "content_ids": content_ids,
        "polarity": int(polarity),
        "verb_pos": int(verb_pos),
    }


if __name__ == "__main__":
    t = PureGPT2Tokenizer()
    val_toks = load_wt103_split("val", allow_test=False)
    arts = extract_wt103_articles(val_toks, t)
    print(f"Loaded WT-103 val: {len(val_toks):,} tokens -> {len(arts)} clean articles")
    for a in arts[:3]:
        s0 = a["sentences"][0]
        print(f"  Art #{a['article_idx']} [{a['title']}] ({a['n_sentences']} sents)")
        print(f"    S0: {s0['clean']}")
        print(
            f"    pol={s0['sro']['polarity']:+d} "
            f"S={[t.id2str[i].strip() for i in s0['sro']['subject_ids'][:5]]} "
            f"R={[t.id2str[i].strip() for i in s0['sro']['relation_ids'][:3]]} "
            f"O={[t.id2str[i].strip() for i in s0['sro']['object_ids'][:6]]}"
        )
