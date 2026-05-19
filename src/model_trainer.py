import json
import os
import pickle
from typing import Dict

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

class SpamDetectionModel:
    def __init__(self, random_state=42):
        self.random_state = random_state
        self.models = {
            "naive_bayes": MultinomialNB(),
            "svm": LinearSVC(random_state=random_state, max_iter=5000),
            "random_forest": RandomForestClassifier(random_state=random_state, n_estimators=100),
        }
        self.trained_models = {}
        self.metrics = {}

    def train(self, X_train, y_train, X_val=None, y_val=None):
        for name, model in self.models.items():
            model.fit(X_train, y_train)
            self.trained_models[name] = model
            if X_val is not None and y_val is not None:
                self.metrics[name] = self._evaluate_model(model, X_val, y_val)

        if X_val is None or y_val is None:
            return self.trained_models

        best_model_name = self.get_best_model()
        self.metrics["best_model"] = best_model_name
        return self.trained_models[best_model_name]

    def _evaluate_model(self, model, X, y):
        predictions = model.predict(X)
        return {
            "accuracy": float(accuracy_score(y, predictions)),
            "report": classification_report(y, predictions, output_dict=True, zero_division=0),
        }

    def get_best_model(self):
        if not self.metrics:
            return None
        scored_models = {
            name: data
            for name, data in self.metrics.items()
            if isinstance(data, dict) and "accuracy" in data
        }
        if not scored_models:
            return None
        return max(scored_models.items(), key=lambda item: item[1]["accuracy"])[0]

    def save(self, model_name, file_path):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as f:
            pickle.dump(self.trained_models[model_name], f)

    def load(self, file_path):
        with open(file_path, "rb") as f:
            return pickle.load(f)

    def save_metrics(self, file_path):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(self.metrics, f, indent=2)
