import json
import os

import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

class ModelEvaluator:
    def __init__(self, results_dir=None):
        self.results_dir = results_dir

    def evaluate(self, model, X, y):
        predictions = model.predict(X)
        cm = confusion_matrix(y, predictions, labels=model.classes_)
        return {
            "confusion_matrix": cm.tolist(),
            "classes": model.classes_.tolist(),
        }

    def plot_confusion_matrix(self, model, X, y, output_path):
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        disp = ConfusionMatrixDisplay.from_estimator(model, X, y)
        disp.ax_.set_title("Confusion Matrix")
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()

    def compare_models(self, metrics: dict, output_path):
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        names = [name for name in metrics if name != "best_model"]
        scores = [metrics[name]["accuracy"] for name in names]
        plt.figure(figsize=(8, 4))
        plt.bar(names, scores, color=["#4c72b0", "#55a868", "#c44e52"])
        plt.ylabel("Accuracy")
        plt.title("Model Comparison")
        plt.ylim(0, 1)
        plt.savefig(output_path)
        plt.close()

    def get_summary(self, metrics: dict):
        return {
            "best_model": metrics.get("best_model"),
            "models": {name: data["accuracy"] for name, data in metrics.items() if name != "best_model"},
        }
