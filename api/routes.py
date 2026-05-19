import os
import sys
from flask import Blueprint, current_app, jsonify, render_template, request

# Add parent directory to path for config import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from src.predictor import SpamPredictor

api_bp = Blueprint("api", __name__)


@api_bp.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form.get("email_text", "").strip()
        if text:
            predictor = current_app.predictor
            if predictor:
                result = predictor.predict(text)
            else:
                result = {"error": "Prediction service is not available."}

    return render_template("index.html", result=result)


@api_bp.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@api_bp.route("/api/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) or {}
    text = payload.get("text")
    if not text:
        return jsonify({"error": "The request body must include a 'text' field."}), 400

    model_name = payload.get("model")
    if model_name:
        if model_name not in config.MODEL_FILES or model_name in {"vectorizer", "metrics"}:
            return jsonify({"error": f"Model '{model_name}' is not available."}), 400
    else:
        model_name = getattr(current_app.predictor, "model_name", "naive_bayes")

    try:
        predictor = current_app.predictor
        if predictor is None or getattr(predictor, "model_name", None) != model_name:
            predictor = SpamPredictor(model_name=model_name)
    except Exception as e:
        return jsonify({"error": f"Unable to load model '{model_name}': {str(e)}"}), 500

    result = predictor.predict(text)
    return jsonify(result), 200


@api_bp.route("/api/batch-predict", methods=["POST"])
def batch_predict():
    payload = request.get_json(silent=True) or {}
    texts = payload.get("texts")
    if not isinstance(texts, list):
        return jsonify({"error": "The request body must include a list field named 'texts'."}), 400

    predictor = current_app.predictor
    if predictor is None:
        return jsonify({"error": "Prediction service is not available."}), 503

    results = predictor.predict_batch(texts)
    return jsonify(results), 200


@api_bp.route("/api/models", methods=["GET"])
def list_models():
    models = [name for name in config.MODEL_FILES if name not in {"vectorizer", "metrics"}]
    return jsonify({"models": models}), 200


@api_bp.route("/api/stats", methods=["GET"])
def stats():
    metrics_file = config.MODEL_FILES["metrics"]
    if not os.path.exists(metrics_file):
        return jsonify({"error": "Metrics file not found."}), 404

    with open(metrics_file, "r", encoding="utf-8") as f:
        data = f.read()
    return current_app.response_class(data, mimetype="application/json"), 200


@api_bp.route("/api/monitor-status", methods=["GET"])
def monitor_status():
    log_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs", "spam_monitor.log")
    if not os.path.exists(log_file):
        return jsonify({"status": "not_running", "message": "Monitor log not found"}), 200

    try:
        with open(log_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                return jsonify({"status": "not_running", "message": "No log entries"}), 200

            last_line = lines[-1].strip()
            # Check if last log is recent (within last hour)
            import datetime
            # Parse the timestamp from log line, assuming format like "2026-05-11 19:00:19,687"
            try:
                # Extract timestamp
                timestamp_str = last_line.split(" - ")[0]
                log_time = datetime.datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S,%f")
                now = datetime.datetime.now()
                time_diff = (now - log_time).total_seconds()
                if time_diff < 3600:  # within last hour
                    return jsonify({"status": "running", "last_check": timestamp_str, "message": "Monitor is active"}), 200
                else:
                    return jsonify({"status": "stopped", "last_check": timestamp_str, "message": "Monitor appears stopped"}), 200
            except ValueError:
                return jsonify({"status": "unknown", "message": "Unable to parse log timestamp"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
