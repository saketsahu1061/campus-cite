import json
import pandas as pd

from src.config import EVAL_PATH, OUTPUT_DIR
from src.rag import load_pipeline, run_with_telemetry


def run_eval(mode: str, questions: list[dict], pipeline: dict) -> pd.DataFrame:
    rows = []
    for i, item in enumerate(questions, start=1):
        res = run_with_telemetry(item["question"], pipeline, mode=mode, log=False)
        rows.append({
            "id": i,
            "difficulty": item["difficulty"],
            "question": item["question"],
            "expected_answer": item["expected_answer"],
            "actual_answer": res["answer"],
            "cited_pages": ",".join(map(str, res["pages"])),
            "score": "",
            "made_up": "",
            "refused": res["refused"],
            "top_score": res["top_score"],
            "latency_s": res["latency_s"],
            "python_mb": res["python_mb"],
            "ollama_mb": res["ollama_mb"],
        })
        print(f"[{mode}] {i}/{len(questions)} | {res['latency_s']}s | refused={res['refused']}")

    df = pd.DataFrame(rows)
    out_path = OUTPUT_DIR / f"eval_{mode}.csv"
    df.to_csv(out_path, index=False)
    return df


def main() -> None:
    if not EVAL_PATH.exists():
        raise FileNotFoundError(f"Evaluation file not found at {EVAL_PATH}")

    questions = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    pipeline = load_pipeline()

    for mode in ("dense", "hybrid"):
        df = run_eval(mode, questions, pipeline)
        avg_time = df["latency_s"].mean()
        max_ram = (df["python_mb"] + df["ollama_mb"]).max()
        print(f"\nSaved outputs/eval_{mode}.csv | Avg time: {avg_time:.2f}s | Peak RAM: {max_ram:.1f} MB\n")


if __name__ == "__main__":
    main()