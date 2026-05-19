import json
import os

from config import MODELS_DIR, MODEL_FILES, RAW_EMAILS, RAW_TEST_EMAILS, RAW_VALIDATION_EMAILS
from src.data_loader import DataLoader
from src.evaluator import ModelEvaluator
from src.feature_extractor import FeatureExtractor
from src.model_trainer import SpamDetectionModel
from src.preprocessor import EmailPreprocessor


def main():
    loader = DataLoader()
    raw_df = loader.load_csv(RAW_EMAILS)
    val_df = loader.load_csv(RAW_VALIDATION_EMAILS)
    test_df = loader.load_csv(RAW_TEST_EMAILS)

    preprocessor = EmailPreprocessor()
    raw_df["clean_text"] = preprocessor.process_series(raw_df["text"])
    val_df["clean_text"] = preprocessor.process_series(val_df["text"])
    test_df["clean_text"] = preprocessor.process_series(test_df["text"])

    extractor = FeatureExtractor()
    X_train = extractor.fit_transform(raw_df["clean_text"])
    X_val = extractor.transform(val_df["clean_text"])
    X_test = extractor.transform(test_df["clean_text"])

    model_trainer = SpamDetectionModel()
    model_trainer.train(X_train, raw_df["label"], X_val, val_df["label"])

    os.makedirs(MODELS_DIR, exist_ok=True)
    extractor.save(MODEL_FILES["vectorizer"])
    for model_name in model_trainer.trained_models:
        model_trainer.save(model_name, MODEL_FILES[model_name])

    model_trainer.save_metrics(MODEL_FILES["metrics"])

    evaluator = ModelEvaluator()
    metrics = model_trainer.metrics
    evaluator.compare_models(metrics, os.path.join("results", "model_comparison.png"))
    evaluator.plot_confusion_matrix(model_trainer.trained_models[model_trainer.get_best_model()], X_test, test_df["label"], os.path.join("results", "confusion_matrix.png"))

    print("Training complete. Models saved to the models/ directory.")
    print("Metrics:")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
