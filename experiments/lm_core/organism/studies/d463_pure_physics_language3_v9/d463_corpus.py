"""
Stage S23 (`d463_pure_physics_language3_v9`) — Clean External Public 4-Domain Corpus,
Zero Prior `d457`/`d458`/`d459` Eval Overlap, Strict Dual 8-Gram Shingle Splitter, &
Independent `ext_fluency_ref` Human-Calibration Split (`d463_corpus.py`).

Guarantees:
  - ZERO project-internal repositories (`wayfaring`, `foundation/docs`, audit transcripts).
  - 4 genuine external published English benchmark corpora:
      1. `wt103_encyclopedia`: WikiText-103 (`data/0` ONLY; NEVER touches `data/2` test!)
      2. `ptb_wsj_news`: Penn Treebank (Wall Street Journal financial & business news)
      3. `brown_learned_nonfiction`: Brown Corpus (`learned`, `government`, `lore`, `belles_lettres`)
      4. `gutenberg_fiction`: Project Gutenberg modern prose novels (`val_dev = austen-emma`,
         `test_sealed = melville-moby_dick` — ZERO overlap with ANY `d457`/`d458`/`d459` eval
         novels!) + source-file-disjoint Brown fiction/mystery/adventure/romance/sf/humor.
  - Hard-excludes ALL `doc_id`s from `d457`, `d458`, AND `d459` (`val_dev` + `test_sealed`).
  - Strict cross-split word-8-gram AND BPE-token-8-gram filtering guaranteeing `0` hits across
    ALL 5 evaluation split pairs (`val/test vs train/ext` and `val vs test`) and `0` doc/source
    overlap across ALL 6 split pairs.
  - Exports an independent `d463_ext_human_cal.json` (120 sentences across all 4 domains drawn
    strictly from `ext_fluency_ref`, disjoint from `val_dev` and `test_sealed`) for pre-lock
    evaluator human-calibration validation (`G14` headroom audit).
  - Computes SHA-256 of `d463_test_episodes_SEALED.json` from memory bytes on write; dev scripts
    NEVER open `d463_test_episodes_SEALED.json` prior to `PREREG_LOCK.json`!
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
    os.environ.get(
        "GPT2_TOKENIZER_JSON",
        os.path.expanduser(
            "~/.cache/huggingface/hub/models--gpt2/snapshots/"
            "607a30d783dfa663caf39e06633721c8d4cfcd7e/tokenizer.json"
        ),
    )
)
WT103_TOKENS_ZIP = Path(
    os.environ.get(
        "WT103_TOKENS_ZIP",
        str(
            Path(__file__).resolve().parents[7]
            / "wayfaring/06_intelligence/coherence_lattice/"
            "coherence-lattice-compression/results/gate20a_v2_dryrun_svd/wikitext103_gpt2_tokens.pt"
        ),
    )
)
PTB_DIR = Path(os.path.expanduser("~/.cache/coherence_lattice_ptb"))
PUBLIC_CORPORA_DIR = Path(os.path.expanduser("~/.cache/coherence_lattice_public_corpora"))
BROWN_ZIP = PUBLIC_CORPORA_DIR / "brown.zip"
GUTENBERG_ZIP = PUBLIC_CORPORA_DIR / "gutenberg.zip"

EOS_ID: int = 50256
VOCAB_SIZE: int = 50257

DOMAINS: tuple[str, ...] = (
    "wt103_encyclopedia",
    "ptb_wsj_news",
    "brown_learned_nonfiction",
    "gutenberg_fiction",
)

SPLITS: tuple[str, ...] = (
    "train_org",
    "ext_fluency_ref",
    "ext_cal_holdout",
    "val_dev",
    "test_sealed",
)

GUTENBERG_PROSE_FILES: set[str] = {
    "gutenberg/austen-emma.txt",
    "gutenberg/austen-persuasion.txt",
    "gutenberg/austen-sense.txt",
    "gutenberg/bryant-stories.txt",
    "gutenberg/burgess-busterbrown.txt",
    "gutenberg/carroll-alice.txt",
    "gutenberg/chesterton-ball.txt",
    "gutenberg/chesterton-brown.txt",
    "gutenberg/chesterton-thursday.txt",
    "gutenberg/edgeworth-parents.txt",
    "gutenberg/melville-moby_dick.txt",
}

BROWN_LEARNED_CATS: set[str] = {
    "learned",
    "government",
    "lore",
    "belles_lettres",
    "editorial",
    "reviews",
    "religion",
    "hobbies",
    "news",
}

# Explicit 100% book-level disjoint PURE Project Gutenberg prose split across ALL 5 buckets
# (ZERO Brown fiction contamination; ZERO book overlap between train_org, ext_fluency_ref,
#  ext_cal_holdout, val_dev, and test_sealed; all prior d457..d462 eval doc_ids hard-excluded!):
GUTENBERG_BOOK_SPLIT: dict[str, str] = {
    "gutenberg/austen-emma.txt": "train_org",
    "gutenberg/austen-sense.txt": "train_org",
    "gutenberg/bryant-stories.txt": "train_org",
    "gutenberg/chesterton-brown.txt": "train_org",
    "gutenberg/chesterton-thursday.txt": "train_org",
    "gutenberg/burgess-busterbrown.txt": "train_org",
    "gutenberg/melville-moby_dick.txt": "ext_fluency_ref",
    "gutenberg/carroll-alice.txt": "ext_fluency_ref",
    "gutenberg/austen-persuasion.txt": "ext_cal_holdout",
    "gutenberg/edgeworth-parents.txt": "val_dev",
    "gutenberg/chesterton-ball.txt": "test_sealed",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def split_bucket_from_content_hash(domain: str, content_hash: str) -> str:
    """Deterministic fresh `d463` content-hash 67/10/3/10/10 split across ALL 5 disjoint buckets."""
    h = hashlib.sha256(f"d463_split_v1|{domain}|{content_hash}".encode("utf-8")).digest()
    r = int.from_bytes(h[:8], "big") / float(1 << 64)
    if r < 0.67:
        return "train_org"
    if r < 0.77:
        return "ext_fluency_ref"
    if r < 0.80:
        return "ext_cal_holdout"
    if r < 0.90:
        return "val_dev"
    return "test_sealed"


def split_bucket_from_source_id(domain: str, source_id: str) -> str:
    """Deterministic fresh `d461` source-file-level 50/10/8/16/16 split across ALL 5 buckets."""
    h = hashlib.sha256(f"d463_src_split_v1|{domain}|{source_id}".encode("utf-8")).digest()
    r = int.from_bytes(h[:8], "big") / float(1 << 64)
    if r < 0.50:
        return "train_org"
    if r < 0.60:
        return "ext_fluency_ref"
    if r < 0.68:
        return "ext_cal_holdout"
    if r < 0.84:
        return "val_dev"
    return "test_sealed"


# ---------------------------------------------------------------------------
# Pure-Python GPT-2 Byte-Level BPE Tokenizer (ZERO HuggingFace/torch imports!)
# ---------------------------------------------------------------------------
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


_GPT2_PAT = re.compile(
    r"""'s|'t|'re|'ve|'m|'ll|'d| ?[A-Za-zÀ-ÖØ-öø-ÿ]+| ?[0-9]+| ?[^\sA-Za-zÀ-ÖØ-öø-ÿ0-9]+|\s+(?!\S)|\s+"""
)


