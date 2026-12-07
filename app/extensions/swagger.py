from pathlib import Path

from flask import send_file
from flask_swagger_ui import get_swaggerui_blueprint

SPEC_PATH = Path(__file__).resolve().parents[2] / "openapi.yaml"


def register_swagger(app):
    @app.get("/openapi.yaml")
    def openapi_spec():
        return send_file(SPEC_PATH, mimetype="application/yaml")

    swagger_ui = get_swaggerui_blueprint(
        "/docs",
        "/openapi.yaml",
        config={"app_name": "User Management API"},
    )
    app.register_blueprint(swagger_ui)
