import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
MODELS_DIR = os.path.join(BASE_DIR, "models")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

SEED = 42
TEST_SIZE = 0.2
VALIDATION_SIZE = 0.2
RANDOM_STATE = SEED

MODEL_FILES = {
    "naive_bayes": os.path.join(MODELS_DIR, "naive_bayes.pkl"),
    "svm": os.path.join(MODELS_DIR, "svm.pkl"),
    "random_forest": os.path.join(MODELS_DIR, "random_forest.pkl"),
    "vectorizer": os.path.join(MODELS_DIR, "vectorizer.pkl"),
    "metrics": os.path.join(MODELS_DIR, "model_metrics.json"),
}

RAW_EMAILS = os.path.join(RAW_DATA_DIR, "emails.csv")
RAW_TEST_EMAILS = os.path.join(RAW_DATA_DIR, "test_emails.csv")
RAW_VALIDATION_EMAILS = os.path.join(RAW_DATA_DIR, "validation_emails.csv")
SAMPLE_EMAILS = os.path.join(DATA_DIR, "sample_emails.csv")
