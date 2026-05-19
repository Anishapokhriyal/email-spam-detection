import json

from config import MODEL_FILES
from src.evaluator import ModelEvaluator


def main():
    metrics_path = MODEL_FILES["metrics"]
    try:
        with open(metrics_path, "r", encoding="utf-8") as f:
            metrics = json.load(f)
    except FileNotFoundError:
        print("Metrics file not found. Train the models first.")
        return

    evaluator = ModelEvaluator()
    summary = evaluator.get_summary(metrics)
    print("Model performance summary:")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
