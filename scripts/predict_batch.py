import pandas as pd

from src.predictor import SpamPredictor


def main():
    predictor = SpamPredictor()
    sample_path = "data/sample_emails.csv"
    df = pd.read_csv(sample_path)
    results = predictor.predict_batch(df["text"].astype(str).tolist())
    df["prediction"] = [item["label"] for item in results]
    df["confidence"] = [item["confidence"] for item in results]
    output_file = "results/predictions.csv"
    df.to_csv(output_file, index=False)
    print(f"Saved batch predictions to {output_file}")


if __name__ == "__main__":
    main()
