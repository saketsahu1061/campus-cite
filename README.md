# CampusCite

Local, citation-grounded RAG assistant for the AICTE B.Tech CSE (AI & DS) Model Curriculum PDF (`data/aicte_aids.pdf`, 157 pages). Runs offline with `phi4-mini:3.8b` via Ollama and `BAAI/bge-small-en-v1.5` embeddings.

## Prerequisites
- Python 3.12+ (tested with `python3` in Conda on Apple M4 MacBook Air)
- [Ollama](https://ollama.com/) running locally with `phi4-mini:3.8b` pulled:
  ```bash
  ollama pull phi4-mini:3.8b
