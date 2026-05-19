import pytest

from api.app import create_app


class DummyPredictor:
    def predict(self, text):
        return {"label": "ham", "confidence": 0.5}

    def predict_batch(self, texts):
        return [{"label": "ham", "confidence": 0.5} for _ in texts]

    def get_available_models(self):
        return ["naive_bayes", "svm", "random_forest"]


@pytest.fixture
def app():
    app = create_app(testing=True)
    app.predictor = DummyPredictor()
    return app


@pytest.fixture
def client(app):
    return app.test_client()
