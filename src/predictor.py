import os
import pickle
from typing import Any, Dict, List

from src.preprocessor import EmailPreprocessor
import config

class SpamPredictor:
    def __init__(self, model_name="naive_bayes"):
        self.model_name = model_name
        self.vectorizer = self._load_artifact(config.MODEL_FILES["vectorizer"])
        self.model = self._load_artifact(config.MODEL_FILES[model_name])
        self.preprocessor = EmailPreprocessor()

    def _load_artifact(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Model artifact not found: {file_path}")
        with open(file_path, "rb") as f:
            return pickle.load(f)

    def extract_email_features(self, text: str) -> Any:
        cleaned = self.preprocessor.extract_features(text)
        return self.vectorizer.transform([cleaned])

    def predict(self, text: str) -> Dict[str, Any]:
        features = self.extract_email_features(text)
        label = self.model.predict(features)[0]
        score = None
        if hasattr(self.model, "predict_proba"):
            score = float(self.model.predict_proba(features)[0].max())
        return {"label": str(label), "confidence": score}

    def predict_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        return [self.predict(text) for text in texts]

    def get_available_models(self) -> List[str]:
        return [key for key in config.MODEL_FILES if key not in {"vectorizer", "metrics"}]
