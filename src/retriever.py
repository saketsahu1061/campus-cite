import re
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from src.config import TOP_K
from src.ingest import tokenize

COURSE_CODE_RE = re.compile(r"\b[A-Z]{2,5}-?[A-Z]{0,4}\d{3,4}[A-Z]?\b")
BGE_QUERY_PREFIX = "Represent this sentence for searching relevant passages: "


def has_exact_code_match(query: str, retrieved: list[dict]) -> bool:
    codes = COURSE_CODE_RE.findall(query.upper())
    if not codes:
        return False
    combined = " ".join(c["text"].upper() for c in retrieved)
    return any(code in combined for code in codes)


def retrieve(
    query: str,
    chunks: list[dict],
    embeddings: np.ndarray,
    bm25: BM25Okapi,
    embedder: SentenceTransformer,
    mode: str = "hybrid",
    top_k: int = TOP_K,
) -> tuple[list[dict], float, bool]:
    q_vec = embedder.encode([BGE_QUERY_PREFIX + query], normalize_embeddings=True)[0]
    dense_scores = embeddings @ q_vec
    top_dense_score = float(np.max(dense_scores))

    if mode == "dense":
        top_idx = np.argsort(dense_scores)[::-1][:top_k]
    elif mode == "hybrid":
        dense_rank = np.argsort(dense_scores)[::-1]
        bm25_rank = np.argsort(bm25.get_scores(tokenize(query)))[::-1]

        rrf = {}
        for rank, idx in enumerate(dense_rank[:20], start=1):
            rrf[int(idx)] = rrf.get(int(idx), 0.0) + 1.0 / (60 + rank)
        for rank, idx in enumerate(bm25_rank[:20], start=1):
            rrf[int(idx)] = rrf.get(int(idx), 0.0) + 1.0 / (60 + rank)

        # Boost exact course-code matches so generic words don't crowd them out
        codes = COURSE_CODE_RE.findall(query.upper())
        if codes:
            for idx, chunk in enumerate(chunks):
                text_upper = chunk["text"].upper()
                if any(code in text_upper for code in codes):
                    rrf[idx] = rrf.get(idx, 0.0) + 1.0

        top_idx = sorted(rrf, key=rrf.get, reverse=True)[:top_k]
    else:
        raise ValueError("mode must be 'dense' or 'hybrid'")

    results = [chunks[int(i)] for i in top_idx]
    exact_hit = has_exact_code_match(query, results)
    return results, top_dense_score, exact_hit