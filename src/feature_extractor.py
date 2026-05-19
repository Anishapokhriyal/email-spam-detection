import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer

class FeatureExtractor:
    def __init__(self, min_df=1, max_df=0.9, ngram_range=(1, 2)):
        self.vectorizer = TfidfVectorizer(min_df=min_df, max_df=max_df, ngram_range=ngram_range)

    def fit(self, texts):
        self.vectorizer.fit(texts)
        return self

    def transform(self, texts):
        return self.vectorizer.transform(texts)

    def fit_transform(self, texts):
        return self.vectorizer.fit_transform(texts)

    def get_feature_names(self):
        return self.vectorizer.get_feature_names_out().tolist()

    def save(self, file_path):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as f:
            pickle.dump(self.vectorizer, f)

    def load(self, file_path):
        with open(file_path, "rb") as f:
            self.vectorizer = pickle.load(f)
        return self
