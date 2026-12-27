import json
import re
from pathlib import Path
import fitz
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from src.config import (
    CHUNK_OVERLAP,
    CHUNK_WORDS,
    CHUNKS_PATH,
    INDEX_PATH,
    OUTPUT_DIR,
    PDF_PATH,
)


def tokenize(text: str) -> list[str]:
    # Keep course codes like PCC-AI501 as one token
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text.lower())


def load_pdf_pages(pdf_path: Path = PDF_PATH) -> list[dict]:
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found at {pdf_path}")
    pages = []
    with fitz.open(pdf_path) as doc:
        if len(doc) < 40:
            raise ValueError(f"Expected at least 40 pages, found {len(doc)}")
        for i, page in enumerate(doc, start=1):
            text = " ".join(page.get_text("text").split())
            if text:
                pages.append({"pdf_page": i, "text": text})
    return pages


def chunk_pages(
    pages: list[dict],
    chunk_words: int = CHUNK_WORDS,
    overlap: int = CHUNK_OVERLAP,
) -> list[dict]:
    step = chunk_words - overlap
    if step <= 0:
        raise ValueError("CHUNK_WORDS must be greater than CHUNK_OVERLAP")

    chunks = []
    chunk_id = 0
    for page in pages:
        words = page["text"].split()
        for start in range(0, len(words), step):
            chunk_text = " ".join(words[start : start + chunk_words])
            chunks.append({"id": chunk_id, "pdf_page": page["pdf_page"], "text": chunk_text})
            chunk_id += 1
            if start + chunk_words >= len(words):
                break
    return chunks


def build_or_load_index(embedder: SentenceTransformer, pdf_path: Path = PDF_PATH):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if INDEX_PATH.exists() and CHUNKS_PATH.exists():
        embeddings = np.load(INDEX_PATH)["embeddings"]
        chunks = json.loads(CHUNKS_PATH.read_text(encoding="utf-8"))
    else:
        pages = load_pdf_pages(pdf_path)
        chunks = chunk_pages(pages)
        texts = [c["text"] for c in chunks]
        embeddings = embedder.encode(texts, normalize_embeddings=True, show_progress_bar=True)
        np.savez_compressed(INDEX_PATH, embeddings=embeddings)
        CHUNKS_PATH.write_text(json.dumps(chunks, indent=2), encoding="utf-8")

    bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])
    return chunks, embeddings, bm25