from config import RAW_VALIDATION_EMAILS
from src.data_loader import DataLoader
from src.evaluator import ModelEvaluator
from src.feature_extractor import FeatureExtractor
from src.preprocessor import EmailPreprocessor
from src.model_trainer import SpamDetectionModel


def main():
    loader = DataLoader()
    validation_df = loader.load_csv(RAW_VALIDATION_EMAILS)

    preprocessor = EmailPreprocessor()
    validation_df["clean_text"] = preprocessor.process_series(validation_df["text"])

    extractor = FeatureExtractor()
    extractor.load("models/vectorizer.pkl")
    X_val = extractor.transform(validation_df["clean_text"])

    model = SpamDetectionModel().load("models/naive_bayes.pkl")
    evaluator = ModelEvaluator()
    summary = evaluator.evaluate(model, X_val, validation_df["label"])
    print(summary)


if __name__ == "__main__":
    main()
