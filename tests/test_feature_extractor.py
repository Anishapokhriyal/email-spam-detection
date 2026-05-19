import numpy as np

from src.feature_extractor import FeatureExtractor


def test_initialization():
    extractor = FeatureExtractor(min_df=1)
    assert extractor.vectorizer.ngram_range == (1, 2)


def test_fit_transform():
    documents = ["spam offer", "hello friend", "win prize"]
    extractor = FeatureExtractor(min_df=1)
    matrix = extractor.fit_transform(documents)
    assert matrix.shape[0] == 3
    assert matrix.shape[1] >= 3


def test_get_feature_names():
    documents = ["spam offer", "hello friend"]
    extractor = FeatureExtractor(min_df=1)
    extractor.fit(documents)
    names = extractor.get_feature_names()
    assert isinstance(names, list)
    assert any("spam" in name for name in names)
