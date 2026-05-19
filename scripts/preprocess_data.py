from config import RAW_EMAILS, RAW_TEST_EMAILS, RAW_VALIDATION_EMAILS
from src.data_loader import DataLoader
from src.preprocessor import EmailPreprocessor


def main():
    loader = DataLoader()
    preprocessor = EmailPreprocessor()

    for file_path in [RAW_EMAILS, RAW_TEST_EMAILS, RAW_VALIDATION_EMAILS]:
        df = loader.load_csv(file_path)
        df["clean_text"] = preprocessor.process_series(df["text"])
        df.to_csv(file_path.replace("raw", "processed"), index=False)
        print(f"Saved processed file for {file_path}.")


if __name__ == "__main__":
    main()
