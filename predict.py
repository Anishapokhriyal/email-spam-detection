import argparse

from src.predictor import SpamPredictor


def main():
    parser = argparse.ArgumentParser(description="Predict whether an email is spam or ham.")
    parser.add_argument("--text", type=str, help="Email text to classify.")
    args = parser.parse_args()

    if not args.text:
        parser.error("The --text argument is required.")

    predictor = SpamPredictor()
    result = predictor.predict(args.text)
    print(result)


if __name__ == "__main__":
    main()