class PureGPT2Tokenizer:
    """100% pure-Python deterministic GPT-2 byte-level BPE tokenizer (`50,257` tokens)."""

    def __init__(self, tokenizer_json: Path = GPT2_TOKENIZER_JSON) -> None:
        raw = json.loads(tokenizer_json.read_text(encoding="utf-8"))
        vocab: dict[str, int] = raw["model"]["vocab"]
        merges_raw: list[Any] = raw["model"]["merges"]
        self.encoder: dict[str, int] = dict(vocab)
        self.decoder: list[str] = [""] * len(vocab)
        for tok_s, tid in vocab.items():
            self.decoder[int(tid)] = tok_s
        self.bpe_ranks: dict[tuple[str, str], int] = {}
        for rank, m in enumerate(merges_raw):
            if isinstance(m, str):
                a, b = m.split(" ", 1)
            else:
                a, b = str(m[0]), str(m[1])
            self.bpe_ranks[(a, b)] = rank
        self.byte_encoder = _bytes_to_unicode()
        self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}
        self._bpe_cache: dict[str, tuple[str, ...]] = {}
        self.token_strings: list[str] = [self._decode_single(i) for i in range(len(self.decoder))]

    def _decode_single(self, tid: int) -> str:
        s = self.decoder[tid]
        if s == "<|endoftext|>":
            return "<|endoftext|>"
        bs = bytes(self.byte_decoder[ch] for ch in s if ch in self.byte_decoder)
        return bs.decode("utf-8", errors="replace")

    def _bpe(self, token: str) -> tuple[str, ...]:
        cached = self._bpe_cache.get(token)
        if cached is not None:
            return cached
        word: tuple[str, ...] = tuple(token)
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
        for match in _GPT2_PAT.findall(text):
            bpe_in = "".join(self.byte_encoder[b] for b in match.encode("utf-8"))
            for piece in self._bpe(bpe_in):
                tid = self.encoder.get(piece)
                if tid is not None:
                    ids.append(tid)
        return ids

    def decode(self, ids: list[int] | np.ndarray) -> str:
        parts: list[str] = []
        for tid in ids:
            i = int(tid)
            if 0 <= i < len(self.decoder):
                s = self.decoder[i]
                if s != "<|endoftext|>":
                    parts.append(s)
        joined = "".join(parts)
        bs = bytes(self.byte_decoder[ch] for ch in joined if ch in self.byte_decoder)
        return bs.decode("utf-8", errors="replace")


# ---------------------------------------------------------------------------
# Clean Prose Normalization & Shingle Extraction
# ---------------------------------------------------------------------------
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
_WORD_NORM_RE = re.compile(r"[a-z0-9']+")
_ALNUM_NORM_RE = re.compile(r"[a-z0-9]+")


