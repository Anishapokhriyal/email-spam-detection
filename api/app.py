import os
import sys

from flask import Flask

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from api.routes import api_bp


def create_app(testing=False):
    app = Flask(__name__,
                template_folder=os.path.join(ROOT_DIR, 'api', 'templates'))
    app.register_blueprint(api_bp)  # Remove url_prefix so home route is at /

    if not testing:
        try:
            from src.predictor import SpamPredictor
            app.predictor = SpamPredictor()
        except Exception as e:
            print(f"Unable to load predictor: {e}")
            app.predictor = None

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
