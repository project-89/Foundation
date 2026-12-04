"""
Phase 5.1 Broad-Corpus Multi-Domain `50K` Tokenizer & Strictly Disjoint Split Loader (`d455_multidomain_corpus.py`).

100% Pure Physics / Math / Geometry hygiene:
  - ZERO `torch`, ZERO `transformers`, ZERO `scipy`, ZERO `pickle`, ZERO bare `assert`s.
  - ZERO lexical word lists (`neg_seed_ids`, `q_seed_ids`, POS dictionaries, stopword sets).
  - Combines 5 locally verified real-text domains:
      1. `wt103`: Encyclopedia / Biography / History / Geography (from `WT-103` `data/0` ONLY;
         NEVER touches `WT-103 test` `data/2`!)
      2. `ptb`: News & Financial Reporting (Wall Street Journal sentences from local PTB cache)
      3. `science`: Physics / Mathematics / Technical Prose (`platonic-manifolds/papers` + `foundation/docs`)
      4. `dialogue_narrative`: Narrative / Worldbuilding / Multi-Turn Dialogue (`wayfaring` canon)
      5. `code_math`: Formal Math & Software Technical Prose (`Foundation` Lean 4 comments/docs + Python docstrings)
  - Partitions every domain at the **document level** via deterministic SHA-256 hashing into 4
    strictly disjoint buckets (verified `0` overlap across all pairs):
      * `train_org`       (80%): Organism `MKN-4`, Coherence Capital, `$O(128)` fiber, `Weld 2`, Procrustes re-base
      * `ext_fluency_ref` (10%): Strictly disjoint independent external fluency model ONLY
      * `val_dev`         ( 5%): Development, diagnostics, galleries, threshold calibration
      * `test_sealed`     ( 5%): STRICTLY SEALED & UNREAD until cryptographically locked confirmatory run!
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
CC_ATLAS_WT103_NPZ = Path(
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
PTB_DIR = Path(os.path.expanduser("~/.cache/coherence_lattice_ptb"))
PLATONIC_ROOT = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/platonic-manifolds")
FOUNDATION_ROOT = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/foundation")
WAYFARING_ROOT = Path("/Users/parzival/workspace/oneirocom/project89/wayfaring")
COHERENCE_COMPRESSION_ROOT = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression"
)

EOS_ID: int = 50256
VOCAB_SIZE: int = 50257

DOMAINS: tuple[str, ...] = (
    "wt103",
    "ptb",
    "science",
    "dialogue_narrative",
    "code_math",
)

SPLITS: tuple[str, ...] = (
    "train_org",
    "ext_fluency_ref",
    "val_dev",
    "test_sealed",
)


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def split_bucket_from_key(domain: str, doc_key: str) -> str:
    """Deterministic SHA-256 document-level 80/10/5/5 split assignment."""
    digest = hashlib.sha256(f"d455_v1:{domain}:{doc_key}".encode("utf-8")).digest()
    b = int.from_bytes(digest[:4], "little") % 100
    if b < 80:
        return "train_org"
    if b < 90:
        return "ext_fluency_ref"
    if b < 95:
        return "val_dev"
    return "test_sealed"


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
            if not s.strip():
                # Exclude bare whitespace tokens from prose generation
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

        self.bare_period_id: int = int(self.vocab["."])
        self.space_period_id: int = int(self.vocab.get("Ġ.", self.bare_period_id))
        self.bare_comma_id: int = int(self.vocab[","])
        self.space_comma_id: int = int(self.vocab.get("Ġ,", self.bare_comma_id))
        self.bare_question_id: int = int(self.vocab["?"])
        self.space_question_id: int = int(self.vocab.get("Ġ?", self.bare_question_id))
        self.period_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" .", ".")
        )
        self.question_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" ?", "?")
        )
        self.comma_ids: tuple[int, ...] = tuple(
            tid for tid in range(self.vocab_size) if self.id2str[tid] in (" ,", ",")
        )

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


def normalize_prose(text: str) -> str:
    """Normalize WikiText-103 / markdown punctuation into clean standard English prose."""
    txt = text
    txt = re.sub(r"\s+@-@\s+", "-", txt)
    txt = re.sub(r"\s+@,@\s+", ",", txt)
    txt = re.sub(r"\s+@\.@\s+", ".", txt)
    txt = re.sub(r"\s+([.,;:!?])", r"\1", txt)
    txt = re.sub(r"\s+'s\b", "'s", txt)
    txt = re.sub(r"\s+n't\b", "n't", txt)
    txt = re.sub(r"\(\s+", "(", txt)
    txt = re.sub(r"\s+\)", ")", txt)
    txt = re.sub(r"\s{2,}", " ", txt)
    return txt.strip()


def _strip_markdown_to_prose(raw: str) -> list[str]:
    """Strip YAML frontmatter, fenced code blocks, tables, and headings into clean prose paragraphs."""
    # Remove YAML frontmatter
    if raw.startswith("---\n"):
        end_fm = raw.find("\n---\n", 4)
        if end_fm != -1:
            raw = raw[end_fm + 5 :]
    # Remove fenced code blocks
    raw = re.sub(r"```.*?```", "\n\n", raw, flags=re.S)
    # Remove inline links [text](url) -> text
    raw = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw)
    # Remove inline code backticks & emphasis markers
    raw = re.sub(r"[`*_]{1,3}", "", raw)
    # Remove bare URLs
    raw = re.sub(r"https?://\S+", "", raw)

    paras: list[str] = []
    cur: list[str] = []
    for line in raw.splitlines():
        s = line.strip()
        if not s:
            if cur:
                p = normalize_prose(" ".join(cur))
                if len(p) >= 60 and sum(c.isalpha() for c in p) / max(len(p), 1) >= 0.65:
                    paras.append(p)
                cur = []
            continue
        if (
            s.startswith("#")
            or s.startswith("|")
            or s.startswith("<!--")
            or s.startswith("---")
            or s.startswith("===")
            or s.startswith("> [!")
        ):
            continue
        s = re.sub(r"^[-*+]\s+", "", s)
        s = re.sub(r"^>\s+", "", s)
        s = re.sub(r"^\d+\.\s+", "", s)
        if len(s) >= 20:
            cur.append(s)
    if cur:
        p = normalize_prose(" ".join(cur))
        if len(p) >= 60 and sum(c.isalpha() for c in p) / max(len(p), 1) >= 0.65:
            paras.append(p)
    return paras


def _extract_code_prose(raw: str, suffix: str) -> list[str]:
    """Extract clean technical documentation prose from Lean 4 / Python comments & docstrings."""
    blocks: list[str] = []
    if suffix == ".lean":
        for m in re.finditer(r"/-[!-](.*?)-/", raw, flags=re.S):
            blocks.append(m.group(1))
    elif suffix == ".py":
        for m in re.finditer(r'"""(.*?)"""', raw, flags=re.S):
            blocks.append(m.group(1))
    paras: list[str] = []
    for blk in blocks:
        for chunk in re.split(r"\n\s*\n", blk):
            lines = [ln.strip().lstrip("*-#> ") for ln in chunk.splitlines() if ln.strip()]
            p = normalize_prose(" ".join(lines))
            p = re.sub(r"[`*_]{1,3}", "", p)
            if len(p) >= 60 and sum(c.isalpha() for c in p) / max(len(p), 1) >= 0.65:
                paras.append(p)
    return paras


def split_clean_sentences(text: str) -> list[str]:
    """Split normalized English prose into clean sentences of reasonable length."""
    txt = normalize_prose(text)
    if not txt:
        return []
    raw_sents = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(\[])", txt)
    out: list[str] = []
    for s in raw_sents:
        s = s.strip()
        if not s:
            continue
        if s[-1] not in ".!?":
            continue
        words = s.split()
        if len(words) < 7 or len(words) > 48:
            continue
        if sum(c.isalpha() for c in s) / max(len(s), 1) < 0.65:
            continue
        if "<unk>" in s or "@-@" in s:
            continue
        out.append(s)
    return out


def _scan_wt103_train_articles() -> list[tuple[int, int, str]]:
    """
    Partition `WT-103 data/0` (`train`, 119M tokens — NEVER touching `WT-103 test` `data/2`!)
    into exact `(start_idx, end_idx, doc_hash)` article spans in <0.2s.
    """
    require(WT103_TOKENS_ZIP.exists(), f"Missing WT-103 archive: {WT103_TOKENS_ZIP}")
    with zipfile.ZipFile(WT103_TOKENS_ZIP) as zf:
        raw = zf.read("wikitext103_gpt2_tokens/data/0")
    toks = np.frombuffer(raw, dtype="<i4")
    eos = np.flatnonzero(toks == EOS_ID)
    line_starts = np.empty(len(eos) + 1, dtype=np.int64)
    line_starts[0] = 0
    line_starts[1:] = eos + 1
    valid = line_starts < (len(toks) - 2)
    ls = line_starts[valid]
    # Top-level WT-103 article headings start with token 796 (" =") followed by != 796
    is_top = (toks[ls] == 796) & (toks[ls + 1] != 796)
    art_starts = ls[is_top]
    spans: list[tuple[int, int, str]] = []
    for i in range(len(art_starts)):
        s0 = int(art_starts[i])
        s1 = int(art_starts[i + 1]) if (i + 1) < len(art_starts) else int(len(toks))
        if (s1 - s0) < 120:
            continue
        h = hashlib.sha256(toks[s0 : min(s1, s0 + 64)].tobytes()).hexdigest()[:16]
        spans.append((s0, s1, h))
    return spans


def _collect_non_wt103_docs() -> dict[str, list[tuple[str, list[str]]]]:
    """Collect clean document paragraphs for `ptb`, `science`, `dialogue_narrative`, `code_math`."""
    docs: dict[str, list[tuple[str, list[str]]]] = {
        "ptb": [],
        "science": [],
        "dialogue_narrative": [],
        "code_math": [],
    }

    # 1. PTB (Wall Street Journal financial/news prose)
    ptb_files = sorted(PTB_DIR.glob("ptb.*.txt"))
    ptb_clean_sents: list[str] = []
    for pf in ptb_files:
        for line in pf.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s or "<unk>" in s or " N " in f" {s} ":
                continue
            words = s.split()
            if len(words) < 8 or len(words) > 36:
                continue
            # Capitalize first letter and terminate cleanly as a prose sentence
            s_clean = s[0].upper() + s[1:]
            if s_clean[-1] not in ".!?":
                s_clean += "."
            s_clean = normalize_prose(s_clean)
            if sum(c.isalpha() for c in s_clean) / max(len(s_clean), 1) >= 0.72:
                ptb_clean_sents.append(s_clean)
    # Chunk clean WSJ sentences into 6-sentence news items
    for idx in range(0, len(ptb_clean_sents) - 5, 6):
        chunk = ptb_clean_sents[idx : idx + 6]
        key = hashlib.sha256("\n".join(chunk).encode("utf-8")).hexdigest()[:16]
        docs["ptb"].append((f"ptb_{idx}_{key}", [" ".join(chunk)]))

    # 2. Science & technical prose (platonic-manifolds/papers + foundation/docs excluding audits)
    sci_paths: list[Path] = []
    papers_dir = PLATONIC_ROOT / "papers"
    if papers_dir.exists():
        sci_paths.extend(sorted(papers_dir.rglob("*.md")))
    fdocs_dir = FOUNDATION_ROOT / "docs"
    if fdocs_dir.exists():
        for p in sorted(fdocs_dir.rglob("*.md")):
            rel = str(p.relative_to(fdocs_dir))
            if rel.startswith("audits/") or "verbatim" in rel.lower():
                continue
            sci_paths.append(p)
    for p in sci_paths:
        paras = _strip_markdown_to_prose(p.read_text(encoding="utf-8", errors="ignore"))
        if paras:
            docs["science"].append((str(p.relative_to(p.parents[2])), paras))

    # 3. Dialogue & narrative prose (wayfaring clean canon directories)
    wayfaring_dirs = [
        "00_core",
        "01_narrative",
        "02_hivemind",
        "05_community",
        "08_alliances",
        "09_metamind",
    ]
    for sub in wayfaring_dirs:
        d = WAYFARING_ROOT / sub
        if not d.exists():
            continue
        for p in sorted(d.rglob("*.md")):
            if "node_modules" in p.parts:
                continue
            paras = _strip_markdown_to_prose(p.read_text(encoding="utf-8", errors="ignore"))
            if paras:
                docs["dialogue_narrative"].append((str(p.relative_to(WAYFARING_ROOT)), paras))

    # 4. Formal math & software documentation prose (Lean 4 & Python docstrings/comments)
    code_paths: list[Path] = []
    f_lean_dir = FOUNDATION_ROOT / "Foundation"
    if f_lean_dir.exists():
        code_paths.extend(sorted(f_lean_dir.rglob("*.lean")))
    if PLATONIC_ROOT.exists():
        for p in sorted(PLATONIC_ROOT.rglob("*.py")):
            if ".venv" in p.parts or "__pycache__" in p.parts:
                continue
            code_paths.append(p)
    for p in code_paths:
        paras = _extract_code_prose(p.read_text(encoding="utf-8", errors="ignore"), p.suffix)
        if paras:
            docs["code_math"].append((str(p.name) + "_" + hashlib.sha256(str(p).encode()).hexdigest()[:8], paras))

    return docs


def build_or_load_multidomain_cache(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    wt103_max_train_tokens: int = 32_000_000,
    wt103_max_ext_tokens: int = 8_000_000,
    max_eval_docs_per_domain: int = 120,
    force_rebuild: bool = False,
) -> dict[str, Any]:
    """
    Build and cache strictly disjoint multi-domain token streams and clean episode banks:
      - `d455_corpus_tokens.npz`:
          * `train_wt103`        (int32, `train_org` encyclopedia tokens — for Epoch 0 Base Atlas!)
          * `train_new_domains`  (int32, `train_org` PTB+science+dialogue+code tokens — for Epoch 1 Procrustes Re-Base!)
          * `train_combined`     (int32, balanced multi-domain `train_org` stream for Organism `MKN-4`!)
          * `ext_fluency_ref`    (int32, 100% disjoint reference stream for External Fluency Evaluator!)
      - `d455_val_episodes.json`: Clean dev/val episodes across all 5 domains (`val_dev` ONLY)
      - `d455_test_episodes_SEALED.json`: Clean sealed test episodes (`test_sealed` ONLY — never opened during dev!)
      - `d455_corpus_manifest.json`: Exact counts, domain shares, and `0`-overlap SHA-256 verification receipt.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    tok_npz = cache_dir / "d455_corpus_tokens.npz"
    val_json = cache_dir / "d455_val_episodes.json"
    sealed_json = cache_dir / "d455_test_episodes_SEALED.json"
    manifest_json = cache_dir / "d455_corpus_manifest.json"

    if (
        not force_rebuild
        and tok_npz.exists()
        and val_json.exists()
        and sealed_json.exists()
        and manifest_json.exists()
    ):
        return json.loads(manifest_json.read_text(encoding="utf-8"))

    # Track exact SHA-256 doc keys per split to guarantee 0 overlap
    split_keys: dict[str, set[str]] = {s: set() for s in SPLITS}
    val_episodes: list[dict[str, Any]] = []
    sealed_episodes: list[dict[str, Any]] = []
    domain_stats: dict[str, dict[str, int]] = {d: {s: 0 for s in SPLITS} for d in DOMAINS}

    # ---- A. WikiText-103 (`data/0` ONLY; NEVER `data/2`!) ----
    with zipfile.ZipFile(WT103_TOKENS_ZIP) as zf:
        wt_raw = np.frombuffer(zf.read("wikitext103_gpt2_tokens/data/0"), dtype="<i4")
    wt_spans = _scan_wt103_train_articles()

    train_wt_chunks: list[np.ndarray] = []
    train_wt_len = 0
    ext_wt_chunks: list[np.ndarray] = []
    ext_wt_len = 0
    wt_val_count = 0
    wt_test_count = 0

    for s0, s1, h in wt_spans:
        sp = split_bucket_from_key("wt103", h)
        full_key = f"wt103:{h}"
        split_keys[sp].add(full_key)
        seg = wt_raw[s0:s1]
        domain_stats["wt103"][sp] += int(len(seg))

        if sp == "train_org":
            if train_wt_len < wt103_max_train_tokens:
                train_wt_chunks.append(seg)
                train_wt_len += int(len(seg))
        elif sp == "ext_fluency_ref":
            if ext_wt_len < wt103_max_ext_tokens:
                ext_wt_chunks.append(seg)
                ext_wt_len += int(len(seg))
        elif sp in ("val_dev", "test_sealed"):
            if sp == "val_dev" and wt_val_count >= max_eval_docs_per_domain:
                continue
            if sp == "test_sealed" and wt_test_count >= max_eval_docs_per_domain:
                continue
            # Decode article into clean normalized prose sentences (fixes @-@ BPE mismatch!)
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
                "domain": "wt103",
                "title": title,
                "sentences": [
                    {"clean": s, "ids": tok.encode(" " + s)} for s in sents[:10]
                ],
            }
            if sp == "val_dev":
                val_episodes.append(ep)
                wt_val_count += 1
            else:
                sealed_episodes.append(ep)
                wt_test_count += 1

    train_wt103_arr = (
        np.concatenate(train_wt_chunks).astype(np.int32)
        if train_wt_chunks
        else np.zeros(0, dtype=np.int32)
    )
    ext_chunks: list[np.ndarray] = list(ext_wt_chunks)
    new_domain_train_chunks: list[np.ndarray] = []

    # ---- B. Non-Encyclopedia Domains (`ptb`, `science`, `dialogue_narrative`, `code_math`) ----
    non_wt = _collect_non_wt103_docs()
    # Balanced integer pass multipliers for train_combined so new domains carry rich real token mass
    domain_mult = {
        "ptb": 6,
        "science": 4,
        "dialogue_narrative": 4,
        "code_math": 4,
    }
    combined_non_wt_chunks: list[np.ndarray] = []

    for dom in ("ptb", "science", "dialogue_narrative", "code_math"):
        val_c = 0
        test_c = 0
        dom_train_parts: list[np.ndarray] = []
        for doc_key, paras in non_wt[dom]:
            sp = split_bucket_from_key(dom, doc_key)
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
            elif sp == "ext_fluency_ref":
                ext_chunks.append(arr)
            elif sp in ("val_dev", "test_sealed"):
                if sp == "val_dev" and val_c >= max_eval_docs_per_domain:
                    continue
                if sp == "test_sealed" and test_c >= max_eval_docs_per_domain:
                    continue
                sents = split_clean_sentences(" ".join(paras[:6]))
                if len(sents) < 4:
                    continue
                ep = {
                    "doc_id": full_key,
                    "domain": dom,
                    "title": doc_key[:80],
                    "sentences": [
                        {"clean": s, "ids": tok.encode(" " + s)} for s in sents[:10]
                    ],
                }
                if sp == "val_dev":
                    val_episodes.append(ep)
                    val_c += 1
                else:
                    sealed_episodes.append(ep)
                    test_c += 1

        if dom_train_parts:
            dom_arr = np.concatenate(dom_train_parts).astype(np.int32)
            new_domain_train_chunks.append(dom_arr)
            for _ in range(domain_mult[dom]):
                combined_non_wt_chunks.append(dom_arr)

    train_new_arr = (
        np.concatenate(new_domain_train_chunks).astype(np.int32)
        if new_domain_train_chunks
        else np.zeros(0, dtype=np.int32)
    )
    train_combined_arr = np.concatenate([train_wt103_arr] + combined_non_wt_chunks).astype(np.int32)
    ext_fluency_arr = np.concatenate(ext_chunks).astype(np.int32)

    # Verify strict 0-overlap across ALL pairs of splits
    overlap_counts: dict[str, int] = {}
    for i, s1 in enumerate(SPLITS):
        for s2 in SPLITS[i + 1 :]:
            ov = len(split_keys[s1] & split_keys[s2])
            overlap_counts[f"{s1}_vs_{s2}"] = ov
            require(ov == 0, f"Split leakage detected between {s1} and {s2}: {ov} shared keys!")

    np.savez(
        tok_npz,
        train_wt103=train_wt103_arr,
        train_new_domains=train_new_arr,
        train_combined=train_combined_arr,
        ext_fluency_ref=ext_fluency_arr,
    )
    val_json.write_text(json.dumps(val_episodes, indent=1), encoding="utf-8")
    sealed_json.write_text(json.dumps(sealed_episodes, indent=1), encoding="utf-8")

    val_by_dom = {d: sum(1 for e in val_episodes if e["domain"] == d) for d in DOMAINS}
    test_by_dom = {d: sum(1 for e in sealed_episodes if e["domain"] == d) for d in DOMAINS}
    manifest = {
        "schema": "d455_multidomain_corpus_v1",
        "wt103_test_data2_touched": False,
        "overlap_counts": overlap_counts,
        "doc_counts_per_split": {s: len(split_keys[s]) for s in SPLITS},
        "domain_token_counts": domain_stats,
        "stream_lengths": {
            "train_wt103": int(len(train_wt103_arr)),
            "train_new_domains": int(len(train_new_arr)),
            "train_combined": int(len(train_combined_arr)),
            "ext_fluency_ref": int(len(ext_fluency_arr)),
        },
        "val_episodes_by_domain": val_by_dom,
        "test_episodes_by_domain": test_by_dom,
        "sha256_tokens_npz": sha256_file(tok_npz),
        "sha256_val_json": sha256_file(val_json),
        "sha256_sealed_test_json": sha256_file(sealed_json),
    }
    manifest_json.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def load_episodes(
    split: str,
    *,
    cache_dir: Path = CACHE_DIR,
    allow_sealed_test: bool = False,
) -> list[dict[str, Any]]:
    """Load `val_dev` episodes (always allowed) or `test_sealed` episodes (strictly gated)."""
    require(split in ("val_dev", "test_sealed"), f"Unsupported episode split: {split}")
    if split == "test_sealed" and not allow_sealed_test:
        raise PermissionError(
            "d455 multi-domain `test_sealed` split is STRICTLY SEALED during development! "
            "Pass allow_sealed_test=True ONLY in a cryptographically locked confirmatory run."
        )
    path = cache_dir / ("d455_val_episodes.json" if split == "val_dev" else "d455_test_episodes_SEALED.json")
    require(path.exists(), f"Missing cached episode file: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    m = build_or_load_multidomain_cache(tok)
    print(json.dumps(m, indent=2))
