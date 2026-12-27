import csv
import os
import time
from datetime import datetime, timezone
import psutil
import requests
from sentence_transformers import SentenceTransformer

from src.config import (
    EMBED_MODEL,
    LOG_PATH,
    MODEL_NAME,
    OLLAMA_URL,
    OUTPUT_DIR,
    REFUSAL_TEXT,
    THRESHOLD,
)
from src.ingest import build_or_load_index
from src.retriever import retrieve

SYSTEM_PROMPT = (
    "You are CampusCite, a syllabus assistant. Answer the user's question in one clear sentence "
    "using ONLY the provided passages. Always include the PDF page number in brackets like [Page 12]. "
    f"If the passages do not contain the answer, reply with exactly: {REFUSAL_TEXT}"
)


def load_pipeline() -> dict:
    embedder = SentenceTransformer(EMBED_MODEL, device="cpu")
    chunks, embeddings, bm25 = build_or_load_index(embedder)
    return {"embedder": embedder, "chunks": chunks, "embeddings": embeddings, "bm25": bm25}


def answer_question(
    query: str,
    pipeline: dict,
    mode: str = "hybrid",
    threshold: float = THRESHOLD,
) -> dict:
    if not query.strip():
        raise ValueError("Question cannot be empty")

    results, top_score, exact_hit = retrieve(
        query,
        pipeline["chunks"],
        pipeline["embeddings"],
        pipeline["bm25"],
        pipeline["embedder"],
        mode=mode,
    )

    if top_score < threshold and not exact_hit:
        return {
            "answer": REFUSAL_TEXT,
            "pages": [],
            "passages": [],
            "refused": True,
            "top_score": round(top_score, 3),
        }

    context = "\n\n".join(f"[Page {c['pdf_page']}]\n{c['text']}" for c in results)
    payload = {
        "model": MODEL_NAME,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Passages:\n{context}\n\nQuestion: {query}"},
        ],
    }

    try:
        resp = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=120)
        if resp.status_code == 404:
            raise RuntimeError(f"Model '{MODEL_NAME}' not found. Run: ollama pull {MODEL_NAME}")
        resp.raise_for_status()
    except requests.ConnectionError:
        raise RuntimeError("Ollama isn't running. Start it with: ollama serve")

    answer = resp.json()["message"]["content"].strip()
    refused = REFUSAL_TEXT.lower() in answer.lower()
    pages = sorted({c["pdf_page"] for c in results}) if not refused else []
    return {
        "answer": answer,
        "pages": pages,
        "passages": results,
        "refused": refused,
        "top_score": round(top_score, 3),
    }


def get_memory_mb() -> tuple[float, float]:
    py_mb = psutil.Process(os.getpid()).memory_info().rss / (1024 ** 2)
    ollama_mb = 0.0
    try:
        resp = requests.get(f"{OLLAMA_URL}/api/ps", timeout=5)
        if resp.ok:
            ollama_mb = sum(m.get("size", 0) for m in resp.json().get("models", [])) / (1024 ** 2)
    except requests.RequestException:
        pass
    return round(py_mb, 1), round(ollama_mb, 1)


def log_query(question: str, result: dict, latency_s: float) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    file_exists = LOG_PATH.exists()
    with LOG_PATH.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "question", "answer", "cited_pages", "refused", "latency_s"])
        writer.writerow([
            datetime.now(timezone.utc).isoformat(timespec="seconds"),
            question,
            result["answer"],
            ",".join(map(str, result["pages"])),
            result["refused"],
            round(latency_s, 2),
        ])


def run_with_telemetry(
    question: str,
    pipeline: dict,
    mode: str = "hybrid",
    log: bool = True,
) -> dict:
    start = time.perf_counter()
    result = answer_question(question, pipeline, mode=mode)
    latency_s = time.perf_counter() - start
    py_mb, ollama_mb = get_memory_mb()
    if log:
        log_query(question, result, latency_s)
    return {
        **result,
        "latency_s": round(latency_s, 2),
        "python_mb": py_mb,
        "ollama_mb": ollama_mb,
    }