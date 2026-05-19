# Troubleshooting

## Common issues

- `ModuleNotFoundError`:
  - Make sure you activated the virtual environment and installed dependencies.

- `FileNotFoundError` for data or model files:
  - Check that `data/raw/` contains the sample CSV files.
  - Run `python train.py` to generate model artifacts.

- `nltk` download errors:
  - Run Python and execute `import nltk; nltk.download('stopwords'); nltk.download('punkt'); nltk.download('wordnet')`

- Flask endpoint failure:
  - Confirm the API is started from the repository root and dependencies are installed.
