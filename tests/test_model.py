import numpy as np

from src.model_trainer import SpamDetectionModel


def test_initialization():
    model_trainer = SpamDetectionModel()
    assert "naive_bayes" in model_trainer.models
    assert "svm" in model_trainer.models
    assert "random_forest" in model_trainer.models


def test_get_best_model(tmp_path):
    X_train = np.array([[1, 0], [0, 1], [1, 1], [0, 0]])
    y_train = np.array(["ham", "spam", "spam", "ham"])
    model_trainer = SpamDetectionModel()
    model_trainer.train(X_train, y_train, X_train, y_train)

    best = model_trainer.get_best_model()
    assert best in {"naive_bayes", "svm", "random_forest"}

    output_file = tmp_path / "naive_bayes.pkl"
    model_trainer.save("naive_bayes", str(output_file))
    loaded = model_trainer.load(str(output_file))
    assert hasattr(loaded, "predict")