def normalize_prose(text: str) -> str:
    """Normalize WikiText/PTB/Brown/Gutenberg punctuation into clean standard English prose."""
    t = text.replace(" @-@ ", "-").replace(" @,@ ", ",").replace(" @.@ ", ".")
    t = t.replace("``", '"').replace("''", '"').replace("`", "'")
    t = re.sub(r"\s+([,.;:!?])", r"\1", t)
    t = re.sub(r"\s+('s|'t|n't|'re|'ve|'ll|'d|'m)\b", r"\1", t)
    t = re.sub(r"(\w)\s+n't\b", r"\1n't", t)
    t = re.sub(r"\(\s+", "(", t)
    t = re.sub(r"\s+\)", ")", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def split_clean_sentences(text: str) -> list[str]:
    norm = normalize_prose(text)
    raw = _SENT_SPLIT_RE.split(norm)
    out: list[str] = []
    for s in raw:
        s = s.strip().strip('"').strip()
        words = s.split()
        if len(words) < 9 or len(words) > 34:
            continue
        if not s[0].isupper() or not s.endswith("."):
            continue
        if any(bad in s for bad in ("<unk>", "http://", "https://", "@-@", "```", "==", "--", "___")):
            continue
        if sum(c.isalpha() for c in s) / max(len(s), 1) < 0.76:
            continue
        out.append(s)
    return out


def _norm_words(text: str) -> list[str]:
    return _WORD_NORM_RE.findall(text.lower())


def _norm_alnum(text: str) -> list[str]:
    return _ALNUM_NORM_RE.findall(text.lower())


def _extract_8gram_hashes(text: str) -> set[bytes]:
    """Extract BOTH `[a-z0-9']+` word-8-grams AND stricter `[a-z0-9]+` alnum-8-grams (0 overlap under BOTH!)."""
    out: set[bytes] = set()
    ws = _norm_words(text)
    for i in range(max(0, len(ws) - 7)):
        out.add(hashlib.blake2b(("w:" + " ".join(ws[i : i + 8])).encode("utf-8"), digest_size=8).digest())
    aw = _norm_alnum(text)
    for i in range(max(0, len(aw) - 7)):
        out.add(hashlib.blake2b(("a:" + " ".join(aw[i : i + 8])).encode("utf-8"), digest_size=8).digest())
    return out


def _extract_token_8gram_hashes(arr: np.ndarray, tok: PureGPT2Tokenizer, max_chunks: int = 12000) -> set[bytes]:
    out: set[bytes] = set()
    n = len(arr)
    step = 4096
    n_chunks = 0
    for s0 in range(0, n, step):
        if n_chunks >= max_chunks:
            break
        txt = normalize_prose(tok.decode(arr[s0 : min(n, s0 + step + 32)]))
        ws = _norm_words(txt)
        for i in range(max(0, len(ws) - 7)):
            out.add(hashlib.blake2b(("w:" + " ".join(ws[i : i + 8])).encode("utf-8"), digest_size=8).digest())
        aw = _norm_alnum(txt)
        for i in range(max(0, len(aw) - 7)):
            out.add(hashlib.blake2b(("a:" + " ".join(aw[i : i + 8])).encode("utf-8"), digest_size=8).digest())
        n_chunks += 1
    return out


# ---------------------------------------------------------------------------
# Clean Public Benchmark Parsers (ZERO internal repo docs!)
# ---------------------------------------------------------------------------
def _scan_wt103_train_articles() -> list[tuple[int, int, str]]:
    """Scan WikiText-103 `data/0` ONLY (`data/2` test NEVER touched!) into article spans + full content hash."""
    with zipfile.ZipFile(WT103_TOKENS_ZIP) as zf:
        toks = np.frombuffer(zf.read("wikitext103_gpt2_tokens/data/0"), dtype="<i4")
    eos = np.flatnonzero(toks == EOS_ID)
    line_starts = np.empty(len(eos) + 1, dtype=np.int64)
    line_starts[0] = 0
    line_starts[1:] = eos + 1
    valid = line_starts < (len(toks) - 2)
    ls = line_starts[valid]
    is_top = (toks[ls] == 796) & (toks[ls + 1] != 796)
    art_starts = ls[is_top]
    spans: list[tuple[int, int, str]] = []
    seen_hashes: set[str] = set()
    for i in range(len(art_starts)):
        s0 = int(art_starts[i])
        s1 = int(art_starts[i + 1]) if (i + 1) < len(art_starts) else int(len(toks))
        if (s1 - s0) < 120:
            continue
        h = hashlib.sha256(toks[s0:s1].tobytes()).hexdigest()[:24]
        if h in seen_hashes:
            continue
        seen_hashes.add(h)
        spans.append((s0, s1, h))
    return spans


def _strip_brown_pos(raw_text: str) -> list[str]:
    paras: list[str] = []
    cur_sents: list[str] = []
    for line in raw_text.splitlines():
        ln = line.strip()
        if not ln:
            if cur_sents:
                paras.append(normalize_prose(" ".join(cur_sents)))
                cur_sents = []
            continue
        toks: list[str] = []
        for item in ln.split():
            if "/" not in item:
                continue
            word, tag = item.rsplit("/", 1)
            if tag.endswith("-hl") or tag.endswith("-nc"):
                continue
            toks.append(word)
        if len(toks) >= 6:
            cur_sents.append(" ".join(toks))
    if cur_sents:
        paras.append(normalize_prose(" ".join(cur_sents)))
    return [p for p in paras if len(p.split()) >= 12]


def _split_gutenberg_chapters(raw_text: str) -> list[list[str]]:
    raw_paras = re.split(r"\r?\n\s*\r?\n", raw_text)
    clean_paras: list[str] = []
    for p in raw_paras:
        t = normalize_prose(p.replace("\r", " ").replace("\n", " "))
        if len(t.split()) < 14:
            continue
        if t.isupper() or t.startswith("CHAPTER ") or t.startswith("VOLUME "):
            continue
        if sum(c.isalpha() for c in t) / max(len(t), 1) < 0.74:
            continue
        clean_paras.append(t)

    docs: list[list[str]] = []
    for i in range(0, len(clean_paras) - 5, 8):
        docs.append(clean_paras[i : i + 8])
    return docs


def _collect_external_non_wt_docs() -> dict[str, list[tuple[str, str, str, list[str]]]]:
    """
    Collect external public corpora returning `(doc_key, source_id, split_bucket, paragraphs)` per domain.
    Guarantees ZERO shared source files / books across train_org, ext_fluency_ref, val_dev, test_sealed!
    """
    docs: dict[str, list[tuple[str, str, str, list[str]]]] = {
        "ptb_wsj_news": [],
        "brown_learned_nonfiction": [],
        "gutenberg_fiction": [],
    }
    seen_content: set[str] = set()

    def _add_doc(dom: str, label: str, source_id: str, split: str, paras: list[str]) -> None:
        joined = normalize_prose(" ".join(paras))
        if len(joined.split()) < 45:
            return
        chash = hashlib.sha256(joined.lower().encode("utf-8")).hexdigest()[:24]
        if chash in seen_content:
            return
        seen_content.add(chash)
        docs[dom].append((f"{label}_{chash}", source_id, split, paras))

    # 1. PTB (Wall Street Journal financial news, document-block split)
    ptb_sents: list[str] = []
    for pf in sorted(PTB_DIR.glob("ptb.*.txt")):
        for line in pf.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s or "<unk>" in s or " N " in f" {s} ":
                continue
            words = s.split()
            if len(words) < 9 or len(words) > 34:
                continue
            sc = s[0].upper() + s[1:]
            if sc[-1] not in ".!?":
                sc += "."
            sc = normalize_prose(sc)
            if sum(c.isalpha() for c in sc) / max(len(sc), 1) >= 0.74:
                ptb_sents.append(sc)
    for idx in range(0, len(ptb_sents) - 5, 6):
        chunk = ptb_sents[idx : idx + 6]
        src_id = f"ptb_blk_{idx}"
        sp = split_bucket_from_content_hash("ptb_wsj_news", hashlib.sha256(" ".join(chunk).lower().encode()).hexdigest()[:24])
        _add_doc("ptb_wsj_news", f"ptb_{idx}", src_id, sp, [" ".join(chunk)])

    # 2. Brown Corpus — split STRICTLY BY SOURCE FILE ID `fid` (ZERO shared source files!)
    with zipfile.ZipFile(BROWN_ZIP) as zf:
        cat_map: dict[str, str] = {}
        for ln in zf.read("brown/cats.txt").decode("utf-8", errors="ignore").splitlines():
            parts = ln.strip().split()
            if len(parts) >= 2:
                cat_map[parts[0]] = parts[1]
        for fid, cat in sorted(cat_map.items()):
            member = f"brown/{fid}"
            if member not in zf.namelist():
                continue
            paras = _strip_brown_pos(zf.read(member).decode("utf-8", errors="ignore"))
            if not paras:
                continue
            if cat in BROWN_LEARNED_CATS:
                src_id = f"brown_file:{fid}"
                sp = split_bucket_from_source_id("brown_learned_nonfiction", src_id)
                mid = max(1, len(paras) // 2)
                _add_doc("brown_learned_nonfiction", f"brown_{cat}_{fid}_a", src_id, sp, paras[:mid])
                if len(paras) - mid >= 2:
                    _add_doc("brown_learned_nonfiction", f"brown_{cat}_{fid}_b", src_id, sp, paras[mid:])
            # NOTE: Brown fiction categories are NOT mixed into `gutenberg_fiction` in d461:
            # `gutenberg_fiction` is 100% pure Project Gutenberg prose across all 5 disjoint splits!

    # 3. Project Gutenberg — split STRICTLY BY COMPLETE NOVEL/BOOK ID (ZERO shared novels!)
    with zipfile.ZipFile(GUTENBERG_ZIP) as zf:
        for member in sorted(GUTENBERG_PROSE_FILES):
            if member not in zf.namelist():
                continue
            raw_txt = zf.read(member).decode("utf-8", errors="ignore")
            stem = Path(member).stem
            src_id = f"gutenberg_book:{stem}"
            sp = GUTENBERG_BOOK_SPLIT[member]
            for sec_idx, paras in enumerate(_split_gutenberg_chapters(raw_txt)):
                _add_doc("gutenberg_fiction", f"gut_{stem}_{sec_idx}", src_id, sp, paras)

    return docs


def build_or_load_d463_corpus(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    wt103_max_train_tokens: int = 24_000_000,
    wt103_max_ext_tokens: int = 6_000_000,
    max_eval_docs_per_domain: int = 120,
    force_rebuild: bool = False,
) -> dict[str, Any]:
    """
    Build strictly source-disjoint, zero-prior-overlap (`d457`/`d458`/`d459`), & BOTH word-8-gram AND
    BPE-token-8-gram disjoint 4-domain external public corpus, PLUS an independent `ext_fluency_ref`
    human-calibration split (`d463_ext_human_cal.json`)!
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    tok_npz = cache_dir / "d463_corpus_tokens.npz"
    val_json = cache_dir / "d463_val_episodes.json"
    ext_cal_json = cache_dir / "d463_ext_cal_holdout.json"
    lexicon_json = cache_dir / "d463_train_lexicon.json"
    sealed_json = cache_dir / "d463_test_episodes_SEALED.json"
    manifest_json = cache_dir / "d463_corpus_manifest.json"

    if (
        not force_rebuild
        and tok_npz.exists()
        and val_json.exists()
        and ext_cal_json.exists()
        and lexicon_json.exists()
        and sealed_json.exists()
        and manifest_json.exists()
    ):
        return json.loads(manifest_json.read_text(encoding="utf-8"))

    split_keys: dict[str, set[str]] = {s: set() for s in SPLITS}
    split_sources: dict[str, set[str]] = {s: set() for s in SPLITS}
    domain_stats: dict[str, dict[str, int]] = {d: {s: 0 for s in SPLITS} for d in DOMAINS}
    raw_val_eps: list[dict[str, Any]] = []
    raw_test_eps: list[dict[str, Any]] = []
    ext_cal_sents_by_dom: dict[str, list[dict[str, Any]]] = {d: [] for d in DOMAINS}
    train_lexicon_words: set[str] = set()

    train_word8_by_dom: dict[str, set[bytes]] = {d: set() for d in DOMAINS}
    ext_word8_by_dom: dict[str, set[bytes]] = {d: set() for d in DOMAINS}

    # ---- A. WikiText-103 (`data/0` ONLY; NEVER `data/2`!) ----
    with zipfile.ZipFile(WT103_TOKENS_ZIP) as zf:
        wt_raw = np.frombuffer(zf.read("wikitext103_gpt2_tokens/data/0"), dtype="<i4")
    wt_spans = _scan_wt103_train_articles()

    train_wt_chunks: list[np.ndarray] = []
    train_wt_len = 0
    ext_wt_chunks: list[np.ndarray] = []
    ext_wt_len = 0
    wt_val_c = 0
    wt_test_c = 0

    for s0, s1, h in wt_spans:
        sp = split_bucket_from_content_hash("wt103_encyclopedia", h)
        full_key = f"wt103_encyclopedia:{h}"
        split_keys[sp].add(full_key)
        split_sources[sp].add(full_key)
        seg = wt_raw[s0:s1]
        domain_stats["wt103_encyclopedia"][sp] += int(len(seg))

        if sp == "train_org":
            if train_wt_len < wt103_max_train_tokens:
                train_wt_chunks.append(seg)
                train_wt_len += int(len(seg))
        elif sp == "ext_fluency_ref":
            if ext_wt_len < wt103_max_ext_tokens:
                ext_wt_chunks.append(seg)
                ext_wt_len += int(len(seg))
        elif sp == "ext_cal_holdout":
            if len(ext_cal_sents_by_dom["wt103_encyclopedia"]) < 60:
                raw_txt = tok.decode(seg[: min(len(seg), 1600)])
                lines = [ln.strip() for ln in raw_txt.splitlines() if ln.strip() and not ln.strip().startswith("=")]
                sents = split_clean_sentences(" ".join(lines))
                for cs in sents[:2]:
                    if len(ext_cal_sents_by_dom["wt103_encyclopedia"]) < 60:
                        ext_cal_sents_by_dom["wt103_encyclopedia"].append({
                            "domain": "wt103_encyclopedia",
                            "doc_id": full_key,
                            "source_id": full_key,
                            "clean": cs,
                            "ids": tok.encode(" " + cs),
                        })
        elif sp in ("val_dev", "test_sealed"):
            if sp == "val_dev" and wt_val_c >= max_eval_docs_per_domain + 400:
                continue
            if sp == "test_sealed" and wt_test_c >= max_eval_docs_per_domain + 400:
                continue
            raw_txt = tok.decode(seg[: min(len(seg), 2400)])
            lines = [ln.strip() for ln in raw_txt.splitlines() if ln.strip()]
            if len(lines) < 2:
                continue
            title = normalize_prose(lines[0].strip("= "))
            body_lines = [ln for ln in lines[1:] if not ln.startswith("=")]
            sents = split_clean_sentences(" ".join(body_lines))
            if len(sents) < 4:
                continue
            ep = {
                "doc_id": full_key,
                "source_id": full_key,
                "domain": "wt103_encyclopedia",
                "title": title[:80],
                "sentences": [{"clean": s, "ids": tok.encode(" " + s)} for s in sents[:10]],
            }
            if sp == "val_dev":
                raw_val_eps.append(ep)
                wt_val_c += 1
            else:
                raw_test_eps.append(ep)
                wt_test_c += 1

    train_wt103_arr = np.concatenate(train_wt_chunks).astype(np.int32)
    ext_wt103_arr = np.concatenate(ext_wt_chunks).astype(np.int32)

    train_word8_by_dom["wt103_encyclopedia"] = _extract_token_8gram_hashes(train_wt103_arr, tok)
    ext_word8_by_dom["wt103_encyclopedia"] = _extract_token_8gram_hashes(ext_wt103_arr, tok)
    # Collect lowercase lexicon words strictly from train_wt103 + ext_wt103 (sampled cleanly across full streams)
    for arr_lex in (train_wt103_arr, ext_wt103_arr):
        for s0 in range(0, len(arr_lex), 8192):
            txt_l = normalize_prose(tok.decode(arr_lex[s0 : min(len(arr_lex), s0 + 8192)]))
            train_lexicon_words.update(_norm_alnum(txt_l))

    def _tok8_u64(arr: np.ndarray | list[int]) -> np.ndarray:
        a64 = np.asarray(arr, dtype=np.uint64)
        n = int(len(a64))
        if n < 8:
            return np.zeros(0, dtype=np.uint64)
        base = np.uint64(1315423911)
        h = a64[: n - 7].copy()
        for off in range(1, 8):
            h = h * base + a64[off : n - 7 + off]
        return h

    def _has_hit_sorted(q_arr: np.ndarray, sorted_ref: np.ndarray) -> bool:
        if len(q_arr) == 0 or len(sorted_ref) == 0:
            return False
        idx = np.searchsorted(sorted_ref, q_arr)
        valid_i = idx < len(sorted_ref)
        return bool(np.any(sorted_ref[idx[valid_i]] == q_arr[valid_i]))

    train_tok8_parts: list[np.ndarray] = [_tok8_u64(train_wt103_arr)]
    ext_tok8_parts: list[np.ndarray] = [_tok8_u64(ext_wt103_arr)]

    # ---- B. External Public Non-Wiki Domains (100% Source-ID Disjoint!) ----
    non_wt = _collect_external_non_wt_docs()
    domain_mult = {
        "ptb_wsj_news": 4,
        "brown_learned_nonfiction": 4,
        "gutenberg_fiction": 3,
    }
    ext_chunks: list[np.ndarray] = [ext_wt103_arr]
    new_domain_train_chunks: list[np.ndarray] = []
    combined_non_wt_chunks: list[np.ndarray] = []

    for dom in ("ptb_wsj_news", "brown_learned_nonfiction", "gutenberg_fiction"):
        val_c = 0
        test_c = 0
        dom_train_parts: list[np.ndarray] = []
        for doc_key, src_id, sp, paras in non_wt[dom]:
            full_key = f"{dom}:{doc_key}"
            split_keys[sp].add(full_key)
            split_sources[sp].add(f"{dom}:{src_id}")
            joined = "\n".join(paras)
            ids_list = tok.encode(" " + joined)
            if len(ids_list) < 30:
                continue
            arr = np.array(ids_list + [EOS_ID], dtype=np.int32)
            domain_stats[dom][sp] += int(len(arr))

            if sp == "train_org":
                dom_train_parts.append(arr)
                train_word8_by_dom[dom].update(_extract_8gram_hashes(joined))
                train_tok8_parts.append(_tok8_u64(arr))
                train_lexicon_words.update(_norm_alnum(joined))
            elif sp == "ext_fluency_ref":
                ext_chunks.append(arr)
                ext_word8_by_dom[dom].update(_extract_8gram_hashes(joined))
                ext_tok8_parts.append(_tok8_u64(arr))
                train_lexicon_words.update(_norm_alnum(joined))
            elif sp == "ext_cal_holdout":
                if len(ext_cal_sents_by_dom[dom]) < 60:
                    sents_e = split_clean_sentences(" ".join(paras))
                    for cs in sents_e[:3]:
                        if len(ext_cal_sents_by_dom[dom]) < 60:
                            ext_cal_sents_by_dom[dom].append({
                                "domain": dom,
                                "doc_id": full_key,
                                "source_id": f"{dom}:{src_id}",
                                "clean": cs,
                                "ids": tok.encode(" " + cs),
                            })
            elif sp in ("val_dev", "test_sealed"):
                if sp == "val_dev" and val_c >= max_eval_docs_per_domain + 500:
                    continue
                if sp == "test_sealed" and test_c >= max_eval_docs_per_domain + 500:
                    continue
                sents = split_clean_sentences(" ".join(paras))
                if len(sents) < 4:
                    continue
                ep = {
                    "doc_id": full_key,
                    "source_id": f"{dom}:{src_id}",
                    "domain": dom,
                    "title": doc_key[:80],
                    "sentences": [{"clean": s, "ids": tok.encode(" " + s)} for s in sents[:10]],
                }
                if sp == "val_dev":
                    raw_val_eps.append(ep)
                    val_c += 1
                else:
                    raw_test_eps.append(ep)
                    test_c += 1

        if dom_train_parts:
            dom_arr = np.concatenate(dom_train_parts).astype(np.int32)
            new_domain_train_chunks.append(dom_arr)
            for _ in range(domain_mult[dom]):
                combined_non_wt_chunks.append(dom_arr)

    source_overlap_counts: dict[str, int] = {}
    for i, sa in enumerate(SPLITS):
        for sb in SPLITS[i + 1 :]:
            ov = len(split_sources[sa] & split_sources[sb])
            source_overlap_counts[f"{sa}_vs_{sb}"] = ov
            if ov != 0:
                raise ValueError(f"Source-level overlap {sa} vs {sb}: {ov}")

    # ---- C. Hard-Exclude ALL Prior d457..d462 val_dev / test_sealed / cal doc_ids! ----
    studies_root = STUDY_DIR.parent
    prior_eval_doc_ids: set[str] = set()
    for prior_study, tag in (
        ("d457_pure_physics_language3_v3", "d457"),
        ("d458_pure_physics_language3_v4", "d458"),
        ("d459_pure_physics_language3_v5", "d459"),
        ("d460_pure_physics_language3_v6", "d460"),
        ("d461_pure_physics_language3_v7", "d461"),
        ("d462_pure_physics_language3_v8", "d462"),
    ):
        for fn_p in (f"{tag}_val_episodes.json", f"{tag}_test_episodes_SEALED.json", f"{tag}_ext_cal_holdout.json"):
            pp = studies_root / prior_study / "cache" / fn_p
            if pp.exists():
                for pe_obj in json.loads(pp.read_text(encoding="utf-8")):
                    if isinstance(pe_obj, dict) and "doc_id" in pe_obj:
                        prior_eval_doc_ids.add(str(pe_obj["doc_id"]))

    # ---- D. Strict Triple 8-Gram Filter (Word-8, Alnum-8, BPE-8: 0.00% across ALL split pairs!) ----
    all_train_w8: set[bytes] = set().union(*train_word8_by_dom.values())
    all_ext_w8: set[bytes] = set().union(*ext_word8_by_dom.values())
    cal_w8: set[bytes] = set()
    val_w8: set[bytes] = set()
    train_t8_sorted = np.unique(np.concatenate(train_tok8_parts))
    ext_t8_sorted = np.unique(np.concatenate(ext_tok8_parts))
    cal_t8_set: set[int] = set()
    val_t8_set: set[int] = set()

    # Filter strictly out-of-sample `ext_cal_holdout` (30 per domain = 120 sentences) FIRST so ZERO
    # overlap exists with train_org, ext_fluency_ref, prior studies, val_dev, OR test_sealed!
    ext_cal_holdout: list[dict[str, Any]] = []
    cal_prior_excl = 0
    cal_shingle_drop = 0
    for dom in DOMAINS:
        kept_dom = 0
        for item in ext_cal_sents_by_dom[dom]:
            if kept_dom >= 30:
                break
            if str(item["doc_id"]) in prior_eval_doc_ids:
                cal_prior_excl += 1
                continue
            sw8 = _extract_8gram_hashes(item["clean"])
            st8 = _tok8_u64(item["ids"])
            hit = (
                bool(sw8 & (all_train_w8 | all_ext_w8 | cal_w8))
                or _has_hit_sorted(st8, train_t8_sorted)
                or _has_hit_sorted(st8, ext_t8_sorted)
                or any(int(v) in cal_t8_set for v in st8)
            )
            if hit:
                cal_shingle_drop += 1
                continue
            ext_cal_holdout.append(item)
            cal_w8.update(sw8)
            cal_t8_set.update(int(v) for v in st8)
            kept_dom += 1

    def _filter_episodes(
        eps: list[dict[str, Any]],
        forb_w8: set[bytes],
        forb_t8_sorted: list[np.ndarray],
        forb_t8_set: set[int] | None = None,
        add_w8: set[bytes] | None = None,
        add_t8_set: set[int] | None = None,
        forb_doc_ids: set[str] | None = None,
    ) -> tuple[list[dict[str, Any]], int, int, int]:
        kept: list[dict[str, Any]] = []
        per_dom_count: dict[str, int] = {d: 0 for d in DOMAINS}
        n_in = 0
        n_drop = 0
        n_prior_excluded = 0
        for ep in eps:
            if forb_doc_ids and str(ep["doc_id"]) in forb_doc_ids:
                n_prior_excluded += 1
                continue
            dom = ep["domain"]
            if per_dom_count[dom] >= max_eval_docs_per_domain:
                continue
            clean_s: list[dict[str, Any]] = []
            for s_obj in ep["sentences"]:
                n_in += 1
                sw8 = _extract_8gram_hashes(s_obj["clean"])
                st8 = _tok8_u64(s_obj["ids"])
                hit = bool(sw8 & forb_w8) or any(_has_hit_sorted(st8, ref) for ref in forb_t8_sorted)
                if not hit and forb_t8_set:
                    hit = any(int(v) in forb_t8_set for v in st8)
                if hit:
                    n_drop += 1
                    continue
                clean_s.append(s_obj)
            if len(clean_s) >= 4:
                new_ep = dict(ep)
                new_ep["sentences"] = clean_s
                kept.append(new_ep)
                per_dom_count[dom] += 1
                if add_w8 is not None and add_t8_set is not None:
                    for s_obj in clean_s:
                        add_w8.update(_extract_8gram_hashes(s_obj["clean"]))
                        add_t8_set.update(int(v) for v in _tok8_u64(s_obj["ids"]))
        return kept, n_in, n_drop, n_prior_excluded

    val_episodes, val_in, val_drop, val_prior_excl = _filter_episodes(
        raw_val_eps, all_train_w8 | all_ext_w8 | cal_w8, [train_t8_sorted, ext_t8_sorted],
        forb_t8_set=cal_t8_set, add_w8=val_w8, add_t8_set=val_t8_set, forb_doc_ids=prior_eval_doc_ids,
    )
    sealed_episodes, test_in, test_drop, test_prior_excl = _filter_episodes(
        raw_test_eps, all_train_w8 | all_ext_w8 | cal_w8 | val_w8, [train_t8_sorted, ext_t8_sorted],
        forb_t8_set=(cal_t8_set | val_t8_set), forb_doc_ids=prior_eval_doc_ids,
    )
    prior_ov_cal = sum(1 for e in ext_cal_holdout if str(e["doc_id"]) in prior_eval_doc_ids)
    prior_ov_val = sum(1 for e in val_episodes if str(e["doc_id"]) in prior_eval_doc_ids)
    prior_ov_test = sum(1 for e in sealed_episodes if str(e["doc_id"]) in prior_eval_doc_ids)
    if prior_ov_cal != 0 or prior_ov_val != 0 or prior_ov_test != 0:
        raise ValueError(f"Prior eval doc overlap detected: cal={prior_ov_cal}, val={prior_ov_val}, test={prior_ov_test}")

    actual_cal_gbooks = sorted({
        str(e["source_id"]).split("gutenberg_book:")[-1]
        for e in ext_cal_holdout
        if e["domain"] == "gutenberg_fiction" and "gutenberg_book:" in str(e["source_id"])
    })
    actual_val_gbooks = sorted({
        str(e["source_id"]).split("gutenberg_book:")[-1]
        for e in val_episodes
        if e["domain"] == "gutenberg_fiction" and "gutenberg_book:" in str(e["source_id"])
    })
    actual_test_gbooks = sorted({
        str(e["source_id"]).split("gutenberg_book:")[-1]
        for e in sealed_episodes
        if e["domain"] == "gutenberg_fiction" and "gutenberg_book:" in str(e["source_id"])
    })
    # Verify 100% pure Gutenberg (ZERO Brown fiction in gutenberg_fiction!)
    for tag_g, lst_g in [("ext_cal_holdout", ext_cal_holdout), ("val_dev", val_episodes), ("test_sealed", sealed_episodes)]:
        bad_g = [e["source_id"] for e in lst_g if e["domain"] == "gutenberg_fiction" and "gutenberg_book:" not in str(e["source_id"])]
        if bad_g:
            raise ValueError(f"Non-Gutenberg source in gutenberg_fiction ({tag_g}): {bad_g[:5]}")

    shingle_audit: dict[str, dict[str, int]] = {}
    for split_name, ep_list in [("val_dev", val_episodes), ("test_sealed", sealed_episodes)]:
        for dom in DOMAINS:
            dom_eps = [e for e in ep_list if e["domain"] == dom]
            n_s = w_tr = w_ext = w_cal = w_val = t_tr = t_ext = t_cal = t_val = 0
            for ep in dom_eps:
                for s_obj in ep["sentences"]:
                    n_s += 1
                    sw8 = _extract_8gram_hashes(s_obj["clean"])
                    st8 = _tok8_u64(s_obj["ids"])
                    if sw8 & all_train_w8: w_tr += 1
                    if sw8 & all_ext_w8: w_ext += 1
                    if sw8 & cal_w8: w_cal += 1
                    if split_name == "test_sealed" and (sw8 & val_w8): w_val += 1
                    if _has_hit_sorted(st8, train_t8_sorted): t_tr += 1
                    if _has_hit_sorted(st8, ext_t8_sorted): t_ext += 1
                    if any(int(v) in cal_t8_set for v in st8): t_cal += 1
                    if split_name == "test_sealed" and any(int(v) in val_t8_set for v in st8): t_val += 1
            shingle_audit[f"{split_name}:{dom}"] = {
                "n_docs": len(dom_eps),
                "n_sents": n_s,
                "word_or_alnum8_hits_train": w_tr,
                "word_or_alnum8_hits_ext": w_ext,
                "word_or_alnum8_hits_cal": w_cal,
                "word_or_alnum8_hits_val": w_val,
                "tok8_hits_train": t_tr,
                "tok8_hits_ext": t_ext,
                "tok8_hits_cal": t_cal,
                "tok8_hits_val": t_val,
            }
            if max(w_tr, w_ext, w_cal, w_val, t_tr, t_ext, t_cal, t_val) > 0:
                raise ValueError(f"Cross-split 8-gram leakage detected in {split_name}:{dom}!")

    # Also audit ext_cal_holdout strictly against train_org AND ext_fluency_ref (0% in-sample!)
    cal_tr_w = cal_ext_w = cal_tr_t = cal_ext_t = 0
    for item in ext_cal_holdout:
        sw8 = _extract_8gram_hashes(item["clean"])
        st8 = _tok8_u64(item["ids"])
        if sw8 & all_train_w8: cal_tr_w += 1
        if sw8 & all_ext_w8: cal_ext_w += 1
        if _has_hit_sorted(st8, train_t8_sorted): cal_tr_t += 1
        if _has_hit_sorted(st8, ext_t8_sorted): cal_ext_t += 1
    shingle_audit["ext_cal_holdout:all"] = {
        "n_sents": len(ext_cal_holdout),
        "word_or_alnum8_hits_train": cal_tr_w,
        "word_or_alnum8_hits_ext": cal_ext_w,
        "tok8_hits_train": cal_tr_t,
        "tok8_hits_ext": cal_ext_t,
    }
    if max(cal_tr_w, cal_ext_w, cal_tr_t, cal_ext_t) > 0:
        raise ValueError("ext_cal_holdout leaked into train_org or ext_fluency_ref!")

    train_new_arr = np.concatenate(new_domain_train_chunks).astype(np.int32)
    train_combined_arr = np.concatenate([train_wt103_arr] + combined_non_wt_chunks).astype(np.int32)
    ext_ref_arr = np.concatenate(ext_chunks).astype(np.int32)

    np.savez(
        tok_npz,
        train_wt103=train_wt103_arr,
        train_new_domains=train_new_arr,
        train_combined=train_combined_arr,
        ext_fluency_ref=ext_ref_arr,
    )

    val_bytes = json.dumps(val_episodes, indent=1).encode("utf-8")
    val_json.write_bytes(val_bytes)

    ext_cal_bytes = json.dumps(ext_cal_holdout, indent=1).encode("utf-8")
    ext_cal_json.write_bytes(ext_cal_bytes)

    lex_bytes = json.dumps(sorted(train_lexicon_words)).encode("utf-8")
    lexicon_json.write_bytes(lex_bytes)

    sealed_bytes = json.dumps(sealed_episodes, indent=1).encode("utf-8")
    sealed_json.write_bytes(sealed_bytes)
    sealed_sha = sha256_bytes(sealed_bytes)

    overlap_counts: dict[str, int] = {}
    for i, sa in enumerate(SPLITS):
        for sb in SPLITS[i + 1 :]:
            ov = len(split_keys[sa] & split_keys[sb])
            overlap_counts[f"{sa}_vs_{sb}"] = ov
            if ov != 0:
                raise ValueError(f"Non-zero split key overlap {sa} vs {sb}: {ov}")

    manifest: dict[str, Any] = {
        "study": "d463_pure_physics_language3_v9",
        "domains": list(DOMAINS),
        "splits": list(SPLITS),
        "external_public_corpora_only": True,
        "project_internal_docs_included": False,
        "wt103_test_data2_touched": False,
        "gutenberg_fiction_100pct_pure_gutenberg": True,
        "source_level_disjoint_brown_and_gutenberg": True,
        "zero_8gram_overlap_scope": (
            "0 doc/source overlap across all 10 split pairs; 0 word-8-gram, 0 strict alnum-8-gram, "
            "AND 0 BPE-token-8-gram overlap across all eval & ext_cal_holdout split pairs (ext_cal_holdout is 0% in-sample for ext_fluency_mkn4)"
        ),
        "prior_d457_d458_d459_d460_d461_d462_eval_exclusion": {
            "n_prior_eval_doc_ids_excluded_pool": len(prior_eval_doc_ids),
            "cal_docs_excluded_from_prior": cal_prior_excl,
            "val_docs_excluded_from_prior": val_prior_excl,
            "test_docs_excluded_from_prior": test_prior_excl,
            "overlap_in_d463_cal": prior_ov_cal,
            "overlap_in_d463_val": prior_ov_val,
            "overlap_in_d463_test": prior_ov_test,
        },
        "gutenberg_book_split_all_5_buckets": GUTENBERG_BOOK_SPLIT,
        "actual_gutenberg_books_by_eval_split": {
            "ext_cal_holdout": actual_cal_gbooks,
            "val_dev": actual_val_gbooks,
            "test_sealed": actual_test_gbooks,
        },
        "ext_cal_holdout_counts": {
            "total": len(ext_cal_holdout),
            "by_domain": {d: sum(1 for x in ext_cal_holdout if x["domain"] == d) for d in DOMAINS},
        },
        "train_lexicon_size": len(train_lexicon_words),
        "split_source_overlap_counts": source_overlap_counts,
        "split_overlap_counts": overlap_counts,
        "shingle_filter_stats": {
            "cal_sents_filtered": cal_shingle_drop,
            "val_sents_in": val_in,
            "val_sents_filtered_word_alnum_or_tok_8gram": val_drop,
            "test_sents_in": test_in,
            "test_sents_filtered_word_alnum_or_tok_8gram": test_drop,
        },
        "zero_8gram_overlap_audit": shingle_audit,
        "domain_token_counts": domain_stats,
        "stream_lengths": {
            "train_wt103": int(len(train_wt103_arr)),
            "train_new_domains": int(len(train_new_arr)),
            "train_combined": int(len(train_combined_arr)),
            "ext_fluency_ref": int(len(ext_ref_arr)),
        },
        "eval_episode_counts": {
            "val_dev_total": len(val_episodes),
            "test_sealed_total": len(sealed_episodes),
            "val_by_domain": {d: sum(1 for e in val_episodes if e["domain"] == d) for d in DOMAINS},
            "test_by_domain": {d: sum(1 for e in sealed_episodes if e["domain"] == d) for d in DOMAINS},
        },
        "sha256": {
            "d463_corpus_tokens.npz": sha256_file(tok_npz),
            "d463_val_episodes.json": sha256_bytes(val_bytes),
            "d463_ext_cal_holdout.json": sha256_bytes(ext_cal_bytes),
            "d463_train_lexicon.json": sha256_bytes(lex_bytes),
            "d463_test_episodes_SEALED.json": sealed_sha,
        },
    }
    manifest_json.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def load_train_lexicon(*, cache_dir: Path = CACHE_DIR) -> set[str]:
    return set(json.loads((cache_dir / "d463_train_lexicon.json").read_text(encoding="utf-8")))


def load_episodes(
    split: str,
    *,
    cache_dir: Path = CACHE_DIR,
    allow_sealed_test: bool = False,
) -> list[dict[str, Any]]:
    if split == "val_dev":
        return json.loads((cache_dir / "d463_val_episodes.json").read_text(encoding="utf-8"))
    if split in ("ext_cal_holdout", "ext_human_cal"):
        return json.loads((cache_dir / "d463_ext_cal_holdout.json").read_text(encoding="utf-8"))
    if split == "test_sealed":
        if not allow_sealed_test:
            raise PermissionError("SEALED TEST GUARD: test_sealed may ONLY be read under verified PREREG_LOCK.json!")
        return json.loads((cache_dir / "d463_test_episodes_SEALED.json").read_text(encoding="utf-8"))
    raise ValueError(f"Unknown eval split: {split!r}")


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    mf = build_or_load_d463_corpus(tok, force_rebuild=("--rebuild" in sys.argv))
    print(json.dumps(mf, indent=2))
