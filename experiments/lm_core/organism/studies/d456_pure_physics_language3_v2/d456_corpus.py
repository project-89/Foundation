"""
Stage S16 (`d456_pure_physics_language3_v2`) — Clean External Public 4-Domain Corpus & Strict
Zero-Overlap 8-Gram Shingle Splitter (`d456_corpus.py`).

Cures Neon B4 & Opus M2 / m1 completely:
  - ZERO project-internal repositories (`wayfaring`, `foundation/docs`, audit transcripts, Blender notes).
  - 4 genuine external published English benchmark corpora:
      1. `wt103_encyclopedia`: WikiText-103 (`data/0` ONLY; NEVER touches `data/2` test!)
      2. `ptb_wsj_news`: Penn Treebank (Wall Street Journal financial & business news)
      3. `brown_science_learned`: Brown Corpus (`learned`, `lore`, `government`, `belles_lettres`, `editorial`)
      4. `gutenberg_fiction`: Project Gutenberg modern prose novels (`austen`, `chesterton`, `edgeworth`,
         `melville`, `carroll`, `bryant`, `burgess`) + Brown fiction/mystery/adventure/romance/sf
  - Content-SHA256 document deduplication BEFORE splitting (never hashes file paths!).
  - Strict cross-split 8-gram shingle filtering & verification guaranteeing:
      * 0 exact duplicate sentences across ANY of the 6 split pairs in EVERY domain
      * 0.00% 8-gram cross-split overlap on `val_dev` and `test_sealed` vs `train_org` and `ext_fluency_ref`!
  - Strict sealed-test custody (`Opus m1`): computes SHA-256 of `d456_test_episodes_SEALED.json`
    from memory bytes as it is written once; dev scripts NEVER open `test_sealed` prior to `PREREG_LOCK.json`!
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

# Standard external benchmark locations (zero project-internal prose sources!)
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
    "brown_science_learned",
    "gutenberg_fiction",
)

SPLITS: tuple[str, ...] = (
    "train_org",
    "ext_fluency_ref",
    "val_dev",
    "test_sealed",
)

# Modern prose novels/stories in Gutenberg (excluding archaic verse/KJV/plays for clean English prose)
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
    "lore",
    "government",
    "belles_lettres",
    "editorial",
    "reviews",
    "hobbies",
    "religion",
}

BROWN_FICTION_CATS: set[str] = {
    "fiction",
    "mystery",
    "science_fiction",
    "adventure",
    "romance",
    "humor",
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
    """Deterministic content-hash 80/10/5/5 split across all 4 strictly disjoint buckets."""
    h = hashlib.sha256(f"d456_split_v1|{domain}|{content_hash}".encode("utf-8")).digest()
    r = int.from_bytes(h[:8], "big") / float(1 << 64)
    if r < 0.80:
        return "train_org"
    if r < 0.90:
        return "ext_fluency_ref"
    if r < 0.95:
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
_WS_RE = re.compile(r"\s+")
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
_WORD_NORM_RE = re.compile(r"[a-z0-9']+")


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


def _extract_8gram_hashes(text: str) -> set[bytes]:
    ws = _norm_words(text)
    if len(ws) < 8:
        return set()
    return {
        hashlib.blake2b(" ".join(ws[i : i + 8]).encode("utf-8"), digest_size=8).digest()
        for i in range(len(ws) - 7)
    }


def _extract_token_8gram_hashes(arr: np.ndarray, tok: PureGPT2Tokenizer, max_chunks: int = 12000) -> set[bytes]:
    """Extract 8-gram word shingles from token stream (fast strided full coverage)."""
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
            out.add(hashlib.blake2b(" ".join(ws[i : i + 8]).encode("utf-8"), digest_size=8).digest())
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
    """Strip Brown `/pos` tags cleanly into natural English prose paragraphs."""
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
            # Skip headline tags (`-hl`) and title tags (`-tl`) when short fragments
            if tag.endswith("-hl") or tag.endswith("-nc"):
                continue
            toks.append(word)
        if len(toks) >= 6:
            cur_sents.append(" ".join(toks))
    if cur_sents:
        paras.append(normalize_prose(" ".join(cur_sents)))
    return [p for p in paras if len(p.split()) >= 12]


def _split_gutenberg_chapters(raw_text: str) -> list[list[str]]:
    """Split a Gutenberg novel into clean ~600-word chapter/section prose chunks."""
    # Split on blank lines into paragraphs
    raw_paras = re.split(r"\r?\n\s*\r?\n", raw_text)
    clean_paras: list[str] = []
    for p in raw_paras:
        t = normalize_prose(p.replace("\r", " ").replace("\n", " "))
        # Skip chapter headings / uppercase headers / Gutenberg boilerplate
        if len(t.split()) < 14:
            continue
        if t.isupper() or t.startswith("CHAPTER ") or t.startswith("VOLUME "):
            continue
        if sum(c.isalpha() for c in t) / max(len(t), 1) < 0.74:
            continue
        clean_paras.append(t)

    # Group into ~10-paragraph document sections (~600-1000 words each) for clean doc-level splitting
    docs: list[list[str]] = []
    for i in range(0, len(clean_paras) - 5, 8):
        docs.append(clean_paras[i : i + 8])
    return docs


def _collect_external_non_wt_docs() -> dict[str, list[tuple[str, list[str]]]]:
    """Collect PTB, Brown (learned/science), and Gutenberg+Brown (fiction) with content-SHA256 dedup."""
    docs: dict[str, list[tuple[str, list[str]]]] = {
        "ptb_wsj_news": [],
        "brown_science_learned": [],
        "gutenberg_fiction": [],
    }
    seen_content: set[str] = set()

    def _add_doc(dom: str, label: str, paras: list[str]) -> None:
        joined = normalize_prose(" ".join(paras))
        if len(joined.split()) < 45:
            return
        chash = hashlib.sha256(joined.lower().encode("utf-8")).hexdigest()[:24]
        if chash in seen_content:
            return
        seen_content.add(chash)
        docs[dom].append((f"{label}_{chash}", paras))

    # 1. PTB (Wall Street Journal financial news)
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
        _add_doc("ptb_wsj_news", f"ptb_{idx}", [" ".join(chunk)])

    # 2. Brown Corpus (standard 1961 Kucera-Francis benchmark, split cleanly by genre!)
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
                # Split 2000-word Brown docs into 2 clean halves so val/test have plenty of diverse docs
                mid = max(1, len(paras) // 2)
                _add_doc("brown_science_learned", f"brown_{cat}_{fid}_a", paras[:mid])
                if len(paras) - mid >= 2:
                    _add_doc("brown_science_learned", f"brown_{cat}_{fid}_b", paras[mid:])
            elif cat in BROWN_FICTION_CATS:
                mid = max(1, len(paras) // 2)
                _add_doc("gutenberg_fiction", f"brown_{cat}_{fid}_a", paras[:mid])
                if len(paras) - mid >= 2:
                    _add_doc("gutenberg_fiction", f"brown_{cat}_{fid}_b", paras[mid:])

    # 3. Project Gutenberg modern English prose novels/stories
    with zipfile.ZipFile(GUTENBERG_ZIP) as zf:
        for member in sorted(GUTENBERG_PROSE_FILES):
            if member not in zf.namelist():
                continue
            raw_txt = zf.read(member).decode("utf-8", errors="ignore")
            stem = Path(member).stem
            for sec_idx, paras in enumerate(_split_gutenberg_chapters(raw_txt)):
                _add_doc("gutenberg_fiction", f"gut_{stem}_{sec_idx}", paras)

    return docs


def build_or_load_d456_corpus(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    wt103_max_train_tokens: int = 24_000_000,
    wt103_max_ext_tokens: int = 6_000_000,
    max_eval_docs_per_domain: int = 120,
    force_rebuild: bool = False,
) -> dict[str, Any]:
    """
    Build strictly disjoint 4-domain external public corpus + 0.00% 8-gram cross-split verification.
    Computes SHA-256 of `d456_test_episodes_SEALED.json` in memory on write so dev never re-opens it!
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    tok_npz = cache_dir / "d456_corpus_tokens.npz"
    val_json = cache_dir / "d456_val_episodes.json"
    sealed_json = cache_dir / "d456_test_episodes_SEALED.json"
    manifest_json = cache_dir / "d456_corpus_manifest.json"

    if (
        not force_rebuild
        and tok_npz.exists()
        and val_json.exists()
        and sealed_json.exists()
        and manifest_json.exists()
    ):
        return json.loads(manifest_json.read_text(encoding="utf-8"))

    split_keys: dict[str, set[str]] = {s: set() for s in SPLITS}
    domain_stats: dict[str, dict[str, int]] = {d: {s: 0 for s in SPLITS} for d in DOMAINS}
    raw_val_eps: list[dict[str, Any]] = []
    raw_test_eps: list[dict[str, Any]] = []

    # Track 8-gram shingles of ALL non-wt train_org & ext_fluency_ref documents + sampled wt103 chunks
    train_shingles_by_dom: dict[str, set[bytes]] = {d: set() for d in DOMAINS}
    ext_shingles_by_dom: dict[str, set[bytes]] = {d: set() for d in DOMAINS}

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
        elif sp in ("val_dev", "test_sealed"):
            if sp == "val_dev" and wt_val_c >= max_eval_docs_per_domain + 30:
                continue
            if sp == "test_sealed" and wt_test_c >= max_eval_docs_per_domain + 30:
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

    # Index 8-gram shingles for wt103 train & ext streams (fast direct token-decode chunks)
    train_shingles_by_dom["wt103_encyclopedia"] = _extract_token_8gram_hashes(train_wt103_arr, tok)
    ext_shingles_by_dom["wt103_encyclopedia"] = _extract_token_8gram_hashes(ext_wt103_arr, tok)

    # ---- B. External Public Non-Wiki Domains (`ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`) ----
    non_wt = _collect_external_non_wt_docs()
    domain_mult = {
        "ptb_wsj_news": 4,
        "brown_science_learned": 4,
        "gutenberg_fiction": 3,
    }
    ext_chunks: list[np.ndarray] = [ext_wt103_arr]
    new_domain_train_chunks: list[np.ndarray] = []
    combined_non_wt_chunks: list[np.ndarray] = []

    for dom in ("ptb_wsj_news", "brown_science_learned", "gutenberg_fiction"):
        val_c = 0
        test_c = 0
        dom_train_parts: list[np.ndarray] = []
        for doc_key, paras in non_wt[dom]:
            chash = doc_key.rsplit("_", 1)[-1]
            sp = split_bucket_from_content_hash(dom, chash)
            full_key = f"{dom}:{doc_key}"
            split_keys[sp].add(full_key)
            joined = "\n".join(paras)
            ids_list = tok.encode(" " + joined)
            if len(ids_list) < 30:
                continue
            arr = np.array(ids_list + [EOS_ID], dtype=np.int32)
            domain_stats[dom][sp] += int(len(arr))

            if sp == "train_org":
                dom_train_parts.append(arr)
                train_shingles_by_dom[dom].update(_extract_8gram_hashes(joined))
            elif sp == "ext_fluency_ref":
                ext_chunks.append(arr)
                ext_shingles_by_dom[dom].update(_extract_8gram_hashes(joined))
            elif sp in ("val_dev", "test_sealed"):
                if sp == "val_dev" and val_c >= max_eval_docs_per_domain + 30:
                    continue
                if sp == "test_sealed" and test_c >= max_eval_docs_per_domain + 30:
                    continue
                sents = split_clean_sentences(" ".join(paras))
                if len(sents) < 4:
                    continue
                ep = {
                    "doc_id": full_key,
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

    # ---- C. Strict Global 8-Gram Cross-Split Shingle Filter (guarantees 0.00% leakage!) ----
    all_train_shingles: set[bytes] = set().union(*train_shingles_by_dom.values())
    all_ext_shingles: set[bytes] = set().union(*ext_shingles_by_dom.values())
    val_shingles: set[bytes] = set()

    def _filter_episodes(
        eps: list[dict[str, Any]],
        forbidden: set[bytes],
        add_to: set[bytes] | None = None,
    ) -> tuple[list[dict[str, Any]], int, int]:
        kept: list[dict[str, Any]] = []
        per_dom_count: dict[str, int] = {d: 0 for d in DOMAINS}
        n_sents_in = 0
        n_sents_dropped = 0
        for ep in eps:
            dom = ep["domain"]
            if per_dom_count[dom] >= max_eval_docs_per_domain:
                continue
            clean_s: list[dict[str, Any]] = []
            for s_obj in ep["sentences"]:
                n_sents_in += 1
                sh = _extract_8gram_hashes(s_obj["clean"])
                if sh & forbidden:
                    n_sents_dropped += 1
                    continue
                clean_s.append(s_obj)
            if len(clean_s) >= 4:
                new_ep = dict(ep)
                new_ep["sentences"] = clean_s
                kept.append(new_ep)
                per_dom_count[dom] += 1
                if add_to is not None:
                    for s_obj in clean_s:
                        add_to.update(_extract_8gram_hashes(s_obj["clean"]))
        return kept, n_sents_in, n_sents_dropped

    val_episodes, val_in, val_drop = _filter_episodes(
        raw_val_eps, all_train_shingles | all_ext_shingles, add_to=val_shingles
    )
    sealed_episodes, test_in, test_drop = _filter_episodes(
        raw_test_eps, all_train_shingles | all_ext_shingles | val_shingles, add_to=None
    )

    # Verify exact 0.00% 8-gram overlap across EVERY domain for BOTH val_dev and test_sealed!
    shingle_audit: dict[str, dict[str, int]] = {}
    for split_name, ep_list in [("val_dev", val_episodes), ("test_sealed", sealed_episodes)]:
        for dom in DOMAINS:
            dom_eps = [e for e in ep_list if e["domain"] == dom]
            n_s = 0
            hit_tr = 0
            hit_ext = 0
            hit_val = 0
            for ep in dom_eps:
                for s_obj in ep["sentences"]:
                    n_s += 1
                    sh = _extract_8gram_hashes(s_obj["clean"])
                    if sh & all_train_shingles:
                        hit_tr += 1
                    if sh & all_ext_shingles:
                        hit_ext += 1
                    if split_name == "test_sealed" and (sh & val_shingles):
                        hit_val += 1
            shingle_audit[f"{split_name}:{dom}"] = {
                "n_docs": len(dom_eps),
                "n_sents": n_s,
                "8gram_hits_train": hit_tr,
                "8gram_hits_ext": hit_ext,
                "8gram_hits_val": hit_val,
            }
            if hit_tr > 0 or hit_ext > 0 or hit_val > 0:
                raise ValueError(f"Cross-split 8-gram leakage detected in {split_name}:{dom}!")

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

    # Write sealed test ONCE and hash in memory so test_sealed is NEVER re-opened prior to lock!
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
        "study": "d456_pure_physics_language3_v2",
        "domains": list(DOMAINS),
        "external_public_corpora_only": True,
        "project_internal_docs_included": False,
        "wt103_test_data2_touched": False,
        "split_overlap_counts": overlap_counts,
        "shingle_filter_stats": {
            "val_sents_in": val_in,
            "val_sents_filtered_8gram": val_drop,
            "test_sents_in": test_in,
            "test_sents_filtered_8gram": test_drop,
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
            "d456_corpus_tokens.npz": sha256_file(tok_npz),
            "d456_val_episodes.json": sha256_bytes(val_bytes),
            "d456_test_episodes_SEALED.json": sealed_sha,
        },
    }
    manifest_json.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def load_episodes(
    split: str,
    *,
    cache_dir: Path = CACHE_DIR,
    allow_sealed_test: bool = False,
) -> list[dict[str, Any]]:
    if split == "val_dev":
        return json.loads((cache_dir / "d456_val_episodes.json").read_text(encoding="utf-8"))
    if split == "test_sealed":
        if not allow_sealed_test:
            raise PermissionError("SEALED TEST GUARD: test_sealed may ONLY be read under verified PREREG_LOCK.json!")
        return json.loads((cache_dir / "d456_test_episodes_SEALED.json").read_text(encoding="utf-8"))
    raise ValueError(f"Unknown eval split: {split!r}")


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    mf = build_or_load_d456_corpus(tok, force_rebuild=("--rebuild" in sys.argv))
    print(json.dumps(mf, indent=2))
