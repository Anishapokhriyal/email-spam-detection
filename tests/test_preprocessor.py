from src.preprocessor import EmailPreprocessor


def test_clean_text():
    preprocessor = EmailPreprocessor()
    cleaned = preprocessor.clean("Visit https://example.com now!!!")
    assert "https" not in cleaned
    assert "example" not in cleaned
    assert cleaned == "visit now"


def test_remove_urls():
    preprocessor = EmailPreprocessor()
    cleaned = preprocessor.clean("www.example.com and https://secure.example.com")
    assert "www" not in cleaned
    assert "http" not in cleaned


def test_tokenize():
    preprocessor = EmailPreprocessor()
    tokens = preprocessor.tokenize("This is a test email.")
    assert isinstance(tokens, list)
    assert "test" in tokens


def test_extract_features():
    preprocessor = EmailPreprocessor()
    features = preprocessor.extract_features("Hello, win a free prize now.")
    assert isinstance(features, str)
    assert "free" in features
