from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = BASE_DIR / "data" / "aicte_aids.pdf"
EVAL_PATH = BASE_DIR / "data" / "eval_qs.json"
OUTPUT_DIR = BASE_DIR / "outputs"
INDEX_PATH = OUTPUT_DIR / "index.npz"
CHUNKS_PATH = OUTPUT_DIR / "chunks.json"
LOG_PATH = OUTPUT_DIR / "query_log.csv"

MODEL_NAME = "phi4-mini:3.8b"
EMBED_MODEL = "BAAI/bge-small-en-v1.5"
OLLAMA_URL = "http://localhost:11434"

CHUNK_WORDS = 250
CHUNK_OVERLAP = 50
TOP_K = 5
THRESHOLD = 0.70
REFUSAL_TEXT = "Not found in the provided document."