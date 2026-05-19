def test_health_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_predict_endpoint(client):
    response = client.post("/api/predict", json={"text": "This is a test email."})
    assert response.status_code == 200
    assert response.json["label"] == "ham"


def test_batch_predict_endpoint(client):
    response = client.post("/api/batch-predict", json={"texts": ["Please respond", "Win big now"]})
    assert response.status_code == 200
    assert isinstance(response.json, list)
    assert response.json[0]["label"] == "ham"
