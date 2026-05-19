import re
from typing import List

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk_packages = ["punkt", "wordnet", "omw-1.4", "stopwords"]
for pkg in nltk_packages:
    try:
        nltk.data.find(f"{pkg}")
    except LookupError:
        nltk.download(pkg)

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()

class EmailPreprocessor:
    def __init__(self, stop_words=None):
        self.stop_words = stop_words or STOP_WORDS

    def clean(self, text: str) -> str:
        if not isinstance(text, str):
            return ""

        text = text.lower()
        text = re.sub(r"https?://\S+|www\.\S+", " ", text)
        text = re.sub(r"\S+@\S+", " ", text)
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def tokenize(self, text: str) -> List[str]:
        text = self.clean(text)
        return text.split()

    def remove_stop_words(self, tokens: List[str]) -> List[str]:
        return [token for token in tokens if token not in self.stop_words]

    def lemmatize(self, tokens: List[str]) -> List[str]:
        return [LEMMATIZER.lemmatize(token) for token in tokens]

    def extract_features(self, text: str) -> str:
        tokens = self.tokenize(text)
        tokens = self.remove_stop_words(tokens)
        tokens = self.lemmatize(tokens)
        return " ".join(tokens)

    def process_series(self, texts):
        return texts.astype(str).apply(self.extract_features)
